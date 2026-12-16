# Komponen A: akumulasi kunci tersertifikasi lintas pertemuan (D2 usulan vs D0, D3, hard 1 bit).
# Aturan dikunci di hasil/09_akumulasi/PRAREG.md sebelum script ini ditulis.
# Usage: py -3.14 -I akumulasi.py <dataset dir> <output dir>
import math, sys
from pathlib import Path
import numpy as np
from scipy.stats import norm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import acf, hv_hard, hv_soft, r_lower, sg_res, load_sessions, write_csv

sys.stdout.reconfigure(encoding="utf-8")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
EPS, TARGET, R_ROUNDS, PA, DT, NSIM, SEED = 2.0**-20, 128.0, 8, 40.0, 2.0, 20000, 20261212
GEOM_OUT = {"N", "O", "J", "H"}
SCHEMES = {"soft3": (3, lambda r: hv_soft(r, 3)), "hard1": (1, hv_hard)}

def encounters():
    E = []
    for s in load_sessions(DATA):
        rA, rB = sg_res(s["A"], 11), sg_res(s["B"], 11); n = len(rA)
        ra, rb = acf(rA, 1), acf(rB, 1)
        ne = min(1.0, max(3.0 / n, (1 - ra*rb) / (1 + ra*rb))) * n
        E.append(dict(sc=s["sc"], n=n, ne=ne, r=float(np.corrcoef(rA, rB)[0, 1])))
    return E

def d2_terms(e, K, scheme, conservative=False):
    # kontribusi c_i, bit udara Alice untuk sindrom+hash; r titik (kebocoran rateless diukur) atau batas bawah 99%
    m, f = SCHEMES[scheme]; zK = float(norm.isf(EPS / K)); tK = math.log2(K / EPS)
    r = r_lower(e["r"], e["ne"]) if conservative else max(e["r"], 0.0)
    H, V = f(r); lk = e["ne"] * H + zK * math.sqrt(e["ne"] * V)
    c = e["ne"] * m - lk - tK - math.log2(R_ROUNDS + 1)
    air = (e["n"] / e["ne"]) * min(lk, e["ne"] * m) + tK
    return c, air

def d3_terms(e, K, scheme):
    m, f = SCHEMES[scheme]; rl = r_lower(e["r"], e["ne"], float(norm.isf(0.01 / K)))
    H, V = f(rl); return rl > 0, e["ne"] * (m - H), e["ne"] * V, (e["n"] / e["ne"]) * e["ne"] * H

def simulate(pool, K, scheme, design, rng_idx):
    # rng_idx: matriks indeks pertemuan (NSIM x K), sama untuk semua desain
    if design in ("D2", "D2c"):
        T = [d2_terms(e, K, scheme, design == "D2c") for e in pool]
    else:
        T = [d3_terms(e, K, scheme) for e in pool]
    z_rec, t1 = float(norm.isf(EPS)), math.log2(1 / EPS)  # konstanta di luar loop (norm.isf lambat)
    res = []
    for row in rng_idx:
        key, pk, mins, gain, disp, ngate = 0.0, 0, 0.0, 0.0, 0.0, 0
        done = None
        for j, i in enumerate(row[:K], 1):
            e = pool[i]; mins += e["n"] * DT / 60
            if design in ("D2", "D2c"):
                c, air = T[i]; pk += e["n"] + math.ceil(air / 160)
                if c > 0: gain += c
                key = gain - PA
            else:
                ok, g, v, air = T[i]; ngate += 1; pk += e["n"] + math.ceil(air / 160)
                if ok: gain += g; disp += v
                key = gain - z_rec * math.sqrt(disp) - t1 - ngate - PA
            if key >= TARGET: done = j; break
        res.append((done, mins, pk))
    return res

def summary(res):
    hit = [r for r in res if r[0] is not None]
    p = len(hit) / len(res)
    med = lambda k: float(np.median([r[k] for r in hit])) if hit else math.inf
    return dict(p_capai=p, med_E=med(0), med_menit=med(1), med_paket=med(2),
                kunci_per_jam=(636 / med(2)) if hit else 0.0)

