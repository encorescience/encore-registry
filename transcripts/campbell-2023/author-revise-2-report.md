Round 2 is answered. The verifier agreed with all 25 outcomes, none changed, and I proposed no changes. The full re-run passed in 996 s and `entry.py check` reports no errors. Every number the verifier reviewed is the same as before.

**Outcomes:** 17 reproduced, 3 partially reproduced, 3 not reproduced, 2 blocked.

**Corrected in the text (notebook, README and record, where each applied)**
- **Figure 3:** the conclusion no longer says both estimates have the finding's direction. The contrast between groups for alcohol is -0.023, which does not. The missing effect is now put down to the rebuilt P3a amplitudes, not to the cleaning in particular.
- **BONUS by P3a:** "conditional on the inserted cue type" now applies only to the -200 ms baseline. One reading with the chosen type and the -500 ms baseline meets the criterion in full, and it is named.
- **Summary:**
  - It now covers the weaker results: the two Figure 2A comparisons and the BDI by AUDIT correlation.
  - It gives the leave-one-out count for the BONUS interaction (18 of 53).
  - It says that every P3 outcome is a limited test.
- **IEV by P3b:** the Summary and README now say this result fails with the authors' own component numbers (p = .117).
- **Figure 2B:** each number now says which reading of ties it belongs to. The standardised value is corrected to -1.28.
- **Smaller fixes:**
  - The README now gives the measured running time, about 17 minutes.
  - The text no longer guesses which AUDIT score the files hold.
  - Finding 7 and the EEG assumption now mention the channels the authors' script adds for five participants.
  - A code comment in `bandit.py` named the wrong channel; the code itself was right.

**Added outputs**
- Hazardous drinkers show the BONUS by P3a difference in 10 of 17 readings on the corrected p that the criterion uses (11 uncorrected).
- The lines of the authors' code behind findings 1, 5, 7 and 19 and the Figure 2A deviation are now printed.

**Recorded:** round 2 is in the attempt record for all 25 claims. The verifier agreed that finding 1 is critical, so its rating stays.

**Not done, and why**
- The `measured` values for Figure 2B stay on the first reading the criterion lists, as the protocol asks.
- The variance split in the robust model is still not checked independently. The notebook now says so; the verifier judged that it affects no conclusion.
- I did not reword the round-1 reasons. The record now says their cell numbers refer to the first notebook.
- I added no question for a reader, because the verifier found no misreading in the claims file.

Nothing is committed. `tools/runner/chain.sh` was already modified when I started, and I did not touch it.
