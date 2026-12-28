**Checker:** `claims/quarta-2020.yaml: 34 claims, 33 quotes, 39 statistical values, 0 problems`. There were 32 claims before.

**Ready: yes.** The entry is under `checks`. Only the claims file was changed, and nothing was committed.

I checked the text, the supplement and Figures 2, 4, 5, 6 and 7. Figures 1 and 3 I checked only through their legends and the text.

## Changes by claim
- **Header, post hoc test:** the paper names two tests, Bonferroni in the Results and Tukey's HSD in the Methods. I worked backwards from the supplement's p-values. They fit Tukey over its 102 cells almost exactly (rms error 0.004) and do not fit Bonferroni (0.29).
- **`fig4c-no-premove-increase-few-areas`:** Bonferroni decided this claim of no difference. Tukey now decides, and Bonferroni is a variant.
- **`fig4c-rest-to-move-increase`, `fig4c-rest-to-premove-increase`, `fig3-homologous-areas-comparable`:** also set to Tukey.
- **`fig3cd-vigorous-and-modest-areas`:**
  - Only two favourable left-side comparisons were recorded. I added seven, including RSPagl, which does not differ from SSp-bfd (p = 0.053 left, 0.34 right).
  - The criterion now says why RSPagl does not decide.
- **`fig4a-all-areas-movement-associated`:** removed an averaged "crossing statistic" that is not in the paper.
- **`fig4b-peak-after-onset`:** now notes that Figure 4B contradicts the text. The contralateral CFA ranks 21st of 44 for time to peak, and the ipsilateral CFA 32nd.
- **`fig5-ward-distance-lowest-at-onset`:** the panels and inset of Figure 5 agree only roughly, and the claim now says so.
- **Added `fig2ab-late-rostrolateral-increase`:** activity rises late in the rostro-lateral regions of both hemispheres. The paper does not list these regions, so the grouping is marked as an assumption.
- **Added `fig5-seed-anticorrelated-networks`:** two anticorrelated networks emerge during grasp.

## Still open
- The ANOVA's degrees of freedom imply 44 areas, but the supplement's table has 34. The paper does not explain this.
- The interaction is printed as p ≤ 0.0001. The schema has no "≤", so it is stored as "<" and noted in the criterion.
- Figure 7 never names its correlation coefficient. Its adjusted p-values fit Bonferroni, though the legend says Benjamini-Hochberg. The claims keep both readings.
- Figure 6D does not match the printed mean distance (54.54 mm).
- The number of error reaches is 117 in the Methods and 113 in the Figure 2 legend.
