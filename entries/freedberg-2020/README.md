# Freedberg et al. (2020) from OpenNeuro ds001849

Tests the findings of [Freedberg et al. (2020)](https://doi.org/10.1371/journal.pone.0216185) on
[OPENNEURO:ds001849](https://openneuro.org/datasets/ds001849/versions/1.0.2), snapshot 1.0.2, which
holds the EEG of 20 participants during active and sham TMS over left M1, left posterior parietal
cortex (PPC) and right dorsolateral prefrontal cortex (DLPFC).

| Claim | Outcome | Support |
|---|---|---|
| Active responses of 13.9, 12.9 and 23.0 uV | Partially reproduced | 13.0, 12.5 and 25.8 uV |
| Sham responses are smaller, 10.9, 12.5 and 17.9 uV | Partially reproduced | smaller everywhere; 9.5, 10.9 and 15.9 uV |
| Scalp maps differ until 60 ms and converge by 100 ms | Reproduced | every reading |
| Repeatability is highest just after the pulse | Reproduced | every reading |
| Repeatability is significant from 15 ms to 318 to 381 ms | Not reproduced (depends on the seed) | 0 of 64 combinations |
| Repeatability drops at a mean of 136 ms | Reproduced | 137 ms; every reading |
| Two epochs are common to all six comparisons | Partially reproduced | 2 of 64, first epoch only |
| The rises to them start at 90 and 196 ms | Partially reproduced | 4 of 64, first rise only |
| Similarity before 80 ms in four of six comparisons | Not reproduced | main combination |
| No epoch before 80 ms is common to all | Partially reproduced (depends on the seed) | main combination |
| First onsets near 30 and 89 ms by type of comparison | Partially reproduced | 14 of 64 |
| Similarity ends by 263 ms | Reproduced | 1 of 64 |
| M1 and PPC are similar from 30 to 54 ms | Partially reproduced | 15 of 64 |
| M1 and DLPFC differ until 112 ms | Reproduced | 2 of 64 |
| The Hjorth transform does not affect the results | Partially reproduced (depends on the seed) | 3 of 4 results unchanged |
| Only components before 80 ms are specific | Not reproduced | main combination |

The paper leaves several details open, and the claims file lists the readings, 64 combinations in all. Where a claim is judged on
any one of them, the last column says how many give the outcome. An outcome that rests on 1, 2 or 4 of 64 is weak support.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Most outcomes turn on one detail. The Methods size a cluster by the sum of its p-values, and as
written that discards the strongest effects, whose p-values sum to almost nothing. The notebook also
shows every result with the usual sum of the test statistic, which is much closer to the paper's
figures. The authors would have to say which one they used.

A second open detail is which rules of tesa_compselect ran in the first round of ICA. A reader was asked
and left the claims file as it was, with all the default rules. The Methods and the example script of
TESA fit the pulse rule alone better. Four outcomes depend on it. With the pulse rule alone the sham amplitudes
would be reproduced, similarity before 80 ms and the M1 to DLPFC onset partially reproduced, and the rises
not reproduced. A third is how a channel's kurtosis is measured. With raw kurtosis in place of a z score, the common
epochs, the rises and the end of similarity would not be reproduced. The notebook shows both, and
the outcomes in the table stay on the claims file's readings and the z score.

Checks made on the data: counts of participants, recordings and pulses; the delay from marker to
pulse; the side of the head where the coil's artifact is largest, for each site; duplicated
recordings; channel names; electrodes at the amplifier's limit; the size of the artifact at each electrode, for
M1 against PPC and active against sham; each participant's average before and after each round of ICA.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/freedberg-2020-01.yaml`](../../attempts/freedberg-2020-01.yaml).

- `reproduce_freedberg_2020.ipynb`: the analysis. It takes about 40 minutes and streams 48 GB.
- `tep.py`: reading the recordings, cleaning (interpolation, channel removal, two rounds of FastICA
  with TESA's rules), spatial transforms, similarity, and the cluster test. It also holds the list
  of components changed in the review by eye.
- `judge.py`: the criteria of the claims file, applied to the clusters.
