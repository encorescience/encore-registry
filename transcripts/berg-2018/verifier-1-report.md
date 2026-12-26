**Verifier report, round 1: van den Berg & Ma (2018), DRYAD:nf5dr6c v3987**

The claims file has 37 claims. The notebook tests 26 and treats 11 as blocked. My outcomes are 20 reproduced, 5 partially reproduced, 1 not reproduced and 11 blocked. "Main" means no likelihood floor, "floor" means the deposited code's 0.001 trial floor, and "fine" means the finely integrated cost.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| theory-resource-falls-with-set-size | reproduced | Cell 14: for all 9 Table 2 sets, brute-force optimal J is 0 up to p0 and strictly increasing above it. The search does not use the p0 formula. |
| fig2de-example-set-size-effect | reproduced | Cell 16: one minimum for each N. Optimal J is 10.04, 7.14, 5.10, 3.70. |
| fig2bc-e5-errors-widen | reproduced | Cell 30: variance goes from 0.048 to 0.553 and resource from 22.99 to 3.51 (N = 1 to 8). Variance rises in 6 of 7 steps; resource falls in 7 of 7. |
| fig3b-model-accounts-for-set-size | reproduced, on reading (b) only | Cell 32: all fitted-observed correlations are positive (variance r ≥ 0.975, E[cos 2e] r ≥ 0.962, normalised kurtosis as low as 0.253). Under reading (a) only E3 and E4 pass both statistics, which would fall short even of "partially". |
| fig3a-best-and-worst-fits | partially_reproduced | Cell 35: S10 of E6 is worst at 25 to 50 bins (the code uses 25). S4 of E4 is never best (rank 4 to 20). |
| table2-parameters-e1-e7 | partially_reproduced | Cell 37: 16 of 21 means are within tolerance in every arm. Misses are lambda E1, all of E2 and lambda E7. |
| table2-parameters-e8-e9 | blocked (data_missing) | E8 and E9 are not in the deposit. |
| aic-power-law | reproduced | Cell 41: 5.57 ± 0.71 against 5.27 ± 0.70. In tolerance in all arms. |
| aic-fixed-resource | partially_reproduced | Cell 42: 16.85 ± 2.04 (16.17 floor, 16.74 fine) against 13.9 ± 1.4. It favors the rational model by far more than its s.e.m. |
| aic-equal-precision-variants | partially_reproduced | Cell 44: the fixed-resource difference, 46.05, is within tolerance. The power-law comparison is −4.09 ± 0.52, the opposite sign to the paper's 2.0. With the floor both miss, giving not_reproduced. |
| aic-variable-precision-needed | reproduced | Cell 46: 108.5, 107.0 and 137.7, all above 100, with the rational value within 110 ± 10. With the floor (93.3, 92.0, 131.3) it is only partial. |
| aic-nonparametric | reproduced | Cell 48: 3.24 ± 0.91 against 3.49 ± 0.93. |
| fig3c-resource-estimates-match | reproduced | Cell 50: r = 0.974 with median ratio 0.976 per subject and set size; r = 0.997 with ratio 0.982 per subject. |
| aic-parameter-free-cost | reproduced | Cell 52: 13.95, 24.25 and 19.44, all within tolerance in all arms. |
| aic-sims-cost | blocked (methods_underspecified) | Equation 5 of Sims (2015) is not printed in the paper. The article is not open access in Europe PMC, and the journal page returned 403 to me. The saturating stand-in (−0.74 ± 0.45) is not the claim's model. |
| table3-cross-validation | blocked (methods_underspecified) | The criterion needs all eight comparisons, and the eighth needs the Sims cost. The other seven were testable: all signs and values match with summed folds in main (cell 54). With the floor, equal precision misses (47.86 against 56 ± 4.7). |
| fig2s1-excluded-data-sets | reproduced, on reading (b) only | Cell 57: r ≥ 0.98 for every statistic in all four sets. Under (a) only Rademaker passes. Uses outside data (GitHub benchmark). |
| fig3d-resource-per-item-decreases | reproduced | Cell 60: falls at every step in all six experiments, for both fits. |
| fig3d-total-resource-non-monotonic | reproduced | Cell 65: BF+0 = 7.4e3 and 701, both above 10. The first is about 1,400 times smaller than the paper's 1.05e7, which should be stated. |
| fig3d-model-total-resource-non-monotonic | reproduced | Cell 62: non-monotonic in 4 of 6 experiments (rational) and 6 of 6 (non-parametric). Some turns are tiny: E4 rises by 0.5 and E6 falls by 0.3. |
| n-peak | reproduced | Cell 67: 3.52 ± 0.18 (67 subjects, non-parametric), identical to the paper. |
| p-peak-predicted | reproduced | Cell 68: 0.358 ± 0.026, identical to the paper. |
| fig4a-e7-precision-rises-with-probability | partially_reproduced | Cell 73: variance is 0.287 at p = 0.30 but 0.190 at p = 0.25, so one step fails. Cued items have lower variance at all three set sizes, and fitted resource rises at every step. |
| fig4a-e7-model-fit | reproduced | Cell 75: variance r = 0.951, kurtosis r = 0.930 and 0.881. s.e.m. overlap for variance is 5 of 6, so reading (a) of "well" fails. |
| fig4a-e8-e9-precision-and-fit | blocked (data_missing) | Needs E8 and E9. |
| aic-proportional-allocation | blocked (data_missing) | Needs 47 subjects. E7 alone gives 16.97 ± 6.98 (cell 77). |
| aic-bays-allocation | blocked (data_missing) | E7 alone gives −1.76 ± 2.69, with the rational model preferred in 3 of 7. |
| fig4b-p-peak-observed | blocked (data_missing) | E7 alone gives 0.252 ± 0.017. |
| fig4b-total-resource-non-monotonic | blocked (data_missing) | In E7 alone both curves rise and then fall (cell 77). The criterion needs all three experiments. |
| p0-zero-for-fixed-precision | reproduced | Cell 18: p0 falls about tenfold per tenfold fall in kappa, for all 9 sets. |
| p0-estimates | blocked (data_missing) | E7 alone gives 5.61% (formula) or 4.89% (search), and no subject is above 1/10. |
| guessing-below-p0 | blocked (data_missing) | No E7 subject qualifies, so nothing can be tested. |
| fig4c-example-guessing-subject | blocked (data_missing) | Needs subject S4 of E9. |
| tau-optimum-near-zero | reproduced | Cell 20: tau is at the lower bound in 438 of 438 cases (a) and 55 of 55 (b). |
| fig5b-change-detection-regimes | reproduced | Cell 22: 0, 1 and 2 items encoded at rewards 0.05, 0.20 and 0.35, for all five seeds. J is (2, 2) at 0.35. |
| fig5d-change-detection-set-size | reproduced | Cell 24: the number encoded rises to 6 at N = 6, then falls to 3 at N = 8. Resource falls from about 10 to about 2.2. |
| fig6-binary-feedback | not_reproduced | Cell 26: at the stated lambda = 0.08 no threshold gets any resource, so error is flat at pi/2 with no U shape. With the deposited script's 0.0082 the shape appears and the two errors differ by 7.0%. |

