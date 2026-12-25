**Round 2 verifier report: doi:10.7554/elife.72040, DRYAD:2z34tmpn0 v142139**

The claims file has 55 claims. The attempt record gives 23 reproduced, 10 partially_reproduced, 3 not_reproduced and 19 blocked. The Summary, README and record agree on these totals, and on the 16 outcomes marked `assumed` (10, 4 and 2). I worked from the printed outputs and re-ran nothing. Cell numbers count from 0, markdown cells included.

## 1. Outcomes and assumptions

**I agree with all 55 stated outcomes.** I found no misreading of the paper in the claims file that changes an outcome.

Two outcomes changed since round 1:

- **figs2-3d, not_reproduced: I now agree.** With the corrected KS test, the led group gives p = 0.117 once per cell and 0.084 once per epoch, and the leading group gives 0.066 (cell 59). This is fragile. Rate rule O4b (0.037), Z from all bins (0.022) and background Z (0.042) would each give a partial.
- **fig4c, partially_reproduced: I agree.** Distance holds (Dunn p < 0.0001) and Z' does not (Dunn p = 0.2175) (cell 77).

**Assumptions behind the outcomes marked `assumed: true`.** All are stated.

| Assumption | Claims | View |
|---|---|---|
| Exported Peak Z-score and Peak Position | Figure 1 counts, Figure 2F to 2H, supplements 3C to 3E, 4D, 4E to 4H | Reasonable. The deposit's Z-score sheet matches the exported value in 90 of 90 and 143 of 143 pairs, and Z over all bins in none (cell 17). |
| Lilliefors' correction of the KS test | figs2-3d, figs2-4d, fig4c | Reasonable. The Prism 8 guide says Prism uses the Dallal and Wilkinson approximation to Lilliefors' method. The printed fig4c p-value matches the test the uncorrected version picks. The record says so. |
| Rate rule O4a | fig2gh-nest-proximal, figs2-3c, figs2-4d, figs2-4eh | Reasonable. It follows the Results and the paper's program. |
| A cell counts once per group | fig2f, figs2-3d | Reasonable. The legend sentence describes panel 3A, so applying it elsewhere is an inference. |
| Cut-offs of 10 and 20 pixels | fig2d-place-cell-types | Reasonable, but it confirms the labels only. The record says so. |

**Assumptions stated but not marked "Assumption", although the outcome turns on them:**

- **figs2-3e:** the goodness-of-fit reading. Under the 2 x 2 reading no increase is significant, which would be not_reproduced.
- **figs2-3e and fig2gh-distal:** rate rule O4a (see section 3).
- **figs2-3d:** rate rule O4a. The notes do give the O4b result.

Four claims have "Assumption" deviations but no `assumed` flag: figs1i, fig2i, fig2j and figs2-4c. Their outcomes hold under the alternatives shown, so I see no error.

## 2. Sentences the outputs do not support

None of these changes an outcome.

1. **Cell 57, figs2-3c:** "The post-surge effect is not significant with ... any computed BA classes (0.097 to 0.93)." With classes from the sheets by O5a and reading O6b, p = 0.0471 (cell 52). The sentence and the record's note hold only for O6a.
2. **Cell 75, figs2-4eh:** "With rate rule O4c (8 and 7 pairs) the fall is not significant." With Z over all bins, the pre-surge Friedman p = 0.0339 (cell 74). The record limits its statement to the export's Z and is correct.
3. **Cell 96:** "Peak Z-scores are blank where several bins share the highest value." Cell 11 shows 61 tied correlograms with a value given (9, 15, 21 and 16). Cell 16 and finding 13 ("which is blank for ties") have the same fault. Finding 4's "blank only where" is correct.
4. **Record, finding 13:** "most results on Robot-paired cells depend on it", meaning the Z-score. Changing only the Z-score changes the outcome of figs2-3c, figs2-3d and figs2-3e. It leaves fig2f, both fig2gh claims, fig2i, fig2j, figs2-4ab, figs2-4c and figs2-4d as they are. The Summary's version, which adds the rate rule and the counting of cells, is acceptable.
5. **Cell 6:** "No cell is deposited twice." Cell 3 checks duplicates only for the simultaneous place cells, and compares histograms for BA cells. The two stimulation tables were not checked. The README's "cells deposited twice" needs the same limit.
6. **README:** "The problems they found are in the record." The record omits the one cell in each stimulation table that never exceeds 2 Hz (cell 4).
7. **README, blocked row:** the list of topics leaves out figs2-1c, the sustained Robot cell activity.

The other result sentences, Summary statements and record notes match the outputs.

**Round-1 reasons.** For the 36 tested claims the record gives my outcome and reason word for word. For the 19 blocked claims it states them faithfully from my list. The `agrees: false` entry for figs2-3d is correct for round 1. The fig4c entry correctly shows my round-1 outcome, reproduced, beside the author's change.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 Z-score source | Resolved. Evidence added, alternatives shown, and dependence stated. |
| B2 blank Peak Z-scores | Resolved. Blanks are flat or tied correlograms, and the counts with them are given (111 and 155). |
| B3 x-axis distance | Resolved. Stated in the notes, README, Summary and finding 3. |
| B4 place cell cut-offs | Resolved. The 18 pixel variant is shown (213, 22, 84). |
| B5 KS correction | Resolved. Applied throughout, with both choices printed. |
| B6 open readings | Resolved in the analysis. Two notes remain incomplete, below. |
| B7 population of 714 | Resolved. |
| B8 Peak Position | Resolved. It exposed the wrong bin in finding 17. |
| B9 10 s exclusion | Cannot be resolved from the deposit. Disclosed. |
| B10 selection statements | Resolved (cells 16, 23, 33, 75). |
| B11 small samples | Resolved. |
| Part C | README text, column headers, repeated columns and the 18 pixel test are now printed. Upstream steps remain uncheckable. |

**What remains that bears on a conclusion:**

- **figs2-3e:** the notes omit that under rate rules O4b and O4c neither all-pair increase is significant (p = 0.811 and 0.480; 0.866 and 0.289; cell 60). That would be not_reproduced. The main result rests partly on more pairs being eligible after the surge.
- **fig2gh-distal:** the notes omit that under O4b (0.084 and 0.340) and O4c neither epoch is significant (cell 52), which would also be not_reproduced.

**New in this round, no effect on an outcome:**

- **Cell 21, lower left panel:** the tallest peak, 2.01 Z at about -165 ms, comes from the wrong bin of finding 17. That pair entered the main selection when the exported Peak Position was adopted. The peak is higher than the real one within 100 ms (1.24 Z), and the figure has no note. The bin should be left out or the panel annotated.
- **Cell 32:** the same bin enters this pair's "all bins" Z-scores.

## 4. Critical findings

**No finding is rated `critical`.** The record has 18 findings: 4 major, 8 minor and 6 without a severity (paper inconsistencies and unavailable methods). None gives `versions` or `fixed_in`.

I would not raise any to critical. The two closest are:

- **Finding 2, mixed scales in the class sheets:** cell 8 shows 471, 287 and 16 cell-sessions, and 124 with a varying baseline. The rate sheet in the same workbook reveals the problem, so major is right.
- **Finding 5, Robot and nonRobot blocks:** cell 15 shows the stated counts. The conflict is visible against the class codes in the other workbook, so major is right.

Finding 17, the wrong bin, is shown in cell 13. The exported YMax and mean contradict the value, so minor is right.
