# Ringkasan uji 25: pembangkitan kunci end-to-end TREK (sintetis)

Dibuat otomatis oleh `algoritmabaru/eksperimen/kunci_e2e.py`. Aturan dikunci di `PRAREG.md`. Tag 28 bit, hash Toeplitz, seed publik 20261225. 20 sesi per sel, sesi identik dengan uji 19.

## Keputusan

- **K1 (kunci identik, sel 0.98/400):** BOLEH. 2/2 sesi berkunci punya K_A = K_B; 2/20 sesi menghasilkan kunci.
- **K1b (tag lolos tetapi label beda, semua sel):** 0.
- **K2 (Eve setara tebakan, sel 0.98/400):** BOLEH. Kesesuaian bit gabungan 0.5224, pita 0.5 ± 0.0728 (425 bit; maksimum atas E1-E6 per sesi).
- **K3 (subset NIST, gabungan K_A sel 0.98/400, 425 bit):** TIDAK BOLEH. p: monobit nan, block frequency (M = 128) nan, runs nan, approximate entropy (m = 2) nan.
- **Cek silang uji 19:** sesi dengan ℓ berbeda: 60.

## Per sel

| r_e | n | sesi berkunci | K_A = K_B | tag lolos, label beda | median panjang kunci (bit) | total bit | Eve cocok bit (gabungan) | Eve cocok bit (maks sesi) | Eve cocok label (maks) | Eve plane persis (maks per sesi, dari 3) | ℓ beda dari uji 19 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.98 | 400 | 2/20 | 2/2 | 0 | 212 | 425 | 0.522 | 0.532 | 0.147 | 0 | 20 |
| 0.95 | 400 | 0/20 | 0/0 | 0 | 0 | 0 | nan | nan | nan | 0 | 20 |
| 0.98 | 200 | 0/20 | 0/0 | 0 | 0 | 0 | nan | nan | nan | 0 | 20 |

File: `per_sesi.csv`, `ringkasan.csv`, `kunci_alice.csv`. Batas: lihat PRAREG.md.
