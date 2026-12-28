# Verifier report, round 2: howard-2022-01

I read the notebook, helper, claims file, record and README. I also recomputed the group tests of Figures 3 and 4A/4B from the per-recording table in cell 110, and they match the printed results. I did not re-run the notebook or open the paper's repository. Cell numbers are 0-based indices in the round-2 notebook.

## 1. Outcomes and assumptions

The claims file and the record both hold 29 claims: 23 reproduced, 3 partially reproduced and 3 not reproduced. **I agree with all 29 outcomes.**

| Claims | Basis |
|---|---|
| metadata-table-link | Cell 11: 132/132 matched, age and sex 121/121, solution 132/132, drift 125/132 |
| human-cells-subjects (partial) | Cell 25: 118 files, 114 cells, 35 ids (17 M, 18 F), 30 people |
| **mouse-cells-subjects (partial)** | **I change my round-1 view and now agree.** Cells 11 and 17 show the table's subject is blank for all 11 mice. Five mice therefore rests only on five recording days. |
| total-recordings, table1, fig1, age | Cells 31, 34, 37, 40 |
| morphologies | Cell 43: reading b gives 7 of 7 |
| qc-baseline-drift (partial) | Cell 46: 2 of 132 |
| stimulus-durations (not reproduced) | Cell 49: 109 of 132, 82.6% |
| fig2 (not reproduced) | Cell 52: 1 of 3 |
| fig4c | Cell 55: steps 8.3 to 9.1% apart, 71.3 against 41.3 mV |
| fig3a, 3c, 3e, 3b, 3f, 3d | Cells 58, 61, 64, 67, 70, 73 |
| fig4a, 4b | Cells 77, 80 |
| fig5a, 5c, 5b, 5d | Cells 83, 86, 89, 92 |
| epileptogenic-tissue-by-lobe (not reproduced) | Cell 95: 0 of 15 labelled |
| fig6, four claims | Cells 98, 101, 104, 107 |

**Assumptions**
- Only human-cells-subjects has `assumed: true`. The assumption, counting by patient id, is stated and reasonable, since the paper counted that way.
- **The same assumption decides two other outcomes that are not flagged:**
  - **table1:** counted by people, the aCSF subjects are 18, not 19 (cell 34), so the outcome would be partial.
  - **fig1:** merging the five pairs, all temporal, reduces its 33 temporal subjects to 28, so the outcome would also be partial. The notebook does not print this count.
  - Both should carry `assumed: true`. Fig1's notes should give the people count.

I found no misreading of the paper in the claims file.

## 2. Sentences against the printed outputs

The numbers in the Result cells agree with the outputs, apart from small rounding differences. These statements are not supported, or say too much:

1. **Cell 111, Summary:** "for some 2018 and 2019 recordings the authors' own values differ by a few samples, which changes the third digit of some results."
   - No output shows this, and the record says the authors' table of times is not in their repository.
   - The only printed comparison gives a largest difference of 0.000 ms on 81 recordings (cell 5). It should be removed or worded as a guess.
2. **Cell 22:** "cell numbers that continue", given as evidence for merging ids. Cell 16 prints only repeated numbers, not a sequence.
3. **Cell 22 and finding 2:** the paper's code "gives both sets of files one patient number". Cell 15 lists only 15 of the 23 files under dated ids (2 of 3, 4 of 9, 5 of 6, 2 of 2, 2 of 3). The rest are joined through the shared id.
4. **Cell 26:** four second recordings "which leaves 114 cells". Only 90 of 121 human files have a typed cell number (cell 16), so 114 is an upper bound. The outcome is unchanged unless many more repeats exist.
5. **Cell 12:** the seven drift mismatches come from "noisy measured current". The ids are all from 2018, but no output shows the noise or its effect on onset.
6. **Cells 6 and 50, README:** the lab's table is offered as support for the sampling rates. By the notebook's own account it was read from the same ABF files, so it confirms the conversion but is not independent evidence of the true rate.
7. **Finding 8:** "recorded with pClamp 10". No output shows the pClamp version.
8. **Cell 68:** "t(11.3) = -1.33, p = 0.21, as printed". The paper prints 1.32; only p matches. **Cell 59:** "p = 9.3e-05, as printed"; the paper has 9.37e-05.
9. **README:**
   - The outcome table groups the nine Figure 3 and 4 claims as "Reproduced" with no caveat. It should say that 3B depends on the four mis-scaled mice, that 3A compares different current floors, and that 4A is confounded with layer and year.
   - The remark about later IPFX versions has no supporting output.

