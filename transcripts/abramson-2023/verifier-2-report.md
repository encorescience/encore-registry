## Verifier's report, round 2: Abramson et al. (2023), DRYAD:ngf1vhhxp

I read the notebook with its outputs, `treadmill.py`, the README, the claims file, the attempt record and the paper. I did not download the data or re-run the notebook. Cell indexes are those of the current notebook, counted from 0.

### 1. Outcomes and assumptions

The claims file has 16 claims, and the record has 16 outcomes in the same order: 10 reproduced, 3 partially reproduced, 3 not reproduced, none blocked. **I agree with all 16.**

| Claim | Stated outcome | Agree | Basis |
|---|---|---|---|
| fig1bc-session-types | partially | yes | 15 of 15 types hold, with 31 to 57 runs; 32 of 645 runs are too slow (cell 19) |
| cells-analysed | not | yes | 760 / 485 / 285 / 200; no reading is in tolerance (cell 22) |
| fig2-time-and-distance-cells | reproduced | yes | At least 41 time and 39 distance cells in every reading (cell 25) |
| fig3a-fixed-distance-majority | partially, assumed | yes | 171/285 = 60.0%, against a limit of 60.3% (cell 28) |
| fig3a-fixed-time-majority | reproduced | yes | 64.5%; 63.3 to 68.8% over the readings (cell 30) |
| fig3a-type-depends-on-session | reproduced | yes | χ² = 28.2; p at most 3.6e-4 in every reading (cell 33) |
| figs1-fit-metric | reproduced, assumed | yes | p = 4.1e-8, and 2.6e-9 without outliers; 4 readings are partial without outliers (cell 36) |
| figs1-pvalue-metric | reproduced | yes | p = 3.4e-7; all readings agree (cell 39) |
| figs1-peak-based | reproduced | yes | All metrics pass in all readings, with or without outliers (cell 42) |
| bin-size-robust | reproduced, assumed | yes | Holds at 50, 200 and 500 ms; 4 readings fail at 500 ms (cell 45) |
| figs2-per-animal-dependence | partially, assumed | yes | 4 of 4 testable animals pass; BK49 cannot be tested (cell 48) |
| figs2-bk41-no-dependence | reproduced, assumed | yes | p = 0.176; bca and bcb differ (cell 50) |
| figs3-max-firing-rate-similar | reproduced | yes | p = 0.313; at least 0.313 in every reading (cell 53) |
| figs3-average-firing-rate-similar | reproduced, assumed | yes | p = 0.111; abb and bbb differ (cell 55) |
| fig3b-roc-threshold | not, assumed | yes | Optimum at −0.02; the index at 0 is 86.4% of the maximum (cell 58) |
| fig3c-shuffle | not | yes | 48 of 48 combinations fail, under five seeds (cell 61) |

**Assumptions.** Seven outcomes carry `assumed: true`. They are exactly the claims whose outcome differs between readings in cell 65. Each states the adopted reading (acb) and the rule that chose it. The rule comes from the claims file and is reasonable. The authors' own 15-session counts pick the same reading (cell 22).

One formal point does not affect any outcome. The criterion of cells-analysed says the closest reading decides "for the claims of absence" as an assumption, even where readings agree. Read literally, figs3-max-firing-rate-similar would also be marked as assumed. Leaving it unmarked is defensible, because all 12 readings agree.

**Claims file against the paper.** I found no misreading. The contradictions it lists (Equations 3 and 4, the p-value labels, "p>>0.001", 678 against 679 cells, the 16 s "shortest run") are all in the paper's text.

### 2. Sentences against printed outputs

**"Result:" conclusions, Summary and README.** I found no sentence that the numbers contradict.

**Attempt record.** The numbers in the notes match the outputs. These statements are not fully supported by what is printed:

- **figs3-max-firing-rate-similar, deviation:** "the authors' published rates come from another smoothing and are higher." Cells 13 and 14 show that the rates differ. No output shows that they are higher.
- **Finding 3:** "The README names alltreadmill as the table of runs", and that the fifth column and `treadmill` are undescribed. The Summary (cell 66) says the same. Cell 9 shows the aborted rows, but no cell prints the dataset's README.
- **Finding 4:** "ResultsSummary.xls does not say how its counts were made." The count mismatches are shown (cell 10), but not this statement.
- **Finding 8** (columns 28 to 30 of `AnalyzePopulation.m`) names no cell. The 679 that follows from the columns as written is printed in cell 22. The column contents appear only in `treadmill.py`.
- **Finding 9** names `claim:figs1-fit-metric` (cell 36), which shows only the Equation 4 reversal. Equation 3 is shown in cell 28 and the p-value labels in cell 39.

**My round-1 reasons.** They are in my own words. Thirteen are verbatim. Those for figs2-per-animal-dependence, figs3-max-firing-rate-similar and fig3c-shuffle add shortened versions of my section B points, and the meaning is kept. The cell numbers quoted in them refer to the round-1 notebook, which had no conclusion cells, so most now point to the wrong cell. For example, "cell 21" is now cell 22, and "cells 46, 47" are now 61 and 62. A short note in the record would prevent confusion.

### 3. Round-1 points

| Point | Status |
|---|---|
| 1. Dependence on the reading | Resolved: table and margin in cell 65, stated in cells 29 and 66 |
| 2. Missing sessions kept apart from failures | Resolved: cells 23, 49 and 66 |
| 3. Wording of the shuffle failure | Resolved: cell 63 and the notes say the result fails under a true cut, and that this does not show session type has no effect |
| 4. Independence of cells | Resolved: p = 0.152 is stated in cells 34 and 66 |
| 5. Power of the firing-rate test | Resolved: cells 53, 54 and 56 |
| 6. BK26 and the reference proportion | Resolved: cell 49 |
| 7. FIT slopes in the port check | Resolved: the check exposed an error in the port's outlier rule. The corrected rule matches 594 of 594 cells, against 556 before (cell 13). It was inferred from the authors' table, which the helper says. No outcome changed |
| 8. Effect of invented onsets alone | Resolved: 66.7% to 56.2% with either start of the walk back (cell 15) |
| 9. Form of Equation 3 | Resolved: both forms make every cell a time cell (cell 28) |
| 10. Small unstated choices | Resolved: silent runs, centred bins and the seed are stated. Printed labels in cells 58, 61 and 62 still say "claim's seed", which is cosmetic |

The checks I asked for in section C were also added: the dropped cells by failed criterion (cell 22) and the ROC bootstrap (cell 58).

**What remains that bears on a conclusion:** nothing that needs a change. Two limits remain, and both are stated:
- Seven outcomes rest on the adopted reading. Only fig3a-fixed-distance-majority would change under the next closest one.
- The three missing BK49 sessions leave the 9/9 split and BK49's own test undecided.

### 4. Critical findings

**No finding is rated `critical`**, and I would not raise any to it. No finding gives `versions` or `fixed_in`.

The data checks show no hidden error of the critical kind:
- No spike train is deposited twice, and no two cells of a session share more than 8% of their spikes (cell 3).
- Session types match the settings stored in the files (cell 19).
- Spikes and tracking align best at a shift of 0 s in all 15 sessions (cell 5).

The four rated findings are rated correctly:
- **Finding 1, `major`:** three sessions are missing, which blocks the BK49 test and is evident to a user (cell 7).
- **Findings 2, 3 and 4, `minor`:** speeds, aborted runs and summary counts are visible in the values or easy to work around (cells 8, 9 and 10).

Findings 5 to 12 have no severity. They concern the paper, its code or questions to the authors, not the deposited data.
