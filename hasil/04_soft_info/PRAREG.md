# Pra-registrasi: skema soft information vs 1 bit vs ceiling (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

## Pertanyaan

Uji ceiling (`hasil/03_ceiling_nstar`) menunjukkan skema 1 bit tidak pernah positif di 16/22 sesi, sedangkan ceiling terhingga di 22/22. Apakah skema yang memakai nilai residu Bob (soft information) menutup sebagian besar selisih itu?

## Skema yang dibandingkan (semua dalam kerangka model yang sama)

Residu Alice dan Bob distandarkan dan dimodelkan Gaussian bivariat dengan korelasi r. Alice mengkuantisasi residunya; Bob merekonsiliasi dengan residunya sendiri.

- **Hard 1 bit** (praktik literatur LoRa): Alice dan Bob sama-sama mengkuantisasi di median. Laju per sampel I = 1 - h(p), p = arccos(r)/pi.
- **Soft m bit**, m = 1, 2, 3: Alice mengkuantisasi ke 2^m bin equiprobable (kuantil normal baku, tanpa parameter yang disetel); Bob memakai residu kontinu sebagai side information. Laju per sampel I = I(Q_m; Y_B), dihitung numerik.
- **Ceiling**: -0,5 log2(1 - r^2).

Semua dihitung pada r_lo (batas bawah 99% Fisher z dengan n_eff, sama persis dengan uji ceiling), dikali n_eff, dikurangi overhead 40 bit. n* dihitung dengan cara yang sama dengan uji ceiling.

Detrender dan kelas Eve sama dengan uji ceiling: Eve kuat = Savitzky-Golay 11 (utama), Eve lemah = polinomial 1.

## Aturan keputusan (dikunci, Eve kuat)

Misalkan n*_soft = n* terkecil di antara soft m = 1, 2, 3 per sesi. Rasio dihitung per sesi lalu diambil median; sesi dengan n* tak hingga di semua skema dikeluarkan.

- **Soft information menutup selisih**: median n*_soft / n*_ceil <= 1,5 DAN median n*_hard / n*_soft >= 2.
- **Tidak sepadan**: median n*_hard / n*_soft < 1,3.
- Selain itu: **tidak konklusif**.

## Deskriptif (tidak menentukan keputusan)

- Validasi model: KDR empiris vs prediksi Gaussian arccos(r)/pi per sesi (median selisih absolut, Spearman).
- Jumlah sesi dengan n*_soft <= n (pasti 0 karena I(Q;Y) <= ceiling dan ceiling 0/22; dicatat untuk kelengkapan).

## Catatan

- Ini laju yang bisa dicapai di bawah model Gaussian, bukan implementasi kode rekonsiliasi; penalti panjang blok hingga dari kode nyata belum dihitung.
- Keamanan terhadap Eve sama dengan asumsi uji ceiling (Eve hanya tahu komponen yang dibuang detrender).
- Interpretasi setelah hasil keluar ditulis terpisah dan diberi label post hoc.
