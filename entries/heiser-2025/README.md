# Heiser et al. (2025) from dandiset 001184

Tests the findings of [Heiser et al. (2025)](https://doi.org/10.1038/s41467-025-58688-4) that can be
tested on [DANDI:001184](https://dandiarchive.org/dandiset/001184/0.240829.1458), version 0.240829.1458,
the version the paper cites. The dandiset holds one NWB file per imaging session of 21 mice: CA1 dF/F of
the CaImAn ROIs, ROI masks, VR position, speed, licks, trials and the session's lick spatial information.
It holds no matches of cells across sessions, no spike probabilities, no raw movie, and no histology or
sensorimotor scores, so the claims on tracked cells, microspheres, lesions and motor tests are blocked.

| Claim | Outcome |
|---|---|
| Expert mice lick mostly in the reward zones | Reproduced |
| Task performance correlates with place cell ratio, stability and firing rate | Partially reproduced (no spike data) |
| No change in running speed or licks per trial | Reproduced (resting on the reading of running speed) |
| Outcome groups from relative performance | Reproduced |
| Performance time course, group by time interaction | Reproduced |
| Healthy decoder above chance in all groups | Partially reproduced |
| Decoder loss early after stroke | Partially reproduced |
| Decoder recovery late in Recovery mice | Partially reproduced |
| Mean pairwise correlation unchanged | Reproduced |
| Most synchronous pairs are place cells | Partially reproduced |
| Fewer synchronous place cell pairs in No Recovery mice early | Not reproduced |
| More synchronous noncoding pairs in No Recovery mice | Partially reproduced |
| Spatial synchrony declines in No Recovery mice early | Reproduced |
| Sham place fields concentrate in reward zones | Reproduced |
| Recovery place fields concentrate close to reward zones late | Partially reproduced |
| Synchrony does not depend on distance between cells | Reproduced |
| 18 claims on tracked cells (Figures 1J to 1L, 2, 3B, 3F, 4, S3, S4C, S6) | Blocked: metadata insufficient |
| 11 claims on histology, sensorimotor tests and sex (Figures 1F, S1, S2A to C, S8) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The record, with the reasons and the differences from the paper's method, is
[`attempts/heiser-2025-01.yaml`](../../attempts/heiser-2025-01.yaml).

- `reproduce_heiser_2025.ipynb`: the analysis. It streams every session once (about 15 minutes on four
  processes) and then tests the claims; about 20 minutes in all.
- `seeds_heiser_2025.ipynb`: the place cell classification under four more seeds, and the measures of the
  place-cell claims under each; about 30 minutes.
- `heiser.py`: loading, frame alignment, place cells (the Methods' parameters and the code's), within-session
  stability, the Bayesian decoder, pairwise correlations, and the mixed-model comparisons. Other notebooks on
  this dandiset can import it.

Checks made in the notebook: the frame timestamps lie on the behaviour clock and the frames per trial match
the imaging rate; decoding position works with the true alignment and collapses with a shifted one; the ROI
counts per session match Table S2 of the paper; the sex of each mouse matches Table S2; the phases in the
files match the days after injection; the outcome groups follow from the files' performance values.
