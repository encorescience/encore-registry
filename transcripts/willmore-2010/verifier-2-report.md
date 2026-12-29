# Verifier report, round 2: willmore-2010-01

I checked the printed outputs without re-running the fits. From the 96-neuron table (cell 36) I recomputed the following, and all match the printed values:
- cluster sizes
- median E, overall, by cluster and by animal
- the 12 ties at E = 1
- validation r
- both E-against-r correlations
- mean suppression by subcluster

`docs/protocol.md` was not in my materials.

## 1. Outcomes and assumptions

The claims file has 33 claims. The record has 21 tested outcomes and 12 blocked. **I agree with all 33.**

| Claim | Agree | Comment |
|---|---|---|
| strf-prediction-accuracy | yes, weak | Rests on reading the paper's proportion as r. |
| prediction-correlation | yes | V2 only. |
| prediction-no-cluster-difference | yes, fragile | The four other draws reverse it. |
| table1-bwt-predicts-best, table1-linear-model | yes | V2 half only, one draw. |
| fig4-two-clusters | yes, by the criterion only | A single correlated group passes the same test (38 of 40). |
| fig4-subclusters | yes | The Methods support the complete-sample reading. |
| fig7-suppression-by-subcluster | yes | The literal order of the means gives "reproduced". Treating a 0.008 difference as a tie is reasonable and stated. |
| fig7-excitation-similar | yes | Depends on whether 45° is summed or averaged. |
| fig4-a2-broad-orientation | yes, fragile | n = 7 and 6. |
| fig6bc-bimodal | yes, weak | Produced by the ties at E = 1. |
| fig6c-cluster-b-more-suppressed | yes, weak | See section 2, items 3 and 4. |
| fig6de-no-animal-difference | yes | V2 half only. |
| fig6f-suppression-in-crf | yes | See section 2, item 2. |
| cluster-a-single-channel | yes | I gave "partially" in round 1. Adopting reading (a) is consistent and reasonable. |
| fig5b-v2-example, fig10-frequency-pooling | yes | Existence only. |
| cluster-b-few-excitatory-many-suppressive | yes | Reading (b) reverses it; this is stated. |
| suppression-diverse | yes, weak | Rests on reading (b). With mean weight per wavelet, the largest share in (a) is 0.36. |
| fig8b-no-fit-quality-bias | yes | Reading (b) only. |
| jackknife-excitation-index | yes | V2 alone decides it. |
| 12 blocked claims | yes | `data_missing` is correct. |

All 21 tested outcomes are marked `assumed: true`, and the assumptions are mostly stated and reasonable. Three gaps remain:
- **fig6f:** the `deviations` do not list the adopted readings (scale level 2 only, all lags). They appear only in the notes.
- **Formula of E:** it is inferred, because the Figure 6 inset is missing. The claims file says so, but no outcome in the record does.
- **fig5b:** the `deviations` do not say how B2 is named.

I found no misreading of the paper in the claims file that changes an outcome.

## 2. Sentences the numbers do not support

**Wrong or overstated**

1. **Record, table1-output-nonlinearity:** "0.30 to 0.35 with a positive threshold". Cell 75 gives 0.30 to 0.36 (`threshold_aa` is 0.36).
2. **Record, fig6f:** "No reading of the criterion reaches half."
   - This is true for the scale and lag readings of the adopted fit (cell 65).
   - In cell 72, `bwt_fall_mse`, a P4 reading, gives R for (a) and (c), both over all lags and at the peak.
   - The same note says "a figure drawn per position would look like the paper's". No figure was seen, so this is a guess.
3. **Record, fig6c:** "With random reserved frames, or the whole image as the region, the claim is not reproduced."
   - This holds only for the adopted draw. In cell 72 the other whole-image fits give R, N, P, N and P.
   - Cell 62 does not mention that any pipeline reading fails.
4. **Cell 62:** "reproduced, but largely by construction", and "clusters made from the 13 excitatory classes do not differ in E". Cell 77 has "largely built into how the clusters are made and named", and the record "largely built in".
   - "Do not differ" holds for the adopted draw (p = 0.48) and draw 1 (0.17). Draws 2, 3 and 4 do differ (0.01, 0.014, 9.3e-05; cell 61).
   - The renamed random divisions reach p < 0.05 in only 6% of cases, so naming fixes the direction but not the size of the effect.
   - "Partly by construction" is what the outputs support.
5. **Cell 73:** "The top division … hold[s] under nearly every reading". This is fair for column reshuffling (16 of 19 R). For row reshuffling only 11 of 19 are R and 5 are N.
6. **Record, fig7-suppression deviations:** "both normalizations are shown and agree". They agree in the adopted draw, but not in draws 1 and 2 (raw P, unit length R; cell 42).
7. **Record, fig5b:** z0109's validation set "is hardly repeated". Cell 16 shows a median of 5 presentations and a minimum of 0. "Below the paper's 10" would be accurate.

