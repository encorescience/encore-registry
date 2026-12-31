# Broadway, Frank & Cavanagh (2018) from ds003519

Tests the behavioural findings of [Broadway et al. (2018)](https://doi.org/10.3758/s13415-018-0584-6)
on [OPENNEURO:ds003519](https://openneuro.org/datasets/ds003519/versions/1.1.0), snapshot 1.1.0: a
visuospatial working memory task with distractors, done by 27 people under cabergoline and placebo.

| Claim | Outcome |
|---|---|
| ospan-final-sample | Reproduced |
| k-condition-main-effect | Reproduced |
| distractor-decrement | Reproduced |
| table1-k-condition-by-drug | Reproduced |
| k-no-drug-main-effect | Reproduced |
| k-no-condition-by-drug | Reproduced |
| dprime-same-results | Partially reproduced |
| omnibus-condition-drug-ospan | Reproduced |
| omnibus-ancova-condition-by-drug | Reproduced |
| filtering-condition-drug-ospan | Reproduced |
| load-no-interactions | Reproduced |
| fig2a-no-drug-difference-by-group | Reproduced |
| fig4-ospan-k3-cabergoline | Reproduced |
| table2-ospan-other-cells | Reproduced |
| table2-correlations-homogeneous | Reproduced |
| kdelta-drug-effect | Reproduced |
| kdelta-drug-by-ospan | Reproduced |
| fig2b-crossover-means | Reproduced |
| fig2b-group-tests-not-significant | Not reproduced |
| fig3a-ospan-kdelta-placebo | Not reproduced |
| fig3b-ospan-kdelta-cabergoline | Reproduced |
| fig3ab-correlations-differ | Reproduced |
| fig3c-ospan-kdeltadd | Partially reproduced |
| fig4-partial-correlations | Not reproduced |
| fa-in-subsample | Not reproduced |
| fa-in-no-drug-effect | Reproduced |
| fig5a-fa-in-cabergoline-kdeltadd | Not reproduced |
| fig5b-fa-in-placebo-kdeltadd | Reproduced |
| fig5ab-correlations-differ | Not reproduced |
| table3-ospan-fa-in | Reproduced |
| table3-ospan-kdeltadd-subsample | Partially reproduced |
| table4-fa-in-cabergoline-unique | Reproduced |
| table4-fa-in-placebo-not-unique | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Read these before using the outcomes:

- The dataset gives the drug order in two opposite ways. The outcomes use that of
  `Placebo_Sessions.mat`, which the paper's numbers fit. With that of `participants.tsv` the
  direction of every drug effect is reversed. The files do not show which is true.
- The labels of the correct and incorrect response codes are exchanged in the events files.
- The paper's values for errors at distractor locations are matched by the probes that were not at a
  distractor location.
- The task code takes one away from the hits for each unanswered target probe. The paper's statistics
  on K are matched with that score. The outcomes count hits as the Methods describe.

Checks made: counts of people, sessions, conditions and probes; Ospan, sex and age across the
dataset's tables; response times against the 4 s deadline; duplicate recordings (none); the recovered
trial order against the triggers and against the onset jitter; the two snapshots against each other.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/broadway-2018-01.yaml`](../../attempts/broadway-2018-01.yaml).

- `reproduce_broadway_2018.ipynb`: the analysis. It takes about a minute.
- `vswm.py`: loads the task, recovers the trial order of each session, and computes K, d', the
  repeated-measures tests and the tests of correlated correlations. Other notebooks on this dataset
  can import it.
