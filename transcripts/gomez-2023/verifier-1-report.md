## A. Outcomes

There are 38 claims in the claims file. The notebook tests 30 and treats 8 as blocked.

| Claim | Outcome | Reason |
|---|---|---|
| units-recorded | reproduced | All 12 counts match exactly (cell 14). |
| state-time-p8 | reproduced | With the scored span as denominator and recordings as the sample, AS is 57.9% and wake 31.2%, both within tolerance. The 40 min denominator misses (61.4%), but any one combination suffices (cell 16). |
| state-time-p12 | reproduced | Same reading: 43.9% and 39.1% against 44.0% and 39.3% (cell 18). |
| continuity-p8-p12 | reproduced, with a caveat | All three measures fall in all four area sets, largest p = 0.012 (cell 20). The measures are the author's own, because the criterion names none. See B1. |
| fig2b-state-p8 | reproduced | All four tests pass 0.025. The weakest is t(7) = 4.38, p = 0.003, d = 1.55, which is the paper's bound (cell 22). |
| fig2d-state-p12 | reproduced | All four pass. The weakest is mPFC, t(7) = 3.44, p = 0.011, against the paper's 3.17 (cell 24). |
| fig3c-spindle-state | reproduced | All four pass on the authors' own onsets. The weakest is t(7) = 3.81, p = 0.0067, which matches the paper (cell 26). |
| fig3s1-spindle-units | reproduced | The rate rises after onset in 8 of 8 pups in all four area sets. It also rises under the peak reading (cell 28). |
| fig4b-movement-state-p8 | blocked: data_missing | Experiment 1 has no movement trace or movement periods (cell 6). |
| fig4c-movement-state-p12 | blocked: data_missing | Same. |
| fig4-no-interaction | blocked: data_missing | Same. |
| fig4b-m1-interaction-p8 | blocked: data_missing | Same. |
| fig4-planned-comparisons | blocked: data_missing | Same. |
| fig4-rate-order | blocked: data_missing | Same. |
| fig5b-responsive-m2-p8 | reproduced | 58.1, 47.2 and 37.7%, all within tolerance. The code's window gives the printed wake and stimulation values exactly (cell 31). |
| fig5b-responsive-mpfc-p8 | reproduced | 38.6, 23.1 and 10.3%, all within tolerance. The code's window again gives wake and stimulation exactly (cell 33). |
| fig5b-m1-most-responsive-p8 | reproduced under reading (b) | M1 is higher in 4 of 6 tests. Three are significant, all favour M1, and each set has at least one. M2 exceeds mPFC for every event. Reading (a) fails. The code's window gives the paper's bound, t = 4.44, as the weakest significant test, so the paper also had exceptions (cell 35). |
| fig5c-responsive-declines-p12 | reproduced | Lower at P12 in 12 of 12 comparisons (cell 37). |
| fig5c-m1-most-responsive-p12 | reproduced under reading (b) | M1 is higher in 6 of 6 and significant in 5. mPFC twitches fail (p = 0.050), so reading (a) fails. The code's window gives the paper's bound, t = 3.13 (cell 39). |
| fig5-response-after-event | reproduced | Peaks follow the event in 24 of 24 profiles, and in 23 of 23 held-out profiles (cell 41). P12 mPFC twitches rest on one unit. |
| fig6b-activation-similar-p8 | reproduced | None of the five tests passes 0.017 on responsive units, the deciding denominator. mPFC twitches give t = 2.77, above the paper's bound of 2.28. They become significant (p = 0.002) with recorded units (cell 43). |
| fig6b-mpfc-stim-lower-p8 | reproduced | t(7) = 5.70, p = 0.0007 (paper 5.91). Significant under every option (cell 45). |
| fig6c-activation-similar-p12 | reproduced | None of the four tests passes on responsive units. M2 stimulations are at p = 0.026, and at p = 0.0095 with recorded units (cell 47). |
| fig6c-mpfc-lower-p12 | reproduced under reading (a) | Wake p = 0.0057, stimulations p = 0.0002. With recorded units only stimulations pass, which would be partial. The code's window gives the paper's t = 4.06 (cell 49). |
| fig6s1-spindles-follow-events-m1-m2 | reproduced | All nine tests pass with observed above chance, under both reshuffles and all five seeds (cell 52). |
| fig6s1-spindles-follow-events-mpfc | partially_reproduced | Stimulations pass (p = 0.002). Wake does not: p = 0.041 uniform and 0.028 intervals, with 7 pups (cell 54). Fragile, see B2. |
| fig6s1-mpfc-twitch-chance | reproduced | t(7) = -0.56 and -0.04, not significant (cell 56). Fragile, see B3. |
| fig6s1-spindles-equal-across-areas | reproduced | None of the four tests passes 0.017. The smallest p is 0.033 (cell 58). |
| fig6s1-spindle-area-differences | reproduced | Twitches t(7) = 3.51, p = 0.0099, matching the paper's bound. Stimulations t(7) = 6.04 (cell 60). |
| no-shared-input | blocked: methods_underspecified | The paper gives no definition, chance level or test and reports "data not shown". |
| urethane-abolishes-states | blocked: data_missing | No EMG, video or state scores. |
| urethane-movement-decrease | reproduced | -87.14 ± 6.77% (paper -87.14 ± 6.75%), significant paired and one-sample (cell 62). The match depends on an assumption, see B4. |
| saline-movement-unchanged | reproduced | +11.02%, paired p = 0.154. Within tolerance and not significant under all three baseline treatments (cell 64). |
| fig7c-urethane-firing-rate | reproduced | Falls of 86.8 to 88.1% in M1 and 90.2 to 92.1% in mPFC, significant under all three readings. The post-injection rate nearly matches the paper's t values (3.82 and 5.08 against 3.83 and 5.01) (cell 66). |
| fig7s1-urethane-spindles | reproduced | Both areas are significant under all three readings, largest p = 0.002 (cell 68). |
| fig7d-isi-post | reproduced under reading (a) | For the longest 5%, both areas pass under both ways of combining units (p ≤ 0.009). The shortest-5% reading fails (cell 70). |
| fig7d-isi-pre | reproduced | None of the eight tests passes 0.025. The smallest p is 0.048 (cell 72). |
| fig7-burst-suppression | reproduced | The share of long intervals after urethane exceeds both comparisons in both areas, for unit ISIs (4.8% and 13.5%) and merged trains (cell 74). |

