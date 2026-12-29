# Bush et al. (2022) from DRYAD:x0k6djhn4

Tests the findings of [Bush et al. (2022)](https://doi.org/10.7554/elife.80206) on
[DRYAD:x0k6djhn4](https://datadryad.org/dataset/doi:10.5061/dryad.x0k6djhn4), version id 207467, which holds sleep scores and
band powers in 10 s epochs, and social avoidance times, for part of the paper's mice.

The dataset's `README_file.txt` was not staged for this run. It may name the groups, zones and leads that 11 of the
blocked claims need, so those claims should be looked at again with it.

| Claim | Outcome |
|---|---|
| fig1c-sleep-replete-half-resilient | blocked: other (group labels; the README was not available) |
| fig1c-sleep-restriction-no-resilience | blocked: other (group labels; the README was not available) |
| fig1d-corticosterone-unchanged | blocked: data missing |
| fig1e-distance-unchanged | blocked: data missing |
| fig2b-sleep-amount-change | blocked: data missing (24 h recordings on the CNO days; also the group labels) |
| fig2b-cno-dreadd-sleep-anova | blocked: data missing (24 h recordings on the CNO days; also the group labels) |
| fig2c-cno-nrem-six-hours | reproduced |
| fig2d-distance-unchanged | blocked: data missing |
| fig2e-increased-sleep-resilience | blocked: other (group labels; the README was not available) |
| fig3c-resilient-sleep-reorganized | blocked: data missing |
| fig3c-susceptible-sleep-unchanged | blocked: data missing |
| fig3d-resilient-total-sleep | blocked: data missing |
| fig3d-susceptible-total-sleep-unchanged | blocked: data missing |
| fig3e-resilient-swa-theta | blocked: data missing |
| fig3e-susceptible-swa-theta-unchanged | blocked: data missing |
| fig3s1-novel-cage-control | blocked: data missing |
| fig4c-susceptible-more-recovery-before-defeat | blocked: other (group labels; the README was not available) |
| fig4c-similar-sleep-lost | blocked: other (group labels; the README was not available) |
| fig4c-percent-recovered | blocked: other (group labels; the README was not available) |
| fig4d-recovery-after-defeat | blocked: other (group labels; the README was not available) |
| fig4e-swa-baseline-before-defeat | blocked: other (group labels; the README was not available) |
| fig4g-swa-after-restriction-before-defeat | blocked: other (group labels; the README was not available) |
| fig4f-swa-after-defeat | blocked: other (group labels; the README was not available) |
| fig4s1a-longer-nrem-bouts-resilient | blocked: other (group labels; the README was not available) |
| fig4s1b-more-fragmentation-after-defeat | partially reproduced (rests on an assumption) |
| fig5a-lfp-slow-wave-power | blocked: data missing |
| fig5a-eeg-power-no-difference | blocked: data missing |
| fig5b-faster-recovery-resilient | blocked: data missing |
| fig5f-wave-incidence-rises-resilient | blocked: data missing |
| fig5e-wave-incidence-unchanged-susceptible | blocked: data missing |
| fig5s1a-rem-power-no-difference | blocked: data missing |
| fig5s1b-power-after-defeat | blocked: data missing |
| fig5s1c-more-slow-wave-energy-susceptible | blocked: data missing |
| fig6a-infralimbic-coherence-higher-resilient | blocked: data missing |
| fig6a-prelimbic-coherence-no-difference | blocked: data missing |
| fig6b-infralimbic-coherence-predicts-ratio | blocked: data missing |
| fig6b-prelimbic-coherence-no-correlation | blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made: the staged files against Dryad's digests, the sleep scores and hours of every recording, the timing of light and
restriction against the sleep pattern, every pair of recordings for duplicates, and the
labels in the behaviour files. The attempt record, with the reasons and the
findings about the dataset, is [`attempts/bush-2022-01.yaml`](../../attempts/bush-2022-01.yaml).

- `reproduce_bush_2022.ipynb`: the analysis. It takes under a minute.
- `social_sleep.py`: loading the sleep and avoidance files, the ANOVAs, and the fragmentation measures.
