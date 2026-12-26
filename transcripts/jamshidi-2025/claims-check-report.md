**The claims file is ready for an attempt** (`ready: true`). I changed no claim ids, statements, quotes or expected values.

Checker's result line: `claims/jamshidi-2025.yaml: 16 claims, 16 quotes, 12 statistical values, 0 problems`

The statements, sources, statistics and expected values match the paper. Every main finding has a claim, and none comes from outside the paper. I also read the 2020 LEAPD code the file cites. It supports the details I checked: the filter, the distance and index calculation, the channel combination and the search limits.

**Changes, by claim**
- **Header, `fig1f-fcz-truncation`, `fig1f-p5-truncation`, `oos-five-channel-accuracy`:** many hyperparameter tuples can tie on accuracy, and the paper gives no tie rule. This is now open detail O7. It follows the 2020 code, which keeps the first maximum.
- **`oos-five-channel-accuracy`, `corr-out-of-sample`:** the file did not say which source of tuples the paper best supports. It now names the printed tuples if the dataset marks the training set, and a new search on each training set if not.
- **`oos-five-channel-accuracy`:** the printed tuples for PO4 and CP4 are the same as in the 44-patient analysis, so they may not come from the training 30 alone. The file now says so.
- **`oos-five-channel-accuracy`, `fig2cd-oos-five-channel-auc`:** the "partially reproduced" rule could not be applied to a single marked split, so I added that case. The 95% and chance bounds are now labelled as the file's own.
- **`corr-adjusted-for-covariates`:** I added a third reading of "each correlation value", the seven channels named just before that sentence, and listed the open details that apply.
- **`table1-no-difference-duration-ledd-sex`, header:** the Results print levodopa dose and sex with the two groups in swapped order. Table 1's assignment is used.
- **Header:**
  - The paper does not name the accuracy maximized inside the training 30.
  - The printed 93.33% equals 28 of 30, which is not possible with 44 patients.

**What remains open**
- The paper does not identify the 22 living patients in the balanced set or the training 30. Unless the dataset marks them, the EEG claims that use these sets rest on random draws.
- The paper gives no bound for "strong" (the file uses at least 65.4%) or "virtually unchanged" (within 10%).
- Two negative median correlations count as partial reproduction of `corr-out-of-sample`, which is weak evidence with 7 patients.
- The figures were not available, so the truncation values for CP4, PO4 and P2 are not claimed.
- I did not recheck the header's remarks on the archive's description and the lab's Datasets page.
