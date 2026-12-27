# Lecca et al. (2020) from Zenodo record 7735944

Tests the claims of [Lecca et al. (2020)](https://doi.org/10.1016/j.celrep.2020.107752) that can be
tested on [Zenodo record 7735944](https://doi.org/10.5281/zenodo.7735944): two defensive strategies of
mice under a looming shadow, runaway and action-locking, and the calcium activity of the lateral habenula
around them, in bulk and in 248 single cells. The frontal looming, silencing and locomotion data are not
in the record.

| Claim | Outcome |
|---|---|
| The same looming stimulus evokes two defensive strategies in the same mice, runaway in most trials (56) and action-locking in a smaller fraction (23). | Reproduced |
| Runaway comes with an abrupt increase in speed at the behavioural onset and action-locking with a decrease. | Partially reproduced |
| The strategy depends on the distance from the nest, with action-locking confined mostly to trials far from it (chi-square 31.68, 7 degrees of freedom). | Reproduced |
| The probability of runaway falls and that of action-locking rises with the distance from the nest (r = -0.883 and 0.884). | Reproduced |
| Action-locking is more likely outside the area under the looming shadow (20 runaway against 21 action-locking trials) than under it (36 against 2). | Partially reproduced |
| The time from looming onset to response does not differ between runaway and action-locking (1.631 against 1.797 s). | Reproduced |
| Action-locking lasts longer than runaway (9.58 against 1.52 s), up to tens of seconds. | Reproduced |
| Onset and duration of runaway and of action-locking do not change between the first and the last such response of each mouse. | Reproduced |
| LHb bulk calcium signal rises around the onset of runaway. | Reproduced |
| LHb bulk calcium signal falls as action-locking develops. | Partially reproduced |
| The area under the calcium trace aligned to the behavioural onset is larger for runaway than for action-locking (26.14 against 3.05). | Not reproduced |
| In the 0.5 s before the behavioural onset the LHb signal does not differ between runaway and action-locking (AUC 1.45 against 0.75). | Reproduced |
| LHb signal rises time-locked with the looming onset, before the behaviour, in runaway and in action-locking trials. | Reproduced |
| The looming-evoked rise in LHb signal is of similar size in runaway and action-locking trials (AUC 0.94 against 0.97). | Reproduced |
| A frontal looming stimulus mostly evokes no reaction (18 of 28 trials), while the overhead one always evokes runaway or action-locking (28 of 28). | Blocked: data missing |
| LHb signal changes significantly at the onset of overhead looming and not at the onset of frontal looming. | Blocked: data missing |
| The looming-evoked LHb signal is larger for overhead than for frontal looming (AUC 1.97 against 0.53). | Blocked: data missing |
| Among frontal looming trials, the LHb signal is larger when the mouse reacts than when it does not (AUC 1.49 against 0.10). | Blocked: data missing |
| For similar increases in speed, LHb signal rises during looming-evoked runaway and not during spontaneous movement (1.19 against 1.00 normalized photons). | Reproduced |
| For similar decreases in speed, LHb signal falls more during looming-evoked action-locking than during spontaneous slowing (0.92 against 0.98 normalized photons). | Reproduced |
| In mice that express GFP only, the signal shows no change around runaway or action-locking. | Partially reproduced |
| Silencing the LHb with Jaws during looming reduces defensive responses; mice fail to react in 27 of 45 trials, against 3 of 45 in GFP controls. | Blocked: data missing |
| Red light lowers the firing of LHb neurons in the Jaws-infected hemisphere (4.51 to 3.2 Hz) and not in the other hemisphere (6.12 to 6.16 Hz). | Blocked: data missing |
| The mix of responses to looming with light does not differ between the three mice of the GFP group, or between the three of the Jaws group. | Blocked: data missing |
| Outside looming, the light does not change the speed of GFP or of Jaws mice. | Blocked: data missing |
| The miniscope recordings hold 248 LHb neurons from 4 mice, 62 per mouse on average. | Reproduced |
| Averaged over the 248 neurons, calcium activity rises at runaway and goes the opposite way during action-locking. | Reproduced |
| Single LHb cells respond in varied combinations to the two behaviours; the largest group is excited in runaway and inhibited in action-locking (73 cells). | Reproduced |
| Across cells, the mean responses to runaway and to action-locking are weakly and negatively correlated (r = -0.208). | Partially reproduced |
| The responses of single cells vary across trials of the same behaviour; on average a cell is excited in 38% of runaway trials and inhibited in 33% of action-locking trials. | Partially reproduced |
| Unsupervised clustering of the trial-averaged responses of the 248 neurons to runaway and action-locking gives 8 clusters. | Not reproduced (depends on the seed) |
| Every cluster is represented in each of the four mice. | Partially reproduced |
| Clusters 1 to 5 resemble the bulk photometry signal, rising at runaway and falling at action-locking. | Reproduced |
| Clusters 7 and 8 are only weakly modulated during runaway and action-locking. | Partially reproduced |
| In clusters 3 and 6 the activity before the action already differs between trials that end in runaway and in action-locking. | Reproduced |
| The activity of the clusters does not follow spontaneous starts and stops of movement. | Blocked: data missing |
| Averaged over all neurons, the strategy of a trial can be decoded above chance from single-neuron activity before the action (-3 to 0 s), at it (0 to 3 s) and after it (3 to 6 s). | Reproduced |
| Before the action (-3 to 0 s), only neurons of clusters 3 and 6 decode the upcoming strategy above chance. | Partially reproduced (depends on the seed) |
| After the action, all clusters but cluster 6 decode the strategy above chance in at least one epoch (clusters 1, 2, 3, 4, 7 and 8 at 0 to 3 s; clusters 1, 2, 3, 4, 5 and 7 at 3 to 6 s). | Reproduced (depends on the seed) |
| Neurons of the predictive clusters 3 and 6 lie more caudally in the LHb than those of the other clusters (48 of 57 caudal, against 108 of 191). | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Checks of the data that passed: the counts of trials and cells are the paper's, the looming-aligned
traces match their labelled copy, the variance explained by the principal components equals the authors'
file, and the baselines written under the 248 cells of the averaged sheets are those of their traces. All 24 files
of the record were searched for the missing experiments, two of them, in an old binary format, only through their
readable strings.

One recording is in both the runaway and the action-locking set of onset-aligned photometry traces, and two
traces carry a label that contradicts another table of the dataset. The notebook shows these and the other
problems found, each in a cell of its own.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/lecca-2020-01.yaml`](../../attempts/lecca-2020-01.yaml).

- `reproduce_lecca_2020.ipynb`: the analysis. It takes about seven minutes, much of it streaming.
- `habenula.py`: streaming and parsing of the record's Excel, Prism and notebook files, trace matching,
  repeated measures ANOVA, single-cell classes, clustering and decoding. Other notebooks on this record
  can import it.
