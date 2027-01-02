The round-1 revision of `yang-2025-differential-01` is done. The full clean re-run passed in 55 minutes, `entry.py check` gives 0 errors, and nothing is committed. After an earlier run I corrected ten figures in the texts that no longer matched, then ran again. That run gave the same numbers and plots.

## Outcomes
There are now 15 claims reproduced, 2 partially reproduced and 21 not reproduced. Before the revision it was 15, 3 and 20.

- **Changed:** `fig3c-offset-older-change` goes from partially reproduced to not reproduced. ICLabel, the automatic component classifier, now gets the kind of data it was developed on, as the verifier pointed out. More muscle activity is then removed, and the frontal decrease is no longer significant (p = 0.15).
- **That outcome depends on the test:** the four readings with the rank-sum test the paper names do not reproduce it, and the four with a paired test do.
- **Newly marked as assumed:** `table1-low-alpha-age`, `fig3a-low-alpha-no-age-difference`, `fig3c-offset-younger-no-change` and `fig4f-high-alpha-wpli-older-decrease`. That makes seven in all.
- **Caveat added:** `discussion-exponent-older-steepen-less` stays reproduced, but only by the letter of its criterion. The exponent falls in both groups.

## Added or corrected
- **Recording continuity:** `late_ses1` counts events later than 1000 ms, so it does not measure breaks. This is a new minor finding at the end of the record. I also searched the signal for unmarked breaks.
- **Who is kept:** every claim was run again with limits of 30, 90 and 120 s of clean data, without the flagged participants, and without those with breaks. 35 of 38 outcomes stay the same.
- **Cleaning:** the notebook now shows counts of removed components, before and after traces with maps, and two alternative cleanings.
- **Fits:** fit quality is reported (one of 54,730 spectral fits failed), and all 352 mixed models converged.
- **FCz electrode:** leaving it out of the networks is now stated as an assumption. Adding it changes no outcome.
- **Threshold citation:** the thresholding paper is no longer used to support the proportional threshold.
- **Record:** round 1 is under `verifications` with the verifier's reasons and my response for each of the 38 claims. `agrees` is true throughout, because the verifier's outcomes matched those before the revision.

## Not done
- **glmmTMB comparison:** R is not available here.
- **True order of pre and post:** the archive holds no acquisition times.
- **Question for a reader:** none was added, since the verifier found no misreading in the claims file.
