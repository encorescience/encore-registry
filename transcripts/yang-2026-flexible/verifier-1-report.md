**A. Outcomes** (30 claims in the claims file. The notebook tests 29 and treats 1 as blocked.)

| Claim | Outcome | Reason |
|---|---|---|
| join-link | partially_reproduced | All 4,430 join rows match a file, and the 4,427 processed rows agree on session, subject and genotype. Ramp and brief-pulse membership agree 1.000, but long-pulse agrees only 0.9813, below the 99% the criterion requires (cell 23). |
| cohort-label-join | reproduced | Counts are 4430 / 4266 / 4263 / 3988 / 4266, all within tolerance (cell 25). Long-pulse is 80 above the paper because of the 83 extra cells. |
| table1-phenotype-spaces | reproduced | Long-pulse has 4424 cells, 42 features and k80 = 10, against 11 ± 1.1, so it is inside the tolerance. Ramp (4138, 20, 3) and brief-pulse (4422, 21, 5) match. The overlaps (4135 / 4419 / 4134 / 4131) are all within tolerance, and the paper's 30% rule gives the code's feature lists (cell 19). The k80 of 10 rather than 11 is a real difference: it persists on the join's own 4,341 cells. |
| pc1-long-pulse-loadings | reproduced | The top four loadings are the current features (about −0.300 each), then ri and input_resistance (0.259). This holds under both readings (cell 27). |
| fig1b-distance-correlation | reproduced | Rho is 0.438 / 0.380 / 0.347, all within tolerance, each with p = 0.0099, and the order holds under all five seeds (cell 30). |
| fig1-fixed-five-pcs-ordering | reproduced | With five PCs rho is 0.438 > 0.385 > 0.339, and the order holds under all five seeds (cell 32). |
| fig1c-knn-jaccard | reproduced | Mean Jaccard is 0.0231 / 0.0231 / 0.0185. Chance is 0.00194 / 0.00182 / 0.00194, each within 0.0002 of 0.002 (cell 34). |
| knn-scale-sweep | reproduced | At k = 600 the values are 0.1324 / 0.1003 / 0.1075. They rise at every step of the k grid (cell 35). |
| split-half-reliability | partially_reproduced | The within-regime values pass: mean 0.1163, adjusted 0.1135, chance 0.00283. Within-regime exceeds every cross-regime pair. Two same-pool cross-regime values are out of tolerance: long–brief 0.0269 against 0.024 ± 0.0024, and ramp–brief 0.0222 against 0.020 ± 0.002. Split cells number 3,254 against 3,598, and random splits 16 against 358 (cell 37). |
| fig2c-eta2-ttype-over-cre | reproduced | Under reading (a), t-type against Cre is 0.342/0.216, 0.393/0.267 and 0.149/0.109, all within tolerance, and t-type exceeds Cre in every regime (cell 41). |
| table2-alignment-ttype | partially_reproduced | A_t is 0.0352 / 0.0278 / 0.0137 against 0.021 / 0.025 / 0.021, all out of tolerance, but every p is 0.0099. The spread over the five seeds (long-pulse 0.026–0.035, brief-pulse 0.014–0.025) is wider than the 10% tolerance (cell 43). |
| ttype-beyond-cre | partially_reproduced | Residual A_t is 0.0033 / 0.0064 / 0.0103 against 0.011 / 0.010 / 0.004, all out of tolerance, with every p = 0.0099. Residual eta² (0.116 / 0.120 / 0.040) is above its shuffle-null mean, so structure is detectable under reading (b) (cell 45). |
| fig2d-knn-type-enrichment | reproduced | Enrichment is 6.43 / 3.44 / 2.64, all within tolerance, and the order holds (cell 47). |
| fig2ab-ttype-structure-within-cre | reproduced | For Sst-IRES-Cre in long-pulse, within-Cre A_t is 0.038 (p = 0.0099) and eta² is 0.230 against a null mean of 0.030. This also holds with every Sst genotype pooled (cell 49). |
| fig3a-type-map-concordance | reproduced | There are 57 types. Rho is 0.671 / 0.609 / 0.446, each with p = 0.000999, and the order holds (cell 53). |
| shared-map-model-call | reproduced | The minimum is 0.446 and the range 0.225, inside the rule (cell 55). |
| subclass-map-concordance | reproduced | Under reading (a), with 6 subclasses: 0.946 / 0.579 / 0.621 (cell 57). |
| equal-n-centroid-robustness | reproduced | Means are 0.575 / 0.461 / 0.316, each below its full-sample value. The null comparison holds under both readings (cell 59). |
| within-regime-type-map-reliability | reproduced | Split-half values are 0.877 / 0.851 / 0.796, all above the reference of 0.575 (cell 61). |
| fig3b-pair-tags | reproduced | Counts are 632 stable, 801 intermediate and 163 selective, all within tolerance (cell 63). |
| pair-tag-threshold-sensitivity | reproduced | The selective fraction is below both other fractions at every cutoff of both grids (cell 64). |
| type-level-exceeds-cell-level | reproduced | Type-level concordance exceeds the cell-cell correlation for all three regime pairs (cell 66). |
| fig4ab-rna-tracks-shared-map | partially_reproduced | Rho with mean S is 0.506 and passes, with p = 0.001 under readings (a) to (c). Rho with rank range is 0.095 against 0.083 ± 0.0083: out of tolerance, though "near" by the claims file's 0.03 rule. The criterion requires both values within tolerance (cell 70). |
| fig4-alternative-panels | reproduced | Correlations with mean S are 0.547 and 0.519, both within tolerance with p = 0.020, and the asymmetry rule holds for both panels. The rank-range values are outside their tolerances: HVG500 0.117 against 0.105 ± 0.0105, and curated 0.022 against 0.011 ± 0.0011 ("near"). The criterion's rule for "reproduced" does not include them, though its partial clause ("some value") is ambiguous (cell 72). |
| fig4c-joint-excitability-modules | reproduced | Rho with mean S is 0.318 (p = 0.020); rho with rank range is −0.023 (p = 0.41, not significant) (cell 75). |
| fig4c-kv3-strongest | reproduced | Kv3 has 0.411 and is the largest under both readings (cell 76). |
| fig4c-no-module-tracks-rank-range | reproduced | The largest is Cav at 0.051, within 0.053 ± 0.0053 (cell 77). |
| pvalb-marker-control | reproduced | The Pvalb marker has 0.547, above the best excitability module (0.411) (cell 78). |
| mobility-distribution | reproduced | Over 4,131 cells (within tolerance of 4,049), mean mobility is 0.588 and SD 0.110 (cell 80). |
| wgcna-mobility-within-type | blocked (other) | The data are present: the NeMO counts are loaded in cell 68 and mobility is computed in cell 80. Only R and WGCNA 1.74 are missing from the environment. The notebook's reason code `not_runnable` is not one of the allowed codes. |

