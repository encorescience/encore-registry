## A. Outcomes

I used the leading readings (T1, S1, R1, W1) where the claims file names them, and I note where other readings disagree. `docs/protocol.md` was not supplied, so I could not apply its rule for disagreeing readings. If that rule requires agreement, the claims marked † need another look. Of the 30 claims in the claims file, 16 were tested and 14 are blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig3c-two-groups | not_reproduced | No day is within both limits under T1/T2 × S1/S2 or any of five seeds. T1 S1 false-positive overlap is 0.86–0.91 for Group 1, against a limit of 0.0377 (cell 11). See B2 for the likely cause. |
| fig3d-group1-falls † | reproduced | Leading reading: −6.00 spikes/s, p = 3.3e-5, n = 11 (cell 17). All four T2 readings fall with p = 0.061–0.10 (partial), but T2 is mis-set (B1). |
| fig3d-group1-recovers † | reproduced | +4.40, p = 9.7e-5, n = 9 (cell 19). 12 of 16 readings reproduce. The four partial ones are all T2 with W2. |
| fig3d-group1-returns-to-baseline | not_reproduced | The criterion is judged on the leading reading only: −0.93 [−1.74, −0.11], p = 0.030 (cell 21). This is fragile: 13 of 16 readings give p ≥ 0.05, and so do thresholds of 4.5–6 SD. |
| fig3d-group2-rises | reproduced | +5.65, p = 5.0e-4. All 8 readings agree (cell 23). |
| fig3d-group2-recovers | reproduced | −3.99, p = 4.9e-4. All 16 readings agree (cell 25). |
| fig3d-group2-above-baseline † | partially_reproduced | +0.71, p = 0.063 (cell 27). Readings split 2 reproduced, 10 partial, 4 not reproduced. |
| fig3-hypoxia-repeatable-days | reproduced | Group 1 falls and Group 2 rises on all three days in every reading. Under T1, 11 of 11 events do both (cell 29). |
| table1-refractory-below-017 † | not_reproduced | T1 has 2 of 6 values below 0.17, with Group 1 at 0.45, 0.71 and 0.70 (cell 31). T2 has 5 of 6 (partial), but that rests on B1. |
| table2-group1-more-undetected | reproduced | Group 1 exceeds Group 2 on 3 of 3 days under T1 (cell 33). The day-16 value is only 0.0006, against 0.1472 in the paper. |
| table2-few-censored-overlapping | partially_reproduced | 8 of 12 values are within limits under both T1 and T2: censored 6 of 6, overlap 2 of 6 (cell 35). |
| fig4a-pc-stable | partially_reproduced | Reading (a) holds for 6 of 6 and reading (b) for 3 of 6, under both T1 and T2 (cell 37). Reading (a) is nearly automatic (B4). |
| fig4b-crosscorrelation-trend † | reproduced, weakly | T1 day 10: slope +19.1, p = 0.0066. T2: slope +2.3, p = 0.71 (cell 39). Mean rates are 20.0 Hz below zero lag and 21.0 Hz above. |
| fig4cd-refractory-day10 | not_reproduced | Group 1 exceeds Group 2 by count and by fraction under T1 (96 vs 13; 0.71 vs 0.10) and T2 (10 vs 1; 0.12 vs 0.03) (cell 41). |
| methods-five-components | not_reproduced | Five components hold 95.4–98.2% under T1/T2 and S1/S2. None exceeds 99% (cell 43). |
| snr-above-10db | partially_reproduced | Every glossopharyngeal group and recording exceeds 10 dB, the lowest at 10.1 dB (unfiltered, 10 log10) (cell 45). There are no vagus data, and the criterion makes that case partial. |
| fig2c-snr-levels, fig2c-snr-stable | blocked, data_missing | These need three subjects over 10 weeks. The archive has one rat on days 7–16. |
| fig2b-impedance-stable | blocked, data_missing | There is no impedance series, and the impedances stored in the recordings are 0 (cell 47). |
| fig2a-flexural-rigidity, suppfig1a-conductive-flexible, suppfig5-no-triboelectric-noise | blocked, data_missing | There are no bench data. |
| fig1f-vagus-16-weeks, fig5-vagus-gastric-bursts | blocked, data_missing | There are no vagus recordings. |
| fig6-7-no-inflammation, fig6-7-thin-encapsulation, disc-thinner-than-other-implants | blocked, data_missing | There are no histology images. The only jpg is the banner. |
| fig8-threshold-slope, fig8-threshold-rise-week4, disc-stimulation-16-months | blocked, data_missing | There are no stimulation data. |

**Archive check of the blocked claims.** I queried the Pennsieve API and the version 1 manifest.
- The manifest lists 7 distinct `.rhd` recordings, each stored twice, all from rat GN060716 on days 7, 10 and 16.
- The rest is three `.m` files, spreadsheets, metadata CSVs, readmes and the banner.
- The dataset description mentions only the glossopharyngeal hypoxia experiment.
- No blocked claim can be tested, even in part, by its own criterion. The glossopharyngeal SNR ratios in cell 45 (High 37.8, Medium 29.7, Low 22.7) are not a test of Figure 2c.

## B. Problems

