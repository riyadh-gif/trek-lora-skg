# Interpretasi uji 26

## Keputusan terkunci

- **R1 BOLEH.** Kunci identik di semua varian, dan tag lolos dengan label beda: 0.
- **R2 BOLEH di keenam varian.** Semua 20/20 sesi berkunci.
- **R3 BOLEH.** Tidak ada definisi Eve di atas pita satu sisi.
- **Cek silang:** V0 sama dengan uji 25.

## Arti

- Keberatan "lingkaran" (data Gaussian dan dekoder Gaussian) tidak berlaku untuk tiga jenis salah-model yang diuji:
  - ekor tebal;
  - rhat meleset ±0.02;
  - resolusi 1 dBm;
  - ditambah gabungan ketiganya.
- **Panjang kunci berubah, tapi kunci tetap ada.**
  - T4 lebih panjang (392). Ekor tebal membuat dekoder Gaussian lebih jarang salah di ekor.
  - W terpendek (308), karena rhat yang rendah membuat Alice mengirim sindrom lebih panjang.

## Yang tidak dijawab

- **r residu sekitar 0.98 belum terbukti tercapai pada LoRa nyata.** Data lapangan kita maksimal 0.87, eksternal ≤ 0.15. Pencarian literatur 14 Des (Semantic Scholar, 16 hasil) tidak menemukan pengukuran LoRa RSSI yang melaporkan korelasi residu setinggi itu. Ini wajib ditulis di 3.4.
- **Eve sintetis tetap tidak tahu residu,** karena konstruksinya.
- **Sertifikat memakai model Gaussian.** Pada data non-Gaussian, sertifikat bisa optimistis terhadap Eve nonlinear. Eve yang diuji di sini tetap linear.
