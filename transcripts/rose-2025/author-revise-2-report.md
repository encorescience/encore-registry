## Round 2 revision of `rose-2025-01`

**Outcomes:** none changed and none is proposed for change. The verifier agreed with all 27: 2 reproduced, 9 partially reproduced and 16 blocked. The final full re-run passed in about 7 minutes with the same main values, and the entry check gives 0 errors.

**Points that bear on a conclusion**
- **UsleepEEG recall (`fig2c`):** the write-up now says this outcome is fragile.
  - Without the three recordings with a poor EEG2 channel, REM recall is 86.6%, above the 85.58% limit, so the claim would be not reproduced.
  - Leaving out sub-066 run 1 alone is enough (86.04%), but only with the Methods' preprocessing order.
- **Sub-040 run 1:** the verifier's suspicion was right. Its EEG2 is large, with about half its power at 0.5 to 4 Hz in every stage. It is added to finding 5, and variants without it are shown. No outcome changes.
- **UsleepEMG precision (`figs1c`):** it still depends on the preprocessing order. The conclusion now also cites the Methods sentence that supports the package's order. The question to the reader already quoted that sentence, so I left it as it was.

**Text corrected**
- **Cohort F:** exactly 11 mice have two 24 h recordings. The notebook now says so, and why that does not identify them as cohort F.
- **Sub-045:** its description now rests on printed values for each stage.
- **Variants listed in the record:** five claims no longer say that the sum of both EEG channels is shown.
- **README and Summary:** the scope of the data checks, the run time and the one-recording network comparison are now stated correctly.
- **Preprocessing order:** finding 9 and the Summary now say it matters for both models.
- **Skipped recording "12":** this deviation is added to the seven claims that lacked it. For those claims, leaving out any one recording changes nothing.

**Output added:** the notebook now prints the source lines behind the statements the verifier found unprinted, including psg_utils 0.1.6.

**Record:** round 2 is recorded for all 27 claims. It has no list of critical findings, because none is rated critical. I also added a point the verifier found missing from the round 1 reasons of the four numeric claims.

**Not done**
- Cohort F is still unidentified, which limits every tested claim. Only the authors can settle it.
- The clock, signal length, unit and shifted-copy checks were not extended beyond laboratory 3, the only one the tested claims use. The README now says so.
