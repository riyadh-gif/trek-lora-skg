# Fungsi bersama untuk eksperimen (asal: PaperBaru/JantungPaper/feasibility/feas.py dan uji_pembunuh.py).
import csv, math
from pathlib import Path
import numpy as np
from scipy import stats
from scipy.fft import dct, idct
from scipy.ndimage import uniform_filter1d
from scipy.signal import savgol_filter

def h2(p):
    return 0.0 if p <= 0 or p >= 1 else -p*math.log2(p) - (1-p)*math.log2(1-p)

def leak(p):
    # h(p) hanya batas kebocoran untuk p < 0,5; batas atas KDR >= 0,5 berarti rekonsiliasi tidak terjamin: anggap 1 bit/sampel
    return 1.0 if p >= 0.5 else h2(p)

def bits(r): return (r > np.median(r)).astype(int)

def acf(r, k): return float(np.corrcoef(r[:-k], r[k:])[0, 1])

def hmin_ar1(rho):
    pf = math.acos(max(-1.0, min(1.0, rho))) / math.pi  # P(tanda berganti), AR(1) Gaussian
    return -math.log2(max(pf, 1 - pf))

def kdr_upper(k, n, conf=0.99):
    return 1.0 if k >= n else float(stats.beta.ppf(conf, k + 1, n - k))  # Clopper-Pearson satu sisi

def evaluate(rA, rB):
    n = len(rA)
    k = int(np.sum(bits(rA) != bits(rB)))
    p_up = kdr_upper(k, n)
    rho = (acf(rA, 1) + acf(rB, 1)) / 2
    hm = hmin_ar1(rho)
    return dict(n=n, r_res=float(np.corrcoef(rA, rB)[0, 1]), kdr=k/n, kdr_up=p_up,
                rho1=rho, hmin=hm, margin=hm - leak(p_up), h_tot=n*hm)

# ---------- ceiling Gaussian dan n* ----------
NMAX, Z99 = 10**6, 2.326

def i_gauss(r): return 0.0 if r <= 0 else -0.5 * math.log2(1 - min(r, 0.999999)**2)

def r_lower(r, neff, z=Z99):
    if neff <= 3 or r <= 0: return 0.0
    return max(0.0, math.tanh(math.atanh(min(r, 0.999999)) - z / math.sqrt(neff - 3)))

def smallest_n(ok):
    # n terkecil dengan ok(n) benar (ok kira-kira monoton); None jika tidak tercapai sampai NMAX
    hi = 4
    while hi <= NMAX and not ok(hi): hi *= 2
    if hi > NMAX: return None
    lo = hi // 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if ok(mid) else (mid, hi)
    return hi

assert abs(i_gauss(0.0)) < 1e-12 and abs(i_gauss(math.sqrt(0.75)) - 1.0) < 1e-9
assert smallest_n(lambda n: n >= 37) == 37

# ---------- laju soft information (model Gaussian) ----------
from scipy.stats import norm
_Y = np.linspace(-8, 8, 4001); _W = norm.pdf(_Y); _W /= _W.sum()

def hv_soft(r, m):
    # (H, V) dari -log2 P(Q|Y): Alice 2^m bin equiprobable, X | Y ~ N(rY, 1 - r^2)
    if r <= 0: return float(m), 0.0
    r = min(r, 0.999999); s = math.sqrt(1 - r*r)
    t = norm.ppf(np.linspace(0, 1, 2**m + 1))
    P = np.diff(norm.cdf((t[None, :] - r * _Y[:, None]) / s), axis=1)
    L = np.where(P > 0, -np.log2(np.where(P > 0, P, 1)), 0)
    H = float(np.sum(_W * np.sum(P * L, axis=1))); E2 = float(np.sum(_W * np.sum(P * L * L, axis=1)))
    return H, max(0.0, E2 - H*H)

def i_soft(r, m): return float(m) - hv_soft(r, m)[0]  # I(Q_m; Y)

# ---------- revisi review (13 Des 2026): TREK_REV=1 -> sertifikat min-entropy + ESC v2 + transcript penuh ----------
import os
REV = os.environ.get("TREK_REV") == "1"

def hmin_soft(r, m):
    # conditional min-entropy H_min(Q|Y) = -log2 E_Y[max_q P(q|Y)], model Gaussian sama dengan hv_soft
    if r <= 0: return float(m)
    r = min(r, 0.999999); s = math.sqrt(1 - r*r)
    t = norm.ppf(np.linspace(0, 1, 2**m + 1))
    P = np.diff(norm.cdf((t[None, :] - r * _Y[:, None]) / s), axis=1)
    return float(-np.log2(np.sum(_W * P.max(axis=1))))

def h_cert(r, m): return hmin_soft(r, m) if REV else hv_soft(r, m)[0]  # besaran sertifikat per sampel efektif

