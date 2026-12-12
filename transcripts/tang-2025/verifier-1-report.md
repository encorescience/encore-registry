**Verification report, round 1: Tang et al. 2025 (doi:10.1177/0271678x251353141) on DANDI:001537 0.260921.1805**

The claims file lists 27 claims. My outcomes: 18 reproduced, 1 partially reproduced, 3 not reproduced, 5 blocked.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| github-stallogram-link | reproduced | Cell 16: all 12 repository datasets match one NWB file each by name, subject, sex, and OCT and Bessel frame counts (160 and 700). The clock check in cells 17 and 19 is weak, but the criterion does not use it to decide. |
| fig2ab-double-exponential-fits-better | reproduced | Cell 21: the double exponential has the higher R² for both methods (Bessel 0.99928 against 0.98919; OCT 0.99811 against 0.99413). The Bessel gain (0.0101) is larger than OCT's under reading (a) (0.0040) and reading (b) (0.0047). |
| tables2-single-exponential-coefficients | reproduced | Cell 24: all 6 coefficients are within tolerance, most to 3 decimals (for example Bessel A 17.604 against 17.61, OCT tau 12.338 against 12.34). |
| tables3-double-exponential-populations | reproduced | Cell 26: 8 of 8 values are within tolerance and all five relations hold. Bessel A slow is at its bound of 100 with tau slow 184, as the criterion expects. |
| fig2c-downsampled-bessel-matches-oct | reproduced | Cell 28: 160 of 160 points lie inside the OCT mean ± SD. At 20 min the down-sampled curve is 8.0% from OCT, against 39.7% for the full Bessel curve. |
| fig2c-long-stalls-similar | reproduced | Cell 30: 160 of 160 points lie inside the band, and the 20-min values differ by 3.1%. |
| figs1-one-hour-shifts-to-slow | reproduced (fragile) | Cell 32: the fit is degenerate. Both components are at A = 100 with tau of about 850 min, so all amplitude sits in a population with tau far above 60 min. The notebook's own sort by shorter tau gives a slow share of 0.500, which would make this partial (problem 1). A straight line fits as well (R² 0.972 against 0.971). |
| figs7-10min-fits-equal | reproduced | Cell 34: R² is 0.99903 (double) and 0.99862 (single); both are within 0.999 ± 0.001. |
| fig3a-rates-exponential-minority-frequent | reproduced | Cell 36: the counts are exactly 247 and 320. High-rate share is 0.247 (OCT) and 0.138 (Bessel). Low rate holds under reading (b) for both methods. Under reading (a) OCT is at 0.486, as the claims file anticipated. The histograms fall from bin 1 to bin 3. |
| fig3b-oct-fewer-low-rate | reproduced | Cell 38: Bessel is higher at p < 0.05 in 9 bins (paired) and 11 bins (two-sample). OCT is never significantly higher. |
| figs3-duration-not-related-to-rate | not_reproduced | Cell 40: rank-sum (a) and Spearman (d) are significant in both methods (p ≤ 3e-6), and (c) is significant for Bessel (p 0.0007). Only the t-test (b) is not significant (0.055 and 0.68). The criterion requires no significant reading, so it fails; but the readings disagree, and (a) and (d) are partly an artifact (problem 2). |
| figs4-imaging-sequence-no-effect | blocked (data_missing) | Confirmed in the archive: the API lists 12 assets and 7 subjects (001 to 007), all main-experiment sessions. The repository has no control data either (cell 66). |
| fig4-most-stalls-short | reproduced | Cell 42, reading (ii)(a): the counts are exactly 809 and 662; OCT has 0.790 of stalls under 10 s and Bessel 0.822. |
| fig4-duration-distributions-comparable | not_reproduced | Cell 44: 12 of 32 bins (paired) and 14 of 32 (two-sample) differ at p < 0.05, all at 33.75 s or longer. The largest mean difference is only 0.043. |
| fig5a-repeatability-10min | blocked (metadata_insufficient) | No capillary identity across weeks: the OCT stall-o-grams hold only stalling rows, and the Bessel row counts differ by week (cell 46). The consecutive half is computable: under reading (b), OCT 72.7 and Bessel 43.7 are both within tolerance, with Bessel below OCT. |
| fig5b-repeatability-20min | blocked (metadata_insufficient) | Needs capillaries matched across weeks and across modalities. Neither the NWB files nor the stall-o-grams give capillary positions. |
| fig5-bessel-repeatability-rises-with-duration | blocked (metadata_insufficient) | Depends on the 1-week values, which cannot be computed (same reason as fig5a). |
| fig6c-frequent-stallers-repeat | reproduced | Cell 48: both readings rise monotonically for both methods (README reading: OCT 0.52 to 0.91, Bessel 0.34 to 0.86). |
| fig6d-oct-more-frequent-stallers | reproduced | Cell 50: OCT is above Bessel at x = 2, 3 and 4 (0.64, 0.41, 0.28 against 0.48, 0.25, 0.15). |
| fig7a-stroke-incidence-differs | reproduced | Cell 52: under every weighting, day 2 has p ≈ 1e-5 and week 1 p ≈ 0.0056 (the paper gives 0.0001 and 0.005), both with higher incidence. |
| tables4-stroke-prevalence | not_reproduced | Cell 54: only 2 of 5 prevalences are within tolerance (day 2 3.32 against 2.90 ± 0.31; week 1 1.48 against 2.02 ± 0.2; week 2 0.97 against 1.08 ± 0.06). Partial needs at least 3. |
| fig7bc-stroke-shift-to-frequent | reproduced | Cell 56: the counts are exact (140, 181, 179, 170, 180). Under reading (b), day 2 has p 0.049 (paired) and 0.039 (two-sample), and week 1 has 0.025 and 0.036, both lower than baseline. Day 2 is borderline. |
| fig7d-stroke-more-stalls | partially_reproduced | Cell 58: the totals exceed baseline under both readings. Under neither reading do all baseline-occupied bins rise at both day 2 and week 1 (week 1 fails at 26.25 s and 236.25 s, or at 63.75 s and 236.25 s). |
| fig7e-stroke-short-stalls-fraction | reproduced (fragile) | Cell 60: only reading (ii) with the paired test passes (week 2 at 11.25 s, p 0.016; week 4 first bin, p 0.015). Reading (i) and the two-sample test fail at week 2. |
| discussion-more-stalling-in-bessel | reproduced | Cell 62: Bessel has more stalling capillaries in 7 of 12 pairs, exactly at the threshold, and 320 against 247 in total. |
| discussion-plasma-only-stalls | reproduced | Cell 64: reading (a) gives +2.81 points of incidence, and stalling capillaries rise 16.4% (per-dataset mean) or 15.0% (pooled). Both are within tolerance. |
| figs8-branch-order-venous | blocked (data_missing) | No branch-order field is in either source. In principle branch order could be traced by hand on the NWB Bessel images, but stall-o-gram rows have no positions, so stalls cannot be linked to segments. |

