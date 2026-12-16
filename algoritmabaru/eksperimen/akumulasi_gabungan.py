# Komponen A versi D4: simpan residu, rekonsiliasi rateless sekali atas gabungan pertemuan, PA sekali.
# Kebocoran dihitung dari residu lapangan (information spectrum, metrik LLR dengan rhat). Aturan: hasil/10_akumulasi_gabungan/PRAREG.md
# Usage: py -3.14 -I akumulasi_gabungan.py <dataset dir> <output dir>
import math, sys
from pathlib import Path
import numpy as np
from scipy.stats import norm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import acf, hv_soft, sg_res, load_sessions, write_csv, quant, leak_bits, std

sys.stdout.reconfigure(encoding="utf-8")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
M, EPS, TARGET, R_ROUNDS, DT, NSIM, SEED, KMAX = 3, 2.0**-20, 128.0, 8, 2.0, 20000, 20261212, 40
FIXED = math.log2(R_ROUNDS / EPS) + math.log2(R_ROUNDS + 1) + 2 * math.log2(1 / EPS)  # hash + transkrip + PA, sekali
GEOM_OUT = {"N", "O", "J", "H"}

# ---------- self-check (sintetis Gaussian) ----------
_g = np.random.default_rng(1); _n = 200000
_x = _g.standard_normal(_n); _y = 0.8 * _x + 0.6 * _g.standard_normal(_n); _q = quant(_x)
assert abs(leak_bits(_q, _y, 0.8) / _n - hv_soft(0.8, 3)[0]) < 0.02
assert leak_bits(_q, _y, 0.5) > leak_bits(_q, _y, 0.8) and leak_bits(_q, _y, 0.95) > leak_bits(_q, _y, 0.8)

ENC = []
for s in load_sessions(DATA):
    rA, rB = sg_res(s["A"], 11), sg_res(s["B"], 11); n = len(rA)
    ra, rb = acf(rA, 1), acf(rB, 1)
    ne = min(1.0, max(3.0 / n, (1 - ra*rb) / (1 + ra*rb))) * n
    r = float(np.corrcoef(rA, rB)[0, 1]); q, y = quant(rA), std(rB)
    e = dict(sc=s["sc"], n=n, ne=ne, r=r, ent=ne * M)
    for name, rh in (("0.5", 0.5), ("0.7", 0.7), ("0.9", 0.9), ("orakel", min(max(r, 0.05), 0.99))):
        e[f"leak_{name}"] = leak_bits(q, y, rh)
    ENC.append(e)

POOLS = {"TANPA_GEOM": [e for e in ENC if e["sc"] not in GEOM_OUT]}
POOLS["HQ"] = [e for e in POOLS["TANPA_GEOM"] if e["r"] >= 0.7]
POOLS["ALL22"] = ENC
VARS = [("rhat0.7", "0.7", False), ("rhat0.5", "0.5", False), ("rhat0.9", "0.9", False), ("orakel", "orakel", False), ("rhat0.7+gate_orakel", "0.7", True)]

def simulate(pool, leak_key, gate, idx):
    n = np.array([e["n"] for e in pool], float)
    use = np.array([(e["r"] >= 0.5) if gate else True for e in pool])
    ent = np.array([e["ent"] for e in pool]) * use
    lk = np.array([e[f"leak_{leak_key}"] for e in pool]) * use
    E_, L_, N_ = ent[idx].cumsum(1), lk[idx].cumsum(1), n[idx].cumsum(1)
    j = np.arange(1, idx.shape[1] + 1)
    key = E_ - L_ - FIXED - (j if gate else 0)
    ok = key >= TARGET
    hit = ok.any(1); first = np.where(hit, ok.argmax(1), -1)
    rows = np.arange(len(idx))[hit]; f = first[hit]
    Ehit = f + 1
    mins = N_[rows, f] * DT / 60
    pk = N_[rows, f] + np.ceil((L_[rows, f] + math.log2(R_ROUNDS / EPS)) / 160)
    return hit, np.where(hit, first + 1, 0), Ehit, mins, pk

rng = np.random.default_rng(SEED)
IDX = {p: rng.integers(0, len(v), size=(NSIM, KMAX)) for p, v in POOLS.items()}
runs, store = [], {}
for p, pool in POOLS.items():
    for vname, lkey, gate in VARS:
        hit, Eall, Eh, mins, pk = simulate(pool, lkey, gate, IDX[p])
        med = lambda a: float(np.median(a)) if len(a) else math.inf
        runs.append(dict(pool=p, varian=vname, n_pool=len(pool), p_capai=float(hit.mean()), med_E=med(Eh), p90_E=(float(np.percentile(Eh, 90)) if len(Eh) else math.inf),
                         med_menit=med(mins), med_paket=med(pk), kunci_per_jam=(636 / med(pk)) if len(pk) else 0.0))
        store[(p, vname)] = Eall
write_csv(OUT / "simulasi.csv", runs)
per = [dict(sesi=e["sc"], n=e["n"], n_eff=e["ne"], r=e["r"], entropi=e["ent"],
            **{f"bersih_{k}": e["ent"] - e[f"leak_{k}"] for k in ("0.5", "0.7", "0.9", "orakel")}) for e in ENC]
write_csv(OUT / "per_pertemuan.csv", per)

def get(p, v): return next(r for r in runs if r["pool"] == p and r["varian"] == v)
def decide(r):
    if r["p_capai"] >= 0.9: return "LAYAK PRAKTIS" if r["med_E"] <= 10 else "LAYAK TERBATAS"
    return "TIDAK LAYAK" if r["p_capai"] < 0.5 else "TIDAK KONKLUSIF"
