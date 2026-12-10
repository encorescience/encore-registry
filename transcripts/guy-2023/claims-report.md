I wrote `claims/guy-2023.yaml`. The quote checker reports 21 claims, 21 quotes, 0 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record, open access, from Europe PMC (PMC10747041, JATS turned into plain text). It includes the Methods, Results, Discussion, Conclusions, figure legends and Tables 1 to 3. The paper has no supplement and links no code. No PDF was supplied, so I only had the figure legends and the sentences that cite the figures, not the figures themselves. There is one conflict in the text: the legends of Figures 2 and 3 both say tidal volume is normalised by subject weight, but the Results say Figure 2 is not normalised (R² = 0.72). I followed the Results.

**Claims:**
- **Count:** 21 in total, 1 of them a link claim. The link claim matches the Table 1 subjects to the dataset and identifies the excluded subject.
- **Quotes:** all 21 have one.
- **Statistics:** none. The paper reports no statistical tests or intervals, only R² values, which are recorded as expected values.
- **Expected values:** in 5 claims: R² of 0.79, 0.72, 0.75 and 0.69, and the offset of about 1 mL/kg. The offset has a tolerance of 0.5 mL/kg, not 10%, because the paper gives it as "approximately 1"; the reason is stated in the file.
- **Criteria:** all 20 other claims have one.

**Details the paper leaves open, with the readings named:**
- **How breaths are separated:** (B1) the breath boundaries in the dataset's processed files; (B2) from one start of inspiration (flow turning positive) to the next.
- **Tidal volume:** (V1) the integral of flow over inspiration; (V2) maximum minus minimum of the volume within the breath.
- **Peak expansion:** (P1) the maximum minus the value at breath start; (P2) maximum minus minimum.
- **R²:** the fit with an intercept (squared Pearson correlation) as the main reading, since the paper reports an offset; a fit through the origin as a variant.
- **Mean breath:** breaths resampled to a common length, or aligned at their start.
- **Offset:** read where the fitted line crosses zero tape motion, or as the intercept of the reversed fit.
- **Loop width (Figure 12):** area normalised by the chest and abdomen ranges, or raw area; and ZEEP only, or each PEEP level.
- **Panting's "higher median abdominal contribution":** higher than normal breathing, or higher than both normal and deep.
- **Which subjects vape:** the dataset's own labels; otherwise subjects 15, 17 and 25 (whose use Table 3 counts in inhales), or all eight smokers or vapers.
- **"Women less variable" (Figure 4a):** residual spread of a fit per sex, R² per sex, or residuals from the pooled fit.
- **Measures I fixed because the paper only shows the effect in figures:** the asthmatic slopes (4b), breath-to-breath consistency within a subject (Figures 6 to 8, Kruskal-Wallis), the chest-lags-abdomen timing, and "relatively consistent" medians in deep breathing (a Friedman test). Each criterion says the measure is this file's choice, not the paper's.

**Missing from the paper:**
- It does not say which of the 30 subjects was excluded, or whether the Table 1 numbers are the dataset's own. The link claim recovers both from demographics.
- It does not separate vapers from smokers.
- It reports no per-subject numbers. The claim that individual subjects correlate better than the pooled fit is only stated as such in the abstract, so that claim rests on the Results sentence about Figure 5.
- It describes no breath-processing steps, so the analysis depends on the readings above.
