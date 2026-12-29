**Round 2 verification, doi:10.1371/journal.pcbi.1005171 on DRYAD:0r9p1 v3521**

The claims file and the attempt record each have 36 entries: 35 claims from the paper and one link claim. Outcomes are 21 reproduced (link included), 3 partially reproduced, 1 not reproduced and 11 blocked.

I did not download the dataset or re-run the notebook. I did read the published Figure 1A at PLOS and test the new one-step fit on synthetic data.

## 1. Outcomes and assumptions

**I agree with all 36 outcomes.**

| Claims | Agree | Assumption |
|---|---|---|
| fig2a-pe-learning-rate, fig2b, fig3b-p3-no-noise-effect, fig3b-p3-zero-pe, fig3c, fig4b-cpp-p3, fig4b-ru-p3, the three atx-no-group-effect and atx-no-interactions claims, hazard-rate-overestimated, no-between-subject-lr-p3-correlation | yes, reproduced | None is needed; the readings agree. fig2b uses inferred change points, but the printed ones also meet the criterion in 4 of 4 conditions (cell 24). |
| fig2a-pe-noise-interaction, fig3b-pe-p3 | yes, reproduced | Stated and reasonable: centred codes and precision weights (also the transform, for fig2a). The two readings that would give "partial" are named. |
| fig3b-p3-saturates | yes, reproduced | Stated, including that it was chosen after the results and decides the outcome. Reasonable, but the support is weak (see section 3). |
| fig3d-path-b, fig3d-p3-mediates-pe, fig4a-p3-mediates-cpp, fig4a-p3-mediates-ru | yes, reproduced | Stated and reasonable: learning rates of 1 are kept, with precision weights. |
| model-variables-correlations | yes, reproduced | Stated and reasonable: Pearson. |
| figure-1a-sequences (link) | yes, reproduced | None. Distances are 1.11 and 0.85 SD, against 8.59 and 3.63 for the next best (cell 13). The record says it was added after round 1; the claims file adds that the match had already been seen. |
| change-point-trial-classes | yes, partially reproduced | None. Both ways of assigning classes, and both averages, give the same outcome (cell 78). The only miss is 2.75% against a limit of 2.5%, on half the sequences, so it is weak evidence against the paper. |
| normative-learning-rates-change-points | yes, partially reproduced | Stated and reasonable: classes by the paper's definition. The outcome is fragile (see section 3). |
| atx-no-effect-hazard-rate | yes, partially reproduced | None. The placebo mean is outside tolerance in all six fits. |
| atx-hazard-rate-not-baseline-dependent | yes, not reproduced | None. p is .024 or less in all six fits. |
| 11 blocked claims | yes | Three need EEG, two need ratings, and six need all trial classes in both sessions. Cell 7 shows sequences 0 and 1 always share a session. |

**Transcription of Figure 1A.** All 39 lines have the class I read in the published image (11 solid and 7 dotted; 17 and 4). Where I could measure the printed means, they agree with `FIGURE_1A` to within 2 units.

**Claims file.** I found no misreading of the paper. The added link claim describes Figure 1A correctly.

## 2. Sentences checked against the outputs

**Not supported as written**

1. **Cell 83, Summary:** "leaving them out removes the mediation, while any finite value keeps it."
   - Leaving them out does not always remove it. For change-point probability with equal weights, a\*b keeps p = .02 (cell 51). With the standard logit, a\*b stays significant for all three variables (cells 40 and 51).
   - A finite value does not always keep it. With the logit, extreme values and precision weights, a\*b has p = .10 for prediction error and .09 for change-point probability.
   - The README and cell 56 have the right limits: printed formula, precision weights, values tried.
2. **Cell 68:** "The three participants missing from the dataset cannot explain the placebo mean: it would be .38 over 30 even if all three had a rate of 0." The attempt record's note says the same.
   - This holds for the free-running fit only, but it follows the one-step results without that limit.
   - One step ahead, the placebo mean is .354. Over 30 participants it would be .319 if the three had a rate of 0, and within the accepted .341 if they averaged .224 or less.

**Minor wording**

3. **Attempt record, fig3d-path-b:** "With the standard logit p is .0001 to .0024." This mixes two seeds. The seed of this claim gives .00007 to .0017, and the other gives .00002 to .0024 (cell 40).
4. **Attempt record, fig4a claims:** the null shares of 7.4% and 6.0% were simulated with prediction error as X only (cell 58). The notes do not say so. The shuffle also removes path a, so the a\*b share does not cover the case where only path b is absent.

Every other sentence in the "Result" cells, the Summary, the README and the notes that the outputs can test agrees with them. The outcome tables in the README and the Summary match the attempt record. Statements about the Zenodo copy, the web search and the wording of the dataset's README cannot be checked from the outputs.

**Round-1 reasons.** They are in my own words for all 35 claims, with B1 to B6 and B8 quoted. B7, B9 and B10 appear only as short references in the responses and in `reviewed`. That is accurate, but my figures for B9 (8% and 2%) are not given.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, published change points unused | Resolved. They are transcribed, linked and used, and two claims moved from blocked to partially reproduced. |
| B2, inference not validated | Resolved. 28 of 30 inferred points fall on a printed trial, and two are one trial off (cell 16). |
| B3, choice of 20 to 80 | Resolved as a matter of disclosure. |
| B4, learning rates of 1 | Resolved in the results and notes. The Summary sentence above remains. |
| B5, hazard-rate mismatch | Partly resolved. The one-step fit was added, and it recovered known rates approximately in my synthetic test. The cause is still unknown, and the notebook says so. |
| B6, 27 participants for the correlation | Resolved: leave-one-out p is .039 at most, and the limits of the resampling are stated. |
| B7, 27 against 30 in the sections | Resolved. |
| B8, indirect ".08" check | Resolved. |
| B9, bootstrap slightly liberal | Resolved. The t-tests give a\*b p = .048, .039 and .019 (cell 58). |
| B10, `recover` crash | Resolved in the code. |

**What remains that bears on a conclusion**

- **normative-learning-rates-change-points.** The model value on nonobvious change points is .232, and the limit is .234.
  - Trial 51 of the SD 10 block is 2.20 SDs from the previous mean. That is 2 units from the 20-unit boundary, and the stated reading accuracy is "about 2 units".
  - My own measurement supports the author's class (previous mean 179.1). Moving this one trial could still change the outcome.
  - The notebook does not show the result with only that trial moved, or the distances of the 35 change points whose class agrees.
- **fig3b-p3-saturates.** The difference in slopes comes from the atomoxetine session (p = .004). It is absent under placebo (p = .87). The notebook states this.
- **atx-no-effect-hazard-rate and atx-hazard-rate-not-baseline-dependent.** Both rest on fitted rates that differ from the paper's for an unknown reason.
- **The two sentences in section 2, items 1 and 2.** Correcting them changes no outcome.

## 4. Critical findings

No finding is rated `critical`. Of the 13 findings, two are `major`, three are `minor` and eight have no severity (questions or inconsistencies about the paper).

I agree that none should be critical. The deposited errors, learning rates and model columns agree with each other to rounding error (cell 7), no block is deposited twice (cell 3), and the P3 missing rates match the paper's by treatment. The undocumented row order (cell 5) is correctly `minor`, because the treatment and order columns reveal it.
