I've worked through all six points in the round-1 report and re-run the entry. `python tools/entry.py all entries/blakey-2025` passes its checks with 0 errors and the notebook runs in 23.3 min. Nothing is committed.

**Outcome changes**
- **first-latency-species: partially_reproduced → reproduced, marked `assumed: true`.** The children-vs-pigs contrast is now t(5.07) = −3.21, p = 0.052, which meets the criterion's p ≥ 0.05. The SEs, df and t values for all three contrasts now equal the paper's. Three changes produced this:
  - **The Kenward-Roger bug the verifier found (problem 1).** Fixed. A new cell checks the function on synthetic data under five seeds: the df come out at the exact 6 and 31, and nothing changes when y is rescaled.
  - **How emmeans calls pbkrtest.** For an ML fit, emmeans passes the ML fit's covariance into the df calculation. The function now does the same.
  - **How action is coded.** The script's own stored fits code action 1, 2, 3, though its line 1276 recodes it to −1, 0, 1 (details below). Under the script's recoding the contrast gives p = 0.043 and the claim fails. So the outcome rests on that choice. I recorded it as an assumption, added a finding about it (number 10), and put a question for the paper's authors in the notes.
- All other outcomes are unchanged.

**What I added or corrected**
- **The R workspace can now be read.** I wrote `rdata.py`, a reader for R's saved-workspace format. The notebook lists all 196 objects in the workspace.
  - Its model data hold exactly the trials rebuilt from the trial table: `ared.c1`, `first_exposures.c1` and `tdata`.
  - `ared.c1` settles latency-full-null on reading (a), which the criterion said the workspace should decide.
  - No table holds dog or pig ages or a second rater's codings. So coding-reliability stays blocked, now with the workspace checked too.
- **Fits checked against the script's stored lme4 fits.** At the stored estimates, the deviance computed here equals lme4's own value in every case tested.
  - **Problem 4:** the all-trials latency null is now shown directly to have stopped short in lme4. Its stored deviance is 4955.603 and the minimum found here is 4953.613. Finding 8 is revised to say so.
- **Problem 2 had a different cause from the one the verifier suggested.** The verifier read it as my optimiser stopping short. The real cause is that the stored first-trial latency fits code action 1, 2, 3.
  - I also added restarts from variance parameters estimated at 0, because the gradient-based optimiser can get stuck there.
  - With both, the null reaches the script's −503.4457 and χ² = 36.898, the paper's value. The measured value is updated.
  - Under the script's −1, 0, 1 coding the χ² is 38.87, which is also within tolerance. So this outcome does not depend on the coding.
- **Problem 3:** the notebook now prints the REML fits' criteria beside the stored ones. All seven F tests equal the paper's.
- **Problem 5:** all 112 columns of the trial table are printed; none holds a dog or pig age.
- **transfer-no-preference:** the fits started from the stored estimates reach the script's log-likelihoods (χ² = 0.778).
- **New finding 11 (minor):** the workspace also holds two tables from a questionnaire that the paper does not use.
- **Record and text:** round 1 is recorded under `verifications`, with the verifier's reasons and my responses. The README, notebook summary and helper docstrings are updated. The "failure to reproduce" sentence is removed, since no outcome is now partial or not reproduced.

**What I did not do**
- **GLMM covariance:** not compared with lme4's directly. The verifier listed this as something it could not check.
- **Questions file:** no question added to `questions/blakey-2025.yaml`. The verifier found no place where the claims file misreads the paper.
- **Stray untracked files:** the checkout has untracked files I did not create (`.bashrc`, `.profile`, `.idea`, `scripts`, `.mcp.json` and others). I left them alone; the workflow should not commit them.
