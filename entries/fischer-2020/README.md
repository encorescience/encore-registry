# Fischer, Mojica Soto-Albors, Buck & Harnett (2020) from DRYAD:8gtht76k8

Tests the findings of [Fischer et al. (2020)](https://doi.org/10.7554/eLife.51458) that can be tested on
[doi:10.5061/dryad.8gtht76k8](https://doi.org/10.5061/dryad.8gtht76k8) (version 49922). The deposit holds
three mice, each imaged once naive and once expert (Figure 6). The main imaging group, the decoupled
stimulus presentation, the V1 axons and the inactivation sessions are not in it.

| Claim | Outcome |
|---|---|
| The learning mice reach a task score of 47.21 cm | Reproduced (rests on an assumption) |
| Some neurons gain or amplify tuning with training | Reproduced |
| The expert neurons encode space less clearly in the naive session | Reproduced |
| Location error is higher in naive than in expert mice | Partially reproduced |
| Frame brightness does not drift | Not reproduced |
| The other 50 claims | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The higher error in naive mice is no longer significant, in the base analysis, when the expert sessions
are cut to the naive sessions' number of trials.

Checks made: trial starts, reward positions and frame rates against the paper; the clock of the aligned
dF/F against the raw fluorescence (it agrees to within 0.35 s); naive and expert ROIs matched by id, with
equal sizes; no recording deposited twice.

- `reproduce_fischer_2020.ipynb`: the analysis. It takes about two minutes.
- `rsc.py`: loading, selection of neurons and population vectors.

The attempt record is [`attempts/fischer-2020-01.yaml`](../../attempts/fischer-2020-01.yaml).
