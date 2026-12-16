# Pra-registrasi: uji 19, wilayah operasi kunci positif dengan kode nyata (ditulis 13 Des 2026, sebelum script ditulis dan dijalankan)

## Tujuan

Mencari pada resiprositas residu (r) dan panjang sesi (n) berapa PROP menghasilkan kunci 128 bit tersertifikasi dalam satu pertemuan dengan kode nyata. Datanya sintetis, dikalibrasi dari 22 sesi.

## Generator sesi sintetis

- RSSI mentah = tren bersama + residu.
- **Tren:** random walk Gaussian, diskalakan sehingga var(tren) / var(residu) sama dengan median 22 sesi. Rasio dihitung dari tren SG(2,11) dan residu SG(2,11) RSSI Alice.
- **Residu Alice dan Bob:** AR(1) dengan rho = median autokorelasi lag 1 residu SG11 dari 22 sesi. Inovasinya berpasangan Gaussian dengan korelasi r_e.
- **Grid:** r_e dalam {0,80; 0,85; 0,90; 0,95; 0,98}; n dalam {50, 100, 200, 400}. 20 sesi per sel; seed 20261219.
- **rhat per sel:** median r residu SG11 dari 50 sesi kalibrasi terpisah (seed 20261220). Ini setara dengan Bob mengetahui kelas kualitas kanal.

## Pipeline

PROP beku pada setiap sesi sintetis:

- SG11-res, m = 3, multistage MSB dulu, grid 50.
- **Kode nyata:** varian irr dari uji 18 (terbaik di uji 18), BP 300 iterasi.
- **Entropi:** ESC v1 E1 (primer) dan E-max atas E1-E6 (konservatif).
- **Biaya tetap:** fixed(3).
- **Juga dihitung:** l dengan batas NA (kode optimal) dan l dengan kebocoran ideal.

## Aturan keputusan (dikunci)

- **R1, klaim "PROP menghasilkan kunci 128 bit tersertifikasi dengan kode nyata dalam satu pertemuan jika r >= r* dan n >= n*".** Boleh jika ada sel dengan fraksi sesi l_nyata(E1) >= 128 sebesar >= 0,9.
  - Yang dilaporkan: frontier, yaitu r_e terkecil yang memenuhi untuk setiap n, beserta r residu terealisasi (median).
- **R2, robust.** R1 juga terpenuhi dengan E-max. Frontier E-max dilaporkan.
- **R3, posisi data lapangan.** Jumlah sesi lapangan (r residu SG11, n) yang berada di wilayah R1, dengan membandingkan setiap sesi ke frontier pada n terdekat ke bawah. Deskriptif.
- **Cek kalibrasi.** Median r residu terealisasi dilaporkan per r_e. Klaim ditulis dalam r residu terealisasi, bukan r_e.

## Keterbatasan

- Data sintetis: Gaussian, AR(1), tren random walk.
- Eve tren tidak tahu residu karena konstruksinya. Ini tidak menguji Eve geometri atau Eve yang tahu komponen lebih cepat (uji 17).
- rhat per kelas kualitas mengandaikan Bob tahu kelas kanal.
- Sesi independen.
- Proyeksi ke konfigurasi LoRa lain (time on air lebih pendek) adalah argumen terpisah, bukan hasil uji ini.
