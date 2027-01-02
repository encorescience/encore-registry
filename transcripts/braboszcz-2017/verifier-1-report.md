**Verifier report, round 1: Braboszcz et al. 2017, OPENNEURO:ds003969 v1.0.0**

I ran the helper functions on synthetic inputs. I also ran `skipped` on the authors' public 64-row Zenodo table and compared it with the Robust Correlation toolbox source on GitHub. No EEG was downloaded and the notebook was not re-run. `docs/` was not in my directory, so I could not read the protocol's rules on readings. I applied each criterion as the claims file words it.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| zenodo-subject-link | partially_reproduced | 63 of 64 subjects found (HYT26 missing) and 63/63 ages agree. 60/63 gamma maps have r > 0.9 (cell 21). |
| table1-age | reproduced | All four means are within tolerance; smallest p is 0.158. |
| table1-meditation-experience | reproduced | Means are 15475, 2626 and 9202 hours, and the tests hold. The hours are the authors' own derived column (B11). |
| table2-depth-ratings | reproduced | All six means are within 10% under every reading. |
| depth-not-different-from-habitual | reproduced | HYT p = 0.27, VIP p = 0.18, ISY p = 0.093 with the experiment deeper. |
| habitual-depth-between-groups | reproduced | ISY>VIP p = 0.0025, HYT>VIP p = 0.011, HYT-ISY p = 0.49. |
| experiment-depth-isha-over-vipassana | reproduced | ISY>VIP p = 0.008; HYT-ISY p = 0.077 and HYT-VIP p = 0.56. |
| thought-density-lower-after-meditation | reproduced | p = 0.0095, 0.0046 and 0.016; 6 of 6 means are within tolerance. |
| thought-density-control-no-difference | reproduced | p = 0.11; means are 4.72 and 6.21. |
| relaxation-higher-after-meditation | reproduced | ISY and VIP are higher, HYT and CTR are not, under both score readings. |
| relaxation-between-groups | partially_reproduced | 3 of 5 comparisons hold with pooled items; only 2 of 5 (not_reproduced) with subject sums (B6, B7). |
| hindrance-within-groups | partially_reproduced | The ISY and VIP decreases hold. HYT goes the opposite way in the post-session sheets and matches the paper only with the reversed analysis sheets. |
| himalayan-drowsiness-mind-wandering | not_reproduced | 0 of 8 comparisons are significant and 3 of 8 hold by mean. It appears only with the reversed HT.xls sheets. |
| fig3-bands-differ-in-meditation | reproduced | At Oz, 100% of gamma and 80% of alpha bins are significant for any pair. Reading (b) gives partial. Bins at 27–59 Hz are also significant. |
| no-med-imw-difference-within-groups | not_reproduced (fragile) | CTR gamma cluster p = 0.039 on the main reading, but 5 of 9 readings reproduce (B3). |
| gamma-trait-anova-parieto-occipital | reproduced | F(3,32.1) = 4.75, p = 0.0075, effect size 0.45. It depends on the 2 mV rule (B4). |
| gamma-trait-anova-frontal-none | reproduced | p = 0.20; every reading gives p > 0.10. |
| fig4a-gamma-trait-topography | reproduced | Clusters cover 16, 20 and 17 of 20 electrodes. The authors' deposited power agrees. |
| fig4a-isha-central-frontal | partially_reproduced | ISY shows both regions, but HYT has 8 and VIP 7 frontal or fronto-central electrodes. |
| fig4c-gamma-distribution | reproduced | 15, 14 and 13 of 16 controls lie below the group medians. |
| gamma-mixed-anova-group | reproduced | Parieto-occipital p = 0.034, frontal p = 0.16. |
| gamma-mixed-anova-condition | reproduced | All four p ≥ 0.05; posterior condition p = 0.22 (0.086 with mean of the log). |
| fig4b-gamma-during-meditation | reproduced | All three groups include frontal, midline and occipital sites. |
| gamma-imw-trend | partially_reproduced | p = 0.029, 0.036 and 0.045, stronger than a trend. Doubled p values fit the paper's. |
| gamma-breath-focus-condition-effect | reproduced | Condition p = 0.007 (−1.0 dB), group p = 0.89, interaction p = 0.67. |
| gamma-lower-than-breath-focus-hyt-isy | reproduced | HYT p = 0.012, ISY p = 0.023, VIP no cluster. |
| gamma-low-ratio-hyt-over-ctr | partially_reproduced | Corrected MED p = 0.010, IMW p = 0.29. 17 of 64 readings reproduce. |
| gamma-low-ratio-no-other-difference | reproduced | Main reading has no corrected p < 0.05. 16 of 64 readings fail, on ISY-CTR in MED (dB, parieto-occipital). |
| gamma-low-ratio-no-state-effect | reproduced | All 32 readings agree. |
| fig5d-muscle-components-no-difference | not_reproduced (low confidence) | MED-IMW p = 0.012 and CTR-HYT p = 0.030; 10 of 12 readings fail. The cluster is not the paper's (B5). |
| muscle-components-no-gamma-correlation | reproduced (fragile) | r = 0.38 [−0.02, 0.66], opposite in sign to the paper's −0.12. 6 of 10 readings fail (B1, B5). |
| fig5c-eye-components-no-group-difference | reproduced | All 12 readings agree. |
| eye-components-control-imw-higher | reproduced | CTR clusters at 32–46 Hz (p = 0.024) and 54–110 Hz (p = 0.0005); no other group has p < 0.05. |
| fig5e-eye-components-correlate-with-gamma | reproduced | r = 0.44 [0.17, 0.67], n = 35. |
| fig5f-eye-components-not-with-experience | reproduced | r = 0.12 [−0.21, 0.40]. |
| fig4d-gamma-correlates-with-experience | partially_reproduced (provisional) | The notebook's main result is r = 0.06, not_reproduced. That rests on a helper that departs from the cited toolbox (B1) and on the choice of combined condition (B2). No reading has a CI excluding 0. |
| gamma-experience-imw-only | partially_reproduced (provisional) | r = 0.17 [−0.14, 0.45], within tolerance; exposed to B1. |
| gamma-experience-med-only-none | reproduced (provisional) | r = 0.17 [−0.14, 0.43]; exposed to B1. |
| alpha-mixed-anova | reproduced | Group p = 0.027, condition p = 0.24, interaction p = 0.74. |
| fig6a-vipassana-alpha-meditation | partially_reproduced | Significant in all three contrasts, at 58, 63 and 64 electrodes. The authors' own deposited power gives 62, 63 and 64. |
| fig6b-alpha-distribution | reproduced | The count is 2, within 3 ± 1, in all readings. |
| vipassana-alpha-mind-wandering | partially_reproduced | All three contrasts are significant, but HYT covers 54 of 64 electrodes. |
| vipassana-alpha-no-state-effect | reproduced | No cluster. |
| himalayan-lower-high-alpha | reproduced | Readings (a) p = 0.025 and (b) p = 0.020 hold. Reading (c), against other groups, fails. |

