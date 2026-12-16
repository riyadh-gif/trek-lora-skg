# Pra-registrasi: uji 21, validasi eksternal RSSignal-LoRa (ditulis 13 Des 2026, setelah file diunduh, sebelum isinya dianalisis)

## Data

- Sumber: repositori GitHub oliveiraleo/RSSignal-LoRa (lisensi MIT), folder dataset-files.
- Disimpan di `algoritmabaru/dataset_eksternal/rssignal_raw/` dan diperlakukan sebagai data. Script repo tidak dijalankan.
- Lima sesi DeOliveira2022: estatica1-3, lenta, rapida. Masing-masing sekitar 500 pasangan (kolom GW RSSI, ED RSSI).
  - README repo memberi label mobilitas "lenta = High mobility" dan "rapida = Low mobility", kemungkinan tertukar. Label dilaporkan apa adanya.
- **Peran:** Alice = GW, Bob = ED. Baris non-numerik dibuang, dan jumlahnya dilaporkan.
- Interval probing, SF, dan BW tidak diketahui dari file. Dilaporkan sebagai keterbatasan.

## Pipeline

PROP beku sama dengan uji 19:

- SG11-res, m = 3, multistage MSB dulu.
- Kode nyata irr dengan BP 300 dan bisection grid 50.
- rhat = median LOSO r residu di antara 5 sesi, diklip ke [0,05; 0,99].
- **Entropi:** ESC v1 E1 dan E-max, dengan tren dari RSSI sesi itu sendiri.
- fixed(3).
- Juga dihitung l batas NA dan l kebocoran ideal.

**Sekunder:** seleksi ekskursi f = 0,3 dengan dua akuntansi uji 22.

## Aturan keputusan (dikunci)

- **Z1, "kunci 128 bit tersertifikasi dengan kode nyata pada data eksternal".** Laporkan jumlah sesi dengan l_nyata(E1) >= 128. Klaim boleh jika >= 1 sesi. Z1-robust: sama dengan E-max.
- **Z2, "peta uji 19 memprediksi data nyata".** Deskriptif. Untuk setiap sesi, bandingkan (r residu, n) dengan frontier uji 19 (r residu >= 0,98 untuk n = 400) dan hasil l nyata. Klaim "konsisten" jika semua sesi di luar frontier memberi l < 128, dan semua sesi di dalam frontier memberi l >= 128.
- **Z3, sekunder seleksi ekskursi.** Jumlah sesi dengan l >= 128, untuk setiap akuntansi.

## Keterbatasan

- Bukan kendaraan.
- Konfigurasi radio tidak diketahui.
- Tidak ada Eve terukur.
- Sesi sedikit (5), sehingga rhat LOSO kasar.
