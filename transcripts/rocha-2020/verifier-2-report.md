## Round 2 verifier report: Rocha et al. (2020), attempt rocha-2020-01

The claims file has 26 claims, and the attempt record gives 26 outcomes: 20 reproduced, 5 partially reproduced, 1 not reproduced, 0 blocked. Cell numbers below are the current notebook's, which have moved since round 1.

**1. Outcomes and assumptions**

- **Agreement:** I agree with all 26 outcomes.
  - **c-section-by-bmi** is now `not_reproduced`, as I argued in round 1. The criterion allows a partial outcome only when every percentage holds, and the <25 group is at 16.98% against 15.1 ± 1.51 (cell 40).
  - **fasting-glucose-by-bmi** meets the criterion's "under one reading" wording through ANOVA plus Tukey (p = 0.0492 and 0.0455). The result is fragile, and the record says so.
  - **vat-gdm and vat-vs-bmi** stay at `partially_reproduced`. The criteria define only "reproduced", so partial is a judgement, and the record now says this openly.
- **Assumptions:** No outcome in the record carries `assumed: true`. The only assumption in the claims file is O4: one-way ANOVA for claims of absence. table1-groups-similar and birth-weight-by-bmi depend on it, the record states it under deviations, and Kruskal-Wallis gives the same outcome (cells 31 and 43). That is reasonable.

**2. Sentences the printed outputs do not support**

- **Cell 83:** "With id 217 counted obese the 45 mm ORs become 7.11 and 6.10, the paper's." The output prints an adjusted OR of 6.06, not 6.10 (cell 82). The record's own notes correctly give 6.06.
- **Cells 10 and 96 (Summary), the README, and finding 1** all say that with id 217 counted obese, "the obese rows of Table 2 come out exactly as printed" / "match to the decimal". Only the 45 mm row does.
  - In cell 85, the 47 mm row gives specificity 47.06, NPV 94.12 and accuracy 56.82, against 43.8, 93.3 and 54.8 printed.
  - In cell 82, the 47 mm ORs are 8.00 and 6.90, against 7.0 and 5.8 printed.
  - For the BMI row (cell 88), the adjusted lower bound is 0.95 against 0.96 printed.
  - The record's notes for table2-obese-performance state this correctly, so finding 1 contradicts them.
- **Cell 96 (Summary) and finding 4:** "The rest of Tables 1 and 2 agree with the file." This is too broad. The printed outputs differ from the paper in several other places:
  - gestational-age p is 0.300 against 0.603, and ethnicity p is 0.268 against 0.341 (cell 31);
  - the three-group C-section p is 0.119 against p < 0.05 (cell 40);
  - the pairwise patterns for past pregnancies and VAT differ (cells 34 and 49);
  - the 47 mm rows differ (cells 70, 79 and 85).
- **README:** "The crude and adjusted odds ratios and the 2 by 2 counts of Table 2 come out as the paper prints them." Only the crude 45 mm ORs (total and non-obese) and the non-obese adjusted 45 mm OR match the printed values. The others lie inside the paper's intervals but differ:
  - total adjusted: 9.38 against 8.9 (cell 61);
  - 47 mm adjusted: 4.39 against 3.8 (cell 64);
  - non-obese at 47 mm: 4.76 and 3.89 against 5.0 and 4.0 (cell 76);
  - obese: 6.63, 5.70, 7.50 and 6.52 against 7.1, 6.1, 7.0 and 5.8 (cell 82).

  At 47 mm the counts give PPV 26.4 and NPV 95.0, not the printed 26.9 and 94.0 (cell 70).
- **README table:** the row "Odds ratios and screening performance … (8 claims)" covers 9 claims (total-45-or through table2-obese-performance). As written, the table accounts for 25 of the 26 claims.
- **My round-1 reasons in the record:** the `verifications` block states them accurately and in my wording. The C-section ids request and the id 81/253 variant requests from my section C are attached to the right claims. Problem 4's mention of the 9 vs 8 C-sections and the 14.3 SD is left out there, but finding 4 covers both.

All other "**Result:**" sentences, the notes and the remaining Summary lines match the outputs.

**3. Round-1 points**

Resolved:
- **Point 1:** cell 14 now prints True.
- **Point 2:** cells 56 and 92 now explain why the outcome is partial.
- **Point 3:** cell 37 now prints the per-group n (43, 28, 31) and a leave-one-out: ANOVA p ≥ 0.05 in 61 of 102 fits, Tukey in 34 of 102.
- **Point 4:** cell 32 now comments on both differences.
- **Point 5:** the tolerance that `show()` applies is the one the claims file defines.
- **Point 6:** the variant without ids 81 and 253 is in cell 94.
- **C-section ids:** listed in cell 40.

Still bearing on a conclusion:
- **fasting-glucose-by-bmi:** the outcome holds under reading (a) only, on 102 of 133 women, and is unstable under leave-one-out. It is correctly reported, but the outcome is weak.
- **vat-gdm and vat-vs-bmi:** partial rather than not reproduced is a judgement, because the claims file's criteria give no partial condition. That gap is in the claims file, not the analysis.
- **The overstatements in section 2:** they do not change any outcome, but they should be corrected.

**4. Critical findings**

None of the six findings is rated `critical`. Four are `minor`, and two (the `paper_inconsistency` and `methods_unavailable` entries) carry no severity, which fits.
