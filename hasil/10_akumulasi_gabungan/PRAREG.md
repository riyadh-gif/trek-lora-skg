# Pra-registrasi: komponen A versi D4, rekonsiliasi rateless gabungan (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

Latar: uji 09 menunjukkan rekonsiliasi per pertemuan (D2) tidak layak, karena biaya tetap per pertemuan lebih besar dari informasi. Rancangan revisi: `PaperBaru/JantungPaper/Jantung_Paper.md` Sec. 11.

## Pertanyaan

1. Dengan rekonsiliasi rateless SEKALI atas gabungan pertemuan, berapa pertemuan yang dibutuhkan untuk kunci 128 bit?
2. Berapa penalti karena Bob tidak tahu r tiap pertemuan (LLR tidak cocok)?
3. Berapa lama residu mentah harus disimpan (jendela risiko), dan berapa kunci per jam yang muat dalam duty cycle?

## Protokol D4 yang dimodelkan

1. Tiap pertemuan i: kedua pihak membuang tren (Savitzky-Golay orde 2, jendela 11) dan menstandarkan residunya sendiri.
2. Alice mengkuantisasi 3 bit equiprobable berdasarkan peringkat empiris residunya. Bob menyimpan residu kontinu y. Keduanya disimpan lokal.
3. Setelah E pertemuan: rekonsiliasi rateless sekali atas gabungan, maksimum R = 8 putaran, lalu PA sekali.

## Neraca bit (dihitung dari data lapangan, bukan dari model r)

- **Entropi:** jumlah n_eff,i x 3 (n_eff sama dengan uji 05 dan 09).
- **Kebocoran rekonsiliasi:** jumlah atas semua sampel nyata dari -log2 P_rhat(q_A | y_B) (pendekatan information spectrum untuk dekoder rateless dengan metrik tidak cocok), ditambah log2(R / eps_rec) bit hash dan log2(R + 1) bit transkrip.
  - P_rhat(q | y) = Phi((t_{q+1} - rhat y)/s) - Phi((t_q - rhat y)/s), dengan s = sqrt(1 - rhat^2) dan t = ambang Gaussian equiprobable 3 bit.
- **Kunci:** entropi - kebocoran - 2 log2(1/eps_PA), dengan eps_rec = eps_PA = 2^-20.
- Catatan: kebocoran dijumlah per sampel nyata (n), sedangkan entropi per sampel efektif (n_eff). Ini lebih ketat dari uji 05.

## Varian rhat (LLR Bob)

- **Utama:** rhat = 0,7 tetap untuk semua pertemuan. Bob tidak tahu r.
- **Sensitivitas:** rhat = 0,5 dan rhat = 0,9.
- **Orakel:** rhat = r_i, dengan r_i korelasi residu sesi. Batas atas, tidak realistis.
- **D4 + gate orakel:** hanya pertemuan dengan r_i >= 0,5 yang dimasukkan, dengan biaya 1 bit per pertemuan. Referensi saja, karena gate ini butuh pengetahuan r.

## Simulasi

- 20000 urutan, seed 20261212. Pertemuan ditarik dengan pengembalian dari pool. Bilangan acak sama untuk semua varian. Batas K = 40 pertemuan.
- Urutan berhenti saat kunci >= 128.
- Dicatat:
  - E (jumlah pertemuan = jendela penyimpanan dalam satuan pertemuan) dan menit kontak (jumlah n x 2 s).
  - Paket Alice = jumlah n_i + ceil(bit kebocoran rekonsiliasi / 160).
  - Kunci per jam (batas atas duty cycle) = 636 / median paket Alice.
- Pool:
  - **TANPA_GEOM:** 22 sesi tanpa N, O, J, H (uji 06).
  - **HQ:** sesi TANPA_GEOM dengan r_i >= 0,7 (skenario konvoi berkualitas).
  - **ALL22** (sensitivitas).

## Aturan keputusan (dikunci; D4 utama rhat = 0,7, tanpa gate)

Diterapkan terpisah untuk pool TANPA_GEOM dan HQ:

- **LAYAK PRAKTIS:** P(kunci dalam 40 pertemuan) >= 0,9 DAN median E <= 10.
- **LAYAK TERBATAS:** P(kunci dalam 40) >= 0,9 DAN median E > 10.
- **TIDAK LAYAK:** P(kunci dalam 40) < 0,5.
- Selain itu: **TIDAK KONKLUSIF**.

Kriteria pendukung:

- **Penalti LLR tidak cocok kecil** jika median E(rhat 0,7) / median E(orakel) <= 1,2 (pada urutan yang sukses di keduanya). **Besar** jika > 1,5.
- Bandingkan median E dengan batas ideal post hoc uji 09 (sekitar 22 untuk TANPA_GEOM). Ini deskriptif.

## Self-check di script

- Data sintetis Gaussian (r = 0,8, n besar, rhat = r): kebocoran per sampel mendekati H dari `hv_soft(0.8, 3)` (selisih < 0,02 bit).
- rhat tidak cocok menaikkan kebocoran per sampel dibanding rhat = r pada data sintetis yang sama.

## Keterbatasan yang ditulis di ringkasan

- Information spectrum adalah pendekatan dekoder ideal, bukan kode rateless nyata.
- Model entropi n_eff x 3 dengan Eve tren.
- Pertemuan independen dari pasangan yang sama, dengan distribusi dari 22 sesi pasangan berbeda. Pool HQ hanya 4 sampai 5 sesi.
- Kuantisasi Alice memakai peringkat in-sample.
- Eve geometri tidak ditangani.
