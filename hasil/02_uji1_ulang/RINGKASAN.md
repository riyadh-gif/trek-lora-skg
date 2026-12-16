# Ringkasan uji 1 ulang

Dibuat otomatis oleh `algoritmabaru/eksperimen/uji1_ulang.py`. Aturan keputusan dikunci di `PRAREG.md` sebelum script ditulis.

Sesi dalam agregat: 18 (dikeluarkan karena n < 8 pada 6 s: N, Q, U, V).

| Interval | Konfigurasi valid | n (median) | r_res | rho1 | Hmin/sampel | KDR | KDR atas 99% | H_tot | Margin total | Sesi margin > 0 | Detrender terpilih LOSO |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 s | 20 | 36.5 | 0.47 | -0.04 | 0.93 | 0.33 | 0.52 | 33.66 | -2.52 | 0 | movavg 7 |
| 4 s | 20 | 18.2 | 0.63 | -0.10 | 0.82 | 0.28 | 0.56 | 14.74 | -2.94 | 0 | movavg 5 |
| 6 s | 18 | 12.2 | 0.78 | 0.10 | 0.86 | 0.30 | 0.62 | 10.70 | -1.78 | 0 | movavg 5 |

- Median R = H_tot(2 s) / H_tot(6 s) = **3.13** (rentang 2.05 sampai 4.29). Laju tidak berpengaruh memprediksi R mendekati 1; sampel independen memprediksi R mendekati 3.
- Aturan: median R < 1,5 berarti laju tidak berpengaruh; > 2,5 berarti laju berpengaruh; selain itu tidak konklusif.
- **Keputusan: LAJU PROBING BERPENGARUH**

File: `uji1_ulang.csv`, `uji1_ulang.png`.

Keterbatasan: Hmin dari AR(1) Gaussian dan kuantisasi 1 bit adalah model orde pertama; laju lebih cepat dari 2 s tidak bisa diuji; konfigurasi Savitzky-Golay jendela besar tidak valid pada 6 s sehingga himpunan kandidat berbeda antar laju.

## Catatan run

Hasil di atas sudah memakai perbaikan bug kebocoran (`leak(p)` = 1 bit jika batas atas KDR >= 0,5; lihat `hasil/01_uji_pembunuh/RINGKASAN.md`). Run sebelum perbaikan memberi median R yang sama (3,13) tetapi 6 sesi "positif" pada 6 s yang ternyata artefak bug (fase dengan KDR 0,5 dan batas atas sekitar 0,8).

## Interpretasi (ditulis SETELAH melihat hasil; bukan bagian keputusan yang dikunci)

1. **Probing lebih cepat menambah entropi hampir sebanding jumlah sampel** (median R 3,13, rentang 2,05-4,29) setelah detrender dipilih LOSO. Ini mendukung saran [8] Sec. 6 dari sisi entropi, dalam rentang 2-6 s.
2. **Entropi bukan hambatannya.** Hmin per sampel 0,82-0,93 di semua laju, tetapi KDR residu median 0,28-0,33 dan batas atas 99% 0,52-0,62. Kebocoran rekonsiliasi menghabiskan hampir seluruh entropi; tidak ada sesi bermargin positif di laju mana pun.
3. **Kriteria LOSO cenderung memilih keacakan, bukan kecocokan.** Saat hampir semua batas atas KDR >= 0,5, kebocoran terpotong di 1 bit dan memaksimalkan margin sama dengan memaksimalkan Hmin. LOSO memilih moving average (high-pass kuat) dengan resiprositas residu median hanya 0,47 pada 2 s. Kriteria pemilihan perlu diganti (misalnya margin dengan KDR titik, atau fungsi yang juga memberi bobot pada KDR) pada eksperimen berikutnya, dengan aturan dikunci lebih dulu.
4. **Margin total kurang negatif pada 6 s** hanya karena n lebih kecil (margin total kira-kira -n(1 - Hmin) saat kebocoran terpotong), bukan karena 6 s lebih baik.
