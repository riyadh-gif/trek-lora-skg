# Ringkasan uji 16: robustness T4 terhadap definisi Eve

Dibuat otomatis oleh `algoritmabaru/eksperimen/eve_robust.py`. Aturan dikunci di `PRAREG.md`.

## Keputusan

- **T4-robust (residu > penghalus):** BOLEH (robust).
- **T4-SG11 (SG11-res tertinggi):** BOLEH.
- **T3-robust (anggaran berhingga PROP-ideal HQ di E-max):** GUGUR.

## H per pasangan, ALL22

| Preprocessing | E1 SG11 | E2 SG7 | E3 SG15 | E4 MA9 | E5 Kalman | E6 poly2 | E-max |
|---|---|---|---|---|---|---|---|
| mentah | 0.246 | 0.223 | 0.252 | 0.264 | 0.279 | 0.286 | 0.244 |
| SG95 | 0.022 | 0.010 | 0.022 | 0.024 | 0.029 | 0.026 | 0.020 |
| KAL-smooth | 0.001 | 0.001 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| KAL-detrend | 0.416 | 0.377 | 0.427 | 0.446 | 0.427 | 0.484 | 0.414 |
| DCT-HP | 0.530 | 0.495 | 0.577 | 0.587 | 0.633 | 0.657 | 0.528 |
| SG11-res | 1.810 | 1.621 | 1.862 | 1.685 | 1.284 | 2.156 | 1.766 |

## H per pasangan, TANPA_GEOM

| Preprocessing | E1 SG11 | E2 SG7 | E3 SG15 | E4 MA9 | E5 Kalman | E6 poly2 | E-max |
|---|---|---|---|---|---|---|---|
| mentah | 0.282 | 0.256 | 0.289 | 0.303 | 0.320 | 0.329 | 0.280 |
| SG95 | 0.026 | 0.011 | 0.025 | 0.027 | 0.034 | 0.029 | 0.023 |
| KAL-smooth | 0.001 | 0.001 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| KAL-detrend | 0.477 | 0.433 | 0.490 | 0.511 | 0.489 | 0.554 | 0.476 |
| DCT-HP | 0.609 | 0.569 | 0.663 | 0.674 | 0.723 | 0.755 | 0.606 |
| SG11-res | 1.834 | 1.680 | 1.882 | 1.695 | 1.293 | 2.178 | 1.785 |

## H per pasangan, HQ

| Preprocessing | E1 SG11 | E2 SG7 | E3 SG15 | E4 MA9 | E5 Kalman | E6 poly2 | E-max |
|---|---|---|---|---|---|---|---|
| mentah | 0.105 | 0.103 | 0.122 | 0.130 | 0.152 | 0.129 | 0.105 |
| SG95 | 0.000 | 0.002 | 0.000 | 0.000 | 0.004 | 0.000 | 0.000 |
| KAL-smooth | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| KAL-detrend | 0.272 | 0.256 | 0.296 | 0.318 | 0.323 | 0.382 | 0.271 |
| DCT-HP | 0.463 | 0.440 | 0.485 | 0.419 | 0.529 | 0.520 | 0.459 |
| SG11-res | 2.034 | 1.775 | 2.046 | 1.823 | 1.431 | 2.323 | 1.979 |

## Eve terukur (EVE6)

| Preprocessing | terukur |
|---|---|
| mentah | 0.177 |
| SG95 | 0.032 |
| KAL-smooth | 0.010 |
| KAL-detrend | 0.371 |
| DCT-HP | 0.706 |
| SG11-res | 1.867 |

## Anggaran PROP-ideal (SG11-res), HQ

| Eve | s ideal (bit per pasangan) | n* |
|---|---|---|
| E1 SG11 | -0.553 | inf |
| E2 SG7 | -0.812 | inf |
| E3 SG15 | -0.541 | inf |
| E4 MA9 | -0.764 | inf |
| E5 Kalman | -1.156 | inf |
| E6 poly2 | -0.264 | inf |
| E-max | -0.608 | inf |

File: `per_definisi.csv`. Keterbatasan: model Gaussian; regresi dua regresor pada sesi pendek bisa melebih-lebihkan R; Eve terukur 6 sesi.
