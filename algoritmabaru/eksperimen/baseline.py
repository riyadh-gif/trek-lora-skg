# Gerbang 2: perbandingan baseline di bawah neraca ESC v1. Aturan: hasil/15_baseline/PRAREG.md
# Usage: py -3.14 -I baseline.py <dataset dir> <output dir> [1 = smoke test]
import csv, math, sys, time
from pathlib import Path
import numpy as np
from scipy.fft import dct, idct
from scipy.signal import savgol_filter
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bit_kode_nyata as B  # fungsi LDPC uji 13 (argv[3] dibaca B sebagai angka)
from common import acf, sg_res, kalman_res, hv_soft, h_cert, REV, std, write_csv, load_sessions, Z99, h2

DATA, OUT = B.DATA, B.OUT
SMOKE = len(sys.argv) > 3 and sys.argv[3] == "1"
M, TARGET, FIX_BCH = 3, 128.0, 16 + 1 + 40
SESS = {s["sc"]: s for s in load_sessions(DATA)}
NRAW = {r["scenario"]: int(r["rows"]) for r in csv.DictReader(open(DATA / "manifest.csv", encoding="utf-8"))}
ORDER = sorted(SESS)

# ---------- preprocessing ----------
def trend(x): return x - sg_res(x, 11)

def kal_smooth(x, q=0.01, r=1.0):
    out, est, p = np.empty(len(x)), float(x[0]), 1.0
    for i, z in enumerate(x):
        p += q; g = p / (p + r); est += g * (z - est); p *= 1 - g; out[i] = est
    return out

def dct_hp(x, z):
    y = dct(x, norm="ortho"); y[1:1 + z] = 0; return idct(y, norm="ortho")

