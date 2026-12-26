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
| fig1g-crackling-noise | partially reproduced, rests on an assumption |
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
| figs3-discard-top-loadings | partially reproduced, rests on an assumption |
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
| fig3gh-isi-units-more-consistent | partially reproduced, rests on an assumption |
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
| tables1-previous-studies | partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Most outcomes rest on one assumption. The paper does not say which exponents its power-law fit allowed, and without bounds the fit
accepts data that are not power laws. The bounds are taken from a later routine by the same authors, `plfit2023.m`. With those of ref. 38, which the paper built on, seven outcomes
would change: fig1g, fig1ef-rest, fig2gj, figs3-discard-half and figs6 to reproduced, fig1k to partially reproduced, and figs3-discard-20-percent would fall one recording
short. The notebooks repeat with ref. 38's bounds the claims on the fit (with the critical dimension of the main fit held) and those that take only the critical dimension
at 50 ms. The critical subspace lines of the figs5 claims are not repeated; the full population sum gives those outcomes by itself. For the recordings, the claims on the fit itself are also shown
with no bounds and with a port of the authors' routine. The model claims are shown with no bounds, on the paper's own lattice only for figs7. A few ranges in the variant fits move with the
rounding of the computer that runs them, where a fit lies at the edge of the goodness-of-fit rule.

The deposit is not the paper's sample. 8 recordings are missing, and an unstated limit on units (at least 100 spikes, none above 10.0007 Hz) seems to apply, so the
descriptive claims that failed (recordings-and-units, mean-firing-rate, fig1c, cv-spike-count-range) are not clean evidence against the paper.

`table_s1.py` reads Table S1 of the supplement, which exists only as a picture, by character recognition, for tables1-previous-studies.

Checks made: file sizes and MD5, sorting and sampling grid of the spike times, wheel sampling rate, missing values, recordings deposited
twice, units that share spikes, alignment of wheel speed and spikes at shifts up to 30 s, the fit on synthetic data, the grid of cut-offs against all pairs,
PCA against numpy, and the simulator against a port of the paper's code.
