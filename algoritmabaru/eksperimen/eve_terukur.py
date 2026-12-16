# Uji 14: panjang kunci terhadap Eve terukur, kode nyata (fungsi LDPC dari bit_kode_nyata.py). Aturan: hasil/14_eve_terukur/PRAREG.md
# Usage: py -3.14 -I eve_terukur.py <dataset dir> <output dir> [n_urutan]
import csv, math, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bit_kode_nyata as B  # memuat data uji 13 (tidak menjalankan main)
from common import acf, sg_res, hv_soft, h_cert, std, write_csv, num, load_sessions, Z99

DATA, OUT, NSEQ = B.DATA, B.OUT, B.NSEQ
SEED, KMAX, TARGET, MS = 20261214, 40, 128.0, (1, 2, 3)
PRE = {"mentah": lambda x: x - x.mean(), "SG11": lambda x: sg_res(x, 11)}
EVE = ("B", "C", "D", "L", "M", "N")
POOLS = {"EVE6": EVE, "EVE_V2V": ("L", "M", "N")}

def mult_corr(a, X):
    # korelasi berganda OLS (dengan intercept) dan prediksinya
    A = np.column_stack([np.ones(len(a)), X]); coef = np.linalg.lstsq(A, a, rcond=None)[0]; pred = A @ coef
    return float(np.sqrt(max(0.0, 1 - ((a - pred)**2).sum() / ((a - a.mean())**2).sum()))), pred

def neff(x, y):
    ra, rb = acf(x, 1), acf(y, 1); n = len(x)
    return min(1.0, max(3.0 / n, (1 - ra*rb) / (1 + ra*rb))) * n

def r_up(R, ne): return 1.0 if ne <= 4 else math.tanh(min(math.atanh(min(R, 0.999999)) + Z99 / math.sqrt(ne - 4), 20.0))

# ---------- rhat LOSO dari 22 sesi ----------
ALL = load_sessions(DATA)
RAB = {p: {s["sc"]: float(np.corrcoef(f(s["A"]), f(s["B"]))[0, 1]) for s in ALL} for p, f in PRE.items()}
def rhat(p, sc): return float(np.clip(np.median([v for k, v in RAB[p].items() if k != sc]), 0.05, 0.99))

# ---------- sesi ber-Eve ----------
man = {r["scenario"]: r for r in csv.DictReader(open(DATA / "manifest.csv", encoding="utf-8"))}
S = {}
for sc in EVE:
    ab = list(csv.DictReader(open(DATA / man[sc]["ab_csv"], encoding="utf-8")))
    ev = list(csv.DictReader(open(DATA / man[sc]["eve_csv"], encoding="utf-8")))
    assert len(ab) == len(ev), sc
    keep = [i for i in range(len(ab)) if all(num(v) != 0 for v in (ab[i]["rssi_alice"], ab[i]["rssi_bob"], ev[i]["eve_rssi_of_alice"], ev[i]["eve_rssi_of_bob"]))]
    col = lambda rows, k: np.array([num(rows[i][k]) for i in keep])
    xa, xb = col(ab, "rssi_alice"), col(ab, "rssi_bob"); ea, eb = col(ev, "eve_rssi_of_alice"), col(ev, "eve_rssi_of_bob")
    for p, f in PRE.items():
        a, b = f(xa), f(xb); ne = neff(a, b)
        R, pred = max((mult_corr(a, np.column_stack([g(ea), g(eb)])) for g in PRE.values()), key=lambda t: t[0])
        ru = r_up(R, neff(a, pred)); rh = rhat(p, sc); y = std(b)
        for m in MS:
            q = B.quant_m(a, m)
            S[(sc, p, m)] = dict(sc=sc, P=p, m=m, n=len(a), ne=ne, R_E=R, R_E_up=ru, rhat=rh, q=q, y=y,
                                 HE=ne * h_cert(ru, m), Htren=ne * m, li=B.leak_ideal(q, y, rh, m))

# ---------- self-check ----------
_g = np.random.default_rng(3); _a = _g.standard_normal(500); _e = 0.4 * _a + _g.standard_normal(500)
assert abs(mult_corr(_a, _e[:, None])[0] - abs(np.corrcoef(_a, _e)[0, 1])) < 1e-9
assert all(abs(hv_soft(0.0, m)[0] - m) < 1e-9 for m in MS) and hv_soft(0.3, 2)[0] > hv_soft(0.6, 2)[0] > hv_soft(0.9, 2)[0]

def first_K(seq, fx):
    E = L = 0.0
    for K, e in enumerate(seq, 1):
        E += e["HE"]; L += e["li"]
        if E - L - fx >= TARGET: return K
    return None

