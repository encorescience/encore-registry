# Bierlich et al. (2024) from OSF project cw7n4

Tests the findings of [Bierlich et al. (2024)](https://doi.org/10.1002/hbm.70052) that can be tested
on [OSF project cw7n4](https://osf.io/cw7n4/). It holds the subject-level FSL contrast maps of the 51
analysed participants, the paper's group-level design files, ROI mask and randomise outputs, and the
naturalness ratings of 59 participants (the 51 and 8 the paper excluded). The group-level permutation tests are rerun here from the subject maps,
and the Bayesian ratings model is refitted.

| Claim | Outcome |
|---|---|
| Analysed sample: 26 autistic, 25 non-autistic | Reproduced |
| Groups matched for age and IQ (Table 1) | Blocked: data missing |
| Groups differ in AQ and ADC (Table 1) | Blocked: data missing |
| ROI: observed IPS modulates AON activation, ten clusters | Reproduced |
| ROI: no group difference in IPS modulation | Reproduced |
| ROI: more task activation in non-autistic participants, three right clusters | Reproduced |
| ROI: no region with more task activation in autistic participants | Reproduced |
| Whole brain: IPS modulation, nine clusters | Reproduced |
| Whole brain: right MFG, non-autistic > autistic | Reproduced |
| Whole brain: no group difference in IPS modulation | Reproduced |
| Task effect in the pooled sample, five clusters | Reproduced |
| No association with the IPS participants produced | Reproduced |
| No effect of the observed dyads' composition | Not reproduced |
| TFCE gives one very large cluster (38018 voxels) | Reproduced |
| Ratings: IPS effect 0.26, not credible | Reproduced |
| Ratings: group effect 0.15, not credible | Reproduced |
| Ratings: no interaction | Reproduced |
| Structural volumes do not differ | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The recomputed group t maps equal all 17 of the paper's deposited randomise t maps (one-sample and
two-group, ROI, whole brain and dyad composition) to within 1e-6, so the subject maps, their order and
the group labels are those the paper used. The dyad-composition
analysis finds a cluster under cluster-mass inference, which the Methods name, and none under TFCE,
which the paper's scripts used. The ratings claims rest on fitting all 59 participants of the
ratings file, as the paper's script does and as the paper's deposited fitted model shows; on the
51 of the fMRI analysis the three estimates are outside tolerance.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bierlich-2024-01.yaml`](../../attempts/bierlich-2024-01.yaml).

Checks made: file hashes against the pinned versions; counts of subjects, groups, trials and missed
responses; the image grid and affine; the voxels each deposited randomise output covers against the
masks; the recomputed group t maps against the deposited ones; the recomputed
corrected cluster p against the paper's deposited corrected-p maps, cluster by cluster; the design's group column order
against the ratings file's groups; cope4 against cope3 of the dyad model.

- `01_sample_roi_ratings.ipynb`: data checks, the sample, the ROI analysis and the ratings model.
- `02_whole_brain.ipynb`: the whole-brain analyses, the task effect and the produced IPS.
- `03_dyad_composition.ipynb`: the dyad-composition tests, cluster mass and TFCE.
- `04_tfce_summary.ipynb`: the TFCE leakage claim and the summary of all claims.
- `ips_fmri.py`: loading the pinned files, a reimplementation of FSL randomise (cluster mass and
  TFCE), cluster tables and the ratings model. Other notebooks on this project can import it.

Each notebook prints its run time at the end, most of it the 5000 permutations under five seeds.
