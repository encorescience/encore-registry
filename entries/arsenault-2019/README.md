# Arsenault & Vanduffel (2019) from EBRAINS dataset 12X0-NBY

Tests the findings of [Arsenault & Vanduffel (2019)](https://doi.org/10.1038/s41467-019-11527-9)
that can be tested on [EBRAINS 12X0-NBY, v1](https://doi.org/10.25493/12X0-NBY). The dataset holds
the per-trial VTA multi-unit activity of Figure 1 and Supplementary Table 1, and the per-bin
d-prime and c-criterion of the motion discrimination task (Figure 4f, g and Supplementary
Figure 4). The fMRI data of Experiments 1 and 3 and the color task data are not in it.

| Claim | Outcome |
|---|---|
| VTA detection response 50 to 100 ms after onset | Partially reproduced (z 22.7 against 17.79) |
| No difference between reward probabilities at 50 to 100 ms | Reproduced |
| Effect of reward probability at 200 to 300 ms | Reproduced |
| All pairs of reward probabilities differ | Reproduced |
| The effect holds in each of seven sessions | Blocked: metadata insufficient |
| MUA below baseline for 0 and 25%, above for 50 to 100% | Reproduced |
| Pairing improves d-prime in the paired field (mixed model) | Reproduced |
| Sensitivity index rises in all six rounds | Reproduced |
| Pairing lowers c-criterion in the paired field (mixed model) | Reproduced, resting on an assumption |
| Bias index falls in all six rounds | Reproduced |
| Parathreshold coherences were the lowest with d' of 3 to 4 | Blocked: data missing |
| Color task performance (Experiments 1 and 2) | Blocked: data missing |
| fMRI findings of Experiments 1 and 3 (seven claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The c-criterion outcome rests on the random-effects structure of the mixed model. A single
grouping factor for each coherence level of each round of each monkey reproduces the AIC, F and
df the paper prints. Separate terms for monkey, round and coherence give a non-significant
interaction. The record, with the reasons and the differences from the paper's method, is
[`attempts/arsenault-2019-01.yaml`](../../attempts/arsenault-2019-01.yaml).

Checks made on the data: trial counts per reward probability against the paper; window means
against Supplementary Table 1; that the three MUA windows pair by row (same sequence of reward
probabilities, same-row correlation); the value steps of each window, which are consistent with
one normalizing factor for all trials; bin counts per monkey, round, field, phase and coherence;
the range of d' and c; repeated blocks of trials or bins (none). The alignment of activity to
stimulus onset could not be checked from a time series, as the file holds only window means.

- `reproduce_arsenault_2019.ipynb`: the analysis. It takes about five minutes, most of it fitting
  the random slopes mixed models.
- `vta_em.py`: loading the three tables from the EBRAINS data proxy, the signed-rank and
  rank-based Tukey-Kramer tests, and a linear mixed model fitted as lme4 does, with lmerTest's
  Satterthwaite df. Other notebooks on this dataset can import it.
