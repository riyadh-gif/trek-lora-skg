# Interpretasi uji 17: KDR Eve tanpa model entropi

## Keputusan terkunci (PRAREG.md)

- **T6a: BOLEH.** Dengan penghalus, Eve-filter (E-max) justru lebih baik dari Bob. ALL22: SG95 0,146 vs Bob 0,261; KAL-smooth 0,069 vs 0,139.
- **T6b: BOLEH.** KDR Eve-OLS SG11-res = 0,439.
- **T6c: grafik dipakai**, dengan catatan di bawah.
- **T7: BOLEH.** Residu > penghalus (H ESC, E1) di 20 dari 22 sesi; gagal di H dan N, dua sesi papasan yang sudah ditandai Eve geometri (uji 06).
- **Cek LoRa-LiSK: LOLOS.** KDR turun saat alpha naik (0,184 / 0,159 / 0,110 / 0,049), sama dengan arah Gbr. 6 Junejo dkk.

## Temuan yang harus dilaporkan [post hoc, diagnosis per definisi Eve]

KDR Eve-filter per definisi tren, ALL22 (acak sekitar 0,50):

| Preprocessing | Bob | E1 SG11 | E2 SG7 | E3 SG15 | E4 MA9 | E5 Kalman | E6 poly2 |
|---|---|---|---|---|---|---|---|
| SG95 | 0,261 | 0,208 | 0,154 | 0,233 | 0,251 | 0,409 | 0,314 |
| KAL-smooth | 0,139 | 0,092 | 0,077 | 0,118 | 0,129 | 0,304 | 0,215 |
| SG11-res | 0,428 | 0,521 | 0,423 | 0,511 | 0,560 | 0,379 | 0,489 |

1. **Terhadap Eve yang hanya tahu tren lambat (E1, E3, E4, E6):** label SG11-res tidak bisa ditebak Eve (0,49-0,56, setara acak). Label penghalus ditebak Eve sebaik atau lebih baik dari Bob pada E1-E4.
2. **Terhadap Eve yang tahu komponen lebih cepat (E2 SG7, E5 tracker Kalman):** keunggulan SG11-res hilang. Eve setara dengan Bob (0,423) atau lebih baik (0,379). Ini sesuai model ancaman: SG11-res hanya aman jika pengetahuan Eve lebih kasar dari jendela detrender (sekitar 22 s). Batas ini wajib ditulis di naskah.
3. **Kelemahan ESC v1:** Eve di ESC adalah regresi linear sesaat pada dua deret tren. Model ini tidak menangkap Eve yang menerapkan filter (kombinasi beberapa lag) pada tren. Akibatnya, robustness uji 16 untuk SG11-res hanya berlaku di dalam model Eve linear sesaat. Klaim T4 "residu > penghalus" tetap didukung tanpa model terhadap Eve tren lambat.

## Arti untuk naskah

- **Gambar utama:** KDR Bob vs KDR Eve per preprocessing, untuk Eve tren lambat (E1). Panel kedua menampilkan Eve yang lebih kuat (E2, E5) sebagai batas. Pemilihan E1 untuk panel utama bersifat post hoc dan harus disebut, karena aturan terkunci memakai E-max.
- **Klaim yang boleh:**
  - Filter penghalus membuat label bisa ditebak Eve yang hanya tahu tren lambat.
  - Detrending SG11 membuat tebakan Eve tersebut setara acak.
  - Jaminan ini hilang jika Eve tahu komponen yang lebih cepat dari jendela detrender.
- **Tidak boleh:** "SG11-res aman terhadap Eve tren apa pun".

## Keterbatasan

Eve-OLS fitting in-sample; E-max dan pemilihan seri Eve terukur memakai label Alice; Eve terukur 6 sesi; definisi "tren lambat" ditentukan setelah melihat hasil.
