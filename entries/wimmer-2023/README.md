# Wimmer, Liu, McNamee & Dolan (2023) from OpenNeuro ds004398 and OSF szjxp

Tests the findings of [Wimmer et al. (2023)](https://doi.org/10.1073/pnas.2205211120) on
[OpenNeuro ds004398](https://openneuro.org/datasets/ds004398/versions/1.0.0), snapshot 1.0.0, and on
the trial-level behaviour the authors deposited on [OSF szjxp](https://osf.io/szjxp/). The OpenNeuro
snapshot holds one localizer MEG recording of one of the 24 participants, and that recording is
incomplete, so none of the MEG findings can be tested. The behavioural findings are tested on the OSF
trial table of all 24 participants.

| Claim | Outcome |
|---|---|
| Previous reward increases stay choices (beh-reward-stay) | Reproduced |
| No reward by start state interaction (beh-no-model-free-interaction) | Reproduced |
| Slower reaction times after a start state change (beh-rt-slower-different-start) | Reproduced |
| Model-based RL model fits best (beh-rl-model-comparison) | Reproduced, resting on an assumption |
| Option regression and its correlation with w (beh-option-regression) | Partially reproduced, resting on an assumption |
| World change reduces the reward effect (beh-world-change-cost) | Partially reproduced, resting on an assumption (a change to reproduced was proposed; the third verification round did not agree) |
| Model-based effect stable over time, model-free effect grows (beh-model-based-stable) | Partially reproduced |
| Memory performance (beh-memory-high) | Blocked: data missing |
| 26 MEG claims (decoding, sequenceness, replay effects, beamforming, time-frequency, RSA) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Checks made on the data: the snapshot's file list against the paper's sessions; the CTF header of
the one recording against the size of its `.meg4` file (it holds 239 of 414 channels, without the
trigger and eye tracking channels); the stray file `tmpr6fzgs1v` against the `.meg4` (a shorter copy
of its start); the BIDS sidecar against the CTF header (600 against 1200 Hz); the OSF trial table's
counts against the paper (24 participants, 3332 trials, 3.62 missed trials per participant against
3.75); the deposited history columns against those recomputed from the raw columns (97.5 to 98.3%
agreement; 79 of the 81 differing trials follow a missed trial of the same world, where the
deposited columns give a previous reward of 0); and the units of the reaction times (centred within
participant).

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/wimmer-2023-01.yaml`](../../attempts/wimmer-2023-01.yaml).

- `reproduce_wimmer_2023.ipynb`: the analysis. It takes about 25 minutes, most of them for the RL model
  fits and their checks and for the multilevel models with correlated random effects.
- `wimmer.py`: listing and reading the OpenNeuro snapshot (CTF header and single channels by range
  requests), reading the OSF files with their checksums, the trial variables, a Laplace approximation
  multilevel logistic model, per-participant fits under arm's bayesglm priors, TOST, and the RL models.
