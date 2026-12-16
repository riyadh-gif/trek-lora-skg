# Gate kualitas biner G1 (blok k sampel acak diungkap, terima jika r_k >= tau) untuk akumulasi D4.
# Aturan dikunci di hasil/11_gate_kualitas/PRAREG.md sebelum script ini ditulis.
# Usage: py -3.14 -I gate_kualitas.py <dataset dir> <output dir>
import math, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import acf, sg_res, load_sessions, write_csv, quant, leak_per_sample, std

sys.stdout.reconfigure(encoding="utf-8")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
M, EPS, TARGET, R_ROUNDS, DT, NSIM, SEED, KMAX, RHAT, G = 3, 2.0**-20, 128.0, 8, 2.0, 20000, 20261212, 40, 0.7, 5
FIXED = math.log2(R_ROUNDS / EPS) + math.log2(R_ROUNDS + 1) + 2 * math.log2(1 / EPS)
GEOM_OUT = {"N", "O", "J", "H"}
MAIN = (10, 0.6)
GRID = [(k, t) for k in (6, 10, 15) for t in (0.5, 0.6, 0.7)]

SES = []
for s in load_sessions(DATA):
    rA, rB = sg_res(s["A"], 11), sg_res(s["B"], 11); n = len(rA)
    ra, rb = acf(rA, 1), acf(rB, 1)
    ratio = min(1.0, max(3.0 / n, (1 - ra*rb) / (1 + ra*rb)))
    lk = leak_per_sample(quant(rA), std(rB), RHAT)
    SES.append(dict(sc=s["sc"], n=n, ratio=ratio, r=float(np.corrcoef(rA, rB)[0, 1]),
                    zA=std(rA), zB=std(rB), lk=lk, net_full=ratio * n * M - float(lk.sum())))

def offsets(e, k, tau):
    # per posisi u: (diterima, kontribusi bersih, kebocoran sisa); tanpa posisi valid -> satu entri tolak
    n, out = e["n"], []
    for u in range(n - k + 1):
        a, b = e["zA"][u:u+k], e["zB"][u:u+k]
        rk = float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else 0.0
        lo, hi = max(0, u - G), min(n, u + k + G); nrem = n - (hi - lo)
        lrem = float(e["lk"].sum() - e["lk"][lo:hi].sum())
        acc = rk >= tau and nrem >= 5
        out.append((acc, (e["ratio"] * nrem * M - lrem) if acc else 0.0, lrem if acc else 0.0))
    return out or [(False, 0.0, 0.0)]

# ---------- self-check ----------
_e = dict(n=30, ratio=1.0, zA=np.arange(30.0), zB=np.arange(30.0), lk=np.ones(30))
_o = offsets(_e, 10, 0.6)
assert len(_o) == 21 and all(a for a, _, _ in _o)
assert abs(_o[10][1] - (10 * 3 - 10)) < 1e-9 and abs(_o[0][1] - (15 * 3 - 15)) < 1e-9
assert offsets(dict(n=8, ratio=1.0, zA=np.ones(8), zB=np.ones(8), lk=np.ones(8)), 10, 0.6) == [(False, 0.0, 0.0)]

def tables(pool, mode, k=None, tau=None):
    # matriks kontribusi C[i, u], kebocoran L[i, u], jumlah posisi nu[i], paket gate per pertemuan
    if mode == "G1":
        offs = [offsets(e, k, tau) for e in pool]
    elif mode == "G0":
        offs = [[(True, e["net_full"], float(e["lk"].sum()))] for e in pool]
    else:  # G*
        offs = [[(e["net_full"] > 0, max(e["net_full"], 0.0) if e["net_full"] > 0 else 0.0, float(e["lk"].sum()) if e["net_full"] > 0 else 0.0)] for e in pool]
    W = max(len(o) for o in offs)
    C = np.zeros((len(pool), W)); L = np.zeros((len(pool), W)); A = np.zeros((len(pool), W), bool)
    for i, o in enumerate(offs):
        for u, (a, c, l) in enumerate(o): A[i, u], C[i, u], L[i, u] = a, c, l
    return C, L, A, np.array([len(o) for o in offs])

