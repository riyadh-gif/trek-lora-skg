# Komponen 5 versi baru: pengurangan kebocoran Eve geometri, diuji pada data sintetis yang benar-benar bocor.
# Aturan dikunci di hasil/08_kebocoran_geometri/PRAREG.md sebelum script ini ditulis.
# Usage: py -3.14 -I kebocoran_geometri.py <output dir>
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import i_soft, write_csv
from geometri import res, passby_reg, grids, fit_single, fit_double, rowcorr

sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
TRIALS, NS, CONDS, TOL = 200, (19, 28, 35, 84), ("H0", "H1a", "H1b", "H2", "H3"), 0.05
rng = np.random.default_rng(20261214)

def trend(n, cond):
    t = np.arange(1.0, n + 1); T = np.zeros(n)
    if cond in ("H1a", "H1b", "H3"): t0 = rng.uniform(0.25 * n, 0.75 * n)
    if cond == "H1a": T = 4 * passby_reg(t, np.array([t0]), np.array([0.5]))[0]
    if cond == "H1b": T = 4 * passby_reg(t, np.array([t0]), np.array([1.0]))[0]
    if cond == "H2":
        c = np.array([0.3 * n, 0.7 * n]) + rng.uniform(-0.05 * n, 0.05 * n, 2)
        T = 3 * passby_reg(t, c, np.array([0.7, 0.7])).sum(0)
    if cond == "H3": T = 25 * np.exp(-(t - t0)**2 / (2 * 1.5**2))
    return t, T

def shared(n):
    s = np.zeros(n); e = rng.normal(0, 4 * np.sqrt(1 - 0.09), n)
    for i in range(n): s[i] = (0.3 * s[i-1] if i else 0) + e[i]
    return s

def i3(r): return i_soft(max(min(r, 0.999), 0.0), 3)

def run(n, cond, G):
    t, T = trend(n, cond); S = shared(n)
    A = -90 + T + S + rng.normal(0, 2, n); B = -90 + T + S + rng.normal(0, 2, n)
    RA, RB, RT = res(A[None]), res(B[None]), res(T[None])
    r_ab = float(rowcorr(RA, RB)[0])
    r_true = 0.0 if np.std(RT) < 1e-9 else float(max(abs(rowcorr(RT, RA)[0]), abs(rowcorr(RT, RB)[0])))
    y = (A + B) / 2; yc = (y - y.mean())[None]
    r_g = 0.0
    for F in (fit_single(G[0], yc), fit_double(*G[1:], yc)):
        RF = res(F)
        if np.std(RF) > 1e-9: r_g = max(r_g, abs(rowcorr(RF, RA)[0]), abs(rowcorr(RF, RB)[0]))
    RBr = i3(r_ab)
    return dict(n=n, kondisi=cond, r_ab=r_ab, r_true=r_true, r_g=float(r_g), R_B=RBr,
                R_net_true=RBr - i3(r_true), R_net_est=RBr - i3(r_g))

# self-check: H0 tanpa kebocoran, H1a benar-benar bocor (cek awal sebelum uji, bukan keputusan)
_G = grids(np.arange(1.0, 29))
assert run(28, "H0", _G)["r_true"] == 0.0
assert np.median([run(28, "H1a", _G)["r_true"] for _ in range(20)]) > 0.3

rows = []
for n in NS:
    G = grids(np.arange(1.0, n + 1))
    for cond in CONDS:
        rows += [run(n, cond, G) for _ in range(TRIALS)]
    print(f"n={n} selesai", flush=True)
write_csv(OUT / "kebocoran_trial.csv", rows)

cell = {}
for n in NS:
    for cond in CONDS:
        R = [r for r in rows if r["n"] == n and r["kondisi"] == cond]
        med_true = float(np.median([r["r_true"] for r in R]))
        cell[(n, cond)] = dict(n=n, kondisi=cond, med_r_ab=float(np.median([r["r_ab"] for r in R])), med_r_true=med_true,
                               med_r_g=float(np.median([r["r_g"] for r in R])),
                               prop_aman=float(np.mean([r["r_g"] >= r["r_true"] - TOL for r in R])),
                               valid=(cond == "H0") or med_true >= 0.4,
                               retensi_est=float(np.median([r["R_net_est"] / r["R_B"] for r in R if r["R_B"] > 0])),
                               retensi_true=float(np.median([r["R_net_true"] / r["R_B"] for r in R if r["R_B"] > 0])))
