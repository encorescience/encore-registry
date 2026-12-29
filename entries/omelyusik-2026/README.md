# Omelyusik et al. (2026) from OpenNeuro ds006136

Tests the findings of [Omelyusik et al. (2026)](https://doi.org/10.1016/j.neuroimage.2026.121718) on
[OPENNEURO:ds006136](https://openneuro.org/datasets/ds006136/versions/1.0.1), snapshot 1.0.1, which
holds intracranial recordings of the left and right middle frontal gyri (LMFG, RMFG) and middle
temporal gyri (LMTG, RMTG) of 13 patients in an object working memory task.

| Claim | Outcome |
|---|---|
| Utah cohort, 56, 31, 11 and 2% of trials with 3, 2, 1 and 0 items correct | Reproduced |
| Performance does not change with trial number | Reproduced |
| Performance does not depend on item position | Blocked: data missing |
| 84% of PFC and 83% of MTG channels are broadband modulated | Not reproduced |
| LMFG beta power falls and high gamma power rises in encoding and delay | Partially reproduced |
| Beta and high gamma come in brief bursts in every region and period | Reproduced |
| LMFG delay burst rates, 1.7 (high gamma) and 0.04 (beta) per second | Reproduced |
| LMFG beta burst rate falls in encoding and delay, high gamma rises in the delay | Partially reproduced |
| RMFG beta power falls in encoding only, high gamma does not change | Partially reproduced |
| RMFG burst rates do not change | Reproduced |
| LMFG beta and high gamma burst rates are anticorrelated (r = -0.08, 9 of 12) | Partially reproduced (reproduced with the toolbox's burst edges) |
| The same in RMFG (r = -0.03, 12 of 14) | Partially reproduced (reproduced with the toolbox's burst edges) |
| In 150 ms windows channels show both signs of correlation | Reproduced |
| RMTG high gamma power falls in encoding only, beta does not change | Partially reproduced |
| RMTG beta burst rate rises in encoding and delay | Partially reproduced, depends on the seed |
| RMTG delay burst rates, 0.72 (high gamma) and 0.19 (beta) per second | Reproduced |
| LMTG beta burst rate rises at the end of the delay | Not reproduced |
| LMTG power does not change | Reproduced |
| RMTG burst rates are anticorrelated (r = -0.04, 24 of 30) | Reproduced |
| LMTG burst rates are anticorrelated (r = -0.01, 12 of 15) | Reproduced (partially with the toolbox's burst edges alone) |
| LMFG high gamma bursting is higher in correct trials in the delay | Not reproduced |
| LMFG beta bursting is lower in correct trials in encoding | Not reproduced |
| RMTG beta bursting is higher in correct trials, mostly in the delay | Not reproduced |
| LMFG period averages show no effect of period or performance | Not reproduced (reproduced with the toolbox's burst edges and filter, under one coding) |
| RMTG beta period averages depend on period only | Partially reproduced |
| Raw burst rates depend on performance in RMTG and not in LMFG | Partially reproduced (reproduced with the toolbox's burst edges and filter, under one coding) |
| Raw rates depend on performance in RMFG (beta) and on period in LMTG (both bands) | Partially reproduced, on an assumption |
| LMTG high gamma bursting is higher in incorrect trials in encoding and delay | Partially reproduced, depends on the seed |
| Trial-by-trial RMTG beta rate depends on period and performance, with three post hoc tests | Partially reproduced |
| The performance difference shrinks when 2 of 3 counts as incorrect | Reproduced |
| LMFG high gamma and RMTG beta rates run in parallel, and LMFG beta and RMTG high gamma | Reproduced, on an assumption |
| LMFG leads RMTG in beta phase in the delay of correct trials | Not reproduced, on an assumption |
| RMTG leads at the end of the delay of incorrect trials | Not reproduced, on an assumption |
| PBC of LMFG phase and RMTG bursts is higher in the delay than in fixation | Reproduced |
| The same PBC rises in encoding and delay (cluster test) | Reproduced |
| PBC of RMTG phase and LMFG bursts does not change | Not reproduced (reproduced with the toolbox's burst edges and filter) |
| PBC rises in P6 and in MU7 | Partially reproduced |
| 13% of channel pairs have bursts at preferred phases | Reproduced |
| Preferred phases, 40 and 0 degrees, and -20 and 80 degrees | Reproduced |
| PBC of LMFG phase and RMTG bursts is higher in correct trials in the delay | Reproduced |
| PBC of RMTG phase and LMFG bursts is higher in incorrect trials in early encoding | Not reproduced under the claim's seed; holds in 93 of 100 random splits with one baseline, and with the toolbox's burst edges and filter |
| PBC rises briefly in the delay for LMFG with LMTG and within LMTG | Reproduced under the claim's seed; partially reproduced with all sign flips |
| Pairs with the highest PBC separate correct and incorrect trials | Partially reproduced, on an assumption (reproduced with the toolbox's burst edges and filter, under one seed) |
| Mutual information of LMFG and RMTG bursts does not change | Reproduced, on an assumption |
| LMFG and RMTG beta phase locking falls late in the delay, and is lower in correct trials | Reproduced |
| Beta phase locking within RMTG rises in encoding and delay | Reproduced |
| Missouri cohort performs better (76.5% with 3 of 3) | Reproduced |
| Missouri cohort, burst rates do not change in the delay | Reproduced |
| RMTG beta burst rate is 0.04 in both cohorts | Reproduced |
| Missouri LMFG burst rates are anticorrelated (r = -0.04, 9 of 11) | Not reproduced (partially with the toolbox's burst edges) |
| Missouri LMTG and RMTG burst rates are anticorrelated | Partially reproduced |
| Missouri RMFG burst rates are positively correlated (r = 0.06, 6 of 6) | Partially reproduced |
| Missouri cohort, PBC does not change | Reproduced |
| MU7, RMTG beta burst rate rises | Blocked: data missing |
| MU7, PBC rises in both directions | Blocked: data missing |
| MU7, 48, 35, 12 and 5% with 3, 2, 1 and 0 items correct | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Many outcomes turn on the null of the cluster test. The Methods cite Maris and Oostenveld (2007),
and the paper's code forms its null in another way, which finds clusters in more than half of tests
without an effect. The main results use the cited method and the notebook shows both.

PBC of LMFG phase and RMTG bursts rises in the delay (Figures 5b, 5c and S18), and is higher in correct
trials (Figure S9), just as much when phase and bursts come from different trials. These results are
reproduced and are not evidence of coupling within trials. PBC between LMFG and LMTG and within LMTG
(Figure S10) does not rise with mismatched trials, but there too the observed PBC is not significantly
above the mismatched. The paper prints no PBC value for most of these claims, so they are judged on the
direction and time of the effect.

The paper's toolbox detects bursts with two settings that the Methods do not give, a rule for bursts cut
by the edge of a trial and a filter of order 6 instead of 5. The table marks the outcomes that change with
them (cell `toolbox-edges` and the claims' own cells).

All seven channels whose coordinates contradict their hemisphere are labelled RMTG. The notebook repeats
every RMTG claim without them, and some outcomes change (cell `opposite-hemisphere`). Most of those also
change when as many other channels are left out (cell `opposite-hemisphere-control`).

The attempt record, with the reasons, the assumptions and the differences from the paper's method, is
[`attempts/omelyusik-2026-01.yaml`](../../attempts/omelyusik-2026-01.yaml).

Checks made on the data: counts of subjects, channels, modulated channels and channel pairs against
the paper; units, sampling rate and trial length; agreement of trial numbers and items across
channels; correlation of channels within the same trial and the next one; copied trials, and trials
shared by the two sessions of MU2; the time of the response to the first stimulus (weak in P4, MU1,
MU4 and MU5); hemisphere of the electrode coordinates against the labels; and the files of snapshots
1.0.0 and 1.0.1.

- `reproduce_omelyusik_2026.ipynb`: the analysis. It takes about nine minutes.
- `owm.py`: loading the recordings, burst detection, the cluster tests, the GLMEs and the coupling
  measures, with the source of each parameter. Other notebooks on this dataset can import it.
