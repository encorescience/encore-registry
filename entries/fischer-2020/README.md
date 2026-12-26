# Fischer, Mojica Soto-Albors, Buck & Harnett (2020) from DRYAD:8gtht76k8

Tests the findings of [Fischer et al. (2020)](https://doi.org/10.7554/eLife.51458) that can be tested on
[doi:10.5061/dryad.8gtht76k8](https://doi.org/10.5061/dryad.8gtht76k8) (version 49922). The deposit holds
three mice, each imaged once naive and once expert (Figure 6). The main imaging group, the decoupled
stimulus presentation, the V1 axons and the inactivation sessions are not in it.

| Claim | Outcome |
|---|---|
| The learning mice reach a task score of 47.21 cm | Partially reproduced (rests on an assumption) |
| Some neurons gain or amplify tuning with training | Reproduced |
| The expert neurons encode space less clearly in the naive session | Reproduced |
| Location error is higher in naive than in expert mice | Partially reproduced |
| Frame brightness does not drift | Not reproduced |
| The other 50 claims | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

What the outcomes do and do not show:

- The task score is 44.45, 45.96 or 51.95 cm, by which lick counts as the first; only the second is within
  the paper's range. The third is the definition behind the summary plots deposited with two naive sessions,
  which show no task score. Which lick the authors used is open.
- Neurons that gain or amplify tuning exist, but amplified responses are no larger a share than between
  two sets of trials of one session, and more neurons lose tuning than gain it.
- Naive sessions have 12 to 27 trials per type, expert sessions 88 to 123. With equal trial numbers the
  difference in location error falls by about half on short and a third on long trials, and is no longer
  significant if trials are averaged first. Whether the naive code is worse within its own session is left
  undecided, as the answer changes with the session in which the neurons are chosen.
- The earlier session of each mouse is taken as naive. The files do not say so; the dates, the behaviour and
  the program version support it.

Checks made:

- Trial starts and frame rates agree with the paper.
- Reward positions agree with the paper in the naive sessions. The expert sessions fail this check: their
  reward zones end near 360 and 440 cm, where the paper has 340 and 400.
- The clock of the aligned dF/F agrees with the raw fluorescence to within 0.35 s, and the offset grows
  during five of the six sessions.
- Naive and expert ROIs match by id, with mostly equal sizes (84% to 92% of pairs are exactly equal, 93% to
  98% within 5%).
- No recording is deposited twice.

- `reproduce_fischer_2020.ipynb`: the analysis. It takes about five minutes.
- `rsc.py`: loading, selection of neurons and population vectors.

The attempt record is [`attempts/fischer-2020-01.yaml`](../../attempts/fischer-2020-01.yaml).