**Archive check for the blocked claims.** The Dryad API lists one file, `VandenBerg_Ma_2018_data_and_code.zip` (580,395 bytes), whose MD5 matches the notebook's. Its description says "data of experiments E1-E7", and there is only one version. Cell 6 shows the code's own statement that the Emrich data could not be published. A short search of OSF titles and DataCite found no deposit of the Emrich et al. (2017) data. I did not contact the authors.

## B. Problems

1. **[affects a conclusion] Likelihood floor, cells 0, 9, 44, 46.**
   - The outcomes of both equal-precision claims depend on dropping the 0.001 floor that the deposited code applies.
   - The notebook discloses this, and that both readings were run before the main one was chosen, so the choice could have been informed by the outcome.
   - I find it reasonable. The Methods formula has no floor, and evidence outside those two claims favors it: the equal-precision cross-validation is 55.84 without the floor and 47.86 with it (paper 56), and N_peak and 1/N_peak match exactly only without it.
   - Both claims should still carry the caveat.
2. **[affects a conclusion] Figure 6 parameter, cell 26.**
   - The failure probably reflects a misprint in the legend, not a failed model. The deposited `create_fig_6.m` has 0.0082.
   - My independent calculation (p = 1/5, tau = 30) finds that no threshold justifies any resource once lambda exceeds about 0.017. The result at 0.08 is therefore not a numerical artefact.
   - "Not reproduced" should be reported together with the variant.
