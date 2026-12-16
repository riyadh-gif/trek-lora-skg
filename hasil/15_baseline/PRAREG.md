# Pra-registrasi: Gerbang 2, perbandingan dengan baseline (ditulis 13 Des 2026, sebelum script ditulis dan dijalankan)

## Tujuan

Mengetahui apa yang boleh ditonjolkan di naskah RESTI. Semua desain dinilai dengan data, pool, dan aturan hitung yang sama. Keputusan "boleh ditonjolkan" dikunci di bawah sebelum hasil terlihat.

## Algoritma usulan yang dibekukan (Gerbang 1)

PROP, untuk setiap sesi:

1. Residu Savitzky-Golay orde 2, jendela 11, di Alice dan Bob.
2. Label m = 3 bit equiprobable (peringkat per sesi).
3. Rekonsiliasi: LDPC sindrom nyata, multistage MSB dulu, grid laju 50, bisection (fungsi uji 13 tanpa perubahan).
4. rhat untuk LLR Bob = median r_AB sesi lain di pool yang sama (LOSO), dipotong ke [0,05; 0,99].
5. Akumulasi: residu semua sesi pool digabung, satu rekonsiliasi, satu PA.
6. Neraca ESC v1 (di bawah), lalu keluaran l, atau ABORT jika l < 128.

Setelah PRAREG ini, tidak ada parameter PROP yang diubah.

## Neraca ESC v1 (dipakai untuk semua desain)

- **Eve tren** mengamati tren SG(2,11) dari RSSI mentah Alice dan Bob (dua regresor).
- Untuk deret p_A yang dikuantisasi oleh desain mana pun:
  - R = korelasi berganda OLS p_A terhadap kedua tren.
  - R_up = batas atas 99% (Fisher, n_eff dari autokorelasi p_A dan prediksi), seperti uji 14.
  - n_eff,AB = n (1 - rho_A rho_B) / (1 + rho_A rho_B), dari deret p_A dan p_B.
- **Entropi H** = n_eff,AB x H_m(R_up) x (fraksi sampel yang dipakai). H_m adalah entropi bersyarat label m bit equiprobable (model Gaussian), dibatasi maksimum m bit per label.
  - Untuk kuantizer yang tidak equiprobable, nilai ini terlalu tinggi, jadi menguntungkan baseline.
- **Kebocoran** = semua pesan publik desain itu dengan panjang aslinya, termasuk blok yang gagal.
- **Batas ukuran** (seperti Eq. (14) [8]): l_size = bit tersepakati - kebocoran - biaya tetap. Ini batas atas untuk sumber apa pun.
- **l_ESC** = H (bagian tersepakati) - kebocoran - biaya tetap.
- **Biaya tetap:** PROP: fixed(3) uji 13 (sekitar 84 bit). Baseline BCH: tag 16 + 1 bit keputusan + 40 = 57 bit.
- **Surplus per pasangan** s = (H - kebocoran variabel) / n. Anggaran n* = ceil((128 + biaya tetap) / s) jika s > 0; selain itu tidak berhingga.

## Desain

### Bagian A: pipeline lengkap

| Kode | Desain | Sumber parameter | Penyimpangan |
|---|---|---|---|
| PROP | Algoritma beku di atas | Gerbang 1 | - |
| PROP-ideal | PROP dengan kebocoran information spectrum (dekoder ideal) | - | Pembanding, bukan kode nyata |
| LISK-a0, LISK-a25 | LoRa-LiSK: SG(orde 5, frame 9), 4 level equiprobable, guard band rasio alpha = 0 dan 0,25 (sampel terdekat ambang dibuang di masing-masing pihak, indeks dibuang diumumkan dan dibebankan), BCH(255,63), 128 sampel per kunci | Junejo dkk.; [8] Sec. 4.4 | Kuantizer equiprobable; decoder bounded-distance (blok lolos jika galat <= t = 30; miskoreksi diabaikan, menguntungkan baseline); alpha tetap dua nilai karena paper menyapu alpha; dijalankan hanya pada pool (sesi < 128) |
| LISK-ideal | LISK-a0 dengan kebocoran ideal keras N h2(KDR) | - | Pembanding |
| [8] | Angka terbitan [8] Tabel 12-14 (22 sesi yang sama) | [8] | Tidak diimplementasi ulang |