def cond_entropy(x, y, bins=8):
    qx = np.searchsorted(np.quantile(x, np.arange(1, bins) / bins), x)
    qy = np.searchsorted(np.quantile(y, np.arange(1, bins) / bins), y)
    j = np.zeros((bins, bins)); np.add.at(j, (qy, qx), 1); p = j / j.sum(); py = p.sum(1, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        return float(-np.nansum(p * np.log2(p / py)))

def bob_z(xb, zmax=10):  # Yang 2022 Algoritma 1
    h = [cond_entropy(xb, dct_hp(xb, z)) for z in range(0, min(zmax, len(xb) // 3) + 1)]
    return int(np.argmax(np.diff(h)) + 1)

def _dct(a, b):
    z = bob_z(b); return dct_hp(a, z), dct_hp(b, z), 4  # z <= 10 diumumkan: 4 bit
PRE = {"mentah": lambda a, b: (a - a.mean(), b - b.mean(), 0),
       "SG95": lambda a, b: (savgol_filter(a, 9, 5), savgol_filter(b, 9, 5), 0),
       "KAL-smooth": lambda a, b: (kal_smooth(a), kal_smooth(b), 0),
       "KAL-detrend": lambda a, b: (kalman_res(a, 0.01), kalman_res(b, 0.01), 0),
       "DCT-HP": _dct,
       "SG11-res": lambda a, b: (sg_res(a, 11), sg_res(b, 11), 0)}
SMOOTH, RESID = ("SG95", "KAL-smooth"), ("KAL-detrend", "DCT-HP", "SG11-res")
PP = {(p, sc): PRE[p](SESS[sc]["A"], SESS[sc]["B"]) for p in PRE for sc in ORDER}
RAB = {(p, sc): float(np.corrcoef(PP[(p, sc)][0], PP[(p, sc)][1])[0, 1]) for (p, sc) in PP}

# ---------- neraca ESC v1 ----------
def mult_corr(a, X):
    A = np.column_stack([np.ones(len(a)), X]); pred = A @ np.linalg.lstsq(A, a, rcond=None)[0]
    return float(np.sqrt(max(0.0, 1 - ((a - pred)**2).sum() / ((a - a.mean())**2).sum()))), pred

def neff(x, y):
    ra, rb = acf(x, 1), acf(y, 1); n = len(x)
    return min(1.0, max(3.0 / n, (1 - ra*rb) / (1 + ra*rb))) * n

def r_up(R, ne): return 1.0 if ne <= 4 else math.tanh(min(math.atanh(min(R, 0.999999)) + Z99 / math.sqrt(ne - 4), 20.0))

def eve_X(ta, tb, pre=None):  # regresor Eve: tren; ESC v2 (revisi) menambah tren yang sudah dipraproses desain
    cols = [ta, tb]
    if REV and pre: cols += list(PRE[pre](ta, tb)[:2])
    return np.column_stack(cols)

def esc_H(pa, pb, sc, m, frac=1.0, pre=None):
    s = SESS[sc]; R, pred = mult_corr(pa, eve_X(trend(s["A"]), trend(s["B"]), pre))
    return min(neff(pa, pb) * h_cert(r_up(R, neff(pa, pred)), m), len(pa) * m) * frac

def nstar(s, fx): return math.ceil((TARGET + fx) / s) if s > 0 else math.inf

# ---------- PROP-hilir (Bagian A PROP dan Bagian B) ----------
def prop_pool(args):
    pre, pool, scs = args
    q, P, H, ex, n, nraw, err = [], [], 0.0, 0, 0, 0, 0
    for sc in scs:
        pa, pb, e = PP[(pre, sc)]
        rh = float(np.clip(np.median([RAB[(pre, o)] for o in scs if o != sc]), 0.05, 0.99))
        qa = B.quant_m(pa, M); q.append(qa); P.append(B.pq(std(pb), rh, M))
        err += int(sum(bin(v).count("1") for v in (qa ^ B.quant_m(pb, M))))
        H += esc_H(pa, pb, sc, M, pre=pre); ex += e; n += len(pa); nraw += NRAW[sc]
    q, P = np.concatenate(q), np.concatenate(P)
    tot, ideal, comp = ex, float(ex), 0
    for k in range(M):
        P0, P1 = B.plane_probs(P, q, k, M); b = (q >> (M - 1 - k)) & 1
        ideal += float(-np.log2(np.where(b == 0, P0, P1) / (P0 + P1)).sum())
        mk = B.code_plane(b, np.log(P0 / P1), k); tot += mk; comp += mk < len(b)
    fx = B.fixed(M); out = []
    for code, lk in (("PROP" if pre == "SG11-res" else f"B:{pre}", tot), ("PROP-ideal" if pre == "SG11-res" else f"B:{pre}-ideal", ideal)):
        s = (H - lk) / n
        out.append(dict(desain=code, pool=pool, n=n, bit=M * n, KDR=err / (M * n), frac_sepakat=1.0,
                        frac_kompres=comp / M if lk == tot else 1.0, bocor=lk, bocor_per_bit=lk / (M * n),
                        KGR=M * n / (2 * nraw), H=H, H_per_pasang=H / n, l_size=M * n - lk - fx, l_esc=H - lk - fx,
                        s=s, n_star=nstar(s, fx), f=tot / (ideal or 1), f_star=(H - fx - TARGET) / (ideal or 1)))
    return out

# ---------- LoRa-LiSK (adaptasi; decoder bounded-distance) ----------
GRAY2 = np.array([[0, 0], [0, 1], [1, 1], [1, 0]], dtype=np.uint8)
def bd_ok(err, t): return err <= t  # shortcut: miskoreksi diabaikan (menguntungkan baseline); pakai BCH sungguhan jika perlu angka miskoreksi
def index_leak(n, d): return math.ceil(math.log2(n + 1)) + math.ceil(math.log2(math.comb(n, d)))

def lisk_pool(pool, scs, alpha):
    A, Bb, H, idx, n, nraw = [], [], 0.0, 0, 0, 0
    def side(z):
        t = np.quantile(z, [0.25, 0.5, 0.75]); lab = np.searchsorted(t, z)
        drop = np.zeros(len(z), bool); drop[np.argsort(np.abs(z[:, None] - t[None, :]).min(1))[:int(round(alpha * len(z)))]] = True
        return lab, drop
    for sc in scs:
        pa, pb, _ = PP[("SG95", sc)]
        la, da = side(std(pa)); lb, db = side(std(pb)); keep = ~da & ~db
        if alpha > 0: idx += index_leak(len(pa), int(da.sum())) + index_leak(len(pa), int(db.sum()))
        A.append(GRAY2[la[keep]].ravel()); Bb.append(GRAY2[lb[keep]].ravel())
        H += esc_H(pa, pb, sc, 2, keep.mean(), pre="SG95"); n += len(pa); nraw += NRAW[sc]
    A, Bb = np.concatenate(A), np.concatenate(Bb); nb = len(A) // 255
    ok = bd_ok((A[:nb * 255] != Bb[:nb * 255]).reshape(nb, 255).sum(1), 30)
    kdr = float(np.mean(A != Bb)); nag = 255 * int(ok.sum()); leak = nb * (192 + 1) + idx; Hok = H * nag / len(A)
    rows = [dict(desain=f"LISK-a{int(alpha * 100)}", pool=pool, n=n, bit=len(A), KDR=kdr, frac_sepakat=nag / len(A),
                 frac_kompres=(ok.sum() / nb) if nb else 0.0, bocor=leak, bocor_per_bit=leak / nag if nag else math.inf,
                 KGR=nag / (2 * nraw), H=Hok, H_per_pasang=H / n, l_size=nag - leak - FIX_BCH, l_esc=Hok - leak - FIX_BCH,
                 s=(Hok - leak) / n, n_star=nstar((Hok - leak) / n, FIX_BCH), f=math.nan, f_star=math.nan)]
    if alpha == 0:
        li = len(A) * h2(kdr)
        rows.append(dict(desain="LISK-ideal", pool=pool, n=n, bit=len(A), KDR=kdr, frac_sepakat=1.0, frac_kompres=1.0,
                         bocor=li, bocor_per_bit=li / len(A), KGR=len(A) / (2 * nraw), H=H, H_per_pasang=H / n,
                         l_size=len(A) - li - FIX_BCH, l_esc=H - li - FIX_BCH, s=(H - li) / n,
                         n_star=nstar((H - li) / n, FIX_BCH), f=math.nan, f_star=math.nan))
    return rows

# ---------- [8] (dikutip dari Tabel 12-14; tidak diimplementasi ulang) ----------
REF8_SIZE = dict(A=-103, B=-67, C=-40, D=-156, E=-67, F=-40, G=-94, H=-94, I=-57, J=-154, K=-95, L=-57,
                 M=-40, N=-67, O=-79, P=-40, Q=-40, R=-181, S=-98, T=-101, U=-124, V=-130)
REF8 = dict(desain="[8] (terbitan)", pool="ALL22", n=814, bit=2220, KDR=0.3288, frac_sepakat=792 / 2220, frac_kompres=25 / 63,
            bocor=1836, bocor_per_bit=1836 / 792, KGR=792 / (2 * sum(NRAW.values())), H=math.nan, H_per_pasang=math.nan,
            l_size=-47.0, l_esc=math.nan, s=math.nan, n_star=math.nan, f=math.nan, f_star=math.nan)

def d0(sc):
    pa, pb, _ = PP[("SG11-res", sc)]; rh = float(np.clip(np.median([RAB[("SG11-res", o)] for o in ORDER if o != sc]), 0.05, 0.99))
    q = B.quant_m(pa, M); tot, ideal = B.real_leak(q, std(pb), rh, M); H = esc_H(pa, pb, sc, M, pre="SG11-res"); fx = B.fixed(M)
    return dict(sesi=sc, n=len(pa), rhat=rh, H=H, bocor_nyata=tot, bocor_ideal=ideal, l_size=M * len(pa) - tot - fx,
                l_esc=H - tot - fx, l_size_8=REF8_SIZE[sc])

# ---------- self-check ----------
_g = np.random.default_rng(5); _a = _g.standard_normal(400); _e = 0.5 * _a + _g.standard_normal(400)
assert abs(mult_corr(_a, _e[:, None])[0] - abs(np.corrcoef(_a, _e)[0, 1])) < 1e-9
assert all(abs(hv_soft(0.0, m)[0] - m) < 1e-9 for m in (1, 2, 3))
assert bd_ok(30, 30) and not bd_ok(31, 30)
assert all((GRAY2[i] != GRAY2[i + 1]).sum() == 1 for i in range(3))

POOLS = {"ALL22": ORDER, "TANPA_GEOM": [s for s in ORDER if s not in B.GEOM_OUT]}
POOLS["HQ"] = [s for s in POOLS["TANPA_GEOM"] if RAB[("SG11-res", s)] >= 0.7]
if SMOKE: POOLS = {"HQ": POOLS["HQ"]}

def main():
    from concurrent.futures import ProcessPoolExecutor
    sys.stdout.reconfigure(encoding="utf-8")
    sc0 = B.selfcheck(); print("self-check uji 13:", sc0, "| HQ:", POOLS["HQ"], flush=True)
    t0 = time.time()
    with ProcessPoolExecutor(4) as ex:
        jobs = [(p, pool, scs) for pool, scs in POOLS.items() for p in PRE]
        rows = [r for out in ex.map(prop_pool, jobs) for r in out]
        print(f"PROP-hilir selesai {time.time() - t0:.0f}s", flush=True)
        d0rows = list(ex.map(d0, ORDER[:3] if SMOKE else ORDER))
    rows += [r for pool, scs in POOLS.items() for a in (0.0, 0.25) for r in lisk_pool(pool, scs, a)] + [REF8]
    write_csv(OUT / "ringkasan.csv", rows); write_csv(OUT / "d0_prop.csv", d0rows)

    get = lambda d, p: next((r for r in rows if r["desain"] == d and r["pool"] == p), None)
    prop, p8 = get("PROP", "ALL22") or get("PROP", "HQ"), REF8
    T1 = ("BOLEH: batas ukuran PROP positif" if prop["l_size"] > 0 else
          "HANYA 'defisit lebih kecil dari [8]'" if prop["l_size"] > -47.0 else "TIDAK BOLEH")
    T2 = "BOLEH" if prop["bocor_per_bit"] < 1836 / 792 else "TIDAK BOLEH"
    real = [r for r in rows if r["desain"] in ("PROP", "LISK-a0", "LISK-a25") or (r["desain"].startswith("B:") and not r["desain"].endswith("-ideal"))]
    T3 = "BOLEH" if any(r["l_esc"] >= TARGET for r in real) else (
        "HANYA 'anggaran berhingga dengan dekoder ideal'" if any(r["desain"] == "PROP-ideal" and r["n_star"] < math.inf for r in rows) else "TIDAK BOLEH")
    hp = {p: (get("PROP" if p == "SG11-res" else f"B:{p}", prop["pool"]) or {}).get("H_per_pasang", math.nan) for p in PRE}
    T4 = "BOLEH" if min(hp[p] for p in RESID) > max(hp[p] for p in SMOOTH) else "TIDAK BOLEH"
    fm = lambda v, d=1: "inf" if v == math.inf else ("-" if isinstance(v, float) and math.isnan(v) else (f"{v:.{d}f}" if isinstance(v, float) else str(v)))
    cols = ["desain", "pool", "n", "KDR", "frac_sepakat", "frac_kompres", "bocor", "bocor_per_bit", "KGR", "H_per_pasang", "l_size", "l_esc", "s", "n_star", "f", "f_star"]
    tab = "\n".join("| " + " | ".join(fm(r[c], 3 if c in ("KDR", "frac_sepakat", "frac_kompres", "bocor_per_bit", "KGR", "H_per_pasang", "s", "f", "f_star") else 1) for c in cols) + " |" for r in rows)
    d0t = "\n".join(f"| {r['sesi']} | {r['n']} | {r['rhat']:.2f} | {r['H']:.1f} | {r['bocor_nyata']} | {r['bocor_ideal']:.1f} | {r['l_size']:.1f} | {r['l_esc']:.1f} | {r['l_size_8']} |" for r in d0rows)
    txt = f"""# Ringkasan Gerbang 2: perbandingan baseline (neraca ESC v1)

Dibuat otomatis oleh `algoritmabaru/eksperimen/baseline.py`. Aturan dikunci di `PRAREG.md`. Self-check fungsi uji 13: {sc0}. Pool HQ: {", ".join(POOLS["HQ"])}.{" SMOKE TEST, bukan hasil." if SMOKE else ""}

## Keputusan "boleh ditonjolkan"

- **T1 (batas ukuran):** {T1}. PROP {prop['pool']}: l_size = {prop['l_size']:.1f} bit; [8]: -47,0 bit (pool, BCH(31,6)), negatif di 22 sesi.
- **T2 (bocor per bit tersepakati):** {T2}. PROP {prop['bocor_per_bit']:.3f} vs [8] 2,318; plane terkompresi PROP {prop['frac_kompres']:.3f}.
- **T3 (kunci tersertifikasi, Eve tren):** {T3}.
- **T4 (residu > penghalus, H per pasangan, {prop['pool']}):** {T4}. {"; ".join(f"{p} {hp[p]:.3f}" for p in PRE)}.
- **T5 (LoRa-LiSK):** lihat baris LISK di tabel.

## Semua desain

| {" | ".join(cols)} |
|{"---|" * len(cols)}
{tab}

Catatan: frac_sepakat = fraksi bit yang disepakati; frac_kompres = fraksi bit-plane (PROP) atau blok BCH (LISK, [8]) yang lolos dengan kebocoran kurang dari panjangnya; s = surplus per pasangan setelah kebocoran variabel; n_star = pasangan yang dibutuhkan untuk 128 bit; f_star = efisiensi kode yang dibutuhkan agar pool mencapai 128 bit. Baris [8] dikutip dari [8] Tabel 12-14 (bocor = blok terekonsiliasi saja).

## D0: PROP per sesi (ALL22, rhat LOSO) vs batas ukuran [8] per sesi

| Sesi | n | rhat | H | bocor nyata | bocor ideal | l_size | l_ESC | l_size [8] |
|---|---|---|---|---|---|---|---|---|
{d0t}

Keterbatasan: model Gaussian untuk H; Eve tren genie; LISK diadaptasi (kuantizer equiprobable, decoder bounded-distance tanpa miskoreksi, alpha tetap); angka [8] dikutip; pool digabung satu urutan; PROP memakai biaya tetap sekitar 84 bit, [8] 40 bit untuk batas ukuran.
"""
    (OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
    print(f"selesai {time.time() - t0:.0f}s | T1 {T1} | T2 {T2} | T3 {T3} | T4 {T4}")

if __name__ == "__main__": main()
