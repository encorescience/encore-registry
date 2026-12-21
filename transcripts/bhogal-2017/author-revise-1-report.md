I've finished the round-1 revision. I re-ran the entry with `python tools/entry.py all entries/bhogal-2017`, the notebook passes and the checks report 0 errors. Nothing is committed.

**Outcome changes (two claims; the verifier proposed both):**
- **fig5-sample-entropy-vs-mean-spo2:** now `partially_reproduced` (was `not_reproduced`). At m = 2 the correlation is r = -0.689 with p = 3.4e-06. That is inverse and significant at p < 0.01, as the paper reports, but just outside the tolerance (bound -0.701). The effect is there and somewhat weaker.
- **table2-no-age-difference-sample-entropy:** now `reproduced` (was `partially_reproduced`). The criterion only tests p >= 0.05 and asks for the group means to be reported. At m = 2, p = 0.311. The notes say the group means (0.122 young, 0.101 old) are far outside the expected values and in the opposite order to the paper.

The other 13 outcomes are unchanged; the verifier agreed with all of them.

**What I added or corrected:**
- **DFA crossover:** a plot of the mean log F(n) against log n over all participants, with the three candidate splits marked, plus a two-line breakpoint fit. The mean curve breaks between box sizes 41 and 45, next to the deposited script's 45/49. Participants' own breaks have a median of 47 (quartiles 29 and 70). So the script's split sits near a real crossover in the data and is not just a fixed index. This is now in the table1-dfa-alpha notes, its conclusion cell and the README.
- **Per-participant table:** one row per participant with mean, SD, SD1, SD2, alpha1 and alpha2 under the script's split, sample entropy at m = 0 and m = 2, and the MSE sum. This is for spot comparison with Figures 3 and 5.
- **WFDB Toolbox defaults:** I read `dfa.m` and `msentropy.m` at commit 6e81e0d. Called with no options, as in the script, neither wrapper passes any flag. So dfa.c's defaults apply, and mse.c's defaults (m 2, r 0.15, scales 1 to 20) are reading b-i. This is cited in `osv.py`, in the deviations for table1-dfa-alpha and fig7, and as a new entry under `inputs`.
- **`mixed_anova` docstring:** it now says the scale and interaction terms use subject-weighted means, and that the age test the claim uses does not depend on this.
- **Question for a reader:** I created `questions/bhogal-2017.yaml` with one question: should the claims file list the script's DFA split as a reading? Only that split lets table1-dfa-alpha pass, so the answer decides whether the claim passes on a reading the criterion names. The claim's notes say the question has been asked.
- **Record:** the round is under `verifications`, with the verifier's reasons for all 15 claims and my responses. I also corrected a summary sentence that wrongly said the m of sample entropy came from the script.

**Not done, and why:**
- I made no change for the verifier's points 1, 3, 4 and 6 to 8. The verifier said each is either already covered by an existing finding or note, or does not affect an outcome.
- I added no question for sample entropy (m = 0 against m = 2) or Poincaré SD1. The verifier judged the claims file a faithful reading of the paper on both; the problems are in the paper and are already recorded as findings.
- The verifier could not test the data loader on the real data. Nothing to fix: the notebook loads every file and checks its SHA-256.
- There are no `critical` findings, so there was nothing under the round's `findings` to record.
- The repository root has some untracked files I did not create (`.bashrc`, `.idea`, `scripts` and others). I left them untouched.
