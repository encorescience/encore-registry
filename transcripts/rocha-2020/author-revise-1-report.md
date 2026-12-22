I've worked through all eight points in the round-1 report. The entry re-runs cleanly (`python tools/entry.py all entries/rocha-2020`: 0 errors, the notebook passes in 20 s). Nothing is committed.

**Outcomes**
- **c-section-by-bmi** goes from partially reproduced to not reproduced, as the verifier said. The criterion only allows a partial outcome when every percentage is within tolerance and one test is significant. Here the lowest group is 17.0% against 15.1%, and the three-group chi-square is not significant (p = 0.119).
- The verifier agreed with the other 25 outcomes, and they stay as they were.
- The tally is now 20 reproduced, 5 partially reproduced and 1 not reproduced.

**Fixed or added in the notebook**
- **Group check:** the data check printed "False" because a missing BMI never equals another missing BMI. It now prints True.
- **Fasting glucose:** the claim cell now prints how many women each group has (43, 28 and 31) and re-runs the tests leaving out one woman at a time. The three-group ANOVA p reaches 0.05 or above in 61 of 102 runs, and the Tukey p in 34. The obese against non-obese t-test stays below 0.05 in all 102. The outcome stays reproduced, as the criterion allows, but the conclusion, notes and README now say the three-group result is fragile.
- **C-section:** the cell now lists the nine C-section cases in the lowest group. None is plainly misclassified; the one nearest the 25.0 boundary is id 224 at BMI 24.69.
- **vat-gdm and vat-vs-bmi:** the conclusions now say the criterion defines only "reproduced", that one condition fails, and why the outcome is still partially reproduced.
- **table1-groups-similar:** the conclusion now comments on the middle group's mean age (24.78 against 27.7) and the gestational-age p (0.300 against 0.603).
- **New variant section without ids 81 and 253** (the two women outside the study's inclusion criteria). No outcome changes. One thing stands out: without id 253, the crude odds ratio for obesity is 2.76 (0.98 to 7.77), so its interval includes 1. This is recorded in the bmi-or notes; the outcome keeps her, as the paper's 133 do.

**Attempt record**
- Outcomes and notes are updated to match the new numbers.
- The round is recorded under `verifications`: the verifier's reasons in its own words, and a `response` for each claim.

**Not done, and why**
- **Odds-ratio tolerance check (problem 5):** no change. The tolerance it applies is the one the claims file gives for each odds ratio.
- **No continuity correction in the chi-square test:** no change. The verifier confirmed this matches the Pearson chi-square the paper's Methods name.
- **Questions for a reader:** none added. The verifier found no place where the claims file misreads the paper.
- **Critical findings for round 2:** none. All of the record's data findings are rated minor.
