The round-1 revision is finished. The full run passed all three notebooks, `tools/entry.py check` gives 0 errors, and I checked the notebook conclusions against the new outputs. Nothing is committed.

## Outcomes
Totals are unchanged: 20 reproduced, 8 partially reproduced, 7 not reproduced, 9 blocked.

| Claim | Change |
|---|---|
| `fig1b-performance` | Reproduced to **partially reproduced**, as the verifier judged. The files have no task label, so they do not show that both of monkey H's tasks reach 0.73. |
| `ccg-prevalence` | Partially reproduced to **reproduced**. The missing pair count is 47,340, so all three values are within tolerance under one reading. |
| `fig5d-example-session` | Still blocked, but the reason is now `metadata_insufficient`. |

**Disagreement recorded:** I kept `fig3-confidence-lapses` at partially reproduced, where the verifier gives reproduced. It holds only under the two-sided Off threshold. The other Off-state claims are judged on the one-sided one, so switching for this claim alone would choose the reading by its result.

## Added or corrected
- **Split-half claims (Fig 4d, 4e and Extended Data Fig 7 tuning):**
  - They are now in a new notebook, `reproduce_split.ipynb`.
  - Fig 4e was run under five seeds, with a per-session table of rates and baselines. Fig 4d and the tuning claim were run under two seeds. No outcome changed.
  - For Fig 4d variance explained, one reading passes the partial threshold (ratio 11.2) in the 14 sessions run with the converged decoder. The notes say why I did not count it.
- **On states:** these now use the paper's 25 shuffles (P = 0.12). The result is still fragile, because another reading of the CCG peak gives P = 0.0049.
- **Unequal time in state:** I added a control that matches time between locations. The Off effect falls from a mean z of 8.75 to 4.14 but stays above zero (P = 0.00073).
- **CCG helper:** the two mismatches came from units with a single spike, where the helper differed from the published code. It now agrees on 120 of 120 pairs.
- **Signed-rank test:** I removed a continuity correction that MATLAB does not apply. No outcome moved.
- **New finding:** the paper gives 480 units to a monkey A session, but the only file with 480 units falls in monkey H's dates.
- **Removed:** the "all SGD" variant, which is not a reading in the claims file, to make time. In round 1 it gave P = 0.038 for On states, against the reproduced outcome.

## Not done
All of these were left out for time:
- **Manhattan graphs:** the 25,000-pair cap stays, and the delay and Off graphs use 12 shuffles, not 50 and 25.
- **Fig 4d and the tuning claim:** seeds 2 to 4 were not run. The converged decoder is in effect untested there for sessions with more than 100 units per half.
- **Other claims:** the converged decoder and the alternative reading O1 (b) were not run for the cross-state, cross-temporal and On/Off Manhattan claims. Cross-state has one seed.
- **Older dataset version (313111):** I did not read it, so a change in the data cannot be excluded as a cause of mismatches.

Firing rates are also not matched in the time-matched control.
