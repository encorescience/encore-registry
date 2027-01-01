## 1. Outcomes and assumptions

**Outcomes.** I agree with all 47 stated outcomes: 5 reproduced, 5 partially reproduced, 37 not reproduced. The claims file, attempt record, README and Summary (cell 178) agree with one another. The two I disputed, `s2-nfb-baseline-correlations` and `s2-tr-baseline-correlations`, are now "not reproduced".

**Agreement with reservations**
- **`s1-components`** is reproduced under one of four readings (cell 28), which the criterion allows. The other three give "partially", and all pair claims use one of those three. By the README's definition of "on an assumption" and the claims file's rule, it should be `assumed: true`, or the definition should exempt it.
- **`s2-tr-ic1-ic3` and `s2-cbt-ic1-ic3`** rest on a weak IC3 (template r 0.28; 0.15 direct). In the cell 23 montage, its main slice is at z = -22, at the occipital-cerebellar edge. The first holds only with detrending. Both limits are disclosed.
- **`s2-dmn-ecn-unrelated-to-outcome` and `s2-cbt-no-change-correlations`** are literal results of the t approximation. With exact p they become reproduced on the main route (cells 161, 143). This is stated.
- **`no-result-survives-correction`** depends on the number of accepted pairs. This is stated in the notes.

**Assumptions.** 24 outcomes are marked `assumed: true`, and each lists its assumptions.

| Assumption | Judgement |
|---|---|
| Normalisation through the anatomical image (O2 a) | Reasonable, but the direct route has better templates for 5-13 |
| GIFT detrending | Reasonable: 84.0% of data units kept with it, 9.0% without (cell 25). Chosen after results were seen, which is disclosed |
| Time shift up to 3 s | Reasonable |
| Best match whatever its quality | Follows the claims file |
| Match of 0.1 or more needed for support | Reasonable. It departs from the criterion's wording and was added after results were seen; both are disclosed. Main-route matches are at 0.02 or less, or 0.20 or more, so the exact bound does not matter there |
| t approximation for p | Follows the claims file |

**One assumption is missing.** The signed tissue rule (O4 a) is not listed for any `assumed: true` outcome.
- For `s2-decrease-untreated-increase-treated` it decides the result. The absolute rule gives "not reproduced" on the anatomical route (cell 129), and neither the conclusion nor the notes say so.
- It should also be listed for `no-result-survives-correction`, because it sets the pair count.

**Claims file.** I found no misreading of the paper that changes an outcome.

## 2. Text against printed outputs

The numbers in the "**Result:" cells and the outcome notes match the outputs, apart from the points below.

**Not supported, or too strong**
1. **Attempt record, question on group maps:** "Three components of study 2 … IC12, IC14 and IC17, were not recovered here (best matches correlate at 0.02 or less …)". This is true of the anatomical route only. By the direct route IC14 is 0.21 and IC17 is 0.15, both marked recovered (cell 20). The README's "were not recovered" also omits the route. The Summary states it correctly.
2. **Summary, cell 178:** "The normalisation route alone decides three claims". Within the direct route, 11-13 also needs detrending and anatomical matching (cell 44). Both 5-13 claims also need detrending (cells 92, 110).
3. **Summary, cell 178:** the same bullet gives `s1-visual-language-ic5-ic17` as the other claim that changes by route. It omits `s2-nfb-baseline-correlations`, which goes from "no to partly" (cell 177).
4. **Summary, cell 178:** "The number of significant pairs is at or little above what chance gives." The main reading has 4 against 1.8. The direct matched set has 8 against 2.8 (cell 31).
5. **Summary, cell 178:** "The Stanford maps are not served any more, so IC11 and IC17 of study 1, and IC14 and IC17 of study 2, are matched by region alone." The reason is wrong for study 2. The paper's Table 5 gives no match for those two components.
6. **README:** "It takes about 50 minutes". The notebook prints 56.0 min (cell 174).
7. **Cell 7:** leaving out sub-45 "changes no significance in study 1". Cell 59 tests only the eight pairs of Table 3.

