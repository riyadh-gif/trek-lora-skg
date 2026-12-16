# Uji 24: rigor statistik klaim C1/C2. Aturan: hasil/24_rigor/PRAREG.md
# Usage: py -3.14 -I rigor24.py <dataset dir> <output dir> [n bootstrap, default 2000]
import sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import famili as F
from common import write_csv

G = F.G; NB = int(sys.argv[3]) if len(sys.argv) > 3 and int(sys.argv[3]) > 2 else 2000
COMP = ("mentah", "SG95", "KAL-smooth", "KAL-detrend", "DCT-HP")
SG = [f"SG{W}-res" for W in F.WS]

def main():
    sys.stdout.reconfigure(encoding="utf-8"); t0 = time.time(); S = G.ORDER; k = len(S)
    n = np.array([len(G.SESS[s]["A"]) for s in S], float)
    H = {p: np.array([F.H_emax(p, s) for s in S]) for p in SG + list(COMP)}
    E = {p: np.array([F.kdr_errs(p, s) for s in S], float) for p in ("SG11-res", "SG95")}
    pool = lambda v, idx=slice(None): v[idx].sum() / n[idx].sum()
    # A: nested LOSO
    wstar, hn = [], 0.0
    for i in range(k):
        o = np.arange(k) != i; best = max(SG, key=lambda p: pool(H[p], o)); wstar.append(best); hn += H[best][i]
    hn /= n.sum(); h11 = pool(H["SG11-res"]); hcomp = {p: pool(H[p]) for p in COMP}; mc = max(hcomp.values())
    # B: bootstrap klaster
    st = {k_: [] for k_ in ("s1", "s2a", "s2b", "s3", "s4")}
    for idx in F.boot_idx(NB, 20261224, k):
        hp = lambda p: H[p][idx].sum() / n[idx].sum()
        e11, e95 = E["SG11-res"][idx].sum(0), E["SG95"][idx].sum(0)
        st["s1"].append(hp("SG11-res") - max(hp(p) for p in COMP))
        st["s2a"].append((e11[1] - e11[0]) / e11[3]); st["s2b"].append((e11[2] - e11[0]) / e11[3])
        st["s3"].append(e11[0] / e11[3] - e95[0] / e95[3]); st["s4"].append(hp("SG11-res") - hp("SG95"))
    pt = dict(s1=h11 - mc, s2a=(E["SG11-res"][:, 1].sum() - E["SG11-res"][:, 0].sum()) / E["SG11-res"][:, 3].sum(),
              s2b=(E["SG11-res"][:, 2].sum() - E["SG11-res"][:, 0].sum()) / E["SG11-res"][:, 3].sum(),
              s3=E["SG11-res"][:, 0].sum() / E["SG11-res"][:, 3].sum() - E["SG95"][:, 0].sum() / E["SG95"][:, 3].sum(),
              s4=h11 - pool(H["SG95"]))
    C = {s: F.ci(v) for s, v in st.items()}
    L1 = hn >= 0.9 * h11 and hn > mc; L2 = C["s1"][0] > 0; L3a = C["s2a"][0] > 0; L3b = C["s2b"][0] > 0; L4 = C["s3"][0] > 0 and C["s4"][0] > 0
    yn = lambda b: "BOLEH" if b else "TIDAK BOLEH"
    rows = [dict(statistik=s, titik=pt[s], ci_bawah=C[s][0], ci_atas=C[s][1]) for s in st]
    write_csv(G.OUT / "bootstrap.csv", rows)
    write_csv(G.OUT / "per_kandidat.csv", [dict(praproses=p, H_Emax_per_pasang=pool(H[p])) for p in H])
    write_csv(G.OUT / "nested.csv", [dict(sesi=s, W_terpilih=w, H_Emax=H[w][i], n=int(n[i])) for i, (s, w) in enumerate(zip(S, wstar))])
    from collections import Counter
    f = lambda v: f"{v:.3f}"
    tab = "\n".join(f"| {r['statistik']} | {f(r['titik'])} | [{f(r['ci_bawah'])}; {f(r['ci_atas'])}] |" for r in rows)
    txt = f"""# Ringkasan uji 24: rigor statistik C1/C2

Dibuat otomatis oleh `algoritmabaru/eksperimen/rigor24.py`. Aturan: `PRAREG.md`. Bootstrap klaster {NB} resampel.

## Keputusan

- **L1 (SG11 bukan hasil pemilihan pada data sama):** {yn(L1)}. H_Emax nested {f(hn)} per pasangan vs SG11 tetap {f(h11)} vs pembanding terbaik {f(mc)} ({max(hcomp, key=hcomp.get)}). W terpilih: {dict(Counter(wstar))}.
- **L2 (keunggulan entropi signifikan):** {yn(L2)}.
- **L3a (Eve-filter E1 lebih buruk dari Bob, SG11-res):** {yn(L3a)}.
- **L3b (semua Eve-filter E1-E6):** {yn(L3b)}.
- **L4 (pembalikan KDR vs entropi signifikan):** {yn(L4)}.

## Bootstrap (selang persentil 95%)

| Statistik | Titik | Selang 95% |
|---|---|---|
{tab}

s1 = H_Emax SG11-res - maks pembanding; s2a/s2b = KDR Eve-filter (E1 / min E1-E6) - KDR Bob pada SG11-res; s3 = KDR Bob SG11-res - KDR Bob SG95; s4 = H_Emax SG11-res - SG95.

## H_Emax per pasangan per kandidat (in-sample)

{", ".join(f"{p} {f(pool(H[p]))}" for p in H)}
"""
    (G.OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"selesai {time.time() - t0:.0f}s | L1 {yn(L1)} | L2 {yn(L2)} | L3a {yn(L3a)} | L3b {yn(L3b)} | L4 {yn(L4)}")

if __name__ == "__main__": main()
