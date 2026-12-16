# Revisi 27 (R4): H E1 dan E-max LoRa-LiSK di bawah ESC v2 + min-entropy (m = 2). Usage: TREK_REV=1 EKS=<folder ini> py -3.14 -I lisk_emax27.py <dataset dir> <output dir>
# H E-max (ESC v2, min-entropy) untuk LoRa-LiSK: praproses SG95, porsi sampel yang disimpan (alpha)
import sys, numpy as np
import os; sys.path.insert(0, os.environ["EKS"]); import eve_robust as R
G = R.G
def side(z, alpha):
    t = np.quantile(z, [0.25, 0.5, 0.75])
    drop = np.zeros(len(z), bool); drop[np.argsort(np.abs(z[:, None] - t[None, :]).min(1))[:int(round(alpha * len(z)))]] = True
    return drop
for pool, scs in G.POOLS.items():
    for alpha in (0.0, 0.25):
        H1 = Hm = 0.0; n = 0
        for sc in scs:
            pa, pb, _ = G.PP[("SG95", sc)]; keep = (~side(G.std(pa), alpha) & ~side(G.std(pb), alpha)).mean()
            s_ = G.SESS[sc]; Hs = {}
            for e in R.EVE:  # sama dengan baseline.esc_H (m = 2) tetapi untuk tiap definisi tren
                Rr, pred = G.mult_corr(pa, G.eve_X(R.EVE[e](s_["A"]), R.EVE[e](s_["B"]), "SG95"))
                Hs[e] = min(G.neff(pa, pb) * R.h_cert(G.r_up(Rr, G.neff(pa, pred)), 2), len(pa) * 2)
            H1 += Hs["E1 SG11"] * keep; Hm += min(Hs[e] for e in R.EMAX) * keep; n += len(pa)
        print(pool, alpha, f"H_E1/pair {H1/n:.4f}  H_Emax/pair {Hm/n:.4f}  H_E1 {H1:.4f}  H_Emax {Hm:.4f}  selisih {H1 - Hm:.4f}")  # l_Emax = l_E1 - selisih (l linear di H)
