# Bai, Fan, Xiang & Lei (2025) from OpenNeuro ds004902

Tests the findings of [Bai et al. (2025)](https://doi.org/10.3390/brainsci15040423) on
[ds004902](https://openneuro.org/datasets/ds004902/versions/1.0.8), snapshot 1.0.8, which holds
resting EEG of 71 participants after normal sleep (SC) and after a night without sleep (SD), with
scores of sleepiness, vigilance and mood.

| Claim | Outcome | Main result |
|---|---|---|
| `table1-participants` | Reproduced | 71 participants, age 20.00, 47.89% female, PSQI 5.05, diary 7.51 |
| `fig1a-kss-increase` | Reproduced | 4.67 to 6.70, t = -5.72 |
| `fig1b-rt-increase` | Reproduced | 317.8 to 359.0 ms, t = -7.31 |
| `table1-rt-variability-increase` | Reproduced | 57.9 to 80.3 ms, t = -4.72 |
| `table1-lapses-unchanged` | Reproduced | 2.47 and 2.43, p = 0.967 |
| `fig1c-positive-affect-decrease` | Reproduced | 27.96 to 23.19, p = 0.018, on the 37 rows that hold PANAS scores |
| `fig1c-negative-affect-unchanged` | Not reproduced | 17.05 to 19.59, p = 0.005, on the same 37 rows |
| `methods-data-quality-equal` | Blocked, data missing | the cleaned data and the record of the manual cleaning are not in the dataset |
| `methods-explained-variance` | Not reproduced | 61.4 and 61.2% with four classes, rise to seven 5.3 and 4.9 points |
| `fig2a-canonical-topographies` | Not reproduced | two maps share a best template class in each condition |
| `fig2b-duration-b-decrease` | Not reproduced | t = 0.30, p = 0.77 |
| `fig2b-duration-c-increase` | Reproduced | t = -2.42, p = 0.018; depends on the seed |
| `fig2c-occurrence-c-increase` | Not reproduced | t = 1.06, p = 0.29 |
| `fig2c-occurrence-a-decrease` | Not reproduced | t = 1.93, p = 0.059; depends on the seed |
| `fig2c-occurrence-b-decrease` | Reproduced | t = 4.40, p < 0.001; depends on the seed |
| `occurrence-d-no-increase` | Reproduced | t = 0.85, p = 0.40 |
| `results-coverage-a-decrease` | Not reproduced | t = 1.25, p = 0.22; depends on the seed |
| `results-coverage-b-decrease` | Reproduced | t = 4.07, p < 0.001; depends on the seed |
| `results-coverage-c-increase` | Not reproduced | t = -1.86, p = 0.068 |
| `fig3a-kss-occurrence-b` | Not reproduced | r = -0.07, p = 0.70 |
| `fig3b-kss-occurrence-c-none` | Reproduced | r = 0.27, p = 0.15 |
| `fig3c-rt-duration-b` | Not reproduced | r = -0.05, p = 0.78 |
| `fig3d-rt-duration-c-none` | Reproduced | r = -0.26, p = 0.17; depends on the seed |
| `kss-only-occurrence-b` | Reproduced | smallest p of classes A, C and D 0.15 |
| `mood-change-no-correlation` | Reproduced | smallest p of 24 tests 0.079; depends on the seed |
| `fig4a-pa-duration-b-sd` | Not reproduced | r = 0.09, p = 0.61 |
| `fig4b-pa-duration-b-sc-none` | Reproduced | r = -0.07, p = 0.57 |
| `results-pa-coverage-b-sd` | Not reproduced | r = 0.18, p = 0.29 |
| `figs1-theta-cz-increase` | Reproduced | SD above SC by 1.23 to 1.68 dB from 4 to 8 Hz |
| `figs2-theta-increase` | Reproduced | t = -6.86 over participants, -33.34 over electrodes |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The microstate outcomes rest on assumptions, as the paper's cleaning was done by hand and its
clustering settings are not stated. Several change with the random seed.

The electrode names stored with 15 of the 142 recordings do not belong to their signals. The main
reading corrects them. With the names as stored, most of the microstate changes the paper reports
appear; with the names corrected, about a third do. The mood scores after deprivation of 31
participants are overwritten by anxiety scores and are left out.

Checks made: counts of participants and scores, score ranges, sampling rates, recording lengths,
amplitudes, repeated recordings, electrode names against signals, vigilance scores against the
trial files, recording times against the paper, and convergence of every ICA.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bai-2025-01.yaml`](../../attempts/bai-2025-01.yaml).

- `reproduce_bai_2025.ipynb`: the analysis. It takes about 42 minutes, about 20 of them streaming
  and cleaning the recordings with four processes.
- `sleepms.py`: loading, the electrode orders, cleaning, microstate clustering and backfitting as
  in MICROSTATELAB, and the tests. Other notebooks on this dataset can import it.
