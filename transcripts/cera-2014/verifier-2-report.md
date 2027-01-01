**1. Outcomes**

The claims file has 15 claims. The attempt record gives 15 outcomes: 2 reproduced, 2 partially reproduced, 11 not reproduced. I agree with all 15, and each matches the main-reading row in the notebook.

| Claim | Agree | Cell | Basis |
|---|---|---|---|
| t0-no-group-difference (assumed) | yes, reproduced | 22 | No voxel passes FDR in any setting, with the pooled or the two-sample error. |
| t0-anterior-insula-fc (assumed) | yes, not reproduced | 25 | 11 of 28 pairs, where 14 would be partial. One assumption is not stated (section 3, item 1). |
| t0-posterior-insula-fc | yes, not reproduced | 28 | 9 of 28 pairs, at most 13. |
| anterior-posterior-patterns-differ | yes, partial | 36 | 6 of 8 comparisons. All 40 rows are partial. |
| t1-anterior-insula-largely-similar (assumed) | yes, reproduced | 39 | 11 of 11 pairs. F2, and both sequential orders under F1/K1, give partial. |
| t1-anterior-insula-adds-stg-dlpfc (assumed) | yes, partial | 42 | 4 of 8 pairs, exactly at the bound. F2 gives not reproduced. |
| t1-posterior-insula-fc | yes, not reproduced | 45 | 10 of 28 pairs, and 6 of 14 in either group. |
| no-drug-effect-other-seeds (assumed) | yes, not reproduced | 51 | One PIlh voxel passes (q = 0.016), and the criterion allows none. Of the four B1 readings in the main setting, only F1/K1 fails. |
| drug-effect-pirh (assumed) | yes, not reproduced | 54 | No PIrh voxel passes FDR in any of the 40 rows. |
| pirh-sfg-putamen-acc-bilateral | yes, not reproduced | 60 | One voxel in 80 rows. |
| pirh-right-mtg | yes, not reproduced | 63 | No voxel in 80 rows. |
| pirh-left-insula-temporal-pole (assumed) | yes, not reproduced | 66 | Nothing passes B1. B2 would be partial. |
| pirh-mcc-increase | yes, not reproduced | 69 | No voxel in 80 rows. |
| pirh-table1-only-regions | yes, not reproduced | 72 | No voxel in 80 rows. |
| pirh-table1-clusters | yes, not reproduced | 75 | No cluster in place in any row. |

**Assumptions**
- F1 over F2 and B1 over B2 are stated, and they follow the claims file.
- Taking WM and CSF signals from smoothed data is stated and reasonable.
- Applying no slice-timing shift is stated and defensible, but the evidence for it is described too strongly (section 2).

I found no place where the claims file misreads the paper.

**2. Sentences the outputs do not support**

Everything in the "**Result:" conclusions, Summary, README and notes that is not listed here agrees with the printed numbers.

*README*
- **"It passes in six of ten settings, so this outcome is fragile."** The sentence before is about the claim, so this reads as the claim passing in six. Cells 51 and 82 show the reverse: the voxel passes in six settings, and the claim is reproduced in four.
- **"No voxel of the right posterior insula's map passes the paper's threshold in any setting."** This holds for FDR only. The paper also prints t > 3.93, and 20 voxels pass that in the main setting (cell 54). The Summary's "FDR threshold" is correct.

*Slice timing: README, Summary, common deviations, finding 3, cell 12*
- **"The images rule out interleaved reading"** (README). The outputs rule out an interleaved lag in the files as deposited. They do not rule out interleaved acquisition, because the record itself says the files may have been corrected before deposit. In my synthetic test, interleaved data corrected for their true order gave lags of 0.04 s or less, like the real images.
- **"is nearer to zero than to a sequential order"** (common deviations). Cell 11 contradicts this in part. With head turns allowed for, the best fits along j are -0.030 and -0.045 s per slice below 0.2 Hz. Both are nearer to descending (-0.056) than to zero.
    - Below 0.2 Hz the unexplained shares for no shift and descending differ by at most 0.004.
    - The clear preference for no shift comes from the 0.2 to 0.29 Hz band, which cell 12 itself says is pulled towards zero.
    - "No shift and descending cannot be separated" would be accurate.
