# van Vugt et al. (2018) from EBRAINS REHY-EEX

Tests the findings of [van Vugt et al. (2018)](https://doi.org/10.1126/science.aar7186), "The
threshold for conscious report: Signal loss and response bias in visual and frontal cortex", on
EBRAINS dataset [REHY-EEX](https://doi.org/10.25493/REHY-EEX) version v1, the only published
version. The dataset holds multiunit activity from V1, V4 and dlPFC of five monkeys in a contrast
detection task, per trial and averaged, and V4 activity during V1 microstimulation, with the
authors' Matlab scripts for the figures.

| Claim | Outcome |
|---|---|
| Recording sites and sessions per area | Partially reproduced |
| Contrast thresholds per monkey and area | Partially reproduced |
| False alarm rates | Reproduced |
| Higher contrast, more activity (Fig. 1E) | Partially reproduced |
| Hits exceed misses, 0 to 300 ms (Fig. 2A) | Partially reproduced |
| Extra activity for hits sustained, 300 to 500 ms | Partially reproduced |
| Miss fraction, difficult stimuli, V1 46% and V4 14% | Partially reproduced |
| Miss fractions of V1 and V4 do not differ for intermediate and easy stimuli | Partially reproduced |
| Miss fractions fall from V4 to dlPFC | Reproduced |
| Easy misses at least as strong as difficult hits in V1 and V4 | Reproduced |
| Consistent between monkeys | Reproduced |
| False alarms above correct rejections before the saccade | Reproduced |
| False alarms above correct rejections before the stimulus | Reproduced (assumption) |
| Prestimulus MUA AUROC for false alarms | Reproduced |
| Prestimulus AUROC and choice probability for hits and misses | Reproduced (assumption) |
| Joint measures J, B and S (four claims) | Reproduced on the dataset's precomputed J, B and S (assumption: which field is which) |
| Microstimulation: V4 response rises with current | Reproduced |
| Microstimulation: hits exceed misses | Reproduced |
| Microstimulation: V4 miss fractions 16, 42, 83% | Partially reproduced |
| Microstimulation thresholds, false alarm rates and pairs | Partially reproduced (assumption) |
| Network model | Blocked: not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/vugt-2018-01.yaml`](../../attempts/vugt-2018-01.yaml).

- `reproduce_vugt_2018.ipynb`: behaviour of every session, the trial-averaged MUA claims (Fig. 1E,
  2, S4) and the microstimulation claims. About two to three minutes.
- `prestim_markers.ipynb`: the per-trial pre-stimulus MUA claims (Fig. 3A), reading 9.7 GB of
  MATLAB 7.3 files, and the claims on J, B and S, tested on the dataset's precomputed markers file
  (730 MB). About four to five minutes.
- `vugt.py`: reading the files from the EBRAINS data proxy, the pooled and per-trial MUA, the trial
  counts of each session, the pooled-file sites of each session, the precomputed markers file,
  psychometric thresholds and AUROC.

Checks made in the notebooks: the files present per area, monkey and kind; the normalization of
the pooled files (baseline near 0, texture peak near 1); the session and monkey of every pooled row,
by matching each session file to it; recordings deposited twice (none found); the sampling (763 Hz)
and the alignment of responses to stimulus onset and to the saccade; the trial counts of every
session; the units and scale of the per-trial files; the RF-overlap lists of the per-trial files against
the sites of the pooled files; the scale of the microstimulation file; and which sessions and
which order of measures the precomputed markers file holds.
