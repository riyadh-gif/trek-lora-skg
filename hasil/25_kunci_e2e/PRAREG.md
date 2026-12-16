# Pra-registrasi uji 25: pembangkitan kunci end-to-end TREK (sintetis, wilayah operasi)

Ditulis 14 Des 2026, sebelum `algoritmabaru/eksperimen/kunci_e2e.py` dibuat dan dijalankan.

## Tujuan

Uji 19 hanya menghitung panjang kunci tersertifikasi ℓ. Langkah 13-14 Algorithm 1 (tag akhir, hash) belum pernah dijalankan. Uji ini menjalankan TREK penuh dan menghasilkan kunci nyata K_A dan K_B, lalu memeriksa:
1. apakah keduanya identik;
2. apakah Eve yang kuat bisa mendapat kunci yang sama;
3. apakah kunci lolos uji keacakan dasar.

## Data

Sesi sintetis yang sama persis dengan uji 19: fungsi `gen`, seed, dan rhat diimpor dari `wilayah_operasi.py`, 20 sesi per sel. Sel yang diuji:
- (r_e 0.98, n 400): sel utama;
- (0.95, 400) dan (0.98, 200): deskriptif.

## Prosedur (Algorithm 1)

- **Langkah 1-6:** sama dengan uji 19. Preprocessing SG(2, 11), kuantiser rank m = 3, LLR Bob Gaussian dengan rhat sel, dan kode irregular "irr" BP 300.
- **Perbedaan dengan uji 19:**
  - Pencarian laju per plane tetap memakai bisection pada grid 50, tetapi keberhasilan tiap percobaan diputuskan oleh **tag universal hash Toeplitz t = ceil(log2(50 m / eps)) = 28 bit** pada plane hasil dekode Bob, bukan oleh plane asli Alice (genie).
  - Prefiks LLR plane k memakai plane yang **sudah didekode Bob**, bukan label asli Alice.
- **Langkah 13:** tag akhir 28 bit atas ketiga plane.
  - ℓ = H_E1 - L - F(3), dengan L = jumlah sindrom akhir, sama dengan Methods.
  - ABORT bila tag beda atau ℓ < 128.
- **Langkah 14:** hash Toeplitz dengan seed publik memetakan mN bit ke floor(ℓ) bit, sehingga K_A = T b_A dan K_B = T b_B.
- **Eve kuat (berpihak pada Eve):**
  - Untuk tiap definisi tren E1-E6, observasinya y_E = prediksi OLS in-sample p_A dari kedua tren mentah. Ia diberi rhat_E = korelasi in-sample prediksi itu dengan p_A (genie).
  - Eve memakai sindrom akhir dan matriks publik, lalu mendekode tiap plane dengan BP 300. Prefiksnya berasal dari plane yang sudah ia dekode. Bila BP gagal, ia memakai keputusan keras LLR-nya.
  - Ia meng-hash dengan seed publik yang sama, menghasilkan K_E.
  - Dilaporkan: kesesuaian bit K_E dengan K_A (maksimum atas E1-E6) dan kesesuaian label q_E dengan q.

## Aturan keputusan (dikunci)

- **K1, kunci identik.** BOLEH menulis "TREK menghasilkan kunci 128 bit yang identik di Alice dan Bob" bila, di sel (0.98, 400), setiap sesi dengan ℓ ≥ 128 lolos tag akhir dan K_A = K_B bit per bit.
- **K1b, kegagalan tak terdeteksi.** Jumlah sesi dengan tag akhir lolos tetapi K_A ≠ K_B harus 0 di semua sel. Bila tidak 0, laporkan apa adanya.
- **K2, Eve.** BOLEH menulis "kunci Eve tidak lebih baik dari tebakan acak" bila, di sel (0.98, 400), kesesuaian bit K_E dengan K_A yang digabung atas sesi (memakai maksimum atas E1-E6 per sesi) berada di 0.5 ± 3 × 0.5 / sqrt(jumlah bit).
  - Dilaporkan juga jumlah sesi di mana Eve berhasil mendapatkan plane Alice persis.
  - Karena memakai maksimum atas enam definisi, aturan ini berpihak pada Eve.
- **K3, keacakan.** BOLEH menulis "lolos subset NIST SP 800-22" bila keempat uji (frequency monobit; block frequency M = 128; runs; approximate entropy m = 2) memberi p ≥ 0.01 pada gabungan K_A sel (0.98, 400).
  - Implementasi sendiri (scipy). Self-check memakai contoh di dokumen NIST SP 800-22 Rev. 1a.
- **Cek silang.** ℓ per sesi dibandingkan dengan `hasil/19_wilayah_operasi/per_sesi.csv`. Bila ada selisih (tag-based vs genie), jumlah sesi berbeda dilaporkan dan nilai uji 25 yang dipakai untuk uji ini.

## Batas yang sudah diketahui

- Data sintetis; tren Eve tidak memuat residu karena konstruksi (sama dengan uji 19).
- Bisection: matriks baru tiap percobaan, dan hanya sindrom akhir yang dihitung sebagai bocoran (optimistis, sama dengan Methods). Tag selama pencarian tidak dihitung.
- Tidak ada kunci dari data lapangan; uji ini tidak mengubah hasil lapangan.