The notebook treats no claim as blocked. The archive API lists 98 subjects with four tasks each, plus the sourcedata sheets, which is consistent with everything being testable.

## B. Problems

1. **[affects a conclusion] `skipped` / `_mcd_center` do not follow the cited toolbox.**
   - The toolbox's `bivariate_outliers.m` uses the *reweighted* MCD centre (`result.center`) with h = floor((n+5)/2). The helper uses the raw centre with h = (n+3)//2. The docstring presents it as the toolbox's method.
   - I ported the toolbox's centre and h, and ran both versions on the authors' table:

   | Subjects | Helper | Toolbox centre and h |
   |---|---|---|
   | All 48 | r = 0.33 | r = 0.33 |
   | 47, without HYT26 | r = 0.17, CI about [−0.14, 0.47] | r = 0.34, CI about [0.07, 0.59], removing HYT7 and ISY6 |

   - Cell 13's printed result that dropping HYT26 removes the correlation is therefore an artefact of the helper.
   - I added noise to the authors' values to match the notebook's r = 0.994 agreement. The helper gave "not_reproduced" in 33 of 100 draws and the toolbox version in 1 of 100.
   - All six correlation claims need re-running. fig4d is the one most likely to change.

2. **[affects a conclusion] Choice of the combined condition (cells 51, 91).**
   - MAIN pools the epochs, which is M5's second-listed reading. The first-listed reading, the mean of the two dB spectra, moves fig4d from not_reproduced (r = 0.06) to partially_reproduced (r = 0.16).
   - Cell 8 supports pooling, with a 0.066 dB difference from the authors' combined values. It never compares those values with `full-i`, so the choice is not fully justified.

