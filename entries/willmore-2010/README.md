# Willmore, Prenger & Gallant (2010) from CRCNS v2-1

Tests the findings of [Willmore et al. (2010)](https://doi.org/10.1523/jneurosci.4099-09.2010) on
[CRCNS v2-1](https://crcns.org/data-sets/vc/v2-1), recordings of macaque V2 neurons shown rapid
sequences of natural images. A model of each neuron's tuning, a weighted sum of rectified wavelet
channels, is fitted by boosting to 96 V2 neurons, the paper's V2 count. The paper's 46 V1 neurons are
not in the data set, so the claims that compare the two areas are blocked, except where V2 alone decides the outcome.

| Claim | Outcome |
|---|---|
| strf-prediction-accuracy | Partially reproduced |
| prediction-correlation | Reproduced |
| prediction-no-cluster-difference | Not reproduced |
| table1-bwt-predicts-best | Partially reproduced |
| table1-linear-model | Partially reproduced |
| fig4-two-clusters | Reproduced |
| fig4-subclusters | Partially reproduced |
| fig4-a2-broad-orientation | Not reproduced |
| fig7-suppression-by-subcluster | Partially reproduced |
| fig7-excitation-similar | Partially reproduced |
| fig6bc-bimodal | Partially reproduced |
| fig6c-cluster-b-more-suppressed | Reproduced |
| fig6de-no-animal-difference | Partially reproduced |
| fig6f-suppression-in-crf | Not reproduced |
| cluster-a-single-channel | Not reproduced |
| fig5b-v2-example | Reproduced |
| cluster-b-few-excitatory-many-suppressive | Not reproduced |
| suppression-diverse | Not reproduced |
| fig8b-no-fit-quality-bias | Reproduced |
| fig10-frequency-pooling | Reproduced |
| jackknife-excitation-index | Not reproduced |
| prediction-no-area-difference | Blocked: data missing |
| fig4-area-distribution | Blocked: data missing |
| fig6ab-excitation-index | Blocked: data missing |
| fig6a-v1-unimodal | Blocked: data missing |
| fig5a-v1-example | Blocked: data missing |
| table1-spatial-structure | Blocked: data missing |
| table1-output-nonlinearity | Blocked: data missing |
| table1-logistic-threshold | Blocked: data missing |
| table1-contrast-normalization | Blocked: data missing |
| fig8a-no-strength-bias | Blocked: data missing |
| fig9-suppression-increases-selectivity | Blocked: data missing |
| fig9b-suppressive-channel-twice | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The paper does not say which tenths of the data are reserved to stop the fits. They are drawn at random
here, and eight of the outcomes change with the draw; the notebook and the attempt record say which.
Cluster A is named by its weaker suppression, as there are no V1 neurons to name it by, so the differences
in suppression between the clusters are partly built in. The cluster and dip tests do not show separate
groups of neurons here. The formula of the excitation index is inferred from the legend of Figure 6, as
the inset that gives it was not in the text at hand. The record, with the reasons and the differences from the paper's method, is
[`attempts/willmore-2010-01.yaml`](../../attempts/willmore-2010-01.yaml).

Checks made on the data: the PSTH against the single trials, the display rate, the ranges of CRF sizes
and rates, that every movie is whole and changes image in every frame, that validation images are not in
the training movies (one image is, for ten neurons), that no recording is deposited twice under two
neurons, whether a training movie was shown twice to a neuron (three neurons), and that stimulus and response share a clock.

- `reproduce_willmore_2010.ipynb`: the analysis, but for Table 1. It takes about 45 minutes, most of it fitting; less on a fast machine.
- `alternative_models.ipynb`: the alternative models of Table 1, for `table1-bwt-predicts-best` and `table1-linear-model`. Also about 45 minutes.
- `v2data.py`: streams the responses and the stimulus movies, and reduces the movies to 27 x 27 pixels.
- `strf.py`: the wavelet transform, the boosting, and the alternative models.
- `measures.py`: explainable variance, the 25 classes, the clustering tests and the other measures.
