# Interpretasi uji 16: robustness T4 terhadap definisi Eve

## Keputusan terkunci (PRAREG.md)

- **T4-robust: BOLEH.** Pada ALL22, setiap desain residu punya H per pasangan lebih tinggi dari setiap desain penghalus. Ini berlaku di semua definisi Eve tren (E1-E6), di E-max, dan di Eve terukur (EVE6).
- **T4-SG11: BOLEH.** SG11-res tertinggi di semua definisi. Rentangnya 2,49 (E-max) sampai 2,63 bit per pasangan. Desain lain paling tinggi 1,02 (DCT-HP di E5).
- **T3-robust: dipertahankan.** PROP-ideal di HQ punya n* berhingga di semua definisi. Rentangnya 1106 sampai 1916 pasangan; E-max 1916 (sekitar 64 menit kontak pada 2 s).

## Arti untuk naskah

- Kekhawatiran sirkularitas (Eve SG11 vs residu SG11) tidak terbukti. Keunggulan SG11-res bertahan walau Eve memakai estimator tren lain, atau memilih estimator terbaik per sesi.
- Penghalus tetap hampir nol di semua definisi: SG95 0,020-0,053 dan KAL-smooth 0,001-0,020 bit per pasangan, termasuk terhadap Eve terukur.
- Angka anggaran yang dipakai di naskah adalah yang konservatif: E-max, sekitar 1900 pasangan, dengan dekoder ideal dan hanya untuk sesi HQ.

## Keterbatasan

Model Gaussian; regresi dua regresor pada sesi pendek; Eve terukur hanya 6 sesi.

## Koreksi setelah uji 17 (13 Des 2026)

Robustness SG11-res di atas hanya berlaku untuk Eve berupa regresi linear sesaat pada tren (model ESC v1). Uji 17 menunjukkan Eve yang menerapkan preprocessing yang sama pada tren SG7 atau tren Kalman menebak label SG11-res setara atau lebih baik dari Bob. Klaim "SG11-res tertinggi di semua definisi Eve" dibatasi menjadi: tertinggi terhadap Eve tren lambat (pengetahuan lebih kasar dari jendela detrender). Klaim residu > penghalus tidak berubah.
