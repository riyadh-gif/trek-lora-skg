# Pra-registrasi: n* dengan penalti panjang blok hingga dan peta sweet spot (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

## Pertanyaan

1. Uji soft information (`hasil/04_soft_info`) memakai laju asimtotik. Apakah keunggulan soft 3 bit atas hard 1 bit bertahan setelah penalti panjang blok hingga untuk n puluhan sampai ratusan?
2. Di daerah mana (resiprositas residu r, jumlah sampel n, waktu kontak) skema soft bisa menghasilkan kunci tersertifikasi tetapi hard 1 bit tidak (sweet spot)?

## Model

Kerangka sama dengan uji 03-04: residu standar, Gaussian bivariat dengan korelasi r, dievaluasi pada r_lo (batas bawah 99% Fisher z dengan n_eff), detrender Savitzky-Golay 11 (Eve kuat, utama) dan polinomial 1 (Eve lemah).

Panjang kunci (pendekatan normal orde kedua, rekonsiliasi Slepian-Wolf):

ell(n) = n_eff (m - H) - sqrt(n_eff V) z_rec - 40

- H = H(Q | Y_B), V = varians dari -log2 P(Q | Y_B) (varentropi bersyarat), keduanya per sampel.
- Soft m bit (m = 1, 2, 3): Alice 2^m bin equiprobable, Bob residu kontinu. Entropi Q per sampel = m tepat (bin equiprobable).
- Hard 1 bit: kanal biner simetris, p = arccos(r)/pi, H = h(p), V = p(1-p) log2((1-p)/p)^2.
- z_rec = kuantil normal baku untuk eps_rec = 2^-20; overhead amplifikasi privasi 40 bit (eps = 2^-20).
- n* = n terkecil dengan ell(n) >= 0 (pencarian sampai 10^6).

## Aturan keputusan (dikunci, Eve kuat, median per sesi)

- **Soft bertahan pada panjang hingga**: median n*_hard / n*_soft3 >= 1,5.
- **Keunggulan soft hilang**: median n*_hard / n*_soft3 < 1,2.
- Selain itu: **tidak konklusif**.

## Peta sweet spot (deskriptif, aturan definisi dikunci)

- Kurva n*(r) untuk hard 1 bit dan soft 3 bit dengan n_eff = n, r dari 0,30 sampai 0,95; dikonversi ke waktu kontak pada interval 2 s.
- Sesi termasuk **sweet spot** jika n*_soft3 <= 10 n (sesi 10 kali lebih panjang cukup) dan n*_hard > 10 n.
- Sesi **cukup untuk keduanya** jika n*_hard <= 10 n; **tidak layak** jika n*_soft3 > 10 n.

## Catatan

- Pendekatan normal orde kedua tidak tepat untuk n sangat kecil; dipakai sebagai ukuran penalti, bukan jaminan kode nyata.
- Interpretasi setelah hasil keluar ditulis di `INTERPRETASI.md` dan diberi label post hoc.
