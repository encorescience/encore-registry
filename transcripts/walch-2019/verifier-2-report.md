**Verifier report, round 2: Walch et al. 2019 (doi:10.1093/sleep/zsz180) on PhysioNet sleep-accel 1.0.0**

The claims file has 19 claims and the attempt record has 19 outcomes: 9 reproduced, 4 partially reproduced, 1 not reproduced and 5 blocked. I spot-checked the claims file's key quotes against `paper/` (Figure 6's threshold of 0.3, the 50 and 20 splits, the habitual bedtime, κ 0.455) and found no misreading.

One problem runs through most of this report. In `sleep_wake`, `three_class`, `clock_variants` and `leave_one_out`, the printed outputs come from a different run than the conclusion cells and the record. The printed values for sleep_wake and three_class match my round-1 run exactly, so this executed copy was never compared with the text. Most of the differences do not change an outcome. Two do change a conclusion: the Bland-Altman blocking reason and the hour-dependence of Table 6 (sections 1 and 2).

### 1. Outcomes

| Claim | Agree? | Note |
|---|---|---|
| cohort-demographics | yes | |
| table1-psg-summary | yes | |
| sw-all-features-best (assumed) | yes | The assumption is stated and reasonable, and the outcome does not depend on it. |
| table2-5-sw-performance (assumed) | yes | Same as above. |
| sw-hr-lowest-motion-range | yes | |
| sw-hr-adds-little | yes | Fragile, as stated. |
| sw-clock-proxy-gain (assumed) | yes | The 23:00 assumption is stated and plausible (lights out at habitual bedtime). The outcome depends on it, and the record says so. |
| sw-auc-nn-best (assumed) | yes | |
| sw-features-matter-more-than-classifier | yes | It uses the all-features AUCs, so strictly it rests on the hour too, but the margin (0.053 against 0.130) makes that immaterial. |
| sw-nn-headline (assumed) | yes | |
| table6-three-class (assumed) | yes under 23:00 | The hour-dependence the record states is wrong (section 2). |
| three-class-hr-improves-nrem-rem | yes | The outputs show 2 of 4 gains in range, not 3. The outcome is partial either way. |
| three-class-motion-weakest | yes | Condition (1) and reading (2b) include the all-features set, so it touches the clock assumption too. Not marked assumed, but the margins are large. |
| loo-specificity-falls-with-tpr (assumed) | yes | The printed medians 0.889, 0.778, 0.726, 0.606 fall at each step (leave_one_out cell 7). |
| bland-altman-wake-error, blocked too_large | **no** | leave_one_out cell 12 prints "one three-class leave-one-out fit: 63 s … estimate for 124 three-class fits on 4 processes: 33 min, against the notebook limit of 60 min". With loading (~3 min) and even the 12-minute sleep/wake leave-one-out run (cell 5) it fits the limit. The claim is testable and should be run. |
| mesa-* (4), blocked other | yes | The data are at NSRR. I accept `other` in place of `data_missing`. |

### 2. Sentences the printed outputs do not support

**data_check**
- Cell 29 (Summary): "about 66 Hz for five". Cell 12 shows four (3509524, 5132496, 4018081, 759667), and finding 2 says four.

**sleep_wake**
- Cell 25: neural net gain "0.131". Cell 24 prints 0.132.
- Cell 28: "0.871", "0.019 (2.2%)". Cell 27 prints 0.8722, 0.02 and 0.023.
- Cell 34: "wake correct 0.616, with kappa 0.468 … 0.484". Cell 33 prints 0.618, 0.469 and 0.486.
- Cell 35: "about 47 to 100 minutes". Cell 5 prints 52.4.

**three_class**
- Cell 9: "0.633". Cell 7 prints 0.634.
- Cell 9: "In 116 of the 320 fits". Cell 5 gives 320 − 203 = 117, and the per-set counts also sum to 117.
- Cell 15: "three of four in 0.135 to 0.275; k-nearest neighbors is below". Cell 14 prints 0.147, 0.117, 0.147 and 0.128, "in range: 2", so the neural net is also below. Also "0.102 to 0.132", where cell 14 prints 0.103 to 0.132.
- Cell 18: "0.160 to 0.368 … within 0.003". Cell 17 prints 0.160 to 0.317, and at most 0.002.

**clock_variants**
- Cell 9: "the neural net gain is 0.174 under 23:00 and 0.158 to 0.169 under the others". Cell 8 prints 0.158 under 23:00 and 0.144 to 0.171 under the others.
- Cell 9: neural net paired change "-0.010, -0.005 and -0.016". Cell 7 prints +0.003, +0.012 and −0.014.
- Cell 9: "AUC changes by at most 0.009". Cell 7 shows the neural net under 01:00 at −0.014.
- Cell 9: "neural net AUC (0.869)". Cell 7 prints 0.864.
- Cell 12: "neural net's kappa is 0.187 under 23:00 and 0.221 under 22:00, a paired change of +0.034 (SD 0.024)". Cell 11 prints 0.192 and 0.217, a change of +0.025 (SD 0.021).
- Cell 13: "+0.034" (should be +0.025), "0.158 to 0.174" (should be 0.144 to 0.171), "-0.016 to -0.005" (should be −0.014 to +0.012), and "less than 0.01 for the neural net under … 01:00" (cell 11 prints −0.013).

