# Widge et al. (2019) from OpenNeuro ds001784

Tests the findings of [Widge et al. (2019)](https://doi.org/10.1038/s41467-019-09557-4) on
[OpenNeuro ds001784](https://openneuro.org/datasets/ds001784/versions/1.1.2), snapshot 1.1.2, which
holds the Multi-Source Interference Task of 14 people with deep brain stimulation of the internal
capsule (ON and OFF), the anatomical MRI of ten of them, the task EEG and FreeSurfer files of eight and
resting EEG of five.

| Claim | Outcome |
|---|---|
| `fig1c-interference-slows-rt` | Reproduced |
| `fig1d-dbs-speeds-rt` | Reproduced |
| `figs1d-no-dbs-interference-interaction` | Reproduced |
| `results-error-rate-unchanged` | Reproduced |
| `figs1a-valence-effect` | Blocked: data missing |
| `figs1b-arousal-effect` | Blocked: data missing |
| `figs1c-model-selection` | Blocked: data missing |
| `fig2b-eefrt-press-rate-unchanged` | Blocked: data missing |
| `fig2c-eefrt-choice-rt-slower` | Blocked: data missing |
| `fig2d-eefrt-every-subject-slower` | Blocked: data missing |
| `figs2a-no-practice-effect` | Blocked: data missing |
| `fig3ab-task-theta-peak-fz` | Partially reproduced |
| `fig3cd-task-theta-aifg` | Reproduced (assumption) |
| `fig3c-dbs-theta-aifg-stim` | Partially reproduced |
| `fig3d-dbs-theta-aifg-resp` | Reproduced (seed sensitive) |
| `fig3ef-dbs-specific-to-theta` | Partially reproduced |
| `figs3-dbs-theta-left-favored` | Reproduced |
| `discussion-dbs-theta-medial-lateral` | Reproduced |
| `results-aifg-largest-theta-effects` | Partially reproduced (assumption) |
| `fig3g-theta-cluster-timing` | Reproduced |
| `figs2b-source-oscillations` | Reproduced |
| `figs2cd-theta-non-phase-locked` | Reproduced |
| `figs4a-dbs-theta-fz` | Partially reproduced |
| `figs4a-no-interference-theta-fz` | Not reproduced |
| `figs4b-resting-theta-unchanged` | Reproduced |
| `figs4c-resting-theta-per-subject` | Not reproduced (assumption) |
| `fig3g-dbs-separate-from-interference` | Not reproduced |
| `figs1-no-eeg-dbs-interference-interaction` | Reproduced (seed sensitive) |
| `fig4c-dacc-erp-interference` | Not reproduced |
| `fig4ef-no-dbs-effect-on-erp` | Not reproduced |
| `fig4g-interference-arousal-only` | Partially reproduced (seed sensitive) |
| `figs5ab-interference-erp-fcz` | Reproduced |
| `figs5cd-dbs-erp-fcz` | Reproduced |
| `figs7-interference-alpha-beta-timing` | Partially reproduced |
| `figs6-theta-rt-correlation` | Not reproduced |
| `fig5c-theta-madrs-correlation` | Not reproduced |
| `fig5d-theta-response-auc` | Not reproduced |
| `fig5ab-rt-change-not-clinical` | Reproduced |
| `fig5eh-hypomania-weak-association` | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The paper's head models and source time courses are not in the dataset. The claims on cortical labels
use head models made here from the deposited MRI. The notebook also shows the power normalization of
the paper's code beside that of its Methods, because several outcomes depend on it, and a table of the
outcomes under other head models, registrations and tests. The cap of sub-01 is registered with the
help of the other subjects' caps, because its fiducials are unusable, and the outcomes of
`figs3-dbs-theta-left-favored` and `fig4g-interference-arousal-only` rest on that choice. The reasons, the
differences from the paper's method and the problems found in the data are in
[`attempts/widge-2019-01.yaml`](../../attempts/widge-2019-01.yaml).

Checks made on the data: trial counts, conditions and value ranges of the behavior tables, Table 1
against the participants file, the EEG triggers against the behavior tables of the same and of the
other DBS state, amplitudes, the fit of the digitized points to the scalp, the place of each cap
against the other caps, and repeated files.

- `reproduce_widge_2019.ipynb`: the analysis. It takes about 30 minutes.
- `afmsit.py`: loading the files from OpenNeuro, the behavioral model, the EEG epochs, the substitute
  head models and source estimate, power, and the cluster tests.
