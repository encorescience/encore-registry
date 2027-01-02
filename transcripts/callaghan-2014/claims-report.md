`claims/callaghan-2014.yaml` is written and passes the quote checker with 0 problems. I did not commit anything.

**Text read**
- I read the open access article from PubMed Central (PMC4024196, JATS flattened to text). It has the main text, Methods, figure legends, Table 1 and the legends of Supplementary Figures 1 to 4.
- The paper links no code, so code settles none of the open details.
- Of the dataset I saw only its OpenNeuro title and description. The description says it holds processed maps only, with no raw data.

**Counts**

| | Claims |
|---|---|
| Total | 41 |
| With a quote | 38 |
| With an `inferred` note (Table 1 numbers) | 3 |
| With statistics | 15 |
| With expected values | 17 |
| With a criterion | 41 |

**Details the paper leaves open, with the readings named**
- **Two-tailed tests (R2\*, PD\*):** each direction at family-wise error (FWE) p < 0.05, as the figure legends suggest, or at 0.025.
- **VBM test:** its tail is not stated. The readings are one-tailed for a decrease, or two-tailed.
- **Intracranial volume:** the recorded value, or the sum of the segmented tissue volumes.
- **White matter tracts and lobes:** no atlas is named. Tracts are read from the anatomy on the mean MT map or from a published atlas. Lobes are read from the WFU toolbox labels or the nearest AAL area.
- **Slope ranges for R2\*, MT and R1:** they may run over region means of significant voxels, whole grey matter regions, or single voxels. MT also has the four Figure 8 regions as a reading.
- **Voxels behind regional means and percentages:** significant voxels only, all grey matter voxels, or all voxels of the region, as each claim allows.
- **Genu against splenium (p = 0.008):** the test is not named. The readings are the within-person difference regressed on age, or an age by region interaction.
- **Table 1, Khalil rows:** median or mean, and how the 93 age-matched people were chosen.
- **Spinal cord models:** the other regressors are not stated. For the age tests the readings are age alone, age with gender, or all four regressors.
- **Words without a definition:** "primarily", "particularly", "extensive", "coincident", "overlap", "superior regions" and "not prevalent" each have a reading in their criterion.
- **Nonlinear effects and head position:** the paper describes no test, so the criteria name readings and say so.

**For the second reader to check**
- A few cut-offs are mine, mainly for partial outcomes. Examples are 11 of 12 values for the Peran rows, 90% of slopes inside a range, and four of five peak F values.
- The three spinal cord "no effect" and scanner "no effect" claims carry no statistics, because the paper prints no p-value for them.

**Missing from the paper's supplied text**
- No figure images were supplied, main or supplementary. The per-region slopes and percentages drawn in the supplementary bars could not be read, so no claim states them.
- The voxel size of the normalized maps and the number of people in the spinal cord analysis are not given.
- The printed cord areas do not fit together. The overall mean is 79.2 mm², but the means for men and women, weighted by the full cohort, give 78.1. This is noted in the file.
