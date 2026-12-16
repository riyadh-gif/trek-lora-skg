# Uji 17: KDR Eve tanpa model entropi. Aturan: hasil/17_kdr_eve/PRAREG.md
# Usage: py -3.14 -I kdr_eve.py <dataset dir> <output dir>
import math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import eve_robust as R  # memuat baseline (G) dan definisi Eve uji 16
from common import std, write_csv, REV

G, B, M = R.G, R.B, 3
def bits_err(qa, qb): return int(sum(bin(v).count("1") for v in (qa ^ qb)))
def lab(x): return B.quant_m(x, M)

def eve_filter_err(pre, sc, defs=R.EMAX):  # REV: E-max = E1/E3/E6; tanpa REV EMAX = keenam definisi (perilaku lama)
    s = G.SESS[sc]; qa = lab(G.PP[(pre, sc)][0])
    return min(bits_err(qa, lab(G.PRE[pre](R.EVE[e](s["A"]), R.EVE[e](s["B"]))[0])) for e in defs)

def eve_ols_err(pre, sc, defs=R.EMAX):
    s = G.SESS[sc]; pa = G.PP[(pre, sc)][0]; qa = lab(pa)
    return min(bits_err(qa, lab(G.mult_corr(pa, np.column_stack([R.EVE[e](s["A"]), R.EVE[e](s["B"])]))[1])) for e in defs)

def eve_meas(pre, sc):
    a, b, ea, eb = R.eve_rows(sc); qa = lab(G.PRE[pre](a, b)[0])
    return min(bits_err(qa, lab(G.PRE[pre](ea, eb)[i])) for i in (0, 1)), M * len(a)

def lisk_kdr(alpha):
    A = Bb = 0; err = 0
    for sc in G.ORDER:
        pa, pb, _ = G.PP[("SG95", sc)]
        def side(z):
            t = np.quantile(z, [0.25, 0.5, 0.75]); l = np.searchsorted(t, z)
            d = np.zeros(len(z), bool); d[np.argsort(np.abs(z[:, None] - t[None, :]).min(1))[:int(round(alpha * len(z)))]] = True
            return l, d
        la, da = side(std(pa)); lb, db = side(std(pb)); k = ~da & ~db
        ga, gb = G.GRAY2[la[k]].ravel(), G.GRAY2[lb[k]].ravel(); err += int((ga != gb).sum()); A += len(ga)
    return err / A

assert bits_err(np.array([0, 7]), np.array([7, 7])) == 3

