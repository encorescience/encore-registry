# Verifier report, round 2: Reinke et al. (2026) on ds007172 1.0.0

Cell numbers are 0-based positions in the notebook. I did not download the dataset or re-run the notebook. I did three things with the printed outputs:
- I compared every conclusion, README row and record entry with them by script and by reading.
- I recomputed 52 of the 56 tested criteria from the sides printed in cell 26: main outcome, all 16 readings, five seeds, the ±60 variant, and the sample without sub-084. All 52 agree with the notebook.
- I could not recompute `fig3-*` and `table1-*` (four claims), because the two-group handedness labels are not printed.

## 1. Outcomes and assumptions

**I agree with all 58 outcomes.** The attempt record has 36 reproduced (link claim included), 16 partially reproduced, 5 not reproduced and 1 blocked. Without the link claim, 35 of the 56 tested claims are reproduced.

- **Undetermined outcomes.** For eight paper claims and the link claim, I agree only that this is what the first seed gives. Most seeds give something else, and the record says so.
- **Seed flags.** `seed_sensitive` is set on exactly the claims whose seeds disagree.

**Assumptions.** `assumed: true` is set on all 56 tested paper claims. Each one states these assumptions, and I find them reasonable:

| Assumption | Why it is reasonable |
|---|---|
| Only the automatic part of the component and peak selection is run | The manual part is not described |
| Cross-validated rejection is the main rule | It departs from the cited wording, which is stated; it is nearest to the authors' amplitudes (cell 27) |
| Extreme samples, all epochs, emotional faces pooled | These are the first readings in the claims file, and also the nearest in cell 27 |
| ±60 counted as right/left | Only this gives the six printed group sizes; it matches the authors' label for 98 of 98 (cell 7) |

- **Link claim.** It has no `assumed: true`, although its match rests on the same automatic preprocessing. Its deviation says so. I would set the flag.
- **Claims file.** I found no misreading of the paper. The revised [H] is consistent with the printed group sizes. The file still leaves out that peaks were detected semi-automatically.

## 2. Sentences the outputs do not support

**Contradicted by the outputs**

1. **Cell 19:** "With the literal wording, 20 participants would fail the paper's rule". Cell 17 prints 21. The same error is in:
   - cell 132, "it leaves 20 participants at or below 100 epochs";
   - the record's note for `fig7-females-eight-patterns-difference`.
2. **Cell 183 (`supa-p1-pattern-distribution`):** "ranges 35.7 to 38.8, **21.4** to 24.5, … **2.0** to 6.1". Cell 182 prints 22.4 to 24.5 and 3.1 to 6.1.
3. **Cell 189 (`supa-p1-males-all-right`), and its note:** "under the 16 readings it is not reproduced under 12, partially reproduced under 4". Cell 188 prints not reproduced under all 16.
4. **Cell 192 (`supb-p2p-words-no-lateralization`), and its note:** "under the 16 readings it is partially reproduced under 12, reproduced under 4". Cell 191 prints 8 and 8.
5. **Cell 129 (`table3-females-pattern-difference`), its note, and the response to me:** "so the disagreement comes from the random parts of the preprocessing".
   - Cell 128 gives RPRRP for joint seeds but RPPRP for preprocessing seeds alone, so the third seed's outcome depends on the simulation.
   - In my recomputation, the classes of seeds 2 and 3 each flip between reproduced and partial with the simulation seed. The 2rFS/rTFS p lies near 0.05.
   - This is the only one of the 52 claims where that happens.

Items 1 to 4 look like text kept from another run. None changes an outcome.

**Not shown by any output**

6. **"It no longer depends on the seed"** (cells 54, 135, 144, 147, 156, 198, 201) and **"It now depends on the seed"** (cell 162), with their notes. The first run's seeds are not printed.
7. **Cell 35, the link note and the methods finding:** the loss of the N1 in sub-015 is put down to component removal alone. The comparison function `without_ica` also skips epoch rejection, so the two effects are not separated. Component removal is the likely cause, but this should be stated.
8. **Cell 25:** "from which every criterion can be recomputed". This is false for the four two-group claims, whose labels are not printed. The link claim cannot be recomputed either.
9. **Cell 1, "Processor":** the two-processor comparison is "not run here", as the text itself says.