### B. Problems

1. **[affects a conclusion] Cell 32, `components`, figs1.** The default-start fit returns two identical components (tau 850.2 and 850.5 min). Sorting by the shorter tau labels one of them "fast" and gives a slow share of 0.500, which fails the 0.91 criterion. Counting components with tau above 20 min gives 1.000. The outcome turns on how a degenerate fit is labelled, and the notebook prints both without resolving it. The other start points reach a higher SSE (229.8 against 224.9), so the default-start fit stands.
2. **[affects a conclusion] Cell 40, figs3.**
   - The criterion has no verdict when its readings disagree, which is the case here.
   - Readings (a) and (d) are confounded by the number of stalls per capillary. Most stalls are one frame long, so low-rate capillaries (1 or 2 stalls) mostly have a mean duration equal to the minimum (OCT median 7.50 s). Averages over 6 or more stalls almost always sit above it. That alone produces a rank difference.
   - `stats.ranksums` has no tie correction (it is conservative here, so the direction holds).
   - The flaw is in the claims file's readings; the notebook followed them as written.
3. **[affects a conclusion, possibly] Cell 54, tables4.** The time axis `np.arange(80)*7.5/60` (starting at 0) is carried over from Figure2.m and not checked against Figure7.m. The prevalence term is sensitive to the time origin, and no alternative origin was tried. The healthy fits match Tables S2 and S3 to 3 decimals, so the convention is probably right, but this is unverified for the stroke data.
4. **[does not affect a conclusion] Cells 45 and 46, fig5a.** The whole claim is marked blocked, but the consecutive half was computed and not judged. Reading (b) puts both consecutive values within tolerance with Bessel below OCT. That should be recorded as partial evidence. The criterion's ordering condition at 1 week still cannot be met.
5. **[does not affect a conclusion] Cell 28, `T_DOWN`.** Each down-sampled subset `s::4` is timed from 0, ignoring its offset of s × 1.75 s. The effect is at most 5.25 s on the curves, against 160 of 160 points inside the band.
6. **[does not affect a conclusion] `healthy_datasets`.** The Bessel total is taken as the row count, 210 for Mouse002_1, where the statistics file uses 209 (cell 5 shows a difference of at most 0.10 points). Code 3 is treated as not stalled; this is a stated assumption, and the 321 variant is reported.
7. **[does not affect a conclusion] Cell 48, fig6c.** The recomputed counts differ from the repository's precomputed `OCTRepeatRate.mat` (for example 247 against 241 at x = 1, and 128 against 115 repeating). The difference is not explained, though both are monotone.
8. **[does not affect a conclusion] Cells 17 and 19, clock check.** The evidence that the annotations share the images' clock is weak:
   - Only 4 of 12 files have a lag-0 mean above every far lag.
   - For OCT, the lag-0 value (0.488) is below several shifted lags (up to 0.555).

   The link therefore rests on names and frame counts only. The claims file does not use the clock check to decide the outcome.
