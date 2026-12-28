**Checker:** `claims/azimi-2020.yaml: 49 claims, 49 quotes, 50 statistical values, 0 problems`

**Verdict:** the file is ready for an attempt (`ready: true`). I checked it against the full text, the article's XML equations and the published images of Figures 3 to 9 with their supplements, except Figure 3, figure supplement 1. I read Figures 1 and 2 from their legends only. I did not look at the dataset's data. The paper's main findings each have a claim, and no claim comes from elsewhere. No claim ids or expected values changed.

## Changes
- **Header:**
  - Added the imaging preprocessing.
  - Added the order of steps for the MUA evoked component, also in `fig5ci-amplitude-reduction-mua`.
  - Noted that Equation 6 is misprinted in the paper and why the standard form is used.
  - Named two readings of the "peak" used in the contrast fits, also in `fig8-contrast-tuning-shifted-down`.
- **`fig3a-spontaneous-ca-early-window`:** the comparison of the two windows now uses the paper's paired t test.
- **`fig3b-spontaneous-mua-sustained`:** the n.s. comparison of windows in Figure 3Bii is now reported.
- **`fig5s2-evoked-divisive`:** the level of the evoked component is now named as open, with two readings.
- **`fig5s3-sham-no-effect`:** the direction of the test is now stated.
- **`fig6b-mdl-magnitude-restored`:** the statement now covers both measures the criterion tests.
- **`fig6d-way-spontaneous-suppression-abolished`:** the control had been fixed as S without support. The absence must now hold against both V and S.
- **`fig7a-mdl-reduces-magnitude-suppression`:** the group comparison must hold for both measures.
- **`fig7b-way-abolishes-spontaneous-suppression`:** the expected mean now counts towards the outcome, and the two-sample test is stated as one-sided.
- **`fig7b-mdl-leaves-spontaneous-suppression`:** the test for stronger suppression is also reported.
- **`fig9-awake-suppression-weaker`:** the criterion now tests that suppression is present in awake mice.
- **`awake-spontaneous-at-peak-smaller`:** added the one-sample test given in the legend.
- **`fig9bii-spontaneous-suppressed-both-states`, `awake-remaining-magnitude-higher`:** sources completed.

## Still open
- The paper does not describe its permutation correction. Two absence claims rest on the largest-t reading, which favours finding no effect.
- The two absence claims with 4 animals use uncorrected p-values over many comparisons, so one could fall below 0.05 by chance.
- For spontaneous activity at the peak under anesthesia, the legend gives p < 0.001 to a one-sample test and the Results to a two-sample test. Both are recorded.
- In Figure 9, figure supplement 2Bi, the gray bars seem to show the sum of the two weights. The paper does not say so.
- The "half" rule in `fig5s1-mua-baseline-explained`, the SEM rule in `fig9c-awake-normalization-by-gain` and the cut-offs for partial outcomes are the file's own, not the paper's.
