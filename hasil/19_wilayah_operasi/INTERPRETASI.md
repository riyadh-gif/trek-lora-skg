# Interpretasi uji 19: wilayah operasi kunci positif dengan kode nyata

## Keputusan terkunci (PRAREG.md)

- **R1: BOLEH.** Dengan r residu 0,98 dan n = 400 (sekitar 13 menit kontak dalam satu pertemuan), 20 dari 20 sesi sintetis menghasilkan kunci 128 bit tersertifikasi dengan LDPC nyata. Median l = 360 bit (E1).
- **R2: BOLEH.** Hasil yang sama dengan E-max (median 356 bit).
- **R3: 0/22.** r residu tertinggi di lapangan adalah 0,87 (sesi P, n = 28). Tidak ada sesi lapangan di dalam wilayah R1.
- **Kalibrasi:** r residu terealisasi 0,81-0,99, dekat dengan r_e (tren bocor sedikit ke residu pada n kecil).

## Gambaran wilayah (P = fraksi sesi dengan l >= 128, E1)

| r residu | n = 100 | n = 200 | n = 400 |
|---|---|---|---|
| sekitar 0,83-0,87 | 0 | 0 | 0 |
| sekitar 0,92 | 0 | 0 | 0,05 (median l 5) |
| sekitar 0,96 | 0 | 0,10 (median 60) | 0,60 (median 151) |
| sekitar 0,98 | 0 (median 37) | 0,65 (median 152) | **1,00 (median 360)** |

## Arti untuk naskah

- **Hasil positif yang boleh ditulis:** metode usulan, dengan kode LDPC nyata dan sertifikat bersyarat-Eve, menghasilkan kunci 128 bit dalam satu pertemuan jika r residu sekitar 0,98 dan kontak sekitar 400 sampel. Median kunci sudah positif mulai r sekitar 0,96 dengan n = 400, atau r 0,98 dengan n = 200.
- **Kesenjangan dengan lapangan:** resiprositas residu terukur 0,3-0,87. Dibutuhkan sekitar 0,96-0,98. Penghambat fisiknya adalah time on air (56,6 ms) yang lebih lama dari coherence time.
- **Rekomendasi desain (proyeksi, bukan hasil uji ini):** konfigurasi dengan time on air lebih pendek dari coherence time, misalnya SF7 dengan BW 500 kHz (sekitar 14 ms). Konfigurasi itu berpotensi menaikkan resiprositas komponen cepat, dan perlu divalidasi dengan pengukuran baru.

## Catatan kejujuran [post hoc]

- Di beberapa sel, l dengan kode nyata lebih besar dari l batas NA. Penyebabnya, bisection memilih laju terkecil yang kebetulan berhasil pada realisasi itu (genie), sedangkan NA memakai peluang galat 10^-3. Angka kode nyata di sini optimistis kira-kira sebesar penalti NA. Klaim R1 tetap aman di sel r 0,98, n 400: median l_NA = 395 bit.
- f nyata tidak membaik pada r tinggi (1,10-1,19). Kunci muncul karena kebocoran per bit kecil, sehingga margin entropi besar, bukan karena kodenya lebih efisien.

## Keterbatasan

- Data sintetis: Gaussian AR(1) dengan tren random walk.
- Eve tren tidak tahu residu karena konstruksinya. Uji ini tidak menguji Eve geometri atau Eve yang tahu komponen cepat.
- rhat per kelas kualitas.
- Bisection optimistis.
- Proyeksi BW 500 kHz belum dihitung (coherence time, link budget), jadi bukan hasil.
