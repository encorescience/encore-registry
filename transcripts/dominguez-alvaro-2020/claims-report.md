I wrote `claims/dominguez-alvaro-2020.yaml`. The quote checker reports 0 problems, and nothing is committed.

**Text read**
- **Main text:** the full PubMed Central text (PMC7727377), with Methods, legends and Tables 1 to 5.
- **Supplement:** Supplementary Tables 1 to 4 and Supplementary Figures 1 to 4, from the `.docx`.
- **Code:** the paper links no analysis code. It only names EspINA, spatstat and GraphPad Prism.
- **Dataset:** I read only its title and description.

**Claims:** 32 in total. 31 have quotes and 1 is inferred (layer II perimeters, which appear only in Table 3). 17 have statistics, 18 have expected values, and all 32 have criteria. All use the dataset itself.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Whether deposited sizes and volumes are shrinkage-corrected | as deposited, or divided by 0.90 (volume), 0.93 (area) or 0.97 (length) |
| Density per case | pooled count over pooled volume, or mean of the three stacks |
| AS and SS percentages by layer | mean of the case percentages, or pooled counts |
| ANOVA unit | individual synapses, or case means |
| ANOVA follow-up | order of the means, or pairwise tests (Tukey as a standard choice) |
| Chi-square tables for shape and target preference | 2 x 2, or the full table; for targets, also each target against the rest |
| Spatial randomness | which points and window, edge correction, and what counts as a fit |
| Synapses per spine head | denominator of heads or of synapses, with rare combinations kept or left out |
| "Almost equal split" between shafts and spines | AS only, or all synapses |

- **Spatial randomness threshold:** the paper gives no number of stacks that must fit. I set 22 of 24, using the registry's 10% tolerance.
- **Mann-Whitney unit:** the Methods do not state it. The paper's tables point to four case means per group, so the criteria use that.
- **Chi-square correction:** two of the printed P values (0.18 and 0.30) match only the uncorrected test, so the criteria use that.

**Inconsistencies in the paper (all but the last are listed in the file's header)**
- The abstract's 3561 synapses is the total of the shape table; the density table sums to 3567.
- Layer II SS with a known target total 124 in Table 5, but 100 in Supplementary Table 4.
- The Results say AS are larger in layer III, then later report no size difference between layers. I read the later sentence as a comparison within each shape, and its criterion says so.
- The Discussion gives 45 to 48% of AS on spines; Table 5 gives 49.7% and 47.6%.
- The layer II spine neck ANOVA is P < 0.0001 in the Results but p < 0.001 in the supplement.
- The printed P = 0.46 for SS targets by layer does not follow from Table 5, which gives 0.40. This is noted in that claim's criterion.

**Missing:** nothing that blocked a claim. No PDF was supplied, so I read the main figures from their legends only. The paper gives no P value for the SS comparison between layers or for SS size by shape.
