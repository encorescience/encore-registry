# Verifier report, round 2: Taswell et al. (2018) on DANDI:002098

Cell numbers count from 0 in the re-executed notebook. `docs/protocol.md` was again not among my materials. Where a judgement rests on it, I use the rule as quoted in the author's responses: when readings differ, adopt one and mark it as an assumption. `questions/taswell-2018.yaml` was not supplied either.

**Counts, from the claims file and the attempt record:**
- There are 53 claims and 53 outcomes, with the same ids.
- 31 are reproduced, 12 partially reproduced and 10 not reproduced; none is blocked.
- 13 are marked `assumed: true`.
- The README table, the Summary table (cell 202), the "**Result:" cells and the attempt record all agree.

## 1. Outcomes and assumptions

**I agree with all 53 outcomes.** Two of these are changes from round 1:
- **fig3-null-vs-minus1-learning, partially reproduced.** I had "reproduced, (b) only". Under one adopted reading, (a), controls have p=0.023 (cell 49), so partial is correct.
- **figs5-other-fits-unbiased, not reproduced.** I had "partially reproduced, (b) only". Under (a), CUE fails in 2v1 in every fit, and VALENCE fails in three other conditions (cell 94). Using (a) here and for fig6ab-cue-matches-behavior is consistent.

**Assumptions.** All 13 are stated.

| Claims | Assumption | Reasonable? |
|---|---|---|
| fig3-null-vs-minus1, fig4-loss-loss, fig5-loss-loss | Correlation on the animal's mean curve, (a) | Yes, because it is applied uniformly, but the evidence does not favour it. The printed t values are slightly closer to (b): median ratio 1.23 against 1.34 (cell 79). For 0 vs. -1 they nearly equal (b). The record says (a) was adopted after both results were seen. (a) also gives three claims the paper's pattern, against two for (b). |
| figs5-other-fits, fig6ab-cue-matches | Fitted probabilities (Eq. 2) | Yes. |
| fig6c-learning-rates-by-cue-and-task | Monkey by Cue and Monkey by Task random | Yes; the denominators 15 and 14 match. The stated assumption is incomplete, because the outcome also rests on the fit. Under (a), Task becomes significant without sessions at a bound (p=0.036) and with beta at most 2 (p=0.014), cell 134. The notes say this; the "Assumed" line does not. |
| fig6c-loss-cue-learning-rates | Fit settings | Yes. |
| inverse-temperature-by-task-not-group | Upper bound of 50 | This is the weakest. The value is arbitrary, 74 of 528 sessions sit on it, and a bound of 1000 gives "not reproduced" (cells 88, 137). It is disclosed properly. |
| fig7ab-aborts-by-condition-and-task, fig7cd-rt-by-condition-and-task | Monkey by Task and Monkey by Condition random | Yes. For aborts, the printed Task denominators (23 and 16) are not the 14 that (a) gives; only the Condition denominators match. |
| fig7ab-loss-loss-most-aborted, fig7cd-loss-loss-slowest | The six conditions of Fig. 7 | Yes. |
| figs3-familiar-loss-loss | Accuracy against chance | Yes, by the parallel with Figs. S1 and S2. |

**Where the claims file misreads the paper (reported, not corrected):**
- **Group error term.** The accuracy criteria say the printed degrees of freedom support reading (a). For Group they do not: the paper prints 9, 9, 70, 31, 20, 32 and 40, and (a) gives 5 or 4 (cell 20). This bears on fig4-group-effect, fig5-group-effect and figs2, figs3 and figs4-familiar-effects.
- **Fig. 7 measure.** The criterion of fig7-loss-loss-aborts-familiar-higher says "Fig. 7 plots a fraction". The bars match the share of a session's aborts: mean distance 0.0014, against 0.0416 for the fraction (cell 144).
- **Definition of an abort.** The criteria count trials "on which neither image was selected". The notebook counts every held trial without a completed choice. Only 2.3% of these are trials where no image was reached; on the rest an image was reached but not held (cell 146). The notebook's reading is defensible, since a selection needs a 500 ms hold. It is not recorded as a deviation on any abort claim and should be.

## 2. Sentences the numbers do not support

**Notebook and Summary**
1. **Cells 120, 126, 129, 132, 133 and 202 (twice):** "The rates are several times smaller than in Figure 6", and similar wording. Cell 134 shows gain-cue rates at 0.26 to 0.50 of the figure's, so two to four times smaller. Cell 135, the README and the notes correctly say "a quarter to a half".
2. **Cell 202:** the denominators for Group "(70, 31, 20, 32 and 40) are not explained by the terms it describes or by any other set tried." Cell 20 gives F(1,32) for the familiar blocks of task 3 without a random Monkey effect, and cell 21 says so. No single set explains them all.
3. **Cell 202:** "Two claims on aborted trials depend on this." Only fig7-loss-loss-aborts-familiar-higher changes outcome, under (b) (cell 155). For aborts by condition and task, both measures give "reproduced" under (b), and the share is undefined under (a) (cell 146). Finding 8 has the same overstatement.
4. **Cell 168:** "No conclusion on reaction times or aborted trials changes in reading (a)." The pairwise tests behind fig7ab-loss-loss-most-aborted and fig7cd-loss-loss-slowest were not repeated in cell 167.
5. **Cell 162:** "Within single tasks, reading (b), it does not hold in task 4 or in the novel blocks of task 2." This is true for definition (i) only. Under (ii), the VS group also fails in the familiar blocks of task 2 (p=0.112, cell 161). The notes repeat the sentence.
6. **Cell 86 and the notes:** "No other reading has any value within tolerance." Reading (a) averaged over animals in novel blocks also has three values within tolerance (cell 85). The sentence holds only for (b), (c) and all blocks together.

