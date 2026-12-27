**Checker:** `claims/abramson-2023.yaml: 16 claims, 16 quotes, 8 statistical values, 0 problems` (same result before and after my edits).

I checked every claim against the paper text, eLife's XML (equations and author response) and the MATLAB code at the cited commit. I did not open the dataset or the repository's results files.

I recomputed what the paper's own numbers allow:
- The four cell counts give χ² = 75.11 without continuity correction.
- The p-values for χ² of 5.7 and 2.38 agree with the paper.
- The two Kolmogorov-Smirnov p-values (0.975 and 0.675) are what a test on 10 against 10 bar heights gives, as the file says.

All main findings have a claim, and none comes from outside the paper. No expected value, tolerance, statistic, quote or id changed.

**Changes, by claim**
- **Header:** added a contradiction. The paper calls 16 s the shortest run, but the code's 525 cm sessions would last only 10.7 to 15 s.
- **`cells-analysed`:** later claims did not say which selection reading they use. All combinations are now run. Where outcomes differ, the one closest to the paper's 444 and 235 cells decides, as an assumption. This rule is mine and is marked as the registry's, not the paper's.
- **`figs1-fit-metric`, `figs1-pvalue-metric`:** the statements now include the majorities, since the Results say the proportions were maintained.
- **`figs1-fit-metric`:** added what the author response says about the 0.5 threshold and class overlap.
- **`figs1-peak-based`:** replaced "the same cells are used", which has no source. The code applies its filters again to the peak-based results.
- **`fig3c-shuffle`:** added how runs shorter than 16 s are handled, and how the readings combine into one outcome.

**Still open (recorded under `checks`)**
- **`fig2-time-and-distance-cells`:** the paper sets no count for "some cells". Two of each kind is a low bar, so a reproduced outcome is weak evidence.
- **`figs1-fit-metric`:** the published counts may have used a ratio threshold of 0.5 (Equation 4) or 0.75 (code). They are printed only in the figure, which was not available.
- **`fig3c-shuffle`:** the paper gives neither the significance level nor whether the test is one-sided or two-sided.
- **`cells-analysed`:** the paper does not mention the code's filters on onset (above 1 s) and maximum rate (below 15 Hz), so both readings are run.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.
