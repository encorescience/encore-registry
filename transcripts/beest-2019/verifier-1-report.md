**Verifier report: van Beest et al. (doi:10.2139/ssrn.3441090), EBRAINS VKV1-X9C v1, round 1**

The claims file has 30 claims. The notebook tests 18 and treats 12 as blocked. I checked the archive's file list through the data proxy API: it holds 20 objects, the same as notebook cell 3.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-prf-model-fit | reproduced | Cell 15: the highest-r V1 stand-in pixel has r = 0.9888 (≥ 0.891), and the median r of V1 pixels above 0.75 is 0.961. This uses the reduced set of 112,744 Gaussians. |
| fig1d-prf-size-range | partially_reproduced | Only one session can be fitted; the criterion asks for pixels pooled across mice. The only passing low end (1st percentile, and 5th in the V1 stand-in) is 44.0, exactly on the 36–44 bound. The authors' own deposited example hemisphere fails the low end (54.5 and 56.0; cell 17). |
| fig1d-small-prf-region | blocked (data_missing) | There are no area maps and pixel maps exist for one session only (confirmed in the file list). A partial test on the one fitted session was possible (see B14). |
| fig1fg-smallest-at-focea | reproduced | Cell 19: the azimuth minimum is in the +5 bin (+10 if the 4-hemisphere bin is dropped) and the elevation minimum in the +20 bin, both within 10°. This rests only on the authors' deposited 10°-wide bins at 5° steps. |
| fig1hi-prf-size-linear-in-r-eccentricity | partially_reproduced | Cell 21: the mean OLS slope over 22 hemispheres is 0.781 (within 0.78 ± 0.078). The per-pixel r² is 0.782 in hemisphere 1 and 0.838 in hemisphere 2, so it is not above 0.81 in both. Reading (a) needs pixels that are not deposited. |
| fig1-minimum-fit-location | blocked (data_missing) | The 2-D surface and pooled pixels (MegaA/E/P) are absent (cell 7). Reading (a) could have been run on the one fitted session only. |
| figs3a-higher-areas-larger-same-centre | blocked (data_missing) | There are no area maps or per-pixel data for the 11 mice. |
| fig1jk-cmf-vertical-meridian | reproduced | Cell 23: binocular CMF exceeds monocular in 22 of 22 hemispheres, the azimuth maximum is at +10, and the elevation maximum is at +35 (more than 10° from 20). This passes narrowly (B4). |
| figs3b-binocularity-poor-predictor | blocked (data_missing) | No per-pixel azimuth is deposited, so the binocular and full models cannot be fitted. The focea-model mean r² can be read from the deposited per-hemisphere fits: 0.810, against the expected 0.81 (cell 21). |
| figs4-not-due-to-morphing | blocked (data_missing) | There are no rotated sessions in the file list. |
| fig2c-ephys-weak-slope | reproduced | Cell 26: 1794 sites, 89 penetrations, 28 MouseIDs; slope 0.0380, r² 0.0088, p = 6.7e-5. All are within tolerance. |
| fig2c-rf-size-below-30 | reproduced | Cell 28: every bin ≥ 30° with at least 10 sites has a mean below 30°; the largest is 28.82. |
| fig2d-layers-similar-slopes | reproduced | Cell 30, using r² > 0.3: n = 1003/337/452 and slopes 0.032/0.094/0.057, all positive with p < 0.05. The ANCOVA gives F(2,1786) = 2.997, p = 0.0502 (≥ 0.05). The outcome depends on the threshold (B6). |
| figs5a-2p-cell-rf-size-flat | reproduced | Cell 32: no predictor is significant in the same direction in all three mice, and the largest absolute r-eccentricity slope is 0.035 (below 0.2). |
| fig4c-cmf-azimuth-elevation | partially_reproduced | Cell 34: the periphery mean is 0.0131 (beyond 15°) or 0.0120 (beyond 30°), outside 0.009–0.011 under both readings. The binocular-to-periphery ratio is 1.64 or 1.78 (at least 1.5). |
| fig4e-scatter-increases-with-eccentricity | reproduced | Cell 36: under reading (b), sliding windows, the slope is positive with p < 0.01 in 3 of 3 mice for both fits and all five seeds. Under reading (a) with the least-absolute-residual fit it holds in 2 of 3. |
| binocular-scatter-no-difference | reproduced | Cell 38: one-sided p > 0.05 in all three mice for both residual sets. See B9: the opposite tail is significant in M3. |
| fig4h-scatter-analysis-slope | reproduced | Cell 40: only reading (b), mean centre, passes, with a mean 400 µm slope of 0.2735 (tolerance 0.225–0.275), significant in 3 of 3 mice and steepening with window size. The code's hull-centroid reading gives 0.217, just outside. |
| fig4i-cell-number-not-related | not_reproduced | Cell 42: at 400 µm, M1 has p ≈ 0 under every reading and M3 has p ≈ 0.02 or lower. No reading gives p > 0.05 in each mouse. |
| fig5c-raw-image-slope-approaches-widefield | reproduced | Cell 44: the raw-image slope at 400 µm exceeds the cell-body slope in 3 of 3 mice, with mean 0.468 or 0.474, inside the 0.39–1.17 band. |
| fig5d-raw-intercept-matches-widefield | partially_reproduced | Cell 46: the 400 µm mean intercept is 54.7, inside 36–55 at its edge. The 100 µm intercept is 36.9, not below 36, so the "only at 200–400 µm" part fails. |
| figs6-neuropil-scatter-steeper | reproduced | Cell 48: neuropil slope exceeds cell slope and neuropil scatter is below cell scatter in 3 of 3 mice under both readings. |
| fig6c-higher-area-rf-size | reproduced | Cell 50: LM 0.182 (p = 9.5e-5) and AL 0.244 (p = 0.001) are within tolerance; RL, AM and PM all have p > 0.05. |
| fig7-acuity-higher-at-focea | blocked (data_missing) | The archive lists 20 objects and none is behavioural, although the paper's Data availability statement says all data are at this DOI. |
| fig7c-focea-above-lateral | blocked (data_missing) | As above. |
| fig8b-focea-in-binocular-zone | blocked (data_missing) | No eye- or head-tracking files exist. |
| fig8d-focea-elevation-stabilized | blocked (data_missing) | As above. |
| fig8d-focea-elevation-less-variable | blocked (data_missing) | As above. |
| figs8-torsion-gain | blocked (data_missing) | As above. |
| fig8e-foe-near-focea | blocked (data_missing) | As above. |

