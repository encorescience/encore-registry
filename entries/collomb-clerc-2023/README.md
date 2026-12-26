# Collomb-Clerc et al. (2023) from figshare 23659896

Tests the findings of [Collomb-Clerc et al. (2023)](https://doi.org/10.1038/s41467-023-42380-6) on
[figshare 23659896](https://doi.org/10.6084/m9.figshare.23659896.v1), version 1: the behaviour of 8
patients in a reward and punishment learning task, and the 4 to 12 Hz power (LFO) at 48 thalamic sites.

| Claim | Outcome |
|---|---|
| fig1d-slower-punishment | Partially reproduced |
| fig1e-above-chance | Reproduced |
| fig1e-accuracy-no-difference | Reproduced |
| fig1g-last-four-trials | Reproduced |
| fig1h-ql-better-than-random | Reproduced |
| fig2c-qp-after-cue | Partially reproduced (assumption on the sign of losses) |
| fig2c-no-qr-after-cue | Not reproduced |
| fig2c-qp-above-qr-after-cue | Not reproduced |
| 19 claims on choice-locked or outcome-locked activity, other frequency bands, nuclei and cortex | Blocked: data missing (18), cortical data not public (1) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The choice-locked and outcome-locked files hold the first trial of each patient only, which blocks most
of the paper's findings.

Checks made: the task structure and outcome probabilities against the Methods; trial counts of the LFO
file against the behaviour; the trial order of the two files, through the link of LFO with reaction time; the
scaling of the LFO; and the correlation between sites. The zero of the LFO time axis was not checked.

The attempt record is [`attempts/collomb-clerc-2023-01.yaml`](../../attempts/collomb-clerc-2023-01.yaml).

- `reproduce_collomb_clerc_2023.ipynb`: the analysis, about one minute.
- `thalamus.py`: loading, the Q-learning fit, the regressions and the cluster permutation test.
