# Rose et al. (2025) from OpenNeuro ds006366

Tests the findings of [Rose et al. (2025)](https://doi.org/10.1093/sleepadvances/zpaf025) that can be tested on
[OPENNEURO:ds006366](https://openneuro.org/datasets/ds006366/versions/1.0.1), which holds EEG, EMG and manual sleep
scores of 92 wild-type mice from five laboratories. The published weights of UsleepEEG and UsleepEMG are run on the
32 mice (53 recordings) of laboratory 3.

| Claim | Outcome |
|---|---|
| Recall of UsleepEMG by stage | Partially reproduced |
| Precision of UsleepEMG by stage | Partially reproduced |
| Recall of UsleepEEG by stage | Partially reproduced |
| Precision of UsleepEEG by stage | Partially reproduced |
| REM sleep is the stage both models predict worst | Reproduced |
| UsleepEEG is on a scale similar to SPINDLE and Grieger et al. | Reproduced |
| Lower EMG amplitude in wakefulness called sleep | Partially reproduced (wild-type mice only) |
| More delta power in wakefulness called NREM sleep | Partially reproduced (wild-type mice only) |
| Less delta power in NREM sleep called wakefulness | Partially reproduced (wild-type mice only) |
| Theta power alike in wakefulness and wakefulness called REM sleep | Partially reproduced (wild-type mice only) |
| Theta power in misclassified NREM and REM sleep | Partially reproduced (wild-type mice only) |
| Misclassification in NT1 mice, the NT1 classifier, cohorts G and H (16 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

Every tested claim rests on an assumption. The paper tests on 11 held-out wild-type mice of laboratory 3, and the
dataset does not say which they are, so all 32 are used. Most of them trained the models. No outcome here is
therefore evidence about held-out mice.

Checks made on the data. In all five laboratories, no two recordings or score files have the same checksum, no two
recordings of equal length have the same scores, and the score codes are as described. In laboratory 3 only, the scores
and signals are equally long, the units are volts, no recording is a time-shifted copy of another, and signals and scores
share a clock. There, the agreement of prediction and score peaks at no shift in 51 of 53 recordings on EEG2 and in 52
of 53 on the EMG. The three exceptions are flat curves of a poor channel, and the other channel of each of those
recordings peaks at no shift. The files of laboratory 3 are the same in snapshots 1.0.0 and 1.0.1.

The notebook compares the rewritten network with the original
`USleep` class of utime 1.1.7 on one recording: every epoch gets the same stage, and the probabilities differ by less
than 0.00001. The published weights do not load into that class as it is. One layer, `dense_classifier_out`, has 6 filters
in the weights and 3 in the class, and is given 6 in both networks.

The precision of UsleepEMG depends on the order of preprocessing. It is partially reproduced with the order of the
Methods, which the claims file fixes, and all three values match with the order of psg_utils, the package the paper lists.
The order also moves the precision of UsleepEEG for REM sleep, from 57.9% to 69.9%, without changing an outcome.

Two outcomes of UsleepEEG depend on a few recordings with a poor EEG2, which are kept, as the paper describes no
exclusion. Without them its precision would be reproduced, and its recall would be not reproduced, as the recall of
REM sleep (86.6%) would be above the tolerance.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/rose-2025-01.yaml`](../../attempts/rose-2025-01.yaml).

- `reproduce_rose_2025.ipynb`: the analysis. It takes about seven minutes, most of it reading and staging the
  recordings.
- `mouse_sleep.py`: reading the EDF and events files into memory, the preprocessing, the network and the measures per
  epoch. Other notebooks on this dataset can import it.
