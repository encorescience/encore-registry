I wrote `claims/gow-2017.yaml` and the quote checker passes: 19 claims, 16 quotes, 63 statistical values, 0 problems.

**Text read:** the version of record (PMC5636131, open access, from Europe PMC). It has the main text, Methods, Tables 1 to 4 and the figure legends. No PDF was supplied, and none of the claims needed the figures. The supplement is the CONSORT checklist and the trial protocol. It was not supplied, and no result depends on it. The paper links no code (it used Matlab and SAS), so every method detail comes from the Methods, table legends and Results.

**Claims:** 19 in all.
- 16 have quotes. The other 3 (unadjusted cross-sectional Model 1 and longitudinal Models 1 and 2) have an `inferred` note, because their numbers appear only in Tables 2 and 3.
- 13 have statistics and all 19 have criteria.
- They cover:
  - stride counts
  - Table 1 group characteristics
  - how many participants completed 6 months
  - the five cross-sectional alpha models and their direction across all models
  - gait speed and executive function, cross-sectional and longitudinal (no difference)
  - the three longitudinal alpha models and their direction
  - the dose-response regression

**Details the paper leaves open, with the readings named:**
- **D1, heel-strike detection:** no threshold is given. A standard choice (heel-switch onset) is used, or the dataset's own stride times if it has them.
- **D2, the SD in the 3 SD discontinuity rule:** (a) one SD over all intervals under 2 s, or (b) the SD within the 29-point window. Whether the end strides are trimmed before or after filtering is also open; trimming before is used.
- **D3, the DFA integration step:** the text prints an absolute value in the cumulative sum. The readings are (a) the standard signed sum, or (b) the absolute value as printed. F(n) is taken as root mean square, since without the root alpha could not fall in the reported range.
- **D4, box sizes from 16 to 58:** (a) every integer, or (b) log-spaced.
- **D5, hallway coding:** (a) binary, as the Methods and the AIC arithmetic imply, or (b) three levels, as the tables' Delta DF imply.
- **D6, age:** (a) continuous, or (b) the three randomization strata. Table 2's Delta DF fits (b); the AIC arithmetic and Table 3 fit (a).
- **D7, adjusted means:** (a) SAS LS-means with gender as a class variable, or (b) all covariates at their sample means.
- **D8, effect-size denominator (SD of alpha in the usual care group):** (a) at baseline, (b) all visits pooled, or (c) at 6 months. Table 2 implies a value near 0.117.
- **D9, time coding in the mixed models:** (a) visit index, or (b) units of 6 months. The slopes differ by a factor of 2; the p-values do not.
- **D10, conflicts between text and Table 3:** the text says Model 3's Tai Chi change is 0.002 and the range of changes is 0.002 to 0.052. Table 3 gives 0.009 and a range of -0.002 to 0.028. The expected values use Table 3.
- **D11, dose-response:** the change is read as baseline to 6 months. Whether the regression is adjusted is not said; it is read as unadjusted, with an adjusted variant.
- **Executive-function test:** the paper does not name the test or its covariates. The readings are unadjusted or adjusted as for gait speed.

**Missing from the paper:** nothing a claim needs, except the method for the executive function Z-score. The paper only cites another paper (ref 41) for it.

Whether the dataset holds the covariates (BMI, physical activity, executive function, hallway length, hours of Tai Chi) and the distance walked for gait speed is for the author to find out. Nothing has been committed.
