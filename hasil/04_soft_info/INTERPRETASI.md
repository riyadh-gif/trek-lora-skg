# Interpretasi soft information (ditulis SETELAH melihat hasil; bukan bagian keputusan yang dikunci)

File terpisah dari `RINGKASAN.md` supaya tidak tertimpa saat script dijalankan ulang.

1. **Keputusan tipis lagi.** Median n*_hard / n*_soft = 2,01 vs ambang 2. Bagian lain jelas: soft 3 bit hanya 5% di atas ceiling (median rasio 1,05). Soft 3 bit terbaik di 22/22 sesi.
2. **Hasil ini sebagian besar ditentukan teori, bukan data.** Dalam model Gaussian, rasio laju antar skema hanya bergantung pada r; data hanya memberi sebaran r. Selisih sekitar 2 kali antara hard dan soft decision adalah hasil klasik teori informasi. Jangan diklaim sebagai temuan baru. Yang baru hanyalah angka n* lapangan untuk LoRa V2V.
3. **Bertentangan dengan interpretasi uji ceiling poin 3.** Di sana skema 1 bit tak hingga di 16/22 sesi karena kerangkanya beda: KDR empiris dan Hmin AR(1) yang menghukum autokorelasi. Di sini autokorelasi masuk lewat n_eff, sehingga hard 1 bit terhingga (median 761). Klaim "1 bit tidak pernah bisa" bergantung kerangka dan tidak boleh ditulis tanpa syarat. Yang konsisten di kedua kerangka: hard 1 bit butuh sekitar 2 kali lebih banyak sampel daripada soft.
4. **Model Gaussian cukup cocok.** KDR prediksi arccos(r)/pi meleset median 0,05 dari KDR empiris (Spearman 0,71 Eve kuat). Cukup untuk kerangka orde pertama, belum cukup untuk sertifikat.
5. **Untuk Eve kuat, n_eff hampir sama dengan n** (residu Savitzky-Golay 11 hampir putih). Pembatasnya adalah r residu yang rendah dan lebarnya batas bawah r pada n kecil, bukan autokorelasi. Poin 2 interpretasi uji ceiling (n_eff sebagai penyebab) hanya berlaku untuk Eve lemah.
6. **Tetap nol kunci dalam sesi.** Sesi terbaik (P) butuh 67 sampel dengan soft 3 bit, sedangkan sesinya 28 sampel. Dengan interval 2 s, itu sekitar 2,2 menit kontak.
7. **Uji yang menentukan berikutnya**: kode rekonsiliasi nyata panjang pendek (misalnya LDPC atau polar dengan dekoder LLR) pada data residu sesungguhnya, dan Eve terukur. Di situ penalti panjang blok hingga bisa menghapus keunggulan soft.
