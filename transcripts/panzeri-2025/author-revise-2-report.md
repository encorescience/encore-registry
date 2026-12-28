No outcome changed. All 45 stay as verified, and nothing needed a `proposed` change. I re-ran the entry twice with `tools/entry.py all`; both passed (about 31 min each), the two runs gave the same numbers, and `check` reports 0 errors.

**Why the p values moved between runs.** The verifier asked why BH p values near 0.05 changed between round 1 and round 2. The cause was the mixed-model fitting. The helper used the first optimizer that reported convergence. For contralesional MOs-lateral, the first optimizer (lbfgs) stops at a worse fit (log-likelihood −9974.69, against −9972.36 for the other three optimizers). It reported convergence in one run and not in the other, so the two runs kept different fits. That shifted the BH-corrected p values of other ROIs.

- **Fix:** `stroke.py` now runs all four optimizers and keeps the converged fit with the highest likelihood. Cell 49 prints the MOs-lateral case, and the notebook, README and record describe the change.
- **fig2e:** now 7 of 8 ROIs (MOs-medial BH p 0.0506), and 1 of 8 against Sham (SSp-ul 0.027). `measured` stays 7, not the 8 the verifier suggested, because 8 came from the worse fit. The notes give both runs' counts; the outcome holds either way.
- **fig4b:** Rehab − Sham is now BH p 0.029. Without the excluded epochs it is now significant (0.0096, previously 0.1149), so "both readings hold under the three variants" is now true. The text gives the corrected numbers.
- **fig4c:** BH p is 0.0324 (0.0322 in both earlier runs); with a penalty per ROI it is 0.0596, still above 0.05. It stays not reproduced, resting on the penalty choice.
- **fig4f:** the correlations don't use the mixed models and were the same in all three runs (r 0.2215).

**Other corrections:**
- README run times now match this run: about 31 minutes, of which 6 loading, 2 ridge models, 12 reduced models and 8 Figure 4 variants.
- Pre-stroke rewarded grasps are now given as 5868, of which 5772 have a full window. The fig2e text now says the grasp counts match the legend except for Rehab (2801 against 2802).
- Small number updates in the notes: figs4 8e-05, fig4a "at most 0.0043", the fig1h finger-bend p 0.042, one interval bound −1.020, and the per-ROI p in finding 8.

**Round 2 is recorded** under `verifications` for all 45 claims, with the verifier's reasons and my responses. No finding is rated critical and the verifier proposed no upgrades, so the round has no `findings` list; the `reviewed` field says this.

**Not done:**
- The fig1i-early question (whether the >5% session filter applies) stays with a reader in `questions/panzeri-2025.yaml`; the verifier raised nothing new for that file.
- The keypoint variant of figs3 is still not run, for the load-time reason already in the record. The verifier said this doesn't affect a conclusion.

Nothing is committed.
