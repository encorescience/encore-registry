**A. Outcomes**

The claims file holds 30 claims. My count is 28 reproduced, 2 partially reproduced, 0 not reproduced and 0 blocked. "Adopted" means the reading the notebook chose for power (A1, C2, D1′, F1) or for Pepisode asymmetry (I2).

| Claim | Outcome | Reason |
|---|---|---|
| fz-osc-model | reproduced | F(4,41) = 5.05, p = 0.002, R2 0.330, adj. 0.265, within tolerance (cell 21). Significant under all nine readings; two miss tolerance. |
| fz-osc-theta-eo | reproduced | Beta 0.331, p = 0.016 (cell 24). Fragile: p rises to 0.138 when one participant is left out, and it fails under H2 (p = 0.066). |
| fz-osc-alpha-eo | reproduced | Beta -0.458, p = 0.001 (cell 26). Negative and significant in every reading and every leave-one-out fit. With only recorded Fz (n = 30), p = 0.081. |
| fz-osc-eyes-open-not-closed | reproduced | EO p = 0.016 and 0.001; EC p = 0.718 and 0.063 (cell 28). Alpha EC becomes significant under A2, E2 per condition and H2. |
| fz-power-model | reproduced | Adopted: F = 3.96, p = 0.008, R2 0.279, adj. 0.208 (cell 30). The first reading also reproduces it. |
| fz-power-theta-eo | reproduced | Adopted: beta 0.930, p = 0.019 (cell 32). First reading: beta 0.731, only partial. |
| fz-power-alpha-eo | reproduced | Adopted: beta -0.945, p = 0.002 (cell 34). First reading: -0.786, only partial. |
| pz-osc-model-not-significant | reproduced | p = 0.060, R2 0.194 (cell 36). Significant under A2 and both E2 readings. |
| pz-osc-alpha-eo | reproduced | Beta -0.394, p = 0.032, smallest other p 0.221 (cell 38). |
| pz-power-model | reproduced | Adopted: p = 0.037, R2 0.216, adj. 0.139 (cell 40). First reading: p = 0.055, not reproduced. |
| pz-power-alpha-eo | reproduced | Adopted: beta -1.039, p = 0.013, others 0.158 or more (cell 42). First reading: partial. |
| pz-alpha-eo-bayes-inconclusive | reproduced | BF 2.30 and 2.76 with the beta binomial prior (cell 44). With the uniform prior they are 3.63 and 4.25, not reproduced. |
| pz-less-variance-than-fz | reproduced | Adj. R2 0.139 against 0.265 and 0.208 (cell 46). Holds in every reading; the difference is untested. |
| combined-osc-model | reproduced | p = 0.015, R2 0.378, adj. 0.244 (cell 48). |
| combined-osc-theta-fz-only | reproduced | Beta 0.421, p = 0.011, others 0.156 or more (cell 50). Fails under H2. |
| combined-theta-fz-bayes | partially_reproduced | BF 3.77 is the only one above 3 (next 2.42), but lies outside 3.26 ± 0.326 (cell 52). |
| combined-power-model | reproduced | Adopted: p = 0.014, R2 0.382, adj. 0.248 (cell 54). |
| combined-power-theta-fz | reproduced | Adopted: betas 1.069 (p = 0.029) and -1.410 (p = 0.023) (cell 56). No other reading fully reproduces it. |
| combined-pz-alpha-drops-out | reproduced | p = 0.429, against 0.013 at Pz alone (cell 58). Holds in every reading. |
| fig3-reliability-plateau | reproduced | Both predictors level off under the first reading, for all five seeds (cell 60). Weak test; see B4. |
| fig4a-alpha-eo-fz-correlations | reproduced | r = -0.374, -0.308, -0.359, all p < 0.05 (cell 63). |
| table3-alpha-eo-pz-correlations | partially_reproduced | All three r are within tolerance, but STAI has p = 0.051 (cell 66). |
| fig4b-theta-not-correlated | reproduced | 0 of 12 significant; Fz theta EO with BIS r = 0.257, p = 0.085 (cell 68). Significant under A2, both E2 and F2. |
| fig5-sign-by-frequency | reproduced | Readings (a) and (b) both hold at Fz EO (cell 70). The signs reverse with eyes closed. |
| fig5a-8hz-follows-alpha | reproduced | r at 8 Hz is -0.038, nearer alpha (-0.322) than theta (0.275) (cell 73). Fails under A2, both E2 and F2. |
| asymmetry-osc-model-not-significant | reproduced | I2: model p = 0.088, smallest predictor p 0.081. I1 also reproduces it (cell 78). |
| asymmetry-power-model-not-significant | reproduced | p = 0.564, smallest predictor p 0.207 (cell 80). Fails under H2. |
| table5-lateral-asymmetry-bis | reproduced | Only under I2: r = -0.339, p = 0.021. Under the Methods' formula, I1, r = -0.004 (cell 82). |
| table5-lateral-asymmetry-fffs-only | reproduced | Only under I2: J-FFFS r = -0.370, p = 0.011; J-BIS r = -0.236, p = 0.114. Under I1 both are about 0 (cell 84). |
| asymmetry-power-no-correlation | reproduced | 0 of 12 significant in every reading, smallest adopted p 0.231 (cell 86). |

