**Checker:** `claims/touryan-2005.yaml: 29 claims, 29 quotes, 4 statistical values, 0 problems` (rerun after my edits).

I checked every claim against the text and the PDF figures. The expected values, tolerances, p-values and upper-bound equation match the paper. No claim comes from any other source, and no claim id changed.

**Changes, by claim**
- **Opening comment, O6:** the paper does not give the grating orientation used for the derived spatial frequency curve. It is now listed as open, with a reading.
- **`fig2c-oriented-on-off-subregions`:** I added Discussion, paragraph 1 to the source. The Results sentence covers one example cell, and the Discussion makes the general statement.
- **`fig3a-gabor-profiles`:** the paper says "in all cases". The statement and criterion now say so, and "most cells" counts as partial.
- **`fig3a-quadrature-phase`:** the criterion wrongly said that folding to 0 to 180 degrees removes the arbitrary sign of an eigenvector. A sign flip still turns d into 180 - d. The sign convention is now named as open, with a rule for handling it.
- **`fig4b-tuning-bandwidth`:** "correlates with" is now "closely matches", as in the paper. The criterion no longer fails agreement better than the paper's.
- **`figs1-normalization-needed`:** the statement now says only that normalization is "crucial", as the main text does. The cutoff is named as open, with 100% and 35% as readings.
- **`figs2-second-criterion-reduces-false-positives`:** the cutoff and number of simulations are now marked as not given.

**What remains open** (recorded under `checks`)
- Figures S1 and S2 were not supplied, so the two claims on them rest on the main text and on assumed models.
- Eight claims have no measure or test in the paper. Their thresholds are the file's own and are marked as such.
- The paper does not name the test behind p > 0.50, p > 0.95 and p = 0.057. Using the Wilcoxon signed rank test for the two claims of no difference is an assumption.
- No claim covers the remark that the extra eigenvectors in 3 cells are complex and probably artifacts. It is secondary and has no measure.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.
