**Verifier report, round 1: jernigan-2026 on DANDI:000578 v0.261027.1550**

The conclusions were not fully stripped from the notebook. Cells 14 and 75 still state results, cell 72 states part of one, and cells 0 and 83 list the blocked claims. I saw them, but judged from the outputs.

My own checks used only the claims file, the paper, the five preprint tables, synthetic inputs and the archive API. I streamed no NWB data.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| data-s1-unit-link | partially_reproduced | By number, 80.0% / 74.9% of units are found, and 41.4% / 24.0% of those agree (cell 13). The criterion's "50 to 90% are matched or agree" is met on matching. The selectivity index (SI) link is a variant, not the criterion's link. |
| methods-unit-counts | partially_reproduced | Wasps are 17/3/7/4, 31 in all. Units are 785 and 311 for sets 1 and 2 (763 and 298 linked). Sets 3 and 4 cannot be counted (cell 17). |
| fig1-example-units | reproduced | Under the six-category reading, all 3 units have p < 0.05 with front wasp highest. For unit 270, 0/5 Tukey pairs differ (reported, not judged). |
| fig2a-positive-si | blocked (metadata_insufficient) | Needs all four sets. Sets 1+2 give 871/1061 above 0. |
| fig2a-selective-units | blocked (metadata_insufficient) | Same reason. Sets 1+2 give 83. |
| figs3b-little-overlap | blocked (metadata_insufficient) | Same reason. Sets 1+2 already give 3. |
| fig2a-other-categories-near-zero | reproduced, sets 1+2 only | Front wasp median is 0.071; the other five are -0.047 to -0.014, with 0 to 5 selective units each (cell 25). |
| fig2b-body-context-unit | reproduced | t = 14.03, df 29, p = 1.9e-14; 6.80 against 2.01 Hz. |
| figs4-body-context-population | partially_reproduced | The body effect is strong and in the right direction (F 1097 to 1454). Face F (0.66 to 0.78) and interaction F (1.34 to 1.64) are far outside tolerance. There are 20 units, against 55 implied. |
| fig2g-localization-set1 | reproduced | 45 selective, 33 CB, 11 MB under S(a), all within tolerance. See B2 on independence. |
| wasp-cell-count | partially_reproduced | Set 1 gives 33 (35 ± 3.5). Sets 3, 4 and the total are not countable. |
| figs5-tip-of-shank | partially_reproduced | The notebook takes the wrong end of the shank as the tip (B1). With large depth as the tip, set 1 holds in 200 µm bins on the H5 probes. In set 2 the peak is one bin short of the tip (21 against 5). |
| fig3c-silhouette-coselective | blocked (metadata_insufficient) | Needs all 77 cells. Sets 1+2 give 70/71. |
| fig3d-silhouette-si-correlation | reproduced, sets 1+2 only | r = 0.837 (lateral protocerebrum), 0.755 (all units), 0.648 (wasp cells); all p < 1e-8. |
| fig3c-side-silhouette-few | blocked (metadata_insufficient) | Set 1 gives 2/33. Set 2 side views are pooled in the files. |
| fig3c-front-only | blocked (metadata_insufficient) | Sets 1+2 give 1/71. |
| fig3c-scramble-coselective | blocked (metadata_insufficient) | Sets 1+2 give 37/71. |
| fig3c-silhouette-and-scramble | blocked (metadata_insufficient) | Sets 1+2 give 37/71. |
| scramble-coselective-also-silhouette | blocked (metadata_insufficient) | The testable part agrees: 0 exceptions among 37 cells in sets 1+2. |
| fig3e-scramble-si-correlation | reproduced, sets 1+2 only | All units r = 0.580; wasp cells r = 0.088, p = 0.47. Set 2 alone is significant (r = 0.407, p = 0.011), see B9. |
| fig4a-strongest-trial-colored | not_reproduced | 15, 16 and 12 of 33 under the three windows. Counting every tie as a win gives at most 22, against 27 to 33. |
| fig4a-variance-wasp-higher | not_reproduced | For unit 330, front wasp against silhouette gives p = 0.438. The three-way test, highest variance and highest trial hold. Only 8/33 cells show the population pattern. |
| fig4b-cv-wasp-vs-silhouette | partially_reproduced | Direction and p < 0.05 hold in all four readings. \|t\| is 5.4 to 11.3, against 3.309 ± 0.331. |
| figs3a-silhouette-selective-broad | partially_reproduced | The share is 17.7% or 29.5%, not 24 ± 2.4%. The spread across neuropils and the low side-silhouette and shape shares hold. |
| figs6b-scramble-lateral | partially_reproduced | Neither "similar" reading holds: 63.9% against 67.5 to 82.5%, and 8.2% against 11.7%. The shape part holds (2 against 23). |
| fig4c-scramble-not-size-color | reproduced | 1/33 significant uncorrected, 0 after correction. |
| fig4d-scramble-si-declines | partially_reproduced | Scramble SI is lower than both (p < 1e-8). After its peak, the scramble curve is below both in only 12 of 25 bins. Per-cell agreement is 4/33. |
| fig4f-scramble-u-shape | blocked (metadata_insufficient) | Set 4 wasp cells and unit 90 cannot be identified. |
| fig5c-face-variation-exceeds-body | not_reproduced | Face coefficient of variation (CV) is higher in 13/33 cells; t = -1.85, p = 0.073. |
| fig5b-ftest-face-vs-body | not_reproduced | 9 cells are significant, but only 1 with F > 1. Unit 206 has padj 0.87. |
| face-cv-subsampled | not_reproduced | Every t is negative, and 0% of 1000 draws pass. |
| si-positive-units-face-variation | not_reproduced | The population fits (235), but 69 units (29.4%) have body CV above face CV, against 5. |
| lmm-face-population | reproduced | P(b): F = 2.456, p ≈ 2e-5. No single cell is significant after correction. P(c) gives F = 2.278, just outside tolerance. See B10. |
| fig5d-idiosyncratic-preferences | reproduced | The top three cells have 3 distinct top faces, with maximum rho 0.29 / 0.40. The all-cells variant fails (maximum 0.75). |
| fig5e-neural-face-dimensionality | reproduced, conditional on B3 | Neural 10 PCs, face 9 PCs. |
| fig5f-mantel-neural-face | not_reproduced, conditional on B3 | R is -0.010 to 0.073, p ≥ 0.22. |
| figs9-mantel-single-wasps | not_reproduced, conditional on B3 | All p ≥ 0.12. Wasp 4 has 6 cells, outside 7 ± 0.7. |
| scramble-mantel-null | partially_reproduced, conditional on B3 | The null part holds (all p ≥ 0.17). No reading reproduces fig5f, so there is no correlation to "disappear". |
| mb-mantel-null | reproduced by the letter, uninformative | All p ≥ 0.12. The positive result it contrasts with is absent, and SI > 0.24 gives 20 units, not 26 ± 2.6. |
| lp-relaxed-cutoff-mantel | not_reproduced, conditional on B3 | 235 units: R 0.034 to 0.114, p ≥ 0.12. The relaxed cutoff also fails. |
| fig6-set3-face-discrimination | blocked (metadata_insufficient) | Set 3 wasp cells cannot be identified. |
| fig6-region-tuning-examples | blocked (metadata_insufficient) | Units 365, 254 and 51 cannot be mapped; wasp 6 ids stop at 320. |
| figs10-top-faces-across-bodies | blocked (metadata_insufficient) | As above. |
| set3-pigment-proportion-null | blocked (metadata_insufficient) | As above. |
| set4-pigment-location | blocked (metadata_insufficient) | Set 4 wasp cells cannot be identified. |

