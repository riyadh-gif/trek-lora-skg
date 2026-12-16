# Ringkasan uji 09: akumulasi lintas pertemuan (komponen A)

Dibuat otomatis oleh `algoritmabaru/eksperimen/akumulasi.py`. Aturan dikunci di `PRAREG.md`. 20000 urutan, seed 20261212, eps_rec = eps_PA = 2^-20, R = 8, target 128 bit.

## Keputusan utama (D2, soft 3 bit, pool TANPA_GEOM, K = 20): **A TIDAK LAYAK**

- P(kunci tercapai dalam 20 pertemuan) = 0.000; median pertemuan inf; median kontak inf menit; median paket Alice inf; batas atas 0.00 kunci per jam (duty cycle 1%).
- Aturan: LAYAK jika P >= 0,9 dan median E <= 10; TIDAK LAYAK jika P < 0,5; selain itu TERBATAS.

## Kriteria pendukung

- Satu pertemuan saja (D0, soft 3 bit) mencapai 128 bit: 0 sesi (-). **Akumulasi diperlukan: ya.**
- D2 vs D3 (median E atas 0 urutan yang sukses di keduanya): rasio nan. **Rekonsiliasi per pertemuan: tidak terdefinisi.**
- Hard 1 bit (D2): P = 0.000, median E inf. **Soft perlu dalam akumulasi: tidak.**

## Semua konfigurasi

| Pool | K | Skema | Desain | P(capai) | median E | median menit | median paket Alice | kunci/jam |
|---|---|---|---|---|---|---|---|---|
| TANPA_GEOM | 10 | soft3 | D2 | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 10 | soft3 | D2c | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 10 | soft3 | D3 | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 10 | hard1 | D2 | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 10 | hard1 | D2c | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 10 | hard1 | D3 | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 20 | soft3 | D2 | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 20 | soft3 | D2c | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 20 | soft3 | D3 | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 20 | hard1 | D2 | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 20 | hard1 | D2c | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 20 | hard1 | D3 | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 40 | soft3 | D2 | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 40 | soft3 | D2c | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 40 | soft3 | D3 | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 40 | hard1 | D2 | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 40 | hard1 | D2c | 0.000 | inf | inf | inf | 0.00 |
| TANPA_GEOM | 40 | hard1 | D3 | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 10 | soft3 | D2 | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 10 | soft3 | D2c | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 10 | soft3 | D3 | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 10 | hard1 | D2 | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 10 | hard1 | D2c | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 10 | hard1 | D3 | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 20 | soft3 | D2 | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 20 | soft3 | D2c | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 20 | soft3 | D3 | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 20 | hard1 | D2 | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 20 | hard1 | D2c | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 20 | hard1 | D3 | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 40 | soft3 | D2 | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 40 | soft3 | D2c | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 40 | soft3 | D3 | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 40 | hard1 | D2 | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 40 | hard1 | D2c | 0.000 | inf | inf | inf | 0.00 |
| ALL22 | 40 | hard1 | D3 | 0.000 | inf | inf | inf | 0.00 |

## Per pertemuan (kontribusi bersih, bit; K = 20)

| Sesi | n | n_eff | r | pool utama | c D2 soft3 | c D2-kons soft3 | c D2 hard1 | kunci D0 soft3 |
|---|---|---|---|---|---|---|---|---|
| A | 42 | 31.9 | 0.52 | ya | -42.3 | -33.2 | -39.5 | -75.7 |
| B | 39 | 37.2 | 0.25 | ya | -37.2 | -27.5 | -34.3 | -71.7 |
| C | 35 | 33.8 | 0.72 | ya | -41.0 | -41.7 | -42.5 | -73.5 |
| D | 50 | 46.6 | 0.08 | ya | -31.2 | -27.5 | -30.0 | -66.5 |
| E | 32 | 28.9 | 0.73 | ya | -40.9 | -40.7 | -41.9 | -73.6 |
| F | 36 | 32.9 | 0.44 | ya | -41.3 | -29.2 | -38.0 | -75.0 |
| G | 31 | 26.6 | 0.53 | ya | -41.6 | -31.3 | -38.7 | -75.2 |
| H | 30 | 27.7 | 0.61 | tidak | -42.2 | -35.6 | -40.2 | -75.4 |
| I | 37 | 30.3 | 0.40 | ya | -40.3 | -27.5 | -37.0 | -74.2 |
| J | 31 | 31.0 | 0.62 | tidak | -42.5 | -37.5 | -41.0 | -75.5 |
| K | 41 | 36.0 | 0.14 | ya | -33.4 | -27.5 | -31.5 | -68.4 |
| L | 41 | 39.1 | 0.38 | ya | -41.0 | -28.2 | -37.6 | -74.8 |
| M | 26 | 25.9 | 0.18 | ya | -33.8 | -27.5 | -31.8 | -68.7 |
| N | 19 | 16.9 | 0.84 | tidak | -37.6 | -39.9 | -40.5 | -70.7 |
| O | 26 | 24.6 | 0.80 | tidak | -38.7 | -41.4 | -41.8 | -71.4 |
| P | 28 | 27.5 | 0.87 | ya | -33.1 | -41.6 | -42.0 | -65.5 |
| Q | 15 | 10.3 | 0.69 | ya | -39.0 | -27.5 | -37.1 | -73.0 |
| R | 84 | 81.1 | 0.70 | ya | -36.1 | -44.3 | -45.2 | -66.9 |
| S | 78 | 71.1 | 0.32 | ya | -42.5 | -30.8 | -38.8 | -76.0 |
| T | 57 | 53.6 | 0.25 | ya | -38.8 | -27.5 | -35.5 | -73.0 |
| U | 20 | 18.2 | 0.35 | ya | -37.0 | -27.5 | -34.2 | -71.5 |
| V | 16 | 16.0 | 0.54 | ya | -39.6 | -27.5 | -36.8 | -73.6 |

File: `per_pertemuan.csv`, `simulasi.csv`, `akumulasi.png`.

Keterbatasan: pendekatan normal orde kedua, bukan kode rateless nyata; pertemuan independen dari pasangan yang sama dengan distribusi dari 22 sesi pasangan berbeda; pool TANPA_GEOM post hoc (uji 06); Eve geometri tidak ditangani; frekuensi pertemuan tidak dimodelkan.