9. **[does not affect a conclusion] Claims file, fig3a low-rate reading (b).** "Below 0.3" is the exact complement of the high-rate group, so "more than half low" follows automatically whenever "fewer than half high" holds. Under that reading the condition tests nothing new.
10. **[does not affect a conclusion] Cell 60, fig7e.** The pass comes from 1 of 4 reading combinations over several bins, with no correction for multiple comparisons. The criterion allows this, but the result is fragile.

**Helper checks.** I ran these on synthetic inputs and found no errors:
- `mhist` assigns every edge value (rates k/20 and k/10, durations n × 1.75 and n × 7.5) to the lower bin.
- `runs`, `drop_short`, `cum_incidence` and `mean_durations` give the right values.
- `weighted_logrank` matches lifelines exactly for log-rank, Wilcoxon, Tarone-Ware and Fleming-Harrington(1,0).
- `fit_curve` recovers known double-exponential parameters.

### C. What I could not check, and the output that would have let me

- **Figure7.m's time axis and how it calls the stroke fit** (problem 3). A tables4 fit with t = (1:80) × 7.5/60, printed next to the current one, would settle it.
- **The repository's full file list and the fields of the statistics `.mat` files.** Only the directory names are printed (cell 66), so I cannot confirm that nothing in the repository matches capillaries across weeks or modalities (fig5a, fig5b, fig5-bessel). Printing `list(repo)` and the keys of one `_Stats.mat` and one `_w_Plasma.mat` would settle it.
- **Whether MATLAB's `0.025:0.05:2` edges match numpy's at rate values on a bin edge.** This could move borderline bins, such as fig7bc day 2 at p 0.049. The per-bin counts of capillaries whose rate falls exactly on an edge would show how much is at stake.
- **figs1:** the fit with the fast component's tau bounded at or below 20 min (or the SSE over a grid of that tau) would show whether the degenerate solution is the only optimum.
- **figs3:** a tie-corrected Mann-Whitney test, and the same comparison among capillaries with equal stall counts, would separate a real difference from the averaging artifact.
- **fig5a:** a printed within-tolerance check of the consecutive values under each denominator reading.

The DANDI API confirms 12 assets, 7 subjects and the version status Valid. Nothing beyond the API was downloaded.
