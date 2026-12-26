## A. Outcomes

Cell numbers are 0-based notebook indices. "Free", "constrained" and "stored" are the notebook's names for its fits without bounds, its fits with bounds, and the authors' curves.

| Claim | My outcome | Reason |
|---|---|---|
| unit-yield | partially_reproduced | The file has 185 units and 28 sessions (cell 17). The 4 excluded units are not in the file or marked, so only the 185 can be judged, as the criterion foresees. |
| on-off-proportions | reproduced | 87 ON and 98 OFF, or 88 and 97 by the sign at the centre (cell 19). All are within tolerance. |
| fig1d-rf-centres | partially_reproduced | Both coordinates are in range for 89 of 185 (48.1%), and 87 on refit, so the main reading fails. The per-axis reading holds: 73.0% in x and 66.5% in y (cell 21). |
| fig1e-circular-fields | not_reproduced | 66.5% stored and 65.9% refit, against a lower bound of 67.6% (cell 23). It is a narrow miss, and 70.7% if 11 degenerate fits are dropped. Most fields are still circular. |
| rf-radius | partially_reproduced | Median 6.375 deg and largest 11.4 deg are within tolerance. The count above 10 deg is 4, not 5 (cell 25). |
| spontaneous-below-5 | reproduced | 149 of 185 (80.5%), median 1.98; the blank screens give 80.0% and 1.88 (cell 27). |
| fig2a-evoked-rate | not_reproduced | Median 12.06 against 7.3, largest 43.8 against 35 (cell 29). |
| evoked-above-spontaneous | reproduced | 185 of 185 under both readings (cell 31), against 183. The test is weak, because the evoked rate is a maximum over up to 34 conditions. |
| fig2b-evoked-slope | not_reproduced | Slope 3.27 (2.98 to 3.56) against 2.25. No R2 reading gives 0.31 (cell 33). |
| sf-well-fitted | reproduced | Free 85 and stored 83 are within 92 ± 9.2. The constrained count, 72, is outside (cell 35). |
| sf-low-pass-half | reproduced | Reading (a) gives 47.1% free and 50.6% stored, within tolerance. Reading (b) and the constrained fits are outside (cell 37). The free value is not literally "over half". |
| fig3b-preferred-sf | reproduced | 0.034 (free, a) and 0.035 (stored, a) (cell 39). |
| fig3c-cutoff-sf | reproduced | 0.149 under low-pass (a) and amplitude (b), free, constrained and stored (cell 41). Amplitude (a) gives no cut-off in any cell. |
| tf-well-fitted | reproduced | 61 against 58 ± 5.8, with the peak held or free (cell 43). |
| tf-tuning-types | not_reproduced | Band-pass is 93.4%, 68.9% or 26.2%, all outside 84.5 ± 8.45, and no type count matches (cell 45). Reading (a) misses the partial rule by one cell (57 of 61; 56 would pass). |
| fig4-bandpass-cutoffs | partially_reproduced | Types (a), amplitude (b): high50 5.82 and bandwidth 5.06 are within, low50 0.55 is outside (cell 47). |
| fig4e-preferred-tf | partially_reproduced | The median, 3.03 Hz, is within, but 9 of 57 cells lie outside 1.8 to 6.05 Hz (cell 49). Every cell is in range only under a reading that leaves 16 band-pass cells. |
| fig5-low-high-pass-values | partially_reproduced | By the letter only: 5 of 9 printed values pair within 10% under (b)(a) (cell 51). That reading has 8 low-pass and 10 high-pass cells, not 4 and 5, so chance matches are likely. |
| fig6c-mostly-linear | not_reproduced | 39% to 45% linear with the F1 amplitude and 4% to 6% with the modulus, against 95.6% (cell 59). |
| table2-linearity-index | partially_reproduced | By the letter only: medians are 0.86 for all and 1.37 for all nine DS/OS cells (cell 61). The printed 13.66 and 45.6 are missed by more than tenfold. Among well-fitted units the DS/OS median is not higher (0.85 against 0.86). |
| dsos-linear | not_reproduced | 5 of 9 with the amplitude, 2 or 3 of 9 with the modulus, against 8 (cell 63). |
| contrast-well-fitted | partially_reproduced | 131 units were given the set, which matches. 104 reach 95% of the variance, against 128 ± 12.8 (cell 65). |
| fig7ad-contrast-response-types | blocked (methods_underspecified) | The paper gives no rule and no field holds a type (cell 73). |
| contrast-all-increase | reproduced | All 104 well-fitted curves rise (cell 67). Under the authors' apparent selection, 127 of 128 rise. |
| fig7e-contrast-gain | not_reproduced | No reading is near 0.98: 38.5 or 4627 per unit contrast, 0.39 or 46 per percent (cell 69). |
| fig7f-c50 | not_reproduced | 0.362 (a) and 0.409 (b) against 0.51 ± 0.02. Stored curves are also outside (cell 71). |
| fig8-selective-cells | partially_reproduced | 8 DS and 3 OS cells do not match 7 and 2. The union is 9 of 137 (6.6%), within 7.0 ± 0.7, under one of the four computed readings (cell 53). |
| fig8cd-median-indices | reproduced | DSI 0.0717 and OSI 0.1332. All four readings are within tolerance (cell 55). |
| dsos-noncircular | not_reproduced | 4 of 9 stored and 2 of 9 refit, against exactly 3 (cell 57). See problem 6. |
| fig9c-mostly-transient | partially_reproduced | A majority is transient under every reading. Stimulus onset gives 69.5% to 84.7%, all outside (cell 75). Response onset gives 98.5% to 99.2%, but that rule passes most unresponsive units too (problem 1). |
| fig10a-on-higher-gain | not_reproduced | No reading shows a difference (p = 0.23 to 0.96), and the means are far off (cell 79). |
| fig10b-on-lower-c50 | partially_reproduced | ON is lower in all eight readings (p = 0.008 to 0.046), but all means are outside (cell 81). With centre polarity, constrained (b) gives p = 0.055. |
| fig10c-on-lower-preferred-tf | not_reproduced | p = 0.08 to 0.49. The one reading with both means within tolerance has n = 6 and 10, and p = 0.081 (cell 84). |
| fig10d-on-narrower-bandwidth | not_reproduced | p = 0.19 to 0.88 in every reading (cell 86). |
| fig10e-high50-comparable | reproduced | The chosen reading gives 5.54 against 5.74 Hz, p = 0.73 (cell 90). One of eight readings gives p = 0.037. This is weak evidence, with n = 12 and 19. |
| fig10f-on-higher-low50 | not_reproduced | No main reading is significant, and with amplitude (a) the direction is reversed (cell 88). |
| on-off-overlap-size-rates | reproduced | 0 of 3 measures differ (p = 0.14, 0.56, 0.29), and all interquartile ranges overlap (cell 92). |
| on-off-other-properties-comparable | reproduced | 0 of 6 differ with the main polarity (cell 94). This is fragile: OSI has p = 0.0512, and centre polarity gives 2 of 6, which would be partial. |
| fig11-3d-model | blocked (data_missing) | The archive has no image stack or volume. |
| fig11fg-cell-regions | blocked (data_missing) | There is no region or coordinate per unit (cell 96). |
| fig11h-on-off-regions | blocked (data_missing) | Same reason. |
| fig11h-dsos-regions | blocked (data_missing) | Same reason. |
| fig11h-nonlinear-regions | blocked (data_missing) | Same reason. |

