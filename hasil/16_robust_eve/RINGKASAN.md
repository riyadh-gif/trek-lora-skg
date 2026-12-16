# Ringkasan uji 16: robustness T4 terhadap definisi Eve

Dibuat otomatis oleh `algoritmabaru/eksperimen/eve_robust.py`. Aturan dikunci di `PRAREG.md`.

## Keputusan

- **T4-robust (residu > penghalus):** BOLEH (robust).
- **T4-SG11 (SG11-res tertinggi):** BOLEH.
- **T3-robust (anggaran berhingga PROP-ideal HQ di E-max):** dipertahankan.

## H per pasangan, ALL22

| Preprocessing | E1 SG11 | E2 SG7 | E3 SG15 | E4 MA9 | E5 Kalman | E6 poly2 | E-max |
|---|---|---|---|---|---|---|---|
| mentah | 0.380 | 0.355 | 0.387 | 0.400 | 0.426 | 0.425 | 0.349 |
| SG95 | 0.042 | 0.021 | 0.041 | 0.042 | 0.053 | 0.044 | 0.020 |
| KAL-smooth | 0.002 | 0.008 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 |
| KAL-detrend | 0.754 | 0.733 | 0.755 | 0.777 | 0.941 | 0.729 | 0.673 |
| DCT-HP | 0.944 | 0.910 | 0.949 | 0.987 | 1.023 | 0.991 | 0.889 |
| SG11-res | 2.596 | 2.541 | 2.607 | 2.594 | 2.518 | 2.633 | 2.490 |

## H per pasangan, TANPA_GEOM

| Preprocessing | E1 SG11 | E2 SG7 | E3 SG15 | E4 MA9 | E5 Kalman | E6 poly2 | E-max |
|---|---|---|---|---|---|---|---|
| mentah | 0.436 | 0.407 | 0.444 | 0.459 | 0.487 | 0.488 | 0.402 |
| SG95 | 0.048 | 0.024 | 0.047 | 0.049 | 0.061 | 0.051 | 0.023 |
| KAL-smooth | 0.002 | 0.009 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 |
| KAL-detrend | 0.863 | 0.838 | 0.864 | 0.889 | 1.042 | 0.836 | 0.772 |
| DCT-HP | 1.083 | 1.043 | 1.088 | 1.133 | 1.162 | 1.137 | 1.020 |
| SG11-res | 2.605 | 2.551 | 2.615 | 2.597 | 2.525 | 2.637 | 2.502 |

## H per pasangan, HQ

| Preprocessing | E1 SG11 | E2 SG7 | E3 SG15 | E4 MA9 | E5 Kalman | E6 poly2 | E-max |
|---|---|---|---|---|---|---|---|
| mentah | 0.176 | 0.175 | 0.197 | 0.206 | 0.236 | 0.205 | 0.169 |
| SG95 | 0.001 | 0.004 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 |
| KAL-smooth | 0.001 | 0.002 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 |
| KAL-detrend | 0.674 | 0.679 | 0.699 | 0.706 | 0.934 | 0.581 | 0.561 |
| DCT-HP | 0.800 | 0.779 | 0.826 | 0.848 | 0.903 | 0.825 | 0.747 |
| SG11-res | 2.764 | 2.709 | 2.762 | 2.756 | 2.723 | 2.780 | 2.698 |

## Eve terukur (EVE6)

| Preprocessing | terukur |
|---|---|
| mentah | 0.283 |
| SG95 | 0.053 |
| KAL-smooth | 0.020 |
| KAL-detrend | 0.556 |
| DCT-HP | 1.016 |
| SG11-res | 2.498 |

## Anggaran PROP-ideal (SG11-res), HQ

| Eve | s ideal (bit per pasangan) | n* |
|---|---|---|
| E1 SG11 | 0.176 | 1205 |
| E2 SG7 | 0.121 | 1752 |
| E3 SG15 | 0.175 | 1214 |
| E4 MA9 | 0.169 | 1260 |
| E5 Kalman | 0.136 | 1563 |
| E6 poly2 | 0.192 | 1106 |
| E-max | 0.111 | 1916 |

File: `per_definisi.csv`. Keterbatasan: model Gaussian; regresi dua regresor pada sesi pendek bisa melebih-lebihkan R; Eve terukur 6 sesi.