def d0(key):
    e = S[key]; tot, ideal = B.real_leak(e["q"], e["y"], e["rhat"], e["m"]); fx = B.fixed(e["m"])
    return dict(sesi=e["sc"], P=e["P"], m=e["m"], n=e["n"], n_eff=e["ne"], R_E=e["R_E"], R_E_up=e["R_E_up"], rhat=e["rhat"],
                H_eve=e["HE"], H_tren=e["Htren"], bocor_nyata=tot, bocor_ideal=ideal,
                l_eve=e["HE"] - tot - fx, l_tren=(e["Htren"] - tot - fx) if e["P"] == "SG11" else math.nan)

def d4(args):
    pool, p, m, i, idx = args
    seq = [S[(POOLS[pool][j], p, m)] for j in idx]; fx = B.fixed(m); kid = first_K(seq, fx)
    res = dict(pool=pool, P=p, m=m, urutan=i, E_ideal=kid, E_nyata=None, f=math.nan, menit=math.nan, paket=math.nan)
    for K in range(kid or KMAX + 1, KMAX + 1):
        sub = seq[:K]
        tot, ideal = leak_mixed(sub, m)
        res["f"] = tot / ideal
        if sum(e["HE"] for e in sub) - tot - fx >= TARGET:
            nn = sum(e["n"] for e in sub)
            res.update(E_nyata=K, menit=nn * 2 / 60, paket=nn + math.ceil(tot / 160)); break
    return res

def leak_mixed(sub, m):
    # rhat LOSO berbeda per sesi: LLR dihitung per sampel dengan rhat sesinya, lalu dekode gabungan
    q = np.concatenate([e["q"] for e in sub]); P = np.concatenate([B.pq(e["y"], e["rhat"], m) for e in sub])
    tot, ideal = 0, 0.0
    for k in range(m):
        P0, P1 = B.plane_probs(P, q, k, m); b = (q >> (m - 1 - k)) & 1
        ideal += float(-np.log2(np.where(b == 0, P0, P1) / (P0 + P1)).sum())
        tot += B.code_plane(b, np.log(P0 / P1), k)
    return tot, ideal

def cat(Pc, mE): return ("LAYAK PRAKTIS" if mE <= 10 else "LAYAK TERBATAS") if Pc >= 0.9 else ("TIDAK LAYAK" if Pc < 0.5 else "TIDAK KONKLUSIF")
RANK = {"LAYAK PRAKTIS": 3, "LAYAK TERBATAS": 2, "TIDAK KONKLUSIF": 1, "TIDAK LAYAK": 0}

