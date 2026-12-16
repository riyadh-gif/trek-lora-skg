# Ringkasan uji 25: pembangkitan kunci end-to-end TREK (sintetis)

Dibuat otomatis oleh `algoritmabaru/eksperimen/kunci_e2e.py`. Aturan dikunci di `PRAREG.md`. Tag 28 bit, hash Toeplitz, seed publik 20261225. 20 sesi per sel, sesi identik dengan uji 19.

## Keputusan

- **K1 (kunci identik, sel 0.98/400):** BOLEH. 20/20 sesi berkunci punya K_A = K_B; 20/20 sesi menghasilkan kunci.
- **K1b (tag lolos tetapi label beda, semua sel):** 0.
- **K2 (Eve setara tebakan, sel 0.98/400):** TIDAK BOLEH. Kesesuaian bit gabungan 0.5355, pita 0.5 ± 0.0172 (7612 bit; maksimum atas E1-E6 per sesi).
- **K3 (subset NIST, gabungan K_A sel 0.98/400, 7612 bit):** BOLEH. p: monobit 0.371, block frequency (M = 128) 0.915, runs 0.296, approximate entropy (m = 2) 0.511.
- **Cek silang uji 19:** sesi dengan ℓ berbeda: 0.

## Per sel

| r_e | n | sesi berkunci | K_A = K_B | tag lolos, label beda | median panjang kunci (bit) | total bit | Eve cocok bit (gabungan) | Eve cocok bit (maks sesi) | Eve cocok label (maks) | Eve plane persis (maks per sesi, dari 3) | ℓ beda dari uji 19 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.98 | 400 | 20/20 | 20/20 | 0 | 359 | 7612 | 0.535 | 0.571 | 0.160 | 0 | 0 |
| 0.95 | 400 | 12/20 | 12/12 | 0 | 186 | 2564 | 0.541 | 0.597 | 0.170 | 0 | 0 |
| 0.98 | 200 | 13/20 | 13/13 | 0 | 192 | 2499 | 0.538 | 0.571 | 0.170 | 0 | 0 |

File: `per_sesi.csv`, `ringkasan.csv`, `kunci_alice.csv`. Batas: lihat PRAREG.md.

## POST HOC (tidak dipra-registrasi, 14 Des 2026): `posthoc25.py`

Aturan K2 memakai maksimum atas enam definisi per sesi, tetapi pitanya dihitung untuk satu tebakan. Analisis ini memisahkan efek pemilihan itu. Keputusan K2 dari PRAREG tetap TIDAK BOLEH.

Sel 0.98/400, 7612 bit kunci.

**Kesesuaian bit Eve per definisi (gabungan sesi):**
- E1 SG11: 0.5007 (di dalam pita 0.5 ± 0.0172)
- E2 SG7: 0.4968 (di dalam pita 0.5 ± 0.0172)
- E3 SG15: 0.5072 (di dalam pita 0.5 ± 0.0172)
- E4 MA9: 0.5141 (di dalam pita 0.5 ± 0.0172)
- E5 Kalman: 0.5054 (di dalam pita 0.5 ± 0.0172)
- E6 poly2: 0.5026 (di dalam pita 0.5 ± 0.0172)

**Maksimum atas enam definisi per sesi:**
- teramati: 0.5355;
- distribusi nol (6 kunci acak per sesi, ambil maksimum, 2000 ulangan): median 0.5323, persentil 95 0.5386;
- p (nol ≥ teramati) = 0.196.
