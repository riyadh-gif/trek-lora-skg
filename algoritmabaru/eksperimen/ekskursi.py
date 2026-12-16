# Uji 22: seleksi ekskursi (Alice simpan |residu| terbesar, umumkan indeks). Aturan: hasil/22_ekskursi/PRAREG.md
# Usage: py -3.14 -I ekskursi.py <dataset dir> <output dir> [n urutan per K, default 10]
import math, sys, time
from pathlib import Path
import numpy as np
from scipy.stats import norm
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kode_baik as KB  # code_plane2 (irr); lewat itu eve_robust (R), baseline (G), bit_kode_nyata (B)
from common import std, sg_res, write_csv

R, G, B, M = KB.R, KB.G, KB.B, 3
NSEQ = KB.NSEQ; KS = KB.KS; FS = (0.5, 0.3, 0.2); SEED, TARGET = 20261222, 128.0
HQ, ALL = G.POOLS["HQ"], G.ORDER
def corr(a, b): return float(np.corrcoef(a, b)[0, 1])
def subset(sc, f):
    pa = G.PP[("SG11-res", sc)][0]; k = max(4, int(round(f * len(pa))))
    return np.sort(np.argsort(-np.abs(pa), kind="stable")[:k])
RS = {(sc, f): corr(G.PP[("SG11-res", sc)][0][subset(sc, f)], G.PP[("SG11-res", sc)][1][subset(sc, f)]) for sc in ALL for f in FS + (1.0,)}
def sess(sc, f, pool):
    s = G.SESS[sc]; pa, pb, _ = G.PP[("SG11-res", sc)]; ix = subset(sc, f)
    rh = float(np.clip(np.median([RS[(o, f)] for o in pool if o != sc]), 0.05, 0.99))
    H = {e: R.H_given(pa[ix], pb[ix], G.eve_X(R.EVE[e](s["A"]), R.EVE[e](s["B"]), "SG11-res")[ix]) for e in R.EVE}  # REV: ESC v2; tanpa REV regresor tren lama
    return dict(q=B.quant_m(pa[ix], M), P=B.pq(std(pb[ix]), rh, M), n=len(pa), k=len(ix), H1=H["E1 SG11"], Hm=min(H[e] for e in R.EMAX),
                idx=G.index_leak(len(pa), len(ix)))
def code(q, P):
    tot, ideal = 0, 0.0
    for k in range(M):
        P0, P1 = B.plane_probs(P, q, k, M); b = (q >> (M - 1 - k)) & 1
        ideal += float(-np.log2(np.where(b == 0, P0, P1) / (P0 + P1)).sum()); tot += KB.code_plane2(b, np.log(P0 / P1), k, "irr")
    io = -np.log2(P[np.arange(len(q)), q])
    return tot, ideal, io.sum() + math.sqrt(len(q) * io.var()) * norm.ppf(1 - 1e-3) + 0.5 * math.log2(len(q))
FX = B.fixed(M)
def ells(H1, Hm, tot, idx):
    return dict(l_E1_beku=H1 - tot - idx - FX, l_Emax_beku=Hm - tot - idx - FX, l_E1_sek=H1 - tot - FX, l_Emax_sek=Hm - tot - FX)
def run_d0(args):
    sc, f = args; s = sess(sc, f, ALL); tot, ideal, na = code(s["q"], s["P"])
    return dict(sesi=sc, f=f, n=s["n"], k=s["k"], r_subset=RS[(sc, f)], H_E1=s["H1"], H_Emax=s["Hm"], bocor_indeks=s["idx"],
                bocor_nyata=tot, f_kode=tot / ideal, **ells(s["H1"], s["Hm"], tot, s["idx"]))
SESH = {(sc, f): sess(sc, f, HQ) for sc in HQ for f in FS}
def run_d4(args):
    K, i, f = args
    sub = [SESH[(HQ[j], f)] for j in np.random.default_rng([SEED, K, i]).integers(0, len(HQ), K)]
    q = np.concatenate([s["q"] for s in sub]); P = np.concatenate([s["P"] for s in sub]); tot, ideal, na = code(q, P)
    H1, Hm, ix = (sum(s[c] for s in sub) for c in ("H1", "Hm", "idx"))
    return dict(K=K, urutan=i, f=f, k=len(q), n_asli=sum(s["n"] for s in sub), bocor_nyata=tot, bocor_indeks=ix, f_kode=tot / ideal,
                lNA_E1_sek=H1 - na - FX, **ells(H1, Hm, tot, ix))
def eve_err(sc, f):
    s = G.SESS[sc]; ix = subset(sc, f); qa = B.quant_m(G.PP[("SG11-res", sc)][0][ix], M)
    return min(sum(bin(int(v)).count("1") for v in (qa ^ B.quant_m(sg_res(R.EVE[e](s["A"]), 11)[ix], M))) for e in R.EVE)
assert abs(RS[(HQ[0], 1.0)] - G.RAB[("SG11-res", HQ[0])]) < 1e-12 and len(subset(HQ[0], 0.3)) == round(0.3 * len(G.PP[("SG11-res", HQ[0])][0]))

