# Uji pembunuh 1 (subsampling 2/4/6 s) dan 2 (tren dipilih LOSO + kurva trade-off).
# Aturan keputusan dikunci di plan sebelum hasil keluar; lihat RINGKASAN.md hasil.
# Usage: py -3.14 -I uji_pembunuh.py <dataset dir> <output dir>
import math, sys
from pathlib import Path
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import acf, evaluate, poly_res, CONFIGS, load_sessions, write_csv

sys.stdout.reconfigure(encoding="utf-8")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
MIN_N = 8  # sesi dengan n_k < MIN_N dikeluarkan dari agregat uji 1
sessions = load_sessions(DATA)

# ================= Uji 1: subsampling =================
u1 = []
for s in sessions:
    rA, rB = poly_res(s["A"], 1), poly_res(s["B"], 1)
    rho_full = {k: (acf(rA, k) + acf(rB, k)) / 2 for k in (1, 2, 3)}
    for k in (1, 2, 3):
        ph = []
        for phase in range(k):
            a, b = s["A"][phase::k], s["B"][phase::k]
            if len(a) >= 4: ph.append(evaluate(poly_res(a, 1), poly_res(b, 1)))
        n_min = min(p["n"] for p in ph)
        avg = {key: float(np.mean([p[key] for p in ph])) for key in ph[0]}
        u1.append(dict(scenario=s["sc"], link=s["link"], mobility=s["mob"], speed_kmh=s["v"], k=k, dt_s=2*k,
                       n_min=n_min, included=n_min >= MIN_N, phases=len(ph),
                       rho_full_lag=rho_full[k], pred_exp=rho_full[1]**k, pred_gauss=rho_full[1]**(k*k),
                       **{f"sub_{key}": avg[key] for key in ("n", "r_res", "kdr", "kdr_up", "rho1", "hmin", "margin", "h_tot")}))
write_csv(OUT / "uji1_subsampling.csv", u1)

by = {(r["scenario"], r["k"]): r for r in u1}
R_list = [by[(s["sc"], 1)]["sub_h_tot"] / by[(s["sc"], 3)]["sub_h_tot"]
          for s in sessions if by[(s["sc"], 3)]["included"] and by[(s["sc"], 3)]["sub_h_tot"] > 0]
med_R = float(np.median(R_list))
n_rho_down = sum(by[(s["sc"], 3)]["rho_full_lag"] < by[(s["sc"], 1)]["rho_full_lag"] for s in sessions)
mae = {m: float(np.mean([abs(by[(s["sc"], k)]["rho_full_lag"] - by[(s["sc"], k)][m]) for s in sessions for k in (2, 3)]))
       for m in ("pred_exp", "pred_gauss")}
dr = [by[(s["sc"], 3)]["sub_r_res"] - by[(s["sc"], 1)]["sub_r_res"] for s in sessions if by[(s["sc"], 3)]["included"]]
if med_R < 1.5 and n_rho_down >= 16: dec1 = "DIDUKUNG"
elif med_R > 2.5: dec1 = "GUGUR"
else: dec1 = "TIDAK KONKLUSIF"

fig, ax = plt.subplots(figsize=(6, 4))
for s in sessions:
    ax.plot([2, 4, 6], [by[(s["sc"], k)]["rho_full_lag"] for k in (1, 2, 3)], color="0.7", lw=0.8)
med = [float(np.median([by[(s["sc"], k)]["rho_full_lag"] for s in sessions])) for k in (1, 2, 3)]
ax.plot([2, 4, 6], med, "k-o", lw=2, label="median terukur")
ax.plot([2, 4, 6], [med[0]**k for k in (1, 2, 3)], "b--", label="model eksponensial rho1^k")
ax.plot([2, 4, 6], [med[0]**(k*k) for k in (1, 2, 3)], "r:", label="model Gaussian rho1^(k^2)")
ax.set_xlabel("interval sampel (s)"); ax.set_ylabel("autokorelasi residu"); ax.set_xticks([2, 4, 6])
ax.legend(fontsize=8); ax.set_title("Uji 1: autokorelasi residu vs interval (22 sesi)", fontsize=10)
fig.tight_layout(); fig.savefig(OUT / "uji1_rho_vs_lag.png", dpi=150); plt.close(fig)