def simulate(pool, mode, idx, U, k=None, tau=None):
    C, L, A, nu = tables(pool, mode, k, tau)
    u = np.minimum((U * nu[idx]).astype(int), nu[idx] - 1)
    c, l = C[idx, u], L[idx, u]
    n = np.array([e["n"] for e in pool], float)[idx] + (1 if mode == "G1" else 0)  # +1 paket pengungkapan blok
    key = c.cumsum(1) - FIXED; ok = key >= TARGET
    hit = ok.any(1); f = ok.argmax(1)[hit]; rows = np.arange(len(idx))[hit]
    E = np.where(hit, ok.argmax(1) + 1, 0)
    mins = (np.array([e["n"] for e in pool], float)[idx]).cumsum(1)[rows, f] * DT / 60
    pk = n.cumsum(1)[rows, f] + np.ceil((l.cumsum(1)[rows, f] + math.log2(R_ROUNDS / EPS)) / 160)
    med = lambda a: float(np.median(a)) if len(a) else math.inf
    return dict(p_capai=float(hit.mean()), med_E=med(E[hit]), p90_E=(float(np.percentile(E[hit], 90)) if hit.any() else math.inf),
                med_menit=med(mins), med_paket=med(pk), kunci_per_jam=(636 / med(pk)) if hit.any() else 0.0,
                frac_terima=float(A[idx, u].mean())), E

POOLS = {"TANPA_GEOM": [e for e in SES if e["sc"] not in GEOM_OUT]}
POOLS["HQ"] = [e for e in POOLS["TANPA_GEOM"] if e["r"] >= 0.7]
POOLS["ALL22"] = SES
rng = np.random.default_rng(SEED)
RND = {p: (rng.integers(0, len(v), size=(NSIM, KMAX)), rng.random((NSIM, KMAX))) for p, v in POOLS.items()}

runs, store = [], {}
for p, pool in POOLS.items():
    idx, U = RND[p]
    for mode in ("G0", "G*"):
        r, E = simulate(pool, mode, idx, U); runs.append(dict(pool=p, gate=mode, k="-", tau="-", **r)); store[(p, mode)] = E
    for k, tau in GRID:
        r, E = simulate(pool, "G1", idx, U, k, tau); runs.append(dict(pool=p, gate="G1", k=k, tau=tau, **r)); store[(p, "G1", k, tau)] = E
write_csv(OUT / "simulasi.csv", runs)

# akurasi G1 per sesi (pool TANPA_GEOM, bobot sesi sama)
acc_rows = []
for e in POOLS["TANPA_GEOM"]:
    row = dict(sesi=e["sc"], n=e["n"], r=e["r"], bersih_penuh=e["net_full"], berguna=e["net_full"] > 0)
    for k, tau in GRID:
        o = offsets(e, k, tau); row[f"p_terima_k{k}_t{tau}"] = float(np.mean([a for a, _, _ in o]))
    acc_rows.append(row)
write_csv(OUT / "akurasi_per_sesi.csv", acc_rows)
def sens_spec(k, tau):
    key = f"p_terima_k{k}_t{tau}"; U_ = [r[key] for r in acc_rows if r["berguna"]]; B_ = [1 - r[key] for r in acc_rows if not r["berguna"]]
    return (float(np.mean(U_)) if U_ else math.nan), (float(np.mean(B_)) if B_ else math.nan), len(U_), len(B_)

def get(p, g, k="-", tau="-"): return next(r for r in runs if r["pool"] == p and r["gate"] == g and r["k"] == k and r["tau"] == tau)
mainr = get("TANPA_GEOM", "G1", *MAIN)
dec = ("GATE MENYELAMATKAN POOL UMUM" if mainr["p_capai"] >= 0.9 else
       "GATE MEMBANTU SEBAGIAN" if mainr["p_capai"] >= 0.5 else "GATE TIDAK CUKUP")
se, sp, nu_, nb_ = sens_spec(*MAIN)
hq1, hq0 = get("HQ", "G1", *MAIN), get("HQ", "G0")
hq_ratio = hq1["med_E"] / hq0["med_E"] if hq0["med_E"] < math.inf else math.nan
gs = get("TANPA_GEOM", "G*")
or_ratio = mainr["med_E"] / gs["med_E"] if (mainr["p_capai"] > 0 and gs["p_capai"] > 0) else math.nan

fig, ax = plt.subplots(figsize=(7, 4)); xs = np.arange(1, KMAX + 1)
for (key, lab, c, ls) in ((("TANPA_GEOM", "G0"), "TANPA_GEOM, tanpa gate", "C3", "-"), (("TANPA_GEOM", "G1", *MAIN), "TANPA_GEOM, G1 k=10 tau=0,6", "C2", "-"),
                          (("TANPA_GEOM", "G*"), "TANPA_GEOM, gate orakel", "C2", ":"), (("HQ", "G0"), "HQ, tanpa gate", "C0", "-"), (("HQ", "G1", *MAIN), "HQ, G1", "C0", "--")):
    Ea = store[key]; ax.step(xs, [np.mean((Ea > 0) & (Ea <= x)) for x in xs], where="post", color=c, ls=ls, label=lab)