### B. Problems

1. **[affects a conclusion]** fig1d-prf-size-range (cells 15 and 17): the test is on one session fitted with the reduced Gaussian set. Fitted sizes pile up at the grid edges (minimum 20, 95th and 99th percentiles 119). The passing low end of 44.0 sits on the bound. The notebook never says which mouse this session is, and never compares the fitted sizes with `examplepRF`. If it is the same mouse (Vincent, hemisphere 1), the deposited low end of 51.5–54.5 shows that the reduced fit shifts sizes.
2. **[does not affect a conclusion]** fig1hi (cell 21): the slopes are read from the authors' `hemistat` (OLS), not recomputed. The Methods' weighted fit could only be run on one hemisphere, where it gives 0.807 against 0.831. A shift of that size would keep the mean inside tolerance.
3. **[does not affect a conclusion]** fig1fg (cells 5 and 19): the bin width (10° every 5°) is inferred from a count ratio of 1.7–2.0, and the criterion's 5° reading cannot be run. Means are taken over hemispheres, not mice. The +5 azimuth bin has only 4 hemispheres, though dropping it leaves the outcome unchanged.
4. **[does not affect a conclusion]** fig1jk (cell 23): the "no increase at 20°" part passes only on the argmax rule. The peak is at 35° (1.33); the 30° bin (1.31) would have failed. CMF over 15–35° (1.26–1.33) is raised above 0° (1.08). Also, `eN` is a copy of `aN` (cell 6), a defect in the data file.
5. **[does not affect a conclusion]** fig2c (cell 26): significance depends on the code's undocumented cut of sites beyond 50° eccentricity. Without it the slope is 0.0057 with p = 0.5. The cut is accepted because it reproduces 1794 sites exactly. Sites are treated as independent, as in the paper; per mouse, only 16 of 28 slopes are positive.
6. **[does not affect a conclusion]** fig2d (cell 30): under the Methods' r² > 0.33 threshold both parts fail (superficial p = 0.17; ANCOVA p = 0.0095). The amended criterion fixes r² > 0.3 from the deposited code, which I could not inspect. The ANCOVA p of 0.0502 sits on the threshold.
7. **[does not affect a conclusion]** fig4c (cell 34): the two rotation readings were not run; the authors' pre-rotated `nx` and `ny` were used. With the Methods' least-absolute-residual fit, the elevation share in range is exactly 0.50, which fails "more than half"; the code's least-squares fit gives 1.00. The periphery fails either way.
8. **[does not affect a conclusion]** `scatter_test` in cell 36, reading (a): the observed slope is computed on all cells, including those beyond 50°, while the null permutes only cells at or below 50°. The two distributions therefore come from different samples, and M2's p (0.0089–0.0106) lies on the boundary. The Methods' resample-and-refit step is also omitted. Reading (b) passes clearly, so the outcome stands.
9. **[does not affect a conclusion]** binocular-scatter (cell 38): the one-sided test follows the Methods. However, M3 has p = 0.9999 and M1 p = 0.95, meaning binocular scatter is larger than monocular; in M3 that difference is significant in the opposite tail. "Very similar distribution" holds only under the paper's one-sided test.
10. **[does not affect a conclusion]** fig4h (cell 40): the outcome rests on reading (b), whose mean of 0.2735 sits at the tolerance edge. The code's own reading gives 0.217. Overlapping windows (one per cell) make the regression p-values anti-conservative.
11. **[does not affect a conclusion]** fig4i (cell 42): windows are centred on every cell, including at the edges of the imaged field. Edge windows hold fewer cells, which may confound cell count with eccentricity. The paper states no restriction, so the outcome stands as tested.
12. **[does not affect a conclusion]** figs6 (cell 48): cell scatter and slopes use all windows, while neuropil uses only windows with r-eccentricity below 50°, so the two cover different eccentricity ranges. The slope ratios of 2.3–6.3 make a reversal unlikely.
13. **[does not affect a conclusion]** fig5d (cell 46): two of three mice have 400 µm intercepts above 55 (55.4 and 56.1); the mean passes only at the band's edge.
14. **[does not affect a conclusion]** Blocked claims fig1d-small-prf-region, fig1-minimum-fit-location (reading a) and figs3a: each could have been tested partially on the one fitted session, whose field-sign map cell 15 already computes. figs3b's focea-model r² of 0.810, which matches 81%, was printed but not judged.
15. **[does not affect a conclusion]** fig1b (cell 15): "V1" is the largest same-sign field-sign patch, and hemispheres are split by the sign of pRF azimuth rather than by cortical side. The maximum r of 0.9888 holds over all pixels anyway.
16. **[does not affect a conclusion]** figs5a (cell 31): whether the deposited cells match the r² > 0.33 and BVI < 1 selection cannot be checked. Elevation is significantly positive in 2 of 3 mice, which passes the criterion as written.
17. **[does not affect a conclusion]** Electrophysiology data check (cell 9): MouseID and animal name disagree (28 IDs against 31 names). The count of 28 mice rests on MouseID.

