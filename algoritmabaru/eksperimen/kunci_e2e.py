# Uji 25: pembangkitan kunci end-to-end TREK di wilayah operasi sintetis. Aturan: hasil/25_kunci_e2e/PRAREG.md
# Usage: py -3.14 -I kunci_e2e.py <dataset dir> <output dir> 20
import csv, math, sys, time
from pathlib import Path
import numpy as np
from scipy.linalg import toeplitz
from scipy.special import erfc, gammaincc
sys.path.insert(0, str(Path(__file__).resolve().parent))
import wilayah_operasi as WO  # sesi sintetis, seed, dan rhat yang sama dengan uji 19
from common import sg_res, std, write_csv, REV

KB, B, R, G, M = WO.KB, WO.B, WO.R, WO.G, WO.M
CELLS = ((0.98, 400), (0.95, 400), (0.98, 200))
T = math.ceil(math.log2(B.GRID * M / B.EPS))  # panjang tag, Methods (6)
PUB, TARGET = 20261225, 128.0  # seed publik untuk tag dan hash

def toep(bits, out_len, key):  # hash Toeplitz (2-universal) dengan seed publik
    v = np.random.default_rng([PUB, *key]).integers(0, 2, out_len + len(bits) - 1)
    Tm = toeplitz(v[:out_len], np.concatenate([v[:1], v[out_len:]]))
    return (Tm @ bits) % 2

def search(b, L, k, sid):  # bisection grid 50; percobaan diterima bila tag plane Bob = tag plane Alice (bukan genie)
    N = len(b); tag_a = toep(b, T, (1, sid, k)); sent = []  # sent: panjang sindrom tiap percobaan (transcript publik)
    def attempt(kap):
        mm = math.ceil(kap * N / B.GRID); sent.append(mm); r, c = KB.make_H2(N, mm, k, "irr")
        x = KB.bp2(r, c, B.syndrome(r, c, b, mm), L, mm, KB.ITER2)
        return x if x is not None and np.array_equal(toep(x, T, (1, sid, k)), tag_a) else None
    lo, hi, best = 0, B.GRID, None
    while hi - lo > 1:
        mid = (lo + hi) // 2; x = attempt(mid)
        if x is not None: hi, best = mid, x
        else: lo = mid
    pub = sum(sent) + len(sent) * (T + math.log2(B.GRID + 1))  # semua sindrom (tidak nested), tag, dan laju yang diumumkan
    if hi == B.GRID: return N, b.copy(), hi, N + pub  # plane dikirim penuh
    return math.ceil(hi * N / B.GRID), best, hi, pub

MARG = (1.26, 1.33)  # REV: margin laju = persentil 90 dan maksimum f uji 19 lama (r 0.95-0.98, n 200-400); ditetapkan sebelum run revisi

def search_rev(b, L, k, sid):  # REV: Bob umumkan laju dari perkiraan H(plane|Y) miliknya, satu kali coba ulang; semua sindrom dibebankan
    N = len(b); tag_a = toep(b, T, (1, sid, k)); p1 = 1 / (1 + np.exp(np.clip(L, -30, 30)))  # P(bit = 1) menurut Bob
    est = float(np.sum(np.where((p1 > 0) & (p1 < 1), -p1 * np.log2(p1) - (1 - p1) * np.log2(1 - p1), 0.0)))
    pub, rr, cc, tot = T, [], [], 0  # incremental redundancy: coba ulang hanya menambah baris sindrom baru (rate-compatible)
    for j, mg in enumerate(MARG):
        mm = min(N, math.ceil(mg * est)); add = mm - tot
        if add <= 0: continue
        r, c = KB.make_H2(N, add, k * 10 + j, "irr"); rr.append(r + tot); cc.append(c); tot = mm
        pub += add + math.ceil(math.log2(N + 1)); R_, C_ = np.concatenate(rr), np.concatenate(cc)  # panjang sindrom diumumkan sebagai bilangan bulat 0..N (re-review N4)
        x = KB.bp2(R_, C_, B.syndrome(R_, C_, b, tot), L, tot, KB.ITER2)
        if x is not None and np.array_equal(toep(x, T, (1, sid, k)), tag_a): return tot, x, (R_, C_, tot), pub
    return N, b.copy(), None, float(N)  # plane dikirim penuh: bocoran plane tidak melebihi N bit