# ---------- self-check ----------
_e = dict(sc="x", n=84, ne=84.0, r=0.0)
assert d2_terms(_e, 20, "soft3")[0] < 0                      # r = 0: tidak ada kontribusi
_g = dict(sc="y", n=10**4, ne=10**4, r=0.9)
assert d2_terms(_g, 20, "soft3")[0] > d2_terms(_g, 20, "hard1")[0] > 0
assert d2_terms(_g, 20, "soft3", True)[0] < d2_terms(_g, 20, "soft3")[0]
assert abs(math.log2(20 / EPS) - (20 + math.log2(20))) < 1e-9

ALL = encounters()
POOLS = {"TANPA_GEOM": [e for e in ALL if e["sc"] not in GEOM_OUT], "ALL22": ALL}
rng = np.random.default_rng(SEED)
IDX = {p: rng.integers(0, len(v), size=(NSIM, 40)) for p, v in POOLS.items()}

# D0 dan kontribusi per sesi
per = []
for e in ALL:
    row = dict(sesi=e["sc"], n=e["n"], n_eff=e["ne"], r=e["r"], pool_utama=e["sc"] not in GEOM_OUT)
    for sch in SCHEMES:
        row[f"c_D2_{sch}"] = d2_terms(e, 20, sch)[0]
        row[f"kunci_D0_{sch}"] = d2_terms(e, 1, sch)[0] - PA
    row["c_D2c_soft3"] = d2_terms(e, 20, "soft3", True)[0]
    per.append(row)
write_csv(OUT / "per_pertemuan.csv", per)

runs = []
for pool in POOLS:
    for K in (10, 20, 40):
        for sch in SCHEMES:
            for des in ("D2", "D2c", "D3"):
                res = simulate(POOLS[pool], K, sch, des, IDX[pool])
                runs.append(dict(pool=pool, K=K, skema=sch, desain=des, **summary(res), _res=res))
write_csv(OUT / "simulasi.csv", [{k: v for k, v in r.items() if k != "_res"} for r in runs])

def get(pool, K, sch, des): return next(r for r in runs if (r["pool"], r["K"], r["skema"], r["desain"]) == (pool, K, sch, des))
main = get("TANPA_GEOM", 20, "soft3", "D2")
dec = ("A LAYAK" if main["p_capai"] >= 0.9 and main["med_E"] <= 10 else
       "A TIDAK LAYAK" if main["p_capai"] < 0.5 else "A TERBATAS")
d0_hit = [r["sesi"] for r in per if r["kunci_D0_soft3"] >= TARGET]
# D2 vs D3: median atas urutan yang mencapai kunci pada keduanya
r2, r3 = get("TANPA_GEOM", 20, "soft3", "D2")["_res"], get("TANPA_GEOM", 20, "soft3", "D3")["_res"]
both = [(a[0], b[0]) for a, b in zip(r2, r3) if a[0] and b[0]]
ratio23 = float(np.median([a for a, _ in both]) / np.median([b for _, b in both])) if both else math.nan
v23 = ("tidak terdefinisi" if not both else "memadai" if ratio23 <= 1.5 else "penalti besar" if ratio23 > 2 else "penalti sedang")
hd = get("TANPA_GEOM", 20, "hard1", "D2")
soft_needed = hd["p_capai"] < main["p_capai"] - 0.2 or (hd["med_E"] / main["med_E"] >= 1.5 if main["p_capai"] > 0 else False)

# gambar: distribusi E untuk D2/D3 soft dan D2 hard
fig, ax = plt.subplots(figsize=(7, 4))
for (sch, des, lab, c) in (("soft3", "D2", "D2 soft 3 bit (usulan)", "C2"), ("soft3", "D3", "D3 soft 3 bit (gabungan, oracle PE)", "C0"), ("hard1", "D2", "D2 hard 1 bit", "k")):
    res = get("TANPA_GEOM", 20, sch, des)["_res"]
    xs = np.arange(1, 21); ax.step(xs, [np.mean([r[0] is not None and r[0] <= x for r in res]) for x in xs], where="post", color=c, label=lab)
