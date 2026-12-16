# Uji Eve pada sesi sweet spot: Eve terukur dan Eve geometri oracle. Aturan dikunci di hasil/06_uji_eve/PRAREG.md.
# Usage: py -3.14 -I uji_eve.py <dataset dir> <output dir>
import csv, math, sys, warnings
from pathlib import Path
import numpy as np
from scipy.optimize import curve_fit
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import sg_res, i_soft, num, write_csv

sys.stdout.reconfigure(encoding="utf-8")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
PRIMARY, SESSIONS, NPERM, M = ("N", "C"), ("B", "C", "D", "L", "M", "N"), 2000, 3
rng = np.random.default_rng(20261212)

def load(sc):
    ab = {r["round"]: r for r in csv.DictReader(open(DATA / "ab" / f"{sc}.csv", encoding="utf-8"))}
    ev = {r["round"]: r for r in csv.DictReader(open(DATA / "eve" / f"{sc}.csv", encoding="utf-8"))}
    rows = [(int(k), num(ab[k]["rssi_alice"]), num(ab[k]["rssi_bob"]), num(ev[k]["eve_rssi_of_alice"]), num(ev[k]["eve_rssi_of_bob"]))
            for k in ab if k in ev]
    rows = sorted(r for r in rows if all(v != 0 for v in r[1:]))
    return np.array(rows, dtype=float)

def corr(a, b): return float(np.corrcoef(a, b)[0, 1])

def max_abs_r(cands, targets): return max(abs(corr(c, t)) for c in cands for t in targets)

def passby(t, p0, g, t0, s): return p0 - 10 * g * np.log10(np.sqrt((t - t0)**2 + s**2))

def fit_geometry(t, y):
    best = None
    for t0 in np.linspace(t.min(), t.max(), 7):
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                p, _ = curve_fit(passby, t, y, p0=[y.max(), 2.0, t0, 3.0],
                                 bounds=([-200, 0.5, t.min() - len(t), 0.5], [0, 8, t.max() + len(t), 3 * len(t)]), maxfev=20000)
            sse = float(np.sum((passby(t, *p) - y)**2))
            if best is None or sse < best[0]: best = (sse, p)
        except RuntimeError:
            continue
    return None if best is None else best[1]

# self-check: model papasan terpasang kembali pada data sintetis tanpa noise
_t = np.arange(40.0); _p = (-60.0, 2.5, 20.0, 4.0)
_fit = fit_geometry(_t, passby(_t, *_p))
assert _fit is not None and np.allclose(passby(_t, *_fit), passby(_t, *_p), atol=0.05)
assert max_abs_r([np.array([1.0, 2, 3, 4])], [np.array([4.0, 3, 2, 1])]) > 0.999

rows, curves = [], {}
for sc in SESSIONS:
    d = load(sc); t, A, B, EA, EB = d.T; n = len(t)
    rA, rB, rEA, rEB = (sg_res(x, 11) for x in (A, B, EA, EB))
    eve_c = [rEA, rEB, (rEA + rEB) / 2]
    r_ab = corr(rA, rB); r_e = max_abs_r(eve_c, [rA, rB])
    null = np.percentile([max_abs_r([rng.permutation(c) for c in eve_c], [rA, rB]) for _ in range(NPERM)], 95)
    p = fit_geometry(t, (A + B) / 2)
    if p is None: r_g, g_res = math.nan, None
    else:
        g_res = sg_res(passby(t, *p), 11)
        r_g = max_abs_r([g_res], [rA, rB]) if np.std(g_res) > 1e-9 else 0.0
    r_eve = max(r_e, 0.0 if math.isnan(r_g) else r_g)
    RB, RE = i_soft(max(r_ab, 0.0), M), i_soft(r_eve, M)
    rows.append(dict(scenario=sc, primer=sc in PRIMARY, n=n, r_ab=r_ab, r_eve_measured=r_e, null95_max6=float(null),
                     r_geo_oracle=r_g, geo_gamma=(p[1] if p is not None else math.nan), R_B=RB, R_E=RE, R_net=RB - RE,
                     net_frac=(RB - RE) / RB if RB > 0 else math.nan))
    curves[sc] = (t, A, B, None if p is None else passby(t, *p))
write_csv(OUT / "uji_eve.csv", rows)

P = [r for r in rows if r["primer"]]
nyata = all(r["r_eve_measured"] <= 0.5 and r["r_geo_oracle"] <= 0.5 and r["net_frac"] >= 0.5 for r in P)
ilusi = any(max(r["r_eve_measured"], r["r_geo_oracle"]) >= r["r_ab"] - 0.1 or r["net_frac"] <= 0.2 for r in P)
dec = "SWEET SPOT NYATA" if nyata else "SWEET SPOT ILUSI" if ilusi else "SEBAGIAN"

fig, axs = plt.subplots(2, 3, figsize=(11, 6))
for ax, sc in zip(axs.flat, SESSIONS):
    t, A, B, g = curves[sc]
    ax.plot(t, A, ".-", ms=3, lw=0.7, label="Alice"); ax.plot(t, B, ".-", ms=3, lw=0.7, label="Bob")
    if g is not None: ax.plot(t, g, "k--", lw=1, label="model papasan")
    rr = next(r for r in rows if r["scenario"] == sc)
    ax.set_title(f"{sc}: r_AB {rr['r_ab']:.2f}, r_E {rr['r_eve_measured']:.2f}, r_G {rr['r_geo_oracle']:.2f}", fontsize=8)
    ax.tick_params(labelsize=7)
axs[0, 0].legend(fontsize=6); fig.suptitle(f"Uji Eve (residu Savitzky-Golay 11); keputusan: {dec}", fontsize=10)
fig.tight_layout(); fig.savefig(OUT / "uji_eve.png", dpi=150); plt.close(fig)

tab = "\n".join(f"| {r['scenario']}{' (primer)' if r['primer'] else ''} | {r['n']} | {r['r_ab']:.2f} | {r['r_eve_measured']:.2f} | {r['null95_max6']:.2f} | {r['r_geo_oracle']:.2f} | {r['R_B']:.3f} | {r['R_E']:.3f} | {r['R_net']:.3f} | {r['net_frac']:.2f} |" for r in rows)
txt = f"""# Ringkasan uji Eve

Dibuat otomatis oleh `algoritmabaru/eksperimen/uji_eve.py`. Aturan dikunci di `PRAREG.md`. Semua pihak memakai residu Savitzky-Golay 11; laju model Gaussian soft 3 bit (estimasi titik).

| Sesi | n | r_AB | r_E terukur (maks 6) | null 95% maks 6 | r_G geometri oracle | R_B (bit/sampel) | R_E | R_net | R_net / R_B |
|---|---|---|---|---|---|---|---|---|---|
{tab}

**Keputusan (N dan C): {dec}**

Aturan: nyata jika untuk N dan C r_E <= 0,5, r_G <= 0,5, dan R_net >= 0,5 R_B; ilusi jika untuk N atau C max(r_E, r_G) >= r_AB - 0,1 atau R_net <= 0,2 R_B; selain itu sebagian.

File: `uji_eve.csv`, `uji_eve.png`.

Keterbatasan: satu Eve terukur di posisi diam; Eve geometri oracle dicocokkan pada data sah; laju orde pertama dari estimasi titik r; n kecil.
"""
(OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
print(dec)
for r in rows: print(r["scenario"], r["n"], round(r["r_ab"], 2), round(r["r_eve_measured"], 2), round(r["null95_max6"], 2), round(r["r_geo_oracle"], 2), round(r["net_frac"], 2))
