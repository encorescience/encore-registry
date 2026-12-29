**Round 1 verification: Chin et al. (2025), DRYAD:3bk3j9kz0 v382162**

The claims file lists 15 claims. The notebook tests all 15 and treats none as blocked. My outcomes are 14 reproduced and 1 partially reproduced.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| table1-experience-groups | reproduced | Cell 16 finds 14, 8, 10, 5 and 3, identical to Table 1. |
| kappa-no-overall-effect | reproduced | Cell 18: p = 0.154 to 0.158 under all readings, median difference +0.032, mean +0.027. The printed p = 0.21 is not recovered, even from the deposited kappa. |
| time-all-epochs-no-effect | reproduced | Cell 20: p = 0.113 to 0.630 over all readings run. The printed 0.65 is not recovered (cell 48). Reading (i), the best supported, could only be approximated. |
| time-correct-epochs-no-effect | reproduced | Cell 22: p = 0.361 to 1.000. The reading attributed to the deposited code gives 0.826, against 0.83 printed. |
| time-nonsignificant-improvement | partially_reproduced | No test is significant, but the direction depends on the reading. For all epochs, the median difference is above zero (slower with sound) in all 15 readings, and the mean is below zero in only 3. For correct epochs, the deposited code's reading is below zero by both median (-0.080 s) and mean (-0.050 s). One of the two is therefore faster, which the criterion calls partial (cell 24). |
| fig3-novices-kappa-improves | reproduced | Cell 26: n = 14, median difference +0.105, p = 0.0107 to 0.0144; printed 0.01. |
| fig3-other-groups-no-effect | reproduced | Cell 28: the smallest p in any group or reading is 0.109. An exact test cannot reach 0.05 with 5 or 3 pairs, so those two groups are weak evidence. |
| fig4-tlx-mental-effort-frustration | reproduced | Cell 30: p = 0.299, 0.667 and 0.613. The size of t matches the paper on all three scales. The sign is reversed, so the paper subtracted sound from no-sound. |
| fig4-tlx-other-scales | reproduced | Cell 32: p = 0.603, 0.113 and 0.414. The size of t matches on all three scales. |
| tlx-novices-no-effect | reproduced | Cell 34: smallest p is 0.238 for three scales and 0.067 for six (Temporal Demand). |
| fig5-wake-n2-accuracy | reproduced | Cell 36: Wake p = 0.536 to 0.568, N2 p = 0.270 to 0.275; printed 0.57 and 0.28. The count variant agrees (smallest p 0.169). |
| fig5-no-stage-differences | reproduced | Cell 38: the smallest p over the five stages is 0.270. The variants that test the sentence literally agree (Friedman p = 0.946, interaction p = 0.931). |
| experience-predicts-kappa | reproduced | Cell 40: r = 0.506 and 0.508 (Pearson), 0.454 for both Spearman readings. All four are within 0.441 to 0.539, with p ≤ 0.0033. |
| sound-reported-useful | reproduced | Cell 42: 26, 4, 4 and 6; 30 of 40 report some benefit. |
| would-use-sonification | reproduced | Cell 44: 39 of 40. |

The paper states no chance level for any selection, so there was none to compare.

## B. Problems

1. **[affects a conclusion]** Cell 24, time-nonsignificant-improvement. The readings the paper allows do not agree. Leaving out the sum rows, the 40 like-for-like readings give 6 reproduced, 21 partial and 13 not reproduced. Any single outcome must state which reading it rests on.
2. **[affects a conclusion]** Cell 24 always uses the same value and pool for both claims (or the sum for all epochs).
   - The cited code settles only the correct-epoch time (mean, pool ii). The best supported all-epoch reading is the median with pool (i). That mixed pairing is not shown.
   - From cells 20 and 22, with either stand-in for (i), it gives partial by the median (+0.055 or +0.058 s, and -0.080 s). It gives reproduced by the mean (-0.044 or -0.013 s, and -0.050 s).
   - I keep partial because the two summaries disagree.