**Archive check for the blocked claims.** Dryad's API lists exactly three files for version 2614: `cells.mat` (59.7 MB), `README_for_cells.pdf` and `samplePlots.m`. The `cells.mat` digest equals the one asserted in `lgn.load`.
- **Location claims:** no part of the regional counts can be tested. Only ON/OFF, DS/OS and non-linear totals exist, and other claims already cover those.
- **Contrast types:** I found nothing in the listing that would supply a rule.

## B. Problems

1. **[affects a conclusion] Response-onset rule in `transient_index`, cell 75 (fig9c).**
   - Starting the window at the bin with the largest rise selects a high bin, and the rest of the response then excludes everything before it.
   - I ran the function on flat Poisson spike trains with no response. It called 88% to 97% of them transient, which is inside the claim's tolerance (85.8% to 104.8%). With stimulus onset the figure was about 50%.
   - The 98.5% to 99.2% therefore cannot count as support. The notebook names the rule as an assumption but does not test its bias.
   - The stored index gives exactly 121 of 127, but that is the authors' own value. It correlates poorly with every recomputed reading (rank correlation 0.03 to 0.27).

2. **[affects a conclusion] Incomplete readings in the ON/OFF comparison, cell 94 (on-off-other-properties-comparable).**
   - DSI and OSI are compared under one of four readings, and F1/F0 under one of its readings.
   - The spatial frequency measures use only the free fits.
   - OSI is at p = 0.0512, so an unshown reading could turn "reproduced" into "partially reproduced".

3. **[affects a conclusion] Free-peak fits not carried forward, cells 45 to 51 and 82 to 90.**
   - `TFM` uses only the fits with the peak held in the band. The free-peak fits appear only in the count of well-fitted units.
   - One cell changing type would make tf-tuning-types partial. In 60 synthetic edge-peaked curves the type never changed, so a change is unlikely, but it was not shown.

