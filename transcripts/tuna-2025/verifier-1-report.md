## A. Outcomes

This covers 56 claims, counted from the claim ids: 24 reproduced, 10 partially reproduced, 7 not reproduced and 15 blocked. The notebook's status table blocks 16; I differ on fig3ei. Where readings disagree, I used the one the claims file calls best supported. If it names none, I say which I used.

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-human-conditioning-cs-plus | blocked (data_missing) | All 179 assets are NWB files from 32 rats (archive API). |
| fig1b-human-extinction-no-difference | blocked (data_missing) | Same. |
| fig1b-human-retrieval-cs-plus-early | blocked (data_missing) | Same. |
| fig1d-human-intrinsic-connectivity | blocked (data_missing) | Same. |
| fig1c-human-no-task-connectivity | blocked (data_missing) | Same. |
| fig2d-photometry-habituation-freezing | blocked (data_missing) | Only 3 of 9 rats have usable scores (cells 3, 14). That is too few to test absence with Sex as a factor. |
| fig2d-photometry-conditioning-freezing | blocked (data_missing) | No freezing labels (cells 14, 15). |
| fig2e-habituation-cs-response | reproduced | (a) max: t(8) = 5.11, p = 0.0009. The mean, which is not biased upward, also holds (p = 0.011). |
| fig2j-conditioning-cs-evoked | reproduced | (a) max: 3.91 rises to 11.08, corrected p = 0.21. Five of the six session-fit variants are significant with Sex, but that fit is a variant. |
| fig2k-us-evoked | reproduced | Trials p = 0.58. Trial 1 US is 18.1 against CS 3.9. |
| fig2jk-stimulus-by-trials | not_reproduced | The main test under (a) max gives p = 0.154 and 0.108. This depends on the reading (B1). |
| fig2d-photometry-extinction-freezing | blocked (data_missing) | No freezing labels (cell 14). |
| figs1a-photometry-extinction-sex | blocked (data_missing) | Same. |
| fig2m-cs-onset-decreases | reproduced | (a) max: Time corrected p = 0.0062, early against late p = 0.0034. |
| fig2n-cs-offset-decreases | reproduced | (a) max: Time p = 0.027, early against late p = 0.047, early above zero. This is marginal, and the (a) mean fails. |
| fig2d-photometry-retrieval-freezing | blocked (data_missing) | No freezing labels (cell 14). |
| fig2mn-retrieval-low | not_reproduced | (a) max: early against retrieval p = 0.092 (onset) and 0.101 (offset). It holds for both events under (b) and (c), max and mean (B1). |
| fig2o-calcium-freezing-correlation | blocked (data_missing) | No freezing for either session. |
| fig3a-context-freezing | partially_reproduced | Both habituation comparisons hold (p ≤ 0.0003), but extinction differs from retrieval (p = 0.03). Habituation has 3 rats. |
| fig3d-habituation-no-change | blocked (data_missing) | 3 rats against the paper's 6. The p = 0.18 has no power; the 95% interval is -4.6 to 12.6. |
| fig3h-extinction-transitions | reproduced | Start -3.80 (p = 0.0017), Stop 4.78 (p = 0.0002). Holds in all six variants. |
| fig3l-retrieval-transitions | reproduced | Start -5.42 (p = 0.004), Stop 3.74 (p = 0.0009). Holds in all six variants. |
| fig3n-activity-leads-termination | reproduced | At σ = 3 samples of the 20 Hz trace, leads are 0.47 and 0.41 s, p ≤ 0.005. At 75 ms it is only partial. The test cannot tell a lead from noise (B3). |
| fig3n-closer-in-retrieval | not_reproduced | p = 0.23 to 0.73 in all six variants. |
| fig3ei-extinction-retrieval-same-size | reproduced | The compared sessions are complete (9 and 7 rats). Extinction against retrieval has p ≥ 0.098 in every variant, and p = 0.49 and 0.53 in the main one (B2). |
| fig3op-slope-same | reproduced | Main: p = 0.25 and 0.71. One of six variants gives p = 0.021 for height. |
| figs2b-iti-transitions | blocked (data_missing) | No bouts scored in cued extinction. |
| figs2d-cs-transitions | blocked (data_missing) | Same. |
| fig4c-units-habituation-freezing | reproduced | Trials p = 0.32, Sex p = 0.29, 20 rats. |
| fig4c-units-conditioning-freezing | reproduced | F(5,85) = 25.9. BL 6% against trial 5 at 62%. |
| figs1b-units-conditioning-sex | reproduced | Sex p = 0.0008 with males higher. Interaction p = 0.078. |
| fig4c-units-extinction-freezing | partially_reproduced | The block effect and fall hold and Sex is n.s., but the interaction has p = 0.0067. 11 of 23 rats. |
| fig4c-units-retrieval-freezing | reproduced | Lower at retrieval (p = 0.035 and 0.002). Sex and interaction n.s. Only 9 rats enter the t-test. |
| fig4d-habituation-units-unresponsive | reproduced | 77 units, 0.922 unresponsive (a-ii). The sham CS gives 0.909. |
| fig4e-conditioning-response-types | partially_reproduced | a-ii gives 6, 50, 12 and 36. CS-only and both are outside tolerance, but the class order holds. |
| fig4d-conditioning-cs-us-similar | reproduced | 18 units, p = 0.50 (peak) and 0.33 (mean). Both are above baseline. |
| fig4d-extinction-onset-decreases | partially_reproduced | Early exceeds late (p = 0.0011) and 37 responsive is within tolerance. 120 units is outside 103 ± 10.3. |
| fig4d-extinction-offset-decreases | reproduced | Early above baseline. Early against late p = 0.00013. |
| results-cs-latency | reproduced | Mean 62.3 ms. Both bins p < 0.0005. |
| fig4h-unit-freezing-correlation | blocked (data_missing) | 10 of 22 rats. With 20 points, a significant r² must exceed the tolerance (cell 85). |
| fig4d-retrieval-responsive-units | partially_reproduced | 12 responsive is below 12.6. The peak part holds (5.46 against 3.92). |
| fig4i-retrieval-negative-slope | not_reproduced | The slope is positive in all eight readings, and p = 0.036 under a-ii. |
| fig4f-all-units-onset | reproduced | a-ii: Time p = 9e-5, early against retrieval p = 0.0003. No other baseline or order shows it. |
| fig4g-all-units-offset | not_reproduced | a-ii: Time p = 0.033 and 0.008. Five of the six other combinations are n.s. |
| fig5-extinction-cell-types | partially_reproduced | 68, 16, 21 and 15. Nonresponsive, non-decrement and extinction are outside tolerance. Responsive shares are 0.31, 0.40 and 0.29. |
| figs3-cs-clusters | not_reproduced | The three patterns do not all occur in either phase under any reading (cell 97). |
| figs3-matched-onset-offset | not_reproduced | The matched share is 0 to 0.47, never above one half (cell 99). |
| fig4c-units-context-freezing | reproduced | Extinction p = 0.0035 with a fall; retrieval p = 0.60. 13 and 22 rats. |
| fig6a-initiation-decrease | reproduced | Both tests p < 1e-5. The average is below zero before time 0, also unsmoothed. |
| fig6a-termination-not-significant | reproduced | Own baseline, which matches Figure 6A: t(39) = -0.16, p = 0.88, with a rise. Baseline (a) gives p = 9e-6. |
| fig6b-firing-lower-in-freezing | reproduced | [PEAK] (a): F = 344, both post-hocs significant. The other peaks keep only the main effect (B4). |
| fig6c-six-clusters | partially_reproduced | 5 clusters, 0.603 lower in freezing. |
| fig6de-opposite-clusters | partially_reproduced | Such clusters exist, but hold 0.397 against 0.244 ± 0.024. |
| figs4a-extinction-transitions | partially_reproduced | Initiation holds. Termination is significant (Wilcoxon p = 0.019, own baseline). |
| figs4b-extinction-firing-lower-in-freezing | reproduced | [PEAK] (a) only: F = 194. Peaks (b), (c) and the mean give p = 0.67, 0.27 and 0.20 (B4). |
| figs4c-extinction-clusters | partially_reproduced | 5 clusters, 0.348 higher in freezing. Most units are lower. |

