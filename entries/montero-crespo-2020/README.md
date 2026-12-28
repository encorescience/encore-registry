# Montero-Crespo et al. (2020) from EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5

Tests the findings of [Montero-Crespo et al. (2020)](https://doi.org/10.7554/eLife.57013) on the paper's two
datasets, [6HRE-F2Y](https://doi.org/10.25493/6HRE-F2Y) (superficial pyramidal layer and stratum radiatum of three
cases) and [NRFB-7N5](https://doi.org/10.25493/NRFB-7N5) (stratum oriens, deep pyramidal layer and stratum
lacunosum-moleculare of five cases), both in version v1. They hold the synapses segmented in 63 of the paper's 75
FIB/SEM stacks. Targets are held for the
three layers of NRFB-7N5 only, shapes for those and one stack of stratum radiatum, and light microscopy not at all.

Of 59 claims 12 are reproduced, 30 partially reproduced, 7 not reproduced and 10 blocked. Many of the partial
outcomes are partial because layers are missing from the datasets, not because the layers held disagree.

| Claim | Outcome |
|---|---|
| link-per-case-counts | Partially reproduced |
| fig1b-layer-thickness | Blocked: data missing |
| figs1-2-neuropil-over-90 | Blocked: data missing |
| sup1a-neuropil-neurons-by-layer | Blocked: data missing |
| synapse-counts | Blocked: data missing |
| density-overall | Reproduced |
| fig2a-density-by-layer | Partially reproduced |
| figs2-1-random-distribution | Not reproduced |
| fig2b-intersynaptic-distance | Reproduced |
| density-distance-correlation | Reproduced |
| fig2c-as-ss-ratio | Partially reproduced |
| fig2c-ss-more-in-slm | Reproduced |
| fig2c-as-lower-in-dsp | Partially reproduced |
| sup1b-most-synapses-on-spines | Partially reproduced |
| sup1b-spiny-over-aspiny-shafts | Partially reproduced |
| fig5-axospinous-as-most-abundant | Not reproduced |
| sup1c-axodendritic-more-in-slm | Partially reproduced |
| sup1c-ssp-axospinous-as | Blocked: data missing |
| sup1d-so-against-dsp | Partially reproduced |
| sup1c-axospinous-ss-dsp-slm | Blocked: data missing |
| fig4l-as-prefer-spines | Partially reproduced |
| fig4m-ss-prefer-shafts | Partially reproduced |
| as-shaft-preference-by-layer | Partially reproduced |
| target-association | Partially reproduced |
| shaft-types-as-ss | Partially reproduced |
| figs5-1c-multisynaptic-spines | Partially reproduced |
| fig2ef-macular-most | Partially reproduced |
| fig2e-complex-as-in-slm | Partially reproduced |
| figs2-2e-slm-complex-on-shafts | Partially reproduced |
| fig2e-perforated-so-dsp | Blocked: data missing |
| fig2f-ss-shapes-same-across-layers | Partially reproduced |
| horseshoe-more-in-ss | Partially reproduced |
| fig6a-as-larger-than-ss | Not reproduced |
| fig6a-as-ss-area-by-layer | Partially reproduced |
| size-same-across-layers | Reproduced |
| perimeter-as-ss-no-difference | Partially reproduced |
| area-perimeter-correlated | Reproduced |
| size-distribution-skewed | Reproduced |
| fig6b-size-distributions-overlap | Not reproduced |
| figs6-2-lognormal-fit | Reproduced |
| fig6c-axodendritic-as-larger-only-slm | Partially reproduced |
| fig6d-axodendritic-ss-larger-only-slm | Partially reproduced |
| fig6e-macular-as-smaller | Partially reproduced |
| fig6f-macular-ss-not-significant | Not reproduced |
| shape-size-same-across-layers | Not reproduced |
| curvature-weakly-correlated | Reproduced |
| figs6-3a-curvature-no-difference | Not reproduced |
| figs6-1cd-curvature-distribution | Partially reproduced |
| figs6-3cd-curvature-targets | Partially reproduced |
| figs6-3e-fragmented-as-curved | Partially reproduced |
| figs6-3f-fragmented-ss-curved-slm | Partially reproduced |
| figs6-3e-curvature-shape-by-layer | Blocked: data missing |
| sas-area-tracks-junction-size | Reproduced |
| sup1o-lm-differences-between-cases | Blocked: data missing |
| density-differences-between-cases | Partially reproduced |
| sup1t-m17-more-ss-in-slm | Reproduced |
| sup1y-slm-targets-between-cases | Reproduced |
| ab4-perforated-as | Partially reproduced |
| sup1r-ab4-larger-as-in-ssp | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Checks made, all shown in the notebook: the synapse counts of the 15 case and layer pairs of NRFB-7N5 equal the
paper's; its frame volumes sum to Table 1's uncorrected totals; SAS measures match the paper's per case after the
paper's shrinkage correction; the counting frame rule agrees with 95% of the files' own flags; synapse numbers are unique
within each stack, and the SAS areas read from the .seg files of the superficial pyramidal layer are those of its spreadsheets; every tag of 6HRE-F2Y was listed, and none names a
target; and the test of spatial randomness keeps about two thirds of random patterns inside its envelope.

Eight of the nine stacks of stratum radiatum have no counting frame, so one was assumed from the other layers
(for seven of them; the eighth lacks the distances it needs). The files hold uncorrected volumes. `density-overall` and
`fig2a-density-by-layer` rest on the volumes the paper prints. The R² of `density-distance-correlation`, and the
stratum radiatum part of `density-differences-between-cases`, use the files' volumes corrected for shrinkage
only, which makes those densities too low. The reasons, the
assumptions and the problems found in the data are in
[`attempts/montero-crespo-2020-01.yaml`](../../attempts/montero-crespo-2020-01.yaml).

- `reproduce_montero_crespo_2020.ipynb`: the analysis. It takes about four minutes, most of it streaming the files.
- `ca1.py`: reading the spreadsheets and .seg files, one table of synapses, the paper's tests, and the F, G and K
  functions. Other notebooks on these datasets can import it.
