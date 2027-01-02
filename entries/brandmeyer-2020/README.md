# Brandmeyer & Delorme (2020) from OpenNeuro ds004350

Tests the findings of [Brandmeyer & Delorme (2020)](https://doi.org/10.3389/fnhum.2020.00246) that can be tested on
[OPENNEURO:ds004350](https://openneuro.org/datasets/ds004350/versions/2.0.0), snapshot 2.0.0. It holds the behaviour and
64-channel EEG of 24 participants in three tasks (n-back, SART, local-global) before and after eight days of frontal midline
theta neurofeedback or sham feedback. The training recordings are not in it.

| Claim | Outcome |
|---|---|
| N-back reaction times change differently in the two groups | Not reproduced (rests on an assumption) |
| Mean n-back reaction times of Figure 7 | Partially reproduced |
| 2-back reaction times faster with neurofeedback than sham | Not reproduced (rests on an assumption) |
| Correct n-back responses fall with memory load | Reproduced |
| Correct n-back responses differ between sessions | Reproduced |
| Correct n-back responses depend on response type, and load acts differently on the two | Reproduced |
| No group effect on correct n-back responses | Reproduced (rests on leaving out two copied recordings; partially with them in) |
| No behavioural change in the SART | Reproduced |
| No behavioural change in the local-global task | Not reproduced |
| Gamma power rises in the 2-back with neurofeedback | Not reproduced (it falls) |
| No gamma change in the sham group | Reproduced |
| No group by session interaction in gamma | Reproduced (rests on leaving out two copied recordings) |
| No EEG change in the SART and local-global task | Reproduced (rests on an assumption) |
| Ten claims on the training recordings and the daily question | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

Two recordings in the dataset are filed under two participants each: the 2-back before training of sub-007 is sub-006's, and that
of sub-012 is sub-009's. They are left out of sub-007 and sub-012 here, and the results are also given with them in, as the authors' cleaning lists show
they had them. About half of sub-012's own 2-back survives in `sourcedata` and is used for a variant. The absence of a group by
session interaction in gamma does not hold with the copies in or with that recording, so it is weakly supported. The absence of a
group effect on correct n-back responses holds only in part with the copies in, or when rates are used in place of numbers.

Checks made on the data: the groups in `participants.tsv` against the authors' lists, trial counts, the n-back target and
local-global correct labels against the letters, reaction time units, sampling rate and onsets, copies among recordings, the
dates of the source files of the copied recordings and of the 3-back of each session, the offsets of the EEG signals, the channel order of the authors' component maps, and the alignment of the evoked responses with the events. The alignment is
clear in the local-global task and in most SART recordings; in the 2-back it is not settled for each recording.

- `reproduce_brandmeyer_2020.ipynb`: the analysis, about three minutes, most of it reading the EEG.
- `battery.py`: reading the snapshot, the trials of each task, the authors' cleaning lists, the general linear model, the EEG
  measures and the permutation tests. Other notebooks on this dataset can import it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/brandmeyer-2020-01.yaml`](../../attempts/brandmeyer-2020-01.yaml).
