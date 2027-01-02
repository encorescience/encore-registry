# Shao et al. (2024) from OpenNeuro ds005529

Tests 39 findings of [Shao et al. (2024)](https://doi.org/10.7554/elife.96155) on
[OpenNeuro ds005529](https://openneuro.org/datasets/ds005529/versions/1.0.1), version 1.0.1, which holds
maps of water exchange across the blood-brain barrier (kw), cerebral blood flow (CBF) and arterial
transit time (ATT) from 186 scans of people aged 8 to 92.

| Claim | Outcome |
|---|---|
| Gray matter kw falls after 62 (Figure 1B) | Partially reproduced |
| No sex difference in gray matter kw (Figure 1B) | Not reproduced |
| Gray matter ATT is longer in males (Figure 1C) | Partially reproduced |
| Gray matter ATT lengthens after 36 (Figure 1C) | Partially reproduced |
| Gray matter CBF is higher in females (Figure 1D) | Reproduced |
| Gray matter CBF falls steeply until 22 (Figure 1D) | Partially reproduced |
| Parietal lobe kw (Figure 2A) | Partially reproduced |
| Temporal lobe kw (Figure 2B) | Partially reproduced |
| MTL kw (Figure 2C) | Partially reproduced |
| Hippocampus kw (Figure 2D) | Partially reproduced |
| PHG kw (Figure 2E) | Partially reproduced |
| Hippocampus CBF (Figure 2F) | Partially reproduced |
| No age x sex term for kw in nine other regions (Supplementary file 1a) | Partially reproduced |
| The kw decline starts at different ages (Supplementary file 1a) | Partially reproduced |
| kw does not change with age in three regions (Supplementary file 1a) | Partially reproduced |
| CBF and ATT change at similar rates in both sexes (Supplementary files 1b and 1c) | Not reproduced |
| CBF is lower in males in 12 regions (Supplementary file 1b) | Partially reproduced |
| ATT is longer in males in six regions (Supplementary file 1c) | Partially reproduced |
| Whole-brain kw (Figure 3A) | Reproduced |
| Whole-brain CBF (Figure 3B) | Reproduced |
| Whole-brain ATT (Figure 3C) | Reproduced |
| ATT is longer in males in each age group | Reproduced |
| CBF is lower in males in each age group | Reproduced |
| kw is lower in older males | Reproduced |
| kw is similar in young and middle-aged males and females | Reproduced |
| The decline in males is about 18% (Discussion) | Reproduced |
| Voxel distributions in older participants (Figure 3-figure supplement 1A, B) | Reproduced |
| The kw difference is not from ATT (Figure 3-figure supplement 1C) | Reproduced |
| kw decreases with age in specific regions (Figure 4A) | Reproduced |
| CBF decreases with age in most regions (Figure 4B) | Reproduced |
| ATT increases with age in most regions (Figure 4C) | Reproduced |
| CBF and ATT change where kw decreases (Figure 4) | Partially reproduced |
| kw falls faster in males (Figure 5A) | Reproduced |
| CBF falls faster in males in three clusters (Figure 5B) | Reproduced |
| ATT lengthens faster in males in three clusters (Figure 5C) | Not reproduced |
| kw falls with CBF in five regions, 8 to 61 years | Partially reproduced |
| No association of kw with CBF, 62 to 92 years | Reproduced |
| kw falls with ATT in three regions, 8 to 61 years | Reproduced |
| kw falls with ATT in eleven regions, 62 to 92 years | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Most partial outcomes have one cause. The slopes and sex differences of the regional models match the
paper when its terms and threshold ages are put in, but the MARS models selected freely are not the
paper's, and its settings are not given. When the paper's own models are the truth, this code meets the
criteria for a threshold age in at most 7 of 40 made-up data sets. An independent MARS program
(`mars-earth`) selects other terms again, so a failure of the free models is weak evidence against the paper.

Hippocampus CBF (Figure 2F) is close to reproduced. One reading of the free model meets the criterion at one
of five seeds, and did so at all five in an earlier run on another processor type, for which the verifier would
call the claim reproduced. Gray matter CBF (Figure 1D) is reproduced in 4 of 24 readings and fails at one of
five seeds. Results once differed between machines because OpenBLAS picks its routines by processor. `bbb.py`
now fixes them, and the notebook shows how much the processor matters.

Ten of the 186 participants are repeat scans: sub-169 to sub-186 are 18 scans of 8 persons. The claims
are tested on all 186 scans, as in the paper, and most are shown with one scan per person as well.

Checks made of the data: counts by sex, age and race against the paper, ranges and units of the maps,
duplicate files and images, whether the maps lie on the T1w image and the M0 image by their headers, voxel
sizes, the fit of every normalization, and the files of version 1.0.0 against 1.0.1. Five scans where CBF
does not follow gray matter are shown, and the main results are repeated without them.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/shao-2024-01.yaml`](../../attempts/shao-2024-01.yaml).

- `reproduce_shao_2024.ipynb`: the analysis. It takes about 50 minutes, most of it the normalization of
  the 186 scans to MNI space.
- `bbb.py`: loading, normalization without SPM12, regional values, MARS, the voxel-wise model and the kw
  model. Other notebooks on this dataset can import it.
- `claims.py`: the readings of the open details, which one is adopted and why, and how the criteria are
  applied.
