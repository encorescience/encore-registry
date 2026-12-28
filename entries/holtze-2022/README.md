# Holtze, Rosenkranz, Jaeger, Debener & Mirkovic (2022) from OpenNeuro ds004015

Tests the findings of [Holtze et al. (2022)](https://doi.org/10.3389/fnins.2022.869426) on
[OPENNEURO:ds004015](https://openneuro.org/datasets/ds004015/versions/1.0.2), snapshot 1.0.2. The dataset
holds the ear-EEG (cEEGrid) recordings of the paper's 36 participants, who listened to one of two
simultaneous audio books.

| Claim | Outcome |
|---|---|
| The attended speaker is decoded above chance (72.13%) | Reproduced |
| Artifact correction does not significantly raise the accuracy | Reproduced |
| Best group hyperparameters are 95 to 140 ms and 10^-2 | Partially reproduced, on an assumption |
| Artifact correction leaves most 1 s segments nearly unchanged | Reproduced |
| Individual hyperparameters give a higher accuracy (82.59%) | Reproduced |
| With nested cross-validation the group's hyperparameters do better | Reproduced |
| Intersubject correlation (ISC) is higher with the same story | Reproduced |
| It is higher in 33 of 36 participants | Reproduced |
| The effect is there in components 1 and 2 | Reproduced |
| There is no evidence of it in component 3 | Reproduced |
| Only components 1 and 2 are above chance | Reproduced |
| Left-attending participants are classified from ISC (97.83%) | Reproduced |
| Right-attending participants are classified from ISC (80.05%) | Reproduced |
| Spatial patterns are similar for left, right and all | Reproduced, on an assumption |
| ISC is less often above chance than for cap EEG | Reproduced, with inputs |
| Spectral entropy falls over 30 minutes | Reproduced |
| Entropy falls in 12, rises in 5 and does not change in 19 participants | Reproduced, as drawn in the figure |
| Alpha power rises over 30 minutes | Reproduced |
| Attentional gain in envelope tracking correlates with the ISC effect | Not reproduced |
| Attentional gain is not related to entropy across participants | Reproduced |
| Nor over time within any participant | Reproduced, on an assumption |
| The ISC effect is not related to entropy | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The Methods correct the recordings for delays of 54 and 70 ms, and neither the dataset nor the code says whether
the archived markers are already corrected. The notebook takes them as corrected. Markers that lie exactly 54 ms
after the end of four Jaeger recordings and the response to the beeps in both studies support this. With the other
reading, which is shown too, the group hyperparameters and the absence of a relation of gain and entropy within
participants would not be reproduced. The attempt record, with the reasons and the differences from the paper's
method, is [`attempts/holtze-2022-01.yaml`](../../attempts/holtze-2022-01.yaml).

Checks made on the data: the counts of participants, sexes, ages, attended sides and selected blocks; that every
selected block fits inside its recording without a break; that no recording is deposited twice; that beep markers
and block markers line up with the EEG response and the envelopes for the group (14 of the 36 participants do not
pass the check against the envelopes individually); and that two stored envelopes agree with those computed from the
audio of snapshot 1.0.1 (r = 1.000000, differences up to 0.0006).

- `reproduce_holtze_2022.ipynb`: the analysis. It runs in under an hour on four CPUs, about two thirds of it the
  nested cross-validation, and prints both times.
- `ceegrid.py`: reading the recordings, and Python versions of the parts of clean_rawdata 2.4 (artifact subspace
  reconstruction), EEGLAB's filters, the mTRF-Toolbox 2.1 and MATLAB's pmtm that the paper uses, with
  correlated component analysis. Other notebooks on this dataset can import it.
