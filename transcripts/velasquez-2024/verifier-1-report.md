## A. Outcomes

All 21 claims are tested and none is treated as blocked. My tally is 11 reproduced, 4 partially reproduced and 6 not reproduced. Cell numbers are 0-based.

| Claim | My outcome | Reason |
|---|---|---|
| simon-effect-overall | reproduced | Cell 21, correct trials: 391.7 vs 471.2 ms; paired t(22) = -15.53, unpaired t(44) = -5.29, both p < 0.001. The printed -3.38 is approached only by the unpaired test with error trials included (-3.28, p = 0.002). |
| stroop-effect-overall | reproduced | Cell 23: 646.3 vs 807.7 ms; paired t = -14.02, unpaired t = -5.99, both p < 0.001 (printed -6.47). |
| simon-effect-group | not_reproduced | Cell 25, correct trials as the criterion requires: high 71.95, low 86.35 ms, F = 2.07, p = 0.165, both means outside tolerance. The printed means come back only when error trials are included (44.92 and 60.99 ms, F = 4.95, p = 0.037). |
| stroop-effect-group | reproduced | Cell 27: 159.53 vs 163.11 ms, p = 0.881, both means within tolerance. |
| error-rates-group | partially_reproduced | Cell 29: no Holm p below 0.05 (smallest 0.589). The Simon incongruent rates are 0.193 and 0.215 against 0.013 and 0.005 printed, and means fail under both counting rules. |
| reaction-time-group | partially_reproduced | Cell 31: all four p ≥ 0.45. The high group is not faster on Simon congruent (392.5 vs 390.9 ms), and both Simon incongruent means are outside tolerance. |
| gold-msi-no-relation | reproduced | Cell 33: 0 of 12 correlations significant; largest is r = 0.225, p = 0.301. The median split also gives none. |
| condition-waves-no-group-difference | not_reproduced | Cell 37: 2 of 240 tests survive Holm (Stroop congruent N450 slope at Cz and Pz), so the criterion fails. This is weak evidence (B3). |
| n100-mean-amplitude-simon | partially_reproduced | Cell 39: Cz p = 0.031, Pz p = 0.016, Fz p = 0.950, in the claimed direction. Both low-group means are outside tolerance. It is partial in all ten variants. |
| n100-mean-amplitude-stroop | reproduced, fragile | Cell 41, main pipeline: Cz p = 0.039, Fz p = 0.020, Pz p = 0.256, 4/4 means within tolerance. The outcome depends on the rejection rule (B1). |
| n100-difference-direction | reproduced | Cell 43: the signs hold at 4/4 places in every variant. No high-group mean differs from zero (p = 0.11 to 0.29). |
| n450-mean-amplitude-simon | not_reproduced | Cell 45: Cz p = 0.337, Pz p = 0.241, with the low group larger and 0/4 means within tolerance. It fails in all ten variants. |
| n450-mean-amplitude-stroop | reproduced | Cell 47: smallest p = 0.233, BH 0.387; it holds in all variants. |
| p200-p300-mean-amplitude | reproduced | Cell 49: 1 of 12 uncorrected (Stroop P300 Cz, p = 0.032), BH 0.096. It fails under the 100 uV limit, no rejection and 26 participants. |
| n100-peak-amplitude-stroop | partially_reproduced | Cell 51: P2 gives p = 0.025 (Cz) and 0.030 (Fz), but only 2/4 means within tolerance. P1 is significant at Fz only, with 3/4. |
| other-peak-amplitudes | not_reproduced | Cell 53, P2: Simon N100 at Pz, p = 0.010, Holm 0.031. P1 gives none after Holm. The claims file notes the supplement's own means give F > 5 there, so this agrees with the supplement and not the Results. |
| n450-latency-simon-pz | not_reproduced | Cell 55: the high group is later under every reading (P1 497.5 vs 486.0 ms, p = 0.324; P2 503.3 vs 496.5 ms, p = 0.400). No variant is significant. |
| other-latency-auc-slope | not_reproduced | Cell 57: 4 of 71 survive Holm, all latencies (Simon N100 Cz, Simon P300 Cz, Stroop N100 Pz, Stroop P200 Pz). P1 gives two different tests. Two variants give none. |
| f8-larger-than-f7-simon | reproduced | Cell 59: P300 +2.74 uV and N450 +2.45 uV; Holm p ≤ 0.0045 under both ANOVA forms. It is partial without ICA and with absolute values. |
| f7-f8-no-interactions | reproduced | Cell 61: smallest Holm p = 0.129 (N450 group by channel, uncorrected 0.032). It holds in all variants. |
| hemispheric-no-group-difference | reproduced | Cell 63: 0 of 40 below 0.05, smallest Holm 0.225. The within-participant variant, which does not decide, gives Simon N100 mean at Holm 0.023. |

## B. Problems

1. **[affects a conclusion]** Cells 13, 14, 41 and `limit`: the rejection rule was changed after results were seen.
   - The notebook discloses this. The first rule (100 uV at five sites) gives *not_reproduced* for n100-mean-amplitude-stroop, and the replacement (median + 3 MAD) gives *reproduced*.
   - The stated reason was a noisy F7 in participant 115. Applying the 100 uV limit to the midline sites also deals with that, and it gives *partially_reproduced* (Cz p = 0.074).
   - Across the nine 23-participant pipelines the outcome is reproduced in 4, partial in 3 and not reproduced in 2.
   - Participant 115's limit under the new rule is 300 uV, so large artifacts can pass.
   - n100-peak-amplitude-stroop also moves, from partial to not reproduced, under either 100 uV rule. The conclusions for both claims must say this.

