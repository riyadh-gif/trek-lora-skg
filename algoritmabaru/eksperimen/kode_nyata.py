# Uji 12: D4 dengan kode nyata (LDPC sindrom, sum-product, multistage 3 plane). Aturan: hasil/12_kode_nyata/PRAREG.md
# Usage: py -3.14 -I kode_nyata.py <dataset dir> <output dir> [n_urutan]
import math, sys, time
from pathlib import Path
import numpy as np
from scipy.stats import norm
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import acf, sg_res, load_sessions, write_csv, quant, leak_bits, std, _T3

sys.stdout.reconfigure(encoding="utf-8")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
NSEQ = int(sys.argv[3]) if len(sys.argv) > 3 else 200
M, EPS, TARGET, RHAT, KMAX, SEED, NSIM_U10, GRID, ITER = 3, 2.0**-20, 128.0, 0.7, 40, 20261212, 20000, 50, 60
FIXED_U10 = math.log2(8 / EPS) + math.log2(9) + 2 * math.log2(1 / EPS)
FIXED = math.log2(3 * GRID / EPS) + 3 * math.log2(GRID + 1) + 2 * math.log2(1 / EPS)
GEOM_OUT = {"N", "O", "J", "H"}

def pq(y, rhat):
    # P_rhat(q | y), N x 8
    s = math.sqrt(1 - rhat * rhat)
    c = norm.cdf((_T3[None, :] - rhat * y[:, None]) / s)
    return np.maximum(np.diff(c, axis=1), 1e-300)

def plane_probs(P, q, k):
    # P(b_k = 0), P(b_k = 1) per sampel, dikondisikan pada plane lebih tinggi (milik Alice, sudah terverifikasi)
    vals = np.arange(8); shift = 2 - k
    pref = (q >> (shift + 1))[:, None] == (vals >> (shift + 1))[None, :]
    bit = (vals >> shift) & 1
    P0 = (P * (pref & (bit == 0))).sum(1); P1 = (P * (pref & (bit == 1))).sum(1)
    return P0, P1

