**A. Outcomes** (26 claims, all tested in the notebook, none blocked)

| Claim | Outcome | Reason |
|---|---|---|
| cohort-size | reproduced | 133 women have a GDM outcome (cell 16). The 21 women lost to follow-up are not in the file. |
| gdm-incidence | reproduced | 18 of 133 women, 13.53% (cell 18). |
| gdm-obese-share | reproduced | 10 of 18, 55.56%, under both O1 readings (cell 20). |
| table1-bmi-groups | reproduced | 53, 36 and 43 women against 53, 36 and 44; 43 is within the tolerance of 4.4. One woman (id 217) has no BMI (cells 9, 22). |
| sample-description | reproduced | Age 25.80 (SD 6.37), median pregnancies 2, gestational age at inclusion 15.54 weeks; 58 of 132 non-Caucasian, under half (cell 24). |
| table1-groups-similar | reproduced | ANOVA p for age is 0.230, Pearson chi-square p for ethnicity 0.268, ANOVA p for gestational age 0.300, so none is significant (cell 26). The criterion is about the tests. The mean age in the middle group (24.78 against 27.7) is outside tolerance, but it does not decide the outcome. |
| table1-past-pregnancies | partially_reproduced | Medians 2/1/2 match and Kruskal-Wallis p = 0.005. Pairwise, the middle group does not differ from the <25 group (p = 1.0), and the two outer groups do differ (p ≈ 0.015). The paper's letters are a, b, a; the data give a, a, b. This holds for both O4 readings (cell 28). |
| fasting-glucose-by-bmi | reproduced | All five means are within tolerance and the obese mean is higher. Student's t p = 0.015. Under O4 reading (a), ANOVA p = 0.0492 and Tukey <25 vs ≥30 p = 0.0455 (cell 30). This is fragile: under reading (b), Kruskal-Wallis p = 0.056 and the Bonferroni t-test p = 0.066. |
| c-section-by-bmi | not_reproduced | The <25 group is 16.98% (9 of 53) against 15.1% with a tolerance of 1.51, and the three-group chi-square is not significant (p = 0.119). Only the two-group test holds (p = 0.047) (cell 32). The criterion only allows "partial" when every percentage holds, and one does not. |
| birth-weight-by-bmi | reproduced | ANOVA p = 0.253 and the means match (cell 34). |
| gdm-by-bmi | reproduced | Chi-square p = 0.073, not significant; the percentages match (cell 36). |
| vat-by-bmi-group | partially_reproduced | Means and percentiles are within tolerance and ANOVA p = 7e-8. The <25 vs 25–30 pair does not differ (Tukey p = 0.083, Bonferroni t p = 0.070) (cell 38). |
| vat-obese-nonobese | reproduced | Means 39.8 and 53.6 mm, Student's t p = 9e-8 (cell 40). |
| vat-gdm | partially_reproduced | Both means and the GDM-group SD match, and t p = 4e-4. The SD in the no-GDM group is 14.32 against 11.4, outside the 1.14 tolerance (cell 42). The criterion defines no partial outcome; I judged it partial because the claim's substance holds. |
| roc-optimum-45 | reproduced | Youden and closest-to-(0,1) both give 44.7 mm, the same split as 45 mm; AUC 0.769 (cell 44). |
| total-45-or | reproduced | Crude OR 13.40 (2.94–61.11), the same as the paper. Adjusted OR is 9.38, 9.80 or 9.64 under O3 (a), (b) and (c), all inside the paper's interval of 1.9–42.2, and every CI excludes 1 (cell 46). |
| threshold-45-better-than-47 | reproduced | At 47 mm, crude OR 6.82 and adjusted 4.39 to 4.70, all inside the paper's CIs. 45 mm is better under both readings, (a) the ORs and (b) sensitivity and NPV (cell 48). |
| accuracy-45 | reproduced | 66.17% total and 71.91% non-obese (cell 50). |
| table2-total-performance | reproduced | All nine values are within tolerance; the 45 mm counts are exact (cell 52). |
| nonobese-45-or | reproduced | Crude 16.63 (1.94–142.56), adjusted 14.38 (1.65–125.68) (cell 54). |
| nonobese-47-or | reproduced | Crude 4.76 (1.05–21.67) excludes 1; adjusted 3.89 (0.82–18.53) includes 1 (cell 56). The crude lower bound is close to 1. |
| table2-nonobese-performance | reproduced | All values are within tolerance (cell 58). |
| obese-not-significant | reproduced | All four CIs include 1 under every reading, and also with id 217 counted as obese (cell 60). |
| table2-obese-performance | reproduced | All values are within tolerance under every reading (cell 62). |
| bmi-or | reproduced | Crude 3.07 (1.11–8.46), adjusted 2.74 (0.97–7.72), and all five percentages within tolerance (cell 64). The adjusted lower bound of 0.97 is close to 1. |
| vat-vs-bmi | partially_reproduced | Sensitivity, PPV and NPV are all higher for VAT, and the specificity gap of 8.4 is within the 8.6 limit. The accuracy gap is 2.8 against a limit of 2.4 (cell 66), so the strict criterion fails. It would pass only in the id 217 variant, which cannot decide the outcome. The criterion has no partial outcome; I chose partial. |

