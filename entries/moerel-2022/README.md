# Moerel et al. (2022) from OpenNeuro ds004043

Tests the findings of [Moerel et al. (2022)](https://doi.org/10.1038/s41598-022-10687-x) on
[OpenNeuro ds004043](https://openneuro.org/datasets/ds004043/versions/1.1.0), snapshot 1.1.0: EEG of 20 participants who
watched rapid sequences of overlaid blue and orange gratings and attended to one colour.

| Claim | Outcome |
|---|---|
| Hit rate 60.96% (constant ISI) and 58.06% (varied ISI) | Reproduced |
| False alarms on foils 11.12% and 9.89% | Not reproduced (9.22% and 8.33%) |
| False alarms on non-targets 0.34% in both | Reproduced |
| More responses to targets than to foils | Reproduced |
| Cued orientation decoded from 84 ms | Reproduced |
| Uncued orientation decoded from 80 ms | Reproduced |
| Effect of attention from 232 ms | Reproduced |
| Cued and uncued coded to a similar extent at first | Reproduced |
| Cued coding maintained, uncued coding decreases after 200 ms | Reproduced (cued coding is stronger and longer, not level) |
| Decoding from 88 ms (constant ISI) and 84 ms (varied ISI) | Reproduced |
| No reliable effect of temporal expectation | Reproduced (most points inconclusive, not evidence of absence) |
| A few points after 300 ms favour constant ISI | Reproduced |
| Effect of attention from 248 ms at constant ISI | Reproduced |
| Effect of attention from 232 ms at varied ISI | Reproduced (240 ms) |
| No interaction of attention and temporal expectation | Reproduced |
| A few points with a larger effect of attention at varied ISI | Reproduced (two points, the fewest accepted) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from
the paper's method.

**Checks made on the data.** The design against the event tables (sequences, trial counts, balance, intervals); one
marker per event and a shared clock between the EEG and the stimulus computer; units and amplitudes; the preprocessing
against the authors' preprocessed files and the first three time points of their stored epochs; the decoder against the authors' stored accuracies on OSF,
which it equals in all participants; the event tables against the stimulus program's tables in `sourcedata/`; no
recording deposited twice; the two snapshots against each other; and decoding before and after stimulus onset, which 19
of 20 participants pass (participant 14 shows no orientation decoding).

The attempt record, with the reasons, the differences from the paper's method and the problems found in the data, is
[`attempts/moerel-2022-01.yaml`](../../attempts/moerel-2022-01.yaml).

- `reproduce_moerel_2022.ipynb`: the analysis, from the raw EEG. It takes about eight minutes and streams about 21 GB.
  The authors' code and stored accuracies are read from OSF as checks.
- `tempex.py`: reading the snapshot, preprocessing, decoding, Bayes factors and scoring of the button presses. Other
  notebooks on this dataset can import it.
