# Pra-registrasi: uji 16, robustness temuan T4 terhadap definisi Eve (ditulis 13 Des 2026, sebelum script ditulis dan dijalankan)

## Masalah

ESC v1 mendefinisikan Eve tren sebagai tren SG(2,11), padahal metode usulan memakai residu SG11. Akibatnya, keunggulan SG11-res bisa muncul karena konstruksi (sirkular). Uji ini mengulang perhitungan H per pasangan dari Gerbang 2 dengan definisi Eve lain.

## Desain

- **Preprocessing:** enam varian yang sama dengan Gerbang 2. Penghalus: SG95, KAL-smooth. Residu: KAL-detrend, DCT-HP, SG11-res. Pembanding: mentah.
- **Definisi Eve tren** (tren dari RSSI mentah Alice dan Bob, dua regresor):
  - E1 SG(2,11), sama dengan ESC v1;
  - E2 SG(2,7);
  - E3 SG(2,15);
  - E4 moving average 9;
  - E5 tren local-level Kalman (q = 0,01);
  - E6 polinomial orde 2 per sesi;
  - E-max: per sesi, Eve memilih definisi E1-E6 yang memberi H terkecil.
- **Eve terukur:** pool EVE6 (B, C, D, L, M, N). Baris dengan nol di salah satu dari empat kolom dibuang. Eve memilih preprocessing deretnya sendiri yang memberi R terbesar, dari {mentah, SG11-res, SG95, KAL-smooth}.
- **Rumus H:** sama dengan ESC v1, yaitu n_eff,AB x H_3(R_up) dengan R_up batas atas 99%.
- **Pool:** ALL22 (primer), TANPA_GEOM, HQ.
- **Anggaran PROP-ideal:** dihitung ulang di setiap definisi Eve. Kebocoran ideal information spectrum sama dengan Gerbang 2 (rhat LOSO dalam pool).

## Aturan keputusan (dikunci)

- **T4-robust.** "Detrending lebih baik dari penghalusan" boleh ditulis sebagai temuan robust jika, pada ALL22, min H per pasangan atas desain residu > max atas desain penghalus, untuk setiap definisi E1-E6, untuk E-max, dan untuk Eve terukur (EVE6).
  - Jika gagal di sebagian definisi, ditulis bersyarat, dengan menyebut definisi yang gagal.
- **T4-SG11.** "SG11-res tertinggi" boleh jika SG11-res punya H per pasangan tertinggi di semua definisi E1-E6 dan E-max (ALL22).
  - Jika gagal, naskah tidak mengklaim SG11 terbaik. Yang ditulis adalah desain yang menang per definisi.
- **T3-robust.** Klaim anggaran berhingga PROP-ideal di HQ dipertahankan hanya jika n* berhingga di E-max.

## Keterbatasan

- Model Gaussian.
- Regresi dua regresor pada sesi pendek bisa melebih-lebihkan R. Ini merugikan semua desain secara sama.
- Eve terukur hanya 6 sesi.
