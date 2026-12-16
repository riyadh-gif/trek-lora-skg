# Ringkasan n* panjang blok hingga dan peta sweet spot

Dibuat otomatis oleh `algoritmabaru/eksperimen/finite_length.py`. Aturan dikunci di `PRAREG.md`. eps_rec = eps_PA = 2^-20 (z_rec = 4.76), overhead 40 bit, r pada batas bawah 99%.

| Kelas Eve | median n* hard 1 | soft 1 | soft 2 | soft 3 | median n*_hard / n*_soft3 |
|---|---|---|---|---|---|
| Eve kuat (savgol 11) | 2140 | 1385 | 1042 | 958 | 2.23 |
| Eve lemah (poly 1) | 1582 | 956 | 601 | 520 | 2.77 |

**Keputusan (Eve kuat): SOFT BERTAHAN PADA PANJANG HINGGA**

Aturan: bertahan jika median rasio >= 1,5; hilang jika < 1,2; selain itu tidak konklusif.

## Kelas sesi (Eve kuat; ambang 10 x n)

- Cukup untuk keduanya: 1 (R)
- Sweet spot (hanya soft 3 bit cukup): 4 (C, N, O, P)
- Tidak layak: 17 (A, B, D, E, F, G, H, I, J, K, L, M, Q, S, T, U, V)

## Kurva sweet spot (n_eff = n, interval 2 s)

| r | n* hard 1 | menit | n* soft 3 | menit |
|---|---|---|---|---|
| 0.30 | 5924 | 197.5 | 2762 | 92.1 |
| 0.35 | 4268 | 142.3 | 1977 | 65.9 |
| 0.40 | 3192 | 106.4 | 1467 | 48.9 |
| 0.45 | 2454 | 81.8 | 1117 | 37.2 |
| 0.50 | 1925 | 64.2 | 867 | 28.9 |
| 0.55 | 1532 | 51.1 | 681 | 22.7 |
| 0.60 | 1232 | 41.1 | 539 | 18.0 |
| 0.65 | 997 | 33.2 | 429 | 14.3 |
| 0.70 | 809 | 27.0 | 341 | 11.4 |
| 0.75 | 655 | 21.8 | 269 | 9.0 |
| 0.80 | 527 | 17.6 | 210 | 7.0 |
| 0.85 | 416 | 13.9 | 159 | 5.3 |
| 0.90 | 318 | 10.6 | 115 | 3.8 |
| 0.95 | 224 | 7.5 | 75 | 2.5 |

## Per sesi (Eve kuat)

| Sesi | n | r | n* hard 1 | n* soft 1 | n* soft 2 | n* soft 3 | kelas |
|---|---|---|---|---|---|---|---|
| A | 42 | 0.52 | 2287 | 1480 | 1114 | 1024 | tidak layak |
| B | 39 | 0.25 | 9057 | 6014 | 4605 | 4246 | tidak layak |
| C | 35 | 0.72 | 768 | 481 | 351 | 320 | sweet spot |
| D | 50 | 0.08 | 103149 | 68929 | 52983 | 48879 | tidak layak |
| E | 32 | 0.73 | 794 | 496 | 361 | 330 | tidak layak |
| F | 36 | 0.44 | 2886 | 1888 | 1431 | 1317 | tidak layak |
| G | 31 | 0.53 | 1994 | 1290 | 971 | 892 | tidak layak |
| H | 30 | 0.61 | 1287 | 822 | 613 | 562 | tidak layak |
| I | 37 | 0.40 | 3800 | 2494 | 1895 | 1745 | tidak layak |
| J | 31 | 0.62 | 1112 | 709 | 527 | 483 | tidak layak |
| K | 41 | 0.14 | 31372 | 20931 | 16074 | 14826 | tidak layak |
| L | 41 | 0.38 | 3696 | 2430 | 1849 | 1703 | tidak layak |
| M | 26 | 0.18 | 16976 | 11310 | 8679 | 8004 | tidak layak |
| N | 19 | 0.84 | 481 | 292 | 204 | 185 | sweet spot |
| O | 26 | 0.80 | 557 | 342 | 244 | 222 | sweet spot |
| P | 28 | 0.87 | 383 | 230 | 159 | 143 | sweet spot |
| Q | 15 | 0.69 | 1208 | 759 | 557 | 510 | tidak layak |
| R | 84 | 0.70 | 829 | 521 | 382 | 349 | cukup keduanya |
| S | 78 | 0.32 | 5492 | 3628 | 2770 | 2552 | tidak layak |
| T | 57 | 0.25 | 9138 | 6067 | 4646 | 4283 | tidak layak |
| U | 20 | 0.35 | 4712 | 3107 | 2369 | 2183 | tidak layak |
| V | 16 | 0.54 | 1620 | 1046 | 786 | 722 | tidak layak |

File: `finite_length.csv`, `sweet_spot_curve.csv`, `sweet_spot.png`.

Keterbatasan: pendekatan normal orde kedua, bukan kode nyata; model Gaussian dan n_eff; Eve hanya tahu komponen yang dibuang detrender.
