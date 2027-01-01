# Gherman and Philiastides (2018) from OpenNeuro ds002739

Tests the findings of [Gherman and Philiastides (2018)](https://doi.org/10.7554/elife.38293) on
[OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0: the
behaviour, EEG and fMRI of 24 people who judged the direction of moving dots and rated their
confidence.

| Claim | Outcome |
|---|---|
| The dataset holds the 24 subjects with EEG and fMRI for both runs | Partially reproduced |
| The subjects are those of the authors' Dryad deposit, trial by trial | Reproduced |
| Response time and accuracy; use of the rating scale | Reproduced (2 claims) |
| Ratings follow accuracy and response time; they depend little on earlier ratings or on the stimulus | Reproduced (4 claims) |
| Confidence is best decoded 708 ms after the stimulus | Not reproduced (509 ms) |
| Centroparietal scalp map of the confidence component | Reproduced, on weak evidence |
| Poor decoding locked to the rating prompt | Reproduced |
| Medium-confidence trials lie between Low and High: all, out of sample, correct only, errors only | Reproduced (4 claims) |
| Out-of-sample amplitudes agree with those of the full fit | Reproduced |
| Amplitudes follow accuracy and, moderately, the ratings | Reproduced (3 claims) |
| Amplitudes follow stimulus duration only weakly | Partially reproduced |
| Amplitudes do not depend on prestimulus alpha or the stimulus | Reproduced (2 claims) |
| Earlier amplitudes explain 3% of the variance of the current one | Not reproduced, by a margin of 0.0002 (R2 0.0248) |
| Choices are repeated more often after high amplitudes when the direction stays the same | Not reproduced |
| No such effect overall, or when the direction changes | Reproduced (2 claims) |
| The race model fits accuracy and response times | Reproduced (2 claims) |
| Model confidence follows neural confidence over subjects; mediation of the ratings | Not reproduced (2 claims) |
| BOLD rises with reported confidence in the decision phase (12 peaks) | Partially reproduced (*) |
| BOLD falls with reported confidence in the decision phase; both signs in the rating phase | Reproduced (3 claims) (*) |
| VMPFC and right precentral gyrus follow the EEG-derived signal | Not reproduced (2 claims) |
| Reported confidence has no significant effect in the VMPFC | Reproduced, at the edge of the threshold |
| Posterior cingulate follows the EEG-derived signal when ratings are left out | Not reproduced |
| No VMPFC effect of the EEG-derived signal in the rating phase | Reproduced |
| Other regions follow it in the rating phase | Not reproduced |
| Correlation of the two ratings regressors | Reproduced |
| Variance inflation of the design | Partially reproduced |
| VMPFC result with separate models, out-of-sample amplitudes, or a response regressor | Not reproduced (3 claims) |
| Coupling with the VMPFC during the decision (4 regions) | Partially reproduced |

(*) These four outcomes depend on how the ratings enter the model. The table is for ratings as they
are, which fits the authors' regressors. With demeaned ratings they would be, in order, reproduced,
not reproduced (falls, decision phase), partially reproduced (falls, rating phase) and not reproduced
(rises, rating phase).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The seven fMRI claims on the EEG-derived signal that fail have no single cause. Two things differ from the
authors' analysis, and the paper's text settles neither.

- The EEG windows. The paper's rule for choosing each subject's window does not give the windows the authors
  used. Part of the difference (88 of 202 ms) is that the Az curves here differ from theirs, and part
  (114 ms) is that the rule does not give their windows on their own curves either.
- How the amplitudes enter the model. The authors' deposited regressors hold the amplitudes plus an
  offset that makes the subject's lowest value about 0, so that missed trials count as the lowest confidence.
  The paper does not mention it.

The offset matters at least as much as the windows. With the offset and this attempt's windows, the posterior
cingulate pattern appears, and the VMPFC cluster falls just short of the size limit (137 voxels of 162).
With the authors' windows and no offset, the posterior cingulate effect appears and the VMPFC cluster does not,
unless the amplitudes are demeaned or missed trials are modelled apart. With both, the VMPFC cluster is strong.
The regions of the rating phase come back only in part, and the precentral cluster in no variant. Part of the
effect of the offset is a response to missed trials. These are variants, shown in `fmri.ipynb`, and decide no
outcome.

Some outcomes lie at the edge of a threshold.

- The registration to MNI space is random. An earlier pass of this code without a fixed seed, outside the
  notebooks, would have reversed "Reported confidence has no significant effect in the VMPFC". The
  notebook `registration_seeds.ipynb` gives every outcome that rests on group maps under two more seeds.
- The 3% of variance explained by earlier amplitudes is missed by 0.0002. Of the six combinations of decoder
  and window limit that the claims file lists, only the adopted one misses it.

Before using the EEG of this dataset, note that the files named sub-02 repeat those of sub-03, that
the files named sub-01 hold subject 2's recording, and that subject 1's EEG is missing. The channels
of every subject are linearly dependent, so a decoder without a penalty needs the empty combinations
removed. In four runs the EEG clock jumps by 10 or 20 s against the fMRI clock.

These checks passed: trial counts and RTs agree between the EEG and fMRI event files, and stimulus times do
up to one offset per run in the other 44 runs;
accuracy agrees with choice and direction; the 46 EEG recordings used answer to the stimuli of the
run they are used with; the BOLD of 42 of 48 runs is best explained by its own events, and four of
the other six lose only to a run with the same stimulus times.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/gherman-2018-01.yaml`](../../attempts/gherman-2018-01.yaml).

- `behaviour_eeg.ipynb`: checks of the files, behaviour, EEG decoder and race model (30 claims,
  about 40 minutes, with 35 GB of EEG streamed).
- `fmri.ipynb`: registration, first-level and group models of the BOLD data (16 claims, about 45
  minutes with four processes). The registration has a fixed seed.
- `registration_seeds.ipynb`: the same group maps and criteria under two other seeds of the registration
  (about 40 minutes). It decides no outcome.
- `confeeg.py`: loading of every file type of the dataset, the decoder and the trial measures.
- `conffmri.py`: registration to MNI space, prewhitened GLM, group statistics, clusters, PPI.
- `confmodel.py`: the race model, percentage bend correlation and mediation.
