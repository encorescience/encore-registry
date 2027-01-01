I agree with all 29 stated outcomes and found no misreading of the paper in the claims file. One outcome, table2-knowledge-class, rests on a choice that must be listed as a deviation. Several sentences need correcting.

# Round 2 verification: meshulam-2021-01

Cell numbers are 0-based positions in the re-executed notebook. I read the printed outputs and the helper code, and did not re-run anything.

## 1. Outcomes and assumptions

The claims file has 29 claims and the record has 29 outcomes: 13 reproduced, 7 partially reproduced, 9 not reproduced. **I agree with all 29, one of them conditionally.**

| Claims | Verdict |
|---|---|
| fig1b-exam-gains, exam-response-length, expert-exam-scores | Agree (cells 26, 29, 32). |
| fig2b-alignment-map | Agree, not reproduced. Early auditory fails both readings in all five maps (cell 82). |
| table2-lectures-roi | Agree, partial, and seed-sensitive as marked. 4 of 7 ROIs hold with 100,000 shuffles (cell 35). |
| table2-lectures-amygdala | Agree, reproduced. FDR p = 0.552 (cell 38). |
| table2-lectures-hippocampus-highest, fig2d-lectures-searchlight | Agree, not reproduced under any cut (cells 41, 85). |
| supptable1-shorter-bins, supptable1-temporal-isc, table3-recaps-roi | Agree, partial (cells 44, 47, 53). |
| suppfig1b-hippocampus-accumulation | Agree with the change to not reproduced. The index is 17 or 21 with 12 s cut and 10 with 8 s cut (cell 50). Only the runs as deposited give 5. |
| suppfig1a-prediction-index-map, fig3cd-class-expert-searchlight | Agree, reproduced (cells 88, 91). |
| table3-exam-roi, table2-same-question-class, table2-same-question-experts | Agree, partial (cells 56, 62, 68). |
| supptable2-exam-length-control, same-question-class-visual | Agree, not reproduced (cells 59, 65). |
| table2-exam-nonsignificant-rois | Agree, reproduced (cell 77). |
| fig4d-same-question-searchlight, suppfig2ab-same-question-length-control, fig6b-same-question-intersection | Agree, reproduced, but only at 10 TRs. At 9 TRs or own shifts the experts map is empty (cells 94, 97, 112). |
| **table2-knowledge-class** | **Agree conditionally**; see below. |
| table2-knowledge-experts-null, suppfig3-knowledge-experts-searchlight-null | Agree, not reproduced for the test as the Methods write it (cells 74, 106). The suppfig3 outcome also needs exactly 10 TRs. |
| fig5c-knowledge-class-searchlight, suppfig2c-knowledge-length-control | Agree, reproduced. These hold under every shift tried except the times as deposited (cells 100, 103). |
| fig6a-class-intersection | Agree, not reproduced. The lecture map is empty (cell 109). |

**table2-knowledge-class.**
- The outcome is "reproduced" only when the other students' matrices are averaged without Fisher's z.
- M6 and the Methods ("throughout the manuscript") ask for Fisher's z. With it, the angular gyrus is 0.152 against a bound of 0.153, so the result is partial (cell 71).
- I accept the outcome because the criterion defines reading (b) "as the code does".
- The choice decides the outcome, yet it is missing from the claim's `deviations`. It must be listed there.

**Assumptions.** 13 outcomes carry `assumed: true`, and each states its assumption.
- **10-TR shift (12 outcomes): reasonable, and better supported than in round 1.** All five published ACC data sets correlate best at −10 (cell 13). That check covers one ROI only, and the pattern match still peaks at −9 (cell 12).
- **First 12 s (suppfig1b): reasonable.** It follows the Methods. The authors' data point to another cut, but 8 s also gives not reproduced.
- fig3cd, supptable2, same-question-class-visual and fig6a are rightly unmarked, because their outcomes are the same with the times as deposited.

**Claims file.** I found no misreading of the paper in the passages I re-read: the 12 s cut, Fisher's z, the residual's sign, the index threshold, knowledge structure and the intersections.

## 2. Sentences the outputs do not support

**Should be corrected**

1. Cell 86 and the fig2d notes: "The effect is where the paper has it but too weak to survive the correction."
   - Cell 85 plots 18,218 of 49,391 searchlights at uncorrected p < 0.05, which is 37% of the whole map.
   - Temporal cortex (29%) is below that share and the left angular gyrus (38%) is level with it. Only the medial, right angular and insular regions exceed it.
2. Cell 98 and the suppfig2ab notes: "share about 60% of their voxels with the originals (Dice 0.60 and 0.63)."
   - Dice is not a share. For alignment-to-class, 3032 of 3161 controlled voxels (96%) lie in the original map, and they cover 43% of it (cell 97).
   - "3161 of 7006 voxels" is also wrong as worded, because only 3032 of the 3161 are among the 7006.
3. Cell 114 and the README: "Neither the README nor the sidecars say so."
   - Cell 17 searches the README only. No output shows a search of the sidecars for this.
