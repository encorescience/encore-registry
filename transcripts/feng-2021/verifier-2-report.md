**Round 2 verification: doi:10.1016/j.neuroimage.2021.118565, ds003764 v1.0.5**

The claims file has 39 claims. The attempt record has 39 outcomes: 18 reproduced, 11 partially reproduced, 10 not reproduced, 0 blocked. Cell numbers are 0-based indices in the current notebook.

## 1. Outcomes and assumptions

**I agree with all 39 stated outcomes.** The four I disputed in round 1 now match mine: `fig3b-feedback-group-by-block`, `fig4b-rsa-profiles`, `fig4c-ii-brain-behaviour` and `fig4c-rb-no-brain-behaviour`. I have a reservation about how two outcomes are justified.

- **`fig3b-feedback-group-by-block` (partially reproduced).**
  - The five-degree F test finds 3/9 regions, or at most 4/9. Under the region rule that alone is *not reproduced*. The line at the random-field extent finds 9/9, which is *reproduced*.
  - "Partial" comes from the permutation extent (5/9, cell 86), and the conclusion should say so.
  - The result is stable. The five seeds give extents of 183 to 296 voxels, which leave 8/9 to 5/9 regions, all partial.
- **`fig4c-ii-correlation-grows` (partially reproduced).**
  - The RB claim is judged on the one reading that supports the II claim. In that same reading r grows in both regions (0.125→0.472 and 0.303→0.411, cell 138), which would be *reproduced*.
  - "Partial" is a defensible, cautious choice because other readings disagree. The different rule must be stated.

**Assumptions.** Fifteen outcomes carry `assumed: true`. Each assumption is stated, and each is reasonable:

| Assumption | Outcomes | Support |
|---|---|---|
| Strategy model forms and normalized space | three `fig3a` claims | Deposited BICs fit this space (cell 54) |
| Regressor for no response | `figs4a` | Standard practice; the alternative is shown |
| Contrast weights | `fig3b` | Open; several are shown |
| Mixed model for ROIs | three `fig3c-roi` claims | It alone gives the paper's behavioural F values (cell 89) |
| Subject factor | `figs5b` | Degrees of freedom of the deposited two-group maps |
| Complete mask | `figs5cd` | Reasonable, but see section 3 |
| Regions and ROI reading | `fig4b`, three `fig4c` claims | Selection bias is stated; whole AAL2 regions are shown |
| One-group model without subject factor | `fig5a-ii-increasing` | Deposited t(145) |

The `fig5a-ii-no-other-pattern` and `fig6a` to `fig6c` records also say "Assumed the model of one group" without the flag. That is acceptable, because no model changes those outcomes.

**Claims file.** I found no misreading of the paper that changes an outcome.

## 2. Sentences against the printed outputs

The conclusions and the record's notes are the same text, apart from the added questions to the authors. The outcome labels in the README, Summary and record agree for all 39 claims.

### Sentences the outputs do not support

1. **Cell 0:** "They decide no outcome" (the null datasets). The `fig3b` record says its outcome is set partly by "what is left of the line at the extent the permutations ask for".
2. **Cell 87:** "Without a subject factor at most 3 of 9 are found". Cell 85 shows at most 2/9.
3. **Cell 132:** "Clusters of 20 voxels or more touch the left STG/SMG and left IFG on log frequencies (97 and 20 voxels among them …)". In cell 131 the 97-voxel cluster is postcentral and touches neither region. The clusters that do have 47 and 21 voxels.
4. **Cell 139:** "with the mean over spheres it grows by Pearson's r … and not by Spearman's". This holds only for the deposited cluster with the same blocks. With all blocks Spearman grows (0.358→0.437). With 9 mm spheres, raw RDM and same blocks, Pearson falls (0.404→0.377) (cell 138).
5. **Cell 122:** "with single blocks and the raw RDM at p 0.001 only the PreCG is found". This leaves out that the same data without a subject factor at p 0.005 give 0/2 (cell 121).
6. **Cell 122:** "The two-sample t-test … finds the effect too". At p 0.001 it finds only the PreCG (1/2), with either RDM. This should be added.
7. **Cell 112:** "The dorsal medial prefrontal part rests on 8 to 13 voxels". Cell 110 shows 5 to 13.
8. **Cell 104:** "under every reading, in one cluster of about 10,000 voxels". Cell 103 shows 8,760 to 13,395 voxels, and two clusters in one reading.
9. **Cell 69:** "p 0.49 to 0.85". Cell 67 shows 0.49 to 0.87.
10. **Cell 98:** "That model tests the group effect against variation within participants". The cells-only error pools variation within and between participants. The criticism of that model still holds.
11. **README:** "The deposited maps use cluster extents that 23 to 80% of null datasets reach here". For the deposited group-effect map it is 99% (cell 121). The Summary and finding 8 limit the range correctly to the block, interaction and pattern tests.
12. **Cell 142:** "an earlier run of the same code gave p = 0.051". No printed output shows this.

### Numbers from an earlier run

