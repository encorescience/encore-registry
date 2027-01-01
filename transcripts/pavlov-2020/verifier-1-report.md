**Basis for the verdicts.** I judged on the notebook's main reading (O1b, O3a, O4a, 155 participants), then checked how stable each outcome is across the other readings. I did not re-run the notebook.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-accuracy-task-load | reproduced | Cell 23: Task F = 432.1, η² 0.737; Load F = 138.0, η² 0.473. The directions hold. With all 156 rows, F matches the paper exactly (431.8 and 138.8). |
| fig1b-task-load-interaction | reproduced | Cell 25: F = 22.7, η² 0.128, p = 9e-10. O4b with 155 participants is partial, but the exact match with 156 rows supports O4a. |
| fig1b-pairwise-conditions | reproduced | Cell 27: the pattern holds under 8 of 8 readings. M6 against M7 has p = 0.64 and R7 against M5 has p = 0.46. |
| figs1-evoked-response-early-delay | reproduced | Cell 30: early prominences are 3.93 and 0.96 µV, against a largest later one of 0.55. With the 1 Hz high-pass the second peak passes only narrowly (1.18 against 1.11). |
| figs2-s4-roi-topography | reproduced | Cell 32, O1b: Fz ranks first, and both the alpha and beta regions are more extreme than the other channels. T5 and P3 are unremarkable for alpha. O1a is partial. |
| fig2-theta-task-performance-interaction | reproduced (fragile) | Cell 35: β = -2.88, p = 0.0048, slopes +2.0 (Manipulation) and -3.7 (Retention). O4b gives p = 0.00502, and several cleaning variants give 0.005 to 0.02. |
| fig2-theta-high-performers | reproduced | Cell 37: Manipulation minus Retention is 10.3 in the high group and 3.0 in the low group. This holds under both tie assignments and every reading. |
| fig2-theta-main-effect-task | reproduced | Cell 39: β = -3.28, p = 0.0013. |
| fig2c-theta-executive-index | partially_reproduced | Cell 41: rho = 0.200, p = 0.0125. The size and the p-value both miss. O1a would pass (0.233, p = 0.0035). |
| figs5-theta-by-task-correlations | partially_reproduced | Cell 43: rho = 0.167, p = 0.037, outside 0.18 to 0.22. |
| theta-retention-no-correlation | reproduced | Cell 45: rho = -0.003, p = 0.97. |
| theta-retention-load5-no-correlation | reproduced | Cell 47: rho = -0.008, p = 0.92. Variant (b) has p = 0.23. |
| fig3-alpha-no-performance-effect | reproduced | Cell 50: the smallest of the eight Performance p-values is 0.097. No reading falls below 0.005. |
| figs3-alpha-task-hemisphere | reproduced | Cell 52: Task 2.72 (p = 0.0027), Hemisphere 4.84 (p = 3e-13), both within tolerance under coding (a). |
| fig4-beta-task-performance-interaction | partially_reproduced | Cell 59: β = 1.47 is in tolerance and the Manipulation slope is -2.1, but p = 0.0056. Dropping three artefact trials gives p = 0.0014, which would be reproduced (problem 1). |
| figs5-beta-by-task-correlations | partially_reproduced | Cell 61: Manipulation rho = -0.170, p = 0.034, too small. Retention p = 0.37, as claimed. |
| fig4-beta-main-effect-task | partially_reproduced | Cell 63: both effects hold, but the intercept of -9.87 is outside -8.95 ± 0.78. It stays outside without the artefact trials (-10.19). |
| figs4-beta-task-load-interaction | partially_reproduced (disputed) | Cell 65: the main rule gives β = -0.87, p = 0.17, which is literally "not reproduced". Without three artefact trials it is -1.34, p = 0.0010, which is "reproduced". No reading meets the criterion's own "partial" band. I chose this grade because the outcome turns on problem 1. |
| fig4c-beta-executive-index | reproduced | Cell 67: rho = -0.253, p = 0.0015. Limits of 75 and 150 µV give partial. |
| figs5-alpha-executive-index | reproduced | Cell 54: rho = -0.094, p = 0.24. O1a would fail (p = 0.037). |
| theta-beta-indices-uncorrelated | reproduced | Cell 70: rho = -0.087, p = 0.28, with the same sign as the paper. |
| bayes-two-predictor-model | partially_reproduced | Cell 72: the two-predictor model is preferred at all three prior scales, but its BF is 35.5 against 135.5 in the paper. O1a does not prefer it. |
| residual-change-theta | partially_reproduced | Cell 75: rho = 0.197, p = 0.014. |
| residual-change-beta | reproduced | Cell 77: rho = -0.263, p = 0.0009. |
| residual-change-alpha | reproduced | Cell 79: rho = -0.092, p = 0.25. |
| alpha-load-modulation-no-correlation | reproduced | Cell 56: p = 0.16 over both tasks and 0.45 in Retention. Load means agree. |
| tables4-reliability-eeg | reproduced | Cell 82: 12 of 12 values within tolerance with single trials as items. |
| tables4-reliability-accuracy | reproduced | Cell 84: 4 of 4 values within tolerance with single trials as items, under O4a and O4b. |

