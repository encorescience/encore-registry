# Ihlefeld, Alamatsaz & Shapley (2019) from Dryad t8c381f

Tests the findings of [Ihlefeld et al. (2019)](https://doi.org/10.7554/elife.47027) on
[DRYAD:t8c381f](https://doi.org/10.5061/dryad.t8c381f) (version 41502), which holds the lateralization
trials of ten listeners in two experiments, their audiograms, thresholds and training runs, and the paper's
Matlab and R code.

| Claim | Outcome |
|---|---|
| Labelled-line model predicts the same mean laterality at every intensity (Figure 1C) | Reproduced, on a weak test |
| Rate model predicts a bias to the midline at low intensity (Figure 1D) | Partially reproduced, on an assumption |
| Ten of twelve listeners reach the training criterion | Blocked: data missing |
| Trials, listeners and degrees of freedom | Reproduced |
| Softer sounds are perceived closer to the midline, experiments 1 and 2 (Figure 2C, D) | Reproduced |
| Variance explained, experiments 1 and 2 (80.6 and 80.4%) | Reproduced |
| Effect of ITD, experiments 1 and 2 | Reproduced, on an assumption |
| Effect of intensity on the extent of laterality, experiments 1 and 2 | Reproduced, on an assumption |
| No effect of intensity on the slope, experiment 1 | Reproduced |
| Effect of intensity on the slope, experiment 2 | Reproduced, on an assumption |
| Effect of pure tone thresholds, experiments 1 and 2 | Not reproduced |
| No response bias in experiment 1, a leftward one (-0.60) in experiment 2 | Not reproduced, on an assumption |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The numbers of Tables 1 and 2 that Equation 1 does not give come back closely with another model. It has the pure tone
threshold multiplied by intensity, as in a model commented out in the deposited R script, and a fixed intercept, which
was added here. The intercept of -0.60 is best read as an artefact of that model: in simulated data with a known positive
midline it often gives a strongly negative intercept.

The rate model of Figure 1D shows the bias to the midline at low intensity. It misses the test of invariance at high
intensity because its spontaneous rates are drawn anew at each level: that noise alone gives the difference found.
The outcome depends on the standard error the test uses, which the paper does not name.

Checks made on the data: every trial of the CSVs was found in the raw Matlab runs with an equal response,
trial counts, ITDs and levels match the design, and the audiograms are within the limits the paper states.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/ihlefeld-2019-01.yaml`](../../attempts/ihlefeld-2019-01.yaml).

- `reproduce_ihlefeld_2019.ipynb`: the analysis. It takes about ten minutes, most of it the
  labelled-line simulation under five seeds.
- `laterality.py`: loading, an implementation of the algorithm of R's `nlme` for this model, and ports of
  the two Matlab models.
