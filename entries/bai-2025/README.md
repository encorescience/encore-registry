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
| `methods-explained-variance` | Not reproduced | four classes: 66.2 and 67.4% in the clustering, 61.1 and 61.4% with the grand mean maps (paper 54.6 and 60.4) |
| `fig2a-canonical-topographies` | Partially reproduced | each map fits its own class in SD; two maps share class C in SC |
| `fig2b-duration-b-decrease` | Not reproduced | t = -0.35, p = 0.73 |
| `fig2b-duration-c-increase` | Reproduced | t = -2.57, p = 0.012 |
| `fig2c-occurrence-c-increase` | Not reproduced | t = 1.26, p = 0.21 |
| `fig2c-occurrence-a-decrease` | Not reproduced | t = 1.86, p = 0.067, in the paper's direction |
| `fig2c-occurrence-b-decrease` | Reproduced | t = 4.60, p < 0.001 |
| `occurrence-d-no-increase` | Reproduced | t = 1.37, p = 0.18 |
| `results-coverage-a-decrease` | Not reproduced | t = 1.18, p = 0.24 |
| `results-coverage-b-decrease` | Reproduced | t = 3.98, p < 0.001 |
| `results-coverage-c-increase` | Not reproduced | t = -1.88, p = 0.065 |
| `fig3a-kss-occurrence-b` | Not reproduced | r = -0.02, p = 0.92 |
| `fig3b-kss-occurrence-c-none` | Reproduced | r = 0.33, p = 0.079 |
| `fig3c-rt-duration-b` | Not reproduced | r = -0.06, p = 0.755 |
| `fig3d-rt-duration-c-none` | Reproduced | r = -0.25, p = 0.20 |
| `kss-only-occurrence-b` | Reproduced | smallest p of classes A, C and D 0.079 |
| `mood-change-no-correlation` | Not reproduced, depends on the seed | positive affect with coverage of B r = -0.33, p = 0.048, one of 24 tests |
| `fig4a-pa-duration-b-sd` | Not reproduced | r = 0.13, p = 0.44 |
| `fig4b-pa-duration-b-sc-none` | Reproduced | r = -0.07, p = 0.58 |
| `results-pa-coverage-b-sd` | Not reproduced | r = 0.15, p = 0.37 |
| `figs1-theta-cz-increase` | Reproduced | SD above SC by 1.22 to 1.63 dB from 4 to 8 Hz |
| `figs2-theta-increase` | Reproduced | t = -7.23 over participants, -33.49 over electrodes |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The microstate outcomes rest on assumptions, as the paper's cleaning was done by hand and its
clustering settings are not stated. Several solutions for the group maps fit almost equally well.
Two claims, `fig2c-occurrence-a-decrease` and `mood-change-no-correlation`, are at the threshold.
Under the seed the microstate claims share they came out as reproduced. Each claim's own seed
decides, and gives not reproduced for both; a third verification agreed. The fall in the occurrence
of A is a near miss, in the paper's direction under all 31 seeds run, 2 of which reproduce it. The
outcome on mood changes with the seed (14 of 31 not reproduced, 12 reproduced, 5 in part) and does
not show a link between mood and class B. The table gives the own-seed values for these two and the
shared-seed values for the other microstate claims, whose outcomes are the same under both.

The electrode names stored with 15 of the 142 recordings do not belong to their signals. The main
reading corrects them, and the outcomes are about the corrected data. With the names as stored, the
main cleaning and the grand mean maps, 7 or 8 of the eight microstate changes the paper reports
appear; with the names corrected, 3 or 4 do. Three of the six cleanings give only 2 or 3 with the
names as stored, and each recording's own maps give 0 to 2. The mood
scores after deprivation of 31 participants are overwritten by anxiety scores and are left out.

Checks made: counts of participants and scores, score ranges, sampling rates, recording lengths,
amplitudes, repeated recordings, electrode names against signals, vigilance scores against the
trial files, recording times against the paper, and convergence of every ICA.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bai-2025-01.yaml`](../../attempts/bai-2025-01.yaml).

- `reproduce_bai_2025.ipynb`: the analysis. It takes about 55 minutes, about 22 of them streaming
  and cleaning the recordings with four processes.
- `sleepms.py`: loading, the electrode orders, cleaning, microstate clustering and backfitting as
  in MICROSTATELAB, and the tests. Other notebooks on this dataset can import it.
