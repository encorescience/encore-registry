# Valdebenito-Oyarzo et al. (2024) from OpenNeuro ds004917

Tests the findings of [Valdebenito-Oyarzo et al. (2024)](https://doi.org/10.1371/journal.pbio.3002452) on
[OpenNeuro ds004917](https://openneuro.org/datasets/ds004917/versions/1.0.1), version 1.0.1. Participants chose between two
lotteries, and in half of the trials part of the probability was hidden. The paper models the share of the hidden probability
that people take into account, tau_i, and looks for its computation in the parietal cortex.

| Claims | Outcome |
|---|---|
| The rewards on OSF can be linked to the dataset's trials | Reproduced |
| Without ambiguity the more probable option is preferred; with it the preference goes, more so the more is hidden (four claims) | Reproduced |
| Probability and reward weigh on the choice; ambiguity lowers the weight of probability | Reproduced |
| Ambiguity spares the weight of reward | Partially reproduced |
| The tau_i model fits best; tau_i predicts the shift; no side bias; no reward bias | Reproduced |
| The group mean of tau_i is above 1 | Reproduced: 2.13 in the form the Methods give, and the paper's own values in the form of the deposited code |
| A prediction error lowers the next tau_i | Not reproduced |
| Winning does not change the next tau_i | Reproduced |
| The tau_i model beats a discount model | Not reproduced |
| tau_i is recovered from simulated choices; what a higher tau_i does in simulations | Partially reproduced |
| fMRI, reward of the chosen option in the ventral striatum | Reproduced |
| fMRI, midcingulate signal does not change the shift | Reproduced |
| fMRI, the other eleven claims (parietal, midcingulate, win, connectivity) | Not reproduced |
| Stimulation and EEG (22 claims) | Blocked: data missing |
| Replication sample (6 claims) | Blocked: dataset missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Three things about the dataset matter to anyone who uses it. In 23 of 24 EEG participants the `response` column of the events
holds the reaction time, so the choices under stimulation are lost. No events file holds the rewards; here they come from the
authors' R workspace on OSF. None of the anatomical images can be read at the addresses of the published snapshots.

Checks made on the data: counts of participants, sessions and trials; codes and ranges of every events column used; the sides and the choice codes, through the
win rate by chosen share; the length and resolution of the scans; the scanner's clock against the events, through the visual and motor cortex, which
holds in the group average and could not be confirmed in each participant.

- `behavior.ipynb`: data checks, problems found in the dataset, the link to the rewards, mixed models, and the tau_i model with its rivals.
- `models.ipynb`: the prediction error model, the discount model, and the simulations.
- `fmri.ipynb`: preprocessing, first-level and group models, connectivity, and trial-by-trial signals of 38 participants.
- `pdm.py`: loading, mixed models, and the Bayesian models in JAGS. `pdm_fmri.py`: the fMRI analysis, in Python, after the steps of FSL's FEAT.

The test of tau_i against 1 was first made on the parameter mu.tau_i, and gave not reproduced. A reader answered that in the Methods' form, where
participants' values are cut at zero, the quantity to test is the mean of the cut distribution
([`questions/valdebenito-oyarzo-2024.yaml`](../../questions/valdebenito-oyarzo-2024.yaml)), and the claim is now judged on that.

The three notebooks take about 90 minutes together. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/valdebenito-oyarzo-2024-01.yaml`](../../attempts/valdebenito-oyarzo-2024-01.yaml).
