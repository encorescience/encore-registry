`claims/dominguez-alvaro-2019.yaml` is **ready for an attempt** (`ready: true`). I made corrections to 14 of the 42 claims, and none of them changed an expected value, a statistic, a quote or a claim id.

**Checker:** `claims/dominguez-alvaro-2019.yaml: 42 claims, 36 quotes, 23 statistical values, 0 problems`

The table values used in the claims match the paper and its extended data tables. I recomputed the chi-square results from the printed counts, and they agree with the file's opening comment. Every main finding has a claim, and no claim comes from outside this paper.

**Changes**
- **`table3-control-sas-by-target`, `table3-ad-sas-by-target`, `table5-control-sas-by-shape`, `table5-ad-sas-by-shape`, and the opening comment:** the shrinkage correction for the perimeter was called open. The Methods write the area factor as p² = 0.933, so the perimeter factor is its square root, and the printed volumes agree. The uncorrected perimeter is now only a variant.
- **`fig5-control-single-multiple`, `fig5-ad-single-multiple`:** the percentages could be of synapses or of spine heads. The counts of symmetric synapses in Table 2 rule out spine heads, so that reading is now a variant.
- **`table5-control-macular-ss-smaller`, `table5-ad-macular-ss-smaller`:** the criterion said size meant area and perimeter only, but the paper also counts curvature. Curvature still does not decide, now with reasons from the paper.
- **`fig7-ad-fewer-as-on-spine-heads`, `fig7-ad-more-as-on-shafts`, `fig1b-ad-more-fragmented-as`:** added the missing outcome for a share outside tolerance (partially reproduced).
- **`sas-size-by-target-control-vs-ad`:** added why only asymmetric synapses are tested.
- **`ad-interindividual-variability`:** added the disease stages the paper gives for IF6, VK11 and IF1.
- **`fig6-ad-curvature-by-target`:** fixed two labels.
- **Opening comment:** added the p-value floor behind reading the SEM as over synapses, and noted that IF2 has the same V/C stage as VK22.

**Still open** (the first three keep their readings in the criteria)
- The paper does not say how pairs of categories were compared after the Kruskal-Wallis test.
- It does not say which synapses, or which unit, the Mann-Whitney and Kolmogorov-Smirnov tests compared.
- It prints one p < 0.0001 for symmetric synapses on dendritic shafts in AD, but its own counts give p = 0.007 for aspiny shafts alone.
- No PDF or figure images were supplied, so I checked the figures by their legends only.
