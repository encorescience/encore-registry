**A. Outcomes**

Of 49 claims, I find 40 reproduced, 8 partially reproduced, 1 not reproduced and 0 blocked. Where a result is random, I used the claim's own seed (+0), the rule the notebooks state. Cell numbers are 0-based notebook indices.

| Claim | Outcome | Reason |
|---|---|---|
| fig1d-trial-outcomes | reproduced | 8 of 8 values are within tolerance (nb1 [13]). |
| fig1d-performance-equal | reproduced | 73.6% and 74.8%, p = 0.561, against the paper's 74, 75 and 0.56. |
| fig1-lick-onsets-after-stimulus | reproduced | 99.3% (a) and 99.2% (b), within 97 ± 3. |
| disc-no-lick-mostly-cr | reproduced | All three poolings are within tolerance. |
| disc-wrong-port-rare | reproduced | Scored responses give 0.121 and 0.113 pooled, and 0.126 and 0.117 by session. Lick onsets do not fit (0.091 and 0.046), but one reading is enough. |
| fig1g-alm-gating | partially_reproduced | tCR is above 0 and below tHit. vCR is also above 0, [0.008, 0.040] with a run of 6 bins, so two of three conditions hold under both readings and all seeds. |
| fig1s1k-amm-visual | reproduced | vHit [0.071, 0.235] and vCR [0.030, 0.180]. |
| fig1s2b-rates-span-orders | reproduced | The ratios are 1009 and 782. The 5th to 95th percentile ratios are only 55 and 35. |
| fig1h-thit-tcr-discriminability | partially_reproduced | MM is 37.1% against 32.9 ± 3.3; the other three areas are within. Three of five seeds give "reproduced". |
| fig1h-enhanced-when-relevant | reproduced | 73 to 97% of significant neurons in each area. |
| disc-thit-tfa-similar | reproduced | Counts are 0, 2, 0 and 6, as printed. With 120,000 permutations they are 0, 0, 0 and 2. |
| fig2b-both-preferences | reproduced | 38 neurons prefer touch and 27 prefer light. |
| fig2c-rule-discriminability | reproduced | 4.5, 1.9, 20.7 and 9.8%, all within. One other seed gives "partially" and one gives "not". |
| fig2d-no-stimulus-discriminability-before | reproduced | 0, 0.6, 0 and 0.4%. |
| fig2e-stimulus-discriminability-after | partially_reproduced | MM is 17.9% against 15 ± 1.5; the sensory areas are above the motor areas. Two of five seeds give "reproduced". |
| fig2f-prestim-predicts-touch-response | reproduced | MM r = 0.94 and ALM r = 0.85, both p < 0.001. The correlation survives independent split halves (0.84 and 0.71). |
| fig3b-lda-rule-decoding | reproduced | All four medians are within tolerance and above shuffled, for all seeds. |
| fig3s1a-svm-rule-decoding | reproduced | All within tolerance and above shuffled, with either normalization. |
| fig3s1b-random-forest-rule-decoding | partially_reproduced | ALM is 0.626 against a lower limit of 0.630. The other four seeds give "reproduced". |
| fig3c-motor-rule-decoding-robust | reproduced | True and shuffled intervals are apart in MM and ALM. |
| fig3c-sensory-rule-decoding-limited | reproduced | Both true intervals are above 0.5 and overlap the shuffled ones. |
| fig3e-stimulus-decoding-after | reproduced | Intervals are apart in 4 of 4 areas. |
| fig3d-no-stimulus-decoding-before | reproduced | Intervals overlap in 4 of 4 areas, and all true intervals include 0.5. |
| fig4c-prestim-distance-predicts-poststim | partially_reproduced | p = 0.009 with the Methods' constant. The top half is larger (1.17 against 0.97). |
| fig4e-subspace-overlap-lower | partially_reproduced | All four differences are negative with p < 0.05, but none is within tolerance (-0.299, -0.194, -0.447, -0.443). None of 100 further splits fits all four. |
| fig4f-overlap-pre-post-correlated | reproduced | r = 0.705 (a) and 0.717 (b), p < 0.001. Centered PCA gives only 0.516. |
| fig4s1e-stimulus-cd-aligned | partially_reproduced | S1 and S2 are apart and within tolerance. MM overlaps, [0.221, 0.549] against [0.150, 0.442]. |
| fig4s1e-stimulus-cd-alm-not-aligned | reproduced | [0.244, 0.492] overlaps [0.143, 0.323]. |
| fig4s1f-choice-cd-not-aligned | reproduced | Overlap in all four areas. |
| fig4s1h-choice-cd-lick-direction | reproduced | Overlap in all four areas. |
| fig5a-lick-switch | reproduced | 4 of 4 changes have separate intervals in the right direction. |
| fig5b-first-hit-near-cue | reproduced | Count reading (iii) gives exactly 88 and 91. The shares up to trial 10 are 0.59 and 0.65, or 0.60 and 0.67 with the authors' trial numbers. |
| fig5d-motor-touch-to-light | reproduced | MM -0.358 [-0.619, -0.091] and ALM -0.249 [-0.479, -0.009]. ALM is marginal: one seed reaches 0.002, and resampling mice gives 0.021. |
| fig5e-motor-light-to-touch | partially_reproduced | MM holds. ALM is 0.213 [-0.025, 0.435] for the fraction classified. The posterior variant passes in both areas. |
| fig5s1-sensory-no-trend | reproduced | All four intervals include 0. |
| fig6c-motor-prestim-tactile | reproduced | MM [-0.658, -0.125] and ALM [-0.706, -0.013]. |
| fig6c-sensory-sham-amm-prestim-tactile | reproduced | All three intervals include 0. |
| fig6s1b-prestim-hit-rate | not_reproduced | At the claim's seed ALM is [-0.459, 0.005], and S1/S2 [-0.298, -0.006] excludes 0. This is sampling noise at the boundary; see B1. |
| fig6d-poststim-tactile | reproduced | All three intervals are below 0. |
| fig6s2g-prestim-visual | reproduced | MM and AMM are below 0; ALM includes 0. |
| fig6s2h-poststim-visual | reproduced | All three are below 0. |
| fig6s2gh-sensory-visual-unaffected | reproduced | Both intervals include 0. |
| fig6-ppc-sensitivity | reproduced | All four are below 0. Tactile after onset is marginal (-0.004), and one seed gives "partially". |
| fig6s12-ppc-hit-and-fa | reproduced | It holds with the criterion's rounding allowance (bounds 0.000 and -0.001). One seed gives "partially". |
| fig6f-simple-task-prestim-unaffected | reproduced | All three include 0. |
| fig6g-simple-task-poststim | reproduced | All six intervals are below 0. |
| fig6fg-simple-task-amm-ppc-unaffected | reproduced | All four include 0. |
| fig6i-lick-production-cross-modal | reproduced | All three include 0 on short trains. |
| fig6j-lick-production-simple-task | reproduced | All three include 0 in the main reading, but this depends on a trial-removal choice; see B2. |

