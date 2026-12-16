# n* dengan penalti panjang blok hingga (pendekatan normal orde kedua) dan peta sweet spot.
# Aturan dikunci di hasil/05_finite_length/PRAREG.md sebelum script ini ditulis.
# Usage: py -3.14 -I finite_length.py <dataset dir> <output dir>
import math, sys
from pathlib import Path
import numpy as np
from scipy.stats import norm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import acf, h2, hv_hard, hv_soft, r_lower, smallest_n, sg_res, poly_res, load_sessions, write_csv

sys.stdout.reconfigure(encoding="utf-8")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
OVERHEAD, DT, Z_REC = 40.0, 2.0, float(norm.isf(2.0**-20))
EVES = {"kuat": lambda x: sg_res(x, 11), "lemah": lambda x: poly_res(x, 1)}

SCHEMES = {"hard1": (1, hv_hard), "soft1": (1, lambda r: hv_soft(r, 1)),
           "soft2": (2, lambda r: hv_soft(r, 2)), "soft3": (3, lambda r: hv_soft(r, 3))}

def ell(n, r, ratio, scheme):
    m, f = SCHEMES[scheme]; ne = ratio * n; H, V = f(r_lower(r, ne))
    return ne * (m - H) - math.sqrt(ne * V) * Z_REC - OVERHEAD

def nstar(r, ratio, scheme):
    return smallest_n(lambda n: ell(n, r, ratio, scheme) >= 0) if r > 0 else None

# self-check: nilai yang sudah diketahui dari uji 04 dan sifat dasar
assert abs((1 - hv_soft(0.9, 1)[0]) - 0.55002) < 1e-4
_p = math.acos(0.6) / math.pi
assert abs(hv_hard(0.6)[0] - h2(_p)) < 1e-12 and hv_hard(0.6)[1] > 0
assert hv_soft(0.0, 3) == (3.0, 0.0)
assert ell(10**5, 0.9, 1.0, "soft3") > ell(10**5, 0.9, 1.0, "hard1") > 0

rows = []
for s in load_sessions(DATA):
    for eve, fn in EVES.items():
        rA, rB = fn(s["A"]), fn(s["B"]); n = len(rA)
        r = float(np.corrcoef(rA, rB)[0, 1]); ra, rb = acf(rA, 1), acf(rB, 1)
        ratio = min(1.0, max(3.0 / n, (1 - ra*rb) / (1 + ra*rb)))
        row = dict(scenario=s["sc"], eve=eve, n=n, r_res=r, n_eff=ratio * n, speed_kmh=s["v"])
        for k in SCHEMES:
            ns = nstar(r, ratio, k); row[f"nstar_{k}"] = ns if ns is not None else "inf"
        h, s3 = row["nstar_hard1"], row["nstar_soft3"]
        hi = math.inf if h == "inf" else h; si = math.inf if s3 == "inf" else s3
        row["kelas"] = ("cukup keduanya" if hi <= 10 * n else "sweet spot" if si <= 10 * n else "tidak layak")
        rows.append(row)
write_csv(OUT / "finite_length.csv", rows)

def nn(v): return math.inf if v == "inf" else float(v)
S = [r for r in rows if r["eve"] == "kuat"]; Wk = [r for r in rows if r["eve"] == "lemah"]
def med_ratio(R): return float(np.median([nn(r["nstar_hard1"]) / nn(r["nstar_soft3"]) for r in R if not math.isinf(nn(r["nstar_soft3"]))]))
def med_n(R, k): return float(np.median([nn(r[f"nstar_{k}"]) for r in R]))
q = med_ratio(S)
dec = "SOFT BERTAHAN PADA PANJANG HINGGA" if q >= 1.5 else "KEUNGGULAN SOFT HILANG" if q < 1.2 else "TIDAK KONKLUSIF"

# peta sweet spot: n*(r) dengan n_eff = n
grid = np.round(np.arange(0.30, 0.951, 0.05), 2)
curve = [dict(r=float(g), **{f"nstar_{k}": (nstar(float(g), 1.0, k) or "inf") for k in ("hard1", "soft3")}) for g in grid]
for c in curve:
    for k in ("hard1", "soft3"):
        c[f"menit_{k}"] = "inf" if c[f"nstar_{k}"] == "inf" else round(c[f"nstar_{k}"] * DT / 60, 1)
