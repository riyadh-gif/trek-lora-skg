# Pra-registrasi: ceiling dan n* (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

## Pertanyaan

1. Apakah ada ruang untuk algoritma yang lebih baik dari kuantisasi 1 bit, atau batas teoretisnya pun sudah nol?
2. Berapa jumlah sampel n* yang dibutuhkan agar kunci tersertifikasi positif?

## Kelas Eve dan detrender

Setiap detrender D mendefinisikan kelas Eve E_D yang tahu persis komponen yang dibuang D. Karena kelas Eve berbeda antar detrender, ceiling TIDAK dipilih dengan LOSO lintas detrender. Dua detrender dikunci sejak awal:

- **Eve lemah:** polinomial derajat 1 (Eve tahu tren linear waktu).
- **Eve kuat (utama):** Savitzky-Golay orde 2 jendela 11 (Eve tahu semua variasi lebih lambat dari sekitar 22 s).

Ke-20 konfigurasi lain dilaporkan deskriptif saja.

## Metrik per sesi (22 sesi, 2 s)

- r = korelasi residu Alice-Bob; rho_A, rho_B = autokorelasi lag 1 residu masing-masing.
- n_eff = n (1 - rho_A rho_B) / (1 + rho_A rho_B), dipotong ke [3, n] (koreksi Bartlett; autokorelasi negatif tidak menambah n_eff).
- Batas bawah r satu sisi 99% (Fisher z dengan n_eff): r_lo = tanh(atanh(r) - 2,326 / sqrt(n_eff - 3)); r_lo <= 0 berarti 0.
- Ceiling per sampel (Gaussian): I_lo = -0,5 log2(1 - r_lo^2). Ini batas atas informasi bersama untuk algoritma apa pun pada residu, di bawah E_D, tanpa memperhitungkan pengetahuan Eve di luar E_D.
- Ceiling total: C_tot = n_eff I_lo - 40 (2 log2(1/eps), eps = 2^-20).
- Skema 1 bit (pembanding): M_tot = n (Hmin - leak(KDR titik)) - 40, Hmin dari AR(1) Gaussian, leak dari `common.py`.
- n*_ceil: n terkecil dengan (n_eff/n) n I_lo(n) >= 40, dengan r dan rasio n_eff/n tetap.
- n*_1bit: n terkecil dengan n (Hmin - leak(CP99(round(KDR n), n))) >= 40; tak hingga jika Hmin <= h(KDR titik).
- Pencarian n sampai 10^6; di atas itu dicatat tak hingga.
- Konversi: waktu = n* x 2 s; jarak = waktu x kecepatan sesi.

## Aturan keputusan (dikunci, berdasarkan Eve kuat)

1. **Positif dalam sesi:** >= 1 sesi dengan C_tot > 0. Algoritma yang mendekati ceiling bisa menghasilkan kunci tersertifikasi pada data yang ada.
2. Jika tidak: **positif dengan sesi lebih panjang** jika median n*_ceil <= 10 x median n sesi (sekitar 340 sampel).
3. Jika tidak: **mustahil praktis** pada rezim ini.

Rasio median ceiling per sampel terhadap margin 1 bit per sampel dilaporkan sebagai ukuran ruang untuk algoritma baru (deskriptif).

## Catatan

- Ceiling Gaussian mengabaikan ketergantungan temporal di luar koreksi n_eff dan tidak memodelkan Eve terukur; ini batas atas orde pertama, bukan sertifikat.
- Interpretasi setelah hasil keluar ditulis terpisah dan diberi label post hoc.
