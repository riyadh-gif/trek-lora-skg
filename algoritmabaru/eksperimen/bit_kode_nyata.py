# Uji 13: D4 dengan kode nyata untuk m = 1, 2, 3 bit per sampel. Aturan: hasil/13_bit_kode_nyata/PRAREG.md
# Fungsi LDPC sama dengan kode_nyata.py (uji 12), dibuat m-generik; kode_nyata.py dibiarkan sebagai rekaman uji 12.
# Usage: py -3.14 -I bit_kode_nyata.py <dataset dir> <output dir> [n_urutan]
import csv, math, sys, time
from pathlib import Path
import numpy as np
from scipy.stats import norm
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import acf, sg_res, load_sessions, write_csv, std

sys.stdout.reconfigure(encoding="utf-8")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
NSEQ = int(sys.argv[3]) if len(sys.argv) > 3 else 200
EPS, TARGET, RHAT, KMAX, SEED, NSIM_U10, GRID, ITER = 2.0**-20, 128.0, 0.7, 40, 20261212, 20000, 50, 60
GEOM_OUT, MS = {"N", "O", "J", "H"}, (1, 2, 3)
U12 = Path(__file__).resolve().parents[2] / "hasil" / "12_kode_nyata" / "per_urutan.csv"

def fixed(m): return math.log2(m * GRID / EPS) + m * math.log2(GRID + 1) + 2 * math.log2(1 / EPS)
def thr(m): return norm.ppf(np.linspace(0, 1, 2**m + 1))
def quant_m(x, m): return (np.argsort(np.argsort(x)) * 2**m) // len(x)

def pq(y, rhat, m):
    s = math.sqrt(1 - rhat * rhat)
    return np.maximum(np.diff(norm.cdf((thr(m)[None, :] - rhat * y[:, None]) / s), axis=1), 1e-300)

def leak_ideal(q, y, rhat, m): return float(-np.log2(pq(y, rhat, m)[np.arange(len(q)), q]).sum())

def plane_probs(P, q, k, m):
    vals = np.arange(2**m); shift = m - 1 - k
    pref = (q >> (shift + 1))[:, None] == (vals >> (shift + 1))[None, :]
    bit = (vals >> shift) & 1
    return (P * (pref & (bit == 0))).sum(1), (P * (pref & (bit == 1))).sum(1)

