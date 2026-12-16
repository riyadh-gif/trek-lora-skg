# Interpretasi uji 14: panjang kunci terhadap Eve terukur

## Keputusan terkunci (PRAREG.md)

- **Klaim "kunci positif terhadap Eve terukur dengan kode nyata": TIDAK BOLEH.** 0 dari 6 konfigurasi EVE6 LAYAK (P = 0 di semua sel). EVE_V2V juga P = 0.
- **D0 (satu sesi):** tidak ada sesi dengan l > 0, apalagi l >= 128, di semua (P, m).
- Neraca ideal pun gagal di semua sel D4. Kode nyata bukan penentunya di sini.
- **Selisih model ancaman (SG11):** median l Eve terukur - l Eve tren = -6,2 / -9,0 / -10,2 bit (m = 1 / 2 / 3). Terhadap Eve terukur, panjang kunci justru lebih kecil dari terhadap Eve tren.

## Mengapa model ancaman praktis tidak menolong [post hoc]

1. **Mentah:** autokorelasi lag 1 yang tinggi membuat n_eff turun ke 3,0-12,6 (dari n = 19-50). Tren yang diharapkan menambah entropi justru membuat sampel saling bergantung, sehingga entropinya kecil.
2. **SG11:** korelasi Eve terukur rendah (R_E 0,11-0,52), tetapi batas atas 99% dengan n_eff sekitar 17-47 adalah R_E,up 0,45-0,76. Pada sampel sesedikit ini, lemahnya Eve tidak bisa dibuktikan.
3. **rhat LOSO (0,52-0,53 untuk SG11; 0,90 untuk mentah)** berasal dari median 21 sesi lain, termasuk sesi buruk. Untuk sesi bagus, LLR Bob menjadi tidak cocok dan kebocoran naik. Ini bagian dari aturan terkunci (Bob tidak tahu r sesinya). Dampaknya terhadap keputusan belum diukur terpisah.

## Dampak

- Untuk data ini, hambatannya adalah jumlah sampel per sesi dan informasi bersama per sampel, bukan model ancaman yang terlalu konservatif.
- Tidak ada konfigurasi pembangkit kunci yang menghasilkan kunci positif di uji 09-14, baik terhadap Eve tren maupun terhadap Eve terukur.
- Paper RESTI yang jujur: generator dengan sertifikat, nol kunci tersertifikasi, ditambah batas kelayakan (f*, n*, time on air > Tc, duty cycle). Keputusan bentuk ada pada penulis.

## Keterbatasan

- Eve hanya satu posisi diam per sesi; 6 sesi.
- Model Gaussian linear.
- Pertemuan dianggap independen.
- Dampak rhat LOSO tidak dipisahkan.
