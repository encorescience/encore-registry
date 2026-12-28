# Pagan et al. (2025) from dandiset 001550

Tests the findings of [Pagan et al. (2025)](https://doi.org/10.1038/s41586-024-08433-6) on
[DANDI:001550](https://dandiarchive.org/dandiset/001550/0.261214.1353), which holds the behaviour of 26
rats that switch between judging the location and the frequency of sound pulses. The electrophysiology
is not in it. The neural claims are tested on the spike counts and kernels in the paper's GitHub
repository, and the network claims on the three trained networks in its second repository.

| Claim | Outcome |
|---|---|
| The sessions can be linked to the paper's behavioural tables | Reproduced |
| 26 male Long Evans rats, 6 to 24 months old | Partially reproduced |
| 542 trials per session on average | Reproduced |
| 14.6 context blocks per session on average | Reproduced |
| Sessions last 2 to 4 hours | Reproduced |
| Blocks have at least 30 trials | Reproduced |
| 20 rats have more than 120,000 trials after training | Reproduced |
| Choices follow location in one context and frequency in the other | Reproduced |
| Rats switch within about four trials of a new block | Reproduced |
| Most rats learned the task in two to five months | Reproduced |
| Differential behavioural kernels converge | Reproduced |
| Location and frequency slope indices are not correlated across rats | Reproduced |
| Slope indices of the two halves of the trials correlate (r = 0.58) | Reproduced, on an assumption |
| Bilateral silencing of FOF impairs performance | Partially reproduced |
| The published cells can be linked to the sessions | Not reproduced |
| 3,495 units, by rat and region | Reproduced |
| Neural slope indices of the two features are not correlated | Reproduced |
| Behavioural and neural slope indices are anti-correlated (r = -0.73) | Reproduced, on an assumption, depends on the seed |
| Choice activity evolves along a line (81.3% and 73.3% of variance) | Reproduced, on an assumption |
| Choice axes of the two contexts are parallel (1.6 degrees) | Not reproduced |
| Irrelevant evidence is encoded in FOF | Reproduced, on an assumption |
| Slope indices are anti-correlated in engineered networks | Partially reproduced, on an assumption |
| Trained networks favour selection vector modulation | Blocked: not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Two outcomes rest on the form of the penalty in the behavioural regression. The Methods describe a ridge regression, and the
code penalises differences of neighbouring weights. The claims file takes the code's form, which gives the paper's
saved kernels. With a plain ridge and the claims' own seeds the correlation of the two halves (r = 0.687) and the correlation of
behavioural and neural indices (r = -0.606) would be partially reproduced. That varies with the seed. Of the four other
seeds one gives reproduced for the first, and one gives not reproduced for the second. The notebook shows all of them.

One session decides the last digits of the correlation of behavioural and neural indices. Session 170331a of P059 passes the
selection here and not with the paper's published relative weights, which are limited to 0 to 1. Without it the code's
penalty of 200 gives r = -0.731, the paper's -0.73, and all five seeds meet the criterion.

The claim that links the published cells to sessions asks for a contiguous run of a session's valid trials, which
67.8% of the cells meet. The outcome is a failure of that rule and not of the link. That rule is the claims file's and has no source in the paper; a reader was asked and kept
it. Matched by the times of their trials, a variant, 97.7% of the cells find exactly one session of the three
task protocols, and all 3,495 do when three TaskSwitch4repeat sessions of P100 are added.

The attempt record, with the reasons and the differences from the paper's method,
is [`attempts/pagan-2025-02.yaml`](../../attempts/pagan-2025-02.yaml).

- `reproduce_pagan_2025.ipynb`: the analysis. It takes about 25 to 45 minutes on 4 cores: 3 to 9 to stream the
  files, 12 to 20 to fit the behavioural kernels and 5 to 12 to simulate the networks.
- `earlier_findings.ipynb`: the findings of the earlier attempt (pagan-2025-01) that this one did not report,
  checked on this version. It streams every file once.
- `flexrats.py`: loading the sessions, the session selection, the behavioural kernels and slope indices,
  the paper's published tables and the matching of cells to sessions. Other notebooks on this dandiset
  can import it.
- `neural_models.py`: the population analyses of Figure 1 and the engineered networks of Figure 5c.