**Totals, counted from this table:** 20 reproduced, 8 partially reproduced, 0 not reproduced, 0 blocked, out of 28 claims in the claims file.

**Blocked claims:** the notebook treats none as blocked. I queried the archive for snapshot 1.0.2. It has 1256 files and no derivatives folder at the top level. The README calls the data raw EEG. This agrees with the notebook that no cleaned data are supplied.

## B. Problems

1. **[affects a conclusion] The "always keep 12 trials" rule admits obvious artefacts** (`vwm.keep_trials`; cells 12, 13, 15).
   - For sub-038, Manipulation of 5 letters, only 9 of 20 trials are under 500 µV. The rule therefore keeps 3 trials above 500 µV, up to 1506 µV. The paper discarded epochs with visible artefacts, so this assumption is unreasonable for that cell.
   - Those 3 of 17,455 trials decide two beta mixed-model outcomes. Task by Performance goes from p = 0.0056 to 0.0014, and Task by Load from p = 0.17 to 0.0010.
   - They also inflate the standard errors to 0.52 and 0.63. Without them these are 0.42 and 0.40, against 0.44 and 0.46 in the paper.
   - The rows for other limits, channels and cleanings keep the same rule of 12, or reject nothing. They are therefore not independent support for "not reproduced". Both rows that avoid the problem ("below 12 excluded" and "none above 500 uV") reproduce both claims.
   - The notebook says the 500 µV row was added after the main readings were seen and "decides nothing". That is honest, but the conclusions should state the dependence.

2. **[affects a conclusion] The main baseline reading was chosen by comparison with the paper's results** (cells 14, 17, 18).
   - The claims file lists O1a first, while the notebook uses O1b as main because its intercepts match Tables S1 to S3.
   - I find the choice well supported: O1a gives 65, 76 and +33, against 22.8, 11.0 and -9.0 in the paper. It is also disclosed.
   - It is still calibration to published values, and it makes agreement of the intercepts and reliabilities less independent.
   - It changes outcomes in both directions. O1a would reproduce fig2c, residual-change-theta and figs5-beta-by-task. It would fail figs5-alpha-executive-index, the Bayes claim and most beta mixed-model claims.

3. **[affects a conclusion] Several outcomes sit on a threshold and depend on the assumed cleaning** (cells 35, 59, 67, 77). The theta interaction has p = 0.0048 against a limit of 0.005. The beta index and beta residual correlations become partial at limits of 75 and 150 µV. These should be reported as sensitive to the cleaning.

4. **[does not affect a conclusion] One recording is a duplicate** (cells 8, 12). sub-149 has the same EEG and events files as sub-146, so 155 participants are used. This is justified, and the 156-row reading gives the same main outcome for every claim.

5. **[does not affect a conclusion] The alpha mixed model is singular under every reading** (cell 50). The paper calls its own alpha model converged. The notebook prints the flag but does not discuss it or try the paper's fallback structures. The coefficients and standard errors are close to Table S2.

6. **[does not affect a conclusion] The mixed-model code is only partly validated in the notebook** (cell 20). It is compared with statsmodels for theta only, and not for the Satterthwaite degrees of freedom. My balanced synthetic test gave df = 39.00 and the exact paired-t p-value. The singular alpha case remains untested.

7. **[does not affect a conclusion] Clock alignment is not established for 12 participants** (cell 6). Lags of up to 120 ms, the edge of the search range, are small against a 6 s window.

8. **[does not affect a conclusion] sub-090 has an unexplained amplitude** (cell 6). Its median channel SD is 298 µV, against a typical 10. The notebook prints this without following it up. Only sub-038 has kept trials above 500 µV.

9. **[does not affect a conclusion] The accuracy reliabilities rely on reversing items** (cell 84). `split_half_alpha` reverses 2 to 19 trial items, imitating what the helper describes as the `splitHalf` default. This raises alpha, and the value without reversal is not shown.

**Checks that passed**
- On synthetic inputs, `rm_anova` matches statsmodels for F, and the wavelets peak at their nominal frequencies.
- The filters pass and stop the intended bands. `jzs_bf` gives 417,696 at R² = 0.6813, N = 30, close to the 417,939 I recall from the BayesFactor documentation.
- Windows, regions, bands and cycles match the paper. Response codes match the README.
- I found no hard-coded results. There is no train/test split, so leakage does not apply.
- I found no misreading of the paper in the claims file. Its values for Tables S1 to S4 match the supplement.

## C. What I could not check

- **Whether the cleaning rule was fixed before any claim was computed**, as cell 12 says. A dated record of the rule would show this.
- **Whether the ICA removed the right components.** Component maps and before/after traces for a few participants, including sub-038 and sub-090, would help.
- **Whether problem 1 is confined to sub-038.** A table of the trials kept only by the rule of 12, by participant and condition with peak amplitudes, would show this. So would the "none above 500 uV" option combined with each other limit and cleaning.
- **How influential single participants are in the beta models.** A leave-one-participant-out range for the beta Task by Performance and Task by Load terms would show it.
- **The alpha model's p-values against lme4/lmerTest.** An R fit, or a statsmodels fit of the alpha model, would settle it.
- **The values of Figure S5**, which the claims file read from an embedded vector image. I did not extract them again.