2. **[affects a conclusion]** Cells 6, 7, 25 and 29: the paper's Simon analysis appears to have counted error responses as correct.
   - The deposited Simon means equal the means over all responses in 26 of 26 participants.
   - The paper's Simon error rates resemble the no-response rates (0.0069, 0.0032, 0.0104, 0.0068 against 0.008, 0.004, 0.013, 0.005).
   - The simon-effect-group failure should therefore be reported as "holds only with error trials included", not as a plain absence of the effect.
   - The paper's Simon ERPs may contain these trials too. The "all responses" variant covers this, and N450 mean amplitude and latency still fail.

3. **[affects a conclusion]** Cell 37, `measures` and `find_peak`: the condition-waves outcome rests on slope tests with missing participants.
   - When a window has no local extremum, the peak falls back to the largest sample. If that is the first sample, the S1 slope is undefined and the participant is dropped.
   - The two surviving tests have n = 7 and 10, and n = 9 and 10, not 11 and 12. In total 40 tests have fewer than 23 participants, with a minimum of 13.
   - No mean, peak, latency or area test survives Holm in the main pipeline.
   - There are 80 Holm families, so about four would be expected to show a false positive if there were no true differences and the families were independent. The surviving tests also change between variants.
   - The criterion still gives not_reproduced, but this is not evidence of a real group difference.

4. **[affects a conclusion]** Cells 53 and 57: both "no other difference" failures depend on the peak rule.
   - other-peak-amplitudes flips to reproduced under P1.
   - For other-latency-auc-slope, P1 and P2 find entirely different significant tests, and the 150 uV and all-responses variants find none.
   - P2 can jump between peaks of opposite polarity, which makes latency unstable. The claims file calls this choice an assumption.

5. **[does not affect a conclusion]** Cells 15, 16 and 37: later components are much larger than the paper's, and this is unexplained.
   - Simon P300 at Cz and Pz is 7.0 to 12.8 uV against 3.5 to 7.3. Simon incongruent N450 at Cz in the low group is 7.17 against 2.57.
   - The notebook says the cause was not identified. `preprocess` has a `highpass` argument that was never varied, although a stronger high-pass is an obvious candidate.
   - It could contribute to the tolerance failures for Simon N450. A simple scale factor would not reverse the group order.

6. **[does not affect a conclusion]** Cell 9: the 23 participants were found by searching for the subsets that match Table 1.
   - The search excluded Simon congruent, whose cells appear swapped between groups in the paper.
   - I find the identification convincing. The low group fits to 0.05 and the high group to 0.6, with the next best at 2.22 and 17.44.
   - The bookkeeping also fits: 33 people have recordings, 7 of them lack a group or a full pair of recordings, and 3 more are excluded, leaving 23.

7. **[does not affect a conclusion]** Cell 55: reading N2 is defined for exactly one low-training participant without a usable peak. The code drops three (104, 116, 130). No reading is significant.

8. **[does not affect a conclusion]** Requested outputs that are missing:
   - the variant that enters 0 for the latency when no peak is found (detail P);
   - for hemispheric-no-group-difference, the single-condition analysis for N100 and P200, and its group main effects.

9. **[does not affect a conclusion]** Cell 14: ICA for participant 126 (Simon) stopped at the 500-iteration limit. For participant 130 (Simon) the removed component correlates only 0.60 with the frontal channels, so blinks may remain.

10. **[does not affect a conclusion]** Cell 35: the high-minus-low offset in the difference waves appears within tens of milliseconds of stimulus onset and stays roughly constant to about 250 ms in both tasks. The N100 group differences may therefore not be specific to N100. This is a caveat on interpretation only.

**Checks that passed**
- On synthetic inputs, `holm` and `bh` match statsmodels, and the within-participant `channel_anova` matches a regression check.
- `measures`, `trials` and `_fastica` return the expected values.
- All 720 values in `supplement.py` match the paper's supplement, and none enters a result.
- Windows, units, baseline samples and Holm/BH families follow the claims file.
- There is no train/test step, so leakage does not arise, and the paper states no chance level.
- I found no place where the claims file misreads the paper.

**Archive:** the Zenodo API lists one version and one file, `Raw_Files.zip` (3.2 GB), with the MD5 the notebook states.

## C. What I could not check

- **Raw data steps.** I did not download the data, so marker parsing, channel names and the header scale are seen only through printed outputs. A printed channel list and one participant's raw and cleaned traces would help.
- **Archive guidance and protocol.** `docs/archives/` and `docs/protocol.md` were not in my materials. I used the public Zenodo API and the instructions in the task.
- **Blink removal quality.** Fp1/Fp2 averages before and after ICA, or component maps, would show it, especially for participants 126 and 130.
- **Cause of the large late components.** Group means under a higher high-pass (for example 0.5 and 1 Hz) would test one explanation.
- **Participant 115's influence.** Stroop N100 results without 115, or with F7 excluded from the MAD rule, would show whether the reproduced outcome depends on that person.
- **Slope outcome without missing data.** Condition-wave results restricted to local extrema, or with slopes left out, would show whether anything else drives that failure.
- **Simon ERP means with error trials included.** Cell 45 prints only F, p and the tolerance count for that variant. The group means would show how close it comes to the supplement.
- **Gold-MSI scoring.** The deposited scale scores are used as given. Item-level answers, if the record holds them, would allow a check.
