import sys; sys.path.insert(0, sys.argv[1])
import numpy as np
from scipy.stats import spearmanr
from scipy.fft import dct
from common import load_sessions, sg_res
S = load_sessions(sys.argv[2]); c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
rows = []; bands = np.linspace(0, 1, 6); BA = {i: ([], []) for i in range(5)}
for s in S:
    A, B = s["A"], s["B"]; ra, rb = sg_res(A, 11), sg_res(B, 11); n = len(A)
    mad = lambda x: np.median(np.abs(x - np.median(x))) * 1.4826
    keep = (np.abs(ra) < 3 * mad(ra)) & (np.abs(rb) < 3 * mad(rb))
    lag = max(c(ra[1:], rb[:-1]), c(ra[:-1], rb[1:]))
    rows.append((s["sc"], n, c(A, B), c(ra, rb), spearmanr(ra, rb)[0], c(ra[keep], rb[keep]), keep.mean(), lag, (1 / 12) / ra.var()))
    xa = dct(A - np.polyval(np.polyfit(np.arange(n), A, 1), np.arange(n)), norm="ortho")
    xb = dct(B - np.polyval(np.polyfit(np.arange(n), B, 1), np.arange(n)), norm="ortho")
    fr = np.arange(n) / n
    for i in range(5):
        m = (fr >= bands[i]) & (fr < bands[i + 1]) & (np.arange(n) > 0)
        BA[i][0].extend(xa[m]); BA[i][1].extend(xb[m])
print("sesi n  r_mentah r_res11 spearman r_hampel(kept) r_lag1 share_kuantisasi_1dB")
for r in rows: print(f"{r[0]} {r[1]:3d} {r[2]:6.2f} {r[3]:7.2f} {r[4]:7.2f} {r[5]:7.2f}({r[6]:.2f}) {r[7]:6.2f} {r[8]:6.2f}")
med = lambda k: np.median([r[k] for r in rows])
print(f"MEDIAN r_mentah {med(2):.2f} r_res11 {med(3):.2f} spearman {med(4):.2f} hampel {med(5):.2f} lag1 {med(7):.2f} kuantisasi {med(8):.2f}")
print("korelasi A-B per pita frekuensi DCT (pooled, 0 = paling lambat):")
for i in range(5): print(f"  pita {bands[i]:.1f}-{bands[i+1]:.1f}: r = {c(*BA[i]):.2f}  (n koef {len(BA[i][0])})")
