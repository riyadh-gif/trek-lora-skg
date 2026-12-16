# Interpretasi uji 11 (gate kualitas biner G1 untuk akumulasi D4)

Ditulis setelah hasil keluar. Keputusan terkunci tidak diubah. Bagian bertanda [post hoc] tidak dipra-registrasi.

## Keputusan terkunci

**GATE TIDAK CUKUP.** Konfigurasi G1 utama (k = 10, tau = 0,6) di pool TANPA_GEOM: P(kunci dalam 40 pertemuan) = 0. Semua 9 konfigurasi grid juga memberi P = 0.

Kriteria pendukung:

- **Akurasi G1 sedang:** sensitivitas 0,62, spesifisitas 0,82. Grid: sensitivitas 0,51 sampai 0,66, spesifisitas 0,69 sampai 0,98.
- **Biaya di HQ tidak wajar:** median E naik dari 16 menjadi 36 pertemuan (rasio 2,25; ambang 1,5). P di HQ turun dari 1,00 menjadi 0,29.
- **Gate orakel (G\*) pun gagal di TANPA_GEOM:** P = 0,036, median E 37 pada urutan yang sukses.

## Penyebab

1. **[post hoc] Batasnya komposisi pool, bukan akurasi gate.** Hanya 5 dari 18 sesi yang berguna (C, E, P, R, V; 28%), dengan rata-rata bersih sekitar 10,5 bit.
   - Dengan gate sempurna, rata-rata bersih per pertemuan sekitar 2,9 bit.
   - Kunci butuh 128 + 66,2 bit, jadi sekitar 66 pertemuan. Simulasi orakel tanpa batas K: median 68, persentil 90 sebesar 93.
   - Batas K = 40 di PRAREG tidak bisa dicapai oleh gate apa pun, termasuk gate orakel.
2. **Biaya pengungkapan terlalu besar untuk pertemuan pendek.** Blok k = 10 ditambah guard 2 x 5 membuang sampai 20 sampel, padahal sesi tipikal hanya 30 sampai 40 sampel. Sisa informasi pertemuan berguna ikut habis.
   - Contoh HQ: rata-rata bersih turun dari sekitar 12,9 bit menjadi sekitar 5 bit per pertemuan.
   - Penolakan salah 18 sampai 30% di HQ memperburuknya.
3. **Statistik blok 10 sampel terlalu bising.** Pertemuan dengan r 0,5 (A, G) diterima sekitar 50% kali. V (bersih +1,3 bit, n = 16) tidak pernah diterima karena sisa sampel < 5 setelah buang blok dan guard.

## Konsekuensi untuk rancangan dan paper

- **Gate berbasis pengungkapan sampel tidak cocok untuk pertemuan LoRa V2V pendek.** Biayanya (sampel dibuang) sebanding dengan isi informasi satu pertemuan. Ini pola yang sama dengan uji 09 (biaya tetap > informasi), sekarang di sisi gate.
- **Akumulasi pada pool umum tidak bisa diselamatkan oleh gate:** butuh sekitar 66 pertemuan bahkan dengan pengetahuan sempurna. Klaim komponen A dibatasi ke skenario konvoi berkualitas (HQ, sekitar 16 pertemuan, tanpa gate). Klaim ini butuh asumsi bahwa kualitas pasangan diketahui atau stabil antar-pertemuan.
- **Arah yang masih terbuka [post hoc, belum diuji]:**
  1. Gate tanpa pengungkapan: statistik lokal masing-masing pihak (misalnya ACF residu, varians, atau metadata kecepatan/geometri), biayanya nol sampel.
  2. Gate implisit dalam dekoder: Bob memberi bobot LLR per pertemuan dari residunya sendiri.
  3. Data konvoi baru untuk menguji apakah kualitas pasangan stabil antar-pertemuan. Jika stabil, cukup satu penilaian per pasangan, bukan per pertemuan.
  Metadata manifest tidak memberi pemisah bersih: sesi berguna tersebar di V2I/V2V, 20/30 km/jam, dan tiga lokasi (3 dari 5 di Pondok Candra).

## Keterbatasan

- Sama dengan uji 10: information spectrum (dekoder ideal), entropi n_eff x 3, pertemuan independen, distribusi 22 sesi.
- tau 0,6 dipilih dengan informasi post hoc uji 10. Grid menunjukkan kesimpulan tidak bergantung pada pilihan ini.
- Guard g = 5 heuristik. Guard lebih kecil mengurangi biaya, tetapi bisa membocorkan informasi lewat filter.
