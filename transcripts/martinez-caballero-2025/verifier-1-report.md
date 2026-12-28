**A. Outcomes** (23 claims in the claims file: 21 tested, 2 blocked)

"Main reading" means values as deposited (M1c), post-hoc comparisons within a level of the other factor (M3a), and Type III sums of squares.

| Claim | My outcome | Reason |
|---|---|---|
| fig2a-visd-reduces-open-arm-time | partially_reproduced | Control+VISD is below Control+Expl by 15.2 points, p = 0.013. The interaction F(1,45) = 3.911 equals the paper's, but its p is 0.054, not < 0.05. The criterion prescribes "partial" here. Not reproduced under M3b (p = 0.078). |
| fig2a-exercise-stress-not-different | reproduced | Against Control+VISD: +5.9, p = 0.28. Against Control+Expl: −9.2, six-pair p = 0.56. The second is about 0.094 uncorrected (my calculation), so the correction does not decide it. |
| table1-closed-and-total-entries-increase | reproduced | All four tests are significant in the stated direction under reading (a), p = 0.004 to 0.010, and under reading (b), p = 0.006 to 0.035. |
| epm-closed-arm-latency-welch | reproduced | Welch F(3,21.9) = 3.170, p = 0.045. The smallest Games-Howell p is 0.088. Fragile: it fails if the data are screened again. |
| fig2b-visd-shortens-dip-latency | reproduced | Interaction F(1,46) = 6.437, p = 0.015, with main effects p > 0.35. The pair differs by −18.8 s, p = 0.022. Rests on M3a (partial under M3b). |
| fig2b-exercise-prevents-dip-latency-effect | reproduced | +18.4 s, p = 0.014. Rests on M3a (p = 0.084 under M3b). |
| fig2c-fewer-dips-exercise-stress | reproduced | Welch F(3,19.1) = 9.979, p = 0.0004. The Games-Howell pairs have p = 0.0018 and 0.017, both lower in VWR+VISD. |
| dip-frequency-anova-no-effect | reproduced | Type III p = 0.27, 0.065 and 0.13. Rests on Type III: Exercise has p = 0.047 under Type II. |
| fig2d-grooming-frequency-main-effects | reproduced | Stress F = 20.645 (lower in VISD). Exercise F = 7.534, p = 0.009 (higher in VWR). |
| fig2d-visd-or-running-alone-reduce-grooming | reproduced | Interaction F = 36.218. The pairs differ by −11.9 (p < 0.001) and −3.7 (p = 0.033). Rests on M3a (partial under M3b, where the second pair has p = 0.20). |
| fig2d-exercise-prevents-grooming-reduction | reproduced | +9.9 bouts, p < 0.001 under both families. |
| fig2d-exercise-stress-grooming-like-non-stressed | reproduced | Against Control+Expl: −2.0, p_b = 1.0. Against VWR+Expl: +1.7, p = 0.29. |
| fig2e-exercise-increases-grooming-time | reproduced | Exercise F(1,46) = 13.612, p = 0.0006. Stress p = 0.31, interaction p = 0.089. |
| fig2e-exercise-stress-groom-longer | reproduced | Welch F(3,23.9) = 4.872, p = 0.009. The pair differs by +49.8 s, Games-Howell p = 0.014. |
| grooming-latency-no-effect | reproduced | ANOVA p = 0.41, 0.11 and 0.16. Welch p = 0.33. |
| fig2f-visd-or-running-alone-raise-di | reproduced | Interaction F(1,44) = 10.569, p = 0.002. The pairs have p = 0.011 and 0.048. Rests on M3a (not reproduced under M3b), and the running-only pair is marginal. |
| fig2f-exercise-prevents-di-increase | reproduced | −24.6, p = 0.013. Rests on M3a (p = 0.079 under M3b). |
| fig2f-exercise-stress-di-like-control | reproduced | Difference +2.3, p_b = 1.0. |
| tables2-new-object-explored-more | blocked (data_missing) | The table has only `DI`, with no times or frequencies per object. |
| tables2-latency-only-visd | blocked (data_missing) | There are no object latencies in the table. |
| figs1-social-interaction-no-effect | reproduced | F = 0.222, 2.127 and 0.710; p = 0.640, 0.152 and 0.404, identical to the paper. |
| fig3-cpp-days-effect | reproduced | Days F(1,43) = 7.846, p = 0.008, with Post-C above Pre-C. All other effects have p > 0.12. It also holds under reading (b). |
| fig3-cpp-only-running-group | reproduced | VWR+Expl F = 6.562, p = 0.014. The other groups have p = 0.74, 0.39 and 0.063. It depends on the pooled error term (see B3). |

**Blocked claims, archive check.** The Zenodo API lists one version with two files, `data.csv` (7,046 bytes) and `readme.odt` (7,087 bytes). Neither blocked criterion can be tested.

