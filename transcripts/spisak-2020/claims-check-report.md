**Checker:** `claims/spisak-2020.yaml: 27 claims, 26 quotes, 116 statistical values, 18 problems`. All 18 are values printed only in the supplement. With the supplement's text added, it reports 0 problems.

I also read the supplement and the authors' scripts at the commits the file cites. I opened no data or result files.

**Changes, by claim**
- **`study1-pain-sensitivity-range`, `studies23-pain-sensitivity-range`:** z-scoring on the 35 kept participants is now only a variant. Supplementary Table 1 gives them a mean of 0.008, and it would be 0 under that reading.
- **`fig2c-external-validation-study2`:** explained variance is now scikit-learn's `explained_variance_score`. The paper's own MSE, mean and SD rule out the other two readings (22 to 27% and 13 to 17.5%, against the reported 18.1%).
- **`fig2d-external-validation-study3`:** it has the same correction, but one alternative still fits and stays as a reading.
- **`study1-motion-exclusions`:** I added the missing source for "none excluded for pain thresholds" and put it in the outcome rule.
- **`fig2b-internal-validation`:** I added the p-value for the mean absolute error, and a variant at the paper's hyperparameters.
- **`study1-optimal-hyperparameters`:** the code's exhaustive grid, which differs from the Methods, is now a variant.
- **`fig3-key-nodes`:** Table 2 gives index 36 to two regions, so the habenula parcel must be confirmed by its label.
- **`table1-study1-no-confounds`, `table1-study2-no-confounds`, `table1-study3-no-confounds`:** `n` for the menses rows is now the women with a recorded day. The Study 1 claim also gives the log transform of the cold and warmth detection thresholds, and the day of counting.
- **`table1-study1-largest-effects`:** "largest" is now "considerable", as the paper says. The paper's own 0.089 failed the partial rule's bound of 0.09, so the rule now applies after rounding.
- **`table1-studies23-largest-effects`:** it had no criterion, so I added one.
- **`suppfig6-threshold-correlations`, `suppfig8-shared-component`, `suppfig15-robust-to-dropout`:** I clarified the permutation details, a sign rule that is our choice, and which regions are dropped.
- **Header:** I listed four more inconsistencies in the paper.

No main finding lacks a claim, and no claim comes from another source.

**Still open**
- **`ds002609` (Study 2):** the claims cite it, but the paper names only ds001900. If it is the authors' deposit, it should be listed in `papers/datasets/spisak-2020.yaml`.
- **Study 3 centring:** the code centres the scores and the paper does not say so.
- **CompCor components:** the Methods say 6 and the code uses 5.
- **Undefined in the paper:** how the "almost half of the variance" share is computed, which region is the dlPFC, and which women are in the menses analysis.
- **Not supplied:** the Source Data file and the main figure images, so Figures 2 and 3 were checked from legends and text only.

**Ready:** yes, `ready: true`. Only the claims file was changed, and nothing was committed.
