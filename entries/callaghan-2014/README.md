# Callaghan et al. (2014) from OpenNeuro ds005851

Tests the findings of [Callaghan et al. (2014)](https://doi.org/10.1016/j.neurobiolaging.2014.02.008) on
[OPENNEURO:ds005851](https://openneuro.org/datasets/ds005851/versions/1.0.1), the processed quantitative MRI
maps of its 138 volunteers. Of 42 claims, 27 are reproduced, 8 partially reproduced, 2 not reproduced and
5 blocked, because the spinal cord is not in the dataset.

| Claim | Outcome |
|---|---|
| all-aal-areas-affected | Partially reproduced |
| fig3-gm-atrophy | Reproduced |
| thalamus-atrophy-with-mt-decrease | Reproduced |
| table1-r2s-khalil | Reproduced |
| table1-r2s-peran | Partially reproduced |
| table1-r2s-ordidge | Reproduced |
| table1-r2s-lower-than-literature | Reproduced |
| fig4-r2s-increase-deep-nuclei | Reproduced |
| fig4-r2s-increase-cortex | Reproduced |
| fig5-r2s-increase-regions | Reproduced |
| r2s-increase-rate-range | Reproduced |
| suppfig1-r2s-peak-t | Reproduced |
| fig6-r2s-decrease | Partially reproduced (assumption) |
| r2s-mt-r1-decrease-coincide | Reproduced |
| fig7-mt-decrease-white-matter | Partially reproduced (assumption) |
| mt-decrease-mainly-white-matter | Reproduced |
| mt-decrease-cortex-thalamus | Reproduced |
| fig8-mt-decrease-regions | Reproduced |
| mt-decrease-rate-range | Reproduced |
| suppfig2-mt-peak-t | Reproduced |
| mt-genu-faster-than-splenium | Partially reproduced |
| genu-not-splenium | Reproduced (assumption) |
| fig9-r1-decrease | Reproduced |
| r1-decrease-rate-range | Reproduced |
| suppfig3-r1-grey-matter | Reproduced |
| fig10a-pd-decrease | Reproduced |
| fig10b-pd-increase | Reproduced |
| suppfig4-pd-grey-matter | Reproduced |
| pd-decrease-overlaps-r2s-increase | Reproduced |
| motor-cortex-iron-not-myelin | Not reproduced |
| demyelination-with-iron-only-red-nucleus | Partially reproduced |
| hippocampus-no-r2s-increase | Reproduced (assumption) |
| nonlinear-mt-after-60 | Reproduced |
| nonlinear-r2s-putamen | Not reproduced |
| scanner-negligible | Reproduced |
| scanner-no-effect-maps | Partially reproduced (assumption) |
| head-position-related-to-age | Partially reproduced |
| spinal-cord-area | Blocked, data missing |
| spinal-cord-area-men-women | Blocked, data missing |
| spinal-cord-area-no-age-decrease | Blocked, data missing |
| spinal-cord-r2s-increase | Blocked, data missing |
| spinal-cord-mt-no-decrease | Blocked, data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the number of people, their sex, scanner and ages, and the age-matched group sizes of
Table 1 match the paper; the GM and WM masks are rebuilt from the tissue maps; the recorded intracranial volume
agrees with the tissue volumes; no map is deposited twice; snapshots 1.0.0 and 1.0.1 hold the same images.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/callaghan-2014-01.yaml`](../../attempts/callaghan-2014-01.yaml).

- `reproduce_callaghan_2014.ipynb`: the analysis. It takes about six minutes and 8 GB of memory.
- `mpm.py`: loading the maps, the voxel-wise regression with SPM's random field correction, and the atlas
  regions. Other notebooks on this dataset can import it.
