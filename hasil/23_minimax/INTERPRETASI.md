# Interpretasi uji 23: detrend minimax terhadap Eve-filter

## Keputusan terkunci

- **M1: TIDAK BOLEH.** Seleksi nested memilih SG13 (22/22).
  - Gap Eve-filter -0,048, selang 95% [-0,072; -0,027]: Eve lebih baik dari Bob.
  - Semua 12 kandidat memberi gap negatif, dari -0,165 (SG5) sampai -0,034 (SG23).
- **M2:** Spearman antar-kandidat antara H dan gap: ESC v2 0,27, ESC v1 0,11. Perbaikannya lemah.

## Arti

1. **Tidak ada detrend satu sisi yang memberi Bob keunggulan atas Eve genie yang tahu RSSI Alice dan Bob yang dihaluskan dengan resolusi halus** (E2 SG7 atau E5 Kalman).
   - Detrend yang lebih sempit (SG5) justru memperburuk: Bob kehilangan lebih banyak daripada Eve.
   - Detrend yang lebih lebar (SG23, KAL0,1) hanya mendekati nol.
2. **H2 tetap sekitar 2 bit per pasangan, padahal gap negatif.** Ini bukan kontradiksi. Eve dan Bob sama-sama tahu sedikit (KDR 0,36 dan 0,43). Laju kunci satu arah sekitar I(A;B) - I(A;E), dan nilai itu negatif. Ini tidak terlihat dari H(Q|E) saja. Neraca l = H - kebocoran rekonsiliasi tetap menangkapnya, karena kebocoran rekonsiliasi pada r residu sekitar 0,5 melebihi H.
3. **Konsekuensi untuk klaim keamanan:** keamanan PROP bersyarat pada resolusi pengetahuan Eve, yaitu Eve hanya tahu komponen lebih lambat dari jendela detrend (sekitar 22-26 s). Eve terukur di 6 sesi (uji 17) memenuhi syarat ini (KDR 0,47-0,50). Eve genie dengan resolusi sekitar 14 s tidak.

## Untuk naskah

Tulis sebagai batas eksplisit model ancaman (threat model), dengan angka gap dan selang. Ini memperkuat kredibilitas. Jangan diklaim sebagai metode baru: uji ini negatif.

## Keterbatasan

- Hanya 6 definisi tren Eve.
- Eve genie mungkin terlalu kuat secara fisik.
