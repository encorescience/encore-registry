**Verifier report, round 1.** I tested all 27 claims and none is blocked: 23 reproduced and 4 partially reproduced. The most important problem is B1, two inconsistent total-entry values that could reverse `epm-latency-total-entries-ns`.

## A. Outcomes

"(a)" and "(b)" are the claims file's Bonferroni families: all pairs, or comparisons with the reference group only.

| Claim | Outcome | Reason |
|---|---|---|
| defeat-threat-declines | reproduced | Days F(1,31) = 4.696, p = 0.038, and threat falls from 12.03 to 8.23 s. All six means are within tolerance; interaction p = 0.39 (cell 20). |
| defeat-threat-lower-7ni12 | reproduced | Treatment F = 4.694, p = 0.017. 7-NI12 is below vehicle at p = 0.018 (a) and 0.012 (b), with means within tolerance (cells 20, 22). |
| defeat-avoid-latency-shorter-7ni12 | reproduced | Treatment F = 4.349, p = 0.022; post-hoc p = 0.029 (a) and 0.019 (b). It holds without the slowest mouse (cell 24). |
| defeat-welch-latencies-ns | reproduced | Welch p = 0.17 and 0.52. The classic ANOVA for the first latency would give p = 0.038 (cell 26). |
| defeat-coping-times-no-difference | reproduced | Treatment p = 0.155 and 0.264 (cell 28). |
| fig1a-open-arm-entries | partially_reproduced | ANOVA p = 0.017. 7-NI7 against control is p = 0.88 (a) and 0.44 (b), and 0.15 uncorrected. One group passes under (a), two under (b) (cell 32). |
| fig1b-open-arm-entries-percent | partially_reproduced | In the deposited column, vehicle against control fails under (a) 0.160 and (b) 0.080; both 7-NI groups pass. F is 5.256 against the printed 5.526. A recomputed %EOA passes for all three groups under (b) only (cell 34; see B3). |
| fig1c-open-arm-time | reproduced | F = 5.521; all three groups pass under (a), p = 0.037, 0.043 and 0.002 (cell 36). |
| fig1d-open-arm-time-percent | reproduced | F = 5.452; all three groups pass under (a), p = 0.039, 0.022 and 0.003 (cell 38). |
| epm-latency-total-entries-ns | reproduced, insecure | LOA classic p = 0.315 (Levene not significant) and TotalE p = 0.064 (cell 40). The TotalE result depends on two suspect values (B1). |
| fig2-social-interaction | partially_reproduced | F = 4.802, p = 0.006, and both 7-NI groups pass. Vehicle is p = 0.097 (a) but 0.049 (b), so it is fully reproduced only under (b) (cell 43). |
| fig3a-tst-immobility | reproduced | F = 7.261; p = 0.005, 0.0008 and 0.006 under (a) (cell 45). |
| fig3b-tst-latency | reproduced | F = 5.714; vehicle exceeds all three other groups, p = 0.018, 0.007 and 0.005 under (a) (cell 47). |
| short-term-7ni-no-rescue | reproduced | All twelve corrected p = 1, and the smallest uncorrected p is 0.167 (cell 49). |
| ort-no-effect | reproduced | F = 0.160, p = 0.92 (cell 51). |
| fig4b-cpp-score | reproduced | F(3,35) = 4.157. Vehicle against control is p = 0.0084 (a), and neither 7-NI group differs. It also holds under the 33% to 66% rule (cell 55). |
| cpp-score-7ni-vs-vehicle-ns | reproduced | Corrected p = 0.62 and 0.20. The 7-NI12 difference is 57.7 s, uncorrected p = 0.033, so the absence depends on the correction (cell 57). |
| fig4a-cpp-time-anova | reproduced | Days F = 9.259, interaction F = 4.157, treatment p = 0.13. Both mouse samples agree (cell 59). |
| fig4a-cpp-only-vehicle-defeated | reproduced | Only vehicle changes, under all three readings and both samples. Reading (c) gives p = 0.0047, not the printed < 0.001 (cell 61). |
| table3-open-arm-time-defeat-behaviour | reproduced | All six signs hold with p < 0.05. The five printed r match when 0.366 is assigned to %TOA; TOA gives 0.426 (cell 65). |
| table3-isi-defeat-behaviour | partially_reproduced | Threat 1 matches, r = -0.356, p = 0.039. Attack 4 is r = +0.369, so Table 3 is right and the Results sentence has the wrong sign (cell 67). |
| table3-defence-immobility-cpp | reproduced | r = 0.345 (p = 0.046) and 0.371 (p = 0.040) (cell 69). |
| table3-immobility-isi | reproduced | r = 0.443, p = 0.009 in the 34 defeated mice (cell 71). |
| cpp-open-arm-latency | reproduced | r = 0.479, p = 0.006 in defeated mice; p < 0.01 under all four samples (cell 73). |
| table3-open-arm-entries-isi | reproduced | r = -0.381, p = 0.026 in defeated mice. It is absent in all 44 mice (r = -0.06) (cell 75). |
| table3-open-arm-measures-intercorrelated | reproduced | All six r are within 0.0005 of print in defeated mice (cell 77). |
| table2-defeat-behaviours-correlated | reproduced | All four r match. One mouse carries LThreat 1 with LAttack 1: r falls from 0.638 to 0.161 without it (cell 79). |