def eve_decode(a, b, pa, kap, planes_a, e):  # Eve kuat: OLS in-sample dari kedua tren, rhat genie, sindrom publik
    n = len(pa); X = np.column_stack([np.ones(n), R.EVE[e](a), R.EVE[e](b)])
    pred = X @ np.linalg.lstsq(X, pa, rcond=None)[0]
    rE = float(np.clip(np.corrcoef(pred, pa)[0, 1], 0.05, 0.99)); PE = B.pq(std(pred), rE, M)
    qE = np.zeros(n, np.int64); exact = 0
    for k in range(M):
        bA = planes_a[k]
        if kap[k] == B.GRID or kap[k] is None: x = bA.copy()  # plane terkirim penuh: publik
        else:
            P0, P1 = B.plane_probs(PE, qE, k, M); LE = np.log(P0 / P1)
            if isinstance(kap[k], tuple): r, c, mm = kap[k]  # REV: graf sindrom gabungan yang sama dengan milik Bob
            else: mm = math.ceil(kap[k] * n / B.GRID); r, c = KB.make_H2(n, mm, k, "irr")
            x = KB.bp2(r, c, B.syndrome(r, c, bA, mm), LE, mm, KB.ITER2)
            if x is None: x = (LE < 0).astype(np.int64)
        exact += int(np.array_equal(x, bA)); qE |= x << (M - 1 - k)
    return qE, np.concatenate([(qE >> (M - 1 - k)) & 1 for k in range(M)]), exact

def run(args):
    r_e, n, i = args; sid = int(r_e * 100) * 100000 + n * 100 + i
    a, b = WO.gen(r_e, n, np.random.default_rng([WO.SEED, int(r_e * 100), n, i]))
    pa, pb = sg_res(a, 11), sg_res(b, 11); q = B.quant_m(pa, M); P = B.pq(std(pb), WO.RHAT[(r_e, n)], M)
    planes_a = [(q >> (M - 1 - k)) & 1 for k in range(M)]
    q_hat = np.zeros(n, np.int64); L, kap, Lpub = 0, [], 0.0
    for k in range(M):
        P0, P1 = B.plane_probs(P, q_hat, k, M)  # prefiks dari plane yang sudah didekode Bob
        mm, x, kk, pub = (search_rev if REV else search)(planes_a[k], np.log(P0 / P1), k, sid)
        L += mm; Lpub += pub; kap.append(kk); q_hat |= x << (M - 1 - k)
    bits_a = np.concatenate(planes_a); bits_b = np.concatenate([(q_hat >> (M - 1 - k)) & 1 for k in range(M)])
    tag_ok = bool(np.array_equal(toep(bits_a, T, (3, sid)), toep(bits_b, T, (3, sid))))
    Hs = {e: R.H_given(pa, pb, R.G.eve_X(R.EVE[e](a), R.EVE[e](b), "SG11-res")) for e in R.EVE}
    fx = B.fixed(M); l1, lm = Hs["E1 SG11"] - L - fx, min(Hs.values()) - L - fx
    if REV:  # revisi: seluruh transcript publik + tag akhir + amplifikasi; panjang kunci dari E-max (ESC v2, min-entropy)
        fx = T + 2 * math.log2(1 / B.EPS); l1, lm = Hs["E1 SG11"] - Lpub - fx, min(Hs[e] for e in R.EMAX) - Lpub - fx
    lk = lm if REV else l1
    row = dict(r_e=r_e, n=n, sesi=i, bocor=L, bocor_transcript=Lpub, l_E1=l1, l_Emax=lm, tag_akhir_ok=tag_ok, label_sama=bool(np.array_equal(q, q_hat)))
    key_a = None
    if tag_ok and lk >= TARGET:
        Lk = int(math.floor(lk)); key_a = toep(bits_a, Lk, (2, sid)); key_b = toep(bits_b, Lk, (2, sid))
        ev = {}
        for e in R.EVE:
            qE, bits_e, ex = eve_decode(a, b, pa, kap, planes_a, e)
            ev[e] = (float(np.mean(toep(bits_e, Lk, (2, sid)) == key_a)), float(np.mean(qE == q)), ex)
        e_max = max(ev, key=lambda e: ev[e][0])
        row.update(status="KEY", panjang=Lk, KA_sama_KB=bool(np.array_equal(key_a, key_b)), eve_def=e_max,
                   eve_cocok_bit=ev[e_max][0], eve_cocok_label_maks=max(v[1] for v in ev.values()),
                   eve_plane_persis_maks=max(v[2] for v in ev.values()), eve_bits_cocok=int(round(ev[e_max][0] * Lk)),
                   **{"eve_" + e.split()[0]: ev[e][0] for e in R.EVE})  # per definisi (tambahan uji 26; uji 25 tidak berubah)
    else:
        row.update(status="ABORT", panjang=0, KA_sama_KB="", eve_def="", eve_cocok_bit="", eve_cocok_label_maks="",
                   eve_plane_persis_maks="", eve_bits_cocok="", **{"eve_" + e.split()[0]: "" for e in R.EVE})
    return row, (None if key_a is None else "".join(map(str, key_a)))

