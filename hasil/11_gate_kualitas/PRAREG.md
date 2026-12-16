# Pra-registrasi: gate kualitas biner untuk akumulasi D4 (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

Latar: uji 10 menunjukkan D4 layak terbatas di pool HQ, tetapi tidak layak di pool umum, karena pertemuan buruk berkontribusi negatif. Uji ini menguji apakah gate murah yang menolak pertemuan buruk SEBELUM masuk gabungan membuat pool umum layak.

## Pertanyaan

1. Apakah gate G1 (blok sampel acak yang diungkap) membuat akumulasi D4 layak di pool TANPA_GEOM?
2. Seberapa akurat gate G1 dibanding label "pertemuan berguna"?
3. Berapa biaya gate di pool HQ (sampel yang dibuang)?

## Gate G1 (protokol)

1. Setelah pertemuan, kedua pihak menghitung residu (Savitzky-Golay orde 2, jendela 11) seperti di uji 10.
2. Posisi awal blok u dipilih acak seragam lewat koin publik, u di {0, ..., n - k}.
3. Kedua pihak mengungkap residu terstandar pada indeks u sampai u + k - 1. Keduanya menghitung r_k (korelasi Pearson blok).
4. Terima jika r_k >= tau. Tolak jika tidak, atau jika sisa sampel < 5.
5. Sampel di [u - g, u + k + g) (dipotong ke [0, n)) dibuang dari materi kunci. g = 5 = setengah jendela filter, karena residu di sekitar blok ikut terungkap lewat filter.
6. Keputusan adalah fungsi dari data yang sudah publik, jadi tidak ada bit tambahan.

Parameter utama (dikunci): **k = 10, tau = 0,6, g = 5**. Catatan: tau 0,6 dipilih dengan informasi dari post hoc uji 10 (batas kualitas efektif sekitar 0,6 sampai 0,7). Karena itu grid sensitivitas dilaporkan lengkap.

## Neraca bit (sama dengan uji 10, D4, rhat = 0,7)

- Pertemuan yang diterima menyumbang:
  - entropi = (n_eff / n) x n_sisa x 3;
  - kebocoran = jumlah -log2 P_0,7(q_j | y_j) atas sampel sisa (kuantisasi dan standardisasi atas seluruh pertemuan).
- Pertemuan yang ditolak menyumbang 0, tetapi waktu kontaknya tetap dihitung.
- Kunci = jumlah entropi - jumlah kebocoran - 66,2 bit biaya tetap sekali (hash log2(R/eps) + transkrip log2(R+1) + PA 40; R = 8, eps = 2^-20).

## Pembanding

- **G0 (tanpa gate):** hasil uji 10, dihitung ulang.
- **G\* (gate orakel):** terima jika kontribusi bersih seluruh pertemuan (rhat 0,7, tanpa sampel dibuang) > 0. Batas atas, tidak realistis.

## Simulasi

- 20000 urutan, seed 20261212, K maksimum 40. Tiap penarikan: sesi acak dengan pengembalian, dan u acak.
- Pool: TANPA_GEOM (22 sesi tanpa N, O, J, H), HQ (r >= 0,7 dalam TANPA_GEOM), ALL22 (sensitivitas).
- Grid sensitivitas: k di {6, 10, 15}, tau di {0,5; 0,6; 0,7}.

## Aturan keputusan (dikunci; G1 k = 10, tau = 0,6, pool TANPA_GEOM)

- **GATE MENYELAMATKAN POOL UMUM:** P(kunci dalam 40 pertemuan) >= 0,9.
- **GATE MEMBANTU SEBAGIAN:** 0,5 <= P < 0,9.
- **GATE TIDAK CUKUP:** P < 0,5.

Kriteria pendukung (ambang dikunci):

- **Akurasi:** label berguna = kontribusi bersih seluruh pertemuan > 0 (rhat 0,7). Sensitivitas dan spesifisitas G1 dihitung atas semua pasangan (sesi, u) di pool TANPA_GEOM, setiap sesi berbobot sama. Dilaporkan tanpa ambang.
- **Biaya di HQ wajar:** median E(G1) / median E(G0) di pool HQ <= 1,5.
- **Jarak ke orakel:** median E(G1) / median E(G\*) di TANPA_GEOM. Dilaporkan tanpa ambang (jika keduanya mencapai kunci).

## Keterbatasan

- Sama dengan uji 10: information spectrum (dekoder ideal), entropi n_eff x 3 di bawah Eve tren, pertemuan independen dari pasangan yang sama, distribusi dari 22 sesi.
- Variasi antar-penarikan untuk sesi yang sama hanya berasal dari u.
- Residu dihitung dari seluruh pertemuan, sehingga gate dinilai setelah pertemuan selesai. Penghematan waktu udara dari abort dini tidak dimodelkan.
- Guard g = 5 adalah pilihan heuristik, bukan bukti bahwa kebocoran lewat filter nol.
