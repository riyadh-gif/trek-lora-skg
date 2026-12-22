# TREK: entropy-certified secret key generation for vehicular LoRa links

Code, data and results for the manuscript "Beyond matching keys: entropy-certified secret key generation for vehicular LoRa links" (submitted to Jurnal RESTI).

TREK (Trend-Removed, Entropy-certified Key generation) takes the Savitzky-Golay residual of the RSSI, quantizes it into equiprobable levels, reconciles the levels with syndrome LDPC codes, and issues a key only when a finite-sample certificate of Eve-conditioned min-entropy, net of every public message, reaches 128 bits.

## Contents

| Path | What it holds |
|---|---|
| `algoritmabaru/dataset/` | The 22 field sessions of LoRa V2I (A to J) and V2V (K to V) RSSI used in the paper, with `manifest.csv` and a README (in Indonesian) |
| `algoritmabaru/prepare_dataset.py` | Rebuilds `dataset/` from the public repository of the original measurement campaign |
| `algoritmabaru/dataset_eksternal/` | Five sessions of the RSSignal-LoRa dataset by de Oliveira et al., redistributed under its MIT licence |
| `algoritmabaru/eksperimen/` | Evaluation scripts, one per test, plus shared code in `common.py` |
| `hasil/` | Outputs of every test; folders 02 to 26 (except 20) also hold the rules (`PRAREG.md`) fixed before the test was run |

Comments and internal notes are in Indonesian; file and folder names follow the test numbers below.

## Synthetic session generator

`gen(r, n, g)` in `algoritmabaru/eksperimen/wilayah_operasi.py` draws a synthetic session of `n` RSSI pairs whose residual Alice-Bob correlation is `r`, calibrated to the field sessions. `gen_v` in `kunci_robust.py` adds the mismatched variants (Student-t innovations, rounding to 1 dBm).

## Where the numbers in the paper come from

The manuscript reports the revised analysis (min-entropy certificate, eavesdropper set E-max = {E1, E3, E6}), stored in `hasil/27_revisi/`. These runs set the environment variable `TREK_REV=1`; without it the scripts reproduce the earlier results in `hasil/<nn>_*/`.

| Paper | Script | Output |
|---|---|---|
| Section 3.1, Tables 2 and 3: ranking of preprocessing designs | `baseline.py` (test 15), `eve_robust.py` (16), `kdr_eve.py` (17), `ekskursi.py` (22), `minimax23.py` (23), `rigor24.py` (24), `lisk_emax27.py` | `hasil/27_revisi/15_*`, `16_*`, `17_*`, `22_*`, `23_*`, `24_*` |
| Section 3.2: one encounter on field data | `eve_terukur.py` (14) | `hasil/27_revisi/14_*` |
| Section 3.2, Figure 7: operating region on synthetic sessions | `wilayah_operasi.py` (19) | `hasil/27_revisi/19_*` |
| Section 3.2, Table 4: end-to-end keys | `kunci_e2e.py` (25) | `hasil/27_revisi/25_*` |
| Section 3.2: model mismatch | `kunci_robust.py` (26) | `hasil/27_revisi/26_*` |
| Section 3.2: external dataset | `eksternal.py` (21) | `hasil/27_revisi/21_*` |
| Section 3.3, Table 5: accumulation and duty cycle | `kode_baik.py` (18), `akumulasi_analitik27.py`, `duty_cycle18.py` | `hasil/27_revisi/18_*` |

Tests 01 to 13 and 20 are earlier development stages, kept for transparency.

## Running

Python 3.14 with NumPy, SciPy and Matplotlib (`requirements.txt`). From `algoritmabaru/eksperimen/`:

```
# PowerShell
$env:TREK_REV = "1"
python wilayah_operasi.py ../dataset ../../hasil/27_revisi/19_wilayah_operasi 20

# bash
TREK_REV=1 python wilayah_operasi.py ../dataset ../../hasil/27_revisi/19_wilayah_operasi 20
```

The first lines of each script give its usage and the rule file it follows.

### Note on hash seeds

In `kunci_e2e.py` the seeds of the verification tag and of the privacy-amplification hash come from a constant (`PUB = 20261225`) combined with the purpose, session index and bit-plane, so that every run reproduces the paper. The seeds never depend on the key bits, which come from a separate generator, so the 2^-t collision bound of the universal tag still holds in these experiments. A deployed system should not reuse a fixed constant: Alice should draw a fresh random seed for every session and announce it over the public channel, as Section 2 of the paper describes.

## Data provenance

The field sessions were recorded at three sites in East Java, Indonesia (Pakuwon, Dharmahusada and Pondok Candra), with vehicles at 20 and 30 km/h, and were first published with M. Yuliana et al., "Adaptive secret key generation from sparse RSSI observations for LoRa-based vehicular communications," Int. J. Intell. Eng. Syst., vol. 19, no. 12, pp. 1553–1579, 2026, doi: 10.22266/ijies2026.1231.72 (raw files: https://github.com/mahyaSjaaa/paper_skg, tag v1.0). `manifest.csv` lists the MD5 of every source file.

The external sessions come from https://github.com/oliveiraleo/RSSignal-LoRa (MIT licence, `algoritmabaru/dataset_eksternal/LICENSE-RSSignal-LoRa`).

## Licence

- Code: MIT (`LICENSE`).
- Field dataset in `algoritmabaru/dataset/` and results in `hasil/`: CC BY 4.0 (`LICENSE-DATA`).
- External dataset: the MIT licence of its authors (see above).

## Citation

If you use the code or data, please cite the paper above and the IJIES paper that first published the field sessions.
