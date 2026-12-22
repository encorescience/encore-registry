# Quarta, Scaglione et al. (2020 preprint, J Neurosci 2022) from EBRAINS C8P7-6X0

Tests the findings of [the paper](https://doi.org/10.1523/JNEUROSCI.0762-20.2021)
([preprint](https://doi.org/10.1101/2020.01.20.911412)) on
[EBRAINS C8P7-6X0](https://doi.org/10.25493/C8P7-6X0), version v1. The dataset holds wide-field calcium
imaging, behaviour video and paw positions for 30 successful reach-to-grasp movements of 3 GCaMP mice,
of the paper's 78 movements of 6 mice.

| Claim | Outcome |
|---|---|
| Activity in the right MOp rises with each attempt | Reproduced |
| Activity rises in both hemispheres, from before onset to 1 s | Reproduced |
| Premovement activity spreads from medial to lateral | Partially reproduced (assumption) |
| Late increase in rostro-lateral regions | Partially reproduced (assumption) |
| Contralateral bias around RFA, SSp-ul, CFA and SSp-ll only | Partially reproduced (assumption) |
| Error movements diverge from 0.38 s | Blocked: metadata insufficient |
| No spread to lateral regions in errors | Blocked: metadata insufficient |
| Motor and retrosplenial areas respond more than the SSp-bfd | Reproduced (assumption) |
| Homologous areas have comparable activity | Reproduced |
| GFP control mice lack the increase | Blocked: data missing |
| All 44 areas pass the threshold | Reproduced |
| Motor areas have the highest peak | Partially reproduced (assumption) |
| Half of the peak is reached before onset | Reproduced |
| Threshold passed 580 ms before onset | Reproduced |
| Peak after onset, later in somatosensory areas and CFA_R | Reproduced (assumption) |
| Half-peak latency varies less than peak latency | Reproduced |
| Window effect and window by area interaction | Reproduced (assumption) |
| Significant increase from rest to movement | Partially reproduced |
| Increase already significant before onset in most areas | Partially reproduced (assumption) |
| No premove increase in SSp-bfd, VISp and VISrl | Reproduced |
| Ward distance lowest at -0.28 s | Not reproduced |
| Correlations rise at onset and fall in the grasp | Partially reproduced (assumption) |
| Four clusters in the grasp | Partially reproduced (assumption) |
| Snout areas tend towards anticorrelation in the grasp | Reproduced (assumption) |
| Seed correlations rise at onset | Not reproduced (assumption) |
| Two anticorrelated networks in the grasp | Reproduced |
| Distance, duration and number of speed peaks | Reproduced (assumption) |
| Only 8 areas correlate with kinematics | Not reproduced |
| PeakMax against speed peaks, four ipsilateral areas | Not reproduced |
| PeakMax against path length, CFA_L | Not reproduced |
| Slope against path length and speed peaks, RFA_R | Not reproduced |
| Peak latency against speed peaks and path length, RFA_R | Not reproduced |
| Peak latency against speed, MOp_R and CFA_R | Not reproduced |
| Peak latency against speed peaks, SSp-ll_R | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"Assumption" marks an outcome that rests on a choice the paper leaves open, most often which components of
the matrix factorization are removed.

Checks made before the claims: the area tables against masks rebuilt from the deposited outlines, the
frame rates, the paw positions against the videos, and the movement times against the imaging. The attempt
record, with the reasons, the differences from the paper's method and the problems found in the dataset, is
[`attempts/quarta-2020-01.yaml`](../../attempts/quarta-2020-01.yaml).

- `reproduce_quarta_2020.ipynb`: the analysis. It takes about five minutes and streams its files.
- `rtg.py`: loading, area masks, denoising, response measures, connectivity, kinematics and statistics.
