# Patoz et al. (2023) from PhysioNet gaitpdb

Tests the findings of [Patoz et al. (2023)](https://doi.org/10.3389/fnins.2023.1119390) on
[Gait in Parkinson's Disease](https://physionet.org/content/gaitpdb/1.0.0/) (`gaitpdb` 1.0.0), insole force
recordings of 93 people with Parkinson's disease (PD) and 73 controls. The paper compares those who walk at 1.0 to 1.3 m/s.

| Claim | Outcome |
|---|---|
| speed-matched-selection | reproduced |
| table1-groups-matched | reproduced |
| table1-timed-up-and-go | reproduced |
| table1-pd-severity | reproduced |
| updrs-speed-correlation | reproduced |
| strides-per-subject | reproduced |
| table2-shorter-stride-time | reproduced |
| higher-cadence | reproduced |
| table2-shorter-single-support | reproduced |
| table2-relative-times-similar | reproduced |
| table2-double-support-stance-ms-similar | reproduced |
| table2-temporal-variability | partially reproduced |
| table2-stride-variability-similar | reproduced |
| table3-temporal-asymmetry | reproduced |
| table3-stride-symmetry-similar | reproduced |
| table4-larger-total-peak | reproduced |
| table4-single-foot-peaks-similar | reproduced |
| table4-time-to-total-peak-similar | reproduced |
| table4-weight-transfer-similar | reproduced |
| table4-force-variability | reproduced |
| table5-force-asymmetry | reproduced |
| fig1-fz-spm-no-difference | reproduced |
| fig2-fztot-spm-no-difference | reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper removed the turns of each walk by hand, so every claim on gait rests on the rule used here to find them.
The two claims on the variability of support times and force peaks also rest on how the coefficient of variation is
taken over the two feet, which the paper does not say. Its words ("the average between their left and right values") favour a
coefficient per foot; the coefficients it prints are nearer to pooling.
They were tested with the strides of both feet pooled, a choice made after both readings were seen. With a coefficient
per foot the first would not be reproduced and the second only in part. That is for the main sample; with the 39 controls the paper
probably used, the first would be reproduced in part with a coefficient per foot too. The pooled value also contains the constant
difference between the feet, which is larger in PD, so it does not by itself show more variation from stride to stride.
The number of support and stance time coefficients that differ, with the feet pooled, also changes with the rule for turns (0 to 6 of 6).
The shorter stride and single support times in PD come from two of the three studies and are reversed in the largest.

**Before using the dataset**, note that `JuPt01_01` (PD) is the recording of the control JuCo26, that `GaPt18_01` is a
recording of GaPt17, and that three people seem to be listed in all three studies.

**Checks made.** Every file against its SHA-256; participants, walks and columns against the project page and
format.txt; sampling rate from the time column; total force columns against the sums of the sensors; ranges of the
demographics; identical recordings; repeated participants; force against body weight; speed against duration and against
the distance between turns.

- `reproduce_patoz_2023.ipynb`: the analysis.
- `gait.py`: loading, foot contacts, turns, stride variables and tests. Its docstring says where each choice comes from.

The attempt record is [`attempts/patoz-2023-01.yaml`](../../attempts/patoz-2023-01.yaml).
