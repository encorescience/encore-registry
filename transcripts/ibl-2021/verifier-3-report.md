## Round 3 verifier report: ibl-2021 (attempt ibl-2021-02)

The attempt record proposes one change of outcome, on 1 of the 39 claims in the claims file. That claim is the only one reviewed here.

| Claim id | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| fig2s2-variability-decreases | reproduced (verified outcome: partially_reproduced) | Yes | — | See below. |

### fig2s2-variability-decreases: reason

**The numbers come from the data.** Cell 43 (tag `claim:fig2s2-variability-decreases`) calls `perf_by_day`, defined in cell 30. It computes easy-trial performance (contrast ≥ 50%) per mouse and day from the trials table and keeps days with more than 100 trials. It counts the training day as the code does: the pipeline's training day minus its minimum over the kept days. For reading 2 it keeps only 50:50 basic days, then applies scipy `medfilt` with kernel 3. Cell 43's output for reading 2:

| Day | Mice | Mean | s.d. | Expected | Within tolerance |
|---|---|---|---|---|---|
| 14 | 65 | 80.83 | 17.30 | mean 80.7 ± 8.07; s.d. 19.1 ± 1.91 (≥ 17.19) | yes |
| 39 | 12 | 85.41 | 10.74 | mean 91.1 ± 9.11 (≥ 81.99); s.d. 10.1 ± 1.01 (≤ 11.11) | yes |

The mean rises and the s.d. falls. The record's measured values (80.83, 85.41, 17.30, 10.74) match cell 43.

**The choice was not made to reach the result.** Reading 2 and the alternative days 14 and 39 are both written into the claims-file criterion beforehand: "(and at 14 and 39, if the text counts from 1)". The notebook already used that day count for fig2bc, where days 1–10 are code days 0–9 (cell 37). Cell 43 reports every reading the criterion names, and all of them fail except this one:

- reading 2 at days 15 and 40: s.d. 15.45
- reading 1 at days 14 and 39: s.d. 17.08
- reading 1 at days 15 and 40: s.d. 14.91
- reading 3: s.d. 16.12

The rolling-median variant of reading 2 also passes at days 14 and 39: 81.03 / 17.41, then 86.55 / 9.86.

**The criterion is applied as written.** It says "all four values within tolerance under one reading", and that holds here.

**Caveats, which cell 44 and the record's notes state:**
- The match is fragile. Only 12 mice remain at day 39, and the day-14 s.d. clears its lower bound by 0.11.
- The criterion names "the 140 proficient mice". The analysis uses the 82 complete-history mice that reach P1 (`P1_MICE`, cell 30). This is the record's stated cohort deviation (finding-history-truncated), not a choice specific to this claim.

**Corrections from round 2 are made.** Cell 44 no longer says that no reading matches. The notes and the Summary row (cell 153) now give "partially reproduced (verified); reproduced proposed".

**Possible misreading in the claims file:** none found for this claim.

**My outcome: reproduced (fragile).** This agrees with the proposal and with my own round-2 finding.
