# Rossi et al. (2020) from PhysioNet MMASH

Tests the findings of [Rossi et al. (2020)](https://doi.org/10.3390/s20247122) on
[PHYSIONET:mmash](https://physionet.org/content/mmash/1.0.0/) 1.0.0: how well SDNN, rMSSD and band
powers of windows of 4 min to 30 s, with up to 70% of the beats missing, estimate those of 5 min.

| Claim | Outcome |
|---|---|
| 6130 windows of 5 min | Reproduced (assumption) |
| 2.18 ± 1.29% of beats flagged | Not reproduced |
| Mean SDNN by window (Table 1) | Partially reproduced |
| SDNN agreement, 0% missing | Partially reproduced |
| SDNN agreement, 70% missing | Partially reproduced (assumption) |
| Mean rMSSD by window (Table 2) | Partially reproduced (assumption) |
| rMSSD agreement, 0% missing | Partially reproduced |
| rMSSD agreement, 70% missing | Partially reproduced (assumption) |
| SDNN needs 2 min: small ES | Partially reproduced |
| SDNN at 1 min and 30 s: ES above 0.45 | Not reproduced (assumption) |
| SDNN: no significant systematic error | Reproduced (assumption) |
| rMSSD needs 30 s: trivial ES | Reproduced (assumption) |
| rMSSD: no significant systematic error | Not reproduced |
| rMSSD: small ES only at 70% in 1 min and 30 s | Not reproduced (assumption) |
| SDNN error grows as windows shorten, rMSSD stays accurate | Reproduced (assumption) |
| SDNN: window length matters more than missing values | Reproduced (assumption) |
| Missing values have a small effect | Reproduced (assumption) |
| rMSSD is more affected by missing values than SDNN | Not reproduced (assumption) |
| rMSSD ES rises little to 50%, more at 70% | Partially reproduced (assumption) |
| Correlations with band powers (Table 3) | Not reproduced (assumption) |
| Band powers at 5 min (Table 4) | Partially reproduced (assumption) |
| Short windows lose VLF, keep LF and HF | Reproduced (assumption) |
| ES of total power and VLF (Table 4) | Partially reproduced |
| Missing values lower VLF, LF and LF/HF, raise HF | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"Assumption" marks an outcome that rests on a choice the paper does not make: not every reading of the methods gives it. Checks made on the data: height,
weight and age against the paper, units and ranges of the intervals, the order of the clock, the sum of the
intervals against the clock (it fails: every recording has a hole of about 7 s every 33 s), and repeated
recordings (no run of 50 intervals occurs twice). The record, with the reasons and the differences from the paper's method, is
[`attempts/rossi-2020-01.yaml`](../../attempts/rossi-2020-01.yaml).

- `reproduce_rossi_2020.ipynb`: the analysis, about 20 minutes, most of it periodograms.
- `hrv_missing.py`: loading MMASH RR intervals with their clock, cleaning, windows, the Gilbert burst model,
  SDNN, rMSSD and Lomb-Scargle band powers. Other notebooks on this dataset can import it.
- `rossi_criteria.py`: the criteria of the claims file as code.