# ================= Uji 2: sweep + LOSO =================
sweep = []
for s in sessions:
    for fam, par, fn, _ in CONFIGS:
        e = evaluate(fn(s["A"]), fn(s["B"]))
        sweep.append(dict(scenario=s["sc"], link=s["link"], mobility=s["mob"], family=fam, param=par, **e))
write_csv(OUT / "uji2_sweep.csv", sweep)

rho_s, p_s = stats.spearmanr([r["r_res"] for r in sweep], [r["rho1"] for r in sweep])
fast_counts = {(fam, par): sum(1 for r in sweep if r["family"] == fam and r["param"] == par and r["r_res"] >= 0.7 and r["rho1"] <= 0.3)
               for fam, par, _, _ in CONFIGS}
max_fast = max(fast_counts.values()); max_fast_cfg = max(fast_counts, key=fast_counts.get)

idx = {(r["scenario"], r["family"], r["param"]): r for r in sweep}
loso = []
for s in sessions:
    others = [o["sc"] for o in sessions if o["sc"] != s["sc"]]
    best = max(CONFIGS, key=lambda c: np.mean([idx[(o, c[0], c[1])]["margin"] for o in others]))
    e = idx[(s["sc"], best[0], best[1])]; lin = idx[(s["sc"], "poly", 1)]
    loso.append(dict(scenario=s["sc"], link=s["link"], mobility=s["mob"], chosen_family=best[0], chosen_param=best[1],
                     n=e["n"], r_res=e["r_res"], rho1=e["rho1"], kdr=e["kdr"], kdr_up=e["kdr_up"], hmin=e["hmin"],
                     margin=e["margin"], margin_linear=lin["margin"], margin_gain=e["margin"] - lin["margin"]))
write_csv(OUT / "uji2_loso.csv", loso)
n_loso_pos = sum(r["margin"] > 0 for r in loso)
chosen = sorted({(r["chosen_family"], r["chosen_param"]) for r in loso}, key=str)
if max_fast >= 6: dec2 = "GUGUR"
elif rho_s >= 0.5 and n_loso_pos == 0: dec2 = "DIDUKUNG"
else: dec2 = "TIDAK KONKLUSIF"

fig, ax = plt.subplots(figsize=(6, 4.5))
for fam, col in zip(("poly", "movavg", "savgol", "kalman", "dct_hp"), ("C0", "C1", "C2", "C3", "C4")):
    pts = [(r["rho1"], r["r_res"]) for r in sweep if r["family"] == fam]
    ax.scatter(*zip(*pts), s=10, alpha=0.6, color=col, label=fam)
ax.axhline(0.7, color="k", lw=0.6, ls="--"); ax.axvline(0.3, color="k", lw=0.6, ls="--")
ax.text(0.02, 0.72, "zona gugur:\nr_res>=0,7, rho1<=0,3", fontsize=7)
ax.set_xlabel("autokorelasi residu rho1 (2 s)"); ax.set_ylabel("resiprositas residu r(A,B)")
ax.legend(fontsize=7); ax.set_title(f"Uji 2: trade-off, Spearman = {rho_s:.2f}", fontsize=10)
fig.tight_layout(); fig.savefig(OUT / "uji2_tradeoff.png", dpi=150); plt.close(fig)

