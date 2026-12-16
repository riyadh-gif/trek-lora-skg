# Pra-registrasi: uji 18, kode lebih baik dan akumulasi lebih panjang (ditulis 13 Des 2026, sebelum script ditulis dan dijalankan)

## Tujuan

Mencari apakah PROP bisa menghasilkan kunci positif tersertifikasi dengan kode nyata pada pool HQ. Uji 12-13 dan Gerbang 2 memakai LDPC reguler bobot 3, 60 iterasi BP, dan pembangkitan acak yang bisa menghasilkan sisi ganda.

Catatan: pemilihan laju lewat bisection sudah merupakan versi paling optimistis dari rekonsiliasi rate-adaptive atau blind. Pengungkit itu tidak diuji terpisah.

## Desain

- **Pool:** HQ (C, E, P, R).
- **Urutan:** K pertemuan diambil dengan pengembalian, K dalam {20, 40, 80, 160}; 10 urutan per K; seed 20261218. Residu semua pertemuan digabung, satu rekonsiliasi, satu PA.
- **PROP beku:** SG11-res; m = 3; multistage MSB dulu; grid 50; rhat LOSO di HQ; biaya tetap fixed(3).
- **Entropi:**
  - Primer: ESC v1 (E1), sama dengan Gerbang 2.
  - Konservatif: E-max (uji 16), yaitu minimum H per sesi atas E1-E6.
- **Varian kode** (semua dengan bisection dan grid 50):
  - **u13:** kode uji 13 tanpa perubahan (pembanding).
  - **reg3+:** reguler bobot 3 tanpa sisi ganda, derajat cek seimbang, 300 iterasi BP.
  - **irr:** derajat variabel irreguler, fraksi simpul {2: 0,45; 3: 0,35; 8: 0,20}, tanpa sisi ganda, 300 iterasi BP.
- **Batas teoretis (NA):** kebocoran = sum iota + sqrt(N var(iota)) x Phi^-1(1 - 10^-3) + 0,5 log2 N. Di sini iota_i = -log2 P(q_i | y_i), dengan model LLR yang sama. Ini perkiraan untuk kode optimal pada panjang N, bukan kode nyata.

## Aturan keputusan (dikunci)

- **K1, klaim utama "kunci positif tersertifikasi dengan kode nyata (HQ, akumulasi)".** Boleh jika ada varian dalam {reg3+, irr} dan K dalam {20, 40, 80, 160} dengan fraksi urutan l_nyata(E1) >= 128 sebesar >= 0,9.
  - Yang dilaporkan: K terkecil, varian, waktu kontak (2 s x jumlah pasangan), dan jumlah paket.
  - Terbaik dari 2 x 4 sel, sehingga ditulis sebagai optimistis.
- **K2, robust.** K1 juga terpenuhi dengan entropi E-max.
- **K3, batas NA.** Dilaporkan K terkecil dengan median l_NA >= 128, untuk E1 dan E-max.
  - Jika tidak ada sampai K = 160, naskah boleh menulis: "dengan entropi ini, bahkan kode optimal perkiraan normal butuh lebih dari 160 pertemuan HQ".
- **Gain kode:** median f per varian per K. Deskriptif.

## Keterbatasan

- Bisection mengandaikan sukses monoton dan umpan balik tanpa biaya, selain biaya grid di fixed(3).
- Pertemuan dianggap independen dan diambil dengan pengembalian dari 4 sesi.
- Distribusi derajat irreguler tidak dioptimasi per laju.
- NA adalah perkiraan orde kedua.
