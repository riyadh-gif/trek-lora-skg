# Ringkasan uji 26: ketahanan kunci TREK terhadap salah-model (sintetis)

Dibuat otomatis oleh `algoritmabaru/eksperimen/kunci_robust.py`. Aturan dikunci di `PRAREG.md`. Sel r_e 0.98, n 400, 20 sesi per varian; std residu lapangan untuk Q1 = 4.425 dB.

## Keputusan

- **Cek silang V0 = uji 25 (status dan panjang):** sesi berbeda 0.
- **R1 (kunci identik, semua varian):** BOLEH.
- **R2 (sesi berkunci >= 16/20):** V0 TIDAK BOLEH, T4 TIDAK BOLEH, RLO TIDAK BOLEH, RHI TIDAK BOLEH, Q1 TIDAK BOLEH, W TIDAK BOLEH.
- **R3 (tidak ada definisi Eve di atas pita atas):** BOLEH. Pelanggaran: tidak ada.

## Per varian

| Varian | rhat Bob | r residu (median) | sesi berkunci | K_A = K_B | tag lolos, label beda | median panjang (bit) | total bit | Eve per definisi (min-maks) | pita atas | Eve plane persis (maks) | R2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V0 | 0.9816 | 0.9821 | 2/20 | 2/2 | 0 | 212 | 425 | 0.4729-0.5129 | 0.5728 | 0 | TIDAK BOLEH |
| T4 | 0.9817 | 0.9825 | 2/20 | 2/2 | 0 | 217 | 434 | 0.4885-0.5092 | 0.5720 | 0 | TIDAK BOLEH |
| RLO | 0.9616 | 0.9821 | 0/20 | 0/0 | 0 | 0 | 0 | nan-nan | nan | 0 | TIDAK BOLEH |
| RHI | 0.9900 | 0.9821 | 0/20 | 0/0 | 0 | 0 | 0 | nan-nan | nan | 0 | TIDAK BOLEH |
| Q1 | 0.9782 | 0.9789 | 2/20 | 2/2 | 0 | 176 | 352 | 0.4375-0.5312 | 0.5800 | 0 | TIDAK BOLEH |
| W | 0.9579 | 0.9797 | 0/20 | 0/0 | 0 | 0 | 0 | nan-nan | nan | 0 | TIDAK BOLEH |

## NIST SP 800-22 (deskriptif, gabungan K_A per varian)

| Varian | bit | monobit | block frequency (M = 128) | runs | approximate entropy (m = 2) |
|---|---|---|---|---|---|
| V0 | 425 | kurang dari 1000 bit, tidak diuji | | | |
| T4 | 434 | kurang dari 1000 bit, tidak diuji | | | |
| RLO | 0 | kurang dari 1000 bit, tidak diuji | | | |
| RHI | 0 | kurang dari 1000 bit, tidak diuji | | | |
| Q1 | 352 | kurang dari 1000 bit, tidak diuji | | | |
| W | 0 | kurang dari 1000 bit, tidak diuji | | | |

File: `per_sesi.csv`, `ringkasan.csv`. Batas: lihat PRAREG.md.
