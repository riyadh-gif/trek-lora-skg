# Uji 16: robustness T4 terhadap definisi Eve. Aturan: hasil/16_robust_eve/PRAREG.md
# Usage: py -3.14 -I eve_robust.py <dataset dir> <output dir>
import csv, math, sys
from pathlib import Path
import numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.signal import savgol_filter
sys.path.insert(0, str(Path(__file__).resolve().parent))
import baseline as G  # data, preprocessing, neraca ESC v1 Gerbang 2
from common import sg_res, kalman_res, hv_soft, h_cert, REV, std, write_csv, num

B, M = G.B, G.M
EVE = {"E1 SG11": lambda x: x - sg_res(x, 11), "E2 SG7": lambda x: x - sg_res(x, 7),
       "E3 SG15": lambda x: x - sg_res(x, min(15, len(x) - (1 - len(x) % 2))),
       "E4 MA9": lambda x: uniform_filter1d(x, 9, mode="nearest"),
       "E5 Kalman": lambda x: x - kalman_res(x, 0.01),
       "E6 poly2": lambda x: np.polyval(np.polyfit(np.arange(len(x)), x, 2), np.arange(len(x)))}
# REV: sertifikat berlaku untuk Eve yang resolusinya tidak lebih halus dari jendela detrending 11 (asumsi Methods 2.1);
# E2 SG7, E4 MA9, E5 Kalman (resolusi lebih halus) tetap dihitung dan dilaporkan sebagai Eve tempat TREK ABORT
EMAX = ("E1 SG11", "E3 SG15", "E6 poly2") if REV else tuple(EVE)

def H_given(pa, pb, X):
    R, pred = G.mult_corr(pa, X)
    return min(G.neff(pa, pb) * h_cert(G.r_up(R, G.neff(pa, pred)), M), len(pa) * M)

def H_tren(pre, sc, e):
    s = G.SESS[sc]; pa, pb, _ = G.PP[(pre, sc)]
    return H_given(pa, pb, G.eve_X(EVE[e](s["A"]), EVE[e](s["B"]), pre))

def ideal_pool(pre, scs):
    q, P, ex = [], [], 0
    for sc in scs:
        pa, pb, e = G.PP[(pre, sc)]; ex += e
        rh = float(np.clip(np.median([G.RAB[(pre, o)] for o in scs if o != sc]), 0.05, 0.99))
        q.append(B.quant_m(pa, M)); P.append(B.pq(std(pb), rh, M))
    q, P = np.concatenate(q), np.concatenate(P); ideal = float(ex)
    for k in range(M):
        P0, P1 = B.plane_probs(P, q, k, M); b = (q >> (M - 1 - k)) & 1
        ideal += float(-np.log2(np.where(b == 0, P0, P1) / (P0 + P1)).sum())
    return ideal

# ---------- Eve terukur (EVE6) ----------
EPRE = {"mentah": lambda x: x - x.mean(), "SG11-res": lambda x: sg_res(x, 11),
        "SG95": lambda x: savgol_filter(x, 9, 5), "KAL-smooth": G.kal_smooth}
man = {r["scenario"]: r for r in csv.DictReader(open(G.DATA / "manifest.csv", encoding="utf-8"))}
def eve_rows(sc):
    ab = list(csv.DictReader(open(G.DATA / man[sc]["ab_csv"], encoding="utf-8")))
    ev = list(csv.DictReader(open(G.DATA / man[sc]["eve_csv"], encoding="utf-8")))
    assert len(ab) == len(ev), sc
    k = [i for i in range(len(ab)) if all(num(v) != 0 for v in (ab[i]["rssi_alice"], ab[i]["rssi_bob"], ev[i]["eve_rssi_of_alice"], ev[i]["eve_rssi_of_bob"]))]
    c = lambda rows, key: np.array([num(rows[i][key]) for i in k])
    return c(ab, "rssi_alice"), c(ab, "rssi_bob"), c(ev, "eve_rssi_of_alice"), c(ev, "eve_rssi_of_bob")

def H_terukur(pre, sc):
    a, b, ea, eb = eve_rows(sc); pa, pb, _ = G.PRE[pre](a, b)
    return min((H_given(pa, pb, np.column_stack([g(ea), g(eb)])) for g in EPRE.values())), len(pa)

# ---------- self-check ----------
_x = np.random.default_rng(1).standard_normal(40).cumsum()
assert all(len(f(_x)) == 40 for f in EVE.values())
assert H_given(_x - _x.mean(), _x - _x.mean(), np.column_stack([_x, _x])) < 0.5  # Eve tahu deretnya sendiri: H hampir nol

