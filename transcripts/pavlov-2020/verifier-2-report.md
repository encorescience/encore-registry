**Basis.** I checked the notebook's printed outputs, the record, the README, `vwm.py`, the claims file, and the paper with its supplement. I did not re-run the notebook. Cell indices count from 0 in the current notebook. The cells cited in the record's round-1 reasons are those of the first notebook.

## 1. Outcomes and assumptions

I agree with all 28 outcomes: 22 reproduced, 6 partially reproduced, 0 not reproduced, 0 blocked. These are counted from the record and match the 28 claims in the claims file. Each follows from its criterion under the main reading.

| Claim | Agree | Reason |
|---|---|---|
| fig1b-accuracy-task-load | yes, reproduced | Cell 33: F 432.1 and 138.0; exact match with 156 rows |
| fig1b-task-load-interaction | yes, reproduced | Cell 36: F 22.7, η² 0.128; O4b alone is partial |
| fig1b-pairwise-conditions | yes, reproduced | Cell 39: 8 of 8 readings |
| figs1-evoked-response-early-delay | yes, reproduced | Cell 43: 3.93 and 0.96 against 0.55; narrow with the high-pass (1.19 against 1.11) |
| figs2-s4-roi-topography | yes, reproduced | Cell 46: all three bands, under O1a and O1b |
| fig2-theta-task-performance-interaction | yes, reproduced, fragile | Cells 50, 30: p = 0.0048; under 0.005 in 6 of 16 cleanings; 0.005 or more in 50 of 155 leave-one-out fits |
| fig2-theta-high-performers | yes, reproduced | Cell 53: 10.3 against 3.0; every reading agrees |
| fig2-theta-main-effect-task | yes, reproduced | Cell 56: -3.27, p = 0.0014; three artefact-rejected readings give "NOT reproduced" |
| fig2c-theta-executive-index | yes, partial | Cell 59: rho 0.200, p = 0.012 |
| figs5-theta-by-task-correlations | yes, partial | Cell 62: rho 0.167, p = 0.037 |
| theta-retention-no-correlation | yes, reproduced | Cell 65: p = 0.97 |
| theta-retention-load5-no-correlation | yes, reproduced | Cell 68: p = 0.92 |
| fig3-alpha-no-performance-effect | yes, reproduced | Cell 72: smallest p is 0.098 |
| figs3-alpha-task-hemisphere | yes, reproduced | Cell 75: 2.71 and 4.85, both in tolerance |
| fig4-beta-task-performance-interaction | yes, reproduced, fragile | Cells 85, 30: 1.37, p = 0.0014; under 0.005 in only 5 of 16 cleanings |
| figs5-beta-by-task-correlations | yes, partial | Cell 88: rho -0.169, p = 0.036 |
| fig4-beta-main-effect-task | yes, partial | Cell 91: intercept -10.19 is out of tolerance |
| figs4-beta-task-load-interaction | yes, reproduced | Cells 94, 30: -1.34, p = 0.0010; under 0.005 in 11 of 16. I withdraw my round-1 grade of partial |
| fig4c-beta-executive-index | yes, reproduced, sensitive | Cell 97: rho -0.250, p = 0.0017 |
| figs5-alpha-executive-index | yes, reproduced | Cell 78: p = 0.24; O1a fails (0.037) |
| theta-beta-indices-uncorrelated | yes, reproduced | Cell 101: p = 0.23 |
| bayes-two-predictor-model | yes, partial | Cell 104: 54.9 against 135.48 |
| residual-change-theta | yes, partial | Cell 108: rho 0.1965, p = 0.014 |
| residual-change-beta | yes, reproduced, at the edge | Cell 111: rho -0.2548; the tolerance starts at -0.252 |
| residual-change-alpha | yes, reproduced | Cell 114: p = 0.25 |
| alpha-load-modulation-no-correlation | yes, reproduced | Cell 81: p = 0.165 and 0.45 |
| tables4-reliability-eeg | yes, reproduced | Cell 118: 12 of 12 |
| tables4-reliability-accuracy | yes, reproduced | Cell 121: 4 of 4, with or without item reversal |

**Assumptions.** 25 outcomes carry `assumed: true`. Each states its assumptions in `deviations`.
- **Cleaning with the 500 µV ceiling: reasonable.** It was added with its effect known, and the record says so. Three results support it:
  - Any ceiling from 288 to 630 µV selects the same trials (cell 18).
  - Both beta outcomes also hold with no rule of 12 (cell 30).
  - Both hold whichever participant is left out, sub-038 included (cell 30).
- **Nine trials left in sub-038, Manipulation of 5 letters.** This departs from the paper's minimum of 12. It is stated.
- **Condition-averaged baseline: reasonable.** It was calibrated on the published tables, and this is stated.
- **O4a, the spike rule, the region rule and the residual score: reasonable and stated.**

**Claims file.** I found no misreading of the paper. The Table S1 to S4 values and the fallback procedure for the alpha model match the text.

