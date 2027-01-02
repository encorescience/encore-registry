The round-2 revision of `epp-2025-01` is finished. Both notebooks ran in full (37 and 8 minutes), `entry.py check` gives 0 errors, and nothing is committed or pushed.

## Outcomes
No outcome changed: 38 claims are reproduced, 20 partially reproduced and 5 not reproduced. The verifier agreed with 62 of 63.

The verifier asked for one rule for choosing between readings. I applied the claims file's own rule: a claim is reproduced if it passes under any listed reading at its own seed. Three claims recorded as partially reproduced would then be reproduced, so I entered that under `proposed` for round 3:
- **`fig2d-auditory-clusters-opposed`**, the one disagreement: passes with the voxelwise baseline at all five seeds.
- **`fig4b-mixed-voxels-cmro2-rises`**: passes in one direction at all five seeds, with a ratio of 1.01.
- **`fig2d-cmro2-in-clusters`**: passes at the claim's seed and one other. The verifier called partial fair here.

## Added
- **Stored semi-quantitative maps:** they appear to share a BOLD series with the stored first-level maps, and that series is not in the dataset. Smoothing the deposited BOLD explains only part of the difference. This also covers the four subjects flagged twice.
- **Fig. 5d:** combining computed classes with stored changes does not reproduce it.
- **`sub-p067`:** without this subject, the positive share in `fig3c-discordant-shares-calc` is 27.7%, just below the 27.9% limit. That outcome holds by a small margin.
- **Critical findings 2 and 3:** I added the missing tests. The CMRO2 files of `sub-r073` and `sub-r074` are unaffected, and the corrected map of `sub-p029` is consistent with its own inputs. All three critical ratings stay.
- **Plots:** I added or redrew every plot the report named and looked at the changed ones.

## Corrected
I fixed all the sentences the report listed, in the notebook, record and README. That includes my wrong round-1 reply on low-signal voxels. The Fig. 5d assumptions now say that the figure's own evidence favours the stored maps.

## Not done
- **Still open:** which BOLD series the stored maps came from, and which OEF is right for `sub-r076` to `sub-r079`. The dataset cannot settle either; the first is recorded as a question for the authors.
- **Control study:** distortion correction is still absent, as already stated there.
- **Blocked command:** one deletion of my own temporary files was refused, so they remain in the temp folder, outside the repository.

`git status` also lists untracked names such as `.bashrc` and `scripts`. These are sandbox placeholders and should not be committed.
