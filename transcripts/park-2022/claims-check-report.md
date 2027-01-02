**Checker result:** `claims/park-2022.yaml: 34 claims, 34 quotes, 36 statistical values, 0 problems`

**Ready:** yes. I set `ready: true` and added the `checks` entry. No claim ids, expected values or quotes changed, and nothing was committed.

I recomputed every p-value printed with a t or r_s, and all agree to rounding. The paper's main findings each have a claim, and none comes from outside the paper.

**Changes, by claim**
- **Opening comment:**
  - O6 now says the paper mentions no imputation.
  - O7 now says which passage speaks of Z-statistics and which of parameter estimates, and that averaging over voxels is not stated.
  - O9 now says the text points to no second atlas.
  - O11 is new and covers how head displacement is measured.
  - The sidedness note gains t(69) = 3.39, which gives p < .001 only one-sided.
- **`vta-cerebellum-robust-to-outliers`:** the extracted value was called open, but the same paragraph says parameter estimates. They now decide, and the Z-statistic is a variant.
- **`ses-stress-descriptives`:** the criterion contradicted O5 on the open income bracket. It now uses O5's readings.
- **`interrater-reliability`:** "agree closely" is not in the paper, so I removed it. Treating the coding pairs as items is marked as a reading.
- **`fig2-positive-negative-parenting`, `fig2-ses-parenting`:** the corrected matrix in Figure 2 holds the four single behaviors, not the composites. Both criteria are reworded.
- **`fig2-stress-parenting`:** the "marginal" rule now matches the other two marginal claims (p < .10).
- **`motion-summary`:**
  - "Low" is not in the paper, so I removed it.
  - Non-normality is added to the statement and criterion.
  - The range is now only reported beside the result.
  - The displacement measure is named as open, with two readings.
- **`fig4a-positive-affect-average`, `fig4b-negative-affect-average`, `fig4c-interaction-average`:** "another published atlas" named no atlas. Harvard-Oxford now decides, as an assumption.
- **`fig5-ses-medial-ofc`:** I removed an unbounded "medial part" of frontal orbital cortex. The region mapping is marked as an assumption.

**Still open**
- No PDF or images were supplied. The Figure 2 component correlations, Figure 3 event times and Figure 4 to 6 maps could not be checked and have no claims of their own.
- The text cites no supplement, but I could not confirm that from the source JATS.
- The paper does not say which race categories were merged for F(3, 26). Merges other than the two listed are possible.
- These stay open, with readings named in the file:
  - the df of 68 for the amygdala comparisons
  - the amygdala value and mask threshold
  - the n of 70 for stressful life events, when only 68 children have scores