## 2. Sentences checked

The numbers in all 28 conclusions match the outputs. Each record note repeats its conclusion, in the EEG claims usually with an added question to the authors. The Summary table matches the record. The following sentences are not supported or are incomplete.

**Not supported**
1. **README:** "the others are named in the notebook, which also gives every result without them". The reading without the 12 participants is missing for the evoked response (cell 43), the topography (cell 46), the EEG reliabilities (cell 118) and behaviour (cells 33, 36, 39, 121).
2. **README:** "Every EEG outcome rests on that assumption, and on a baseline averaged over the trials of a condition." The evoked-response outcome (cell 43) uses no power baseline, and its record entry lists none.
3. **Record, finding 5:** "the meaning of the trial codes is in the README alone". Cell 13 prints a `trial_type` column in the events file that describes the codes, for example "probe: 6R" and "Response: 6R: error".
4. **Record, response on fig3-alpha:** "A fit in R with lme4 and lmerTest, made outside the notebook, agrees too." No output shows this. It needs a file or should be removed.
5. **Record, responses on figs2-s4 and bayes:** O1a's earlier disagreement "came from the excluded trials". The inference is plausible, but the notebook has no O1a reading without the ceiling.

**Incomplete**
6. **Summary (cell 123):** "Theta and beta outcomes near the 0.005 level change with it. These are the Task by Performance interactions, the Task effect on theta, and the correlations of the beta index and of its residual score."
   - It omits the beta Task by Load interaction, which is partial at 150 µV, with analysed channels only and with EOG regression (cell 94).
   - It omits the theta index and theta residual score, which are reproduced at 75 µV (cells 59, 108).
   - Outside that sentence's scope, the alpha Task effect (cell 75) and the by-task correlations (cells 62, 88) also change.
7. **Cell 57:** "P is over the 0.005 level when…". This criterion has no partial band, so these three readings are "NOT reproduced" (cell 56). The conclusion should say so.
8. **Cell 63:** it gives p = 0.067 and 0.12 without saying that these are "not reproduced". It also omits four more artefact-rejected readings with that result: 150 µV, below 12 excluded, ICA r 0.5 and EOG regression (cell 62).
9. **Cell 29:** "Three terms have p-values near the 0.005 level under some reading." The Task effects on theta and alpha do too (cells 56, 75), and they are missing from the grid and the leave-one-out table.

**Could not be checked from the outputs**
- That the rest of the cleaning rule "was fixed before any claim was computed" (cell 15). It rests on a transcript I was not given.

**My round-1 reasons in the record.** They are my words, with the outcome and agreement stated correctly. Some entries add text from my problems list, and this is faithful. The record should say that their cell numbers refer to the first notebook.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Rule of 12 admits artefacts | Resolved: ceiling added, affected trials listed (cell 18), dependence stated in both beta conclusions |
| 2. Baseline chosen from published values | Resolved by disclosure (cell 25, Summary, record); the dependence itself remains |
| 3. Threshold outcomes sensitive to cleaning | Mostly resolved; see items 6 to 9 above |
| 4. Duplicate recording | Resolved |
| 5. Singular alpha model | Resolved: discussed, and the fallback structure is fitted (cell 28) |
| 6. Mixed-model validation | Largely resolved: statsmodels and exact tests agree (cell 28). For the singular alpha fit, statsmodels was started from the author's own optimum, and its Satterthwaite p-values have no check in the notebook |
| 7. Clock of 12 participants | Resolved as a reading for most claims; not for those in item 1 |
| 8. sub-090 amplitude | Resolved: three rejected trials (cell 8) |
| 9. Item reversal | Resolved (cell 121) |

**What remains that bears on a conclusion**
- The Summary's list of cleaning-sensitive outcomes is incomplete (item 6).
- The theta Task conclusion understates that three readings do not reproduce it (item 7).
- The theta by-task conclusion understates the same for its readings (item 8).
- The paper's component and epoch selection and its baseline remain unknown. Only the authors can settle these.

None of these changes an outcome.

## 4. Critical findings

One finding is rated `critical`: **number 1**, sub-146 and sub-149 as one recording deposited as two participants.

- **Shown by the named cell:** yes. `finding-duplicate-recording` is cell 11. It prints identical EEG checksums and events identifiers for the two, and equal sex, age and all six accuracies. Only `orig_ID` differs (176 and 179).
- **Versions:** the EEG and events duplication is printed for 1.0.0, 1.0.1 and 1.0.2. Cell 12 shows that `participants.tsv` is the same file in all three. No `fixed_in` is given, which is right, as 1.0.2 still has the problem.
- **ANOVA sentence:** "obtained exactly with both rows" is shown in cells 33 and 36, not in cell 11. That the copy was in the paper's behavioural analysis is a sound inference from that match.
- **Rating:** `critical` is right. One recording is deposited as two, and nothing in the files flags it.

I would not raise any other finding to `critical`.
