# Ringkasan uji 14: panjang kunci terhadap Eve terukur, kode nyata

Dibuat otomatis oleh `algoritmabaru/eksperimen/eve_terukur.py`. Aturan dikunci di `PRAREG.md`. Sesi ber-Eve: B, C, D, L, M, N. D4: 200 urutan per sel, seed 20261214, K maks 40; rhat LOSO. Self-check fungsi uji 13: m=1 f=1.189; m=2 f=1.189; m=3 f=1.152.

## Keputusan

- **Klaim "kunci positif terhadap Eve terukur dengan kode nyata": TIDAK BOLEH** (0 dari 6 konfigurasi EVE6 LAYAK).
- Konfigurasi terbaik EVE6: seri antara 6 konfigurasi (TIDAK LAYAK). Terbaik dari 6 konfigurasi, jadi optimis.
- D0 (satu sesi): lihat tabel; satu sesi cukup hanya jika l >= 128.

## D0 ringkas (6 sesi)

| P | m | sesi l >= 128 | sesi l > 0 | median (l Eve terukur - l Eve tren) |
|---|---|---|---|---|
| mentah | 1 | 0 | 0 | - |
| mentah | 2 | 0 | 0 | - |
| mentah | 3 | 0 | 0 | - |
| SG11 | 1 | 0 | 0 | -6.2 |
| SG11 | 2 | 0 | 0 | -9.0 |
| SG11 | 3 | 0 | 0 | -10.2 |

## D4 semua sel

| Pool | P | m | P(capai dalam 40), nyata | median E | Kategori | P ideal | median E ideal | median f | median menit | median paket Alice |
|---|---|---|---|---|---|---|---|---|---|---|
| EVE6 | mentah | 1 | 0.000 | inf | TIDAK LAYAK | 0.000 | inf | inf | inf | inf |
| EVE6 | mentah | 2 | 0.000 | inf | TIDAK LAYAK | 0.000 | inf | inf | inf | inf |
| EVE6 | mentah | 3 | 0.000 | inf | TIDAK LAYAK | 0.000 | inf | inf | inf | inf |
| EVE6 | SG11 | 1 | 0.000 | inf | TIDAK LAYAK | 0.000 | inf | inf | inf | inf |
| EVE6 | SG11 | 2 | 0.000 | inf | TIDAK LAYAK | 0.000 | inf | inf | inf | inf |
| EVE6 | SG11 | 3 | 0.000 | inf | TIDAK LAYAK | 0.000 | inf | inf | inf | inf |
| EVE_V2V | mentah | 1 | 0.000 | inf | TIDAK LAYAK | 0.000 | inf | inf | inf | inf |
| EVE_V2V | mentah | 2 | 0.000 | inf | TIDAK LAYAK | 0.000 | inf | inf | inf | inf |
| EVE_V2V | mentah | 3 | 0.000 | inf | TIDAK LAYAK | 0.000 | inf | inf | inf | inf |
| EVE_V2V | SG11 | 1 | 0.000 | inf | TIDAK LAYAK | 0.000 | inf | inf | inf | inf |
| EVE_V2V | SG11 | 2 | 0.000 | inf | TIDAK LAYAK | 0.000 | inf | inf | inf | inf |
| EVE_V2V | SG11 | 3 | 0.000 | inf | TIDAK LAYAK | 0.000 | inf | inf | inf | inf |

## D0 per sesi

