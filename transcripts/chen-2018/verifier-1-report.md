**Verifier report, round 1: Chen et al. 2018 (eLife 7:e34789) on EBRAINS R6ZZ-400 v1**

The claims file lists 39 claims. The notebook tests 22 and treats 17 as blocked. My outcomes: 10 reproduced, 4 partially reproduced, 8 not reproduced, 17 blocked.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1h-running-speed-increases | blocked (data_missing) | The archive holds one `.mat` file, the descriptor, two histology TIFFs and a licence. The `.mat` has one R and one VR trial per mouse (cell 8), so there are no training trials. |
| speed-60-vs-90-vr | reproduced | Tested on reading (b) only, because reading (a) (training trials) is missing. Under the "size" VR units: 11.46±3.13 against 12.01±2.77, and 14.53±4.11 against 14.33±4.19 cm/s, p=0.19. Under the "raw" units: p=0.37, both means within tolerance (cell 23). |
| fig1k-directionality | blocked (data_missing) | No training trials. |
| fig1n-straighter-paths | blocked (data_missing) | No training trials. |
| fig2b-quadrant-bias | blocked (data_missing) | No fading beacon trials. |
| fig2d-performance-improves | blocked (data_missing) | No fading beacon trials. |
| ca1-cell-counts | not_reproduced | Cells in both environments are 174–183 under every seed and both region readings; the limit is ≤169. VR is 211–212 under reading (a) (limit ≤203) and 203–204 under reading (b). Total and R counts are within tolerance (cell 17). The authors' own stored classification also gives 185 or 178 in both. |
| dmec-cell-counts | not_reproduced | Grid cells: VR 73 (limit ≤71.5) and both 70 (limit ≤67); R 84 is within. Head-direction cells: 38/41/25 with the pooled shuffle and about 70/84/52 per cell, against 16/20/12 (cell 19). The total of 130 and "more grid cells in R" hold. |
| fig3c-place-rates-similar | reproduced | t=1.71, p=0.088, R higher, n=183 (the paper has 154) (cell 27). |
| fig3d-place-spatial-info-lower-vr | reproduced | t=8.52, p<1e-5, R higher (cell 29). |
| fig3e-place-more-directional-vr | reproduced | Standard binning t=−6.21, pxd t=−7.32, both p<1e-5, VR higher (cell 31). |
| fig3f-place-fields-larger-vr | partially_reproduced | Field size as a proportion: VR is not significantly larger (p=0.18 "size", 0.003–0.01 "raw"). As absolute area: p<0.001, but the factor is 1.67–1.80, outside 1.44±0.144. Only "raw", contiguous field, ratio of means gives 1.36, and there the test p is 0.010 (cell 33). |
| place-expansion-60-vs-90 | not_reproduced | p<0.05 in 6 of 8 readings. No reading puts both factors near 1.43/1.44: "size" proportion gives 1.57 against 0.75 (cell 35). |
| figs4-1ab-place-by-vr-size | partially_reproduced | 5 of 6 tests hold on proportion field size; the 90 cm field test runs the wrong way (p=0.06). With field size as area, 6 of 6 hold (cell 37). |
| figs3-1-directionality-near-walls | not_reproduced | Directional information against wall distance is never negative and significant in both environments. Peak: r = −0.07 (R) and +0.09 (VR), p ≥ 0.24. Centroid: R r=−0.19, p=0.009; VR p=0.22. The far-from-wall VR>R test holds, p=1e-5 (cell 39). |
| figs3-2b-place-cylinder | blocked (data_missing) | No cylinder trials. |
| figs3-2c-grid-cylinder | blocked (data_missing) | No cylinder trials. |
| fig4-grid-rates-gridness-similar | partially_reproduced | Mean rate p=0.10 holds. Gridness differs under both claim readings: (a) p=0.002, (b) p=1e-5. Only the stored gridness gives p=0.08 (cell 42). |
| fig4e-grid-scale-larger-vr | reproduced | t=14.36, p<1e-5. The factor over mice is 1.322 (a) or 1.318 (b), within 1.42±0.142 (8 mice, not 6) (cell 44). |
| grid-expansion-60-vs-90 | reproduced | Under "size" units: p=0.26; factors 1.48/1.39 over cells and 1.31/1.39 over mice, all within tolerance. Under "raw" units p<1e-4, but that reading is contradicted by the data (problem 4). The 90 cm group is a single mouse (cell 46). |
| fig4f-grid-spatial-info-lower-vr | not_reproduced | R is higher but p=0.0017 ("raw" 0.00104), above the criterion's p<0.001 (cell 48). A narrow miss on 70 cells, not 61. |
| fig4gh-grid-directionality | reproduced | Standard p=0.015; pxd p=0.071; per-field pxd p=0.25 (a) and 0.36 (b) (cell 50). |
| figs4-1cd-grid-by-vr-size | reproduced | 6 of 6 tests hold under both units readings (cell 52). |
| figs4-2ab-place-trial-order | blocked (data_missing) | No trial-order recordings. |
| figs4-2cd-grid-trial-order | blocked (data_missing) | No trial-order recordings. |
| older-mice-age | blocked (data_missing) | The Knowledge Graph gives only "2 - 6 month" per subject, and the additional-experiment mice are not in the dataset. |
| fig5-hd-cells-similar | reproduced | All four measures p ≥ 0.28 on 25 cells, and p ≥ 0.077 on reading (b)'s 52 cells (cell 54). The cell set is twice the paper's. |
| figs4-1e-hd-60cm | reproduced | The same 25 cells (all from 60 cm mice; the paper has n=10), all p ≥ 0.28 (cell 55). |
| figs5-1d-hd-relative-tuning | not_reproduced | No mouse keeps its cells within 45°: maximum deviation 149° (mouse 864) under reading (a). No matching of mice puts all three means within tolerance under either reading (cell 57). |
| fig6-rotation-followed | blocked (data_missing) | No rotation trials. |
| figs6-1-nonrotating-low-info | blocked (data_missing) | Depends on fig6. |
| fig7-theta-speed-slope-reduced-vr | blocked (data_missing) | `eegData.exists`=0 in all 22 trials (cell 8). |
| fig7-rate-speed-slope-similar | partially_reproduced | Place cells differ (p=0.020); grid p=0.74, CA1 speed cells 0.18, dmEC speed cells 0.13 (cell 59). The place-cell difference holds across seeds (p ≈ 0.02, cell 63). |
| speed-cell-counts | not_reproduced | CA1: 67–71 (both), 112–114 (R), 147 (either), against 55±5.5. dmEC: 38–40, 60–61, 89–90, against 26±2.6 (cell 21). |
| grid-scale-theta-uncorrelated | blocked (data_missing) | No LFP. |
| figs7-1-field-size-by-speed | not_reproduced | For place cells, the speed effect is non-significant (p=0.62 or 0.11) and the interaction is significant (p=0.011 or 0.003) under both readings (cell 61). |
| fig8a-theta-cells-faster-than-lfp | blocked (data_missing) | No LFP. |
| fig8de-phase-precession-slope | blocked (data_missing) | No LFP. |
| fig8-slope-field-size-correlation | blocked (data_missing) | No LFP. |

