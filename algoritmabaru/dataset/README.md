# Dataset algoritma baru

Sumber: repo publik paper [8] (Yuliana 2026, IJIES, DOI 10.22266/ijies2026.1231.72), `Data Paper/Dataset/paper_skg_v1.0` (tag v1.0, commit 07edbb9). Dibangun ulang dengan `../prepare_dataset.py`; md5 tiap file sumber ada di `manifest.csv`.

## Isi

- `manifest.csv`: 22 sesi (A-J V2I, K-V V2V) dengan situs, link, mobilitas, kecepatan, rentang round, jumlah baris, jumlah pasangan valid, dan file sumber.
- `ab/<sesi>.csv`: kolom `round, rssi_alice, rssi_bob` (dBm). `rssi_alice` = RSSI paket Bob yang diterima Alice; `rssi_bob` = RSSI paket Alice yang diterima Bob. Nilai 0 = paket hilang, belum dibuang.
- `eve/<sesi>.csv`: hanya 6 sesi dengan baris Eve sejajar per round (B, C, D, L, M, N). Kolom `round, eve_rssi_of_alice, eve_rssi_of_bob`.

## Catatan

- Probing 2 s nominal; tidak ada timestamp, GPS, atau jarak.
- Eve: node pasif diam di rute, di antara posisi awal Alice dan Bob ([8] Sec. 4.2); jarak pasti tidak dicatat.
- File Eve sesi K di repo adalah salinan sesi L, jadi K tidak punya file Eve di sini.
- File sesi L dan file Eve milik Dary berbeda dari versi repo; dataset ini memakai versi repo [8].
- Trace yang tumpang tindih (A/C, B/D, K/L) sudah dipotong sesuai kolom `rounds` repo.
