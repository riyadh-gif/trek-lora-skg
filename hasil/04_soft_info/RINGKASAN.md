# Ringkasan soft information vs 1 bit vs ceiling

Dibuat otomatis oleh `algoritmabaru/eksperimen/soft_info.py`. Aturan dikunci di `PRAREG.md` sebelum script ditulis. Semua skema dihitung pada batas bawah r 99% (Fisher z, n_eff), overhead 40 bit.

## Median n* (22 sesi)

| Kelas Eve | hard 1 bit | soft 1 bit | soft 2 bit | soft 3 bit | ceiling | median n*_soft / n*_ceil | median n*_hard / n*_soft | sesi n*_soft <= n |
|---|---|---|---|---|---|---|---|---|
| Eve kuat (savgol 11) | 761 | 531 | 409 | 378 | 360 | 1.05 | 2.01 | 0 |
| Eve lemah (poly 1) | 613 | 460 | 309 | 276 | 252 | 1.08 | 2.21 | 0 |

Sesi dalam rasio (Eve kuat): 22. m terbaik per sesi (Eve kuat): 1 bit 0, 2 bit 0, 3 bit 22.

**Keputusan (Eve kuat): SOFT INFORMATION MENUTUP SELISIH**

Aturan: menutup selisih jika median n*_soft / n*_ceil <= 1,5 dan median n*_hard / n*_soft >= 2; tidak sepadan jika median n*_hard / n*_soft < 1,3; selain itu tidak konklusif.

## Validasi model (deskriptif)

KDR empiris vs prediksi Gaussian arccos(r)/pi: median selisih absolut 0.046 (Eve kuat), 0.053 (Eve lemah); Spearman 0.71 dan 0.61.

## Per sesi, Eve kuat

| Sesi | n | r | n_eff | n* hard 1 | n* soft 1 | n* soft 2 | n* soft 3 | n* ceiling |
|---|---|---|---|---|---|---|---|---|
| A | 42 | 0.52 | 31.9 | 813 | 567 | 437 | 404 | 385 |
| B | 39 | 0.25 | 37.2 | 3182 | 2203 | 1730 | 1607 | 1538 |
| C | 35 | 0.72 | 33.8 | 279 | 198 | 148 | 135 | 128 |
| D | 50 | 0.08 | 46.6 | 36143 | 24988 | 19697 | 18322 | 17546 |
| E | 32 | 0.73 | 28.9 | 289 | 205 | 153 | 139 | 132 |
| F | 36 | 0.44 | 32.9 | 1021 | 710 | 551 | 511 | 488 |
| G | 31 | 0.53 | 26.6 | 709 | 495 | 381 | 352 | 336 |
| H | 30 | 0.61 | 27.7 | 461 | 323 | 246 | 227 | 216 |
| I | 37 | 0.40 | 30.3 | 1342 | 932 | 726 | 673 | 643 |
| J | 31 | 0.62 | 31.0 | 399 | 280 | 213 | 196 | 186 |
| K | 41 | 0.14 | 36.0 | 10999 | 7608 | 5991 | 5571 | 5334 |
| L | 41 | 0.38 | 39.1 | 1304 | 905 | 706 | 655 | 626 |
| M | 26 | 0.18 | 25.9 | 5955 | 4120 | 3242 | 3014 | 2885 |
| N | 19 | 0.84 | 16.9 | 180 | 131 | 93 | 84 | 79 |
| O | 26 | 0.80 | 24.6 | 206 | 148 | 108 | 98 | 92 |
| P | 28 | 0.87 | 27.5 | 145 | 106 | 74 | 67 | 63 |
| Q | 15 | 0.69 | 10.3 | 437 | 309 | 232 | 212 | 201 |
| R | 84 | 0.70 | 81.1 | 300 | 212 | 159 | 146 | 138 |
| S | 78 | 0.32 | 71.1 | 1933 | 1341 | 1049 | 974 | 931 |
| T | 57 | 0.25 | 53.6 | 3210 | 2223 | 1745 | 1621 | 1552 |
| U | 20 | 0.35 | 18.2 | 1660 | 1152 | 900 | 835 | 799 |
| V | 16 | 0.54 | 16.0 | 576 | 403 | 310 | 286 | 273 |

File: `soft_info.csv`, `soft_info.png`.

Keterbatasan: laju yang bisa dicapai di bawah model Gaussian, bukan kode rekonsiliasi nyata; penalti panjang blok hingga belum dihitung; Eve hanya tahu komponen yang dibuang detrender.
