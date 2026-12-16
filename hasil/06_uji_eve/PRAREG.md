# Pra-registrasi: uji Eve pada sesi sweet spot (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

## Pertanyaan

Apakah resiprositas residu tinggi pada sesi sweet spot (N, C) adalah keacakan bersama yang tidak bisa ditebak Eve, atau sisa tren jarak/geometri yang bisa diprediksi Eve?

## Data

6 sesi dengan Eve sejajar per round: B, C, D, L, M, N. Primer: N (V2V berlawanan arah, r residu 0,84) dan C (V2I belok, 0,72). Pembanding: B, D, L, M. Baris dipakai hanya jika keempat RSSI (Alice, Bob, Eve-dari-Alice, Eve-dari-Bob) tidak nol.

Semua pihak, termasuk Eve, memakai detrender yang sama: Savitzky-Golay orde 2 jendela 11 (Eve tahu algoritmanya).

## Dua Eve

1. **Eve terukur.** Kandidat pengamatan Eve: residu eve_rssi_of_alice, residu eve_rssi_of_bob, dan rata-rata keduanya (3 kandidat). Target: residu Alice dan residu Bob (2 target). r_E = maksimum |korelasi| di 6 kombinasi (menguntungkan Eve).
2. **Eve geometri oracle (batas atas).** Eve tahu bentuk tren jarak: model papasan RSSI(t) = P0 - 10 g log10(sqrt((t - t0)^2 + s^2)), dicocokkan (4 parameter, beberapa titik awal t0) ke rata-rata RSSI mentah Alice dan Bob. Ini oracle karena memakai data pihak sah. r_G = maksimum |korelasi| antara residu Savitzky-Golay 11 dari kurva model dan residu Alice atau Bob.

Null acak: persentil 95% dari maksimum |r| di 6 kombinasi jika deret Eve diacak (2000 permutasi), per sesi.

## Laju kunci

Model Gaussian, soft 3 bit (Alice 8 bin equiprobable): R_B = I(Q_A; Y_B) pada r_AB; R_E = I(Q_A; Y_E) pada r_Eve = max(r_E, r_G). Laju bersih orde pertama R_net = R_B - R_E (estimasi titik).

## Aturan keputusan (dikunci, berdasarkan N dan C)

- **Sweet spot nyata**: untuk N dan C sekaligus, r_E <= 0,5 DAN r_G <= 0,5 DAN R_net >= 0,5 R_B.
- **Sweet spot ilusi**: untuk N atau C, max(r_E, r_G) >= r_AB - 0,1 ATAU R_net <= 0,2 R_B.
- Selain itu: **sebagian** (laporkan per sesi dan per Eve mana yang membatasi).

## Catatan

- Eve terukur adalah satu posisi diam; Eve lain bisa lebih baik. Eve geometri oracle dicocokkan pada data sah, jadi cenderung melebih-lebihkan kemampuan Eve.
- Interpretasi setelah hasil keluar ditulis di `INTERPRETASI.md` dan diberi label post hoc.
