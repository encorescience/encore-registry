The round 1 revision is finished, and **no outcome changed**. The verifier agreed with all 25 outcomes: 17 reproduced, 3 partially reproduced, 3 not reproduced and 2 blocked. The final `python tools/entry.py all entries/campbell-2023` passed in about 10 minutes with 0 errors, and I checked the conclusions against its output. Nothing is committed.

**Corrected**
- **Robust model setting (point 1).** I had written that 2.28 is robustlmm's current default, which was wrong. The package source shows 1.345 before and after the date of the authors' script, which calls it without settings. `fig2c-bonus-group-cue-interaction` is therefore no longer marked as resting on an assumption, though it is still called fragile.
- **Blink removal (point 6).** The old rule left the blinks in two participants. I chose a new rule on how much blink remained, before running any claim with it. It repairs one; participant 10610 still keeps 77% of the blink at Fp1. The P3 numbers moved slightly, for example the Figure 3 interaction from 0.099 to 0.112 (p .179).

**Added to the notebook**
- The lines of the authors' code that settle the model, cue type, pre-insertion trial and baseline.
- A check of the robust model against ordinary REML.
- Blinks before and after removal, waveforms for the three trials, and the match with the authors' amplitudes under every reading.
- 848 further models that cross the remaining readings.
- An explanation of the six unmatched model fits.

**Conclusions now say**
- The higher BONUS for alcohol holds only without the correction the Methods state.
- The outlier rule decides between partial and full for `fig4-iev-p3a-three-way`.
- The Figure 4 BONUS results depend on using the inserted cue type.
- The two Figure 3 failures are not strong evidence against the paper.
- The Figure 5 IEV interaction is not significant if the authors' own component numbers are used (p .117), but those leave the blinks in 14 participants.

**New findings, at the end of the list**
- Participant 10615's `modelfit` value in the authors' table belongs to participant 10617.
- The paper says "chosen cue type", but the ERP code sorts by the inserted type.

**Not done**
- **Rejected electrodes and epochs:** the authors did not deposit their choices, so automatic rules still stand in for them. The rebuilt P3 amplitudes correlate only 0.66 (P3a) and 0.60 (P3b) with the authors'.
- **Exploit column:** no reading of ties reproduces it (best correlation 0.89).
- **Questions file:** I added none, because on points 14 and 15 the claims file follows the paper's own words.

`tools/runner/chain.sh` was already modified when I started, and I left it alone.
