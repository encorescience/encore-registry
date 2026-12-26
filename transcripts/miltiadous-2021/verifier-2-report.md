## 1. Outcomes

`docs/protocol.md` was again not among my files. Where readings disagree, I rely on the author's quotation of the rule (Author, step 1.6): the best-supported reading may be adopted as a stated assumption.

| Claim | Stated outcome | Agree? | Assumption |
|---|---|---|---|
| table1-cohort | blocked | Yes | None |
| epoch-length-5s | partially_reproduced | Yes | e1 is stated and reasonable. **m1 should be marked too, see below.** |
| lopo-adcn-decision-trees | reproduced | Yes (76.0) | None needed |
| lopo-ftdcn-random-forests | not_reproduced | Yes (77.7) | None needed |
| lopo-adcn-ranking | partially_reproduced | Yes | a2 stated, reasonable |
| lopo-ftdcn-ranking | partially_reproduced | Yes | a2 and m1 stated. m1 is admitted to be arbitrary. |
| lopo-adftd-low-accuracy | partially_reproduced | Yes | None needed |
| lopo-adftd-ftd-called-ad | partially_reproduced | Yes | a2 stated, reasonable |
| table4-adcn-decision-trees | reproduced | Yes, given the quoted rule | e1 stated. e3, closest to the text, also passes. |
| table4-ftdcn-random-forests | not_reproduced | Yes, given the quoted rule | a2, m1, e1 and w1 stated, but m1 has no reason here. m2, e2, e3, w2, w3 and the cleaned files each give partial. |
| table4-other-pairs | partially_reproduced | Yes | None needed |
| kfold-mostly-above-90 | partially_reproduced | Yes (31 of 54 printed) | e1 is valid (25 of 54 with e2 or e3). **The stated effect of a2 is not supported, see section 2.** |
| table2-kfold-accuracies | partially_reproduced | Yes | a2 and m1 stated. The AD/CN margin is 0.93 against 1. |
| kfold-exceeds-lopo | partially_reproduced | Yes | a2 stated, reasonable |
| knn-adcn-kfold-inflation | reproduced | Yes, given the quoted rule | a2 and e1 stated. e2, e3 and the cleaned files each give partial. |

**epoch-length-5s.** In epoch cell 7, 10 s beats 5 s for both results under m2 and under e2.
- Reading (a) then gives neither result, so the claim would be not_reproduced unless (b) or (c) favoured 5 s. Those were not run under m2 or e2.
- The conclusion and the notes report the numbers but never state this consequence. They mention only the move to "reproduced" under e3.

I found no place where the claims file misreads the paper. Its e1/e3 ordering remains an open point that it discloses.

## 2. Statements against the printed outputs

**The main problem is that the ANN-dependent text describes a different run from the one printed.** The record says that after the last run the text was corrected "to match its numbers". For these outputs it does not match.

**Changes a stated conclusion: the cleaned 10-fold count**
- Cleaned cell 7 prints **39 of 54**, with 3 of 9 for the ANN. The criterion needs 40, so the cleaned files give **partially reproduced**, not reproduced. The number of outcomes that differ on the cleaned files is therefore **seven, not eight**.
- These statements are not supported:
  - Cleaned cell 8: "41 of the 54 scores are above 90% ... above the 40 the claim asks for, against 30 on the raw recordings", and "the ANN 5 of 9".
  - Cleaned cell 9: the table row "kfold-mostly-above-90 | partially reproduced | reproduced", and "Eight of these thirteen outcomes depend on the artifacts".
  - Main cell 51: "On the dataset's cleaned recordings 41 of 54 are above 90%, which would be reproduced", and therefore "fragile in both directions".
  - Main cell 61: "on the cleaned recordings eight of the outcomes above would differ".
  - README: "41 of 54 ten-fold scores exceed 90% (30 on the raw ones) and eight outcomes would differ".
  - Record: the `kfold-mostly-above-90` notes, its a2 deviation ("would make the outcome reproduced") and its response, plus the eighth finding ("Eight outcomes would differ").
- The cleaned count is 39 in one run and 41 in another, on either side of the limit. The honest statement is that it sits at the limit and depends on the ANN run.
- "The shortfall comes mostly from the artifacts" is still arguable, since the count rises from 31 to 39 of the paper's 44.

**Other mismatches**

