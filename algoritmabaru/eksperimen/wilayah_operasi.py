# Uji 19: wilayah operasi kunci positif dengan kode nyata (data sintetis terkalibrasi). Aturan: hasil/19_wilayah_operasi/PRAREG.md
# Usage: py -3.14 -I wilayah_operasi.py <dataset dir> <output dir> [sesi per sel, default 20]
import math, sys, time
from pathlib import Path
import numpy as np
from scipy.stats import norm
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kode_baik as KB  # code_plane2 (irr), dan lewat itu eve_robust (R), baseline (G), bit_kode_nyata (B)
from common import sg_res, acf, std, write_csv

R, G, B, M = KB.R, KB.G, KB.B, 3
NS = B.NSEQ if B.NSEQ > 2 else 2
RS = (0.80, 0.85, 0.90, 0.95, 0.98); NN = (50, 100, 200, 400) if NS > 2 else (50, 100)
SEED, CAL_SEED, TARGET = 20261219, 20261220, 128.0

# kalibrasi dari 22 sesi
RATIO = float(np.median([np.var(s["A"] - sg_res(s["A"], 11)) / np.var(sg_res(s["A"], 11)) for s in G.SESS.values()]))
RHO = float(np.median([acf(sg_res(s["A"], 11), 1) for s in G.SESS.values()]))

def gen(r, n, g):
    z = g.multivariate_normal([0, 0], [[1, r], [r, 1]], size=n); e = np.empty_like(z); e[0] = z[0]
    for t in range(1, n): e[t] = RHO * e[t - 1] + math.sqrt(1 - RHO**2) * z[t]
    tr = np.cumsum(g.standard_normal(n)); tr = (tr - tr.mean()) / (tr.std() or 1) * math.sqrt(RATIO) * e[:, 0].std()
    return -90 + 4.5 * (tr + e[:, 0]), -90 + 4.5 * (tr + e[:, 1])

def r_res(a, b): return float(np.corrcoef(sg_res(a, 11), sg_res(b, 11))[0, 1])

RHAT = {}
for r in RS:
    for n in NN:
        g = np.random.default_rng([CAL_SEED, int(r * 100), n])
        RHAT[(r, n)] = float(np.clip(np.median([r_res(*gen(r, n, g)) for _ in range(50)]), 0.05, 0.99))

def run(args):
    r, n, i = args
    a, b = gen(r, n, np.random.default_rng([SEED, int(r * 100), n, i]))
    pa, pb = sg_res(a, 11), sg_res(b, 11); q = B.quant_m(pa, M); P = B.pq(std(pb), RHAT[(r, n)], M)
    tot, ideal = 0, 0.0
    for k in range(M):
        P0, P1 = B.plane_probs(P, q, k, M); bb = (q >> (M - 1 - k)) & 1
        ideal += float(-np.log2(np.where(bb == 0, P0, P1) / (P0 + P1)).sum())
        tot += KB.code_plane2(bb, np.log(P0 / P1), k, "irr")
    io = -np.log2(P[np.arange(n), q]); na = io.sum() + math.sqrt(n * io.var()) * norm.ppf(1 - 1e-3) + 0.5 * math.log2(n)
    Hs = {e: R.H_given(pa, pb, R.G.eve_X(R.EVE[e](a), R.EVE[e](b), "SG11-res")) for e in R.EVE}
    H1, Hm, fx = Hs["E1 SG11"], min(Hs[e] for e in R.EMAX), B.fixed(M)
    return dict(r_e=r, n=n, sesi=i, r_res=float(np.corrcoef(pa, pb)[0, 1]), rhat=RHAT[(r, n)], H_E1=H1, H_Emax=Hm,
                bocor_nyata=tot, bocor_ideal=ideal, bocor_NA=na, f=tot / ideal,
                l_E1=H1 - tot - fx, l_Emax=Hm - tot - fx, lNA_E1=H1 - na - fx, l_ideal_E1=H1 - ideal - fx)

assert abs(np.corrcoef(*(gen(0.9, 4000, np.random.default_rng(0))))[0, 1]) > 0.5  # sanity: mentah berkorelasi

