**Verifier report, round 2: doi:10.1371/journal.pone.0169551, ds000203 v00001**

Cell numbers are those of the round-2 notebook, counted from 0. I read the saved outputs. I did not download data or re-run anything.

## 1. Outcomes and assumptions

**I agree with all 30 stated outcomes** under the claims file's rule. The attempt record has 16 reproduced, 4 partially reproduced, 9 not reproduced and 1 blocked. I found no place where the claims file misreads the paper. Leaving O1 and O5 open is faithful to the text.

| Outcome | Claims |
|---|---|
| Reproduced (agree) | recall-scores, rt-false-memories-longer, imagery-subgroups, imagery-correlates-with-proneness, table1-pictures-over-words, table1-encoding-words-none, table1-false-memory-none-over-ww, encoding-hallucination-none, table3-recall-ww-none, table3-recall-false-none, table4-imagery-correct-none, recall-hallucination-none, recall-delusion-none, scores-not-associated-with-imagery, table5-imagery-slower-false-memories, table5-other-response-times |
| Partially reproduced (agree) | table1-encoding-pictures-loc, table1-encoding-words-over-pictures, table3-recall-pp-pw, table3-recall-pp-ww |
| Not reproduced (agree) | table1-words-over-pictures, table1-false-memory-over-pp, table2-imagery-correct-none, table2-imagery-wp-ww, table2-imagery-wp-pp, encoding-delusion-none, table4-imagery-pp-ww, table4-imagery-wp-ww, table4-imagery-wp-pp |
| Blocked, data missing (agree) | imagery-lower-than-norm |

**Assumptions.** The 13 outcomes marked `assumed: true` are the right ones, and each states what it rests on.

- **Impulse events (O1):** stated and reasonable, because the claims file sets it.
- **Sum as the auditory score (O5):** stated, and valid only because the claims file sets it. The record rightly says it is very probably not the paper's score.
- **Left-out runs:** stated. The choice is reasonable at encoding and weak at recall, and the record says so.
- **Shift of 4 s:** stated, but only partly reasonable where impulses decide.
  - The 4 s comes from fitting 3.5 s events, and the deciding model uses impulses.
  - For impulses, the encoding contrast fits better at −3 s than at −4 s in all 26 participants (p = 1e-07, cell 9).
  - The deciding combination is therefore not the best-fitting clock for its own model. See section 3.

## 2. Sentences the outputs do not support

The numbers in the "Result" cells match the printed outputs, apart from the points below. The same is true of the Summary, the README and the attempt record's notes.

**Bears on a conclusion**

1. **Cell 10:** "It was set in the first version of this attempt and is kept, as the images do not favour the other choice." This holds between the two models. It does not hold for the impulse model that decides, where cell 9 favours −3 s over −4 s in 26 of 26 participants.
2. **Cell 141 (Summary):** "With impulses at -2 s, three encoding claims that fail here would be reproduced…" This is true but incomplete. The Summary never gives the −3 s result, where impulses fit the encoding contrast best. In cell 32, eight outcomes differ between −4 and −3 s:

   | Claim | −4 s | −3 s |
   |---|---|---|
   | table1-pictures-over-words | reproduced | partial (3/4) |
   | table1-words-over-pictures | not reproduced | partial (1/2) |
   | table1-encoding-pictures-loc | partial | reproduced |
   | table1-encoding-words-over-pictures | partial | reproduced |
   | table2-imagery-correct-none | not reproduced | reproduced |
   | encoding-delusion-none | not reproduced | reproduced |
   | table3-recall-false-none | reproduced | not reproduced |
   | table4-imagery-wp-ww | not reproduced | partial (1/5) |

3. **table4-imagery-wp-ww (cell 116 and the note):** "With the sum or the verbal score no reading finds any." This is true at −4 s only. With the sum at −3 s, one of five regions is found (cell 32). Neither the result nor the note says so.
4. **Attempt record, first `about: paper` finding:** "Impulses and events of 3.5 s give different outcomes for most encoding findings of Table 1 and for table4-imagery-wp-ww."
   - With the deciding sum, table4-imagery-wp-ww is 0/5 under both durations (cell 114). The difference appears only with the non-verbal score.
   - The finding omits table2-imagery-correct-none and encoding-delusion-none, which do change with duration under the sum (cells 77 and 91).

**Wording**

