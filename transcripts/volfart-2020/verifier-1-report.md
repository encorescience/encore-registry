**A. Outcomes**

The claims file has 39 claims. My outcomes are 26 reproduced, 4 partially reproduced, 0 not reproduced and 9 blocked.

`docs/protocol.md` was not among my materials, so I could not apply its rule for open details whose readings disagree. The affected rows say so. Amplitudes in µV are for the doubled spectrum (scale Sa).

| Claim | Outcome | Reason |
|---|---|---|
| exp1-scalp-harmonics | reproduced | Harmonics 3 to 6 have Z of 4.45 or more under Za and Zb (cell 20). Harmonics 1 and 2 also pass 1.65 (2.27 to 2.72), although the paper does not list them. |
| exp1-topography | reproduced | The largest left channel is PO11 and the largest right channel is PO12, under Ba and Bb (cell 21). |
| exp1-roi-harmonics | reproduced | All 12 values exceed 1.65, and the smallest is 4.31 (cell 22). |
| exp1-roi-middle-lower | reproduced | Bb gives F(2,22) = 13.95, post hoc p = 0.0083 and 0.0004, and means 1.088, 0.654 and 1.126 µV (cell 23). With the undoubled scale the means miss tolerance, which would be partial. |
| exp1-left-right-equal | reproduced | Bonferroni p = 1; the difference is -0.038 µV [-0.26, +0.18] (cell 23). |
| exp1-roi-noise-equal | reproduced | All eight readings have p of at least 0.060 (cell 24). None gives the printed F = 0.935 exactly; the nearest is 0.912. |
| exp1-individual-significance | reproduced | Zb gives 12 of 12 above 2.33 and a range of 2.589 to 11.600, matching the paper. Za gives a maximum of 9.54, outside tolerance, which would be partial (cell 25). |
| exp1-base-harmonics | reproduced | All six Z-scores are at least 6.9 (cell 26). |
| exp1-base-roi | reproduced | Bb gives F = 4.92, p = 0.017, the left ROI lowest, and means 2.205, 2.999 and 3.191 µV (cell 27). This depends on Sa. |
| exp1-task-and-recognition | partially_reproduced | With windows of 1 s or more, accuracy is 97.6 to 98.1% and response time 489 to 492 ms, both within tolerance (cell 28). The questionnaire value is not in the deposit. |
| exp2-harmonic-range | partially_reproduced | All nine base harmonics exceed 3.1, but oddball harmonic 2 reaches only 1.93 (Za) or 1.74 (Zb) (cell 29). |
| exp2-scalp-harmonics-by-condition | partially_reproduced | Under Zb the counts are 5, 4 and 3, against the paper's 5, 2 and 0 (cell 30). Under Za they are 5, 5 and 3, so Face Name does not exceed Face Only and even the partial criterion fails. I weight Zb because it recovers the printed range in cell 25. |
| exp2-scalp-face-name-larger | reproduced | Bb gives chi2 = 10.80, adjusted p = 0.0085 and 0.0058, and means 0.318, 0.122 and 0.086 µV (cell 31). This depends on Sa. |
| exp2-scalp-controls-equal | reproduced | Adjusted p is at least 0.995; raw p is 0.33 to 0.41 (cell 31). |
| exp2-roi-harmonics | reproduced | 30 of 30 values exceed 1.65; the smallest is 1.73 (cell 32). |
| exp2-roi-face-name-larger | reproduced | F is about 24.6 and both post hoc p are below 0.001 (cell 33). This F fits the paper's d = 2.27, not its printed F = 5.996. |
| exp2-roi-controls-equal | reproduced | Bonferroni p = 0.966 (Ba) and 0.938 (Bb) (cell 33). |
| exp2-roi-no-side-effect | reproduced | p = 0.306 (Ba) and 0.320 (Bb) (cell 33). |
| exp2-face-only-right-lateralized | reproduced | The interaction has p = 0.040, and Face Only has p = 0.028 under family reading (a), matching the printed value. Under reading (b) it is 0.085, which would be partial (cell 33). |
| exp2-roi-noise-equal | partially_reproduced | Test (a) finds no difference in all three conditions under only 3 of 8 noise readings (cell 34). Face Name passes in all eight; Face Only or Name Only fails in the other five. The criterion defines no partial outcome, so this is my judgement. |
| exp2-sum-not-lateralized | reproduced | t = -1.20, p = 0.24 (cell 35). |
| exp2-subtraction-left-lateralized | reproduced | Left is 0.34 µV and right 0.21 to 0.22 µV on the group map (cell 36). Left minus right over participants has p = 0.27, and F6 ranks first or second, so this is weak evidence of lateralization. |
| exp2-face-name-exceeds-sum | reproduced | F = 4.82, p = 0.041 (Ba); F = 5.01, p = 0.037 (Bb) (cell 35). |
| exp2-face-name-sum-no-interaction | reproduced | ROI p is at least 0.31 and interaction p is 0.29 (cell 35). |
| exp2-face-name-exceeds-sum-left | reproduced | Left p = 0.014 to 0.015; right p = 0.14 to 0.16 (cell 35). |
| exp2-unexplained-share | reproduced | The ratio of means gives 68.0% and 79.5% (Bb) (cell 35). The mean of ratios gives 80% and 142%, but the criterion needs only one reading. |
| exp2-base-harmonics | reproduced | Over 128 channels, 22 of 22 exceed 1.65 (cell 37). Over the ten ROI electrodes it is 21 of 22, which would be partial. I weight the 128-channel reading, the wording the paper uses in Experiment 1. |
| exp2-base-face-only-larger | reproduced | Bb gives F(1.386, 26.340) = 8.561, p = 0.0035, post hoc p = 0.0033 and 0.0003, and all means within tolerance under Sa (cell 38). |
| exp2-base-roi | reproduced | ROI p = 0.009, condition p = 2e-5, and both Face Only comparisons have p below 0.001 (cell 39). |
| exp2-base-roi-absences | reproduced | Face Name against Name Only has p = 1; the interaction has p = 0.42 to 0.43 (cell 39). |
| exp2-task-equal | blocked (metadata_insufficient) | All 20 participants have the same 12-sequence event list in all three condition files, with no condition mark shown (cell 8). |
| seeg-atl-responsive-contacts | blocked (data_missing) | P1, P2, P4 and P5 have empty arrays and P6 is truncated (cells 10 and 11). There are no ATL or grey-matter labels (cell 14). |
| seeg-atl-condition-profiles | blocked (data_missing) | Five of the seven named contacts are in empty files and two are in truncated P6. |
| seeg-pure-face-name | blocked (data_missing) | The three named contacts are in P1, P2 and P6. |
| seeg-pure-share-antfg | blocked (data_missing) | The pure contacts cannot be tested, and the deposit has no anatomical labels (metadata_insufficient as well). |
| seeg-ptl-responsive-contacts | blocked (data_missing) | Seven of the eight contacts are in P2 and P4, which are empty. In P3, F'1 responds in Name Only alone (Z = 3.40), as the paper reports (cell 40). Read literally, the partial criterion is met by this one contact, but the counts cannot be tested. |
| seeg-ptl-no-pure | blocked (data_missing) | No P3 F' contact is pure, but the two contacts at issue are in P2. |
| seeg-noise-equal | blocked (data_missing) | Fourteen of the 15 significant contacts are in empty or truncated files. |
| seeg-task-equal | blocked (data_missing) | The SEEG headers read for all seven patients hold no events, and there is no behavioural file (cell 13). |