**Blocked claims, checked on the archive.** The version has 93 assets: 31 NWB files and 62 stimulus videos, with no unit table or sidecar file. The asset metadata of the two files I opened (wasp 6, wasp 31) has no unit or region information. The blocks therefore stand under the claims file's readings, with two qualifications:
- The six co-selectivity claims and the three count claims can be tested on sets 1 and 2, as cells 23 and 82 show.
- The raw voltage is archived, so main channel and depth could in principle be recomputed for sets 3 and 4. An exploratory selection by SI and depth is possible, but it would not be the paper's hand selection.

## B. Problems

1. **[affects a conclusion] Shank orientation is reversed (cell 35; also the claims file, figs5).**
   - Depth 0 is read as the tip. In the preprint table's central tract, mushroom body units average 169 µm and CB units 576 µm.
   - The probe enters through the mushroom bodies, so large depth is the tip.
   - The printed "False" for both sets tests the wrong end.
   - The notebook also says reading (b) cannot be made, but the table's `depth` column allows it.

2. **[does not affect a conclusion] The link acceptance rule is weak and partly circular (cell 13, `match_units`).**
   - A unit counts as linked if its front wasp SI alone is within 0.05. I matched table units to units from other sessions, and about 70% passed that rule.
   - The link itself looks real: the median largest difference over all indices is 0.011, and face CV matches Table S2 in 26/33 cells.
   - Some links are doubtful. In wasp 3, 34 units pass but only 29 pass the 0.1 rule. Wasp cells fall from 33 to 30, and CB to 30, below the 31.5 limit.
   - Counts of SI > 0.33 on units selected to match published SIs are not independent confirmation.
   - Results after cell 33 are not repeated for the stricter link, though cell 12 says later counts are given under both.

