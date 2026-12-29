**A. Outcomes**

| Claim | Outcome | Reason |
|---|---|---|
| cohort-size-sex | reproduced | Cell 17 gives 1141 people, 904 women and 237 men, an exact match. |
| age-categories | reproduced | Cell 19 gives 883 in category 1 and 258 in category 2, matching reading (a) exactly. |
| covid-status-counts | reproduced | Cell 21 gives 858 not suspected, 223 suspected and 60 confirmed. Under reading (a), 60 confirmed is outside 49±4.9. Under reading (b), 49 confirmed among the not hospitalized and 223 suspected (within 208±20.8) are both in tolerance. The criterion asks for one reading, so it passes. |
| symptom-counts | reproduced | Cell 23 has all 11 counts in tolerance under both readings (any symptom 360 exact; sore throat 170 against 169). |
| dmt-distribution | reproduced | Cell 25 matches all 13 counts exactly, and the top three are other, dimethyl fumarate and fingolimod. |
| dmt-efficacy-group-counts | reproduced | Cell 27 gives 221, 296, 177 and 185 exactly. The split by hospitalization also equals Table 1. |
| treatment-counts | reproduced | Cell 29 gives 880 on a DMT and 48 on corticosteroids, exact. |
| hospitalized-count | reproduced | Cell 31 gives 15 and 1126. No outcome is missing, so the two readings agree. |
| icu-ventilation | reproduced | Cell 33: reading (b), ventilated, gives 4 (reading (a) gives 3, reading (c) gives 5). All 5 people in the ICU or ventilated were hospitalized, and no outcome level 3 (death) is present. |
| comorbidity-count | reproduced | Cell 35: reading (b) gives 146, within 148±14.8. Reading (a) gives 328, the Table 1 figure. |
| reg-icu | partially_reproduced | Cell 39: B is positive with p ≤ 1e-8 in all 8 readings. B is at most 1.99, so never in 5.18 to 9.48; the claims file expected this. |
| reg-any-comorbidity | partially_reproduced | Cell 41: Fisher p = 0.0168, with 2.7% of the comorbid hospitalized against 0.7%. B is positive with p < 0.05 in 5/8 readings (a) and 8/8 readings (b). B is at most 0.16, so never in 0.64 to 2.60. |
| reg-hypertension | reproduced | Cell 43: B is in 0.11 to 2.11 with p < 0.05 in 5 of 8 readings, for example three-level, adjusted, all: B 0.124, p 0.0003. These B sit near the lower bound and are about a tenth of the printed 1.11. |
| reg-ckd | reproduced | Cell 45: B 0.49 (three-level, one predictor, all) with p 7e-10 is inside -0.53 to 3.77. This rests on 4 people with CKD, 1 of them hospitalized (problem 5). |
| reg-neuromuscular | reproduced | Cell 47: three-level, one predictor, all gives B 0.0676 with p 0.046, equal to the paper's p. Adjusted, B is 0.0997 with p 0.016. The hospitalized-outcome readings are not significant. |
| reg-immunodeficiency | partially_reproduced | Cell 49: B is positive with p < 0.05 in 6 of 8 readings. B is 0.06 to 0.22, outside 1.09±0.109 under every reading. |
| comorbidities-not-associated | reproduced | Cell 51: the readings disagree (0 to 2 of the 4 significant), so the criterion's adopted reading applies. Under three-level, one predictor, all, none of the 4 has p < 0.05 (diabetes p 0.0525). |
| table1-covid-features | partially_reproduced | Cell 53: at most 4 of 5 parts hold under any reading. Loss of smell and taste has a negative B in every reading. |
| demographics-not-associated | reproduced | Cell 57: Fisher p is 0.332, 0.350, 0.177 and 0.383, all at least 0.05 and matching the printed values. |
| ms-type-not-associated | reproduced | Cell 59: overall F p = 0.757 (0.740 on the hospitalized outcome; Fisher 0.785). |
| duration-not-associated | reproduced | Cell 61: Fisher p is 0.25 to 0.42 for every reference year from 2020 to 2023. |
| dmt-efficacy-not-associated | reproduced | Cell 63: Fisher 4×2 p = 0.671 (paper 0.59). High efficacy against the rest gives p = 1.0. |
| steroids-not-associated | reproduced | Cell 65: none of the 9 readings has p < 0.05. |