write_csv(OUT / "sweet_spot_curve.csv", curve)

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(grid, [nn(c["nstar_hard1"]) for c in curve], "k--", label="n* hard 1 bit")
ax.plot(grid, [nn(c["nstar_soft3"]) for c in curve], "C2-", label="n* soft 3 bit")
ax.fill_between(grid, [nn(c["nstar_soft3"]) for c in curve], [nn(c["nstar_hard1"]) for c in curve], color="C2", alpha=0.15, label="hanya soft yang cukup")
col = {"cukup keduanya": "C0", "sweet spot": "C2", "tidak layak": "C3"}
for r in S:
    ax.scatter(max(r["r_res"], 0.3), r["n"], color=col[r["kelas"]], s=22, zorder=3)
    ax.annotate(r["scenario"], (max(r["r_res"], 0.3), r["n"]), fontsize=6, xytext=(2, 2), textcoords="offset points")
ax.set_yscale("log"); ax.set_xlabel("r residu (Eve kuat, savgol 11)"); ax.set_ylabel("jumlah sampel")
sec = ax.secondary_yaxis("right", functions=(lambda n: n * DT / 60, lambda t: t * 60 / DT)); sec.set_ylabel("menit pada interval 2 s")
ax.legend(fontsize=7, loc="upper right"); ax.set_title("Peta sweet spot: titik = sesi (n terukur); kurva = n* yang dibutuhkan", fontsize=9)
fig.tight_layout(); fig.savefig(OUT / "sweet_spot.png", dpi=150); plt.close(fig)

cnt = {k: sum(r["kelas"] == k for r in S) for k in col}
names = {k: ", ".join(r["scenario"] for r in S if r["kelas"] == k) or "-" for k in col}
ctab = "\n".join(f"| {c['r']:.2f} | {c['nstar_hard1']} | {c['menit_hard1']} | {c['nstar_soft3']} | {c['menit_soft3']} |" for c in curve)
per = "\n".join(f"| {r['scenario']} | {r['n']} | {r['r_res']:.2f} | {r['nstar_hard1']} | {r['nstar_soft1']} | {r['nstar_soft2']} | {r['nstar_soft3']} | {r['kelas']} |" for r in S)
txt = f"""# Ringkasan n* panjang blok hingga dan peta sweet spot

Dibuat otomatis oleh `algoritmabaru/eksperimen/finite_length.py`. Aturan dikunci di `PRAREG.md`. eps_rec = eps_PA = 2^-20 (z_rec = {Z_REC:.2f}), overhead 40 bit, r pada batas bawah 99%.

| Kelas Eve | median n* hard 1 | soft 1 | soft 2 | soft 3 | median n*_hard / n*_soft3 |
|---|---|---|---|---|---|
| Eve kuat (savgol 11) | {med_n(S, 'hard1'):.0f} | {med_n(S, 'soft1'):.0f} | {med_n(S, 'soft2'):.0f} | {med_n(S, 'soft3'):.0f} | {q:.2f} |
| Eve lemah (poly 1) | {med_n(Wk, 'hard1'):.0f} | {med_n(Wk, 'soft1'):.0f} | {med_n(Wk, 'soft2'):.0f} | {med_n(Wk, 'soft3'):.0f} | {med_ratio(Wk):.2f} |

**Keputusan (Eve kuat): {dec}**

Aturan: bertahan jika median rasio >= 1,5; hilang jika < 1,2; selain itu tidak konklusif.

## Kelas sesi (Eve kuat; ambang 10 x n)

- Cukup untuk keduanya: {cnt['cukup keduanya']} ({names['cukup keduanya']})
- Sweet spot (hanya soft 3 bit cukup): {cnt['sweet spot']} ({names['sweet spot']})
- Tidak layak: {cnt['tidak layak']} ({names['tidak layak']})

## Kurva sweet spot (n_eff = n, interval 2 s)

| r | n* hard 1 | menit | n* soft 3 | menit |
|---|---|---|---|---|
{ctab}

## Per sesi (Eve kuat)

| Sesi | n | r | n* hard 1 | n* soft 1 | n* soft 2 | n* soft 3 | kelas |
|---|---|---|---|---|---|---|---|
{per}

File: `finite_length.csv`, `sweet_spot_curve.csv`, `sweet_spot.png`.

Keterbatasan: pendekatan normal orde kedua, bukan kode nyata; model Gaussian dan n_eff; Eve hanya tahu komponen yang dibuang detrender.
"""
(OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
print(f"Eve kuat: hard {med_n(S, 'hard1'):.0f}, soft3 {med_n(S, 'soft3'):.0f}, rasio {q:.2f} -> {dec}; kelas {cnt}")
