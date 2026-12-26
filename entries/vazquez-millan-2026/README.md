# Vázquez-Millán et al. (2026) from OSF:6gnr5

Tests the findings of [Vázquez-Millán et al. (2026)](https://doi.org/10.3758/s13428-026-03099-6) on
[OSF:6gnr5](https://osf.io/6gnr5/), which holds a free-operant task with 123 participants trained for
one or three days, a monetary devaluation of one outcome, liking ratings and questionnaires. The
claims on the data of Pool et al. (2022) and Gera et al. (2023) use the tables the paper's authors
extracted from them ([OSF:ezbrh](https://osf.io/ezbrh/)).

| Claim | Outcome |
|---|---|
| The dataset holds the paper's sample (123 participants, 107 kept) | Reproduced |
| The groups do not differ in gender or age | Reproduced |
| The groups do not differ in questionnaire scores | Reproduced |
| The devalued outcome is liked less, in both groups | Partially reproduced |
| The fractal of the devalued outcome is liked less, in both groups | Partially reproduced |
| Training has no main effect on liking | Reproduced |
| Cue and training interact marginally in outcome liking | Not reproduced |
| Bayes factors give no evidence for that interaction | Not reproduced |
| The amount of training does not change sensitivity to outcome value | Reproduced |
| Responding is higher for the valued outcome after devaluation | Reproduced |
| Training has a main effect on the change in response rate | Reproduced |
| A Bayesian ANOVA favours the model without the interaction | Reproduced |
| Response rates before and after devaluation (Figure 3) | Reproduced |
| Two clusters best fit the behavioral adaptation index | Reproduced |
| Most participants (71 of 107) are outcome-sensitive | Reproduced |
| More are outcome-sensitive after overtraining (40 of 52 against 31 of 55) | Reproduced |
| The outcome-insensitive cluster lies mostly above zero | Reproduced |
| Its mean is comparable to earlier outcome-sensitive clusters | Not reproduced (on an assumption) |
| Some participants are misclassified because of low baseline rates | Reproduced |
| The questionnaires reduce to three factors | Reproduced |
| The two stress factors correlate (0.61) | Reproduced |
| No factor moderates the change in responding | Reproduced |
| The same with varimax rotation | Reproduced |
| The same with OCI-R and BDI-II added | Reproduced |
| Outcome liking modulates the change in responding | Reproduced |
| The liking difference depends on the cluster | Reproduced |
| The clusters like the valued outcome equally | Reproduced |
| The adaptation index correlates with devaluation efficacy | Reproduced |
| Earlier data, hunger change does not modulate responding | Reproduced |
| Earlier data, pleasantness change modulates responding | Reproduced |
| Earlier data, hunger falls in both clusters, by different amounts | Reproduced |
| Earlier data, hunger does not differ between clusters | Reproduced |
| Pool data, liking depends on phase, cue and cluster | Reproduced |
| Gera data, liking depends on phase, cue and cluster | Reproduced |
| Earlier data, liking falls for both outcomes | Reproduced |
| Earlier data, clusters do not differ in liking before devaluation | Reproduced |
| Earlier data, the adaptation index correlates with pleasantness change | Reproduced |
| Earlier data, the adaptation index does not correlate with hunger change | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The deposited table of ratings, which the paper's code reads, disagrees with the raw task files for
participant 33 and for the devalued fractal of the 3-day group. Claims on ratings are decided on the
raw files, and the notebook shows the table's result beside each. With the table the ANOVA
statistics equal the paper's.

Checks made on the data: counts of participants, sessions and trials; ranges and units; the response
rate against presses and durations; the behaviour table and the ratings against the raw files; and
repeated recordings. The problems found, the reasons for each outcome and the differences from the
paper's method are in [`attempts/vazquez-millan-2026-01.yaml`](../../attempts/vazquez-millan-2026-01.yaml).

- `reproduce_vazquez_millan_2026.ipynb`: the analysis. It takes about five minutes.
- `osfdata.py`: reading the files from OSF into memory, checked against pinned hashes.
- `habit.py`: selection, adaptation index, change scores, clusters, factor scores and ratings.
- `rstats.py`: the statistics of the paper's R packages, written in Python.
