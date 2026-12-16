# Pra-registrasi: uji 13, jumlah bit per sampel di bawah kode nyata (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

Latar: uji 12 menunjukkan D4 dengan 3 bit dan kode nyata tidak layak di pool HQ. Median efisiensi f = 1,124, sedangkan yang dibutuhkan sekitar 1,066. Hipotesis post hoc uji 12: penalti kode (f - 1) x H(Q|Y) membesar dengan jumlah bit, sehingga bit yang lebih sedikit lebih tahan. Uji ini menguji hipotesis itu.

## Pertanyaan

1. Apakah ada m (1, 2, atau 3 bit per sampel) yang membuat D4 dengan kode nyata layak di pool HQ?
2. Apakah urutan terbaik m berbalik antara dekoder ideal (uji 04, 05, 10) dan kode nyata?
3. Berapa efisiensi f untuk tiap m?

## Yang sama dengan uji 12

- Detrending Savitzky-Golay orde 2 jendela 11; standardisasi per pertemuan; gabungan pertemuan berurutan.
- LDPC sindrom acak bobot kolom 3; sum-product maksimum 60 iterasi; grid m_k = ceil(k N / 50), k = 1..49; k = 50 berarti plane dikirim utuh; bisection.
- Dekode multistage MSB dulu, label biner natural, rhat = 0,7.
- 200 urutan pertama uji 10 (seed 20261212, generator sama); K maks 40.
- Mulai di K pertama yang memenuhi neraca ideal dengan biaya tetap nyata. Jika ideal tidak tercapai dalam 40, urutan dicatat gagal tanpa menjalankan kode nyata (kode nyata tidak lebih baik dari ideal; f > 1 di semua pengukuran uji 12).

## Yang berbeda

- Alice mengkuantisasi m bit equiprobable dari peringkat empiris per pertemuan; ambang Gaussian equiprobable 2^m level.
- Entropi: jumlah n_eff,i x m.
- Biaya tetap: hash log2(m x 50 / eps_rec) + transkrip m x log2(51) + PA 2 log2(1/eps_PA), dengan eps = 2^-20.
- m = 3 di pool HQ boleh diambil dari uji 12 (kode, urutan, dan biaya identik). Script juga menjalankan ulang 20 urutan pertama untuk memastikan hasilnya identik.

## Pool

- **HQ** (C, E, P, R): utama.
- **TANPA_GEOM** (18 sesi): sekunder.
- **CP** (C dan P saja): eksploratori. Pool ini berasal dari temuan post hoc uji 12, sehingga hasilnya tidak bisa menjadi klaim terkonfirmasi. Urutannya 200, dibangkitkan dengan seed 20261213 dari pool CP.

## Aturan keputusan (dikunci; per pool dan per m)

- **LAYAK PRAKTIS:** P(kunci dalam 40) >= 0,9 dan median E <= 10.
- **LAYAK TERBATAS:** P >= 0,9 dan median E > 10.
- **TIDAK LAYAK:** P < 0,5.
- Selain itu: **TIDAK KONKLUSIF**.

Keputusan utama untuk komponen "jumlah bit" (pool HQ, kode nyata):

- **m terbaik** = kategori tertinggi. Jika kategorinya sama, P terbesar; jika masih sama, median E terkecil.
- Jika tidak ada m yang LAYAK (PRAKTIS atau TERBATAS): **D4 dengan kode nyata tidak layak untuk m berapa pun di HQ**.
- Jika m terbaik dengan kode nyata < 3, sedangkan dengan ideal 3 bit terbaik: **urutan berbalik**. Pembanding ideal: kategori, P, dan median E dengan neraca ideal dan biaya tetap nyata, pada urutan yang sama.

Pendukung: median f per m. Efisiensi **dekat ideal** jika <= 1,15, **sedang** jika <= 1,30, **jauh** jika > 1,30.

## Self-check di script

- Fungsi m-generik dengan m = 3 mereproduksi kebocoran nyata uji 12 pada urutan 0, K = 40 (1712 + 1902 + 1902 bit).
- Chain rule: jumlah kebocoran ideal per plane sama dengan information spectrum m bit (selisih < 1e-6).
- Sintetis Gaussian (N = 1000, r = 0,8, rhat = 0,8) untuk m = 1, 2, 3: dekode benar dan 1,0 <= f <= 1,6.

## Keterbatasan

- Sama dengan uji 12.
- Ditambah: urutan yang gagal di ideal tidak dijalankan dengan kode nyata.
- Pool CP eksploratori.
