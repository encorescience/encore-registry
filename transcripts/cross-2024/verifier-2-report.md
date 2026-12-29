**Verifier report, round 2: Cross et al. (2024), OSF:byje6**

The counts come from the claims file and the attempt record. The claims file has 29 claims. The attempt record has 29 outcomes: 18 reproduced, 7 partially reproduced and 4 blocked (data_missing). Five outcomes are marked `assumed: true`.

### 1. Outcomes

I agree with all 29 stated outcomes. All five assumptions are stated, both in the record and in the conclusion cells. Remarks on each:

- **beh-togetherness-covariates (reproduced, assumed: year random).**
  - The assumption is reasonable: Supplementary Table 1a and the Rmd both treat year as random.
  - The outcome also depends on the p-value reading, and that is not part of the stated assumption. Under Kenward-Roger, age has p = 0.059 (cell 34). Of the claims file's three readings, two give p < 0.05: Satterthwaite 0.025 and Wald 0.019. It is not "three of four", because the residual-df reading is not one of the claims file's readings.
  - Cell 35 and the record say "the claims file's rule is p < 0.05 under any p-value reading". This criterion states no such rule; only beh-enjoyment-synchrony's does.
- **beh-years-similar (partially_reproduced, assumed: reading (a)).** Reasonable. The amended criterion now says "when they differ, both are shown", but it still gives no outcome for that case, so "partial" is the author's judgement. The deviation still says the question "is asked of a reader". It should record what the amended criterion now says.
- **fmri-enjoyment-togetherness-correlation (partially_reproduced, assumed: reading (a)).** Reasonable, and the assumption is load-bearing. Under reading (b), p = 0.066 (cell 51), so if "partially" also needed every reading, the outcome would be not reproduced. The record says this.
- **tom-enjoyment-left-tpj (reproduced, assumed: one Fig. 5 reading suffices).**
  - The assumption is stated, and I accept it as one possible reading.
  - Its stated basis is wrong. Both the deviation and cell 93 cite "the claims file's rule for readings is that one matching reading suffices", and the claims file has no general rule of that kind. fmri-enjoyment-togetherness-correlation, for example, requires every reading.
  - The correlation reading fails (p 0.45 to 0.59, cell 94). Under the other reading of the criterion the outcome would be partially reproduced.
- **tom-togetherness-left-tp (partially_reproduced, assumed: Rmd model without covariates).** Reasonable; Supplementary Table 9a prints that model. With age and dance the three-way term has p = 0.050 and no ToM ROI has p < 0.05 (cell 97), so the claim would be not reproduced. The record says this.

I found no place where the claims file misreads the paper. The quotes I spot-checked (left TP p = 0.047, "no major differences") match the text.

### 2. Sentences the outputs do not support

- **Record, fmri-enjoyment-gaze-trend notes:** "the gaze p falls below 0.05 in 6 of 20 subsets (smallest 0.035)". In cell 100, the enjoyment gaze p is below 0.05 in only 5 subsets: those without participants 9, 10, 11, 13 and 19 (0.040, 0.0498, 0.0499, 0.035, 0.048). The sixth N, the subset without participant 20, has gaze p = 0.065, so that subset fails on another term, and the output does not show which.
- **Cell 32:** "the smallest difference, asynchronous toward minus away, is 0.50 points, t = 4.64". Cell 31 prints t = 4.616. The record has 4.62, which is correct.
- **Cell 72:** "Satterthwaite p printed above, with about 20 df". Cell 71 prints df 17.0.
- **Record, beh-years-similar notes:** "both p < 1e-15" and "all p < 1e-8". Cell 40 prints these p-values only as 0.0000, so the stated bounds are not shown.
- **Cell 35 and record, beh-togetherness-covariates:** "three of the four readings give it". This counts the residual-df reading, which is not a claims-file reading; it should say two of the claims file's three (see section 1).
- **Cell 93 and the record deviation, tom-enjoyment-left-tpj:** "the claims file's rule for readings". No such rule exists (see section 1).

Everything else checks against the outputs: the remaining conclusion cells, the Summary (cell 104), the README table and text, the other outcome notes, and the findings' numbers in cells 12 to 15. That includes every leave-one-out count in cell 100 apart from the one above.

The verification block's per-claim `reason` fields reproduce my round-1 reasons faithfully, nearly verbatim, so they are in my own words. The `reviewed` text describes what I did correctly.

### 3. Round-1 points

**Resolved:**

- **B1:** Kenward-Roger post hoc tests give 0.0666 (cell 48) and reproduce Table 2b exactly (cell 54).
- **B2:** Kenward-Roger p-values are now computed in every table, and its df match the deposited emtrends output (cell 10). The residual-df reading is labelled as extra.
- **B3:** the leave-one-out fits are in cell 100.
- **B4:** the Fig. 5 post hoc is now run under all four model readings (cells 91, 94, 97).
- **B5:** the variants are labelled as not deciding the outcome (cells 51–52).
- **B6:** cell 8 prints the raw codes and Rmd lines 411–432, and the ToM main-effect signs match the paper. The mislabelled cell is therefore best read as a paper error. It is correctly filed as a paper_inconsistency, and it changes no outcome.
- **C:** the Kenward-Roger values, the 19-participant table and the Fig. 5 tables are all now present.

**Remaining that bear on a conclusion:**

- **B7, part not resolved.** The criteria of beh-years-similar (outcome when readings differ) and tom-enjoyment-left-tpj ("both Fig. 5 readings … slope or correlation") are still open. Those two outcomes rest on the author's choices.
- **New:** beh-togetherness-covariates fails under Kenward-Roger (p = 0.059), and the outcome rests on a p-reading rule that this criterion does not state.
- **C, Rmd lines:** I still cannot see the Rmd lines cited for `scale()`, ML/REML and `(1|year)` (94–96, 165–169, 334, 468, 626, 763 and others). Only the condition-coding lines are printed. The fit's match to the tables and to the deposited output supports them.

### 4. Critical findings

No finding in the attempt record is rated `critical`. I agree:

- `finding-no-images` (data_missing) is `major`, which is right: cell 15 shows no imaging files, and four claims are blocked.
- The other findings that carry a severity are `minor`, which is right: what they describe is evident from the files.
