# Ringkasan uji 19: wilayah operasi kunci positif dengan kode nyata (sintetis terkalibrasi)

Dibuat otomatis oleh `algoritmabaru/eksperimen/wilayah_operasi.py`. Aturan dikunci di `PRAREG.md`. Kalibrasi: var(tren)/var(residu) = 6.92, rho residu = -0.18. 20 sesi per sel. Kode: irr (uji 18).

## Keputusan

- **R1 (kunci 128 bit, kode nyata, satu pertemuan, E1):** TIDAK BOLEH. Frontier: n = 50: tidak ada; n = 100: tidak ada; n = 200: tidak ada; n = 400: tidak ada.
- **R2 (robust, E-max):** TIDAK BOLEH. Frontier: n = 50: tidak ada; n = 100: tidak ada; n = 200: tidak ada; n = 400: tidak ada.
- **R3 (sesi lapangan di dalam wilayah R1):** 0/22 .
- **Kalibrasi:** r_e 0.8: r residu 0.83; r_e 0.85: r residu 0.87; r_e 0.9: r residu 0.92; r_e 0.95: r residu 0.96; r_e 0.98: r residu 0.98.

## Semua sel

| r_e | n | r residu (median) | P(l >= 128), E1 | P, E-max | median l E1 | median l E-max | median l NA E1 | median f | menit kontak |
|---|---|---|---|---|---|---|---|---|---|
| 0.8 | 50 | 0.88 | 0.00 | 0.00 | -111.8 | -114.3 | -124.3 | 1.149 | 1.7 |
| 0.8 | 100 | 0.83 | 0.00 | 0.00 | -142.2 | -143.8 | -145.6 | 1.153 | 3.3 |
| 0.8 | 200 | 0.83 | 0.00 | 0.00 | -206.7 | -206.8 | -189.1 | 1.149 | 6.7 |
| 0.8 | 400 | 0.81 | 0.00 | 0.00 | -386.6 | -386.7 | -342.1 | 1.142 | 13.3 |
| 0.85 | 50 | 0.91 | 0.00 | 0.00 | -97.8 | -99.8 | -109.4 | 1.171 | 1.7 |
| 0.85 | 100 | 0.89 | 0.00 | 0.00 | -117.4 | -117.4 | -124.9 | 1.154 | 3.3 |
| 0.85 | 200 | 0.87 | 0.00 | 0.00 | -180.3 | -180.3 | -177.8 | 1.149 | 6.7 |
| 0.85 | 400 | 0.85 | 0.00 | 0.00 | -320.1 | -320.1 | -282.3 | 1.140 | 13.3 |
| 0.9 | 50 | 0.94 | 0.00 | 0.00 | -88.5 | -88.7 | -104.0 | 1.180 | 1.7 |
| 0.9 | 100 | 0.92 | 0.00 | 0.00 | -79.0 | -92.5 | -86.5 | 1.145 | 3.3 |
| 0.9 | 200 | 0.92 | 0.00 | 0.00 | -126.3 | -128.8 | -117.4 | 1.163 | 6.7 |
| 0.9 | 400 | 0.92 | 0.00 | 0.00 | -163.0 | -163.0 | -127.1 | 1.147 | 13.3 |
| 0.95 | 50 | 0.97 | 0.00 | 0.00 | -75.0 | -75.0 | -87.7 | 1.159 | 1.7 |
| 0.95 | 100 | 0.97 | 0.00 | 0.00 | -58.9 | -63.3 | -70.5 | 1.189 | 3.3 |
| 0.95 | 200 | 0.95 | 0.00 | 0.00 | -55.3 | -55.3 | -56.1 | 1.155 | 6.7 |
| 0.95 | 400 | 0.96 | 0.10 | 0.10 | -31.4 | -31.4 | 19.7 | 1.168 | 13.3 |
| 0.98 | 50 | 0.99 | 0.00 | 0.00 | -49.0 | -53.3 | -74.4 | 1.105 | 1.7 |
| 0.98 | 100 | 0.98 | 0.00 | 0.00 | -14.8 | -16.1 | -34.8 | 1.157 | 3.3 |
| 0.98 | 200 | 0.98 | 0.25 | 0.20 | 71.1 | 71.1 | 60.1 | 1.175 | 6.7 |
| 0.98 | 400 | 0.98 | 0.85 | 0.85 | 176.9 | 176.9 | 222.8 | 1.186 | 13.3 |

File: `per_sesi.csv`, `ringkasan.csv`. Keterbatasan: sintetis Gaussian AR(1) dengan tren random walk; Eve tren tidak tahu residu karena konstruksi (tidak menguji Eve geometri atau Eve komponen cepat); rhat per kelas kualitas; proyeksi ke konfigurasi LoRa lain bukan hasil uji ini.
