# Ringkasan uji 22: seleksi ekskursi

Dibuat otomatis oleh `algoritmabaru/eksperimen/ekskursi.py`. Aturan: `PRAREG.md`. 200 urutan per K; HQ C, E, P, R.

## Keputusan

- **X1 (akuntansi beku, indeks dihitung bocor, E1):** TIDAK BOLEH. Robust E-max: TIDAK BOLEH.
- **X2 (akuntansi sekunder, asumsi indeks tidak bocor, E1):** TIDAK BOLEH. E-max: TIDAK BOLEH.
- **X3 (seleksi menaikkan resiprositas tanpa memberi keunggulan ke Eve-filter):** TIDAK BOLEH. Median r f = 0,3: 0.76 vs penuh 0.52; KDR Eve-filter (min) 0.310 vs Bob 0.351.
- **D0 (sesi dengan l >= 128, per f):** {'l_E1_beku': {0.5: 0, 0.3: 0, 0.2: 0}, 'l_Emax_beku': {0.5: 0, 0.3: 0, 0.2: 0}, 'l_E1_sek': {0.5: 0, 0.3: 0, 0.2: 0}, 'l_Emax_sek': {0.5: 0, 0.3: 0, 0.2: 0}}.

## Deskriptif ALL22 (f = 1,0 adalah PROP tanpa seleksi)

| f | median r | median r HQ | KDR Bob | KDR Eve-filter (min) | H E1 per pasangan asli | H E-max per pasangan asli |
|---|---|---|---|---|---|---|
| 0.5 | 0.66 | 0.81 | 0.369 | 0.337 | 0.661 | 0.633 |
| 0.3 | 0.76 | 0.82 | 0.351 | 0.310 | 0.201 | 0.171 |
| 0.2 | 0.78 | 0.84 | 0.364 | 0.241 | 0.070 | 0.058 |
| 1.0 | 0.52 | 0.72 | 0.428 | 0.367 | 1.810 | 1.766 |

## D4 akumulasi HQ, kode nyata irr

| K | f | P beku E1 | P beku E-max | P sek E1 | P sek E-max | median l beku E1 | median l sek E1 | median l NA sek E1 | median f kode | menit |
|---|---|---|---|---|---|---|---|---|---|---|
| 20 | 0.5 | 0.00 | 0.00 | 0.00 | 0.00 | -1533.6 | -579.3 | -532.2 | 1.127 | 30 |
| 20 | 0.3 | 0.00 | 0.00 | 0.00 | 0.00 | -1367.2 | -520.0 | -517.5 | 1.107 | 30 |
| 20 | 0.2 | 0.00 | 0.00 | 0.00 | 0.00 | -1115.4 | -403.5 | -386.2 | 1.128 | 30 |
| 40 | 0.5 | 0.00 | 0.00 | 0.00 | 0.00 | -2992.1 | -1064.8 | -928.4 | 1.122 | 59 |
| 40 | 0.3 | 0.00 | 0.00 | 0.00 | 0.00 | -2660.2 | -960.0 | -919.4 | 1.100 | 59 |
| 40 | 0.2 | 0.00 | 0.00 | 0.00 | 0.00 | -2155.4 | -725.3 | -670.5 | 1.128 | 59 |
| 80 | 0.5 | 0.00 | 0.00 | 0.00 | 0.00 | -5918.9 | -2039.9 | -1712.9 | 1.118 | 119 |
| 80 | 0.3 | 0.00 | 0.00 | 0.00 | 0.00 | -5236.5 | -1823.1 | -1713.4 | 1.097 | 119 |
| 80 | 0.2 | 0.00 | 0.00 | 0.00 | 0.00 | -4229.1 | -1365.9 | -1232.6 | 1.125 | 119 |
| 160 | 0.5 | 0.00 | 0.00 | 0.00 | 0.00 | -11776.5 | -3985.8 | -3223.1 | 1.118 | 239 |
| 160 | 0.3 | 0.00 | 0.00 | 0.00 | 0.00 | -10401.4 | -3547.0 | -3268.9 | 1.092 | 239 |
| 160 | 0.2 | 0.00 | 0.00 | 0.00 | 0.00 | -8413.8 | -2637.0 | -2346.1 | 1.122 | 239 |
