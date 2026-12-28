# Semenov et al. (2025) from eleven dandisets

Tests the findings of [Semenov, Kim, Silkuniene and Pakhomov (2025)](https://doi.org/10.1016/j.xcrp.2025.102660) on the
dandisets listed for the paper: fast voltage imaging of cultured hippocampal neurons during sine waves of 2 and 20 kHz
([001030](https://doi.org/10.48324/dandi.001030/0.240520.1924), [001031](https://doi.org/10.48324/dandi.001031/0.240520.1924), [001032](https://doi.org/10.48324/dandi.001032/0.240527.1432), [001033](https://doi.org/10.48324/dandi.001033/0.240527.1432), [001034](https://doi.org/10.48324/dandi.001034/0.240527.1431), [001035](https://doi.org/10.48324/dandi.001035/0.240527.1432), [001271](https://doi.org/10.48324/dandi.001271/0.250805.1352), [001272](https://doi.org/10.48324/dandi.001272/0.250805.1358)) and pulsed laser
strobe imaging of membrane charging ([001273](https://doi.org/10.48324/dandi.001273/0.250805.1356), [001274](https://doi.org/10.48324/dandi.001274/0.250805.1401)). [001048](https://doi.org/10.48324/dandi.001048/0.250701.1624) is linked to the paper but does not
hold its data. Of 44 claims, 11 are reproduced, 10 partially reproduced, 15 not reproduced and 8 blocked.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| `ap-amplitude-duration` | Partially reproduced | yes |
| `fig1-pure-sine-excites-all` | Not reproduced | yes |
| `fig1-onset-delay` | Not reproduced |  |
| `fig1-max-rate-ceiling` | Not reproduced | yes |
| `fig1-more-and-longer-aps` | Reproduced |  |
| `fig1-excitation-block` | Partially reproduced | yes |
| `fig1-20khz-needs-twice-the-field` | Not reproduced | yes |
| `fig2d-5ap-above-1ap` | Not reproduced | yes |
| `fig2d-modulated-thresholds-higher` | Partially reproduced | yes |
| `threshold-2khz-unmodulated` | Not reproduced | yes |
| `fig2-modulated-locks-to-beats` | Partially reproduced | yes |
| `fig2c-pure-more-aps` | Reproduced |  |
| `fig3b-low-conductivity-halves-threshold` | Blocked (data_missing) |  |
| `fig3-extrapolated-threshold` | Not reproduced | yes |
| `fig3-not-heating` | Blocked (other) |  |
| `fig3c-sustained-firing-2s` | Partially reproduced |  |
| `figs1-eight-neurons` | Not reproduced |  |
| `figs1-aps-as-emission-decrease` | Reproduced |  |
| `figs1-near-threshold-delayed-aps` | Reproduced | yes |
| `figs1-stronger-field-shorter-delay-sustained-firing` | Reproduced |  |
| `figs1-culminates-in-sustained-depolarization` | Partially reproduced | yes |
| `figs1-noisier-than-fluovolt` | Reproduced | yes |
| `figs1-effects-same-as-fluovolt` | Partially reproduced | yes |
| `figs2-neurons-tested` | Reproduced |  |
| `figs2-before-firing-then-depolarization` | Reproduced | yes |
| `figs2-depolarization-reversible` | Not reproduced | yes |
| `figs2-ttx-abolishes-aps` | Reproduced | yes |
| `figs2-ttx-blocks-sustained-depolarization` | Reproduced |  |
| `figs2-vehicle-keeps-response` | Not reproduced | yes |
| `fig4-polarized-poles-face-electrodes` | Reproduced | yes |
| `fig4-orientation-time-constants` | Blocked (metadata_insufficient) |  |
| `fig4-no-pole-difference` | Not reproduced | yes |
| `fig4-discharging-slower` | Partially reproduced | yes |
| `fig4-pooled-time-constants` | Not reproduced | yes |
| `fig4-full-charge-within-3us` | Not reproduced | yes |
| `fig5-carrier-antiphasic` | Blocked (metadata_insufficient) |  |
| `fig5-whole-cell-depolarization` | Blocked (metadata_insufficient) |  |
| `fig5-sine-asymmetry-c7` | Blocked (metadata_insufficient) |  |
| `figs3-sine-asymmetry-c8` | Blocked (metadata_insufficient) |  |
| `fig5fg-no-migration` | Blocked (metadata_insufficient) |  |
| `fig6b-pulse-sensitivity` | Not reproduced | yes |
| `fig6c-sine-sensitivity` | Partially reproduced | yes |
| `fig6d-sine-less-than-pulse` | Partially reproduced |  |
| `threshold-depolarization-estimate` | Not reproduced | yes |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Two unknowns bear on many of the numbers. The fields come from the volts the files state, while the files of 001032 to 001035 say that
somewhat less was delivered and those of 001271 and 001272 that it may have been less. And the strobe recordings include the camera's level without light, which the paper does not say it subtracted;
with it subtracted, the claims on Figures 6B and 6C would be reproduced, but only with the adopted ROIs, scaling and regression
(1 of 4 readings for 6B and 3 of 24 for 6C). The notebook's summary lists each outcome that hangs on one choice, 27 in all.

Checks that passed. The stated onset and length of the 250-ms stimulus and of the 2-us pulse match the responses. The rule
for action potentials finds none in recordings with tetrodotoxin or before the stimulus. Apart from 001034, no recording read
is deposited twice. In the pulse recordings of 001273 the reference region of the strobe analysis does not react, also when it is
chosen on half of the recordings and read in the others (-0.2 ± 0.5%), and neither does the whole background (+0.1 ± 0.5%).
The outcomes on Figures 1 and 2 are the
same with the neurons as the files name them.

Checks that failed. During sine waves the reference region changes slightly (-1.5 ± 0.6% per kV/cm). In the ten pulse
recordings of 001274 the background rises by 1.3 ± 0.5%. 001034 is a copy of 001032, and some sessions of 001032 are filed under
the wrong neuron. Seven sessions of neuron 12_4 in 001035 show no cell; leaving them out changes no outcome. The files give no
delivered amplitudes for the sine waves (the text of 001273 gives measured ones for its pulses, such as 25 V for 40 V), no shape or cell labels for the strobe recordings, and do not mark images without a laser flash. The cells of Figures 5 and 6
have fewer recordings than the paper averages.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/semenov-2025-06.yaml`](../../attempts/semenov-2025-06.yaml).

- `reproduce_semenov_2025.ipynb`: the analysis. About seven minutes, five of them streaming.
- `earlier_findings.ipynb`: checks of findings of the attempt before this one, semenov-2025-05, added when the two were compared. About a minute.
- `membrane.py`: loading from DANDI, detection of action potentials, ROIs, fits and sensitivities, with the source of each parameter.
