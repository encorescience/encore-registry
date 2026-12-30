# Anjum et al. (2024) from OpenNeuro ds004584

Tests the findings of [Anjum et al. (2024)](https://doi.org/10.1038/s41531-023-00602-0) on
[OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0) (snapshot 1.0.0), which holds
eyes-open resting EEG of 100 participants with Parkinson's disease and 49 controls, with MoCA and UPDRS scores.

| Claim | Outcome |
|---|---|
| methods-impairment-counts | Reproduced |
| table1-moca-lower-in-pd | Reproduced |
| table1-nih-lower-in-pd | Blocked: data missing |
| fig2a-beta-power | Partially reproduced (rests on an assumption) |
| fig2a-alpha-power | Reproduced |
| fig2a-gamma-power | Reproduced |
| fig2a-delta-power | Reproduced |
| fig2a-theta-power | Not reproduced (rests on an assumption) |
| fig2b-alpha-theta-ratio | Reproduced |
| fig2c-single-electrode-leapd | Partially reproduced |
| fig2d-frequency-ranges | Partially reproduced (rests on an assumption, depends on the seed) |
| fig2e-spectral-differences | Reproduced |
| fig2f-theta-alpha-frequency | Partially reproduced |
| fig2f-beta-amplitude | Reproduced |
| table2-leapd-moca | Reproduced |
| results-leapd-stronger-than-beta | Reproduced |
| table2-moca-pd-and-controls | Not reproduced (rests on an assumption, depends on the seed) |
| results-moca-relation-with-confounds | Blocked: data missing |
| supptable2-shuffled-moca | Reproduced |
| table2-out-of-sample-moca | Blocked: data missing |
| table2-regression-fit | Partially reproduced (depends on the seed) |
| results-quadratic-better | Reproduced (depends on the seed) |
| results-no-pd-effect | Reproduced |
| supptable2-shuffled-regression | Reproduced |
| results-out-of-sample-regression | Blocked: data missing |
| suppfig1-nih-spectral-power | Blocked: data missing |
| table2-nih-leapd | Blocked: data missing |
| table2-nih-pd-and-controls | Blocked: data missing |
| supptable2-shuffled-nih | Blocked: data missing |
| table2-detection-all | Partially reproduced |
| fig3c-spectral-auc | Reproduced |
| table2-detection-pd-and-controls | Partially reproduced (depends on the seed) |
| supptable2-shuffled-detection | Reproduced |
| suppfig3-balanced-groups | Partially reproduced |
| table2-out-of-sample-detection | Blocked: data missing |
| fig3e-number-of-electrodes | Not reproduced (depends on the seed) |
| fig3e-truncation | Partially reproduced |
| results-truncation-shuffled | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The LEAPD electrodes and parameters are chosen on the participants that test them, as in the paper. In this
attempt the same procedure gives a similar correlation on shuffled scores when the search is repeated on them
(rho 0.60 to 0.75 over 60 shuffles, against 0.656; p = 0.61), and 0.20 to 0.23 on the true scores when the search
is kept inside the training folds. A reproduced claim on the combined index, its advantage over beta power and its
detection of impairment included, means that the paper's procedure gives the paper's number. It is not evidence that
the index measures cognition.

The two outcomes of Figure 2a that are not "reproduced" rest on the reading of band power fixed before the data were
seen (S-a). The paper probably divided each spectrum by its total power (S-b), and with that step both are reproduced.

Checks made on the data: sampling rate, durations and channel names against the sidecar files; original file
names against participants.tsv; and group sizes, sex, age, MoCA, UPDRS and recording lengths against Table 1, in PD
and controls and in the two MoCA classes. All agree. No recording is deposited twice by checksum, and no run of 16
successive sample differences at Cz occurs in two recordings, so no stretch was copied exactly. A copy that was filtered or rescaled
was looked for by correlation at every lag (Cz). That check would find 60 s in every pair tried, 30 s in 84% of them and
10 s in none, so a short altered copy could be missed.

The LPC estimator matters. The paper does not name it, and the entry follows the group's 2020 code (Burg). With Yule-Walker,
the usual meaning of LPC, the combined correlation on all 60 electrodes is 0.623 on average over the schemes, against 0.656. It is within tolerance
under the deciding seed and falls just short under two of the four others. On the paper's eight electrodes alone it is 0.597, below the tolerance.
A filter of 6 poles was tried on the paper's eight electrodes only, so whether the outcome of fig2c-single-electrode-leapd would change
with it is not known.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/anjum-2024-01.yaml`](../../attempts/anjum-2024-01.yaml).

- `reproduce_anjum_2024.ipynb`: the analysis. It takes about 50 minutes, most of it filtering and encoding every
  electrode in 406 frequency bands, and repeating the search on shuffled scores.
- `lpc_estimator.ipynb`: the search on all 60 electrodes with Yule-Walker LPC, and with the last digit of the
  coefficients changed under all five seeds. It takes about 40 minutes and decides no outcome.
- `filter_checks.ipynb`: the search on the paper's eight electrodes with a filter of lower order, narrower bands and
  Yule-Walker LPC. It takes about 11 minutes and decides no outcome.
- `leapd.py`: loading the recordings, the preprocessing, band power, the LPC encoding, the LEAPD index with
  its parameter search and cross-validation, and the statistics. Its compiled code is the same on every x86-64
  processor, because the highest LPC orders work close to rounding precision.
