# Verifier report, round 2: broadway-2018-01

Cell indices are 0-based positions in the re-executed notebook. My round-1 numbers referred to the stripped copy.

I did not re-run the notebook or download the data. I recomputed the K means, the three Ospan correlations with KΔ and KΔDD, and the within-group t tests from the per-person table in cell 19. They match cells 31, 79, 82, 85 and 91.

## 1. Outcomes and assumptions

**I agree with all 33 outcomes.** The attempt record has 24 reproduced, 3 partially reproduced, 6 not reproduced and 0 blocked, for the same 33 claims in the same order as the claims file.

- **Partially reproduced:** dprime-same-results, fig3c-ospan-kdeltadd, table3-ospan-kdeltadd-subsample.
- **Not reproduced:** fig2b-group-tests-not-significant, fig3a-ospan-kdelta-placebo, fig4-partial-correlations, fa-in-subsample, fig5a-fa-in-cabergoline-kdeltadd, fig5ab-correlations-differ.
- **Reproduced:** all the others.

**Assumptions.** Twelve outcomes have `assumed: true`. Each assumption is stated and reasonable.

| Assumption | Claims | Judgement |
|---|---|---|
| Drug order of `Placebo_Sessions.mat` | table1, fig4-ospan-k3, table2-other-cells, kdelta-drug-effect, fig2b-crossover, fig3b, fig3ab, fig3c, table3-subsample, both table4 claims | Reasonable for testing the paper's own analysis. The record says the true direction is unresolved. |
| Raw Ospan | omnibus-ancova, kdelta-drug-effect | Set by the criterion. The z-scored result is shown. |
| Reading (a) decides when readings differ | table2-other-cells | Now stated as the attempt's own rule (cells 18, 65, 128). |

The unflagged outcomes are correctly unflagged. Their criteria give the same outcome under either drug order (cell 129).

**fig2b-group-tests-not-significant is the most fragile outcome.** It is right under the criterion, but two things are not said:
- With high as 68 or more, reading (a) gives "reproduced" (cell 129, smallest p .051). The notes give the p-values but not that the outcome would flip.
- From cell 19, under reading (a), leaving out any one of 8 of the 13 high-span people takes p = .035 above .05 (for example sub-007, t(11) = 1.99). I did not check readings (b) and (c) this way.

**Claims file.** I found no misreading of the paper.
- Every quoted passage is in the paper's text.
- The amended M4 is sound. It uses only the printed group sizes, and cell 55 shows that only "above 68" gives 13 and 12.
- The readings of O1 still omit the task code's score, which also has a denominator of 25.

## 2. Sentences checked against the outputs

The "**Result:" conclusions and the README table match the outputs. These sentences are wrong, overstated or incomplete:

1. **Attempt record, fig3a notes. This is an error.**
   - Quote: "With the order of participants.tsv r is -.490 and also significant. The claim would then be reproduced."
   - Cells 82 and 129 show it is *not* reproduced with that order. The second sentence belongs after the one on the task code's score.
2. **Attempt record, finding 6.**
   - Quote: "The paper's two non-significant results … depend on one person, sub-009".
   - For the correlation this is too strong. Cell 19 prints "p < .05 in 3 of 25" for the task score, and my recomputation gives sub-009, sub-010 and sub-013.
   - sub-009 has the largest effect but is not the only such person. For the high-span t test, sub-009 is the only one.
   - The fig3a response ("the paper's p of .080 depends on sub-009") has the same problem.
3. **Missing condition on the FA-in match.** The printed values need sub-008's open error to be placed on a distractor. Otherwise N = 21 and the rates are .167 and .147 (cell 98). Cells 99 and 102 say this. These do not:
   - finding 5: "are matched by the other 12 negative probes";
   - the fa-in-no-drug-effect notes: "give .171 (.032), .154 (.027) … N = 20, the printed values";
   - the README and the Summary.
