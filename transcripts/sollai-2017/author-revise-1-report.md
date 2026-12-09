I've worked through the round 1 report. The entry re-runs cleanly with `python tools/entry.py all entries/sollai-2017`: 0 errors, about 2 minutes. Nothing is committed.

**Outcome changes** (both are points where the verifier disagreed, and I agreed with it):
- **subject-groups**: changed from partially reproduced to blocked (data missing). The project page says the 39 subjects are an evenly split subset, so the header counts can't test the paper's 13/15/15.
- **rate-2p5s-twice**: changed from blocked to partially reproduced. A new notebook section computes the super-taster to non-taster rate ratio at 2.5 s under all 15 readings. It is 1.98 to 2.09 every time, inside 2.0 ± 0.2. When the two records labelled `T` (d8, d9) are assigned to groups, 41 of 45 rows are inside. The genotype half can't be tested because the dataset has no genotypes.

The other 26 outcomes are unchanged, and the verifier agreed with all of them. The numbers now give 8 claims tested and 20 blocked.

**Corrections, and the outputs the verifier asked for:**
- **Onset timing (point 3):** the text now says the deflection starts before 6 s in 38 of 39 records, so the fixed 6 s reading (O2a) starts after the fall has begun and is the biased one. The notebook prints the count, and the record's finding 2 says it.
- **Rate bug (point 4):** the "change since the previous time point" rate at 2.5 s now starts from the amplitude at time zero instead of from zero. For one reading this drops the fig6b F from 6.15 to 3.97. The overall F range stays 3.93 to 6.22, still below the paper's 7.48.
- **Newman-Keuls step-down rule (point 5):** now applied in the one-way post hoc tests, which changes no fig5a result. In the time-course tests it is applied when one group's or one time's means are ranked. It can't be applied when all 12 cells are ranked together, and the notes say why. The fig6b post hoc pattern now holds in 18 of 30 rows, up from 16.
- **Levene docstring (point 6):** corrected to mean-centred.
- **The two `T` records (point 7):** added group-assignment variants for the amplitude range and both time-course analyses. Neither record is ever the smallest or largest amplitude. The fig6a interaction stays significant in all 24 combinations. In fig6b, assigning d8 as non-taster and d9 as super-taster gives interaction p = 0.055 under one rate reading; the outcome is unchanged because the F test already fails everywhere.
- **Fit checks (point 8):** added each subject's fit parameters and a peak descent rate taken straight from the signal, with no fit:
  - Three fits are near-degenerate (d2 and d36 when timed from 6 s, d19 when timed from the detected onset).
  - The fit's maximum slope is about 0.70 of the signal's own peak.
  - Without the fit, super-taster d33 reaches 136.4 mV/s, inside the fig3c target of 130 ± 13. The notes now say that failure may come from the fit. The outcome stays not reproduced because the claim names the fitted derivative.
  - For fig5b, the fit-free measure still gives F = 2.47 to 2.85, far from 7.63, so that failure doesn't come from the fit alone.
- **Round recorded:** added round 1 under `verifications`, all 28 claims, with the verifier's reasons and my responses. Updated the README, the notebook summary, and the outcome notes for every changed number.

**Not done:**
- I added no reader questions, because the verifier didn't report any place where the claims file misreads the paper.
- Which ranking the paper's software used for the fig6b post hoc tests can't be settled from the paper. It stays recorded as a question for the authors.
- No findings are rated critical, so there was nothing for the round's `findings`.
