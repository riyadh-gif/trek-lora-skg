# post hoc uji 09: dekomposisi suku dan batas ideal akumulasi
import sys, math, csv
sys.path.insert(0, sys.argv[1])
from common import i_soft, hv_soft
from scipy.stats import norm
EPS, K, R = 2.0**-20, 20, 8
rows = list(csv.DictReader(open(sys.argv[2], encoding="utf-8")))
zK, tK, fb = norm.isf(EPS/K), math.log2(K/EPS), math.log2(R+1)
print("sesi  ne    r    info  disp   hash fb | c_spektrum")
tot = []
for r in rows:
    ne, rr = float(r["n_eff"]), max(float(r["r"]), 0)
    H, V = hv_soft(rr, 3); info = ne*(3-H); disp = zK*math.sqrt(ne*V)
    cs = info - math.log2(R*K/EPS) - fb
    if r["pool_utama"] == "True": tot.append((r["sesi"], info, cs))
    print(f"{r['sesi']:>3} {ne:5.1f} {rr:4.2f} {info:6.1f} {disp:6.1f} {tK:5.1f} {fb:3.1f} | {cs:6.1f}")
mi = sum(t[1] for t in tot)/len(tot); mpos = sum(max(t[2],0) for t in tot)/len(tot)
print(f"pool utama: rata2 info/pertemuan {mi:.1f} bit -> ideal tanpa overhead butuh {(128+40)/mi:.0f} pertemuan")
print(f"spektrum (tanpa suku z, biaya hash+fb per pertemuan): rata2 kontribusi positif {mpos:.2f} bit -> {(128+40)/mpos if mpos>0 else math.inf:.0f} pertemuan")
