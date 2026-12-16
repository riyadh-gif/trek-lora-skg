# Revisi 27 (R10): jumlah encounter independen K* = ceil((128 + F(3)) / (s n)) per sel sintetis uji 19, CI bootstrap atas sesi.
# Menggantikan penjumlahan salinan sesi HQ yang di-resample. Usage: py -3.14 -I akumulasi_analitik27.py <hasil/27_revisi>
import csv, math, sys
from pathlib import Path
import numpy as np
D = Path(sys.argv[1]); R = list(csv.DictReader(open(D / "19_wilayah_operasi" / "per_sesi.csv", encoding="utf-8")))
FX = math.log2(3 * 50 / 2**-20) + 3 * math.log2(51) + 2 * 20  # F(3), Methods (6)
assert abs(FX - 84.25) < 0.01
rng, out = np.random.default_rng(20261213), []
for r, n in sorted({(x["r_e"], x["n"]) for x in R}, key=lambda t: (float(t[0]), int(t[1]))):
    s = np.array([(float(x["H_Emax"]) - float(x["bocor_nyata"])) / int(n) for x in R if (x["r_e"], x["n"]) == (r, n)])
    lo, hi = np.percentile([s[rng.integers(0, len(s), len(s))].mean() for _ in range(2000)], [2.5, 97.5])
    k = lambda v: math.ceil((128 + FX) / (v * int(n))) if v > 0 else math.inf
    out.append(dict(r_e=r, n=n, s=round(s.mean(), 4), s_lo=round(lo, 4), s_hi=round(hi, 4), K=k(s.mean()), K_lo=k(hi), K_hi=k(lo)))
with open(D / "akumulasi_analitik.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, out[0].keys()); w.writeheader(); w.writerows(out)
for o in out: print(o)
