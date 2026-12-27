## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1a-hd-cells | reproduced | Of the 17 panels identified, 16 of 16 with a usable authors' outline exceed 2 (smallest 2.55). All 17 exceed 2 by the path estimate (cell 17). All 40 labelled HD cells with an outline also exceed 2, the lowest at 2.01. The bound is an assumption in the claims file. |
| fig1a-peak-rates | reproduced | With 5-bin smoothing, 17 of 17 matched cells are within tolerance; unsmoothed, 11 of 17 (cell 20). Cell 8 is unmatched. This depends on taking cell 12 from the misfiled polar plot; taken from its map it is 16 of 17, which would be partial. |
| hd-cell-prevalence | reproduced | Labels give 42 of 483 (8.70%), which only confirms the deposit. The rule gives 39 of 483 (8.07%), also within tolerance (cell 22). The rule count is fragile: 93 unsmoothed, 46 with 3 bins, 35 with 7 bins. |
| theta-skipping-prevalence | reproduced (labels only) | Labels give 19 of 483 (3.93%). The computed rules fail: TS > 0 gives 162 and the Brandon rule gives 25 (5.18%) (cell 58). The deposit is confirmed, not the classification. |
| other-cell-classes | reproduced (labels only, weak on the sixth count) | The five class counts are 55, 23, 21, 14 and 309, all within tolerance. The "below 1 Hz" count is within tolerance in 3 of 8 readings (57, 57, 48) and otherwise ranges from 39 to 76 (cell 24). |
| units-recorded | blocked (metadata_insufficient) | Only the 483 NRe units are filed. The 702 extra table rows have no unit identity or nucleus (cells 9, 63). |
| fig1c-recording-sites | blocked (data_missing) | There are 64 histology images, but no file named for depth or drive turns, and no depth column in the tables (cell 63). |
| fig1-light-dark | not_reproduced | With angles taken the short way round, peak HD shifts by +13.0° in the dark and −13.5° back. The smallest corrected p is 0.001 (5 tests) or 0.004 (15 tests) (cell 26). Angles as they stand give no significance, but there 0/360 wraps dominate: the same peak shift averages −23°. |
| fig2-arena-shape | reproduced | n = 10. No corrected test is significant under any reading; the smallest corrected p is 0.253 (cell 28). Only 4 cells have a second circle, and one cell shifts by 49° (mean) and 75° (peak). |
| fig2ad-example-peak-rates | partially_reproduced | With 5 bins, 6 of 8 are within tolerance; unsmoothed, 3 of 8. Figure 2D dark and square fail (cell 30). |
| stable-across-days-counts | partially_reproduced | Days recorded give 23, 16 and 2 against 22, 15 and 3, so the third fails. Span gives 23, 20 and 6 (cell 32). No reading passes all three. The criterion defines no partial outcome; I use it for two of three. |
| no-remapping-across-days | partially_reproduced | Reading (a) holds (p = 0.394, mean change −1.7°). Reading (b) fails, with 19 of 22 cells within 22.5° (cell 34). Rat_1_11/14, the longest-followed cell, sits 25 to 44° away from its first day on 13 of 15 later days. |
| fig1d-sixteen-day-cell | partially_reproduced | Direction holds, with a largest change of 18.6°. Height and amplitude lie within day 1 ± SD on 6 of 8 days from the drawn waveform. In the authors' table it is 5 of 8 for height and 6 of 8 for width and amplitude (cell 37). Waveform shape is very similar (r ≥ 0.97). |
| fig2cf-first-minute | reproduced (movement direction as proxy) | Both cells pass both readings in 0–1 min: ratios 2.87 and 4.67, offsets 1.8° and 0.9° (cell 39). Across cells both readings hold in 35 of 41 (circle) and 7 of 11 (square). |
| cw-ccw-separation-half | not_reproduced | At the one-bin bound, 93% (peak bins) and 90% (circular means) of cells have an offset, against 50 ± 10% (cell 41). About 50% appears only with bounds of roughly 12.5 to 25°. |
| cw-ccw-mean-direction | not_reproduced | The short-way difference is 10.9°, p = 0.0018, n = 42. As they stand, p = 0.18, and the authors' printed linear means give p = 0.35 (cell 43). The circular difference is the valid one for angles. |
| fig2be-no-spatial-modulation | not_reproduced (weak) | Under the criterion's bound, 8 of 42 cells are "modulated" in the whole map and 21 of 42 in the preferred sector (cell 45). Of the 18 cells peaking at 10 Hz or more, 0 fail (a) and 2 fail (b), so sparse firing drives much of this. |
| fig3-theta-skipping-cells | reproduced | TS > 0 in 19 of 19 cells and 114 of 114 sessions. The 12 matched panels agree with the printed TS to within 0.034 (cell 51). |
| theta-skipping-index | reproduced | 19 cells, first light session: TS 0.334, jump factor 0.368, all TS > 0. Every reading passes (cell 54). |
| theta-skipping-frequencies | reproduced | Pooled sessions give ratio 2.005, 8.542 Hz and 4.260 Hz, all within tolerance. First light session with 19 cells fails on the ratio (2.021) (cell 56). |
| fig3a-skipping-cells-no-hd | reproduced (movement direction as proxy) | 0 of 19 cells exceed 2; the largest in any session is 1.36. Vector lengths are 0.01 to 0.08, against 0.25 to 0.87 for HD cells (cell 60). |
| skipping-cells-only-in-nre | blocked (data_missing) | No unit is identified as outside NRe, and the unlabelled rows have no autocorrelogram. |

