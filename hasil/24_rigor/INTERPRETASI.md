# Interpretasi uji 24: rigor statistik C1 dan C2

## Keputusan terkunci

- **L1: BOLEH.** Seleksi nested LOSO memilih SG13 di 22 dari 22 lipatan. H_Emax nested 2,511 per pasangan, sedangkan SG11 tetap 2,490 dan pembanding terbaik (DCT-HP) 0,889. Kurvanya datar: W 9-15 semua >= 2,37, W 7 1,78, W 5 0,79. Klaim C2 tidak bergantung pada pilihan tepat W = 11.
- **L2: BOLEH.** Selisih H_Emax SG11-res terhadap pembanding terbaik 1,60 per pasangan, selang 95% [1,21; 1,99].
- **L3a: BOLEH.** Eve-filter E1 lebih buruk dari Bob sebesar +0,093 KDR [0,058; 0,119].
- **L3b: TIDAK BOLEH (sesuai perkiraan).** Eve-filter terbaik atas E1-E6 lebih baik dari Bob sebesar 0,061 KDR [-0,086; -0,038]. Kelemahan ini signifikan dan harus ditulis.
- **L4: BOLEH.** KDR Bob SG95 lebih rendah 0,167 [0,124; 0,214] dari SG11-res (tampak lebih baik), tetapi entropi tersertifikasinya lebih rendah 2,47 bit per pasangan [2,37; 2,56]. Pembalikan peringkat KDR vs keamanan signifikan.

## Untuk naskah

C1 (pembalikan peringkat) dan C2 (keunggulan detrending terhadap Eve tren lambat) kini punya selang kepercayaan dan tidak rentan terhadap tuduhan pemilihan jendela. Batas C2 juga signifikan: tidak berlaku terhadap Eve yang tahu RSSI Alice yang dihaluskan dengan resolusi halus (L3b, uji 23).

## Keterbatasan

- Hanya 22 klaster.
- Bootstrap persentil.
