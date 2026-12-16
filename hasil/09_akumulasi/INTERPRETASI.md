# Interpretasi uji 09 (komponen A, akumulasi lintas pertemuan)

Ditulis setelah hasil keluar. Keputusan terkunci tidak diubah. Bagian bertanda [post hoc] adalah analisis tambahan yang tidak dipra-registrasi.

## Keputusan terkunci

**A TIDAK LAYAK** dalam rancangan D2 (rekonsiliasi rateless per pertemuan, gate transkrip, PA sekali).

- P(kunci 128 bit dalam K pertemuan) = 0 di semua 36 konfigurasi: D2, D2-konservatif, D3, soft dan hard, K 10/20/40, kedua pool.
- Kontribusi bersih per pertemuan negatif di 22/22 sesi, termasuk R (n = 84, r 0,70).
- Satu pertemuan saja (D0) tidak pernah cukup. Akumulasi memang diperlukan, tetapi rancangan D2 tidak bisa mewujudkannya.
- Kriteria D2 vs D3 dan soft vs hard tidak terdefinisi, karena tidak ada urutan yang mencapai kunci.

## Penyebab [post hoc, `algoritmabaru/eksperimen/diag09_posthoc.py <eksperimen dir> hasil/09_akumulasi/per_pertemuan.csv`; angka dari `per_pertemuan.csv`]

Dekomposisi kontribusi per pertemuan (soft 3 bit, K = 20):

| Suku | Nilai |
|---|---|
| Informasi ideal n_eff I(Q; Y) | median sekitar 5 bit; rata-rata pool utama 7,7 bit; maksimum 36,9 bit (R), 25,3 bit (P) |
| Suku dispersi z_K sqrt(n_eff V) | 3,9 sampai 45,5 bit; lebih besar dari informasi di 22/22 sesi |
| Hash verifikasi t_K + transkrip log2(R + 1) | 27,5 bit tetap per pertemuan; lebih besar dari informasi di 21/22 sesi |

Kesimpulan:

1. **Biaya tetap per pertemuan lebih besar dari isi informasi satu pertemuan.** Rekonsiliasi per pertemuan secara struktural tidak bisa menghasilkan surplus, berapa pun jumlah pertemuannya. Ini bukan soal kurang pertemuan. Rancangan D2 sendiri yang salah untuk pertemuan sependek ini.
2. **Suku dispersi di D2 terlalu konservatif untuk rateless (kesalahan model, terdeteksi post hoc).** Pada rekonsiliasi rateless, kebocoran adalah panjang sindrom yang benar-benar terkirim. Panjang itu sekitar jumlah -log2 P(q|y) ditambah log2(R/eps) (pendekatan information spectrum, seperti rekonsiliasi Sharifian 2020), bukan n_eff H + z sqrt(n_eff V). Suku z sqrt(n_eff V) dibutuhkan kode berlaju tetap, bukan rateless. Tetapi meski suku itu dibuang, hanya R yang positif (+6,4 bit), sehingga butuh sekitar 473 pertemuan rata-rata. Kesimpulan 1 tetap berlaku.
3. **D3 (gabungan, estimasi parameter oracle) juga gagal.** Batas bawah r dengan Bonferroni atas K pada n_eff sekitar 30 memotong r terlalu jauh. Contoh: r 0,72 menjadi r_lo sekitar 0,30. Ini menegaskan pelajaran Lim 2021: biaya ketidakpastian parameter pada blok kecil sangat mahal.

## Batas ideal akumulasi [post hoc]

- Tanpa overhead sama sekali, pool utama (18 sesi) memberi rata-rata 7,7 bit informasi per pertemuan. Kunci 128 bit + 40 bit PA butuh sekitar 22 pertemuan.
- Probing saja sekitar 22 x 39 sampel = sekitar 860 paket. Ini melebihi anggaran 636 paket per jam, jadi paling banyak sekitar 0,7 kunci per jam dari sisi duty cycle, bahkan secara ideal.
- Jika hanya pertemuan berkualitas tinggi (r >= 0,7: C, E, P, Q, R; rata-rata sekitar 19,6 bit), dibutuhkan sekitar 9 pertemuan.

## Konsekuensi untuk rancangan (usulan revisi, harus diuji terkunci: uji 10)

Rancangan yang masih mungkin: **D4, simpan residu, rekonsiliasi rateless SEKALI atas gabungan**.

- Hash, transkrip, dan PA dibayar sekali, bukan per pertemuan.
- Tidak perlu estimasi parameter sebelum rekonsiliasi (rateless). Bob memakai LLR dengan r tebakan, ketidakcocokan LLR hanya menurunkan efisiensi, dan kebenaran dijamin hash. r diestimasi setelah dekode.
- Biayanya: residu RSSI mentah kedua pihak disimpan sampai kunci jadi (jendela risiko perangkat dibobol). Gate per pertemuan hanya untuk menghemat waktu udara, bukan untuk neraca bit.
- Yang harus diuji terkunci:
  1. Model kebocoran information spectrum yang direalisasikan dengan simulasi sampel (bukan suku z).
  2. Penalti LLR tidak cocok.
  3. Jumlah pertemuan dan kunci per jam pada pool utama dan pool berkualitas tinggi.
  4. Jendela penyimpanan.
- Ekspektasi kasar (post hoc, bukan klaim): sekitar 25 pertemuan pada pool utama dan sekitar 10 pada pool berkualitas tinggi.

## Dampak ke paper

- Klaim "akumulasi membuat kunci tercapai" BELUM didukung data. Yang didukung: satu pertemuan tidak pernah cukup, dan rekonsiliasi per pertemuan tidak bisa menjadi mekanisme akumulasi untuk pertemuan sependek ini (biaya tetap > informasi). Ini temuan desain yang bisa dilaporkan.
- Informasi rata-rata per pertemuan (7,7 bit, ideal) adalah angka kunci untuk RQ3: satu kunci 128 bit butuh puluhan pertemuan dan lebih dari satu jam anggaran duty cycle, bahkan secara ideal.
