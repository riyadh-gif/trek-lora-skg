# Uji 23: detrend minimax terhadap Eve-filter (ESC v2). Aturan: hasil/23_minimax/PRAREG.md
# Usage: py -3.14 -I minimax23.py <dataset dir> <output dir> [n bootstrap, default 2000]
import sys, time
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
sys.path.insert(0, str(Path(__file__).resolve().parent))
import famili as F
from common import write_csv

G = F.G; NB = int(sys.argv[3]) if len(sys.argv) > 3 and int(sys.argv[3]) > 2 else 2000
CAND = list(F.FAM)

def main():
    sys.stdout.reconfigure(encoding="utf-8"); t0 = time.time(); S = G.ORDER; k = len(S)
    n = np.array([len(G.SESS[s]["A"]) for s in S], float)
    H2 = {p: np.array([F.H_v2(p, s) for s in S]) for p in CAND}
    H1 = {p: np.array([F.H_emax(p, s) for s in S]) for p in CAND}
    E = {p: np.array([F.kdr_errs(p, s) for s in S], float) for p in CAND}
    pool = lambda v, idx=slice(None): v[idx].sum() / n[idx].sum()
    gap = lambda e: (e[:, 2].sum() - e[:, 0].sum()) / e[:, 3].sum()
    sel, h2n, eg = [], 0.0, []
    for i in range(k):
        o = np.arange(k) != i; best = max(CAND, key=lambda p: pool(H2[p], o)); sel.append(best); h2n += H2[best][i]; eg.append(E[best][i])
    h2n /= n.sum(); eg = np.array(eg); g = gap(eg)
    bs = [gap(eg[idx]) for idx in F.boot_idx(NB, 20261223, k)]; c = F.ci(bs)
    M1 = g >= 0.03 and c[0] > 0 and h2n > 0.2
    rows = [dict(praproses=p, H_v2=pool(H2[p]), H_v1_Emax=pool(H1[p]), KDR_bob=E[p][:, 0].sum() / E[p][:, 3].sum(),
                 KDR_eve_filter_min=E[p][:, 2].sum() / E[p][:, 3].sum(), gap=gap(E[p])) for p in CAND]
    write_csv(G.OUT / "per_kandidat.csv", rows)
    write_csv(G.OUT / "nested.csv", [dict(sesi=s, terpilih=p, H_v2=H2[p][i], n=int(n[i])) for i, (s, p) in enumerate(zip(S, sel))])
    rho2 = spearmanr([r["H_v2"] for r in rows], [r["gap"] for r in rows])[0]; rho1 = spearmanr([r["H_v1_Emax"] for r in rows], [r["gap"] for r in rows])[0]
    from collections import Counter
    f = lambda v: f"{v:.3f}"
    tab = "\n".join(f"| {r['praproses']} | {f(r['H_v2'])} | {f(r['H_v1_Emax'])} | {f(r['KDR_bob'])} | {f(r['KDR_eve_filter_min'])} | {f(r['gap'])} |" for r in rows)
    txt = f"""# Ringkasan uji 23: detrend minimax terhadap Eve-filter (ESC v2)

Dibuat otomatis oleh `algoritmabaru/eksperimen/minimax23.py`. Aturan: `PRAREG.md`. Bootstrap {NB}.

## Keputusan

- **M1 (detrend minimax aman terhadap semua Eve-filter):** {"BOLEH" if M1 else "TIDAK BOLEH"}. Gap Eve-filter nested {f(g)} (selang 95% [{f(c[0])}; {f(c[1])}]); H2 nested {f(h2n)} per pasangan. Terpilih: {dict(Counter(sel))}.
- **M2 (ESC v2 vs v1 sebagai penduga gap Eve-filter, Spearman antar-kandidat):** v2 {f(rho2)}, v1 {f(rho1)}.

## Per kandidat (in-sample, deskriptif)

| Praproses | H2 per pasangan | H v1 E-max | KDR Bob | KDR Eve-filter (min) | Gap |
|---|---|---|---|---|---|
{tab}
"""
    (G.OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"selesai {time.time() - t0:.0f}s | M1 {'BOLEH' if M1 else 'TIDAK BOLEH'} gap {g:.3f} CI {c} H2n {h2n:.3f} | rho v2 {rho2:.2f} v1 {rho1:.2f}")

if __name__ == "__main__": main()
