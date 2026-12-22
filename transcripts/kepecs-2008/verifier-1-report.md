**A. Outcomes**

The claims file has 36 claims. My outcomes are 23 reproduced, 7 partially_reproduced, 3 not_reproduced and 3 blocked. No attempt record was in my materials, so I could not compare these with the author's.

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-psychometric | reproduced | 21 of 29 six-mixture sessions rise at every step (cell 20). |
| fig1d-accuracy-by-difficulty | reproduced | Accuracy falls at each step on both sides, with trials pooled or sessions averaged (cell 23). |
| fig2bcd-example-neuron | blocked (metadata_insufficient) | No session matches 98/92/68% within 0.5. N1-040708 is closest (100/92.1/68.1), and its unit 4.3 has the right shape, but the criterion says no match means undecided. |
| fig2ef-difficulty-counts | partially_reproduced | Primary fractions are 0.187 (outside tolerance) and 0.109 (within). No criterion reading meets both; two "variants" do (B1). |
| fig2ef-tuning-curves | reproduced, fragile | The primary reading fails for the error group by 0.003. Full window, stayed only and mean normalization pass for both groups, the last with a gap of 0.000. |
| fig3ab-example-neuron | reproduced | Error exceeds correct for both pairs (14.9 vs 12.2, 26.2 vs 8.6 spikes/s); OP −0.49, P < 0.005. The first reward is 0.30 s, not the paper's 0.5 s. |
| fig3e-selectivity-5644 | partially_reproduced | Fractions are 0.060/0.032 (primary) and 0.095/0.050 (one-sided), against 0.145/0.066. Negative units outnumber positive ones. |
| fig3f-selectivity-6832 | partially_reproduced | Primary is 0.107/0.061. One-sided P brings only the positive fraction within tolerance (0.082). |
| fig3cd-larger-difference-easier | reproduced, weak | 68/32 exceeds 56/44 under both normalizations. The primary difference is about 1 s.e. (0.071 ± 0.066). |
| fig4bcd-confidence-model | reproduced | All parts hold under five seeds. Choice runs from 2.5 to 97.5%, accuracy from 98 to 52.5%. |
| suppfig7-model-robust | reproduced | The pattern holds at all three noise levels and splits. Splits differ by rms 0.8 to 1.3 s.e. |
| suppfig2c-model-beyond-stimulus | reproduced | High uncertainty gives lower accuracy at every mixture for both medians. |
| suppfig6-race-model | reproduced | All parts hold on distance/threshold. The printed calibration falls with distance, as the claims file warns. |
| fig4e-example-pattern | reproduced | All three parts hold. The 32% and 68% A error points have only 5 and 2 trials. |
| fig4f-example-accuracy | reproduced | rho −0.28, P = 3e-8. The top bin is 50 ± 18% on 8 trials. |
| suppfig2a-example-beyond-stimulus | reproduced | Holds at all four mixtures for all six splits. |
| suppfig2b-population-beyond-stimulus | reproduced | Holds for all splits. The tightest is 4.2 vs s.e.m. 3.6 at 44% A. |
| fig4g-negative-count | not_reproduced | Fractions are 0.178 (primary) and 0.207 (one-sided), against a lower limit of 0.2124. See B1 and B2. |
| fig4g-population-pattern | reproduced | All three parts hold in every reading and in each rat. |
| fig4h-accuracy-by-rate | reproduced | Accuracy falls from 88.6 to 52.9 ± 4.6%; rho −0.90, P = 1e-5. |
| methods-top-rates-chance | reproduced, reading (c) only | (c) gives 0.990. Readings (a) and (b) give only 0.52 to 0.62 (B4). |
| positive-count | not_reproduced | Fractions are 0.102 (primary) and 0.135 (one-sided), against a lower limit of 0.168. |
| suppfig4a-example-positive-neuron | reproduced | Correct exceeds error for both pairs in both windows; P ≤ 0.005. The first reward is 1.0 s, not 1.3 s. |
| suppfig4c-positive-pattern | reproduced | All three parts hold in every reading. Part 2 fails slightly in N48 alone (−0.021). |
| suppfig4d-positive-accuracy | reproduced | Accuracy rises from 70 to 95%; rho 0.96. |
| suppfig3c-concordant-sides | partially_reproduced, fragile | No reading brings the same-sign fraction or r² within tolerance. "Stayed only" gives 13/18, r = 0.52, P = 0.027. The primary at the protocol seed gives 11/18, P = 0.21. |
| suppfig3d-easier-stronger | reproduced | 11/12 (0.917). The group is about half the paper's 23. |
| suppfig8-difficulty-outcome-correlation | reproduced | All units: r = 0.39, P = 4e-22. Units significant for both: r = 0.80, within tolerance. The 0.75 is not met over the whole population. |
| suppfig8-selectivity-counts | not_reproduced | At most one of four fractions is within tolerance in any run; partial needs two. |
| suppfig5a-example-history | partially_reproduced | Lag 0 is significant and largest. L1 is not significant, and at least one lag 2 term is, in every coding. |
| example-history-model-comparison | reproduced | P = 0.28 (primary); no reading is below 0.05. The gain is 2.0%. |
| suppfig5b-history-counts | partially_reproduced | Fractions are 0.98, 0.40 and 0.03. The previous-outcome fraction misses 0.473 to 0.579 in every run. |
| suppfig5b-history-weights | reproduced, marginal | Absolute lags 1–3 ratios are 0.580 to 0.599 in four criterion readings (limit 0.6). The primary at the protocol seed is 0.612. Signed ratios are 0.07 to 0.38. |
| history-model-comparison | partially_reproduced | The mean gain is 2.6%, below 3%. The primary fraction is 0.17, against 0.086 to 0.120. See B3. |
| fig5c-reinitiation-pattern | blocked (data_missing) | See the archive check below. |
| reinitiation-task-accuracy | blocked (data_missing) | See the archive check below. |

