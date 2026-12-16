# Ringkasan uji 26: ketahanan kunci TREK terhadap salah-model (sintetis)

Dibuat otomatis oleh `algoritmabaru/eksperimen/kunci_robust.py`. Aturan dikunci di `PRAREG.md`. Sel r_e 0.98, n 400, 20 sesi per varian; std residu lapangan untuk Q1 = 4.425 dB.

## Keputusan

- **Cek silang V0 = uji 25 (status dan panjang):** sesi berbeda 0.
- **R1 (kunci identik, semua varian):** BOLEH.
- **R2 (sesi berkunci >= 16/20):** V0 BOLEH, T4 BOLEH, RLO BOLEH, RHI BOLEH, Q1 BOLEH, W BOLEH.
- **R3 (tidak ada definisi Eve di atas pita atas):** BOLEH. Pelanggaran: tidak ada.

## Per varian

| Varian | rhat Bob | r residu (median) | sesi berkunci | K_A = K_B | tag lolos, label beda | median panjang (bit) | total bit | Eve per definisi (min-maks) | pita atas | Eve plane persis (maks) | R2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V0 | 0.9816 | 0.9821 | 20/20 | 20/20 | 0 | 359 | 7612 | 0.4968-0.5141 | 0.5172 | 0 | BOLEH |
| T4 | 0.9817 | 0.9825 | 20/20 | 20/20 | 0 | 392 | 7537 | 0.4902-0.5064 | 0.5173 | 0 | BOLEH |
| RLO | 0.9616 | 0.9821 | 20/20 | 20/20 | 0 | 340 | 7004 | 0.4961-0.5104 | 0.5179 | 0 | BOLEH |
| RHI | 0.9900 | 0.9821 | 20/20 | 20/20 | 0 | 356 | 7652 | 0.4961-0.5044 | 0.5171 | 0 | BOLEH |
| Q1 | 0.9782 | 0.9789 | 20/20 | 20/20 | 0 | 339 | 7221 | 0.4959-0.5113 | 0.5177 | 0 | BOLEH |
| W | 0.9579 | 0.9797 | 20/20 | 20/20 | 0 | 308 | 6461 | 0.4933-0.5044 | 0.5187 | 0 | BOLEH |

## NIST SP 800-22 (deskriptif, gabungan K_A per varian)

| Varian | bit | monobit | block frequency (M = 128) | runs | approximate entropy (m = 2) |
|---|---|---|---|---|---|
| V0 | 7612 | 0.371 | 0.915 | 0.296 | 0.511 |
| T4 | 7537 | 0.827 | 0.916 | 0.029 | 0.132 |
| RLO | 7004 | 0.720 | 0.507 | 0.520 | 0.527 |
| RHI | 7652 | 0.837 | 0.981 | 0.749 | 0.980 |
| Q1 | 7221 | 0.487 | 0.276 | 0.958 | 0.805 |
| W | 6461 | 0.700 | 0.583 | 0.511 | 0.932 |

File: `per_sesi.csv`, `ringkasan.csv`. Batas: lihat PRAREG.md.
