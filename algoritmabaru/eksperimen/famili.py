# Helper uji 23-24: famili praproses detrend, ESC v1 E-max, ESC v2, KDR Bob dan Eve-filter per sesi.
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import eve_robust as R  # memuat baseline (G), bit_kode_nyata (B), definisi Eve E1-E6
from common import sg_res, kalman_res, REV

G, B, M = R.G, R.B, 3
def weff(W, n): return min(W, n - (1 - n % 2))  # aturan W < n seperti E3
WS = (5, 7, 9, 11, 13, 15, 19, 23)
FAM = {f"SG{W}-res": (lambda W: lambda x: sg_res(x, weff(W, len(x))))(W) for W in WS}
FAM.update({f"KAL{q}-res": (lambda q: lambda x: kalman_res(x, q))(q) for q in (0.003, 0.01, 0.03, 0.1)})
def comp(p):  # pembanding Gerbang 2, satu sisi lewat G.PRE
    return lambda a, b: G.PRE[p](a, b)[:2]
def arrs(pre, sc):
    s = G.SESS[sc]
    if pre in FAM: return FAM[pre](s["A"]), FAM[pre](s["B"])
    return comp(pre)(s["A"], s["B"])
def trends(sc, e): s = G.SESS[sc]; return R.EVE[e](s["A"]), R.EVE[e](s["B"])
def H_emax(pre, sc):  # REV: regresor ESC v2 (tren + tren terpraproses) untuk SG dan pembanding
    pa, pb = arrs(pre, sc)
    def X(e):
        ta, tb = trends(sc, e)
        if not REV: return np.column_stack([ta, tb])
        fa, fb = (FAM[pre](ta), FAM[pre](tb)) if pre in FAM else comp(pre)(ta, tb)
        return np.column_stack([ta, tb, fa, fb])
    return min(R.H_given(pa, pb, X(e)) for e in R.EMAX)
def H_v2(pre, sc):
    pa, pb = arrs(pre, sc); f = FAM[pre]
    return min(R.H_given(pa, pb, np.column_stack([*trends(sc, e), *(f(t) for t in trends(sc, e))])) for e in R.EMAX)
def lab(x): return B.quant_m(x, M)
def bits_err(qa, qb): return int(sum(bin(int(v)).count("1") for v in (qa ^ qb)))
def kdr_errs(pre, sc):
    """(err Bob, err Eve-filter E1, err Eve-filter min atas E1-E6, 3n)"""
    pa, pb = arrs(pre, sc); qa = lab(pa)
    def eve(e):
        ta, tb = trends(sc, e)
        fa = FAM[pre](ta) if pre in FAM else comp(pre)(ta, tb)[0]
        return bits_err(qa, lab(fa))
    ev = {e: eve(e) for e in R.EVE}
    return bits_err(qa, lab(pb)), ev["E1 SG11"], min(ev.values()), M * len(pa)
def boot_idx(nb, seed, k): return np.random.default_rng(seed).integers(0, k, (nb, k))
def ci(v): return float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))

# self-check: SG11 famili sama dengan PROP; KDR identik bila Bob = Alice
_sc = G.ORDER[0]; assert np.allclose(arrs("SG11-res", _sc)[0], G.PP[("SG11-res", _sc)][0])
assert bits_err(np.array([1, 2]), np.array([1, 2])) == 0