**Not visible in the outputs**
- **Cell 84 and the note for `s2-nt-ic10-ic12`:** "Six readings of the direct route". Cell 83 prints six readings without giving the route.
- **Finding 3, "the same voxels":** the code for cell 13 compares every 20th volume only.

**Omitted**
- With no time shift, the anatomical route gives a significant rise for TR 5-13 (p = 0.015, cell 92) and CBT 5-13 (p = 0.016, cell 110).
- It also gives significant differences for 11-13 (p = 0.037, 0.024 after M9, cell 44) and 11-17 (p = 0.012, cell 53).
- The claims file makes zero shift a variant only, so no outcome changes. However, "The anatomical route does not find it in any" (cells 93, 111) should mention it.

**Unclear wording**
- **Cell 54:** "On the printed means and SDs giving t near -1.7 …" is hard to follow.
- **Cell 126:** for NFB 13-14, "the result is the same" by the direct route holds for the outcome only. The change there has the opposite sign (-0.21 to 0.13, cell 125).

**My round-1 reasons.** All 47 are present with the right outcomes, and the two disagreements are marked `agrees: false`. Of these, 38 are verbatim. The other 9 add a sentence taken from my problem list, and all are faithful. The labels "B1" to "B6" mean nothing without my report.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Components that are not the paper's | Resolved: rule stated, full tables and maps added (cells 20, 22, 23), wording corrected |
| 2. Normalisation decides three claims | Resolved, apart from the wording in section 2 |
| 3. Spearman with n = 3 | Resolved: exact p and n are printed and discussed |
| 4. Exact p not carried through | Resolved (cells 143, 177) |
| 5. sub-51 and sub-28 scores | Resolved: variant in cell 132, stated in the affected conclusions |
| 6. Correction bound | Resolved: outcome under the paper's bounds is printed (cell 174) |
| 7. Late choice of detrending | Disclosed |
| 8. Undetrended 1 and 2 TR shifts | Resolved: added, giving 224 and 56 readings |
| 9. Matched set outside the counts | Resolved: stated, with its own counts (cell 31) |
| 10, 11. Stanford maps; re-implementation | Remain as declared limits |
| 12. "Same MD5" | Resolved: the file id contains the MD5 (cell 11) |

My requests for registration checks, all-component maps and outcome counts by reading are met (cells 9, 22, 23, 35 onward). The images of the weakest fits show good alignment.

**What remains that bears on a conclusion**
- The tissue rule is not stated as an assumption for `s2-decrease-untreated-increase-treated`.
- `s1-components` is not marked as differing between readings.
- There is no side-by-side run with GIFT or the FNC toolbox. The missing components may therefore come from this pipeline, as the README and Summary allow.

## 4. Critical findings

One finding is rated `critical`.

**Finding 1: ds002748 sub-51 and ds003007 sub-28.** The named cell, `finding-sub51-sub28` (cell 12), shows what it states:
- **Scores:** 16 shared columns were compared and only age differs (29 and 27). ZSRDS 53 and BDI 33 are identical.
- **Images:** sub-51 correlates with sub-28's two sessions at 0.41 and 0.36. Two sessions of one person give 0.72 to 0.96, and different people give 0.21 to 0.47. Sub-28's own two sessions agree at 0.88.
- **Other patients:** the 28 people with recordings in both datasets have no differing rows.

**`critical` is the right rating.** Either a row of scores or a set of images is filed under the wrong person, and neither dataset shows it alone. Only comparing the two reveals it. The paper says the study 2 patients were drawn from the 51, which makes the missing match more telling. It also affects results: without these scores, TR 10-12 with ZSRDS goes from p = 0.034 to 0.128, and NFB 13-14 with BDI from 0.008 to 0.054 (cell 132). Which record is wrong is unknown, and the finding says so. It gives no `versions` or `fixed_in`, so there is nothing to check there.

**A rating to consider: finding 2 (`major`).** Cells 11 and 13 show 26 byte-identical recordings, plus two with matching voxels, all but one under different subject numbers. Neither README names the other dataset. A user who pools the two would not notice, which fits the "one recording deposited as two" wording of `critical`. I would keep `major`, because each dataset is correct when used alone, but the record should give that reason.

I would not change the other ratings.
