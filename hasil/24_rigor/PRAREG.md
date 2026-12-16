# Pra-registrasi: uji 24, rigor statistik klaim C1 dan C2 (ditulis 13 Des 2026, sebelum script ditulis dan dijalankan)

## Tujuan

1. Memeriksa apakah keunggulan SG11-res bertahan bila jendela SG dipilih tanpa melihat sesi uji (nested LOSO). Alasannya, SG11 dipilih dari data yang sama.
2. Menghitung selang kepercayaan bootstrap klaster (per sesi) untuk angka headline.

## Definisi

- **Entropi:** ESC v1 dengan Eve tren. Kriteria seleksi memakai E-max, yaitu minimum H atas E1-E6 (uji 16). E1 tidak dipakai sendiri karena sirkular: E1 sama dengan tren SG11.
- **H per pasangan pooled:** jumlah H dibagi jumlah n.
- **Famili jendela:** SG(2, W) residu, W dalam {5, 7, 9, 11, 13, 15, 19, 23}. Bila W >= n, dipakai bilangan ganjil terbesar yang < n.
- **Pembanding:** mentah, SG95, KAL-smooth, KAL-detrend, DCT-HP (definisi Gerbang 2).
- **KDR Bob:** bit label m = 3 yang berbeda antara Alice dan Bob, dibagi 3n, pooled.
- **KDR Eve-filter:** Eve menerapkan praproses Bob pada tren genie-nya (uji 17). Dilaporkan untuk E1 saja, dan untuk minimum atas E1-E6.

## Analisis

- **A, nested LOSO.** Untuk setiap sesi uji s, pilih W* yang memaksimalkan H_Emax per pasangan pooled pada 21 sesi lain. Hitung H_Emax sesi s dengan W*. Laporkan H nested pooled dan sebaran W*.
- **B, bootstrap klaster.** 2000 resampel sesi dengan pengembalian; seed 20261224; selang persentil 95%. Statistik:
  - s1 = H_Emax per pasangan (SG11-res) dikurangi maksimum pembanding (dihitung ulang tiap resampel).
  - s2a = KDR Eve-filter E1 dikurangi KDR Bob, untuk SG11-res.
  - s2b = sama dengan s2a, tetapi Eve-filter minimum atas E1-E6.
  - s3 = KDR Bob (SG11-res) dikurangi KDR Bob (SG95). Positif berarti SG95 tampak lebih baik menurut KDR.
  - s4 = H_Emax per pasangan (SG11-res) dikurangi yang sama untuk SG95.

## Aturan keputusan (dikunci)

- **L1, "keunggulan SG11 bukan hasil pemilihan pada data yang sama".** Boleh jika:
  - H nested pooled >= 0,9 x H SG11 tetap; dan
  - H nested pooled > maksimum pembanding.
- **L2, "keunggulan entropi signifikan".** Boleh jika selang 95% s1 > 0.
- **L3a, "Eve tren lambat (E1) lebih buruk dari Bob pada SG11-res".** Boleh jika selang 95% s2a > 0.
- **L3b, versi semua Eve-filter.** Boleh jika selang 95% s2b > 0. Diperkirakan gagal (uji 17: E5 0,379 vs Bob 0,428).
- **L4, "pembalikan peringkat KDR vs entropi signifikan".** Boleh jika selang 95% s3 > 0 dan selang 95% s4 > 0.

## Keterbatasan

- Hanya 22 klaster, sehingga bootstrap persentil bisa terlalu sempit.
- Sesi berbeda panjang.
