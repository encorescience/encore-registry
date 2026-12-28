# Round 2 verification report: briquet-2022-01

Cell numbers are positions in the notebook file, counted from 0. The claims file has 40 claims. The attempt record has 40 outcomes: 36 reproduced, 2 partially reproduced and 2 blocked. Six are marked `assumed: true`.

## 1. Outcomes and assumptions

**I agree with all 40 stated outcomes.** Two of them are weak.

| Assumed outcome | Stated? | Reasonable? |
|---|---|---|
| `suppfig1-no-mrna-in-ko` | Yes, both assumptions (detection limit and scale) | Yes. KO is at least 3981 times below WT, and the sheet's own ×10,000 formula gives 2.80 (cell 33). KO771 is exactly 45.00, which could be a cycle cap; the notebook does not mention this. |
| `fig2a-mrfp-two-photon` | Yes, the layer border | Yes, but low confidence. See below. |
| `fig4b-sepsc-interval-ko` | Yes | Yes. The pooled intervals are the claims file's main reading. P < 0.05 in 2 of 1000 random placements (cell 63). |
| `fig4e-mepsc-interval-ko` | Yes | Yes. The lowest P over 1000 placements is 0.456 (cell 69). |
| `fig5c-sepsc-frequency-rat` | Yes, the table is taken over the curves | Acceptable, but weak. See below. |
| `fig6j-calcium-human` | Yes, repeated measures | Yes. The Methods name it, and it gives the printed P of 0.013 (cell 147). |

- **`fig2a`:**
  - The granule cell layer result rests on one irregular object at (338, 202). It lies at the layer's inner edge, at the end of a line of bright signal along that edge (cell 43, second figure). It could be a process or a cell at the border.
  - The criterion asks for "cells". I still accept "reproduced", because the paper claims signal. "Partially reproduced" would be equally defensible.
- **`fig5c`** (I had not seen this result in round 1):
  - The event counts of the curves give 76.00%, P = 0.095. The table gives 72.77%, P = 0.018 (cells 17, 100).
  - The record supports the table by saying it "gives the mean, SD and P that the paper prints". That shows which source the paper used, not which is right.
  - The curve counts for cells 4 and 8 fill 2.9 to 3.0 minutes, so the curves are internally consistent.
  - The claim holds on the table, on the table without the two cells (P = 0.0038), and by Wilcoxon on the curves (0.040). It fails only on the t test of the curve counts.

**Unmarked outcomes.** None needs `assumed: true`. `fig6h-firing-human` depends on the t test named in the legend (Wilcoxon P = 0.062). The claims file fixes that choice (O10), and the note says so.

**Claims file.** I found no misreading that changes an outcome. The `fig2a` criterion ("mRFP-positive cells") is slightly stricter than the paper's "signal" or "expression".

## 2. Sentences checked against the outputs

All numbers in the "Result" conclusions and in the record's outcome notes match the printed outputs. The sentences below go further than the outputs.

**Bearing on a conclusion's support**
1. Cell 34: "The sheet has no note on a detection limit or on melting curves". The record's note and its response say the same.
   - Cell 33 prints only the first seven rows of the sheet, ending at WT765. The KO rows and anything below them are not shown.
2. Record, `fig6a-three-high-temporal-samples`: "All text in the record was searched, including the plot and the link inside the workbook and the README."
   - The README makes the same claim ("the parts inside the human qRT-PCR workbook included"), and cell 152 a similar one.
   - In cell 9 the word search covers cell text, CSV copies, `.inf` files and the README, not the embedded parts. The plot's strings are filtered to four expected names before printing, so any other label would not appear.
3. Cell 10: "'VariableNames' (a list of microscopes and experimenters)". Record, `fig6a-no-correlation-age-gender`: "of which no patient data is kept".
   - Cell 9 prints only that 11 cells are kept, not their contents.
4. Cell 6 and finding 1: "nothing marks it", about the eighth amplitude row.
   - Cell 5 prints numbers only. `Record.columns` drops text cells, so a label beside that row would have been lost without notice.

**Not bearing on a conclusion**