def main():
    from concurrent.futures import ProcessPoolExecutor
    sys.stdout.reconfigure(encoding="utf-8")
    sc0 = B.selfcheck(); print("self-check uji 13 (fungsi dipakai ulang):", sc0, flush=True)
    t0 = time.time()
    with ProcessPoolExecutor(4) as ex:
        d0rows = list(ex.map(d0, sorted(S)))
        print(f"D0 selesai {time.time() - t0:.0f}s", flush=True)
        rng = np.random.default_rng(SEED)
        jobs = []
        for pool, mem in POOLS.items():
            idx = rng.integers(0, len(mem), size=(NSEQ, KMAX))
            jobs += [(pool, p, m, i, idx[i]) for p in PRE for m in MS for i in range(NSEQ)]
        rows = []
        for j, r in enumerate(ex.map(d4, jobs, chunksize=4)):
            rows.append(r)
            if j % 100 == 0: print(f"D4 {j}/{len(jobs)} {time.time() - t0:.0f}s {r}", flush=True)
    write_csv(OUT / "d0_per_sesi.csv", d0rows)
    write_csv(OUT / "d4_per_urutan.csv", [{k: ("" if v is None else v) for k, v in r.items()} for r in rows])

    med = lambda a: float(np.median(a)) if len(a) else math.inf
    summ = []
    for pool in POOLS:
        for p in PRE:
            for m in MS:
                rs = [r for r in rows if r["pool"] == pool and r["P"] == p and r["m"] == m]
                hit = [r["E_nyata"] for r in rs if r["E_nyata"] is not None]; Pc = len(hit) / len(rs); mE = med(hit)
                hid = [r["E_ideal"] for r in rs if r["E_ideal"] is not None]
                summ.append(dict(pool=pool, P=p, m=m, P_nyata=Pc, med_E=mE, kategori=cat(Pc, mE), P_ideal=len(hid) / len(rs), med_E_ideal=med(hid),
                                 med_f=med([r["f"] for r in rs if not math.isnan(r["f"])]),
                                 med_menit=med([r["menit"] for r in rs if r["E_nyata"] is not None]),
                                 med_paket=med([r["paket"] for r in rs if r["E_nyata"] is not None])))
    write_csv(OUT / "ringkasan.csv", summ)
    e6 = [s for s in summ if s["pool"] == "EVE6"]
    key = lambda s: (RANK[s["kategori"]], s["P_nyata"], -s["med_E"])
    top = max(key(s) for s in e6); win = [s for s in e6 if key(s) == top]
    layak = [s for s in e6 if RANK[s["kategori"]] >= 2]
    fm = lambda v, d=1: "inf" if v == math.inf else ("-" if isinstance(v, float) and math.isnan(v) else f"{v:.{d}f}")
    best = (f"{win[0]['P']}, m = {win[0]['m']} ({win[0]['kategori']}, P = {win[0]['P_nyata']:.3f}, median E {fm(win[0]['med_E'])})" if len(win) == 1
            else f"seri antara {len(win)} konfigurasi ({win[0]['kategori']})")
    d0s = {(p, m): [r for r in d0rows if r["P"] == p and r["m"] == m] for p in PRE for m in MS}
    d0txt = "\n".join(f"| {p} | {m} | {sum(r['l_eve'] >= 128 for r in rs)} | {sum(r['l_eve'] > 0 for r in rs)} | "
                      f"{(fm(float(np.median([r['l_eve'] - r['l_tren'] for r in rs]))) if p == 'SG11' else '-')} |" for (p, m), rs in d0s.items())
    d0full = "\n".join(f"| {r['sesi']} | {r['P']} | {r['m']} | {r['n']} | {r['n_eff']:.1f} | {r['R_E']:.2f} | {r['R_E_up']:.2f} | {r['rhat']:.2f} | {r['H_eve']:.1f} | {r['H_tren']:.1f} | {r['bocor_nyata']} | {r['bocor_ideal']:.1f} | {r['l_eve']:.1f} | {fm(r['l_tren'])} |" for r in d0rows)
    tab = "\n".join(f"| {s['pool']} | {s['P']} | {s['m']} | {s['P_nyata']:.3f} | {fm(s['med_E'])} | {s['kategori']} | {s['P_ideal']:.3f} | {fm(s['med_E_ideal'])} | {fm(s['med_f'], 3)} | {fm(s['med_menit'])} | {fm(s['med_paket'], 0)} |" for s in summ)
    txt = f"""# Ringkasan uji 14: panjang kunci terhadap Eve terukur, kode nyata

Dibuat otomatis oleh `algoritmabaru/eksperimen/eve_terukur.py`. Aturan dikunci di `PRAREG.md`. Sesi ber-Eve: {", ".join(EVE)}. D4: {NSEQ} urutan per sel, seed {SEED}, K maks {KMAX}; rhat LOSO. Self-check fungsi uji 13: {sc0}.

## Keputusan

- **Klaim "kunci positif terhadap Eve terukur dengan kode nyata": {"BOLEH" if layak else "TIDAK BOLEH"}** ({len(layak)} dari {len(e6)} konfigurasi EVE6 LAYAK).
- Konfigurasi terbaik EVE6: {best}. Terbaik dari 6 konfigurasi, jadi optimis.
- D0 (satu sesi): lihat tabel; satu sesi cukup hanya jika l >= 128.

## D0 ringkas (6 sesi)

| P | m | sesi l >= 128 | sesi l > 0 | median (l Eve terukur - l Eve tren) |
|---|---|---|---|---|
{d0txt}

## D4 semua sel

| Pool | P | m | P(capai dalam 40), nyata | median E | Kategori | P ideal | median E ideal | median f | median menit | median paket Alice |
|---|---|---|---|---|---|---|---|---|---|---|
{tab}

## D0 per sesi

| Sesi | P | m | n | n_eff | R_E | R_E,up | rhat | H Eve terukur | H Eve tren | bocor nyata | bocor ideal | l Eve terukur | l Eve tren |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
{d0full}

File: `d0_per_sesi.csv`, `d4_per_urutan.csv`, `ringkasan.csv`.

Keterbatasan: Eve satu posisi diam per sesi, 6 sesi (3 V2V); model Gaussian linear untuk Eve (Eve nonlinear atau berkolusi bisa lebih kuat); pertemuan independen; terbaik dari 6 konfigurasi bersifat optimis; keterbatasan kode sama dengan uji 12-13.
"""
    (OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"selesai {time.time() - t0:.0f}s; EVE6 layak: {[(s['P'], s['m']) for s in layak]}; terbaik: {best}")

if __name__ == "__main__": main()
