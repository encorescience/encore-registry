**Checker result:** `38 claims, 35 quotes, 54 statistical values, 0 problems`. It was also 0 problems before my edits, with 37 claims.

I read the whole paper and supplement, the linked code at the cited commit, and the figure pages. Nothing is committed, and I did not open the dataset.

## Changes by claim
- **Opening comment:**
  - Added the EBRAINS instance the paper cites for its data.
  - The interval printed for TE in the Poc model (-3.88 to 4.89) fits neither direction. It is now described as a likely misprint; before, it was put down to the reversed scale.
  - Noted that several learner bars in Figure 2E and 2F are not the sums of the Table 2 coefficients.
  - Listed the nH:TE terms as not claimed.
- **`fig2e-optimal-choice-trial`:** added the missing interval for TE:L1.
- **`rt-longer-with-consequence` (new):** the abstract's headline reaction-time finding, stated for all participants, had no claim. The paper gives no test for it, so it is judged on direction. `fig2f-rt-trial` now points to it.
- **`figs1a-size-before-learning`:** non-learners are now explicitly left out. One of the two strategy-assignment readings cannot produce the figure's bars, so it is kept only as a variant.
- **`figs1b-nonlearners-order`:** both readings contradicted Supplementary Figure 1b. I replaced them with two that the figure allows.
- **`figs1-nonlearners-choose-larger`:** the stated 4 of 6 is now an expected value. Any other majority counts as partial.
- **`figs3b-nh1-faster-after-nh2`, `figs3c-nh2-faster-after-nh1`:** the split is now fixed by which horizon came first. This matches the 15 and 11 points in Supplementary Figure 3b.
- **`fig9b-initial-bias`:** participant 3's bias is now called stronger than participant 2's, which is the comparison the paper makes.

## Still open
- Supplementary Figure 3c shows 11 participants in the "after" group, where Supplementary Figure 2 gives 15. The paper does not explain this.
- The paper never says how trials are assigned to the size, location and order strategies, so those readings are the file's own.
- The paper contradicts itself in three places. The criteria name both values or say which is followed:
  - the learning rates of participants 1 and 3
  - participant 2's learning time
  - the block fitted for participant 2
- The tests behind Figure 2C and 2D are not named. The degrees of freedom are inferred, and the recomputed p-values agree only roughly with the printed ones.

**Ready for an attempt:** yes (`ready: true`). The open points are recorded under `checks`.
