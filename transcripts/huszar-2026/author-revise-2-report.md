The round-2 revision is done: no outcome changed and I propose no change. The counts stay at 27 reproduced, 7 partially reproduced, 13 not reproduced and 10 blocked. The verifier agreed with all 57 outcomes and with the critical rating of finding 1.

The final `entry.py all` passed all four notebooks in about 102 minutes. All 47 tested outcomes match the record, and every interval quoted in the notes appears in the printed outputs. Nothing is committed, and I left the changes already in `tools/` alone.

**One result to know about: fig7b.** Its shortfall depends on the half-second lag in the stored speed. With speed computed from the positions, the claim would be reproduced under all five seeds, not only the one the verifier saw. I kept `not_reproduced` because the claims file names the stored speed and every claim is judged on it. Switching for this claim alone, after seeing the result, would be selecting on the outcome. The conclusion, notes, README and round-2 response all say this.

**Corrected**
- **Speed summary:** it no longer says the lag accounts for none of the claims that were not reproduced.
- **figs1ij:** the rate-matched percentages are 65%, 85% and none. My earlier 70% and 65% came from tied firing rates being sorted differently on different processors. The matching is now deterministic.
- **Connections:** 64% of connected pairs are on different shanks, so "mostly on one shank" is gone.
- **Light-response labels:** the text no longer says they follow a response to any source, and this outcome is now marked as assumed.
- **Figure 6:** the statement about baselines is limited to the claims' own seeds and names the fourth seed as the exception.
- **Smaller fixes:**
  - the CA1 change in figs1gh
  - the wording of findings 1, 2 and 17
  - two shortened round-1 reasons
  - the README run times

**Added**
- Results with corrected speed for figs1ij, figs2abc, fig7b, fig7d, both fig7e claims and one reading of the SBD-input claim. Only fig7b changes.
- Counts of light-responsive cells by mouse and region, the shank split of connected pairs, and which seeds give the Figure 6 pattern.
- The verifier's percentile evidence for figs7d, in the existing question to a reader.

**Not done**
- The cause of the excess connections is still unknown. It affects the SBD-input claim, fig7d, both fig7e claims and figs7d.
- figs7d stays partially reproduced because the claims file fixes the percentile. The three questions to a reader (figs7d, "only" in fig5c, and the second data address) are still open.
