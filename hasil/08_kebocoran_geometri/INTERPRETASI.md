# Interpretasi pengurangan kebocoran (ditulis SETELAH melihat hasil; bukan bagian keputusan yang dikunci)

## Keputusan terkunci

TIDAK AMAN. Semua sel kondisi bocor valid (r_true median 0,40-0,83), kecuali H1b n = 84 (r_true 0,32). Proporsi r_G >= r_true - 0,05: H1a 0,28-0,84; H1b 0,74-0,93; H2 0,075-0,38. Di luar keluarga (H3): 0,33-0,70, tidak aman. Biaya di H0 wajar (retensi estimasi 0,87-0,97 untuk n >= 28).

## Diagnosis post hoc: grid halus (t0 langkah 0,25 sampel, s mulai 0,3; 60 sesi per sel)

| n | kondisi | r_true | r_G | proporsi aman | retensi estimasi |
|---|---|---|---|---|---|
| 28 | H0 | 0,00 | 0,40 | 1,00 | 0,82 |
| 28 | H1a | 0,75 | 0,76 | 1,00 | 0,32 |
| 28 | H2 | 0,71 | 0,73 | 0,87 | 0,42 |
| 28 | H3 | 0,68 | 0,68 | 0,68 | 0,54 |
| 84 | H0 | 0,00 | 0,25 | 1,00 | 0,91 |
| 84 | H1a | 0,51 | 0,52 | 1,00 | 0,71 |
| 84 | H2 | 0,45 | 0,42 | 0,85 | 0,80 |
| 84 | H3 | 0,43 | 0,45 | 0,87 | 0,77 |

1. **Kegagalan dalam keluarga terutama karena resolusi grid.** Grid uji 07/08 (t0 berjarak 1,3-3,9 sampel) tidak bisa menyejajarkan puncak selebar 1-3 sampel. Grid halus memperbaiki papasan tunggal sepenuhnya (1,00) dan papasan ganda hampir (0,85-0,87, masih di bawah 0,90).
2. **Premis "overfitting membuat estimasi konservatif" salah saat ada kebocoran.** Overfitting hanya menaikkan r_G ketika tidak ada kebocoran (H0: r_G 0,25-0,44 padahal r_true 0). Saat ada kebocoran, r_G median kira-kira sama dengan r_true, jadi sekitar separuh sesi berada di bawahnya; toleransi 0,05 yang menyelamatkan sebagian.
3. **Batas fundamental: geometri di luar keluarga (H3) tetap tidak aman (0,68-0,87).** Pada sampling 2 s, struktur geometri yang tajam tidak bisa dibedakan dari keacakan bersama oleh Alice dan Bob, tetapi bisa diprediksi Eve yang tahu geometri persis. Tidak ada estimator dari data sendiri yang dijamin konservatif terhadap Eve semacam itu.
4. **Konsekuensi untuk paper.** Komponen 5 tidak bisa diklaim sebagai jaminan keamanan. Pilihan jujur:
   - Model ancaman eksplisit: Eve tahu tren lebih lambat dari jendela detrender (Eve kuat uji 03-05), tidak tahu posisi kendaraan cukup presisi untuk memprediksi struktur selebar 1-3 sampel. Eve geometri dilaporkan sebagai uji stres dan keterbatasan.
   - Batasi skenario ke pertemuan tanpa papasan dekat (konvoi searah, jarak relatif hampir tetap), yaitu inti sweet spot R.
   - Pengurangan kebocoran tetap berguna sebagai diagnosa (menandai sesi seperti N, H), bukan sebagai sertifikat.
5. Grid halus menjadi bawaan jika komponen ini dipakai sebagai diagnosa.
