# Cui, Liu, Khawaja, Pack & Butts (2013) from CRCNS mt-1

Tests the findings of [Cui et al. (2013)](https://doi.org/10.1523/jneurosci.0203-13.2013) on
[CRCNS mt-1](https://doi.org/10.6080/K0X63JTX), which holds the spikes of MT units of one macaque
(M1) during continuous optic flow. The paper's models of excitation, direction-selective suppression
(DS-Sup) and non-selective suppression (NS-Sup) are fitted to 68 distinct responses. The second
monkey, the repeated 5-s segments, the random-dot tuning and the 500-Hz eye traces are not in the
data set.

| Claim | Outcome |
|---|---|
| `methods-recordings`: the sample of units and recordings | Partially reproduced |
| `methods-exclusions`: eight units excluded by two rules | Blocked: data missing |
| `methods-fixational-eye-movements`: drift speed and microsaccade rate | Blocked: data missing |
| `subunit-formulation-equivalent`: Eq. 3 and Eq. 4 perform alike | Reproduced |
| `fig2h-preferred-direction`: model and measured preferred directions | Blocked: data missing |
| `fig3-example-neuron`: the example with both kinds of suppression | Blocked: metadata insufficient |
| `fig4a-explained-variance`: explained variance on repeats | Blocked: data missing |
| `fig4b-likelihood-improvement`: likelihood in the units with repeats | Blocked: data missing |
| `fig4c-metrics-correlate`: the two measures correlate | Blocked: data missing |
| `suppression-improves-most`: suppression improves 81 of 94 units | Partially reproduced |
| `best-model-likelihood-gain`: gain of the best model by group | Reproduced (depends on the random split) |
| `fig5a-both-components-add`: the two components add | Partially reproduced |
| `fig5b-circular-variance`: NS-Sup is not tuned for direction | Partially reproduced |
| `fig5c-suppression-delayed`: suppression lags excitation | Not reproduced (depends on the random split) |
| `fig5d-nssup-farther`: NS-Sup lies farther out | Reproduced (on two of five random splits) |
| `fig5e-nssup-more-dispersed`: NS-Sup is more dispersed | Not reproduced |
| `fig5f-group-counts`: antagonistic, orthogonal and opponent DS-Sup | Not reproduced (depends on the random split) |
| `fig5f-opponent-overlaps`: opponent DS-Sup overlaps excitation | Reproduced |
| `fig6a-antagonistic-with-nssup`: antagonistic units also have NS-Sup | Not reproduced (depends on the random split) |
| `size-tuning-nssup-strength`: NS-Sup strength and size tuning | Blocked: data missing |
| `opponent-below-baseline`: suppression below baseline | Blocked: data missing |
| `fig7a-flow-correlations`: suppression improves flow correlations | Not reproduced |
| `fig7b-mo-es-diverge`: models diverge with nontranslational flow | Partially reproduced (depends on the random split) |
| `fig7b-dssup-drives-divergence`: DS-Sup drives the divergence | Reproduced (on the first of five random splits only) |
| `fig7c-mo-follows-translation`: the MO model follows translation more | Partially reproduced (on the first of five random splits only) |
| `fig8c-es-decodes-better`: suppression helps decoding of velocity | Reproduced (depends on the random split) |
| `fig8c-nssup-no-further-gain`: NS-Sup adds nothing to decoding | Not reproduced |
| `fig8d-gain-depends-on-type`: decoding gain by type of DS-Sup | Not reproduced (depends on the random split) |
| `decoding-degrades-off-center`: decoding is worse off centre | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The paper leaves several details of the fit and the simulations open, such as the penalty strengths, the
function of Eq. 4 and the noise in the decoding, so most outcomes rest on stated assumptions. The record,
with the reasons, is [`attempts/cui-2013-01.yaml`](../../attempts/cui-2013-01.yaml).

Outcomes marked as depending on the random split are not firm: the claim's own seed decides, and other splits of the
data give another outcome. Kernels are free in sign, as in the paper, and in 9 of 27 units the main lobe of the NS-Sup
kernel raises the rate. In simulated responses the fit misses NS-Sup when it comes with antagonistic DS-Sup (7 of 8),
which weakens the test of `fig6a-antagonistic-with-nssup` and may distort the antagonistic group in
`fig8d-gain-depends-on-type`.

Two outcomes also rest on a choice the paper leaves open. `fig8c-nssup-no-further-gain` would be reproduced if a constant motion drove
each kernel by its peak and not its sum, and `fig7c-mo-follows-translation` would not be reproduced with an unpaired t test.

Checks made: the counts of files, refresh rates and durations against the Methods; `spkbinned` against
`spkt` in every file; duplicated responses, stimuli and spikes; intervals between spikes; the spikes outside the stimulus
for a 5-s period; the velocity field against `GetVelField.m`; the scale of the translation; the recovery of known
components; every fitted claim on five random splits and without doubtful files; and the fit under other readings (kernel
to 600 ms, sparseness per unit, no fixation rule), penalty strengths and limits of the alternation.

- `reproduce_cui_2013.ipynb`: the claims, and the problems found in the files. About 45 minutes on four cores.
- `fit_readings.ipynb`: the fit under the other readings of the paper. About 35 minutes.
- `fit_checks.ipynb`: checks of the fit, made in reply to the first verification round. About 45 minutes.
- `mtflow.py`: loading the files, the fixation rule, the velocity field and the fit. Other notebooks on this
  data set can import it. Import it before numpy, as it limits each process to one thread.
- `mtsim.py`: the measures of the components, the simulated flow and the decoder.
- `mtclaims.py`: the criterion of each claim.
- `mtchecks.py`: the script's velocity field, the scale test and the simulated responses of `fit_checks.ipynb`.

The fits repeat to about three digits between machines. With a kernel penalty ten times stronger (`fit_checks.ipynb`)
this is enough to change the best model of a unit and the outcome of some claims under that setting. It does not change the main fit. The decoder's cells and Poisson counts have separate random
generators, so that these differences do not change which cells are drawn. Its errors on held-out motions without noise, tens to
hundreds of percent, come from an ill-conditioned fit, may move much more, and decide nothing.
