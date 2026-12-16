# Pra-registrasi uji 1 ulang (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

## Tujuan

Uji 1 pertama (`hasil/01_uji_pembunuh`) memakai tren linear tetap, yang menurut uji 2 meninggalkan komponen lambat. Uji ini mengulang pertanyaan RQ3 dengan detrender yang dipilih secara jujur: apakah laju probing memengaruhi entropi per sesi?

## Desain

- Data: 22 sesi `algoritmabaru/dataset`, baris dengan RSSI 0 dibuang (sama dengan uji sebelumnya).
- Laju: k = 1, 2, 3 (interval 2, 4, 6 s). Untuk k > 1, semua fase awal 0..k-1 dipakai dan hasilnya dirata-rata.
- Detrender: 20 konfigurasi yang sama dengan uji 2 (`algoritmabaru/eksperimen/common.py`, CONFIGS). Pada tiap k, hanya konfigurasi yang valid untuk n terkecil di antara sesi yang masuk agregat yang dipakai.
- Pemilihan LOSO per laju: untuk tiap sesi uji dan tiap k, pilih konfigurasi yang memaksimalkan rata-rata margin (batas KDR Clopper-Pearson 99%) pada 21 sesi lain pada k yang sama.
- Sesi dengan n < 8 pada salah satu fase di k = 3 dikeluarkan dari agregat (sama dengan uji sebelumnya: diperkirakan N, Q, U, V).

## Metrik

- Primer: R = H_tot(2 s) / H_tot(6 s), dengan H_tot = n x Hmin (AR(1) Gaussian), dirata-rata antar fase. Median antar sesi yang masuk agregat.
- Sekunder (deskriptif, tidak menentukan keputusan): margin per sampel dan margin total n x (Hmin - h(KDR atas)) per k; jumlah sesi dengan margin positif per k; resiprositas residu per k.

## Aturan keputusan (dikunci)

- **Laju probing tidak berpengaruh** (entropi per sesi ditentukan lintasan): median R < 1,5.
- **Laju probing berpengaruh** (probing lebih cepat menambah entropi hampir sebanding jumlah sampel): median R > 2,5.
- Selain itu: **tidak konklusif**.

Kondisi "autokorelasi turun" dari uji pertama tidak dipakai, karena dengan detrender high-pass autokorelasi sudah mendekati nol di semua laju.

## Catatan

- Interpretasi apa pun setelah hasil keluar ditulis terpisah dan diberi label post hoc.
- Hmin dari AR(1) memperlakukan autokorelasi negatif (artefak high-pass) sebagai prediktabilitas; ini konservatif.
