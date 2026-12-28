# Gado & Gamer (2025) from OSF mc85y

Tests the findings of [Gado & Gamer (2025)](https://doi.org/10.3758/s13428-025-02627-0) on the aggregated
data of [OSF mc85y](https://osf.io/mc85y/). The project holds the data of both experiments: the agent
ratings, gaze, interpersonal distances, room events and clicks, and the physiology of 48 participants per
experiment. The paper says the project also holds its code, but it does not; the code is read from the first
author's public repository (github.com/sabrinagado/virtualvisit).

| Claim | Outcome |
|---|---|
| Samples of both experiments (48 each, age) | Reproduced |
| Ratings: likeability, fear, anger, attractiveness, previous behavior; SPAI effects on fear; no other effects | Reproduced (7 claims) |
| Acquisition heart rate, biphasic, Experiment 1 | Reproduced, sensitive to the seed: the early cluster exceeds the critical length under the claim's seed only |
| Acquisition heart rate Experiment 2, pupil, no skin conductance effect, no SPAI clusters | Reproduced (4 claims) |
| Usable physiological data and exclusions | Partially reproduced |
| Acquisition gaze: dwell time and shifts (5 claims) | Reproduced |
| Test-phase gaze (4 claims) | Reproduced |
| Minimal distance, Experiment 1 (3 claims) | Reproduced |
| Minimal distance, Experiment 2, condition effect | Partially reproduced: only with the code's selection of samples, not with every test-phase sample |
| Minimal distance, Experiment 2, visible only and no SPAI effect | Reproduced (2 claims) |
| Time in rooms, time in view, clicks | Reproduced (3 claims) |
| Supplement: heart rate, skin conductance level and pupil by phase | Reproduced (3 claims) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's linear mixed models (Pymer4 and lme4, type III F-tests, Satterthwaite df) are computed in
Python by `vsc.lmm`, since R is not in the entry's environment. It gives the paper's F values and df to two
decimals. The acquisition-phase cluster tests judge the repeated-measures ANCOVA the Methods name. The code's
OLS model is shown as a variant.

Checks of the data made in the notebook: participant counts per table and their match to the included
sample; that SPAI is one value per participant and the same in every table; the ranges of ratings, gaze
proportions, shifts, distances and physiological measures; the 5 Hz distance and 10 Hz interaction sampling; a
search for recordings deposited twice; and the timing of the condition contrast after the interaction onsets.
After the first verification round the notebook also shows the participants absent from the heart-rate files,
what the Figure 3 legend's N counts, the pupil usable data under other selections of phases, and the windows behind
`Gaze Proportion`. After the second, it also prints the OSF API's current file versions, the columns of earlier
versions of `pupil.csv`, the usable-data lines the paper's code printed, and how that code decides a cluster is
significant; the cluster tests now apply the criterion's rule and show the code's. Findings: the pupil `Proportion` column does not give the paper's usable-data percentages under
any selection of phases; the skin conductance interaction file holds only interactions with a skin conductance
response, which leaves both interactions for 17 and 18 participants in the file as deposited (17 and 16 in the
judged test, after the code's response check), and the files do not say so; and there is no
codebook.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/gado-2025-01.yaml`](../../attempts/gado-2025-01.yaml).

- `reproduce_gado_2025.ipynb`: the analysis, about fifteen minutes, most of it the permutation tests.
- `vsc.py`: loading the pinned files, the LMM with Satterthwaite tests, and the cluster permutation tests.
