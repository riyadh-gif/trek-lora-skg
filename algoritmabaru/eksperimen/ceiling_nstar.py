# Ceiling Gaussian dan n* per sesi. Aturan dikunci di hasil/03_ceiling_nstar/PRAREG.md sebelum script ini ditulis.
# Usage: py -3.14 -I ceiling_nstar.py <dataset dir> <output dir>
import math, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import acf, bits, hmin_ar1, h2, leak, kdr_upper, i_gauss, r_lower, smallest_n, NMAX, CONFIGS, load_sessions, write_csv

sys.stdout.reconfigure(encoding="utf-8")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
OVERHEAD, DT = 40.0, 2.0
WEAK, STRONG = ("poly", 1), ("savgol", 11)
sessions = load_sessions(DATA)


rows = []
for s in sessions:
    for fam, par, fn, _ in CONFIGS:
        rA, rB = fn(s["A"]), fn(s["B"]); n = len(rA)
        r = float(np.corrcoef(rA, rB)[0, 1]); ra, rb = acf(rA, 1), acf(rB, 1)
        ratio = min(1.0, max(3.0 / n, (1 - ra*rb) / (1 + ra*rb)))
        neff = ratio * n
        i_pt, i_lo = i_gauss(r), i_gauss(r_lower(r, neff))
        p = float(np.mean(bits(rA) != bits(rB))); hm = hmin_ar1((ra + rb) / 2)
        n_ceil = smallest_n(lambda m: ratio * m * i_gauss(r_lower(r, ratio * m)) >= OVERHEAD) if r > 0 else None
        n_1bit = (smallest_n(lambda m: m * (hm - leak(kdr_upper(round(p * m), m))) >= OVERHEAD)
                  if p < 0.5 and hm > h2(p) else None)
        rows.append(dict(scenario=s["sc"], link=s["link"], mobility=s["mob"], speed_kmh=s["v"], family=fam, param=par,
                         n=n, r_res=r, rho_A=ra, rho_B=rb, n_eff=neff, I_point=i_pt, I_lo=i_lo,
                         C_tot=neff * i_lo - OVERHEAD, kdr=p, hmin=hm, m1bit_point=hm - leak(p),
                         M_tot=n * (hm - leak(p)) - OVERHEAD,
                         nstar_ceil=n_ceil if n_ceil is not None else "inf",
                         nstar_1bit=n_1bit if n_1bit is not None else "inf",
                         t_ceil_min=round(n_ceil * DT / 60, 1) if n_ceil else "inf",
                         km_ceil=round(n_ceil * DT * s["v"] / 3600, 2) if n_ceil else "inf"))
write_csv(OUT / "ceiling_nstar.csv", rows)

def sel(cfg): return [r for r in rows if (r["family"], r["param"]) == cfg]
def nnum(v): return math.inf if v == "inf" else v
med_n = float(np.median([s["A"].size for s in sessions]))

def summary(cfg):
    R = sel(cfg)
    nc = [nnum(r["nstar_ceil"]) for r in R]; n1 = [nnum(r["nstar_1bit"]) for r in R]
    gain = [r["I_point"] / r["m1bit_point"] for r in R if r["m1bit_point"] > 0]
    return dict(pos=sum(r["C_tot"] > 0 for r in R), pos1=sum(r["M_tot"] > 0 for r in R),
                med_r=float(np.median([r["r_res"] for r in R])), med_I=float(np.median([r["I_point"] for r in R])),
                med_Ilo=float(np.median([r["I_lo"] for r in R])), med_m1=float(np.median([r["m1bit_point"] for r in R])),
                med_nc=float(np.median(nc)), med_n1=float(np.median(n1)), n1_inf=sum(math.isinf(x) for x in n1),
                gain=gain, R=R)

W, S = summary(WEAK), summary(STRONG)
if S["pos"] >= 1: dec = "POSITIF DALAM SESI"
elif S["med_nc"] <= 10 * med_n: dec = "POSITIF DENGAN SESI LEBIH PANJANG"
else: dec = "MUSTAHIL PRAKTIS"

