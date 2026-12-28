**Verification report, round 1: Uhlmann et al. 2020 (doi:10.1002/hbm.24958), Zenodo 2621302**

The claims file has 25 claims. I judge 23 reproduced and 2 blocked.

The map and eigenvariate claims rest on the authors' own processed outputs. For those, "reproduced" means the deposit agrees with the paper, not that the images were reanalysed.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig3b-threshold-agency | reproduced | Cell 20: active 228.8 ms, passive 183.1 ms, F = 20.7625, p = .0002, all within tolerance. The direction and p < .05 also hold in both refits (cell 21). |
| fig3b-threshold-agency-self | reproduced | Cell 20: 222.9 and 184.6 ms, F = 7.524, p = .0119. Both refits stay within tolerance (F = 7.10 and 8.25). |
| fig3b-threshold-agency-other | reproduced | Cell 20: 234.7 and 181.6 ms, F = 23.599, p = .0001. |
| threshold-no-hand-identity-effect | reproduced | Cell 20: F = 0.185, p = .671. The refits give p = .62 and .60. |
| threshold-no-interaction | reproduced | Cell 20: F = 0.986, p = .332, interaction −14.9 ms. The refits give p = .32 and .21. |
| slope-no-effects | reproduced, with a caveat | Cell 29, deposited slopes: p = .398, .125 and .320, matching the paper. One refit check, the standard deviation under reading (b), gives hand identity p = .048 (problem 1). |
| movement-duration-no-difference | reproduced | Cell 31, all logged durations: 1,228 and 1,239 ms, \|t\| = 0.214, p = .833. Valid trials only give p = .820. Only the fMRI session has durations. |
| ownership-rating-self-higher | reproduced | Cell 34: 7.61 and 4.83, t(22) = 3.959, p = .0007, d = 0.83. |
| tables1-hands-distinguishable | reproduced | Cell 34: 2.739 and 1.696, within tolerance. |
| prep-threshold-no-effects | reproduced | Cell 37: p = .201, .390 and .177. Both refits are also nonsignificant. |
| prep-slope-no-effects | reproduced | Cell 38: p = .362, .157 and .184. All variants are nonsignificant. |
| figs1-prep-threshold-direction | reproduced | Cell 37: 201.3 and 184.1 ms, active higher, both within tolerance. |
| table1-passive-over-active | reproduced | Cell 40: all four clusters and both extra maxima are at 0 mm distance, with identical T and size. |
| passive-over-active-visual-areas | reproduced, at the margin | Cell 43: 14 of 14 regions have voxels, but left cuneus has 1 (problem 3). |
| table1-active-over-passive-none | blocked: data_missing | The only agency map is one-sided and thresholded (cell 10). A partial test is possible (problem 2). |
| table1-other-over-self | reproduced | Cell 46: three clusters with exact T and size. The first has 52 hippocampal, 12 amygdala and 7 parahippocampal voxels. |
| table1-self-over-other | blocked: data_missing | No self over other map is deposited. The other over self map is blank below threshold. |
| table2-interaction-parietal | reproduced | Cell 49: three clusters, exact T and size. |
| table2-interaction-frontal | reproduced | Cell 49: four clusters, exact T and size. |
| table2-interaction-temporal | reproduced | Cell 49: T = 4.17, 89 voxels, exact. |
| interaction-not-in-sensory-areas | reproduced | Cell 51: none of 39 local maxima lies in a listed region. Two voxels reach the right middle occipital region (T up to 3.298). The right superior temporal maximum (T = 3.34) is shown, as the criterion asks. |
| fig5b-interaction-pattern | reproduced | Cell 53: passive minus active is positive for self and larger than for other in 8 of 8 clusters. |
| figs2-overlap-with-agency | reproduced | Cell 56: 89.96, 86.45, 66.76, 35.71, 28.90, 8.64 and 2.83%, all seven within tolerance. |
| figs2-no-overlap-with-other-over-self | reproduced | Cell 58: 0 shared voxels. |
| tables2-precentral-over-baseline | reproduced | Cell 61: left precentral maxima at the printed coordinates, T = 12.77 and 12.95. |

No claim involves a selection with a chance level.

**Archive check for the blocked claims.** The Zenodo API lists five files and one version:
- three small zips (442,679, 5,460 and 344 bytes)
- `readme.pdf`
- a video zip

A 443 kB fMRI zip cannot hold participant-level images for 23 people, which supports the notebook's statement.

## B. Problems

1. **[affects a conclusion: caveat on slope-no-effects, outcome unchanged]** Cells 16 and 29.
   - The paper defines the slope as a standard deviation. The deposited slopes, which reproduce its F values, are derivatives at the threshold.
   - Under reading (b), the standard deviation gives hand identity F = 4.391, p = .048. Under reading (a) it gives p = .086.
   - The claims file makes the deposited fits decisive and refits a check, so "reproduced" stands. The conclusion must report the p = .048 result and the mismatch in definition.

