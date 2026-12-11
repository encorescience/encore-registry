# Even-Chen, Sheffer, Vyas, Ryu & Shenoy (2019) from dandiset 000121

Tests the findings of [Even-Chen et al. (2019)](https://doi.org/10.1371/journal.pcbi.1006808) on
[DANDI:000121](https://dandiarchive.org/dandiset/000121/0.261209.0511), which holds the PMd and M1
threshold crossings, hand position and trials of monkeys J and R in an instructed-delay
center-out task with four target layouts. It holds all 7 sessions of monkey R and 8 of the 16
sessions of monkey J.

| Claim | Outcome |
|---|---|
| Sessions, dates and target configurations | Not reproduced |
| Monkey R trial counts | Partially reproduced |
| Monkey J trial counts | Blocked: data missing |
| Delays, reaction and reach times | Partially reproduced |
| 74 (J) and 80 (R) channels tuned to target position | Reproduced |
| Cumulative variance of the top six PCs | Reproduced |
| Share of condition-average variance in the spatial plane | Not reproduced |
| Time course of divergence and convergence in the plane | Not reproduced |
| A plane fit to direction alone has the same structure | Reproduced |
| x, y and speed axes nearly orthogonal without orthogonalisation | Not reproduced |
| Single-trial on- and off-axis deviations predict the hand at peak speed | Reproduced |
| Speed axis tracks speed within each reach distance | Reproduced |
| Distance remains after regressing out speed | Reproduced |
| Distance projection on the top PCs is half the speed projection | Not reproduced |
| Single-trial variance of the speed axis and the plane | Not reproduced |
| Single-trial ellipses point along the condition mean | Reproduced |
| On-axis deviations exceed off-axis deviations | Reproduced |
| Relative deviations decrease with distance | Reproduced |
| SVM accuracy, ring direction and distance | Not reproduced |
| SVM accuracy per ring of the 3-rings task | Not reproduced |
| Arc-length errors do not differ between rings | Reproduced (assumed tuned hyperparameters; seed sensitive) |
| Distance errors below arc-length errors | Reproduced |
| Plane projection raises distance errors (values) | Partially reproduced |
| Projected distance errors match arc-length errors | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the sessions and target layouts against the Methods; the trial counts,
delays, reaction and reach times; target positions against the hand position at target
acquisition (same units and axes, r above 0.98); the PMd units by their electrode group; the
clock of the spikes against the trials, by decoding target direction in 100 ms bins after target
onset (at chance before the target appears, above chance after); the hand series in every file
(1000 Hz, unit meters with conversion 0.001, so the values are mm; the held position changes at a
median interval of 16 to 17 ms); the electrode group and location of each unit range in every file; the speed
readings on a synthetic minimum-jerk reach; the descriptions of the trial columns used; the rig's is_delay_task flag against the delays.

What was found about the dataset: 8 of the 16 Jenkins sessions are missing; Reggie's sessions
dated as vertical by the Methods hold targets on the x axis (0.52 to 12 cm, 1.04 cm apart) and
those dated as horizontal hold targets on the y axis; Reggie has no trials without a delay and
delays up to 1000 ms (the paper says 10% without delay and 400 to 900 ms); Jenkins has trials
with a 1 ms delay as often as trials with none, and the rig's is_delay_task flag is true for both;
the paper's 912 Reggie 3-rings trials are the successful delayed trials of save_tag blocks 6, 8
and 10, a selection the paper does not describe. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/even-chen-2019-03.yaml`](../../attempts/even-chen-2019-03.yaml).

- `reproduce_even_chen_2019.ipynb`: the analysis. It takes about 12 minutes; streaming the 15
  files takes under two, the permutation test and the SVMs most of the rest.
- `evenchen.py`: loading the trials, the PMd delay counts, the target-aligned counts and the hand
  kinematics, and the PCA and plane measures. Other notebooks on this dandiset can import it.