**B. Problems**

1. [does not affect a conclusion] `extract_cell` / cell 7 and cell 19: the author adds a filter, not in the criterion, that drops sweeps whose stimulus has no offset (`usable_window=True`). It removes 8,849 long-square sweeps in 1,958 cells. The Methods sentence "only sweeps with a usable stimulus window contributed features" supports it, so it is a reasonable assumption. However, the literal reading (`usable_window=False`) was never run. The figure of 2,468 cells in cell 21 is an inference ("if such cells fail"), not a measurement.
2. [affects a conclusion: join-link] Cell 19 and cell 23: the 83 long-pulse cells that the join excludes are not explained, and only 4 of them have a stopped sweep. This gap is what puts membership at 0.9813, below 99%. Long-pulse k80 also comes out as 10, not 11, even on the join's own cells. That points to differences in feature values, such as the IPFX version or the reader. The criterion asked for the Allen-pipeline IPFX version as a variant; it was not run, and the IPFX version used is never printed.
3. [does not affect a conclusion] `_fast_data_class`: the docstring says the replacement reader gives "the same features as the pynwb path (checked in the notebook on a sample of files)". No such check is in the notebook.
4. [does not affect a conclusion] Cell 14 and cell 15: the markdown says the four sub-636828314 files fail "in IPFX's reader". The message "2 series for sweep 1" is raised by the helper's own `FastMIESNWBData._get_series`, and the rerun still uses `fast=True`. These files have no join row, so there is no effect on any claim.
5. [does not affect a conclusion] `extract_cell`: an IndexError from one missing regime aborts the whole cell. Three join cells are lost from every regime (sub-740369840 ×2, sub-740370149), and join-link's metadata agreement is unchecked for them.
6. [affects a conclusion: table2-alignment-ttype, ttype-beyond-cre] `align_labels`: the code's ordinal-rank Spearman makes A_t depend on pair sampling and on how argsort orders tied 0/1 values. I confirmed on synthetic data that ties are not kept in input order, so the value depends on the numpy sort implementation. The five-seed spread is far wider than the 10% tolerances. This does not change the outcome, but the misses are not evidence of a different effect.
7. [does not affect a conclusion] Cell 45: the "variant, all t-typed cells" is identical data to the main reading, because every t-typed cell has a Cre line (cell 39). Only the seed differs, yet the long-pulse value goes from 0.0033 to 0.0167. It is mislabeled as a variant, and it shows that the residual A_t cannot be resolved at the stated tolerance.
8. [affects a conclusion: split-half-reliability] `_split_half` / `_candidate_splits`: the paper's random-split count is 358 and this run's is 16. That difference of 342 accounts for almost all of the cell shortfall (3,598 − 3,254 = 344), which points to the random-split step. It was not investigated, and it likely changes the same-pool cross-regime values that fail tolerance.
9. [does not affect a conclusion] Cells 11 to 13: two files have byte-identical recordings but different subjects and genotypes (Vip-IRES-Cre and Ndnf-IRES2-dgCre). This is a data-integrity finding, but both files are still used, and their labels conflict.
10. [does not affect a conclusion] Cell 81: the blocked reason `not_runnable` is not an allowed code; it should be `other`. The cell counts in the claim (3,906 and 3,902) could have been computed in Python from mobility, SID and TT.

Checked and found correct: `pairs_unique` matches the full upper triangle exactly for small n and gives 80,000 unique pairs at n = 4,135. `knn` excludes self, Jaccard of a set with itself is 1, `eta2` of perfectly separated groups is 1, and `fit_pca` gives a sensible k80. The concordance null permutes all t-typed cells, the split halves are projected with full-cell parameters, there is no train/test leakage, and the pair-tag rule matches the criterion.

**C. Could not check**

- Whether the fast reader's features equal those of IPFX's own pynwb reader. A side-by-side on a sample of files, plus a print of the IPFX and numpy versions, would settle it.
- What sets the 83 extra long-pulse cells apart, and whether k80 = 11 comes back with another IPFX version. Needed: their per-regime extraction state and missing-feature counts, and the long-pulse space under the Allen-pipeline IPFX version.
- The literal sweep filter. Needed: the long-pulse cell count and k80 from an actual run with `usable_window=False`.
- Why random splits succeed so rarely. Needed: the failure reasons of the cells that fail every candidate split.
- Whether k80 = 10 instead of 11 moves the long-pulse values. Needed: A_t, eta² and enrichment recomputed with 11 PCs.
- The WGCNA outcomes. Needed: an R run, or at least the 3,906 and 3,902 cell counts.