The only related evidence is the sign of `DI`. From the printed means and SEMs, I find mean `DI` above zero in all four groups (one-sample p about 0.008, 0.001, < 0.001 and 0.003). This is consistent with the time part of the first claim. It is not the paper's paired test, and it says nothing about frequency or latency.

**B. Problems**

I found no error that changes an outcome under the main reading.

1. **[affects a conclusion]** Cells 12–13, `posthoc`. The Bonferroni family is an assumption, and cell 12 supports it by agreement with the paper's own significance levels, which is circular as independent evidence.
   - It is still reasonable. The claims file calls it best supported from the paper's wording, and it matches 9 of 9 reported levels against 2 of 9 for six pairs.
   - Six outcomes change under M3b: fig2a-visd-reduces-open-arm-time, both fig2b claims, fig2d-visd-or-running-alone-reduce-grooming, fig2f-visd-or-running-alone-raise-di and fig2f-exercise-prevents-di-increase.
   - Those conclusions must state this, and also that these "Bonferroni" p-values are in effect uncorrected.
2. **[affects a conclusion]** Cell 34. dip-frequency-anova-no-effect holds only under Type III. That choice is well supported: it is the SPSS default, and only Type III gives the paper's FGR and ISI main effects (cell 6). The dependence should be stated.
3. **[affects a conclusion]** Cell 67. "Only VWR+Expl" is weak.
   - VWR+VISD gains 41 s, with pooled p = 0.063 but paired t p = 0.030. The paired variant would give partially_reproduced.
   - No Days interaction is significant (p ≥ 0.12), so the groups are not shown to differ in their change.
   - The criterion's outcome stands, but the conclusion should carry this caveat.
4. **[does not affect a conclusion]** Cells 9–10. The Table S1 match compares z-scores recomputed after removal with z-scores from before removal, so a failure to match proves little. The real evidence that outliers were already removed is the exact F and error df in cell 6, which is sufficient.
5. **[does not affect a conclusion]** Cell 9, `judge` and `cpp_table`. The column `M1d_all` is described as z over all mice, but the CPP claims are always screened within group. Its two CPP entries therefore repeat `M1d`.
6. **[does not affect a conclusion]** Cell 9. The `M1d` columns screen an already screened table a second time, which the paper does not describe. The notebook says so. Changes seen only there should count as fragility, not as an alternative reading of equal weight.
7. **[does not affect a conclusion]** Cell 23. Restoring one blank TOTALE (36 entries, VWR+Expl) makes the Stress main effect non-significant (p = 0.088). The claim still holds under reading (a), with p = 0.022 and 0.002. The blank may be an unreported outlier removal.
8. **[does not affect a conclusion]** Cells 69–70. There are 27 blank cells in the analysed measures, against 10 removals in Table S1.
   - For FGR, Table S1 removes a VWR+VISD mouse, but the blank is in Control+VISD and all 16 VWR+VISD values are present.
   - The paper's F values come from the deposited table, so this is a discrepancy in the paper or deposit, not in the analysis.
9. **[does not affect a conclusion]** Cell 6. The simple effect in the paper has 44 error df, and the notebook has 43. F is the same (6.562), and p is about 0.014 either way. The notebook reports this.

**Checks that passed**
- On synthetic unbalanced data, `anova` (Types II and III), the F and p of `welch`, `games_howell`, and the within-subject effects of `cpp` agreed with statsmodels or scipy.
- All numbers derive from the loaded table. The only typed-in values are the paper's, used for comparison.
- Group labels fit the paper's group sizes, and the VISD-only columns (`LACT1` and similar) are filled only in the two VISD groups.
- There is no train/test split, and the paper states no chance level.

**Claims file against the paper.** I found no misreading that changes a test. Tables S1 and S2 in the supplement match the claims file. The note that F(1,45) = 3.911 gives p = 0.054 is correct.

**C. What I could not check**

1. **Table 1 of the paper.** Its body is not in the supplied text, so I could not tell which reading the authors used or compare ECA and TOTALE F values. Both readings give the same outcome. A transcription of Table 1 beside cell 23 would settle it.
2. **Group means against Figures 2 and 3.** The images were not supplied. Values read from the figures, printed beside the notebook's means, would allow this.
3. **Group coding in the readme.** I did not download the files, and the notebook does not print the readme lines that define `GROUP`, `STRESS` and `WHEEL`. Printing them would confirm the mapping directly.
4. **Why cells are blank, and the CPP exclusion threshold.** The notebook finds no mention of blanks or outliers in the readme, and the paper gives no threshold. No notebook output could resolve this; it needs the authors' unscreened data.
5. **The original outlier z-scores.** The removed values are not in the deposit, so whether z was taken within group or over all mice cannot be tested.
