**Verifier report, round 2: shalamberidze-2025-01**

Cell numbers are 0-based indices of the present notebook. I did not download data or re-run the notebook. I recomputed the base-reading Fz, Pz and combined models, their Bayes factors, the oscillation asymmetry model and the F8-F7 (eyes open, EO) correlations from the per-participant values in cell 22. I also recomputed the fits without sub-1033 and without the four participants with more than 20% of components removed. All agree with the printed outputs to rounding.

## 1. Outcomes and assumptions

The claims file and the attempt record each hold the same 30 claims: 28 reproduced, 2 partially reproduced, none not reproduced or blocked. **I agree with all 30.**

| Claims | Agree | Assumption (`assumed: true`) stated and reasonable? |
|---|---|---|
| fz-osc-model, fz-osc-theta-eo, fz-osc-alpha-eo, fz-osc-eyes-open-not-closed, pz-osc-model-not-significant, pz-osc-alpha-eo, combined-osc-model, combined-osc-theta-fz-only | yes, reproduced | Yes. First readings of A, B and E, plus sensors (H). |
| fig4a-alpha-eo-fz-correlations, fig4b-theta-not-correlated, fig5a-8hz-follows-alpha | yes, reproduced | Yes, same as above. |
| table3-alpha-eo-pz-correlations | yes, partially reproduced | Yes. It depends on keeping the first background fit: STAI has p = 0.051 there and 0.041 to 0.044 in the six other close fits (cell 18). |
| fz-power-model, fz-power-theta-eo, fz-power-alpha-eo, pz-power-model, pz-power-alpha-eo, combined-power-model, combined-power-theta-fz, asymmetry-power-model-not-significant | yes, reproduced | Yes. C2 with D1' was chosen by fit, which is disclosed. Table 4, kept out of the choice, supports it (RMS 0.002, best of 72; cell 17). |
| pz-alpha-eo-bayes-inconclusive | yes, reproduced | Yes. The beta binomial prior matches the paper's power factors to 0.01 (cell 63). |
| combined-theta-fz-bayes | yes, partially reproduced | Yes, same prior. |
| fig3-reliability-plateau | yes, reproduced | Yes. The conclusion says the test is weak. |
| asymmetry-osc-model-not-significant, table5-lateral-asymmetry-bis, table5-lateral-asymmetry-fffs-only | yes, reproduced | Yes. The plain difference (I2) contradicts the Methods' formula, but the Table 4 note and the fit support it (cell 109). |
| pz-less-variance-than-fz, combined-pz-alpha-drops-out, fig5-sign-by-frequency, asymmetry-power-no-correlation | yes, reproduced | Not marked `assumed`. That is right, since the outcome is the same under every reading shown (cells 66, 84, 102, 124). |

I found no misreading of the paper by the claims file that changes an outcome. Every quote is in the paper's text.

## 2. Sentences against outputs

The 30 record notes repeat the notebook's "**Result:" conclusions, apart from the added questions to the authors. All 30 round-1 reasons in the record match my own wording exactly. The README table matches the outcomes.

**Not supported, or overstated**

- **Cell 90 and the fig3 note:** "With contiguous stretches and fixed participants only theta EO passes." Cell 87 prints only `partially_reproduced` for these rows, not which predictor passes. It also applies only to the interval of the betas and to separate models. With the interval of the mean the result is not reproduced, and with Fz and Pz together it is reproduced.
- **Cell 25:** "Leaving out the participants with a large SD keeps every main effect at Fz." In cell 24, theta with eyes closed (EC) at Fz in the combined power model has p = 0.051 under the cut on SD above 1 Hz. It is one of the two predictors tested by combined-power-theta-fz.
- **Cell 0:** "The newer 1.1.0 changes no EEG file and no score". No cell prints this comparison.
- **Findings 1 and 2** list version 1.1.0, but cells 12 and 10 read only 1.0.0.
- **Finding 3** says the README also names the wrong questionnaire and that 1.1.0 fixes it. Cell 13 shows this for `phenotype/bis.json` only.
- **Finding 6** (participants left out are not mentioned in the README) names no cell, and no output shows it.

**True but incomplete**

- **Cell 79, combined-power-model:** "It is not significant with untransformed power (p = 0.087) or a Cz reference". It also fails under H2 with first-reading power (p = 0.050, `not_reproduced`, cell 78).
- **Cell 76, combined-theta-fz-bayes:** the readings that lower the outcome are named, but not those that raise it. Under A2 (3.20) and E2 per condition (3.09) the claim would be reproduced (cell 75).
- **Cell 122, table5-lateral-asymmetry-fffs-only:** it does not say that, with the plain difference, the claim also fails under F2 and H2 (cell 121). Under F2 the pattern reverses: J-FFFS p = 0.065, J-BIS p = 0.025.
- **Cell 25:** it says nothing about the last column of cell 24, participants with more than 20% of components removed. See section 3.

Every other sentence of the conclusions, Summary, README and notes that I checked agrees with the outputs.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Asymmetry formula | Resolved. Both Table 5 conclusions open with it, and the nine correlations without the tested pair give the same answer (0.011 against 0.139). |
| 2. Power reading chosen by fit | Resolved. Disclosed, checked on Table 4, and the first-reading outcomes are given (cell 126). |
| 3. Different rule for the two measures | Resolved. One rule is stated and eight fits are compared. The authors' exact fit remains unknown, which is stated. |
| 4. Plateau test | Resolved. Segment lengths, open details, start points and shuffled scores were run. All 200 shuffles pass from 30% or 50% (cell 89). |
| 5. One influential participant | Resolved. sub-1033 is named and its effect given in each theta model. |
| 6. Pz interpolated | Resolved as far as the data allow. |
| 7. Exclusion rule | Partly resolved. The component part has a result that is not discussed (below). |
| 8. Unstandardised coefficients | Resolved (cells 45, 46). |
| 9. Intermediate power reading | Resolved (D1''). |
| 10. BIS items | No change was needed. |
| 11. Number excluded | Resolved. |
| 12. Large amplitudes | Resolved, apart from the overstated sentence in cell 25. |

**What remains that bears on a conclusion**

1. **The paper's own 20% component rule.** Four participants with BIS exceed it: sub-1046, sub-1049, sub-1056 and sub-1064. No conclusion mentions what happens without them. The outcomes stand, because the paper's n of 46 includes them, but the conclusions should say the following.
   - Cell 24 prints that the Pz oscillation model becomes clearly significant (p = 0.006), against pz-osc-model-not-significant.
   - Cell 24 also prints that neither theta predictor of combined-power-theta-fz stays significant (p = 0.187 and 0.094).
   - My recomputation from cell 22 adds that alpha EC becomes significant in three models: Fz oscillations (p = 0.004), Pz oscillations (0.008) and Pz power (0.015). "Eyes open, not closed" and both "only significant predictor" claims at Pz would then not hold in full.
2. **The sentences in section 2** on the plateau, combined-power-model, combined-theta-fz-bayes and the J-FFFS claim need correcting or completing. None changes an outcome.
3. **Only the authors can settle** the background fit, the sensors, the asymmetry formula and how Figure 3 was sampled. The paper's figures were not supplied, so the plots remain uncompared.

## 4. Critical findings

**No finding is rated `critical`,** and I would not raise any to it.

The nearest is finding 1 (five cleaned files start 6.0 to 31.3 s late, `finding-cleaned-start`). Cell 12 shows the offsets in 1.0.0. The onsets in `events.tsv` are silently wrong for the cleaned data, but the cleaned `.set` headers hold the correct beeps and the file lengths differ. The files therefore do show the problem, and `major` is right.
