# Verifier report, round 2: Braboszcz et al. 2017, OPENNEURO:ds003969 v1.0.0

`docs/protocol.md` was not in my directory, so I applied the criteria as the claims file words them and the severity definitions as you gave them. I read the outputs, the code and all 48 plots. I did not re-run the notebook or the helper module.

## 1. Outcomes and assumptions

The attempt record holds 44 outcomes, in the claims file's order: 30 reproduced, 10 partially reproduced, 2 not reproduced and 2 blocked. Cell 153 and the README table match it. 18 outcomes carry `assumed: true`.

**I agree with all 44 stated outcomes.** These need comment:

| Claim | View |
|---|---|
| fig4d-gamma-correlates-with-experience | Agree with partially_reproduced, with low confidence. r = 0.14 is just above the 0.13 limit. **The stated assumption is incomplete** (see below). |
| no-med-imw-difference-within-groups | Agree with not_reproduced under the claims file's first reading. It is fragile and is labelled so. |
| eye-components-control-imw-higher | Agree with reproduced. Only 5 of 9 readings give it. The assumption names clustering over frequency but not the log order, which also changes the outcome. |
| fig5d-muscle-components-no-difference | Agree with blocked. The choice of test matters as well as the choice of components: with the largest t, none of the 20 selections is significant (cell 108). |
| muscle-components-no-gamma-correlation | Agree with blocked. The CI excludes 0 in 11 of 20 equally good selections (cell 111). |
| gamma-low-ratio-no-other-difference | Agree with reproduced. 51 of 128 readings fail, and the record says so. |

The other assumptions are stated and reasonable:
- pooled questionnaire items
- post-session sheets taken as the record
- any pair of groups for Figure 3
- the 2 mV rule
- one-tail cluster p
- first-listed ratio reading
- electrode set for MED alone
- reading (a) for HYT alpha

**The two assumption problems**

- **fig4d rests on the 2 mV rule, and its `Assumed:` line does not say so.**
  - The line names only the electrode set and pooling.
  - Keeping the epochs over 2 mV everywhere, or leaving them out in sub-054 alone, gives r = 0.31 [0.04, 0.53], which is reproduced (cell 126).
  - Cell 8 shows that the authors' VIP7 value matches only when its epochs are kept (0.22 dB against 1.27), and cell 5 says the authors seem to have kept them.
  - So the sub-054-only reading, which fits that evidence better for VIP7, reproduces the claim. The notes list it among the variants without making this point.
- **The main reading is chosen by two different rules.**
  - For the combined condition, cell 5 picks pooling because it best matches the authors' deposited power.
  - For single conditions the same comparison favours the mean of the log (0.050 dB against 0.257 in gamma, 0.165 against 0.411 in alpha). The log of the mean is kept there because the claims file lists it first.
  - Applying the matching rule throughout would change two outcomes. no-med-imw would become reproduced (p = 0.054; four seeds of five). eye-components would become partially_reproduced (VIP p = 0.0435).
  - The first is disclosed. The second is only hinted at as "other readings".

**Claims file against the paper.** I found no misreading that changes an outcome. The fig5d criterion omits the cluster's counts by side and group, which the paper prints (left 2, 3, 5, 2 and right 4, 3, 3, 8 for CTR, HYT, ISY, VIP). The notebook now uses them correctly.

## 2. Sentences against outputs

The notes in the attempt record are word for word the same as the "**Result:" texts for all 44 claims. The numbers I checked in them, the README and the Summary match the outputs, except for the sentences below.

**Not supported, or overstated**

1. **Cell 154, Summary:** "Higher 60-110 Hz power in all three meditator groups over parieto-occipital electrodes is reproduced, in both conditions, with the authors' rejection or with an automatic one."
   - With automatic rejection in mind wandering, VIP has p = 0.0520 with 5 electrodes (cell 90), which is not significant.
   - The mind-wandering claim itself is only partially reproduced.
2. **Cell 154, Summary:** "All electrodes of sub-054 reach the rail in 16% of med2."
   - Cell 11 prints 16.2% of the *samples* of the 63 electrodes other than Fp1. More than half of them reach the rail in 109 of 605 seconds (18%). Finding 3 words this correctly.
3. **Cell 76 and its note:** "The extra electrodes here therefore come from small differences in the computed power, not from the test."
   - This holds for VIP. For HYT the authors' reference has 16 subjects including HYT26 and this entry has 15, so the missing subject is not ruled out.

**Incomplete or loose**

4. **Cell 118:** it says other readings "would make the outcome partially reproduced". Three do, but a fourth (largest t, Corrmap 0.9) gives not_reproduced (cell 117). This is not mentioned.
5. **Cell 64:** "10 left and medial frontal electrodes". The list in cell 63 includes Fp2 and AF4, on the right, and the largest difference is at Fp2.
6. **Cell 91:** doubled p values are "close to" the paper's bounds. The VIP value, 0.089, is above the paper's 0.08.

