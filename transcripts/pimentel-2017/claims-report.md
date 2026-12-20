I stopped before writing any claims, so I created no `claims/pimentel-2017.yaml`. The text under `paper/` is missing the parts the claims and their methods depend on, and there is no PDF to recover them from.

**Text read:** `paper/10.1109-tbme.2016.2613124.txt`. It is the Europe PMC open-access copy (PMC6051482), built by flattening the JATS XML. This is the accepted manuscript as Europe PMC serves it. There is no supplement. `paper/` holds no PDF.

**What is missing:**

1. **Every number and symbol written as inline math was dropped.** This leaves gaps in the Methods and Results:
   - The sampling frequencies of both datasets, and the frequency the RIIV, RIAV and RIFV series are resampled to ("resampled at Hz").
   - The range of AR model orders that are fused ("with model orders to each").
   - The number of spectrum points and the frequency limits of the median spectrum.
   - The SQI formula, and the direction of the SQI threshold ("windows of data with SQI were deemed...").
   - The Bonferroni significance level.
   - Every Kruskal-Wallis chi-square and p-value: window size 32 against 64 s, and the method comparisons at 32 s and 64 s for both datasets.
   - Every post-hoc p-value (proposed method against Shelley, Nilsson, Karlen and Fleming).

   Without these, no `statistics` entry could carry the paper's values. Every method criterion would also have to name as "open" details the paper does fix, which would misstate it.
2. **The supplement is missing.** The Discussion's finding that controlled and spontaneous breathing gave no significant difference rests entirely on it ("see Supplementary Material").
3. **The paper links no code**, so code cannot settle any of the missing details.

Table I came through intact: percentage of windows kept, median MAE with interquartile range, and mean differences with 95% CIs, for both datasets and both window sizes. Figures 3 and 4 are known only from their legends and the Results text.

**What is needed to go on:** the published PDF, or a text that keeps the inline math, plus the IEEE supplementary file.

**Report:** 0 claims, so 0 with quotes, 0 statistics and 0 criteria. No method details were recorded as open, and I ran no quote check. Nothing was committed.
