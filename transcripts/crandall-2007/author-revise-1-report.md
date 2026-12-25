I've revised `crandall-2007-01` for round 1. **No outcome changed**: the verifier agreed with all 23 and none needed to move. The final run passed in 26 minutes with 0 check errors, and every earlier number came out the same.

## Outcomes
- **Partially reproduced:** `fig2c-burst-duration`, `fig2d-burst-rate`, `canonical-motif-longer-in-adults`.
- **Not reproduced:** `burst-threshold-robust`, `supfig3-second-juvenile`.
- **Blocked (missing data):** the other 18.

## Corrected
- **Group tests (fig2c, fig2d):** the conclusions now say the missed significance may come from missing data. Without the two oldest juveniles (Blue-15 and Blue-70), p = 0.033 for both. At the paper's ages of 62 to 72 days only two to four juvenile electrodes remain, and p for duration is 0.046 to 0.286.
- **supfig3:** my statement that no juvenile ever passes was too strong. Under the claim's seed, 4 of 96 combinations of readings have a passing series (11 to 21 under the other seeds), so the outcome rests on the primary reading. The text also says it covers only three birds and that the sign rule is the claims file's inference.
- **Burst rate:** the primary reading now names its definition of rate, and says this was not named before.
- **Blue-70 day 99:** its values are now called an artefact. Without that day, the negative supfig4 correlation turns positive (-0.12 to 0.22, neither significant).
- **supfig4 and fig3de:** the reasons for keeping them blocked are now stated.
- **fig1:** the lead and lag numbers are no longer used as evidence.

## Added
- Exact p values, tests at matched ages and with 10 or more motifs, and the full grid of readings.
- Threshold tests under more readings, and supfig3 under the readings that were missing.
- Whole-song sonograms with both motif picks marked, aligned song and neural envelopes, and early and late views of the tracked syllable.
- Blue-70 without day 99 and with a split threshold, and near-vocalization RMS on three random days.

The round is recorded under `verifications`, with a reason and a response for each claim.

## Not done
- **No question to a reader:** the verifier found no misreading that changes an outcome, and the claims file already says the supfig3 sign is only implied.
- **Order of the motif picks:** no output can prove they were fixed before durations were compared. The notebook says their start and end times were visible when I made them.
- **Low-pass order 256:** it is left out of the full grids and shown only as a single variant, because its bursts of about 6 ms are far from the paper's.