5. Cell 154: "The values behind every tested number are there". The raw intervals behind the K-S tests are not deposited, as the same section says.
6. Cell 20 and finding 9: the README "lists `f06_c_002` as a CSV", and finding 9 adds "and f06_d_002". No output prints those README lines.
7. Cell 16: "No other table of cells names its animals or patients either" (also finding 7). Only the headers of the organotypic table are printed.
8. README: "each workbook against its CSV copy". The two `f06_c` workbooks have no CSV copy, and two values of `f06_a` (0.00434, 0.00493) are listed as missing from its CSV (cell 3). The two missing values are not mentioned in the text.
9. Finding 8: the counts "fill the recording times of the Methods". The Methods give no length for the mEPSC recordings.
10. Finding 5: the block means and age order are printed in cell 30, not in the cell it names (cell 11).
11. README table and record, `fig2a`: the README says "on an assumption" but omits the low confidence stated in cell 44.
12. Cell 47, CA3 boxes: the "band above the cells" box contains one labelled cell body, and the brightest labelled neuron lies outside the "pyramidal cells" box (cell 46 figures). This biases the 53.9 against 33.3 comparison towards the band. The band is still visibly strong, so the outcome stands.

**My round-1 reasons.** They are stated faithfully, mostly in my own words.
- `fig5b`: "It asked for the event counts of each cell" is the author's paraphrase, not my wording.
- `fig5c`: the reason omits my problem 9 (the curve and table mismatch), which bears directly on that claim.
- `fig2a`: `agrees: false` is right, since the outcome at that time was partially reproduced.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. KO detection and scale | Resolved as a stated assumption. The "no note" statement is not shown (item 1 above). |
| 2. Search for patient data | Mostly resolved: one sheet per workbook, full sheet printed, README searched in two languages. The embedded plot and link contents are not fully shown. |
| 3. Age blocks | Resolved. All 17 names are different and the P = 0.043 of block 2 is disclosed. Separate mice is an inference from the names. |
| 4. ANOVA form | Resolved. |
| 5. Normality rule | Resolved. Shapiro-Wilk and rank tests are printed and the conflict is stated. |
| 6. CA3 | Resolved. The outcome is kept as partial; the band's identity stays open. |
| 7. Boxes chosen by eye | Resolved by disclosure. |
| 8. Binned K-S test | Resolved. |
| 9. Curves against tables | Counts are shown to be full counts. The disagreement itself is unresolved and now affects `fig5c`. |
| 10. Rheobase steps | Resolved as a finding. |
| 11. Independence | Resolved by disclosure (cell 154). |

**What remains that bears on a conclusion**
- `fig5c`: which source is right for rat cells 4 and 8. Only the authors can settle this.
- `fig2a`: whether one object at the layer's edge counts as a cell in the granule cell layer.
- `fig6a` region, age and gender: print all strings of the embedded plot and the 11 cached link cells. I expect no change.
- `suppfig1`: print the whole sheet, including the KO rows, and ask the authors about the Cq limit.

## 4. Critical findings

Only **finding 1** is rated `critical` (the human sEPSC amplitude table, `f06_f`).

- **Cell:** it names `finding-human-amplitude-mean-row`, which is cell 5.
- **Shown:**
  - There are eight rows, against seven in the frequency table.
  - The eighth value is 87.6519821, and the mean of the first seven is 87.65198.
  - All eight give SD 20.20 and P = 0.127. The seven give SD 21.81 and P = 0.185.
  - Cell 3 shows that the CSV holds the same numbers.
- **Not shown:** that nothing marks the row (section 2, item 4). Printing the raw sheet rows would settle it.
- **Rating:** I agree with `critical`, provided the row is unlabelled. A summary value is deposited as a cell, and the paper's own SD and P were computed with it. The practical effect is small, since neither P is below 0.05. If a label exists, the rating should be `minor`.
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check.

**Finding 8** (rat curves against the table, rated `major`) is close to critical. A user of either file alone would not notice the problem, and the t test changes from P = 0.018 to 0.095 (cells 17, 100). `major` is defensible because the files do not show which source is wrong, or whether the two used different time windows.
