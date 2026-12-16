# Pra-registrasi: uji 12, rekonsiliasi D4 dengan kode nyata (ditulis 12 Des 2026, sebelum script ditulis dan dijalankan)

Latar: uji 10 menyatakan pool HQ (C, E, P, R) LAYAK TERBATAS (P = 1,00, median 16 pertemuan) dengan kebocoran information spectrum, yaitu dekoder ideal. Uji ini mengganti dekoder ideal dengan kode LDPC dan dekoder sum-product nyata. Pertanyaannya: apakah keputusan itu bertahan.

## Pertanyaan

1. Dengan kode nyata, apakah pool HQ masih mencapai kunci 128 bit dalam 40 pertemuan?
2. Berapa efisiensi kode nyata, f = kebocoran sindrom nyata / kebocoran information spectrum, pada panjang blok gabungan yang benar-benar terjadi?
3. Berapa tambahan pertemuan dibanding uji 10 pada urutan yang sama?

## Kode yang diuji

- Kuantisasi sama dengan uji 10: Savitzky-Golay orde 2 jendela 11, standardisasi, Alice 3 bit equiprobable dari peringkat empiris per pertemuan; residu Bob y distandarkan per pertemuan; pertemuan digabung berurutan.
- Label biner natural; 3 bit-plane, MSB dulu. Dekode multistage: plane k didekode dengan LLR dari P_rhat(q | y) yang dikondisikan pada plane yang sudah didekode, rhat = 0,7 (varian utama uji 10).
- Tiap plane: rekonsiliasi Slepian-Wolf dengan sindrom LDPC acak, bobot kolom 3, sum-product maksimum 60 iterasi. Sukses = plane Bob sama persis dengan plane Alice (di protokol diverifikasi hash).
- Rateless: panjang sindrom m dari grid m_k = ceil(k N / 50), k = 1..49; k = 50 berarti plane dikirim utuh (m = N, selalu sukses). Dipakai m terkecil yang sukses, dicari dengan bisection (anggap sukses monoton terhadap m).

## Neraca bit

- Entropi: sama dengan uji 10 (jumlah n_eff,i x 3).
- Kebocoran: jumlah m tiga plane.
- Biaya tetap sekali (protokol nyata, lebih mahal dari uji 10 karena hingga 50 verifikasi per plane):
  - hash: log2(3 x 50 / eps_rec);
  - transkrip: 3 x log2(51);
  - PA: 2 log2(1/eps_PA);
  - eps_rec = eps_PA = 2^-20.
- Kunci = entropi - kebocoran - biaya tetap; berhenti saat >= 128.

## Simulasi

- Urutan pertemuan: generator dan seed uji 10 (20261212, urutan pembangkitan pool sama), pool HQ, 200 urutan pertama. Perbandingan berpasangan dengan uji 10.
- Per urutan: mulai di K pertama yang memenuhi neraca ideal dengan biaya tetap nyata, lalu naikkan K sampai neraca kode nyata >= 128 atau K = 40.
- Dicatat: E_nyata, E_ideal (biaya tetap nyata), E_uji10 (biaya tetap uji 10), f pada K berhenti, menit kontak, paket Alice (jumlah n + ceil(kebocoran / 160)).

## Aturan keputusan (dikunci, pool HQ, rhat = 0,7)

- Kategori sama dengan uji 10, untuk kode nyata:
  - **LAYAK PRAKTIS:** P(kunci dalam 40) >= 0,9 dan median E <= 10.
  - **LAYAK TERBATAS:** P >= 0,9 dan median E > 10.
  - **TIDAK LAYAK:** P < 0,5.
  - Selain itu: **TIDAK KONKLUSIF**.
- Efisiensi (median f): **dekat ideal** jika <= 1,15, **sedang** jika <= 1,30, **jauh** jika > 1,30.
- Klaim uji 10 **bertahan** jika kategori kode nyata sama dengan uji 10 (LAYAK TERBATAS atau lebih baik).

## Self-check di script

- Chain rule: jumlah kebocoran information spectrum per plane sama dengan `leak_bits` (selisih < 1e-6 bit).
- Sintetis Gaussian (r = 0,8, N = 1000, rhat = 0,8): dekoder mengembalikan ketiga plane dengan benar, dan 1,0 <= f <= 1,6.

## Keterbatasan yang ditulis di ringkasan

- Kode diasumsikan rate-compatible tanpa kerugian: tiap m memakai matriks LDPC acak tersendiri. Kode rate-adaptive nyata (misalnya LDPCA) bisa sedikit lebih buruk.
- Bisection mengandaikan sukses monoton terhadap m.
- Mulai dari K ideal: jika kode nyata kebetulan lebih baik dari ideal pada K lebih kecil, itu tidak terdeteksi (bias konservatif).
- LDPC reguler bobot 3 bukan kode optimal; kode yang lebih baik hanya bisa memperbaiki hasil.
- Keterbatasan uji 10 tetap berlaku: entropi n_eff x 3 di bawah Eve tren, pertemuan independen, pool HQ kecil, Eve geometri tidak ditangani.