def make_H(N, mm, key):
    g = np.random.default_rng([SEED, N, mm, key])
    cols = g.permutation(np.repeat(np.arange(N), 3)); rows = np.arange(3 * N) % mm
    e = np.unique(rows.astype(np.int64) * N + cols)
    return (e // N).astype(np.int64), (e % N).astype(np.int64)

def syndrome(r, c, x, mm): return np.bincount(r, weights=x[c], minlength=mm).astype(np.int64) % 2

def bp(r, c, s, L, mm):
    N = len(L); v = L[c].copy(); sgn_s = s[r]
    for _ in range(ITER):
        t = np.clip(np.tanh(np.clip(v, -30, 30) / 2), -1 + 1e-12, 1 - 1e-12)
        t = np.where(np.abs(t) < 1e-12, 1e-12, t)
        la = np.log(np.abs(t)); neg = (t < 0).astype(np.int64)
        LA = np.bincount(r, weights=la, minlength=mm); NG = np.bincount(r, weights=neg, minlength=mm).astype(np.int64)
        mag = np.exp(LA[r] - la); par = (NG[r] - neg + sgn_s) % 2
        u = 2 * np.arctanh(np.clip(mag, 0, 1 - 1e-12)) * (1 - 2 * par)
        tot = L + np.bincount(c, weights=u, minlength=N)
        x = (tot < 0).astype(np.int64)
        if np.array_equal(syndrome(r, c, x, mm), s): return x
        v = tot[c] - u
    return None

def code_plane(b, L, key):
    N = len(b)
    def ok(k):
        mm = math.ceil(k * N / GRID); r, c = make_H(N, mm, key)
        x = bp(r, c, syndrome(r, c, b, mm), L, mm)
        return x is not None and np.array_equal(x, b)
    lo, hi = 0, GRID
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if ok(mid) else (mid, hi)
    return N if hi == GRID else math.ceil(hi * N / GRID)

def real_leak(q, y, rhat, m, planes=False):
    P = pq(y, rhat, m); tot, ideal, per = 0, 0.0, []
    for k in range(m):
        P0, P1 = plane_probs(P, q, k, m); b = (q >> (m - 1 - k)) & 1
        ideal += float(-np.log2(np.where(b == 0, P0, P1) / (P0 + P1)).sum())
        mk = code_plane(b, np.log(P0 / P1), k); tot += mk; per.append(mk)
    return (tot, ideal, per) if planes else (tot, ideal)

# ---------- data (sama dengan uji 10, m-generik) ----------
ENC = []
for s in load_sessions(DATA):
    rA, rB = sg_res(s["A"], 11), sg_res(s["B"], 11); n = len(rA)
    ra, rb = acf(rA, 1), acf(rB, 1)
    ne = min(1.0, max(3.0 / n, (1 - ra*rb) / (1 + ra*rb))) * n
    e = dict(sc=s["sc"], n=n, ne=ne, r=float(np.corrcoef(rA, rB)[0, 1]), y=std(rB))
    for m in MS:
        e[f"q{m}"] = quant_m(rA, m); e[f"li{m}"] = leak_ideal(e[f"q{m}"], e["y"], RHAT, m)
    ENC.append(e)
POOLS = {"TANPA_GEOM": [e for e in ENC if e["sc"] not in GEOM_OUT]}
POOLS["HQ"] = [e for e in POOLS["TANPA_GEOM"] if e["r"] >= 0.7]
POOLS["ALL22"] = ENC
rng = np.random.default_rng(SEED)
IDX = {p: rng.integers(0, len(v), size=(NSIM_U10, KMAX)) for p, v in POOLS.items()}  # identik dengan uji 10
POOLS["CP"] = [e for e in ENC if e["sc"] in ("C", "P")]
IDX["CP"] = np.random.default_rng(SEED + 1).integers(0, 2, size=(NSEQ, KMAX))

def first_K(seq, m, fx):
    E = L = 0.0
    for K, e in enumerate(seq, 1):
        E += e["ne"] * m; L += e[f"li{m}"]
        if E - L - fx >= TARGET: return K
    return None

def run_one(args):
    pool, m, i = args
    seq = [POOLS[pool][j] for j in IDX[pool][i]]; fx = fixed(m); kid = first_K(seq, m, fx)
    res = dict(pool=pool, m=m, urutan=i, E_ideal=kid, E_nyata=None, f=math.nan, menit=math.nan, paket=math.nan)
    for K in range(kid or KMAX + 1, KMAX + 1):
        sub = seq[:K]
        tot, ideal = real_leak(np.concatenate([e[f"q{m}"] for e in sub]), np.concatenate([e["y"] for e in sub]), RHAT, m)
        res["f"] = tot / ideal
        if sum(e["ne"] for e in sub) * m - tot - fx >= TARGET:
            nn = sum(e["n"] for e in sub)
            res.update(E_nyata=K, menit=nn * 2 / 60, paket=nn + math.ceil(tot / 160)); break
    return res

def selfcheck():
    g = np.random.default_rng(1); x = g.standard_normal(1000); y = 0.8 * x + 0.6 * g.standard_normal(1000)
    out = []
    for m in MS:
        q = quant_m(x, m); tot, idl = real_leak(q, y, 0.8, m)
        P = pq(y, 0.8, m); chain = sum(float(-np.log2(np.where(((q >> (m-1-k)) & 1) == 0, *plane_probs(P, q, k, m)) / sum(plane_probs(P, q, k, m))).sum()) for k in range(m))
        assert abs(chain - leak_ideal(q, y, 0.8, m)) < 1e-6, "chain rule"
        assert 1.0 <= tot / idl <= 1.6, f"efisiensi sintetis m={m}: {tot / idl:.3f}"
        out.append(f"m={m} f={tot / idl:.3f}")
    seq = [POOLS["HQ"][j] for j in IDX["HQ"][0]][:40]
    _, _, per = real_leak(np.concatenate([e["q3"] for e in seq]), np.concatenate([e["y"] for e in seq]), RHAT, 3, planes=True)
    assert per == [1712, 1902, 1902], f"reproduksi uji 12: {per}"
    return "; ".join(out)

def cat(P, mE):
    return ("LAYAK PRAKTIS" if mE <= 10 else "LAYAK TERBATAS") if P >= 0.9 else ("TIDAK LAYAK" if P < 0.5 else "TIDAK KONKLUSIF")
RANK = {"LAYAK PRAKTIS": 3, "LAYAK TERBATAS": 2, "TIDAK KONKLUSIF": 1, "TIDAK LAYAK": 0}

def main():
    from concurrent.futures import ProcessPoolExecutor
    sc = selfcheck(); print("self-check:", sc, "; reproduksi uji 12 OK", flush=True)
    u12 = list(csv.DictReader(open(U12, encoding="utf-8")))
    jobs = [(p, m, i) for p in ("HQ", "CP", "TANPA_GEOM") for m in MS for i in range(NSEQ) if not (p == "HQ" and m == 3 and i >= 20)]
    t0 = time.time(); rows = []
    with ProcessPoolExecutor(4) as ex:
        for j, res in enumerate(ex.map(run_one, jobs, chunksize=4)):
            rows.append(res)
            if j % 50 == 0: print(f"{j}/{len(jobs)} {time.time() - t0:.0f}s {res}", flush=True)
    for r in u12[:min(20, NSEQ)]:  # 20 urutan pertama dijalankan ulang harus identik dengan uji 12
        mine = next(x for x in rows if x["pool"] == "HQ" and x["m"] == 3 and x["urutan"] == int(r["urutan"]))
        assert (mine["E_nyata"] is None) == (r["E_nyata"] == "") and abs(mine["f"] - float(r["f"])) < 1e-4  # CSV uji 12 dibulatkan 4 desimal, f"beda dengan uji 12: {r['urutan']}"
    for r in u12[20:NSEQ]:
        rows.append(dict(pool="HQ", m=3, urutan=int(r["urutan"]), E_ideal=(int(r["E_ideal"]) if r["E_ideal"] else None),
                         E_nyata=(int(r["E_nyata"]) if r["E_nyata"] else None), f=float(r["f"]) if r["f"] else math.nan,
                         menit=float(r["menit"]) if r["menit"] not in ("", "nan") else math.nan, paket=float(r["paket"]) if r["paket"] not in ("", "nan") else math.nan))
    write_csv(OUT / "per_urutan.csv", [{k: ("" if v is None else v) for k, v in r.items()} for r in rows])

    med = lambda a: float(np.median(a)) if len(a) else math.inf
    summ = []
    for p in ("HQ", "CP", "TANPA_GEOM"):
        for m in MS:
            rs = [r for r in rows if r["pool"] == p and r["m"] == m]
            for kind, key in (("nyata", "E_nyata"), ("ideal", "E_ideal")):
                hit = [r[key] for r in rs if r[key] is not None]; P = len(hit) / len(rs); mE = med(hit)
                fs = [r["f"] for r in rs if not math.isnan(r["f"])]
                summ.append(dict(pool=p, m=m, dekoder=kind, P=P, med_E=mE, p90_E=(float(np.percentile(hit, 90)) if hit else math.inf),
                                 kategori=cat(P, mE), med_f=(med(fs) if kind == "nyata" else 1.0),
                                 med_menit=med([r["menit"] for r in rs if r["E_nyata"] is not None]) if kind == "nyata" else math.nan,
                                 med_paket=med([r["paket"] for r in rs if r["E_nyata"] is not None]) if kind == "nyata" else math.nan))
    write_csv(OUT / "ringkasan.csv", summ)
    get = lambda p, m, k: next(s for s in summ if s["pool"] == p and s["m"] == m and s["dekoder"] == k)
    def best(p, k):
        key = lambda m: (RANK[get(p, m, k)["kategori"]], get(p, m, k)["P"], -get(p, m, k)["med_E"])
        top = max(key(m) for m in MS); w = [m for m in MS if key(m) == top]
        return w[0] if len(w) == 1 else None  # seri: tidak ada m terbaik
    bn, bi = best("HQ", "nyata"), best("HQ", "ideal")
    def desc(b, k): return f"seri antara semua m ({get('HQ', 1, k)['kategori']})" if b is None else f"{b} bit ({get('HQ', b, k)['kategori']}, P = {get('HQ', b, k)['P']:.3f})"
    layak = [m for m in MS if RANK[get("HQ", m, "nyata")["kategori"]] >= 2]
    eff = lambda f: "dekat ideal" if f <= 1.15 else "sedang" if f <= 1.30 else "jauh"
    fm = lambda v, d=1: "inf" if v == math.inf else ("-" if isinstance(v, float) and math.isnan(v) else f"{v:.{d}f}")
    tab = "\n".join(f"| {s['pool']} | {s['m']} | {s['dekoder']} | {s['P']:.3f} | {fm(s['med_E'])} | {fm(s['p90_E'])} | {s['kategori']} | {fm(s['med_f'], 3)} | {fm(s['med_menit'])} | {fm(s['med_paket'], 0)} |" for s in summ)
    txt = f"""# Ringkasan uji 13: jumlah bit per sampel di bawah kode nyata (D4)

Dibuat otomatis oleh `algoritmabaru/eksperimen/bit_kode_nyata.py`. Aturan dikunci di `PRAREG.md`. {NSEQ} urutan per pool dan m; rhat {RHAT}; K maks {KMAX}. HQ m = 3 urutan 20-{NSEQ - 1} diambil dari uji 12; 20 urutan pertama dijalankan ulang dan identik. Self-check: {sc}; reproduksi uji 12 (urutan 0, K = 40: 1712 + 1902 + 1902) OK.

## Keputusan (pool HQ, kode nyata)

- **{"D4 dengan kode nyata tidak layak untuk m berapa pun di HQ" if not layak else "m layak: " + ", ".join(str(m) for m in layak)}.**
- m terbaik: kode nyata **{desc(bn, 'nyata')}**; ideal **{desc(bi, 'ideal')}**. Urutan **{"berbalik" if (bi == 3 and bn is not None and bn < 3) else "tidak berbalik" if bn is not None else "tidak terdefinisi (kode nyata seri)"}**.
- Efisiensi (median f, HQ): {"; ".join(f"m={m}: {get('HQ', m, 'nyata')['med_f']:.3f} ({eff(get('HQ', m, 'nyata')['med_f'])})" for m in MS)}.
- Pool CP eksploratori (asal post hoc uji 12): {"; ".join(f"m={m}: {get('CP', m, 'nyata')['kategori']} (P = {get('CP', m, 'nyata')['P']:.3f}, median E {fm(get('CP', m, 'nyata')['med_E'])})" for m in MS)}. Bukan klaim terkonfirmasi.

## Semua sel

| Pool | m | Dekoder | P(capai dalam 40) | median E | persentil 90 E | Kategori | median f | median menit | median paket Alice |
|---|---|---|---|---|---|---|---|---|---|
{tab}

Ideal = neraca information spectrum dengan biaya tetap nyata pada urutan yang sama. File: `per_urutan.csv`, `ringkasan.csv`.

Keterbatasan: sama dengan uji 12 (kode dianggap rate-compatible tanpa kerugian, bisection mengandaikan sukses monoton, mulai dari K ideal, LDPC reguler bobot 3, entropi n_eff x m di bawah Eve tren, pertemuan independen, pool kecil, Eve geometri tidak ditangani); urutan yang gagal di ideal tidak dijalankan dengan kode nyata; pool CP eksploratori.
"""
    (OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"selesai {time.time() - t0:.0f}s; HQ layak: {layak}; terbaik nyata {bn}, ideal {bi}")

if __name__ == "__main__": main()