Helper tests on synthetic inputs all behaved as expected:
- `r_ecc` gives 0 at the focea and 10 for ±10° offsets.
- `hull_prf` returns a diameter of about 20 for one 20° circle, and 34.6 for two circles where the analytic value is 34.1.
- `fit_expfun` recovers its parameters (a = 50.1, b = 1.30).
- `iqr` matches MATLAB's `prctile`.
- The `ephys_sites` compartments for a reversal at r = 11.5 come out as 1–10, 12–16 and 17–32.

### C. What I could not check

- **Deposited code:** I could not confirm the code's r² > 0.3 (Fig. 2), the 50° eccentricity cut, the least-squares fits for elevation and eccentricity, the binning in Fig. 1, or the use of `Ele - 20`, because the code was not downloaded. Printing the relevant lines of the `Code/*.m` files in the notebook would settle these.
- **Example session identity:** I could not tell which mouse and hemisphere `Focea_ExampleWFData.mat` is. Its metadata, plus a fitted-versus-`examplepRF` size comparison, would settle B1.
- **Data descriptor:** the deposited `EBRAINS-DataDescriptor…pdf` was read neither by the notebook nor by me. Its text should be printed to confirm that it points to no other deposit for the Figure 7 and 8 data.
- **V1 stand-in:** the segmentation can only be seen in the plotted image. A pixel-count table of the field-sign patches, and their location relative to the azimuth reversal, would let it be checked.
- **fig4e:** the observed reading-(a) slope recomputed on cells with r-eccentricity at or below 50°, the same sample as the null, would resolve B8.
