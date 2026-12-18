I checked `claims/chen-2018.yaml` against the paper and corrected it. It is fit for an attempt.

**Checker result** (after my edits): `claims/chen-2018.yaml: 39 claims, 38 quotes, 79 statistical values, 0 problems`. It also passed before the edits, with 78 values.

**Changes, by claim**
- **fig1k-directionality**: the pass band of p between 0.01 and 0.1 was chosen by the claims writer, not the paper. The criterion now says so.
- **fig2b-quadrant-bias**: the Figure 2B legend does not say what "total time" covers. Two readings are now named: the time between the third and fourth rewards, or the whole trial. The paired post hoc t-test is marked as an assumption.
- **fig2d-performance-improves**: the statement no longer says the path became more direct after the beacon faded. The paper only says the mice still reached the fixed location once it was unmarked.
- **dmec-cell-counts**: the quote now includes the head-direction counts that the statement gives. The Discussion reference is corrected from paragraph 4 to 5.
- **figs3-1-directionality-near-walls**: the paper reports no test here, so the correlation, the median split and the tests are marked as assumptions.
- **fig4e-grid-scale-larger-vr**: the paper gives the 1.42 factor over 6 mice, so a mean over cells is now only a side result (variant), not a reading that can pass the claim.
- **figs4-2ab-place-trial-order**:
  - Added the two first-20-min directional interactions from the legend.
  - The criterion now tests that the spatial information and field size interactions are absent, which "irrespective of trial order" states.
  - Noted that 84 degrees of freedom for 85 cells fits the reading where each cell is compared across both trial orders.
- **figs4-2cd-grid-trial-order**: removed a directional-information statistic that the statement does not cover.
- **figs5-1d-hd-relative-tuning**: the 45 degree bound is marked as chosen by the claims writer.
- **fig6-rotation-followed**: the tolerance was 0.7, which for a count of 7 means an exact match. It is now 7, matching the 0 to 14 range the criterion already gave a reason for.
- **fig7-theta-speed-slope-reduced-vr** and **fig8a-theta-cells-faster-than-lfp**: the paper names no test, so the paired t-tests are marked as assumptions.
- **fig7-rate-speed-slope-similar**: the source is corrected to Discussion paragraph 4, where the quoted sentence is.
- **fig8de-phase-precession-slope**: the statement says precession is present, so the criterion now checks it (mean slope negative, an assumption). It also cites the Figure 8B legend for how fields are separated.

**Still open**
- The paper gives two counts for where the 154 place cells came from: seven mice in the Results, 11 animals in Figure 3, figure supplement 1.
- The finding that mice ran parallel to the walls more in VR, less so with experience (Figure 1, figure supplement 2), has no claim. The paper gives no measure or test for it.
- Many tests are not named in the paper. They are read from the degrees of freedom as paired t-tests or repeated-measures ANOVAs, or assumed to be unpaired for the 60 cm against 90 cm comparisons. These stay readings.

**Ready**: yes. The checks entry has `ready: true`. Nothing is committed.
