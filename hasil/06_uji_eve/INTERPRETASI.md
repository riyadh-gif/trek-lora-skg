# Interpretasi uji Eve (ditulis SETELAH melihat hasil; bukan bagian keputusan yang dikunci)

## Pemeriksaan tambahan post hoc

1. **Null overfitting untuk Eve geometri oracle** (urutan waktu diacak, pasangan Alice-Bob dipertahankan, 200 kali). Kurva papasan 4 parameter yang dicocokkan ke 19-35 titik bisa "menjelaskan" residu secara kebetulan sampai r sekitar 0,4-0,6. Ambang 0,5 di PRAREG ternyata terlalu rendah untuk n sekecil ini.

| Sesi | r_G teramati | null 95% | p |
|---|---|---|---|
| B | 0,34 | 0,45 | 0,245 |
| C | 0,53 | 0,59 | 0,065 |
| D | 0,25 | 0,42 | 0,425 |
| L | 0,04 | 0,28 | 0,920 |
| M | 0,47 | 0,54 | 0,160 |
| N | 0,85 | 0,59 | < 0,005 |

2. **Eve geometri pada sesi tanpa rekaman Eve** (tidak butuh Eve terukur):

| Sesi | skenario | n | r_AB | r_G | null 95% | p | R_net/R_B jika Eve = geometri |
|---|---|---|---|---|---|---|---|
| O | V2V berlawanan, 20 km/h | 26 | 0,80 | 0,70 | 0,69 | 0,045 | 0,35 |
| P | V2V berlawanan, 30 km/h | 28 | 0,87 | 0,07 | 0,76 | 0,955 | 1,00 |
| R | V2V searah, 30 km/h | 84 | 0,70 | 0,05 | 0,28 | 0,815 | 1,00 |
| E | V2I lurus, 20 km/h | 32 | 0,73 | 0,03 | 0,57 | 0,970 | 1,00 |
| Q | V2V searah, 20 km/h | 15 | 0,69 | 0,15 | 0,50 | 0,735 | 0,96 |
| J | V2I lurus, 30 km/h | 31 | 0,62 | 0,62 | 0,51 | 0,015 | 0,03 |
| H | V2I belok, 30 km/h | 30 | 0,61 | 0,74 | 0,59 | < 0,005 | negatif |

## Interpretasi

1. **Keputusan terkunci "ilusi" benar untuk N, dan bukan artefak overfitting.** Puncak papasan di N selebar sekitar 5 sampel (10 s), jauh lebih sempit dari jendela Savitzky-Golay 11; residu Alice-Bob (r 0,84) praktis adalah sisa puncak itu (r_G 0,85, p < 0,005). Eve yang tahu geometri papasan bisa menebaknya.
2. **Ilusi bersifat per sesi, bukan per skenario.** Gugur oleh Eve geometri: N, O (berlawanan arah), J, H (V2I 30 km/h). Bertahan: P (berlawanan arah), R, Q (searah), E (V2I lurus 20 km/h). C tidak signifikan (r_G 0,53 di bawah null 0,59; Eve terukur 0,38 di bawah null 0,44), jadi C kemungkinan bertahan.
3. **Sweet spot direvisi:** dari {C, N, O, P, R} menjadi {C, P, R} (plus E, Q yang r-nya tinggi tetapi terlalu pendek). Motivasi proposed method masih bisa dipakai, tetapi klaim "berpapasan memberi resiprositas tertinggi" harus dibuang.
4. **Eve terukur lemah di semua sesi.** r_E maksimum 0,52 (B) dan di bawah atau dekat null 95% di semua sesi. Satu Eve diam di tepi jalan tidak mengancam; ancaman nyata adalah Eve yang memodelkan geometri.
5. **Ini memberi komponen metode baru.** Alice dan Bob bisa menjalankan uji Eve geometri pada data mereka sendiri (fit kurva papasan + null permutasi) dan membatalkan sesi bila residu bisa dijelaskan geometri. Uji ini murah dan tidak butuh Eve terukur. Perlu diuji terkunci: kalibrasi ambang (p < 0,05?) dan apakah satu pihak saja cukup (tanpa membuka data ke kanal publik).
6. **Keterbatasan:** model papasan hanya satu bentuk geometri (satu titik jarak minimum); geometri belok atau dua papasan tidak dimodelkan. P lolos mungkin karena bentuknya tidak cocok dengan model, bukan karena benar-benar tidak bisa ditebak. Eve geometri yang lebih kaya bisa lebih kuat.
