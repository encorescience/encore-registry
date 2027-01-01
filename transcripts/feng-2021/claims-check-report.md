**The claims file is ready for an attempt (`ready: true`).** I corrected one misread value and a few smaller points. The statements, sources, statistics and expected values otherwise match the paper.

**Checker result:** `claims/feng-2021.yaml: 39 claims, 39 quotes, 47 statistical values, 0 problems` (same before and after my edits)

**Changes**
- **`fig6a-rb-decreasing` and header N3:** the L.MOG peak was given as z = -13, with a remark that the paper might have a sign error. Table 1 prints z = 13, so I corrected the peak and removed the remark.
- **Header N3:** the slope analysis cluster sizes (1,359 and 738 mm³) are not multiples of 27 mm³. The 3 mm voxel size is now described as inferred from the peaks, not given by the paper.
- **Header, ROI analysis:** I added the atlas version, AAL2. The paper cites Rolls et al., 2015; that this is AAL2 is general knowledge, and the check entry says so.
- **`fig1c-accuracy-increases`:** increases at p < 0.05 but not p < 0.001, with all means in tolerance, had no outcome. That case is now partially reproduced.
- **`accuracy-no-group-difference`:** the criterion now says that open details O1 (trials without a response) and O2 (random effects) apply.
- **`rdm-ii-rb-correlation`:** "almost identical" said more than the paper, so it now reads "correlated almost at the ceiling".
- **`fig4c-ii-brain-behaviour`:** the paper does not say which blocks the accuracy covers. This is now open, with two readings: the same two blocks, or all six. It also affects the two other Figure 4C claims.

**Coverage:** each main finding has a claim, and none comes from outside this paper. The strategy counts (N1) and the FDR correction over 18 tests (N2) hold when recomputed.

**Still open**
- **Supplement:** Figures S1 to S6 were not supplied. The `figs4` and `figs5` claims rest on the Results text, and the regions of `figs5b-sound-activation-decreases-ii` are read from the Discussion.
- **Putamen interaction:** the paper calls it significant at q = 0.067 without a threshold that allows it. Uncorrected p < 0.05 is this file's choice.
- **Block effect in the ROIs:** the paper reports decreases in both groups, but also increasing frontoparietal activation in RB learners. The change per group is reported and does not decide the outcome.
- **Imaging methods:** the paper leaves four details open, and the file names readings for each:
  - the voxel threshold for every map except Figure 5
  - the factorial model
  - the searchlight radius
  - how two blocks are combined

Nothing was committed or pushed.
