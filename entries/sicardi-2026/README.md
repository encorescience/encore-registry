# Sicardi et al. (2026) from EBRAINS:YWYK-MGF

Tests the resting-state fMRI findings of
[Sicardi et al. (2026)](https://doi.org/10.64898/2026.01.08.698542) on
[EBRAINS:YWYK-MGF](https://doi.org/10.25493/YWYK-MGF) (v1), which holds two runs of 400 frames from each
of 12 mice, motion-corrected and normalized to the paper's HypoAtlas template. The paper's
hypothalamic segmentation ([EBRAINS:2SN7-JH7](https://doi.org/10.25493/2SN7-JH7)) is merged into the
DSURQE atlas, as the paper did, to give the regions. The ex vivo volumes, diffusion, tractography and
MRS of the paper are available from its authors on request and are not tested.

| Claim | Outcome |
|---|---|
| The dataset holds the paper's rs-fMRI (13 mice) and the atlas can be placed on it | Partially reproduced (12 mice) |
| 24 hypothalamic nuclei segmented, left and right apart | Partially reproduced |
| ME, SCN, VLPO, VMPO, AVPV and PeVN too small at fMRI resolution | Partially reproduced |
| No sex difference in functional connectivity | Reproduced |
| Significant connections among the nuclei and with the rest of the brain | Reproduced |
| Strong ARH-VMH functional connectivity | Reproduced (not with the atlas moved one voxel on z) |
| Subiculum-MPOA functional connectivity | Not reproduced |
| LHA-DMH functional connectivity | Not reproduced |
| No functional lateralization | Reproduced |
| Group ICA recovers four known networks | Partially reproduced (3 of 4; 4 of 4 under 10 of 20 seeds) |
| ICA components involving the LPO and the diagonal band | Reproduced |
| No sex difference in the ICA networks (dual regression) | Not reproduced |
| Structure-function coupling (wDSC) | Blocked: data missing |
| Volumes, diffusion, tractography and MRS (21 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The deposited series are RABIES outputs before confound correction, so the cleaning (smoothing,
band-pass, confound regression, edge cut, censoring) is redone here from the paper's Methods and
Reporting Summary. FSL cannot be installed in the entry's environment, so the group ICA and dual
regression are a Python substitute. Its FastICA is sensitive to numerical differences of the size of
rounding, so the same seed gives other components and counts on another machine; the ICA outcomes are
given with their spread over 20 seeds and three perturbed runs. The dataset holds 12 mice (7 named female, 5 male) where its
description says 13 (6 male, 7 female).

Checks made on the data: frame counts, TR and grid of every run; the atlas's alignment with the mean
EPI image (whole-voxel shifts on every axis, 40 um steps along z, and a figure of the label edges on
the mean EPI; the contrast peaks with the atlas 0.2 mm lower on z, and a variant moves it one voxel
there); recordings deposited twice (none); the shared clock of the motion tables and the series
(framewise displacement and DVARS peak together at lag 0 in all 24 runs).

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/sicardi-2026-01.yaml`](../../attempts/sicardi-2026-01.yaml).

- `reproduce_sicardi_2026.ipynb`: the analysis. It takes about 40 minutes: about 7 to stream the 24
  runs (3.3 GB), and most of the rest for the permutation tests of the dual regression.
- `hypo.py`: loading the runs and the merged atlas, the cleaning, and the permutation test with TFCE.
  Other notebooks on this dataset can import it.
