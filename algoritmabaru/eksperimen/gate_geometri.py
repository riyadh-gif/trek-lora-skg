# Gate geometri (komponen 5): kalibrasi sintetis, Eve geometri kaya, gate satu pihak.
# Aturan dikunci di hasil/07_gate_geometri/PRAREG.md sebelum script ini ditulis.
# Usage: py -3.14 -I gate_geometri.py <dataset dir> <output dir>
import csv, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import num, write_csv
from geometri import res, passby_reg, grids, fit_single, fit_double, rowcorr

sys.stdout.reconfigure(encoding="utf-8")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
NPERM, ALPHA, TRIALS = 199, 0.05, 200
rng = np.random.default_rng(20261213)

def gate(t, fit_series, targets, G=None):
    """fit_series: deret yang dicocokkan; targets: deret mentah yang residunya diuji. Baris 0 = urutan asli."""
    X1, X2, I, J = G or grids(t); n = len(t)
    idx = np.vstack([np.arange(n)] + [rng.permutation(n) for _ in range(NPERM)])
    Y = fit_series[idx]; Yc = Y - Y.mean(1, keepdims=True)
    RT = [res(x[idx]) for x in targets]
    out = {}
    for fam, F in (("tunggal", fit_single(X1, Yc)), ("ganda", fit_double(X2, I, J, Yc))):
        RF = res(F); out[fam] = np.max([np.abs(rowcorr(RF, rt)) for rt in RT], 0)
    out["gabungan"] = np.maximum(out["tunggal"], out["ganda"])
    return {fam: (float(v[0]), float((1 + np.sum(v[1:] >= v[0])) / (NPERM + 1))) for fam, v in out.items()}

# ---------- Bagian A: kalibrasi sintetis ----------
def synth(n, cond):
    t = np.arange(1.0, n + 1); sh = np.zeros(n); e = rng.normal(0, 4 * np.sqrt(1 - 0.09), n)
    for i in range(n): sh[i] = (0.3 * sh[i-1] if i else 0) + e[i]
    trend = np.full(n, -90.0)
    if cond == "H0b": trend += -0.5 * t
    if cond in ("H1a", "H1b"):
        s = 2.0 if cond == "H1a" else 3.0; t0 = rng.uniform(0.25 * n, 0.75 * n)
        trend += 2.5 * passby_reg(t, np.array([t0]), np.array([s]))[0] + 30
    return t, trend + sh + rng.normal(0, 2, n), trend + sh + rng.normal(0, 2, n)

calib = []
for n in (19, 28, 35, 84):
    G = grids(np.arange(1.0, n + 1))
    for cond in ("H0a", "H0b", "H1a", "H1b"):
        ab = 0
        for _ in range(TRIALS):
            t, A, B = synth(n, cond)
            ab += gate(t, (A + B) / 2, [A, B], G)["gabungan"][1] < ALPHA
        calib.append(dict(n=n, kondisi=cond, laju_abort=ab / TRIALS))
        print(f"kalibrasi n={n} {cond}: {ab / TRIALS:.3f}", flush=True)
write_csv(OUT / "kalibrasi.csv", calib)
cal = {(c["n"], c["kondisi"]): c["laju_abort"] for c in calib}
false_ok = all(cal[(n, h)] <= 0.10 for n in (19, 28, 35, 84) for h in ("H0a", "H0b"))
power_ok = all(cal[(n, h)] >= 0.8 for n in (28, 35, 84) for h in ("H1a", "H1b"))
D1 = "GATE VALID" if false_ok and power_ok else "TIDAK TERKALIBRASI" if not false_ok else "DAYA KURANG"

