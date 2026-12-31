**Files not supplied:** `docs/protocol.md` and `docs/archives/` were not in the directory. Where readings disagree, I applied the claims file's own rule (header, checks on O6): the best-supported reading decides.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| table1-trial-counts | reproduced (tuned) | T80 gives 236, 243, 227 and 249, all within 10%. In the cell 19 sweep, all four totals pass at every step from 60 to 95. T1 (100) fails only on placebo noxious (245 against a limit of 243.1). The threshold and the 11 subjects were both fitted to Table 1, so this is weak evidence. |
| fig3a-noxious-ba10-decrease | partially_reproduced | With T1 and the 7–10 s mean, C14, C15 and C16 pass and C10 has p = 0.054. All four pass at the group nadir (reading c), and also under T80 with the pre-scans fitted together. |
| fig3a-innocuous-weaker | reproduced | The noxious response is more negative in 7 of 8 channels, including all four highlighted ones. Every reading in cell 27 agrees. |
| fig3b-lateral-pfc-no-response | not_reproduced | C5 innocuous has one-tailed p = 0.028 under T1. This is fragile: 16 uncorrected tests, nothing significant two-tailed under T1, and p = 0.056 under T80. |
| fig4c-morphine-60min-attenuation | reproduced (fragile) | Means are -0.49 and -0.20, p = 0.043 (paper 0.006). It holds for every O1 reading with the window mean and larger-extreme divisor. It fails with most nadir readings, all 14 subjects (0.354), sub-017 as paper 9 (0.253) and run-00 (0.084). |
| fig4a-inverted-u | reproduced | Attenuation is 0.081, 0.296 and 0.107. It fails with all 14 subjects and with sub-017. |
| fig4b-placebo-decreases | reproduced | All four means are negative, with p ≤ 0.0115. |
| fig4c-placebo-no-change | reproduced | One-tailed p for attenuation is 0.912, 0.981 and 0.875. The response grew at 60 min (two-tailed p = 0.037), which the deciding test cannot see. |
| fig4c-morphine-vs-placebo-60min | not_reproduced (borderline) | The direction is right, but one-tailed p = 0.0506 under T1 and 0.106 under T80. The claims file's own readings a, b and c give 0.039–0.042. |
| fig4c-weaker-at-all-post-scans | reproduced | Differences are +0.125, +0.380 and +0.087. The 90 min sign flips slightly under T80 (-0.014) and reading a (-0.002). |
| fig4c-pre-scans-equal | reproduced | Two-tailed p = 0.106 normalized and 0.195 not normalized. The morphine pre-scan is nearly twice the placebo one, so this is weak evidence of equality. |
| fig4-post-hoc-power | not_reproduced | One-tailed power is 55.0% and 51.5%, against 89% and 62%. Both are out of tolerance. |
| fig5a-morphine-maps | reproduced (fragile) | All four parts hold under T1 with both FDR forms. With the uncorrected-p FDR, T80, a, b, c and head50 leave a cluster at 60 min and give partial. |
| fig5b-placebo-maps | partially_reproduced | Three of four scans have a cluster; the pre-scan has none (minimum t -2.57, threshold 2.90). Topological FDR leaves one of four. |
| fig5c-min-t-within-morphine | partially_reproduced | p = 0.021 at 60 min and 0.139 at 90 min. |
| fig5c-min-t-morphine-vs-placebo | not_reproduced | -1.70 against -2.70, one-tailed p = 0.183. Only head50 with area a passes (0.051, rounded). |
| fig6-innocuous-no-modulation | not_reproduced (borderline) | Morphine 30 against 90 min has two-tailed p = 0.049, one of 16 uncorrected pairs. No pair passes under a, b or c with the window mean. See B1. |
| fig6-innocuous-larger-at-30min | reproduced | -0.297 for morphine and -0.413 for placebo. All readings agree. |
| s1-responders | partially_reproduced | No reading gives five subjects (a1 gives 2–3, a2 gives 8–9, b gives 7–8). The totals for the paper's five match under head50 (95 and 100). |
| fig7-s1-channels | reproduced | C19 and C18 rank first and second in all but one combination in cell 67. |
| fig8c-s1-morphine-attenuation | partially_reproduced | Under head50, p = 0.034 at 30 min and 0.074 at 60 min. T1, a, b and c reproduce both. |
| fig8c-s1-placebo-no-change | reproduced | p = 0.247, 0.072 and 0.174. With n = 5 the power is very low. |
| fig9-s1-maps | partially_reproduced | Under head50 the pre-scan has a cluster. Maximum t is 5.26 before, 5.41 at 30 min and 1.06 at 60 min. T1, T80, b and c reproduce. |
| recovery-90min | reproduced | BA 10 goes from -0.197 to -0.385 and S1 from 0.178 to 0.510. Neither change is significant (0.204 and 0.069). |
| figs1-vas-lower-after-morphine | blocked, data_missing | The archive has no ratings. |
| figs1-vas-not-significant | blocked, data_missing | Same. |
| figs15-rating-no-effect | blocked, data_missing | The rated subjects are not identified. |
| figs3-s5-hbt-ba10 | reproduced | Morphine is least negative at 60 min (-0.22), and all placebo means are negative. The t-maps agree less well: the placebo pre-scan has no cluster. |
| figs4-hbr-ba10 | partially_reproduced | 6 of 8 scans agree, but five of those are correctly empty scans. Only one of the three circled clusters appears, at 12 mm². |
| figs10-hbr-s1 | partially_reproduced | The 60 min cluster is smaller (736 against 880 mm²), with minimum t -3.62 against -3.65. That margin is negligible. |
| figs11-hbt-s1 | partially_reproduced | 6 of 8 under head50. T1, a, b and c give 5 of 8, which is not reproduced. |

