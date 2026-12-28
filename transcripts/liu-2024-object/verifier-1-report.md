**Verifier report, round 1: Liu, Ayzenberg & Lourenco (2024), OSF:q4yce**

The claims file has 24 claims. The notebook tests 21 and treats 3 as blocked.

### A. Outcomes

| claim id | my outcome | reason |
|---|---|---|
| fig2-humans-underestimate | reproduced | Cell 23: under all four PSE readings and both units, the mean is negative with p < 0.001 for both groups (adults −4.18, p 2e-17; children −7.34, p 1e-12). |
| fig2-adults-more-accurate-than-children | reproduced | Cell 25: Welch test, adults 5.93 vs children 11.82, p 2e-12. Adults are closer to the ground truth in 4 of 4 experiments under every reading. |
| fig2-models-closer-and-above | not_reproduced | Cell 30: with the deposited per-object PSEs (unit a), no model is above the ground truth at p < 0.001. With the resample PSEs (unit b), only Centroid and ResNet50 are both above and closer than humans. Base and T/B are farther from the ground truth than humans (11.3 and 12.5 vs 8.8). That is 2 of 5 models, below the 3 needed for partial. |
| fig3b-exp1a-linear-trend | partially_reproduced | Cell 32: all trends are negative with p < 0.001. Under the claims' contrast readings no combination puts both coefficients within tolerance (adults −28.09 vs −31.40). However, paper b / orthonormal b = 1.118 = √5/2 in both age groups, so the data match the paper up to a contrast scale that neither reading names (problem 3). |
| fig3b-exp1b-linear-trend | partially_reproduced | Same pattern. The ratio is 1.411 and 1.414 (√2), and no coefficient is within tolerance under the named scales. |
| fig3b-exp2a-no-object-difference | reproduced | Cell 34: the smallest p over all parts, readings and seeds is 0.079. Adults' contrast is t −1.04, p_bonf 0.611; the type III object effect is F 0.83, p 0.367. Both are exactly the paper's values. |
| fig3b-exp2b-object-by-age | reproduced | Cell 36: every part holds under every reading with the type III object test (F 4.581, p 0.039, which is the paper's). Adults 3.80 (t 4.07); children −1.13 (t −1.37, p_bonf 0.357). With pingouin's weighted test the object p is 0.08–0.13 (problem 6). |
| sfig1-adults-more-accurate | reproduced | Cell 38: adults are more accurate at p < 0.001 in 4 of 4 experiments under both readings. The eta squared values are within 10% (2B: 0.486 vs 0.54, at the edge). |
| si-exp1a-age-interaction | reproduced | Cell 40, aspect-ratio reading (a): interaction p 4e-5, np2 0.245; object `one` −11.99, t −2.85, p 0.007. No other object differs, under all readings and both corrections. |
| si-exp1b-no-age-effect | reproduced | Cell 42: object p < 1e-11; age p ≥ 0.65; interaction p_GG ≥ 0.059 under all readings. With logit point PSEs, F 72.68, np2 0.694 and p .686 / .059 equal the paper's. |
| si-exp2b-children-lower-both | reproduced | Cell 44: −9.72 and −4.79 (t −4.66, −2.99), both p_bonf < 0.05 and within tolerance under every reading. |
| si-children-age-no-difference | blocked (data_missing), not fully demonstrated | No ages in the raw trial table. The evidence for the PSE tables is a column list printed after a column selection (problem 1), and the knitted .html outputs were not inspected (problem 2). |
| si-adults-no-order-effect | blocked (data_missing), not fully demonstrated | Same evidence gap as the previous claim. `participant_recode` is unexplained. |
| exp2a-height-check | blocked (data_missing) | The archive listing (304 files: 281 stimulus images, 4 videos, 9 CSVs, scripts, html, 1 pdf) has no height-check file. The raw 2A data hold only cone/cyl trials (cell 15). Results could only sit in Exp.2A.html, which was not read. |
| fig3c-exp1a-model-trends | not_reproduced | Cell 47: the retrained Base trend is negative and significant (b −1.13, p 5e-21) where the paper reports +0.19, p 0.092. T/B is −2.07 / −2.59 vs −4.22 ± 0.42, so the signs-and-significance condition fails. The deposited per-object PSEs give b within tolerance for the other four models and Base +0.39 (problem 4). |
| fig3c-exp1b-model-trends | partially_reproduced | Signs match, all p < 0.001, under both units. T/B (2.68 / 2.77 vs 2.18 ± 0.22) is out of tolerance under both units; ResNet is out under unit (a). The deposited PSEs put all five within tolerance, but they carry no p-value. |
| fig3c-exp2a-models | partially_reproduced | Cell 49: Centroid has the smallest difference and is not significant; the other four are significant. ResNet is out of tolerance on every source (deposited 10.1, retrained 6.4 / 10.39 vs 8.40 ± 0.84). |
| fig3c-exp2b-models | partially_reproduced | Retrained PSEs: all 5 signs match, only Centroid is within tolerance. The deposited PSEs give wrong signs for Height (0.00) and T/B (−0.52), so on the dataset's own outputs this would be not_reproduced (problem 5). |
| geometric-regression | reproduced | Cell 51, pooled, all images: R² 0.879 / 0.832. Centroid 0.525 / 0.253 and Height 0.268 / 0.211 are within tolerance with p < 0.05. Base and T/B have p ≥ 0.08. Centroid has the largest unique variance in both groups. |
| fig4ab-vpa-centroid-height | reproduced (fragile) | Cell 53: shared share 92.97% / 94.0%. The difference as a share of total variance is 3.76% / 1.08%, within tolerance. Under permutation (a), adults p 0.001; children p 0.056 on the claim's seed but 0.040–0.060 over the five seeds. Permutation (b) fails for adults (p ≈ 0.15). |
| resnet-regression-vpa | reproduced (only with the `fall` column) | Cell 55: R² 0.79 / 0.68, b 0.79 / 0.62, three-way shared share 83.3% / 81.8%, all pairwise p ≥ 0.149. Without the label column R² is 0.22 (problem 8). |
| fig5-resnet-geometry-correlation | reproduced | Cell 57: all four coefficients differ from zero at p ≈ 0, Centroid is the largest, and Tukey and Bonferroni p ≈ 0 under every seed and reading. The 15 components are taken from the file, not recomputed. F is 2523 / 7989 vs 364.80. |
| si-rt-no-simulation-effect | partially_reproduced | Cell 59: the all-trial effect is absent under every unit (p 0.18–0.87), and unit (b) means 2.22 / 2.27 are within tolerance. The correct-trial effect never reaches p < 0.001 (0.011–0.15). |
| si-rt-proportion-of-falling | not_reproduced | Cell 61: the all-trial absence and the positive low-range slope hold. The high-range slope is negative and significant under all four readings (p ≤ 0.001), and the correct-trial low/high difference is absent (p ≥ 0.47). |

### B. Problems

1. **[affects a conclusion]** Cell 15 and `load_deposited_pse`: the "Columns of the PSE tables" line prints columns after the function has kept only 9 of them, so `Exp_2Conds_full.csv`'s other columns (at least `condition` and `age_group`, possibly more) are never shown. `participant_recode` is not explained. The blocked status of the age and order claims is therefore not demonstrated for these files.
2. **[affects a conclusion]** The archive holds `Analytical_script_Exp1.html`, `Exp.2A.html`, `Exp.2B.html` (Feb 2023, about 625 KB each) and `commonality_analysis_OSF.html` (1.6 MB). They are the paper's knitted analyses, separate from the 1 KB .Rmd files the notebook read. The notebook never mentions them. They could settle:
   - the contrast scale of the trend analyses (fig3b, fig3c);
   - the permutation scheme (fig4ab, resnet-regression-vpa);
   - possibly the height-check, order and age analyses.
3. **[affects a conclusion]** Cell 32: the constant ratios (1.1179–1.1183 at four levels, 1.4107–1.4139 at three) show the paper used a contrast scale that neither claims reading covers. The criterion's tolerance is applied on the wrong scale. The notebook prints the ratio but does not evaluate the criterion under that scale. This is a gap in the claims file, which I report rather than correct.
4. **[affects a conclusion]** Cell 47 and `retrain_geometric`: the model-trend p-values come from 3000–4000 resample PSEs, so any non-zero b is significant. Under the claims' readings, the paper's Base p = 0.092 cannot be reached. The retrained per-object PSEs also differ from the deposited ones by about 1–2°, which flips the near-zero Base trend and halves T/B in 1A. The deposited per-object PSEs (`b_deposited`) match the paper's coefficients.
5. **[affects a conclusion]** Cell 49: tolerances are checked only on the deposited differences, not on the retrained resample-mean differences. In 2A those put Base, Centroid, Height and T/B within tolerance. For 2B the notebook does not say whether the deposited or the retrained model outputs govern, and the two give different sign patterns.
6. **[affects a conclusion]** Cell 36, `within_main_type3` vs `mixed_anova_2x`: the 2B object effect passes only with unweighted (type III) means. This is the author's addition, not a claims reading. It is justified, because it reproduces the paper's F of 4.58, 140.6 and 72.68 exactly, but the outcome depends on it.
7. **[affects a conclusion]** Cell 53: the children's permutation p straddles 0.05 across the five seeds (0.040–0.060), so the fig4ab outcome depends on the seed. Permutation reading (a), permuting y across rows, is a weak null for comparing unique variances.
8. **[affects a conclusion]** Cells 18–19 and `retrain_resnet`: every ResNet-50 result reproduces only when the `fall` column, the test label, is an SVM input. That is leakage between the correct answer and the features. The notebook tests the claims as the paper's code apparently does, inferring this from a 0.63° vs 25° PSE match. The scientific claims about ResNet-50 features do not survive the variant without the column (R² 0.22).
9. **[does not affect a conclusion]** Cells 16–17: the ground truth for 1A objects three and four may be the inverted frustum (labels give base_r 0.6, top_r 1). This is left unresolved; the claims use the labelled values.
10. **[does not affect a conclusion]** Cell 61: the mixed models are fitted on unit means, not trials. The high-range slope is significant under all four readings, so a trial-level fit is unlikely to change the outcome.
11. **[does not affect a conclusion]** Cell 44, `between_contrast`: it uses per-object two-sample t-tests, not the ANOVA's pooled error that the criterion names. The t values match the paper's (−4.66, −2.99).
12. **[does not affect a conclusion]** Cell 14: 2A child 303 has 204 trials (3 per cell) and is kept without examination. Cell 12: 1A has 139 trials per participant, not 176. The deposited PSEs are refitted from this table to within 1e-5°.
13. **[does not affect a conclusion]** Cell 21, `human_pse`: the bootstrap means drop out-of-range resamples (up to 431 of 1000). The bootstrap readings never decide an outcome.
14. **[does not affect a conclusion]** Cell 57: F and np2 are far from the paper's (2523 vs 364.80). The criterion does not judge them.

Helper checks on synthetic inputs:
- `fit_psychometric` (logit and probit) matches the statsmodels GLM PSE.
- `vpa` commonality parts sum to the full R².
- `within_main_type3` equals pingouin's F on balanced data.
- `within_contrast` gives df N − groups.

### C. Not checked, and what would have let me

- **The `fall` column and C values:** I could not confirm that `Computational_script.py` fits on the `fall` column, or its C values. A cell printing the script's model-fitting lines would settle it.
- **Full column lists:** a cell printing the raw columns of every deposited CSV before selection, plus the unique values of `participant_recode`.
- **The .html outputs:** a cell listing the content and section headings of the four html files, or the statistics they print.
- **Trend tolerance on the paper's scale:** the fig3b criterion rerun with the contrast scaled to the paper's.
- **Model differences:** the 2A and 2B tolerance checks applied to the retrained differences, not only the deposited ones.
- **1A ground truth:** the per-object 1A human PSEs for objects three and four, compared with both candidate critical angles (38.6 / 28.4° vs 19.0 / 20.4°).
- **Fig5 component count:** the "15 components retain 90%" part cannot be recomputed without the 2048 ResNet features or the images and pretrained weights.