3. **[affects a conclusion] no-med-imw-difference (cell 49) depends on two open choices.**
   - *Averaging order:* cell 8 shows the authors' deposited MED power matches the mean of the log (0.050 dB) far better than the log of the mean (0.257 dB). With the mean of the log, p = 0.054 and the claim is reproduced.
   - *Tails:* p < 0.05 in each tail is a 10% two-sided error rate. My null simulations gave 8–10%. Across eight tests, one false positive is likely. At 0.025 per tail the claim is reproduced.
   - The outcome should be stated as depending on the reading.

4. **[affects a conclusion] The 2 mV epoch rule (`LIMIT`, `process`) is the author's own.**
   - It is stated as an assumption and is reasonable, given the amplifier saturation in sub-054. Without it, the parieto-occipital ANOVA goes to p = 0.94, and fig4a, fig4b, the mixed-ANOVA group effect and the alpha ANOVA fail.
   - The mean of the log *without* the rule was not run. It may be closest to what the authors did: their CTR32 value is 32.2 dB, against 29.8 here with the rule and 71.1 without it.

5. **[affects a conclusion] The muscle cluster is not the paper's (`muscle_cluster`, cells 79, 81).**
   - The totals match (30 components, 24 subjects), but the groups do not. The paper's text gives CTR 6, VIP 10, HYT 6 and ISY 8. The notebook has CTR 11, VIP 7, HYT 5 and ISY 7.
   - Neither the notebook nor the claims file mentions the paper's group counts, so the matching total is misleading.
   - Left and right components of one subject are treated as independent samples. The smallest of seven p values is used with no correction across tests.
   - MAIN uses clustering over frequency, which is the author's choice. The largest-t version of the same reading gives reproduced (p = 0.059 and 0.063).

6. **[affects a conclusion] MAIN for the relaxation and hindrance scores is reading (b), pooled items (cells 39–43).**
   - It treats about four or five ratings per subject as independent. For relaxation-between-groups it decides between partial and not_reproduced.
   - It fits the paper's very small p values, but the visible notebook gives no reason, although cell 19 promises one.

7. **[does not affect a conclusion] `scipy.stats.ranksums` has no tie correction (`pairs_rs`, cells 41, 45).**
   - The pooled 0–4 ratings are heavily tied, and MATLAB's `ranksum` corrects for ties. The pooled ISY>VIP p = 0.083 is too large and could approach the paper's 0.04.
   - The result stays partial either way, because VIP>HYT (p = 0.27) would not cross 0.05.

8. **[does not affect a conclusion] `desc` ignores the `a` argument (cells 55, 71, 99, 103, 107).** Lines labelled "0.025 per tail" print electrode counts at 0.05. In cell 103, VIP>CTR shows n = 27 with p = 0.0285, which is not significant at that level.

9. **[does not affect a conclusion] Seed sensitivity was tested only for the main reading.** At 0.025 per tail, fig4a (HYT p up to 0.030) and himalayan-lower-high-alpha (p up to 0.0285) would change with the seed.

10. **[does not affect a conclusion] Ratio claims (cell 73).** The criterion's paired test with 15 degrees of freedom is not run, and the notebook does not say why. Only parieto-occipital set (a) is used.

11. **[does not affect a conclusion] table1-meditation-experience and the experience axis use the authors' finished column.** The experience test therefore checks the paper's table against itself. The dataset holds only years of practice.

12. **[does not affect a conclusion] Component counts.** The authors' records give 0 to 8 removed components per recording, against one to five in the paper. Cell 6 prints this without comment.

**Checks that passed**
- The Welch ANOVA matches statsmodels.
- The high-pass filter is flat from 1 Hz and about −64 dB at 0.7 Hz, which fits the 0.3 Hz transition.
- Cluster-test error rates are as expected per tail.
- Group selection, conditions, time windows and units follow the claims file.
- There is no train/test split, so leakage does not arise.

## C. What I could not check

- **fig4d, IMW-only and MED-only under the toolbox's outlier rule.** Needed: the notebook's 47 gamma values per condition, or a re-run with the reweighted centre and h = floor((n+5)/2).
- **Whether pooling is the best match to the authors' combined data.** Needed: a `full-i` line in cell 8.
- **The mean of the log with the over-2 mV epochs kept.** Needed: a `log_all` variant for the gamma claims.
- **Muscle results on the paper's cluster.** Needed: a list of chosen components by subject and side against the paper's counts, and a one-value-per-subject test.
- **Exact tie-corrected rank-sum p values.** Needed: the item ratings, or tie-corrected output.
- **Claims-file values read off Figures 3 to 6, and the contents of `R_code_ANOVA.r`.** The figures are not in my materials, and I did not open the script.
