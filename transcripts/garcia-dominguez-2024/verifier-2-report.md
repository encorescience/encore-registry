**Verifier report, round 2: garcia-dominguez-2024-01**

**1. Outcomes and assumptions**

The claims file has 23 claims and the attempt record gives 23 outcomes. I agree with all 23:
- **Reproduced (18):** cohort-size-sex, age-categories, covid-status-counts, symptom-counts, dmt-distribution, dmt-efficacy-group-counts, treatment-counts, hospitalized-count, icu-ventilation, comorbidity-count, reg-hypertension, reg-ckd, reg-neuromuscular, comorbidities-not-associated, demographics-not-associated, ms-type-not-associated, duration-not-associated, dmt-efficacy-not-associated, steroids-not-associated.
- **Partially reproduced (4):** reg-icu, reg-any-comorbidity, reg-immunodeficiency, table1-covid-features.

Only one outcome has `assumed: true`: comorbidities-not-associated. Its deviation states the assumption, and the criterion names that reading (three-level outcome, one predictor, all participants) for the case where readings disagree. It is reasonable.

The outcomes for covid-status-counts, icu-ventilation and comorbidity-count each rest on reading (b). The criterion lists that reading and each deviation or result says so, so no assumption is needed.

**2. Sentences the outputs do not support**

- **Cell 50 and the reg-icu notes:** "Fisher's test gives p below 1e-9". Cell 49 prints only `Fisher exact p = 0.0` (rounded to 4 decimals). For the counts [[1126, 8], [0, 4]] the exact value is C(12,4)/C(1138,4) ≈ 7.1e-9, so the statement is wrong. It should read "about 7e-9".
- **Cell 62 and the reg-neuromuscular notes:** "p 0.18 to 0.67" for the other 6 readings. Cell 61 prints p = 0.17 for the hospitalized, adjusted, all-participants reading, so the range is 0.17 to 0.67.
- **Cell 56:** "The B values are a tenth of the paper's 1.11". The matching B values in cell 55 are 0.12 to 0.25, a tenth to a fifth, which is what the record's own notes say.
- **Cell 88 and the steroids notes:** "The HC3 p-values are below 0.05 on the suspected or confirmed sample". Cell 87 shows this for only 2 of those 4 readings (0.0124 and 0.008). The adjusted readings give 0.087 and 0.070.
- **Cell 76 and the demographics notes:** "each equal to the paper's to two decimals". BMI is 0.177, which rounds to 0.18, while the paper prints 0.17.
- **Cell 79 and the ms-type notes:** "p = 0.739, the paper's 0.73 to two decimals". 0.739 rounds to 0.74.
- **Summary (cell 89):**
  - "Every count the paper reports is in it." Sore throat is 170 against 169 (cell 26). The paper's 208 is not a category count (cell 23), and the 148 needs a ninth flag (cell 44).
  - Unmarked p-values that "equal Fisher's exact test … lung disease 0.47 … and the shifted symptom rows". Lung disease is 0.476 (cell 67). Of the shifted rows, the "COVID-19 symptoms" row has Fisher p 0.065 against the printed 0.057 (cell 72). Only 0.163 and 0.003 match.
- **Cell 24 and the covid-status notes:** "The abstract's percentages (19.54% and 5.25%) are those of 223 and 60". Cell 23 prints 5.26% for 60/1141. This is close but not equal.
- **Deviations on the year-of-onset value 1804:** the comorbidities-not-associated, table1-covid-features and steroids-not-associated outcomes each say that keeping 1804 "changes no outcome". The current notebook shows fits with 1804 kept only for the six reg- claims. For these three claims, only the round-1 outputs support it.

Everything else checks against the outputs. That covers all other result sentences, the README table (10 + 3 + 3 + 1 + 1 + 5 = 23) and the remaining notes and findings. The "B within 0.002" claim for fits with 1804 kept holds in all six reg- cells. The largest difference is CKD, 0.3208 against 0.3190.

**Round-1 reasons in the record:** they are my round-1 text, with each problem added to the claim it concerns. Two small changes in wording: for reg-ckd and reg-neuromuscular, my "not checked" items are rendered as "were not available". Not carried over are my point that I did not check whether the 1804 row falls in each comorbidity subset, and my note on the source of the SHA-256 values. Neither changes a reason.

**3. Round-1 points**

Resolved:
- **1:** `gdsi.py:110` now keeps a missing outcome missing.
- **2:** the 1804 onset is set missing, and fits with it kept are shown.
- **5 (as reporting):** HC3 p-values and the CKD crosstab are added. Cell 58 confirms the one hospitalized person with CKD is not suspected of COVID-19 and is at outcome level 2.
- **6:** the weak match for covid-status-counts is stated.
- **7:** Pearson chi-square is added.
- **Not-checked items:** the CKD crosstab, HC3 p-values and the 1804 predictor values are now printed.

Remaining points that bear on a conclusion:
- **Point 4 (claims-file misreading, table1-covid-features):** with Table 1's rows read one down and Fisher's test, all 5 parts hold, which would make the claim reproduced. It is reported and referred to a reader, not corrected, which is right.
- **Point 3 (claims-file header):** several unmarked Table 1 p-values are Fisher tests. This bears on reg-hypertension, whose printed p of 0.005 is Fisher's test, and on comorbidities-not-associated. It is referred to a reader.
- **Point 5:** reg-ckd, reg-neuromuscular and now reg-hypertension are reproduced only on the OLS t-test. With HC3, none of them has p < 0.05 (cells 55, 58, 61), and Fisher gives 0.06 for CKD and 0.33 for neuromuscular. The criterion fixes OLS, so the outcomes stand, but they are fragile.
- **New:** the reg-icu Fisher p value and the neuromuscular p range in section 2 need correcting. Neither changes an outcome.

**4. Critical findings**

No finding in the attempt record is rated `critical`. The record has 10 findings: one `major` (1, outcome level 0), five `minor` and four with no severity (paper inconsistencies and an unavailable method).

Finding 1, rated major, is shown by cell 8: 857 of the 1126 at level 0 are not suspected of COVID-19, and one not-suspected person is at level 2. This mismatch is visible from the file's own diagnosis column, so `major` is right and it is not critical.
