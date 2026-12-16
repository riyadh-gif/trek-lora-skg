# Interpretasi uji 21: validasi eksternal RSSignal-LoRa

## Keputusan terkunci

- **Z1: TIDAK BOLEH.** 0/5 sesi memberi kunci (E1 maupun E-max). l berkisar -168 sampai -415 bit per sesi (n sekitar 500).
- **Z2: KONSISTEN.** Semua 5 sesi berada di luar frontier uji 19, dan semua memberi l < 128.
- **Z3:** seleksi ekskursi tidak membantu (0/5 di semua akuntansi).

## Temuan utama

- **r residu SG11 hampir nol di kelima sesi (-0,07 sampai 0,15).** Padahal r mentah di sesi bergerak tinggi (lenta 0,86, rapida 0,76).
- Polanya sama dengan data V2V/V2I kita: resiprositas hidup di tren lambat, sedangkan komponen cepat hampir tidak resiprokal. Sekarang pola ini terlihat di **dua dataset independen** dengan perangkat dan lingkungan berbeda.
- f kode sekitar 1,00, karena Bob praktis tidak tahu apa-apa, sehingga setiap plane dikirim utuh.

## Untuk naskah

- Validasi eksternal mendukung C3: pembatasnya fisik dan umum untuk RSSI LoRa, bukan khas kampanye pengukuran kita.
- Peta wilayah operasi uji 19 memprediksi dengan benar bahwa tidak ada kunci (konsistensi 5/5, walau semua prediksinya negatif).

## Keterbatasan

- Bukan kendaraan.
- Interval probing, SF, dan BW tidak diketahui.
- Label mobilitas di README kemungkinan tertukar.
- Tidak ada Eve terukur.
- Hanya 5 sesi.
