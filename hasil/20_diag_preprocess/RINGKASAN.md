# Diagnostik 20 [post hoc, tidak dipra-registrasi]: apakah preprocessing bisa menaikkan resiprositas?

Script: `algoritmabaru/eksperimen/diag_preprocess.py`. Output mentah: `run_log.txt`. Dataset hanya berisi RSSI integer (dBm), tanpa SNR.

## Hasil (median 22 sesi kecuali disebut lain)

| Perlakuan | r A-B |
|---|---|
| RSSI mentah | 0,90 (didominasi tren, yang diketahui Eve) |
| Residu SG11 (PROP) | 0,52 |
| Residu SG11, Spearman | 0,43 |
| Residu SG11 setelah buang outlier Hampel 3 MAD | 0,37 (turun) |
| Residu SG11, digeser 1 sampel (koreksi lag) | 0,09 (tidak ada lag tersembunyi) |
| Porsi derau kuantisasi 1 dB terhadap varians residu | sekitar 0,00-0,01 (dapat diabaikan) |

Korelasi A-B per pita frekuensi DCT (pooled 22 sesi, setelah buang tren linear):

| Pita (fraksi frekuensi) | r | Gaussian MI per koefisien (bit) |
|---|---|---|
| 0,0-0,2 (lambat, diketahui Eve tren) | 0,97 | sekitar 2,05 |
| 0,2-0,4 | 0,68 | sekitar 0,45 |
| 0,4-0,6 | 0,52 | sekitar 0,23 |
| 0,6-0,8 | 0,45 | sekitar 0,16 |
| 0,8-1,0 | 0,29 | sekitar 0,06 |

## Arti

1. **Resiprositas turun monoton dengan frekuensi.** Bagian yang sangat resiprokal adalah tren lambat, dan justru itu yang diketahui Eve. Komponen cepat (yang rahasia) memiliki derau tak resiprokal yang independen di tiap sisi.
2. **Filter lokal tidak bisa membuang derau yang independen di tiap sisi.** Ketidaksamaan pemrosesan data (data processing inequality) melarang I(A; B | E) naik akibat fungsi lokal. Preprocessing hanya bisa memilih pita: menghaluskan menaikkan r tetapi memindahkan informasi ke pita yang diketahui Eve (uji 15-17).
3. **Pembobotan pita optimal pun hampir tidak menambah apa-apa.** Rata-rata MI pita 0,2-1,0 sekitar 0,225 bit per koefisien, setara dengan residu campuran r 0,52 (sekitar 0,227 bit per sampel). Perkiraan kasar dari korelasi pooled.
4. **Membuang outlier menurunkan r.** Simpangan besar ternyata resiprokal (fading dalam yang dialami kedua sisi), jadi justru membawa informasi.
5. **Tidak ada lag tersembunyi** dan **resolusi 1 dB bukan pembatas.**

Kesimpulan: pembatasnya fisik (time on air 56,6 ms lebih lama dari coherence time, sehingga fading cepat tidak terukur sama di dua sisi), bukan pemrosesan sinyal. Perbaikan harus di pengukuran (konfigurasi radio, probing lebih cepat, atau besaran lain seperti SNR atau fase), bukan di filter.

Keterbatasan: korelasi pita di-pool lintas sesi dengan panjang berbeda; MI Gaussian; tidak menguji filter adaptif dua sisi (butuh komunikasi publik, yang menambah kebocoran).
