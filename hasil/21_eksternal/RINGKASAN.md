# Ringkasan uji 21: validasi eksternal RSSignal-LoRa

Dibuat otomatis oleh `algoritmabaru/eksperimen/eksternal.py`. Aturan: `PRAREG.md`. Alice = GW, Bob = ED. Data: `algoritmabaru/dataset_eksternal/rssignal_raw/`.

## Keputusan

- **Z1 (kunci 128 bit tersertifikasi, kode nyata, E1):** 0/5 sesi (TIDAK BOLEH). E-max: 0/5.
- **Z2 (peta uji 19 memprediksi data nyata):** KONSISTEN. Sesi di dalam frontier (n >= 400, r residu >= 0,98): [].
- **Z3 (sekunder, seleksi ekskursi f = 0,3, sesi dengan l >= 128):** {'l_E1_beku': 0, 'l_E1_sek': 0, 'l_Emax_beku': 0, 'l_Emax_sek': 0}.

## Per sesi (f = 1,0 adalah PROP beku; untuk f = 1,0 tidak ada indeks, sehingga kolom beku = sek)

| Sesi | Mobilitas | f | n | baris dibuang | r mentah | r residu | H E1 | H E-max | bocor nyata | f kode | l beku E1 | l sek E1 | l sek E-max | l NA E1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| estatica1 | No mobility | 1.0 | 501 | 0 | 0.13 | -0.07 | 1182.4 | 1165.2 | 1503 | 0.995 | -404.8 | -404.8 | -422.1 | -426.1 |
| estatica1 | No mobility | 0.3 | 501 | 0 | 0.13 | -0.11 | 375.9 | 364.0 | 450 | 0.983 | -604.3 | -158.3 | -170.3 | -179.4 |
| estatica2 | No mobility | 1.0 | 508 | 0 | 0.03 | 0.08 | 1381.7 | 1340.8 | 1524 | 1.001 | -226.5 | -226.5 | -267.5 | -237.3 |
| estatica2 | No mobility | 0.3 | 508 | 0 | 0.03 | 0.18 | 376.1 | 350.5 | 456 | 1.004 | -616.1 | -164.1 | -189.7 | -172.9 |
| estatica3 | No mobility | 1.0 | 496 | 0 | 0.48 | 0.05 | 1157.0 | 1145.3 | 1488 | 1.001 | -415.2 | -415.2 | -427.0 | -427.3 |
| estatica3 | No mobility | 0.3 | 496 | 0 | 0.48 | 0.09 | 441.4 | 428.7 | 447 | 0.998 | -531.8 | -89.8 | -102.5 | -103.8 |
| lenta | Slow, 5.5 km/h (DeOliveira2023) | 1.0 | 511 | 0 | 0.86 | 0.10 | 1379.4 | 1368.1 | 1533 | 1.002 | -237.8 | -237.8 | -249.2 | -246.3 |
| lenta | Slow, 5.5 km/h (DeOliveira2023) | 0.3 | 511 | 0 | 0.86 | 0.19 | 387.7 | 380.9 | 459 | 1.007 | -610.5 | -155.5 | -162.3 | -163.2 |
| rapida | Fast, 24 km/h (DeOliveira2023) | 1.0 | 498 | 0 | 0.76 | 0.15 | 1409.9 | 1388.2 | 1494 | 1.003 | -168.3 | -168.3 | -190.1 | -176.0 |
| rapida | Fast, 24 km/h (DeOliveira2023) | 0.3 | 498 | 0 | 0.76 | 0.23 | 396.0 | 383.2 | 447 | 1.011 | -578.3 | -135.3 | -148.1 | -141.1 |


**Koreksi label (13 Des 2026):** label mobilitas lenta dan rapida diambil dari Tabel 3 [DeOliveira2023] (lenta 5,5 km/h, rapida 24,0 km/h). Label README repo ("lenta = High mobility", "rapida = Low mobility") tertukar, seperti diduga di PRAREG. Angka tidak berubah.
