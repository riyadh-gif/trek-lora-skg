# Ringkasan uji 11: gate kualitas biner untuk akumulasi D4

Dibuat otomatis oleh `algoritmabaru/eksperimen/gate_kualitas.py`. Aturan dikunci di `PRAREG.md`. 20000 urutan, seed 20261212, K maks 40, rhat 0.7, guard g = 5, biaya tetap sekali 66.2 bit.

## Keputusan (G1 k = 10, tau = 0,6, pool TANPA_GEOM): **GATE TIDAK CUKUP**

- P(kunci dalam 40 pertemuan) = 0.000; median E inf; median kontak inf menit; 0.00 kunci per jam (batas duty cycle); fraksi pertemuan diterima 0.30.
- Aturan: menyelamatkan jika P >= 0,9; membantu sebagian jika 0,5 <= P < 0,9; tidak cukup jika P < 0,5.

## Kriteria pendukung

- Akurasi G1 (k 10, tau 0,6; 5 sesi berguna, 13 tidak berguna): sensitivitas 0.62, spesifisitas 0.82.
- Biaya di HQ: median E G1 36.0 vs tanpa gate 16.0, rasio 2.25 (**tidak wajar**; ambang 1,5).
- Jarak ke gate orakel (TANPA_GEOM): G* P = 0.036, median E 37.0; rasio median E G1/G* = nan.

## Akurasi G1 per (k, tau), pool TANPA_GEOM

| k | tau | sensitivitas | spesifisitas |
|---|---|---|---|
| 6 | 0.5 | 0.64 | 0.69 |
| 6 | 0.6 | 0.56 | 0.76 |
| 6 | 0.7 | 0.51 | 0.84 |
| 10 | 0.5 | 0.66 | 0.71 |
| 10 | 0.6 | 0.62 | 0.82 |
| 10 | 0.7 | 0.54 | 0.93 |
| 15 | 0.5 | 0.64 | 0.74 |
| 15 | 0.6 | 0.61 | 0.88 |
| 15 | 0.7 | 0.53 | 0.98 |

## Semua konfigurasi

