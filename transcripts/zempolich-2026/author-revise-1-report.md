I've finished the round-1 revision. The full re-run with `python tools/entry.py all entries/zempolich-2026` passed: behavior took 24 s, neurons 31 min and population 21 min. Every conclusion and record note was checked against the new numbers, and `entry.py check` reports 0 errors. Nothing was committed or pushed.

**Totals for the 59 claims:** 26 reproduced, 10 partially reproduced, 10 not reproduced and 13 blocked.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig1h` | partial | reproduced (assumption) | Samples are now mouse by trial position, which the legend supports better. With mice as samples it fails. |
| `ed2d` | partial | reproduced (assumption) | Same as `fig1h`. |
| `fig2b` | reproduced | partial | With the correct 12 mice, the drop against the block after is not significant (p = 0.063). |
| `ed4ef` | partial | reproduced | With the correct groups, p = 0.0011 (VGAT(+)) and 0.031 (controls). |
| `fig2l` | partial | not reproduced | 499 neurons against 414, and the criterion has no partial outcome. |
| `ed13` | partial | not reproduced | Every reading falls below the limit, and the criterion has no partial outcome. |
| `fig3e` | partial | reproduced (assumption, seed-sensitive) | See below. |

**One disagreement remains, on `fig3e`.** The verifier gave "not reproduced", based on windows of unequal length, and asked for a test with equal windows. That test gives 173 and 171 neurons against the paper's 158 ± 15.8. The match is fragile: one of the five seeds falls just outside the tolerance, and the count depends on where the windows sit.

## Corrected or added
- **Genotypes:** the verifier was right that I had dropped the (+)/(-) suffix. The groups are now 12 and 9 mice for auditory cortex and 4 and 4 for M2. My earlier critical finding 3 (wrong labels) was false. I replaced it with a minor one, that the suffix is unexplained, and the numbering is unchanged.
- **Assumption flags:** five laser claims no longer rest on an assumption, and `fig4e` now does.
- **Other shuffle:** `ed5b` and `ed5c` were also run with counts shuffled across neurons. Both fail that way for their main groups of neurons, and the notes say so.
- **Other tests the verifier raised:**
  - the baseline for `ed5e` now has the right length
  - `ed10` was run under its second reading
  - the grid search for `ed13` now follows the Methods
  - the presses for `ed15h` were tested, but the claim stays blocked
- **M2 clock:** 150 entry tones confirm the offset in only four of nine M2 recordings. The other five rest on the passive tones alone.
- **Wording:** population results now lead with sizes and intervals, because tests over 1000 bootstrap runs find almost any difference.
- **Record:** the round is under `verifications`, with the verifier's reason and my response for all 59 claims.

## Not done
- **No question file:** the verifier found no misreading of the paper in the claims file.
- **No second run after the last edits:** I then corrected the runtimes in `entry.yaml` and the README. The notebooks are identical to the executed ones, but the run stamp no longer matches, so the next `entry.py run` will execute everything again (about 52 min).
