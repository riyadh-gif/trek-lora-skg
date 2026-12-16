# Interpretasi uji 13: jumlah bit per sampel di bawah kode nyata

## Keputusan terkunci (PRAREG.md)

- **D4 dengan kode nyata tidak layak untuk m berapa pun di HQ.** P = 0 untuk m = 1, 2, dan 3 (200 urutan masing-masing).
- **m terbaik dengan kode nyata: tidak terdefinisi.** Ketiganya TIDAK LAYAK dengan P = 0, sehingga urutan "berbalik" tidak bisa dinilai.
- **Pembanding ideal:** ketiga m LAYAK TERBATAS dengan P = 1. Median E: m = 1 24, m = 2 17, m = 3 17. m = 2 dan 3 seri.
  - Catatan: kalimat otomatis di RINGKASAN menulis "seri antara semua m". Yang benar, seri hanya antara m = 2 dan m = 3; m = 1 kalah pada median E.
- **Efisiensi (median f, HQ):** m = 1 1,172 (sedang); m = 2 1,166 (sedang); m = 3 1,124 (dekat ideal).
- Pool CP (eksploratori) dan TANPA_GEOM juga TIDAK LAYAK di semua m. TANPA_GEOM bahkan gagal di neraca ideal.

## Hipotesis uji 12 yang ditolak

Uji 12 menghipotesiskan bahwa bit lebih sedikit lebih tahan terhadap kode nyata, karena penalti (f - 1) x H(Q|Y) mengecil. Data menolaknya: f naik saat m turun, sehingga keuntungan dari H(Q|Y) yang lebih kecil habis termakan. [post hoc] Penjelasan yang mungkin: LDPC reguler bobot 3 pada blok pendek boros di laju kompresi menengah, yaitu plane MSB pada m = 1 dan 2. Pada m = 3, dua plane bawah dikirim utuh (f = 1 per plane terhadap ideal sekitar 0,9 sampai 0,95).

## Dampak

- Pada data ini, tidak ada pilihan jumlah bit yang menyelamatkan rekonsiliasi gabungan dengan kode nyata. Komponen "multi-bit + soft" tidak terbukti unggul dengan kode nyata. Komponen akumulasi (A) tidak layak.
- Syarat efisiensi kode dari uji 12 (f* median sekitar 1,07 untuk 3 bit) tetap menjadi hasil kuantitatif utama: kode nyata yang diuji berada di 1,12-1,19.
- Untuk paper RESTI: tidak ada konfigurasi pembangkit kunci yang menghasilkan kunci positif terhadap Eve tren dengan kode nyata. Uji 14 (Eve terukur) menentukan apakah model ancaman praktis mengubah ini.

## Keterbatasan

Berlaku keterbatasan di RINGKASAN.md. Kode LDPC yang lebih baik (irreguler, teroptimasi untuk blok pendek) bisa menurunkan f, tetapi harus mencapai sekitar 1,07 untuk 3 bit. Kebutuhan untuk m = 1 dan 2 belum dihitung.
