# Uji 18: kode lebih baik dan akumulasi lebih panjang (HQ). Aturan: hasil/18_kode_baik/PRAREG.md
# Usage: py -3.14 -I kode_baik.py <dataset dir> <output dir> [n urutan per K, default 10]
import math, sys, time
from pathlib import Path
import numpy as np
from scipy.stats import norm
sys.path.insert(0, str(Path(__file__).resolve().parent))
import eve_robust as R  # memuat baseline (G) dan bit_kode_nyata (B)
from common import std, write_csv

G, B, M = R.G, R.B, 3
NSEQ = B.NSEQ; KS = (20, 40, 80, 160) if NSEQ > 2 else (5, 10)
SEED, ITER2, TARGET = 20261218, 300, 128.0
HQ = G.POOLS["HQ"]
DEG = {"reg3+": ((3,), (1.0,)), "irr": ((2, 3, 8), (0.45, 0.35, 0.20))}

def make_H2(N, mm, key, variant):
    g = np.random.default_rng([SEED, N, mm, key, len(variant)])
    ds, fr = DEG[variant]
    dv = np.repeat(ds, np.round(np.array(fr) * N).astype(int)); dv = np.resize(dv, N); g.shuffle(dv)
    dv = np.minimum(dv, mm)
    cols = np.repeat(np.arange(N), dv); rows = g.permutation(np.arange(len(cols)) % mm)
    for _ in range(50):  # perbaiki sisi ganda dengan menukar soket
        key2 = rows.astype(np.int64) * N + cols; _, first = np.unique(key2, return_index=True)
        dup = np.setdiff1d(np.arange(len(cols)), first)
        if len(dup) == 0: break
        sw = g.integers(0, len(cols), len(dup)); rows[dup], rows[sw] = rows[sw], rows[dup].copy()
    e = np.unique(rows.astype(np.int64) * N + cols)
    return (e // N).astype(np.int64), (e % N).astype(np.int64)

def bp2(r, c, s, L, mm, iters):
    N = len(L); v = L[c].copy(); sgn_s = s[r]
    for _ in range(iters):
        t = np.clip(np.tanh(np.clip(v, -30, 30) / 2), -1 + 1e-12, 1 - 1e-12)
        t = np.where(np.abs(t) < 1e-12, 1e-12, t)
        la = np.log(np.abs(t)); neg = (t < 0).astype(np.int64)
        LA = np.bincount(r, weights=la, minlength=mm); NG = np.bincount(r, weights=neg, minlength=mm).astype(np.int64)
        mag = np.exp(LA[r] - la); par = (NG[r] - neg + sgn_s) % 2
        u = 2 * np.arctanh(np.clip(mag, 0, 1 - 1e-12)) * (1 - 2 * par)
        tot = L + np.bincount(c, weights=u, minlength=N); x = (tot < 0).astype(np.int64)
        if np.array_equal(B.syndrome(r, c, x, mm), s): return x
        v = tot[c] - u
    return None

def code_plane2(b, L, key, variant):
    if variant == "u13": return B.code_plane(b, L, key)
    N = len(b)
    def ok(k):
        mm = math.ceil(k * N / B.GRID); r, c = make_H2(N, mm, key, variant)
        x = bp2(r, c, B.syndrome(r, c, b, mm), L, mm, ITER2)
        return x is not None and np.array_equal(x, b)
    lo, hi = 0, B.GRID
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if ok(mid) else (mid, hi)
    return N if hi == B.GRID else math.ceil(hi * N / B.GRID)

# per sesi HQ: label, prob Bob, entropi E1 dan E-max
SES = {}
for sc in HQ:
    pa, pb, _ = G.PP[("SG11-res", sc)]
    rh = float(np.clip(np.median([G.RAB[("SG11-res", o)] for o in HQ if o != sc]), 0.05, 0.99))
    SES[sc] = dict(q=B.quant_m(pa, M), P=B.pq(std(pb), rh, M), n=len(pa),
                   H1=R.H_tren("SG11-res", sc, "E1 SG11"), Hm=min(R.H_tren("SG11-res", sc, e) for e in R.EMAX))

def run(args):
    K, i, variant = args
    idx = np.random.default_rng([SEED, K, i]).integers(0, len(HQ), K); sub = [SES[HQ[j]] for j in idx]
    q = np.concatenate([s["q"] for s in sub]); P = np.concatenate([s["P"] for s in sub]); n = len(q)
    tot, ideal = 0, 0.0
    for k in range(M):
        P0, P1 = B.plane_probs(P, q, k, M); b = (q >> (M - 1 - k)) & 1
        ideal += float(-np.log2(np.where(b == 0, P0, P1) / (P0 + P1)).sum())
        tot += code_plane2(b, np.log(P0 / P1), k, variant)
    io = -np.log2(P[np.arange(n), q]); na = io.sum() + math.sqrt(n * io.var()) * norm.ppf(1 - 1e-3) + 0.5 * math.log2(n)
    H1, Hm, fx = sum(s["H1"] for s in sub), sum(s["Hm"] for s in sub), B.fixed(M)
    return dict(K=K, urutan=i, varian=variant, n=n, H_E1=H1, H_Emax=Hm, bocor_nyata=tot, bocor_ideal=ideal, bocor_NA=na,
                f=tot / ideal, l_E1=H1 - tot - fx, l_Emax=Hm - tot - fx, lNA_E1=H1 - na - fx, lNA_Emax=Hm - na - fx,
                menit=n * 2 / 60)

# self-check: tanpa sisi ganda, derajat sesuai
_r, _c = make_H2(200, 80, 0, "irr"); assert len(np.unique(_r * 200 + _c)) == len(_r)
_x = np.random.default_rng(2).integers(0, 2, 300); _L = (1 - 2 * _x) * 4.0
assert code_plane2(_x, _L, 0, "reg3+") < 300 // 2  # LLR kuat: kompresi besar

def main():
    from concurrent.futures import ProcessPoolExecutor
    sys.stdout.reconfigure(encoding="utf-8"); t0 = time.time()
    jobs = [(K, i, v) for K in KS for i in range(NSEQ) for v in ("u13", "reg3+", "irr")]
    rows = []
    with ProcessPoolExecutor(4) as ex:
        for j, r in enumerate(ex.map(run, jobs)):
            rows.append(r)
            if j % 10 == 0: print(f"{j}/{len(jobs)} {time.time() - t0:.0f}s K={r['K']} {r['varian']} f={r['f']:.3f} lE1={r['l_E1']:.0f}", flush=True)
    write_csv(G.OUT / "per_urutan.csv", rows)
    med = lambda a: float(np.median(a))
    summ = []
    for K in KS:
        for v in ("u13", "reg3+", "irr"):
            rs = [r for r in rows if r["K"] == K and r["varian"] == v]
            summ.append(dict(K=K, varian=v, P_E1=np.mean([r["l_E1"] >= TARGET for r in rs]), P_Emax=np.mean([r["l_Emax"] >= TARGET for r in rs]),
                             med_f=med([r["f"] for r in rs]), med_l_E1=med([r["l_E1"] for r in rs]), med_l_Emax=med([r["l_Emax"] for r in rs]),
                             med_lNA_E1=med([r["lNA_E1"] for r in rs]), med_lNA_Emax=med([r["lNA_Emax"] for r in rs]), menit=med([r["menit"] for r in rs])))
    write_csv(G.OUT / "ringkasan.csv", summ)
    k1 = [s for s in summ if s["varian"] != "u13" and s["P_E1"] >= 0.9]; k2 = [s for s in k1 if s["P_Emax"] >= 0.9]
    na1 = [s["K"] for s in summ if s["varian"] == "u13" and s["med_lNA_E1"] >= TARGET]; na2 = [s["K"] for s in summ if s["varian"] == "u13" and s["med_lNA_Emax"] >= TARGET]
    best = min(k1, key=lambda s: s["K"]) if k1 else None
    K1 = f"BOLEH: K = {best['K']}, varian {best['varian']}, sekitar {best['menit']:.0f} menit kontak (optimistis, terbaik dari 8 sel)" if best else "TIDAK BOLEH"
    K2 = "BOLEH" if k2 else "TIDAK BOLEH"
    K3 = f"E1: K terkecil {min(na1) if na1 else '> ' + str(max(KS))}; E-max: {min(na2) if na2 else '> ' + str(max(KS))}"
    fm = lambda v, d=1: f"{v:.{d}f}"
    tab = "\n".join(f"| {s['K']} | {s['varian']} | {fm(s['P_E1'], 2)} | {fm(s['P_Emax'], 2)} | {fm(s['med_f'], 3)} | {fm(s['med_l_E1'])} | {fm(s['med_l_Emax'])} | {fm(s['med_lNA_E1'])} | {fm(s['med_lNA_Emax'])} | {fm(s['menit'], 0)} |" for s in summ)
    txt = f"""# Ringkasan uji 18: kode lebih baik dan akumulasi lebih panjang (HQ)

Dibuat otomatis oleh `algoritmabaru/eksperimen/kode_baik.py`. Aturan dikunci di `PRAREG.md`. {NSEQ} urutan per K; pool HQ {", ".join(HQ)}.

## Keputusan

- **K1 (kunci positif tersertifikasi, kode nyata, E1):** {K1}.
- **K2 (robust, E-max):** {K2}.
- **K3 (batas kode optimal, NA):** {K3}.

## Semua sel

| K | Varian | P(l >= 128), E1 | P, E-max | median f | median l E1 | median l E-max | median l NA E1 | median l NA E-max | median menit kontak |
|---|---|---|---|---|---|---|---|---|---|
{tab}

NA = perkiraan normal untuk kode optimal pada panjang yang sama (bukan kode nyata; kolomnya sama untuk semua varian). File: `per_urutan.csv`, `ringkasan.csv`.
"""
    (G.OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"selesai {time.time() - t0:.0f}s | K1 {K1} | K2 {K2} | K3 {K3}")

if __name__ == "__main__": main()
