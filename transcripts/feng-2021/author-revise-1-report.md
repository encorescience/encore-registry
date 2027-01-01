The round 1 revision of `feng-2021-01` is finished. All 39 outcomes now match the verifier's: 18 reproduced, 11 partially reproduced and 10 not reproduced. The full run and the entry check both passed with 0 errors. A second full run gave the same numbers apart from timings, and nothing is committed.

**Outcomes changed**

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig3b-feedback-group-by-block` | reproduced | partially reproduced | The five-degree F test finds 3 of 9 regions. The straight-line contrast finds all 9, but its weights were my assumption and 20% of null datasets pass it. |
| `fig4b-rsa-profiles` | reproduced | partially reproduced | In the left IFG the result depends on how the region's fit is computed. |
| `fig4c-ii-brain-behaviour` | not reproduced | partially reproduced | The criterion accepts any combination of readings, and one supports three of the four correlations. |
| `fig4c-rb-no-brain-behaviour` | reproduced | not reproduced | Under that same reading, RB learners also show a significant correlation (r = 0.429, p = 0.018). |

**Added**
- **Cluster correction:** null datasets made by permutation. They show that the group clusters for sound activation are not evidence of a group difference.
- **Regions:** voxel counts for every region hit, coverage of the deposited clusters, and whole-atlas regions for Figures 4B and 4C.
- **Readings not run before:** the 80-trial RDM, single blocks, and the ROI model with block as a number.
- **Other checks:** registration overlays and Dice values, separate intensity and movement outlier counts, and a comparison of the strategy models with the deposited fits.
- **New finding:** the paper's one-degree contrasts over blocks give false clusters in 20 to 27% of null datasets.

**Corrected**
- The "% signal" axis label now says arbitrary units.
- The ROI conclusions now say that the choice of model decides the outcome.
- Notes, deviations, findings and the README follow the final numbers.

**Not done, and why**
- **Supplement:** Figures S1 to S6 are still unavailable, so the strategy model forms remain assumed.
- **Main analyses kept:** the log RDM stays because the Methods name it, and the sound-activation group test stays because the criterion asks for it. The alternatives are shown beside them.
- **Normalization:** it is still my substitute for SPM12, listed as a deviation.
- **Question file:** none was written, because the verifier found no misreading that changes an outcome.
- **Repository tests:** I could not run them because `pytest` is not installed here. I changed nothing in `tools/`.

**For round 2:** one RB correlation in the single-RDM reading sits right at the threshold. It was p = 0.051 in the first run and is 0.046 now, and the conclusion says so. The outcome does not depend on it.