The paper's only stated chance level is 0.5 for decoding and AUC. Shuffled accuracies (about 0.50 to 0.52 in the bootstraps) and permuted-label AUC shares (0 to 1.1%) agree with it.

**B. Problems**

1. **[affects a conclusion]** fig6s1b, nb3 [17]: the outcome comes from 1000-sample noise.
   - The other four seeds give "reproduced".
   - So does the same estimator with 10,000 samples: ALM [-0.465, -0.004], S1/S2 [-0.305, 0.013].
   - "Not reproduced" should not be presented as evidence against the paper.

2. **[affects a conclusion]** fig6j, nb3 [39] and `inhibition_counts`: the result depends on which laser-only trials are removed, and the authors' own computation was not run.
   - The main reading removes trials with a lick from -0.2 to 0.1 s of laser offset. The 0 to 0.1 s part lies inside the "after" window, so this lowers the "after" probability.
   - With no removal, MM [0.016, 0.440] and ALM [0.018, 0.366] exclude 0, which would mean "not reproduced". The direction is more licking, so it does not suggest an inability to lick.
   - The helper's comment says the simple-task code counts short-train licks from laser onset. That is incomplete. `photoinhibition_analysis_tactileDetection.m` line 219 computes `lick_prob(2,2) - lick_prob(4,1)`, and the section titled "iti vs. window after laser offset" plots it.
   - That takes "after" from laser offset, with removal around offset, and "before" with removal around laser onset. This matches the legend and is missing from the variants.