def make_H(N, m, key):
    g = np.random.default_rng([SEED, N, m, key])
    cols = g.permutation(np.repeat(np.arange(N), 3)); rows = np.arange(3 * N) % m
    e = np.unique(rows.astype(np.int64) * N + cols)
    return (e // N).astype(np.int64), (e % N).astype(np.int64)

def syndrome(r, c, x, m): return np.bincount(r, weights=x[c], minlength=m).astype(np.int64) % 2

def bp(r, c, s, L, m):
    # sum-product untuk dekode sindrom; L = log P(0)/P(1)
    N = len(L); v = L[c].copy(); sgn_s = s[r]
    for _ in range(ITER):
        t = np.clip(np.tanh(np.clip(v, -30, 30) / 2), -1 + 1e-12, 1 - 1e-12)
        t = np.where(np.abs(t) < 1e-12, 1e-12, t)
        la = np.log(np.abs(t)); neg = (t < 0).astype(np.int64)
        LA = np.bincount(r, weights=la, minlength=m); NG = np.bincount(r, weights=neg, minlength=m).astype(np.int64)
        mag = np.exp(LA[r] - la); par = (NG[r] - neg + sgn_s) % 2
        u = 2 * np.arctanh(np.clip(mag, 0, 1 - 1e-12)) * (1 - 2 * par)
        tot = L + np.bincount(c, weights=u, minlength=N)
        x = (tot < 0).astype(np.int64)
        if np.array_equal(syndrome(r, c, x, m), s): return x
        v = tot[c] - u
    return None

def code_plane(b, L, key):
    # m terkecil yang sukses (bisection pada grid); k = GRID berarti plane dikirim utuh
    N = len(b)
    def ok(k):
        m = math.ceil(k * N / GRID); r, c = make_H(N, m, key)
        x = bp(r, c, syndrome(r, c, b, m), L, m)
        return x is not None and np.array_equal(x, b)
    lo, hi = 0, GRID
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if ok(mid) else (mid, hi)
    return N if hi == GRID else math.ceil(hi * N / GRID)

def real_leak(q, y, rhat):
    P = pq(y, rhat); tot, ideal = 0, 0.0
    for k in range(3):
        P0, P1 = plane_probs(P, q, k); b = (q >> (2 - k)) & 1
        ideal += float(-np.log2(np.where(b == 0, P0, P1) / (P0 + P1)).sum())
        tot += code_plane(b, np.log(P0 / P1), k)
    return tot, ideal

# ---------- self-check ----------
_g = np.random.default_rng(1); _x = _g.standard_normal(1000); _y = 0.8 * _x + 0.6 * _g.standard_normal(1000); _q = quant(_x)
_tot, _id = real_leak(_q, _y, 0.8)
assert abs(_id - leak_bits(_q, _y, 0.8)) < 1e-6, "chain rule"
assert 1.0 <= _tot / _id <= 1.6, f"efisiensi sintetis {_tot / _id:.3f}"
print(f"self-check: sintetis N=1000 r=0.8 f={_tot / _id:.3f}")

# ---------- data (sama dengan uji 10) ----------
ENC = []
for s in load_sessions(DATA):
    rA, rB = sg_res(s["A"], 11), sg_res(s["B"], 11); n = len(rA)
    ra, rb = acf(rA, 1), acf(rB, 1)
    ne = min(1.0, max(3.0 / n, (1 - ra*rb) / (1 + ra*rb))) * n
    ENC.append(dict(sc=s["sc"], n=n, ent=ne * M, r=float(np.corrcoef(rA, rB)[0, 1]), q=quant(rA), y=std(rB)))
    ENC[-1]["li"] = leak_bits(ENC[-1]["q"], ENC[-1]["y"], RHAT)
POOLS = {"TANPA_GEOM": [e for e in ENC if e["sc"] not in GEOM_OUT]}
POOLS["HQ"] = [e for e in POOLS["TANPA_GEOM"] if e["r"] >= 0.7]
POOLS["ALL22"] = ENC
rng = np.random.default_rng(SEED)
IDX = {p: rng.integers(0, len(v), size=(NSIM_U10, KMAX)) for p, v in POOLS.items()}  # identik dengan uji 10
HQ = POOLS["HQ"]; hq = ", ".join(e["sc"] for e in HQ)

def first_K(seq, fixed):
    E = L = 0.0
    for K, e in enumerate(seq, 1):
        E += e["ent"]; L += e["li"]
        if E - L - fixed >= TARGET: return K
    return None

def run_seq(i):
    seq = [HQ[j] for j in IDX["HQ"][i]]
    k10, kid = first_K(seq, FIXED_U10), first_K(seq, FIXED)
    res = dict(urutan=i, E_uji10=k10, E_ideal=kid, E_nyata=None, f=math.nan, menit=math.nan, paket=math.nan)
    for K in range(kid or KMAX + 1, KMAX + 1):
        sub = seq[:K]
        tot, ideal = real_leak(np.concatenate([e["q"] for e in sub]), np.concatenate([e["y"] for e in sub]), RHAT)
        res["f"] = tot / ideal  # f pada K terakhir yang dicoba (K berhenti)
        if sum(e["ent"] for e in sub) - tot - FIXED >= TARGET:
            nn = sum(e["n"] for e in sub)
            res.update(E_nyata=K, f=tot / ideal, menit=nn * 2 / 60, paket=nn + math.ceil(tot / 160)); break
    return res

def main():
    from concurrent.futures import ProcessPoolExecutor
    t0 = time.time(); rows = []
    with ProcessPoolExecutor(4) as ex:
        for res in ex.map(run_seq, range(NSEQ)):
            rows.append(res)
            if res["urutan"] % 20 == 0: print(f"{res['urutan']}/{NSEQ} {time.time() - t0:.0f}s {res}", flush=True)
    write_csv(OUT / "per_urutan.csv", [{k: ("" if v is None else v) for k, v in r.items()} for r in rows])

    hit = [r for r in rows if r["E_nyata"] is not None]
    P = len(hit) / NSEQ
    med = lambda a: float(np.median(a)) if a else math.inf
    mE = med([r["E_nyata"] for r in hit]); mf = med([r["f"] for r in rows if not math.isnan(r["f"])])
    cat = ("LAYAK PRAKTIS" if mE <= 10 else "LAYAK TERBATAS") if P >= 0.9 else ("TIDAK LAYAK" if P < 0.5 else "TIDAK KONKLUSIF")
    eff = "dekat ideal" if mf <= 1.15 else "sedang" if mf <= 1.30 else "jauh"
    both = [r for r in hit if r["E_uji10"]]
    dE = med([r["E_nyata"] - r["E_uji10"] for r in both])
    mp = med([r["paket"] for r in hit])
    txt = f"""# Ringkasan uji 12: D4 dengan kode nyata (LDPC sindrom, sum-product, multistage 3 plane)

    Dibuat otomatis oleh `algoritmabaru/eksperimen/kode_nyata.py`. Aturan dikunci di `PRAREG.md`. Pool HQ: {hq}. {NSEQ} urutan pertama uji 10 (seed {SEED}), rhat {RHAT}, K maks {KMAX}. Biaya tetap kode nyata {FIXED:.1f} bit (uji 10: {FIXED_U10:.1f}). Self-check sintetis N=1000, r=0,8: f = {_tot / _id:.3f}.

    ## Keputusan

    - **Kode nyata, HQ: {cat}** (P = {P:.3f}, median E {mE:.1f}). Uji 10: LAYAK TERBATAS. Klaim uji 10 **{"bertahan" if cat in ("LAYAK TERBATAS", "LAYAK PRAKTIS") else "tidak bertahan"}**.
    - **Efisiensi kode: {eff}** (median f = {mf:.3f}).

    ## Angka pendukung

    - Median E: uji 10 {med([r['E_uji10'] for r in rows if r['E_uji10']]):.1f}, ideal dengan biaya tetap nyata {med([r['E_ideal'] for r in rows if r['E_ideal']]):.1f}, kode nyata {mE:.1f}; median tambahan pertemuan berpasangan vs uji 10: {dE:.1f}.
    - Median menit kontak {med([r['menit'] for r in hit]):.1f}; median paket Alice {mp:.0f}; kunci/jam (batas duty cycle 636 paket) {(636 / mp) if hit else 0:.2f}.
    - Persentil 90 E kode nyata: {(float(np.percentile([r['E_nyata'] for r in hit], 90)) if hit else math.inf):.1f}.

    File: `per_urutan.csv`.

    Keterbatasan: kode dianggap rate-compatible tanpa kerugian (matriks acak tersendiri per m); bisection mengandaikan sukses monoton; mulai dari K ideal (konservatif); LDPC reguler bobot 3 bukan kode optimal; keterbatasan uji 10 tetap berlaku (entropi n_eff x 3 di bawah Eve tren, pertemuan independen, pool HQ kecil, Eve geometri tidak ditangani).
    """
    txt = "\n".join(l[4:] if l.startswith("    ") else l for l in txt.split("\n"))  # isi f-string ikut terindentasi di main()
    (OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"HQ kode nyata: {cat} P={P:.3f} medE={mE} f={mf:.3f} ({eff}) dE={dE}")

if __name__ == "__main__": main()
