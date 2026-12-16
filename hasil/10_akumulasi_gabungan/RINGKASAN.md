# Ringkasan uji 10: akumulasi dengan rekonsiliasi rateless gabungan (komponen A, D4)

Dibuat otomatis oleh `algoritmabaru/eksperimen/akumulasi_gabungan.py`. Aturan dikunci di `PRAREG.md`. 20000 urutan, seed 20261212, K maks 40, eps_rec = eps_PA = 2^-20, R = 8; biaya tetap sekali 66.2 bit (hash + transkrip + PA). Pool HQ: C, E, P, R.

## Keputusan (rhat = 0,7, tanpa gate)

- **TANPA_GEOM: TIDAK LAYAK** (P = 0.000, median E inf)
- **HQ: LAYAK TERBATAS** (P = 1.000, median E 16.0)
- Aturan: LAYAK PRAKTIS jika P(dalam 40) >= 0,9 dan median E <= 10; LAYAK TERBATAS jika P >= 0,9 dan median E > 10; TIDAK LAYAK jika P < 0,5; selain itu TIDAK KONKLUSIF.

## Penalti LLR tidak cocok (median E rhat 0,7 / orakel)

- TANPA_GEOM: nan (tidak terdefinisi); HQ: 1.00 (kecil). Kecil jika <= 1,2; besar jika > 1,5.

## Semua varian

| Pool (jumlah sesi) | Varian | P(capai dalam 40) | median E | persentil 90 E | median menit kontak | median paket Alice | kunci/jam (batas duty cycle) |
|---|---|---|---|---|---|---|---|
| TANPA_GEOM (18) | rhat0.7 | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM (18) | rhat0.5 | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM (18) | rhat0.9 | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM (18) | orakel | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM (18) | rhat0.7+gate_orakel | 0.000 | 26.0 | 26.0 | 42.3 | 1282 | 0.50 |
| HQ (4) | rhat0.7 | 1.000 | 16.0 | 19.0 | 23.4 | 713 | 0.89 |
| HQ (4) | rhat0.5 | 1.000 | 20.0 | 24.0 | 30.0 | 917 | 0.69 |
| HQ (4) | rhat0.9 | 0.000 | inf | inf | inf | inf | 0.00 |
| HQ (4) | orakel | 1.000 | 16.0 | 19.0 | 24.0 | 732 | 0.87 |
| HQ (4) | rhat0.7+gate_orakel | 1.000 | 17.0 | 20.0 | 25.3 | 771 | 0.82 |
| ALL22 (22) | rhat0.7 | 0.000 | inf | inf | inf | inf | 0.00 |
| ALL22 (22) | rhat0.5 | 0.000 | inf | inf | inf | inf | 0.00 |
| ALL22 (22) | rhat0.9 | 0.000 | inf | inf | inf | inf | 0.00 |
| ALL22 (22) | orakel | 0.000 | 33.0 | 38.0 | 47.1 | 1436 | 0.44 |
| ALL22 (22) | rhat0.7+gate_orakel | 0.001 | 37.0 | 39.0 | 48.7 | 1476 | 0.43 |

## Per pertemuan (bit; bersih = n_eff x 3 - kebocoran lapangan)

| Sesi | n | n_eff | r | entropi | bersih rhat 0,5 | bersih rhat 0,7 | bersih rhat 0,9 | bersih orakel |
|---|---|---|---|---|---|---|---|---|
| A | 42 | 31.9 | 0.52 | 95.7 | -19.2 | -21.0 | -65.3 | -19.1 |
| B | 39 | 37.2 | 0.25 | 111.6 | -6.9 | -19.9 | -110.0 | -3.9 |
| C | 35 | 33.8 | 0.72 | 101.3 | 9.7 | 12.7 | -2.8 | 12.7 |
| D | 50 | 46.6 | 0.08 | 139.9 | -21.0 | -46.4 | -201.9 | -10.1 |
| E | 32 | 28.9 | 0.73 | 86.6 | 1.5 | 3.5 | -12.1 | 3.4 |
| F | 36 | 32.9 | 0.44 | 98.7 | -6.0 | -12.4 | -67.5 | -5.6 |
| G | 31 | 26.6 | 0.53 | 79.9 | -9.0 | -13.4 | -56.9 | -9.2 |
| H | 30 | 27.7 | 0.61 | 83.0 | -2.1 | -5.6 | -44.3 | -3.0 |
| I | 37 | 30.3 | 0.40 | 90.9 | -16.7 | -23.9 | -85.6 | -16.2 |
| J | 31 | 31.0 | 0.62 | 93.0 | 9.4 | 9.7 | -15.8 | 10.2 |
| K | 41 | 36.0 | 0.14 | 108.1 | -19.0 | -35.0 | -1071.6 | -14.1 |
| L | 41 | 39.1 | 0.38 | 117.2 | -2.7 | -11.8 | -85.6 | -1.8 |
| M | 26 | 25.9 | 0.18 | 77.6 | -2.6 | -12.4 | -77.1 | 0.3 |
| N | 19 | 16.9 | 0.84 | 50.8 | 3.9 | 8.1 | 9.8 | 10.6 |
| O | 26 | 24.6 | 0.80 | 73.7 | 5.3 | 7.8 | 0.1 | 7.4 |
| P | 28 | 27.5 | 0.87 | 82.5 | 8.6 | 11.9 | 7.6 | 10.6 |
| Q | 15 | 10.3 | 0.69 | 30.8 | -9.8 | -9.5 | -20.9 | -9.4 |
| R | 84 | 81.1 | 0.70 | 243.4 | 19.8 | 23.3 | -32.9 | 23.2 |
| S | 78 | 71.1 | 0.32 | 213.4 | -16.3 | -35.0 | -184.3 | -14.0 |
| T | 57 | 53.6 | 0.25 | 160.7 | -9.4 | -25.2 | -140.5 | -6.7 |
| U | 20 | 18.2 | 0.35 | 54.6 | -2.9 | -6.5 | -38.9 | -2.9 |
| V | 16 | 16.0 | 0.54 | 48.0 | 3.0 | 1.3 | -19.5 | 2.9 |

File: `simulasi.csv`, `per_pertemuan.csv`, `akumulasi_gabungan.png`.

Keterbatasan: information spectrum = dekoder ideal, bukan kode rateless nyata; entropi n_eff x 3 di bawah Eve tren; pertemuan independen dari pasangan yang sama dengan distribusi 22 sesi pasangan berbeda; pool HQ kecil; kuantisasi peringkat in-sample; Eve geometri tidak ditangani.