1. **[affects a conclusion] `cnt_sort.undetected`, used in cells 9 and 33: the port differs from UMS2000.**
   - `undetected.m` at the cited commit sets the starting SD from values at or above the mode (`thresh_val>=m`). The port uses values at or below it (`crit[crit <= m]`). The difference is not disclosed.
   - The mode search range and SD grid both depend on that starting value. When the mode is near threshold, the port underestimates the fraction.
   - On synthetic Gaussians cut at threshold (mean of 20 runs):

     | True fraction | Port | Original formula |
     |---|---|---|
     | 0.25 | 0.15 | 0.25 |
     | 0.37 | 0.12 | 0.39 |
     | 0.45 | 0.09 | 0.43 |

   - The two agree at low fractions, so the T1 result for table2-group1-more-undetected probably stands.
   - T2 is chosen by matching this fraction to 0.12–0.17. The jagged, non-monotonic scan in cell 9 fits this error, and the T2 thresholds (5.2, 6.9 and 6.5 SD) are probably too high.
   - All T2 results are therefore unreliable. This matters most where T1 and T2 disagree: group1-falls, table1 and fig4b. At a uniform 5 SD, for example, group1-falls has p = 0.00037 and table1 has 3 of 6.
   - Cell 6 misses the error because it tests only one easy case (true 0.159). The statement in cell 7 that the ported measures "behave as they should" is too strong.

2. **[affects a conclusion] `detect`, cells 11, 31 and 41: possible repeat detections were never checked.**
   - Every local maximum above threshold counts as a spike, with no dead time. This follows the paper's wording. However, `ss_detect` enforces a 0.75 ms shadow, and the refractory formula subtracts that shadow although none was applied.
   - On day 10, Group 1 has a detached tail of several hundred events (387 with PC2 below −20 µV, cell 12). The cross-correlation has an isolated peak at −2 ms (cell 39 figure), meaning small Group 1 events just before Group 2 spikes.
   - These may be secondary peaks of the same spikes. They could inflate Group 1 violations and draw one mixture component onto the tail, which would explain overlaps near 0.9.
   - The failures of fig3c, table1 and fig4cd may therefore partly reflect detection rather than the nerve groups. The notebook does not test this.

3. **[affects a conclusion] Dependence on C1 (cells 11, 31, 35, 37, 39, 41).** The paper says spikes were separated by hand in `splitmerge_tool`. The claims file says outcomes for Figure 4 and Tables 1 and 2 under C1 rest on assuming that the fcm clusters were used. The remaining notebook text does not mention this. Negative outcomes there do not show that the paper's own clusters fail.

4. **[does not affect a conclusion] fig4a, cell 37, and an omission in the claims file.**
   - Per-day centring places the two groups on opposite sides of zero every day, so reading (a) passes almost by construction. It also hides the day-16 amplitude drop.
   - The Supplementary Figure 6a and 7a axes run from 0 to 120 and 0 to 80 on PC1. `plot_features` projects uncentred waveforms, so the paper's plots are probably per-day and uncentred. Neither the claims file nor the notebook includes that reading.
   - From the mean heights in cell 11, I expect day-16 Group 2 (12.0 µV) to lie nearer day-7 Group 1 (10.0) than day-7 Group 2 (15.7). The claim would then still be partial.
   - The supplementary legends say each plot uses that day's data, which favours per-day components over reading (b). The claims file calls this open.

5. **[does not affect a conclusion] fig4b, cell 39.** The day-10 correlogram rises to about −15 ms, dips around zero and then declines slowly. It is not a steady upward trend. The regression also treats neighbouring bins as independent. The claims file prescribes this test, so the outcome stands, but the support is weak.

6. **[does not affect a conclusion] Seeds.** All five seeds give identical results. This shows that fcm converges, not that the groups are distinct. In cell 12, the group separation (d′ 2.56–2.87) is close to that of a single Gaussian cloud split by fcm (2.63–2.64), which supports not_reproduced for fig3c.

7. **[does not affect a conclusion] Author's choices, all disclosed.** These are joining trigger drops under 1 s (it recovers the paper's 11 events), the 2.5–8 SD search range, the centred window with a trailing variant, and the extra threshold T3, which decides nothing.

**Checks that passed**
- The filter, nerve channels and 3 V trigger level match the authors' scripts in the dataset.
- The refractory, censored, overlap and cross-correlation ports match the UMS2000 source, including the lag sign.
- `mean_rate`, `trigger_runs` and `xcorr` behave correctly on synthetic inputs.
- Event windows, the exclusion of experiments 1 and 2 from recovery comparisons, the paired tests and the units are correct.
- No results are hard-coded. Table 2 values are used only to set T2 and T3, and the claim about those values is judged under T1 only.
- I found no misquoted passage or wrong expected value in the claims file.

## C. What I could not check

1. **Corrected T2 results.** Needed: the cell 9 scan with `crit >= m`, the resulting T2 thresholds, and the T2 rows of every claim rerun.
2. **Whether Group 1 violations are repeat detections.** Needed: a histogram of intervals under 3 ms between all detections, the mean waveform of the tail events, and fig3c, table1 and fig4cd rerun with a 0.75 ms dead time.
3. **What the overlap fit converged to.** Needed: the weights, means and covariances of the fitted components, and the overlap computed at the starting clusters.
4. **Uncentred per-day component scores for fig4a.** Needed: the group centroids of those scores.
5. **The numbers against raw data.** I did not download recordings or rerun the notebook, as instructed. The `.rhd` reader was checked only by reading the code and by the plausibility of cell 3.
6. **The protocol's rule for disagreeing readings, and the image-only values.** `docs/protocol.md` and `docs/archives/` were not supplied. The Figure 3d rate table exists only as an image, so the rates in cell 14 could not be compared with the paper's.
