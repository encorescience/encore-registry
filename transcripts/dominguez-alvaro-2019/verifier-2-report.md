**Round 2 verifier report: doi:10.1523/eneuro.0140-19.2019, EBRAINS QDQJ-V0Z v1**

Counted from the claims file and the attempt record: 42 claims, of which 16 are reproduced, 3 partially reproduced and 23 blocked. I read the printed outputs and did not re-run the notebook. `docs/protocol.md` is not among my files, so I worked from the task text.

## 1. Outcomes and assumptions

**I agree with all 42 stated outcomes.** The recorded `measured` values match the printed ones and the claims file's quantities, in order.

| Outcome | Claims |
|---|---|
| Reproduced, agree | table2-control-as-targets, table2-control-ss-targets (assumed), table2-1-control-cases, table2-2-control-type-target-association, control-as-prefer-spine-heads, control-ss-prefer-shafts, fig4-control-type-by-target, fig6-control-curvature-by-target, table3-control-sas-by-target (assumed), table6-cross-species-pattern, table4-control-as-shapes, table4-1-control-cases, fig1c-control-horseshoe-more-in-ss, fig8-control-macular-as-smaller, table5-control-macular-ss-smaller, table5-control-sas-by-shape |
| Partially reproduced, agree | fig5-control-single-multiple (2 of 4 values, cell 41), table4-control-ss-shapes (4 of 5, cell 57), fig1c-control-type-share-by-shape (4 of 5, cell 66) |
| Blocked, data_missing, agree | All 23 claims that need the AD cases. Cell 16 prints 0 files for each of IF1, IF2, IF6, VK11 and VK22. |

**Assumption (`assumed: true`, two claims).** Symmetric 35 of M16 stack 3 is counted on a spiny shaft.
- It is stated in both conclusions, both deviations, the Summary and the helper module, and it is reasonable.
- The partial circularity with Table 2 is now admitted. The SS neck size (19,189 against 19,199 nm2, cell 48) supports the choice independently.
- The neck reading gives 5 of 6 (cell 23) and 15 of 18 (cell 48), as stated.

**The three partial outcomes.** The criteria do not define "partial" for these claims. The conclusions and the record now say that it is a judgement.

**Claims file.** I found no misreading of the paper.

## 2. Sentences against the printed outputs

The "Result" conclusions agree with the outputs. The README and Summary tables agree with the record row by row. These sentences are not supported, or go too far:

1. **Cell 17:** "Each claim it touches also shows the other reading."
   - Not so for control-ss-prefer-shafts (cell 35) or table2-1-control-cases (cell 26). Both count Symmetric 35 on a spiny shaft and print no variant.
   - The outcomes would not change. By my arithmetic from the printed counts, the neck reading gives 59 of 345 SS on spiny shafts (17.1%, Yates chi2 about 59). M16 would have 21 of 24 SS on shafts.

2. **Cell 12:** "The 65 synapses that only "Espacial" includes are explained by this."
   - Cell 11 supports this for 58: 41 with centroids outside the adaptive frame, plus 17 of AB1 stack 1 in front of its front face.
   - Seven are not shown to be explained. Six are in AB1 stack 1 (Asymmetric 51, 133, 137, 154, 241 and Symmetric 219), where no adaptive distance could be computed. The seventh, Asymmetric 184 of AB1 stack 2, lies 135 nm inside.

3. **Cell 9 and finding 10:** the session of AB1 stack 1 holds other tags "without most shapes".
   - No output shows this. Cell 7 shows only that no tags match, and cell 8 compares targets.

4. **Finding 3:** "Read by plain translation, the tags give the paper's counts."
   - Cell 15 shows 36 of 40 and 37 of 40 cells equal, and finding 5 says the counts differ. It should say "nearly".

5. **README:** "the counting frame of each spreadsheet, from the frames' geometry".
   - The adaptive frame was checked for 14 of 15 stacks (3247 of 3423 synapses, cell 10). Finding 2's "90%" has the same unstated limit.

6. **Statements with no printed output behind them.** I do not say they are wrong.
   - The EBRAINS and DataCite searches in all 23 blocked notes.
   - What the data descriptor says or omits (findings 2, 3 and 6).
   - "v1 is the only published version" (cell 0).

**Omission in cell 9.** It mentions the 44 synapses named "Dudosas", but not that 19 included AS are named "Symmetric" in the sessions and 4 included SS are named "Asymmetric" (cell 7). The session's own type agrees with the spreadsheet for all of them, so no outcome is affected.

**My round-1 reasons.** All 42 are given in my own words. The reasons for the blocked claims are my two group reasons, assigned to the right claims. The note that their cell numbers refer to the earlier notebook is correct.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. fig5 depends on the annotations used | Resolved, with one remainder (below). All 27 groups are printed, and the dependence and the value without the triple (6.27%) are stated. |
| 2. Symmetric 35 and circularity | Resolved. |
| 3. Partial outcome undefined | Resolved by disclosure. |
| 4. Symmetric 262 | Resolved. The session has the same tag, and Table 5 fits 6 and 15 (cell 76). |
| 5. Frames and unmatched synapses | Mostly resolved. The seven synapses above remain, with no effect on a conclusion. |
| 6. Group handling | Resolved. There are no groups of one, and the untagged member has a variant with the same outcome. |
| 7. Doubtful tags | Resolved. Leaving out the three synapses moves AS shares by at most 0.06 points (cell 14). |
| 8. Pooling | Resolved. It is stated, with p-values or directions by case. |

**What remains that bears on a conclusion:** one point, on fig5-control-single-multiple.
- All four values pass only when the Notes of M16 stack 3 alone are dropped.
- Dropping the whole Notes column, the more natural rule, gives AS+SS 1.69% against 1.9 ± 0.19, so 3 of 4 values pass (cell 41).
- The conclusion and the record should say this, because it weakens "the claim would be reproduced". The partial outcome stands.

## 4. Critical findings

**No finding is rated `critical`.** The record has 10 findings: 2 major, 5 minor and 3 without a severity. I would not raise any to critical.

- **Finding 1 (no AD cases), major:** right. Cell 16 shows it, and the dataset's title discloses it.
- **Finding 2 (two counting frames under one heading), major:** right.
  - Cell 10 shows the 805 disagreements, the totals of 2700 and 1989, and the 91% and 90% agreement. The "44 tagged new after review" is in cell 11, not in the named cell.
  - It is not critical, because the two sheets visibly disagree and the text files describe both frames.
- **Findings 3, 4, 5, 6 and 10, minor:** right. Finding 6 names no cell, and the outputs confirm only that the archive has .txt files and no .csv files (cell 3).

No finding gives `versions` or `fixed_in`.