| Pool | Gate | k | tau | fraksi diterima | P(capai dalam 40) | median E | persentil 90 E | median menit | median paket | kunci/jam |
|---|---|---|---|---|---|---|---|---|---|---|
| TANPA_GEOM | G0 | - | - | 1.00 | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM | G* | - | - | 0.28 | 0.036 | 37.0 | 40.0 | 51.8 | 1564 | 0.41 |
| TANPA_GEOM | G1 | 6 | 0.5 | 0.40 | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM | G1 | 6 | 0.6 | 0.33 | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM | G1 | 6 | 0.7 | 0.26 | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM | G1 | 10 | 0.5 | 0.39 | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM | G1 | 10 | 0.6 | 0.30 | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM | G1 | 10 | 0.7 | 0.20 | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM | G1 | 15 | 0.5 | 0.37 | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM | G1 | 15 | 0.6 | 0.26 | 0.000 | inf | inf | inf | inf | 0.00 |
| TANPA_GEOM | G1 | 15 | 0.7 | 0.16 | 0.000 | inf | inf | inf | inf | 0.00 |
| HQ | G0 | - | - | 1.00 | 1.000 | 16.0 | 19.0 | 23.4 | 715 | 0.89 |
| HQ | G* | - | - | 1.00 | 1.000 | 16.0 | 19.0 | 23.4 | 715 | 0.89 |
| HQ | G1 | 6 | 0.5 | 0.76 | 0.676 | 34.0 | 39.0 | 51.4 | 1588 | 0.40 |
| HQ | G1 | 6 | 0.6 | 0.70 | 0.529 | 35.0 | 39.0 | 53.4 | 1650 | 0.39 |
| HQ | G1 | 6 | 0.7 | 0.64 | 0.304 | 36.0 | 40.0 | 56.0 | 1729 | 0.37 |
| HQ | G1 | 10 | 0.5 | 0.82 | 0.433 | 35.0 | 40.0 | 54.9 | 1698 | 0.37 |
| HQ | G1 | 10 | 0.6 | 0.77 | 0.288 | 36.0 | 40.0 | 56.9 | 1757 | 0.36 |
| HQ | G1 | 10 | 0.7 | 0.67 | 0.080 | 37.0 | 40.0 | 60.2 | 1859 | 0.34 |
| HQ | G1 | 15 | 0.5 | 0.80 | 0.288 | 35.0 | 40.0 | 57.3 | 1769 | 0.36 |
| HQ | G1 | 15 | 0.6 | 0.77 | 0.164 | 36.0 | 40.0 | 59.5 | 1834 | 0.35 |
| HQ | G1 | 15 | 0.7 | 0.66 | 0.006 | 38.0 | 40.0 | 65.2 | 2008 | 0.32 |
| ALL22 | G0 | - | - | 1.00 | 0.000 | inf | inf | inf | inf | 0.00 |
| ALL22 | G* | - | - | 0.36 | 0.094 | 37.0 | 40.0 | 47.2 | 1427 | 0.45 |
| ALL22 | G1 | 6 | 0.5 | 0.42 | 0.000 | inf | inf | inf | inf | 0.00 |
| ALL22 | G1 | 6 | 0.6 | 0.34 | 0.000 | inf | inf | inf | inf | 0.00 |
| ALL22 | G1 | 6 | 0.7 | 0.27 | 0.000 | inf | inf | inf | inf | 0.00 |
| ALL22 | G1 | 10 | 0.5 | 0.41 | 0.000 | inf | inf | inf | inf | 0.00 |
| ALL22 | G1 | 10 | 0.6 | 0.33 | 0.000 | inf | inf | inf | inf | 0.00 |
| ALL22 | G1 | 10 | 0.7 | 0.23 | 0.000 | inf | inf | inf | inf | 0.00 |
| ALL22 | G1 | 15 | 0.5 | 0.38 | 0.000 | inf | inf | inf | inf | 0.00 |
| ALL22 | G1 | 15 | 0.6 | 0.29 | 0.000 | inf | inf | inf | inf | 0.00 |
| ALL22 | G1 | 15 | 0.7 | 0.18 | 0.000 | inf | inf | inf | inf | 0.00 |

## Per sesi (TANPA_GEOM)

| Sesi | n | r | bersih penuh (bit) | berguna | P(terima) G1 k10 tau0,6 |
|---|---|---|---|---|---|
| A | 42 | 0.52 | -21.0 | tidak | 0.55 |
| B | 39 | 0.25 | -19.9 | tidak | 0.03 |
| C | 35 | 0.72 | 12.7 | ya | 0.81 |
| D | 50 | 0.08 | -46.4 | tidak | 0.07 |
| E | 32 | 0.73 | 3.5 | ya | 0.70 |
| F | 36 | 0.44 | -12.4 | tidak | 0.41 |
| G | 31 | 0.53 | -13.4 | tidak | 0.50 |
| I | 37 | 0.40 | -23.9 | tidak | 0.18 |
| K | 41 | 0.14 | -35.0 | tidak | 0.06 |
| L | 41 | 0.38 | -11.8 | tidak | 0.22 |
| M | 26 | 0.18 | -12.4 | tidak | 0.00 |
| P | 28 | 0.87 | 11.9 | ya | 0.84 |
| Q | 15 | 0.69 | -9.5 | tidak | 0.00 |
| R | 84 | 0.70 | 23.3 | ya | 0.73 |
| S | 78 | 0.32 | -35.0 | tidak | 0.23 |
| T | 57 | 0.25 | -25.2 | tidak | 0.04 |
| U | 20 | 0.35 | -6.5 | tidak | 0.00 |
| V | 16 | 0.54 | 1.3 | ya | 0.00 |

File: `simulasi.csv`, `akurasi_per_sesi.csv`, `gate_kualitas.png`.

Keterbatasan: sama dengan uji 10 (information spectrum, entropi n_eff x 3, pertemuan independen, distribusi 22 sesi); variasi antar-penarikan hanya dari posisi blok u; tau 0,6 dipilih dengan informasi post hoc uji 10; guard g = 5 heuristik; abort dini tidak dimodelkan.