The notebook treats no claim as blocked, so there was no blocked claim to check. I queried the archive listing anyway. Snapshot 1.0.0 has raw and cleaned EEG for 51 participants and the score files. It has no deposited power or Pepisode values, and its only code file is a BIDS conversion script.

**B. Problems**

1. **[affects a conclusion] Table 5 asymmetry depends on I2 (cells 75, 76, 82, 84).**
   - The paper's Methods, and the claims file's first reading, define the quotient as ln(right) minus ln(left). Under that formula both Table 5 claims are not reproduced in any of the nine readings.
   - I2 is reasonable: the note to Table 4 supports it, and it fits 13 printed values with RMS 0.018, against 0.195 for I1.
   - The 13 values are not all independent of the tested one. They include the Table 4 beta for F8-F7 EO with BIS.
   - The conclusion must say that the finding does not hold under the paper's stated formula.

2. **[affects a conclusion] The power reading was chosen by its fit to the paper's results (cells 17, 18, `ADOPTED`).**
   - 54 combinations were compared with nine printed betas. Cell 16 calls these untested by any claim, but they come from the same regressions as the tested betas and R2, so agreement on the tested values is partly built in.
   - The identification is convincing: RMS is 0.003, the next best is 0.050, and all 16 Fz and Pz power Bayes factors and betas I compared agree to rounding or nearly so. It is disclosed as an assumption.
   - Under the claims file's first reading, pz-power-model is not reproduced, and fz-power-theta-eo, fz-power-alpha-eo, pz-power-alpha-eo, combined-power-theta-fz and the Pz Bayes claim are partial. The conclusions should state this.

3. **[affects a conclusion] The selection rule differs between measures (cells 17, 18).**
   - For power the best-fitting reading is adopted. For Pepisode the best fit is E1′ (RMS 0.022), but the first reading (0.029) is kept.
   - Under E1′, table3-alpha-eo-pz-correlations becomes reproduced (STAI p = 0.042) and pz-alpha-eo-bayes-inconclusive becomes partial (2.70).
   - Keeping the first reading is defensible, but those two outcomes depend on it. Pepisode also never matches as exactly as power, so some detail of the authors' pipeline is still unidentified.

4. **[affects a conclusion] The plateau test hardly discriminates (cell 60, `levelled`).**
   - From the printed table, both predictors already pass rule (a) from 10%. The result therefore supports stable betas, not a specific 30 to 50% range.
   - With intervals of the mean, most readings give not or partially reproduced. With contiguous blocks and fixed participants the result is partial.
   - Details A, B, E, F and H were not varied here, though the criterion says they apply. The 1 s segment length was not varied either.

