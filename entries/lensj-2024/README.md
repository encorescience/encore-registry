# Lensjø et al. (2025) from EBRAINS 6B00-3N8

Tests the findings of [Lensjø et al.](https://doi.org/10.1101/2024.10.28.620563) (Science Advances
11, eadu9800) on version v1 of [EBRAINS 6B00-3N8](https://doi.org/10.25493/6B00-3N8). The dataset
holds the behaviour of 12 hM4Di and 7 mRuby3 mice, 39 LFP recordings from 5 mice, and 52 imaging
sessions from 8 mice. The wording of each claim is in
[`claims/lensj-2024.yaml`](../../claims/lensj-2024.yaml).

Of 53 claims, 27 are reproduced, 11 partially reproduced, 11 not reproduced and 4 blocked because
the data are not deposited.

| Claim | Notebook | Outcome |
|---|---|---|
| fig1c-group-difference | `behavior` | Reproduced |
| fig1c-mruby3-learn | `behavior` | Reproduced |
| fig1c-hm4di-no-improvement | `behavior` | Reproduced |
| fig1d-hit-fa-rates | `behavior` | Reproduced |
| fig1e-hm4di-cno-decrease | `behavior` | Not reproduced |
| fig1e-mruby3-no-cno-effect | `behavior` | Reproduced |
| figs1d-saline-like-naive | `behavior` | Reproduced |
| figs1c-within-session | `behavior` | Not reproduced |
| figs1e-extended-training | `behavior` | Blocked (data missing) |
| figs1f-unilateral | `behavior` | Blocked (data missing) |
| figs1g-two-labs | `behavior` | Partially reproduced |
| figs1h-licks-and-weight | `behavior` | Blocked (data missing) |
| fig2c-psd-coherence | `lfp` | Reproduced |
| fig2d-event-rates-saline-cno | `lfp` | Reproduced |
| figs1i-spindle-rate-higher | `lfp` | Reproduced |
| figs1i-other-event-measures | `lfp` | Partially reproduced |
| fig2e-joint-occurrence | `lfp` | Reproduced |
| fig2f-crosscorrelation | `lfp` | Partially reproduced |
| figs2-no-epileptiform | `lfp` | Reproduced |
| cell-count | `imaging` | Partially reproduced |
| figs4b-responsive-fraction-groups | `imaging` | Reproduced |
| figs4b-responsive-fraction-stable | `imaging` | Reproduced |
| fig3c-mruby3-plus-bias | `imaging` | Reproduced |
| fig3c-hm4di-no-bias | `imaging` | Reproduced |
| figs4d-bias-whole-population | `imaging` | Reproduced |
| figs4e-bias-before-lick | `imaging` | Partially reproduced |
| figs5a-shift-each-mouse | `imaging` | Partially reproduced |
| fig3e-mruby3-bias-performance | `imaging` | Partially reproduced |
| fig3e-hm4di-no-relation | `imaging` | Reproduced |
| fig3f-single-cells | `imaging` | Reproduced |
| fig4b-classifier-accuracy | `imaging` | Reproduced |
| fig4b-shuffled | `imaging` | Partially reproduced |
| figs6a-random-forest-best | `imaging` | Not reproduced |
| fig4c-pupil | `imaging` | Blocked (data missing) |
| fig4e-activity-ratio | `imaging` | Partially reproduced |
| fig4e-reactivation-rate | `imaging` | Not reproduced |
| figs6b-time-resting | `imaging` | Reproduced |
| figs6d-reactivations-persist | `imaging` | Reproduced |
| figs6e-ratio-by-cell-class | `imaging` | Not reproduced |
| fig5a-plus-reactivations | `imaging` | Not reproduced |
| fig5a-minus-reactivations | `imaging` | Not reproduced |
| fig5a-learning-peak | `imaging` | Partially reproduced |
| fig5a-hm4di-flat | `imaging` | Reproduced |
| figs8a-mruby3-relative-rate | `imaging` | Not reproduced |
| figs8a-hm4di-relative-rate | `imaging` | Reproduced |
| hm4di-rate-saline-cno | `imaging` | Reproduced |
| figs8b-participation-cue-stage | `imaging` | Not reproduced |
| figs8c-cue-cells-participate-more | `imaging` | Reproduced |
| figs8c-participation-groups | `imaging` | Reproduced |
| figs8d-influential-cells | `imaging` | Reproduced |
| fig5d-fidelity | `imaging` | Not reproduced |
| fig5e-stimulus-similarity | `imaging` | Not reproduced |
| fig5f-reactivation-generalization | `imaging` | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The learning curves differ between the groups as the paper says, and the bias of cells to the
rewarded cue in control mice is found. The drop in performance on the day after CNO (fig1e-hm4di-
cno-decrease) is not. The differences in reactivations between groups are mostly not found. The unit
of the statistical tests, the event rules and several other details are not given in the paper, so
many claims rest on a stated assumption, and all readings are printed in the notebooks. Several
outcomes on reactivations change with the random seed or with one such choice, and the notebooks say
which. For figs8a-hm4di-relative-rate the verifier would give partially reproduced, because most
readings and all other seeds do. The record keeps the outcome of the main reading and states the
disagreement.

Checks made. The mixed model was compared with the closed form for balanced data, and the event
detector was run on synthetic ripples. The LFP claims were tested again without clipped and very
short recordings. Response rates counted from licks were compared with the behaviour spreadsheet,
trial tables with cue pulses, and the imaging clock with the response at cue onset. Deconvolution
was compared with the deposited traces. Resting fractions, correlations between trials and the time
of reactivations were compared with those printed in the authors' notebooks. Event detection in the
LFP was run on noise with the spectrum of each recording, cell matching between different mice, and
the classifier with whole trials held out.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/lensj-2024-01.yaml`](../../attempts/lensj-2024-01.yaml).

- `behavior.ipynb`: learning and next-day effects of CNO. About 5 minutes.
- `lfp.ipynb`: power, coherence, ripples and spindles. About 9 minutes.
- `imaging.ipynb`: cue responses, classifiers and reactivations. About 55 minutes; it streams about
  70 GB and keeps one session in memory at a time.
- `checks.ipynb`: checks of the imaging analysis against the values and code in the authors' notebooks.
  It judges no claim. About 14 minutes.
- `ebrains_stream.py`: lists and reads the dataset's NWB files over HTTP, several arrays at a time.
- `prism_stats.py`: mixed models, ANOVA and post hoc tests as Prism names them.
- `behavior.py`, `lfp.py`, `imaging.py`: the measures of each notebook.