**Archive check for blocked claims.** I queried Dryad's API.
- **Files:** Version 212314 is the only version listed. It has the six files the notebook lists, with no movement, EMG, LFP or video file. Dryad's methods text says the files hold "all data required to recreate figures and analyses", which is not true for Figure 4. It says raw data can be requested from the authors.
- **Figure 4 claims:** No part can be tested as the criterion defines it. Twitch and wake-movement times exist, but they are right-forelimb onsets, not whole-body movement periods.
- **urethane-abolishes-states:** Only the fall in movement can be tested, and that is judged in urethane-movement-decrease.
- **no-shared-input:** Spikes and events are available, so the block is one of method. The cited Gómez et al. 2021 could supply it, but PMC's XML gave me only the abstract. The abstract mentions coactivation of unit pairs but no procedure.

## B. Problems

1. **[affects a conclusion]** Cell 20, `pfc.discontinuity`. The three measures, the 7-unit draw and the "all must agree" rule are the author's own. They are stated as assumptions and are reasonable. The paper's only evidence is inspection of rasters and LFP, and the notebook shows no raster. A strict reading of the criterion would make this claim blocked as methods_underspecified. The ISI measure also shortens as rates rise. The silent-bin result is not a rate effect: seven units at P8 rates would almost never leave a 1 s bin empty by chance, yet about 30% are empty.

2. **[affects a conclusion]** Cells 50 and 54, mPFC wake test. The partial outcome depends on two pups with 9 and 14 mPFC bursts in total. One has no wake burst and is dropped, giving t(6) where the paper has t(7). The other has one.
   - Without both pups, wake gives p < 0.001.
   - Under the interval reshuffle, p runs from 0.013 to 0.037 over five seeds, crossing 0.017.
   - The arcsine form also decides it. I recomputed from the printed fractions, with chance approximated from event rates. Arcsine of the square root gives p ≈ 0.028, but plain arcsine gives p ≈ 0.006, or 0.009 with the empty pup as zero. The notebook does not show this.
   - The square root is the criterion's choice, and it gives the paper's t = 3.51 in cell 60, so I keep partially_reproduced.