3. **[affects a conclusion]** fig1h, fig2e and fig3s1b are partial at the claim's seed but reproduced at 3, 2 and 4 of 5 seeds. In fig3s1b, ALM misses by 0.004 and would pass if rounded to two digits like the paper's value. fig2c, fig5d, fig6-ppc-sensitivity, fig6s12 and disc-thit-tfa-similar pass at the claim's seed but fail or drop at one or two others.

4. **[affects a conclusion]** fig4c, nb2 [19]: the outcome depends on the normalization constant. The Methods' constant of 5 gives p = 0.0065. The code's version without a constant gives 0.0007 (20,000 shuffles), and unsmoothed rates give 0.0001. The partial outcome follows the criterion, but the discrepancy may be only this Methods/code difference.

5. **[does not affect a conclusion]** fig4s1e, MM: there is a likely explanation the notebook does not mention.
   - In `CM_coding_dimension_bootstrapping.m`, `DP_stim` and `DP_choice` are not cleared between areas (line 117 clears only the `resampled_*` arrays).
   - With the filter of more than 10 units, S1, S2 and MM have 8, 7 and 5 sessions. The MM average would then include three stale values from S1 and S2.
   - My arithmetic from the notebook's filtered results gives an interval width of about 0.21, equal to the paper's 0.21. It gives a mean of about 0.42, against 0.31 clean and 0.48 printed.
   - This is inferred from reading the code, not from running it. `CM_coding_dimension_lick_trials.m` has the same pattern.

6. **[does not affect a conclusion]** fig6i, nb3 [37]: the long-train variant gives [-0.179, 0.254], [-0.307, 0.032] and [-0.241, 0.157]. These match the paper's printed intervals, so the printed numbers appear to come from 2 s trains counted from laser onset, not the short trains in the legend. Both readings include 0. The long-train variant with no trials removed does not (MM [-0.342, -0.024]).

7. **[does not affect a conclusion]** `change_boot`: "before" and "after" licks on the same laser-only trials are resampled independently, which ignores the pairing. The authors' code does the same. It can bias the interval width in the no-change claims fig6i and fig6j.

8. **[does not affect a conclusion]** nb1 [12] says readings (a) and (b) of the removed trials "are the same here". They are not: trials with licks from -1 s are absent from the files, so reading (b) cannot be tested. This also applies to fig1d-performance-equal.

9. **[does not affect a conclusion]** nb1 [11]: 12 of 845 units exceed the paper's 0.5% interval-violation limit and are kept. Dropping them barely changes fig1h, fig2c and fig2e. The population analyses were not repeated without them.

10. **[does not affect a conclusion]** fig4e and fig4f use 12 ALM sessions where the paper has 11. One session has exactly 10 units, so the Methods keep it and the code drops it. The variant with more than 10 units gives the same outcomes.

I found no train/test leakage, unit errors or hard-coded results. On synthetic data, smoothing, Kendall's tau, bootstrap AUC, the diagonal discriminant, the transition bootstrap and `change_boot` behaved as expected. I found no misreading of the paper in the claims file that changes an outcome.

No claim is treated as blocked. The archive lists 179 files for this version, 49 of them recordings, which matches the notebooks.

**C. What I could not check**

- **Authors' version of Figure 6j:** print the change using line 219 of the simple-task script, with separate trial removal for "before" and "after".
- **Lick coverage before the laser:** fig6i and fig6j need licks back to -2.8 s. Print the earliest lick time, or the time covered before each laser-only trial.
- **Cause of the MM mismatch (B5):** add a variant of `cd_boot` that carries over values between areas as the authors' code does.
- **Unit exclusions:** L-ratio, drift and presence cannot be checked, because the units table holds only spike times and observation intervals. Rerunning the decoding and coding-dimension claims without the 12 units would settle the interval-violation part.
- **Last 20 trials removed:** nb1 [5] supports this only indirectly for the recordings, and nothing tests it for the inhibition sessions. The Zenodo tables' trial numbers might show it.
- **`docs/protocol.md` and `docs/archives/`** were not in my directory. I took the seed rule from the notebooks and could not confirm it against the protocol.
- **Figures:** I read the printed outputs, not the plotted images.
