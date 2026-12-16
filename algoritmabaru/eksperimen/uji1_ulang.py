# Uji 1 ulang: pengaruh laju probing (2/4/6 s) dengan detrender dipilih LOSO per laju.
# Aturan keputusan dikunci di hasil/02_uji1_ulang/PRAREG.md sebelum script ini ditulis.
# Usage: py -3.14 -I uji1_ulang.py <dataset dir> <output dir>
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import evaluate, CONFIGS, load_sessions, write_csv

sys.stdout.reconfigure(encoding="utf-8")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
MIN_N, KS = 8, (1, 2, 3)
sessions = load_sessions(DATA)

def phases(x, k): return [x[p::k] for p in range(k)]

n_min = {(s["sc"], k): min(len(a) for a in phases(s["A"], k)) for s in sessions for k in KS}
inc = [s for s in sessions if n_min[(s["sc"], 3)] >= MIN_N]
excl = [s["sc"] for s in sessions if s not in inc]

# metrik per (sesi, k, konfigurasi), dirata-rata antar fase
res = {}
valid_cfg = {}
for k in KS:
    nmin_k = min(n_min[(s["sc"], k)] for s in inc)
    valid_cfg[k] = [c for c in CONFIGS if c[3] <= nmin_k]
    for s in inc:
        for fam, par, fn, _ in valid_cfg[k]:
            ph = []
            for a, b in zip(phases(s["A"], k), phases(s["B"], k)):
                e = evaluate(fn(a), fn(b)); e["net"] = e["n"] * e["margin"]; ph.append(e)
            res[(s["sc"], k, fam, par)] = {key: float(np.mean([p[key] for p in ph])) for key in ph[0]}

rows = []
for k in KS:
    for s in inc:
        others = [o["sc"] for o in inc if o["sc"] != s["sc"]]
        best = max(valid_cfg[k], key=lambda c: np.mean([res[(o, k, c[0], c[1])]["margin"] for o in others]))
        e = res[(s["sc"], k, best[0], best[1])]
        rows.append(dict(scenario=s["sc"], link=s["link"], mobility=s["mob"], speed_kmh=s["v"], k=k, dt_s=2*k,
                         n_configs=len(valid_cfg[k]), chosen_family=best[0], chosen_param=best[1], **e))
write_csv(OUT / "uji1_ulang.csv", rows)

by = {(r["scenario"], r["k"]): r for r in rows}
R = {s["sc"]: by[(s["sc"], 1)]["h_tot"] / by[(s["sc"], 3)]["h_tot"] for s in inc}
med_R = float(np.median(list(R.values())))
dec = ("LAJU PROBING TIDAK BERPENGARUH" if med_R < 1.5 else
       "LAJU PROBING BERPENGARUH" if med_R > 2.5 else "TIDAK KONKLUSIF")

def med(k, key): return float(np.median([by[(s["sc"], k)][key] for s in inc]))
def npos(k): return sum(by[(s["sc"], k)]["net"] > 0 for s in inc)
chosen = {k: sorted({(by[(s["sc"], k)]["chosen_family"], by[(s["sc"], k)]["chosen_param"]) for s in inc}, key=str) for k in KS}

fig, axs = plt.subplots(1, 2, figsize=(9, 3.8))
for key, ax, lab in (("h_tot", axs[0], "entropi total H_tot (bit)"), ("net", axs[1], "margin total n(Hmin - h(KDR atas)) (bit)")):
    for s in inc:
        ax.plot([2, 4, 6], [by[(s["sc"], k)][key] for k in KS], color="0.7", lw=0.8)
    ax.plot([2, 4, 6], [med(k, key) for k in KS], "k-o", lw=2, label="median")
    ax.set_xticks([2, 4, 6]); ax.set_xlabel("interval sampel (s)"); ax.set_ylabel(lab, fontsize=8)
axs[0].plot([2, 4, 6], [med(1, "h_tot") / k for k in KS], "b--", label="sampel independen (1/k)")
axs[0].axhline(med(1, "h_tot"), color="r", ls=":", label="laju tidak berpengaruh")
axs[0].legend(fontsize=7); axs[1].axhline(0, color="k", lw=0.6)
fig.suptitle(f"Uji 1 ulang (detrender LOSO per laju, {len(inc)} sesi): median R = {med_R:.2f}", fontsize=10)
fig.tight_layout(); fig.savefig(OUT / "uji1_ulang.png", dpi=150); plt.close(fig)

tab = "\n".join(f"| {2*k} s | {len(valid_cfg[k])} | {med(k, 'n'):.1f} | {med(k, 'r_res'):.2f} | {med(k, 'rho1'):.2f} | {med(k, 'hmin'):.2f} | {med(k, 'kdr'):.2f} | {med(k, 'kdr_up'):.2f} | {med(k, 'h_tot'):.2f} | {med(k, 'net'):.2f} | {npos(k)} | {', '.join(f'{a} {b}' for a, b in chosen[k])} |" for k in KS)
txt = f"""# Ringkasan uji 1 ulang

Dibuat otomatis oleh `algoritmabaru/eksperimen/uji1_ulang.py`. Aturan keputusan dikunci di `PRAREG.md` sebelum script ditulis.

Sesi dalam agregat: {len(inc)} (dikeluarkan karena n < {MIN_N} pada 6 s: {", ".join(excl)}).

| Interval | Konfigurasi valid | n (median) | r_res | rho1 | Hmin/sampel | KDR | KDR atas 99% | H_tot | Margin total | Sesi margin > 0 | Detrender terpilih LOSO |
|---|---|---|---|---|---|---|---|---|---|---|---|
{tab}

- Median R = H_tot(2 s) / H_tot(6 s) = **{med_R:.2f}** (rentang {min(R.values()):.2f} sampai {max(R.values()):.2f}). Laju tidak berpengaruh memprediksi R mendekati 1; sampel independen memprediksi R mendekati 3.
- Aturan: median R < 1,5 berarti laju tidak berpengaruh; > 2,5 berarti laju berpengaruh; selain itu tidak konklusif.
- **Keputusan: {dec}**

File: `uji1_ulang.csv`, `uji1_ulang.png`.

Keterbatasan: Hmin dari AR(1) Gaussian dan kuantisasi 1 bit adalah model orde pertama; laju lebih cepat dari 2 s tidak bisa diuji; konfigurasi Savitzky-Golay jendela besar tidak valid pada 6 s sehingga himpunan kandidat berbeda antar laju.
"""
(OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
print(f"median R = {med_R:.2f} -> {dec}")
for k in KS: print(f"{2*k} s: H_tot med {med(k, 'h_tot'):.2f}, net med {med(k, 'net'):.2f}, pos {npos(k)}/{len(inc)}, chosen {chosen[k]}")
