**Verifier report, round 2: doi:10.7554/elife.67387, Dryad w3r2280qf v134318**

The attempt record has 20 outcomes for the claims file's 20 claims: 17 reproduced, 1 partially reproduced and 2 blocked. I did not download the dataset or re-run the notebook. Cell indices are those of the current notebook, counted from 0.

## 1. Outcomes and assumptions

I agree with all 20 outcomes.

| Claim | Agree | Basis |
|---|---|---|
| sample-matching | yes, reproduced | Cell 16: counts exact, means within 10%, p = 0.057, 0.824 and 0.145. See the note below on `assumed`. |
| r2-condition | yes, partially reproduced | Cell 19: Condition p = 0.0020 and interaction p = 0.028 with R2 as 1 − SSres/SStot. All means and both F values are out of tolerance. |
| fig3-nonmonotonic-curves | yes, reproduced | Cell 22: 0.958 against 0.833, 0.878 and 0.756. |
| auc-magnitude-effect, auc-group-by-magnitude | yes, reproduced | Cells 27 and 30: F = 13.17 and 9.49. |
| auc-controls-magnitude, auc-patients-no-magnitude | yes, reproduced | Cells 33 and 36: Fisher p = 4.5e-9 and 0.757. |
| auc-group-large, auc-group-small-none | yes, reproduced | Cells 39 and 42: the verdict is the same under all three error terms. |
| auc-eft-effect, auc-no-group-by-condition | yes, reproduced | Cells 45 and 48: F = 54.33 and 2.18. |
| bayes-eft-effect, bayes-magnitude-effect | yes, reproduced | Cells 51 and 54: BF10 = 0.742 and 11.46. |
| auc-without-lateral, lateral-vs-confined-magnitude | yes, reproduced | Cells 57 and 60. The patient labels are now printed in cell 5. |
| inconsistent-preferences | yes, reproduced | Cell 63: F = 5.01, p = 0.030; means match under reading (a). |
| site-control | yes, reproduced | Cell 66: type III F = 12.93, 7.97, 45.84 and 1.44. |
| lesion-overlap | yes, reproduced on the criterion only | Cell 69: volumes match and the any-voxel count is 10. |
| eft-ability-italy, eft-ability-canada | yes, blocked (data_missing) | Cells 5 and 13: no scores in the README, sheets or columns. |

**Assumptions flagged `assumed: true`**
- **r2-condition:** stated and reasonable. The flag is needed, because the squared correlation gives no Condition effect (p = 0.124).
- **lesion-overlap:** stated and reasonable, but fragile.
  - P11 counts as bilateral on 0.4% of its lesion and P7 on 1.1%.
  - The two lesions left over are not the paper's two left-lateralized ones, so the match on 10 may be a coincidence.

**Outcomes not flagged that rest on a choice**
- **sample-matching:** the record says "The outcome rests on the test on the codes", and 29 to 32% of the random draws give p < 0.05. I would set `assumed: true`.
- **site-control and inconsistent-preferences:** type II sums of squares, or counts summed over amounts, would miss tolerance. Both alternatives are disclosed and the criteria accept one reading, so the outcomes stand. The record should say why these are not flagged when r2-condition is.

**Where the claims file misreads or under-tests the paper**
- **Fisher reading (a):** it gives a pooled error for between-group comparisons. Source data 1 used the between-subject error alone. No verdict changes.
- **lesion-overlap:** the statement includes "left-lateralized in 2", but the criterion does not test it.
- **Opening comment:** it says the source data files were not supplied, but they are in `paper/`. It also gives all ages as 49 to 78, while the record notes that Table 1 has P2 at 46.

## 2. Sentences the numbers do not support

1. **Cell 70:** "The two lesions mostly on the left are P5 and P10 (94% left)". This is wrong. Cell 11 shows P2 at 69.9% left and P4 at 64.2% left, so four lesions are mostly on the left. The record's finding 4 does not make this error.
2. **Cell 70:** "the 7-patient overlap is in BAs 11 (651 voxels), 32 (422) and 10 (187)". The record's lesion-overlap notes say "those shared by 7 are in BAs 11 (651), 32 (422) and 10 (187)".
   - These are counts of 7 **or more** (`voxels_7plus`, cell 69).
   - Exactly 7 gives 428, 422 and 171.
