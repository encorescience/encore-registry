I've worked through every point in the round-1 report. The entry re-ran from a clean environment in 14 minutes and `tools/entry.py check` reports 0 errors. Nothing is committed.

**Changes to outcomes**
- **`fig2d-yaw-locked-both-states`: partially reproduced → not reproduced**, agreeing with the verifier. Its problem 1 is real. Splitting snippets by the sign of the velocity at onset, as `figure_2_D.m` does, creates a peak at lag 0 by itself:
  - Around random times in the state it gives 30 to 78 deg/s under all five seeds.
  - On synthetic noise it gives 0.8 SD against a 2 SE of 0.04 SD.
  - I subtracted each rat's random-time average (an assumption). CW and CCW are then still locked to the sniff rhythm, but their peaks lie 0.21 to 0.43 cycle before onset.
  - The sum of both directions has a peak near onset above 2 SE in foraging under every reading, whether averaged over all snippets or with CW and CCW weighted equally.
- **`fig2d-yaw-lag-difference`: kept partially reproduced, against the verifier's not reproduced.** The disagreement is recorded, and the outcome is now marked as resting on an assumption.
  - The verifier's 0 and -2 ms were the edge of the quarter-cycle search window, not peaks.
  - The slow-component split also adds a hump centred at lag 0.
  - On the corrected curves, foraging lags rearing by +14.4 ms (CW) and +7.5 ms (mean). Both are positive under all five seeds and outside 11 ± 1.1 ms under the claim's seed, which is the criterion's partial clause.
- **`fig5b-neck-phase-shifts`: stays not reproduced, now marked as resting on an assumption.** With breathing entered as inspiration onsets (reading C(b) of the claims file), 3 of 5 shifts fall within tolerance, which would be partially reproduced. I adopted the thermocouple reading C(a), which the claims file names as the main one and `figure_5_B.m` uses.
- **`fig6bc-two-yaw-clusters`: stays reproduced, now marked as resting on an assumption.** Dropping the inter-peak-interval rule changes nothing. Finer bins (pi/16, and the script's 10 degrees) split the expiratory hump, so the result depends on choosing pi/8 bins.

**Added or corrected**
- Reading C(b) for all five breathing-coherence claims. It changes only `fig5b-neck-phase-shifts`.
- A pooled reading for `figs3g` and the script's own normalisation. CT's left-right curves are nearly flat (largest value 0.009 to 0.09), which explains the Pearson against covariance lag gaps. Session types now follow the authors' per-rat list from `figure_1_H.m`, and SLR110's d7 recording is skipped as the script does; the outcome is unchanged.
- Per-rat readings for `fig5a` (conditions 3 and 4) and `fig5c`. Outcomes are unchanged.
- The other outputs the verifier asked for:
  - VI rise and fall times.
  - Rat and file counts for Figure 1J.
  - The peak counts used for the CW/CCW balance.
  - Thermocouple phase durations, which are consistent with the paper's stated polarity but do not prove it.
  - A cell that checks the channel map, channel lists and session types against the authors' repository (all match) and prints the script lines followed.
  - Discussion of the reversed pitch timing.
  - A note that the roll result is weakly supported.
  - A note on the local minima of the Figure 1F fit.
- One new finding about the paper: the CW/CCW split in `figure_2_D.m` is biased, so the Figure 2D peaks near onset and the 11 ms lag cannot be read as timing relative to breathing.
- Round 1 is recorded under `verifications`, along with the notebook conclusions, summary and README. No question went to `questions/liao-2023.yaml`, because the verifier found no misreading of the paper.

**Not done**
- The onset counts of Figures 3E and 4D, computed the way the scripts count them in the legends' example rats, are 2.3 to 4.5 times the legends'. I did not find why, so this is noted in the claims, not recorded as a finding.
- The pitch-timing reversal in `fig2e-pitch-phase-shift` is reported but not explained.
- The measured trial counts for `fig2d-cw-ccw-balance` (254 and 471) are left empty, because the dataset has no unit that gives them.
