# Laquitaine et al. (2024) from figshare 26363740

Tests the findings of [Laquitaine et al. (2024)](https://doi.org/10.1038/s41467-024-52290-w) on [FIGSHARE:26363740](https://doi.org/10.6084/m9.figshare.26363740.v1), version 1, which holds the behavior of 7 patients and 10 controls, T maps of the switch contrast, mean time courses of the selected contact-pairs and the per-trial inputs of the neural drift diffusion models.

| Claim | Finding | Outcome |
|---|---|---|
| fig1b-interaction-rt | Across the 7 patients, mean reaction times show an interaction between trial type (switch, non-switch) and accuracy (hit, error) | Reproduced |
| fig1b-switch-cost-rt | Patients respond later on correct switch trials than on correct non-switch trials, by 99 ms on average | Reproduced |
| fig1b-error-rt | Patients respond faster on incorrect switch trials than on incorrect non-switch trials, by 86 ms on average | Reproduced |
| fig1b-switch-cost-errors | Patients make more errors on switch than on non-switch trials, by 26 percentage points on average | Reproduced |
| fig1b-healthy-controls | Healthy controls show the same pattern as patients, with more errors on switch trials, slower correct switches and faster incorrect switches than on the matching non-switch trials | Reproduced |
| tables3-each-patient | The switch costs on RT and on hit rate, and the interaction of trial type and accuracy on RT, are present in each of the 7 patients taken alone | Reproduced |
| fig2a-dmpfc-theta-rule | In the dmPFC, theta power around rule onset is higher on correct switch than on correct non-switch trials (cluster from -156 to +664 ms) | Not reproduced |
| fig3a-stn-theta-rule | In the STN, theta power after rule onset is higher on correct switch than on correct non-switch trials (cluster from 4 to 1088 ms) | Reproduced |
| fig2a-dmpfc-highgamma-rule | In the dmPFC, high-gamma power after rule onset is higher on correct switch than on correct non-switch trials (cluster from 98 to 625 ms) | Reproduced |
| fig3a-stn-highgamma-rule | In the STN, high-gamma power is higher on correct switch than on correct non-switch trials in a cluster from 523 ms before to 189 ms after rule onset | Reproduced |
| fig2a-3a-response-locked | The theta and high-gamma increases on correct switch trials are also found when power is locked to the response, in both the dmPFC and the STN | Partially reproduced, on an assumption |
| fig2a-dmpfc-beta-response | Locked to the response, dmPFC beta power (15-30 Hz) is higher on correct switch than on correct non-switch trials (window printed as -631 to 229 ms) | Reproduced |
| fig2b-dmpfc-responsive-counts | Of the 33 dmPFC contact-pairs, 14 are switch-responsive in theta and 8 in high-gamma | Blocked, data missing |
| fig2c-dmpfc-theta-peak-timing | Relative to the response, dmPFC theta peaks at the response on failed switches and about 279 ms earlier on successful ones | Reproduced, on an assumption |
| fig2e-dmpfc-highgamma-peak-timing | dmPFC high-gamma peaks before the response on correct switches (-129 ms) and after it on failed switches (+90 ms) | Reproduced, on an assumption |
| fig2ce-gamma-follows-theta | On correct switches the dmPFC high-gamma peak follows the theta peak by about 149 ms | Reproduced, on an assumption |
| fig2c-dmpfc-theta-error-higher | dmPFC theta power is higher on incorrect than on correct switch trials around the response (-299 to +522 ms) | Reproduced |
| fig2e-dmpfc-highgamma-error-higher | dmPFC high-gamma power is higher on incorrect than on correct switch trials from the response on (-6 to +366 ms) | Reproduced |
| figs4a-coupling-hit | On correct switch trials, theta and high-gamma amplitudes in the dmPFC are positively coupled across trials | Blocked, data missing |
| figs4a-coupling-error-absent | On failed switch trials the dmPFC theta to high-gamma coupling is not significant | Blocked, data missing |
| figs4a-coupling-hit-above-error | The dmPFC theta to high-gamma coupling is stronger on correct than on failed switches | Blocked, data missing |
| figs4b-stn-coupling-absent | There is no significant theta to high-gamma amplitude coupling in the STN | Blocked, data missing |
| fig3c-stn-theta-error-higher | STN theta power is higher on incorrect than on correct switch trials around and after the response (-0.04 to 0.39 s) | Reproduced |
| fig3c-stn-theta-peak-timing | STN theta peaks close to the response on successful switches (-76 ms) and later, after the response, on failed ones (+172 ms) | Reproduced, on an assumption |
| fig3e-stn-highgamma-no-accuracy-effect | Up to the response, STN high-gamma power does not differ between correct and incorrect switches | Reproduced |
| figs5b-stn-highgamma-laterality | STN high-gamma around the response reflects the side of the motor response, differing between ipsilateral and contralateral responses | Blocked, data missing |
| figs6-stn-theta-ipsilateral | On successful switches the theta increase is larger in the STN ipsilateral to the newly selected response than in the contralateral STN, which is not the case on failed switches | Blocked, data missing |
| figs7-theta-onset-dmpfc-before-stn | The switch-related theta increase starts earlier in the dmPFC (-0.419 s from rule onset) than in the STN (-0.234 s) | Not reproduced |
| figs7-theta-peak-dmpfc-before-stn | The switch-related theta increase peaks earlier in the dmPFC (+0.199 s from rule onset) than in the STN (+0.575 s) | Partially reproduced, on an assumption |
| figs8a-dmpfc-beta-anticipation | Before the rule cue, around stimulus onset, dmPFC beta power increases with the number of preceding non-switch trials, and so with the probability of a switch | Blocked, data missing |
| figs8bc-switch-cost-anticipation | In the epileptic patients the switch cost on hit rate is large after 2 or 3 non-switch trials (-43% and -37%) and disappears after 5 or 6 (-17% and 3.4%) | Reproduced |
| figs9-s10-lme-switch | In mixed-effects models on single trials, theta after rule onset is higher on correct switch than on correct non-switch trials, in the dmPFC and in the STN | Blocked, data missing |
| figs9-s10-lme-error | In mixed-effects models on single switch trials, theta after rule onset is higher on errors than on hits, in the dmPFC and in the STN | Blocked, data missing |
| figs11-baseline-no-effect | The level of theta just before rule onset does not change the amplitude of the later theta peak, in any trial type, in the dmPFC or the STN | Blocked, data missing |
| fig2d-dmpfc-theta-hit-switch | On switch trials, hit rate falls as dmPFC theta power rises | Blocked, data missing |
| fig3d-stn-theta-hit-switch | On switch trials, hit rate falls as STN theta power rises | Blocked, data missing |
| fig2d-dmpfc-theta-hit-nonswitch | On non-switch trials, hit rate also falls as dmPFC theta power rises | Blocked, data missing |
| fig3d-stn-theta-hit-nonswitch-absent | On non-switch trials, STN theta power is not related to hit rate | Blocked, data missing |
| fig2f-dmpfc-highgamma-hit-switch | On switch trials, hit rate rises with dmPFC high-gamma power before the response | Blocked, data missing |
| fig2f-dmpfc-highgamma-hit-nonswitch | On non-switch trials, hit rate falls as dmPFC high-gamma power before the response rises | Blocked, data missing |
| figs12a-dmpfc-beta-hit | In the dmPFC, beta power before the response is negatively related to hit rate, on switch and on non-switch trials | Blocked, data missing |
| fig4b-starting-point-best | Among behavioral drift diffusion models in which one parameter differs between switch and non-switch trials, the one with a shift of the starting point z explains the patients' behavior best | Reproduced |
| fig4c-starting-point-lower | The starting point of evidence accumulation is lower on switch (0.23) than on non-switch trials (0.44) | Reproduced |
| figs13-healthy-starting-point | In healthy controls too, a shift of the starting point explains switch costs best, with a lower starting point on switch trials | Reproduced |
| figs14-s15-posterior-predictive | Data simulated from the starting point model show the behavioral effects of switching in each of the 7 patients | Reproduced |
| fig4e-dmpfc-theta-model | In the dmPFC, modulation of the starting point by single-trial theta improves the model more than high-gamma does, and models with both bands are not significantly better than theta alone | Not reproduced, on an assumption |
| fig4g-stn-theta-model | In the STN, the model with theta modulating the starting point outperforms all other neural models | Partially reproduced |
| fig4f-dmpfc-theta-z-negative | On switch trials, higher single-trial dmPFC theta goes with a lower starting point, and more strongly than on non-switch trials | Partially reproduced, on an assumption |
| fig4h-stn-theta-z-negative | On switch trials, higher single-trial STN theta goes with a lower starting point, and more strongly than on non-switch trials | Partially reproduced, on an assumption |
| figs16-pre-rule-theta | On switch trials, higher theta in the 250 ms before rule onset already goes with a lower starting point, in the dmPFC and in the STN | Blocked, data missing |
| figs17-insula-gamma-beta | In the anterior insula, gamma (60-200 Hz) and beta power are higher on correct switch than on non-switch trials | Blocked, data missing |
| figs17-insula-no-theta | Theta power in the anterior insula is not modulated by switching | Blocked, data missing |
| figs17-insula-error-after-response | In the anterior insula, the beta and gamma increases on incorrect switches occur only after the response | Blocked, data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made. The trial counts of all 7 patients equal Table S3, RTs are within the 1 s limit, and the contact-pairs of the dmPFC maps match the paper. The peaks of the time courses were used to identify the condition headed `nswe`, which holds incorrect switches. The drift diffusion density was checked against the exact error rate, and chains from five seeds agree. The undescribed columns `BBG` and `presstemporL` were identified from the deposited DIC tables and from their values, as a noise regressor and the time limit for responses. The null of the cluster tests was checked against a simulated shuffle of trial labels: dmPFC theta at rule onset is close to the threshold there, so its failure is not firm.

The attempt record is [`attempts/laquitaine-2024-optimal-01.yaml`](../../attempts/laquitaine-2024-optimal-01.yaml).

- `reproduce_laquitaine_2024_optimal.ipynb`: the analysis, about 13 minutes, most of it model fits.
- `switching.py`: loading, cluster tests and peak and onset measures.
- `ddm.py`: the hierarchical drift diffusion model and its sampler.
