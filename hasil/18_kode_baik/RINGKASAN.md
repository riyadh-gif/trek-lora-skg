# Ringkasan uji 18: kode lebih baik dan akumulasi lebih panjang (HQ)

Dibuat otomatis oleh `algoritmabaru/eksperimen/kode_baik.py`. Aturan dikunci di `PRAREG.md`. 10 urutan per K; pool HQ C, E, P, R.

## Keputusan

- **K1 (kunci positif tersertifikasi, kode nyata, E1):** TIDAK BOLEH.
- **K2 (robust, E-max):** TIDAK BOLEH.
- **K3 (batas kode optimal, NA):** E1: K terkecil 80; E-max: 80.

## Semua sel

| K | Varian | P(l >= 128), E1 | P, E-max | median f | median l E1 | median l E-max | median l NA E1 | median l NA E-max | median menit kontak |
|---|---|---|---|---|---|---|---|---|---|
| 20 | u13 | 0.00 | 0.00 | 1.123 | -204.4 | -263.8 | -26.6 | -86.6 | 30 |
| 20 | reg3+ | 0.00 | 0.00 | 1.122 | -202.6 | -259.1 | -26.6 | -86.6 | 30 |
| 20 | irr | 0.00 | 0.00 | 1.112 | -190.1 | -247.8 | -26.6 | -86.6 | 30 |
| 40 | u13 | 0.00 | 0.00 | 1.120 | -320.5 | -440.3 | 89.3 | -32.8 | 57 |
| 40 | reg3+ | 0.00 | 0.00 | 1.121 | -315.8 | -437.7 | 89.3 | -32.8 | 57 |
| 40 | irr | 0.00 | 0.00 | 1.112 | -293.4 | -411.2 | 89.3 | -32.8 | 57 |
| 80 | u13 | 0.00 | 0.00 | 1.124 | -589.3 | -830.8 | 361.0 | 131.0 | 122 |
| 80 | reg3+ | 0.00 | 0.00 | 1.123 | -601.2 | -832.9 | 361.0 | 131.0 | 122 |
| 80 | irr | 0.00 | 0.00 | 1.115 | -520.5 | -754.1 | 361.0 | 131.0 | 122 |
| 160 | u13 | 0.00 | 0.00 | 1.122 | -1070.7 | -1539.0 | 941.9 | 466.7 | 246 |
| 160 | reg3+ | 0.00 | 0.00 | 1.120 | -1060.6 | -1530.6 | 941.9 | 466.7 | 246 |
| 160 | irr | 0.00 | 0.00 | 1.114 | -950.1 | -1408.9 | 941.9 | 466.7 | 246 |

NA = perkiraan normal untuk kode optimal pada panjang yang sama (bukan kode nyata; kolomnya sama untuk semua varian). File: `per_urutan.csv`, `ringkasan.csv`.
