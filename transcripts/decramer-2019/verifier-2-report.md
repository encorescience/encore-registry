# Round 2 verifier report: decramer-2019-01

## 1. Outcomes and assumptions

I agree with all 41 stated outcomes. Counted from the claims file and the attempt record:

| Outcome | Claims |
|---|---|
| reproduced | 10 |
| partially_reproduced | 2 |
| not_reproduced | 2 |
| blocked, data_missing | 25 |
| blocked, metadata_insufficient | 2 |

**Outcomes marked `assumed: true`**

| Claim | Assumption | Stated? | Reasonable? |
|---|---|---|---|
| mua-selectivity-latency | The deposited `se` is over channels and stands in for the paper's undefined standard error | Yes (cells 36, 39; notes) | Yes. The 125 ms holds in all but one of the pooled variants (175 ms, patient 1). It needs shapes and lines pooled, which is stated. |
| fig5-scrambled-no-tuning | Table 2 regressed the 20 rank means | Yes (cells 48, 50) | Yes. 23 of 28 rows match in slope and both bounds (cell 21). |
| fig6cd-scrambled-no-tuning | Same | Yes (cells 60, 62) | Yes |
| fig7-average-rf-bilateral | Workbook columns run left to right | Yes (cells 68, 73) | Yes. The positions above half, (4,3), (4,4) and (5,5), fit Figure 7A as the claims file describes it (cell 72). The outcome also needs the lenient fovea reading (b), which is stated. |

`fig3-broadband-response` also rests on inferred axes: rows as Hz, and onset at sample 100 for patient 2's channels 182–268. The rows and the general onset rule are in its deviations. The unproved onset for channels 182–268 is stated only in cell 11. I would not change the outcome or require the flag.

**Claims file.** I found one point I missed in round 1. The statement of `fig7-average-rf-bilateral` says the average field "extends into both hemifields, for single units in patient 1 and for high-gamma power". The quoted sentence says only "the fovea and the ipsilateral hemifield" for single units. The criterion follows the quote, so the outcome stands, but the statement is broader than the paper.

## 2. Text against the printed outputs

These sentences are not fully supported. None changes an outcome.

1. **README table:** "The average receptive field includes the fovea and both hemifields | Reproduced".
   - For single units, cell 72 prints 0/10 contralateral positions above half.
   - Neither cell 73 nor the record's notes mention this. They should.

2. **Record, finding 9:** "Five bins of the multi-unit averages also differ, by up to 0.17 (patient 1, scrambled lines, 100 to 150 ms)".
   - The 0.172 in cell 15 is the difference in the mean ± se rows, not in the averages. The averages differ by 0.086 in that bin (0.270 against 0.184, cell 38).
   - The 0.056 for single units has the same problem. "Nearly every bin" should be "every bin", since cell 15 prints 10/10 for all four curves. My round-1 problem 3 also gave 0.172 loosely.
   - The workbook's lower row looks mis-entered. Its first three values are 0.09344, 0.2218 and 0.027 (cell 18). The `.mat` means are 0.093, 0.222 and 0.270 (cell 38), so the row seems to hold the mean instead of mean − se, with a slipped decimal in the third.
   - If so, the averages do not differ there, and the "workbook" mean and se in cells 38 and 39 are artifacts. The latency is the same either way.

3. **Cell 59:** "In patient 1 ... the half-maximum falls at rank 14 under readings (b) and (c), within one rank of 15".
   - Under (c) the nearest rank is 13, which is outside tolerance (cell 58). The record's notes give "13 or 14" correctly.

4. **Record, fig3-broadband-response notes:** "The deposited power is above the noise already in the first 50 ms".
   - This is not true of patient 2's high gamma: mean 1.23 against 1.27 for noise (cell 27). Cell 28 correctly says "in most bands".

