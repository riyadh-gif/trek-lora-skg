# Anggaran duty cycle untuk ukuran akumulasi uji 18 dan satu pertemuan uji 19 (perhitungan turunan, bukan uji baru).
# Usage: py -3.14 -I duty_cycle18.py <hasil/18_kode_baik>
import csv, statistics, sys
from pathlib import Path

TOA, BUDGET = 0.0566, 36.0  # s per paket (SF7, BW 125 kHz, 20 byte); s per jam per node (1%, Tobs 1 jam)
D = Path(sys.argv[1])
rows = list(csv.DictReader(open(D / "per_urutan.csv", encoding="utf-8")))
out = []
for K in sorted({int(r["K"]) for r in rows}):
    sub = [r for r in rows if int(r["K"]) == K and r["varian"] == "irr"]
    n = statistics.median(float(r["n"]) for r in sub)
    out.append(dict(K=K, median_n=n, menit_kontak=round(statistics.median(float(r["menit"]) for r in sub), 1),
                    waktu_udara_s=round(n * TOA, 1), jam_anggaran=round(n * TOA / BUDGET, 2)))
out.append(dict(K="uji19 n=400", median_n=400, menit_kontak=13.3, waktu_udara_s=round(400 * TOA, 1), jam_anggaran=round(400 * TOA / BUDGET, 2)))
assert abs(BUDGET / TOA - 636) < 1  # 636 paket per jam, Regulasi_DutyCycle.md
with open(D / "duty_cycle.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for o in out: print(o)
