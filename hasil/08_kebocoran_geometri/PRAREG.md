# Pra-registrasi: pengurangan kebocoran Eve geometri (komponen 5 versi baru) (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

## Pertanyaan

Komponen 5: R_net = I(Q; Y_B) - I(Q; Y_G), dengan r_G dari fit geometri keluarga terkaya (papasan tunggal + ganda, fit tergrid seperti uji 07) pada rata-rata RSSI Alice dan Bob. Apakah r_G selalu >= kebocoran sebenarnya (aman), dan berapa laju yang hilang bila tidak ada kebocoran (biaya)?

## Data sintetis dengan ground truth

A = T + S + e_A, B = T + S + e_B. S: AR(1) rho 0,3, simpangan 4 dB (keacakan bersama, tidak bisa ditebak). e: iid 2 dB. T: tren geometri yang diketahui Eve ideal. n dalam {19, 28, 35, 84}; 200 sesi per sel; residu Savitzky-Golay orde 2 jendela 11.

| Kondisi | T |
|---|---|
| H0 | konstan (tidak ada kebocoran) |
| H1a | papasan tunggal g = 4, s = 0,5 sampel, t0 seragam di 50% tengah (puncak sekitar 30 dB dalam 3 sampel, mirip N) |
| H1b | papasan tunggal g = 4, s = 1,0 |
| H2 | papasan ganda: dua suku g = 3, s = 0,7, t0 di 30% dan 70% n (+ jitter seragam +/- 0,05 n) |
| H3 | di luar keluarga: tonjolan Gaussian 25 dB, lebar sigma 1,5 sampel, t0 seperti H1a |

- **Kebocoran sebenarnya**: r_true = maks atas target {A, B} dari |korelasi(residu T, residu target)| (Eve oracle yang tahu T persis).
- **Estimasi**: r_G = maks atas target {A, B} dan keluarga {tunggal, ganda} dari |korelasi(residu kurva fit, residu target)|.
- Laju (model Gaussian, soft 3 bit, estimasi titik): R_B = I3(r_AB); R_net_true = R_B - I3(r_true); R_net_est = R_B - I3(r_G).

## Validitas kondisi (dicek sebelum keputusan)

Kondisi bocor (H1a, H1b, H2, H3) pada suatu n hanya dipakai jika median r_true >= 0,4. Jika tidak, sel itu dinyatakan **tidak valid** dan tidak ikut keputusan.

## Aturan keputusan (dikunci)

- **Aman dalam keluarga**: di setiap sel valid H1a, H1b, H2, proporsi sesi dengan r_G >= r_true - 0,05 adalah >= 0,90.
- **Biaya wajar**: di H0, median R_net_est / R_B >= 0,7 untuk n >= 28.
- Keputusan: **KOMPONEN 5 VALID** jika aman dalam keluarga dan biaya wajar; **TIDAK AMAN** jika tidak aman dalam keluarga; **AMAN TAPI MAHAL** jika aman tetapi biaya tidak wajar.
- **H3 (di luar keluarga)** dilaporkan dengan kriteria yang sama: proporsi >= 0,90 berarti aman di luar keluarga; jika tidak, dicatat sebagai **tidak aman di luar keluarga** (batasan yang harus ditulis di paper). H3 tidak mengubah keputusan utama.

## Catatan

- I(Q; Y_B) - I(Q; Y_E) adalah laju orde pertama, bukan batas yang terbukti untuk semua Eve.
- Interpretasi setelah hasil keluar ditulis di `INTERPRETASI.md` dan diberi label post hoc.
