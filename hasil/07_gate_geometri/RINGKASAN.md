# Ringkasan gate geometri

Dibuat otomatis oleh `algoritmabaru/eksperimen/gate_geometri.py`. Aturan dikunci di `PRAREG.md`. 199 permutasi, abort jika p < 0,05.

## A. Kalibrasi sintetis (laju abort, 200 sesi per sel)

| n | H0a tanpa tren | H0b tren linear | H1a papasan s=2 | H1b papasan s=3 |
|---|---|---|---|---|
| 19 | 0.110 | 0.050 | 0.155 | 0.135 |
| 28 | 0.045 | 0.095 | 0.090 | 0.055 |
| 35 | 0.085 | 0.080 | 0.020 | 0.090 |
| 84 | 0.080 | 0.075 | 0.040 | 0.030 |

**D1: TIDAK TERKALIBRASI** (valid jika abort palsu <= 0,10 di H0 semua n dan daya >= 0,8 di H1 untuk n >= 28)

## B dan C. Data nyata (r dan p; gate gabungan = tunggal + ganda)

| Sesi | skenario | n | papasan tunggal r (p) | papasan ganda r (p) | p gabungan | p Alice saja | p Bob saja | keputusan |
|---|---|---|---|---|---|---|---|---|
| A | V2I Straight road | 42 | 0.05 (0.855) | 0.03 (0.960) | 0.980 | 0.990 | 0.990 | - |
| B | V2I Straight road | 39 | 0.16 (0.565) | 0.17 (0.545) | 0.765 | 0.955 | 0.635 | - |
| C | V2I Turn | 35 | 0.53 (0.035) | 0.42 (0.185) | 0.080 | 0.075 | 0.075 | - |
| D | V2I Turn | 50 | 0.26 (0.210) | 0.08 (0.770) | 0.365 | 0.340 | 0.795 | - |
| E | V2I Straight road | 32 | 0.19 (0.660) | 0.12 (0.760) | 0.830 | 0.595 | 0.380 | - |
| F | V2I Straight road | 36 | 0.05 (0.900) | 0.05 (0.945) | 0.990 | 0.990 | 0.715 | - |
| G | V2I Turn | 31 | 0.21 (0.600) | 0.20 (0.615) | 0.790 | 0.610 | 0.685 | - |
| H | V2I Turn | 30 | 0.61 (0.025) | 0.72 (0.005) | 0.005 | 0.005 | 0.005 | ABORT |
| I | V2I Straight road | 37 | 0.17 (0.535) | 0.03 (0.985) | 0.815 | 0.935 | 0.875 | - |
| J | V2I Straight road | 31 | 0.52 (0.050) | 0.20 (0.570) | 0.080 | 0.085 | 0.595 | - |
| K | V2V Same direction | 41 | 0.24 (0.165) | 0.43 (0.020) | 0.020 | 0.160 | 0.010 | ABORT |
| L | V2V Same direction | 41 | 0.03 (0.850) | 0.12 (0.585) | 0.755 | 0.105 | 0.815 | - |
| M | V2V Opposite directions | 26 | 0.50 (0.105) | 0.54 (0.080) | 0.130 | 0.870 | 0.110 | - |
| N | V2V Opposite directions | 19 | 0.79 (0.005) | 0.73 (0.025) | 0.010 | 0.005 | 0.020 | ABORT |
| O | V2V Opposite directions | 26 | 0.50 (0.335) | 0.30 (0.595) | 0.430 | 0.330 | 0.680 | - |
| P | V2V Opposite directions | 28 | 0.74 (0.065) | 0.84 (0.005) | 0.005 | 0.010 | 0.005 | ABORT |
| Q | V2V Same direction | 15 | 0.23 (0.495) | 0.64 (0.025) | 0.025 | 0.885 | 0.040 | ABORT |
| R | V2V Same direction | 84 | 0.04 (0.765) | 0.12 (0.430) | 0.650 | 0.610 | 0.885 | - |
| S | V2V Same direction | 78 | 0.24 (0.035) | 0.30 (0.075) | 0.085 | 0.495 | 0.125 | - |
| T | V2V Same direction | 57 | 0.15 (0.315) | 0.17 (0.455) | 0.570 | 0.855 | 0.495 | - |
| U | V2V Opposite directions | 20 | 0.79 (0.005) | 0.44 (0.400) | 0.020 | 0.535 | 0.020 | ABORT |
| V | V2V Opposite directions | 16 | 0.68 (0.055) | 0.64 (0.155) | 0.090 | 0.070 | 0.090 | - |

Sesi abort (gate gabungan): H, K, N, P, Q, U.

**D2 (sweet spot C, P, R): MENYUSUT KE C, R**

**D3: TIDAK BISA DIPAKAI** (Alice saja sama dengan gabungan di 19/22 sesi, Bob saja 22/22; syarat >= 20/22 masing-masing)

File: `kalibrasi.csv`, `gate_nyata.csv`.

Keterbatasan: hanya dua keluarga geometri; fit tergrid; null permutasi mengabaikan autokorelasi residu (lihat kalibrasi H0); data sintetis Gaussian.