## B. Problems

1. **[affects a conclusion] Cells 8 and 40: the notebook finds inconsistent total entries but does not test their effect on TotalE.**
   - In two mice, `PEOA` disagrees with `EOA`/`TOTALE`. The implied totals are whole numbers, 7 and 30, where the table has 16 and 21.
   - The deposited `EOA` and `PEOA` reproduce the paper's Table 3 correlations. This points to `TOTALE` as the wrong column, though it does not prove it.
   - I recalculated the ANOVA from the printed group summaries with the implied totals. F(3,40) goes from 2.62 (p = 0.064) to about 3.81 (p = 0.017). Changing either mouse alone gives p = 0.029 or 0.035.
   - Welch on the changed values gives p = 0.066. The claim would therefore fail unless Levene's test called for Welch.
   - Against this, 7 and 30 both lie outside the deposited range of 10 to 26. The claim should carry this caveat and a variant.

2. **[affects a conclusion] Cell 16: reading (a) is adopted where the readings disagree, on evidence the cell itself calls not decisive.**
   - Reading (b) matches 16 of 22 printed levels and (a) matches 15. The TST latency favours (a); open arm entries and the interaction index favour (b).
   - `fig2-social-interaction` turns on this choice. Its outcome should be stated as dependent on the reading.

3. **[affects a conclusion] Cells 14 and 34: the text says the two families differ in outcome for the interaction index, but they also differ for the recomputed %EOA.**
   - The claims file defines %EOA from the entries. Computed that way, all three groups pass under (b), p = 0.038, 0.042 and 0.003, and only 7-NI12 passes under (a).
   - I prefer the deposited column because it gives the printed r = 0.342 with attack 4, against 0.308 recomputed. The dependence should still be stated.

4. **[does not affect a conclusion] Cells 34 and 81: F for %EOA is 5.256, not the printed 5.526.** Transposed digits in the paper are a likely explanation, but this is unproven. Both values give p < 0.01.

5. **[does not affect a conclusion] Cell 82: Welch applies to %EOA and the interaction index under Methods 4.5, but the pooled-error Bonferroni is kept.** This follows the criteria. Games-Howell would put all three groups below control on both measures, so the partial outcomes depend on the post-hoc test.

6. **[does not affect a conclusion] Cells 11, 12 and `in_33_66`: the exclusion rule is applied to one compartment, over an assumed 900 s.** Both are stated and reasonable. Every CPP claim has the same outcome with 39 or 37 mice.

7. **[does not affect a conclusion] Cell 40: Welch for LOA gives p = 0.045.** Levene's test does not call for Welch under either centre (p = 0.158 and 0.428), so the classic result stands.

8. **[does not affect a conclusion] Cells 4 and 5: small wording errors.** The code comment says 24 cells where there are 48. "Agree to its rounding" is slightly too strong, since one mean is 4.608 against a printed 4.6.

**Checks that passed**
- **Helper functions:** On synthetic unbalanced data, `welch`, `mixed`, `games_howell`, the uncorrected `posthoc` p values and the pooled-error `within_group_change` matched statsmodels or pingouin.
- **Provenance:** Statistics are computed from the loaded data, and the hard-coded numbers are the paper's values for comparison. Cells ran in order.
- **Archive:** Zenodo lists one version and two files, with the MD5 sums the module checks.
- **Claims file:** I found no misreading of the paper. Training and test leakage, and chance levels, do not apply.

## C. What I could not check

- **Which of `EOA`, `PEOA` or `TOTALE` is wrong in the two mice.** Useful output: the TotalE ANOVA, Levene and Welch with totals of 7 and 30, and with both mice left out.
- **Which pre-conditioning value `PREC` holds.** The third day and the three-day mean cannot be told apart. The record has one value and the readme is silent, so no notebook output would settle it.
- **The full 33% to 66% rule, and why five mice lack CPP values when the paper excludes three.** The other compartment's time is not deposited.
- **How the ISI, discrimination index and %TOA were computed.** Only final values are deposited. For %TOA, the notebook shows only that the implied open plus closed time is plausible.
- **Raw rows.** I did not download the data or rerun the notebook. My B1 figures come from rounded summaries, so the third decimal is approximate. Printing `EOA`, `TOTALE` and `PEOA` for all 44 mice would allow an exact check.
- **The typeset Table 3 and Figure S1.** Neither was supplied. The missing Av/Flee 4 cell and the attack 4 sign were judged from the extracted text and the data.
