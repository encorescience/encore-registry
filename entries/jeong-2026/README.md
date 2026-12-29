# Jeong & Choi, prefrontal ensembles during foraging under threat, from DRYAD:v9s4mw78c

Tests the findings of [Jeong and Choi](https://doi.org/10.7554/elife.93994) on
[DRYAD:v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c), version 418976, which holds 632 units of the prelimbic and
infralimbic cortex from five rats in 40 sessions with a robotic predator, their head tracking and their behaviour. The control
rats have behaviour only, and the sessions before surgery are absent.

| Claim | Outcome |
|---|---|
| No rise in withdrawals around 3 s in 6 s trials | Reproduced |
| Behaviour changed from shuttling to Lobsterbot sessions | Blocked, data missing |
| Licks fell in Lob1 and recovered by Lob3 | Blocked, data missing |
| 89% licking to closure in shuttling, 65% avoidance with the robot | Blocked, data missing |
| 632 units, 379 PL and 253 IL | Reproduced |
| Few units have place fields, patchy or broad | Blocked, methods underspecified |
| Distance decoded with 16.6 cm error, below shuffled | Reproduced |
| No PL and IL difference in distance decoding | Reproduced |
| Network and random forest beat other regressors | Reproduced |
| Outbound and inbound errors do not differ | Reproduced |
| Door-closed data decoded with 12.1 cm error | Reproduced |
| Control sessions decoded above shuffled | Blocked, data missing |
| Control sessions decoded less accurately | Blocked, data missing |
| Travel distance equal between groups | Blocked, data missing |
| Units and experiment explain the error | Blocked, data missing |
| Error lowest in the F-zone | Reproduced |
| N and E errors do not differ | Reproduced |
| F-zone still lowest with equalised distances | Reproduced |
| Non-navigational behaviour has higher error | Blocked, data missing |
| Leaving out non-navigational data improves decoding | Blocked, data missing |
| Vectors closer to their own zone centroid | Reproduced |
| E-zone most distinct (0.72, 0.94, 1.44) | Reproduced |
| Same order without the critical events | Reproduced |
| Head-entry units peak 150 ms before entry | Partially reproduced |
| Head-withdrawal units peak at 0 ms | Partially reproduced |
| Two head-entry sub-populations (366 and 189) | Partially reproduced |
| Three head-withdrawal sub-populations (380, 147, 62) | Partially reproduced |
| Stopping after a run does not modulate HE1 or HE2 | Reproduced (rests on an assumption) |
| Type 1 (299) and Type 2 (94) overlaps | Not reproduced (rests on an assumption) |
| Type 1 brief before entry, Type 2 sustained | Partially reproduced |
| Type 2 more common in PL, Type 1 in IL | Partially reproduced |
| Clusters robust to hyperparameters | Not reproduced |
| Avoidance and escape decoded with 72.7% accuracy | Reproduced |
| No PL and IL difference in event decoding | Reproduced |
| Withdrawal type predicted 6 s ahead | Reproduced |
| Type 2 units favour avoidance | Reproduced (rests on an assumption) |
| Unit importance for distance is small | Partially reproduced |
| Distance decoded without the top 20% of units | Partially reproduced |
| Unit importance for the event classifier is small | Reproduced (under the claim's seed only) |
| Events decoded without the top 20% of units | Reproduced |
| Importance scores uncorrelated | Not reproduced (rests on an assumption) |
| Types do not differ in importance for distance | Reproduced |
| Over 80% of distance units respond in the E-zone | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The clustering claims need care. The Methods describe one way of merging units and the paper's code uses another. The entry follows the
Methods, as the claims file asks, and shows the code's result beside it. The code gives every printed cluster count exactly, so the
shortfalls in the cluster sizes, the overlap, the PL and IL percentages and the robustness to hyperparameters are a mismatch between the
Methods and the code, not a failure of the data. With the code's clusters the claim that the types do not differ in importance for
distance would not be reproduced.

Three more outcomes are close calls. The importance for the event classifier matches under the claim's seed and under none of four others.
The error without the top 20% of units misses its tolerance by 0.12 cm, and the median importance for distance by 0.03 cm. The entry's shorter
training schedule could account for either miss, as runs of the code's own schedule on ten sessions show.

The regressor's shuffled control is trained for 1500 steps and keeps its last weights, where the code trains it beside the original and restores
it from the original's best step. Its error is the same with 4500 steps, and by the code's rule in five sessions.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/jeong-2026-01.yaml`](../../attempts/jeong-2026-01.yaml).

Checks made on the data: counts of sessions, trials and units, sessions or units deposited twice, the size of the arena, the timing of
attacks and gates, the deposited activity vectors against the spikes, and the clock of the spikes, the trials and the tracking against the recording system's
own stamps.

- `behaviour_and_events.ipynb`: the data check, the problems found in the files, behaviour, zones, event responses, clusters and the
  avoidance classifier. About 3 minutes.
- `distance_regressor.ipynb`: the network that decodes distance, and the claims that rest on it. About 56 minutes.
- `equalised_data_and_other_decoders.ipynb`: the network on equalised data, and other algorithms. About 38 minutes.
- `training_schedule_and_unit_checks.ipynb`: the code's own training schedule against the one used, the clock of one session, and the
  results without doubtful units. Decides no claim. About 41 minutes.
- `importance_and_control_by_the_codes_schedule.ipynb`: the importance of units and the shuffled control under the code's own training
  schedule, in ten sessions. Decides no claim. About 46 minutes.
- `lobster.py`: loading, event vectors, clustering and the classifier.
- `ann.py`: the network and its training.
- `prism.py`: the statistical tests.
