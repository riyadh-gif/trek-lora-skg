# Ringkasan uji 18: kode lebih baik dan akumulasi lebih panjang (HQ)

Dibuat otomatis oleh `algoritmabaru/eksperimen/kode_baik.py`. Aturan dikunci di `PRAREG.md`. 200 urutan per K; pool HQ C, E, P, R.

## Keputusan

- **K1 (kunci positif tersertifikasi, kode nyata, E1):** TIDAK BOLEH.
- **K2 (robust, E-max):** TIDAK BOLEH.
- **K3 (batas kode optimal, NA):** E1: K terkecil > 160; E-max: > 160.

## Semua sel

| K | Varian | P(l >= 128), E1 | P, E-max | median f | median l E1 | median l E-max | median l NA E1 | median l NA E-max | median menit kontak |
|---|---|---|---|---|---|---|---|---|---|
| 20 | u13 | 0.00 | 0.00 | 1.123 | -861.6 | -910.8 | -683.3 | -731.1 | 30 |
| 20 | reg3+ | 0.00 | 0.00 | 1.121 | -858.7 | -903.5 | -683.3 | -731.1 | 30 |
| 20 | irr | 0.00 | 0.00 | 1.114 | -839.5 | -887.7 | -683.3 | -731.1 | 30 |
| 40 | u13 | 0.00 | 0.00 | 1.121 | -1638.5 | -1736.5 | -1225.5 | -1320.3 | 59 |
| 40 | reg3+ | 0.00 | 0.00 | 1.121 | -1633.0 | -1728.7 | -1225.5 | -1320.3 | 59 |
| 40 | irr | 0.00 | 0.00 | 1.113 | -1596.6 | -1693.7 | -1225.5 | -1320.3 | 59 |
| 80 | u13 | 0.00 | 0.00 | 1.122 | -3178.9 | -3384.3 | -2263.8 | -2460.3 | 119 |
| 80 | reg3+ | 0.00 | 0.00 | 1.121 | -3170.7 | -3376.6 | -2263.8 | -2460.3 | 119 |
| 80 | irr | 0.00 | 0.00 | 1.114 | -3125.6 | -3325.5 | -2263.8 | -2460.3 | 119 |
| 160 | u13 | 0.00 | 0.00 | 1.122 | -6300.5 | -6695.7 | -4330.7 | -4728.7 | 239 |
| 160 | reg3+ | 0.00 | 0.00 | 1.120 | -6278.8 | -6676.3 | -4330.7 | -4728.7 | 239 |
| 160 | irr | 0.00 | 0.00 | 1.114 | -6140.2 | -6534.0 | -4330.7 | -4728.7 | 239 |

NA = perkiraan normal untuk kode optimal pada panjang yang sama (bukan kode nyata; kolomnya sama untuk semua varian). File: `per_urutan.csv`, `ringkasan.csv`.
