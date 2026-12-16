# Pra-registrasi: uji 17, KDR Eve tanpa model entropi (ditulis 13 Des 2026, sebelum script ditulis dan dijalankan)

## Tujuan

Mengecek temuan T4 tanpa model Gaussian. Untuk setiap preprocessing dari Gerbang 2, kita ukur seberapa baik Eve menebak label Alice (KDR Eve), dibanding Bob (KDR Bob).

## Desain

- **Label:** m = 3 bit, kuantizer peringkat equiprobable per sesi, natural binary (sama dengan PROP). KDR = bit berbeda / total bit, digabung atas sesi pool.
- **Bob:** label dari p_B.
- **Eve-filter (realistis):** Eve tahu tren RSSI mentah Alice dan Bob, dan tahu preprocessing publik. Ia menerapkan preprocessing itu pada tren, lalu mengkuantisasi hasilnya dengan kuantizer yang sama. Ia memakai tren Alice untuk menebak label Alice. Tidak ada fitting ke data Alice.
- **Eve-OLS (batas atas Eve):** prediksi OLS in-sample p_A dari kedua tren, lalu dikuantisasi. Ini optimistis untuk Eve, karena fitting memakai p_A.
- **Definisi tren:** E1-E6 dari uji 16. Per sesi, Eve memakai definisi yang memberi KDR Eve terkecil (E-max, optimistis untuk Eve).
- **Eve terukur (EVE6):** Eve menerapkan preprocessing pada RSSI terukurnya sendiri (dari paket Alice atau paket Bob). Per sesi diambil yang KDR-nya lebih kecil (optimistis untuk Eve).
- **Per sesi:** jumlah sesi di mana setiap desain residu punya H ESC (E1, Gerbang 2) lebih tinggi dari setiap desain penghalus.
- **Cek perilaku LoRa-LiSK:** KDR LISK pada ALL22 untuk alpha = 0; 0,1; 0,25; 0,5.

## Aturan keputusan (dikunci)

- **T6a.** "Dengan filter penghalus, Eve tren menebak hampir sebaik Bob" boleh jika, untuk SG95 dan KAL-smooth (ALL22), KDR Eve-filter (E-max) - KDR Bob <= 0,10.
- **T6b.** "Dengan SG11-res, tebakan Eve mendekati acak" boleh jika KDR Eve-OLS (E-max) untuk SG11-res (ALL22) >= 0,40.
- **T6c.** Jika T6a dan T6b sama-sama boleh, grafik KDR Bob vs KDR Eve per preprocessing dipakai sebagai gambar utama naskah.
- **T7.** "Berlaku di sebagian besar sesi" boleh jika urutan residu > penghalus terpenuhi di >= 18 dari 22 sesi.
- **Cek LISK.** Implementasi dianggap berperilaku seperti paper aslinya (KDR turun saat alpha naik, Junejo dkk. Gbr. 6) jika KDR menurun monoton atas keempat alpha. Jika tidak, ditulis sebagai keterbatasan implementasi.

## Keterbatasan

- Eve-OLS memakai fitting in-sample.
- Pemilihan E-max dan pemilihan seri Eve terukur memakai label Alice (optimistis untuk Eve).
- Eve terukur hanya 6 sesi.