| Sesi | P | m | n | n_eff | R_E | R_E,up | rhat | H Eve terukur | H Eve tren | bocor nyata | bocor ideal | l Eve terukur | l Eve tren |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B | SG11 | 1 | 39 | 37.2 | 0.52 | 0.76 | 0.53 | 24.8 | 37.2 | 39 | 43.1 | -85.6 | -73.1 |
| B | SG11 | 2 | 39 | 37.2 | 0.52 | 0.76 | 0.53 | 55.8 | 74.4 | 78 | 80.3 | -100.2 | -81.6 |
| B | SG11 | 3 | 39 | 37.2 | 0.52 | 0.76 | 0.53 | 90.3 | 111.6 | 117 | 119.3 | -110.9 | -89.6 |
| B | mentah | 1 | 39 | 5.3 | 0.32 | 0.66 | 0.90 | 4.0 | 5.3 | 11 | 9.3 | -78.3 | - |
| B | mentah | 2 | 39 | 5.3 | 0.32 | 0.66 | 0.90 | 8.7 | 10.5 | 42 | 34.3 | -111.3 | - |
| B | mentah | 3 | 39 | 5.3 | 0.32 | 0.66 | 0.90 | 13.8 | 15.8 | 81 | 72.3 | -151.5 | - |
| C | SG11 | 1 | 35 | 33.8 | 0.38 | 0.68 | 0.52 | 25.1 | 33.8 | 29 | 25.8 | -75.2 | -66.5 |
| C | SG11 | 2 | 35 | 33.8 | 0.38 | 0.68 | 0.52 | 54.9 | 67.6 | 64 | 56.4 | -87.1 | -74.4 |
| C | SG11 | 3 | 35 | 33.8 | 0.38 | 0.68 | 0.52 | 87.1 | 101.3 | 99 | 91.2 | -96.2 | -81.9 |
| C | mentah | 1 | 35 | 12.6 | 0.27 | 0.60 | 0.90 | 10.2 | 12.6 | 18 | 16.3 | -79.1 | - |
| C | mentah | 2 | 35 | 12.6 | 0.27 | 0.60 | 0.90 | 21.8 | 25.2 | 50 | 43.7 | -106.2 | - |
| C | mentah | 3 | 35 | 12.6 | 0.27 | 0.60 | 0.90 | 34.0 | 37.8 | 83 | 71.6 | -133.2 | - |
| D | SG11 | 1 | 50 | 46.6 | 0.11 | 0.45 | 0.53 | 41.9 | 46.6 | 50 | 57.5 | -79.4 | -74.7 |
| D | SG11 | 2 | 50 | 46.6 | 0.11 | 0.45 | 0.53 | 86.7 | 93.3 | 100 | 107.6 | -91.3 | -84.7 |
| D | SG11 | 3 | 50 | 46.6 | 0.11 | 0.45 | 0.53 | 132.6 | 139.9 | 150 | 162.7 | -101.7 | -94.3 |
| D | mentah | 1 | 50 | 8.8 | 0.26 | 0.58 | 0.90 | 7.3 | 8.8 | 31 | 33.3 | -95.0 | - |
| D | mentah | 2 | 50 | 8.8 | 0.26 | 0.58 | 0.90 | 15.5 | 17.7 | 62 | 59.0 | -124.5 | - |
| D | mentah | 3 | 50 | 8.8 | 0.26 | 0.58 | 0.90 | 24.1 | 26.5 | 112 | 116.3 | -172.2 | - |
| L | SG11 | 1 | 41 | 39.1 | 0.17 | 0.51 | 0.53 | 34.0 | 39.1 | 41 | 41.7 | -78.3 | -73.3 |
| L | SG11 | 2 | 41 | 39.1 | 0.17 | 0.51 | 0.53 | 71.0 | 78.1 | 82 | 79.2 | -89.0 | -81.9 |
| L | SG11 | 3 | 41 | 39.1 | 0.17 | 0.51 | 0.53 | 109.3 | 117.2 | 123 | 120.3 | -98.0 | -90.1 |
| L | mentah | 1 | 41 | 10.7 | 0.36 | 0.68 | 0.90 | 7.9 | 10.7 | 29 | 28.0 | -92.4 | - |
| L | mentah | 2 | 41 | 10.7 | 0.36 | 0.68 | 0.90 | 17.4 | 21.4 | 70 | 71.2 | -130.6 | - |
| L | mentah | 3 | 41 | 10.7 | 0.36 | 0.68 | 0.90 | 27.6 | 32.1 | 109 | 105.8 | -165.7 | - |
| M | SG11 | 1 | 26 | 25.9 | 0.32 | 0.71 | 0.53 | 18.5 | 25.9 | 26 | 28.0 | -78.8 | -71.4 |
| M | SG11 | 2 | 26 | 25.9 | 0.32 | 0.71 | 0.53 | 40.9 | 51.7 | 52 | 55.4 | -89.1 | -78.2 |
| M | SG11 | 3 | 26 | 25.9 | 0.32 | 0.71 | 0.53 | 65.3 | 77.6 | 78 | 80.8 | -96.9 | -84.6 |
| M | mentah | 1 | 26 | 5.6 | 0.09 | 0.52 | 0.90 | 4.8 | 5.6 | 21 | 15.7 | -87.5 | - |
| M | mentah | 2 | 26 | 5.6 | 0.09 | 0.52 | 0.90 | 10.2 | 11.2 | 41 | 34.0 | -108.8 | - |
| M | mentah | 3 | 26 | 5.6 | 0.09 | 0.52 | 0.90 | 15.7 | 16.9 | 67 | 71.3 | -135.6 | - |
| N | SG11 | 1 | 19 | 16.9 | 0.26 | 0.71 | 0.52 | 12.1 | 16.9 | 15 | 13.0 | -74.2 | -69.4 |
| N | SG11 | 2 | 19 | 16.9 | 0.26 | 0.71 | 0.52 | 26.7 | 33.8 | 33 | 28.8 | -84.3 | -77.2 |
| N | SG11 | 3 | 19 | 16.9 | 0.26 | 0.71 | 0.52 | 42.7 | 50.8 | 52 | 46.4 | -93.6 | -85.5 |
| N | mentah | 1 | 19 | 3.0 | 0.28 | 0.74 | 0.90 | 2.1 | 3.0 | 7 | 7.7 | -76.3 | - |
| N | mentah | 2 | 19 | 3.0 | 0.28 | 0.74 | 0.90 | 4.6 | 6.0 | 24 | 22.1 | -97.4 | - |
| N | mentah | 3 | 19 | 3.0 | 0.28 | 0.74 | 0.90 | 7.4 | 9.0 | 43 | 38.2 | -119.8 | - |

File: `d0_per_sesi.csv`, `d4_per_urutan.csv`, `ringkasan.csv`.

Keterbatasan: Eve satu posisi diam per sesi, 6 sesi (3 V2V); model Gaussian linear untuk Eve (Eve nonlinear atau berkolusi bisa lebih kuat); pertemuan independen; terbaik dari 6 konfigurasi bersifat optimis; keterbatasan kode sama dengan uji 12-13.