**Blocked claims, checked against the archive.** The EBRAINS file list confirms the notebook: `all11generalshuffle.mat`, `DataDescriptor_VRnavigation.pdf`, two histology TIFFs and a licence. The descriptor documents no other trials, no VR units and no ages. Nothing in the archive allows any part of the 17 blocked claims to be tested.

The paper's OSF deposit (mouse 987, said to include LFP) could at most give a one-animal descriptive check of fig7-theta and of fig8de for that mouse's cells. That does not meet any of those criteria, which need tests over animals or counts over all cells.

### B. Problems

1. **[affects a conclusion]** Cells 17, 19, 25 and 54: every comparison claim runs on cell sets that do not match the paper's: 183 place cells (paper 154), 70 grid cells (61) and 25 head-direction cells (12). The counts claims fail, so the downstream tests use different populations. This matters most for the claims of absence (fig3c, fig5) and the narrow miss in fig4f.
2. **[affects a conclusion]** Cells 13, 15 and 19 (`cell_table` with `grid_shuffle=False`): grid cells are classified from the stored `isspatial` flag. The claim's gridness readings (a)/(b) with the ≥4 s shuffle were never run, so dmec-cell-counts was not tested under the readings its criterion names, and every grid claim's cell set rests on that flag. There is also no check that `isspatial` equals stored value > stored threshold, or that the threshold is a 99th percentile; a mean threshold of 0.131 is low for a gridness 99th percentile.
3. **[affects a conclusion]** `field_size` / cells 33, 35 and 37: with "size" VR units, the proportion of visited bins in the 90 cm VR is taken over a 2.25× larger arena than R. This shrinks VR fields in the 90 cm mice: median ratio 0.70, and the 90 cm field test reverses. The paper reports larger 90 cm VR fields (t(66)=−3.13) and equal expansion factors (1.44/1.43), which this reading cannot give. The notebook neither flags nor resolves this, and it drives the outcomes of fig3f, place-expansion and figs4-1ab.
   - Claims-file issue, reported not corrected: "as a proportion of the environment" is ambiguous for a 90 cm VR against a 60 cm R, and the claims file allows area only for fig3f's factor.