4. **Cell 7.**
   - Quote: "accuracy would otherwise be far below chance in every condition".
   - Cell 6 prints only the overall value (.117). The per-condition statement is plausible from the positive K values but is not printed.
5. **Cell 6 and finding 2.**
   - Quote: "WM.m sends 201 for a correct answer and 200 for an error".
   - In the printed excerpt both trigger lines are commented out (`% lptwrite(888, 201)`). The mapping is still well supported by the 88.3% share, but the text should say the lines are commented out.
6. **Cell 129, column "task code score".** For the FA-in claims this column also switches to the probes *not* on a distractor. "reproduced" for fig5a and fig5ab there is not the effect of the score alone. The table needs a note.

**My round-1 reasons.** They are stated faithfully, close to my wording, with the right outcomes. There are two omissions:
- I marked dprime-same-results, table2-ospan-other-cells, kdelta-drug-effect, fig3c, table3-subsample and both table4 claims as dependent on the drug order. Their `reason` fields leave this out, though the notes or responses cover it.
- The fa-in-subsample response says an excerpt was printed "as asked", but the reason does not record that request.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Drug order | Resolved as far as the files allow. The README sentence, the raw NSF column and the contents of the other files are printed (cells 14, 15). The direction is called unresolved throughout. |
| 2. Score for unanswered trials | Resolved. The four affected claims are named in the results, Summary and README. |
| 3. FA-in probes | Resolved. The match is called inferred. The sub-008 condition is missing in places (section 2, item 3). |
| 4. Rule for disagreeing readings | Resolved. |
| 5. sub-008 | Resolved. Both placements are shown. |
| 6. 22 people, not 20 | Resolved. |
| 7. fig2a p > .319 | Resolved. |
| 8. Claims file | O1 list and fig4-partial grading unchanged. No outcome is wrong because of it. |
| Per-person values, raw trigger excerpt | Resolved (cells 19, 8). |

**What remains that bears on a conclusion:**
- The true drug order. Only the authors can settle it.
- The false sentence in the fig3a notes, which must be corrected.
- The fragility of fig2b-group-tests-not-significant, which should be stated. The text reports that the paper's null result depends on one person, but not that its own p = .035 is as sensitive.

No outcome needs to change.

## 4. Findings rated `critical`

**Finding 1 (drug order, `finding-drug-labels`, cell 14): shown, and `critical` is right.**
- Cell 14 shows:
  - `participants.tsv` agrees with `NSF_Metadata.xlsx` in 27 of 27 people and with `Placebo_Sessions.mat` in 0 of 27;
  - Table 1 is exchanged between the drugs under the other order;
  - the README sentence, and no difference in blood pressure, heart rate or symptoms.
- Parts of the statement are shown elsewhere:
  - the guess of the drug (p = .136) and the raw NSF column are in cell 15, which has no tag;
  - the reversal of the main result is in cells 73 and 91.
- That the NSF file has no legend is stated in cell 16, not printed.
- Versions: cell 4 shows that 1.0.0 and 1.1.0 differ only in `CHANGES` and `dataset_description.json`, so the problem is in both. No `fixed_in` is given.
- Rating: at least one file is wrong for every person, and a user who opens only one gets no sign of it. Which file is wrong is unknown, and the finding says so.

**Finding 2 (response labels, `finding-response-labels`, cell 6): shown, but `critical` is too high. I rate it `major`.**
- Cell 6 shows all 938 S200 codes labelled "Correct", all 7,089 S201 codes labelled "Inorrect", and accuracy of .117 with the labels as given.
- Versions: both, by cell 4. No `fixed_in` is given.
- Rating: the files do show the problem. Accuracy of 11.7% against a chance level of 50% is evident at once, and the task code gives the mapping. An analysis using the labels would be inverted, but the user would notice. Since swapping the labels fixes it, `minor` could also be defended.

No other finding is rated `critical`.