The claims file has 23 claims, and the notebook tests all 23. None is blocked, so step 4 does not apply. No chance level is stated.

**B. Problems**

1. [does not affect a conclusion] `gdsi.analysis_table`: `hosp = (outcome > 0)` turns a missing outcome into 0, so reading (b) of hospitalized-count could not be run through this column. I confirmed `(NaN > 0)` gives 0.0. There are no missing outcomes (cell 31), so nothing changes.
2. [does not affect a conclusion] `gdsi.MODELS` (R-model ii): year of onset enters as a linear covariate with the 1804 value left in. That value is an obvious entry error and a high-leverage point (cell 10). It shifts only the adjusted readings, and no claim's outcome depends on an adjusted reading alone. hypertension and neuromuscular also match without adjustment, and in comorbidities-not-associated the adjusted three-level reading flags diabetes (p 0.047) but is not the adopted reading.
3. [does not affect a conclusion] Claims-file misreading, header: it says the unmarked Table 1 p-values are not Fisher tests, judging from neuromuscular and CKD only. Fisher on the data's counts gives the printed p for malignancy (0.21), lung disease (0.476), diabetes (0.281) and hypertension (0.0052 against 0.005) (cells 43, 51). So at least some unmarked rows are Fisher tests. The outcomes stay the same, because the notebook ran Fisher as a variant and it agrees.
4. [affects a conclusion] Claims-file misreading, table1-covid-features: Table 1's symptom rows look shifted down by one row. Cell 53 shows the data counts for fever, loss of smell/taste and pneumonia match the printed rows "COVID-19 symptoms", "Fever" and "Loss of smell/taste". Fisher p on the shifted rows (0.065, 0.163, 0.0033) matches the printed 0.057 roughly and 0.163 and 0.003 exactly (cell 55). The criterion does not name this reading. Under it, with Fisher, all five parts would hold, which would change partially_reproduced to reproduced. The notebook shows the variant but follows the criterion, which is correct.
5. [does not affect a conclusion] Cells 45 and 47: the OLS t-tests on a predictor with 4 to 29 exposed people and 1 to 2 events (CKD p 7e-10) are not reliable. Fisher gives p = 0.06 for CKD and 0.33 for neuromuscular. The criterion fixes OLS, so the outcomes stand, but CKD and neuromuscular count as "reproduced" only on that test. There is also a data-quality point the notebook did not raise. CKD has no variation in the suspected-or-confirmed sample, so the single hospitalized CKD case appears to be the one person who was not suspected of COVID-19 yet is at outcome level 2 (cell 8).
6. [does not affect a conclusion] covid-status-counts: the paper's 208 equals 223 − 15 (cell 21), and its abstract percentages (19.54%, 5.25%) match the data's 223 and 60. Reading (b) passes on arithmetic the paper does not describe. The outcome follows the criterion, but the match is weak.
7. [does not affect a conclusion] dmt-efficacy-not-associated and ms-type-not-associated: the counts match Table 1 exactly, yet the Fisher p (0.671, 0.785) differs from the printed values (0.59, 0.73). A chi-square test gives 0.62 and 0.739, which suggests the paper did not use Fisher for these rows. Both are absences, so the outcome is unchanged.

I tested the helpers on synthetic and printed inputs. `gdsi.fisher_exact` matches an independent log-space Freeman-Halton enumeration (0.6712, 0.3570, 0.7855) and scipy on a 2×2 table. `gdsi.regress` returns the difference in means on a toy table (B = 1.25).

**C. Not checked**

- That the person at level 2 with no COVID-19 suspicion is the hospitalized CKD case. This is inferred from the zero CKD count in the suspected-or-confirmed sample. A crosstab of CKD × diagnosis × outcome level in cell 45 would confirm it.
- Whether the 1804 onset row falls into any comorbidity subset. Adjusted fits repeated with that row dropped would show its effect.
- Robust (HC3) or exact p-values for the small-count regressions in cells 45 to 49. Adding them would show how much the CKD and neuromuscular results depend on OLS.
- The 1.0.0/1.0.1 file identity and the SHA-256 values come from the notebook's own outputs (cells 1 and 3); I did not query the archive myself.
