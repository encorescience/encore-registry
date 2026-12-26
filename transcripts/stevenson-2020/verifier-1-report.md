**Round 1 verification: Stevenson et al. (2020), Figshare 11841708 v1**

The claims file has 38 claims. My outcomes are 29 reproduced, 3 not reproduced and 6 blocked. "Cell" is the 0-based notebook index.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| table1-groups-matched-at-baseline | reproduced | Cell 16: smallest t-test p = 0.2335, gender p = 0.81 and 0.97, and 22 of 22 means are within tolerance. Every p exceeds 0.23. |
| ws-diet-score-below-norm | reproduced | Cell 18: pooled distance is 0.723 s.d. The separate groups give 0.804 and 0.638, so both readings hold. |
| table2-breakfast-energy-higher | reproduced | Cell 20: Group F = 227.7, p = 7.7e-28, WS higher. Day p = 0.53 and Day x Group p = 0.17. All four means fit. |
| table2-breakfast-volume-same | reproduced | Cell 22: all p ≥ 0.227, and the means fit. |
| glucose-rises-across-breakfast | reproduced | Cell 24: mean rise 1.84, F ≈ 650, p < 1e-45. |
| table2-glucose-change-same | reproduced | Cell 26: all p ≥ 0.149, and the means fit. |
| hunger-fullness-thirst-change-across-breakfast | reproduced | Cell 28: all three p ≤ 2.4e-6, in the stated directions. |
| table2-hunger-fullness-thirst-change-same | **not_reproduced** | Cell 30: Day effect on fullness has p = 0.0197 (type III) and 0.0205 (type II). It stays below 0.05 when any one participant is left out (maximum 0.034). The 12 means all match, so the data agree with the paper but its "no effect" statement does not. |
| table2-breakfast-evaluations-same | reproduced | Cell 32: all p ≥ 0.16. All eight means are within tolerance, though the WS means differ slightly from Table 2. |
| mood-arousal-no-group-differences | **not_reproduced** | Cell 35: alertness Day x Group p = 0.047 under (a), and the same test under (b). The criterion fails on any p < 0.05. The result is fragile (see B2). |
| anthropometrics-stable-across-days | blocked (data_missing) | Weight, height and waist appear once each in the header (cell 3). |
| compliance-with-intervention | blocked (data_missing) | There is no column for target food eaten, receipts or photographs. |
| table2-diary-intake | reproduced | Cell 38: energy p = 0.019, saturated fat p = 5e-8, sugar p = 0.004. Welch agrees, and all six means are within tolerance. The printed p = 0.003 for energy is not matched. |
| table2-diary-macronutrients | reproduced | Cell 40: protein p = 0.009 (lower), fat p = 0.0002 (higher), carbohydrate p = 0.69. The means fit. |
| wl-rating-type-main-effect | reproduced | Cell 43: F = 78.01 (III) and 77.38 (II). Liking falls least in all four cells. |
| wl-three-way-interaction | reproduced | Cell 46: F(2,206) = 3.555, p = 0.030. |
| wl-no-other-effects | reproduced | Cell 48: smallest p = 0.155 under both types. |
| fig1ef-wanting-liking-interaction | reproduced | Cell 50: F = 5.80, p = 0.018. The gap falls from 18.1 to 8.6 in WS and rises from 16.7 to 20.2 in controls. |
| wl-other-pairs-no-interaction | reproduced | Cell 52: p = 0.196 and 0.131, both above 0.13. |
| fig1f-ws-group-day1-vs-day8 | reproduced | Cell 54: F(1,53) = 6.588, p = 0.013, smaller on Day 8. |
| fig1e-controls-unchanged | reproduced | Cell 56: p = 0.377. |
| fig1ef-day8-group-difference | reproduced | Cell 58: F = 8.107, p = 0.0053, WS smaller. |
| day1-no-group-difference | reproduced | Cell 60: p = 0.763. |
| ws-group-day8-equivalent-decline | **not_reproduced** | Cell 62: wanting falls 27.5 and liking 18.9, F(1,53) = 8.93, p = 0.004. The literal Discussion sentence also conflicts with the paper's own Results. |
| prebreakfast-lower-ratings-ws | blocked (data_missing) | Only pre minus post differences are deposited, and pre-breakfast levels cannot be recovered from them. |
| prebreakfast-no-group-interactions | blocked (data_missing) | Same reason. |
| energy-covariate-enlarges-effects | reproduced | Cell 64: d rises for all three effects under every covariate reading run. The Day 8 rise is only 0.004 (see B3). |
| table3-hvlt-day8-retention | reproduced | Cell 67: F = 4.716, p = 0.032, means 92.0 and 97.0. All bootstrap intervals exclude zero. |
| digit-span-day8-same | reproduced | Cell 69: p = 0.225. Raw means 14.15 and 14.73 and adjusted means are within tolerance. |
| table3-hvlt-day29-retention-same | reproduced | Cell 71: p = 0.363, n = 102, and the means fit. |
| digit-span-day29-same | reproduced | Cell 73: p = 0.409, and the means fit. |
| table3-hvlt-scores | blocked (data_missing) | No trial or delayed-recall scores exist. Two of the 26 expected values (Day 1 retention) can be tested, and both match (cell 87). |
| memory-and-craving-questionnaires-same | blocked (data_missing) | There is no such column. |
| appetitive-control-score | reproduced | Cell 76, reading (b): 9.455 (2.07 to 16.84) and -3.492 (-11.37 to 4.38). Reading (a) has the opposite signs. |
| hvlt-appetitive-correlation-all | reproduced | Cell 78: rho = 0.249, p = 0.010. |
| fig2b-correlation-ws-group | reproduced | Cell 80: rho = 0.4585, p = 0.00049, which is also below 0.001. |
| fig2a-no-correlation-controls | reproduced | Cell 82: rho = 0.0095, p = 0.947. |
| correlations-differ-between-groups | reproduced | Cell 85: Z = 2.416 (a) and 2.347 (b), p = 0.016 and 0.019. |

