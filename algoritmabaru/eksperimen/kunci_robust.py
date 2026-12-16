# Uji 26: ketahanan kunci end-to-end TREK terhadap salah-model (sintetis). Aturan: hasil/26_robust_sintetis/PRAREG.md
# Usage: py -3.14 -I kunci_robust.py <dataset dir> <output dir> 20
import csv, math, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kunci_e2e as K  # run, toep, uji NIST, dan lewat itu wilayah_operasi (WO)
from common import sg_res, write_csv

WO, G = K.WO, K.G
CELL, NU = (0.98, 400), 4
VARS = ("V0", "T4", "RLO", "RHI", "Q1", "W")
GEN0 = WO.gen  # generator Gaussian uji 19/25, tidak diubah
SDF = float(np.median([np.std(sg_res(s["A"], 11)) for s in G.SESS.values()]))  # std residu lapangan (dB), untuk Q1

def gen_v(kind, r, n, g):  # sama dengan WO.gen, kecuali inovasi t (T4, W) dan pembulatan 1 dBm (Q1, W)
    z = g.multivariate_normal([0, 0], [[1, r], [r, 1]], size=n)
    if kind in ("T4", "W"): z = z / np.sqrt(g.chisquare(NU, size=n) / (NU - 2))[:, None]  # t multivariat, varians 1, korelasi r
    e = np.empty_like(z); e[0] = z[0]
    for t in range(1, n): e[t] = WO.RHO * e[t - 1] + math.sqrt(1 - WO.RHO**2) * z[t]
    tr = np.cumsum(g.standard_normal(n)); tr = (tr - tr.mean()) / (tr.std() or 1) * math.sqrt(WO.RATIO) * e[:, 0].std()
    a, b = -90 + 4.5 * (tr + e[:, 0]), -90 + 4.5 * (tr + e[:, 1])
    if kind in ("Q1", "W"):
        s = SDF / np.std(sg_res(a, 11)); a, b = np.round(-90 + s * (a + 90)), np.round(-90 + s * (b + 90))
    return a, b

def gen_of(kind): return GEN0 if kind in ("V0", "RLO", "RHI") else (lambda r, n, g: gen_v(kind, r, n, g))

def cal(kind):  # cara kalibrasi uji 19: median r residu dari 50 sesi kalibrasi
    g = np.random.default_rng([WO.CAL_SEED, int(CELL[0] * 100), CELL[1]])
    return float(np.clip(np.median([WO.r_res(*gen_of(kind)(*CELL, g)) for _ in range(50)]), 0.05, 0.99))

R0 = WO.RHAT[CELL]
RH = {"V0": R0, "RLO": R0 - 0.02, "RHI": min(R0 + 0.02, 0.99), "T4": cal("T4"), "Q1": cal("Q1"), "W": cal("W") - 0.02}
assert cal("V0") == R0  # kalibrasi ulang sama dengan uji 19
_a, _b = gen_v("Q1", 0.98, 400, np.random.default_rng(3)); assert np.all(_a == np.round(_a)) and abs(np.std(sg_res(_a, 11)) - SDF) < 0.5

def job(args):
    kind, i = args
    WO.gen = gen_of(kind); WO.RHAT[CELL] = RH[kind]  # per proses pekerja; run() membaca WO.gen dan WO.RHAT
    a, b = WO.gen(*CELL, np.random.default_rng([WO.SEED, int(CELL[0] * 100), CELL[1], i]))
    row, key = K.run((*CELL, i))
    return dict(varian=kind, rhat=RH[kind], r_res=WO.r_res(a, b), **row), key

