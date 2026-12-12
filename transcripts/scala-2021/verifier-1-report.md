**Verifier report, round 1: Scala, Kobak et al. 2021 on DANDI:000008 and 000035**

The claims file has 48 claims. My outcomes: 31 reproduced, 4 partially reproduced, 2 not reproduced, 11 blocked.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| link-metadata-table | reproduced | Cell 18: all 1,328 cells match and agree on all 18 fields. |
| link-ephys-features | reproduced | Cell 40: 99.40% of cells agree on the 28 non-rheobase features (rule is ≥99%); 97.1% agree on rheobase. |
| cohort-cells-mice | reproduced | Cell 20: 1,328 cells (reading b) and 266 mice. The missing cell, 20190211_sample_10, is also absent from the paper's feature table. |
| cohort-ages | reproduced | Cell 22: median 75, IQR 64–100, range 35–245, the same under every quantile method. |
| cohort-genotypes | partially_reproduced | Cell 24: 9 of 10 lines match and the total is 266. The files have 26 wild-type mice plus 1 Scnn1a-Tg3-Cre mouse; the paper says 27 wild type. |
| stimulus-protocol | blocked (data_missing) | Each file holds one series with NaN sweep start times, so intervals and repeats can't be read (cells 15, 26). Steps can be tested: 89.0% conform, so even with intervals the claim could be at most partially reproduced. |
| soma-depth-count | reproduced | Cell 30: 1,283 cells have a depth, and the missing cell has one, so reading (b) applies. Depths come from the paper's table; the files' mislabelled field also gives 1,283. |
| ed4-example-cell | reproduced | Cell 42: all 23 values within tolerance; rheobase is stable across 5 seeds. |
| ephys-feature-count | reproduced | Cell 44: 1,320 cells have all 17 features; 1,219 of them have a t-type. |
| fig2-family-features | reproduced | Cell 46, reading (b): Pvalb has the highest median AP count, Sst the highest sag ratio and rebound. Under reading (a) ET has the highest sag ratio. |
| fig3d-families-ephys | reproduced | Cell 48: ET→IT is 0.49 and no other off-diagonal entry is ≥25%, under both handlings of excluded cells. |
| ed6-it-et-room-features | reproduced | Cell 50: the top four are sag ratio, input resistance, AP width and rebound, with both the extracted and the published features. |
| fig1a-ttype-coverage | partially_reproduced | Cell 32: 1,226 / 817 / 409 / **76 t-types**. The paper's table gives 1,227 / 77. The one missing cell is the only L6 CT Gpr139 cell. The criterion's allowance covers the cell counts but not the t-type count; the claims file lists this as an open question. |
| fig1b-depth-layers | partially_reproduced | Cell 34: 18 of 19 t-types agree (95%). L5 IT_4 (n=4) has median depth 0.767, which falls in L6. |
| l45-it1-boundary | reproduced | Cell 36: median 0.277, IQR 0.252–0.303; both readings hold. |
| lamp5-lhx6-deep | reproduced | Cell 38: median depth 0.807 and 100% in L5/L6, but n = 2. |
| fig4c-distance-correlation | not_reproduced | Cell 66: r = 0.510 (a) / 0.508 (b); the tolerance band is 0.54–0.66. 49 t-types and 187 pairs, against the paper's 50 and 200. See problem 1. |
| ed7-within-families | reproduced | Cell 68: 5 of 6 families have r > 0; all 17 features pass the half-of-families test. |
| fig4d-it-depth | reproduced | Cell 70: r = 0.698 across 8 t-types. |
| fig4a-vip-tau | blocked (methods_underspecified) | Cell 76: reading (a) gives ρ = −0.58 (p ≈ 1e-15); reading (b) gives ρ = −0.25 (p = 0.26). The readings disagree. |
| fig4b-sst-rebound | reproduced | Cell 72: r = 0.329, p = 0.027, using 10 of 11 t-types (problem 1). |
| fig4e-pvalb-axon-shape | blocked (data_missing) | No morphology in the dandiset, and the paper gives no measure. |
| fig3d-morph-combined | reproduced | Cell 62: inhibitory separability is lower for morphology (0.737) than ephys (0.844–0.849); combined is highest (0.873–0.876). Holds for 16 and 17 PCs and both handlings. |
| fig5a-ttypes-between-families | reproduced | Cell 52: 80% of t-types have ≤25% wrong. Sst Pvalb Calb2 → Pvalb 0.385; Lamp5 Egln3_1 → Vip+Sst 0.9; Vip Mybpc1_3 → Sst 0.375; pooled Vip Mybpc1 → Sst 0.254. Both handlings agree. |
| fig5b-ttype-variability | reproduced | Cell 54 (n_init=10, random_state 42): 17 of 35 t-types above the band (top 0.460). Pvalb Vipr2_2 at 0.449 is not above; Vip Mybpc1_2 at 0.692 is. The margin is thin (problem 2). |
| ed8-leiden-entropy | not_reproduced | Cell 56: ρ = 0.189, one-sided p = 0.138; p is 0.11–0.20 under the other four seed offsets. |
| fig5c-vip-mybpc1-rebound | blocked (methods_underspecified) | Cell 78: reading (a) holds (ρ = 0.356, p = 0.019); reading (b) does not (ρ = 0.067). |
| fig5d-sst-pvalb-calb2-firing | blocked (methods_underspecified) | Cell 80: reading (a) is positive (0.363). Reading (b) has p = 0.0498, but the Clopper-Pearson upper bound is 0.0512, so (b) fails. Seed-dependent (problem 4). |
| rnaseq-depth | reproduced | Cell 88: median exonic counts 1.28M, intronic 0.69M, mean detected genes 9,097 (from the paper's count tables). |
| ttype-qc-counts | reproduced | Cell 92: 78 / 14 / 5 / 1,232; QC pass/fail matches the paper's table for all 1,329 cells. |
| ed2-smartseq-similarity | blocked (data_missing) | Not run; the seven reference data sets were not loaded. |
| morph-reconstructions | blocked (data_missing) | Cell 90: the Brain Image Library timed out. The mini-atlas morphology table has 646 rows (cell 62), which supports the 646 count but was not used for the claim. |
| fig2-rrr | reproduced | Cell 84 (Methods' four log transforms): λ=0.5 gives R² 0.371, correlations 0.898/0.716/0.651, 24 genes; λ=0.45 gives 0.380/0.901/0.73/0.661. Stable across seeds. |
| ed5-rrr-ion-channels | reproduced | Cell 86: R² 0.339, correlations 0.866/0.699/0.569, 25 genes. |
| hold-time-yield | reproduced | Cell 60: Spearman −0.0123. |
| sst-pvalb-calb2-intermediate | reproduced | Cell 58: (a) 0.385 classed Pvalb and 0.577 Sst; (b) distances 1.11 and 1.13, both below 1.82. |
| chandelier-pvalb-vipr2 | blocked (data_missing) | Morphology only; the dandiset holds none. |
| fig3b-morph-depth | blocked (methods_underspecified) | The paper gives no measure. The mini-atlas morphology tables were loaded but not used for this claim. |
| ed5-rrr-morphology | blocked (methods_underspecified) | The paper gives no measure; not run. |
| l5-pvalb-martinotti-morphotypes | blocked (data_missing) | Morphology only. |
| link-cells | reproduced | 000035 cell 8: 185 of 185 match, with 100% agreement on t-type, layer and depth. |
| link-features | reproduced | 000035 cell 10: Spearman ρ ≥ 0.977 for all 17 features. |
| ed6-cohort | reproduced | 000035 cell 12: all counts exact; 185 cells with features, within the tolerance of 184. |
| ed6-stimulus-protocol | partially_reproduced | 000035 cell 14: 174 of 185 cells conform (94.1%); the rule needs 100% for reproduced and 90% for partial. |
| ed6-it-et-overlap | reproduced | 000035 cell 16: (a) ET→IT 0.75; (b) 0.33 and 0.50 in the two planes. |
| ed6-it-et-ap-threshold | reproduced | 000035 cell 18: p = 3.5e-4, rank 3. |
| ed6-sst-temperature | reproduced | 000035 cell 20: AP width and AP amplitude have the largest shifts; all six Spearman ρ > 0, median 0.929. |
| ed6-sst-transcriptomic-distance | reproduced | 000035 cell 22: r = 0.672, p = 9e-5, using 8 of 9 t-types (problem 1). |

### B. Problems

1. **[affects a conclusion]** In `mean_rna` (cells 64 and 66) and 000035 cell 22, Sst Pvalb Calb2 has 0 cells in the 10x reference subset, so it is dropped from every transcriptomic-distance analysis (fig4c, fig4b, ed7, ed6-sst-transcriptomic-distance).
   - With it dropped, fig4c has 49 t-types and 187 within-family pairs. Adding it back would add exactly 13 Sst pairs, giving 200, which is the paper's count; the claims file also says the code prints 50 t-types.
   - So the paper very likely had a reference profile for this type, and the notebook's handling of the reference (names or indices) drops it.
   - This t-type sits between Sst and Pvalb in both transcriptome and electrophysiology, so its 13 pairs could move r, which is now 0.51 against a lower bound of 0.54.
   - The notebook never checks the cluster size or whether the name appears under another label.
2. **[does not affect a conclusion]** fig5b (cell 54) depends on fixed settings. Under random_state 42 with n_init=10 it is reproduced, but:
   - Pvalb Vipr2_2 (0.449) is only just below the band top (0.460).
   - With seed claim+2000 the band top is 0.439, so Pvalb Vipr2_2 would be above it.
   - With n_init="auto", only 23% of t-types are above the band, which fails "many".

   The criterion fixes these settings, so the outcome stands, but it is fragile.
3. **[does not affect a conclusion]** In fig2-family-features reading (b) (cell 46, `grp5`), the 13 Sncg cells are pooled into the "excitatory" group instead of being left out. The medians barely move.
4. **[affects a conclusion]** fig5d (cell 80, `perm_p`): the outcome depends on the seed. Across five seeds, reading (b) gives p from 0.0477 to 0.0506. With seed +1000 the bound falls below 0.05, both readings hold, and the claim would be reproduced. With the claim seed it is blocked. The exact p over all 10.4M subsets is computable and would settle it, but the criterion only allows exact enumeration up to 1M subsets.
5. **[does not affect a conclusion]** fig1a: 76 instead of 77 t-types comes only from the one cell missing from the dandiset. The criterion doesn't say what follows (open question in the claims file); I scored it partial.
6. **[does not affect a conclusion]** Stimulus check (cell 26): 11% of files start at −100 pA and go to 1,480 pA over 80 sweeps. A possible +100 pA offset in the stored stimulus was never examined. Either way, the steps alone cap stimulus-protocol at partial.
7. **[does not affect a conclusion]** fig2-rrr and ed5 (cells 82–86):
   - Gene selection and standardization use all 1,219 cells before cross-validation, so test folds leak into the preprocessing. This is what the paper's code does.
   - glmnet is replaced by scikit-learn (`_glmnet_shim`). The objectives are equivalent, and the gene counts it selects (24–25) match the paper's.
8. **[does not affect a conclusion]** ed8 (`leiden_entropies`) reseeds numpy inside the t-type loop. Whether this matches the code's loop order was not shown, but all five seed offsets give p > 0.1.
9. **[does not affect a conclusion]** fig3d-morph-combined compares separability over different cell sets: 1,219 cells for ephys, 635 for morphology, 628 combined. The margins are large.
10. **[does not affect a conclusion]** Normalized depth from the table (µm/µm) and from the files' 4x fields differs by more than 0.01 in 322 cells, up to 0.443 (cell 28). fig1b, l45-it1-boundary and fig4d give the same outcomes under both sources.

Synthetic tests of `code_family`, `knn_predict` tie-breaking (the "low quality" label sorts last), `ephys_representation` (PC1 s.d. = 1) and `confusion` all behaved as the criteria specify.

I also queried the archive's API directly. Both dandisets hold only `*_icephys.nwb` files (1,328 and 185), with no morphology. The asset metadata has no sweep timing, which confirms the stimulus-protocol and morphology claims are blocked.

### C. What I could not check, and the output that would have let me

- **The 10x reference (problem 1):** per-cluster cell counts for each group, with Sst Pvalb Calb2 printed explicitly, and fig4c rerun with that type included if its cells sit under another label.
- **fig5d:** the exact p over all 10.4M subsets.
- **ed8 and fig5b:** the paper's code snippets for the Leiden loop order and the KMeans call, printed beside the notebook's versions.
- **The glmnet shim:** a direct comparison against glmnet on a small problem.
- **morph-reconstructions:** inhibitory and excitatory counts, and the t-type count, among the 646 rows of the mini-atlas morphology table.
- **The −100 pA files:** the raw stimulus trace and its baseline for one of them.
- **ed2-smartseq-similarity:** whether the Zenodo archive holds the seven reference data sets (a listing of the zip).
