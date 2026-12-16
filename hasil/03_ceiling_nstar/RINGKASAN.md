# Ringkasan ceiling dan n*

Dibuat otomatis oleh `algoritmabaru/eksperimen/ceiling_nstar.py`. Aturan dikunci di `PRAREG.md` sebelum script ditulis. Overhead 40 bit (eps = 2^-20). Median n sesi = 34.

| Kelas Eve | r residu | I per sampel (titik) | I_lo per sampel | Margin 1 bit per sampel (KDR titik) | Sesi C_tot > 0 | Sesi 1 bit M_tot > 0 | Median n* ceiling | Median n* 1 bit | Ceiling / margin 1 bit |
|---|---|---|---|---|---|---|---|---|---|
| Eve lemah (poly 1) | 0.90 | 1.21 | 0.05 | -0.22 | 0 | 0 | 252 | tak hingga (20 sesi tak hingga) | 24.9x (3 sesi dengan margin 1 bit > 0) |
| Eve kuat (savgol 11) | 0.52 | 0.23 | 0.00 | -0.11 | 0 | 0 | 360 | tak hingga (16 sesi tak hingga) | 4.3x (6 sesi dengan margin 1 bit > 0) |

**Keputusan (Eve kuat): MUSTAHIL PRAKTIS**

Aturan: positif dalam sesi jika >= 1 sesi C_tot > 0; jika tidak, positif dengan sesi lebih panjang jika median n* ceiling <= 10 x median n (335); selain itu mustahil praktis.

## Per sesi (Eve kuat = savgol 11; kolom terakhir Eve lemah = poly 1)

| Sesi | n | r | I_lo | C_tot (bit) | n* ceiling | waktu (menit, 2 s) | jarak (km) | n* 1 bit | r (lemah) | C_tot (lemah) | n* ceiling (lemah) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 42 | 0.52 | 0.015 | -39.5 | 385 | 12.8 | 4.28 | inf | 0.94 | -38.7 | 242 |
| B | 39 | 0.25 | 0.000 | -40.0 | 1538 | 51.3 | 25.63 | inf | 0.93 | -39.6 | 274 |
| C | 35 | 0.72 | 0.167 | -34.4 | 128 | 4.3 | 1.42 | 819 | 0.89 | -35.6 | 142 |
| D | 50 | 0.08 | 0.000 | -40.0 | 17546 | 584.9 | 292.43 | inf | 0.87 | -39.1 | 338 |
| E | 32 | 0.73 | 0.153 | -35.6 | 132 | 4.4 | 1.47 | inf | 0.91 | -39.2 | 212 |
| F | 36 | 0.44 | 0.001 | -40.0 | 488 | 16.3 | 8.13 | inf | 0.90 | -39.7 | 285 |
| G | 31 | 0.53 | 0.008 | -39.8 | 336 | 11.2 | 3.73 | inf | 0.97 | -40.0 | 262 |
| H | 30 | 0.61 | 0.041 | -38.9 | 216 | 7.2 | 3.6 | inf | 0.98 | -40.0 | 253 |
| I | 37 | 0.40 | 0.000 | -40.0 | 643 | 21.4 | 7.14 | inf | 0.89 | -39.4 | 264 |
| J | 31 | 0.62 | 0.061 | -38.1 | 186 | 6.2 | 3.1 | 660 | 0.93 | -39.8 | 228 |
| K | 41 | 0.14 | 0.000 | -40.0 | 5334 | 177.8 | 59.27 | inf | 0.34 | -40.0 | 810 |
| L | 41 | 0.38 | 0.000 | -40.0 | 626 | 20.9 | 10.43 | inf | 0.80 | -38.4 | 252 |
| M | 26 | 0.18 | 0.000 | -40.0 | 2885 | 96.2 | 32.06 | inf | 0.86 | -40.0 | 279 |
| N | 19 | 0.84 | 0.255 | -35.7 | 79 | 2.6 | 1.32 | inf | 0.94 | -40.0 | 183 |
| O | 26 | 0.80 | 0.244 | -34.0 | 92 | 3.1 | 1.02 | 390 | 0.95 | -37.3 | 123 |
| P | 28 | 0.87 | 0.482 | -26.7 | 63 | 2.1 | 1.05 | 220 | 0.92 | -27.9 | 66 |
| Q | 15 | 0.69 | 0.000 | -40.0 | 201 | 6.7 | 2.23 | inf | 0.73 | -39.4 | 125 |
| R | 84 | 0.70 | 0.252 | -19.5 | 138 | 4.6 | 2.3 | 9608 | 0.94 | -23.8 | 164 |
| S | 78 | 0.32 | 0.002 | -39.8 | 931 | 31.0 | 10.34 | inf | 0.54 | -35.6 | 324 |
| T | 57 | 0.25 | 0.000 | -40.0 | 1552 | 51.7 | 25.87 | inf | 0.52 | -38.0 | 337 |
| U | 20 | 0.35 | 0.000 | -40.0 | 799 | 26.6 | 8.88 | inf | 0.90 | -40.0 | 308 |
| V | 16 | 0.54 | 0.000 | -40.0 | 273 | 9.1 | 4.55 | 1910 | 0.90 | -39.9 | 136 |

File: `ceiling_nstar.csv` (22 sesi x 20 detrender), `nstar.png`.

Keterbatasan: ceiling Gaussian adalah batas atas orde pertama (bukan sertifikat); ketergantungan temporal hanya lewat n_eff; Eve terukur tidak dimodelkan; n* mengandaikan r dan KDR tetap saat sesi diperpanjang.

## Interpretasi (ditulis SETELAH melihat hasil; bukan bagian keputusan yang dikunci)

1. **Keputusan tipis.** Median n* ceiling 360 vs ambang 335 (10 x median n). Keputusan "mustahil praktis" berlaku menurut aturan, tetapi selisihnya hanya 7%; jangan dibaca sebagai bukti kuat.
2. **Tidak ada sesi yang positif, bahkan untuk algoritma ideal.** C_tot < 0 di 22/22 sesi untuk kedua kelas Eve. Penyebab utamanya n_eff: residu yang berautokorelasi membuat batas bawah r dengan n_eff kecil sangat lebar (Eve lemah: r titik 0,90 tetapi I_lo hanya 0,05 bit).
3. **Skema 1 bit adalah hambatan, bukan kanal.** Pada Eve kuat, n* 1 bit tak hingga di 16/22 sesi (h(KDR) >= Hmin), sedangkan n* ceiling terhingga di 22/22. Di 6 sesi terbaik (C, E, N, O, P, R), ceiling butuh 63-138 sampel (2-5 menit, 1-2,3 km pada 2 s); skema 1 bit butuh 220-9608 sampel atau tak hingga. Ruang untuk algoritma yang memakai nilai residu (soft information) besar.
4. **Heterogenitas besar.** n* ceiling Eve kuat berkisar 63 sampai 17546; sesi dengan resiprositas residu rendah (D, K, M, B, T) praktis tidak bisa dipakai. Kemampuan memprediksi kualitas sesi sebelum probing panjang akan berguna.
5. **Duty cycle belum dicek.** Pada interval 2 s, tiap node mengirim 56,6 ms per 2 s = 2,8% waktu udara. Batas regulasi Indonesia belum diverifikasi dari sumber resmi.

Catatan: fungsi ceiling dipindah ke `common.py` setelah run ini; `ceiling_nstar.csv` hasil run ulang identik (md5 sama).
