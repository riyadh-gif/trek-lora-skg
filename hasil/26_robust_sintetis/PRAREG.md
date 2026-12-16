# Pra-registrasi uji 26: ketahanan pembangkitan kunci TREK terhadap salah-model (sintetis)

Ditulis 14 Des 2026, sebelum `algoritmabaru/eksperimen/kunci_robust.py` dibuat dan dijalankan.

## Tujuan

Uji 19 dan 25 memakai data sintetis dengan inovasi Gaussian, sementara LLR Bob (Eq. 3) juga mengasumsikan Gaussian dengan rhat yang tepat. Reviewer dapat menyebut ini lingkaran: dekoder diuji pada data yang cocok persis dengan modelnya. Uji ini memeriksa apakah kunci identik tetap muncul di sel utama bila data menyimpang dari model dekoder.

## Data dan varian

Sel (r_e 0.98, n 400), 20 sesi per varian. Seed sesi sama dengan uji 19/25, dan prosedurnya `run` dari `kunci_e2e.py` tanpa perubahan: tag 28 bit, hash Toeplitz, Eve kuat.

| Varian | Data | rhat Bob |
|---|---|---|
| V0 | Gaussian (= uji 25) | kalibrasi uji 19 |
| T4 | inovasi Student-t multivariat, nu = 4, varians satu, korelasi r_e (ekor tebal) | kalibrasi 50 sesi T4 |
| RLO | Gaussian | kalibrasi uji 19 dikurangi 0.02 |
| RHI | Gaussian | kalibrasi uji 19 ditambah 0.02, dipotong di 0.99 |
| Q1 | Gaussian, RSSI diskalakan supaya std residu SG(2,11) Alice = median 22 sesi lapangan, lalu dibulatkan ke 1 dBm | kalibrasi 50 sesi Q1 |
| W | gabungan terburuk: T4 dan Q1, rhat kalibrasi dikurangi 0.02 | kalibrasi 50 sesi T4+Q1, dikurangi 0.02 |

- Kalibrasi memakai cara uji 19: median korelasi residu terealisasi dari 50 sesi dengan seed kalibrasi yang sama.
- Dekoder tetap Gaussian di semua varian. Itulah salah-modelnya.

## Aturan keputusan (dikunci)

- **R1, kunci identik (semua varian).**
  - BOLEH menulis "kunci yang dihasilkan tetap identik di bawah salah-model" bila setiap sesi berkunci di setiap varian punya K_A = K_B.
  - Syarat tambahan: jumlah sesi dengan tag akhir lolos tetapi label beda = 0.
- **R2, jumlah kunci (per varian).**
  - BOLEH menulis "TREK tahan terhadap <varian>" bila sesi berkunci ≥ 16/20. Ambang 16 adalah 80% dari V0, yang diharapkan 20/20.
  - Bila < 16, ditulis sebagai penurunan di 3.4 dengan angka sebenarnya.
  - Median panjang kunci dilaporkan, tanpa ambang.
- **R3, Eve (per varian, per definisi, bukan maksimum enam).** Belajar dari uji 25, aturan memakai tiap definisi E1-E6 sendiri.
  - BOLEH menulis "Eve tidak lebih baik dari tebakan" bila tidak satu pun kesesuaian bit gabungan per definisi melebihi 0.5 + 3 x 0.5 / sqrt(bit). Ini satu sisi, karena hanya Eve yang lebih baik yang relevan.
  - Ada 36 perbandingan. Peluang satu alarm palsu di bawah nol kira-kira 36 x 0.00135 = 0.05; ini dicatat.
  - Dilaporkan juga jumlah sesi di mana Eve mendapat plane persis.
- **Deskriptif, tanpa keputusan:** empat uji NIST (sama dengan uji 25) pada gabungan K_A per varian.
- **Cek silang:** V0 harus sama per sesi dengan uji 25 (status dan panjang). Bila beda, uji ini dihentikan dan bug dicari dulu.

## Batas yang sudah diketahui

- **Struktur tetap Gaussian.** Salah-model hanya pada distribusi inovasi, rhat, dan resolusi. Struktur tren + AR(1) tetap sama.
- **Eve sintetis tetap tidak tahu residu,** karena konstruksinya sama dengan uji 19.
- **Sertifikat entropi (hv_soft) memakai model Gaussian bersyarat pada korelasi Eve.** Untuk korelasi yang sama, Gaussian memberi entropi bersyarat maksimum. Karena itu, pada data non-Gaussian sertifikat bisa optimistis terhadap Eve nonlinear. Uji ini tidak menguji Eve nonlinear; batas ini ditulis di 3.4.
- Tidak mengubah hasil lapangan (nol kunci).