fig, ax = plt.subplots(figsize=(7, 4))
for lab, sm, col in (("Eve lemah (poly 1)", W, "C0"), ("Eve kuat (savgol 11)", S, "C3")):
    xs = [r["n"] for r in sm["R"]]; ys = [nnum(r["nstar_ceil"]) for r in sm["R"]]
    ax.scatter(xs, [min(y, NMAX) for y in ys], color=col, label=f"n* ceiling, {lab}", s=18)
    ys1 = [nnum(r["nstar_1bit"]) for r in sm["R"]]
    ax.scatter(xs, [min(y, NMAX) for y in ys1], color=col, marker="x", label=f"n* 1 bit, {lab}", s=18)
ax.plot([10, 100], [10, 100], "k--", lw=0.8, label="n* = n (positif dalam sesi)")
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("n sesi"); ax.set_ylabel("n* (dibatasi 10^6 = tak hingga)")
ax.legend(fontsize=7); ax.set_title(f"n* per sesi; keputusan (Eve kuat): {dec}", fontsize=9)
fig.tight_layout(); fig.savefig(OUT / "nstar.png", dpi=150); plt.close(fig)

def line(lab, sm):
    g = f"{float(np.median(sm['gain'])):.1f}x ({len(sm['gain'])} sesi dengan margin 1 bit > 0)" if sm["gain"] else "tidak terdefinisi (margin 1 bit <= 0 di semua sesi)"
    return (f"| {lab} | {sm['med_r']:.2f} | {sm['med_I']:.2f} | {sm['med_Ilo']:.2f} | {sm['med_m1']:+.2f} | {sm['pos']} | {sm['pos1']} | "
            f"{sm['med_nc']:.0f} | {sm['med_n1'] if not math.isinf(sm['med_n1']) else 'tak hingga'} ({sm['n1_inf']} sesi tak hingga) | {g} |")

per = "\n".join(f"| {a['scenario']} | {a['n']} | {a['r_res']:.2f} | {a['I_lo']:.3f} | {a['C_tot']:+.1f} | {a['nstar_ceil']} | {a['t_ceil_min']} | {a['km_ceil']} | {a['nstar_1bit']} | {b['r_res']:.2f} | {b['C_tot']:+.1f} | {b['nstar_ceil']} |"
                for a, b in zip(S["R"], W["R"]))
txt = f"""# Ringkasan ceiling dan n*

Dibuat otomatis oleh `algoritmabaru/eksperimen/ceiling_nstar.py`. Aturan dikunci di `PRAREG.md` sebelum script ditulis. Overhead 40 bit (eps = 2^-20). Median n sesi = {med_n:.0f}.

| Kelas Eve | r residu | I per sampel (titik) | I_lo per sampel | Margin 1 bit per sampel (KDR titik) | Sesi C_tot > 0 | Sesi 1 bit M_tot > 0 | Median n* ceiling | Median n* 1 bit | Ceiling / margin 1 bit |
|---|---|---|---|---|---|---|---|---|---|
{line("Eve lemah (poly 1)", W)}
{line("Eve kuat (savgol 11)", S)}

**Keputusan (Eve kuat): {dec}**

Aturan: positif dalam sesi jika >= 1 sesi C_tot > 0; jika tidak, positif dengan sesi lebih panjang jika median n* ceiling <= 10 x median n ({10*med_n:.0f}); selain itu mustahil praktis.

## Per sesi (Eve kuat = savgol 11; kolom terakhir Eve lemah = poly 1)

| Sesi | n | r | I_lo | C_tot (bit) | n* ceiling | waktu (menit, 2 s) | jarak (km) | n* 1 bit | r (lemah) | C_tot (lemah) | n* ceiling (lemah) |
|---|---|---|---|---|---|---|---|---|---|---|---|
{per}

File: `ceiling_nstar.csv` (22 sesi x 20 detrender), `nstar.png`.

Keterbatasan: ceiling Gaussian adalah batas atas orde pertama (bukan sertifikat); ketergantungan temporal hanya lewat n_eff; Eve terukur tidak dimodelkan; n* mengandaikan r dan KDR tetap saat sesi diperpanjang.
"""
(OUT / "RINGKASAN.md").write_text(txt, encoding="utf-8")
print(f"Eve kuat: C_tot>0 {S['pos']}/22, median n* ceil {S['med_nc']:.0f}, median n* 1bit {S['med_n1']}, inf {S['n1_inf']} -> {dec}")
print(f"Eve lemah: C_tot>0 {W['pos']}/22, median n* ceil {W['med_nc']:.0f}, median n* 1bit {W['med_n1']}, inf {W['n1_inf']}")