4. **[affects a conclusion] Mean contrast gain is set by fits at their bounds, `fit_c` and cell 69 (fig7e, fig10a).**
   - The mean of 4627 comes from extreme values, up to 3.95e5. The fitted h reaches both bounds (0.01 and 50) and n reaches 50.
   - Some tangent points must lie far below the lowest contrast tested, 0.10. The notebook does not count these units.
   - The failure itself is robust, since stored curves and medians also miss. The t-tests on these means carry little information.

5. **[does not affect a conclusion] Selection rule, cells 14 and 15.**
   - The authors' counts of 92 and 128 match a summed squared error below 0.05, not 95% of the variance. This is well shown and rightly kept as a variant.
   - The same rule gives 106 for temporal frequency, not 58 (cell 43), so it does not explain all three counts. The notebook does not discuss this.

6. **[does not affect a conclusion] A degenerate fit decides dsos-noncircular, cell 57.**
   - One of the four "non-circular" cells has stored radii of about 0.0001 and 0.0004 deg. Its refit ratio is 1.016, which is circular.
   - Replacing only that fit gives 3 of 9, the paper's number. The notebook prints the values but does not say this. I keep the strict outcome.

7. **[does not affect a conclusion] Printed gain and C50 reconstructed only as variants, cells 69, 71, 79 and 81.**
   - Restricting stored `c_gain` and `c_c50` to units with h from 0.10 to 0.98 gives 0.982 ± 0.039 and 0.513 ± 0.021, with n = 87.
   - This suggests the paper used Rmax − b and h on a subset, not its stated definitions. The restriction was chosen from the printed range, so it is not independent evidence.
   - The ON/OFF gain difference still fails on that subset (0.946 against 1.029, p = 0.30).

8. **[does not affect a conclusion] A near match for the evoked rate is not pointed out, cell 29.**
   - The spatial frequency set less the spontaneous rate gives a median of 6.67 and a largest value of 34.5. Both would be within tolerance.
   - The claims file rules out subtraction by inference ("since the paper compares the two"), not from an explicit statement. The slope and the count above spontaneous were not shown for this variant.

9. **[does not affect a conclusion] Polarity is only weakly validated, cells 5 and 19.**
   - Flicker preference agrees with the assigned sign in 29 of 40 ON and 33 of 49 OFF units with 0.6 s phases. It is at chance in the 1.0 s sessions.
   - The lag of the stored average is the authors' choice. The claims file calls lag an assumption that can flip signs, but the notebook does not restate it.
   - Wrong labels would weaken every ON/OFF comparison.

10. **[does not affect a conclusion] Count of negative kc or ks, cell 35.** "49 of 85" overstates odd fits. In my synthetic tests, ordinary curves came back with centre and surround swapped and kc negative, with an identical curve.

11. **[does not affect a conclusion] Differences between data and paper, cells 3, 12 and 17.**
    - The data have 17 mouse numbers, not 20, and 1 to 15 units per session, not 3 to 12.
    - There are 139 direction units (137 with indices), not 129.
    - Six unit pairs share at least 40% of the smaller unit's spikes. All of this is reported, and the shared-unit checks change no outcome where run.

**Checks that passed**
- Synthetic curves were recovered by `fit_tf` and `fit_c` exactly, and by `fit_sf` up to the swap in item 10. The tangent slope matched a numerical derivative.
- `f1_f0` returned 8.03 and 7.95 where 8 and 8 were expected. `selectivity` gave the correct limits.
- Stored mean rates match spike counts to 0.02 spikes/s (cell 3).
- I found no hard-coded results. The analysis has no training and test split, so leakage does not arise.
- I found no misreading of the paper in the claims file that changes an outcome. Item 8 is the one inference I would question.

## C. What I could not check

- **The raw data and any re-run.** I did not download the data or execute the notebook, so all data-derived numbers rest on its saved outputs.
- **README and `samplePlots.m`.** I could not confirm that they hold no type rule, no location and no statement of which grey period `Spont_mean` covers. Printing their text would settle this.
- **docs/protocol.md and docs/archives/.** They are not among the supplied files. I applied the rules in your brief and the claims file.
- **Temporal frequency types with a free peak.** The table of cell 45, and the ON/OFF tests, repeated for `fits["tf", False]` would settle problem 3.
- **ON/OFF tests under the other readings.** DSI, OSI and F1/F0 p-values under every reading, and the spatial frequency tests on constrained and stored fits, would settle problem 2.
- **Flicker onset bias on the real units.** Each unit's chosen onset bin, and the index after shuffling spike times within the phase, would show how much of the 98.5% is real.
- **Contrast gain extremes.** The number of units with n or h at a bound, and with a tangent point below 0.10 contrast, would show how many gains are extrapolated.
- **Figures.** No images were supplied, so I could not compare distributions with Figures 1D, 2B, 6C, 7E or 10.