**Archive check.** The Dryad API lists one version (55448) with two files, the zip and the README. Their MD5 digests match cell 1. No other file could supply the missing SEEG, questionnaire or condition data. For the contents of the zip I rely on the notebook's outputs.

**B. Problems**

1. **[does not affect a conclusion]** Cell 40, P6 table: the Z-scores are at the wrong frequencies.
   - The code uses bin 34h, which assumes 512 Hz, but P6 was sampled at 2,048 Hz. Those bins are 2.285, 4.570, 6.856 Hz and so on, not 0.571 Hz and its harmonics.
   - The base-rate bin 238 is 16 Hz, not 4 Hz.
   - Cell 42 quotes these values (TM'2 Z = 1.19, TM'3 Z = -0.55) as those contacts not responding. They do not test the identity response and should be removed or recomputed. Cell 41 corrects only the base rate.
2. **[affects a conclusion]** exp2-roi-noise-equal (cells 24 and 34): the result depends on the noise reading.
   - The literal reading, bins around 0.571 Hz, fails in all four versions.
   - None of the eight readings gives the printed p range of 0.30 to 0.98.
   - The baseline-corrected variant finds no difference, but it is the author's own and is labelled as outside the claims file. It should not decide the outcome.
3. **[affects a conclusion]** exp2-scalp-harmonics-by-condition (cell 30): the outcome changes between Za (not reproduced) and Zb (partial).
4. **[does not affect a conclusion]** Cells 20 and 30: most whole-scalp Z-scores are higher than the paper's p levels imply, for example Experiment 1 harmonic 4 at about 4.5 against a printed p < 0.05. Experiment 2a harmonic 2 is lower than printed. ROI and individual values match closely, so the paper's whole-scalp spectrum was probably computed differently. The notebook does not discuss this.
5. **[affects a conclusion]** The µV claims (cells 23, 27, 31 and 38) are reproduced only with the doubled spectrum. The claims file allows this reading, and all 12 printed means fit it. The undoubled reading would make all four partial.
6. **[does not affect a conclusion]** Cell 8 prints "code, latency, epoch" as fixed text, but `read_header` keeps only code and latency. It also drops the header's `name` field and all history settings except the interpolated channel index. The notebook therefore does not show that these fields lack condition information. The block is reasonable but not fully demonstrated.
7. **[does not affect a conclusion]** The README describes a 30 Hz low-pass filter on the SEEG (cell 18), while the paper says no further preprocessing was applied. The notebook prints this without comment. All tested SEEG harmonics are below 30 Hz.
8. **[does not affect a conclusion]** All 32 participants' headers list an ICA step (cell 5), while the README names 3 and 6 participants. The notebook does not explain the difference.
9. **[does not affect a conclusion]** The TM'1 and TB'4 coordinates of P1 and P2 are swapped between paper and deposit (cell 16). The notebook prints this without comment.
10. **[does not affect a conclusion]** `rm_anova` uses Mauchly's test at 0.05, a stated and reasonable assumption. No outcome changes with or without the correction; the closest is the ROI interaction, with corrected p of 0.047 to 0.048.
11. **[does not affect a conclusion]** Cell 42 and the status table in cell 0 still contain the author's statements on the blocked claims, so my view of those was not fully blind.

