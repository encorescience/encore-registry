## A. Outcomes

Counted from the table below against the 44 ids in the claims file: 29 reproduced, 9 partially reproduced, 6 not reproduced, 0 blocked. "Main" is the notebook's assumed fit. Cell numbers are 0-based; R is the recordings notebook and M the model notebook.

| Claim | My outcome | Reason |
|---|---|---|
| recordings-and-units | not_reproduced | 11 recordings, not 19; largest has 189 units, not 247; mean 113.7 units (133.2 to 162.8 needed). Only the duration matches (40.9 min). Mice and the single/multi split are untestable (R16). |
| mean-firing-rate | not_reproduced | 1.79 and 1.74 Hz, against 2.7 to 3.3 (R18). |
| fig1c-pcs-for-95-percent | not_reproduced | 51.0%, against 40.5 to 49.5. Without rec 10 it is 49.6%, still just outside (R20). |
| fig1ef-power-law-avalanches | reproduced | Size range is at least 1.5 decades in 11 of 11, duration in 10 of 11, and similar under every bound (R22). |
| fig1g-crackling-noise | partially_reproduced | Main misses both exponents (16 to 19% off). Both pass with a continuous duration likelihood, which [D] allows, with ref. 38 bounds, and with discrete sizes under slope (a). The result turns on an open reading (R24). |
| fig1ei-five-pcs-keep-criticality | partially_reproduced | Ranges hold in 11 of 11. The law holds in 6 of 11 under main with slope (a), but in only 3, 2 and 2 under the other named readings (R26). |
| fig1ef-rest-not-power-law | not_reproduced | Main: size below 1.5 in only 4 of 11, both below in 4. It would be reproduced with ref. 38 bounds (7 of 11) or a 10-per-decade cut-off grid (6 of 11) (R28). |
| fig1j-first-pcs-carry-power-law | reproduced | PCs 1 to d stay at 1.5 or more in 11 of 11; PCs d+1 to N fall below by d = 13 in 10 of 11. Fails with no bounds (R30). |
| fig1k-critical-dimension | not_reproduced | Reading (a): largest dc 17 (11.7 to 14.3 needed), above 3 in 7 of 11. Reading (b) is undefined everywhere. Ref. 38 bounds give 4 of 11 above 3, which would be partial (R32). |
| figs1-subspace-stable | partially_reproduced | The best combination has 9 of 11 above 0.9 (500 ms, whole-recording dc); 10 are needed (R34). |
| figs1-stability-needs-coarse-graining | reproduced | Median 0.65 at 5 ms, against 0.91 and 0.97. Below 0.9 in 10 of 11, or 10 of 10 with dc found at 5 ms (R36). |
| cv-spike-count-range | not_reproduced | All three readings leave 0.315 to 0.605; recording means run 0.297 to 1.019 (R38). |
| cv-isi-range | reproduced | For the merged train, recording means are 1.02 to 1.25 and time means 1.07 to 1.27, both inside (R40). |
| figs2-unrelated-to-running | reproduced | No p below 0.0125 under main (smallest 0.33). With n = 11 the intervals are very wide, so this is weak support (R42). |
| figs3-discard-20-percent | reproduced | 10 of 11 above 0.9 with the claim's seed. Fragile: one of five seeds gives 9, and so does ref. 38's dc (R45, R92). |
| figs3-discard-half | reproduced | Marginal. The five seeds give 0.798, 0.806, 0.803, 0.800 and 0.802, mean 0.802. The claim's own seed is below 0.8 (R46). |
| figs3-discard-top-loadings | partially_reproduced | 0.840 and 0.834 rounding 2% down, 0.740 and 0.726 rounding up. The two allowed readings disagree (R48). |
| fig2a-variance-first-five-pcs | reproduced | 24.1% at 10 ms, 51.8% at 500 ms; the rise per decade is 16.3 against 1.0 points (R50). |
| fig2b-engaged-neurons | reproduced | Original counts: 5.0%, 18.6% and 40.5% at 3, 50 and 500 ms. Fails for rebuilt counts (R52). |
| fig2c-correlation-with-population-sum | reproduced | 0.520, 0.758 and 0.907 at 1, 10 and 50 ms (R54). |
| fig2d-range-needs-coarse-graining | reproduced | Highest means below 10 ms are 1.96 and 1.84; above, 3.32 and 3.46. The 1.96 is close to the limit (R56). |
| fig2d-remaining-pcs-never-two-decades | reproduced | Highest mean 1.73. Single recordings exceed 2 in 7 of 143 cases (R58). |
| fig2f-threshold-dependence | reproduced | (i) and (ii) both hold under main, cont and ref38 (R60). |
| figs4-zero-threshold-misses-power-law | reproduced | Zero is below 8% at every bin from 50 ms, for sizes and durations (R62). |
| fig2g-size-exponent | partially_reproduced | The value holds (1.52 and 1.47). The course fails: 0.30 change from 1 to 10 ms, against a 0.48 spread above 10 ms (R64). |
| fig2gj-scaling-law-above-10-ms | partially_reproduced | Main agreement above 10 ms is good (5 to 9%). Disagreement below 10 ms depends on the reading: only 8% and 11% for fixed dc, slope (a) (R66). |
| figs5-exponential-without-coarse-graining | reproduced | 11 of 11 with discrete likelihoods on the full sum, and for sizes in the critical subspace (R70). |
| figs5-power-law-with-coarse-graining | reproduced | Full sum: 11 (continuous durations) or 10 (discrete) of 11, with 10 needed. Critical subspace: 10 or 9 (R72). |
| figs5-lognormal | reproduced | With discrete durations, 11 of 11 for both at one ⟨ISI⟩ and 11 of 11 for sizes at 30. With continuous durations only 2 of 11 pass at one ⟨ISI⟩ (R74). |
| fig3gh-experiments-in-isi-units | reproduced | Size range 1.96 at one ⟨ISI⟩ and at least 2.13 from 15 up; durations also larger (R76). |
| fig3gh-isi-units-more-consistent | partially_reproduced | Smaller spread for both ranges under reading (b), larger for both under (a), the comparison of the paper's own axes (R78). |
| fig3c-model-critical-at-one | reproduced | Holds for all units with the claim's seed and 3 of 4 others. With 200 units the lag is flat from 0.85 to 0.90 (M9). |
| fig3dg-model-power-law-near-criticality | reproduced | mu (a): 5 of 5 seeds under main and ref38. mu (b) fails (M11). |
| fig3f-model-exponents-match | reproduced | mu (a), main: all three exponents inside, ratio off by 2 to 8% (slope a) or 1 to 9% (slope b) (M13). |
| fig3gh-experiments-match-near-critical-model | reproduced | mu (a): size difference 0.37 against 1.45, duration 0.20 against 1.12, in 5 of 5 seeds (M15). |
| fig3i-model-one-dimensional | reproduced | mu (a): 3.19 falls to 1.13 at 15 ⟨ISI⟩ and 3.53 to 1.15 at 30, in 5 of 5 seeds (M17). |
| figs6-model-subsampling | partially_reproduced | Spread 0.82 at 0.99, against 1.30 and 0.60, so it is not smallest. The 200-unit part holds in 5 of 5 seeds (M19). |
| figs7-local-connectivity-higher-dimension | reproduced | mu (a), main: dc falls from 18 to 34 at side 3 to 1 to 5 at side 9, in all 20 runs (M21). |
| fig4cd-variance | reproduced | 11 of 11, median ratio 30 (R82). |
| fig4d-skewness | reproduced | Medians 1.47 and 0.20. See problem 7 (R84). |
| fig4e-autocorrelation | reproduced | 0.25 s against 0.05 s; longer in 8 of 11, tied in 3 (R86). |
| fig4f-pairwise-correlations | reproduced | 11 of 11, medians 0.348 and 0.054. For absolute correlations, 8 of 11, with ties where dc = 1 (R88). |
| fig4g-wheel-speed | reproduced | The criterion is met, but trivially with the paper's filter (+0.003 and +0.001). Only the unfiltered result has substance (+0.096 and +0.037, 9 of 11) (R90). |
| tables1-previous-studies | partially_reproduced | Marked blocked, but testable. The 12 rows not shaded all have bins of 16 ms or more, but there are 12, not 10. Reading (a) gives 10 rows and includes a 3 ms bin. |