def main():
    from concurrent.futures import ProcessPoolExecutor
    sys.stdout.reconfigure(encoding="utf-8"); t0 = time.time(); med = lambda v: float(np.median(v))
    with ProcessPoolExecutor(4) as ex:
        d0 = list(ex.map(run_d0, [(sc, f) for sc in ALL for f in FS]))
        d4 = list(ex.map(run_d4, [(K, i, f) for K in KS for i in range(NSEQ) for f in FS]))
    write_csv(G.OUT / "d0_per_sesi.csv", d0); write_csv(G.OUT / "d4_per_urutan.csv", d4)
    desc = []
    for f in FS + (1.0,):
        eb = sum(sum(bin(int(v)).count("1") for v in (B.quant_m(G.PP[("SG11-res", sc)][0][subset(sc, f)], M) ^ B.quant_m(G.PP[("SG11-res", sc)][1][subset(sc, f)], M))) for sc in ALL)
        ee = sum(eve_err(sc, f) for sc in ALL); nb = sum(M * len(subset(sc, f)) for sc in ALL); ntot = sum(len(G.SESS[sc]["A"]) for sc in ALL)
        S = [sess(sc, f, ALL) for sc in ALL]
        desc.append(dict(f=f, median_r=med([RS[(sc, f)] for sc in ALL]), median_r_HQ=med([RS[(sc, f)] for sc in HQ]), KDR_bob=eb / nb, KDR_eve_filter_min=ee / nb,
                         H_Emax_per_pasang_asli=sum(s["Hm"] for s in S) / ntot, H_E1_per_pasang_asli=sum(s["H1"] for s in S) / ntot))
    write_csv(G.OUT / "deskriptif.csv", desc)
    cells = []
    for K in KS:
        for f in FS:
            rs = [r for r in d4 if r["K"] == K and r["f"] == f]
            cells.append(dict(K=K, f=f, **{c: float(np.mean([r[c] >= TARGET for r in rs])) for c in ("l_E1_beku", "l_Emax_beku", "l_E1_sek", "l_Emax_sek")},
                              med_l_E1_beku=med([r["l_E1_beku"] for r in rs]), med_l_E1_sek=med([r["l_E1_sek"] for r in rs]), med_lNA_E1_sek=med([r["lNA_E1_sek"] for r in rs]),
                              med_f=med([r["f_kode"] for r in rs]), menit=med([r["n_asli"] for r in rs]) * 2 / 60))
    write_csv(G.OUT / "ringkasan.csv", cells)
    def best(c):
        ok = [x for x in cells if x[c] >= 0.9]; return min(ok, key=lambda x: (x["K"], -x["f"])) if ok else None
    yn = lambda b: f"BOLEH: K = {b['K']}, f = {b['f']}, sekitar {b['menit']:.0f} menit kontak (optimistis, terbaik dari 12 sel)" if b else "TIDAK BOLEH"
    d1, d3 = desc[1], desc[3]
    X3 = d1["median_r"] - d3["median_r"] >= 0.1 and d1["KDR_eve_filter_min"] >= d1["KDR_bob"]
    cnt = {c: {f: sum(r[c] >= TARGET for r in d0 if r["f"] == f) for f in FS} for c in ("l_E1_beku", "l_Emax_beku", "l_E1_sek", "l_Emax_sek")}
    fm = lambda v, d=3: f"{v:.{d}f}"
    td = "\n".join(f"| {x['f']} | {fm(x['median_r'], 2)} | {fm(x['median_r_HQ'], 2)} | {fm(x['KDR_bob'])} | {fm(x['KDR_eve_filter_min'])} | {fm(x['H_E1_per_pasang_asli'])} | {fm(x['H_Emax_per_pasang_asli'])} |" for x in desc)
    tc = "\n".join(f"| {x['K']} | {x['f']} | {fm(x['l_E1_beku'], 2)} | {fm(x['l_Emax_beku'], 2)} | {fm(x['l_E1_sek'], 2)} | {fm(x['l_Emax_sek'], 2)} | {fm(x['med_l_E1_beku'], 1)} | {fm(x['med_l_E1_sek'], 1)} | {fm(x['med_lNA_E1_sek'], 1)} | {fm(x['med_f'])} | {fm(x['menit'], 0)} |" for x in cells)
    txt = f"""# Ringkasan uji 22: seleksi ekskursi

Dibuat otomatis oleh `algoritmabaru/eksperimen/ekskursi.py`. Aturan: `PRAREG.md`. {NSEQ} urutan per K; HQ {", ".join(HQ)}.

## Keputusan

- **X1 (akuntansi beku, indeks dihitung bocor, E1):** {yn(best("l_E1_beku"))}. Robust E-max: {yn(best("l_Emax_beku"))}.
- **X2 (akuntansi sekunder, asumsi indeks tidak bocor, E1):** {yn(best("l_E1_sek"))}. E-max: {yn(best("l_Emax_sek"))}.
- **X3 (seleksi menaikkan resiprositas tanpa memberi keunggulan ke Eve-filter):** {"BOLEH" if X3 else "TIDAK BOLEH"}. Median r f = 0,3: {fm(d1['median_r'], 2)} vs penuh {fm(d3['median_r'], 2)}; KDR Eve-filter (min) {fm(d1['KDR_eve_filter_min'])} vs Bob {fm(d1['KDR_bob'])}.
- **D0 (sesi dengan l >= 128, per f):** {cnt}.

## Deskriptif ALL22 (f = 1,0 adalah PROP tanpa seleksi)

| f | median r | median r HQ | KDR Bob | KDR Eve-filter (min) | H E1 per pasangan asli | H E-max per pasangan asli |
|---|---|---|---|---|---|---|
{td}

## D4 akumulasi HQ, kode nyata irr

| K | f | P beku E1 | P beku E-max | P sek E1 | P sek E-max | median l beku E1 | median l sek E1 | median l NA sek E1 | median f kode | menit |
|---|---|---|---|---|---|---|---|---|---|---|
{tc}
"""
    (G.OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"selesai {time.time() - t0:.0f}s | X1 {yn(best('l_E1_beku'))} | X2 {yn(best('l_E1_sek'))} | X3 {X3}")

if __name__ == "__main__": main()
