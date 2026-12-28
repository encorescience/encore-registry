## A. Outcomes

The claims file has 26 claims. By my count 15 are reproduced, 9 partially reproduced, 2 not reproduced and 0 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig2a-five-class-accuracy | partially_reproduced | The peak is 42.2% (CI 38.3 to 46.1), within tolerance and above 22.3%. Its latency is 2.56 s, outside 2.79 to 3.41 s. The plateau is flat: 1 of 5 seeds and reading C-b (2.88 s) would pass (cell 14). |
| table2-individual-peaks | partially_reproduced | 6 of 10 accuracies and 5 of 10 latencies are within tolerance. C-b gives 8 and 6 (cell 16). |
| fig2b-confusion-common-joints | partially_reproduced | Mean cell is 4.0% within common joints and 2.1% between, and all recalls are above 20%. Palmar grasp recall (38.2% pooled, 38.5% averaged) is just under the 38.7% limit. One of 5 seeds passes (cell 18). |
| figs2d-window-length | reproduced | All 8 peaks are within tolerance. The gain is 11.8 points from 0 to 1.0 s and -0.9 from 1.0 to 1.4 s, and it holds in all seeds and C-b (cell 20). |
| fig2a-accuracy-before-cue | reproduced | Accuracy is 35.6% at the last step before the cue, above 22.3% without a break since -0.75 s (cell 22). The subset crosses 38.1% between -0.5 and -0.25 s (cell 24). |
| accuracy-at-both-cz-peaks | reproduced | With the 0 s window, accuracy is 31.1% and 29.4% against 22.3% (cell 30). |
| fig3a-subset-three-class-accuracy | reproduced | All 6 subset readings match, with peaks of 50.8 to 53.0% at 2.81 to 2.88 s. Across seeds 2 to 6 of 6 match, and one is enough (cell 24). |
| fig3b-subset-confusion | reproduced | 6 of 12 readings match and the rest are above chance (cell 26). |
| fig2e-cz-peaks | partially_reproduced | The positive peak is at 0.566 s, outside 0.45 to 0.55 s. The negative peak at 1.145 s, the signs and the intervals pass (cell 28). |
| table3-peak-values | partially_reproduced | 16 of 20 means (reading a) and 17 of 20 (reading b) are within tolerance (cell 32). |
| friedman-peak-amplitude | partially_reproduced | Positive peak p = 0.024. Negative peak p = 0.18 (a) and 0.13 (b) (cell 34). |
| friedman-peak-latency | partially_reproduced | Positive peak p = 0.023. Negative peak p = 0.95 (a) and 0.16 (b) (cell 35). |
| fig3d-subset-cz-similar | reproduced | All three classes pass in all six subset readings (cell 37). |
| fig2c-difference-topoplots-central | reproduced, resting on an assumption | With the monopolar reference and mean statistic, the maximum is on Cz at 0.75 s and 38 of 41 significant electrodes are central and in the window. The t statistic gives partial. The common average puts the maximum on POz and gives partial or not reproduced (cell 39). |
| fig2c-only-negative-peak-significant | not_reproduced | The adopted reading passes on the claim's seed, but only 2 of 5 seeds pass, and both parts hold in only 47 of 100 further shuffles. Six of the 8 readings fail on the claim's seed (cell 41). |
| fig2c-no-lateralization | reproduced | Significant electrodes lie on both sides in all 8 readings and all seeds. Central means are 1.80 uV left and 1.91 uV right (cell 43). |
| fig3c-subset-topoplots | partially_reproduced | Readings disagree. With the adopted one, the posterior ratio is higher than in the full group in all six subsets, but the central maximum is in the 0.75 to 1.25 s window in only one (cell 45). |
| fig4c-training-cue-positivity-reduced | reproduced | The largest values before the negative peak are -0.28 and -0.82 uV, against 8.34 uV (group) and 5.29 uV (P09) offline (cell 57). |
| fig4c-training-sessions-differ | reproduced | Intervals are apart for all of 0.5 to 1 s. Session 2 has a negative local minimum (-0.78 uV at 1.71 s) and session 1 does not. That minimum's interval (±0.89) includes 0, which the criterion allows (cell 59). |
| table4-online-accuracy | reproduced | 65.3%, 70.8% and mean 68.1%, above both printed levels. Also passes with detections limited to the 60 s (cell 49). |
| table4-online-detection | reproduced | Stored detections give 49/188 and 48/130, with 3.2 and 3.6 FP/min. The criterion sets no limit on detection time; limiting to the 60 s gives partial (cell 47). |
| figs1ab-reporting-offset | reproduced | Offsets are 2.2 and 4.2 s, or 2.2 and 3.9 s with the 60 s limit (cell 51). |
| online-training-latency | reproduced, weakly | R-a gives 1.875 and 1.500 s, R-b 1.9375 and 1.500 s. Four of 5 (R-a) and 3 of 5 (R-b) seeds pass (cell 53). See B8. |
| figs1cd-classifier-sequence | partially_reproduced | In-sample output (a) passes. Held-out output (b) keeps the order, but a step falls outside 350 to 650 ms in 9 of 10 runs (cell 55). The criterion defines no partial; this grade is mine. |
| fig4d-test-mrcp | reproduced | Minima are -5.51 and -4.16 uV against -3.32 and -2.31 in training. The following maxima are positive and all intervals exclude 0 (cell 61). |
| fig6-test-topoplots | not_reproduced | Readings disagree. I adopt the common average, since the figure shows the classifier's input. There the session 1 central mean at -1.4 s is +0.01 uV and the side fails at -0.6 s. Monopolar gives partial (cell 63). |

## B. Problems

