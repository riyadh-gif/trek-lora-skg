# Pra-registrasi: uji 22, seleksi ekskursi (ditulis 13 Des 2026, sebelum script ditulis dan dijalankan)

## Metode

- Praproses PROP beku: SG11-res.
- Alice menyimpan fraksi f sampel dengan |residu| terbesar dalam setiap sesi, f dalam {0,5; 0,3; 0,2}, lalu mengumumkan indeksnya. Bob memakai sampel pada indeks itu.
- Label m = 3 equiprobable dihitung pada subset Alice.
- rhat = median LOSO r subset di pool (fraksi f yang sama), diklip ke [0,05; 0,99].
- Kode nyata irr (uji 18), BP 300, bisection grid 50, fixed(3).

## Akuntansi

- **Primer, ESC v1 beku:** semua pesan publik dihitung bocor, termasuk indeks: index_leak(n, k) = ceil(log2(n+1)) + ceil(log2 C(n, k)), sama dengan LoRa-LiSK di Gerbang 2.
- **Sekunder (optimistis, ditandai):** indeks tidak dihitung. Alasan: indeks hanya fungsi dari |residu Alice| dan tidak memuat tanda. Entropi label sudah dihitung pada subset, bersyarat pada tren Eve. Argumen ini tidak dibuktikan formal.
- **Entropi:** H_given pada subset, dengan tren E1 (primer) dan E-max.

## Desain

- **D0:** satu pertemuan per sesi, 22 sesi.
- **D4:** akumulasi HQ (C, E, P, R), K dalam {20, 40, 80, 160}, 10 urutan per K; seed 20261222 (desain uji 18).
- **Deskriptif ALL22:** r subset, KDR Bob, KDR Eve-filter (minimum atas e) dan H per pasangan pooled, per f.

## Aturan keputusan (dikunci)

- **X1, "kunci positif nyata dengan seleksi ekskursi, akuntansi beku".** Boleh jika ada f dan K dengan P(l_nyata(E1) >= 128) >= 0,9 di D4. Terbaik dari 12 sel, jadi ditulis optimistis. X1-robust: sama dengan E-max.
- **X2, versi akuntansi sekunder.** Aturan sama dengan X1, tetapi wajib ditulis "dengan asumsi indeks tidak bocor".
- **X3, "seleksi ekskursi menaikkan resiprositas".** Boleh jika median r subset (f = 0,3) dikurangi median r penuh >= 0,1 di ALL22, dan KDR Eve-filter (minimum atas e) pada subset >= KDR Bob subset.
- **D0:** jumlah sesi dengan l >= 128, untuk setiap akuntansi.

## Keterbatasan

- Mirip guard band LoRa-LiSK.
- n_eff dihitung pada subset yang tidak bersebelahan.
- Akuntansi sekunder belum dibuktikan.
