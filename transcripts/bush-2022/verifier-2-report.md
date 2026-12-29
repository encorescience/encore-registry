# Verifier report, round 2: Bush et al. (2022), DRYAD:x0k6djhn4 v207467

**How I checked.** I used the printed outputs and did not re-run the notebook. From the printed per-mouse tables I recomputed:
- **fig2c, reading (a):** F = 12.29 and 8.04, which matches the notebook within the rounding of the table.
- **fig4s1b assignment counts:** these match exactly for the first readings (type III), with groups of at least two and of at least one.

The claims file and the attempt record both hold the same 37 claims: 1 reproduced, 1 partially reproduced, 24 blocked as `data_missing` and 11 blocked as `other`. The README and cell 38 tables agree with the record on every claim.

## 1. Outcomes and assumptions

| Claims | Stated outcome | My view |
|---|---|---|
| fig2c-cno-nrem-six-hours | reproduced | **Agree.** Both readings and all four error terms give ZT 12, 14 and 16 (cell 25). It holds with any mouse left out (cell 26). |
| fig4s1b-more-fragmentation-after-defeat | partially_reproduced, `assumed: true` | **Agree, as a weak result.** Three of four tests hold (cell 29). |
| fig1c (2), fig2e, fig4c (3), fig4d, fig4e, fig4f, fig4g, fig4s1a | blocked: other | **Agree, provisional on the README.** |
| fig2b (2) | blocked: data_missing | **Agree under the criterion as written.** See the claims file points below. |
| fig1d, fig1e, fig2d, fig3c (2), fig3d (2), fig3e (2), fig3s1, all fig5 and fig6 claims | blocked: data_missing | **Agree.** This rests on Dryad's file list (cell 16) and the printed columns (cell 3). |

**The fig4s1b assumption** has two parts: phenotype is dropped, and none of the seven mice was an excluded one. Both are stated.
- Dropping phenotype is reasonable, because the test is before against after defeat.
- The second part is less secure than the record suggests. The Methods say four Figure 4 mice were excluded, in addition to the 13 analysed by the claims file's reading, and the record does not give that number.
- With exclusions allowed, 92 of 1092 assignments would give "not reproduced" and 154 "reproduced" (cell 31). The record and the notebook both say this.

**fig2c** also takes the recording start as ZT 10. This is stated as a deviation, and the 6 h span does not depend on it, so `assumed` is not needed.

**Points in the claims file (reported, not corrected)**
- **fig2b:** the criterion says "minutes per 24 h", while the paper says "min per day". Cell 35 shows that the first 10.9 h can give the paper's values. If the paper counted the light period only, the block would become one of labels (`other`), not missing data.
- **fig4c and fig4d:** the definition of recovery is inferred from the panel's size. It gives values well below the panel for the deposited mice (cell 36).
- **fig4s1b:** the legend prints "24 hr" for bout number, while the criterion uses 18 h. The statement says "in both phenotypes", which the criterion does not test.

## 2. Sentences against the outputs

**Not supported, or inexact**
1. **Cell 32:** "In the dark period all four measures rise after defeat in each of the six mice". The sentence lists three measures (bouts, shifts, arousals). Four is the number of tests, one of which is over 18 h. The rise itself is correct in all six mice.
2. **Cell 32:** "On the undisturbed baseline day all four measures rise". This has the same miscount. Cell 30 supports the rise for all three measures.
3. **Record, fig1c-sleep-replete-half-resilient:** if the interact zone applies, "the claim could be reproduced only in part". Cell 34 also shows 1351 (nose) and 1606 (centre) of 12870 choices that give neither part. It should read "only in part or not at all", as cell 37 does.
4. **Record, `data_missing` notes for the claims in Figures 1, 2, 3, 5 and 6 (all but the two fig2b claims):** "eLife's article data lists only the MDAR checklist as an additional file". No output shows this, and the supplied paper text has an empty "Additional files" section. I could not confirm it.

