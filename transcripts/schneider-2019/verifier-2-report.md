# Round-2 verifier report: schneider-2019-01

The claims file has 23 claims, and the attempt record has 23 outcomes: 2 reproduced, 2 partially reproduced and 19 blocked. My round-1 count of "24 claims, 4 tested and 20 blocked" was wrong.

The main problem in this round is that the notebook's printed outputs do not match the prose. The re-executed notebook prints values that are almost exactly those from round 1: S3's second session-1 run registers at r = 0.574 (cell 10/12), and S3's first-reading HH is −0.14 (cell 23). Most of the numbers in the conclusions and the attempt record come from a different execution. This includes the author's response, which says "0.587 now" and "is now 0.73%". So the one-thread fix did not make the results repeat, and S3's results change from one execution to the next.

## 1. Outcomes

- **hmt-localizer-bilateral, reproduced (assumed):** I agree. Cell 16 shows the thresholds within 10% in 5 of 5 subjects under both FDR sets, and bilateral clusters at 30 mm or more from the midline in all subjects. The assumption is stated and reasonable: the ITS position is checked only as lateral clusters inside the slab.
- **physical-clusters, partially reproduced (assumed):** I agree. Cell 20 shows at most 4 of 5 thresholds within tolerance (S1, S7, S8, S9, under 25mm/largest with FDR over the ROI). S3 is never within. Under OLS that reading has every cluster non-empty. The ROI assumption is stated and reasonable.
- **fig2b-physical-similar-pattern, reproduced (assumed):** I agree as the criterion is written ("under one reading"). Cell 23 shows 82 of 192 all-run readings pass in 5 of 5 subjects, for example a_slab/25mm/all with OLS and FDR over the slab, under both time-0 readings.
  - This rests on S3, whose clusters hold 0 to 14 voxels per fold.
  - S3's result under the first reading flipped between executions. It fails in this run.
  - The outcome is therefore fragile. Taking periods from the stimulus (reading b) is a stated and reasonable assumption.
- **tables2-physical-modulation, partially reproduced (assumed):** I agree. Cell 26 shows at most 4 of 20 values within tolerance on all runs, and all 20 signs matching in 218 readings.
- **11 ambiguous-motion and behaviour claims, and 5 control-experiment claims, blocked (data_missing):** I agree (cells 7 and 4).
- **fig4d-columnarity-physical, figs10-directional-autocorrelation and tables3-cortical-thickness, blocked (not_runnable):** blocked is the right outcome. The author says the protocol lists not_runnable for software that cannot be installed, and I cannot check that because docs/protocol.md is not among my materials. The notes now say a partial test was possible and was not attempted, which is honest.

## 2. Sentences the printed outputs do not support

**Cell 18 (localizer Result)**
- "6668 to 41670 voxels … 3699 to 29903 with the largest cluster." Cell 16 prints 6667 to 41683 and 3697 to 29915.

**Cell 21 (physical-clusters Result)**
- "under both OLS and AR(2), where every subject also has a non-empty horizontal and vertical cluster (smallest: 1 voxel, in S3)." In cell 20, the AR(2) rows of a_slab/25mm/largest and b_brain/25mm/largest show all_nonempty False with min_cluster 0.
- "OLS 4.02 to 4.39, AR(2) 4.03 to 4.70." Cell 20 prints OLS 4.043 to 4.249 and AR(2) 4.047 to 4.868.
- "In 28 of the 48 readings every subject has both clusters." Cell 20 prints 24 of 48.
- "S3's thresholds are still 3.82 to 4.37." Cell 20 prints 3.820 to 4.396.

**Cell 24 (fig2b Result)**
- "75 give all four expected signs in all five subjects and the other 117 in four of five." Cell 23 prints 82 and 110.
- "under the first reading … all five pass, S3 with an empty cluster in 4 of its 5 folds." In cell 23, S3 has HH −0.14 and signs_ok False, so 4 of 5 subjects pass.
- "S3's clusters there hold 0 to 12 voxels per fold, against 43 to 783." Cell 23 prints 0 to 14, against 44 to 784.
- "With AR(2) 24 of 96 readings pass in all five subjects, with OLS 51 of 96." Cell 23 prints 37 of 96 (13 + 24) and 45 of 96 (13 + 32).
- "With the session-2 runs only, 87 of 192." Cell 23 prints 90.