ax.axhline(0.9, color="grey", ls=":", lw=1); ax.axvline(10, color="grey", ls=":", lw=1)
ax.set_xlabel("jumlah pertemuan"); ax.set_ylabel("P(kunci 128 bit tercapai)"); ax.set_ylim(0, 1.02)
ax.set_title("Akumulasi lintas pertemuan, pool TANPA_GEOM, K = 20", fontsize=9); ax.legend(fontsize=7, loc="lower right")
fig.tight_layout(); fig.savefig(OUT / "akumulasi.png", dpi=150); plt.close(fig)

def fm(v, d=1): return "inf" if v == math.inf else f"{v:.{d}f}"
tab = "\n".join(f"| {r['pool']} | {r['K']} | {r['skema']} | {r['desain']} | {r['p_capai']:.3f} | {fm(r['med_E'])} | {fm(r['med_menit'])} | {fm(r['med_paket'], 0)} | {r['kunci_per_jam']:.2f} |" for r in runs)
ptab = "\n".join(f"| {r['sesi']} | {r['n']} | {r['n_eff']:.1f} | {r['r']:.2f} | {'ya' if r['pool_utama'] else 'tidak'} | {r['c_D2_soft3']:.1f} | {r['c_D2c_soft3']:.1f} | {r['c_D2_hard1']:.1f} | {r['kunci_D0_soft3']:.1f} |" for r in per)
txt = f"""# Ringkasan uji 09: akumulasi lintas pertemuan (komponen A)

Dibuat otomatis oleh `algoritmabaru/eksperimen/akumulasi.py`. Aturan dikunci di `PRAREG.md`. {NSIM} urutan, seed {SEED}, eps_rec = eps_PA = 2^-20, R = {R_ROUNDS}, target {TARGET:.0f} bit.

## Keputusan utama (D2, soft 3 bit, pool TANPA_GEOM, K = 20): **{dec}**

- P(kunci tercapai dalam 20 pertemuan) = {main['p_capai']:.3f}; median pertemuan {fm(main['med_E'])}; median kontak {fm(main['med_menit'])} menit; median paket Alice {fm(main['med_paket'], 0)}; batas atas {main['kunci_per_jam']:.2f} kunci per jam (duty cycle 1%).
- Aturan: LAYAK jika P >= 0,9 dan median E <= 10; TIDAK LAYAK jika P < 0,5; selain itu TERBATAS.

## Kriteria pendukung

- Satu pertemuan saja (D0, soft 3 bit) mencapai 128 bit: {len(d0_hit)} sesi ({', '.join(d0_hit) or '-'}). **Akumulasi diperlukan: {'ya' if not d0_hit else 'tidak'}.**
- D2 vs D3 (median E atas {len(both)} urutan yang sukses di keduanya): rasio {ratio23:.2f}. **Rekonsiliasi per pertemuan: {v23}.**
- Hard 1 bit (D2): P = {hd['p_capai']:.3f}, median E {fm(hd['med_E'])}. **Soft perlu dalam akumulasi: {'ya' if soft_needed else 'tidak'}.**

## Semua konfigurasi

| Pool | K | Skema | Desain | P(capai) | median E | median menit | median paket Alice | kunci/jam |
|---|---|---|---|---|---|---|---|---|
{tab}

## Per pertemuan (kontribusi bersih, bit; K = 20)

| Sesi | n | n_eff | r | pool utama | c D2 soft3 | c D2-kons soft3 | c D2 hard1 | kunci D0 soft3 |
|---|---|---|---|---|---|---|---|---|
{ptab}

File: `per_pertemuan.csv`, `simulasi.csv`, `akumulasi.png`.

Keterbatasan: pendekatan normal orde kedua, bukan kode rateless nyata; pertemuan independen dari pasangan yang sama dengan distribusi dari 22 sesi pasangan berbeda; pool TANPA_GEOM post hoc (uji 06); Eve geometri tidak ditangani; frekuensi pertemuan tidak dimodelkan.
"""
(OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
print(f"{dec}: P={main['p_capai']:.3f}, medE={fm(main['med_E'])}, menit={fm(main['med_menit'])}, paket={fm(main['med_paket'],0)}, kunci/jam={main['kunci_per_jam']:.2f}; D0 hit={d0_hit}; D2/D3={ratio23:.2f} ({v23}); hard P={hd['p_capai']:.3f} medE={fm(hd['med_E'])}")
