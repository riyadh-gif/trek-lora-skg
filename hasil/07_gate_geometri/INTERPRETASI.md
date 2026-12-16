# Interpretasi gate geometri (ditulis SETELAH melihat hasil; bukan bagian keputusan yang dikunci)

## Keputusan terkunci

- D1: TIDAK TERKALIBRASI. Abort palsu 0,110 di n = 19 tanpa tren (batas 0,10); sel H0 lain 0,045-0,095. Dengan 200 sesi per sel, galat baku sekitar 0,02, jadi 0,110 hanya sedikit di atas batas.
- D2: sweet spot menyusut ke C, R. P di-abort oleh keluarga papasan ganda (p 0,005).
- D3: gate satu pihak tidak bisa dipakai (Alice saja cocok 19/22, Bob saja 22/22).

## Diagnosis post hoc

1. **Kriteria daya D1 tidak informatif karena kesalahan desain saya.** Puncak papasan sintetis (g 2,5; s 2-3 sampel) hampir seluruhnya terbuang oleh Savitzky-Golay 11: simpangan residu puncak 0,41 dB vs noise 4,5 dB; oracle dengan parameter benar pun hanya r 0,12. H1 sintetis praktis tidak membocorkan geometri, sehingga laju abort rendah di H1 adalah perilaku yang benar, bukan kegagalan daya. Puncak N jauh lebih tajam (sekitar 35 dB dalam 5 sampel). Kalibrasi daya harus diulang dengan H1 yang benar-benar bocor (amplitudo seperti N), dengan aturan dikunci baru.
2. **Keputusan abort rapuh terhadap metode fit dan keluarga Eve.** O: r_G 0,70 (curve_fit, uji 06) menjadi 0,50 (grid, uji 07). P: 0,07 (papasan tunggal, curve_fit) menjadi 0,84 (papasan ganda, grid). Gate biner bergantung pada Eve mana yang dibayangkan.
3. **Usulan pengganti: pengurangan kebocoran konservatif, bukan abort biner.** R_net = I(Q; Y_B) - I(Q; Y_G) dengan r_G dari keluarga Eve terkaya. Overfitting menaikkan r_G, jadi kesalahannya ke arah aman (mengurangi laju, bukan membocorkan kunci). Nilai R_net / R_B (soft 3 bit, r titik): R 0,98; E 0,95; O 0,71; C 0,54; J 0,37; Q 0,21; N 0,19; P 0,14; H negatif.
4. **Satu-satunya sesi yang lolos semua Eve adalah R** (V2V searah, 30 km/h, n = 84): r_AB 0,70, r_G 0,05-0,12 di semua metode, p 0,65-0,82. E (V2I lurus) juga lolos tetapi pendek (32 sampel). Inti sweet spot yang kokoh adalah **pertemuan searah yang panjang (skenario konvoi)**, bukan papasan.
5. Gate satu pihak gagal di 3 sesi untuk Alice (K, Q, U: gate gabungan abort, Alice saja tidak); Bob saja cocok di 22/22, jadi deteksi di sesi itu datang dari sisi Bob. Gate butuh data kedua pihak atau ringkasan yang dikirim lewat kanal publik; ini menambah kebocoran yang harus dihitung.