def main():
    from concurrent.futures import ProcessPoolExecutor
    sys.stdout.reconfigure(encoding="utf-8"); t0 = time.time()
    print(f"kalibrasi: var(tren)/var(residu) = {RATIO:.2f}, rho residu = {RHO:.2f}", flush=True)
    jobs = [(r, n, i) for r in RS for n in NN for i in range(NS)]
    with ProcessPoolExecutor(4) as ex: rows = list(ex.map(run, jobs, chunksize=4))
    write_csv(G.OUT / "per_sesi.csv", rows)
    med = lambda v: float(np.median(v))
    summ = []
    for r in RS:
        for n in NN:
            rs = [x for x in rows if x["r_e"] == r and x["n"] == n]
            summ.append(dict(r_e=r, n=n, r_res=med([x["r_res"] for x in rs]), P_E1=np.mean([x["l_E1"] >= TARGET for x in rs]),
                             P_Emax=np.mean([x["l_Emax"] >= TARGET for x in rs]), med_l_E1=med([x["l_E1"] for x in rs]),
                             med_l_Emax=med([x["l_Emax"] for x in rs]), med_lNA_E1=med([x["lNA_E1"] for x in rs]),
                             med_f=med([x["f"] for x in rs]), menit=n * 2 / 60))
    write_csv(G.OUT / "ringkasan.csv", summ)
    def frontier(col):
        out = {}
        for n in NN:
            ok = [s for s in summ if s["n"] == n and s[col] >= 0.9]
            out[n] = min(ok, key=lambda s: s["r_e"]) if ok else None
        return out
    f1, f2 = frontier("P_E1"), frontier("P_Emax")
    R1 = any(v for v in f1.values()); R2 = any(v for v in f2.values())
    field = [(sc, r_, len(G.PP[("SG11-res", sc)][0])) for sc in G.ORDER for r_ in [G.RAB[("SG11-res", sc)]]]
    def inside(fr, r_, n_):
        ns = [n for n in NN if n <= n_ and fr[n]]
        return bool(ns) and r_ >= fr[max(ns)]["r_res"]
    R3 = [sc for sc, r_, n_ in field if inside(f1, r_, n_)]
    fm = lambda v, d=2: f"{v:.{d}f}"
    ftxt = lambda fr: "; ".join(f"n = {n}: " + (f"r residu >= {fr[n]['r_res']:.2f} (r_e {fr[n]['r_e']})" if fr[n] else "tidak ada") for n in NN)
    tab = "\n".join(f"| {s['r_e']} | {s['n']} | {fm(s['r_res'])} | {fm(s['P_E1'])} | {fm(s['P_Emax'])} | {fm(s['med_l_E1'], 1)} | {fm(s['med_l_Emax'], 1)} | {fm(s['med_lNA_E1'], 1)} | {fm(s['med_f'], 3)} | {fm(s['menit'], 1)} |" for s in summ)
    cal = "; ".join(f"r_e {r}: r residu {med([x['r_res'] for x in rows if x['r_e'] == r]):.2f}" for r in RS)
    txt = f"""# Ringkasan uji 19: wilayah operasi kunci positif dengan kode nyata (sintetis terkalibrasi)

Dibuat otomatis oleh `algoritmabaru/eksperimen/wilayah_operasi.py`. Aturan dikunci di `PRAREG.md`. Kalibrasi: var(tren)/var(residu) = {RATIO:.2f}, rho residu = {RHO:.2f}. {NS} sesi per sel. Kode: irr (uji 18).

## Keputusan

- **R1 (kunci 128 bit, kode nyata, satu pertemuan, E1):** {"BOLEH" if R1 else "TIDAK BOLEH"}. Frontier: {ftxt(f1)}.
- **R2 (robust, E-max):** {"BOLEH" if R2 else "TIDAK BOLEH"}. Frontier: {ftxt(f2)}.
- **R3 (sesi lapangan di dalam wilayah R1):** {len(R3)}/22 {"(" + ", ".join(R3) + ")" if R3 else ""}.
- **Kalibrasi:** {cal}.

## Semua sel

| r_e | n | r residu (median) | P(l >= 128), E1 | P, E-max | median l E1 | median l E-max | median l NA E1 | median f | menit kontak |
|---|---|---|---|---|---|---|---|---|---|
{tab}

File: `per_sesi.csv`, `ringkasan.csv`. Keterbatasan: sintetis Gaussian AR(1) dengan tren random walk; Eve tren tidak tahu residu karena konstruksi (tidak menguji Eve geometri atau Eve komponen cepat); rhat per kelas kualitas; proyeksi ke konfigurasi LoRa lain bukan hasil uji ini.
"""
    (G.OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"selesai {time.time() - t0:.0f}s | R1 {R1} | R2 {R2} | R3 {len(R3)}/22")

if __name__ == "__main__": main()