# ================= ringkasan =================
excl = [s["sc"] for s in sessions if not by[(s["sc"], 3)]["included"]]
lines = f"""# Ringkasan uji pembunuh 1 dan 2

Dibuat otomatis oleh `algoritmabaru/eksperimen/uji_pembunuh.py` dari `algoritmabaru/dataset` (22 sesi [8]). Aturan keputusan dikunci di plan sebelum script dijalankan.

## Uji 1: subsampling 2 / 4 / 6 s

- Rasio entropi total R = H_tot(2 s) / H_tot(6 s): median **{med_R:.2f}** dari {len(R_list)} sesi (dikeluarkan karena n < {MIN_N} pada 6 s: {", ".join(excl) or "tidak ada"}). Hipotesis kita memprediksi R mendekati 1; sampel independen memprediksi R mendekati 3.
- Autokorelasi residu turun dari 2 s ke 6 s di **{n_rho_down} dari 22** sesi. Median: {med[0]:.2f} (2 s), {med[1]:.2f} (4 s), {med[2]:.2f} (6 s).
- Galat rata-rata model (lag 4 s dan 6 s): eksponensial {mae["pred_exp"]:.3f}, Gaussian {mae["pred_gauss"]:.3f}.
- Perubahan resiprositas residu dari 2 s ke 6 s: median {float(np.median(dr)):+.3f}.
- Aturan: didukung jika median R < 1,5 dan rho turun di >= 16 sesi; gugur jika median R > 2,5.
- **Keputusan uji 1: {dec1}**

## Uji 2: tren LOSO dan kurva trade-off

- {len(CONFIGS)} konfigurasi tren (polinomial, moving average, Savitzky-Golay, Kalman local-level, DCT high-pass) x 22 sesi = {len(sweep)} baris.
- Spearman antara r_res dan rho1 di seluruh sweep: **{rho_s:.2f}** (p = {p_s:.1e}).
- Jumlah sesi maksimum dengan r_res >= 0,7 dan rho1 <= 0,3 pada satu konfigurasi: **{max_fast}** ({max_fast_cfg[0]} {max_fast_cfg[1]}).
- LOSO: konfigurasi yang terpilih: {", ".join(f"{a} {b}" for a, b in chosen)}. Sesi dengan margin LOSO positif (batas KDR Clopper-Pearson 99%): **{n_loso_pos} dari 22**. Median margin LOSO {float(np.median([r["margin"] for r in loso])):+.2f}, median perbaikan terhadap tren linear tetap {float(np.median([r["margin_gain"] for r in loso])):+.2f}.
- Aturan: gugur jika ada konfigurasi dengan >= 6 sesi di zona r_res >= 0,7 dan rho1 <= 0,3; didukung jika Spearman >= 0,5 dan tidak ada margin LOSO positif.
- **Keputusan uji 2: {dec2}**

## File

- `uji1_subsampling.csv`, `uji1_rho_vs_lag.png`
- `uji2_sweep.csv`, `uji2_loso.csv`, `uji2_tradeoff.png`

## Keterbatasan

- Kuantisasi 1 bit dan Hmin dari model AR(1) Gaussian adalah model orde pertama, bukan estimator final.
- Laju lebih cepat dari 2 s tidak bisa diuji; subsampling hanya ke arah lambat dan memperpendek n.
- Baris dengan paket hilang dibuang sebelum subsampling, sehingga jarak waktu di sesi E, F, I sedikit tidak seragam.
- Tren waktu bukan path loss log-jarak (tidak ada GPS).
- Kalman local-level diterapkan pada RSSI skalar yang dinormalisasi, berbeda dari CSI mMIMO di Kalman 2023.
- Ambang aturan keputusan adalah penilaian yang dipilih sebelum melihat hasil, bukan turunan teori.
"""
(OUT / "RINGKASAN.md").write_text(lines, encoding="utf-8")
print(f"Uji 1: median R = {med_R:.2f}, rho turun di {n_rho_down}/22 -> {dec1}")
print(f"Uji 2: Spearman = {rho_s:.2f}, max zona cepat = {max_fast}, margin LOSO positif = {n_loso_pos}/22 -> {dec2}")
