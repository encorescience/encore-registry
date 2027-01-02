# Epp et al. (2025) from OpenNeuro ds004873

Tests the claims of [Epp et al. (2025)](https://doi.org/10.1038/s41593-025-02132-9), BOLD signal changes can oppose oxygen
metabolism across the human cortex, on [OpenNeuro ds004873](https://openneuro.org/datasets/ds004873/versions/2.0.7), snapshot
2.0.7. Of 63 claims 38 are reproduced, 20 partially reproduced and 5 not reproduced. None is blocked.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

| Claim | Outcome |
|---|---|
| table1-gm-baseline-values | reproduced |
| fig2a-pls-first-latent-variable | partially reproduced |
| fig2b-calc-positive-canonical | reproduced |
| fig2b-calc-negative-near-zero | reproduced |
| fig2c-native-calc-positive | reproduced |
| fig2c-native-calc-negative-none | partially reproduced |
| fig2c-no-negative-cbv-t2star | not reproduced |
| tables1-oef-falls-calc-positive | reproduced |
| fig2d-cluster-counts | not reproduced |
| fig2d-cmro2-in-clusters | partially reproduced (depends on the seed) |
| fig2d-auditory-clusters-opposed | partially reproduced (depends on the seed) |
| figs1-glm-masks-confirm | not reproduced |
| figs2c-calc-rest-positive | partially reproduced |
| figs2c-calc-rest-negative-none | reproduced |
| figs2-pls-other-contrasts | reproduced |
| figs2g-mem-positive | reproduced |
| figs2g-mem-negative-none | reproduced |
| figs5-semiquantitative-calc-negative | partially reproduced |
| figs2h-conjunction-voxels | partially reproduced |
| figs2f-mem-positive-in-dmn | reproduced |
| figs3a-cbf-peak-range | reproduced |
| figs3b-negative-cbf-pattern-pet | reproduced (rests on an assumption) |
| figs3b-cbf-decreases-more-localized | reproduced |
| figs3c-oef-homogeneity-pet | partially reproduced (rests on an assumption) |
| figs3d-bold-stable-3min | partially reproduced |
| figs3e-cbf-stable-6min | reproduced (rests on an assumption) |
| fig3c-discordant-shares-calc | reproduced (rests on an assumption) |
| fig3c-discordant-share-dmn | reproduced |
| fig3c-no-amplitude-preference | reproduced (rests on an assumption) |
| fig3c-no-spatial-preference | reproduced |
| figs4-discordant-shares-other-contrasts | reproduced (rests on an assumption) |
| abstract-forty-percent-discordant | reproduced |
| fig3d-concordant-n-ratios | partially reproduced |
| fig3d-discordant-small-cbf | reproduced |
| figs6-replication-discordant | not reproduced |
| figs6-replication-n-ratios | partially reproduced (depends on the seed) |
| figs6-replication-small-cbf | reproduced |
| figs6-replication-pls | reproduced |
| figs7-davis-parameters | reproduced |
| figs7-davis-discordant | reproduced |
| fig3b-positive-voxels-above-unity | reproduced |
| figs8-control-masks | reproduced (rests on an assumption) |
| fig4a-voxel-classes | reproduced (rests on an assumption) |
| fig4b-voxel-class-location | partially reproduced (rests on an assumption) |
| fig4b-concordant-only-canonical | reproduced |
| fig4b-discordant-only-not-canonical | reproduced |
| fig4b-mixed-voxels-cbf | partially reproduced (rests on an assumption) |
| fig4b-mixed-voxels-cmro2-rises | partially reproduced |
| fig4c-baseline-oef-order | reproduced (rests on an assumption) |
| fig5a-task-involved-shares | reproduced (rests on an assumption) |
| fig5a-baseline-correlations | reproduced |
| fig5-baseline-regression-concordant | reproduced |
| fig5-baseline-regression-discordant | reproduced |
| fig5-baseline-oef-dominates | reproduced |
| fig5-discordant-lower-baseline-cmro2 | reproduced |
| fig5b-baseline-differences | partially reproduced (depends on the seed) |
| fig5c-external-qsm | partially reproduced (rests on an assumption) |
| fig5c-external-venous-density | reproduced |
| fig5d-cmro2-cbf-correlation | partially reproduced (rests on an assumption) |
| fig5d-cmro2-oef-correlation | not reproduced (rests on an assumption) |
| fig5d-cmro2-cbv-correlation | partially reproduced (rests on an assumption) |
| fig5-task-regression-concordant | partially reproduced |
| fig5-task-regression-discordant | partially reproduced |

The attempt record, with the numbers, the reasons and the differences from the paper's method, is
[`attempts/epp-2025-01.yaml`](../../attempts/epp-2025-01.yaml).

**Semi-quantitative CMRO2.** The maps of this kind that the dataset stores do not follow from its BOLD in 38 of 39 subjects, so they are computed here from
the deposited BOLD with the paper's equations. Eleven outcomes depend on that choice and are marked as resting on an assumption. With the stored maps the shares of
discordant voxels (Figs. 3, 4a, 5a, S4 and S8) would fall short and the correlations of Fig. 5d would be reproduced. The last section of the main notebook shows
every affected number under both.

Checks made on the loading code. The warp from T2 to MNI space gives back the MNI maps the dataset holds. The semi-quantitative formula gives back the stored maps of
sub-p029 and of the replication study. The segmented grey matter overlaps the 23 stored maps with a Dice of 0.80 to 0.87, and the first-level GLM gives areas
like those of nilearn (median Dice 0.95). These are in the notebook. The motion estimate recovers a known movement to within 0.02 mm, which was run while preparing
and is not in the notebooks.

- `reproduce_epp_2025.ipynb`: the main and the replication study. Most of its time goes to reading the files.
- `reproduce_epp_2025_control_study.ipynb`: the control study with 3-min blocks.
- `epp.py`: reading the snapshot into memory, the warps, PLS, first-level GLM, native-space measures and statistics. Other notebooks
  on this dataset can import it.
