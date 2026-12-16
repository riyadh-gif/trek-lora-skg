# Pra-registrasi: uji 14, panjang kunci terhadap Eve terukur (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

## Latar

Uji 09-13 memakai Eve tren: Eve dianggap tahu semua komponen yang lebih lambat dari jendela detrender. Terhadap Eve ini, tidak ada konfigurasi yang menghasilkan kunci dengan kode nyata (uji 12; uji 13 berjalan). Eve nyata di [8] adalah node pasif diam di rute, dengan korelasi lemah ke Alice dan Bob (|r| <= 0,31). Uji ini menghitung panjang kunci terhadap Eve terukur, sebagai model ancaman praktis untuk paper RESTI. Eve tren tetap dilaporkan sebagai batas konservatif.

## Pertanyaan

1. Terhadap Eve terukur, dengan kode nyata, apakah ada konfigurasi yang mencapai kunci 128 bit:
   - (a) dalam satu sesi (D0);
   - (b) dengan akumulasi D4 atas pool sesi ber-Eve?
2. Berapa selisih panjang kunci antara Eve terukur dan Eve tren pada sesi dan konfigurasi yang sama?

## Data

6 sesi dengan rekaman Eve sejajar per ronde: B, C, D (V2I) dan L, M, N (V2V). Baris dengan nilai 0 di salah satu dari empat kolom (Alice, Bob, Eve atas paket Alice, Eve atas paket Bob) dibuang.

## Konfigurasi

- Preprocessing P:
  - **mentah**: hanya rata-rata dibuang;
  - **SG11**: residu Savitzky-Golay orde 2, jendela 11.
- m = 1, 2, 3 bit equiprobable (peringkat empiris per sesi, seperti uji 13).

## Entropi terhadap Eve terukur (per sesi)

- R_E = korelasi berganda (OLS) antara deret Alice dan kedua deret Eve (Eve atas paket Alice dan Eve atas paket Bob). Eve boleh memilih preprocessing deretnya sendiri: R_E diambil maksimum atas preprocessing Eve {mentah, SG11}.
- n_eff,AE = n (1 - rho_A rho_E) / (1 + rho_A rho_E), dengan rho_E autokorelasi lag 1 dari prediksi OLS Eve.
- R_E,up = tanh(atanh(R_E) + z_0,99 / sqrt(n_eff,AE - 4)). Jika n_eff,AE <= 4, R_E,up = 1.
- Entropi H_E = n_eff,AB x H_m(R_E,up). Di sini:
  - n_eff,AB sama dengan uji 10 dan 13 (dari rho_A dan rho_B);
  - H_m(r) = entropi bersyarat label m bit Alice terhadap prediksi linear Eve, model Gaussian (`hv_soft`).

## Entropi terhadap Eve tren (pembanding, hanya P = SG11)

n_eff,AB x m, seperti uji 13.

## Kebocoran dan neraca

- Sama dengan uji 13: LDPC sindrom nyata, multistage MSB dulu, grid 50, bisection.
- Biaya tetap: log2(m x 50 / eps) + m log2(51) + 2 log2(1/eps), dengan eps = 2^-20.
- rhat Bob tidak diambil dari sesi itu sendiri: rhat = median r_AB 21 sesi lain dengan preprocessing yang sama (LOSO), dipotong ke [0,05; 0,99].
- **D0:** l = H_E - kebocoran nyata - biaya tetap, per sesi.
- **D4:** sama dengan uji 13. 200 urutan per pool, seed 20261214, K maks 40. Mulai di K ideal (information spectrum dengan biaya tetap nyata); jika ideal tidak tercapai dalam 40, urutan dicatat gagal.
  - Pool **EVE6**: B, C, D, L, M, N.
  - Pool **EVE_V2V**: L, M, N.

## Aturan keputusan (dikunci)

- Kategori per (pool, P, m), sama dengan uji 10:
  - **LAYAK PRAKTIS:** P >= 0,9 dan median E <= 10.
  - **LAYAK TERBATAS:** P >= 0,9 dan median E > 10.
  - **TIDAK LAYAK:** P < 0,5.
  - Selain itu: **TIDAK KONKLUSIF**.
- **Klaim utama "kunci positif terhadap Eve terukur dengan kode nyata"** hanya boleh jika ada (P, m) di pool EVE6 yang LAYAK (TERBATAS atau PRAKTIS).
  - Konfigurasi terbaik ditentukan dengan aturan seri uji 13 (kategori, lalu P, lalu median E; seri dilaporkan sebagai seri).
  - Karena dipilih terbaik dari 6 konfigurasi, hasilnya ditulis sebagai optimis.
- **D0:** dilaporkan jumlah sesi dengan l >= 128 dan dengan l > 0, per (P, m). Satu sesi dinyatakan cukup hanya jika l >= 128.
- **Selisih model ancaman:** median per sesi dari (l Eve terukur - l Eve tren), untuk P = SG11, per m. Deskriptif.

## Self-check di script

- R_E dengan satu regresor sama dengan |r| Pearson.
- H_m(0) = m, dan H_m(r) menurun terhadap r.
- Reproduksi uji 13: kebocoran nyata m = 3 pada urutan 0 HQ, K = 40, tetap 1712 + 1902 + 1902 (fungsi yang sama dipakai ulang).

## Keterbatasan yang ditulis di ringkasan

- Eve hanya di satu posisi diam per sesi dan hanya 6 sesi (3 V2V); klaim terhadap Eve terukur berlaku untuk posisi itu.
- Model Gaussian linear untuk Eve: Eve nonlinear atau berkolusi (Yang 2022) bisa lebih kuat.
- Pertemuan dianggap independen.
- Pemilihan terbaik dari 6 konfigurasi bersifat optimis.
- Keterbatasan kode sama dengan uji 12-13.
