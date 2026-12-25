# Zempolich, Zhou, Holey, Williams & Schneider (2026) from dandiset 001259

Tests the findings of [Zempolich et al. (2026)](https://doi.org/10.64898/2026.08.02.742317) on [DANDI:001259](https://dandiarchive.org/dandiset/001259/0.261013.2200): behavior in a skilled lever task guided by tones, recordings from auditory cortex (A1) and M2, and laser silencing of either area. Of 59 claims, 23 are reproduced, 15 partially reproduced, 8 not reproduced, and 13 blocked because their data are not in the dandiset.

**Before using the recordings:** the spike times of every file are on another clock than its trials and tones, 750 to 1157 s apart. `skilled.py` measures and removes the offset, and `neurons.ipynb` shows it.

| Claim | Data | Notebook | Outcome |
|---|---|---|---|
| ed1b-training-improves | dandiset | | blocked: data missing |
| ed1c-above-chance | dandiset | behavior.ipynb | reproduced |
| fig1g-peak-follows-zone | dandiset | behavior.ipynb | reproduced |
| fig1h-improves-within-block | dandiset | behavior.ipynb | partially reproduced (assumption) |
| fig1i-example-opposite-corrections | dandiset | behavior.ipynb | reproduced |
| fig1j-correction-after-errors | dandiset | behavior.ipynb | reproduced |
| ed2b-slower-entry-on-correct | dandiset | behavior.ipynb | reproduced |
| ed2d-entry-speed-falls-in-block | dandiset | behavior.ipynb | partially reproduced (assumption) |
| fig1l-tone-omission | dandiset | | blocked: data missing |
| ed3d-omission-after-correct | dandiset | | blocked: data missing |
| fig2b-ac-silencing | dandiset | behavior.ipynb | reproduced (assumption) |
| ed4d-ac-laser-control | dandiset | behavior.ipynb | reproduced (assumption) |
| ed4ef-ac-silencing-after-correct | dandiset | behavior.ipynb | partially reproduced (assumption) |
| fig2j-within-trial-correction-rates | dandiset | behavior.ipynb | partially reproduced (assumption) |
| fig2k-double-peaks-after-undershoot | dandiset | behavior.ipynb | reproduced |
| fig2f-exit-tone-responsive | dandiset | neurons.ipynb | partially reproduced |
| fig2h-exit-tone-predicts-correction | dandiset | neurons.ipynb | reproduced (assumption) |
| fig2i-decode-correction | dandiset | neurons.ipynb | reproduced (assumption) |
| ed5b-correction-signal-at-exit-tone | dandiset | neurons.ipynb | reproduced (assumption) |
| fig2l-entry-tone-responsive | dandiset | neurons.ipynb | partially reproduced |
| fig2n-omission-responses | dandiset | neurons.ipynb | not reproduced |
| fig2p-omission-predicts-within-trial-correction | dandiset | neurons.ipynb | reproduced (assumption) |
| ed5c-within-trial-time-course | dandiset | neurons.ipynb | reproduced (assumption) |
| ed5d-omission-predicts-next-trial | dandiset | neurons.ipynb | not reproduced (assumption) |
| ed5e-omission-neurons-not-motor | dandiset | neurons.ipynb | not reproduced (assumption) |
| fig2r-distinct-error-populations | dandiset | neurons.ipynb | partially reproduced |
| fig3b-m2-silencing | dandiset | behavior.ipynb | reproduced (assumption) |
| ed6d-m2-laser-control | dandiset | behavior.ipynb | reproduced (assumption) |
| ed6ef-m2-silencing-after-correct | dandiset | behavior.ipynb | reproduced (assumption) |
| ed7a-m2-activity-around-trial-start | dandiset | neurons.ipynb | reproduced (assumption) |
| ed7c-passive-tone-responses-gated | dandiset | neurons.ipynb | partially reproduced (assumption) |
| fig3e-m2-sustained-error-activity | dandiset | neurons.ipynb | partially reproduced |
| fig3f-m2-decodes-error-type | dandiset | neurons.ipynb | reproduced |
| ed7d-licking-same-after-errors | dandiset | neurons.ipynb | reproduced (assumption) |
| fig3h-m2-planning-by-zone | dandiset | population.ipynb | reproduced |
| fig3l-m2-planning-graded | dandiset | population.ipynb | reproduced (assumption) |
| fig3o-m2-error-deflections-away | dandiset | population.ipynb | partially reproduced (assumption) |
| fig3p-m2-error-deflections-toward | dandiset | population.ipynb | partially reproduced (assumption) |
| ed8-errors-spare-execution-axes | dandiset | population.ipynb | not reproduced (assumption) |
| ed9-deflections-in-single-mice | dandiset | population.ipynb | not reproduced |
| ed10-execution-axes-single-mice | dandiset | population.ipynb | not reproduced (assumption) |
| fig4e-a1-planning-graded | dandiset | population.ipynb | reproduced |
| fig4h-top-components-variance | dandiset | population.ipynb | partially reproduced |
| ed11-structure-in-single-mice | dandiset | population.ipynb | partially reproduced (assumption) |
| ed12-a1-deflections-delayed | dandiset | population.ipynb | not reproduced |
| ed13-cca-shared-space | dandiset | population.ipynb | partially reproduced (assumption) |
| ed13c-planning-pc-in-shared-axes | dandiset | population.ipynb | not reproduced |
| fig4j-a1-m2-procrustes | dandiset | population.ipynb | partially reproduced |
| fig4n-ac-silencing-deforms-m2 | dandiset | | blocked: data missing |
| ed14b-silencing-affects-all-components | dandiset | | blocked: data missing |
| ed15g-laser-without-opsin | dandiset | | blocked: data missing |
| ed15b-silencing-acts-at-trial-start | dandiset | | blocked: data missing |
| ed15h-equal-press-amplitudes | dandiset | | blocked: data missing |
| ed15i-ac-and-m2-silencing-differ | dandiset | behavior.ipynb | reproduced (assumption) |
| fig4r-skilled-vs-nonskilled | with inputs | | blocked: data missing |
| ed16ac-nonskilled-variance | with inputs | | blocked: data missing |
| ed16e-planning-residual | with inputs | | blocked: data missing |
| ed16hi-planning-axis-absent-in-nonskilled-a1 | with inputs | | blocked: data missing |
| ed16jk-execution-axis-persists | with inputs | | blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"(assumption)" marks an outcome that rests on a choice the paper leaves open. The attempt record, with the reasons, the questions for the paper's authors and the differences from the paper's method, is [`attempts/zempolich-2026-01.yaml`](../../attempts/zempolich-2026-01.yaml).

Checks made on the data: subjects, sessions, trials and units against the paper; the lever trace against the tone events and the rewards; block length and the delay of the exit tone; repeated recordings; corrupt samples; genotype labels against the effect of the laser; and the clock of the spikes against the tones, by firing and by the tones' electrical artifact in the raw voltage.

- `behavior.ipynb`: behavior and laser silencing, about one minute.
- `neurons.ipynb`: the clock of the spikes, and single neurons in A1 and M2, about 20 minutes.
- `population.ipynb`: population dynamics, about 22 minutes.
- `skilled.py`: loading, the clock, and the measures. Other notebooks on this dandiset can import it.
