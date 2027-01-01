# Verifier report, round 2: bursley-2016-01

The claims file has 13 claims and the attempt record has 13 outcomes with the same ids: 5 reproduced, 1 partially reproduced, 6 not reproduced and 1 blocked. I did not query the archive or re-run anything this round. I read the outputs, figures and helper code.

## 1. Outcomes and assumptions

I agree with all 13 outcomes.

| Claim | Stated outcome | Agree | Comment |
|---|---|---|---|
| fig2-distractor-improves-recall | reproduced | yes | Cell 13. All three values are within tolerance, p = 0.039. |
| vocabulary-accuracy-no-difference | reproduced | yes | Cell 16. |
| vocabulary-rt-no-difference | blocked, data_missing | yes | Cell 9 now covers the MRIQC tables as well. |
| fig3-encoding-clusters | partially_reproduced, assumed | yes | Cells 33 and 34. The any-local-maximum assumption is stated and follows the criterion's wording ("a peak"). The PrC half is weak: it is lost with affine-only normalization, and under (2a) with the duplicate kept in. |
| table1-encoding-peaks | not_reproduced | yes | Cell 37. 1 of 8 values is within tolerance under (2a), 0 of 8 under (2b). |
| fig4-dlpfc-discriminates-vocabulary-tasks | not_reproduced | yes | Cell 46. The lowest p of any reading is 0.313. |
| fig4-prc-discriminates-vocabulary-tasks | not_reproduced | yes | Cell 49. The lowest p of any reading is 0.081. The two variants that pass (cell 49, p = 0.031; cell 42, p = 0.018) do not decide under the criterion, and both are disclosed. |
| fig4-mfg-marginal-discrimination | not_reproduced | yes | Cell 52. The lowest p is 0.270. |
| fig4-precentral-no-discrimination | reproduced | yes | Cell 55. Weak evidence, and stated as such. |
| hippocampus-no-discrimination | reproduced, assumed | yes | Cell 58. The atlas assumption is stated and reasonable, as the criterion lets the atlas decide. |
| fig4-dlpfc-encoding-classified-as-distractor | not_reproduced, assumed | yes, as an unstable result | Cell 64: 51.44%, p = 0.242. See below. |
| fig4-prc-encoding-not-above-chance | reproduced, assumed | yes | Cell 67: 49.67%, p = 0.623. Every own-mean reading agrees and every training-mean reading disagrees. The assumption is stated. |
| no-temporal-proximity-effect | not_reproduced | yes | Cell 70. Under reading (a), which decides, r is 0.79 or more in every row. No `assumed` flag is needed. |

**The DLPFC encoding assumptions.** There are three: training on all four blocks, dropping the first 4 volumes, and the joint own mean. All are stated and each is reasonable.
- Changing only the dropped volumes gives 52.21%, Z = 1.79, p = 0.037. That would reproduce the claim and is very close to the paper's 52.0%, Z = 1.89, p = 0.030.
- The outcome should therefore always be quoted with the word "unstable", as the record and cell 65 do.
- The joint mean was adopted after round 1. That it was adopted "before its own result was computed" is the author's statement. The files cannot confirm it.

**Claims file.** I again found no place where it misreads the paper.

## 2. Sentences against the printed outputs

The numbers in every "**Result:" conclusion match the outputs. The following sentences are not supported, or go further than the outputs.

**Attempt record**
1. table1-encoding-peaks, deviations: "Peak height and cluster size depend on the normalization and the threshold more than the presence of a cluster does." Nothing printed shows this, and cell 34 points the other way. With affine-only normalization the PrC match disappears, while the left DLPFC peak changes only from 8.45 to 8.12 and its cluster from 391 to 344 voxels. Peak height also does not depend on the threshold. Delete or reword.
2. fig4-prc-encoding, notes: "With the training data's means removed the percentage is 60 to 66% with p of 0.005 or less". This holds for the two-block readings only. The three-block variant gives 55.7%, p = 0.049 (cell 67). Cell 68 has the qualifier "over the same two blocks"; the record lacks it.
3. Finding 3: "the header description reads FSL5.0". Cell 30 prints this for sub-01 only. "neither the README nor the sidecars say so" is not printed anywhere.

**README**
4. "The two results on encoding activity depend on which mean is removed from the encoding volumes and on whether the first 4 are dropped". The second half is true of left DLPFC only. In PrC, keeping the 4 volumes changes no outcome (cell 67: p = 0.623 against 0.527).
5. "It takes about 17 minutes on 4 CPUs". Cell 20 alone prints 17.9 minutes. "streams 3.7 GB" is not printed.