**Blocked claims, checked in the archive.** I queried the 1.0.1 file list (698 files).
- It has no phenotype, behavioural or rating file.
- `participants.tsv` has only the ID and the two visit codes. The event tables hold only onset, duration, stimulus label and a value of 1 or -1.
- The two sidecars I opened hold no ratings.
- No part of the two rating claims can be tested. For figs15, only the split-count in cell 86 is possible, and it does not test the claim.

## B. Problems

1. **[affects a conclusion] Probable onset error used without correction (cell 12, `process`).**
   - sub-010, morphine, 30 min has a noxious onset at 36 s, only 6 s after an innocuous one, and none at 360 s. The other 112 recordings all use 30, 60, …, 360 s. I confirmed the value in the archive's `events.tsv`; it looks like 360 with a digit lost.
   - The notebook prints it but neither corrects it, states an assumption nor runs a variant.
   - The subject is paper 3, in both the BA 10 and S1 sets. In my noise-free simulation the error shrinks that scan's noxious 7–10 s mean by about 15%.
   - Most exposed are fig9 (5.41 against 5.26, five subjects), fig8c at 30 min (p = 0.034) and fig6 (p = 0.049). I could not show that any outcome flips.

2. **[affects a conclusion] The adopted threshold is not the one its stated reason selects (cells 1, 15, 19; `READINGS`).**
   - T1 (100) was "chosen for its agreement with Table 1". By cell mismatch, 95 is better in the ordered match (46 against 47) and passes all four totals. By totals, 80 is best (15 against 48).
   - T1 is one of the few whole-head thresholds that fail the claim, so the choice decides table1.
   - It also changes fig3b, fig3a-noxious with reading (a), fig4c-weaker and fig5a, compared with T80.

3. **[affects a conclusion] Adopted O1 readings are the author's own.**
   - T1 and T80 are not among the claims file's readings (a), (b) and (c). They are disclosed as an assumption, and Table 1 is the claims file's check.
   - All three listed readings reverse the outcome of fig4c-morphine-vs-placebo (one-tailed) and fig6-no-modulation, and they turn power into partial. This should be stated beside those outcomes.