def main():
    from concurrent.futures import ProcessPoolExecutor
    sys.stdout.reconfigure(encoding="utf-8"); t0 = time.time(); OUT = G.OUT
    print("rhat:", {k: round(v, 4) for k, v in RH.items()}, "| SDF", round(SDF, 3), flush=True)
    jobs = [(v, i) for v in VARS for i in range(WO.NS)]
    with ProcessPoolExecutor(4) as ex: res = list(ex.map(job, jobs, chunksize=2))
    rows = [x for x, _ in res]; write_csv(OUT / "per_sesi.csv", rows)
    ref = {int(x["sesi"]): (x["status"], int(x["panjang"])) for x in csv.DictReader(open(OUT.parent / "25_kunci_e2e" / "per_sesi.csv", encoding="utf-8"))
           if float(x["r_e"]) == CELL[0] and int(x["n"]) == CELL[1]}
    beda25 = sum(1 for x in rows if x["varian"] == "V0" and (x["status"], x["panjang"]) != ref[x["sesi"]])
    defs = [k for k in rows[0] if k.startswith("eve_E")]
    summ, viol, nist_txt = [], [], []
    for v in VARS:
        rs = [x for x in rows if x["varian"] == v]; ks = [x for x in rs if x["status"] == "KEY"]; nb = sum(x["panjang"] for x in ks)
        band = 3 * 0.5 / math.sqrt(nb) if nb else float("nan")
        pd_ = {d: (sum(x[d] * x["panjang"] for x in ks) / nb if nb else float("nan")) for d in defs}
        viol += [(v, d, pd_[d]) for d in defs if nb and pd_[d] > 0.5 + band]
        s = dict(varian=v, rhat=RH[v], r_res_median=float(np.median([x["r_res"] for x in rs])), kunci=len(ks), sesi=len(rs),
                 KA_sama_KB=sum(bool(x["KA_sama_KB"]) for x in ks), tag_lolos_tapi_beda=sum(1 for x in rs if x["tag_akhir_ok"] and not x["label_sama"]),
                 median_panjang=float(np.median([x["panjang"] for x in ks])) if ks else 0.0, total_bit=nb,
                 eve_min_def=min(pd_.values()) if nb else float("nan"), eve_maks_def=max(pd_.values()) if nb else float("nan"), pita_atas=0.5 + band,
                 eve_plane_persis_maks=max((x["eve_plane_persis_maks"] for x in ks), default=0))
        summ.append(s)
        kb = "".join(k for (x, k) in res if k and x["varian"] == v)
        if len(kb) >= 1000:
            e = np.array([int(c) for c in kb])
            p = dict(monobit=K.monobit(e), blockfreq=K.blockfreq(e, 128), runs=K.runs(e), apen=K.apen(e, 2))
            nist_txt.append(f"| {v} | {len(e)} | " + " | ".join(f"{p[t]:.3f}" for t in p) + " |")
        else: nist_txt.append(f"| {v} | {len(kb)} | kurang dari 1000 bit, tidak diuji | | | |")
    write_csv(OUT / "ringkasan.csv", summ)
    R1 = all(s["KA_sama_KB"] == s["kunci"] for s in summ) and sum(s["tag_lolos_tapi_beda"] for s in summ) == 0
    R2 = {s["varian"]: s["kunci"] >= 16 for s in summ}
    R3 = not viol
    tab = "\n".join(f"| {s['varian']} | {s['rhat']:.4f} | {s['r_res_median']:.4f} | {s['kunci']}/{s['sesi']} | {s['KA_sama_KB']}/{s['kunci']} | {s['tag_lolos_tapi_beda']} | {s['median_panjang']:.0f} | {s['total_bit']} | {s['eve_min_def']:.4f}-{s['eve_maks_def']:.4f} | {s['pita_atas']:.4f} | {s['eve_plane_persis_maks']} | {'BOLEH' if R2[s['varian']] else 'TIDAK BOLEH'} |" for s in summ)
    txt = f"""# Ringkasan uji 26: ketahanan kunci TREK terhadap salah-model (sintetis)

Dibuat otomatis oleh `algoritmabaru/eksperimen/kunci_robust.py`. Aturan dikunci di `PRAREG.md`. Sel r_e {CELL[0]}, n {CELL[1]}, {WO.NS} sesi per varian; std residu lapangan untuk Q1 = {SDF:.3f} dB.

## Keputusan

- **Cek silang V0 = uji 25 (status dan panjang):** sesi berbeda {beda25}.
- **R1 (kunci identik, semua varian):** {"BOLEH" if R1 else "TIDAK BOLEH"}.
- **R2 (sesi berkunci >= 16/20):** {", ".join(f"{k} {'BOLEH' if b else 'TIDAK BOLEH'}" for k, b in R2.items())}.
- **R3 (tidak ada definisi Eve di atas pita atas):** {"BOLEH" if R3 else "TIDAK BOLEH"}. Pelanggaran: {", ".join(f"{v} {d} {p:.4f}" for v, d, p in viol) or "tidak ada"}.

## Per varian

| Varian | rhat Bob | r residu (median) | sesi berkunci | K_A = K_B | tag lolos, label beda | median panjang (bit) | total bit | Eve per definisi (min-maks) | pita atas | Eve plane persis (maks) | R2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
{tab}

## NIST SP 800-22 (deskriptif, gabungan K_A per varian)

| Varian | bit | monobit | block frequency (M = 128) | runs | approximate entropy (m = 2) |
|---|---|---|---|---|---|
{chr(10).join(nist_txt)}

File: `per_sesi.csv`, `ringkasan.csv`. Batas: lihat PRAREG.md.
"""
    (OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"selesai {time.time() - t0:.0f}s | beda25 {beda25} | R1 {R1} | R2 {R2} | R3 {R3} {viol}")

if __name__ == "__main__": main()
