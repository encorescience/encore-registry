# Gregory, Wang & Kessler (2021) from OpenNeuro ds003702

Tests the findings of [Gregory et al. (2021)](https://doi.org/10.1093/scan/nsab123) on
[OPENNEURO:ds003702](https://openneuro.org/datasets/ds003702/versions/1.0.2), snapshot 1.0.2. Participants in
virtual reality remembered kitchen items cued by an avatar's gaze or by a moving stick. The dataset holds the EEG of
47 participants, raw and as the authors cleaned it, the behaviour of 49, and the authors' scripts.

| Claim | Outcome |
|---|---|
| Location accuracy: cue type, validity, interaction, each cue (five claims) | Reproduced |
| Status accuracy: cue type, validity, interaction (three claims) | Reproduced |
| Reaction times, location and status (two claims) | Partially reproduced |
| Experiment 2 (two claims) and avatar ratings, on the authors' OSF tables | Reproduced |
| Theta rises and alpha falls at encoding | Partially reproduced |
| Cue shift: lower theta for the social cue, no alpha difference; eye contact period (three claims) | Reproduced; the two absences do not hold in every rerun |
| Encoding theta: lower on valid trials with the social cue | Reproduced |
| Encoding theta: higher on valid trials with the non-social cue; topography (two claims) | Reproduced, on an assumption; fragile |
| Encoding theta: no interaction over all electrodes | Reproduced, but it rests on one participant |
| Encoding theta: an interaction over occipital electrodes | Reproduced |
| Encoding alpha: lower on valid trials with each cue, no interaction (three claims) | Reproduced; the absence does not hold in every rerun |
| Probe: no effect of validity | Reproduced; the absence does not hold in every rerun |
| Supplement, EDAN absent | Partially reproduced |
| Supplement, ADAN: cue type; laterality (two claims) | Not reproduced |
| Supplement, ADAN: no interaction | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The assumption is that the P of one tail of the cluster test is held against 0.05, as the paper's P = 0.044 implies.
That is about a 10% test over both tails, not a two-sided test at 5%. Without sub-02 the interaction over all electrodes has
P = 0.006, so its absence in the 47 participants is weak evidence. The other claims of absence (alpha in the cue shift, the eye contact
period, the alpha interaction, the probe) each have a rerun, without certain participants or noisy trials, in which P falls below 0.05.

The two ADAN effects have the opposite sign when time zero is the cue shift at 3 s. They have the printed sign, and the
waveforms look like the supplement's figures, when time zero is 2.5 s. No ERP code is deposited, the folder for
the ERP data on OSF is empty, and the 2.5 s variant decides nothing. Under it the EDAN claim would not be reproduced, as cue type and laterality
interact. Its ADAN window ends as the cue starts to move, and the lateral difference there comes from the band-pass filter.

Checks made on the data: trial counts, the timeline of the EEG events, the average reference, duplicate recordings, the
match of every EEG trial with the behaviour (condition, answers, response time), the cue direction, against
the behaviour table and the raw signals of eight participants, and the power and cluster routines against MNE-Python. The problems found are in the attempt record,
[`attempts/gregory-2021-01.yaml`](../../attempts/gregory-2021-01.yaml).

- `reproduce_gregory_2021.ipynb`: the analysis. It takes about seven minutes, most of it reading 27 GB of EEG into memory
  a few files at a time.
- `vrwm.py`: reading the snapshot, Morlet power and the cluster permutation test as FieldTrip computes them, the 2 by 2
  ANOVA and the ERP measures. Other notebooks on this dataset can import it.
