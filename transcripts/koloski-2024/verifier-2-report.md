# Verifier report, round 2: Koloski et al. (2024), DANDI:000952

The claims file has 35 claims. The attempt record gives 18 reproduced, 8 partially reproduced, 5 not reproduced and 4 blocked, with 8 outcomes marked `assumed: true`. Cell indices count from 0 in the new notebook. I did not download data or rerun the notebook.

## 1. Outcomes and assumptions

**I agree with all 35 stated outcomes.** The three I disputed in round 1 (`fig2b-trial-type-effect`, `fig2b-gamma-generic-increase`, `fig5b-every-subject-positive`) now match mine.

All eight assumptions are stated.

| Claim | Assumption | Reasonable? |
|---|---|---|
| `fig2b-trial-type-effect` | Results' gamma bands | Yes. The paragraph that names the bands reports this test. |
| `fig2b-gamma-generic-increase` | Results' gamma bands | Yes. The quoted sentence is in the paragraph after the one that names them. |
| `fig2c-delay-by-trial-type` | Free trials only | Yes, but the notebook's own rule is not applied as written (see below). |
| `fig2c-lofc-crossover` | Bonferroni within a delay | Yes, the SPSS default. |
| `exponential-model-best` | No upper bound on k | Defensible, because the paper gives none. It lets the linear value fall to -371,864. The bound that prevents this gives the paper's order, so the outcome is weak evidence against the paper. The notes say this. |
| `fig4a-parameter-recovery` | Same | Same. |
| `fig4b-posterior-predictive` | Same | Yes. Also correctly marked seed-sensitive. |
| `fig5b-every-subject-positive` | Random slope | Yes. A common slope cannot test the claim. |

**The rule in cell 44 against `fig2c-delay-by-trial-type`.** The rule's order is the passage, then the Methods, then the code.
- The record says the paper "does not say whether they were left out". By the rule, the code would then decide.
- The code's trials are reading (b), with p = 0.0667 (cell 61). That would make the claim partially reproduced.
- Reading (a) can be supported at the Methods step, which defines trial type as "High or Low-Value Choice". The author should cite that, or state an exception to the rule.

**Claims file against the paper.** I found no misreading. My two round-1 notes stand: the `fig3a` criterion is narrower than its statement, and the two link criteria were written after the data were seen.

## 2. Sentences against the printed outputs

The "Result" conclusions match the record's notes, apart from sentences added to the notes. The numbers I checked match the outputs. These sentences are not supported, or are only partly supported:

1. **Record, response to `channel-site-link`:** "every power and connectivity result has a variant without R222 and R223. No outcome changes there." Both parts are wrong.
   - Cells 87, 115 and 121 have no such variant.
   - `fig2b-frequency-effect` has interaction p = 0.0481 without these rats (cell 52), which would be partially reproduced.
   - `fig2b-gamma-generic-increase` has both bands holding (cell 58), which would be reproduced.
2. **Summary (cell 126):** "Every power and connectivity result is also shown on the files' own clock." Cell 13 says "throughout". The file clock is absent for `fig5b-every-subject-positive` (cell 115) and `fig3b-network-hubs` (cell 87). The record's deviations for both claims repeat the statement.
3. **Record, deviations of `fig5b-every-subject-positive` and `fig5c-all-electrodes-but-alm`:** "The whole-epoch z-score and the code's chain are variants." Cell 115 shows neither. Cell 118 shows only the code's chain.
4. **Cell 113 and the notes:** "The slope is significant in all variants but those with equal numbers of trials." One of those four fits is significant (p = 0.018, cell 112), as the next sentence says.
5. **Cell 122 and the notes:** "with ten trials of each delay alone is lowest, by 0.8 and 1.0." This holds under REML only. Under ML the value model is lowest (545.8 against 546.7, and 229.9 against 230.1, cell 121).
6. **README:** "the paper's order and AIC values are found". Finding 16 says the same. The values are within the 10% tolerance only as means over rats and only for the sessions with LFP. With all sessions, none is within tolerance (cell 94). Cell 95 states the limit correctly.
7. **Cell 4:** "port 2 brings a reward after 0.53 s in every session". Cell 3 prints 0.537 s, as medians per delay and not per session.
8. **Finding 12:** the Methods "do not mention the difference" on forced trials. The Methods say more than that: on forced trials a reward came "after each response with a fixed delay of 500 ms". The measured 0.044 s (cell 27) contradicts the paper directly.
9. **Notes of `fig2b-trial-type-effect`:** "the outcome turns on them" (the gamma bands). With the Methods' bands, one of the two random-effect readings still passes (p = 0.0416, cell 50). The outcome turns on the bands and the random part together.
10. **Not shown in any output:**
    - The p = 0.055 from "an earlier version of this attempt's clock check" (`fig2c-delay-by-trial-type`), which the record marks as not run here.
    - The searches of GitHub, DANDI and Zenodo in the notes of the blocked claims.

