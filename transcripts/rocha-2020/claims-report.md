I wrote `claims/rocha-2020.yaml`. The quote checker reports 26 claims, 19 quotes and 0 problems, and the file passes `schemas/claims.schema.json`. Nothing was committed.

**What I read**
- **Text:** the version of record from Europe PMC (PMC7192370, open access), in `paper/10.1371-journal.pone.0232155.txt`. That covers the Methods, Results, Tables 1 and 2 with their footnotes, the Fig 1 legend and the Discussion.
- **Supplement:** there is none; the text cites none.
- **PDF:** none was supplied. I didn't need it: the tables come through readably in the text, and Fig 1 only illustrates the measurement method.
- **Code:** the paper links none. The analysis was run in SPSS 23.

**Claims**
- 26 claims in total. 19 have quotes and 7 are marked `inferred`, being read only from Table 1 or Table 2.
- 14 claims carry statistics, 38 values in all (p-values and 95% CIs of the odds ratios).
- 25 have a criterion. The one without, `gdm-incidence`, is settled by its expected values alone.
- All claims use the dataset alone, with no outside data. They cover the cohort size, the Table 1 group comparisons, VAT by BMI group and by GDM status, the 45 mm ROC optimum, the crude and adjusted odds ratios at 45 and 47 mm in the whole sample and the obese and non-obese subgroups, the Table 2 sensitivity, specificity, predictive values and accuracy, the BMI odds ratio, and the Discussion's claim that VAT beats BMI as a screen.
- Odds ratios count as matched when they fall inside the paper's 95% CI. The written tolerance for each is its distance to the lower bound, so anything within tolerance is inside the CI. Other numbers use 10%. The sample count of 133 uses tolerance 0, because every percentage in both tables implies exactly 133 women.

**Details the paper leaves open, and the readings named**
- **O1, obesity cut:** (a) BMI ≥ 30.0, as in Methods 2.3; (b) BMI > 30.0, equivalent to the "≥30.1" and "> 30.1" printed in the Results and Table 2.
- **O2, threshold direction:** (a) VAT ≥ the threshold; (b) VAT > the threshold, matching the Discussion's "above 45mm".
- **O3, how BMI enters the adjusted whole-sample model:** (a) continuous; (b) obese or not; (c) the three Table 1 groups. Age is entered as a continuous covariate.
- **O4, tests across the three Table 1 groups (not named except Kruskal-Wallis for past pregnancies):** one-way ANOVA or Kruskal-Wallis. For the significance letters, Tukey or Bonferroni pairwise tests, and Dunn's test or pairwise Mann-Whitney for past pregnancies. For claims of no difference I took ANOVA as the paper's test; that is an assumption.
- **O5, how the ROC optimum was chosen:** (a) maximum Youden index; (b) the point closest to (0,1).
- **O6, missing values:** each analysis uses the women with the variables it needs. The two fasting-glucose means in the text don't match Table 1's.
- **O7, percentile definition:** any standard definition. It cannot change the outcome.
- **"Better" (45 mm vs 47 mm):** (a) larger odds ratios; (b) higher sensitivity and negative predictive value.
- **"Similar" (VAT vs BMI accuracy and specificity):** taken as no larger than the paper's own gaps (2.2 and 7.8 points), widened by 10%.

**Gaps for the author**
- The paper reports no p-value or named test for the VAT difference between women with and without GDM. I used Student's t-test, as Methods 2.3 names it for comparing two means.
- The paper gives no area under the ROC curve.
- The Table 2 rows at 47 mm, in the whole sample and the obese group, don't correspond to whole-number counts. The criteria ask the author to report the counts found.
- Ethnicity is not in the PhysioNet dataset description. The claims that use it say to report that part as not testable if the dataset lacks it.
