# Verifier report, round 2: robinson-2025-01

Cell numbers are zero-based indices in the current notebook. The claims file and the record both hold 49 claims, in the same order. The record gives 45 reproduced, 2 partially reproduced, 2 not reproduced, 15 `assumed` and 16 `seed_sensitive`. The README and the Summary (cell 179) match those counts, and their tables are identical.

## 1. Outcomes and assumptions

**I agree with all 49 outcomes.** For the 41 I agreed with in round 1, the printed outcomes still support them. The 8 I disputed are acceptable now that the adopted reading is stated:

| Claim | Recorded | Agree | Assumption |
|---|---|---|---|
| `fig5b-highest-correlations-contra-earlier` | reproduced | yes | Top 1%. Stated and reasonable: it is the Figure S11 definition, and the legend uses the plural. |
| `fig5c-contra-times-earlier` | reproduced | yes | Odd/even halves. Both readings hold at draw 0 (cell 88). |
| `fig5d-single-delay-asymmetry` | not reproduced | yes, given the rule | Same halves. No delay has BF>10 in any draw (cell 92). |
| `figs10-objects-only-asymmetry` | not reproduced | yes, given the rule | Same halves (cell 98). |
| `fig8b-ipsi-concept-more-reliable` | reproduced | yes, very weak | Same halves. Holds in 3 of 5 draws at BF>3 and 4 of 5 at BF>10 (cell 143). |
| `figs13-image-task-right-advantage` | reproduced | yes | Contralateral stimuli. Reasonable, but its support is misdescribed (section 2, item 5). |
| `fig8c-concept-unique-contra-only` | reproduced | yes, weak | Group mean RDM. With labels permuted there are 6 points, the first at 42 ms, before the 78 ms contralateral onset. With cells permuted there are 63 (cell 157). |
| `fig8c-common-share-larger-ipsi` | reproduced | yes | Group mean RDM. 0.308 against 0.172, and the order holds in all draws (cell 163). |

**The halves rule.** It is reasonable. The Methods say "odd or even sequences (i.e., using sixfold cross-validation...)", and cell 76 shows six folds only under reading (a) for single stimuli. The record says the rule was set after the results were seen. It turns two claims against the paper and four in its favor (`fig5c`, `fig8b-ipsi-reflects-behavior`, `fig8b-ipsi-tasks-similar`, `fig8b-ipsi-concept-more-reliable`). The notebook mentions only the first effect.

**Other assumptions.** These are stated and reasonable:
- a simple random word draw (`fig2a`, `table1-dual-peak-times`, `table1-onsets`);
- the pointwise rule for `fig2c-ipsi` and `figs12`, which the criteria prescribe.

**Claims file.** I again found no misreading of the paper that changes a test.

## 2. Sentences checked against the outputs

The notes in the record equal the "Result" conclusions word for word, so each correction below applies in both places.

**Wrong or overstated**

1. **README:** "It takes about 45 minutes". Cell 4 prints 3812 s, or 64 minutes, for the decoding pass alone. "About 24 GB" fits the listed files (23.5 GB).
2. **Cell 150:** "the concept task never has BF > 10 in favor of the left. All draws and both readings of the halves agree." Under the code's halves, cell 149 prints 12, 11, 2, 3 and 5 contralateral points with BF>10 in favor of the left. None forms a run of 10, so the outcome stands. It should say "no sustained run".
3. **Cell 164:** "The reverse order comes from noise." This is too strong. In draw 4, per participant with labels permuted, the order stays reversed after subtraction (0.054 against 0.065), as the same conclusion later says.
4. **Finding 6:** "the common share over all time points is not larger there unless the R2 expected from noise is subtracted". This is false for draws 1 to 3, where the unsubtracted per-participant share is already larger (0.103/0.072, 0.081/0.058, 0.056/0.047; cell 163). It holds for draw 0 only.
5. **Record, `figs13-image-task-right-advantage`, deviations:** "the Supplementary Text on Figure S13 states its image task result 'for contralateral stimuli'". That passage compares the two tasks, not the two hemispheres. The response to round 1 admits this, but the deviation does not.
6. **README, "Checks made on the data":** "the authors' preprocessed files match the raw recordings on every channel that was not interpolated". Only three stretches of 40 s were compared. "The current source density epochs match the authors' own" rests on four channels at two times (cell 4). The Summary states the first limit but not the second.
7. **Cell 57:** "ipsilateral onsets of 86 to 90 ms". Draw 1 also has 84 ms, and it breaks both parts of the rule (cell 56).