**Minor**

8. **Cell 53:** "If only suppressive weights of at least a quarter … count, no neuron meets it." This needs "in the adopted draw", because e0080 meets it in draw 3 (cell 52). The record has it right.
9. **Cell 68:** the looser reading is adopted because "no strong relationship" are the paper's words. The paper's Results also say there is no "systematic relationship", so both readings use its words.
10. **Cell 70:** the SEM is "within tolerance … so the consistency over jackknives is similar". Under reading (a) this fails in draws 2 and 4 (0.048, 0.039) and for the whole image (0.047; cell 69).
11. **Cell 27 and record, prediction-correlation:** cell 27's "mostly single presentations" is not printed anywhere.
12. **Cell 8:** CRF sizes "lie in the paper's range". The smallest is 0.46° against 0.5°, so this is true only after rounding.
13. **Cell 49:** "neither part holds under any draw" is true for summed 45° weights. If 45° is averaged over its two orientations, A1 suppression in draw 4 is largest at 90° (0.0874 against 0.0870 and 0.064, from cell 48).

**Everything else checked**
- The other "Result" sentences, the Summary tables and the README agree with the outputs. The README's outcome table matches the record.
- The count of eight draw-dependent outcomes is right, and the `seed_sensitive` flags match it.

**My round-1 reasons** are stated accurately, close to verbatim, for all 33 claims. Two remarks:
- Problem 4 (dependence on the draw) is quoted under one claim only, although I raised it for several.
- For fig4-two-clusters, my point that other pipeline readings give P or N is quoted, but neither the response nor the notes take it up.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1 Inconsistent readings | Resolved. Every reading is judged separately and the choice explained. |
| 2 Naming of cluster A | Resolved, now slightly overstated (section 2, item 4). |
| 3 Dip test and ties | Resolved. |
| 4 Dependence on the draw | Resolved. Flagged in the record and Summary. |
| 5 Chance level for diversity | Resolved. |
| 6 Permissive existence rules | Resolved. Chance level and strength thresholds are shown. |
| 7 E at peak latency | Resolved. |
| 8 Explained variance about half the paper's | Disclosed, not resolvable without the formula. |
| 9 Wrong counts | Resolved (14, 15 and 2 of 49). |
| 10 Reshuffling is not a two-group test | Resolved. |
| 11 Repeated training movies | Resolved (cell 11). |
| 12 Validation images in training | Disclosed; no change needed. |
| 13 Alternatives fitted on one draw | Disclosed, still open. |
| 14 Change of the reserved-tenths rule | Disclosed. |
| 15 Rounded A1 suppression | Resolved. The values are exactly zero. |

**What remains that bears on a conclusion**
- **strf-prediction-accuracy and prediction-correlation:** the median r leaves the tolerance (0.33) with the whole image (0.340) and with the mean of the ten jackknives (0.338; cell 24). Neither the conclusions nor the notes say so.
- **strf-prediction-accuracy:** the size of the shortfall in explained variance is unknown.
- **fig6c:** the wording should be corrected (section 2, items 3 and 4).
- **fig6f:** the exception under `bwt_fall_mse` should be stated. That fit predicts poorly, so the outcome stands.
- **fig4-two-clusters:** the notes should say that `bwt_best_mse` and `bwt_whole_image_draw_2` give P and `bwt_fall_mse` gives N.
- **Table 1 claims:** the effect of the draw is unknown.

None of these changes an outcome.

## 4. Critical findings

**No finding is rated `critical`,** and I would not raise any to it. I checked the six data findings against the cells they name:

| No. | Finding | Cell | Shown? | Rating |
|---|---|---|---|---|
| 1 | No V1 neurons | 14 | Yes | `major` is right |
| 2 | Sample not marked | 15 | Mostly. "Several frames" rests on one movie with 48% repeated frames, about two frames per image. | `minor` is right |
| 3 | Validation runs missing or short | 16 | Yes | `major` is right |
| 4 | Fewer than 8000 training images | 17 | Yes | `minor` is right |
| 5 | Truncated movie; CRF ratio of 0 | 18 | Yes | `minor` is right |
| 6 | Validation image in training | 9 | Yes. That it "does not matter to the scores" was not tested, but is reasonable for 1 frame in 600. | `minor` is right |

- Findings 7 to 11 are questions for the authors or inconsistencies in the paper. They have no severity and name no cell.
- No finding gives `versions` or `fixed_in`.
- The three neurons shown a training movie twice (cell 11) are not among the findings. They could be added as `minor`.
