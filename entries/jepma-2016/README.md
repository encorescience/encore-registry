# Jepma et al. (2016) from DRYAD:0r9p1

Tests the findings of [Jepma et al. (2016)](https://doi.org/10.1371/journal.pcbi.1005171) on
[DRYAD:0r9p1](https://doi.org/10.5061/dryad.0r9p1), version 3521. It holds single-trial prediction errors, learning
rates, normative model variables and P3 amplitudes of the 27 participants of the paper's EEG analyses.

| Claim | Outcome |
|---|---|
| fig2a-pe-learning-rate | Reproduced |
| fig2a-pe-noise-interaction | Reproduced (rests on an assumption) |
| fig2b-learning-rate-after-change-point | Reproduced |
| fig3a-p3-centroparietal | Blocked: data missing |
| fig3b-pe-p3 | Reproduced (rests on an assumption) |
| fig3b-p3-no-noise-effect | Reproduced |
| fig3b-p3-zero-pe | Reproduced |
| fig3b-p3-saturates | Reproduced (rests on an assumption) |
| fig3c-p3-predicts-learning-rate | Reproduced |
| fig3d-path-b | Reproduced (rests on an assumption) |
| fig3d-p3-mediates-pe | Reproduced (rests on an assumption) |
| erp-mediators-specificity | Blocked: data missing |
| erp-p2-negative | Blocked: data missing |
| model-variables-correlations | Reproduced (rests on an assumption) |
| fig4b-cpp-p3 | Reproduced |
| fig4b-ru-p3 | Reproduced |
| fig4a-p3-mediates-cpp | Reproduced (rests on an assumption) |
| fig4a-p3-mediates-ru | Reproduced (rests on an assumption) |
| atx-no-group-effect-learning-rate | Reproduced |
| atx-no-group-effect-p3 | Reproduced |
| atx-no-interactions | Reproduced |
| atx-no-effect-hazard-rate | Partially reproduced |
| hazard-rate-overestimated | Reproduced |
| change-point-trial-classes | Partially reproduced |
| normative-learning-rates-change-points | Partially reproduced (rests on an assumption) |
| fig5b-baseline-dependent-learning-rate | Blocked: data missing |
| atx-hazard-rate-not-baseline-dependent | Not reproduced |
| fig5c-beyond-regression-to-mean | Blocked: data missing |
| pitman-variance-learning-rate | Blocked: data missing |
| baseline-effect-controlling-subjective-state | Blocked: data missing |
| subjective-state-no-drug-effect | Blocked: data missing |
| p3-baseline-correlation | Blocked: data missing |
| p3-baseline-is-regression-to-mean | Blocked: data missing |
| p3-variance-no-difference | Blocked: data missing |
| no-between-subject-lr-p3-correlation | Reproduced |
| figure-1a-sequences (link, added by this attempt) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The outcomes that rest on an assumption depend on a choice the paper does not state. The main one is how trials
with a learning rate of 1 entered the transformed learning rate. With the paper's printed formula and precision weights,
the P3 mediates if they are kept, at any finite value tried, and does not if they are left out. The outcome of fig3b-p3-saturates depends on reading "low" prediction errors as 20 to 80.

The two claims on obvious and nonobvious change points are tested on two of the four outcome sequences, with the change points
printed in the paper's Figure 1A, transcribed into `predinf.py`. All participants did these two in one session, so claims that compare
their two sessions by trial class stay blocked. The outcome of normative-learning-rates-change-points is fragile: one change point,
2 units from the class boundary with means read to about 2 units, would bring it to reproduced if it were in the other class.

Checks made on the data: counts per participant, treatment and SD; the share of errors of 0 and the rates of missing P3
against the paper; blocks deposited twice (none); and that errors, learning rates and model variables agree with
one another, which they do to rounding error.

The attempt record is [`attempts/jepma-2016-01.yaml`](../../attempts/jepma-2016-01.yaml).

- `reproduce_jepma_2016.ipynb`: the analysis. It takes about two minutes.
- `predinf.py`: loading, recovery of the outcomes and predictions, the normative model and its fits, inference of
  change points, and the multilevel regression and mediation.