**Archive check.** Figshare 25451788 has only version 1, with 23 files: a README, 11 SPK files and 11 WS files. It holds no analysis code. The names and MD5s match those printed in R3.

**Blocked claim.** Table S1 is a clear image on page 11 of sciadv.adj9303_sm.pdf in the PMC open-access bucket (md5 matches the claims header). "Exists only as a picture" is not a reason to block it, because all 23 rows are legible.

## B. Problems

1. **[affects a conclusion] Exponent bounds (`crit.BOUNDS`, R11, R24, R28, R32).**
   - The main fit uses 0.9 to 3.5, from a routine in a 2026 repository of the authors. I confirmed those bounds in `plfit2023.m`.
   - The Methods say the fit builds on ref. 38 and that the main change was the goodness-of-fit rule. That makes ref. 38's bounds (0.7 to 2.0, confirmed in `PLfitPLrange.m`) at least as well supported.
   - Both are run, but the choice changes fig1g, fig1ef-rest and fig1k, and also figs3-discard-20-percent through dc. The conclusions should say so.

2. **[affects a conclusion] The "authors" fit is not the full `plfit2023.m` (`crit.FITS`, R14, R28).**
   - That routine uses 10 cut-offs per decade and a discrete likelihood for whole-number data, which includes full-sum sizes. Main uses 40 per decade and continuous sizes.
   - `auto` and `grid10` each change one of these, but they are never combined.
   - The finer grid follows the Methods ("all the possible pairs"). Even so, fig1ef-rest moves from 4 to 6 of 11 with `grid10`, and two size ranges sit at 1.52.

