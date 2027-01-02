**Verifier report, round 2: Hristova et al. 2025, DANDI:001888/0.261119.1736**

The claims file has 34 claims. The attempt record has 34 outcomes: 18 reproduced, 4 partially reproduced, 4 not reproduced, 8 blocked. "c" is the 0-based cell index in the notebook handed over this round. I did not download data or re-run the notebook.

## 1. Outcomes and assumptions

**I agree with all 34 outcomes.** Each follows from its criterion and the printed output. The ones that need a comment:

- **fig2b, partially reproduced (c22).** Hour has p = .0484. The outcome depends on two choices: the repair of GRIN2B-424, and keeping GRIN2B-132 as a WT. The second departs from the claims file's written rule. Both are stated.
- **fig3g-rem-bout-duration and fig3h-nrem-bouts, reproduced (c63, c69).** Both depend on the repair, which is now well supported (c9).
- **fig5a-het-more-nrem-swds, reproduced (c99).** The criterion gives no outcome thresholds. The record does not say that it used p < .05 in the paper's direction.
- **figs5b, reproduced (c105).** This covers the Het value only and was not blind. Both are stated.
- **fig2e, fig4a, fig4b and fig4c, not reproduced (c48, c79, c83, c87).** They are right under the claims file's method, and only under it.

**Assumptions.** Four outcomes have `assumed: true`: fig2e, fig4a, fig4b and fig4c. Channel, bands, slope step, baseline and scale are stated, and the quotes match the Supplementary Methods. They are reasonable as a fixed rule, and variants are shown. Two gaps:

- Keeping GRIN2B-132 as a WT is a departure for every genotype comparison. It appears only in the fig2b notes, never under `deviations`. It changes only fig2b among the claims run without 132; the Figure 5 claims were not run that way.
- fig5a-het-more uses 7 WT with SWDs, where the paper reports n = 9. The 7 is stated, the difference is not.

**Claims file against the paper.** All its quotes are in the paper's text. These places misread it or are out of date:

- **Channel.** It presents `S1_Tr_R` as the channel of the spectra under "Spectra follow the Supplementary Methods". The paper gives that electrode for SWD detection only, and "one representative channel" for the spectra.
- **Slope step.** It omits the slope and offset exclusion.
- **Opening comment.** It still says 17 rats, 2 WT and no genotype for 132. The figs8 criterion still says both WT are female.

## 2. Statements the numbers do not support

1. **Record, finding 8:** "Figure 4C is reproduced on that channel and not on S1_Tr_R."
   - This holds only with the claims file's baseline and no slope step.
   - In the grid (c88), `S1_Tr_R` reproduces Figure 4C in 7 of 32 combinations and `M2_anterior_R` in 3 of 32.
   - All 7 on `S1_Tr_R` use a slope step, with the one-number baseline in log10 or no baseline.
   - The fig4c note and c89 give the total of 10 without this split. c89 says that with the slope step Het are not significantly lower "in any reading of the table". That is true of the table, but the grid below it shows otherwise.
2. **README and Summary (c115):** "Figure 4C is reproduced on both anterior M2 channels tried."
   - The two are mostly one electrode: the scorer's channel is `M2_anterior_R` on 40 of 48 days (c12), so this is not two independent confirmations.
   - It also needs the main baseline. With the mean of the three states, the scorer's channel gives p = .90 (c87).
