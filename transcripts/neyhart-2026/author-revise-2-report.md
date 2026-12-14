I've answered every point in the round-2 report. No verified outcome changed, and one change is proposed for round 3. `python tools/entry.py all entries/neyhart-2026` passes with 0 check errors; the notebook ran in 171 s (2.7 min) with 2.55 GB peak memory. The analysis numbers are the same as before. Nothing is committed.

**Outcomes**
- **supp5d-deconvolved-fast-clearance:** stays partially reproduced. I agree with the verifier, so `reproduced` (assumed) is written under `proposed` for round 3. The reason: the bound that justified free-offset fits was the axon fit's, not this NE fit's. Without an offset, tau is 0.35 and 0.38 s, under the 0.45 s threshold.
- **fig4e-peak-timing and fig4c-axon-ne-run:** kept as partially reproduced, and the disagreement is recorded. The verifier would call both not reproduced because their criteria define no partial outcome. I kept partial under the protocol's general definition, "holds only in part": in fig4e the significant ordering holds but both medians are out of tolerance, and in fig4c three of the four parts hold.
- **fig3b, fig5b, fig5cd, supp6:** still blocked as too large. The training timing now runs inside the notebook (PyTorch CPU wheel added to the requirements and the lock regenerated). It measures 1.12 to 1.17 s per batch, so one split takes about 35 min for fig3b's four models, 39 min for fig5b and 50 min for supp6. The criteria ask for several splits and seeds, which is over the 60-minute notebook limit.

**Added or corrected**
- **Critical findings 1 and 2:** severity kept; the verifier agreed with both.
  - The tags were present in the cells' metadata all along. Each finding cell now also names its tag in its first line.
  - Cell 8 now prints the pupil spans (they run to 1,808, 1,604 and 1,769 s), so finding 1's statement is now shown.
  - Both findings' duplicate checks now compare the whole raw series, not just the first 3,000 samples. All pairs are identical.
  - No `fixed_in`: 0.260610.2136 is the only published version, and the draft is unchanged.
- **fig1d and fig2a:** the claim that the paper's offset traces count only quiet-after runs is now stated as consistent with the counts, not settled by them. The notebook prints Figure 2D's lower ratio (0.54 against 0.73 here), and the notes say a smaller sample makes the within-SEM test easier to pass.
- **fig1d deviation:** now records that the control-on-sensor reading is dimensionally inconsistent (the second half of the verifier's round-1 problem 15). It was already asked as a question for a reader.
- **Other text fixes:**
  - supp1c: which rises are SEM clear at each pupil scale.
  - fig2c: per-scale counts; two combinations at 70 px/mm meet the full criterion.
  - fig4d and fig4e-by-duration: the raw-speed results that undercut them.
  - supp1e: the mApple clock counts.
  - supp5b and supp5d: the axon deconvolution is now called a reimplementation, the decay times up to 7.55 s are noted, and the lambda centre is recorded as a departure from the claims file.
  - Summary: corrected how the sub-22708 fluorescence spans relate to the session length.
- **README and Summary:** "(assumed)" added to the five fig4 claims that lacked it.
- **Record:** the round-2 `verifications` block covers all 31 claims and the two critical findings.

**Not done**
- No LSTM was retrained. One model or one split would not decide criteria that compare four models or take the median over splits.
- The axon-indicator finding stays major. The verifier said that rating is defensible, since which labelling is right was not established.
- No new questions were added for a reader; the report raised no new misreading of the paper.