def mismatch(p):
    a, b = store[(p, "rhat0.7")], store[(p, "orakel")]; m = (a > 0) & (b > 0)
    if not m.any(): return math.nan, "tidak terdefinisi"
    q = float(np.median(a[m]) / np.median(b[m]))
    return q, ("kecil" if q <= 1.2 else "besar" if q > 1.5 else "sedang")
dec = {p: decide(get(p, "rhat0.7")) for p in ("TANPA_GEOM", "HQ")}
mm = {p: mismatch(p) for p in ("TANPA_GEOM", "HQ")}

fig, ax = plt.subplots(figsize=(7, 4)); xs = np.arange(1, KMAX + 1)
for (p, v, c, ls) in (("TANPA_GEOM", "rhat0.7", "C2", "-"), ("TANPA_GEOM", "orakel", "C2", ":"), ("HQ", "rhat0.7", "C0", "-"), ("HQ", "orakel", "C0", ":")):
    Ea = store[(p, v)]; ax.step(xs, [np.mean((Ea > 0) & (Ea <= x)) for x in xs], where="post", color=c, ls=ls, label=f"{p}, {v}")
ax.axhline(0.9, color="grey", ls=":", lw=1); ax.axvline(10, color="grey", ls=":", lw=1)
ax.set_xlabel("jumlah pertemuan (= jendela penyimpanan residu)"); ax.set_ylabel("P(kunci 128 bit tercapai)"); ax.set_ylim(0, 1.02)
ax.set_title("D4: rekonsiliasi rateless gabungan, kebocoran dari residu lapangan", fontsize=9); ax.legend(fontsize=7, loc="lower right")
fig.tight_layout(); fig.savefig(OUT / "akumulasi_gabungan.png", dpi=150); plt.close(fig)

def fm(v, d=1): return "inf" if v == math.inf else f"{v:.{d}f}"
tab = "\n".join(f"| {r['pool']} ({r['n_pool']}) | {r['varian']} | {r['p_capai']:.3f} | {fm(r['med_E'])} | {fm(r['p90_E'])} | {fm(r['med_menit'])} | {fm(r['med_paket'], 0)} | {r['kunci_per_jam']:.2f} |" for r in runs)
ptab = "\n".join(f"| {r['sesi']} | {r['n']} | {r['n_eff']:.1f} | {r['r']:.2f} | {r['entropi']:.1f} | {r['bersih_0.5']:.1f} | {r['bersih_0.7']:.1f} | {r['bersih_0.9']:.1f} | {r['bersih_orakel']:.1f} |" for r in per)
hq = ", ".join(e["sc"] for e in POOLS["HQ"])
txt = f"""# Ringkasan uji 10: akumulasi dengan rekonsiliasi rateless gabungan (komponen A, D4)

Dibuat otomatis oleh `algoritmabaru/eksperimen/akumulasi_gabungan.py`. Aturan dikunci di `PRAREG.md`. {NSIM} urutan, seed {SEED}, K maks {KMAX}, eps_rec = eps_PA = 2^-20, R = {R_ROUNDS}; biaya tetap sekali {FIXED:.1f} bit (hash + transkrip + PA). Pool HQ: {hq}.

## Keputusan (rhat = 0,7, tanpa gate)

- **TANPA_GEOM: {dec['TANPA_GEOM']}** (P = {get('TANPA_GEOM','rhat0.7')['p_capai']:.3f}, median E {fm(get('TANPA_GEOM','rhat0.7')['med_E'])})
- **HQ: {dec['HQ']}** (P = {get('HQ','rhat0.7')['p_capai']:.3f}, median E {fm(get('HQ','rhat0.7')['med_E'])})
- Aturan: LAYAK PRAKTIS jika P(dalam 40) >= 0,9 dan median E <= 10; LAYAK TERBATAS jika P >= 0,9 dan median E > 10; TIDAK LAYAK jika P < 0,5; selain itu TIDAK KONKLUSIF.

## Penalti LLR tidak cocok (median E rhat 0,7 / orakel)

- TANPA_GEOM: {mm['TANPA_GEOM'][0]:.2f} ({mm['TANPA_GEOM'][1]}); HQ: {mm['HQ'][0]:.2f} ({mm['HQ'][1]}). Kecil jika <= 1,2; besar jika > 1,5.

## Semua varian

| Pool (jumlah sesi) | Varian | P(capai dalam 40) | median E | persentil 90 E | median menit kontak | median paket Alice | kunci/jam (batas duty cycle) |
|---|---|---|---|---|---|---|---|
{tab}

## Per pertemuan (bit; bersih = n_eff x 3 - kebocoran lapangan)

| Sesi | n | n_eff | r | entropi | bersih rhat 0,5 | bersih rhat 0,7 | bersih rhat 0,9 | bersih orakel |
|---|---|---|---|---|---|---|---|---|
{ptab}

File: `simulasi.csv`, `per_pertemuan.csv`, `akumulasi_gabungan.png`.

Keterbatasan: information spectrum = dekoder ideal, bukan kode rateless nyata; entropi n_eff x 3 di bawah Eve tren; pertemuan independen dari pasangan yang sama dengan distribusi 22 sesi pasangan berbeda; pool HQ kecil; kuantisasi peringkat in-sample; Eve geometri tidak ditangani.
"""
(OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
print(f"TANPA_GEOM: {dec['TANPA_GEOM']} {get('TANPA_GEOM','rhat0.7')}\nHQ: {dec['HQ']} {get('HQ','rhat0.7')}\nmismatch {mm}")