3. **[affects a conclusion] Exponents at the bounds are averaged as estimates (R64, R66).**
   - At 1 ms, several recordings have tau at or near 0.9 or 3.5, and the full sum averages exactly 3.50.
   - The course of tau in fig2g and the gaps below 10 ms in fig2gj therefore partly measure the bounds. The fig2g course changes from false to true with the `wide` bounds.

4. **[affects a conclusion] tables1-previous-studies is wrongly blocked (cell 0 of both notebooks).** See section A.

5. **[affects a conclusion] The deposit is not the paper's sample (R3, R8).**
   - Eight recordings are missing, including the 208-unit example.
   - No unit fires above 10.0007 Hz or has fewer than 100 spikes, which suggests a rate and count filter the paper does not describe.
   - This could explain the low rate and unit counts, and may affect the PC share and CV. The three failed descriptive claims are therefore not clean evidence against the paper. The notebook prints these numbers without drawing the inference.

6. **[affects a conclusion] Wheel and spike alignment is not established (R5).**
   - In all 11 recordings the wheel trace ends 18.8 to 18.9 s before the last spike. Such a constant gap could mean an offset start.
   - The check covers lags within 3 s and beyond 30 s, so it skips 19 s. Two recordings are "not established", and in some others the peak is at or near the edge of the 3 s window.
   - Peaks near zero in recs 0, 5, 6 and 10 argue for alignment, but fig4g depends on it.

7. **[does not affect a conclusion] Median skewness hides large values (R84, claims file).** The desynchronized median of 0.20 averages out opposite signs. By my calculation from the printed values, the median absolute skewness is 0.78, and 7 of 11 are at 0.5 or more. "Close to Gaussian" is not supported for most recordings, though the criterion as written passes.

8. **[does not affect a conclusion] The fig4g criterion accepts a null result (R90, claims file).** Medians of +0.003 and +0.001 satisfy it. The conclusion should rest on the unfiltered variant and say that the paper's filter removes the effect.

9. **[does not affect a conclusion] Continuous likelihood on whole-number data at one ⟨ISI⟩ (`aic_table`, R68 to R74).** The continuous duration results favour the power law by about 50,000 AIC units, which I read as an artefact of ties at the minimum. The discrete values (about 10,000 to 80,000) are closer in sign and size to Fig. S5, so I used them.

10. **[does not affect a conclusion] Dropping rec 10 is incomplete (R78).** The "without rec 10" lines still use a mean ⟨ISI⟩ of 7.49 ms, which includes rec 10 (29.8 ms).

11. **[does not affect a conclusion] Unstated choice (R48).** Signed loadings are oriented so that each PC sums to a positive value. This is the author's own rule and is not declared.

12. **[does not affect a conclusion] mu (b) is not a live alternative (M11 to M21).** `mhpSim.m` sets `muMax = muMaxN/N`, which supports reading (a). Failures under (b) should not count against the model claims.

13. **[does not affect a conclusion] Claims file.**
    - All main-text quotes match the paper, and I found no misreading.
    - The premise in recordings-and-units that "the same recordings are counted" is false for this deposit.

**Checks that passed.** On synthetic input I checked avalanche extraction, power-law recovery, PCA sums, the critical-dimension rule, the filter, AIC model selection, the lattice eigenvalues and the simulator's rates. All behaved as described. Exponential data gave about 1.0 decade under main and 1.1 under ref. 38 bounds. The halves analysis has no leakage.

## C. What I could not check

- **docs/protocol.md and docs/archives/** were not in the directory. I worked from your instructions and the claims file, including on how to treat seeds and split readings.
- **Wheel alignment.** Correlations at all lags from −30 to +30 s, plus the first wheel timestamp per recording, would settle problem 6.
- **Exponents at the bounds.** A count per bin of fits where tau equals a bound, and the fig2g and fig2gj means without them, would settle problem 3.
- **The authors' exact fit.** A run combining `auto` with the 10-per-decade grid on all recordings would settle problem 2.
- **Grid accuracy.** The all-pairs check covers one recording and 1,500 avalanches. The same check on PCs 6 to N for recs 0 and 3 (both 1.52) would show whether they stay above 1.5.
- **fig1ei margin.** Unrounded ratio and slope for rec 8, which prints as 1.70 against 1.54, would show how close the sixth recording is to the 10% limit.
- **Loading, checksums and data-derived numbers.** I did not download the data or re-run the notebooks, as instructed, so these rest on the printed outputs.
