# Interpretasi uji 22: seleksi ekskursi

## Keputusan terkunci

- **X1: TIDAK BOLEH.** P = 0 di semua 12 sel. Dengan indeks dihitung bocor, median l pada K = 160 sekitar -7.400 sampai -8.600 bit.
- **X2: TIDAK BOLEH.** Tanpa biaya indeks pun P = 0.
  - Median l sekunder memburuk seiring K (f = 0,3: -205 pada K = 10, -1.797 pada K = 160).
  - Batas NA juga negatif sampai K = 160, dengan nilai terbaik -52 pada f = 0,5.
- **X3: TIDAK BOLEH.**
  - r median memang naik (0,52 ke 0,76 pada f = 0,3) dan KDR Bob turun (0,428 ke 0,351).
  - Tetapi Eve-filter ikut membaik lebih cepat (0,367 ke 0,310), sehingga tetap lebih baik dari Bob.
- **D0:** 0 sesi di semua akuntansi.

## Arti

1. **Seleksi menaikkan kesepakatan, tetapi menghancurkan entropi tersertifikasi.** H E-max per pasangan asli turun dari 2,49 (tanpa seleksi) ke 1,04, 0,43, dan 0,15 (f = 0,5; 0,3; 0,2). Penurunannya lebih cepat dari fraksi yang disimpan, karena n_eff dan batas Fisher pada subset kecil, dan karena simpangan besar lebih mudah ditebak dari tren.
2. Tanpa seleksi, uji 18 mencapai 128 bit batas NA pada K = 80. Dengan seleksi, batas itu tidak tercapai sampai K = 160. **Seleksi merugikan.**
3. Ini contoh kedua dari pola C1: langkah yang memperbaiki KDR (guard band atau seleksi, seperti LoRa-LiSK) menurunkan kunci tersertifikasi. Hasil ini bisa ditulis sebagai kritik berbasis data terhadap desain guard band.

## Keterbatasan

- n_eff dihitung pada subset yang tidak bersebelahan.
- Hanya satu aturan seleksi (|residu| Alice).

## Koreksi (13 Des 2026)

Butir X3 di atas menulis Eve-filter "membaik lebih cepat". Itu salah. Dari f = 1,0 ke f = 0,3, KDR Bob turun 0,077 (0,428 ke 0,351) dan Eve-filter turun 0,057 (0,367 ke 0,310). Eve tetap lebih baik dari Bob, sehingga X3 tetap TIDAK BOLEH, tetapi selisihnya menyempit (-0,061 ke -0,041).
