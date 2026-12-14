# Gonzalez, Voroslakos et al. (2026) from dandiset 001695

Tests the findings of [Gonzalez, Voroslakos et al. (2026)](https://doi.org/10.1038/s41586-026-10481-z)
on [DANDI:001695](https://dandiarchive.org/dandiset/001695/0.260319.2023), which holds Neuropixels 2.0
recordings of CA3, CA1 and RSC in 12 novel-maze, 3 two-maze and 4 head-fixed odor sessions, and SiNAPS
recordings of DG, CA3, CA2 and CA1 in 3 head-fixed sessions.

| Claim | Outcome |
|---|---|
| Cell counts per region and session group | Reproduced (RSC under the code's rule) |
| Weight magnitudes correlate across subspaces (Fig. 1e) | Reproduced |
| Gini coefficient falls from CA3 to CA1 to RSC (Fig. 1f) | Reproduced |
| Across-subspace angles exceed within-subspace angles (Fig. 1g) | Reproduced (against the whole-session fit; this reading is asked of a reader) |
| The same with the smallest angle (ED Fig. 5a) | Reproduced |
| The same for CA3 and RSC (ED Fig. 5b) | Not reproduced (assumption) |
| CA1 rotates more than RSC with matched neurons (ED Fig. 5c) | Reproduced |
| CCA gives comparable rotations; pCCA correlations are smaller (ED Fig. 6) | Partially reproduced |
| First dimension explains more local variance (ED Fig. 11a) | Reproduced |
| Weights correlate between two mazes, R = 0.46 (Fig. 2c) | Reproduced |
| Cross-maze projections fall to MUA level (Fig. 2d) | Partially reproduced |
| Rates and information stable across mazes (ED Fig. 8d,e) | Partially reproduced |
| Members fire more in pre-maze NREM (Fig. 3b) | Reproduced |
| Hippocampal members burst more, RSC members do not (Fig. 3b) | Not reproduced |
| Members lie deeper (Fig. 3c) | Partially reproduced |
| Navigation recruits deep, odor superficial CA1 cells (Fig. 3d) | Partially reproduced |
| Odor and maze subspaces comparable (ED Fig. 10b) | Reproduced |
| Post-maze reactivation of maze subspaces (Fig. 5b) | Reproduced |
| Pre-maze t statistics (Fig. 5b) | Partially reproduced (not reproduced proposed for round 3) |
| Sleep weights more stable for CA1-RSC (ED Fig. 17c) | Reproduced |
| CA1-CA3 sleep subspace aligns after the maze (ED Fig. 17d) | Reproduced (assumption; partially reproduced proposed for round 3) |
| RSC rates stable across sleep (ED Fig. 17g) | Reproduced |
| Members not worse isolated (ED Fig. 15) | Not reproduced (assumption) |
| RNN, UMAP, place fields, peer prediction, replay, cross-correlograms, bin sizes, spike subsampling, remapping, spatial weights (12 claims) | Blocked: not attempted in the run's time |
| Time lags (ED Fig. 7) | Blocked: run, then removed when its summary failed and a second run did not fit in the time |
| Odor specificity index | Blocked: methods underspecified |
| Allen Visual Coding claims (2) | Blocked: data elsewhere, not attempted |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The record, with the reasons and the differences from the paper's method, is
[`attempts/gonzalez-2026-01.yaml`](../../attempts/gonzalez-2026-01.yaml). Every analysis uses
pyramidal cells in the hippocampus and, in RSC, every unit not labelled narrow interneuron, the
claims file's rule, which gives the paper's 708 RSC cells (only 207 RSC units are labelled
pyramidal).

Checks made on the data (in the `sanity` cells): session kinds and counts by mouse; the top-level
groups of every file (no trials table); cell counts by region and type against the paper's;
position range and units in every maze session; speed units; the position gaps that mark the
two-maze sessions; sleep states and ripple counts; the clock of spikes against position (spatial
information against a time shift, which found a 6 s offset in sub-M05 20240731), against the
ripple table, and against the odor table (inconclusive: the units do not respond to the odors);
the probe depth axis. The claims built on the novel-maze fits are repeated with sub-M05 20240731
refitted after correcting its offset, and without it.

- `maze_subspaces.ipynb`: cell counts, maze pCCA, weight overlap and inequality, rotations, CCA,
  variance, and the two-maze claims. About 26 minutes.
- `sleep_membership.ipynb`: subspace members, sleep projections and sleep subspaces, and sorting
  quality. About 12 minutes.
- `odor_sessions.ipynb`: the odor sessions against the novel-maze fits. About 22 minutes.
- `subspace.py`: loading, binning, pCCA from a covariance matrix, surrogate tests, principal
  angles, trials from position, clock checks and the per-session analyses. Other notebooks on
  this dandiset can import it.
