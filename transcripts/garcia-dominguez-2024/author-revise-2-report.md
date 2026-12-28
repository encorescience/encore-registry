All 23 outcomes stay as verified. The round-2 verifier agreed with every one, so nothing goes under `proposed`. I re-ran the entry with `python tools/entry.py all entries/garcia-dominguez-2024`; the notebook passes in 11 s and `tools/entry.py check` reports 0 errors.

**Outputs added**
- The comorbidities-not-associated, table1-covid-features and steroids-not-associated cells now also show the adjusted fits with the 1804 year of onset kept in. Before, only the six reg- cells showed this, so the claim that keeping 1804 "changes no outcome" rested on round-1 outputs for these three claims.
- The new outputs support that claim:
  - **Comorbidities:** the number of the four comorbidities with p < 0.05 is the same in each reading.
  - **Table 1 features:** at most 4 of the 5 parts hold, as before.
  - **Steroids:** p ranges from 0.070 to 0.81, none below 0.05.
- Their deviations now point to these outputs.
- Fisher's p in the regression variants now prints to three significant figures, so reg-icu shows 7.12e-09 where it showed 0.0.

**Text corrected (notebook, record notes and findings)**
- **reg-icu:** Fisher's p is "about 7e-9", not "below 1e-9".
- **reg-neuromuscular:** the other six readings give p 0.17 to 0.67, not 0.18 to 0.67.
- **reg-hypertension:** the B values are "a tenth to a fifth" of the paper's 1.11.
- **steroids-not-associated:** the HC3 p is below 0.05 for only the two one-predictor readings (0.0124 and 0.008). With covariates it is 0.087 and 0.070.
- **demographics-not-associated:** the p-values are now "within 0.01 of the paper's", since BMI is 0.177 against the printed 0.17.
- **ms-type-not-associated:** 0.739 is now "the nearest to 0.73", no longer "equal to two decimals".
- **covid-status-counts and finding 8:** the abstract's percentages are close to 223 and 60 over 1141, which give 5.26% against the printed 5.25%.
- **Summary:** it no longer says every printed count is in the file. It names the exceptions: sore throat, 208 and 49, and the 148 that needs a ninth flag. Of the shifted symptom rows, it now cites only the two whose p equals Fisher's test, 0.163 and 0.003.
- **Lung disease:** Fisher's test gives 0.476 against the printed 0.47. This is corrected in the summary, the comorbidities notes and finding 10.

**Recorded**
- Round 2 is under `verifications`: all 23 agreed, with the verifier's reasons and my responses.
- No finding is rated `critical`, so the round has no `findings` list. The verifier's view that finding 1 is rightly `major` is noted under `reviewed`.

**Not done**
- The verifier noted that reg-hypertension, reg-ckd and reg-neuromuscular hold only on the OLS t-test. Their outcomes stand because the criterion fixes OLS, and the notes already say this.
- The verifier raised no new misreading of the paper. The two reader questions from round 1, Table 1's shifted rows and the unmarked Fisher p-values, are already in `questions/garcia-dominguez-2024.yaml`, so nothing was added.
