# Ringkasan uji 12: D4 dengan kode nyata (LDPC sindrom, sum-product, multistage 3 plane)

Dibuat otomatis oleh `algoritmabaru/eksperimen/kode_nyata.py`. Aturan dikunci di `PRAREG.md`. Pool HQ: C, E, P, R. 200 urutan pertama uji 10 (seed 20261212), rhat 0.7, K maks 40. Biaya tetap kode nyata 84.2 bit (uji 10: 66.2). Self-check sintetis N=1000, r=0,8: f = 1.152.

## Keputusan

- **Kode nyata, HQ: TIDAK LAYAK** (P = 0.000, median E inf). Uji 10: LAYAK TERBATAS. Klaim uji 10 **tidak bertahan**.
- **Efisiensi kode: dekat ideal** (median f = 1.124).

## Angka pendukung

- Median E: uji 10 16.0, ideal dengan biaya tetap nyata 17.0, kode nyata inf; median tambahan pertemuan berpasangan vs uji 10: inf.
- Median menit kontak inf; median paket Alice inf; kunci/jam (batas duty cycle 636 paket) 0.00.
- Persentil 90 E kode nyata: inf.

File: `per_urutan.csv`.

Keterbatasan: kode dianggap rate-compatible tanpa kerugian (matriks acak tersendiri per m); bisection mengandaikan sukses monoton; mulai dari K ideal (konservatif); LDPC reguler bobot 3 bukan kode optimal; keterbatasan uji 10 tetap berlaku (entropi n_eff x 3 di bawah Eve tren, pertemuan independen, pool HQ kecil, Eve geometri tidak ditangani).
