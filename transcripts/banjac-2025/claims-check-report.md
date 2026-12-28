The claims file is ready for an attempt; I set `ready: true`.

**Checker, after my edits:** `claims/banjac-2025.yaml: 35 claims, 34 quotes, 65 statistical values, 0 problems`

No statement, quote, recorded statistic, expected value or claim id needed changing. Every main finding has a claim, and none comes from outside the paper. All corrections are to criteria and the header.

**Changes by claim**
- **Header, log transform:** the file listed ln(N + 1) first as the usual choice. The supplement writes "log(N)", and Fig. S1a with the second Table S5 fits ln(N) with zero counts set to 0. The header now prefers that reading where outcomes differ. Both are still run. The figure values were read off the image, so they are approximate.
- **Header, other notes:**
  - The Methods claim a Bonferroni correction for the place preference and sucrose tests, but the printed p-values are uncorrected.
  - The tables print factor p-values without naming the test.
  - The notes on the missing anticipatory rat, the basal recording window and what was left out are fuller.
- **`fig3b-locomotion-interaction-trend`:** the partial outcome used p < 0.1, which is not in the paper. It now uses 0.05.
- **`cpp-no-other-preference`:** it wrongly said the paper states no correction. The uncorrected p still decides, as printed.
- **`cpp-morph-wky-15min`:** the Welch t-test now comes first, because the Methods name it for place preference. The paired test stays as a reading.
- **`flat-overall-no-predictor`, `trill-first-no-treatment-association`, `fm-flat-no-predictor-by-administration`, `supp-anticipatory-trill-flat-no-predictor`:** the interaction term is now cited to Tables 1 and 2, because the Methods do not mention it. The trill claim also shows a model without it.
- **`calls-w-raised-by-first-amph`:** the Conclusion names the saline comparison for WKY rats only, and the criterion now says so.
- **`fig6-spt2-wky-less-sucrose`:** the Figure 6 legend (n = 33 to 36) fits a third missing rat, which would explain the 63 error df.
- **`supp-anticipatory-calls-line-only`:** the Methods use Type III for the second sucrose test only; reworded.
- **`supp-anticipatory-locomotion-line-effect`:** it now notes that one animal is reported as not recorded, while the error df fit all 72 rats.

**Still open (recorded under `checks`)**
- It is unclear whether the printed post hoc p-values are corrected, and over which comparisons. The saline p = 0.0249 in `fig3a-wky-fewer-calls-each-treatment` fits an uncorrected test, against the Methods.
- The paper does not explain the error df of 60 in `calls-wky-first-to-fourth-amph`, the third rat missing from the second sucrose test, or the Type III contrasts.
- The paper prints no tests for the first administration alone or for "MORPH did not affect". The criteria use the post hoc tests of the Methods.
- Figures 1 to 6 were not supplied, so I could not compare their significance marks with the claims.

Nothing was committed or pushed, and I did not open the dataset's data.