**Checks that passed**
- **Synthetic tests of the helper module:** amplitude scaling, bin selection, Ba/Bb and Za/Zb arithmetic, chunk centring, the two-way ANOVA by marginal means and differences, Greenhouse-Geisser epsilon, Mauchly false-positive rate (5.0%), and sequence and detection logic.
- **Provenance:** I found no hard-coded results, and there is no train/test step that could leak.
- **Claims file:** every quote appears in the paper, and I found no misreading that changes a test. No tested claim states a chance level.

**C. What I could not check**

1. **Values from the raw files.** I did not download the data, so I rely on the printed outputs.
2. **Whether Experiment 2a sequences can be assigned to conditions.** Printing the `epoch` values, the full history settings, the header `name` field and the order of the 12 sequences would settle this.
3. **Why the whole-scalp Z-scores differ from the paper.** Z-scores with all 132 channels, and with Z computed per channel or per participant and then averaged, would help.
4. **P6 at its true sampling rate.** Identity-change Z-scores over 8 whole cycles (bins 8h of 28,677 samples) would show whether anything can be said. The 22 surrounding bins would still overlap neighbouring harmonics.
5. **Detail A, reading (b), averaging by identity.** The deposit holds one average per participant and condition, so no added output could test it.
6. **The protocol's rule for conflicting readings.** It bears on exp1-individual-significance, exp2-face-only-right-lateralized, exp2-base-harmonics, exp2-roi-noise-equal, exp2-scalp-harmonics-by-condition and the four µV claims.
