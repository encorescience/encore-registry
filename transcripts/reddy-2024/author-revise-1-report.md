The round-1 revision of `reddy-2024-01` is done. Two outcomes changed from reproduced to partially reproduced, so the count is now 18 reproduced, 9 partial, 2 not reproduced and 1 blocked. The full re-run passed in 50 minutes with 0 check errors. Round 1 is recorded under `verifications`, and nothing is committed.

## Outcomes
The verifier was right that I had left out the paper's field-map unwarping when registering the functional images to the T1, without saying so. It is now the main analysis, and that is what changed these two:

- **`s2-activation`, now partial:** the right hand no longer has a large enough cluster in right S2. The outcome also depends on the neighbour rule, which the paper doesn't give.
- **`brainstem-clusters-distinct`, now partial:** right and left hand share 30 voxels, and right hand and right foot share 9 (the paper reports 1).

Without the unwarping, both are still reproduced.

**One disagreement:** the verifier gave `whole-brain-medulla-hands` as reproduced, and I kept it partial. My earlier reason relied on runs that no output shows, so I removed it. In the new maps the left hand has no voxel outside the stand-in region for the cuneate nuclei, under any cluster setting. Both registration variants do give reproduced.

## Added or corrected
- **Cluster threshold (B1):** every whole-brain claim is now shown with residual smoothness measured in functional space (adopted) and in MNI space. Eight claims change with that choice, and each says so.
- **Registration (B2, B3):** fit values are printed and images plotted for every subject. Group results are also given for two other ways of handling the distortion.
- **Outputs the verifier asked for:**
  - sizes of the deciding clusters
  - all 58 right-foot voxels in the medulla
  - brainstem voxels without a cerebellar label (23 of 289)
  - share of each thalamic nucleus that is active
- **Single-subject foot clusters (B7):** clusters are now formed before the mask is applied. No subject has a significant foot voxel in the medulla mask.
- **Text:** statements about earlier, unshown runs are gone. The cuneate stand-in is labelled as an assumption, and the atlases I looked for are named.
- **Dataset finding:** the evidence that the distortion correction was applied in the wrong direction is stronger. I kept its rating at major.

## Not done
- **Comparison with AFNI, FSL or tedana:** they can't be installed here.
- **More noise simulations:** still 200 per seed. All 1000 pooled give nearly the same thresholds.
- **Other registration seeds:** each would add about 13 minutes, so outcomes resting on a few voxels could still shift.
- **sub-10 foot voxel:** it now lies outside the right half of the mask, so I give no cluster size for it.
- **Questions for a reader:** none, because the verifier found no misreading that changes an outcome.
