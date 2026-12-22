# Chin et al. (2025) from Dryad dataset 3bk3j9kz0

Tests the findings of [Chin et al. (2025)](https://doi.org/10.1371/journal.pone.0329711) on
[DRYAD:3bk3j9kz0](https://doi.org/10.5061/dryad.3bk3j9kz0) (version 382162), which holds the responses of 40
participants who staged 60 epochs of sleep, 30 with the EEG played as sound and 30 without, with their
task load ratings and their answers to a questionnaire.

| Claim | Outcome |
|---|---|
| Counts of participants by experience (Table 1) | Reproduced |
| Kappa does not differ between sound and no sound, all participants | Reproduced |
| Staging time does not differ, all epochs | Reproduced |
| Staging time does not differ, correct epochs | Reproduced |
| Staging was faster with sound, not significantly | Partially reproduced (assumption) |
| Kappa is higher with sound in the least experienced group | Reproduced |
| No effect of sound on kappa in the other four groups | Reproduced |
| Mental demand, effort and frustration do not differ | Reproduced |
| Physical demand, temporal demand and performance do not differ | Reproduced |
| Task load does not differ in the least experienced group | Reproduced |
| Accuracy for Wake and N2 is not improved | Reproduced |
| The effect of sound does not differ by sleep stage | Reproduced (assumption) |
| Experience correlates with overall kappa | Reproduced |
| 30 of 40 found the sound useful | Reproduced |
| 39 of 40 would use such a platform | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

To use `rdf.csv`, keep one row per participant and `question`, and take the condition from `sound`. The file
holds every response three times, once under each value of `condition`. `load_responses` in the helper does this.

Ten participants gave responses within 0.5 s of the epoch being shown, and all ten have a kappa near zero. Seven
are in the least experienced group. The paper keeps them, and so do the outcomes above. Without them, neither
the higher kappa with sound in that group nor the correlation of experience with kappa is significant. Only 7 of that group remain,
and their median difference still favours sound, so this is weak evidence against the effect. The paper's Discussion
says that some recorded answers may not be genuine.

Checks made on the data: the kappa recomputed from the responses equals the deposited kappa in all 80 blocks,
the `sound` labels agree with the block order, the median times equal the deposited ones, the epochs per stage
are those of the task's code, and no participant's responses are deposited twice.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/chin-2025-01.yaml`](../../attempts/chin-2025-01.yaml).

- `reproduce_chin_2025.ipynb`: the analysis. It runs in under a minute.
- `sonification.py`: loading the files, kappa, the signed-rank test in its several forms, staging times with
  outliers left out, and the mixed model.
