# Gonzalez, Voroslakos et al. (2026) from dandiset 001695

Tests the claims of [Gonzalez, Voroslakos et al. (2026)](https://doi.org/10.1038/s41586-026-10481-z), "Subspace communication in the hippocampal-retrosplenial axis", on [DANDI:001695](https://dandiarchive.org/dandiset/001695/0.260319.2023), which holds 22 recordings of CA1, CA3 and retrosplenial cortex in mice.

| Claim | Outcome |
|---|---|
| Numbers of pyramidal cells per region and session group | Reproduced |
| Weight magnitudes of the same cells correlate across subspaces | Reproduced |
| Gini coefficient decreases from CA3 to CA1 to RSC | Reproduced |
| CA1 subspaces rotate more across partners than within | Partially reproduced, depends on the seed |
| The same with the smallest principal angle | Reproduced |
| CA3 and RSC subspaces rotate more across partners than within | Not reproduced |
| With matched cell numbers, CA1 rotates more than RSC | Partially reproduced, depends on the seed |
| CCA without conditioning gives comparable rotations and larger correlations | Partially reproduced, depends on the seed |
| CA3 leads CA1 and both lead RSC | Partially reproduced |
| An RNN learns by rotating its input and output subspaces | Partially reproduced |
| Weight magnitudes correlate between the two mazes (R = 0.46) | Reproduced, depends on the seed |
| Subspace correlations drop to multiunit level across mazes | Reproduced |
| Rates and mutual information stay the same across mazes | Partially reproduced |
| Only a minority of dimensions carry spatial information | Reproduced |
| Dimensionality and first correlation are comparable in maze and odor sessions | Reproduced |
| CA1 and CA3 have higher odor specificity than RSC | Blocked: metadata insufficient |
| Members fire more in pre-maze NREM | Reproduced |
| Members burst more in the hippocampus and not in RSC | Partially reproduced |
| Members lie in the deeper sublayer in all three regions | Partially reproduced |
| Navigation recruits deep CA1 cells and odor superficial ones | Partially reproduced |
| Visual coding data recruit deep CA1 cells | Blocked: too large |
| Allen CA1-V1 and CA1-CA3 weights are correlated and rotated | Blocked: too large |
| The first dimension explains more local variance than the others | Reproduced, depends on the seed |
| Members preserve the CA1 manifold | Reproduced |
| The same with spikes subsampled to matched rates | Partially reproduced |
| Members have similar and more stable place fields | Reproduced |
| Members predict members better than non-members and position do | Reproduced |
| Maze subspaces are more correlated in post-maze sleep | Partially reproduced |
| Pre-maze correlations near zero | Partially reproduced |
| CA1-RSC weights are more stable from pre to post sleep | Reproduced |
| CA1-CA3 subspaces align with the maze subspace after the maze | Partially reproduced, depends on the seed |
| Replay goes with high CA1-CA3 and low CA1-RSC correlation | Not reproduced, depends on the seed |
| CA3-CA1 correlations rise and CA1-RSC correlations fall after the maze | Reproduced |
| The CA3-CA1 rise is limited to members | Partially reproduced |
| RSC rates do not change between pre- and post-maze sleep | Reproduced |
| Members are not worse isolated than non-members | Not reproduced |
| Weights are correlated across time bins of 0.8, 8 and 40 ms | Reproduced |
| Subsampling spikes leaves the weight magnitudes similar | Reproduced, depends on the seed |
| Place fields remap between the two mazes | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Before using the dataset, note that the behaviour of M05_ses-20240731 runs about 6 s behind its spikes and LFP, that the odor table does not say which odor was given, and that the two-maze sessions are not labelled. The attempt record, with the reasons and the differences from the paper's method, is [`attempts/gonzalez-2026-02.yaml`](../../attempts/gonzalez-2026-02.yaml).

Checks made: position is decoded from the spikes of every maze session at several clock shifts; spike times are sorted; cell counts are compared with the paper's; surrogates on every bin, every second and every fourth bin are compared in one session; ripples in the table are compared with a detection in the LFP in three sessions.

- `1_subspaces.ipynb`: data check, subspaces, rotation, lags, two mazes, odor sessions.
- `2_cells_and_sleep.ipynb`: members and non-members, sleep reactivation, replay, cross-correlations.
- `3_manifolds.ipynb`: UMAP manifolds and peer prediction.
- `4_rnn.ipynb`: the recurrent network.
- `earlier_findings.ipynb`: checks, on the same version, the findings of the earlier attempt gonzalez-2026-01 that this attempt did not report. It tests no claim and takes about a minute.
- `subspace.py`: loading, pCCA from covariances, surrogates, angles, and the other shared functions. Its docstring says where each parameter comes from.

Runs. The conclusions of notebooks 3 and 4 were written from a complete run of their present code. Those of notebook 1 come from the last complete run with five seeds, and its checks added since (halves without overlap, alternate pairs of runs, a session as deposited) from a run of the whole notebook with the claim's seed only, which gave the same numbers elsewhere to the last digit or two. Notebook 2 is unchanged but for a line that prints memory. Notebooks 3 and 4 fix the number of threads, because their results drift slightly when it changes.

Each notebook prints at its end how much it read and its peak memory. Notebook 1 streamed 7.6 GB and used 6.8 GB of memory with one seed, and notebooks 3 and 4 streamed 3.1 GB each and used 3.9 and 4.5 GB. The notebooks take about 30 to 85 minutes each on four cores.