**The list of outcomes that "change with the random draw" is inconsistent (Summary, README, `seed_sensitive`)**

- Three claims are listed only because they change under a reading that was not adopted: `fig5b-single-more-reliable-than-dual`, `fig5b-highest-correlations-contra-earlier` and `fig8c-common-variance-both`.
- By that standard five more belong on it:
  - `fig5d-single-delay-asymmetry` (cell 92)
  - `figs10-objects-only-asymmetry` (cell 98)
  - `fig8b-ipsi-reflects-behavior` (cell 134)
  - `fig8b-ipsi-tasks-similar` (cell 140)
  - `fig8c-common-share-larger-ipsi` (cell 163)
- The count of 16 is therefore not supported by one rule. Either add these five or drop the three.

**Stale numbers, apparently from an earlier run**

| Conclusion cell | Text | Printed |
|---|---|---|
| 71 | 435 | 434 (cell 70) |
| 80 | 12371 | 12374 (cell 79) |
| 83 | 7611, 3681, 39442, 7921 | 7612, 3679, 39441, 7922 (cell 82) |
| 86 | 66.7% | 66.8% (cell 85) |
| 102 | 64.0% | 63.9% (cell 101) |
| 158 | 61 ipsilateral points | 62 (cell 157) |
| 161 | 352 | 351 (cell 160) |

None changes an outcome.

**Omissions worth a clause**
- `fig2b`, `fig3b` and `table1-onsets` are partial with the symmetric interval (cells 19, 44, 56).
- In `figs14`, draws 1 and 4 put the dual right-hemisphere ipsilateral onset before the contralateral one (77 against 80 ms, 71 against 80 ms; cell 176). The criterion does not use it.

I found no other unsupported sentence.

**My round-1 reasons.** All 49 are reproduced in my own words. "Fragile" was moved from my outcome column into the reason. The 8 disagreements are recorded as such.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Word-trial choice | Resolved. Distances from Table 1 are printed (cell 11), and the discrepancy is in the README, Summary and finding 4. |
| 2. Dependence on the draw | Mostly resolved. The four minority outcomes are named. The list's rule is inconsistent (section 2). |
| 3. Seed statement | Resolved (cells 0, 4, 151). |
| 4. Noise floor | Resolved by the subtracted variant (cell 163), apart from the two wordings in section 2, items 3 and 4. |
| 5. Rule for disagreeing halves | Resolved (cell 75, table in cell 76). |
| 6. CSD channel order | Resolved (cell 4: all orders agree, lowest correlation 0.99999969). |
| 7. Participant order | Resolved (cells 3, 176). |
| 8. Missing all-96 variants | Resolved (cells 37, 170, 173). |
| 9. Mislabelled check | Resolved (cell 126). |
| 10. Short raw-data check | Resolved. Three stretches were compared, and the kurtosis rule matches in 20 of 20 (cell 4). |

From round-1 section C, folds per half, searchlight neighbors and the quoted code lines are now printed. I still cannot check the quoted code against the repository, or Figures 5D and 8C against their images.

**What remains that bears on a conclusion**
- `fig5d` and `figs10` rest entirely on the halves rule. The code's halves with all 96 repeats give 13 to 15 and 17 to 39 ms (cell 92), close to the printed 14 to 38 ms. The record says so and asks the authors.
- `fig4-interference-after-150ms`, `table1-dual-peak-times` and `table1-onsets-contra-before-ipsi` are "reproduced" at draw 0 against most other draws. This is disclosed.
- The list of draw-dependent outcomes needs one consistent rule.
- The sentences in section 2, items 1 to 7, and the stale numbers need correcting. None changes an outcome.

## 4. Critical findings

**No finding is rated `critical`.** Findings 1 to 3 are rated `minor`. Findings 4 to 11 concern the paper and carry no severity. No finding gives `versions` or `fixed_in`. Nothing in the printed outputs suggests a finding that should be critical: the recordings have 20 distinct checksums, and the clocks, derivatives and CSD epochs agree (cells 3, 4).

I also checked the three rated findings, and `minor` is right for each:
- **Finding 1 (blank `istarget`):** shown in cell 7, with 203 to 224 blank rows per participant, matching the targets in the CSV files.
- **Finding 2 (`duration` of 100):** shown in cell 8 for all 20 participants.
- **Finding 3 (italic codes):** cell 9 shows the 12 `_it` names, the missing mention of italics and the bare condition description. It does not print the sidecar's `sequencenumber` entry, so the last part of the finding is not shown there. The mirrored pairs themselves are in cell 3. That the twin codes are the same stimulus comes from the paper, not the output.