def main():
    sys.stdout.reconfigure(encoding="utf-8"); OUT = G.OUT; rows = []
    for pool in ("ALL22", "TANPA_GEOM", "HQ"):
        scs = G.POOLS[pool]; nb = M * sum(len(G.PP[("mentah", sc)][0]) for sc in scs)
        for p in G.PRE:
            kb = sum(bits_err(lab(G.PP[(p, sc)][0]), lab(G.PP[(p, sc)][1])) for sc in scs) / nb
            kf = sum(eve_filter_err(p, sc) for sc in scs) / nb; ko = sum(eve_ols_err(p, sc) for sc in scs) / nb
            rows.append(dict(pool=pool, prep=p, KDR_Bob=kb, KDR_Eve_filter=kf, KDR_Eve_OLS=ko, selisih_filter=kf - kb))
            if REV:  # kolom tambahan: Eve terbaik atas keenam definisi (di luar jaminan bila E2/E4/E5)
                k6 = sum(eve_filter_err(p, sc, tuple(R.EVE)) for sc in scs) / nb
                rows[-1].update(KDR_Eve_filter_6=k6, selisih_filter_6=k6 - kb, KDR_Eve_OLS_6=sum(eve_ols_err(p, sc, tuple(R.EVE)) for sc in scs) / nb)
    for p in G.PRE:
        em = [eve_meas(p, sc) for sc in ("B", "C", "D", "L", "M", "N")]; nb = sum(x[1] for x in em)
        kb = sum(bits_err(*(lab(v) for v in R.eve_rows(sc)[:2]) if False else (lab(G.PRE[p](*R.eve_rows(sc)[:2])[0]), lab(G.PRE[p](*R.eve_rows(sc)[:2])[1]))) for sc in ("B", "C", "D", "L", "M", "N")) / nb
        rows.append(dict(pool="EVE6", prep=p, KDR_Bob=kb, KDR_Eve_filter=sum(x[0] for x in em) / nb, KDR_Eve_OLS=math.nan, selisih_filter=sum(x[0] for x in em) / nb - kb))
    write_csv(OUT / "kdr.csv", rows)
    # per sesi (H ESC E1)
    ok = [sc for sc in G.ORDER if min(R.H_tren(p, sc, "E1 SG11") for p in G.RESID) > max(R.H_tren(p, sc, "E1 SG11") for p in G.SMOOTH)]
    lk = {a: lisk_kdr(a) for a in (0.0, 0.1, 0.25, 0.5)}
    g = lambda pool, p: next(r for r in rows if r["pool"] == pool and r["prep"] == p)
    T6a = all(g("ALL22", p)["selisih_filter"] <= 0.10 for p in G.SMOOTH)
    T6b = g("ALL22", "SG11-res")["KDR_Eve_OLS"] >= 0.40
    T7 = len(ok) >= 18
    LK = all(lk[a] > lk[b] for a, b in zip((0.0, 0.1, 0.25), (0.1, 0.25, 0.5)))
    fm = lambda v: "-" if isinstance(v, float) and math.isnan(v) else f"{v:.3f}"
    tab = "\n".join(f"| {r['pool']} | {r['prep']} | {fm(r['KDR_Bob'])} | {fm(r['KDR_Eve_filter'])} | {fm(r['KDR_Eve_OLS'])} | {fm(r['selisih_filter'])} |" for r in rows)
    txt = f"""# Ringkasan uji 17: KDR Eve tanpa model entropi

Dibuat otomatis oleh `algoritmabaru/eksperimen/kdr_eve.py`. Aturan dikunci di `PRAREG.md`.

## Keputusan

- **T6a (penghalus: Eve hampir sebaik Bob):** {"BOLEH" if T6a else "TIDAK BOLEH"}. Selisih KDR Eve-filter - KDR Bob, ALL22: {"; ".join(f"{p} {g('ALL22', p)['selisih_filter']:.3f}" for p in G.SMOOTH)}.
- **T6b (SG11-res: Eve mendekati acak):** {"BOLEH" if T6b else "TIDAK BOLEH"}. KDR Eve-OLS SG11-res ALL22 = {g('ALL22', 'SG11-res')['KDR_Eve_OLS']:.3f}.
- **T6c (grafik utama):** {"DIPAKAI" if T6a and T6b else "TIDAK DIPAKAI"}.
- **T7 (per sesi):** {"BOLEH" if T7 else "TIDAK BOLEH"}. Residu > penghalus di {len(ok)}/22 sesi; gagal di: {", ".join(s for s in G.ORDER if s not in ok) or "-"}.
- **Cek LISK (KDR turun saat alpha naik):** {"LOLOS" if LK else "TIDAK LOLOS"}. {"; ".join(f"alpha {a}: {v:.3f}" for a, v in lk.items())}.

## KDR per preprocessing

| Pool | Preprocessing | KDR Bob | KDR Eve-filter (E-max) | KDR Eve-OLS (E-max) | Eve-filter - Bob |
|---|---|---|---|---|---|
{tab}

Baris EVE6: kolom Eve-filter berisi Eve terukur (preprocessing diterapkan pada RSSI Eve sendiri). File: `kdr.csv`. Keterbatasan: Eve-OLS fitting in-sample; pemilihan E-max dan seri Eve terukur memakai label Alice (optimistis untuk Eve); Eve terukur 6 sesi.
"""
    (OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"T6a {T6a} | T6b {T6b} | T7 {len(ok)}/22 | LISK {LK}")

if __name__ == "__main__": main()
