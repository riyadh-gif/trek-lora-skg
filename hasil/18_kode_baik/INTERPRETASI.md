# Interpretasi uji 18: kode lebih baik dan akumulasi lebih panjang (HQ)

## Keputusan terkunci (PRAREG.md)

- **K1 (kunci positif, kode nyata, E1): TIDAK BOLEH.** P = 0 di semua varian dan semua K sampai 160 pertemuan (sekitar 246 menit kontak).
- **K2 (E-max): TIDAK BOLEH.**
- **K3 (kode optimal, perkiraan normal): K terkecil 80, untuk E1 maupun E-max.** Median l_NA pada K = 80: 361 bit (E1) dan 131 bit (E-max). Ini sekitar 122 menit kontak pada sesi HQ.
- **Gain kode:** median f u13 1,120-1,124; reg3+ 1,120-1,123; irr 1,112-1,115. Kode irreguler hanya menurunkan f sekitar 0,01, dan f tidak membaik dengan panjang blok.

## Diagnosis [post hoc, K = 80, dua urutan]

| Plane | Kebocoran ideal per bit | Nyata per bit (irr) | f_plane |
|---|---|---|---|
| 0 (MSB) | 0,775 | 0,900 | 1,16 |
| 1 | 0,863 | 0,96-0,98 | 1,11-1,14 |
| 2 (LSB) | 0,952 | 1,000 (dikirim utuh) | 1,05 |

- Yang dibutuhkan: f* sekitar 1,047 (E1, K = 80). Yang dicapai: 1,10-1,11.
- Penyebabnya, Bob hanya tahu sedikit per bit (kebocoran ideal 0,78-0,95 per bit), sehingga setiap plane harus dikode pada laju kode rendah (0,05-0,22) dengan efisiensi hampir sempurna. Masalah ini setara dengan rekonsiliasi CV-QKD. Kode yang mencapai efisiensi 1,02-1,05 pada laju serendah itu (misalnya LDPC multi-edge-type) biasanya butuh panjang blok 10^5-10^6. Di sini panjang bloknya sekitar 3.700.

## Arti untuk naskah

- **Boleh ditulis (hasil kelayakan, bukan kunci nyata):** dengan entropi bersyarat-Eve, kunci 128 bit tersertifikasi dapat dicapai oleh kode mendekati optimal setelah sekitar 80 pertemuan HQ (sekitar 2 jam kontak), termasuk terhadap Eve konservatif (E-max).
- **Wajib ditulis bersamaan:** LDPC praktis yang diuji (reguler dan irreguler, BP 300 iterasi, laju dipilih secara optimistis) mencapai f sekitar 1,11, sedangkan yang dibutuhkan sekitar 1,05. Kunci nyata belum dihasilkan.
- **Tidak boleh:** menyebut metode usulan "menghasilkan kunci".

## Jalan ke kunci nyata (saran, bukan hasil)

1. Kode rekonsiliasi laju rendah kelas CV-QKD (LDPC multi-edge-type, polar dengan SCL), dengan blok jauh lebih panjang. Ini butuh ratusan sampai ribuan pertemuan.
2. Menaikkan resiprositas per sampel. Satu paket LoRa SF7 BW 125 kHz butuh 56,6 ms di udara, lebih lama dari coherence time. Konfigurasi dengan time on air lebih pendek (misalnya BW 500 kHz, sekitar 14 ms) berpotensi membuat fading skala kecil ikut resiprokal. Ini butuh pengukuran baru.

## Keterbatasan

- NA adalah perkiraan orde kedua.
- Bisection optimistis.
- Distribusi derajat irreguler tidak dioptimasi.
- Pertemuan dianggap independen, diambil dengan pengembalian dari 4 sesi HQ.
