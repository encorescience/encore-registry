The round-1 revision of `callaghan-2014-01` is done. One outcome changed, and one disagreement with the verifier is kept and recorded. The entry re-ran from a clean environment in 380 s with 0 check errors. The numbers printed before are unchanged wherever the method stayed the same, and the conclusions match the new outputs.

**Totals:** 26 reproduced, 8 partially reproduced, 3 not reproduced, 5 blocked.

## Outcomes
- **`hippocampus-no-r2s-increase`: changed from reproduced to not reproduced.** The criterion counts any significant voxel, and its tests cover both the grey and the white matter mask. Limiting it to grey matter was my own choice, made after seeing the result. The miss is marginal: one white matter voxel.
- **`genu-not-splenium`: kept as reproduced, resting on an assumption; the verifier gave partial.** Within 15 mm of the midline, neither outline of the callosum has a significant splenium voxel in the cited slices. With the whole JHU label the claim would fail, and the notes say so.
- **`fig6-r2s-decrease`: still partial, on that same assumption.** With the whole JHU callosum it would be reproduced, but `genu-not-splenium` would then fail.
- **`fig7-mt-decrease-white-matter`: still partial, but no longer resting on an assumption.** The JHU corticospinal tract now extends beyond the brainstem, and every set of outlines gives the same result.

## Added or corrected
- **Missing area:** `Vermis_1_2` had no voxels left out, so its absence is not caused by the masking.
- **Red nucleus and substantia nigra:** a new plot shows both outlines on this cohort's R2* map. Moving the red nucleus outline by up to 3 mm never gives the paper's values.
- **Callosum:** rates and voxel counts are now shown at five widths.
- **Khalil comparison:** the measured values now come from the 93 youngest people, as the criterion requires.
- **Smaller points:**
  - Shares of tested voxels are given alongside shares of the full mask.
  - My own choices are listed in one place.
  - The circular averaging in Figures 5 and 8 is stated.
  - The spread of head positions is shown.

I looked at the three plots I added or changed.

## Not done
- **WFU atlas:** the red nucleus and substantia nigra labels were not compared with the WFU toolbox's own file, because no pinned public copy was found.
- **Head position:** there is no raw image in the dataset to check it against.
- **Reader questions:** none were added, as the verifier found no misreading in the claims file.
- **Finding ratings:** none is rated critical, so there are none to review in round 2.
