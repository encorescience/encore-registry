# van den Berg & Ma (2018) from Dryad nf5dr6c

Tests the findings of [van den Berg & Ma (2018)](https://doi.org/10.7554/eLife.34963) on
[doi:10.5061/dryad.nf5dr6c](https://doi.org/10.5061/dryad.nf5dr6c), version 3987, which holds the trials of
delayed-estimation experiments E1 to E7 and Matlab code for the main model.

| Claim | Outcome |
|---|---|
| theory-resource-falls-with-set-size | Reproduced |
| fig2de-example-set-size-effect | Reproduced |
| fig2bc-e5-errors-widen | Reproduced |
| fig3b-model-accounts-for-set-size | Reproduced (lenient reading only) |
| fig3a-best-and-worst-fits | Partially reproduced |
| table2-parameters-e1-e7 | Partially reproduced |
| table2-parameters-e8-e9 | Blocked (other: data not public) |
| aic-power-law | Reproduced |
| aic-fixed-resource | Partially reproduced |
| aic-equal-precision-variants | Partially reproduced (assumption) |
| aic-variable-precision-needed | Reproduced (assumption) |
| aic-nonparametric | Reproduced |
| fig3c-resource-estimates-match | Reproduced |
| aic-parameter-free-cost | Reproduced |
| aic-sims-cost | Blocked (methods underspecified) |
| table3-cross-validation | Blocked (methods underspecified) |
| fig2s1-excluded-data-sets | Reproduced (lenient reading only) |
| fig3d-resource-per-item-decreases | Reproduced |
| fig3d-total-resource-non-monotonic | Reproduced |
| fig3d-model-total-resource-non-monotonic | Reproduced |
| n-peak | Reproduced |
| p-peak-predicted | Reproduced |
| fig4a-e7-precision-rises-with-probability | Partially reproduced |
| fig4a-e7-model-fit | Reproduced (lenient reading only) |
| fig4a-e8-e9-precision-and-fit | Blocked (other: data not public) |
| aic-proportional-allocation | Blocked (data missing) |
| aic-bays-allocation | Blocked (data missing) |
| fig4b-p-peak-observed | Blocked (data missing) |
| fig4b-total-resource-non-monotonic | Blocked (data missing) |
| p0-zero-for-fixed-precision | Reproduced |
| p0-estimates | Blocked (data missing) |
| guessing-below-p0 | Blocked (data missing) |
| fig4c-example-guessing-subject | Blocked (other: data not public) |
| tau-optimum-near-zero | Reproduced |
| fig5b-change-detection-regimes | Reproduced |
| fig5d-change-detection-set-size | Reproduced |
| fig6-binary-feedback | Not reproduced (holds with the code's lambda) |

The equal-precision outcomes rest on an assumption: the likelihood of a trial has no floor, as in the paper's
Methods. With the floor of 0.001 in the deposited code they would be not reproduced and partially reproduced.
"Lenient reading only" means that fitted and observed means correlate positively, which worse-fitting models
also achieve, and that their s.e.m. ranges do not overlap at every point.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

Checks made on the data: the file's MD5, subject and trial counts against Table 1, error range, probing
probability against set size, copies between experiments, and E1 to E6 trial by trial against the public
benchmark set. The files of E2 to E6 end with 23 copies of subjects of E1 and E3. Use only the first 8, 12,
6, 13 and 13 entries, as `load_experiment` does.

- `reproduce_berg_2018.ipynb`: the analysis, about seven minutes.
- `resource_rational.py`: loading, the models, their fits, the simulations and the Bayes factors.

The reasons and the differences from the paper's method are in
[`attempts/berg-2018-01.yaml`](../../attempts/berg-2018-01.yaml).
