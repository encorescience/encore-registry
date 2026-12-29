The claims file for `lenz-2023` is **ready for an attempt**.

**Checker:** `claims/lenz-2023.yaml: 26 claims, 26 quotes, 20 statistical values, 0 problems` (the same result before and after my edits).

I checked all 26 claims against the paper. Statements, sources, p-value bounds and expected values match it. Each main finding has a claim, and none comes from outside the paper.

**Changes**
- **Header:** it now says that supplementary Tables S1 to S5 were read in this check, and what each one holds.
- **`fig4c-deg-overlap`:** two method details left open are now settled by the supplement.
  - Adjusted p < 0.05 with no fold-change threshold gives exactly the gene lists in S3 to S5 (1988, 810 and 870). This holds when a gene filtered out of one comparison counts as not regulated there.
  - The base mean filter comes after DESeq2, because the p-values were adjusted over about 30,400 genes, not the 11,438 listed in S1.
- **`fig4e-common-mitochondrial-oxidative`:** the 50 to 500 gene size filter now applies after the correction. The paper does not say what "TOP-6" ranks by, so ranking by adjusted p is now marked as a standard choice.
- **`fig4e-common-mitochondrial-oxidative` and `fig4f-synapse-terms-ecl-only`:** the second background reading now means the genes left after the base mean filter.
- **`fig2b-asymmetric-unaffected-elsewhere`:** the count now notes the one SCL image excluded in str. radiatum.
- **`fig6c-ca3-amplitude-frequency-no-change`:** the variance used by Sidak's test is now named as open. Pooled variance is the standard choice, and each bin's own is a variant.

**Still open (recorded under `checks`)**
- Which pairs of groups Dunn's test corrects for.
- Whether Figure 2 plots a number per image or a share of synapses.
- Whether the endpoint tests in Figure 3C use raw or normalized spine density.
- The amplitude bins of Figure 6C and 6F, the enrichment background, and any normalization of the oxRNA signal.
- What only the images show: single stars, the terms in Figure 4E and 4F, and the legend of Figure S1. No PDF, figure image or Figure S1 was supplied.

**Supplement results seen:** the supplement tables are the paper's own results, and the Dryad deposit may hold the same values. In reading them I also saw that S3 has no discordant genes, which agrees with `fig4d-no-discordant-genes`. I did not use that to change anything. I did not open the Dryad data, and nothing was committed or pushed.