4. **[affects a conclusion]** `positions_cm`, cells 23, 44 and 46: the notebook keeps the "size" and "raw" VR-unit readings without weighing the evidence. The paper's own numbers support "size":
   - VR speeds 11.46/14.53 against the paper's 12.01/14.33;
   - 90 cm grid expansion 1.39 against the paper's 1.36 ("raw" gives 1.05).

   grid-expansion-60-vs-90 flips under "raw" (p<1e-4).
5. **[does not affect a conclusion]** Cells 3 and 9: mouse 864's VR positions span only 4–49.7 units, a visited area of 1703 cm² against about 3500 cm² for the other 60 cm mice. The notebook does not flag this; it may mean a different VR scale. It affects 864's speed (6.3 cm/s), its grid ratio (0.89, 2 cells), and 13 of the 25 head-direction cells, whose shifts scatter up to 149° (figs5-1d).
6. **[does not affect a conclusion]** Cells 11 and 17: region reading (b) moves 11 cells on tetrodes 5–8 of mouse 969 to dmEC. That matches the totals 231/141 exactly, but it would put dmEC cells in 9 mice against the paper's 8. The notebook does not note this conflict.
7. **[affects a conclusion]** Cell 42 (`gridness_ac`): own gridness runs systematically above the stored values (R mean 0.80 or 0.99 against 0.70; r=0.895 or 0.955). The fig4 gridness test is significant with own gridness and not with the stored values, so that outcome depends on the implementation.
8. **[does not affect a conclusion]** Cell 19 (`polar`, `rayleigh`): the polar plots are unsmoothed 6° maps, and head-direction counts run 2–4× the paper's under both shuffle readings. The fixed-threshold variants also miss, so the verdict stands.
9. **[does not affect a conclusion]** Cell 39 (`wall_distance`): walls are placed at the 0.5/99.5 percentiles of position, which gives negative distances (down to −1.6%). The median split uses the mean of the R and VR distances. Both are minor assumptions.
10. **[does not affect a conclusion]** `reduce`: the file's `posData.speed` is used without checking that it includes the Methods' 400 ms boxcar. Spike samples past the end of the trial are clipped onto the last position sample.

Helper checks on synthetic data all came out as expected:

- **Gridness and scale:** a 30 cm grid gave gridness 1.24 (a) and 1.33 (b) and scale 30.9 cm.
- **Place field:** a Gaussian field gave size 0.032, against about 0.030 expected.
- **Head direction:** a cell tuned to 90° gave a Rayleigh vector of 0.82, a preferred direction of 90.7° and directional information 1.25 bits/spike with pxd.
- **Speed shuffle:** `speed_r_all_shifts` has the right lag convention.
- **pxd:** the update equations match Burgess et al. 2005.

### C. What I could not check

- **Stored grid classification:** whether `isspatial` = value > 99th-percentile threshold. A crosstab of `isspatial` against value > threshold, with the threshold's percentile in the stored `vshuffle`, would settle it.
- **Grid counts under the claim's readings:** own-gridness shuffle classification for at least one seed would let dmec-cell-counts and the grid cell sets be judged as the criterion asks.
- **Mouse 864's VR coordinates:** an occupancy map and xy histogram of its VR trial against another 60 cm mouse would show whether it uses a different scale.
- **OSF LFP:** the claim that the deposit has LFP channels is printed nowhere. Printing `eegData.exists` and the channel count for the OSF trials would confirm it.
- **Which VR units and field-size reading the paper used:** a field-size table split by VR size under the area reading for fig3f's factor, plus the distribution of per-cell VR/R ratios (the mean ratios of 2.5–5.8 point to outliers), would let the factor readings be weighed.
- **Results on the reading-(b) region sets:** these were never shown for the comparisons.
