## A. Outcomes

There are 20 claims in the claims file: I judge 18 reproduced and 2 partially reproduced. None is blocked.

| Claim | My outcome | Reason |
|---|---|---|
| sex-table-link | reproduced | Cell 20: all 18 IDs match, all shared columns are equal in 18 of 18 rows, and there are 12 M and 6 F. The Methods and the PhysioNet page say 10 M and 8 F, and that conflict is unresolved. |
| table1-cohort | reproduced | Cell 22: under the code reading every median matches Table 1 (36.50, 222.5, 187.22, 105.5, 169, 15.0; 12 males). Under the Methods' 5-breath definition VO2max is 40.86, outside 36.5 ± 3.65. The criterion accepts either reading. |
| cleaning-fractions | partially_reproduced | Cell 24: step 1 is 0.0211% (within). Step 2 is 0.0231% (just outside ±0.002, though it rounds to 0.02). Step 3 is 0.650% over 15 passes, or 0.405% for one pass, and both are outside 0.45–0.55. No single reading puts all three within tolerance. |
| rr-count | reproduced | Cell 26: the median after cleaning is 2726.0 [2432.75, 3547.5], an exact match. The raw median is 2749.5. |
| detrending-r2 | reproduced | Cell 28: the HR fit has median R2 0.975 [0.964, 0.980], and RR has 0.9165 [0.889, 0.932]. Both are within ±0.097. Neither quartile pair matches the paper's [0.91, 0.98]. |
| sdrr-points | reproduced | Cell 31: median 22 [19.5, 28]. The upper quartile matches the response letter's 28, not the 26 printed in the paper. |
| table2-model1-best | reproduced | Cell 33: model 1 has the lowest AIC and BIC in both fits, and all 12 values are within 10%. Most match to the unit. |
| fig3-hr-aligns | reproduced | The redrawn figure (cell 35) shows the three patterns and matches the repository's fig3.tiff. "Align nicely" is generous: above 170 beats/min the mean log residual is +0.56. |
| model1-pooled-coefficients | reproduced | Cell 37: b = 1324.9 ms, tau = 19.60, both p far below 0.0001. |
| table3-tau-vo2max | reproduced | Cell 41: r = −0.598, p = 0.0087 (absolute VO2max, code windows). The all-window and 5-breath absolute readings also pass. Per kg the correlation is absent (r = −0.09 to −0.25, p ≥ 0.31). |
| table3-tau-map | reproduced | Cell 43: r = −0.620, p = 0.0060. All four readings are within tolerance with p < 0.05. |
| table3-tau-pvt1 | reproduced | Cell 45: r = −0.527, p = 0.0245. With all windows, r = −0.508, p = 0.032. |
| table3-tau-pvt2 | reproduced | Cell 47: r = −0.470, p = 0.0488, which rounds to 0.05. It passes only with the code's windows; with all windows p = 0.062. |
| table3-tau-peakhr | reproduced | Cell 49: r = −0.027, p = 0.914. |
| table3-tau-hrr | reproduced | Cell 51: r = 0.505, p = 0.0325. It passes only with the code's windows; with all windows r = 0.434, p = 0.072. |
| table3-b-no-linear | reproduced | Cell 53: 0 of 6 are significant, and every r matches Table 3 to two decimals. |
| b-rank-correlation | partially_reproduced | Cell 55: all four rho are positive with p < 0.05. PVT2 is 0.544, below the 0.576 lower limit, under every reading. The best combination has 3 of 4 within tolerance. |
| males-tau-correlations | reproduced (narrow reading only) | Cells 57–58: male r = −0.676 (p = 0.016) and −0.656 (p = 0.020), with no other significant result among the four Methods indices. Over all of Table 3 it fails, because male tau–HRR has r = 0.651, p = 0.022. |
| fig4-sensitivity-order0 | reproduced | Cell 61: for sizes 51–101, 26 of 26 are negative and 23 of 26 have p < 0.05 (figure 22, criterion at least 20). Per kg, 0 of 26 are significant. |
| s1fig-other-orders | reproduced | Cell 62: significant counts for orders 0/1/2 are VO2max 23/22/14, MAP 25/26/23, PVT1 21/19/5 and PVT2 16/17/6. All correlations at orders 0 and 1 are negative. |

## B. Problems

No problem below changes an outcome under the claims file's criteria. Items 1–3 limit what the outcomes mean.

1. **[affects a conclusion: scope]** Cells 41 and 61. The VO2max result holds only for absolute VO2max.
   - Table 1 reports VO2max in mL/kg/min, and per kg there is no correlation in the main or the sensitivity analysis.
   - Tau correlates with body weight as strongly as with VO2max (r = −0.613, p = 0.007). The notebook prints this without following it up.
   - From the printed tables I computed partial correlations given weight: tau–VO2max −0.18 (p = 0.49) and tau–MAP −0.20 (p = 0.45). Body size may explain the association with "fitness". Any summary should say so.

