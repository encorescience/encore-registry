# Campbell et al. (2023) from OpenNeuro ds004595

Tests the findings of [Campbell et al. (2023)](https://doi.org/10.5334/cpsy.96) on
[OpenNeuro ds004595](https://openneuro.org/datasets/ds004595/versions/1.0.0), snapshot 1.0.0: EEG
and behaviour of 27 hazardous drinkers and 26 controls in a three-armed bandit where novel alcohol
and non-alcohol images appear.

| Claim | Outcome |
|---|---|
| The groups match in sex, tobacco use, ethnicity, race, age and education | Reproduced |
| Hazardous drinkers have higher AUDIT and BDI scores | Reproduced |
| BDI and AUDIT correlate within hazardous drinkers (rho 0.445) | Partially reproduced |
| Hazardous drinkers rate alcohol images as more pleasant | Blocked: data missing |
| Those ratings rise with AUDIT | Blocked: data missing |
| The novel image is sampled on the trial after its insertion | Reproduced |
| On that trial the best alternative is chosen more than the novel image | Not reproduced |
| On that trial the novel image is chosen more than the worst alternative | Partially reproduced |
| Explore minus exploit depends on group and cue type | Reproduced |
| Hazardous drinkers explore novel alcohol images more | Reproduced |
| Controls explore novel non-alcohol images more | Reproduced |
| The POMDP fits the choices equally well in both groups | Reproduced |
| BONUS and IEV weights correlate negatively for non-alcohol cues only | Reproduced |
| BONUS depends on group and cue type | Reproduced |
| Hazardous drinkers have a higher BONUS for alcohol | Reproduced (rests on an assumption) |
| IEV does not differ by group or cue type | Reproduced |
| Choice depends on group, cue type and P3a together | Not reproduced (rests on an assumption) |
| Exploring alcohol goes with a larger P3a in hazardous drinkers | Not reproduced (rests on an assumption) |
| P3b is not related to choice | Reproduced (rests on an assumption) |
| BONUS relates to P3a more strongly for alcohol | Reproduced (rests on an assumption) |
| That holds in hazardous drinkers only | Reproduced (rests on an assumption) |
| IEV depends on group, cue type and P3a together | Partially reproduced (rests on an assumption) |
| IEV depends on group, cue type and P3b together | Reproduced (rests on an assumption) |
| BONUS is not related to P3b in hazardous drinkers | Reproduced (rests on an assumption) |
| Responses are slowest on the insertion trial | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The P3 results depend on which electrodes, epochs and components are removed. The authors did this
by eye and deposited the choices only in part, so automatic rules stand in for them. The amplitudes
rebuilt here correlate with the authors' at only 0.66 (P3a) and 0.60 (P3b), so every P3 outcome,
positive or negative, is a limited test. With the authors' own P3a amplitudes the Figure 3
interaction appears; with those rebuilt here it does not, which is not strong evidence against it.
The relations of the model weights to the P3 appear only with the trial before the insertion as the
pre-insertion trial, and those with P3a are weaker with the chosen than with the inserted cue type.
Both choices follow the authors' code. The relation of IEV to P3b depends on how the blinks are
removed: with the component numbers of the authors' list, which leave the blinks in 14 participants
here, it is not significant (p .117). The higher BONUS for alcohol in hazardous drinkers is
significant only without the correction the Methods state. The attempt record, with the assumptions and the problems found in the dataset, is
[`attempts/campbell-2023-01.yaml`](../../attempts/campbell-2023-01.yaml).

Checks made: the events of all 53 recordings against the trial table (response, image and outcome of
every trial), the participant data against the authors' table, the timing of the brain response
between participants (established in 40 of 53), what is left of the blinks after they are
removed (under a quarter in 52 of 53, most of it in one), the ported POMDP against the authors' fitted
weights, and the robust mixed model against ordinary REML and against the paper's printed numbers on
the authors' own table.

- `reproduce_campbell_2023.ipynb`: the analysis. It takes about 17 minutes, most of it streaming
  the EEG and fitting the P3 models under every reading.
- `bandit.py`: loading the snapshot, the trials after each novel image, the POMDP and the P3.
- `rlmm.py`: the robust linear mixed model of Koller (2016), as in the R package robustlmm.
- `readings.py`: the P3 models under every reading the claims leave open.
