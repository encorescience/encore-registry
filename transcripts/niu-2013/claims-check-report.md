**Checker:** `claims/niu-2013.yaml: 43 claims, 39 quotes, 32 statistical values, 2 problems`. All quotes match the text. Both problems are p = 0.14 for Q (modularity) after ICA. I confirmed it in Table S2 of the supplement `.doc`, which the checker cannot read.

**The file is ready for an attempt** (`ready: true`). No claim ids changed, and nothing was committed or pushed.

## Changes
- **`rsfc-icc-mean`, `rsfc-strength-reliability-hbo-hbr`, `nodal-icc-anova`, `nodal-degree-efficiency-above-betweenness`**: negative ICCs are now set to zero, as the Methods say. Keeping them is a variant, because the evidence cited for it (Figure S2) covers only the ICA results.
- **`nodal-degree-efficiency-above-betweenness`**: the HbO degree value is now 0.70, not 0.71. The bar measures 0.704.
- **`eglob-fair-to-excellent-01-07`**: added that Figure 5 itself fails the strict reading, with about 55, 50 and 60 of 61 sparsities fair or better.
- **`nodal-fair-to-excellent-41-of-46`**: added the Figure 8 counts (43, 43, 43 and 44). No cited panel gives 41.
- **`global-icc-differs-by-signal`**: restored the paper's hedge "generally".
- **All thresholded-network claims**: GRETNA's default keeps positive correlations only, so it does not support the absolute-value rule as cited. The rule stays on ref. 12, and the GRETNA default is a variant.
- **All ICA claims**: the choice of noise components is now named as open. Only one of the three conditions has a number.
- **Added `nodal-betweenness-lowest-for-hbr` and its `ica-` counterpart**: Figures 9B and 11B mark this at p < 0.0001, and no claim covered it.
- **Opening comment**: updated the open details, and added that the Abstract and Results disagree on how many connections are "good".

## Still open
- Which metric and signal the 41 of 46 nodes refer to.
- Whether the ICA-denoised signals were also band-passed, and how noise components were judged.
- The settings of the correlation matrix randomization. I did not read its source, ref. 58.
- The paper judged its graded maps by eye. The "two grades" and "more than half" rules are the file's own.
- The statement that most metrics stay fair to excellent "over a broad threshold range" has no claim, because the paper gives no range or count.

`paper/` has no PDF, so I read the main figures, the reference list and ref. 12 from the publisher's site, and GRETNA at the cited commit. I did not look at the dataset.