The conclusions were not updated after the final execution. None of these differences changes an outcome or crosses a threshold.

| Cell | Text | Printed |
|---|---|---|
| 69 | 0.91% | 0.90% |
| 77 | 39 voxels, p 0.84; 1378 and 1062 | 38, p 0.854; 1377 and 1063 |
| 87 | 242 | 241 |
| 92 | q 0.075, 0.091, 0.054; 0.22 | 0.076, 0.092, 0.055; 0.21 |
| 95 | q 0.091, 0.157 | 0.092, 0.155 |
| 98 | p 0.108, q 0.177 | 0.109, 0.179 |
| 101 | 0.122, p 0.132 | 0.121, p 0.133 |
| 108 | 125 and 6 voxels | 128 and 5 |
| 114 | 1863; 99.6%; 5309 and 1826 | 1852; 99.4%; 5321 and 1832 |
| 119 | 543; 662 | 547; 667 |
| 122 | 964, 124; 17%; 424, 76, 23; p 0.022; 2.0% | 961, 123; 17.6%; 422, 75, 22; p 0.0229; 2.2% |
| 125 | 74; 716; 5.21 | 75; 717; 5.26 |
| 129 | -0.0023; +0.0039 | -0.0024; +0.0038 |
| 132 | 197 | 200 |
| 136 | 0.137, 0.473, 0.377, 0.409; 0.402, 0.490; 0.372 | 0.136, 0.472, 0.378, 0.411; 0.404, 0.491; 0.369 |
| 139 | 0.127→0.473; 0.167→0.372; 0.303→0.409; 0.351→0.308; 0.073→0.086 | 0.125→0.472; 0.168→0.369; 0.303→0.411; 0.368→0.314; 0.076→0.085 |
| 142 | 0.429, p 0.018; 0.377; -0.367, p 0.046; p 0.151 | 0.427, p 0.019; 0.378; -0.371, p 0.044; p 0.150 |
| 149 | 3.42; 280 | 3.44; 277 |
| 152 | 91, p 0.67 | 89, p 0.686 |
| 155 | 125, p 0.39; 10 voxels | 124, p 0.397; 11 voxels |
| 158 | 284 | 276 |
| 161 | 290 | 289 |

The same old values appear in the record's `measured` fields, some responses, and the mask size in the deviations (30,110 against 30,111).

All other sentences in the conclusions, Summary, README and notes agree with the outputs.

**My round-1 reasons.** They are recorded faithfully and close to my wording, with their round-1 cell numbers. One point is missing, described in section 3.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 ROI model | Resolved. Stated as decisive, justified on the behaviour, numeric block added. |
| B2 Linear weights | Resolved. Other weights, permutation and the question to the authors were added. |
| B3 Group error term | Resolved. Permutation and the region rule on the t-test were added. |
| B4 Region selection | Resolved. Whole AAL2 regions were added and the bias is stated. |
| B5 Strategy models | Resolved as far as possible. The gap to the deposited fits stays unexplained, and this is stated. |
| B6 Mask coverage | Partly resolved. Coverage was added (cell 145); the filling of missing data is not addressed. |
| B7 Cluster extents | Resolved by permutation. |
| B8 Readings not run | Resolved. O7b, O6d and the numeric block were run, and O8b is explained. |
| B9 Perceptual RDM | Resolved. It is a finding, and both RDMs are shown. |
| B10 Units | Resolved. |
| B11 Registration | Resolved. Overlays and Dice values are in cell 6. |
| B12 Region rule | Resolved. Overlap counts are printed. |
| C, my open checks | Done, except for the supplement, which was not supplied. |

**What remains that bears on a conclusion:**

1. **`fig3b`:** say that the permutation extent decides the outcome, and that the five-degree F test alone would give not reproduced. Correct cell 0.
2. **`fig4c-ii-correlation-grows`:** say why it is not judged on the single reading used for the two other `fig4c` claims.
3. **54+ mask:** missing participants are filled with their group's mean (`groupstats.py`, `Group.maps`), and the degrees of freedom are not reduced. This understates variance. The record says `figs5cd` "would be reproduced" with this mask but mentions the filling nowhere.
4. **Text:** correct the 12 sentences above and update the numbers to the final run.

## 4. Critical findings

**No finding is rated `critical`.** Of the 18 findings, 1 to 5 are rated `minor` and 6 to 18 have no severity. I would not raise any to critical:

- **Finding 1 (RT of 0):** the problem is evident from the values. Cell 10 shows the 693 trials, and the count of 237 in block 1 is in cell 34.
- **Findings 2 to 5** (slice spacing, zero durations, no `participants.tsv`, duplicate folder): the named cells 14, 16, 18 and 20 show them, and all are easy to work around.
- **Finding 7 (RDMs on raw frequencies):** this is a mismatch between the paper and its code, not wrong recordings.

The outputs show no sign of duplicated recordings, mislabelled subjects or groups, or clock mismatch (cells 3 and 7). No finding gives `versions` or `fixed_in`.
