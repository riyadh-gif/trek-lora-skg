# Pra-registrasi: uji 23, detrend minimax terhadap Eve-filter (ditulis 13 Des 2026, sebelum script ditulis dan dijalankan)

## Masalah

Uji 17 [post hoc] menunjukkan Eve yang menerapkan praproses Bob pada tren genie Kalman (E5) menebak label SG11-res lebih baik dari Bob (KDR 0,379 vs 0,428). Model ESC v1 hanya memakai regresor tren linear seketika, jadi tidak menangkap Eve ini.

## Usulan

- **ESC v2:** regresor Eve = [T_A, T_B, pre(T_A), pre(T_B)] untuk setiap definisi tren e dalam E1-E6. H2 = minimum H atas e. Rumus H lain sama dengan ESC v1.
- **Famili praproses:**
  - SG(2, W) residu, W dalam {5, 7, 9, 11, 13, 15, 19, 23}, dengan aturan W < n seperti uji 24;
  - KAL-detrend, q dalam {0,003; 0,01; 0,03; 0,1}.
- **Seleksi minimax nested LOSO:** untuk setiap sesi uji s, pilih praproses yang memaksimalkan H2 per pasangan pooled di 21 sesi lain.

## Ukuran

- H2 per pasangan nested pooled.
- **Gap Eve-filter:** KDR Eve-filter (minimum atas e) dikurangi KDR Bob, pooled, pada sesi uji dengan praproses terpilih.
- Bootstrap klaster 2000; seed 20261223.
- Juga dilaporkan per kandidat: H2, gap, dan KDR Bob (in-sample, deskriptif). SG11-res di bawah ESC v2 juga dilaporkan.

## Aturan keputusan (dikunci)

- **M1, "detrend minimax aman terhadap semua Eve-filter E1-E6".** Boleh jika, untuk praproses terpilih nested:
  - gap pooled >= 0,03;
  - selang 95% gap > 0; dan
  - H2 nested per pasangan > 0,2.
- **M2, "ESC v2 menutup celah ESC v1".** Deskriptif. Dilaporkan korelasi Spearman antar-kandidat antara H2 dan gap Eve-filter, dibandingkan dengan korelasi yang sama untuk H v1.

## Keterbatasan

- Eve genie tren masih terbatas pada 6 definisi.
- Eve geometri dan Eve terukur tidak diuji di sini.
