# Ringkasan uji 17: KDR Eve tanpa model entropi

Dibuat otomatis oleh `algoritmabaru/eksperimen/kdr_eve.py`. Aturan dikunci di `PRAREG.md`.

## Keputusan

- **T6a (penghalus: Eve hampir sebaik Bob):** BOLEH. Selisih KDR Eve-filter - KDR Bob, ALL22: SG95 -0.115; KAL-smooth -0.070.
- **T6b (SG11-res: Eve mendekati acak):** BOLEH. KDR Eve-OLS SG11-res ALL22 = 0.439.
- **T6c (grafik utama):** DIPAKAI.
- **T7 (per sesi):** BOLEH. Residu > penghalus di 20/22 sesi; gagal di: H, N.
- **Cek LISK (KDR turun saat alpha naik):** LOLOS. alpha 0.0: 0.184; alpha 0.1: 0.159; alpha 0.25: 0.110; alpha 0.5: 0.049.

## KDR per preprocessing

| Pool | Preprocessing | KDR Bob | KDR Eve-filter (E-max) | KDR Eve-OLS (E-max) | Eve-filter - Bob |
|---|---|---|---|---|---|
| ALL22 | mentah | 0.305 | 0.260 | 0.256 | -0.044 |
| ALL22 | SG95 | 0.261 | 0.146 | 0.115 | -0.115 |
| ALL22 | KAL-smooth | 0.139 | 0.069 | 0.000 | -0.070 |
| ALL22 | KAL-detrend | 0.328 | 0.271 | 0.336 | -0.057 |
| ALL22 | DCT-HP | 0.337 | 0.286 | 0.334 | -0.052 |
| ALL22 | SG11-res | 0.428 | 0.367 | 0.439 | -0.061 |
| TANPA_GEOM | mentah | 0.314 | 0.271 | 0.268 | -0.042 |
| TANPA_GEOM | SG95 | 0.266 | 0.157 | 0.121 | -0.109 |
| TANPA_GEOM | KAL-smooth | 0.149 | 0.073 | 0.000 | -0.075 |
| TANPA_GEOM | KAL-detrend | 0.345 | 0.280 | 0.342 | -0.065 |
| TANPA_GEOM | DCT-HP | 0.349 | 0.300 | 0.349 | -0.049 |
| TANPA_GEOM | SG11-res | 0.429 | 0.373 | 0.438 | -0.056 |
| HQ | mentah | 0.276 | 0.272 | 0.268 | -0.004 |
| HQ | SG95 | 0.220 | 0.153 | 0.130 | -0.067 |
| HQ | KAL-smooth | 0.086 | 0.071 | 0.000 | -0.015 |
| HQ | KAL-detrend | 0.324 | 0.264 | 0.328 | -0.060 |
| HQ | DCT-HP | 0.298 | 0.283 | 0.339 | -0.015 |
| HQ | SG11-res | 0.376 | 0.346 | 0.447 | -0.030 |
| EVE6 | mentah | 0.308 | 0.467 | - | 0.159 |
| EVE6 | SG95 | 0.235 | 0.483 | - | 0.248 |
| EVE6 | KAL-smooth | 0.108 | 0.492 | - | 0.384 |
| EVE6 | KAL-detrend | 0.308 | 0.492 | - | 0.184 |
| EVE6 | DCT-HP | 0.371 | 0.486 | - | 0.114 |
| EVE6 | SG11-res | 0.460 | 0.495 | - | 0.035 |

Baris EVE6: kolom Eve-filter berisi Eve terukur (preprocessing diterapkan pada RSSI Eve sendiri). File: `kdr.csv`. Keterbatasan: Eve-OLS fitting in-sample; pemilihan E-max dan seri Eve terukur memakai label Alice (optimistis untuk Eve); Eve terukur 6 sesi.