**Archive check.** The bucket listing for `ofc-2/` holds one data file (`data.tar.gz`, 82,244,765 bytes, same MD5 as in the notebook), the description, a file list and checksums.
- **Reinitiation task:** cells 3 and 5 show no 95/5, 80/20, 53/47 or 51/49 mixtures and no 2 to 8 s delays, so no part of either claim is testable.
- **Example neuron of Figure 2:** nothing in the archive names the unit. Only the qualitative shape can be looked at, as cell 26 does.

**B. Problems**

1. **[affects a conclusion] Anticipation window** (`first_reward`, `READINGS`, cells 14, 17, 29, 38, 40, 67).
   - The claims file fixes the period's end at the shortest observed delay. One early trial can set it: 0.18 s in N1-040708 and 0.21 s in N1-040630b.
   - The programmed start is at least as faithful to "first possible time of reward delivery". The paper's 0.5 s for N1-040709 would imply a 0.4 s window.
   - The notebook ran both alternatives but labelled them variants that "never decide an outcome".
   - Either one puts both fig2ef-difficulty-counts fractions within tolerance, which would make it reproduced.
   - The 0.4 s window with one-sided P meets fig3e (0.142/0.060), fig3f (0.152/0.086) and fig4g-negative-count (0.226). That changes two readings at once, which the claims file does not allow. The conclusions should still say so.

2. **[affects a conclusion] fig4g-negative-count depends on the seed** (cell 67). One-sided counts are 116, 119, 119, 118 and 121 of 561, and the limit is 120. Seed +4000 passes, but the "neg ok" column shows only the first seed.

3. **[affects a conclusion] Seeds missing where they matter** (cell 118). The outcome 1/−1 coding gives 8/100 (0.080) with a gain of 2.46%. One more unit (0.09) would make history-model-comparison reproduced. That coding was run with one seed and one of the four tests.