**Notebook**
6. Cell 72 (Summary): "The behavioural results are reproduced to the printed digits." This is too broad. The reaction-time result is blocked, and the recall p is 0.039 against the printed 0.040 (cell 13). It should say the two accuracy results, with their means and t.
7. Cell 72: "slow signal change leaves the classifier of the vocabulary tasks with little power". This is a reasonable inference from cell 42, but power was not measured. In left DLPFC, removing a linear drift does not bring the effect out (p = 0.409). "Probably" would fit.
8. Cell 65: "The effect is not specific to left DLPFC either". Under the adopted reading there is no significant effect in left DLPFC. Better: "a region that does not discriminate the tasks passes the same test".
9. Cell 0: snapshot 00001 "differs from it in `CHANGES` and `dataset_description.json` alone". The notebook compares only the two duplicated image pairs between snapshots (cell 6).

**Omission.** Cell 71 and the record give reading (b) of the temporal claim only for the adopted row (p = 0.043). In cell 70, 4 of the 24 two-block rows have p ≥ 0.05 on 33 degrees of freedom (0.057 twice, 0.106 and 0.121). Reading (b) does not decide, but the conclusion should say that it is mixed.

**My round-1 reasons.** They are stated faithfully, mostly in my own words, with some points from my problem list merged in. For left DLPFC encoding, two sensitivity results I gave are left out of the reason: p = 0.003 for late dropping and p = 0.024 for three blocks. The record's notes give the equivalent results under the new adopted reading, so nothing is hidden.

## 3. Round-1 points

| # | Point | Status |
|---|---|---|
| 1 | What counts as a peak | Resolved. It opens the conclusion (cell 35), with both counts given. |
| 2 | Which mean is removed from the encoding volumes | Resolved as disclosure. It is labelled an assumption, and cell 62 shows what each centering can detect (37%, 40% and 100%). |
| 3 | How the reading was justified | Resolved. The standard-error argument and the "fixed before" statement are withdrawn. |
| 4 | Joint own mean not run | Resolved. It was run and adopted, and the outcome is called unstable. |
| 5 | Slow drift and d' of exactly 0 | Resolved. Cell 42 gives fold counts, zeros, the n of each test and a detrended variant. |
| 6 | Weak positive control | Resolved by wording (cell 41). |
| 7 | Duplicated recording | Resolved. |
| 8 | Normalization | Partly resolved. The overlays for sub-30, sub-02 and sub-38 (cell 23) look well aligned. SPM8 itself was not run, and the affine-only map shows that the PrC match depends on the normalization. |
| 9 | Realignment before deposit | Resolved. MRIQC motion is now printed (cell 30). |
| 10 | 26 neighbours against 18 | Resolved in `local_maxima`. |
| 11 | Hard margin and rank-sum not shown | Resolved. The difference from C = 1 is 0.0 (cell 40), and rank-sum p-values are in cells 64 and 67. |
| 12 | Subject-specific hippocampus | Not run. The reason is given and is acceptable. |
| 13 | Degrees of freedom | Resolved. Both are printed (cell 70). |

**What remains that bears on a conclusion**
- **fig3-encoding-clusters:** the PrC match rests on the peak rule and on ANTs standing in for SPM8. Losing it would make the outcome not_reproduced.
- **fig4-dlpfc-encoding:** the outcome depends on whether the first 4 encoding volumes are dropped and on which mean is removed. Only the authors can settle this.
- **fig4-prc-encoding:** the outcome depends on which mean is removed.
- **The discrimination nulls:** these are weak. The 95% intervals for left DLPFC, PrC and left MFG include the paper's values.

None of these requires a change of outcome. The wording points in section 2 should be corrected.

## 4. Critical findings

One finding is rated `critical`: number 1, the identical images of sub-07 and sub-11.

- **Shown by the named cell:** `finding-duplicate-recording` is cell 6. It prints identical checksums for both the BOLD and the T1 pair, and the differing sex, task order and scores.
- **Not shown by the named cell:** the statement that the recording follows sub-07's task order (0.078 against 0.050) is in cell 28, tagged `finding-copy-follows-sub-07`. That every other recording fits its own order better is in cell 26. Both are correct, but the finding should name these cells too.
- **Strength of the inference:** the task order shows that the recording does not fit sub-11's order. Fifteen subjects share order A, so it is consistent with sub-07 but does not identify that person uniquely. "sub-11's own images are missing" is well supported.
- **Versions:** cell 6 shows the duplication in 1.0.0 and prints `True` for the same two pairs in 00001. Both named versions are supported. No `fixed_in` is given, which is correct, as no version shown fixes it.
- **Rating:** `critical` is right. One recording is deposited as two subjects, one of them with the wrong task order, and the notebook reports no notice of it in the files. An analysis that takes the files as given counts one person twice and models sub-11 with the wrong blocks.