**Cell 27 (tables2 Result)**
- "all 20 match in 235 readings." Cell 26 prints 218.
- "with the session-2 runs only, at most 6." Cell 26 prints 7.
- "median ratio 1.60 to 2.60" and "0.59 to 1.60 times." Cell 26 prints 1.51 to 2.67 (mean) and 0.61 to 1.45 (era).

**Cell 28 (Summary)**
- "R2 0.29 to 0.47 against at most 0.09." Cell 12 shows 0.095 (S7) and 0.094 (S1).
- The rest of the Summary is supported.

**README and cell 0**
- "the same 141 files, with the same names and sizes." Cell 3 prints 100 files on EBRAINS and 98 in the zip, of which 98 have the same name and size. Nothing prints 141.
- The rest of the README is supported.

**Attempt record notes**
- hmt-localizer-bilateral:
  - "10198 to 35384 slab voxels." Cell 16 prints 10195 to 35399, and the record's own `measured` list gives those values.
  - The 6668/41670 and 3699/29903 ranges have the same problem as cell 18.
  - "One-sided p and OLS … give 2.51 to 2.90." Cell 16 prints a maximum of 2.917.
- physical-clusters:
  - `measured` [2.851, 4.394, 2.919, 2.854, 2.915] against 2.853, 4.249, 2.918, 2.855, 2.909 in cell 20.
  - Cluster sizes "S1 175 and 835, S3 1 and 2, S7 956 and 1162, S8 598 and 720, S9 305 and 280" against 177/828, 4/1, 970/1165, 601/719 and 308/283 in cell 20.
  - "the same four are within … under AR(2)" is printed (cell 20), but that AR(2) reading has an empty cluster.
  - The 28 of 48, S3-range and session-2-range statements have the same problems as cell 21.
- fig2b: the same problems as cell 24.
- tables2:
  - `measured` [1.58, −3.27, −3.62, 2.71, 4.10, …] against 1.48, −3.09, −3.69, 2.69, 2.29, … in cell 26.
  - "235 of the 384" and "at most 6" have the same problems as cell 27.
- Verification `response` for fig2b: "is now 0.73%" and "0.587 now". The executed notebook shows −0.14 (cell 23) and 0.574 (cell 12).

**My round-1 reasons in the attempt record:** they are stated faithfully, mostly verbatim. Problems 1 to 4 and 8 are folded into the claim reasons. Problems 5 to 7 are summarised in `reviewed`, and problem 9 appears in the reasons for the three not_runnable claims.

## 3. Status of my round-1 points

**Resolved:**
- Problem 1: the session-2-only runs show S3 still fails (cell 20).
- Problem 2: the largest-cluster ROI was run and the ROI overlay was added, though it is on the slab mean, not the T1w image.
- Problem 3: AR(2) was run.
- Problem 4: sign_ok now fails NaN cells (cell 23).
- Problems 5 and 6: recorded in the findings.
- Problems 7 and 8: answered.
- Problem 9: answered by the protocol argument, which I cannot verify.
- C-list: the per-subject fold table I asked for is printed.

**Remaining, bearing on conclusions:**
- **A. Results do not repeat between executions.** The prose and the `measured` values come from a run other than the executed notebook, and S3's sign pattern under the first reading flips between runs. All of section 2 follows from this. Fix: re-derive every conclusion and note from this notebook's outputs, and find the source of the nondeterminism. Setting OPENBLAS_NUM_THREADS evidently did not stop it.
- **B. The fig2b "reproduced" depends on S3's clusters of 0 to 14 voxels.** The result for S3 changes with execution noise. The outcome meets the criterion as written, but the notes should say this plainly and stop citing the first reading as passing.
- **C. The physical-clusters best reading under AR(2) has an empty S3 cluster.** Only the OLS reading meets "4 of 5 within, all non-empty".
- **D. The ITS position is still unchecked.** This was already disclosed.

## 4. Critical findings

No finding in the attempt record is rated `critical`. The four severity-rated findings are major, major, minor and minor, and nothing in the cell outputs suggests a data error that should be rated critical. Finding 1, the EBRAINS 403, is shown by cell 6, and major fits. Its text is consistent with cell 3 (98 shared files and 2 JSON files only on EBRAINS); only the README and cell 0's "141" disagree with cell 3.
