# Ringkasan uji Eve

Dibuat otomatis oleh `algoritmabaru/eksperimen/uji_eve.py`. Aturan dikunci di `PRAREG.md`. Semua pihak memakai residu Savitzky-Golay 11; laju model Gaussian soft 3 bit (estimasi titik).

| Sesi | n | r_AB | r_E terukur (maks 6) | null 95% maks 6 | r_G geometri oracle | R_B (bit/sampel) | R_E | R_net | R_net / R_B |
|---|---|---|---|---|---|---|---|---|---|
| B | 39 | 0.25 | 0.52 | 0.42 | 0.34 | 0.044 | 0.214 | -0.169 | -3.84 |
| C (primer) | 35 | 0.72 | 0.38 | 0.44 | 0.53 | 0.489 | 0.222 | 0.267 | 0.55 |
| D | 50 | 0.08 | 0.11 | 0.37 | 0.25 | 0.004 | 0.046 | -0.042 | -10.50 |
| L | 41 | 0.38 | 0.30 | 0.41 | 0.04 | 0.107 | 0.062 | 0.045 | 0.42 |
| M | 26 | 0.18 | 0.32 | 0.49 | 0.47 | 0.023 | 0.172 | -0.149 | -6.62 |
| N (primer) | 19 | 0.84 | 0.23 | 0.57 | 0.85 | 0.818 | 0.841 | -0.023 | -0.03 |

**Keputusan (N dan C): SWEET SPOT ILUSI**

Aturan: nyata jika untuk N dan C r_E <= 0,5, r_G <= 0,5, dan R_net >= 0,5 R_B; ilusi jika untuk N atau C max(r_E, r_G) >= r_AB - 0,1 atau R_net <= 0,2 R_B; selain itu sebagian.

File: `uji_eve.csv`, `uji_eve.png`.

Keterbatasan: satu Eve terukur di posisi diam; Eve geometri oracle dicocokkan pada data sah; laju orde pertama dari estimasi titik r; n kecil.