### Bagian B: preprocessing diganti, hilir PROP tetap

Rekonsiliasi dan neraca sama dengan PROP; hanya preprocessing yang diganti:

| Kode | Preprocessing | Jenis |
|---|---|---|
| mentah | rata-rata dibuang | tanpa filter |
| SG95 | SG(5,9), LoRa-LiSK | penghalus |
| KAL-smooth | Kalman skalar F = H = 1, Q = 0,01, R = 1 (asumsi [8]) | penghalus |
| KAL-detrend | residu local-level Kalman (Kalman 2023), q = 0,01 | residu |
| DCT-HP | high-pass DCT-II, z dipilih Bob (Yang 2022 Algoritma 1, z <= 10, z diumumkan 4 bit per sesi) | residu |
| SG11-res | PROP | residu |

## Pool

- **ALL22:** primer.
- **TANPA_GEOM:** tanpa N, O, J, H.
- **HQ:** TANPA_GEOM dengan r >= 0,7.

Sesi digabung dalam urutan A sampai V. **D0:** PROP per sesi pada ALL22 (rhat LOSO dari 21 sesi lain).

## Metrik yang dilaporkan per desain x pool

- n pasangan; bit terkuantisasi; KDR pra-rekonsiliasi.
- Fraksi bit tersepakati; fraksi bit-plane atau blok yang dikompresi (bukan dikirim utuh atau gagal).
- Kebocoran; kebocoran per bit tersepakati; KGR bit tersepakati per detik (2 s x jumlah ronde).
- l_size, l_ESC, s, n*.
- PROP: juga f = kebocoran nyata / ideal.

## Aturan "boleh ditonjolkan" (dikunci)

- **T1, batas ukuran.** "PROP adalah pipeline dengan kode nyata pertama pada 22 sesi ini yang batas ukurannya positif" boleh jika l_size(PROP, ALL22) > 0.
  - Pembanding: [8] negatif di semua 22 sesi, dan pool -47,0 bit dengan BCH(31,6).
  - Jika l_size(PROP, ALL22) <= 0 tetapi > -47,0, yang boleh ditulis hanya "defisit lebih kecil dari [8]".
- **T2, kebocoran per bit tersepakati.** "Lebih hemat dari [8]" boleh jika PROP (ALL22) < 2,32 (1.836 / 792, [8] Tabel 12). Wajib disertai fraksi plane yang dikompresi.
- **T3, kunci tersertifikasi.** "Kunci positif terhadap Eve tren" hanya jika ada desain atau pool dengan l_ESC >= 128 dengan kode nyata. Jika hanya PROP-ideal yang punya n* berhingga, yang boleh ditulis adalah "anggaran berhingga hanya dengan dekoder ideal", disertai f yang dibutuhkan.
- **T4, preprocessing.** "Detrending (residu) lebih baik dari penghalusan di bawah Eve tren" boleh jika H per pasangan (ALL22) setiap desain residu > setiap desain penghalus di Bagian B. Desain "mentah" dilaporkan, tetapi tidak masuk perbandingan.
- **T5, LoRa-LiSK.** Dilaporkan l_size dan l_ESC LISK per pool, dan apakah LISK punya n* berhingga (dengan BCH dan dengan kode ideal keras).
- **Larangan:**
  - Tidak ada klaim keamanan dari KDR, korelasi, atau KGR saja.
  - Nol kunci terhadap Eve tren tidak boleh disembunyikan; ia masuk naskah sebagai keterbatasan atau syarat.

## Self-check di script

- R satu regresor = |Pearson|.
- H_m(0) = m.
- Fungsi uji 13 mereproduksi [1712, 1902, 1902].
- Decoder bounded-distance: blok dengan galat t lolos, galat t + 1 gagal.
- Label Gray 2 bit benar.

## Keterbatasan yang ditulis

- Model Gaussian untuk H.
- Eve tren adalah genie (tahu tren mentah).
- LISK diadaptasi (kuantizer, decoder, alpha).
- Angka [8] dikutip, tidak direproduksi.
- Pool digabung dalam satu urutan (bukan resampling seperti uji 10-13).
- Kurniawan 2025 dan Chen 2023 tidak dijalankan (sudah dibandingkan di [8]).
