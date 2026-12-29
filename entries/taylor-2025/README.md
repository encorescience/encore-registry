# Taylor, Sinn, Iaia & Fiebach (2025) from OpenNeuro ds005594

Tests the findings of [Taylor et al. (2025)](https://doi.org/10.1162/nol.a.19) on
[OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), EEG of 15 people reading single letters.

**The letters are drawn in a stand-in font.** The paper's Arial Light is in the authors' GIN repository, which refused
access, so every outcome that uses a letter-shape distance rests on that assumption.

| Claim | Outcome |
|---|---|
| preprocessing-epochs-kept | Not reproduced |
| preprocessing-channels-interpolated | Reproduced |
| supp-c-no-exclusions | Reproduced |
| supp-b-ica-64-components-fail | Partially reproduced |
| supp-b-ica-lowpass-similar | Reproduced |
| fig2d-model-rdm-correlation | Reproduced |
| fig4-h1-wasserstein-positive | Reproduced |
| fig4-jaccard-correlation | Partially reproduced |
| fig4-partial-wasserstein | Reproduced |
| fig4-partial-jaccard | Not reproduced |
| fig4-h2-wasserstein-above-jaccard | Partially reproduced |
| fig4-noise-ceiling | Partially reproduced |
| supp-f-prior-sensitivity | Reproduced |
| supp-d-controls-do-not-explain | Not reproduced |
| supp-d-visual-size-early | Reproduced |
| supp-d-letter-frequency-late | Reproduced |
| supp-d-no-phonological-effect | Reproduced |
| supp-d-all-channels-similar | Reproduced |
| fig5a-early-peak | Partially reproduced |
| fig5b-partial-peaks | Partially reproduced |
| fig5a-poi-difference | Reproduced |
| fig5c-evidence-periods | Reproduced |
| fig5a-jaccard-negative-late | Reproduced |
| fig7-invariance-no-gain-poi | Reproduced |
| fig7a-p1-gromov-lowest | Reproduced |
| fig7b-p1-jaccard-variability | Reproduced |
| fig7b-jaccard-translation-worst | Reproduced |
| fig7-wasserstein-outperforms-jaccard | Reproduced |
| fig7a-gromov-later | Reproduced |
| fig8-anns-similar-to-wasserstein | Blocked: not runnable |
| fig8-architectures-compared | Blocked: not runnable |
| fig8-deep-not-final-layers | Blocked: not runnable |
| supp-g-ann-letter-accuracy | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Most differences follow from one choice. The Methods concatenate the samples of the time window, and the paper's code
averages them. The main analysis follows the Methods; the averaged version, shown as V1, is closer to the paper's numbers.

Checks made on the data: participants, trials and bad channels against the paper; distinct recordings; the event times
against the evoked response of each participant.

- `reproduce_taylor_2025.ipynb`: the analysis, about an hour, most of it preprocessing.
- `letters_eeg.py`: streaming and preprocessing. `letter_models.py`: letter images and distances. `rsa_stats.py`: neural
  RDMs and the Bayesian models. `controls.py`: the control RDMs.
- The attempt record is [`attempts/taylor-2025-01.yaml`](../../attempts/taylor-2025-01.yaml).
