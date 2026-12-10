**A. Outcomes** (19 claims in the claims file)

| Claim | Outcome | Reason |
|---|---|---|
| su-neuron-count | reproduced | 43 experiments and 638 units (main cell 10), both exact. |
| su-bonferroni-experiments | partially_reproduced | No reading has all three values in tolerance. W-a/L-a/S-a: z_obs 13 (out), mean 5.13 and MAP 0.119 (in). W-a/L-b/S-a: z_obs 16 (in), mean 5.92 and MAP 0.1377 (out, limit 0.1364). Binomial p < 0.05 in every reading, from 4.9e-10 to 1.1e-3 (cell 14). Against the paper's chance level of 0.124: S-a gives 0.119 and 0.138, S-b gives 0.049 and 0.055. W-b gives 42 of 43 (wb cell 11). |
| su-significant-neurons | partially_reproduced | Under W-a the neuron count is in tolerance (20 for L-a, 21 for L-b). The time fraction is out under every reading: 0.060, 0.074, 0.083 and 0.536 against 0.10 ± 0.01 (wb cell 9). |
| fig2ab-example-correlations | reproduced | Under W-a/L-a, 10 significant neurons fall within 0.53 ± 0.053 and 2 within 0.42 ± 0.042 (wb cell 10). |
| lfp-band-order-link | reproduced | All 43 files equal the repository CSVs, largest difference 4.4e-16 (lfp cell 4). |
| lfp-delta-exceeds-chance | not_reproduced | Recorded counts are 9 (L-a) and 10 (L-b) against 16. p = 0.091 and 0.037, both above 0.05/7. The other seeds give 8 to 9 and p ≥ 0.0375. Surrogate mean (5.5) and MAP (0.128 against the paper's 0.1384) are in tolerance (lfp cell 11). |
| lfp-theta-not-above-chance | reproduced | p = 0.62 and 0.23, not below 0.05/7. Recorded counts 4 and 6 against 8. MAP 0.098 against the paper's 0.110. |
| lfp-alpha-not-above-chance | reproduced | p = 0.59 and 0.58. Counts 4 against 7. MAP 0.094 against 0.0988. |
| lfp-beta-not-above-chance | reproduced | p = 0.33 and 0.32. Counts 5 against 4. MAP 0.089 against 0.102. |
| lfp-gamma1-not-above-chance | reproduced | p = 0.78 and 0.92. Counts 3 and 2 against 6. MAP 0.093 against 0.108. |
| lfp-gamma2-not-above-chance | reproduced | p = 0.40 and 0.39. Counts 4, same as the paper. MAP 0.075 against 0.0756. |
| lfp-gamma3-not-above-chance | reproduced | p = 0.94 and 0.99. Counts 2 and 1 against 7. MAP 0.102 against 0.109. |
| fig1b-surrogates-correlate-every-band | reproduced | Every band has between 317 and 550 significant surrogate experiments over 100 × 43 (lfp cell 18). |
| fig1c-delta-surrogate-histogram | reproduced | Exactly 0.18 of iterations have 5, inside the tolerance of 0.179 to 0.261 by a margin of 0.001. B(43, MAP) gives 0.182 at 5 (lfp cell 19). With 25 iterations, the other seeds range from 0.04 to 0.24. |
| figs4-no-total-synchronization | reproduced | p > 0.05 in every reading: 0.098 to 0.44 on the W-a sets, 0.073 to 0.92 on W-b, and the same across the four other seeds (main cell 18, wb cell 13). |
| fig3-bulk-activity-does-not-track-po2 | reproduced | Mean single-unit activity is not significant in all 3 candidates under (a) with L-b (exp 7, 1, 12). Under (b) it is not significant in 8 of 13 (L-a) and 11 of 16 (L-b) experiments. MUA was not tested because the dandiset has none. |
| fig4-mua-model-synchrony-needed | not_reproduced | Thresholds are 0.233 (positive) and 0.444 (mixed) against 0.30 ± 0.03 and 0.50 ± 0.05. This holds for every experiment, window and seed (mua cell 4). |
| fig5i-participating-clusters-predict-po2 | reproduced | W-a/L-a/P-a: the participating cluster is higher in 11 of 13 experiments, p = 0.015. L-b/P-a gives p = 0.048. The paper reports p < 0.0009. |
| fig5-example-clusters-fit-better | reproduced | Under L-b, readings (a) and (c) hold for exp 7 and for both Figure 3G candidates (exp 1, 12). Reading (b) fails for the 3G candidates (main cell 21). |

**B. Problems**

1. [affects a conclusion] lfp cell 5, `recorded_lfp_experiment`. The recorded LFP counts are below the paper's in 5 of 7 bands: delta 9/10 against 16, gamma3 2/1 against 7, gamma1 3/2 against 6, theta and alpha 4 against 8 and 7. The surrogate means agree with Table 1 in every band, and the input data equal the code's CSVs exactly, so the gap comes from the recorded analysis. The notebook neither explains nor examines it. The delta outcome rests on this. It also means the six absence claims pass partly because the pipeline finds fewer recorded correlations than the paper did, so their reproduced outcome is weak evidence.
2. [does not affect a conclusion] wb notebook. The W-b surrogate experiments were not run, although the claims file makes W-b the main reading for the prevalence test. Because W-b gives 42 of 43 recorded experiments, the most it could reach is partial, so the outcome stands. The 42 of 43 comes from Bonferroni correction over units only, with no correction over the 960 windows. That is the reading as written, and it shows W-b cannot be what the paper did.
3. [does not affect a conclusion] main cell 14 and cell 17. The recorded single-unit count depends on the surrogate seed: L-b gives 13 to 17 across seeds and L-a gives 12 to 14. Whether z_obs lands in tolerance depends on the seed. The extra-seed surrogate runs were cut to 10 iterations, which is too few to judge the surrogate mean or MAP against ±0.5 and ±0.0124.
4. [does not affect a conclusion] `su_surrogate_experiment`. The p-value null is built from the window after Cholesky synchronization, where the code builds it from the window before. The notebook states and justifies this from the Methods, but the code's version was not run as a variant.
5. [does not affect a conclusion] main cell 3. The single-unit files contain series with no `starting_time`/`rate` (the printed rate set is [2.0, nan]), and the per-file `set.pop()` hides which ones. Their timestamps are never compared with the 2 Hz grid. Equal lengths of 1200 make misalignment unlikely.
6. [does not affect a conclusion] main cell 20 and wb cell 14 (fig5i). With PI > 0.15 the participating cluster usually has more units than the non-participating one, and in-sample Lasso R rises with the number of regressors. At P-b the direction reverses: p = 0.0495 on the W-a set and 0.0019 on W-b. The claim passes on the criterion, but the result is fragile and the cluster size is confounded with R.
7. [does not affect a conclusion] mua notebook. I checked the implementation analytically: with 21 of 90 units synchronized and U[0,1] weights, the expected correlation is about 0.605, which matches the 0.233 threshold. The miss therefore comes from the model reading (where the reference unit sits, the weights), not from a bug. The claims file fixes one reading for the positive case, so the outcome stands under the criterion.
8. [does not affect a conclusion] Claims file and notebook cell 0. The claims header says the supplement is not under `paper/`, but `paper/...supplement-1.docx` is there. I read it: its Figure S4 legend gives no statistics, so nothing changes. Notebook cell 0 says the claims were written from the supplement, which contradicts the claims header.
9. [does not affect a conclusion] `sync_index` and `participation`. `np.cov` (ddof 1) applied to population-z-scored data inflates λ1 by 240/239, so SI can slightly exceed 1 (my synthetic test gave 1.0056 for identical units). The effect is negligible.

Helper checks on synthetic inputs all passed:
- `aaft` preserves the values and approximately preserves the autocorrelation.
- `lagged_corr` recovers a 3-sample lead with the unit leading PO2.
- `lasso_batch` matches sklearn `Lasso` (coefficient difference under 1e-12, identical R²) at alpha 0.05 and 0.1.
- `cholesky_sync` imposes the target correlation exactly.
- `map_estimate` and `binomial_p` reproduce 0.1395 and 1.23e-4.
- The surrogate p-value has a false-positive rate of 0.03 at 0.05 on independent smoothed noise.

No claim is treated as blocked. For the untested MUA part of fig3, the archive confirms there is no MUA: 86 assets, 43 in PO2_SU_NWB and 43 in PO2_LFP_NWB, and the single-unit asset of exp 7 is 378 KB, described as "PO2 and single-unit time series".

**C. Not checked, and the output that would have allowed it**

- The cause of the low recorded LFP counts (B1). Per-experiment, per-band recorded p-values and best windows, compared with the repository's own per-experiment outputs if its CSVs or the "Output_Bootstrap_Data_fin" results list Bonferroni-correlated experiments per band, would show where the analyses diverge.
- Which series in the single-unit files lack `rate`, and whether their timestamps fall on the shared 2 Hz grid (B5). A per-series printout of `has_timestamps` and the first and last timestamps would settle it.
- The SU surrogate mean and MAP for the code's pre-synchronization null (B4), and W-b surrogate counts (B2). Neither changes an outcome, but both are readings left unrun.
- Whether K-b's surrogate covariance after smoothing matches the code (covariance or correlation coefficient). The code is not available to me. A printout of the K-b null λ1 mean beside K-a's would show its effect.
