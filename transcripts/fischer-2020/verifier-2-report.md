# Verifier report, round 2: fischer-2020-01

I read the notebook outputs, `rsc.py`, the README, the claims file, the attempt record and the paper text. I re-ran nothing. By my count, the claims file has 55 claims. The record has 2 reproduced, 2 partially reproduced, 1 not reproduced and 50 blocked. No code cell has an error output.

## 1. Outcomes

| Claim | Stated outcome | Agree? | Reason |
|---|---|---|---|
| learning-cohort-task-score | partially_reproduced, `assumed: true` | Yes | (a) gives 44.45 and misses by 0.16 cm. (b) gives 45.96 and passes. The deposited plots' definition gives 51.95 (cell 23). All expert scores are above zero. |
| fig6b-neurons-gain-tuning | reproduced | Yes | 24 neurons gain tuning, and 4 short and 5 long responses are larger (cell 28). The criterion asks only that both kinds occur. |
| fig6cd-naive-code-degraded | reproduced | Yes | The expert diagonal is 0.86 and 0.82, against 0.33 and 0.29 under (a) and 0.49 and 0.53 under (b) (cell 32). The caveat is serious and is stated. |
| fig6f-naive-higher-error | partially_reproduced | Yes | Both tests hold and no row has all four means in tolerance (cell 37). |
| imaging-stable | not_reproduced | Yes | 4 of 6 slopes are within 0.01 (cell 41). |
| 50 other claims | blocked: data_missing | Yes | Cell 12 lists all 44 files. None is from another mouse or an open-loop session. |

**The one assumption (`assumed: true`).** It is stated and reasonable, with two points for the registry:
- The record itself says the protocol lets a number count as reproduced when it matches one of the criterion's readings, and (b) matches. The stricter outcome is therefore a judgement. I support it, because the result changes with the definition.
- The evidence against (b) is limited. It comes from summary plots of two *naive* sessions that show no task score. Cell 25 says the plots show no score. The record says "two naive sessions" but not that they show no score.

The plots' printed values were read by eye (cell 25). No output shows them, so I could not check them. The recomputed values in cell 24 do agree with the quoted ones.

**Assumption not marked as such.** Taking the earlier session as naive underlies all of the Figure 6 outcomes and the task score. It is listed as a deviation and well supported (cells 3 and 4).

**Claims file.** I found no misreading that changes an outcome. The 0.01 brightness limit is the claims file's own reading of a figure, and the conclusion says so.

## 2. Text against outputs

I checked the five Result conclusions, the Summary, the README and the record's notes. The numbers match the outputs except for these points.

**Not supported, or overstated**

1. **README:** "naive and expert ROIs matched by id, with equal sizes". Cell 7 shows exactly equal sizes for only 84.0% to 91.8% of pairs, and sizes within 5% for 93.4% to 97.8%. Write "mostly equal sizes".
2. **Cell 35:** "Reading (a) stays far below the expert halves in all of these controls". With the naive session's neurons *and* equal trials, (a) is 0.39 and 0.40 against 0.51 and 0.58 (cell 32). It is lower, but not "far below".
3. **Cell 39:** "Trial number accounts for much of the difference"; the same wording is in cell 46 and the record.
   - On long trials in the base, the gap falls from 9.96 to 6.81 cm, so trial number accounts for about a third.
   - On short trials it accounts for about half (4.94 to 2.26 cm).
   - Only with trials averaged first does the difference lose significance. The text should give these sizes.
4. **Cell 39:** the Figure 6E correlation "is no lower in naive sessions at equal trial numbers (medians 0.66 against 0.67 short…)". The quoted 0.66 is lower than 0.67. Write "about the same on short trials".
5. **Cell 30:** "under which no neuron is active", and finding 6: "with the whole trace none has". Cells 20 and 28 print zero *engaged* neurons under activity (b), not zero active ones. The statement is likely true but is not printed.
6. **README:** "It takes about four minutes". Cell 44 prints 4.7 min.

**Omissions that matter**

7. **Cell 39 and the fig6f notes:** averaging within trials first is said to put both short-trial means within tolerance. Cell 37 shows this only for the claim's own seed. Each of the four other seeds fails one of the two:
   - seed + 1000: naive 6.33
   - seed + 2000: expert 2.50
   - seed + 3000: naive 5.84
   - seed + 4000: naive 6.07

   The match therefore depends on the seed as well as the averaging order.
8. **README:** it lists "reward positions … against the paper" as a check made, but not that the expert sessions failed it. Their zones end near 360 and 440 cm (cell 14).
9. **Cell 30:** the counts of larger responses are not scaled to the number of neurons engaged in both sets. As shares (cell 29), they are about 39% with training against 51% and 42% without. The conclusion stands.

**My round-1 reasons in the record.** They are in my own words. The fig6b and task-score reasons add condensed text from my problems 3 and 2, which is faithful. `agrees: false` for the task score is consistent with the response, which says the outcome was then "reproduced".

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Trial number confounded with training | Resolved. Controls, 100-draw spreads and by-mouse results were added. Wording: see items 2 and 3 above. |
| 2. Reading of "first lick" | Resolved. All definitions are reported. |
| 3. No chance level for gains | Resolved (cell 29). |
| 4. Clock drift | Resolved. Cell 6 is corrected and a lag-removed variant was run. |
| 5. Activity rule | Resolved. It is explained and the variant is shown throughout. |
| 6. Activity reading (b) | Resolved. It is named in the three conclusions it affects. |
| 7. Bin averaging | Resolved. The base now follows the Methods. |
| 8. Recording depth | Resolved (cells 12 and 13). |
| 9. End of maps for fig6cd | Resolved (cell 32). |
| 10. Scaling (b) | Resolved. The share of low peaks is printed. |
| 11. Expert reward zones | Resolved in the notebook (cell 15) and the findings. Missing from the README. |
| 12. Bins as samples, 3 mice | Resolved (cells 36 and 38, and the record). |
| 13. Neurons chosen in the expert session | Resolved. The naive-chosen variant was added. |

**What remains that bears on a conclusion**
- **fig6f:** the seed dependence of the short-trial match, and the size of the trial-number effect on long trials (items 7 and 3). Neither changes the outcome.
- **fig6cd:** choosing neurons in the naive session favours the naive session, just as the paper's design favours the expert one. The reversal at equal trials therefore leaves the comparison undecided. It does not show that the naive code is as good. Cell 35's "do not show" is acceptable, but this symmetry should be stated.
- **Task score:** which lick the authors used is open. Only they can answer.
- **imaging-stable:** the outcome rests on the assumption that the panel uses raw brightness per imaging frame. This is stated.

## 4. Critical findings

**No finding is rated `critical`.** None gives `versions` or `fixed_in`.

I looked for a finding that should be critical:
- **Finding 9 (clock offset)** is the only candidate, since it concerns signals on different clocks. Cell 18 shows the stated offsets. I agree with `minor`. The offset is at most 0.35 s, and the deposited `.sig` files and time stamps reveal it. The outcomes do not change with it removed. That last statement is shown in cells 28, 32 and 37, not in the cell the finding names.
- **Finding 3 (expert reward zones)** is shown by cell 14. `minor` is right, because the reward positions make it evident.
- **Finding 5 (pupil)** is shown by cell 17, except that no output shows the contents of `aligned_eyedata.mat`, where the finding says the expert trace is. `minor` is right.
- **Duplicates and mislabelled sessions:** cell 7 shows no duplicated behaviour, and matched ROIs that agree in size and brightness. Nothing suggests data filed under the wrong mouse or session.

The `major` ratings of findings 1 (missing recordings) and 2 (no description) are right.
