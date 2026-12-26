I've worked through every point in the round-1 report. No outcome changed: 27 claims are reproduced and 9 are blocked, as the verifier also found. The entry re-ran with 0 errors in about 40 seconds, and the conclusions match the new numbers.

**Corrected**
- **Growth rate (SGR) claims:** three conclusions now open by saying the deposited column is not the paper's SGR, and what the paper's own definition gives:
  - The eight-week difference would be only partially reproduced.
  - The three-week result would be the opposite.
  - There would be no time effect.

  The README carries the same warning above its table, and the paper's equation is now quoted from the published PDF.
- **Start-mass test:** leaving out one of the two duplicate control averages gives the paper's t(221) = 0.971, p = 0.333. The text now says the published test very probably counted summary rows as fish. The earlier suggestion that Welch's test was used is gone.
- **Fragile results:** the conclusions now give the exact p values under each outlier reading. They also say the Abstract's *pcna* wording is stronger than the data show, and that treatment is confounded with tank.
- **Blocked claims:** the notebook now has a section on the companion item, Tables S3 to S6 and the searches for raw reads.
- **Smaller points:** the workbook is checked against a fixed MD5, type II results are printed for the SGR variant, and the start-length spread is noted as differing from the paper's.

**Added**
- **Robustness table:** it shows every ANOVA claim under every reading.
- **Model choice:** AICc is compared with and without sex and the interaction.
- **Residual tests:** seven of the 14 measures depart from normality, although the paper says all data reached it. This is a new finding, added at the end of the list.
- **Figures 1 to 3:** I compared these with the published PDF. Figure 2f prints 30 residual df for *bdnf* in the Vv, so the 32 in the text is a misprint. The plots also keep the extreme values, which supports using the data as deposited.

**Not done**
- **GO test from the published gene lists:** it would take the paper's own gene selection as given, and it depends on a blocked claim.
- **Sampling days and outliers removed before deposit:** public data cannot settle either, so they are recorded as questions for the authors.
- **Reader question:** none added, because the verifier found no misreading that changes a test.
- **Critical findings:** none are rated `critical`, so there were none to review.

The round is recorded under `verifications`, and nothing was committed or pushed.