**leave_one_out**
- Cell 9: "0.889, 0.819, 0.716 and 0.660". Cell 7 prints 0.889, 0.778, 0.726 and 0.606.
- Cell 9: "0.287 to 1.0". Cell 7 prints 0.276.
- Cell 9: at threshold 0.3, "0.115 to 1.0 … kappa 0.138 to 0.820". Cell 8 prints 0.092 to 1.000 and kappa 0.104 to 0.893.
- Cell 13: "106 s … about 55 minutes … 176 process-seconds … at or over the 60-minute notebook limit". Cell 12 prints 63 s, 33 min and 92 process-seconds.
- Cell 14: "about 23 minutes". Cell 5 prints 11.8.

**Attempt record notes.** Every number listed above is repeated in the record. In addition:
- sw-clock-proxy-gain: "median … 0.133 for the neural net" (cell 24 prints 0.131). "first 20 splits … 0.131" (prints 0.132). "SD over splits 0.010 to 0.043" (the random forest and neural net d_gain SDs in clock_variants cell 7 run 0.015 to 0.039). Its 00:00 conclusion survives: 0.122 + 0.010 and 0.132 + 0.012 are both in range.
- sw-all-features-best and table2-5: "at most 0.009". It is 0.014; the conclusions survive.
- table6-three-class: "Over the 20 splits the SD of the neural net's kappa is 0.044" (cell 7 prints 0.043). More important is "+0.034 … about 0.254 and 0.315 … 8 of 8 … under 00:00 and 01:00 … the claim stays partial". From cell 11 the neural net kappa becomes 0.220 + 0.025 = 0.245, outside 0.249 to 0.305. The random forest's highest kappa becomes 0.266 + 0.049, + 0.012 or + 0.028, which gives 0.315, 0.278 and 0.294, all within 0.272 to 0.332. By the record's own method that is 7 of 8, which counts as reproduced, under every other hour, not 8 of 8 under 22:00 only. The 00:00 estimate is within about 0.7 standard errors of the bound.
- three-class-hr-improves-nrem-rem: "In the revision's run the neural net gain is 0.139" appears in no output.
- table2-5 measured: the neural net values (0.834, 0.871, 0.548, 0.307, 0.678) differ from cell 9 (0.835, 0.872, 0.549, 0.309, 0.679).
- sw-nn-headline measured: [0.903, 0.616, 0.468] against [0.903, 0.618, 0.469] printed.
- loo: the means, the per-subject AUC range "0.721 to 0.994" (cell 7 prints 0.746 to 0.997), the Figure 6 ranges and medians, and "23 minutes" all differ from the outputs.
- bland-altman-wake-error: as for cell 13 above.

**README**
- "Bland-Altman … Blocked: too large for the run" is contradicted by leave_one_out cell 12.
- "Table 6 under 22:00" is incomplete: by the same arithmetic it would be reproduced under 00:00 and 01:00 as well.
- The run times are overstated: clock_variants "about 40 minutes" against 20.3 min of fits plus about 3.5 min of loading, leave_one_out "about 28 minutes" against roughly 16, and three_class "40 to 55" against roughly 31.

**My round-1 reasons.** The record restates them faithfully in its own words. Section C items are folded in where relevant.

### 3. Round-1 points

**Resolved**
- Problem 3: kappa reading (b) is now compared with 0.455 (sleep_wake cell 33).
- Problem 4: reading (c) is now on the paper grid (three_class cell 14).
- Problem 5: 50 of 50 motion+HR fits chose l1 at C 0.001 with an HR coefficient of exactly 0 (data_check cell 28). The record's statement that the 80 l2 fits are all in the HR-only and all-features sets is not shown per feature set.
- Problem 6: targets reached are printed (three_class cell 5), but the count is 117, not 116.
- Problem 2, for loo-specificity-falls-with-tpr.
- Problems 7 and 8: now findings 5 and 6.

**Remaining, bearing on a conclusion**
1. bland-altman-wake-error is blocked on a cost the notebook's own output contradicts (33 min estimated). It should be run.
2. Problem 1 is only partly resolved. clock_variants exists, but the record and README misreport it, and correctly read it says table6-three-class would be reproduced under all three other hours. The record's account of how table6's outcome depends on the hour needs rewriting from cell 11.
3. The text was not reconciled with the delivered outputs. Every conclusion cell and record number listed in section 2 needs to be regenerated from the executed notebooks. The outcomes, apart from Bland-Altman, survive.
4. Still open from round 1: the cosine variant was not run, and there is no comparison of the Python activity counts with the MATLAB counts (stated as a deviation).

### 4. Critical findings

No finding in the attempt record is rated `critical`.

Finding 1 (no clock time, `major`) is shown by data_check cell 11, and `major` is right: the main feature set has to rest on an assumption, and a user would notice that the files give only seconds from the PSG start.

Nothing in the outputs suggests a missed critical problem:
- No duplicate files or stage sequences (cell 7).
- Pooled count AUC peaks at a shift of −1 epoch (cell 9). The ±20-epoch per-subject optima for 5132496 and 5383425 sit on flat curves (AUC 0.767 against 0.750, and 0.961 against 0.958), which does not point to clock misalignment.
