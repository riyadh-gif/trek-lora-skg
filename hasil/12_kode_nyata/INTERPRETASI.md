# Interpretasi uji 12: D4 dengan kode nyata

## Keputusan terkunci (PRAREG.md)

- **Pool HQ (C, E, P, R), kode nyata: TIDAK LAYAK.** 0 dari 200 urutan mencapai kunci 128 bit dalam 40 pertemuan. Uji 10 (dekoder ideal, urutan yang sama): LAYAK TERBATAS, median 16 pertemuan.
- **Klaim uji 10 tidak bertahan.**
- **Efisiensi kode: dekat ideal.** Median f = 1,124 (rentang 1,109-1,142) pada K berhenti, yaitu K = 40 untuk semua urutan. Self-check sintetis (N = 1000, r = 0,8): f = 1,152.

Kegagalan ini bukan karena kodenya buruk. Margin uji 10 terlalu tipis untuk kode nyata mana pun pada panjang blok ini.

## Temuan post hoc (perlu uji terkunci baru sebelum diklaim)

1. **Efisiensi yang dibutuhkan.** Agar kunci 128 bit tercapai dalam 40 pertemuan dengan biaya tetap nyata (84,2 bit), kode harus mencapai f* = (entropi - biaya tetap - 128) / kebocoran ideal. Median f* = 1,066 (rentang 1,042-1,079). Kode yang diuji (1,124) melebihi f* di semua urutan.
2. **Batas asimtotik per sesi.** Tanpa biaya tetap dan dengan pertemuan tak terhingga, syarat kunci positif adalah f < entropi / kebocoran ideal. Nilai per sesi: C 1,143; E 1,042; P 1,169; R 1,106. Dengan f = 1,124, hanya C dan P yang berkontribusi positif; E dan R berkontribusi negatif. Pool C+P saja mungkin akumulatif positif, tetapi lambat. Ini belum diuji, dan f diukur pada gabungan pool, bukan per sesi.
3. **Diagnosis per plane (urutan 0).**
   - MSB: kebocoran ideal sekitar 0,79 bit/sampel, kode nyata sekitar 0,94.
   - Plane tengah dan LSB: ideal 0,86 dan 0,95 bit/sampel, tetapi kode nyata tidak mengompresi sama sekali (m = N).
   - Bit rendah hampir acak terhadap y. Bit-bit ini menambah entropi sekitar 1 bit/sampel, tetapi juga menambah kebocoran sekitar 1 bit/sampel. Hasil bersihnya mendekati 0, dan negatif setelah inefisiensi kode.
4. **Mekanisme.** Penalti kode adalah (f - 1) x H(Q|Y), sedangkan surplus ideal adalah H(Q) - H(Q|Y) dikurangi kerugian n_eff. Pada 3 bit, H(Q|Y) sekitar 2,6 bit/sampel, sedangkan surplusnya hanya 0,11-0,43 bit/sampel. Kuantisasi multi-bit memperbesar penalti inefisiensi. Keunggulan soft 3 bit di uji 04 dan 05 bergantung pada dekoder ideal (f = 1).

## Dampak

- Komponen A (akumulasi D4) dengan 3 bit dan kode nyata: tidak layak.
- Komponen "multi-bit + soft" harus diuji ulang dengan kode nyata, membandingkan 1, 2, dan 3 bit (uji 13). Hipotesis post hoc: bit lebih sedikit, dengan rasio entropi/kebocoran yang lebih besar, lebih tahan terhadap f > 1.
- Angka f* (sekitar 1,07) bisa dilaporkan sebagai syarat efisiensi rekonsiliasi untuk LoRa V2V pada rezim ini.

## Keterbatasan

Berlaku keterbatasan dalam RINGKASAN.md, ditambah:

- f* dan rasio per sesi dihitung dengan kebocoran ideal (information spectrum).
- Diagnosis per plane hanya dari 1 urutan.
