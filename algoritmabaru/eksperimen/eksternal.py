# Uji 21: validasi eksternal RSSignal-LoRa (DeOliveira2022). Aturan: hasil/21_eksternal/PRAREG.md
# Usage: py -3.14 -I eksternal.py <dataset 22 sesi> <output dir> <n urutan, abaikan> <folder rssignal_raw>
import csv, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ekskursi as X  # code(), ells(), FX; lewat itu kode_baik, eve_robust (R), baseline (G), bit_kode_nyata (B)
from common import std, sg_res, write_csv

R, G, B, M = X.R, X.G, X.B, 3
EXT = Path(sys.argv[4]); NAMES = ("estatica1", "estatica2", "estatica3", "lenta", "rapida")
# label mobilitas dari Tabel 3 DeOliveira2023; README repo tertukar (lenta disebut High, rapida Low)
MOB = {"estatica1": "No mobility", "estatica2": "No mobility", "estatica3": "No mobility", "lenta": "Slow, 5.5 km/h (DeOliveira2023)", "rapida": "Fast, 24 km/h (DeOliveira2023)"}
def load(nm):
    a, b, bad = [], [], 0
    with open(EXT / f"DeOliveira2022-coleta-{nm}.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            try: x, y = float(r["GW RSSI"]), float(r["ED RSSI"])
            except (ValueError, TypeError, KeyError): bad += 1; continue
            a.append(x); b.append(y)
    return np.array(a), np.array(b), bad
D = {nm: load(nm) for nm in NAMES}
PR = {nm: (sg_res(D[nm][0], 11), sg_res(D[nm][1], 11)) for nm in NAMES}
def corr(a, b): return float(np.corrcoef(a, b)[0, 1])
def sub(nm, f):
    pa = PR[nm][0]; k = max(4, int(round(f * len(pa)))); return np.sort(np.argsort(-np.abs(pa), kind="stable")[:k])
RR = {(nm, f): corr(PR[nm][0][sub(nm, f)], PR[nm][1][sub(nm, f)]) for nm in NAMES for f in (1.0, 0.3)}
def one(args):
    nm, f = args; a, b, bad = D[nm]; pa, pb = PR[nm]; ix = sub(nm, f)
    rh = float(np.clip(np.median([RR[(o, f)] for o in NAMES if o != nm]), 0.05, 0.99))
    q = B.quant_m(pa[ix], M); P = B.pq(std(pb[ix]), rh, M); tot, ideal, na = X.code(q, P)
    H = {e: R.H_given(pa[ix], pb[ix], G.eve_X(R.EVE[e](a), R.EVE[e](b), "SG11-res")[ix]) for e in R.EVE}  # REV: ESC v2; tanpa REV regresor tren lama
    H1, Hm = H["E1 SG11"], min(H[e] for e in R.EMAX); idx = G.index_leak(len(pa), len(ix)) if f < 1 else 0
    return dict(sesi=nm, mobilitas=MOB[nm], f=f, n=len(pa), baris_dibuang=bad, r_mentah=corr(a, b), r_residu=RR[(nm, f)], rhat=rh,
                H_E1=H1, H_Emax=Hm, bocor_nyata=tot, bocor_ideal=ideal, f_kode=tot / ideal, lNA_E1=H1 - na - X.FX, l_ideal_E1=H1 - ideal - X.FX,
                **X.ells(H1, Hm, tot, idx))
assert all(len(D[nm][0]) > 400 for nm in NAMES)

def main():
    from concurrent.futures import ProcessPoolExecutor
    sys.stdout.reconfigure(encoding="utf-8"); t0 = time.time()
    with ProcessPoolExecutor(4) as ex: rows = list(ex.map(one, [(nm, f) for nm in NAMES for f in (1.0, 0.3)]))
    write_csv(G.OUT / "per_sesi.csv", rows)
    main_ = [r for r in rows if r["f"] == 1.0]; sec = [r for r in rows if r["f"] == 0.3]
    z1 = sum(r["l_E1_sek"] >= 128 for r in main_); z1m = sum(r["l_Emax_sek"] >= 128 for r in main_)  # f = 1: tanpa indeks, beku = sek
    inside = lambda r: r["n"] >= 400 and r["r_residu"] >= 0.98
    Z2 = all((r["l_E1_sek"] >= 128) == inside(r) for r in main_)
    z3 = {c: sum(r[c] >= 128 for r in sec) for c in ("l_E1_beku", "l_E1_sek", "l_Emax_beku", "l_Emax_sek")}
    fm = lambda v, d=2: f"{v:.{d}f}"
    tab = "\n".join(f"| {r['sesi']} | {r['mobilitas']} | {r['f']} | {r['n']} | {r['baris_dibuang']} | {fm(r['r_mentah'])} | {fm(r['r_residu'])} | {fm(r['H_E1'], 1)} | {fm(r['H_Emax'], 1)} | {fm(r['bocor_nyata'], 0)} | {fm(r['f_kode'], 3)} | {fm(r['l_E1_beku'], 1)} | {fm(r['l_E1_sek'], 1)} | {fm(r['l_Emax_sek'], 1)} | {fm(r['lNA_E1'], 1)} |" for r in rows)
    txt = f"""# Ringkasan uji 21: validasi eksternal RSSignal-LoRa

Dibuat otomatis oleh `algoritmabaru/eksperimen/eksternal.py`. Aturan: `PRAREG.md`. Alice = GW, Bob = ED. Data: `algoritmabaru/dataset_eksternal/rssignal_raw/`.

## Keputusan

- **Z1 (kunci 128 bit tersertifikasi, kode nyata, E1):** {z1}/5 sesi ({"BOLEH" if z1 else "TIDAK BOLEH"}). E-max: {z1m}/5.
- **Z2 (peta uji 19 memprediksi data nyata):** {"KONSISTEN" if Z2 else "TIDAK KONSISTEN"}. Sesi di dalam frontier (n >= 400, r residu >= 0,98): {[r['sesi'] for r in main_ if inside(r)]}.
- **Z3 (sekunder, seleksi ekskursi f = 0,3, sesi dengan l >= 128):** {z3}.

## Per sesi (f = 1,0 adalah PROP beku; untuk f = 1,0 tidak ada indeks, sehingga kolom beku = sek)

| Sesi | Mobilitas | f | n | baris dibuang | r mentah | r residu | H E1 | H E-max | bocor nyata | f kode | l beku E1 | l sek E1 | l sek E-max | l NA E1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
{tab}
"""
    (G.OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"selesai {time.time() - t0:.0f}s | Z1 {z1}/5 (E-max {z1m}) | Z2 {Z2} | Z3 {z3}")

if __name__ == "__main__": main()