def main():
    sys.stdout.reconfigure(encoding="utf-8")
    OUT = G.OUT; rows, dec = [], {}
    Hs = {(p, sc, e): H_tren(p, sc, e) for p in G.PRE for sc in G.ORDER for e in EVE}
    defs = list(EVE) + ["E-max"]
    for pool, scs in G.POOLS.items():
        n = sum(len(G.PP[("mentah", sc)][0]) for sc in scs)
        for p in G.PRE:
            tot = {e: sum(Hs[(p, sc, e)] for sc in scs) for e in EVE}
            tot["E-max"] = sum(min(Hs[(p, sc, e)] for e in EMAX) for sc in scs)
            ideal = ideal_pool(p, scs); fx = B.fixed(M)
            for e in defs:
                s = (tot[e] - ideal) / n
                rows.append(dict(pool=pool, eve=e, prep=p, n=n, H_per_pasang=tot[e] / n, s_ideal=s, n_star_ideal=G.nstar(s, fx)))
    for p in G.PRE:
        hn = [H_terukur(p, sc) for sc in ("B", "C", "D", "L", "M", "N")]
        rows.append(dict(pool="EVE6", eve="terukur", prep=p, n=sum(x[1] for x in hn), H_per_pasang=sum(x[0] for x in hn) / sum(x[1] for x in hn),
                         s_ideal=math.nan, n_star_ideal=math.nan))
    write_csv(OUT / "per_definisi.csv", rows)
    hp = lambda pool, e, p: next(r["H_per_pasang"] for r in rows if r["pool"] == pool and r["eve"] == e and r["prep"] == p)
    checks = [("ALL22", e) for e in defs] + [("EVE6", "terukur")]
    t4 = {c: min(hp(*c, p) for p in G.RESID) > max(hp(*c, p) for p in G.SMOOTH) for c in checks}
    win = {e: max(G.PRE, key=lambda p: hp("ALL22", e, p)) for e in defs}
    T4r = "BOLEH (robust)" if all(t4.values()) else "BERSYARAT; gagal di: " + ", ".join(f"{c[0]} {c[1]}" for c, v in t4.items() if not v)
    T4s = "BOLEH" if all(w == "SG11-res" for w in win.values()) else "TIDAK BOLEH; pemenang per definisi: " + "; ".join(f"{e}: {w}" for e, w in win.items())
    hq = next((r for r in rows if r["pool"] == "HQ" and r["eve"] == "E-max" and r["prep"] == "SG11-res"), None)
    T3r = "dipertahankan" if hq and hq["n_star_ideal"] < math.inf else "GUGUR"
    fm = lambda v: "inf" if v == math.inf else ("-" if isinstance(v, float) and math.isnan(v) else (f"{v:.3f}" if isinstance(v, float) else str(v)))
    def grid(pool, ds):
        head = "| Preprocessing | " + " | ".join(ds) + " |\n|---|" + "---|" * len(ds)
        return head + "\n" + "\n".join(f"| {p} | " + " | ".join(fm(hp(pool, e, p)) for e in ds) + " |" for p in G.PRE)
    nst = "\n".join(f"| {r['eve']} | {fm(r['s_ideal'])} | {fm(r['n_star_ideal'])} |" for r in rows if r["pool"] == "HQ" and r["prep"] == "SG11-res")
    txt = f"""# Ringkasan uji 16: robustness T4 terhadap definisi Eve

Dibuat otomatis oleh `algoritmabaru/eksperimen/eve_robust.py`. Aturan dikunci di `PRAREG.md`.

## Keputusan

- **T4-robust (residu > penghalus):** {T4r}.
- **T4-SG11 (SG11-res tertinggi):** {T4s}.
- **T3-robust (anggaran berhingga PROP-ideal HQ di E-max):** {T3r}.

## H per pasangan, ALL22

{grid("ALL22", defs)}

## H per pasangan, TANPA_GEOM

{grid("TANPA_GEOM", defs)}

## H per pasangan, HQ

{grid("HQ", defs)}

## Eve terukur (EVE6)

{grid("EVE6", ["terukur"])}

## Anggaran PROP-ideal (SG11-res), HQ

| Eve | s ideal (bit per pasangan) | n* |
|---|---|---|
{nst}

File: `per_definisi.csv`. Keterbatasan: model Gaussian; regresi dua regresor pada sesi pendek bisa melebih-lebihkan R; Eve terukur 6 sesi.
"""
    (OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"T4-robust: {T4r} | T4-SG11: {T4s} | T3: {T3r}")

if __name__ == "__main__": main()
