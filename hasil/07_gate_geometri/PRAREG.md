# Pra-registrasi: gate geometri (komponen 5) (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

## Status kontaminasi

Uji Eve geometri papasan tunggal sudah dijalankan post hoc pada 22 sesi (`hasil/06_uji_eve/INTERPRETASI.md`). Uji ini hanya mengunci hal yang belum dilihat: (A) kalibrasi pada data sintetis dengan ground truth, (B) Eve geometri yang lebih kaya, (C) gate satu pihak. Konsistensi dengan hasil post hoc dilaporkan deskriptif, bukan sebagai bukti.

## Gate

- Residu: Savitzky-Golay orde 2 jendela 11 (sama dengan uji 03-06).
- Keluarga geometri: (1) papasan tunggal RSSI = a - 10 g log10(sqrt((t - t0)^2 + s^2)); (2) papasan ganda (jumlah dua suku papasan, masing-masing g >= 0). Fit dengan least squares tergrid: t0 dan s pada grid, a dan g linear; g papasan tunggal dibatasi [0,5; 8]. Grid papasan tunggal: 30 t0 x 15 s; papasan ganda: 12 t0 x 6 s, semua pasangan.
- Statistik: r_G = maks |korelasi| antara residu Savitzky-Golay 11 dari kurva hasil fit dan residu pihak yang diuji; untuk gate gabungan, r_G = maks atas kedua keluarga.
- Null: permutasi urutan waktu (199 permutasi), keluarga dan statistik yang sama. p = (1 + jumlah null >= teramati) / 200. **Abort jika p < 0,05.**
- Varian: **gabungan** (fit ke rata-rata RSSI Alice dan Bob, target residu Alice dan Bob) dan **satu pihak** (Alice saja: fit ke RSSI Alice, target residu Alice; sama untuk Bob).

## Bagian A: kalibrasi sintetis (keputusan D1)

Sesi sintetis, t = 1..n, n dalam {19, 28, 35, 84}. Komponen bersama AR(1) rho 0,3, simpangan 4 dB; noise tiap pihak iid 2 dB.
- H0a: tanpa tren. H0b: tren linear (-0,5 dB per sampel), terbuang sempurna oleh Savitzky-Golay orde 2.
- H1a dan H1b: tambah puncak papasan sempit (g = 2,5; s = 2 dan 3 sampel; t0 seragam di 50% tengah).
- 200 sesi per (n, kondisi), gate gabungan.

**D1, gate valid**: laju abort palsu <= 0,10 di H0a dan H0b untuk semua n, DAN daya (laju abort) >= 0,8 di H1a dan H1b untuk n >= 28. Jika abort palsu > 0,10 di salah satu sel: **tidak terkalibrasi**. Selain itu: **daya kurang**.

## Bagian B: Eve geometri kaya pada data nyata (keputusan D2)

Gate gabungan (tunggal + ganda) pada 22 sesi.

**D2**: sweet spot {C, P, R} **bertahan** jika ketiganya p >= 0,05. Sesi dengan p < 0,05 dikeluarkan dari sweet spot; jika semua keluar: **sweet spot gugur**.

## Bagian C: gate satu pihak (keputusan D3)

Pada 22 sesi: keputusan abort Alice saja dan Bob saja dibandingkan dengan gate gabungan.

**D3, satu pihak bisa dipakai**: keputusan Alice saja sama dengan gabungan di >= 20/22 sesi DAN keputusan Bob saja sama di >= 20/22 sesi. Selain itu: **tidak bisa dipakai** (gate butuh data kedua pihak).

## Catatan

- Fit tergrid berbeda dari curve_fit di uji 06; angka post hoc tidak akan sama persis.
- Interpretasi setelah hasil keluar ditulis di `INTERPRETASI.md` dan diberi label post hoc.
