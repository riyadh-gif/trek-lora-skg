# Ringkasan uji 23: detrend minimax terhadap Eve-filter (ESC v2)

Dibuat otomatis oleh `algoritmabaru/eksperimen/minimax23.py`. Aturan: `PRAREG.md`. Bootstrap 2000.

## Keputusan

- **M1 (detrend minimax aman terhadap semua Eve-filter):** TIDAK BOLEH. Gap Eve-filter nested -0.048 (selang 95% [-0.072; -0.027]); H2 nested 1.815 per pasangan. Terpilih: {'SG13-res': 22}.
- **M2 (ESC v2 vs v1 sebagai penduga gap Eve-filter, Spearman antar-kandidat):** v2 0.140, v1 0.140.

## Per kandidat (in-sample, deskriptif)

| Praproses | H2 per pasangan | H v1 E-max | KDR Bob | KDR Eve-filter (min) | Gap |
|---|---|---|---|---|---|
| SG5-res | 0.383 | 0.383 | 0.440 | 0.274 | -0.165 |
| SG7-res | 1.172 | 1.172 | 0.432 | 0.335 | -0.097 |
| SG9-res | 1.670 | 1.670 | 0.428 | 0.364 | -0.065 |
| SG11-res | 1.766 | 1.766 | 0.428 | 0.367 | -0.061 |
| SG13-res | 1.815 | 1.815 | 0.410 | 0.361 | -0.048 |
| SG15-res | 1.679 | 1.679 | 0.407 | 0.364 | -0.043 |
| SG19-res | 1.524 | 1.524 | 0.397 | 0.354 | -0.043 |
| SG23-res | 1.350 | 1.350 | 0.383 | 0.350 | -0.034 |
| KAL0.003-res | 0.363 | 0.363 | 0.321 | 0.276 | -0.045 |
| KAL0.01-res | 0.414 | 0.414 | 0.328 | 0.271 | -0.057 |
| KAL0.03-res | 0.510 | 0.510 | 0.342 | 0.290 | -0.052 |
| KAL0.1-res | 0.733 | 0.733 | 0.347 | 0.309 | -0.038 |
