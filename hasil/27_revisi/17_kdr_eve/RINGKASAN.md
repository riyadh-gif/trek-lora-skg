# Ringkasan uji 17: KDR Eve tanpa model entropi

Dibuat otomatis oleh `algoritmabaru/eksperimen/kdr_eve.py`. Aturan dikunci di `PRAREG.md`.

## Keputusan

- **T6a (penghalus: Eve hampir sebaik Bob):** BOLEH. Selisih KDR Eve-filter - KDR Bob, ALL22: SG95 -0.060; KAL-smooth -0.053.
- **T6b (SG11-res: Eve mendekati acak):** BOLEH. KDR Eve-OLS SG11-res ALL22 = 0.463.
- **T6c (grafik utama):** DIPAKAI.
- **T7 (per sesi):** BOLEH. Residu > penghalus di 20/22 sesi; gagal di: H, N.
- **Cek LISK (KDR turun saat alpha naik):** LOLOS. alpha 0.0: 0.184; alpha 0.1: 0.159; alpha 0.25: 0.110; alpha 0.5: 0.049.

## KDR per preprocessing

| Pool | Preprocessing | KDR Bob | KDR Eve-filter (E-max) | KDR Eve-OLS (E-max) | Eve-filter - Bob |
|---|---|---|---|---|---|
| ALL22 | mentah | 0.305 | 0.279 | 0.278 | -0.025 |
| ALL22 | SG95 | 0.261 | 0.201 | 0.205 | -0.060 |
| ALL22 | KAL-smooth | 0.139 | 0.086 | 0.211 | -0.053 |
| ALL22 | KAL-detrend | 0.328 | 0.304 | 0.353 | -0.024 |
| ALL22 | DCT-HP | 0.337 | 0.314 | 0.351 | -0.024 |
| ALL22 | SG11-res | 0.428 | 0.467 | 0.463 | 0.038 |
| TANPA_GEOM | mentah | 0.314 | 0.293 | 0.293 | -0.021 |
| TANPA_GEOM | SG95 | 0.266 | 0.214 | 0.220 | -0.053 |
| TANPA_GEOM | KAL-smooth | 0.149 | 0.089 | 0.207 | -0.059 |
| TANPA_GEOM | KAL-detrend | 0.345 | 0.313 | 0.362 | -0.032 |
| TANPA_GEOM | DCT-HP | 0.349 | 0.329 | 0.368 | -0.021 |
| TANPA_GEOM | SG11-res | 0.429 | 0.475 | 0.464 | 0.045 |
| HQ | mentah | 0.276 | 0.294 | 0.298 | 0.019 |
| HQ | SG95 | 0.220 | 0.242 | 0.261 | 0.022 |
| HQ | KAL-smooth | 0.086 | 0.078 | 0.168 | -0.007 |
| HQ | KAL-detrend | 0.324 | 0.320 | 0.346 | -0.004 |
| HQ | DCT-HP | 0.298 | 0.331 | 0.350 | 0.034 |
| HQ | SG11-res | 0.376 | 0.466 | 0.458 | 0.089 |
| EVE6 | mentah | 0.308 | 0.467 | - | 0.159 |
| EVE6 | SG95 | 0.235 | 0.483 | - | 0.248 |
| EVE6 | KAL-smooth | 0.108 | 0.492 | - | 0.384 |
| EVE6 | KAL-detrend | 0.308 | 0.492 | - | 0.184 |
| EVE6 | DCT-HP | 0.371 | 0.486 | - | 0.114 |
| EVE6 | SG11-res | 0.460 | 0.495 | - | 0.035 |

Baris EVE6: kolom Eve-filter berisi Eve terukur (preprocessing diterapkan pada RSSI Eve sendiri). File: `kdr.csv`. Keterbatasan: Eve-OLS fitting in-sample; pemilihan E-max dan seri Eve terukur memakai label Alice (optimistis untuk Eve); Eve terukur 6 sesi.