Tally: 20 reproduced, 5 partially reproduced, 1 not reproduced, 0 blocked. No claim uses a selection with a chance level.

**B. Problems**

1. [does not affect a conclusion] Cell 14 prints "O1 readings give the same groups: False", while cell 6 says the two readings give the same groups. I tested `bmi_group` on synthetic input with pandas 3.x: the `False` comes from id 217's missing BMI, because NaN is not equal to NaN after `astype(str)`. The groups really are identical, as the counts in cells 22 onward show. The check should drop rows with a missing value, or use `.equals`.
2. [affects a conclusion] Outcomes for vat-gdm and vat-vs-bmi, cells 42 and 66. The criteria define only "reproduced", and the notebook prints the failing values without saying what outcome follows. I chose partial; a stricter reader would choose not_reproduced. The vat-vs-bmi miss (2.8 against 2.4) comes entirely from id 217's missing BMI: with her counted as obese, the gap is 2.2.
3. [affects a conclusion] fasting-glucose-by-bmi, cell 30. The outcome rests on p = 0.0492 and 0.0455, using 102 of 133 women (30 glucose values missing, plus 1 BMI). The paper's own Results-text and Table 1 means disagree with each other, so its subset is unknown. The reading-dependence is shown, but the outcome is fragile.
4. [does not affect a conclusion] Cell 26 reports the out-of-tolerance mean age in the middle group (24.78 against 27.7) and gestational-age p values that differ from the paper (0.30 against 0.603) without comment. This does not change a claim of absence, but it suggests the file differs from the analysed data in a few rows. Cell 13 also shows 9 C-sections instead of 8 in the <25 group, and an SD of 14.3 instead of 11.4.
5. [does not affect a conclusion] `show()` tests ORs as |OR − expected| ≤ the distance to the lower bound. That is stricter than the criterion ("inside the paper's CI"), so it is conservative and no OR is wrongly passed.
6. [does not affect a conclusion] Id 81 (included at 31+5 weeks, above the ≤20-week criterion) and id 253 (previous diabetes, an exclusion criterion, recorded with GDM) are kept, consistent with n = 133. These are flagged in cells 11–12 but not run as a variant without them. A variant without id 253 (a GDM case, BMI 39.7, VAT 50.1) could matter for the obese-subgroup ORs and for vat-vs-bmi.
7. [does not affect a conclusion] The helpers check out. `performance`, `logit_or` (matches the 2×2 OR on synthetic data), `auc` (matches sklearn), `dunn` (matches scikit-posthocs with Bonferroni) and `percentile_spss` (SPSS's (n+1)p) are all correct. `chi2` has no continuity correction, which matches Methods 2.3's Pearson chi-square; with Yates' correction the two-group C-section p would be above 0.05. Gestational age is read as weeks plus days/7, which is supported by the days field running 0–6.
8. Claims file: I found no misreading. Table 1's letters (a, b, a for past pregnancies; a, ab, b for glucose), its p values and the Table 2 footnotes (* age; # age and BMI) match the paper's text.

**C. What I could not check**

- Per the instructions I did not download or re-run anything, so all values come from the stored outputs. The archive SHA256SUMS.txt matches the hashes pinned in `vat.py`. No claim is blocked, so step 4 does not apply.
- vat-obese-nonobese, gdm-obese-share and bmi-or: the variants that drop id 81 and id 253 are not shown. A cell repeating the obese-subgroup ORs and the vat-vs-bmi gaps without those two women would have let me check problem 6.
- fasting-glucose-by-bmi: an output of Tukey and ANOVA restricted to complete cases on both glucose and BMI is shown implicitly, but there is no sensitivity check on the subset. Also missing are the per-group n against the paper's (unknown) n and a leave-one-out on the p = 0.049 result.
- c-section-by-bmi: printing the ids of the C-section cases in the <25 group would show whether a single misclassified row explains 9 against 8.