3. **Cell 70:** "All 9-patient overlap is in BA 11, all 8-patient overlap in BAs 11 and 10". The record's notes say the same.
   - Cell 69 does not show this. It prints 21 unlabelled voxels with 7 or more patients and does not say how many reach 8 or 9.
   - It also leaves out areas with a mean volume of 0.1 cc or less.
   - Either print the 8+ and 9+ counts outside the labelled areas, or write "among the labelled areas printed".
4. **Record, both eft-ability notes:** "Searches of Dryad and Zenodo for the cue-word data found none". No notebook output shows these searches.

**Omission, cell 20 and the r2-condition notes.** In the deciding reading another effect of the R2 ANOVA is significant (`min_p_other` = 0.029, cell 19). The claims file says the paper's other effects were all p > 0.09. The conclusion should say so and name the effect. The outcome stays partial.

**Omission, cell 71.** The Summary says two outcomes rest on an assumption but does not state either one.

I found no other unsupported sentence in the "Result" conclusions, the Summary or the README. The README's "under a minute" is not a printed output, though the execution timestamps I saw are consistent with it.

**Round-1 reasons in the record.** They are faithful to my report and close to my wording, with two gaps:
- They cite cells of the first notebook ("Cell 14", "Cell 16", "Cell 50"), and those indices now point elsewhere. The record should say which notebook they refer to.
- Problem 6 (the claims file's opening comment) is missing.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Undescribed R2 recipe | Resolved. Cell 20 says it does not decide the outcome. |
| 2. Bilateral definition and left/right mismatch | Resolved as disclosure. Cell 70 opens with it. One new gap is below. |
| 3. Delays in weeks | Resolved. Cell 19 gives F = 7.72 and 3.71, p = 0.0598, as I found. |
| 4. Fisher error term | Disclosed, and said to be referred to a reader. I cannot see the questions file. |
| 5. Untested part of the lesion statement | Same as point 4. |
| 6. Claims file's opening comment | Not addressed. It does not affect a conclusion. |
| 7. Age test | Resolved by the random draws. The reason for not using Table 1 ages is acceptable. |
| 8. Tests on least squares means | Resolved, cell 66: p = 1.5e-8 and 0.663. |
| 9. Data anomalies | Already disclosed. |
| 10. BA 25 | Resolved, cell 70. |
| Could not check: LPFC labels, README, `Sheet1`, affines | Resolved, cells 5, 11 and 69. |
| Could not check: exact control ages, the six choices | Remain. The data are not deposited, and the record lists both as findings. |

**What remains that bears on a conclusion (lesion-overlap)**
- **P3 alone may be mirrored.** The notebook tests only mirroring all the maps.
  - If P3 alone were flipped, P3 and P5 would both be left only. That gives exactly the paper's 10 bilateral and 2 left-lateralized.
  - I missed this in round 1. It is a possibility, not a demonstrated error.
  - `overlap.nii` has P3 on the same side (cell 10), so any flip came before that map was made.
  - Recomputing the BA volumes with only P3 mirrored would be a useful check. The question to the authors should ask about P3's side directly.
- **Sentences 1 to 3 in section 2** need correcting. They do not change the outcome.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it on the present evidence. No finding gives `versions` or `fixed_in`.

| No. | Rating given | My view |
|---|---|---|
| 1. R2 column | major | Cell 8 shows it. The bad values are not obvious to a user, but correcting the five square roots moves the interaction only from p = 0.051 to 0.056. Major is defensible; critical is not. |
| 2. Lesion files not NIfTI | major | Agree. Cell 9 shows the format, and cell 69 shows the volumes match once decoded. |
| 3. 1 mm offset | minor | Agree, cell 10. |
| 4. Lesion sides | minor | Agree for now, cell 11. If the authors confirm that P3 is mirrored, it becomes critical: a wrong side that nothing in the files shows. |
| 5. Cue-word scores missing | major | Agree, cell 13. |
| 6. Six choices missing | minor | Agree. It names no cell; cell 4 states it in text only. |
| 7. No testing-site column | minor | Agree. Cell 13 shows the absence, but the site counts read from the currency are in cell 3. |
| 8. Age by decade | minor | Agree, cell 14. |
| 9. Rounded and off-grid values | minor | Agree, cell 12. |

Findings 10 to 13 have no severity.