5. **Cell 82 and its note:** "The regional means at the three printed peaks go in the paper's direction under every setting shown." The covariate-adjusted T values do, but not all the printed means. The left inferior occipital means with 3.5 s events are high −0.09 and low 0.00 (cell 81).
6. **Cells 86 and 120 and their notes** have the same problem.
   - Precuneus with impulses is high −0.33, low −0.23 (cell 85).
   - In table4-imagery-wp-pp, both peaks with impulses are lower in the high group (−0.13 against −0.00, and −0.06 against −0.05, cell 119).
   - "The mean contrast… is positive" should read "the adjusted group difference".
7. **Cell 141:** "the lateral occipital complex under every reading". This is true only under reading (a) of "bilateral". The right cluster has p = 0.209 with 3.5 s events (cell 58), so reading (b) fails.
8. **Cell 97 and its note:** "With 263 volumes kept in place of 262". The 265-volume runs keep 260 (cell 11), and those are 11 of the 24 recall runs used.
9. **The O6 deviation repeated in the record:** 3.5 s events fit "best at that shift, at encoding and at recall". At recall this holds for the response to all trials. The recall contrast peaks at −3 s (cell 6). Cell 10 says this and the deviation does not.
10. **recall-delusion-none, note:** it does not mention that the claim fails at −6 s (p = 0.011) or comes close at −5 s (p = 0.056) and with sub-02 and sub-24 left out (p = 0.05), all in cell 32.

The reader's answer on O5 is cited from a questions file I was not given, so I could not check it.

**My round-1 reasons** are stated faithfully in the attempt record, in my words or close condensations. The cell numbers in them are those of the round-1 notebook, and the record says so.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Auditory score | Resolved as reporting. The dependence opens the four affected results, `participants.json` is printed (cell 17), and all three scores are shown side by side. The outcomes still rest on a score that is probably wrong. |
| 2. Event duration | Resolved. The 3.5 s durations are printed (cell 16) and their limits explained (cell 19). |
| 3. Event shift | Partly resolved. The recall evidence is much stronger: all trials peak at −4 s in both the 265- and 267-volume runs, and 24 of 26 participants are higher than as given (cell 9). The volume-count explanation is withdrawn. The size of the shift remains open. |
| 4. Left-out runs | Resolved. All six recall pairs are run (cell 32), and the circularity at encoding is stated (cells 30 and 52). |
| 5. sub-13 | Resolved (cells 30 and 141). |
| 6. Atlas origin | Resolved (cell 19). |
| 7. LOC table | Resolved. The side and the reading are named (cells 58 and 60). |
| 8. Port differences | Resolved as disclosure (cells 92, 97 and 141). |
| Could not check: normalisation and mask coverage | Resolved. Known deformations are recovered to a median of 2.3–2.9 mm (cell 22). All 43 printed peaks lie inside the group masks (cell 27). |
| Could not check: median response times | Cannot be resolved, as no trial times are deposited. |

**What remains that bears on a conclusion**

- **Shift for the impulse model.** The Summary should say that −4 s is not the best fit for the deciding impulse model. It should also give the eight changes at −3 s. This needs no new analysis.
- **Auditory score.** Four outcomes depend on the sum. This is disclosed, and only the authors can settle it.
- **Event duration.** Several Table 1 outcomes, table2-imagery-correct-none and encoding-delusion-none depend on it. This is disclosed for each claim.
- **table3-recall-pp-pw** (p = 0.0495) ranges from 0/5 to 3/5 across small choices. This is well stated.

## 4. Critical findings

One finding is rated `critical`.

**Finding 1 (event times and images do not share a clock; output `finding-event-clock`, cell 6).**

- **Shown in the named cell:**
  - Encoding contrast: mean T 6.52 at −4 s against 3.32 as given.
  - Recall, all trials: 4.31 against 2.69.
  - Impulses: best shifts of −1 to −3 s.
- **Shown elsewhere, not in the named cell:**
  - "Higher in 26 of 26", "higher in 24 of 26" and the split by 265 and 267 volumes are in cell 9.
  - The volume counts are in cell 11.
  - The finding should also point to cell 9.
- **What is settled:** the files' times are too late. This is clear at encoding under both models and for all trials at recall with 3.5 s events. The size, 1 to 4 s, is not settled, and the finding says so.
- **Weakest evidence:** the recall contrast. With impulses it is 3.41 at best against 3.34 as given.
- **Rating:** I agree with `critical`. The signals are on different clocks and nothing in the files shows it. Taking the times as given gives wrong results: table1-pictures-over-words falls from 4/4 to 1/4, and both partial Table 3 results fall to none (cell 32).
- **Versions:** the finding gives no `versions` or `fixed_in`, and the dataset has one snapshot, so there is nothing to check.
