# Interpretasi uji 10 (komponen A versi D4: rekonsiliasi rateless gabungan)

Ditulis setelah hasil keluar. Keputusan terkunci tidak diubah. Bagian bertanda [post hoc] tidak dipra-registrasi.

## Keputusan terkunci (rhat = 0,7, tanpa gate)

| Pool | Keputusan | Angka |
|---|---|---|
| TANPA_GEOM (18 sesi) | **TIDAK LAYAK** | P(kunci dalam 40 pertemuan) = 0 |
| HQ (r >= 0,7: C, E, P, R) | **LAYAK TERBATAS** | P = 1,00; median 16 pertemuan (persentil 90: 19); median kontak 23,4 menit; median 713 paket Alice; paling banyak 0,89 kunci per jam (duty cycle) |

Penalti LLR tidak cocok di HQ: rasio 1,00, artinya **kecil**. Bob tidak perlu tahu r tiap pertemuan, asalkan rhat tidak terlalu yakin (lihat temuan 3). Di TANPA_GEOM penalti ini tidak terdefinisi karena tidak ada urutan yang sukses.

## Temuan

1. **Rekonsiliasi gabungan menyelamatkan akumulasi, tetapi hanya untuk pertemuan berkualitas.** Uji 09 (per pertemuan) gagal total. Dengan biaya tetap dibayar sekali (66,2 bit: hash 23 + transkrip 3,2 + PA 40), pool HQ mencapai kunci dalam sekitar 16 pertemuan.
   - Neraca bersih per pertemuan HQ dari data lapangan: C 12,7, E 3,5, P 11,9, R 23,3 bit; rata-rata sekitar 12,9.
   - (128 + 66,2) / 12,9 = sekitar 15. Angka ini cocok dengan median 16.
2. **Pertemuan buruk meracuni gabungan.** Pada data lapangan, kebocoran rekonsiliasi lebih besar dari entropi di 13 dari 22 sesi, bahkan dengan rhat orakel. Kontribusinya negatif, jadi rata-rata pool TANPA_GEOM negatif dan kunci tidak pernah tercapai.
   - Gate orakel (r >= 0,5) pun hampir tidak menolong di TANPA_GEOM (P = 0,000; hanya beberapa urutan sukses, median 26 pertemuan). Penyebabnya: sesi dengan r 0,5 sampai 0,7 (A, G, Q, V) tetap bersih negatif atau hampir nol.
   - [post hoc] Batas kualitas efektif untuk kontribusi positif di data lapangan kira-kira r >= 0,6 sampai 0,7.
3. **LLR terlalu yakin merusak.** rhat = 0,9 membuat semua pool gagal, termasuk HQ. Contoh: sesi K bersih -1071 bit karena LLR yang terlalu yakin pada pasangan r 0,14. Ini konsisten dengan Snoap 2016 (LLR "BPSK" terlalu yakin pada SNR tinggi menaikkan error). rhat konservatif (0,5) hanya sedikit lebih lambat di HQ (median 20 vs 16 pertemuan).
4. **[post hoc] Data lapangan lebih buruk dari model Gaussian ideal.** Contoh: R 23,3 bit (lapangan) vs 36,9 bit (ideal uji 09), P 11,9 vs 25,3. Penyebab yang mungkin:
   - kebocoran dihitung per sampel nyata (n), sedangkan entropi per sampel efektif (n_eff);
   - residu tidak Gaussian;
   - pasangan (q, y) dengan error besar.
   Angka ideal dari uji 03-05 terlalu optimistis sekitar 1,6 sampai 2 kali.

## Konsekuensi untuk rancangan dan paper

- **Komponen A layak hanya di skenario target (konvoi berkualitas, r >= 0,7):**
  - sekitar 16 pertemuan dan 23 menit kontak per kunci 128 bit;
  - residu mentah disimpan selama sekitar 16 pertemuan (jendela risiko);
  - paling banyak sekitar 0,9 kunci per jam karena duty cycle.
  Ini klaim yang bisa ditulis dengan batasan eksplisit.
- **Komponen gate kualitas (masalah 4, Sec. 8 no. 2) sekarang kritis.** Tanpa gate yang menolak pertemuan buruk SEBELUM masuk gabungan, akumulasi gagal di pool umum. Gate yang dibutuhkan hanya biner ("r >= sekitar 0,65?"), bukan batas bawah r yang presisi. Pertanyaan berikutnya: apakah ada gate murah (sedikit sampel yang diungkap, atau statistik lokal) yang cukup akurat, dan berapa biayanya dalam bit dan sampel?
- **rhat konservatif adalah pilihan desain yang aman:** rhat 0,5 sampai 0,7. Jangan pakai rhat tinggi.
- **Klaim lama "soft 3 bit butuh 115-341 sampel pada r 0,7-0,9" (uji 05, model) harus diberi catatan:** data lapangan memberi informasi per sampel sekitar separuh model.

## Keterbatasan

- Information spectrum adalah dekoder ideal, bukan kode rateless nyata. Kode nyata akan lebih buruk.
- Pool HQ hanya 4 sesi, dan penarikan dengan pengembalian mengulang sesi yang sama.
- Kuantisasi peringkat in-sample.
- Pertemuan diasumsikan independen dari pasangan yang sama.
- Eve geometri tidak ditangani. N, O, J positif di data lapangan, tetapi sudah dikeluarkan karena uji 06.
