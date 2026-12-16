# Ringkasan uji 19: wilayah operasi kunci positif dengan kode nyata (sintetis terkalibrasi)

Dibuat otomatis oleh `algoritmabaru/eksperimen/wilayah_operasi.py`. Aturan dikunci di `PRAREG.md`. Kalibrasi: var(tren)/var(residu) = 6.92, rho residu = -0.18. 20 sesi per sel. Kode: irr (uji 18).

## Keputusan

- **R1 (kunci 128 bit, kode nyata, satu pertemuan, E1):** BOLEH. Frontier: n = 50: tidak ada; n = 100: tidak ada; n = 200: tidak ada; n = 400: r residu >= 0.98 (r_e 0.98).
- **R2 (robust, E-max):** BOLEH. Frontier: n = 50: tidak ada; n = 100: tidak ada; n = 200: tidak ada; n = 400: r residu >= 0.98 (r_e 0.98).
- **R3 (sesi lapangan di dalam wilayah R1):** 0/22 .
- **Kalibrasi:** r_e 0.8: r residu 0.83; r_e 0.85: r residu 0.87; r_e 0.9: r residu 0.92; r_e 0.95: r residu 0.96; r_e 0.98: r residu 0.98.

## Semua sel

| r_e | n | r residu (median) | P(l >= 128), E1 | P, E-max | median l E1 | median l E-max | median l NA E1 | median f | menit kontak |
|---|---|---|---|---|---|---|---|---|---|
| 0.8 | 50 | 0.88 | 0.00 | 0.00 | -79.3 | -83.6 | -90.4 | 1.149 | 1.7 |
| 0.8 | 100 | 0.83 | 0.00 | 0.00 | -95.3 | -98.8 | -101.7 | 1.153 | 3.3 |
| 0.8 | 200 | 0.83 | 0.00 | 0.00 | -121.8 | -126.7 | -104.2 | 1.149 | 6.7 |
| 0.8 | 400 | 0.81 | 0.00 | 0.00 | -213.5 | -217.9 | -163.5 | 1.142 | 13.3 |
| 0.85 | 50 | 0.91 | 0.00 | 0.00 | -59.9 | -62.8 | -69.2 | 1.171 | 1.7 |
| 0.85 | 100 | 0.89 | 0.00 | 0.00 | -61.7 | -64.1 | -70.1 | 1.154 | 3.3 |
| 0.85 | 200 | 0.87 | 0.00 | 0.00 | -80.3 | -83.1 | -71.0 | 1.149 | 6.7 |
| 0.85 | 400 | 0.85 | 0.00 | 0.00 | -147.3 | -150.6 | -109.3 | 1.140 | 13.3 |
| 0.9 | 50 | 0.94 | 0.00 | 0.00 | -55.6 | -59.0 | -71.1 | 1.180 | 1.7 |
| 0.9 | 100 | 0.92 | 0.00 | 0.00 | -28.5 | -32.4 | -26.6 | 1.145 | 3.3 |
| 0.9 | 200 | 0.92 | 0.00 | 0.00 | -34.7 | -37.1 | -31.8 | 1.163 | 6.7 |
| 0.9 | 400 | 0.92 | 0.05 | 0.00 | 5.0 | 1.6 | 55.8 | 1.147 | 13.3 |
| 0.95 | 50 | 0.97 | 0.00 | 0.00 | -30.7 | -34.0 | -55.5 | 1.159 | 1.7 |
| 0.95 | 100 | 0.97 | 0.00 | 0.00 | -11.4 | -13.5 | -23.7 | 1.189 | 3.3 |
| 0.95 | 200 | 0.95 | 0.10 | 0.10 | 60.2 | 58.4 | 45.1 | 1.155 | 6.7 |
| 0.95 | 400 | 0.96 | 0.60 | 0.60 | 151.3 | 148.0 | 183.4 | 1.168 | 13.3 |
| 0.98 | 50 | 0.99 | 0.00 | 0.00 | -16.6 | -21.4 | -44.5 | 1.105 | 1.7 |
| 0.98 | 100 | 0.98 | 0.00 | 0.00 | 37.1 | 35.2 | 17.7 | 1.157 | 3.3 |
| 0.98 | 200 | 0.98 | 0.65 | 0.65 | 152.2 | 149.5 | 152.7 | 1.175 | 6.7 |
| 0.98 | 400 | 0.98 | 1.00 | 1.00 | 359.6 | 356.3 | 394.8 | 1.186 | 13.3 |

File: `per_sesi.csv`, `ringkasan.csv`. Keterbatasan: sintetis Gaussian AR(1) dengan tren random walk; Eve tren tidak tahu residu karena konstruksi (tidak menguji Eve geometri atau Eve komponen cepat); rhat per kelas kualitas; proyeksi ke konfigurasi LoRa lain bukan hasil uji ini.
