# Martinez-Caballero et al. (2025) from Zenodo record 23645920

Tests the findings of [Martinez-Caballero et al. (2025)](https://doi.org/10.1007/s00213-025-06927-3)
on [ZENODO:23645920](https://zenodo.org/records/23645920), one table of behavioural measures of 51
female mice with or without voluntary wheel running (VWR) and vicarious intermittent social defeat
(VISD).

| Claim | Outcome |
|---|---|
| fig2a-visd-reduces-open-arm-time | Partially reproduced (rests on an assumption) |
| fig2a-exercise-stress-not-different | Reproduced |
| table1-closed-and-total-entries-increase | Reproduced |
| epm-closed-arm-latency-welch | Reproduced |
| fig2b-visd-shortens-dip-latency | Reproduced (rests on an assumption) |
| fig2b-exercise-prevents-dip-latency-effect | Reproduced (rests on an assumption) |
| fig2c-fewer-dips-exercise-stress | Reproduced |
| dip-frequency-anova-no-effect | Reproduced (rests on an assumption) |
| fig2d-grooming-frequency-main-effects | Reproduced |
| fig2d-visd-or-running-alone-reduce-grooming | Reproduced (rests on an assumption) |
| fig2d-exercise-prevents-grooming-reduction | Reproduced |
| fig2d-exercise-stress-grooming-like-non-stressed | Reproduced |
| fig2e-exercise-increases-grooming-time | Reproduced |
| fig2e-exercise-stress-groom-longer | Reproduced |
| grooming-latency-no-effect | Reproduced |
| fig2f-visd-or-running-alone-raise-di | Reproduced (rests on an assumption) |
| fig2f-exercise-prevents-di-increase | Reproduced (rests on an assumption) |
| fig2f-exercise-stress-di-like-control | Reproduced |
| tables2-new-object-explored-more | Blocked: data missing |
| tables2-latency-only-visd | Blocked: data missing |
| figs1-social-interaction-no-effect | Reproduced |
| fig3-cpp-days-effect | Reproduced |
| fig3-cpp-only-running-group | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Seven outcomes rest on an assumption. Six depend on how many comparisons the paper's Bonferroni tests
correct for, which the paper does not say; under the family assumed, their p-values are in effect
uncorrected. The seventh, `dip-frequency-anova-no-effect`, depends on Type III sums of squares, the
default of SPSS, which the paper does not name.

Checks made on the data: group codes against the readme, group sizes against the paper, derived
columns against their parts, the times of the plus maze and of the place preference against the length
of those tests, repeated rows, and the F values printed in the paper's text against the F from the
table. These passed, with one difference: the simple effect of Days in the place preference has the
paper's F with 43 error degrees of freedom, where the paper prints 44. The F values of the paper's
Table 1, among them those of the closed arm and total entries, were not available and were not
compared. The problems found are in the attempt record,
[`attempts/martinez-caballero-2025-01.yaml`](../../attempts/martinez-caballero-2025-01.yaml).

- `reproduce_martinez_caballero_2025.ipynb`: the analysis. It runs in under a minute.
- `visd.py`: loading the table, the paper's tests, and the criteria of the claims file as code.
