# Pra-registrasi: komponen A, akumulasi kunci tersertifikasi lintas pertemuan (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

Rancangan: `PaperBaru/JantungPaper/Jantung_Paper.md` Sec. 11.

## Pertanyaan

1. Berapa pertemuan (dan menit kontak) yang dibutuhkan untuk kunci 128 bit dengan akumulasi?
2. Apakah satu pertemuan saja pernah cukup?
3. Berapa penalti rekonsiliasi per pertemuan (D2) dibanding rekonsiliasi gabungan (D3)?
4. Berapa kunci per jam yang muat dalam duty cycle 1% (636 paket per node per jam)?

## Data dan model per pertemuan

- Pertemuan = satu sesi dari 22 sesi [8], residu Savitzky-Golay orde 2 jendela 11 (Eve tren). r_i = korelasi residu Alice-Bob, n_eff,i = n_i (1 - rhoA rhoB)/(1 + rhoA rhoB) dengan batas bawah 3 (sama dengan uji 05).
- Skema utama soft 3 bit; pembanding hard 1 bit. (H, V) dari `hv_soft` dan `hv_hard` (sama dengan uji 05).
- Parameter: K = 20 pertemuan maksimum (cap; juga pembagi anggaran eps), eps_rec = eps_PA = 2^-20, R = 8 putaran rateless, target 128 bit.
  - z_K = Q^-1(eps_rec / K); t_K = log2(K / eps_rec) bit hash per pertemuan; transkrip ACK/NACK log2(R + 1) bit per pertemuan; PA 2 log2(1/eps_PA) = 40 bit sekali.

## Desain yang dibandingkan

- **D2 (usulan): rekonsiliasi rateless per pertemuan + gate transkrip + PA sekali.**
  - Kontribusi c_i = n_eff,i (m - H(r_i)) - z_K sqrt(n_eff,i V(r_i)) - t_K - log2(R + 1).
  - r_i titik estimasi, karena kebocoran rateless diukur, bukan ditebak.
  - Pertemuan disimpan jika c_i > 0, dibuang jika tidak.
  - Kunci = jumlah c_i yang disimpan - 40.
- **D2-konservatif (sensitivitas):** sama dengan D2, tetapi H dan V dihitung pada batas bawah 99% r (Fisher z, n_eff) per pertemuan.
- **D0 (praktik literatur): satu pertemuan saja.** Rumus D2 dengan K = 1, kunci = c_i - 40. Dihitung per sesi.
- **D3 (pembanding optimistis): simpan mentah, rekonsiliasi gabungan sekali.**
  - Estimasi parameter oracle tanpa biaya sampel. r_lo,i memakai Fisher z dengan z_PE = Q^-1(0,01 / K) (Bonferroni).
  - Pertemuan disimpan jika r_lo,i > 0, dengan biaya keputusan 1 bit per pertemuan.
  - Kunci = jumlah n_eff,i (m - H(r_lo,i)) - z_rec sqrt(jumlah n_eff,i V(r_lo,i)) - t_1 - jumlah gate - 40, dengan z_rec = Q^-1(eps_rec) dan t_1 = log2(1/eps_rec).

## Simulasi

- 20000 urutan pertemuan, seed 20261212. Pertemuan ditarik acak dengan pengembalian dari pool. Bilangan acak yang sama dipakai untuk semua desain.
- Urutan berhenti saat kunci >= 128 atau setelah K pertemuan.
- Dicatat per urutan:
  - E = jumlah pertemuan.
  - Menit kontak = jumlah n_i x 2 s / 60.
  - Paket Alice = jumlah (n_i + ceil(bit sindrom udara_i / 160)).
    - Bit sindrom udara_i = (n_i / n_eff,i) x min(kebocoran_i, n_eff,i m) + t_K.
    - Kebocoran_i = n_eff,i H + z_K sqrt(n_eff,i V).
    - Pertemuan yang dibuang tetap memakan waktu udara sampai titik abort.
- Pool utama TANPA_GEOM: 22 sesi tanpa N, O, J, H (gugur oleh Eve geometri, uji 06). Sensitivitas: pool ALL22, K = 10 dan 40, D2-konservatif.

## Aturan keputusan (dikunci; D2, soft 3 bit, pool TANPA_GEOM, K = 20)

- **A LAYAK:** P(kunci tercapai dalam K) >= 0,9 DAN median E <= 10.
- **A TIDAK LAYAK:** P(kunci tercapai dalam K) < 0,5.
- Selain itu: **A TERBATAS**.

Kriteria pendukung (dilaporkan, dengan ambang dikunci):

- **Akumulasi diperlukan** jika 0 sesi mencapai 128 bit dengan D0.
- **Rekonsiliasi per pertemuan memadai** jika median E(D2) / median E(D3) <= 1,5. **Penalti besar** jika > 2. Median dihitung atas urutan yang mencapai kunci pada kedua desain.
- **Soft perlu dalam akumulasi** jika P(capai) hard 1 bit < P(capai) soft 3 bit - 0,2, atau median E(hard) / median E(soft) >= 1,5.
- **Kunci per jam (batas atas duty cycle)** = 636 / median paket Alice per kunci. Dilaporkan tanpa ambang. Frekuensi pertemuan tidak dimodelkan.

## Keterbatasan yang ditulis di ringkasan

- Pendekatan normal orde kedua, bukan kode rateless nyata.
- Pertemuan dianggap independen dan berasal dari pasangan yang sama. Distribusinya diambil dari 22 sesi pasangan berbeda.
- Pool TANPA_GEOM ditentukan post hoc dari uji 06.
- Eve geometri tidak ditangani (Sec. 1b).
