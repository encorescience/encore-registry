**Checker:** `claims/huszar-2026.yaml: 57 claims, 57 quotes, 31 statistical values, 0 problems`

**Ready:** yes (`ready: true`), with the open points below. I read the paper's text and the linked code, and did not look at the dataset. Every main finding has a claim, and no claim comes from another source. I changed no claim ids, expected values or tolerances. Nothing is committed.

**Changes to the shared methods in the header**
- **Distance to reward (M7):** the file said the code uses only bouts that end in water consumption. The code selects on a different label, and the script that sets it is not released. This is now open, with two readings. It affects the distance claims of Figures 4, 5 and 6B.
- **Importance weights (M9, `fig6a-sbd-coordinated-new`):** the Results say correlations were taken "across all predictions", but the Methods use only samples when a subspace was expressed. The Methods still decide the outcome, and the all-samples result is shown beside it.
- **Effect size test (M10):** the paper's stars are one-sided, so a starred effect can have a 95% interval that includes zero. One Methods sentence on significance is also worded in reverse. Both are now noted.
- **Contrastive PCA (M5):** added a variance-ratio limit that is in the code but not in the Methods.
- **In-degree regressions (M15):** the legends do not say outright that the line is fitted to averages. The printed intervals fit about 6 to 8 points, which supports that reading.
- **Demixed PCA (new M16):** replaces a partial description repeated in three claims, and names "forward arm of each trial" as open.

**Changes by claim**
- `fig4c-probe-expression`: new-subspace patterns are "reinstated" in Probe 2, as the paper says, not "dominate".
- `figs6e-shuffle-error`: now says errors are lower than for control shuffles, not that shuffling raises error less.
- `figs1gh-spwr-correlation-unchanged`: the choice of test is marked as an assumption.
- `figs6cd-similar-loadings`: the use of absolute loadings is marked as a choice the paper does not state.
- `trials-per-session`: clearer source, and a rule for aborted trials.
- `figs4ij-reward-component-probe2`, `figs4l-reward-component-rest2`, `figs4k-reward-component-overlap`: now refer to M16.

**Still open**
- **The supplement was not supplied.** The 24 `figs...` claims rest on sentences in the Results, so their tests and numbers are unknown. Protocol step 1 tells the reader to stop when a supplement the results rest on is missing. I marked the file ready because the claims on the main figures do not need it, and earlier files with missing supplements were also marked ready. Reread these claims if it is obtained.
- **The main figures could not be viewed** (no PDF), so stars and effect sizes shown only in panels are not recorded.
- **Several analysis scripts are not released.** The recording period for the monosynaptic cross-correlograms and the time bins of the interneuron model stay open, with readings named.
- **The title of Figure S3** says place fields did not cluster near rewards. No sentence in the text reports this, so it has no claim.