5. **Record, response on fig3-broadband-response:** "one below 30 Hz does not hold under the stricter one".
   - Beta passes under all five seeds in patient 1's intact lines, and theta under four of five in patient 2's scrambled lines (cell 30). The notes and cell 32 say this correctly.

6. **Cell 101:** "The 4 example receptive fields have about half of the printed mean area".
   - The range is 35 to 55% (164 to 258 of 473, cell 69). Cell 70's "about half ... or less" is right.

7. **Cell 0 and README, MD5 digests "the ones Dryad lists" / "against Dryad's list".**
   - Cell 3 prints only the computed digests. The comparison is not in the outputs. I confirmed the match myself in round 1.

Every other "Result:" conclusion, the rest of the Summary and README, and the other numbers in the notes agree with the outputs.

**One omission.** In patient 2's channels 182–268, mean 4–120 Hz power for scrambled lines is not above simulated noise (−0.01, cell 29). The text does not say so. It fits the caveat already given for that condition, which fails the stricter reference.

**My round-1 reasons.** They are stated faithfully, mostly verbatim or lightly condensed. One omission: for `mua-selectivity-latency` the record leaves out my estimate that the workbook values could move patient 1's pooled latency to 175 ms. Cell 38 shows that estimate was wrong for the independent standard error. The 175 ms appears only in the correlated variant, where the `.mat` values give it too. The record should include the estimate and say it was refuted.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Ratio bias in the broad-band test | Resolved. Simulated noise, a stricter reference and caveats were added (cells 27–32). |
| 2. Grid orientation | Resolved (cells 68, 72, 73). |
| 3. Workbook values for the latency | Resolved. Latencies are unchanged (cell 38). See item 2 above for the likely cause. |
| 4. SE over channels, and pooling | Resolved. Both are stated. |
| 5. 3d-latencies bound | Resolved. Both bin readings are scanned (cell 93). |
| 6. Channels not independent | Resolved as far as the files allow. Groups of 10 are in file order, not by electrode. |
| 7. Onset for channels 182–268 | Resolved as far as possible. No window is exact, and high gamma leaves 1 at sample 100 (cell 10). Stated as consistent, not proved. |
| 8. 200 ms against 100 ms baseline | Resolved (cell 11). |
| 9. Ranking claims are a recomputation | Resolved (cells 44, 53, 56; README). |
| 10. Neighbor slope 0.0296 | Resolved. Discussed, and left unexplained (cells 23, 65). |
| 11. Trivial high-gamma field test | Resolved (cell 73; notes). |
| 12. Claims file points | No action was needed. The hemifield wording in section 1 is new. |
| Section C: parsing | Resolved. The raw rows (cell 18) agree with the parsed values I compared. |
| Section C: field area at a level of 0.5 | Resolved. Means are 164 to 292 (cell 69). |
| Section C: array position on slices | Partly resolved. Slices were added (cell 98) but not matched to the paper's figures. Both claims stay blocked. |

**What remains that bears on a conclusion**
- The README and cell 73 should say that the average single-unit map has no contralateral position above half.
- Finding 9 should be corrected, and the likely mis-entered workbook row noted.
- Cell 59 should give rank 13 for the nearest-rank form of reading (c).

The other items in section 2 are wording only.

## 4. Critical findings

No finding is rated `critical`. The record has 19 findings: 5 `major`, 7 `minor`, and 7 about the paper or its methods with no severity. None gives `versions` or `fixed_in`.

I would not raise any to `critical`. The outputs show no duplicated channel (largest correlation 0.976, cell 7) and no data shown to be filed under the wrong subject or label. The closest case is finding 3, patient 1's stereo map named as an interaction. The file's own header shows it (cell 95), so `major` is right.

Two findings cite a cell that does not show everything they state:
- **Finding 4 (undocumented axes)** cites cell 90. The effect of the left/right side is shown in cell 72.
- **Finding 13 (Table 2 misprints)** cites cell 21. The value of 1.809 is shown in cell 23.