| Where | Text | Printed |
|---|---|---|
| Main cell 51; record | "30 of the 54"; "The ANN and the SVM have one each"; 11 specificities (record) | 31; ANN 2, SVM 1; 12 specificities (cell 50) |
| Main cell 36; record | 53.6, 69.4, 69.6 | 53.7, 69.5, 69.9 (cell 35) |
| Record, lopo-adftd-low-accuracy | ANN SD 20.6 | 21.2 (cell 35) |
| Main cell 39; record | ANN 64.0% | 61.3% (cell 38) |
| Record, lopo-adcn-ranking | ANN 69.5% | 69.7% (cell 29) |
| Record, lopo-ftdcn-ranking | ANN 64.0% | 65.5% (cell 32) |
| Main cell 30; cleaned cell 6; record | Decision trees "fourth" on cleaned AD/CN | Third: SVM 81.5, RF 79.2, J48 75.0, NB 73.8 (cleaned cell 4). Still not reproduced. |
| Main cell 15 | "up to 0.43"; "98.3% to 99.7%" (also in the record); "within 1.6 points" | 0.442; 98.1% to 99.4%; up to 1.93 points for FTD/CN (cell 14) |
| Epoch cell 8; record | (b) 65.57 against 64.46; (c) 81.43 against 80.62 | (b) 65.89 against 64.39; (c) 81.21 against 80.58 (cell 5). Direction unchanged. |

**Weaker points**
- **ANN repeatability is understated.** Main cell 61 says "a point or two". The record gives 0.2 to 1.5 points, for leave-one-patient-out means only. The cleaned ANN count moved from 5 to 3 of 9, enough to change what the criterion gives. The 10-fold effect should be stated.
- **"No outcome changes with the seed" (readings cell 14), and the record's "Neither value is within tolerance under any of the five seeds".** For `table4-ftdcn-random-forests`, seed +2000 prints a specificity of 91.3 against a limit of 91.3 (readings cell 7). One decimal cannot show which side it falls on. If inside, that seed gives partially reproduced. Readings cell 8 itself says "at or above the limit".
- **README, "recording lengths against the sidecars".** The notebook prints a direct comparison for sub-001 only (main cell 3).
- **Pairing estimate for decision trees.** One of the four shifts gives 71.4, below 72.7 (pairs cell 4). The pairs notebook discloses the range and the risk for full p1. The record gives only the mean and its standard error.

All other "**Result:**" sentences, summary rows and README outcome rows agree with the outputs.

**My round-1 reasons** are stated faithfully, in my words or a fair condensation, with B-items merged in. Two gaps in the verification note:
- It says I found no misquotation, but omits that I raised a2 and e1 as issues with the claims file.
- Its list of what was not run omits that the ANN on the cleaned files used every third pair and three folds.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 artifacts | Largely resolved: full cleaned runs and a prominent caveat. The 41 of 54 and "eight outcomes" statements must be corrected. |
| B2 ANN under e2 and e3 | Resolved. 25 of 54 under each; the wrong sentence is gone. |
| B3 band energy | Resolved by disclosure and fuller runs. The choice of e1 still rests on a figure the author did not see. |
| B4 epoch length | Mostly resolved: all 18 pairs, and (a) under m2, e2 and e3. Still six pairs and two folds. The m2 and e2 consequence is unstated. |
| B5 near-ties | Resolved for Table 2 (0.82 to 0.96 over five seeds). The m2 swap is disclosed. |
| B6 pairing | Resolved as an estimate. Full p1 was not run. |
| B7 paper-size cohorts | Resolved |
| B8 ANN port | Resolved in substance by the 500-pass check. The quoted figures are wrong. |
| B9 J48 seed row | Resolved |
| B10 fold shuffle | Resolved. Counts equal Weka's `crossValidateModel` (main cell 14). |

**What remains that bears on a conclusion**
1. Correct the cleaned count to 39 and "eight" to seven everywhere, or report both runs and say the result is at the limit.
2. Bring all ANN-dependent text into line with the printed run.
3. For `epoch-length-5s`, state that m2 and e2 point to not_reproduced, and mark m1 as an assumption.
4. Print the seed +2000 specificity with more decimals, or soften "no outcome changes with the seed".

None of these changes a stated outcome.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. The outputs show 88 distinct checksums, no duplicate recording, and group labels that match inside all 88 files (main cells 3 and 5).

The `major` and `minor` ratings are reasonable. Two supporting details are not in the cells the findings name:
- **Finding 2:** the poorer performance of range- and variance-scaled classifiers on raw files is shown in cleaned cell 7 beside main cell 48, not in `finding-no-artifact-marks`.
- **Finding 3:** the 485.5 min total appears in cleaned cell 2 as the sum of the cleaned files. No cell prints it as a README value.