3. **[affects a conclusion]** Cell 56, mPFC twitches. The absence depends on the same two pups, which have 2 and 4 bursts in active sleep. Without them the interval reshuffle gives t(5) = 5.82, p = 0.002, which would reverse the outcome. The uniform reshuffle gives p = 0.060. The paper's t is 2.16, against -0.56 and -0.04 here, so its analysis is not matched. The criterion keeps all pups, so I keep reproduced.

4. **[affects a conclusion]** Cell 62, `pfc.movement`. Setting samples below baseline to zero is not in the Methods, which say only "baseline subtraction". Literal subtraction gives -119%, and the five quietest windows give -76.7%, both outside tolerance. The assumption is stated and all variants are shown. It is reasonable because a fall above 100% makes no sense and the printed mean is matched to two decimals. The fall is significant in every variant. The paper's t = 11.90 is not matched (paired 6.71, one-sample 12.88).

5. **[does not affect a conclusion]** Cells 43 and 47. "Similar" here means only not significant with 8 or 9 pups. Some gaps are large, such as P8 stimulations at 85% against 57%. Three of the t values exceed the paper's bounds: 2.77 against 2.28, 2.73 against 2.53, and 2.57 against 1.73.

6. **[does not affect a conclusion]** Cells 8, 9 and 31. Twitches stop near 600 s in two recordings, and x12L3 (M1-mPFC) has 1740 twitches in one file and 1239 in the other. In the code's window, wake and stimulation percentages match the paper exactly but twitches do not (57.2 against 60.9%, 36.6 against 37.8%). The deposited twitch times may therefore differ from those the paper used. The notebook does not rerun Figures 5 and 6 with the other file's events.

7. **[does not affect a conclusion]** Cell 4. The state labels of x1A2 (P12, M1-mPFC) could not be confirmed from firing, and the pup is kept. The other mPFC pups still favour active sleep by a clear margin.

8. **[does not affect a conclusion]** Cell 50, `pfc.event_periods`. The stimulation period ends at the last stimulation, so a burst evoked by it is left out. The criterion states this assumption. The observed value also counts events just outside a period, while chance uses only events inside it. Both effects are small.

9. **[does not affect a conclusion]** Cell 28, reading (b). A maximum over 50 bins exceeds a baseline mean by chance. The notebook says so and shows the highest pre-onset bin for comparison.

10. **[does not affect a conclusion]** Cell 70. Nine urethane units with no interval are dropped, which probably understates the lengthening.

11. **[does not affect a conclusion]** Cells 3 and 5. The P8 recordings come from 9 distinct pups, not the 10 in the Methods. The notebook reports this.

12. **[does not affect a conclusion]** Claims file. I found no misreading of the paper that changes a criterion. It does not flag that the effect sizes for the spindle-burst tests against chance do not fit paired tests of 8 pups: t(7) = 5.79 implies d = 2.05, not 0.93, and 4.27 implies 1.51, not 1.00. The bounds may come from different tests, or d may be defined differently.

**Code checks.** On synthetic inputs, `rate`, `peth`, `chance` (both modes), `activation_rate` and `movement` gave the expected values. `is_responsive` flagged none of 5000 flat Poisson histograms. The state-rate, responsiveness and burst-rate methods match the authors' repository at the cited commit. I found no hard-coded results, unit errors or leakage.

## C. What I could not check

- **Reruns on the data:** I did not download the dataset, so all outcomes rest on the printed outputs.
- **Protocol and archive notes:** `docs/protocol.md` and `docs/archives/` were not among the files I had. I followed your instructions and Dryad's public API.
- **mPFC wake test:** Per-pup chance values and a plain-arcsine variant would replace my approximation in B2.
- **Continuity:** Example 20 s rasters at each age and area would allow a check against the paper's own evidence.
- **Twitch discrepancy:** Figure 5 and 6 results using the events in `SpindleBursts_Main.mat`, and without the two recordings whose twitches stop early, would show whether it matters.
- **Movement baseline:** Example traces with `moveBL` drawn on them would show whether it acts as a movement threshold, which would support the assumption in B4.
- **Figure images:** Only text was available, so I could not check which bars carry asterisks in Figures 4 to 6.
