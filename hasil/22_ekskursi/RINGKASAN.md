# Ringkasan uji 22: seleksi ekskursi

Dibuat otomatis oleh `algoritmabaru/eksperimen/ekskursi.py`. Aturan: `PRAREG.md`. 10 urutan per K; HQ C, E, P, R.

## Keputusan

- **X1 (akuntansi beku, indeks dihitung bocor, E1):** TIDAK BOLEH. Robust E-max: TIDAK BOLEH.
- **X2 (akuntansi sekunder, asumsi indeks tidak bocor, E1):** TIDAK BOLEH. E-max: TIDAK BOLEH.
- **X3 (seleksi menaikkan resiprositas tanpa memberi keunggulan ke Eve-filter):** TIDAK BOLEH. Median r f = 0,3: 0.76 vs penuh 0.52; KDR Eve-filter (min) 0.310 vs Bob 0.351.
- **D0 (sesi dengan l >= 128, per f):** {'l_E1_beku': {0.5: 0, 0.3: 0, 0.2: 0}, 'l_Emax_beku': {0.5: 0, 0.3: 0, 0.2: 0}, 'l_E1_sek': {0.5: 0, 0.3: 0, 0.2: 0}, 'l_Emax_sek': {0.5: 0, 0.3: 0, 0.2: 0}}.

## Deskriptif ALL22 (f = 1,0 adalah PROP tanpa seleksi)

| f | median r | median r HQ | KDR Bob | KDR Eve-filter (min) | H E1 per pasangan asli | H E-max per pasangan asli |
|---|---|---|---|---|---|---|
| 0.5 | 0.66 | 0.81 | 0.369 | 0.337 | 1.122 | 1.042 |
| 0.3 | 0.76 | 0.82 | 0.351 | 0.310 | 0.486 | 0.425 |
| 0.2 | 0.78 | 0.84 | 0.364 | 0.241 | 0.206 | 0.150 |
| 1.0 | 0.52 | 0.72 | 0.428 | 0.367 | 2.596 | 2.490 |

## D4 akumulasi HQ, kode nyata irr

| K | f | P beku E1 | P beku E-max | P sek E1 | P sek E-max | median l beku E1 | median l sek E1 | median l NA sek E1 | median f kode | menit |
|---|---|---|---|---|---|---|---|---|---|---|
| 20 | 0.5 | 0.00 | 0.00 | 0.00 | 0.00 | -1160.9 | -189.0 | -147.5 | 1.126 | 30 |
| 20 | 0.3 | 0.00 | 0.00 | 0.00 | 0.00 | -1173.4 | -325.3 | -330.4 | 1.105 | 30 |
| 20 | 0.2 | 0.00 | 0.00 | 0.00 | 0.00 | -1000.7 | -293.7 | -266.3 | 1.129 | 30 |
| 40 | 0.5 | 0.00 | 0.00 | 0.00 | 0.00 | -2219.9 | -259.3 | -144.5 | 1.113 | 61 |
| 40 | 0.3 | 0.00 | 0.00 | 0.00 | 0.00 | -2265.9 | -534.3 | -494.5 | 1.098 | 61 |
| 40 | 0.2 | 0.00 | 0.00 | 0.00 | 0.00 | -1932.6 | -478.5 | -423.9 | 1.128 | 61 |
| 80 | 0.5 | 0.00 | 0.00 | 0.00 | 0.00 | -4351.1 | -473.4 | -80.6 | 1.125 | 118 |
| 80 | 0.3 | 0.00 | 0.00 | 0.00 | 0.00 | -4295.2 | -922.1 | -816.9 | 1.097 | 118 |
| 80 | 0.2 | 0.00 | 0.00 | 0.00 | 0.00 | -3730.9 | -819.9 | -731.4 | 1.112 | 118 |
| 160 | 0.5 | 0.00 | 0.00 | 0.00 | 0.00 | -8531.7 | -823.9 | -52.4 | 1.119 | 237 |
| 160 | 0.3 | 0.00 | 0.00 | 0.00 | 0.00 | -8616.5 | -1797.1 | -1538.7 | 1.093 | 237 |
| 160 | 0.2 | 0.00 | 0.00 | 0.00 | 0.00 | -7363.8 | -1638.0 | -1345.6 | 1.128 | 237 |
