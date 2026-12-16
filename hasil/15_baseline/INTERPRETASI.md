# Interpretasi Gerbang 2: perbandingan baseline (13 Des 2026)

## Keputusan terkunci (PRAREG.md)

| Aturan | Keputusan | Angka |
|---|---|---|
| T1 batas ukuran | TIDAK BOLEH | PROP ALL22 l_size = -84,2 bit (sama dengan biaya tetap); [8] -47,0. D0: PROP sekitar -84 di semua sesi |
| T2 bocor per bit tersepakati | BOLEH menurut aturan, tetapi kosong (lihat di bawah) | PROP ALL22 1,000 vs [8] 2,318; plane terkompresi PROP ALL22 = 0 |
| T3 kunci tersertifikasi | HANYA "anggaran berhingga dengan dekoder ideal" | Hanya PROP-ideal di HQ: n* = 1205 pasangan. ALL22 dan TANPA_GEOM: tidak berhingga, bahkan dengan dekoder ideal |
| T4 residu > penghalus | BOLEH | H per pasangan ALL22: SG95 0,042; KAL-smooth 0,002; KAL-detrend 0,754; DCT-HP 0,944; SG11-res 2,596 (mentah 0,380). Pola sama di TANPA_GEOM dan HQ |
| T5 LoRa-LiSK | Kalah di semua pool | ALL22: KDR 18,4%, 31% bit tersepakati, H 0,021 bit per pasangan, l_ESC -1210; LISK-ideal pun tanpa anggaran berhingga |

## Catatan wajib

1. **T2 jangan dijadikan headline.** Pada ALL22 dan TANPA_GEOM, LDPC nyata tidak mengompresi satu plane pun. Kebocoran 1,000 bit per bit artinya semua bit diumumkan. Angka itu lebih kecil dari 2,32 [8] hanya karena BCH(31,6) lebih boros daripada mengirim bit apa adanya. Di HQ, satu dari tiga plane terkompresi (0,974).
2. **Kebocoran "ideal" bisa lebih besar dari kebocoran nyata** (KAL-detrend, DCT-HP, KAL-smooth di ALL22: f < 1). Penyebabnya, rhat LOSO tidak cocok dengan korelasi sesi, sehingga -log2 P(q|y) di bawah model yang salah melebihi panjang bit. Kode nyata dibatasi N per plane. Jadi "ideal" di sini berarti ideal di bawah model LLR yang dipakai, bukan optimum sebenarnya. Kesimpulan T4 tidak terpengaruh, karena T4 memakai H, bukan kebocoran.
3. **[post hoc] KDR dan entropi berurutan persis sama** di 6 preprocessing ALL22: KAL-smooth < SG95 < mentah < KAL-detrend < DCT-HP < SG11-res, baik untuk KDR (0,139 sampai 0,428) maupun H (0,002 sampai 2,596). Preprocessing dengan KDR terendah adalah yang paling mudah ditebak Eve tren. Ini ilustrasi, bukan klaim yang dikunci.

## Yang boleh ditonjolkan di naskah RESTI

1. **Temuan utama (T4):** di bawah Eve yang mengetahui tren, filter penghalus yang lazim di skema LoRa (SG(5,9) LoRa-LiSK, Kalman) hanya menyisakan 0,002 sampai 0,042 bit per pasangan, walaupun KDR-nya terendah. Detrending menyisakan 0,75 sampai 2,6 bit, dan SG11-res tertinggi (sekitar 60 kali SG95). Pesan: KDR rendah bukan indikator kualitas kunci.
2. **Kelayakan (T3):** dengan entropi bersyarat-Eve, hanya desain usulan dengan dekoder ideal pada sesi berkualitas (HQ) yang punya anggaran berhingga: sekitar 1205 pasangan (sekitar 40 menit kontak pada 2 s). Tidak ada baseline yang punya anggaran berhingga, bahkan dengan kode ideal. Dengan LDPC nyata, belum ada desain yang mencapai kunci.
3. **Pembanding [8]:** [8] memperkirakan 714 pasangan dengan entropi penuh. Dengan entropi bersyarat-Eve dan dekoder ideal, angkanya menjadi sekitar 1205 pasangan, dan hanya untuk sesi HQ.

## Yang tidak boleh ditonjolkan

- Batas ukuran positif (T1).
- Rekonsiliasi lebih hemat dari [8] (T2), kecuali disertai fakta bahwa plane tidak terkompresi.
- Kunci tersertifikasi dengan kode nyata (T3).

## Keterbatasan

Model Gaussian untuk H; Eve tren genie; LISK diadaptasi (kuantizer equiprobable, decoder bounded-distance tanpa miskoreksi, alpha tetap); angka [8] dikutip; pool digabung satu urutan; biaya tetap PROP sekitar 84 bit vs 40 bit [8]; rhat LOSO membuat LDPC tidak mengompresi pada pool heterogen.
