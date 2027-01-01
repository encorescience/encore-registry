I wrote `claims/brennan-2016.yaml` with 25 claims, and the checker finds no problems. The paper's supplement was not supplied. I went ahead without it because the main text has the full Methods, every finding claimed and the corrected p-value bounds.

**Text read**
- I read the PMC accepted author manuscript (PMC4893969) in full, including the legends and Table 1. It is not the version of record.
- There was no PDF, so I saw no figures.
- The paper links no analysis code and names no data deposit.
- I did not open any dataset files.

**Counts**

| Item | Claims |
|---|---|
| Total | 25 |
| With a quote | 25 |
| With a criterion | 25 |
| With statistics | 13 (24 entries) |
| With expected values | 3 |

**Details the paper leaves open, with the readings named**
- **Localizer model:** Word Rate with the other non-syntactic predictors, or Word Rate alone.
- **Choice of region peak:** the highest t, or the paper's stated preference (LATL, RATL and LIFG only).
- **Posterior middle frontal gyrus (LPreM):** the whole gyrus, or its posterior half.
- **Mixed-effects regression:**
  - BOLD as extracted, or standardised within participant.
  - Predictors high-pass filtered, or not.
  - Sound power convolved with the haemodynamic response, or not.
  - Random intercept and slope correlated, or independent.
- **Nested comparisons:** each model against the one before it, or against the last model that improved the fit. "Over the null model" is a third reading for the LATL n-gram claim.
- **Predictor correlations:** after orthogonalising to Word Rate, or before.
- **Node-count claims in Figure 4:** both bottom-up and top-down counts significant, or at least one.
- **Whole brain:**
  - 2 mm or 3 mm voxels.
  - "More reliable" on the left as more significant voxels, or a higher peak t.
  - A 50-voxel minimum cluster, or none, for the uncorrected CFG surprisal trends.
- **No readings to list:** the n-gram smoothing, the source of the part-of-speech tags and the Minimalist Grammar trees are not given. Values computed anew would rest on an assumption.
- **Set by assumption or standard choice:**
  - A "coherent cluster" is taken as at least 50 voxels.
  - The haemodynamic response and first-level autocorrelation follow SPM8 defaults.
  - The mixed models include no autocorrelation, since the paper mentions none.

**Missing from the paper as supplied**
- **Table S1:** the region centres the authors chose, which would settle the choice of peaks.
- **Table S2:** raw p-values and test statistics.
- **Table S3 and Section S.3:** the reversed ordering and the region-size checks. The main text doesn't say how these came out, so there are no claims on them.
- **Figures S1 to S4 and Table S8:** the word-frequency result in LIFG and the liberal-threshold Minimalist Grammar result are shown there. Their claims rest on main-text sentences only.
- **Table 1 layout:** the text lost its columns. I placed the cells from their order and the Results prose, and the file's opening comment shows the placement. The second reader should check it against the published table.
