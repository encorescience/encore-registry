# Fleming, Sharma, Lewis, Whalley & Nord (2026) from OSF:b9z5v

Tests the findings of [Fleming et al. (2026)](https://doi.org/10.1016/j.bpsgos.2025.100645),
"Metabolism and the Mind: Investigating the Link Between Glucose Control and Reinforcement Learning
in Humans", on [OSF:b9z5v](https://osf.io/b9z5v/), whose `Data and code.zip` (version 1) holds the
raw task, questionnaire and continuous glucose monitor (CGM) data of all 56 participants recruited
and the authors' R and Stan code. The validation claims also read the later study the paper
combines with this one, [OSF:rcusg](https://osf.io/rcusg/) (`for OSF.zip`, version 1).

| Claim | Outcome |
|---|---|
| 48 of 56 participants kept (4 attention, 4 CGM exclusions) | Reproduced |
| Sample demographics (Table 1) | Reproduced |
| Both learning models fit well | Reproduced |
| LOO favours two learning rates by about 16 standardised units | Reproduced |
| Parameter recovery r = 0.94, 0.95, 0.90 | Reproduced |
| iAUC rises with age, this study and the combined sample | Reproduced |
| Fasting glucose rises with age in the combined sample only | Reproduced |
| iAUC not associated with adiposity | Reproduced |
| Fasting glucose rises with adiposity | Reproduced |
| Fasting glucose and iAUC correlate at r = 0.15 | Reproduced |
| Reward learning rate correlates with iAUC (r = 0.32) | Reproduced |
| Loss learning rate correlates with iAUC (r = 0.23) | Reproduced |
| Outcome sensitivity not linked to iAUC | Reproduced |
| Both learning rates correlate with fasting glucose | Reproduced |
| iAUC does not predict accuracy | Reproduced |
| Modest link of iAUC with win-stay | Reproduced, under the code's definition of a win or with readings up to 2 h |
| Reward learning rate with PHQ-9, SHAPS and AES | Reproduced |
| Weaker link of iAUC with PHQ-9 | Reproduced |
| No link of iAUC with other symptom scales | Not reproduced: the AES 66% HDI excludes 0 |
| Affect ratings decline over training | Reproduced |
| Reward learning rate slows the decline of engagement | Reproduced |
| Training and test-phase accuracy patterns (Figure S4) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The four validation claims use OSF:rcusg as an outside input (`data: with_inputs`). The method
details the claims file leaves open are taken from the authors' code in the zip: the end of the
2 h glucose window, the definition of a win for win-stay, the attention rule, each model's initial
Q, the trial index and random effects of the affect models, and the questionnaire scoring; the
notebook prints the excerpts of the code it follows (cell 5). Stan and rstanarm are replaced by NumPyro and a Gibbs
sampler with the same likelihoods and priors. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/fleming-2026-01.yaml`](../../attempts/fleming-2026-01.yaml).

Checks made on the data (shown in the notebook's `sanity` cells): trial, rating and participant
counts; the reward rate of each symbol against the Methods' probabilities; questionnaire score
bounds; the start of each CGM series against the scheduled start and the reported CGM time; the
exclusions against the key.

- `reproduce_fleming_2026.ipynb`: the analysis. Its last cell prints the run time and peak memory:
  44.8 minutes in the run verified in round 2 and 81.0 in the revision after it, on a slower runner, almost all
  of it in the learning model and mixed model fits. The run times printed for each fit cover only
  the start of the sampling (JAX returns before the draws are computed).
- `glucose_rl.py`: loading the zips, the glucose, task and questionnaire measures, the learning
  model in NumPyro, and the regressions. Other notebooks on this project can import it.