4. **[affects a conclusion] Reading (c) of methods-top-rates-chance is very weak** (claims file; `top_rates`, cell 79).
   - It asks only that accuracy is not significantly below 50%. With 5 trials it cannot fail (0/5 gives P = 0.031, above the 0.025 cut).
   - Mean top-5% accuracy is 67 to 69%, and about 40 to 50% of units fail (a) and (b). The paper's literal sentence, "associated with chance level performance", is not supported.
   - With ties included, the "top 5%" reaches 500 trials for some units.

5. **[affects a conclusion] Other outcomes that hold by a narrow margin** (cells 32, 94, 115). These are fig2ef-tuning-curves, suppfig3c-concordant-sides and suppfig5b-history-weights. Each fails its best outcome under the primary reading at the protocol seed and needs another allowed reading.

6. **[does not affect a conclusion] The coefficient test is anticonservative** (`coefficients`).
   - It shuffles one column and compares raw coefficients, which ignores collinearity between the left and right outcome terms.
   - On synthetic null data with 1/0 coding, 14% of past-outcome coefficients were significant at 0.05, and 22% of lags on at least one side. A t-test gave 6%. With 1/−1 coding the rate was 7%.
   - This follows the paper's wording, so it is not a deviation. The 40% previous-outcome fraction and the significant lag 2 terms should not be read against a 5% chance level.

7. **[does not affect a conclusion, as far as shown] Rewarded trials kept as errors** (cell 8, `sides`, `design`).
   - 150 of 3,451 "Error" trials had the rewarded side's valve open; 141 are in N1, 15% of its errors.
   - The primary analysis keeps them as errors, and `sides` gives them the opposite port.
   - The justification is indirect: 308 units against the paper's 310.
   - The "errors with a side" variant drops them from the analysed trials, but `design` still uses them as lagged outcomes. Relabelling them as correct was not tried.

8. **[does not affect a conclusion] Chance levels are incomplete** (cells 38, 40, 67, 82).
   - None is printed for fig3e or fig3f. The fig3e positive units are at chance: 10/317 against 2.5% (P = 0.27), and one-sided 16/317 against 5% (P = 0.52).
   - Cells 67 and 82 state 2.5% per direction but test against 5%, which is conservative.

9. **[does not affect a conclusion] Different units in the two gaps** (`pattern`, cells 70, 88). The 44/56 points average 53 negative units and the 32/68 points up to 100. suppfig3d-easier-stronger is the within-unit test, and it agrees.

10. **[does not affect a conclusion] "Lag 0 largest" ignores S and C** (cell 106). The criterion says "larger than all others". It still holds in the primary run (5.01 vs 4.77), but not for the outcome 1/−1 or S-as-accuracy codings.

11. **[does not affect a conclusion] The "swap" test favours the full model** (`history_gain`). It compares in-sample errors, and gave 9% false positives on null data against 5% for "shuffle". The paper says it did not correct for complexity.

On synthetic data, `index_and_p` matched the Mann-Whitney statistic, and `rates` and `design` with `coefficients` recovered known values. I found no hard-coded results, unit errors or training/test leakage. Apart from the points in B1 and B4, I found no misreading of the paper in the claims file.

**C. What I could not check**

- **docs/protocol.md and docs/archives/** were not in my materials. I took "reproduced under one reading" and the handling of seeds from the claims file and the notebook.
- **History comparison (B3):** five seeds and all four tests for the outcome 1/−1 coding would settle it.
- **Mislabelled trials (B7):** counts with the 150 trials relabelled as correct, and left out of the lagged terms, would settle their effect.
- **Top-5% claim (B4):** a per-unit table of trials and accuracy, with the number significantly above and below 50%, would show how many units can be tested at all.
- **Example neuron of Figure 2:** pure-odour accuracy in N1-040708 under other trial-inclusion rules would show whether 98% can be reached.
- **Raw loading:** I did not download the data, so parsing and the clock check rest on the printed outputs of cells 1, 5 and 6.