5. **[affects a conclusion] Theta EO at Fz rests heavily on one participant (cells 21, 64).** Leave-one-out p reaches 0.138, and the scatter shows one isolated point at Pepisode 0.24 and BIS 48. The notebook does not name the participant or give the beta without them. The criterion's outcome stands, but robustness should not be claimed.

6. **[affects a conclusion] Pz is mostly interpolated (cells 10, 11).** Pz was rejected and spline-filled in 38 of the 46 participants with BIS, and Fz in 16. The notebook says so. No Pz result is shown for recorded sensors only, and with 8 participants it could not be informative.

7. **[does not affect a conclusion] The deposited data conflict with the paper's exclusion rule (cell 10).** 49 of 51 participants have more than 20% of sensors rejected, and 5 have more than 20% of components removed. Using the deposited sample is still right, since n is 51 and 46 and the score means match.

8. **[does not affect a conclusion] Unstandardised power coefficients differ from the text (cells 30, 32, 34).** The notebook gives 15.26 (theta) and -16.86 (alpha); the paper prints 17.26 and -15.26. The theta value equals the paper's alpha magnitude, so the paper may have swapped the two. The outputs do not remark on it. The claims file's detail D infers predictor SDs from these printed numbers, so that inference may rest on a misprint.

9. **[does not affect a conclusion] An intermediate power reading was not run (`measure_subject`, `band_table`).** D1′ takes the logarithm before averaging over time as well. The claims file describes only averaging over band and phases. The log of each phase's time-averaged power was not tried. The near-exact match of D1′ makes this moot.

10. **[does not affect a conclusion] BIS item list (cell 13).** The deposited totals use item 1, not the item 2 that the paper and claims file list. The item-level evidence comes from snapshot 1.1.0, not the pinned 1.0.0. The notebook reports this correctly.

11. **[does not affect a conclusion] Wording in cell 0.** It says 18 participants were excluded; the paper says 17. The figure 18 is 69 less 51, an inconsistency in the paper that the claims file notes.

12. **[does not affect a conclusion] Large amplitudes were not examined (cells 3, 5).** Pz SD reaches 734 µV in sub-1027. The notebook says the cause was not looked into, and no sensitivity check was run.

**Code checks**
- On synthetic input, `wavelet_power` equals direct convolution, `detect` keeps runs exactly at the threshold length, and a 24 s burst at 10 Hz gives Pepisode of about 0.52 in the right phase only.
- The 0.1 s bins average back to the band Pepisode. `ols` coefficients match the normal equations, and `jzs_log_bf` matches independent quadrature.
- Bands, windows, beep indexing, sample sizes and two-sided tests follow the claims file. I found no hard-coded result: printed paper values enter only comparisons, tolerances and the reading selection above. There is no train/test split, so leakage does not arise.
- Every claim quote is in the paper text. I found no misreading by the claims file that changes an outcome.

**C. What I could not check**

- **EEG-derived values.** I did not download the recordings or re-run the notebook. A per-participant table of band power and Pepisode by electrode and condition would let the regressions be recomputed.
- **The influential participant (B5).** Needed: the leave-one-out table with participant IDs, betas and p-values, including the correlations.
- **High-amplitude recordings (B12).** Needed: the main models without the participants with extreme SD.
- **The remaining Pepisode mismatch (B3).** Needed: further background-fit variants, such as a fit over the 48 s windows only, compared with the printed values.
- **Plateau sensitivity (B4).** Needed: the outcome with other segment lengths, the other open details, and start points of 10% and 20%.
- **Sensor choice.** The paper lists no sensor numbers. E21 for Fz is supported only by its fit to printed values and the net maker's table, and several outcomes change under H2.
- **The paper's figures.** Only the text was supplied, so Figures 2 to 6 could not be compared with the notebook's plots.
