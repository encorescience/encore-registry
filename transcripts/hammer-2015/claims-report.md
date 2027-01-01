I wrote `claims/hammer-2015.yaml` with 53 claims. The quote checker reports 0 problems and I haven't committed anything.

**Text read:** the article as served by PubMed Central (PMC4536089), covering the main text, Methods, legends and Tables 1 to 5. It cites no supplement and links no analysis code. I did not look at the dataset's data or files.

| | Claims |
|---|---|
| Total | 53 |
| With a quote | 50 |
| With an `inferred` note (Tables 1 and 2 values no sentence states) | 3 |
| With statistics | 26 |
| With expected values | 6 |
| With a criterion | 53 |

**Details the paper leaves open, with the readings named:**
- **Subjects:** the paper gives no identifiers for its 34 boys, and the registry's match record says the dataset now has 79 subjects. Readings are the sample the dataset marks, or everyone meeting the stated criteria.
- **Trials without a response:** left out, or counted as errors.
- **Tests between conditions:** Bonferroni for four, or uncorrected.
- **First-level model:**
  - trials as zero-duration or 2 s events
  - correct or all fixation trials
  - with or without movement regressors
- **Group maps:**
  - one-sample test or one model per task
  - two-sample test or factorial contrasts
  - mask as search volume or applied afterwards
- **Outlier replacement for the network score:** over all values, or within group and condition.
- **Single claims:**
  - mean or median reaction time
  - how head movement is combined over scans
  - correction for the brain-behaviour correlations
  - how "more regions", "greater deactivation" and "near ceiling" are measured

I inferred the 2 x 2 x 4 mm normalized voxel size from the Table 4 coordinates. The printed p-values show the region ANOVAs used F(1, 32).

**Rules I set because the paper gives none:** p < 0.10 for "trend", 0.90 for "near ceiling", an 8 mm distance for matching clusters, and the counts for partial reproduction. The file says these are not the paper's.

**Missing from the paper or the supplied text:**
- The figure images were not supplied, so the post hoc p-values printed only in Figures 2, 3C, 4A and 5 are not recorded.
- The paper gives no coordinates for the Figure 5 clusters, no unit for the Table 4 volumes, and no fixation task duration.

**Inconsistencies in the paper:**
- Three group effects are printed as p < 0.0001, but their F values give about 0.0002.
- The outlier passage names the medial frontal gyrus, which is not one of the four regions in the network score.
