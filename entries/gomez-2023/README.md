# Gomez, Dooley & Blumberg (2023) from DRYAD:18931zd1w

Tests the findings of [Gomez et al. (2023)](https://doi.org/10.7554/eLife.82103) on
[doi:10.5061/dryad.18931zd1w](https://doi.org/10.5061/dryad.18931zd1w), version 212314. The dataset holds
spike times, spindle-burst onsets, sensory events and sleep and wake periods from M1, M2 and mPFC of
infant rats at P8 and P12, and recordings before and after urethane or saline at P8. The claims are in
[`claims/gomez-2023.yaml`](../../claims/gomez-2023.yaml).

| Claim | Outcome |
|---|---|
| `units-recorded` | reproduced |
| `state-time-p8` | reproduced |
| `state-time-p12` | reproduced |
| `continuity-p8-p12` | reproduced (rests on an assumption) |
| `fig2b-state-p8` | reproduced |
| `fig2d-state-p12` | reproduced |
| `fig3c-spindle-state` | reproduced |
| `fig3s1-spindle-units` | reproduced |
| `fig4b-movement-state-p8` | blocked: data missing |
| `fig4c-movement-state-p12` | blocked: data missing |
| `fig4-no-interaction` | blocked: data missing |
| `fig4b-m1-interaction-p8` | blocked: data missing |
| `fig4-planned-comparisons` | blocked: data missing |
| `fig4-rate-order` | blocked: data missing |
| `fig5b-responsive-m2-p8` | reproduced |
| `fig5b-responsive-mpfc-p8` | reproduced |
| `fig5b-m1-most-responsive-p8` | reproduced (rests on an assumption) |
| `fig5c-responsive-declines-p12` | reproduced |
| `fig5c-m1-most-responsive-p12` | reproduced (rests on an assumption) |
| `fig5-response-after-event` | reproduced |
| `fig6b-activation-similar-p8` | reproduced (rests on an assumption) |
| `fig6b-mpfc-stim-lower-p8` | reproduced |
| `fig6c-activation-similar-p12` | reproduced (rests on an assumption) |
| `fig6c-mpfc-lower-p12` | reproduced (rests on an assumption) |
| `fig6s1-spindles-follow-events-m1-m2` | reproduced |
| `fig6s1-spindles-follow-events-mpfc` | partially reproduced (rests on an assumption, seed-sensitive) |
| `fig6s1-mpfc-twitch-chance` | reproduced |
| `fig6s1-spindles-equal-across-areas` | reproduced |
| `fig6s1-spindle-area-differences` | reproduced |
| `no-shared-input` | blocked: methods underspecified |
| `urethane-abolishes-states` | blocked: data missing |
| `urethane-movement-decrease` | reproduced (rests on an assumption) |
| `saline-movement-unchanged` | reproduced |
| `fig7c-urethane-firing-rate` | reproduced |
| `fig7s1-urethane-spindles` | reproduced |
| `fig7d-isi-post` | reproduced (rests on an assumption) |
| `fig7d-isi-pre` | reproduced |
| `fig7-burst-suppression` | reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Three outcomes near their threshold depend on the form of the arcsine transform, which the paper does not
give: `fig6b-activation-similar-p8`, `fig6c-activation-similar-p12` and
`fig6s1-spindles-follow-events-mpfc`. The arcsine of the square root is used, because it gives four of the
paper's printed t values and the arcsine of the proportion itself does not. Neither form gives a
fifth value, the 5.91 of Figure 6B, to which the other form is closer (6.02 against 5.46).

The two mPFC claims on spindle bursts and events depend on two pups with almost no mPFC bursts, as the
notebook's summary explains.

The six claims of Figure 4 are blocked because the movement traces they need were not deposited.

Checks made on the data: file digests, counts of recordings, pups and units against the paper, sorted
times, units recorded twice, the clock of states and stimulations against firing (not shown for the
sleep and wake labels of one P12 recording, x1A2 with mPFC), the clock of spindle bursts against
firing, the sampling rate of the movement trace, and whether two files give the same events.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/gomez-2023-01.yaml`](../../attempts/gomez-2023-01.yaml).

- `reproduce_gomez_2023.ipynb`: the analysis. It takes about a minute.
- `pfc.py`: loading the databases and the measures of the paper, with the source of each parameter.