ax.axhline(0.9, color="grey", ls=":", lw=1)
ax.set_xlabel("jumlah pertemuan"); ax.set_ylabel("P(kunci 128 bit tercapai)"); ax.set_ylim(0, 1.02); ax.legend(fontsize=7, loc="lower right")
ax.set_title("Gate kualitas G1 pada akumulasi D4 (rhat 0,7)", fontsize=9)
fig.tight_layout(); fig.savefig(OUT / "gate_kualitas.png", dpi=150); plt.close(fig)

def fm(v, d=1): return "inf" if v == math.inf else ("nan" if isinstance(v, float) and math.isnan(v) else f"{v:.{d}f}")
tab = "\n".join(f"| {r['pool']} | {r['gate']} | {r['k']} | {r['tau']} | {r['frac_terima']:.2f} | {r['p_capai']:.3f} | {fm(r['med_E'])} | {fm(r['p90_E'])} | {fm(r['med_menit'])} | {fm(r['med_paket'], 0)} | {r['kunci_per_jam']:.2f} |" for r in runs)
sstab = "\n".join(f"| {k} | {t} | {sens_spec(k, t)[0]:.2f} | {sens_spec(k, t)[1]:.2f} |" for k, t in GRID)
ptab = "\n".join(f"| {r['sesi']} | {r['n']} | {r['r']:.2f} | {r['bersih_penuh']:.1f} | {'ya' if r['berguna'] else 'tidak'} | {r['p_terima_k10_t0.6']:.2f} |" for r in acc_rows)
txt = f"""# Ringkasan uji 11: gate kualitas biner untuk akumulasi D4

Dibuat otomatis oleh `algoritmabaru/eksperimen/gate_kualitas.py`. Aturan dikunci di `PRAREG.md`. {NSIM} urutan, seed {SEED}, K maks {KMAX}, rhat {RHAT}, guard g = {G}, biaya tetap sekali {FIXED:.1f} bit.

## Keputusan (G1 k = 10, tau = 0,6, pool TANPA_GEOM): **{dec}**

- P(kunci dalam 40 pertemuan) = {mainr['p_capai']:.3f}; median E {fm(mainr['med_E'])}; median kontak {fm(mainr['med_menit'])} menit; {mainr['kunci_per_jam']:.2f} kunci per jam (batas duty cycle); fraksi pertemuan diterima {mainr['frac_terima']:.2f}.
- Aturan: menyelamatkan jika P >= 0,9; membantu sebagian jika 0,5 <= P < 0,9; tidak cukup jika P < 0,5.

## Kriteria pendukung

- Akurasi G1 (k 10, tau 0,6; {nu_} sesi berguna, {nb_} tidak berguna): sensitivitas {se:.2f}, spesifisitas {sp:.2f}.
- Biaya di HQ: median E G1 {fm(hq1['med_E'])} vs tanpa gate {fm(hq0['med_E'])}, rasio {fm(hq_ratio, 2)} (**{'wajar' if hq_ratio <= 1.5 else 'tidak wajar'}**; ambang 1,5).
- Jarak ke gate orakel (TANPA_GEOM): G* P = {gs['p_capai']:.3f}, median E {fm(gs['med_E'])}; rasio median E G1/G* = {fm(or_ratio, 2)}.

## Akurasi G1 per (k, tau), pool TANPA_GEOM

| k | tau | sensitivitas | spesifisitas |
|---|---|---|---|
{sstab}

## Semua konfigurasi

| Pool | Gate | k | tau | fraksi diterima | P(capai dalam 40) | median E | persentil 90 E | median menit | median paket | kunci/jam |
|---|---|---|---|---|---|---|---|---|---|---|
{tab}

## Per sesi (TANPA_GEOM)

| Sesi | n | r | bersih penuh (bit) | berguna | P(terima) G1 k10 tau0,6 |
|---|---|---|---|---|---|
{ptab}

File: `simulasi.csv`, `akurasi_per_sesi.csv`, `gate_kualitas.png`.

Keterbatasan: sama dengan uji 10 (information spectrum, entropi n_eff x 3, pertemuan independen, distribusi 22 sesi); variasi antar-penarikan hanya dari posisi blok u; tau 0,6 dipilih dengan informasi post hoc uji 10; guard g = 5 heuristik; abort dini tidak dimodelkan.
"""
(OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
print(f"{dec}: {mainr}\nsens {se:.2f} spec {sp:.2f}; HQ ratio {fm(hq_ratio,2)}; G* {gs['p_capai']:.3f} medE {fm(gs['med_E'])}")
