Cell numbers are 0-indexed in the current `.ipynb`. They have shifted since round 1: round-1 cells 22, 25, 27 and 31–37 are now 24, 28, 31, 36, 38, 40, 42, 44, 46 and 48.

## 1. Outcomes and assumptions

I agree with all 14 stated outcomes: 6 reproduced, 3 partially reproduced, 1 not reproduced and 4 blocked. I found no place where the claims file misreads the paper.

| Claim | Agree | Basis |
|---|---|---|
| fig2a-exp1-accuracy, fig2a-exp1-rt, fig2b-exp2-accuracy, fig2b-exp2-rt | yes, blocked | No behavioral file in the archive (cell 15) |
| fig3-alignment-decodable | yes, reproduced | 148.9 ms (T1) and 149.9 ms (T2) (cell 24) |
| fig4a-category-above-chance | yes, partially reproduced | T1 557.9 and 189.9 ms; curve 112.9 and 114.9 ms (cell 28) |
| fig4a-object-above-chance | yes, partially reproduced | T1 76.9 and 85.9 ms (cell 31) |
| fig4a-category-time-course | yes, reproduced | Holds under (a) and (b) (cell 36) |
| fig4a-object-time-course | yes, reproduced | Holds under (a) with T2, and under (b) (cell 38) |
| fig4c-category-no-alignment-effect | yes, reproduced | No qualifying run with 24 folds (cell 40) |
| fig4c-object-no-sustained-effect | yes, not reproduced | 13-sample run at 99–111 ms (cell 42) |
| fig4c-object-brief-misaligned-advantage | yes, reproduced | Both windows hold under every reading (cell 44) |
| objects-decoded-before-illusion | yes, reproduced | 72/63 ms (T1) and 72/61 ms (T2) (cell 46) |
| object-category-peak-after-illusion | yes, partially reproduced | Category only (cell 48) |

**Assumptions (`assumed: true`, five claims).** Each is stated in the record and is reasonable.
- **Time courses (two claims):** the measures are the claims file's own, and the record says so.
- **fig4c (two claims):** the rule of BF ≥ 3 for 9 samples comes from the authors' notebook (cell 11). For the object claim the rule decides the outcome, and this is stated.
- **objects-decoded-before-illusion:** the outcome rests on taking onsets from the Bayes factors, and this is stated.

**One point on flagging.** fig3-alignment-decodable is not marked `assumed`, though it depends on two choices the paper does not state: pooling and smoothing. Both are disclosed under `deviations`. The fig4c claims also take their rule from the authors' code and are marked. The author should apply one policy or say why these differ.

## 2. Sentences checked against the outputs

The numbers in the Result conclusions, Summary, README and notes match the outputs, except as follows.

**Not supported, or overstated**
1. **Cell 26:** "Accuracy is low (at most 0.506), as is the evidence in single samples (largest Bayes factor 86.5)." A Bayes factor of 86.5 is not low evidence. The accuracy part is right. The runs above 6 are short (150–171 and 199–209 ms, cell 24), which may be what was meant.
2. **Cell 49, Summary:** "`time_stimon` and `time_stimoff` are on the stimulus computer's clock". Cell 18 shows only that `time_stimon` differs from `onset` by a nearly constant amount per participant. It does not identify the clock and prints nothing for `time_stimoff`. The finding's wording, "consistent with that of the stimulus computer", is better.
3. **README:** "partial against full images can be decoded after onset, and not before, in every participant". Cell 6 tests the pre-stimulus period only at group level. Per participant, it shows that values after onset exceed the largest value before.
4. **README:** "It takes about 24 minutes". Cell 1 prints 17.0 min, and the execution timestamps span about 20 min.
5. **Attempt record, fig4a-object-above-chance:** "so the result agrees with the paper's computation". This holds for the 12-fold variant (84 and 85 ms against 83 and 85). The main aligned onset is 77 ms. Cell 32 has the same wording.

**Incomplete**

6. **Cell 49, Summary:** without smoothing, fig3 "has no run on the Bayes factors". Under the criterion that means *not reproduced*. The Summary, cell 26 and the record's notes should say so, as they do for the other variants.
7. **Cell 29 and the record, fig4a-category-above-chance:** no reading puts either onset in tolerance, which is true. The claims file's narrower-band variant does put the aligned onset in tolerance, at 105.9 ms (misaligned 113.9; cell 28). This is not mentioned. The outcome stays partial.

**Cannot be checked from my materials**
- The reader's answer on the 9-sample limit (cell 43, README, record). The questions file was not supplied.
- The contents of the OSF project and GitHub repository (blocked notes). The claims file says the same.

**Round-1 reasons.** They are in my words, condensed, with no change of meaning. There are two small defects:
- They cite the old cell numbers, which now point to other cells. A note or the mapping above would fix this.
- In objects-decoded-before-illusion, "With the sample SD it is 138.9 ms" has lost its subject, the alignment curve onset.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. "Sustained" is a matter of definition | Resolved (cells 42, 43; README) |
| 2. 12 folds change the category claim | Resolved (cells 40, 41; Summary; README) |
| 3. Partial-only alignment | Resolved, and carried into cells 46 and 48 |
| 4. Curve standard error | Resolved; category and object onsets do not move with n − 1 |
| 5. Early and pre-stimulus runs | Resolved (cell 32) |
| 6. Smaller sample | Disclosed; cannot be fixed |
| 7. Object-name check | Resolved; 30 codes, one name each, biological split confirmed (cell 4) |
| 8. Noisy channels | Disclosed; kept as in the paper |
| Agreement with MNE and scikit-learn | Resolved for three participants (cell 8) |
| Authors' code not shown | Mostly resolved (cell 11); see below |

**What remains that bears on a conclusion**
- **fig3 without smoothing:** the outcome would be not reproduced, and this is not stated (item 6 above).
- **Folds for alignment decoding:** cell 11 prints two `groups` lines inside `run_control_decoding`: line 260 (`blocksequencenumber`) and line 267 (`sequencenumber`). It does not show which one applies to alignment. The record and claims file say it is the sequences. Printing the surrounding branch would settle it. The main outcome follows the Methods' 24 folds either way.
- **Inherent limits:** 27 participants rather than 29, no stated threshold or duration in the paper, and published figures not compared.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it.

- **Closest candidate, finding 5 (`time_stimon`, minor):** it concerns a different clock, but the correct `onset` column sits in the same table and exposes the mismatch. Cell 3 shows that all 119,623 events used fall on triggers. I agree with `minor`.
- **Finding 2 (sub-12 cut short, major):** the header and file size disagree, so it is detectable. Cell 14 shows what it states. `major` is acceptable, though no outcome changes without sub-12.

Three non-critical findings state details that their named cells do not print:
- **Finding 1:** that the dataset README mentions two behavioral experiments (cell 15).
- **Finding 5:** anything about `time_stimoff` (cell 18).
- **Finding 6:** that `participants.json` describes `sex` (cell 19 shows only that `gender` is undescribed).
