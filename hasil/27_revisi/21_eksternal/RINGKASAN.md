# Ringkasan uji 21: validasi eksternal RSSignal-LoRa

Dibuat otomatis oleh `algoritmabaru/eksperimen/eksternal.py`. Aturan: `PRAREG.md`. Alice = GW, Bob = ED. Data: `algoritmabaru/dataset_eksternal/rssignal_raw/`.

## Keputusan

- **Z1 (kunci 128 bit tersertifikasi, kode nyata, E1):** 0/5 sesi (TIDAK BOLEH). E-max: 0/5.
- **Z2 (peta uji 19 memprediksi data nyata):** KONSISTEN. Sesi di dalam frontier (n >= 400, r residu >= 0,98): [].
- **Z3 (sekunder, seleksi ekskursi f = 0,3, sesi dengan l >= 128):** {'l_E1_beku': 0, 'l_E1_sek': 0, 'l_Emax_beku': 0, 'l_Emax_sek': 0}.

## Per sesi (f = 1,0 adalah PROP beku; untuk f = 1,0 tidak ada indeks, sehingga kolom beku = sek)

| Sesi | Mobilitas | f | n | baris dibuang | r mentah | r residu | H E1 | H E-max | bocor nyata | f kode | l beku E1 | l sek E1 | l sek E-max | l NA E1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| estatica1 | No mobility | 1.0 | 501 | 0 | 0.13 | -0.07 | 1028.5 | 935.6 | 1503 | 0.995 | -558.7 | -558.7 | -651.6 | -580.0 |
| estatica1 | No mobility | 0.3 | 501 | 0 | 0.13 | -0.11 | 309.4 | 260.8 | 450 | 0.983 | -670.9 | -224.9 | -273.4 | -245.9 |
| estatica2 | No mobility | 1.0 | 508 | 0 | 0.03 | 0.08 | 1136.5 | 1136.5 | 1524 | 1.001 | -471.7 | -471.7 | -471.7 | -482.5 |
| estatica2 | No mobility | 0.3 | 508 | 0 | 0.03 | 0.18 | 281.0 | 281.0 | 456 | 1.004 | -711.2 | -259.2 | -259.2 | -268.0 |
| estatica3 | No mobility | 1.0 | 496 | 0 | 0.48 | 0.05 | 978.9 | 891.9 | 1488 | 1.001 | -593.4 | -593.4 | -680.4 | -605.4 |
| estatica3 | No mobility | 0.3 | 496 | 0 | 0.48 | 0.09 | 335.7 | 301.3 | 447 | 0.998 | -637.5 | -195.5 | -230.0 | -209.5 |
| lenta | Slow, 5.5 km/h (DeOliveira2023) | 1.0 | 511 | 0 | 0.86 | 0.10 | 1223.7 | 1187.3 | 1533 | 1.002 | -393.5 | -393.5 | -429.9 | -401.9 |
| lenta | Slow, 5.5 km/h (DeOliveira2023) | 0.3 | 511 | 0 | 0.86 | 0.19 | 320.9 | 293.8 | 459 | 1.007 | -677.4 | -222.4 | -249.5 | -230.0 |
| rapida | Fast, 24 km/h (DeOliveira2023) | 1.0 | 498 | 0 | 0.76 | 0.15 | 1147.5 | 1147.5 | 1494 | 1.003 | -430.7 | -430.7 | -430.7 | -438.5 |
| rapida | Fast, 24 km/h (DeOliveira2023) | 0.3 | 498 | 0 | 0.76 | 0.23 | 289.5 | 289.5 | 447 | 1.011 | -684.8 | -241.8 | -241.8 | -247.6 |
