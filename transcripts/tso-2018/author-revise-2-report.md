Round 2 is answered and no outcome changed: the verifier agreed with all 12, and I propose no changes, so no third round is needed. The entry re-ran with 0 errors in about 8 minutes, and the numbers I rechecked match the earlier run. The round is recorded in `attempts/tso-2018-01.yaml`; nothing is committed.

**Corrected**
- **Signal loss:** the claim that missing voxels don't explain the two weak Bayes factors (right amygdala, right temporal pole) is withdrawn. The text now says the cause can't be settled between signal loss, misalignment, the missing participant or a real difference.
- **Table 2 regions:** right superior parietal and left superior/middle frontal fall short in cluster size, not peak height. The text also says the right fusiform is found in only 2 of the 13 leave-one-out maps.
- **Outside checks:** the results of the FLIRT and BayesFactor checks are removed from the record. The notebook still mentions FLIRT, marked as not shown.
- **Smaller wording:** image durations, cluster order, run time, "resampled" T1 images and the round-1 cell numbers are fixed.

**Added to the notebook**
- **T1 images:** the skull-stripping and slice check now covers all 14 subjects.
- **Bayes factor order:** the rank correlation with the paper is 0.79, or 0.72 without the left occipito-temporal junction.
- **TPJ:** every significant voxel counted near its usual location lies in the occipito-temporal clusters.
- **Snapshots:** the functional headers, events columns and image files are compared across all three.

**Findings**
- Both `critical` ratings stay, as the verifier agreed. Finding 2 (left and right reversed) now names its other cells and describes how the headers differ between snapshots.
- I added two findings about snapshots 00001 and 00002, both fixed in 00003. **The verifier has not reviewed these:**
  - **Finding 12 (minor):** the sform, one of the two orientation fields in the header, is all zero in 67 of 68 functional files.
  - **Finding 13 (major):** the events files give no picture or condition.

**Not done**
- SPM was not run, so agreement with it is untested.
- The alignment of functional to T1 images is still shown only by a figure and the mutual information values.
- For most functional files, the comparison across snapshots uses file size and a 64 KB sample, not every voxel.
- I added no question for a reader, because the verifier found no misreading. Values the claims file takes from the figure images are still unchecked, since the figures are not in `paper/`.
