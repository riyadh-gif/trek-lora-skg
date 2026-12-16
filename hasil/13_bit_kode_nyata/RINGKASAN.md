# Ringkasan uji 13: jumlah bit per sampel di bawah kode nyata (D4)

Dibuat otomatis oleh `algoritmabaru/eksperimen/bit_kode_nyata.py`. Aturan dikunci di `PRAREG.md`. 200 urutan per pool dan m; rhat 0.7; K maks 40. HQ m = 3 urutan 20-199 diambil dari uji 12; 20 urutan pertama dijalankan ulang dan identik. Self-check: m=1 f=1.189; m=2 f=1.189; m=3 f=1.152; reproduksi uji 12 (urutan 0, K = 40: 1712 + 1902 + 1902) OK.

## Keputusan (pool HQ, kode nyata)

- **D4 dengan kode nyata tidak layak untuk m berapa pun di HQ.**
- m terbaik: kode nyata **seri antara semua m (TIDAK LAYAK)**; ideal **seri antara semua m (LAYAK TERBATAS)**. Urutan **tidak terdefinisi (kode nyata seri)**.
- Efisiensi (median f, HQ): m=1: 1.172 (sedang); m=2: 1.166 (sedang); m=3: 1.124 (dekat ideal).
- Pool CP eksploratori (asal post hoc uji 12): m=1: TIDAK LAYAK (P = 0.000, median E inf); m=2: TIDAK LAYAK (P = 0.000, median E inf); m=3: TIDAK LAYAK (P = 0.000, median E inf). Bukan klaim terkonfirmasi.

## Semua sel

| Pool | m | Dekoder | P(capai dalam 40) | median E | persentil 90 E | Kategori | median f | median menit | median paket Alice |
|---|---|---|---|---|---|---|---|---|---|
| HQ | 1 | nyata | 0.000 | inf | inf | TIDAK LAYAK | 1.172 | inf | inf |
| HQ | 1 | ideal | 1.000 | 24.0 | 27.0 | LAYAK TERBATAS | 1.000 | - | - |
| HQ | 2 | nyata | 0.000 | inf | inf | TIDAK LAYAK | 1.166 | inf | inf |
| HQ | 2 | ideal | 1.000 | 17.0 | 19.0 | LAYAK TERBATAS | 1.000 | - | - |
| HQ | 3 | nyata | 0.000 | inf | inf | TIDAK LAYAK | 1.124 | inf | inf |
| HQ | 3 | ideal | 1.000 | 17.0 | 20.0 | LAYAK TERBATAS | 1.000 | - | - |
| CP | 1 | nyata | 0.000 | inf | inf | TIDAK LAYAK | 1.174 | inf | inf |
| CP | 1 | ideal | 1.000 | 26.0 | 27.0 | LAYAK TERBATAS | 1.000 | - | - |
| CP | 2 | nyata | 0.000 | inf | inf | TIDAK LAYAK | 1.185 | inf | inf |
| CP | 2 | ideal | 1.000 | 17.0 | 19.0 | LAYAK TERBATAS | 1.000 | - | - |
| CP | 3 | nyata | 0.000 | inf | inf | TIDAK LAYAK | 1.124 | inf | inf |
| CP | 3 | ideal | 1.000 | 18.0 | 18.0 | LAYAK TERBATAS | 1.000 | - | - |
| TANPA_GEOM | 1 | nyata | 0.000 | inf | inf | TIDAK LAYAK | inf | inf | inf |
| TANPA_GEOM | 1 | ideal | 0.000 | inf | inf | TIDAK LAYAK | 1.000 | - | - |
| TANPA_GEOM | 2 | nyata | 0.000 | inf | inf | TIDAK LAYAK | inf | inf | inf |
| TANPA_GEOM | 2 | ideal | 0.000 | inf | inf | TIDAK LAYAK | 1.000 | - | - |
| TANPA_GEOM | 3 | nyata | 0.000 | inf | inf | TIDAK LAYAK | inf | inf | inf |
| TANPA_GEOM | 3 | ideal | 0.000 | inf | inf | TIDAK LAYAK | 1.000 | - | - |

Ideal = neraca information spectrum dengan biaya tetap nyata pada urutan yang sama. File: `per_urutan.csv`, `ringkasan.csv`.

Keterbatasan: sama dengan uji 12 (kode dianggap rate-compatible tanpa kerugian, bisection mengandaikan sukses monoton, mulai dari K ideal, LDPC reguler bobot 3, entropi n_eff x m di bawah Eve tren, pertemuan independen, pool kecil, Eve geometri tidak ditangani); urutan yang gagal di ideal tidak dijalankan dengan kode nyata; pool CP eksploratori.