# subset NIST SP 800-22 Rev. 1a
def monobit(e): return float(erfc(abs((2 * e - 1).sum()) / math.sqrt(len(e)) / math.sqrt(2)))
def blockfreq(e, Mb):
    N = len(e) // Mb; pi = e[:N * Mb].reshape(N, Mb).mean(1)
    return float(gammaincc(N / 2, 4 * Mb * ((pi - 0.5) ** 2).sum() / 2))
def runs(e):
    n = len(e); pi = e.mean()
    if abs(pi - 0.5) >= 2 / math.sqrt(n): return 0.0
    V = 1 + int((e[1:] != e[:-1]).sum())
    return float(erfc(abs(V - 2 * n * pi * (1 - pi)) / (2 * math.sqrt(2 * n) * pi * (1 - pi))))
def apen(e, m):
    n = len(e)
    def phi(mm):
        if mm == 0: return 0.0
        x = np.concatenate([e, e[:mm - 1]]); idx = np.zeros(n, np.int64)
        for j in range(mm): idx = idx * 2 + x[j:j + n]
        C = np.bincount(idx, minlength=2**mm) / n; C = C[C > 0]
        return float((C * np.log(C)).sum())
    ap = phi(m) - phi(m + 1)
    return float(gammaincc(2 ** (m - 1), 2 * n * (math.log(2) - ap) / 2))
bit = lambda s: np.array([int(c) for c in s])
assert abs(monobit(bit("1011010101")) - 0.527089) < 1e-5          # contoh SP 800-22 2.1.8
assert abs(blockfreq(bit("0110011010"), 3) - 0.801252) < 1e-5      # 2.2.8
assert abs(runs(bit("1001101011")) - 0.147232) < 1e-5              # 2.3.8
assert abs(apen(bit("0100110101"), 3) - 0.261961) < 1e-5           # 2.12.8
_x = np.random.default_rng(1).integers(0, 2, 300); assert np.array_equal(toep(_x, 40, (9,)), toep(_x.copy(), 40, (9,)))
assert T == 28