**Too strong**

10. **Cell 208:** "those who switch have almost no asymmetry".
    - This holds for the medians (0.03, 0.13 and 0.18 uV, cell 22) but not for everyone.
    - In cell 24, sub-029 (faces) is -0.48 uV in the authors' data, and sub-071 (emotions) is -0.60 here against 0.33.
11. **Cell 208:** "moving one or two participants changes a share by 5 to 10 points". In groups of 10 to 22, one or two people are 4.5 to 20 points.
12. **Cells 15 and 208:** "The deposited recordings hold almost no power above 40 Hz" and "the recordings are already band-passed". Only one recording was checked (cell 14). The finding itself is worded correctly.

**Typo:** cell 38 says "without sub-084" twice.

**What is supported**
- **Entry README:** every table row, count and claim list matches cell 209. I found no unsupported number.
- **Summary (cell 208):** its table and counts also match.
- **Measured values:** all values in the record match the outputs.

**My round-1 reasons.** They are stated faithfully. Each opens with my table text, except `task-compliance`, which uses my archive check. The numbered problems are shortened without changing their sense. One ambiguity: the record says I reviewed "the first executed notebook", but my round-1 values already used the paper's group sizes, so that was not the "first run" with ±60 mixed.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Seed dependence | Resolved. The eight claims are called undetermined; the cause given for `table3-females` is wrong (item 5). |
| 2. Dependence on the main reading | Resolved. All 11 conclusions say so. |
| 3. Rejection rule | Resolved, apart from the count of 20 against 21. |
| 4. "Not reproduced" is not evidence against the paper | Resolved in all five conclusions, the summary and the README. |
| 5. sub-084 | Resolved. It does affect conclusions: three outcomes change without this participant, and all three say so. |
| 6. sub-099 | Resolved. It keeps 102 to 153 epochs (cell 18), so the epoch rule does not explain the exclusion. It rests on the authors' table, as stated. |
| 7. High event codes | Resolved (cell 9). |
| 8. Link claim | Resolved. It is called narrow and undetermined; see item 7 on sub-015. |
| 9. Words peaks at window edges | Resolved (cells 30 and 31, and the three Supplement B conclusions). |
| 10. Loose tolerance | Disclosed; the rule is unchanged. |
| 11. Semi-automatic peaks | Stated as an assumption; still missing from the claims file. |

**What remains that bears on a conclusion**
- Correct items 1 to 5, and support or remove item 6.
- The eight undetermined claims are still counted in the 35/16/5 total. Read that total only with the "How firm" paragraph.
- The emotional faces of sub-060 differ from the authors' by 4.66 uV, unexplained. This bears on the link claim only as a mismatch of amplitudes; sex and hand agree.
- I could not check the statement that the 95% limit was written before the result, because it rests on a transcript I do not have. `docs/protocol.md` was not supplied either.

## 4. Findings rated critical

There is one: **finding 1, swapped sex labels of codes 113/213 and 123/223.**

- **Does the named cell show it?** Yes. `finding-swapped-codes` is cell 10. It prints:
  - the README's four labels;
  - 35.0% female faces by those labels;
  - a target response of 3.98 uV for code 13, against 4.30 to 4.75 for the other female codes;
  - 0.53 uV for code 23, against 0.32 to 0.92 for the male codes;
  - 33 participants.
- **What the cell does not show.** It prints 20% only as the paper's figure. The finding also credits "the README's design" with 20%, and no output shows that. Print that README line or drop the phrase.
- **Is `critical` right?** Yes. The labels look valid, no file marks them as wrong, and an analysis of targets or face sex that trusts them comes out wrong. If the README does state 20% targets, a careful user could notice the conflict by counting codes, but that does not make it evident. Analyses that ignore face sex are not affected.
- **Versions.** The finding gives no `versions` or `fixed_in`, so there is nothing to check.
