# Interpretasi uji 25: pembangkitan kunci end-to-end TREK (sintetis)

## Keputusan terkunci (PRAREG.md)

- **K1: BOLEH.**
  - Di sel r 0.98, n 400, 20 dari 20 sesi lolos tag akhir dan menghasilkan K_A = K_B bit per bit; median panjang 359 bit.
  - Di sel 0.96/400 dan 0.98/200, 12/12 dan 13/13 sesi berkunci identik, dan sisanya ABORT.
- **K1b: 0.** Tidak ada sesi dengan tag lolos tetapi label beda, di 60 sesi.
- **K2: TIDAK BOLEH.** Kesesuaian bit Eve gabungan 0.5355 berada di luar pita 0.5 ± 0.0172. Aturan ini memakai maksimum atas enam definisi per sesi.
- **K3: BOLEH.** Keempat uji NIST lolos (p 0.30-0.92) pada 7612 bit.
- **Cek silang:** ℓ identik dengan uji 19 di 60/60 sesi, sehingga pencarian laju berbasis tag memberi laju yang sama dengan genie.

## Post hoc (dilabeli di naskah)

- Tiap definisi sendiri: 0.497-0.514, semua di dalam pita.
- Maksimum dari enam kunci acak per sesi memberi median 0.532 (p = 0.196 untuk 0.5355). Kelebihan berasal dari seleksi, bukan dari dekoder Eve.
- Eve tidak pernah mendapatkan satu plane pun secara persis.
- Desain aturan K2 keliru (pita satu tebakan dipakai untuk maksimum enam). Ditulis terbuka di Methods 2.5 dan Results 3.2.

## Arti untuk naskah

- **Boleh ditulis:** TREK menghasilkan kunci nyata yang identik dan lolos uji keacakan dasar saat kanal memenuhi syarat (r residu sekitar 0.98, n 400).
- **Tidak boleh ditulis:** "lolos uji Eve" sebagai keputusan pra-registrasi. Yang boleh adalah fakta per definisi dan analisis seleksi, berlabel post hoc.
- Hasil lapangan tidak berubah: nol kunci.