1. **[affects a conclusion] ICA component choice (`artefacts`, cell 7).** Reading P-b asks for inspection with each choice listed. The notebook uses the top ICLabel class and prints only counts.
   - It removes 16 of 19 components in P05 and 9 of 13 in P10, leaving 3 and 4.
   - Removing eye components only raises the group peak from 42.2% to 45.7%, and P05 from 43.8% to 58.5% (cells 14 and 16). fig2a and table2 stay partial.
   - The eye-only variant was not run for table3, the Friedman tests or the topoplots, so their dependence on this choice is unknown.

2. **[affects a conclusion] Single label shuffle (`shuffled`, cells 39 and 41).** The verdict for fig2c-only-negative-peak-significant depends on the random shuffle. The positive-peak map is significant in 53 of 100 shuffles, so a "reproduced" from the claim's seed would not be reliable.

3. **[affects a conclusion] Online noisy channels never inspected (`KEEP`, cell 53; `keepc`, cell 63).** The paper preprocesses the online data in a similar manner, which includes removing noisy channels. Only AFz is dropped, and this is not stated as an assumption.
   - In fig6, session 1, F3 is the lowest electrode at -1.4 s. F3 is also P09's largest-deviation channel offline (12.2 uV against a median of 2.8).
   - The common-average sign there rests on 0.01 uV, so dropping one channel could flip it and move that reading to partial.

4. **[affects a conclusion] Common average or monopolar reference (cells 38, 39 and 63).** fig2c-central, fig3c and fig6 change outcome with the reference. Monopolar is a reasonable stated assumption for the difference topoplots, because the paper describes re-referencing only under Classification. Cell 62 states no adopted reading for fig6.

5. **[does not affect a conclusion, as far as the outputs show] Uneven noisy-channel choice (`NOISY`, cell 7).** P01 loses C1 (median 2.4), C2 (5.4) and CPP3h (6.8). F3 in P03 (13.8) and P10 (14.4), and FC6 in P06 (15.1) and P08 (14.5), are kept. P06 and P04 then lose 132 and 85 trials to the amplitude limit, which may come from channels the authors would have removed.

6. **[does not affect a conclusion] Variant P-c is not as defined (`prepare`, `x_none`).** The claims file removes only AFz and keeps the rejection steps. The notebook also removes the `NOISY` channels and rejects no trials. Only the second change is stated.

7. **[does not affect a conclusion] ICA seeds add no robustness (cells 7, 28 and 32 to 35).** Every fit stopped at the 500-iteration cap, and convergence is not reported. Kept components and Cz values are the same across seeds to the printed precision. The five identical rows are one result, not five confirmations.

8. **[does not affect a conclusion] Weak test of t_train (cell 53).** The curves are nearly flat (49 to 56% in session 1). A time drawn at random from the 17 steps passes in 35% of cases for session 1 and 29% for session 2, about 10% for both.

9. **[does not affect a conclusion] In-sample classifier output (`sequence`, cell 55).** Reading (a) scores trials at the times used to train the pre, movement and post classes, so the spacing is largely built in. Movement peaks are about 0.9 in-sample and 0.3 held out.

10. **[does not affect a conclusion] Detected-class codes not sourced (`score_online`).** The mapping 1 = palmar grasp, 2 = hand open has no citation or check. A swap would give about 35% and 29%, so the match supports it, but only after the fact.

11. **[does not affect a conclusion] Reduced repetitions.** C-b uses 1 or 2 repetitions and a narrower time range in place of 10 x 10. The outputs label this.

12. **[does not affect a conclusion] Claims-file criteria.**
    - The fig6 measure averages central electrodes under a common average, which pulls it towards zero.
    - The fig3c "occipital" measure rests on POz alone, as the montage has no O electrodes.
    - The table4-online-detection criterion does not say whether detections outside the 60 s count.
    - I found no misreading of the main text.

**Checks that passed**
- **LDA:** scores match a direct implementation to 1e-13. The analytic shrinkage was 0.353 against 0.344 from my own formula, a small normalisation difference.
- **Cross-validation:** folds are disjoint and stratified. Pure noise gives 19.8% ± 0.3 against 20% chance, so I found no leakage. ICA and rejection use all trials but no labels, as in the paper.
- **Permutation test:** the family-wise error is 5.1% (mean) and 4.9% (t).
- **Other helpers:** `peaks`, `reject`, `interpolation`, `window_offsets` and `score_online` behaved as documented on small examples.
- **Significance levels:** my one-sided adjusted Wald calculation gives 22.2% and 38.1% for 81 time points, against the printed 22.3% and 38.1%. The notebook does not compute these. Chance levels of 20% and 33.3% fit the balanced classes.
- **Archive:** Zenodo lists the same 15 files, sizes and MD5s as cell 1. No claim is treated as blocked.

## C. What I could not check

- **Component choices.** A list per participant with ICLabel class, probability and map would allow this.
- **Dependence on component removal.** Table 3, the Friedman tests and the fig2c and fig3c results under the eye-only variant would show it.
- **What drives trial rejection.** Counts of amplitude rejections by channel for P04 and P06 would show whether noisy channels were left in.
- **Online channel quality.** The cell 7 neighbour table for the four online files, and fig6 without F3, would settle B3.
- **Event and class codes.** I did not open the deposit's description PDF. Printing its code table, and `detected_class` against `prob_778` and `prob_779` at detections, would confirm the mapping.
- **Supplement and figures.** Only the main text was supplied. I could not verify the six eligible participants, the Supplementary Table 2 targets, values read from figures, or whether Supplementary Figure 1c,d shows peaks near 0.9 or 0.3, which would decide between readings (a) and (b).
- **ICA convergence.** The final weight change for each fit would show it.
- **Real-data steps.** I did not download recordings, so GDF reading, filtering and ICA were checked only by reading the code and outputs.
