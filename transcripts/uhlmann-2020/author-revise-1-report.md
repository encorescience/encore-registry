Round 1 is answered and recorded for `uhlmann-2020-01`. No outcome changed: 23 claims stay reproduced and 2 stay blocked, and the verifier agreed with all 25. `entry.py all` finished with 0 errors, and I checked the main numbers behind the conclusions against the new run. Nothing is committed.

**Added**
- **Partial test of `table1-active-over-passive-none` (problem 2).**
  - The verifier's √2 approximation tracks the deposited map (r = 0.997) but gives T values a third too small.
  - I fitted the two coefficients to the maps instead, and the fit matches the deposited passive over active map to 0.000002.
  - In the 26,595 voxels where both baseline maps have a value, the largest T for active over passive is 2.805, below the 3.185 threshold.
  - This does not contradict the claim. It stays blocked because the contrast is unknown in 68.6% of the atlas voxels.
- **AAL atlas releases (problem 10).** Every region an outcome uses has the same voxels in both releases.
- **Requested printouts.** The notebook now shows all files in the three zips, the readme's column and slope definitions, the package versions, and excluded trials against missing durations. Reading the readme added `pypdf` to the locked requirements.

**Corrected**
- **`slope-no-effects` (problem 1).** The text now says the absence of a hand identity effect is not stable to the fit. On the standard deviation, the paper's own definition of slope, one of the two refits gives F = 4.39, p = .048.
- **`passive-over-active-visual-areas` (problem 3).** The text now says the outcome rests on one voxel in the left cuneus, and that a minimum of 5 or 10 voxels would make it partial.
- **`fig5b-interaction-pattern` (problems 5 and 6).** The text now gives the five clusters where the other hand shows no suppression, and states the two assumptions the claims file asks for.
- **Smaller fixes.** I corrected the helper's docstring, the statement that active over passive could not be examined at all, and finding 1. The summary, README and notes match.

**Not done**
- **Problems 4, 8 and 9** needed no change, because the notebook and notes already reported them.
- **`table1-self-over-other`** has no partial test, because the baseline maps average over the two hands.
- **The group model** cannot be rerun without participants' images.
- **Reader questions:** none added, as the verifier found no misreading of the paper.
- **Critical findings:** none in the record, so round 2 has none to review.