3. **[does not affect a conclusion]** `POOLS`, cells 19 to 24. Outlier reading (i) is per epoch and cannot be run, because `question` is a position in each participant's own order (cell 9). The two stand-ins are the author's own and are stated as such. `i-stage` is the more reasonable, since `i-position` pools unrelated epochs. Every reading is non-significant, so the two absence claims hold. The limitation does bear on item 1.
4. **[does not affect a conclusion]** Cell 24, "Readings by outcome". The sum rows are paired with both the median and the mean of the correct epochs, so the 80 rows are not independent. The tally should not be read as a vote.
5. **[does not affect a conclusion]** Cells 20 and 22. With no trial removed, the mean difference is -2.522 s for all epochs and -0.621 s for correct epochs. The all-epoch figure probably reflects the single 2419 s response (cell 13). Both are below zero, but this is outside the criterion's readings, and the notebook does not connect it to the improvement claim.
6. **[does not affect a conclusion]** Cells 21, 37 and the helper docstring state what `soundspindle.R` does for correct-epoch times, stage tests and the mixed model, but never print those lines. Cell 46 prints only the Wake-time section.
7. **[does not affect a conclusion]** Cell 39. The notebook does not say whether the deposited code settles the correlation coefficient, the coding of experience or the overall kappa, although the claims file gives that code precedence. All four readings pass. Outside the criterion, midpoint coding gives r = 0.450 or 0.380 depending on the top category, and the second is out of tolerance.
8. **[does not affect a conclusion]** Cells 13 and 14. In the test blocks, 7 participants have median times below 1 s, and 228 responses from 10 participants came within 0.5 s. Several novices have kappa near zero (cell 18). Keeping everyone follows the paper, but there is no sensitivity check for the novice result. That result also gives p = 0.054 after a five-group correction (cell 26), which the paper does not apply.
9. **[does not affect a conclusion]** Cell 48 repeats results from cells 18, 20 and 22.

**Claims file against the paper.** I found no misreading. Two interpretive choices are declared in the file: a per-stage test for fig5-no-stage-differences, and 1 to 5 coding of experience. The preregistration on OSF does contain the median time per block and the "outside of 2σ for that particular question" rule, as the claims file says.

**Checks that passed**
- **Helper functions, on synthetic data:** `wilcoxon` W1 matches brute-force enumeration and scipy's exact test. `kappa` matches an independent implementation. `drop_outliers` matches a direct calculation for all five pools. `logistic_mixed` recovered simulated fixed effects and the participant SD.
- **Recalculation from the table printed in cell 18:** the W1 and W2 kappa p-values overall and by group, and the mean-of-blocks correlations, agree with the notebook to rounding.
- **Data handling:** removing the threefold duplication and labelling by `sound` is justified by cells 5 and 7. Recomputed kappa equals the deposited kappa in all 80 blocks.
- **Leakage:** no model is trained for prediction, so it does not arise.
- **Archive:** the Dryad API lists one version, 382162, with seven files. The SHA-256 values of the five files used match the notebook's. The other two are `packages.R` and an `.Rproj` file.

## C. What I could not check

1. **The deposited R code.** I did not download it. Printing the `soundspindle.R` sections for correct-epoch time, accuracy by stage, correlation, task load and the mixed model would settle items 2, 6 and 7.
2. **The raw values.** I relied on printed outputs. A per-participant table of block times under the main readings would allow the time claims to be recomputed, as the kappa table did for kappa.
3. **The source of the printed p = 0.21 and p = 0.65.** The notebook shows that the readings it ran do not give them, not why. The code lines behind the kappa test would help. The notebook says the code has no all-epoch time test.
4. **The two missing practice-block medians** (cell 13: 38 of 40 known). The paper's 2 s entry rule cannot be confirmed for those two participants. Listing their ids and test-block medians would help.
5. **`docs/protocol.md`, `docs/archives/` and the attempt record** were not among my files. I applied the criteria as the claims file words them, and could not check its rule for readings that disagree (Reader, step 3), which bears on time-nonsignificant-improvement.
