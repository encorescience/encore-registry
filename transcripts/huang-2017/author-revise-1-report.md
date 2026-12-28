I worked through all nine of the verifier's problems and re-ran the entry: it passes the checks, the notebook runs in 23 min, and every conclusion matches the new numbers. Nothing is committed.

**Outcomes.** None changed.
- **fig7-literature-slopes:** I kept it partially reproduced and recorded the verifier's disagreement (it gave not reproduced). With the release question settled (below), both means across subjects are within tolerance under every reading. Only P03's field slope is outside (0.848 to 1.095). The criterion defines only "reproduced", and the protocol's "partially reproduced" fits a result that holds in part.
- **individual-anatomy-matters:** still reproduced, now marked as resting on an assumption (the registration between subjects). It holds with pairs chosen in MNI coordinates (t(89) = 3.11 to 3.92) and fails with pairs in voxel coordinates (t(89) = 0.43 to 0.85).
- **The 14 claims blocked as too large:** I kept `too_large`, not the verifier's "other: run time". The protocol uses `too_large` when the estimate is over the notebook limit, and it is: the paper's search would take about 49 hours at 1 mm and about 3.3 hours at 2 mm, against 60 minutes. The estimate is now in the notes and the notebook.

**What I fixed or added**
1. **Nominal reading (problem 1):** pairs are now always the closest electrode within the radius, and only the divisor changes to 10 or 5 mm.
2. **Which release (problem 2):** the paper's two field SDs, the only numbers that come from the recordings alone, match the current release (0.0593 and 0.0658 V/m). No reading of the earlier release matches, because all its voltages are exactly half. Every claim is now judged on the current release, with the earlier one shown as a variant. The undocumented factor of two is a new major finding (number 6) with its own cell.
3. **Registration (problem 3):** the affine between voxel and MNI coordinates now drops outliers and refits, which removes P06's electrode 40.5 mm off. The notebook shows:
   - the fit residuals;
   - where carried-over electrodes land: about as close to the other subject's brain as each subject's own electrodes are to its own (median 1.3 against 1.6 voxels);
   - the registration-matched control for every pair reading: it still favours the subject's own model with MNI pairs (p = 0.021 to 0.027) but not with voxel pairs;
   - a Fisher z version of the test.
4. **Pair counts (problem 4):** a new cell checks them for fig5e and fig5fg.
   - For P03, MNI pairs counted per electrode give 48, within 45 ± 4.5.
   - No reading gives the pooled cortical 405 (counts run from 135 to 591).
   - The depth count is within 164 ± 16.4 under two readings (176 and 180).
   - Both claims stay blocked because their correlations need the optimized models.
5. **Variants carried through (problem 8):** the Corrected segmentations (now all seven, including P014 A, C and D) and the base-0 variant now feed the three numbers fig7 tests. No reading of the 96 puts all three in.
6. **extended-fov-better (section C):** the MRIs do mark the original field of view. A plane fits its lower edge to 0.31 voxels or less in eight subjects, and P04 shows none, as the paper says. But in six subjects the occipital pad of the original models sits below that edge, so the paper's truncated model can't be rebuilt for its 11 montages, and the claim stays blocked. I ran a variant on the nine montages where it can be built: the full model predicts magnitude better (p = 0.046 or less) but not distribution (p = 0.11 or more). The unmarked pasted voxels are a new minor finding (number 7).
7. **Record:** the questions for the paper's authors gained two (how electrodes were carried between subjects, and where the pad went in the truncated models). The missing-data finding now points at a cell of its own. Round 1 is recorded under `verifications` for all 25 claims, with the verifier's reasons and my responses.

**Not done**
- **Conductivity search:** not run, for the time reasons above.
- **Questions file:** no question was added to `questions/huang-2017.yaml`, because the verifier did not report a place where the claims file misreads the paper.
- **Problem 9:** this needed no change. Reading distances in MNI space is one of the readings the claims file names.