**Not established by the outputs**

5. **Finding 8, cells 21, 23, 34 and 37, and the fig1c notes, on "16 mice":** both Figure 1 files have a second full set of columns (`Arena2`, `Interaction 2` or `Interact2`, `approach 2` or `Approach2`; cell 3). `avoidance_fig1` reads only the first set, and neither the notebook nor the record mentions the second. It could be empty, a second arena with other mice, or another session. I missed this in round 1.

**Supported**
- All other numbers in the two "**Result:**" cells, the Summary, the README and the record's notes match the outputs.
- "Under a minute" is supported by the cell timestamps, about 20 s.

**My round-1 reasons** are stated faithfully, in my words or close condensations. Two small points:
- The cell numbers quoted in them (14, 17, 20 to 28) refer to the round-1 notebook and no longer match. A note should say so.
- `questions/bush-2022.yaml`, cited in the record, was not supplied, so I could not check it.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Figure 3 ratio file not examined | **Resolved** (cells 5, 6 and 22). It gives no phenotypes and no link to the BJB mice. |
| 2. fig4s1b depends on phenotypes | **Resolved as disclosure.** The reason for scoring it while blocking fig4c and fig4s1a is given and is acceptable. The dependence remains. |
| 3. README is an access limit | **Stated clearly, still open.** |
| 4. fig2b blocking reason | **Resolved.** |
| 5. Trial and animal labels not shown | **Resolved for labels** (cell 5). The second column set is a new gap. |
| 6. ZT 10 start | **Resolved** (cells 9 and 10, and the deviation). |
| 7. At least two mice per phenotype | **Resolved** (cell 31). |
| 8. Low recovery values | **Resolved as disclosure** (cells 36 and 37, finding 12). The cause is unknown. |
| 9. 24 h bout count and "both phenotypes" | **24 h count resolved** (cell 30: p = 0.25 and 0.12 under the two bout readings). The wording is left to a reader. |
| 10. Outcomes left in cell 0 | **Resolved.** |

**What remains that bears on a conclusion**
- `README_file.txt` could lift some of the 11 `other` blocks and could change fig4s1b.
- The second column set in the Figure 1 files should be printed or explained. It bears on finding 8 and the fig1c tallies. It does not change the blocked outcomes.
- It is unknown whether any of the seven BJB mice was among the four excluded.
- It is unknown whether Figure 2B counts 24 h or the light period. This decides the reason for the two fig2b blocks.

## 4. Critical findings

Two findings are rated `critical`. Both name a cell, and the tags match. Neither gives `versions` or `fixed_in`, so there is nothing to check there.

**Finding 1, duplicate recording (`finding-duplicate-recording`, cell 14)**
- **Shown: yes.** Scores are equal in all 8640 shared epochs. The broadband power of the three EEG leads and the EMG is equal within 0.01% in every epoch. The start stamps are the same, and the second file has 9000 rows, one hour more.
- Cell 11 finds no other such pair. The count of 11 different recordings follows from this.
- **Rating: `critical` is right.** One recording is deposited as two mice, and an analysis would count it twice.

**Finding 2, band names in SDF-19-01 (`finding-band-names`, cell 15)**
- **Shown: yes.** The same column shift appears in all three leads against SDF-19-02. "Gamma" holds 21.2% of NREM power, against 1.0 to 2.1% in the other eleven files.
- The comparison with the other mice is printed for EEG 1 only. For EEG 2 and 3, it is inferred that SDF-19-02 is the correctly named file.
- **Rating: `critical` is acceptable.** Data sit under the wrong label, and a delta analysis by column name would use the wrong band without an error. The effect is limited to one file, whose correctly named copy is SDF-19-02.

**Caveat for both:** `critical` requires that nothing in the files shows the problem. The README was not read, so this holds only for the 100 staged files. Both findings should say so.

I would not raise any other finding to `critical`.