**Archive check for the blocked claims.** The Dryad API lists two files for version 577: the zip and `README_for_Dryad_NRe_cells_and_histology.pdf` (179 kB). No raw recordings are listed separately.
- `units-recorded`: the rat count (3) is testable and agrees. The 758 is not, although an exploratory match of the 702 rows on width, amplitude and height was possible.
- `fig1c-recording-sites`: the sections could be shown and the track described, but the HD cells cannot be placed.
- `skipping-cells-only-in-nre`: nothing is testable.

## B. Problems

1. **[affects a conclusion]** Cells 26 and 43: the outcome flips with the treatment of angles. Raw-degree tests are inflated by 0/360 wraps and should not be used to call these two claims reproduced. The authors' "mean HD" is a linear mean (cell 12), which probably explains their null result.
2. **[affects a conclusion]** Cell 45: the "half or less" rule confounds sparse sampling with place modulation.
   - Rat_1_11/1 scores 0.08 in the NeuroChaT map, but 0.64 in the authors' table and 0.835 in the notebook's own map.
   - Only 5 cells fail in both programs' whole-session maps.
   - A "not reproduced" must be worded as failing an assumed bound, not as evidence of place coding.
3. **[does not affect a conclusion]** Cell 46: the simulated null is too narrow. It uses independent spikes, a noisy movement-direction proxy and no slow rate changes. "39 of 42 more confined" should not be read as spatial modulation.
4. **[affects a conclusion]** Cells 16 and 20: cell 12's rate comes from a different unit's session than its map. The evidence is good (curve difference 0.0054 against 0.101), but this choice decides 17/17 against 16/17 and must be stated.
5. **[affects a conclusion]** Cell 30: the Figure 2D match is uncertain. All four map peaks differ from the printed ones (for example 38.27 against 49.3 Hz in the dark). The by-eye bitmap comparison is asserted and not shown. The panel may come from another spike sorting, so the two failures may not be real disagreements.
6. **[affects a conclusion]** Cells 22 and 58: the label counts restate the authors' folders. The HD rule count relies on an estimated prediction (median 0.912 of the authors' outline ratio) and on 5-bin smoothing. The "single main lobe" part of definition E(b) is never tested.
7. **[affects a conclusion]** Cell 24: the "maximum frequency" readings (4 session rules × 2 measures) are the notebook's own. Only 3 of 8 pass, so the sixth count is weak support.
8. **[does not affect a conclusion]** Cell 51: TS > 0 is a weak test. On flat Poisson autocorrelograms I found `fit_theta` returns TS > 0 in about 68% of 60 runs, and the Brandon rule in none. Rat_2_8/3 (TS 0.032, r² 0.37, power 0.002) shows no convincing skipping in its first light session.
9. **[does not affect a conclusion]** Cell 48: autocorrelograms have 10 ms bins, not the 1 ms of the Methods. This is stated, and the agreement with Figure 3 suggests little effect.
10. **[does not affect a conclusion]** Cell 3: the paper's rules on sampling (every direction bin sampled, 90% of the arena explored) are not applied or checked. 329 of 2691 sessions have at least one bin with no bar, reported only as "0 or not sampled".
11. **[does not affect a conclusion]** Cells 25 and 40: the spike-based mean direction and both angular-velocity readings were not run. The reason given (no head direction in time) is valid.
12. **[does not affect a conclusion]** Cells 61 to 63: the archive's README is never mentioned, although it could define the folders, the unlabelled rows or the depths. It should be read before the three blocks are final.
13. **[does not affect a conclusion]** Cells 8 and 13: one unit is filed twice, and 84 of 483 units have several tetrodes or clusters in one session. Both are disclosed; the effect of the second on the unit count is not explored.

**Helper tests on synthetic input.**
- `fit_theta` recovered TS, jump factor and both frequencies closely in three cases.
- `spike_samples` placed 99.97% of spikes correctly.
- `path_ratio`'s formula gave 3.07 for a directional cell and 0.88 for a place cell.
- `circ_mean`, `wrap`, `largest_field` and `_bins5` behaved correctly.

I found no hard-coded results: printed figure values serve only as targets or for matching. No train/test leakage applies. The paper gives no chance level for a selection. I found no place where the claims file misreads the paper's text.

## C. What I could not check

- **PostScript, PDF and bitmap parsing against real files.** I did not open the dataset. The internal checks in cell 3 are strong (field size equal in 2194 of 2194). One raw page beside its parsed values would help.
- **Figure panel values and directions read by eye** (Figures 1A, 2 and 3). The supplied text has no images. Side-by-side panels and deposit bitmaps, especially for Figure 2D and cell 12, would settle problems 4 and 5.
- **README contents.** Printing its text in the notebook would let me confirm the blocks.
- **Class 7 as "other spatially tuned".** The notebook prints only its own label "other"; printing the original folder names would confirm it.
- **Whether the 702 unlabelled rows are further units.** A table of their waveform matches to filed units, by date and tetrode, would show whether any bound on 758 is possible.
- **Whether unsampled direction bins affect the tested sessions.** Listing the empty bins for each session used in cells 17, 26, 28 and 34 would show it.
- **How far sparse firing explains the confined maps.** The simulation of cell 46 run through the NeuroChaT-style sector maps, with spike counts matched, would show it.
