# Fontenele et al. (2024) from Figshare 25451788

Tests the findings of [Fontenele et al. (2024)](https://doi.org/10.1126/sciadv.adj9303) on
[Figshare 25451788, version 1](https://doi.org/10.6084/m9.figshare.25451788.v1), which holds spike times and wheel speed of 11 of
the paper's 19 recordings from mouse motor cortex. `recordings_fontenele_2024.ipynb` tests the claims on the recordings and
`model_fontenele_2024.ipynb` those on the Hawkes process model. `crit.py` loads the data and holds the measures; `hawkes.py` simulates the model.

| Claim | Outcome |
|---|---|
| recordings-and-units | not reproduced |
| mean-firing-rate | not reproduced |
| fig1c-pcs-for-95-percent | not reproduced |
| fig1ef-power-law-avalanches | reproduced |
| fig1g-crackling-noise | not reproduced, rests on an assumption |
| fig1ei-five-pcs-keep-criticality | reproduced, rests on an assumption |
| fig1ef-rest-not-power-law | not reproduced, rests on an assumption |
| fig1j-first-pcs-carry-power-law | reproduced, rests on an assumption |
| fig1k-critical-dimension | not reproduced, rests on an assumption |
| figs1-subspace-stable | partially reproduced, rests on an assumption |
| figs1-stability-needs-coarse-graining | reproduced, rests on an assumption |
| cv-spike-count-range | not reproduced |
| cv-isi-range | reproduced |
| figs2-unrelated-to-running | reproduced, rests on an assumption |
| figs3-discard-20-percent | reproduced, rests on an assumption, depends on the seed |
| figs3-discard-half | not reproduced, rests on an assumption, depends on the seed |
| figs3-discard-top-loadings | reproduced, rests on an assumption |
| fig2a-variance-first-five-pcs | reproduced |
| fig2b-engaged-neurons | reproduced, rests on an assumption |
| fig2c-correlation-with-population-sum | reproduced |
| fig2d-range-needs-coarse-graining | reproduced, rests on an assumption |
| fig2d-remaining-pcs-never-two-decades | reproduced, rests on an assumption |
| fig2f-threshold-dependence | reproduced, rests on an assumption |
| figs4-zero-threshold-misses-power-law | reproduced |
| fig2g-size-exponent | partially reproduced, rests on an assumption |
| fig2gj-scaling-law-above-10-ms | partially reproduced, rests on an assumption |
| figs5-exponential-without-coarse-graining | reproduced |
| figs5-power-law-with-coarse-graining | reproduced |
| figs5-lognormal | reproduced, rests on an assumption |
| fig3gh-experiments-in-isi-units | reproduced, rests on an assumption |
| fig3gh-isi-units-more-consistent | reproduced, rests on an assumption |
| fig3c-model-critical-at-one | reproduced, depends on the seed |
| fig3dg-model-power-law-near-criticality | reproduced, rests on an assumption |
| fig3f-model-exponents-match | reproduced, rests on an assumption |
| fig3gh-experiments-match-near-critical-model | reproduced, rests on an assumption |
| fig3i-model-one-dimensional | reproduced, rests on an assumption |
| figs6-model-subsampling | partially reproduced, rests on an assumption, depends on the seed |
| figs7-local-connectivity-higher-dimension | reproduced, rests on an assumption |
| fig4cd-variance | reproduced, rests on an assumption |
| fig4d-skewness | reproduced, rests on an assumption |
| fig4e-autocorrelation | reproduced, rests on an assumption |
| fig4f-pairwise-correlations | reproduced, rests on an assumption |
| fig4g-wheel-speed | reproduced, rests on an assumption |
| tables1-previous-studies | blocked |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Most outcomes rest on one assumption. The paper does not say which exponents its power-law fit allowed, and without bounds the fit
accepts data that are not power laws. The bounds are taken from a later routine by the same authors, and the notebooks show each result with
other bounds too.

Checks made: file sizes and MD5, sorting and sampling grid of the spike times, wheel sampling rate, missing values, recordings deposited
twice, units that share spikes, alignment of wheel speed and spikes, the fit on synthetic data, the grid of cut-offs against all pairs,
PCA against numpy, and the simulator against a port of the paper's code.
