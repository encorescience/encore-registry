# Interneurons of the dentate gyrus and cortex (Perrenoud et al. 2022)

Tests 28 findings of Perrenoud et al. (2022), [doi:10.1371/journal.pone.0270981](https://doi.org/10.1371/journal.pone.0270981),
on Dryad [37pvmcvp1](https://doi.org/10.5061/dryad.37pvmcvp1), version id 184668. 19 are reproduced and 9 partially reproduced.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

| Claim | Outcome |
|---|---|
| histo-gad-fraction-hilus | reproduced |
| histo-neun-even-gad-subgranular | reproduced |
| histo-pv-fraction | partially reproduced |
| histo-som-deep-hilus | reproduced |
| histo-nos1-npy-fraction | reproduced |
| histo-rostrocaudal | partially reproduced |
| histo-vip-rare | reproduced |
| hilus-sample-composition | reproduced |
| hilus-51-gabaergic | reproduced |
| fig2abc-three-clusters | partially reproduced |
| fig2d-pca | reproduced |
| fig2e-scrambling | partially reproduced |
| fig2f-parameter-subsets | partially reproduced (rests on an assumption) |
| fig3a-cluster1-mossy-like | partially reproduced |
| figs6-cluster1-with-glutamatergic | reproduced |
| fig3a-cluster2-som-npy | partially reproduced |
| fig3a-cluster3-heterogeneous | reproduced |
| s1table-no-marker-association | reproduced |
| fig3e-correlational-structure | reproduced |
| cortex-sample-268 | reproduced |
| fig4ab-cortex-four-clusters | partially reproduced |
| figs8-rmp-csat-bias | reproduced |
| figs8-twelve-differences | reproduced |
| fig4c-projection | partially reproduced (rests on an assumption) |
| fig4d-pc1-misaligned | reproduced |
| pc1-variance-explained | reproduced |
| fig5-mahalanobis | reproduced |
| fig5bc-centroid-axis | reproduced |

## Files

- `reproduce_perrenoud_2022.ipynb`: the data check, one section per claim, and the summary. It runs in about two minutes.
- `hilus.py`: loads the two cell matrices and every histology table, and holds the clustering, permutation and resampling measures,
  rewritten from the paper's Matlab code (Zenodo 10.5281/zenodo.6723946).

The files are read in place from the folder where Dryad datasets are staged before a run (`docs/archives/dryad.md`).

## Checks made on the data

- The SHA-256 of each file is the one Dryad lists.
- Cm equals tau m over Rm in every cell of both matrices, so their units agree.
- The columns the code drops as RMP and Csat are RMP and Csat in both files.
- The slices used are those in the workbook's own sums; the further tables below the sums are left out.
- Every pair of slices, and every pair of cells, was compared for repeated values. Four slices and one pair of cells repeat.
- The count and density sheets were compared through the bin areas they imply. They disagree in 33 of 141 slices.

The findings about the data and the paper are in `attempts/perrenoud-2022-01.yaml`.