3. **[affects a conclusion] The facial pattern space is the author's own substitute (cell 74).**
   - It replaces patternize with fixed RGB centres (no source given), nearest-colour assignment and no alignment. About 10% of region pixels lie more than 30 RGB units from any centre.
   - It is stated as an assumption, but no alternative was run (per-colour PCA, raw RGB, yellow only).
   - Face distances always use all PCs; only the neural PCs are varied.
   - All six facial-space claims rest on it. The only check is the PC count of 9.
   - The non-reproductions should be worded as conditional on this space.

4. **[affects a conclusion] The body CV conflict is unresolved (cells 57, 59, 65).**
   - Face CV matches Table S2 for 26/33 cells, but body CV matches for 0/33 (median 0.822 against 0.387).
   - Cell 65 checks image names for three faces in wasp 4 only. Wasp 3, with 26 of the 33 cells, is not checked.
   - Four claims depend on the body labels being right.

5. **[does not affect a conclusion] The paper's face-against-body test is biased, and the notebook does not say so.**
   - Face means average 10 trials and body means average 30, so pure noise gives F near 3.
   - In my simulation the null median F was 3.2, F exceeded 1 in 99% of runs, and p < 0.05 in 42%.
   - Table S2's median F is 3.75. The paper's result is close to what noise alone would give.

6. **[affects a conclusion] An allowed reading was not run for fig4b (cell 51; claims file).**
   - The Methods also say "Peak firing rate was also used to compare variation in firing across stimulus categories for identified wasp cells".
   - Neither the claims file nor the notebook tries a peak window for the CV. It could change \|t\| and so the partial outcome.

7. **[affects a conclusion] The fig4d model is not the criterion's (cell 55).**
   - The mgcv GAM is replaced by a B-spline with 6 df, tried at one setting.
   - Category is tested in an additive model, although the Methods specify interacting category and time.
   - The 12-of-25-bins result depends on that spline.

8. **[does not affect a conclusion] The statement that no table names set 3 units is wrong (cells 0, 83).**
   - Preprint media-3 lists 29 set 3 units that passed the ANOVA, including wasp 6 unit 365 and wasp 7 unit 51. The helper never loads media-3.
   - It has no SI values, so these units still cannot be linked.

9. **[does not affect a conclusion] The set 2 "wasp cell" population is loose (cells 33, 39, 41).**
   - The notebook uses 38 units with photo SI > 0.33; the table labels 26 as `Wasp_cell`.
   - With those 26, the table's own values give r = 0.40, p = 0.045 in set 2, and r = 0.12, p = 0.35 pooled with set 1.
   - The pooled null hides a set 2 correlation, which should be reported.

10. **[does not affect a conclusion] The P(b) population mixed model did not converge (cell 67).** It is the only window within tolerance. The converged variant without the wasp term gives the same F, 2.456.

11. **[does not affect a conclusion] Blocking is inconsistent.** Fig3d, fig3e and fig2a-other-categories are tested on sets 1+2, while the co-selectivity counts on the same units are blocked. The scope limit should be stated in each result.

12. **[does not affect a conclusion] The figs4 population is not explored (cell 29).** The 20 units are far from the 55 implied. Silhouette-selective units, which the Methods mention, were not tried.

13. **[does not affect a conclusion] Cell 14's ordering claim is not shown.** It says linked ids keep the table's order with a growing offset. Only minimum and maximum offsets are printed, and two sessions include positive offsets (+97, +38).

**Helper checks that passed:**
- `si_set` reading (a) and `binned` with `bins_for` were correct on synthetic data.
- `bh` reproduces Table S2's padj, and the two-sided F(29, 9) formula reproduces its p-values.
- I found no hard-coded results and no unit errors. There is no train/test step, so leakage does not arise.

## C. What I could not check

- **Trial body labels in wasps 2 and 3.** Needed: the trial `body` column against the `stim_name` suffix for every file, an image check in wasp 3's file, and body CVs with shuffled body labels against Table S2.
- **Which wasp cells are doubtful links.** Needed: `link_dist`, second-best distance and face CV difference per wasp cell, plus the fig4 and fig5 results for the 30-cell set.
- **Whether the face space resembles the paper's.** Needed: the segmented faces, the face distance matrix, and Mantel results under two or three alternative face spaces and with reduced face PCs.
- **Electrode locations in the files.** The helper reads `electrode_locations` and `electrode_y`, but no cell prints them. Printing them per file would show whether any region information exists for sets 3 and 4.
- **fig4b with peak windows.** Needed: the cell 51 table for P(b) and P(c).
- **fig4d robustness.** Needed: an mgcv fit, or several spline df, and the observed mean SI per 40 ms bin.
- **The wasp 19 onset fault and the clock check.** I took these from the printed outputs, as I did not open the files.
