# Even-Chen, Sheffer, Vyas, Ryu and Shenoy (2019) from dandiset 000121

Tests the findings of [Even-Chen et al. (2019)](https://doi.org/10.1371/journal.pcbi.1006808) on
[DANDI:000121](https://dandiarchive.org/dandiset/000121/0.261209.0511), version 0.261209.0511,
which holds threshold crossings of two 96-channel Utah arrays (PMd and M1) and hand tracking of
monkeys J and R in an instructed-delay center-out reaching task with four target configurations
(ring, horizontal line, vertical line, 3-rings). The analysis uses the PMd array only, as the
paper does.

| Claim | Outcome |
|---|---|
| Sessions have the Methods' configurations | Partially reproduced (R's line sessions exchanged) |
| R trial counts | Partially reproduced |
| J's four sessions per configuration | Not reproduced (2 of 4 in the dandiset) |
| Delays, reaction and reach times | Partially reproduced |
| 74 (J) and 80 (R) task-correlated PMd channels | Reproduced |
| Cumulative variance of the top 6 PCs | Reproduced |
| Variance captured by the spatial plane | Partially reproduced |
| Time course in the spatial plane | Partially reproduced |
| On- and off-axis deviations predict the hand at peak speed | Reproduced |
| Speed axis within each distance | Reproduced (assumed) |
| Distance information after regressing out speed | Reproduced |
| Distance projection half the speed projection | Not reproduced |
| Single-trial variance of the speed axis and plane | Not reproduced |
| Ellipses oriented along the mean state | Reproduced |
| On-axis deviation larger than off-axis | Partially reproduced |
| Relative deviations fall with distance | Reproduced |
| SVM accuracy for ring direction and distance | Not reproduced |
| SVM accuracy by ring of the 3-rings task | Partially reproduced |
| Arc-length errors the same across rings | Not reproduced |
| Distance error rises after projection to the plane | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dandiset holds all 7 of R's sessions and 8 of J's 16 (two per configuration), so J's results
rest on about half of the paper's trials. Method details the paper leaves open are those the
claims file fixed; the helper module `evenchen.py` says where each parameter comes from.

Checks made on the data (in the notebook's data check): the configuration of each session from
its target positions; trial counts, delays, the fraction of trials without a delay, and lost
hand samples per session; the hand position at peak speed against the target position (units in
mm); the electrode group and location of each unit and the silent channels of each array; that
spike times share the clock of the trials table (decoding the target from PMd counts before and
after target onset, before and after the go cue, and with the next trial's target); and that no
session is deposited twice (per-channel spike counts and trial times compared across sessions).

Run time about 10 minutes; peak memory about 1.1 GB. The files are streamed from the archive.
