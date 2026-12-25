# Chu, Chien & Hung (2014) from CRCNS pvc-5

Tests the findings of [Chu et al. (2014)](https://doi.org/10.1016/j.visres.2014.01.008) that can be tested on
[CRCNS pvc-5](https://crcns.org/data-sets/vc/pvc-5). The data set holds one of the paper's two monkeys, M1: pairwise
tuning similarities, distances and correlogram measures of 2278 pairs of V1 units, and the spikes of 15 minutes of
spontaneous activity. Every outcome below speaks for M1 alone.

| Claim | Outcome (M1 only) |
|---|---|
| `sample-units-pairs` | Partially reproduced |
| `double-detections` | Blocked: data missing |
| `figs1-temporal-cutoff` | Blocked: data missing |
| `fig1de-od-depth` | Reproduced, rests on an assumption |
| `fig1f-od-similarity-skew` | Reproduced |
| `fig2g-3g-4h-unimodal-similarities` | Reproduced |
| `strf-sta-stc-counts` | Blocked: data missing |
| `color-tuned-cells` | Blocked: data missing |
| `fig4fg-hue-luminance-preference` | Blocked: data missing |
| `fig5-similarity-declines-with-distance` | Reproduced |
| `firing-rates` | Reproduced |
| `figs2-evoked-vs-spontaneous` | Blocked: data missing |
| `fig7-significant-fraction` | Reproduced |
| `fig7-height-vs-significance` | Blocked: data missing |
| `fig6hi-raw-peak-declines` | Partially reproduced, rests on an assumption |
| `fig6jk-cp-declines` | Reproduced |
| `fig6lm-cs-weak-decline` | Partially reproduced, rests on an assumption |
| `fig8-od-pair-types` | Partially reproduced, rests on an assumption |
| `fig8-layer4-od` | Partially reproduced, rests on an assumption |
| `fig8-color-pairs` | Blocked: data missing |
| `fig8-depth` | Partially reproduced, rests on an assumption |
| `fig9ac-cp-explained-variance` | Not reproduced |
| `cp-goodness-of-fit` | Not reproduced |
| `fig9bd-auc-above-chance` | Reproduced |
| `fig9bd-auc-above-shuffled` | Reproduced |
| `cs-explained-variance` | Not reproduced |
| `cs-shuffled-near-chance` | Not reproduced |
| `pair-cv-slightly-better` | Reproduced |
| `table1-od-non-significant` | Reproduced, rests on an assumption |
| `od-third-monkey` | Blocked: data missing |
| `table1-cp-single-factor-variance` | Not reproduced |
| `table1-cs-single-factor-variance` | Partially reproduced, rests on an assumption |
| `table1-best-predictors` | Partially reproduced, changes with the seed |
| `color-strongest-predictor` | Reproduced |
| `strf-sta-beats-energy` | Blocked: data missing |
| `orientation-sf-alone` | Blocked: data missing |
| `table1-single-factor-betas` | Not reproduced |
| `table1-combined-betas` | Not reproduced |
| `cv-distance-single-factor` | Reproduced, rests on an assumption |
| `fig11ef-distance-adds-nothing` | Reproduced, changes with the seed |
| `fig11ef-tunings-add` | Not reproduced, changes with the seed |
| `fig11ad-order-of-factors` | Partially reproduced, changes with the seed |
| `distance-equal-sampling` | Reproduced |
| `vertical-diagonal-distance` | Not reproduced, rests on an assumption |
| `fig10ab-factor-correlations` | Partially reproduced |
| `fig10cd-reduced-additivity` | Not reproduced |
| `model-selection-three-factors` | Partially reproduced, rests on an assumption |
| `table2-likelihood-ratio` | Partially reproduced |
| `table3-reduced-model-variance` | Not reproduced |
| `table3-reduced-betas` | Not reproduced, rests on an assumption, changes with the seed |
| `table3-consistent-across-monkeys` | Blocked: data missing |
| `table3-similarity-scores` | Partially reproduced |
| `hue-luminance-only-combined` | Blocked: data missing |
| `od-block-glm` | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The outcomes use the significance and strength the authors deposited. The notebook repeats the model claims with both
recomputed from the deposited spikes, and without the smallest strengths. Some outcomes would then differ. In particular,
with recomputed correlations horizontal distance keeps a small contribution to correlation strength beyond the tunings, so
the paper's main claim (`fig11ef-distance-adds-nothing`) is less secure than its outcome alone suggests. The deposited
values are not uniform on this either: without the strengths under 0.0005 the paper's own test still finds nothing, but the
likelihood ratio test finds distance for strength (p = 0.031), and model selection keeps it.

Checks made on the data: of the eight placements of the 68 units on the probe that the distances allow, one matches the
channels with spike files; the Euclidean distances
follow from the horizontal and vertical ones; spike times are sorted and span 922.6 s; the block shows no response locked
to the stimulus rates of the paper's other blocks, which is consistent with spontaneous activity; correlogram peaks match
67 of the 68 units to a sorted cluster on their channel (the last is on channel 127, which has no spike file); the MD5 sum
of the zip as read is the published one.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/chu-2014-01.yaml`](../../attempts/chu-2014-01.yaml).

- `reproduce_chu_2014.ipynb`: the analysis. It takes about 20 minutes, most of it the jitter test.
- `pvc5.py`: loading, unit positions and identities, correlograms, the jitter test, and the paper's models with their
  cross-validation. Other notebooks on this data set can import it.