3. **c92:** "Dividing each frequency by its own baseline puts all bands near 1 and gives an F of 25 to 67."
   - That range is the main analysis on `S1_Tr_R` only.
   - Other runs with a per-frequency baseline give 109 (NREM, `M2_anterior_R`) and 519 (NREM, scorer's channel, mean of states) in c83, and 169 in c79.
   - Finding 10 repeats this with "(53)". The paper's 4037 is still far above all of them.
4. **Record, finding 10 (type of sums of squares):** "p = .049 by type III." The output gives .0484 (c22), so .048. The .049 belongs to the old factor 1.024 (c9).
5. **Summary (c115):** "The stored SWDs and sleep scores come from an anterior M2 channel, by the files' labels and by a rerun of the lab's detector."
   - The label printed in c12 is for the sleep scores only.
   - For the SWDs the evidence is the rerun, in 4 of 5 animals. In GRIN2B-424, `S1_Tr_R` (0.776) matches better than the named channel (0.708).
6. **Record, finding 2:** "The Supplementary Methods place it … at AP -3.0, ML 2.8 mm", said of SWD detection and sleep scoring. The paper gives those coordinates for SWD detection only. For scoring it says channels over S1 "on either brain hemisphere".

Correction to item 4: the sums-of-squares finding is number 10 in the list, and the normalization finding in item 3 is number 11.

All other "Result" conclusions, Summary sentences, README sentences and notes agree with the outputs.

**Round-1 reasons.** All 34 are in the record in my own words. I checked them by text match.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Spectral channel | Resolved in the notebook; the claims file still has it. See section 2, items 1 and 2. |
| 2. Repair of 424 | Resolved. The best pair is 1.02396 and 0 s on both days, and the remaining shift is within 0.2 s in 24 blocks (c9). Detector overlap is 0.71 to 0.86 (c12). |
| 3. figs5b not blind | Disclosed in the conclusion, notes and README. It cannot be undone. |
| 4. Slope step | Resolved as far as possible: four readings, with the share of epochs dropped (c43). |
| 5. Baseline | Resolved: mean of states and one number, on both channels. |
| 6. Noisy 131 and 139 | Resolved (c87). Leaving out either one alone also reverses the sign. |
| 7. Claims file out of date | Open in the claims file; disclosed in c0 and c23. |
| 8. Spectra without 132 | Resolved. |
| 9. Group sizes | Resolved: each Het left out in turn, and lower epoch minimums. |
| 10. SWD epochs before SWDs | Resolved: 34.4%, same outcome (c96). |
| 11. Lost samples | Resolved: 4 samples differ, in GRIN2B-404 (c5). |
| 12. Provisional file of 424 | Resolved (c15, finding 5). |
| 13. Genotype coding | Resolved in the helper module. |

`two_way` and `rank_sum`, which I had not compared, now agree with independent implementations (c5).

**What remains that bears on a conclusion:**
- The four spectral outcomes depend on choices the paper does not state. Only the authors can settle channel, slope step, baseline and scale.
- The fig2b outcome depends on the rule for GRIN2B-132, which the claims file should update.
- The fig4c dependence is described as a matter of channel, while the grid shows it is channel combined with slope step and baseline (section 2, item 1).

## 4. Critical findings

One finding is rated `critical`.

**Finding 1, event clock of GRIN2B-424.** The outputs show what it states.
- **Named cell, `finding-event-clock-424` (c8):** power inside events rises from 0.12 to 0.95 at a factor of 1.02396. The error is 34 min by the end of the day, and durations are 2.3% short. This cell covers two hours of BL1 only.
- **Other parts are in cells the finding does not name:** both days and the absence of an offset in c9, the detector overlap in c12, and the factor of 1.000 in the other animals in c5.
- **Rating:** `critical` is right. The events and the EEG are on different clocks, nothing in the file says so, and taking the times as given changes three outcomes.
- It gives no `versions` or `fixed_in`. c0 says only one version is published.

I would keep the other ratings. Finding 3 (stored spectra on another scale) is close to critical, as the files do not explain it. The shift of about 0.6 is visible in the values, so `major` holds.

## 5. Plots

I opened all 35 images. None contradicts its printed numbers. These have problems:

- **c48 (fig2e):** delta, the band the claim tests, is squeezed to about 0.6 on an axis that runs past 20. The result cannot be read. It needs its own panel or a log axis.
- **c102 (fig5c):** animals with zero have no bar and so no colour. GRIN2B-228, the Het that makes the claim partial, cannot be told from the WT. c34 has the same problem for 228.
- **c96 (fig5a distribution):** the paper's line is a mean over both genotypes, but the bars drawn are the two group means. The tested values (95.49, 4.31, 0.20) are not drawn, nor is the tolerance.
- **c87 and c83 (fig4c, fig4b):** the outlying Het are not labelled, though 131 and 139 decide the sign in c87 and 139 does in c83.
- **c57, c60, c63, c66, c69, c72, c75:** the y axes do not start at zero. This is acceptable for points, but the differences look larger than they are.

**Missing plots that would help:**
- fig4c band powers on the scorer's channel or `M2_anterior_R`, where the outcome changes.
- The wake share by genotype in c99; c96 shows it.
- fig2b, fig3g-rem-bout-duration and fig3h-nrem-bouts with the event times of 424 as stored.

The `critical` finding and major findings 2 and 3 have clear plots (c8, c9, c12, c17). Major finding 7 (missing recordings, c16) has none, and its printed lists are enough.
