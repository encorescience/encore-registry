The claims file for `shindou-2018` is ready for an attempt (`ready: true`). Nothing was committed or pushed.

**Checker:** `claims/shindou-2018.yaml: 26 claims, 26 quotes, 30 statistical values, 0 problems`

I compared every claim with the paper and recomputed each printed t and F against its P. All agree within rounding except the +2 s uncaging result with nimodipine, covered below. Every main finding has a claim, and no claim comes from another source. No claim id, statement, expected value or tolerance changed.

**Changes**
- **Header, O2:** one recomputed t corrected (3.30, not 3.31). I added the two nimodipine comparisons whose printed t also does not follow from the printed means.
- **`fig2b-d1-supralinear-calcium`:** added how the peak is measured (dual exponential fit, average of three to five trials). The two readings give the same mean difference, so the outcome is judged on the means.
- **`fig2c-nonlinearity-anova`:** a main effect equal to the printed F of 20.17 now counts as the paper's test, because the legend does not say which effect was reported.
- **`fig3b-skf-nimodipine-ltp`, `fig3c-nas-blocks-ltp`:** the quotes now include the group comparisons their statements rely on.
- **`fig3e-nimodipine-blocks-supralinearity`:** names as open whether the control cells are those of Figure 2.
- **`fig4a-rectification-increase`:** the file said the printed spreads fit as standard deviations, but at +2 s that gives t = 1.99 against the printed 2.51. The wording is weaker and both checks are shown.
- **`fig5d-theta-stimulation-releases-dopamine`:** had no criterion, so I added one.
- **`fig5f-own-protocol-no-dopamine`:** the mean ± SEM limit is now marked as the file's own choice, not the paper's.

**Still open**
- The nimodipine control group is 8 cells in the text, but the degrees of freedom imply 9 in one place and 7 in another.
- Several printed t values do not follow from the printed means, SEMs and n.
- For uncaging at +2 s with nimodipine, t(12) = 2.16 gives a two-sided P of 0.052, not the printed 0.009.
- The paper gives no test, n or detection limit for the absence of dopamine release with its own protocol.
- No PDF of the article was supplied, so nothing was checked against the figures.