**My round-1 reasons** are recorded correctly for all 44 claims, in my own words. The only changes are typographic. My disagreement on fig4d is recorded as `agrees: false`.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 outlier rule | Resolved. The reweighted centre and h = floor((n+5)/2) are used. Cell 13 gives r = 0.33 and 0.34 and removes HYT7 and ISY6, as my own port did. The wrong statement about HYT26 is corrected. |
| B2 combined condition | Resolved. The `full-i` line supports pooling (0.066 dB against 0.197). |
| B3 no-med-imw | Resolved as disclosure: seeds, tails, chance rate (55%) and a plot are given. The choice of main reading remains open. |
| B4 2 mV rule | Resolved for the group effects. With the mean of the log and every epoch kept, they hold. It remains open for fig4d. |
| B5 muscle cluster | Resolved by blocking both claims, with counts, one value per subject and correction over seven tests shown. |
| B6 pooled items | Resolved. The reason is given beside the paper's bounds (cell 54). |
| B7 ties | Resolved. ISY over VIP moves to p = 0.058, and the outcome is unchanged. |
| B8 electrode counts | Resolved. Cell 144 now shows n = 0 for VIP over CTR at 0.025. |
| B9 seeds at 0.025 | Resolved. fig4a holds in 4 of 5 seeds and HYT alpha in 3 of 5, both stated. |
| B10 ratio | Resolved. Sets (b) and (c) and 2000 random pairings are added. |
| B11 hours column | Resolved by disclosure. |
| B12 component counts | Resolved (cells 5 and 6, finding 20). |

**What remains that bears on a conclusion**

- fig4d: name the 2 mV rule in its `Assumed:` line, and say that the reading matching the authors' VIP7 value reproduces the claim.
- Single-condition claims: explain why the match to the authors' data decides the combined condition but not MED or IMW alone. Name the effect on eye-components.
- Correct the Summary sentence on "both conditions … automatic".

## 4. Critical findings

**Finding 1 (reversed hindrance items) is the only one rated `critical`. I agree with the rating.** It names `finding-hindrance-items-reversed`, which is cell 12, and that cell shows what it states:

- **Reversal:** in HT.xls, CTR-2.xls, SNY-2.ods and VIP-2.xls, the hindrance items equal 4 minus the post-session rating in nearly all subjects.
- **Exceptions:** awareness wandering in CTR-2.xls "med" is not reversed (15 of 15 the same). CTR.xls "med" and SNY.xls "meditation" are not reversed.
- **Relaxation items:** unchanged.
- **Drowsiness in HT.xls "thinking":** equals 4 minus "Receptive to observing" in 15 of 16 subjects.

The sign flips and one column holds another item, under unchanged headers. An analysis that trusts these sheets comes out wrong, as cells 54 and 57 show. Two limits: the cell prints only the drowsiness header, and "without a note" is asserted rather than printed.

The finding gives no `versions` or `fixed_in`, so there is nothing to check there.

I would not raise any other finding to `critical`. Fp1 at the rail (2) and the sub-054 saturation (3) are visible in the values. The missing ID mapping (5) is noticed at once. `major` is right for all three.

Two question findings name a cell that shows only part of their evidence. For finding 19, the CTR32 and VIP7 values are in cell 8, not cell 66. For finding 12, the removal of HYT7 and ISY6 from the authors' table is in cell 13, not cell 126.

## 5. Plots

No plot contradicts the printed numbers. These mislead or omit something:

| Cell | Problem |
|---|---|
| 24 (age) | The bar is the group *median*, but the cross and tolerance are for the paper's *mean*. HYT's bar lies outside the tolerance although its mean is inside. Draw means. |
| 27 (experience) | Same mismatch, on a log axis: every cross sits well above its bar although the means agree exactly. |
| 48, 51, 54 (relaxation, hindrance) | They show sums per subject, while the main reading is pooled items. In cell 51 the plotted reading is the one that gives not_reproduced. The plots do not say so. |
| 57 (drowsiness) | In the second panel, HYT's grey bar comes from the column that holds another item, and it is not marked. Bars show no spread. |
| 66 (Welch ANOVA) | Bars are medians without a label, while the cell prints group means. |
| 81 (mixed ANOVA) | The black lines are not explained. |
| 13 and 126, first plot (experience) | HYT7 and ISY6, on which the result turns, are not marked. Cell 126's second plot shows their effect clearly. |
| 108, second plot (muscle spectra) | Shows selection A only, although B gives a different answer. |
| 114 (eye components) | A sharp peak at 80 Hz, largest in ISY, lies inside the gamma band and is not mentioned. |

**Claims and findings without their own plot**

- Cells 45, 69, 84 and 102 have none, but the plots in cells 42, 66, 81 and 99 show their data.
- Finding 5 (`major`, cell 14) has none and does not need one.
- Finding 1's plot shows the reversal well. It labels the drowsiness column "neither" but does not show its match to "Receptive to observing", which would be the more useful panel.
