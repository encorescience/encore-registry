# Quarta, Scaglione et al. (2020 preprint, J Neurosci 2022) from EBRAINS C8P7-6X0

Tests the findings of [the paper](https://doi.org/10.1523/JNEUROSCI.0762-20.2021)
([preprint](https://doi.org/10.1101/2020.01.20.911412)) on
[EBRAINS C8P7-6X0](https://doi.org/10.25493/C8P7-6X0), version v1. The dataset holds wide-field calcium
imaging, behaviour video and paw positions for 30 successful reach-to-grasp movements of 3 GCaMP mice,
of the paper's 78 movements of 6 mice.

| Claim | Outcome |
|---|---|
| Activity in the right MOp rises with each attempt | Reproduced |
| Activity rises in both hemispheres, from before onset to 1 s | Reproduced (assumption) |
| Premovement activity spreads from medial to lateral | Partially reproduced (assumption, varies with the start) |
| Late increase in rostro-lateral regions | Partially reproduced (assumption, varies with the start) |
| Contralateral bias around RFA, SSp-ul, CFA and SSp-ll only | Partially reproduced (assumption, varies with the start) |
| Error movements diverge from 0.38 s | Blocked: metadata insufficient |
| No spread to lateral regions in errors | Blocked: metadata insufficient |
| Motor and retrosplenial areas respond more than the SSp-bfd | Partially reproduced (assumption, varies with the start) |
| Homologous areas have comparable activity | Reproduced |
| GFP control mice lack the increase | Blocked: data missing |
| All 44 areas pass the threshold | Reproduced (assumption) |
| Motor areas have the highest peak | Not reproduced (assumption, varies with the start) |
| Half of the peak is reached before onset | Reproduced (assumption) |
| Threshold passed 580 ms before onset | Reproduced (assumption, varies with the start) |
| Peak after onset, later in somatosensory areas and CFA_R | Partially reproduced (assumption) |
| Half-peak latency varies less than peak latency | Reproduced (assumption, varies with the start) |
| Window effect and window by area interaction | Partially reproduced (assumption, varies with the start) |
| Significant increase from rest to movement | Partially reproduced (assumption, varies with the start) |
| Increase already significant before onset in most areas | Not reproduced (assumption) |
| No premove increase in SSp-bfd, VISp and VISrl | Reproduced |
| Ward distance lowest at -0.28 s | Not reproduced (assumption, varies with the start) |
| Correlations rise at onset and fall in the grasp | Partially reproduced (assumption, varies with the start) |
| Four clusters in the grasp | Not reproduced (assumption) |
| Snout areas tend towards anticorrelation in the grasp | Reproduced (assumption, varies with the start) |
| Seed correlations rise at onset | Partially reproduced (assumption, varies with the start) |
| Two anticorrelated networks in the grasp | Reproduced (assumption, varies with the start) |
| Distance, duration and number of speed peaks | Reproduced (assumption) |
| Only 8 areas correlate with kinematics | Not reproduced (assumption) |
| PeakMax against speed peaks, four ipsilateral areas | Not reproduced (assumption) |
| PeakMax against path length, CFA_L | Not reproduced (assumption) |
| Slope against path length and speed peaks, RFA_R | Not reproduced |
| Peak latency against speed peaks and path length, RFA_R | Not reproduced (assumption, varies with the start) |
| Peak latency against speed, MOp_R and CFA_R | Not reproduced |
| Peak latency against speed peaks, SSp-ll_R | Not reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"Assumption" marks an outcome that rests on a choice the paper leaves open, most often which components of
the matrix factorization are removed. "Varies with the start" marks an outcome that at least one of four random starts of the
factorization changes. The factorization has many near-equal solutions, and the notebook ends with a table of every
outcome in every variant.

The main processing factorizes the pixels of the 44 areas. The Methods can also be read as factorizing the whole frame, and with
that reading 10 or 13 of the 30 outcomes on the neural signal change, depending on how its components are judged. In the second case 11 of the 13 move towards the paper.
The notebook's summary says more.

Checks made before the claims: the area tables against masks rebuilt from the deposited outlines, the
frame rates, the paw positions against the videos, and the movement times against the imaging. The attempt
record, with the reasons, the differences from the paper's method and the problems found in the dataset, is
[`attempts/quarta-2020-01.yaml`](../../attempts/quarta-2020-01.yaml).

- `reproduce_quarta_2020.ipynb`: the analysis. It takes 13 to 18 minutes and streams its files.
- `rtg.py`: loading, area masks, denoising, response measures, connectivity, kinematics and statistics.
