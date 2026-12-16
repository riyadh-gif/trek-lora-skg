# Ringkasan uji 24: rigor statistik C1/C2

Dibuat otomatis oleh `algoritmabaru/eksperimen/rigor24.py`. Aturan: `PRAREG.md`. Bootstrap klaster 2000 resampel.

## Keputusan

- **L1 (SG11 bukan hasil pemilihan pada data sama):** BOLEH. H_Emax nested 1.815 per pasangan vs SG11 tetap 1.766 vs pembanding terbaik 0.528 (DCT-HP). W terpilih: {'SG13-res': 22}.
- **L2 (keunggulan entropi signifikan):** BOLEH.
- **L3a (Eve-filter E1 lebih buruk dari Bob, SG11-res):** BOLEH.
- **L3b (semua Eve-filter E1-E6):** TIDAK BOLEH.
- **L4 (pembalikan KDR vs entropi signifikan):** BOLEH.

## Bootstrap (selang persentil 95%)

| Statistik | Titik | Selang 95% |
|---|---|---|
| s1 | 1.238 | [0.949; 1.518] |
| s2a | 0.093 | [0.058; 0.119] |
| s2b | -0.061 | [-0.086; -0.038] |
| s3 | 0.167 | [0.124; 0.214] |
| s4 | 1.745 | [1.610; 1.871] |

s1 = H_Emax SG11-res - maks pembanding; s2a/s2b = KDR Eve-filter (E1 / min E1-E6) - KDR Bob pada SG11-res; s3 = KDR Bob SG11-res - KDR Bob SG95; s4 = H_Emax SG11-res - SG95.

## H_Emax per pasangan per kandidat (in-sample)

SG5-res 0.383, SG7-res 1.172, SG9-res 1.670, SG11-res 1.766, SG13-res 1.815, SG15-res 1.679, SG19-res 1.524, SG23-res 1.350, mentah 0.244, SG95 0.020, KAL-smooth 0.000, KAL-detrend 0.414, DCT-HP 0.528
