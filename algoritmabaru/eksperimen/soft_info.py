# Skema soft information (Alice kuantisasi m bit, Bob pakai residu kontinu) vs hard 1 bit vs ceiling, model Gaussian.
# Aturan dikunci di hasil/04_soft_info/PRAREG.md sebelum script ini ditulis.
# Usage: py -3.14 -I soft_info.py <dataset dir> <output dir>
import math, sys
from pathlib import Path
import numpy as np
from scipy import stats
from scipy.stats import norm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import acf, bits, h2, i_gauss, r_lower, smallest_n, sg_res, poly_res, load_sessions, write_csv

sys.stdout.reconfigure(encoding="utf-8")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
OVERHEAD, DT = 40.0, 2.0
EVES = {"kuat": ("savgol", 11, lambda x: sg_res(x, 11)), "lemah": ("poly", 1, lambda x: poly_res(x, 1))}
Y = np.linspace(-8, 8, 4001); W = norm.pdf(Y); W /= W.sum()

def i_hard(r): return 0.0 if r <= 0 else 1 - h2(math.acos(min(r, 1.0)) / math.pi)

def i_soft(r, m):
    # I(Q_m; Y) untuk Alice: 2^m bin equiprobable, Bob: residu kontinu Y; X | Y ~ N(rY, 1 - r^2)
    if r <= 0: return 0.0
    r = min(r, 0.999999); s = math.sqrt(1 - r*r)
    t = norm.ppf(np.linspace(0, 1, 2**m + 1))  # -inf ... inf
    P = np.diff(norm.cdf((t[None, :] - r * Y[:, None]) / s), axis=1)
    H = -np.sum(np.where(P > 0, P * np.log2(np.where(P > 0, P, 1)), 0), axis=1)
    return m - float(np.sum(W * H))

SCHEMES = {"hard1": i_hard, "soft1": lambda r: i_soft(r, 1), "soft2": lambda r: i_soft(r, 2),
           "soft3": lambda r: i_soft(r, 3), "ceil": i_gauss}

# self-check: urutan laju dan batas
for rr in (0.3, 0.7, 0.95):
    v = [SCHEMES[k](rr) for k in ("hard1", "soft1", "soft2", "soft3", "ceil")]
    assert all(a <= b + 1e-6 for a, b in zip(v, v[1:])), (rr, v)
assert all(abs(f(0.0)) < 1e-9 for f in SCHEMES.values())
assert 0.99 < i_soft(0.999999, 1) < 1.0  # mendekati 1 perlahan (0,9985 pada grid 64001)

rows = []
for s in load_sessions(DATA):
    for eve, (fam, par, fn) in EVES.items():
        rA, rB = fn(s["A"]), fn(s["B"]); n = len(rA)
        r = float(np.corrcoef(rA, rB)[0, 1]); ra, rb = acf(rA, 1), acf(rB, 1)
        ratio = min(1.0, max(3.0 / n, (1 - ra*rb) / (1 + ra*rb)))
        row = dict(scenario=s["sc"], eve=eve, detrender=f"{fam} {par}", n=n, r_res=r, n_eff=ratio * n,
                   kdr_emp=float(np.mean(bits(rA) != bits(rB))), kdr_gauss=math.acos(max(-1, min(1, r))) / math.pi)
        for k, f in SCHEMES.items():
            row[f"I_{k}"] = f(r)
            ns = smallest_n(lambda m: ratio * m * f(r_lower(r, ratio * m)) >= OVERHEAD) if r > 0 else None
            row[f"nstar_{k}"] = ns if ns is not None else "inf"
        rows.append(row)
write_csv(OUT / "soft_info.csv", rows)

def nn(v): return math.inf if v == "inf" else float(v)
def soft_best(r): return min(nn(r["nstar_soft1"]), nn(r["nstar_soft2"]), nn(r["nstar_soft3"]))

def summary(eve):
    R = [r for r in rows if r["eve"] == eve]
    use = [r for r in R if not math.isinf(soft_best(r))]
    q_ceil = [soft_best(r) / nn(r["nstar_ceil"]) for r in use]
    q_hard = [nn(r["nstar_hard1"]) / soft_best(r) for r in use]
    best_m = [min((1, 2, 3), key=lambda m: nn(r[f"nstar_soft{m}"])) for r in use]
    return dict(R=R, n_use=len(use), q_ceil=float(np.median(q_ceil)), q_hard=float(np.median(q_hard)),
                pos=sum(soft_best(r) <= r["n"] for r in R), best_m=best_m,
                kdr_mae=float(np.median([abs(r["kdr_emp"] - r["kdr_gauss"]) for r in R])),
                kdr_rho=float(stats.spearmanr([r["kdr_emp"] for r in R], [r["kdr_gauss"] for r in R])[0]),
                med={k: float(np.median([nn(r[f"nstar_{k}"]) for r in R])) for k in SCHEMES})