**Archive check for the blocked claims.** Figshare's API lists one version with one file, `rsos191338_si_001.xlsx` (52,994 bytes, MD5 4c287d1e…). The only other Figshare record I found for the paper is a Sussex repository entry holding one PDF. Beyond the two Day 1 retention values, no part of a blocked claim can be tested from the deposit.

## B. Problems

No problem I found changes an outcome. Items 1 to 3 limit how three of the outcomes should be described.

1. **[does not affect a conclusion] Fullness, cell 30.** The Day effect should be described as contradicting one of nine absences. Hunger, thirst and every effect involving Group are null. Within groups, the change is significant only in controls (p = 0.009; WS p = 0.29).
2. **[does not affect a conclusion] Mood, cell 35.** The failure rests on p = 0.047, uncorrected, among 8 tests in reading (a). It rises above 0.05 in 44 of 105 leave-one-out runs. The two readings are not independent confirmation, because (b)'s Day x State x Group is algebraically the same test as (a)'s Day x Group. "Not reproduced" follows the criterion but is weak evidence against the paper.
3. **[does not affect a conclusion] Energy covariate, cell 64.**
   - Breakfast energy is almost determined by group (cell 20, Group d = 2.97), so the adjusted group effects rely heavily on extrapolation. The notebook does not say this.
   - The Day 8 increase (d 0.561 to 0.565) is negligible.
   - A covariate that varies by day within the three-way ANOVA was not run. The claims file does not list it either.
4. **[does not affect a conclusion] Wrong count, cell 86.** It says "Of the 22 expected values" for table3-hvlt-scores. The claims file lists 26.
5. **[does not affect a conclusion] Broken reference, cell 86.** It points to a cell named `finding-missing-measures`, but no cell has that id. The intended cell is index 6 (id `c006`).
6. **[does not affect a conclusion] Unshown statement, cell 86.** It says the paper's supplement is the same file, with no output to support it. I compared MD5s and it is true.
7. **[does not affect a conclusion] Diary mismatch, cells 12 and 38.**
   - The deposited diary values do not exactly give Table 2. Energy is 10244.7 and 8836.7, against 10127.4 and 8548.8 printed.
   - Energy p is 0.019, against 0.003 printed. The printed means and intervals themselves imply about 0.005.
   - The deposit therefore differs from the analysed diary data, or the table contains errors. A plain "reproduced" should carry this note.
8. **[does not affect a conclusion] Post hoc search, cell 33.** Dropping subject 7 reproduces the four WS breakfast evaluation means. The cell is honestly labelled as a search made after the fact, and it is suggestive only.
9. **[does not affect a conclusion] Inclusion criteria, cell 13.** 30 of 105 participants fall outside at least one stated criterion on Day 1 values. Keeping them is right, since the paper's n and F values need all 105. No sensitivity run is shown.
10. **[does not affect a conclusion] Inferred columns, `COLUMNS` in `wsdiet.py`.** `happy1` and `happy2` (and the other moods) are assumed to be before and after breakfast, with no table to check against. Swapping them would flip signs but leave every p-value unchanged. The second `D1chthir` column as Day 8 thirst is confirmed by its means (cell 8).
11. **[does not affect a conclusion] Claims file.**
    - `compliance-with-intervention` and `table3-hvlt-scores` have no criterion, so neither could be judged by a stated rule if data appeared.
    - I found no misreading of the paper that changes a test. The conflicts it flags are real: the energy sentence, "equivalent decline", and the sign of the control score.
    - Its suspicion of a misprint in the control activity interval is supported. Cell 16 gives a lower bound of 3693.4 against 3963.4 printed, which looks like transposed digits.

**Code checks that passed**
- `mixed_anova` matched independent per-contrast OLS on synthetic data for type III, type II and a covariate model.
- Its false-positive rate was 0.046 to 0.062 over 1,000 null simulations.
- `ancova` matched statsmodels, and `bootstrap_group` gave intervals close to the OLS interval.
- `compare_correlations` gives 2.42 and 2.35 from the printed coefficients.
- I found no hard-coded results; typed-in paper values are used only for comparison. There is no train/test step, so leakage does not arise, and the paper states no chance level.

## C. What I could not check

- **Workbook values.** I did not recompute anything from the data, as instructed. All outcomes rest on the notebook's printed outputs and my tests of the helper on synthetic data.
- **How `%Del Ret` was computed.** Trial and delayed-recall scores are not deposited, so no added output could settle this.
- **Averaging over six foods, and over two diary days.** Only the finished scores are deposited, so both must be taken on trust.
- **What the paper bootstrapped.** The text does not say. The F test and both bootstrap intervals agree, so the outcome does not depend on it.
- **Effect of ineligible participants.** The key ANOVAs, the ANCOVA and the correlations rerun without the 30 participants in cell 13 would have shown this.
- **Energy covariate overlap.** The range of breakfast energy by group, and a run with the day-varying covariate, would have shown how far the adjustment extrapolates.
