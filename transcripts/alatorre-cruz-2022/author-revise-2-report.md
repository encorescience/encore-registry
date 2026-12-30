## Round 2 revision of `alatorre-cruz-2022-01`

**Outcomes.** None changed, and I proposed no changes. The verifier agreed with all 28: 9 reproduced, 1 partially reproduced, 8 not reproduced and 10 blocked. It also agreed that finding 1 is `critical`.

The full re-run passed in 24 minutes with no errors, the entry's check gives 0 errors, and the text now follows the new numbers.

**Added to the notebook**
- **Later time zero:** both claims of absence are now tested at all 25 offsets, and every test that passes the correction is named.

| Claim of absence | Offsets where it fails, 58 children | Offsets where it fails, all 62 |
|---|---|---|
| Addition, no differences | 17 of 25 | 9 of 25 |
| Subtraction P150, no differences | 8 of 25 | 7 of 25 |

  Both outcomes stay as they are, because the paper says the averages were locked to the onset of the answer choices. The results, summary, README and notes now say that these two claims depend on that.
- **Regions:** every region is shown under every cleaning variant, in both conditions. The three parietal regions are positive in all of them.
- **Accuracy:** the distance of each mean from Table 3 is printed under both ways of scoring.

**Corrected**
- The centro-parietal statements are limited to the stated time zero.
- The accuracy text names the mean that fits answered trials badly.
- The paper's 0.29 is described as cut, not rounded.
- The BMI correlation is given by weight group, and I withdrew the statement that it comes from the one-operator version.
- Finding 1 names sub-06, and finding 8 is reworded to match the outputs.
- The README's running time is corrected.
- In the round 1 record, the cut quotation is restored, the unquoted problems are added, and a note says its cell numbers are from the first notebook.

**Numbers moved slightly.** Some values differ from the previous run in the second or third decimal; for example, the smallest low-skill source p went from 0.105 to 0.101. The numbers repeated exactly on this machine. The component analysis stopped after slightly different numbers of iterations than last time, but I did not find out why. The notebook says that values shift between machines.

**Not done**
- I added no question for a reader, because the verifier found no misreading in the claims file.
- The uneven task versions, the repair rule set on segment counts and the substitute head model remain as stated limitations.
- The paper's figures were not available for comparison.
- Nothing is committed. `tools/runner/chain.sh` was already modified when I started, and I did not touch it.
