# Mazor, Friston and Fleming (2020) from OpenNeuro ds003669

Tests the findings of [Mazor et al. (2020)](https://doi.org/10.7554/elife.53900) on
[ds003669, snapshot 1.0.0](https://openneuro.org/datasets/ds003669/versions/1.0.0): behaviour and fMRI of 46 people who
detected or discriminated faint gratings and rated their confidence.

| Claim | Outcome |
|---|---|
| `performance-matched` | Reproduced |
| `responses-balanced` | Reproduced |
| `highest-confidence-most-common` | Reproduced |
| `confidence-higher-for-yes` | Reproduced |
| `maximum-confidence-share` | Reproduced |
| `auroc2-yes-above-no` | Reproduced |
| `auroc2-no-below-discrimination` | Partially reproduced |
| `auroc2-equal-for-orientations` | Reproduced |
| `rt-correct-faster` | Reproduced |
| `rt-yes-faster` | Reproduced |
| `button-presses-equal` | Reproduced |
| `zroc-slopes` | Reproduced |
| `confidence-linear-rois` | Reproduced |
| `confidence-linear-no-interaction-rois` | Reproduced |
| `confidence-linear-no-interaction-fpc` | Reproduced |
| `wholebrain-no-task-by-confidence` | Reproduced |
| `rtpj-confidence-by-response` | Not reproduced |
| `rtpj-quadratic` | Reproduced |
| `rtpj-linear-interaction-survives` | Not reproduced |
| `prespecified-rois-no-quadratic` | Partially reproduced |
| `prespecified-rois-no-interaction-categorical` | Reproduced |
| `fpc-positive-quadratic` | Reproduced |
| `fpc-quadratic-in-detection` | Reproduced |
| `fpc-no-quadratic-in-discrimination` | Reproduced |
| `fpm-linear-interactions` | Partially reproduced |
| `wholebrain-quadratic-detection-clusters` | Not reproduced |
| `wholebrain-no-quadratic-discrimination` | Reproduced |
| `rba10-linear-by-task` | Reproduced |
| `quadratic-similar-for-yes-and-no` | Reproduced |
| `metacognitive-efficiency-uncorrelated` | Reproduced |
| `variance-ratio-uncorrelated` | Reproduced |
| `switch-against-repeat` | Reproduced (on an assumption about the model) |
| `global-confidence-correct-trials` | Not reproduced |
| `no-main-effect-of-task` | Reproduced |
| `cross-classification-visibility` | Not reproduced |
| `model-sdt` | Reproduced |
| `model-dynamic-criterion` | Reproduced |
| `model-attention-monitoring` | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

The behaviour follows the paper closely. In the images, the effects of confidence in regions mostly hold, and the group maps follow the authors' maps,
but the whole-brain clusters are smaller. The paper's models include physiological measures that are not in the dataset. With the columns the authors' own
design files hold, two of the whole-brain outcomes would change from not reproduced to partially reproduced.

Checks made on the data: counts and ranges of the events; the clock of the events against the images, run by run; repeated runs; slice times; motion; the
direction of the field-map correction; and the 35 participants and their usable runs against the paper. The problems found are in the notebooks' `finding-` cells and in the attempt record,
[`attempts/mazor-2020-01.yaml`](../../attempts/mazor-2020-01.yaml).

- `behaviour_mazor_2020.ipynb`: data checks, exclusions, behaviour and the three simulated models. About six minutes.
- `fmri_mazor_2020.ipynb`: the imaging claims, from the raw images. About fifty minutes and 10 GB of memory with four processes.
- `detconf.py`: reading the events, the exclusion rules and the behavioural measures.
- `fmri.py`: preprocessing, first-level models, regions, and group statistics with cluster correction.
- `models.py`: the static, dynamic-criterion and attention-monitoring models of the appendices.
