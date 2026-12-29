The round-1 revision of `zheng-2026-01` is finished: every point in the verifier's report is fixed or answered. The entry re-ran cleanly in about 130 s, its checks give 0 errors, and nothing is committed.

## Outcomes
There are now 10 reproduced, 8 partially reproduced, 3 not reproduced and 10 blocked. Two changed:

- **`fig6j-insula-fus-spiking`: reproduced to partially reproduced.** The verifier was right. The three "raised" bins were an error of mine: the direction came from the mean, but by rank those bins are lower. The mean rate is still higher when compared within units (p = 0.0034). Using that paired test is recorded as an assumption.
- **`fig6-remote-similar-to-direct`: reproduced to partially reproduced.** The verifier had agreed with "reproduced, weakly", so round 2 should look at this one. In the better-identified set of runs described below, time to peak differs (p = 0.024).

`fig1d-vpl-stronger-faster-than-insula` stays partially reproduced but no longer rests on an assumption. My earlier curve fit was a poor local solution, and the best fit agrees with the paper that the VPL peaks first.

## New finding
- **Trials left out:** in 23 of the 35 runs that can be identified, the paper's averages leave out 1 to 6 trials, and the paper does not mention this.
- **More runs identified:** allowing for this, 26 of the paper's 41 ultrasound runs are in the dataset, up from 22. The other 15 match nothing I tried.
- **One rule for run sets:** these runs, with only the trials the paper kept, are now used for every LFP claim where the run sets disagree. This fixes the inconsistency the verifier found.

## Added or corrected
- **`fig2e` and `fig2f`:** both tactile search windows are shown side by side. `fig2e` now uses the 0–500 ms window from the criterion and is still not reproduced (p = 0.159). It would be reproduced on all of the dataset's runs with that window, and the conclusion says so.
- **Outputs the verifier asked for:**
  - whole-array hashes, which show all 23 duplicate pairs are identical
  - per-bin tests with a shuffled null
  - non-overlapping time windows
  - fit parameters and a plot of the fit
- **Also added:** chance levels for the LFP power tests, and a table saying how power is normalised for each claim.
- **Record:** the verification round is recorded for all 31 claims, five existing findings are updated, and the trial-exclusion finding is added at the end.

## Not done, and why
- **No reader question:** the verifier found no misreading in the claims file that changes a test.
- **Pressure per run:** this stays unknown because the files do not give it.
- **One point in the report not adopted:** for `figs4-window-comparison`, the comparison that fails in the 22-run set is theta in the late window (p = 0.12), not alpha in the early one (p = 0.027). The response says so, and the printout is now split by band.