**Printed but not discussed**
- **Cell 21:** the archive's summary for 000293 gives 201 subjects, while the record says the archive's ids give 121. The 121 distinct ids are correct (cell 3), but the 201 needs a comment.
- **Cell 16:** 19320022 is L23 with blockers. 19320024, the same cell 3.4 minutes later with an identical comment, is L3C in aCSF. The layers cannot both be right, and going from blockers to aCSF that quickly makes one solution label doubtful. This touches Table 1 and the group comparisons.

**My round-1 reasons in the record:** they are in my words, condensed but faithful, and all 29 outcomes are given correctly. Two things to fix:
- The stimulus-durations entry leaves out that only 3 of the 23 files had a clear mains peak, and that halved rates would make the claim reproduced. The record's notes do state the second point.
- The cell numbers quoted are from the round-1 notebook, and the record should say so.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Sampling rates | Largely resolved. The new check can detect a halved rate if the interference has odd harmonics. See below. |
| 2. Unit of subject and cell | Resolved for human-cells-subjects. The missing flags on table1 and fig1 remain. |
| 3. Fig3b and mis-scaled mice | Resolved in the notebook and record, not in the README table |
| 4. 2018 voltage scale | Resolved for voltage (cell 19). The baseline check is partly circular, as cell 22 admits. The current scale cannot be checked. |
| 5. Fig4a confounds | Resolved (cell 78) |
| 6. Fig3a floors | Resolved (cell 59) |
| 7. Baseline interval | Resolved |
| 8. Reconstructions | Resolved (cells 43, 44) |
| 9. 18129009 | Resolved; it was also run with the cell kept |
| 10. Link thresholds | Resolved |
| 11. `code_window` | Resolved |
| Number of mice, label values, code excerpts, per-cell values | Resolved |

**On point 1:** interference with only even harmonics (120 Hz ripple) could still imitate the stored rate, and several files have weak peaks. Cell 110 adds support. In X2016.02.25, L23 spike widths are 1.8 and 1.9 ms in the 10 kHz files and 2.1 to 2.8 ms in the 16.7 kHz files. Doubling the 10 kHz rate would halve the first two. I consider the stored rates likely correct.

**What remains that bears on a conclusion**
- The `assumed` flags for table1 and fig1.
- Fig3b meets its criterion only while the four mis-scaled mice are kept, as stored or corrected. This is stated.
- Fig4a rests on a current gain set by eye, and is confounded with layer and year. This is stated.
- The contradictory labels of 19320022 and 19320024, which are not stated.

## 4. Critical findings

Two findings are rated `critical`. Neither gives `versions` or `fixed_in`.

**Finding 2, five patients under two ids each. `critical` is right.**
- The named output, `finding-one-patient-two-ids` (cell 15), shows the five pairs, the shared days, one surgery on each day, and 36 ids against 31 people.
- It also shows the conflicts: 29 F against 39 M, and 57 against 55. The details of X2019.01.28 match patient 1906.
- The merge is an inference, as the notebook says. The finding should say so too, and should correct the wording in item 3 of section 2.

**Finding 3, four cells deposited twice under different patient ids. `critical` is right.**
- The named output, `finding-one-cell-two-subjects` (cell 16), shows the four pairs, gaps of 2.0 to 4.8 minutes, and three identical comments.
- The pair 19128003 and 19128006 is the weakest, as its typed resting potentials differ (-62 and -65.4 mV).
- "Nothing marks the second file as the same cell" is too strong, because the typed cell number in the comment does. "No field marks it; only the typed comment does" would be accurate.
- The finding should add the conflicting layer and solution of 19320022 and 19320024.

**Finding 4, mouse voltage scale:** `major` is right and should not be raised. Spikes peaking at +113 to +163 mV make the error visible (cell 18), and it changes a main comparison.

I would not raise any other finding to `critical`.