## B. Problems

1. **[affects a conclusion] The claims file appears to misjudge [PCS] (cells 29 to 40).** It calls baseline (a) with the maximum the best supported reading, but the paper's own plots contradict it. My figure values are read by eye.

   | Panel | Figure | (a) max | 5 s baseline, mean |
   |---|---|---|---|
   | 2M | about 6.7, 2.9, 2.0 | 12.6, 5.0, 6.9 | (b) 6.1, 2.1, 1.5 |
   | 2J | about 1.4, 1.4, 3.5, 5, 9 | 3.9, 5.5, 5.6, 6.1, 11.1 | (c) 1.35, 1.21, 2.99, 4.50, 7.86 |

   - The corrected degrees of freedom for 2J under (b) and (c) mean, F(1.41, 7.04) and F(1.41, 7.05), nearly equal the printed F(1.418, 7.092).
   - With a 5 s baseline fig2mn is reproduced. fig2jk is reproduced for maximum (1) and not for maximum (2).
   - I kept the claims file's reading in A.

2. **[affects a conclusion] fig3ei is blocked although it can be tested (cells 0, 55).** Its criterion concerns extinction against retrieval only, and those rats are complete. The missing habituation rats enter only through the shared model, and dropping habituation leaves the result n.s.

3. **[affects a conclusion] The lead in fig3n-activity-leads-termination is not informative (`slope_times`, cell 51).**
   - The search is confined to the second before freezing ends, so every lead is positive and an arbitrary time averages about 0.5 s.
   - I ran the function on white noise and random walks. Mean leads were 0.52 to 0.53 s, always significant against zero, and within tolerance in 73 to 79% of simulated groups of nine.
   - The criterion is met, but this is not evidence of a 500 ms lead. The notebook has no such control.
   - Figure 3M looks more heavily smoothed than any reading tested, which could also matter for fig3n-closer-in-retrieval.

