# Uji 25 POST HOC (tidak dipra-registrasi): kesesuaian bit Eve per definisi tren dan distribusi nol "maksimum dari 6 kunci acak".
# Alasan: aturan K2 memakai maksimum atas E1-E6 per sesi, tetapi pitanya dihitung untuk satu tebakan.
# Usage: py -3.14 -I posthoc25.py <dataset dir> <output dir> 20
import math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kunci_e2e as K
from common import sg_res, std

WO, B, R, M = K.WO, K.B, K.R, K.M
CELL, NULL = (0.98, 400), 2000

def session(i):
    r_e, n = CELL; sid = int(r_e * 100) * 100000 + n * 100 + i
    a, b = WO.gen(r_e, n, np.random.default_rng([WO.SEED, int(r_e * 100), n, i]))
    pa, pb = sg_res(a, 11), sg_res(b, 11); q = B.quant_m(pa, M); P = B.pq(std(pb), WO.RHAT[CELL], M)
    planes = [(q >> (M - 1 - k)) & 1 for k in range(M)]; q_hat = np.zeros(n, np.int64); L, kap = 0, []
    for k in range(M):
        P0, P1 = B.plane_probs(P, q_hat, k, M); mm, x, kk, _ = K.search(planes[k], np.log(P0 / P1), k, sid)
        L += mm; kap.append(kk); q_hat |= x << (M - 1 - k)
    H1 = R.H_given(pa, pb, np.column_stack([R.EVE["E1 SG11"](a), R.EVE["E1 SG11"](b)]))
    Lk = int(math.floor(H1 - L - B.fixed(M))); assert Lk >= 128
    bits = np.concatenate(planes); key = K.toep(bits, Lk, (2, sid))
    agree = {e: int((K.toep(K.eve_decode(a, b, pa, kap, planes, e)[1], Lk, (2, sid)) == key).sum()) for e in R.EVE}
    return Lk, agree

def main():
    from concurrent.futures import ProcessPoolExecutor
    sys.stdout.reconfigure(encoding="utf-8")
    with ProcessPoolExecutor(4) as ex: res = list(ex.map(session, range(WO.NS)))
    tot = sum(L for L, _ in res); band = 3 * 0.5 / math.sqrt(tot)
    per_def = {e: sum(a[e] for _, a in res) / tot for e in R.EVE}
    obs_max = sum(max(a.values()) for _, a in res) / tot
    g = np.random.default_rng(20261226)
    null = np.array([sum(g.binomial(L, 0.5, 6).max() for L, _ in res) / tot for _ in range(NULL)])
    p = float((null >= obs_max).mean())
    lines = [f"- {e}: {v:.4f} ({'di dalam' if abs(v - 0.5) <= band else 'DI LUAR'} pita 0.5 ± {band:.4f})" for e, v in per_def.items()]
    txt = f"""
## POST HOC (tidak dipra-registrasi, 14 Des 2026): `posthoc25.py`

Aturan K2 memakai maksimum atas enam definisi per sesi, tetapi pitanya dihitung untuk satu tebakan. Analisis ini memisahkan efek pemilihan itu. Keputusan K2 dari PRAREG tetap TIDAK BOLEH.

Sel 0.98/400, {tot} bit kunci.

**Kesesuaian bit Eve per definisi (gabungan sesi):**
{chr(10).join(lines)}

**Maksimum atas enam definisi per sesi:**
- teramati: {obs_max:.4f};
- distribusi nol (6 kunci acak per sesi, ambil maksimum, {NULL} ulangan): median {np.median(null):.4f}, persentil 95 {np.percentile(null, 95):.4f};
- p (nol ≥ teramati) = {p:.3f}.
"""
    with open(B.OUT / "RINGKASAN.md", "a", encoding="utf-8") as f: f.write(txt)
    print(txt)

if __name__ == "__main__": main()