write_csv(OUT / "kebocoran_sel.csv", list(cell.values()))

valid_in = [c for c in cell.values() if c["kondisi"] in ("H1a", "H1b", "H2") and c["valid"]]
aman = bool(valid_in) and all(c["prop_aman"] >= 0.90 for c in valid_in)
biaya = all(cell[(n, "H0")]["retensi_est"] >= 0.7 for n in (28, 35, 84))
dec = "KOMPONEN 5 VALID" if aman and biaya else "TIDAK AMAN" if not aman else "AMAN TAPI MAHAL"
h3 = [c for c in cell.values() if c["kondisi"] == "H3" and c["valid"]]
h3_dec = ("tidak ada sel H3 valid" if not h3 else "aman di luar keluarga" if all(c["prop_aman"] >= 0.90 for c in h3)
          else "tidak aman di luar keluarga")

fig, axs = plt.subplots(1, 4, figsize=(13, 3.4), sharex=True, sharey=True)
for ax, cond in zip(axs, ("H1a", "H1b", "H2", "H3")):
    R = [r for r in rows if r["kondisi"] == cond]
    for n, m in zip(NS, ("o", "s", "^", "D")):
        ax.scatter([r["r_true"] for r in R if r["n"] == n], [r["r_g"] for r in R if r["n"] == n], s=5, marker=m, alpha=0.4, label=f"n={n}")
    ax.plot([0, 1], [0, 1], "k-", lw=0.8); ax.plot([0, 1], [-TOL, 1 - TOL], "k:", lw=0.8)
    ax.set_title(cond, fontsize=9); ax.set_xlabel("r_true (Eve oracle)")
axs[0].set_ylabel("r_G (estimasi)"); axs[0].legend(fontsize=6, markerscale=2)
fig.suptitle(f"Aman jika titik di atas garis putus (r_G >= r_true - {TOL}); keputusan: {dec}", fontsize=9)
fig.tight_layout(); fig.savefig(OUT / "kebocoran.png", dpi=150); plt.close(fig)

tab = "\n".join(f"| {c['n']} | {c['kondisi']} | {c['med_r_ab']:.2f} | {c['med_r_true']:.2f} | {c['med_r_g']:.2f} | {c['prop_aman']:.3f} | {'ya' if c['valid'] else 'TIDAK'} | {c['retensi_true']:.2f} | {c['retensi_est']:.2f} |" for c in cell.values())
txt = f"""# Ringkasan pengurangan kebocoran Eve geometri

Dibuat otomatis oleh `algoritmabaru/eksperimen/kebocoran_geometri.py`. Aturan dikunci di `PRAREG.md`. {TRIALS} sesi sintetis per sel.

| n | kondisi | r_AB | r_true (oracle) | r_G (estimasi) | proporsi r_G >= r_true - {TOL} | sel valid | retensi laju sebenarnya | retensi laju estimasi |
|---|---|---|---|---|---|---|---|---|
{tab}

Retensi = median R_net / R_B.

**Keputusan: {dec}**

- Aman dalam keluarga (H1a, H1b, H2 valid, proporsi >= 0,90): {'ya' if aman else 'tidak'}.
- Biaya wajar (H0, retensi estimasi >= 0,7 untuk n >= 28): {'ya' if biaya else 'tidak'}.
- Di luar keluarga (H3): {h3_dec}.

File: `kebocoran_trial.csv`, `kebocoran_sel.csv`, `kebocoran.png`.

Keterbatasan: laju orde pertama; Eve oracle hanya tahu T (tidak memakai rekaman Eve); keacakan bersama Gaussian AR(1); keluarga geometri dua bentuk.
"""
(OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
print(dec, "| H3:", h3_dec)