assert all(abs(hmin_soft(0.0, m) - m) < 1e-9 for m in (1, 2, 3))
assert all(hmin_soft(r, 3) <= hv_soft(r, 3)[0] + 1e-9 for r in (0.1, 0.5, 0.9, 0.99))
assert hmin_soft(0.3, 3) > hmin_soft(0.6, 3) > hmin_soft(0.9, 3) > hmin_soft(0.99, 3) > 0

# ---------- kebocoran rekonsiliasi dari residu lapangan (information spectrum, 3 bit) ----------
_T3 = norm.ppf(np.linspace(0, 1, 9))  # ambang Gaussian equiprobable 3 bit

def quant(x):
    # 3 bit equiprobable dari peringkat empiris (lokal Alice)
    return (np.argsort(np.argsort(x)) * 8) // len(x)

def leak_per_sample(q, y, rhat):
    # -log2 P_rhat(q_j | y_j) per sampel; y residu Bob terstandar
    s = math.sqrt(1 - rhat * rhat)
    p = norm.cdf((_T3[q + 1] - rhat * y) / s) - norm.cdf((_T3[q] - rhat * y) / s)
    return -np.log2(np.maximum(p, 1e-300))

def leak_bits(q, y, rhat): return float(leak_per_sample(q, y, rhat).sum())

def std(x): return (x - x.mean()) / x.std()

def hv_hard(r):
    # (H, V) kanal biner simetris dari kuantisasi 1 bit di median, p = arccos(r)/pi
    p = 0.5 if r <= 0 else math.acos(min(r, 1.0)) / math.pi
    return h2(p), (0.0 if p in (0, 0.5) else p*(1-p)*math.log2((1-p)/p)**2)

assert abs(i_soft(0.9, 1) - 0.55002) < 1e-4

# ---------- keluarga tren (residu = deret - tren) ----------
def poly_res(x, deg):
    t = np.arange(len(x)); return x - np.polyval(np.polyfit(t, x, deg), t)

def ma_res(x, w): return x - uniform_filter1d(x, w, mode="nearest")

def sg_res(x, w): return x - savgol_filter(x, w, 2, mode="interp")

def kalman_res(x, q):
    # local-level kausal ala Kalman 2023; deret dinormalisasi sehingga R = 1, Q = q (deviasi: RSSI skalar, bukan CSI)
    s = x.std() or 1.0; y = x / s
    g, P, out = y[0], 1.0, np.empty_like(y)
    for i, v in enumerate(y):
        P += q; K = P / (P + 1.0); g += K * (v - g); P *= (1 - K); out[i] = g
    return (y - out) * s

def dct_res(x, c):
    X = dct(x, norm="ortho"); X[:c] = 0; return idct(X, norm="ortho")

# (keluarga, parameter, fungsi, panjang minimum deret agar valid)
CONFIGS = ([("poly", d, lambda x, d=d: poly_res(x, d), d + 2) for d in (0, 1, 2, 3)]
           + [("movavg", w, lambda x, w=w: ma_res(x, w), 2) for w in (3, 5, 7, 9)]
           + [("savgol", w, lambda x, w=w: sg_res(x, w), w) for w in (5, 7, 9, 11)]
           + [("kalman", q, lambda x, q=q: kalman_res(x, q), 2) for q in (1e-3, 1e-2, 1e-1, 1.0)]
           + [("dct_hp", c, lambda x, c=c: dct_res(x, c), c + 2) for c in (1, 2, 3, 5)])

# ---------- self-check ----------
assert abs(hmin_ar1(0.0) - 1.0) < 1e-12
assert 0 < kdr_upper(0, 16) < 1
assert leak(0.83) == 1.0 and leak(0.5) == 1.0 and abs(leak(0.11) - h2(0.11)) < 1e-12
_x = np.array([3.0, 1.0, 4.0, 1.0, 5.0, 9.0, 2.0, 6.0])
assert np.allclose(dct_res(_x, 1), _x - _x.mean())
assert np.allclose(poly_res(_x, 0), _x - _x.mean())

# ---------- data dan I/O ----------
def num(v):
    try: return float(v)
    except (TypeError, ValueError): return 0.0

def load_sessions(data_dir):
    data_dir = Path(data_dir)
    with open(data_dir / "manifest.csv", encoding="utf-8") as f:
        manifest = list(csv.DictReader(f))
    sessions = []
    for m in manifest:
        with open(data_dir / m["ab_csv"], encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(f) if num(r["rssi_alice"]) != 0 and num(r["rssi_bob"]) != 0]
        sessions.append(dict(sc=m["scenario"], link=m["link"], mob=m["mobility"], v=float(m["speed_kmh"]),
                             A=np.array([num(r["rssi_alice"]) for r in rows]),
                             B=np.array([num(r["rssi_bob"]) for r in rows])))
    return sessions

def fmt(v): return round(v, 4) if isinstance(v, float) else v

def write_csv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader()
        w.writerows([{k: fmt(v) for k, v in r.items()} for r in rows])