S, Wk = summary("kuat"), summary("lemah")
if S["q_ceil"] <= 1.5 and S["q_hard"] >= 2: dec = "SOFT INFORMATION MENUTUP SELISIH"
elif S["q_hard"] < 1.3: dec = "TIDAK SEPADAN"
else: dec = "TIDAK KONKLUSIF"

fig, axs = plt.subplots(1, 2, figsize=(10, 4))
rs = np.linspace(0.01, 0.99, 99)
for k, st in (("hard1", "k--"), ("soft1", "C0-"), ("soft2", "C1-"), ("soft3", "C2-"), ("ceil", "r:")):
    axs[0].plot(rs, [SCHEMES[k](x) for x in rs], st, label=k)
axs[0].set_xlabel("r residu"); axs[0].set_ylabel("bit per sampel"); axs[0].set_ylim(0, 2); axs[0].legend(fontsize=7)
axs[0].set_title("Laju per sampel (model Gaussian)", fontsize=9)
xs = [r["kdr_gauss"] for r in S["R"] + Wk["R"]]; ys = [r["kdr_emp"] for r in S["R"] + Wk["R"]]
axs[1].scatter(xs, ys, s=14); axs[1].plot([0, 0.5], [0, 0.5], "k--", lw=0.8)
axs[1].set_xlabel("KDR prediksi arccos(r)/pi"); axs[1].set_ylabel("KDR empiris")
axs[1].set_title("Validasi model (22 sesi x 2 kelas Eve)", fontsize=9)
fig.tight_layout(); fig.savefig(OUT / "soft_info.png", dpi=150); plt.close(fig)

def fmt_n(v): return "tak hingga" if math.isinf(v) else f"{v:.0f}"
def line(lab, sm):
    return (f"| {lab} | " + " | ".join(fmt_n(sm["med"][k]) for k in ("hard1", "soft1", "soft2", "soft3", "ceil"))
            + f" | {sm['q_ceil']:.2f} | {sm['q_hard']:.2f} | {sm['pos']} |")
per = "\n".join(
    f"| {r['scenario']} | {r['n']} | {r['r_res']:.2f} | {r['n_eff']:.1f} | " + " | ".join(str(r[f'nstar_{k}']) for k in ('hard1', 'soft1', 'soft2', 'soft3', 'ceil')) + " |"
    for r in S["R"])
mc = {m: S["best_m"].count(m) for m in (1, 2, 3)}
txt = f"""# Ringkasan soft information vs 1 bit vs ceiling

Dibuat otomatis oleh `algoritmabaru/eksperimen/soft_info.py`. Aturan dikunci di `PRAREG.md` sebelum script ditulis. Semua skema dihitung pada batas bawah r 99% (Fisher z, n_eff), overhead 40 bit.

## Median n* (22 sesi)

| Kelas Eve | hard 1 bit | soft 1 bit | soft 2 bit | soft 3 bit | ceiling | median n*_soft / n*_ceil | median n*_hard / n*_soft | sesi n*_soft <= n |
|---|---|---|---|---|---|---|---|---|
{line("Eve kuat (savgol 11)", S)}
{line("Eve lemah (poly 1)", Wk)}

Sesi dalam rasio (Eve kuat): {S['n_use']}. m terbaik per sesi (Eve kuat): 1 bit {mc[1]}, 2 bit {mc[2]}, 3 bit {mc[3]}.

**Keputusan (Eve kuat): {dec}**

Aturan: menutup selisih jika median n*_soft / n*_ceil <= 1,5 dan median n*_hard / n*_soft >= 2; tidak sepadan jika median n*_hard / n*_soft < 1,3; selain itu tidak konklusif.

## Validasi model (deskriptif)

KDR empiris vs prediksi Gaussian arccos(r)/pi: median selisih absolut {S['kdr_mae']:.3f} (Eve kuat), {Wk['kdr_mae']:.3f} (Eve lemah); Spearman {S['kdr_rho']:.2f} dan {Wk['kdr_rho']:.2f}.

## Per sesi, Eve kuat

| Sesi | n | r | n_eff | n* hard 1 | n* soft 1 | n* soft 2 | n* soft 3 | n* ceiling |
|---|---|---|---|---|---|---|---|---|
{per}

File: `soft_info.csv`, `soft_info.png`.

Keterbatasan: laju yang bisa dicapai di bawah model Gaussian, bukan kode rekonsiliasi nyata; penalti panjang blok hingga belum dihitung; Eve hanya tahu komponen yang dibuang detrender.
"""
(OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
print(f"Eve kuat: med n* hard {S['med']['hard1']}, soft1 {S['med']['soft1']}, soft2 {S['med']['soft2']}, soft3 {S['med']['soft3']}, ceil {S['med']['ceil']}; q_ceil {S['q_ceil']:.2f}, q_hard {S['q_hard']:.2f} -> {dec}")
print(f"validasi KDR: MAE {S['kdr_mae']:.3f}/{Wk['kdr_mae']:.3f}, rho {S['kdr_rho']:.2f}/{Wk['kdr_rho']:.2f}; best m {mc}")
