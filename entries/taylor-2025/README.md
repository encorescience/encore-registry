# Taylor, Sinn, Iaia & Fiebach (2025) from OpenNeuro ds005594

Tests the findings of [Taylor et al. (2025)](https://doi.org/10.1162/nol.a.19) on
[OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), EEG of 15 people reading single letters.

**The outcomes below that use letter shapes rest on a stand-in font.** The paper's Arial Light is in the authors' GIN repository,
which refused access in the first two author runs. It answered in the third, after the second round of verification. The
fourth notebook repeats the tests with Arial Light and tests Figure 8 on the authors' network RDMs. Ten outcomes change;
they stay as verified until a further round has reviewed the change, and the last column gives what is proposed.

| Claim | Outcome | Proposed |
|---|---|---|
| preprocessing-epochs-kept | Not reproduced | |
| preprocessing-channels-interpolated | Reproduced | |
| supp-c-no-exclusions | Reproduced | |
| supp-b-ica-64-components-fail | Partially reproduced | |
| supp-b-ica-lowpass-similar | Reproduced | |
| fig2d-model-rdm-correlation | Reproduced | |
| fig4-h1-wasserstein-positive | Reproduced | |
| fig4-jaccard-correlation | Not reproduced | Partially reproduced |
| fig4-partial-wasserstein | Partially reproduced | Reproduced |
| fig4-partial-jaccard | Not reproduced | |
| fig4-h2-wasserstein-above-jaccard | Not reproduced | Partially reproduced |
| fig4-noise-ceiling | Partially reproduced | |
| supp-f-prior-sensitivity | Not reproduced | Reproduced |
| supp-d-controls-do-not-explain | Not reproduced | |
| supp-d-visual-size-early | Reproduced | |
| supp-d-letter-frequency-late | Reproduced | |
| supp-d-no-phonological-effect | Reproduced | Not reproduced |
| supp-d-all-channels-similar | Partially reproduced | Reproduced |
| fig5a-early-peak | Reproduced | |
| fig5b-partial-peaks | Partially reproduced | |
| fig5a-poi-difference | Reproduced | |
| fig5c-evidence-periods | Reproduced | |
| fig5a-jaccard-negative-late | Reproduced | |
| fig7-invariance-no-gain-poi | Not reproduced | Reproduced |
| fig7a-p1-gromov-lowest | Reproduced | |
| fig7b-p1-jaccard-variability | Reproduced | |
| fig7b-jaccard-translation-worst | Reproduced | |
| fig7-wasserstein-outperforms-jaccard | Reproduced | |
| fig7a-gromov-later | Reproduced | |
| fig8-anns-similar-to-wasserstein | Blocked: other (the server refused access until the third author run) | Reproduced |
| fig8-architectures-compared | Blocked: other (the server refused access until the third author run) | Reproduced |
| fig8-deep-not-final-layers | Blocked: other (the server refused access until the third author run) | Reproduced |
| supp-g-ann-letter-accuracy | Blocked: data missing | |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Most differences follow from two choices. The first is averaging. The Methods concatenate the samples of the time window, and
the paper's code averages them. The main analysis follows the Methods; the averaged version is shown as V1. The authors' own
neural RDMs match averaged samples (with four letters mislabelled) in all 15 participants, so the printed numbers come from
these. The second is the font: several outcomes change when the letters are drawn in Arial Light. In the repository, the
Jaccard distances with translation behind Figure 7 compare letters in Arial Light with letters in Arial regular.

Checks made on the data: participants, trials and bad channels against the paper; distinct recordings; the event times
against the evoked response of each participant.

- `reproduce_taylor_2025.ipynb`: data checks, preprocessing, planned analysis, time course, control variables, and the
  summary of all claims (about 40 minutes, most of it preprocessing).
- `ica_and_distance_checks.ipynb`: the ICA of Supplement B, and checks of the infomax and of the distances (about 30 minutes).
- `geometric_variants.ipynb`: Figure 7, and Figure 8 for the two public networks (about 50 minutes).
- `arial_light_and_networks.ipynb`: the tests with the paper's own font, Figure 8 on all six networks, and the authors'
  neural RDMs against those made here (about 40 minutes). It needs the authors' server, and says so if that refuses.
- `letters_eeg.py`: streaming and preprocessing. `letter_models.py`: letter images and distances. `rsa_stats.py`: neural
  RDMs and the Bayesian models. `controls.py`: the control RDMs. `networks.py`: the two ImageNet networks.
  `authors_repo.py`: the authors' repository.
- The attempt record is [`attempts/taylor-2025-01.yaml`](../../attempts/taylor-2025-01.yaml).