4. **[affects a conclusion] Subject identity is assumed (cells 15–17).**
   - The order-preserving match is strong (p = 0.002), but the left-out set changes with the threshold. Costs are 47, 50 and 53 for the adopted set and the two swaps.
   - Swapping sub-017 for sub-018 removes fig4c-60min and fig4a. Either swap removes fig5c-within.
   - Table 1 keeps six stimuli in cells where the left-out sub-011 and sub-017 have one marked. This supports the choice, but does not prove it.

5. **[affects a conclusion] A different exclusion reading is used for S1 (cell 65).**
   - head50 was picked as closest to Supplementary Table 1 from only seven readings. Its distance is still 31 over 40 cells, and no whole-head threshold between 50 and 80 was tried.
   - T1 would make fig8c-morphine and fig9 reproduced, and figs11 not reproduced.

6. **[affects a conclusion] The peak-FDR form was picked partly by its match to the paper's colour scale (`peak_threshold`).** This is disclosed and both forms are shown. The topological form makes fig5b and figs4 not reproduced under T1, and figs10 and figs11 not reproduced under head50.

7. **[does not affect a conclusion, as far as I can tell] GLM edge transients (`glm`, `SOS_HP`).**
   - `sosfiltfilt` at 0.01 Hz uses default padding. On white noise, variance in the first and last 30 s is about 12 times that in the middle.
   - Residual variance is then overestimated about 2.6 times, and null t values have SD of about 0.75–0.81 instead of 1. With strongly autocorrelated noise, the SD was 1.24.
   - Absolute t values and cluster presence are therefore uncertain. The size on real data is unknown. The paper does not specify its filter's edge handling.

8. **[does not affect a conclusion] Missing data scored as failure (cell 21).** head50 leaves sub-016 with no noxious stimulus at placebo 90 min. The resulting NaN makes `oc_nochange`, `oc_plac`, `oc_weaker` and `oc_hbt` print "not" or "partial" in the head50 rows. Those rows should read as not computable.

9. **[does not affect a conclusion] Channel covariances set to zero (`View.subject`).** Under reading b, channels are fitted separately and missing covariances become 0. Interpolated variances are then wrong, which may explain the larger pixel t values (-7.8, -7.1).

10. **[does not affect a conclusion] O3 (b) is numerically unstable.** Divisors fall to 0.0043 µM and group means reach 51.7. These rows carry little information.

11. **[does not affect a conclusion] Channel numbering is inferred.** It is stated as an assumption and supported by C18/C19 and C14–C16 (cell 25). That check uses the results under test, so fig3a and fig7 are not fully independent of it.

12. **[does not affect a conclusion] Clock alignment is not established (cells 7–8).** The notebook says so.

**Checks that passed**
- Every reported number derives from the loaded data. The constants typed in are the paper's tables and criteria.
- The exclusion window direction, optical density, Beer-Lambert units, windows, selected channels, test tails and fixed-effects formula follow the claims file.
- `hrf_from_normal` recovered a synthetic response exactly.
- I found no misreading of the paper in the claims file that changes a criterion.

## C. What I could not check

- **Effect of the 36 s onset.** Needed: every sub-010 outcome rerun with the onset at 360 s and with it dropped.
- **Outcomes at threshold 95.** Needed: a T95 row in every variant table.
- **S1 between thresholds 50 and 80.** Needed: the Supplementary Table 1 distance and the S1 outcomes at 60 and 70.
- **GLM calibration on real data.** Needed: residual variance over time per scan, and t-maps with the edges trimmed or a longer pad.
- **S1 with other subject sets.** Needed: fig9, figs10, figs11 and recovery with the sub-011 swap and with the subjects that s1-responders selects. Only fig8c has the swap.
- **Main-figure values and circled clusters.** The supplied text has no main figures, and I did not open the supplement's images. I relied on the claims file for the bar heights and circles.
- **Homer3 defaults.** I did not check the cited commit against the helper module.