3. **[affects a conclusion] Lenient "well" criterion, cells 32, 57, 75.** Three "reproduced" outcomes rest on a positive correlation of means, which almost any model with a monotonic set-size effect would pass. Cell 32 shows visible misfit, for example E1 variance overlapping at only 1 of 4 set sizes. The conclusions should say that reading (a) fails.
4. **[does not affect a conclusion] Fits at the lambda bound, cell 37.** S12 of E1 and S6 of E7 sit at the upper bound of 1 and dominate those means. From the printed values, dropping S6 brings lambda E7 to about 0.031, inside tolerance. Dropping S12 leaves lambda E1 at about 0.098, still outside. The outcome stays partial.
5. **[does not affect a conclusion] E2 parameters, cells 37 and 38.** Estimated beta is 0.030 against the paper's 0.0133. Fixing beta at 0.0133 costs 0.1 to 8.6 log-likelihood units per subject, so the paper's mean is clearly worse for at least one subject. This is unexplained.
6. **[does not affect a conclusion] Saturating stand-in, cells 9 and 55.** The two best starts differ by up to 4.0 log units. One subject loses 2.10 AIC where the nested limit allows at most 2, so some fits are slightly unconverged. It is used only as a stand-in.
7. **[does not affect a conclusion] "Fine" column, cell 9.** For models outside the `fine` list the column copies the main fits. That is right for the power-law, fixed-resource and non-parametric models, which have no cost integral. It is wrong for "cost saturating", though that value is never printed.
8. **[does not affect a conclusion] Conclusions left in the notebook, cells 69 and 70.** The author's results for n-peak and p-peak-predicted were not removed, and cell 0 hints at outcomes for the equal-precision claims. I judged these from cells 67, 68, 44 and 46, but was not fully blind to them.
9. **[does not affect a conclusion] Change-detection Monte Carlo, cell 24.** The optimum at N = 7 varies between 4 and 5 items across seeds. The outcome holds for every seed.

**Claims file.** I found no misreading of the paper that changes an outcome. Its reading of tau as a scale parameter, of the repeated kappa term as a misprint, and of E2 and E4-E6 as the test set are all supported by the text.

**Code checks that passed.** I ran `resource_rational.py` on synthetic inputs:
- The kappa inversion, gamma quantiles, fine cost integral and J_optimal agree with independent calculations.
- Fits to three simulated data sets reach a likelihood at least as good as at the true parameters.
- Change-detection error rates match a separate simulation to about 0.003.
- By reading, the cross-validation folds keep training and test trials apart and follow the paper's 1, 6, 11 scheme.

## C. What I could not check

1. **The loaded data and real fits.** I did not download the dataset or re-run the notebook, so these rest on the printed output. Cells 3 to 5 support the data; the 0.0008 likelihood check in cell 9 covers only the rational fits.
2. **What the deposited code does.** Only a few lines are printed. Printing `discretize_gamma`, `cost_function`, `LLH_function` and `get_initpars` would let me confirm the 50-bin cost, the bounds and the scale reading of tau. A full file listing of the zip would confirm that no Sims cost is there.
3. **Whether the power-law and fixed-resource misses come from the paper's optimizer.** Per-subject AIC differences for cells 42 and 44 would show whether a few subjects drive them.
4. **Whether the non-parametric fit is always at least as good as the rational fit.** This nesting check is not printed. The smallest per-subject likelihood difference would settle it.
5. **The Figure 6 curves and the figures in the paper.** No PDF was supplied, so I could not compare shapes with the published panels.
