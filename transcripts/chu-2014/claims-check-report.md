**Checker result:** `claims/chu-2014.yaml: 54 claims, 54 quotes, 32 statistical values, 4 problems`

The file validates and every quote matches. The 4 problems are p-values whose printed form the checker cannot parse: 10^-10 three times and `1.4*e-07` once. I confirmed all four in the PDF.

I rendered the PDF, which the first reader could not do. That showed several criteria that the paper's own figures would have failed.

**Criteria the paper itself would have failed**
- **`fig1de-od-depth`**: the lowest median is at 0.2 mm in both monkeys, from a box collapsed almost to a point. That depth is now left out of the comparison and reported.
- **`fig5-similarity-declines-with-distance`**: this used the correlation over pairs, which Figure 10B shows near 0 for SF/phase/orientation in M2. It now uses the medians Figure 5 plots.
- **`fig6jk-cp-declines`**: p < 0.001 is impossible with 8 points at R = -0.9. R within tolerance now decides.
- **`fig8-depth`**: CP peaks at 0.2 to 0.4 mm, not near layer 4. The layer 4 part now rests on the number of significant pairs and CS.
- **`fig10cd-reduced-additivity`**: CS in M2 falls by about 26%, so the 10 to 20% range now applies to the mean of the four reductions. The percentage-point reading is dropped, and the CS p-value is corrected to < 0.001.

**Statements**
- **`strf-sta-beats-energy`**: now says "spike correlation", because the paper does not say which measure it means.
- **`table3-similarity-scores`**: removed "low", which the paper does not say.
- **`color-strongest-predictor`**: added for the Discussion's overall ranking of color, then STRF.

**Details settled or restated from the figures**
- **`fig8-od-pair-types`, `fig8-color-pairs`**: the figure draws no limits between classes, so those used are now stated as assumptions.
- **`model-selection-three-factors`**: notes that the printed p = 0.21 for distance conflicts with only OD failing the screening.
- **Smaller corrections**: the header, `fig2g-3g-4h-unimodal-similarities`, `fig6hi-raw-peak-declines`, `fig6lm-cs-weak-decline`, `table1-single-factor-betas`, `fig10ab-factor-correlations`, `fig11ad-order-of-factors` and `fig11ef-tunings-add`.

**What remains open**
- The supplement (Figures S1 to S3) was not supplied. It bears on `figs1-temporal-cutoff`, `figs2-evoked-vs-spontaneous`, `od-third-monkey` and part of `fig8-layer4-od`.
- The paper contradicts itself on the pair set, on Table 2's likelihoods and p-values, and on CS between color pairs.
- It never defines how p-values are taken with cross-validation, and several claims of absence depend on that.
- It gives no limits for the OD and color classes.
- The result that varying the STRF and distance coefficients worsens performance has no claim, because the paper marks it "not shown".

**Ready:** yes. The `checks` entry is added with `ready: true`, and nothing was committed or pushed.
