# Capurro et al. (2026) on Sleep-EDF Expanded

Tests the findings of [Capurro et al. (2026)](https://doi.org/10.1093/pnasnexus/pgag108) on the temporal
organization of slow oscillations (SOs) in young and elderly sleep. The paper pools three datasets. Its dataset 3 is
[Sleep-EDF Expanded 1.0.0](https://physionet.org/content/sleep-edfx/1.0.0/), and its dataset 2 is
[OpenNeuro ds005555 1.1.0](https://openneuro.org/datasets/ds005555/versions/1.1.0). Both are tested here. The young
adults of dataset 1 are not in an open archive, so the claims on dataset 1 and all but one on the pooled data are blocked.

| Claim | Outcome |
|---|---|
| Sleep-EDF: elderly adults have more isolated SOs (0.87 against 0.59) | Partially reproduced, on an assumption (0.849 against 0.592) |
| Sleep-EDF: elderly adults have shorter SO trains | Reproduced, on an assumption |
| Sleep-EDF: the group difference does not depend on the 2 s threshold | Reproduced |
| Sleep-EDF: more consecutive SOs in young adults at equal SO density | Reproduced, on an assumption |
| Sleep-EDF: density by group interaction | Reproduced, on an assumption |
| Sleep-EDF: more consecutive SOs in young adults at 2 to 7 SOs per epoch | Reproduced |
| ds005555: elderly adults have more isolated SOs (0.80 against 0.57) | Reproduced, on an assumption |
| ds005555: elderly adults have shorter SO trains | Partially reproduced, on an assumption (length 2 is 0.859 against 0.691, and all lengths but 7 pass the test) |
| ds005555: the group difference does not depend on the 2 s threshold | Reproduced |
| ds005555: density, group and interaction in the regression | Partially reproduced, on an assumption |
| ds005555: more consecutive SOs in young adults at 3 to 8 SOs per epoch | Reproduced, on an assumption |
| Dataset 1 alone (five claims) | Blocked: dataset missing |
| Isolated and consecutive SOs differ in waveform | Partially reproduced (elderly adults only) |
| Other claims on the pooled datasets (40 claims) | Blocked: dataset missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Two choices matter. The paper does not say which of the two Sleep-EDF nights it used. The second is assumed for all
claims, because the young adults' train lengths equal the paper's Table S8 to three decimals on that night. The
density by group interaction is absent on the first night. For ds005555 the paper chose C3 or C4 by eye and does not list
the choice. An earlier version took the cleaner channel of each recording, and the coefficients of the paper's Table S7
speak against it. C3, and C4 where C3 is noisy, is now assumed for the young adults, and the claims are graded under every
choice of channel for the elderly adults. On that assumption the shorter trains of elderly adults are partially reproduced
(all but length 7). They were not reproduced on the cleaner channel, and a third round of verification agreed with the
change. The grade depends on where a channel counts as noisy. The cutoff of 60 epochs is ours, and one from 78 to 143
would keep C3 in one more recording (sub-5) and give the full claim.

One 6-minute run in SC4582, probably an artifact, keeps the first claim from being fully reproduced.

Checks of the data: ages, sexes and counts against the paper, sampling rates, units, the clock of the scoring against
the EEG, repeated recordings and people, lights-off times against the scored sleep, and a checksum of every
file read (SHA-256, or the git blob id for the text files of ds005555).

The notebook also shows the pooled analysis on the 93 of 108 subjects whose data are public. Those values
decide no outcome.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/capurro-2026-01.yaml`](../../attempts/capurro-2026-01.yaml).

- `reproduce_capurro_2026.ipynb`: the analysis. Most of its time is spent reading the recordings.
- `sodyn.py`: reading the recordings of the three datasets, SO detection and classification, sleep measures, and the
  beta, Dirichlet and linear regressions.