4. Finding 8: "All exam claims depend on it."
   - fig3cd, supptable2, same-question-class-visual and fig6a keep their outcomes with the times as deposited, by the record's own notes. The three behavioural exam claims do not use the shift.
   - Cell 114 has the same overstatement: "an assumption that all exam claims rest on".
5. Cell 72 and the table2-knowledge-class notes leave out the warp variant.
   - With the warp only 1 of 4 r values is in tolerance, so the result is partial (cell 71).
   - The text also does not say that own shifts give a partial result. Of the reading (b) variants, only the main one reproduces the claim.

**Minor**

6. Cell 19: "far above what random windows of the lectures give."
   - This is true for the lectures. For early auditory cortex in the recaps the peak is 0.43 against a largest random value of 0.42 (cell 17).
7. Cell 114 and the README: "The T1w sidecars carry the slice times of the functional images."
   - One sidecar was checked, s102 wk2 (cell 20). Finding 5 words this correctly.
8. Cell 114: "with n - 1 the claim would be partially reproduced."
   - Cell 32 shows only that the s.d. fails. The current criterion has no rule for a partial match, so this rests on the earlier criterion, which I was not given.
9. Cell 72: "within 10% of the paper's r (0.16, 0.20, 0.14, 0.23)" reads as if these were the paper's values. They are this attempt's; the paper has 0.17, 0.21, 0.13, 0.23.
10. Cell 39 and the amygdala notes give 0.048 to 0.062 for the runs as deposited, but not the 100,000-shuffle value of 0.0499 (cell 38). That value falls just on the other side of the threshold.
11. README: "takes about 40 minutes". No output prints the total time.

All other result conclusions, Summary rows, README rows and notes match the outputs.

**My round-1 reasons.** They are given in my words, shortened, and all carry the right outcome. Three omissions change the sense:
- **table3-exam-roi and supptable2 (B2):** the record keeps "not fully independent" but drops my next sentence, that the run-length and visual evidence are independent.
- **table2-lectures-amygdala (B3):** it drops that the no-Fisher and warp variants were below 0.05.
- **table2-lectures-roi and fig2d (B8):** it drops that I judged the substitute preprocessing stated and reasonable.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, first 12 s | Resolved. The cut is now the main result, and all lecture and recap maps were run with 12 s, 8 s and no cut. |
| B2, −10 TR shift | Resolved. There is an outside check from the Source Data, and maps at −9 and own shifts. |
| B3, amygdala threshold | Resolved for the main result. |
| B4, changed s.d. criterion | Partly resolved. It is disclosed in the notebook and record, but not in the README or the claims file's `checks`. The latter is for the claims file's owner. |
| B5, suppfig3 seeds | Resolved. 1592 to 1692 voxels survive with 10,000 shuffles under three seeds. |
| B6, method as written against the code | Resolved in the notebook and record. **Not in the README**, which lists both nulls as "Not reproduced" without saying the code's test gives the paper's null. |
| B7, recap clock | Resolved. r changes by at most 0.03. |
| B8, preprocessing | Resolved as far as possible. The overlays look sound, and r with the published alignment is 0.61 to 0.94. No run was compared with FSL. |
| B9, averaging without Fisher's z | Stated and tested, but missing from `deviations`. |
| B10, warp variant | Resolved. |
| B11, one-voxel rule | Resolved by disclosure. The rule belongs to the claims file. |

**What remains that bears on a conclusion**
- The averaging choice in table2-knowledge-class.
- The reliance of fig4d, suppfig2ab, fig6b and suppfig3 on exactly 10 TRs, which is disclosed.
- The unsettled cut point of the videos: the published values fit 8 s best, and the fifth recap has 6 published bins where a 12 s cut leaves 5 (cells 18, 23). Among the outcomes, only suppfig1b turns on it, and only if nothing is cut. The amygdala result becomes borderline in that case.
- The fig2d sentence in item 1 above.

## 4. Critical findings

One finding is rated `critical`: **number 1**, the students' question times in `exam_timing.tsv`.

- **Do the outputs show it?** Yes. The named output, `finding-exam-timing-shift`, is cell 12. It shows:
  - the best match at −9 TRs (median −9, range −12 to −7);
  - 19 of 19 students closer to the experts at −10 than at 0;
  - the visual peak at +3 TRs in experts, and in students only after the move.
- **Parts shown elsewhere.** The finding should also name these cells:
  - Cell 10 (`finding-exam-timing-offset`) has the TRs left after the last answer (0 to 3 against 11 or 12), the common start at TR 17, and the run lengths 436 and 642. The authors' 446 and 642 appear there only as typed-in text.
  - Cell 13 (`check-published-exam`) has the Source Data fit, r 0.89 to 0.98.
  - Cells 56, 62, 68 and 71 show the exam correlations absent or reversed with the times as given.
- **Exactly 10 TRs.** The finding rightly calls this an inference.
- **Versions.** It names 1.2.0 and 1.2.1. The analysis ran on 1.2.1. Cell 1 shows that no image and not `exam_timing.tsv` differ between the two, so the problem is in both. No `fixed_in` is given, and none is claimed.
- **Rating.** `critical` is right. The students' times and signals are on different clocks, nothing in the files says so, and an analysis that takes them as given comes out wrong.
