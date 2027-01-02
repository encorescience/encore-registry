# Cavanagh et al. (2019) from OpenNeuro ds005114

Tests the findings of [Cavanagh et al. (2019)](https://doi.org/10.1007/s11682-019-00171-y) on
[ds005114](https://openneuro.org/datasets/ds005114/versions/1.0.0), snapshot 1.0.0: EEG of the DPX task in patients
with sub-acute mild traumatic brain injury and in controls over three sessions, with questionnaires and test scores.

| Claim | Outcome |
|---|---|
| table1-sample-and-attrition | Reproduced |
| table1-groups-differ-premorbid-iq | Reproduced |
| table1-neuropsychology | Reproduced |
| table2-injury-characteristics | Reproduced (assumption) |
| fig1-more-symptoms-in-mtbi | Reproduced |
| table3-only-nsi-converges | Reproduced |
| rivermead-no-change | Reproduced |
| table3-questionnaire-reliability | Reproduced |
| nsi-dimensions-correlated | Reproduced |
| fig3b-slower-rt-in-mtbi | Not reproduced |
| fig3a-accuracy-not-different | Not reproduced |
| table3-no-control-specific-deficit | Reproduced, not with the task program's probe codes |
| table3-task-reliability-range | Not reproduced |
| fig4ac-theta-power-cue-effect | Partially reproduced (assumption), depends on the seed |
| fig4eg-theta-synchrony-cue-effect | Not reproduced, depends on the seed |
| fig4d-theta-power-no-group-effect | Reproduced, depends on the seed |
| fig4h-bilateral-synchrony-no-group-effect | Reproduced, depends on the seed |
| table3-left-synchrony-group-by-session | Partially reproduced, depends on the seed |
| table3-right-synchrony-no-group-effect | Reproduced, depends on the seed |
| table3-eeg-reliability | Not reproduced, depends on the seed |
| fig5-synchrony-predicts-recovery | Not reproduced, depends on the seed |
| suppfig7-recovery-by-hemisphere | Not reproduced, depends on the seed and on the ICA solution |
| suppfig6-f5-misses-peak-session3 | Reproduced |
| suppfig11-no-posterior-difference | Reproduced (assumption) |
| suppfig8-no-fa-group-difference | Blocked: data missing |
| suppfig8-no-subject-specific-abnormalities | Reproduced, last step only |
| fig6ab-one-component-separates-groups | Blocked: data missing |
| fig6b-left-synchrony-lower-in-mtbi | Blocked: data missing |
| topf-does-not-explain-synchrony | Blocked: data missing |
| fig6c-fa-correlates-with-left-synchrony | Blocked: data missing |
| fig6c-weaker-correlation-in-mtbi | Blocked: data missing |
| fig6d-fewer-voxels-in-mtbi | Blocked: data missing |
| fig6e-lower-fa-in-mtbi | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: sex, age and group of participants.tsv against the authors' table; number of trials and shares
of the probe types; ranges of scores and reaction times; sampling rate and duration against the file sizes; the clock
of the triggers, from the response to the cue (within 40 ms of the other recordings in 159 of 181; the rest are named
in the notebook); recordings stored twice; the order of the channels; and the left synchrony against the
values the authors deposited, also with one processing step changed at a time (r = 0.79 over 58 participants).

The first version interpolated bad channels with the exact cosine, where EEGLAB uses another formula. This was corrected
after the first verification round, and all EEG results were computed again.

The second version gave other EEG values from the same seeds on another machine. Its ICA, which takes out the blinks, had
not converged, and rounding differences were enough to send some recordings to another solution. The fit now converges, its
input is in double precision, and the numerical routines are held to one set for all processors. The notebook also repeats
nine of the eleven EEG claims with a second ICA solution; one of them (suppfig7) changes outcome with it.

With the stable ICA, table3-eeg-reliability changed from partially reproduced to not reproduced, which the verifier agreed
with in a third round. It is fragile: seven of ten runs, the average of many draws, and the data without one outlying
recording would each be partially reproduced.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/cavanagh-2019-joint-01.yaml`](../../attempts/cavanagh-2019-joint-01.yaml).

- `reproduce_cavanagh_2019.ipynb`: the analysis. It takes about 45 minutes, most of it reading and processing 49 GB of EEG.
- `dpx.py`: loading the tables and events at the pinned version, scoring behavior, exclusions.
- `eeg_dpx.py`: the EEG pipeline (artifacts, ICA, surface Laplacian, wavelets, phase synchrony), in memory.
- `stats_dpx.py`: the mixed model with autoregressive residuals, reliabilities and the cluster test.
