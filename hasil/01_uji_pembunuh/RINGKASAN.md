# Ringkasan uji pembunuh 1 dan 2

Dibuat otomatis oleh `algoritmabaru/eksperimen/uji_pembunuh.py` dari `algoritmabaru/dataset` (22 sesi [8]). Aturan keputusan dikunci di plan sebelum script dijalankan.

## Uji 1: subsampling 2 / 4 / 6 s

- Rasio entropi total R = H_tot(2 s) / H_tot(6 s): median **2.04** dari 18 sesi (dikeluarkan karena n < 8 pada 6 s: N, Q, U, V). Hipotesis kita memprediksi R mendekati 1; sampel independen memprediksi R mendekati 3.
- Autokorelasi residu turun dari 2 s ke 6 s di **20 dari 22** sesi. Median: 0.80 (2 s), 0.61 (4 s), 0.52 (6 s).
- Galat rata-rata model (lag 4 s dan 6 s): eksponensial 0.110, Gaussian 0.249.
- Perubahan resiprositas residu dari 2 s ke 6 s: median +0.006.
- Aturan: didukung jika median R < 1,5 dan rho turun di >= 16 sesi; gugur jika median R > 2,5.
- **Keputusan uji 1: TIDAK KONKLUSIF**

## Uji 2: tren LOSO dan kurva trade-off

- 20 konfigurasi tren (polinomial, moving average, Savitzky-Golay, Kalman local-level, DCT high-pass) x 22 sesi = 440 baris.
- Spearman antara r_res dan rho1 di seluruh sweep: **0.78** (p = 5.4e-91).
- Jumlah sesi maksimum dengan r_res >= 0,7 dan rho1 <= 0,3 pada satu konfigurasi: **6** (savgol 11).
- LOSO: konfigurasi yang terpilih: dct_hp 5, movavg 7. Sesi dengan margin LOSO positif (batas KDR Clopper-Pearson 99%): **0 dari 22**. Median margin LOSO -0.14, median perbaikan terhadap tren linear tetap +0.38.
- Aturan: gugur jika ada konfigurasi dengan >= 6 sesi di zona r_res >= 0,7 dan rho1 <= 0,3; didukung jika Spearman >= 0,5 dan tidak ada margin LOSO positif.
- **Keputusan uji 2: GUGUR**

## File

- `uji1_subsampling.csv`, `uji1_rho_vs_lag.png`
- `uji2_sweep.csv`, `uji2_loso.csv`, `uji2_tradeoff.png`

## Keterbatasan

- Kuantisasi 1 bit dan Hmin dari model AR(1) Gaussian adalah model orde pertama, bukan estimator final.
- Laju lebih cepat dari 2 s tidak bisa diuji; subsampling hanya ke arah lambat dan memperpendek n.
- Baris dengan paket hilang dibuang sebelum subsampling, sehingga jarak waktu di sesi E, F, I sedikit tidak seragam.
- Tren waktu bukan path loss log-jarak (tidak ada GPS).
- Kalman local-level diterapkan pada RSSI skalar yang dinormalisasi, berbeda dari CSI mMIMO di Kalman 2023.
- Ambang aturan keputusan adalah penilaian yang dipilih sebelum melihat hasil, bukan turunan teori.

## Koreksi bug (12 Des 2026, setelah run pertama)

Run pertama memakai h(KDR atas) langsung sebagai kebocoran. Karena h(p) simetris, batas atas KDR >= 0,5 (misalnya 0,83) menghasilkan kebocoran < 1 bit, sehingga margin terlalu besar. Diperbaiki di `algoritmabaru/eksperimen/common.py` (`leak(p)` = 1 bit jika p >= 0,5). Aturan keputusan tidak berubah. Dampak: keputusan uji 1 dan uji 2 sama; margin LOSO positif turun dari 1/22 (sesi L, artefak bug) menjadi 0/22; pemilihan LOSO tetap dct_hp 5 dan movavg 7.

## Interpretasi (ditulis SETELAH melihat hasil; bukan bagian keputusan yang dikunci)

1. **Klaim kuat gugur.** "Hanya komponen lambat yang berautokorelasi yang resiprokal, sehingga entropi dibatasi jarak dekorelasi" ditolak. Dengan Savitzky-Golay jendela 11 (membuang variasi lebih lambat dari sekitar 22 s), residu di 6 sesi (C, E, N, O, P, R) tetap resiprokal (r 0,70-0,87) dan hampir tidak berautokorelasi pada 2 s (rho1 -0,23 sampai 0,24).
2. **Trade-off tetap nyata secara umum.** Spearman 0,78 antara resiprositas dan autokorelasi residu di 440 kombinasi: filter yang mempertahankan kecocokan umumnya juga mempertahankan komponen lambat yang berkorelasi.
3. **Hipotesis pengganti [post hoc].** Pada 20-30 km/h, 2 s setara 11-17 m dan 22 s setara 120-180 m, skala shadowing. Small-scale tetap tidak resiprokal (time on air 56,6 ms > Tc). Komponen berskala shadowing bisa resiprokal dan hampir tidak berkorelasi pada 2 s, mendukung TVT 2019 melawan Kalman 2023. rho1 negatif setelah high-pass bisa artefak filter.
4. **Tidak ada sesi bermargin positif** dengan batas KDR Clopper-Pearson 99% (0/22 LOSO). Dengan KDR titik, Savitzky-Golay 11 memberi margin positif di beberapa sesi, jadi ketidakpastian KDR pada n = 15-84 ikut membatasi.
5. **Uji 1 di sini memakai tren linear** dan sudah diulang di `hasil/02_uji1_ulang`.
