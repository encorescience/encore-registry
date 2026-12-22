**Checker result:** `claims/farrokhi-2020.yaml: 36 claims, 36 quotes, 20 statistical values, 0 problems`, both before and after my edits.

**Ready:** yes (`ready: true`). I checked each claim against the text, and the figure-based details against rendered PDF pages. Every recorded number, statistic and electrode region agreed with the paper. No claim comes from another source, and no claim ids changed.

## Changes by claim
- **Header:** the statistical tests and the MATLAB sentence are in Results paragraph 2, not 1. I also listed the paper's conflicting p bounds and the disagreement between 3.1 and 4.4 on which information maps differ.
- **`fig4-informative-sites-low-bands`:** "highest" is now "higher than elsewhere", because the paper says only "more informative".
- **`fig4-ipsi-contra-maps-differ`:** the criterion wrongly said the paper does not call the delta and beta maps different. Discussion 4.4 says the informative sites differ in all four low bands. I removed the sentence and added a second reading.
- **`fig6-lda-separates-states`:** whether the low-level features are normalised is now named as open, since the points in Figure 6(a) are not centred on zero.
- **Three `fig7` claims:** the deciding test was a signed-rank test, which the paper never names. It is now the paper's rank-sum test, with signed-rank as a variant. The two "strong" claims now say how that word is handled.
- **`fig8-contra-better-high-bands`:** the criterion now says the single printed p < 0.001 is read as covering both the high and low bands.
- **`fig9a-ipsi-example`, `fig9b-contra-example`, `fig13-bilateral-example`:** added r and NRMS values that are printed in the figures but were missing from the file.
- **`fig12-unilateral-nrms-improvement`:** removed "in NRMS error as in r", which the paper does not say.

## Still open
- **Methods the paper leaves out, with no code linked:** movement labels, interval placement, fold formation, the Kalman state, the mutual information estimator, and the test behind most p-values. Readings are listed, and outcomes will rest on assumptions.
- **Findings judged by eye (Figures 4 to 7):** the measures and cut-offs are set in the file, not by the paper.
- **Example sessions (Figures 9, 10 and 13):** they are not named, so those claims can be judged only if the measured trajectory identifies the session.
- **No claim written:** the 4.4 remark that LDA maps separate the hands more distinctly than the information maps, because it has no measure or test.

To view the figures I installed PyMuPDF into the temp directory. Cleaning up there was blocked, so `lib`, `out` and three small scripts remain in `/tmp/claude-1001`. In the repository I edited only the claims file, and nothing was committed or pushed.