4. **[affects a conclusion] [PEAK] (a) creates its own effect (cells 110, 119).**
   - Shifted bout times give p < 0.05 in 100 of 100 runs for both sessions.
   - The real difference still exceeds every shift (-1.15 against at most -0.95; -1.06 against at most -0.98), so some main effect remains.
   - The termination post-hoc has no support outside (a). figs4b has no significant main effect outside (a).
   - The same selection makes every cluster significant in cells 113 and 121. For example, a 36-unit "higher" cluster has p = 0.11 on the mean.

5. **[affects a conclusion] Unit z-scoring uses a-ii, the trial average first (`unit_z`).**
   - The Methods sentence z-scores and then averages, which is a-i. The helper states a-ii as an assumption but does not mention this conflict.
   - a-ii is defensible because only it gives counts near the paper's. That is calibration to the result and should be stated.
   - It decides fig4f, fig4g, fig4e, fig5 and the responsive-unit claims.

6. **[affects a conclusion] One reading was not run (`unit_z`, `cs_free_counts`).** The docstring says order does not matter for baselines (b) and (c). For (c), a trial-averaged CS-free histogram has a smaller SD than single bins, so (c) with order (ii) is a distinct reading. It could change the counts and the Time effects.

7. **[affects a conclusion] The timing of RErec at retrieval is unresolved (cells 11, 21).**
   - `EVT04` and `EVT05` run from 305.6 to 465.8 s, past the end of the recording at 416.3 s. The selected tones run from 186.3 to 346.6 s.
   - None of its 10 units respond, and the rat is kept without a variant that excludes it.
   - The responsive count misses tolerance by one unit (12 against 12.6).

8. **[does not affect a conclusion] Blocking is inconsistent.** fig4h is blocked with 10 of 22 rats, while fig4c-units-extinction-freezing is tested with 11 of 23. The power argument in cell 85 justifies fig4h, but the reason should be stated as power together with missing data.

9. **[does not affect a conclusion] The load-cell identity and scale are assumptions (`LOADCELL_FULL_SCALE`).** They are stated and reasonable, and 3% and 10% thresholds are shown. At 10%, the all-trials reading of fig4c-units-retrieval-freezing loses significance (p = 0.078). The clipping midpoint is +760 raw units, above the 5% threshold of 624, so the resting level matters and is not reported.

10. **[does not affect a conclusion] Sham rates are close to the real rates in some sessions.** In habituation 7.8% of units respond, against 9.1% for the sham. In late extinction the sham rate is 10.8%. In my Poisson simulations low-rate units crossed z = 3 more often: 19% at 0.5 Hz over 5 trials, against 0.3% at 30 Hz.

**Checks that passed**
- `rm_anova` and `freezing_effect` match statsmodels.
- `tukey_rm` matches a paired t-test for two levels.
- `mixed_model` matches the balanced ANOVA and the statsmodels REML estimates.
- `counts` and `runs` behave as intended.
- The freezing rule matches `Behavior_MedPc_.m` at the cited commit.
- The archive's file list agrees with the notebook's missing sessions.
- I found no hard-coded results and no train/test leakage; no claim uses a decoder.

## C. What I could not check

- **Photometry freezing in extinction and retrieval.** Cell 14 prints only labels starting with "fr" or "end", and cell 15 lists all labels for conditioning only. A full list of acquisition, interval and processing objects for these files would confirm the blocks. The API shows only file names and sizes.
- **Load-cell resting level.** The median raw FP64 value during still periods, per file, would settle whether the 5% threshold is centred correctly.
- **fig3n against chance.** Leads computed at shifted bout times, plus σ of about 0.3 s, would show whether the result exceeds noise.
- **Termination in fig6b and figs4b.** The shifted control reports only the combined difference. Separate initiation and termination values are needed.
- **Unit reading (c) with order (ii), and retrieval results without RErec.** Neither is in the outputs.
- **Whether other label tests change figs3.** Cell 97 uses each comparison's own SD. Pooled-error Tukey results would show whether small clusters are only underpowered.
- **The paper's source data.** The Supplementary Data file was not in my materials and I did not seek it. It could settle B1, B4 and B5.
