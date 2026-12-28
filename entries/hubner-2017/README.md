# Huebner et al. (2017) from Zenodo 5831826

Tests the findings of [Huebner et al. (2017)](https://doi.org/10.1371/journal.pone.0175856) on
[ZENODO:5831826](https://zenodo.org/records/5831826), the raw EEG of 13 subjects spelling a sentence
three times with a visual speller decoded without calibration by learning from label proportions.
The simulations of Figure 2 use the paper's other deposit, [ZENODO:192684](https://zenodo.org/records/192684).

| Claim | Outcome |
|---|---|
| fig2-llp-above-chance | Reproduced |
| fig2-visual-better-than-auditory | Not reproduced |
| fig2-naf-ranking | Reproduced |
| fig2-llp-needs-more-data | Reproduced |
| fig2-two-sequences-beat-three | Reproduced |
| fig3-n150 | Reproduced, assumed filter |
| fig3-p300 | Reproduced, assumed filter |
| table1-supervised-auc | Reproduced |
| homogeneity-bootstrap | Partially reproduced, assumed test and filter |
| fig4-s11-sequences-similar | Reproduced, assumed filter |
| fig5ab-reconstructed-means | Reproduced, assumed filter |
| fig5c-mean-convergence | Reproduced, assumed filter |
| fig6a-online-accuracy | Reproduced |
| fig6a-accuracy-after-ramp-up | Reproduced |
| fig6a-all-but-s11 | Reproduced |
| s11-low-snr | Reproduced, assumed filter |
| s4-performs-well-despite-violation | Reproduced |
| fig6b-post-hoc | Not reproduced |
| fig6b-resolves-online-errors | Reproduced |
| fig7a-llp-steady-improvement | Reproduced, assumed scoring |
| fig7a-em-dichotomous | Reproduced, assumed features |
| fig7b-after-five-characters | Reproduced |
| fig7a-em-beats-llp-at-end | Reproduced |
| fig7a-llp-and-em-lead-at-different-times | Reproduced |
| optical-markers-improve-auc | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: counts of epochs, targets, sequences and symbols; that the target marker is the
symbol to be copied; the same sentence in all blocks; optical against software markers; duplicates among
the recordings; time spent at the amplifier's limit; the timing and filter of the authors' own epochs, and
their N150, P300 and AUC beside Table 1.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/hubner-2017-01.yaml`](../../attempts/hubner-2017-01.yaml).

- `reproduce_hubner_2017.ipynb`: the analysis. Most of its run time is streaming.
- `llp.py`: loading, preprocessing, the LLP, shrinkage-LDA and EM decoders, and the simulations.
