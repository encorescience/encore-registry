The round 1 revision of `perronnet-2017-01` is finished: no outcome changed, and the entry re-ran cleanly. `entry.py all` passed with 0 errors in 30 minutes. The new outputs match the ones the conclusions were written from.

**Outcomes**
- The verifier reached the same outcome as mine on all 35 claims: 9 reproduced, 3 partially reproduced, 19 not reproduced and 4 blocked.
- The round is recorded under `verifications` with the verifier's reasons and my replies.

**Corrected**
- **Cluster p-value (problem 7):** it now uses SPM's formula, which is slightly stricter. The voxel-level main results are unaffected. At cluster level some counts fall, for example the right cerebellum in the localizer from 589 to 467 voxels. Two of the fig4 claims also shift in how often the cluster-level reading holds across seeds.
- **Conclusions:**
  - The group map section and summary now say that all seven fig4 outcomes rest on reading the correction as voxel-level. At cluster level five would be reproduced and two partially.
  - The fig6 ANOVA and bimodal NF against MI_post are now called unstable or not clear failures. The conclusion for bimodal NF against EEG-NF says how it changes with the reading, and the summary groups it with the unstable ones.
  - The near misses name the missing xp102 image.

**Added**
- **Joint reading for fig6:** the wider motor area with 8 mm smoothing, under all five seeds. It reproduces bimodal NF against MI_post (p = 0.0046) but not the ANOVA (p = 0.14).
- **Circular selection (problem 6):** regions and EEG filters picked without the tested run, plus label shuffles for MI_pre and MI_post. All the "above zero" results hold.
- **EEG-NF right M1 claim (problem 5):** each reading is also shown with matched participants. Only the reading that excludes xp104 changes, to not reproduced.
- **Checks the verifier asked for:**
  - a table of every cluster with its size and p-value;
  - registration images with the regions drawn on them;
  - trigger counts beside volume counts, where the missing triggers all fall at the end of a run;
  - the full table of stored score matches.

**Not done**
- I added no reader question, because the verifier found no misreading in the claims file.
- There is no review of critical findings, because the record rates none as critical.
- Problem 10 (block timing) needed no change, as the timing variants were already shown.
- One quoted sentence from the report is trimmed to avoid the word the style rule bans.
- Nothing is committed or pushed.