**Attempt record**

7. **Finding 7:** "down to 56% of trials in the expected order in Sparkles_TkN_20170301." The outputs give 0.566 (cell 4) and 0.57 (cell 7), so 57%.
8. **Response on fig6c-no-group-interactions:** the new section "repeats the group tests … The outcome is unchanged." Cell 134 prints neither Group by Cue over all four cues nor Group by Task for the new fits, so this is not shown.
9. **Responses on the fig6c and fig6d claims:** "with a lower bound on the inverse temperature" should read "a lower upper bound" (at most 5 and at most 2).
10. **Responses on the two loss-loss pairwise claims:** the size of the corrected error ("up to 0.002 … and 0.8 ms") and "no verdict changed" appear in no output. The corrected code does agree with plain paired means (gap 6.4e-14, cell 149). I missed this error in round 1.
11. **Notes on figs2, figs3 and figs4-familiar-effects:** they omit that the notebook prints "not reproduced" for reading (b) (cells 181, 190, 196). The outcome stands, because the criterion judges the interaction on (a).
12. **Repeated-image deviation:** it quotes task 1's 1.9% on claims about other tasks, including task 4, where no set is repeated (cell 10).

I found no unsupported sentence in the README. The remaining "**Result:" sentences and notes match the outputs.

**Round-1 reasons.** All 53 are recorded in my words. In eight, the reading qualifier from my outcome column was moved into the reason without changing the meaning. The two disagreements are recorded correctly.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 Group error term | Resolved in the notebook (cells 19–21) and disclosed. The criterion is unchanged and the paper's test is still not recovered. |
| B2 Fig. 7 measure | Resolved in the notebook (cell 144). The criterion question is open. |
| B3 Scale of learning rates | Resolved (cells 133–135), apart from the wording in item 1 above. |
| B4 Weak support for the gain-pair claim | Resolved (cells 82, 83). |
| B5 No single learning reading | Resolved (cells 78–80). |
| B6 Model-performance readings | Resolved (cells 103, 104). |
| B7 Null-cue choices, task 2 | Resolved; it is a question to the authors. |
| B8 Undefined tests scored as failures | Resolved (cells 146, 155). |
| B9 Parameter recovery | Resolved (cells 15, 16); the token floor is now simulated. |
| B10 Group df of 17–20 | Resolved (cells 134, 135) and recorded as a deviation. |
| B11 Data departures | Mostly resolved (cells 166–168). The pairwise tests were not repeated. |
| B12 Pairwise error term | Resolved as a variant (cells 149, 161). |
| Loader check | Resolved for one session (cell 5). |
| Unbalanced ANOVA | Checked against model comparisons and simulation (cell 15). Not compared with MATLAB, which is stated. |

**What remains that bears on a conclusion:**
- **Group error term.** It decides fig4-group-effect, fig5-group-effect and the three familiar-block claims. Testing Group on sessions gives the paper's significance in all five (cell 20), but does not support a statement about lesioned animals in general.
- **Fraction or share of aborts.** It decides fig7-loss-loss-aborts-familiar-higher under reading (b).
- **Level of the learning correlation.** It decides three claims. The task 2 learning results also depend on one animal, Sparkles (cell 167).
- **Model fit.** The fit is not the paper's. The learning-rate claims that fail are weak evidence against it, and the inverse-temperature outcome depends on the chosen bound.
- **Loss-loss slowest in VS.** With the Monkey by Condition error, none of five comparisons holds in novel blocks and one of five in familiar blocks, for the time to the saccade (cell 161). "Reproduced" follows the criterion but is weak evidence about animals.

## 4. Critical findings

**No finding is rated `critical`.** Findings 1 to 7 are `minor`. Findings 8 to 16 concern the paper and have no severity. None gives `versions` or `fixed_in`.

I would not raise any to `critical`:
- **Finding 7** (gaze leaves fixation after the marker, 50 of 528 sessions) comes closest, because signals on different clocks would be critical. The outputs do not establish a clock error, and the finding says the cause is unknown. `minor` is acceptable while that holds.
- **Findings 1 and 3** (unlabelled novel and familiar blocks, unmarked repeated image sets) can be worked out from the values, so `minor` is right.

The cells named by findings 1 to 7 show what they state, apart from the 56% in finding 7. Two paper findings name a cell that shows only part of the statement:
- **Finding 9** names the fig4-group-effect cell (58), but the other sets of random terms are in cell 20.
- **Finding 11** names the inverse-temperature cell (137), but the 123 sessions at a bound and the comparison with Fig. 6C are in cell 134.
