# Mongin et al. (2022) from PhysioNet actes-cycloergometer-exercise

Tests the findings of [Mongin et al. (2022)](https://doi.org/10.1371/journal.pone.0273981) on
[PHYSIONET:actes-cycloergometer-exercise](https://physionet.org/content/actes-cycloergometer-exercise/1.0.0/)
version 1.0.0, which holds the RR intervals, VO2 and power of 18 graded cycling tests.

| Claim | Outcome |
|---|---|
| The code repository's participant table matches the dataset's (link) | Reproduced |
| Table 1, the cohort | Reproduced |
| Fractions of RR intervals removed by cleaning | Partially reproduced |
| Median number of RR intervals, R2 of the detrending, number of windows (three claims) | Reproduced |
| SDRR decays with heart rate better than with power or intensity (Table 2, Figure 3) | Reproduced |
| Pooled decay constant of 19.6 beats/min and intercept of 1325 ms | Reproduced |
| Decay constant against VO2max, MAP, PVT1, PVT2, peak HR and HRR (Table 3, six claims) | Reproduced |
| Intercept, no linear correlation with fitness | Reproduced |
| Intercept, rank correlation with fitness | Partially reproduced |
| Males and females separately | Reproduced |
| Sensitivity analysis (Figure 4, S1 Figure) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

How far the outcomes reach:

- The VO2max correlation holds for absolute VO2max and not for VO2max per kg. The decay constant follows body weight
  as strongly, and with weight held fixed none of its correlations with fitness is significant, so body size may
  account for them.
- The correlations with PVT2 and HRR hold only when recovery windows are left out, as the paper's code does.
- The result for males and females rests on an assumption about which correlations that analysis covered.

Checks made on the data: files against their published SHA-256, counts of participants, sports, beats and
durations against the archive's page, RR against the time column on the 50896 beats where both can
be read, the power protocol, duplicated tests (by the first 200 RR values of each), and the recordings against the copy in the paper's code repository. The problems they
found, the reasons for each outcome and the differences from the paper's method are in
[`attempts/mongin-2022-01.yaml`](../../attempts/mongin-2022-01.yaml).

- `reproduce_mongin_2022.ipynb`: the analysis. It takes about one minute.
- `hrv.py`: loading, cleaning, detrending with a first order differential equation (after the R package
  doremi), SDRR windows, exponential fits and the sensitivity analysis.
