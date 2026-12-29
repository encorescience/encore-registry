The round-2 revision of `liu-2024-02` is written and passes `entry.py check` with 0 errors, but **the full re-run didn't finish**. It hit the tool's 2-hour limit because the machine ran about 1.5 times slower than in round 1.

| Notebook | State |
|---|---|
| `liu2024_behaviour_cells`, `rslds` | Re-run in full; the numbers match the conclusions |
| `rslds_cv` | Re-run in full; I then corrected one sentence (the m930 five-seed range is 46.2 to 57.0%) |
| `rslds_cycle` | Cut off; the executed copy is still the round-1 one |
| `rslds_estrogen` | Never started; the executed copy is still the round-1 one |

The new numbers in the last two notebooks come from running their cells separately, fitting only what those numbers need. The README and the record say so. **Before this is relied on, `python tools/entry.py all entries/liu-2024` needs one complete run.** At this speed, allow about 3 hours. `result.json` is also still from round 1.

## Outcomes
No outcome changed: 7 reproduced, 10 partially reproduced, 6 not reproduced, 1 blocked. The verifier agreed with 23 of 24.

**fig3a:** I agree with the verifier and have proposed `not_reproduced`, for a third round to review:
- The "partially" rule could not fail, because a squared correlation is never negative.
- At 10 s the model explains 26.13%, against 64.08% in the paper. Predicting no change already gives 21.27%.
- No mouse falls within the paper's range.
- An in-sample score of 0.64 at 10 s does equal the paper's value. It is now disclosed, but the paper describes a cross-validated score.

## Added or corrected
- **fig3c:** two of the nine supporting mice rest on states that are almost never visited. The result stays partial (8 of 15 mice) when such states are left out.
- **fig1e:** the three `laser_on` sessions and two repeated recordings are removed from the all-sessions set. Six of nine readings now match.
- **fig4d:** the duration argument is withdrawn, and the support is described as weak.
- **ed6e:** now marked as resting on an assumption.
- **ed9j, fig5k:** the slow-mode reading is added, and results the text had left out are now stated.
- **Critical findings:** all four keep their rating.
  - m541 day 2 and m542 day 1 appear to be one recording filed under two mice.
  - The shared m776 traces follow the opto session's annotations.
  - The m542 weights file is identical in the version the paper links to.
- **Round-1 record:** two entries, for fig3a and fig3k, are corrected.

## Not done
- **Paper version:** the verifier found no support for "the paper cites version 0.240814.1849". The supplied text does list that DOI under its hyperlinks, so I kept the statement and added the DOI.
- **Number of states:** K was not chosen by cross-validation, for lack of time. K = 3 remains an assumption for every rSLDS claim.
- **Questions for a reader:** none added. The fig2c, fig2i and fig3a questions from round 1 already cover the verifier's points about the claims.