# ---------- Bagian B dan C: data nyata ----------
with open(DATA / "manifest.csv", encoding="utf-8") as f: manifest = list(csv.DictReader(f))
real = []
for m in manifest:
    rows = [r for r in csv.DictReader(open(DATA / m["ab_csv"], encoding="utf-8")) if num(r["rssi_alice"]) != 0 and num(r["rssi_bob"]) != 0]
    t = np.array([float(r["round"]) for r in rows]); A = np.array([num(r["rssi_alice"]) for r in rows]); B = np.array([num(r["rssi_bob"]) for r in rows])
    G = grids(t)
    j, a, b = gate(t, (A + B) / 2, [A, B], G), gate(t, A, [A], G), gate(t, B, [B], G)
    real.append(dict(scenario=m["scenario"], link=m["link"], mobility=m["mobility"], n=len(t),
                     r_tunggal=j["tunggal"][0], p_tunggal=j["tunggal"][1], r_ganda=j["ganda"][0], p_ganda=j["ganda"][1],
                     r_gabungan=j["gabungan"][0], p_gabungan=j["gabungan"][1], p_alice=a["gabungan"][1], p_bob=b["gabungan"][1],
                     abort_gabungan=j["gabungan"][1] < ALPHA, abort_alice=a["gabungan"][1] < ALPHA, abort_bob=b["gabungan"][1] < ALPHA))
    print(f"{m['scenario']}: p gabungan {j['gabungan'][1]:.3f}, Alice {a['gabungan'][1]:.3f}, Bob {b['gabungan'][1]:.3f}", flush=True)
write_csv(OUT / "gate_nyata.csv", real)
R = {r["scenario"]: r for r in real}
SWEET = ("C", "P", "R")
keep = [s for s in SWEET if not R[s]["abort_gabungan"]]
D2 = "BERTAHAN" if len(keep) == 3 else "GUGUR" if not keep else f"MENYUSUT KE {', '.join(keep)}"
agree_a = sum(r["abort_alice"] == r["abort_gabungan"] for r in real); agree_b = sum(r["abort_bob"] == r["abort_gabungan"] for r in real)
D3 = "SATU PIHAK BISA DIPAKAI" if agree_a >= 20 and agree_b >= 20 else "TIDAK BISA DIPAKAI"

ctab = "\n".join(f"| {n} | " + " | ".join(f"{cal[(n, h)]:.3f}" for h in ("H0a", "H0b", "H1a", "H1b")) + " |" for n in (19, 28, 35, 84))
rtab = "\n".join(f"| {r['scenario']} | {r['link']} {r['mobility']} | {r['n']} | {r['r_tunggal']:.2f} ({r['p_tunggal']:.3f}) | {r['r_ganda']:.2f} ({r['p_ganda']:.3f}) | {r['p_gabungan']:.3f} | {r['p_alice']:.3f} | {r['p_bob']:.3f} | {'ABORT' if r['abort_gabungan'] else '-'} |" for r in real)
aborted = ", ".join(r["scenario"] for r in real if r["abort_gabungan"]) or "-"
txt = f"""# Ringkasan gate geometri

Dibuat otomatis oleh `algoritmabaru/eksperimen/gate_geometri.py`. Aturan dikunci di `PRAREG.md`. 199 permutasi, abort jika p < 0,05.

## A. Kalibrasi sintetis (laju abort, {TRIALS} sesi per sel)

| n | H0a tanpa tren | H0b tren linear | H1a papasan s=2 | H1b papasan s=3 |
|---|---|---|---|---|
{ctab}

**D1: {D1}** (valid jika abort palsu <= 0,10 di H0 semua n dan daya >= 0,8 di H1 untuk n >= 28)

## B dan C. Data nyata (r dan p; gate gabungan = tunggal + ganda)

| Sesi | skenario | n | papasan tunggal r (p) | papasan ganda r (p) | p gabungan | p Alice saja | p Bob saja | keputusan |
|---|---|---|---|---|---|---|---|---|
{rtab}

Sesi abort (gate gabungan): {aborted}.

**D2 (sweet spot C, P, R): {D2}**

**D3: {D3}** (Alice saja sama dengan gabungan di {agree_a}/22 sesi, Bob saja {agree_b}/22; syarat >= 20/22 masing-masing)

File: `kalibrasi.csv`, `gate_nyata.csv`.

Keterbatasan: hanya dua keluarga geometri; fit tergrid; null permutasi mengabaikan autokorelasi residu (lihat kalibrasi H0); data sintetis Gaussian.
"""
(OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
print(f"D1 {D1}; D2 {D2}; D3 {D3} (Alice {agree_a}/22, Bob {agree_b}/22); abort: {aborted}")