- **"with coherence of 0.56 to 0.85"** (cell 12). The lowest value in cell 11 is 0.516.

*Why no-drug-effect-other-seeds changed*
- **"It changed when the slice timing assumption was revised"** (notes). The response to round 1 implies the same. Cell 51 shows that descending order, the round-1 setting, now also fails, with three voxels. The revised assumption therefore does not explain the change.
- **"because the placement of the EPI on the T1w image changed slightly"** (notes). Cell 52 says the 0.1 mm difference was measured in one session, outside the notebook. No output shows it, or shows that it is the cause. It should be given as a likely explanation.

*Summary (cell 83)*
- **"at the places of Table 1 there is no increase without a threshold either."** Cell 77 shows a slightly larger change with the drug at one place (medial SFG, p = 0.90), and at one to three places across settings. "No evidence of an increase" would be supported.
- **"F2 or B2 in place of F1 and B1 changes others."** This omits K2, which alone turns no-drug-effect-other-seeds to reproduced (cell 51, F1/K2/B1). The heading of cell 52 also names only slice timing and tissue signals, although F and K change the outcome too.

*Smaller points*
- **"18 to 86 mm over all settings"** (cell 78) covers F1/K1 only (cell 76). The sentence before it is about all 80 rows.
- **Response on pirh-table1-clusters:** it says distances are given for Table 2's clusters "in the regions the claims name". Cell 48 leaves out the ipsilateral insula clusters, which hold the IFG, putamen and precentral gyrus that the claims name.
- **Finding 1:** the header match without registration was run on 18 sessions, every third subject (cell 15). The finding does not say so.

*My round-1 reasons*
- They are given faithfully and nearly in my words, with the problem numbers.
- The `agrees: true` for no-drug-effect-other-seeds refers to the round-1 outcome, reproduced. The entry says so, but it should not be read as agreement with the present outcome. That agreement is given in this report.
- My reason for problem 1, that odd and even pairs cancel, appears only in the response to drug-effect-pirh.

**3. Round-1 points**

| Point | Status |
|---|---|
| 1. Slice-order check | Resolved in method. Pairs are split by parity, controls are added, and both interleaved orders are run. On synthetic data `slice_lag` recovered all five orders, and `rigid_lag` picked the right one each time. The wording remains (section 2). |
| 2. Slice order changes the PIrh outcomes | Resolved. With motion estimated after each order's own correction, no PIrh voxel passes FDR under any order (cell 54). |
| 3. Tissue signals and dropped volumes | Resolved. The two changes in N2 are run separately, and the dependence is stated. |
| 4. Reduced mask | Resolved. Losses by region are in cell 5, and a wider mask is run for every claim. Its tests with missing subjects agreed with scipy. |
| 5. Nearest voxel to table coordinates | Resolved for Table 1 (cell 76), partly for Table 2 (cell 48). It does not decide anything. |
| 6. Failures are about the threshold | Resolved. Stated in cells 26, 29 and 83; cell 46 gives the FDR count. |
| 7. Registration | Resolved. In cell 7 the outlines fit and the seeds lie in the insula in every session. |

**What remains that bears on a conclusion**
1. **t0-anterior-insula-fc depends on the two-sided test, and this is not stated.** Cell 33 shows that one-sided Bonferroni (t > 8.40) gives 14 of 28 pairs, which is partial. The claims file marks two-sided testing as its own choice. Correcting over 5000 voxels would make all three region claims partial (18, 16 and 16 pairs). Cell 26 and the notes should say this.
2. **no-drug-effect-other-seeds** needs the corrected account of why it changed, the README sentence fixed, and F and K named among what it rests on.
3. **The slice-timing wording** should say that interleaved acquisition is excluded only if the files were not already corrected, and that no shift and descending order are not separated. This matters for t1-anterior-insula-largely-similar, which becomes partial under descending order.

None of these changes a stated outcome.

**Not checked:** I did not download the images or rerun the notebook. No output can show that the new main setting was chosen before its maps were computed. The paper's figures were not supplied.

**4. Critical findings**

No finding is rated `critical`. Of the nine findings, three are `major`, three are `minor`, and three about the paper carry no severity. I would not raise any of them to `critical`.