**Omission in cell 82.** With 10 trials or more and without the 2 s sessions, one pair is positive and none negative (cell 81). Under the criterion that variant would be partially reproduced. The sentence "No variant finds three positive pairs without a negative one" is true but hides this.

**My round-1 reasons.** They are in my own words, condensed, and the agree or disagree flags are right. Three points need attention:
- The cell numbers are those of the first notebook, and the record does not say so.
- Two results are left out: the delay effect on the file clock (p = 0.241, problem 7) and the vanished 0.5 s beta difference with the whole-epoch z-score (problem 5). Both are in the author's notes.
- Problem 9 lost its session counts (209 and 142 against 148 and 124).

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Bound on linear k | Resolved. Run on true counts, for both session sets and both choice rules (cell 94). |
| 2. Recovery with k ≤ 1 | Resolved (cell 97). |
| 3. Rule for disagreeing readings | Mostly resolved. The rule is stated (cell 44), but see section 1 for the trials. |
| 4. Export script's choice rule | Resolved. No outcome changes. |
| 5. Trial numbers and the z-score | Resolved, and well handled (cells 123 to 125, finding 20). |
| 6. R222 and R223 | Partly resolved. Variants were added, but the response misstates them (section 2, item 1). |
| 7. Clock validation | Partly resolved. See below. |
| 8. Four delays taken from the date | Resolved (cells 5 and 6). |
| 9. Session sample | Disclosed. It cannot be resolved from the files. |
| 10. wPLI with trial reading (b) | Resolved (cells 78 and 81). |
| 11. "Time" read as session | Resolved. Without a session effect F = 21.87, near the paper's 22.52 (cell 61). |
| 12. Type II sums of squares | Resolved (cell 126). |

**What remains that bears on a conclusion**
- **`fig2c-delay-by-trial-type`:** p = 0.0488, and the outcome depends on free trials being the right reading.
- **`exponential-model-best`, `fig4a-parameter-recovery` and `fig4b-posterior-predictive`:** all three depend on a bound only the paper's authors can supply.
- **The beta results at 0.5 s and the slope on value:** the outcomes follow the paper's method. With equal trial numbers the 0.5 s difference is 0.21 to 0.38 (p ≥ 0.39), and the slope is about a third as large (cell 124). The README and Summary say so.
- **The clock:** the new check does not confirm 47 of 142 recordings, which cell 12 states. Cell 12 does not mention that seven "steady" recordings lie more than 2 SD below the false clocks, down to -22.2 (cell 11). The variant limited to tracked recordings does not remove these seven. It changes one outcome, `fig2b-gamma-generic-increase`, which the notes report.

## 4. Critical findings

One finding is rated `critical`: **number 1, the LFP and event clocks.**

**Do the outputs show it?** Yes, but only partly in the cell it names. `finding-lfp-clock` is the tag of cell 16.

| Statement | Where shown |
|---|---|
| 48 of 157 recordings have a length that is not a multiple of 300 | Cell 16 |
| Events run more than 5 s past the LFP in 35 of the 48 | Cell 16 |
| Shift of 126 s in sub-125_ses-20201027 | Cell 16 |
| Shifts of 9 to 1418 s in 18 recordings | Cell 17 only |
| 13 more with no clock established | Cell 17 only |

Cell 17 has a different tag, `finding-lfp-clock-list`. The finding should name it too.

**Is `critical` right?** Yes. The signals are on different clocks, and an analysis that uses the stored start time and rate reads the wrong samples without an error. Two qualifications should be added:
- "Nothing in the files shows it" is slightly strong. In 35 recordings the events outlast the LFP, which a careful user could notice. That does not show where samples were lost.
- The independent check in cell 11 does not confirm 3 of the 18 shifts: sub-140_ses-20200928, sub-161_ses-20201008 and sub-222_ses-20201202. "18 recordings" is the tracker's count, and 15 are confirmed.

**Versions.** The finding gives no `versions` or `fixed_in`, and the notebook read one version, so there is nothing to compare.

No other finding needs to be `critical`. The two sessions of another task (number 3) and the frozen signal (number 8) are evident from the event codes and the values, so `major` is right for both.