2. **[affects a conclusion: scope]** Cells 47 and 51. PVT2 and HRR reproduce only when recovery windows are excluded, as the code does. The paper's text points to all windows: it gives a median of 22 measures per individual series, and the Discussion says "before, during and after". Leaving out one participant also takes PVT1, PVT2 and HRR above p = 0.05 (largest p 0.066, 0.105 and 0.127).

3. **[affects a conclusion: scope]** Cells 57–58. The sex-specific claim passes in 4 of 32 combinations, all under the narrow reading. The paper's "higher" coefficients also fail in males for PVT1 (0.484 against 0.527 pooled) and PVT2 (0.414 against 0.470). The analysis rests on 12 M / 6 F, which contradicts the Methods' 10/8.

4. **[does not affect a conclusion]** Cell 17, `clean`, `fitness`. The paper's cleaning deletes all 38 beats of participant 17's last step (185 W), so `MAP_code` is 170 W.
   - This follows the paper's code, but the claims file calls it "the maximum power recorded", which is 185 W.
   - The notebook shows the deletion but does not run the 185 W reading. I did: the median stays 222.5, tau–MAP r = −0.613 (p = 0.007), males −0.647 (p = 0.023).

5. **[does not affect a conclusion]** Cell 24. The step 3 mismatch is unexplained. Stopping after 2 or 3 passes gives 0.513% or 0.548%, both within tolerance. Dropping blank beats gives 0.487%, but then steps 1 and 2 fall to 0.014% and 0.008%. The Methods' sentence taken literally gives 1.57%.

6. **[does not affect a conclusion]** Cells 9–10. VO2 is time-shifted in participants 1, 2, 3 and 16 relative to the authors' copy.
   - The text says both copies "are run below", but the authors' copy is used only for Table 2 and the pooled coefficients, not for Table 3.
   - The shift accounts for the model 3 effort-only gap (AIC 2041.85, against 2068.1 with the authors' copy and 2068 in the paper).

7. **[does not affect a conclusion]** Cell 60, `sensitivity_fits`. The individual r values differ slightly from the repository's fig4.tiff. At size 5, for example, r is 0.085 against about 0.18, and size 99 is significant here but not in the figure. In addition, 376 of 5292 fits sit at the b = 10000 bound. Neither is explained.

8. **[does not affect a conclusion]** `fitness`. Three choices are the author's own: a breath is a run of equal VO2 values, a completed step lasts at least 55 s, and breaths are counted after cleaning. The first two are stated and reasonable; the third is not stated.

9. **[does not affect a conclusion]** `doremi_fit`. This is a Python rewrite of doremi, not the package itself, and the notebook has no test against it. The near-exact match of Table 2, the pooled coefficients and Table 3 is strong indirect support.

10. **[does not affect a conclusion]** Claims file. I found no misreading that changes a test. Two points:
    - The ±0.097 tolerance on R2 is loose enough to pass both readings, although RR's 0.9165 is clearly not 0.97.
    - The ±0.002 tolerance on "0.02%" is finer than the printed precision, so step 2 fails only on that.

**Checks that passed**
- The cleaning, window, fit, HRR, Table 3 and sensitivity code agrees with the R scripts at the cited commit, including the edge handling and the row-number windows.
- On synthetic data `fit_exponential` matched `curve_fit`, `rolling_median` was exact, `local_trend` at order 2 recovered a quadratic, and `doremi_fit` recovered tau = 60 as 59.95.
- The archive's file list and SHA-256 values match those in the notebook, and it has no sex column.
- The repository's Fig 4 image shows 22 of 26 significant sizes, as the claims file says.

## C. What I could not check

- **Fidelity to doremi itself.** I did not run the R package. A per-participant comparison of tau, chosen `spar` and R2 from doremi 1.0.0 would settle it, and might explain the R2 quartiles.
- **Table 3 on the authors' data copy.** Printing `readings("tau", VO2, source=code_copy)` would show whether the VO2 shift matters there.
- **The sensitivity offsets.** Per-participant tau for a few window sizes, with fits at the bound flagged, set beside R's `nls` port output, would show whether the optimiser or dropped fits cause them.
- **The paper's PVT2 rho of 0.64.** The repository script prints this correlation but the supplied files hold no saved output, so I cannot tell a misprint from a different analysis version.
- **The true sex split and the correct VO2 alignment.** Neither the archive nor the paper resolves them.
- **docs/protocol.md and the attempt record.** Neither was in the supplied files. I took the claim count from the claims file and used only the instructions given to me.