def main():
    from concurrent.futures import ProcessPoolExecutor
    sys.stdout.reconfigure(encoding="utf-8"); t0 = time.time(); OUT = G.OUT
    jobs = [(r, n, i) for r, n in CELLS for i in range(WO.NS)]
    with ProcessPoolExecutor(4) as ex: res = list(ex.map(run, jobs, chunksize=2))
    rows = [x for x, _ in res]
    ref = {(float(x["r_e"]), int(x["n"]), int(x["sesi"])): float(x["l_E1"])
           for x in csv.DictReader(open(OUT.parent / "19_wilayah_operasi" / "per_sesi.csv", encoding="utf-8"))}
    for x in rows: x["l_E1_uji19"] = ref[(x["r_e"], x["n"], x["sesi"])]; x["selisih_uji19"] = x["l_E1"] - x["l_E1_uji19"]
    write_csv(OUT / "per_sesi.csv", rows)
    with open(OUT / "kunci_alice.csv", "w", encoding="utf-8") as f:  # kunci sintetis (bukan rahasia), untuk reproduksi uji keacakan
        f.write("r_e,n,sesi,kunci_bit\n")
        for (x, k) in res:
            if k: f.write(f"{x['r_e']},{x['n']},{x['sesi']},{k}\n")
    summ, txt_cells = [], []
    for r, n in CELLS:
        rs = [x for x in rows if x["r_e"] == r and x["n"] == n]; ks = [x for x in rs if x["status"] == "KEY"]
        nb = sum(x["panjang"] for x in ks); eb = sum(x["eve_bits_cocok"] for x in ks)
        s = dict(r_e=r, n=n, sesi=len(rs), kunci=len(ks), abort=len(rs) - len(ks), KA_sama_KB=sum(bool(x["KA_sama_KB"]) for x in ks),
                 tag_lolos_tapi_beda=sum(1 for x in rs if x["tag_akhir_ok"] and not x["label_sama"]),
                 median_panjang=float(np.median([x["panjang"] for x in ks])) if ks else 0, total_bit=nb,
                 eve_cocok_gabung=eb / nb if nb else float("nan"),
                 eve_cocok_maks_sesi=max((x["eve_cocok_bit"] for x in ks), default=float("nan")),
                 eve_label_maks=max((x["eve_cocok_label_maks"] for x in ks), default=float("nan")),
                 eve_plane_persis_maks=max((x["eve_plane_persis_maks"] for x in ks), default=0),
                 beda_uji19=sum(1 for x in rs if abs(x["selisih_uji19"]) > 1e-3))
        summ.append(s)
    write_csv(OUT / "ringkasan.csv", summ)  # beda_uji19: toleransi 1e-3 karena CSV uji 19 dibulatkan 4 desimal
    main_cell = summ[0]; ks0 = [k for (x, k) in res if k and x["r_e"] == 0.98 and x["n"] == 400]
    e = np.array([int(c) for c in "".join(ks0)])
    nist = dict(monobit=monobit(e), blockfreq_M128=blockfreq(e, 128), runs=runs(e), apen_m2=apen(e, 2)) if len(e) >= 1000 else \
        dict(monobit=math.nan, blockfreq_M128=math.nan, runs=math.nan, apen_m2=math.nan)  # revisi: kunci bisa terlalu sedikit untuk NIST
    band = 3 * 0.5 / math.sqrt(main_cell["total_bit"]) if main_cell["total_bit"] else math.nan
    K1 = main_cell["kunci"] > 0 and main_cell["KA_sama_KB"] == main_cell["kunci"] and all(
        x["status"] == "KEY" for x in rows if x["r_e"] == 0.98 and x["n"] == 400 and x["l_Emax" if REV else "l_E1"] >= TARGET)
    K1b = sum(s["tag_lolos_tapi_beda"] for s in summ)
    K2 = abs(main_cell["eve_cocok_gabung"] - 0.5) <= band
    K3 = all(p >= 0.01 for p in nist.values())
    f3 = lambda v: f"{v:.3f}"
    tab = "\n".join(f"| {s['r_e']} | {s['n']} | {s['kunci']}/{s['sesi']} | {s['KA_sama_KB']}/{s['kunci']} | {s['tag_lolos_tapi_beda']} | {s['median_panjang']:.0f} | {s['total_bit']} | {f3(s['eve_cocok_gabung'])} | {f3(s['eve_cocok_maks_sesi'])} | {f3(s['eve_label_maks'])} | {s['eve_plane_persis_maks']} | {s['beda_uji19']} |" for s in summ)
    txt = f"""# Ringkasan uji 25: pembangkitan kunci end-to-end TREK (sintetis)

Dibuat otomatis oleh `algoritmabaru/eksperimen/kunci_e2e.py`. Aturan dikunci di `PRAREG.md`. Tag {T} bit, hash Toeplitz, seed publik {PUB}. {WO.NS} sesi per sel, sesi identik dengan uji 19.

## Keputusan

- **K1 (kunci identik, sel 0.98/400):** {"BOLEH" if K1 else "TIDAK BOLEH"}. {main_cell['KA_sama_KB']}/{main_cell['kunci']} sesi berkunci punya K_A = K_B; {main_cell['kunci']}/{main_cell['sesi']} sesi menghasilkan kunci.
- **K1b (tag lolos tetapi label beda, semua sel):** {K1b}.
- **K2 (Eve setara tebakan, sel 0.98/400):** {"BOLEH" if K2 else "TIDAK BOLEH"}. Kesesuaian bit gabungan {main_cell['eve_cocok_gabung']:.4f}, pita 0.5 ± {band:.4f} ({main_cell['total_bit']} bit; maksimum atas E1-E6 per sesi).
- **K3 (subset NIST, gabungan K_A sel 0.98/400, {len(e)} bit):** {"BOLEH" if K3 else "TIDAK BOLEH"}. p: monobit {nist['monobit']:.3f}, block frequency (M = 128) {nist['blockfreq_M128']:.3f}, runs {nist['runs']:.3f}, approximate entropy (m = 2) {nist['apen_m2']:.3f}.
- **Cek silang uji 19:** sesi dengan ℓ berbeda: {sum(s['beda_uji19'] for s in summ)}.

## Per sel

| r_e | n | sesi berkunci | K_A = K_B | tag lolos, label beda | median panjang kunci (bit) | total bit | Eve cocok bit (gabungan) | Eve cocok bit (maks sesi) | Eve cocok label (maks) | Eve plane persis (maks per sesi, dari 3) | ℓ beda dari uji 19 |
|---|---|---|---|---|---|---|---|---|---|---|---|
{tab}

File: `per_sesi.csv`, `ringkasan.csv`, `kunci_alice.csv`. Batas: lihat PRAREG.md.
"""
    (OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"selesai {time.time() - t0:.0f}s | K1 {K1} | K1b {K1b} | K2 {K2} | K3 {K3} | {nist}")

if __name__ == "__main__": main()
