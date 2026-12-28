**Round 2 verification: Stevenson et al. (2020), Figshare 11841708 v1**

"Cell" is the 0-based index in the current notebook. The claims file has 38 claims. The attempt record has 29 reproduced, 3 not reproduced and 6 blocked. I recomputed nothing from the workbook.

## 1. Outcomes and assumptions

**I agree with all 38 outcomes.** Each follows its criterion on the printed outputs.

- **Not reproduced (3)**
  - `table2-hunger-fullness-thirst-change-same`: Day effect on fullness, p = 0.0197 (type III) and 0.0205 (type II), cell 37.
  - `mood-arousal-no-group-differences`: alertness Day x Group, p = 0.047, cell 44. This is weak evidence against the paper, as the record says.
  - `ws-group-day8-equivalent-decline`: falls of 27.54 and 18.9, p = 0.0042, cell 83.
- **Blocked (6):** `anthropometrics-stable-across-days`, `compliance-with-intervention`, `prebreakfast-lower-ratings-ws`, `prebreakfast-no-group-interactions`, `table3-hvlt-scores` and `memory-and-craving-questionnaires-same`. The header (cell 3) and the column search (cell 6) confirm that the data are absent. The supplement supplied with the paper has the MD5 that cell 1 prints for the Figshare file, so it adds nothing.
- **Reproduced (29):** all the remaining claims. The added sensitivity runs (cells 87, 120 and 121) are correctly treated as variants that decide no outcome.

**Assumptions.** No outcome is marked `assumed: true`, and none needs to be. Two readings of the columns are stated as deviations, and both are reasonable:
- The order of the two mood ratings cannot change p (cell 44).
- The diary values are taken as two-day means. This cannot be checked from the deposit.

**Claims file.** I found no misreading of the paper that affects a test.

## 2. Sentences against the outputs

I checked the "Result" conclusions, Summary, README and notes. The outcomes agree across all of them. The notes match the notebook conclusions except for cross-references to a section. The exceptions below change no outcome.

1. **"none of which changes an outcome here"** (cell 125 and finding 15). This is not supported for the last question, which asks what test was used for mood and for fullness. Those two outcomes are "not reproduced" under the tests the criteria chose. A different test by the authors could change either one. The phrase should exclude that question.
2. **"Most of the rise for wanting against liking comes from extrapolation"** (cell 88 and the notes; cell 125 has "rests mostly on extrapolation").
   - Cell 87 shows that most of the rise disappears when the group difference is taken out of the covariate (d 0.482 to 0.490, against 0.570 to 0.696).
   - It also shows limited overlap between the groups. That makes extrapolation a fair interpretation, but it is not a printed result.
   - Better wording: "comes from adjusting for the group difference in energy, which relies on extrapolation".
   - The author's response drops the limit to wanting against liking. The three-rating effect was not decomposed.
3. **"as the energy values do not give the paper's numbers"** (cell 49, finding 7, cell 125). This is true but incomplete.
   - The WS-diet means for the other diary measures also differ from Table 2: saturated fat 9.44 against 9.6, sugar 24.59 against 25.0 (cell 48), protein 23.44 against 23.3, fat 23.01 against 23.3, carbohydrate 53.55 against 53.4 (cell 51).
   - Sugar has p = 0.0042, against 0.003 printed.
   - Cell 52 mentions no mismatch.
4. **"Table 1 and Table 2 of the paper settle the directions and the gender codes"** (finding 2, cell 125). Neither table contains wanting or liking, and cell 7 does not print them. Their direction rests on the `prepos` names, the Method and the positive means in cell 55. The gender codes are shown in cell 3, not in the cell the finding names.
5. **"Leaving out 30 participants at random has the same effect in 44 to 64% of draws"** (README; similar in cell 125 and finding 8). Cell 121 gives this rate for each result separately. The sentence can be read as all three results failing together, which was not computed. Add "each".
6. **"No effect on liking (smallest p = 0.592)"** (cell 41). This is the type III value. Type II gives 0.587 (cell 40).
7. **"It takes about a minute"** (README). No output shows the run time.

**Round-1 reasons in the record.** All 38 are given faithfully, in my words or close to them, with the relevant problems attached. They cite cell numbers of the round-1 notebook, which no longer match (old cell 30 is now 37, old 64 is now 86). The `reviewed` field says which notebook was reviewed, but a note that the numbering changed would help.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Fullness wording | Resolved (cells 37 and 38) |
| 2. Mood fragility, readings not independent | Resolved (cells 44 and 45) |
| 3. Energy covariate | Resolved by cell 87, apart from the wording in 2.2 |
| 4. Count of 22 instead of 26 | Resolved (cell 123) |
| 5. Broken cell reference | Resolved; the tag exists on cell 6 |
| 6. MD5 statement | Resolved; labelled as checked outside the notebook, and I confirm the match |
| 7. Diary mismatch | Resolved for energy, only partly for the other measures (2.3) |
| 8. Subject 7 search | Resolved (finding 9) |
| 9. Inclusion criteria | Resolved (cells 120 to 122) |
| 10. Order of mood ratings | Resolved (cell 44 and the deviation) |
| 11. Two claims without a criterion | Unchanged in the claims file; no effect, as both are blocked |

**What remains that bears on a conclusion.** Nothing remains that would change an outcome. Three points affect how conclusions are described:
- The diary reservation should cover all the WS-diet means, not only energy.
- "Extrapolation" should be worded as an interpretation.
- The two "not reproduced" results for fullness and mood depend on tests the paper does not fully specify, so finding 15 should not say the answer changes nothing.

The new sensitivity result is fairly reported. Three main results lose significance without the 30 participants (p = 0.183, 0.117 and 0.075). Random omissions often do the same, and the Day 8 group difference and the correlations hold.

## 4. Critical findings

**No finding is rated `critical`.** The record has 15 findings: 1 `major`, 7 `minor` and 7 with no severity (about the paper or its methods). None gives `versions` or `fixed_in`.

I would not raise any of them to `critical`:
- **Finding 1 (missing measures), `major`:** right, since it blocks six claims and a user would notice.
- **Finding 3 (Day 8 thirst label), `minor`:** right, since the column's position and means reveal it (cell 8).
- **Findings 4 to 6 (subjects 80, 69 and 78), `minor`:** right, since the values themselves show the problem (cells 9 to 11).
- **Finding 7 (diary energy), `minor`:** right, since direction and significance hold and the outputs do not show which source is wrong (cell 12).
- **Finding 8 (inclusion criteria), `minor`:** acceptable, since the values show it (cell 13). Its effect on the main results is shown in cells 120 and 121, which the finding does not name.