2. **[affects a conclusion: scope of the block on table1-active-over-passive-none]** Cells 9, 10 and 44.
   - The notebook says the reverse contrast cannot be read from the maps, but it does not try the two baseline maps.
   - Under reading (a), with equal and independent errors, active over passive is about (T_active − T_passive)/√2 wherever both maps have values.
   - This approximation can be calibrated on the passive over active map. It could contradict the claim, but it could not confirm absence across the brain, so the claim stays blocked.

3. **[affects a conclusion: strength of passive-over-active-visual-areas]** Cell 43.
   - The outcome depends on one voxel in left cuneus (0.1% of the region). Left superior occipital has 7 voxels and left inferior occipital has 9.
   - With a minimum of 5 voxels the count is 13 of 14, which would be partial.
   - The criterion allows any voxel, so the outcome holds, but the counts should be stated with it.

4. **[does not affect a conclusion]** Cells 15 and 21. Under refit (b), F for agency (24.06) and for agency in other trials (28.17) falls outside the 10% tolerance. No single reading matches all the deposited fits. Each fMRI-session fit is within 1.4 ms of one reading or the other, so the authors' fitting options remain unknown.

5. **[does not affect a conclusion]** Cell 53. The pattern holds, but in five of eight clusters passive minus active is negative for the other hand. In the right middle temporal cluster this reversal has p = .026. "Suppression" is therefore not present for the other hand there. The self over other direction follows from how the clusters were selected, as the claims file says.

6. **[does not affect a conclusion]** Cell 53. The claims file requires two stated assumptions: which images the eigenvariates came from, and that they are unadjusted. Neither appears in the cells I was given. The deposited eigenvariates are the authors' own, so the notebook did not make these choices.

7. **[does not affect a conclusion]** Cell 31. Of 2,208 trials, 120 have no logged duration, although only 18 are marked as excluded. The paper describes the durations within the preparatory session, but the exact match comes from the fMRI session.

8. **[does not affect a conclusion]** Cell 18. One deposited preparatory fit (participant 4, passive other) includes a trial marked as excluded. The refits without it give the same outcomes.

9. **[does not affect a conclusion]** Cell 37. The deposited preparatory active mean is 201.3 ms, while the supplement prints 200 ms. This is within tolerance but is not a rounding match.

10. **[does not affect a conclusion]** `uhlmann.py` docstring. It says AAL2 is run wherever the outcome could depend on it. The notebook shows it only for the visual areas, not for the hippocampal, sensory or precentral checks.

11. **[does not affect a conclusion]** Cell 15. The refits use the Python port of Psignifit 4, not the MATLAB toolbox the paper used, and no package version is printed.

12. **[does not affect a conclusion]** Claims file.
    - `tables1-hands-distinguishable` has no criterion, so I applied its expected values and tolerances.
    - GROUP MAPS says reading (b) "is run and shown", which the deposit does not allow. Cell 5 says so.
    - I found no misreading of the paper in the passages I checked.

**Code checks that passed**
- `anova` matches a classical sum-of-squares ANOVA on synthetic data.
- `clusters` and `find` behave correctly on a synthetic map.
- `fit_one` recovers a known threshold of 200 ms and standard deviation of 80 ms under both readings. It also reproduces the notebook's values for two real count patterns.
- All 73 rows of `REPORTED` match the paper's text.
- T for p = .001 is 3.185 at 88 degrees of freedom and 3.218 at 66.
- Units are consistent. There is no training and test split, so leakage does not arise.

## C. What I could not check

- **Preprocessing, group model, cluster-extent simulation and eigenvariate extraction.** These need participant-level images, which are not deposited.
- **Contents of the zips.** The archive's listing endpoint for zip contents returned 403. Cell 10 prints only `.nii` names. Printing all of `data["files"]` would show whether an image in another format was missed.
- **Column codes and the slope definition.** They are cited from `readme.pdf`, which I did not download. Printing the relevant passage would settle this. The exact match of the condition means supports the codes.
- **Active over passive from the baseline maps.** To run the partial test in problem 2, the notebook would need to show:
  - the number of voxels where both baseline maps have values
  - the calibration against the passive over active map
  - the largest T and largest cluster of (T_active − T_passive)/√2
- **`docs/protocol.md` and `docs/archives/`.** Neither was in my directory, so I followed the instructions as given in the task.
- **The author's stated outcomes.** They were removed, so I cannot say whether the caveats in problems 1 to 3 are already disclosed.
