# Ringkasan pengurangan kebocoran Eve geometri

Dibuat otomatis oleh `algoritmabaru/eksperimen/kebocoran_geometri.py`. Aturan dikunci di `PRAREG.md`. 200 sesi sintetis per sel.

| n | kondisi | r_AB | r_true (oracle) | r_G (estimasi) | proporsi r_G >= r_true - 0.05 | sel valid | retensi laju sebenarnya | retensi laju estimasi |
|---|---|---|---|---|---|---|---|---|
| 19 | H0 | 0.77 | 0.00 | 0.44 | 1.000 | ya | 1.00 | 0.78 |
| 19 | H1a | 0.91 | 0.83 | 0.83 | 0.840 | ya | 0.33 | 0.34 |
| 19 | H1b | 0.86 | 0.68 | 0.71 | 0.930 | ya | 0.55 | 0.46 |
| 19 | H2 | 0.90 | 0.78 | 0.69 | 0.380 | ya | 0.40 | 0.60 |
| 19 | H3 | 0.88 | 0.75 | 0.73 | 0.695 | ya | 0.43 | 0.47 |
| 28 | H0 | 0.79 | 0.00 | 0.33 | 1.000 | ya | 1.00 | 0.87 |
| 28 | H1a | 0.88 | 0.72 | 0.68 | 0.605 | ya | 0.47 | 0.56 |
| 28 | H1b | 0.83 | 0.57 | 0.54 | 0.745 | ya | 0.65 | 0.68 |
| 28 | H2 | 0.86 | 0.70 | 0.51 | 0.205 | ya | 0.50 | 0.78 |
| 28 | H3 | 0.85 | 0.65 | 0.62 | 0.630 | ya | 0.54 | 0.59 |
| 35 | H0 | 0.76 | 0.00 | 0.27 | 1.000 | ya | 1.00 | 0.91 |
| 35 | H1a | 0.85 | 0.65 | 0.60 | 0.580 | ya | 0.54 | 0.64 |
| 35 | H1b | 0.80 | 0.46 | 0.45 | 0.780 | ya | 0.76 | 0.77 |
| 35 | H2 | 0.84 | 0.63 | 0.35 | 0.200 | ya | 0.59 | 0.89 |
| 35 | H3 | 0.83 | 0.58 | 0.52 | 0.560 | ya | 0.64 | 0.72 |
| 84 | H0 | 0.76 | 0.00 | 0.15 | 1.000 | ya | 1.00 | 0.97 |
| 84 | H1a | 0.81 | 0.49 | 0.33 | 0.280 | ya | 0.73 | 0.89 |
| 84 | H1b | 0.78 | 0.32 | 0.23 | 0.490 | TIDAK | 0.89 | 0.93 |
| 84 | H2 | 0.80 | 0.44 | 0.17 | 0.075 | ya | 0.79 | 0.97 |
| 84 | H3 | 0.79 | 0.40 | 0.27 | 0.325 | ya | 0.81 | 0.92 |

Retensi = median R_net / R_B.

**Keputusan: TIDAK AMAN**

- Aman dalam keluarga (H1a, H1b, H2 valid, proporsi >= 0,90): tidak.
- Biaya wajar (H0, retensi estimasi >= 0,7 untuk n >= 28): ya.
- Di luar keluarga (H3): tidak aman di luar keluarga.

File: `kebocoran_trial.csv`, `kebocoran_sel.csv`, `kebocoran.png`.

Keterbatasan: laju orde pertama; Eve oracle hanya tahu T (tidak memakai rekaman Eve); keacakan bersama Gaussian AR(1); keluarga geometri dua bentuk.
