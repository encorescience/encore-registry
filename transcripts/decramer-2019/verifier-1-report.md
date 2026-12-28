## A. Outcomes

The claims file has 41 claims. The notebook tests 14 and blocks 27. My tally:

| Outcome | Claims |
|---|---|
| reproduced | 10 |
| partially_reproduced | 2 |
| not_reproduced | 2 |
| blocked | 27 |

**Tested claims**

| Claim | My outcome | Reason |
|---|---|---|
| mua-selectivity-latency | reproduced | Reading (b), pooled stimuli, gives 125 ms in both patients and combined (cell 25). Shapes alone gives 75 or 175 ms at bin centers. The SE is over channels, not over trials as the claims file says. |
| fig3-broadband-response | reproduced | 5/5 bands are significant in all 8 patient-by-condition cells under all three corrections, and so is the 4–120 Hz mean (cell 20). The low-frequency part is weak evidence (problem 1). |
| fig3-high-gamma-average | reproduced | Intact exceeds scrambled in all four comparisons and both windows, p = 0.000999 with 1,000 permutations and 0.0001 with 10,000 (cell 23). Only channel-mean label swapping could be run. |
| fig5-sua-ranking | reproduced | Slopes are 0.0404 and 0.0443, both within tolerance. Intervals are apart from the scrambled ones (cell 29). |
| fig5-half-maximum-rank | reproduced | The nearest rank is 17 for shapes and 16 for lines. The response at rank 1 is -0.390 for shapes (cell 31). |
| fig5-scrambled-no-tuning | reproduced | Both intervals include zero: -0.0058 to 0.0042 and -0.0047 to 0.0028 (cell 33). This uses the 20 means, not the per-channel points the criterion names. |
| fig6ab-mua-ranking | reproduced | All four slopes are within tolerance and all intervals are apart (cell 35). |
| fig6cd-high-gamma-ranking | reproduced | All four slopes are within tolerance and all intervals are apart. Patient 2 shapes is 0.0896 against 0.0892 (cell 37). |
| fig6cd-high-gamma-range | partially_reproduced | Patient 1 passes: ratio 3.41 and rank 14 under (b). Patient 2 has ratio 2.63, below 2.7, and ranks 10–12 under (b) and (c) (cell 39). |
| fig6cd-scrambled-no-tuning | not_reproduced | Patient 1's interval (-0.0129 to -0.0025) excludes zero (cell 41). It matches Table 2, so the paper's sentence and its table disagree. The slope is negative, so there is no tuning in the direction of the ranking. |
| fig6-shape-preference-clustered | reproduced | All four neighbor slopes for shapes are within tolerance, and intervals are apart from the center slopes (cell 43). |
| fig7a-rf-size | not_reproduced | The paper's rule gives means of 164–258 deg² against 473 ± 47.3, under all 12 combinations (cell 47). Reading (b), all responsive units, cannot be run. |
| fig7-average-rf-bilateral | reproduced | This holds only under the lenient fovea reading (b). The single-unit fovea is at 0.08 of the maximum, but the midline position next to it and 2 ipsilateral positions pass. Both high-gamma maps pass 25/25 positions, which is trivial (cells 45, 49). |
| fig8c-selectivity-across-depth | partially_reproduced | Reading (a) holds at all depths for both signals and both windows (cell 51). Reading (b), p < 0.05, cannot be tested. |

**Blocked claims**

I checked the archive through the Dryad API. Version 38603 is the only version listed and has three files. Their MD5 digests match cell 3. The README and the array shapes in cell 5 show no trials, no per-unit tables, no behavior and no CT.

| Claim | My outcome | Can any part be tested? |
|---|---|---|
| fig1-array-in-loc | blocked, metadata_insufficient | T maps and anatomy exist, but there is no CT or MNI transform. A registered position is off by millimeters, and the nearest suprathreshold voxel is 1.6–3.5 mm away. |
| fig8b-array-near-stereo-activation | blocked, metadata_insufficient | As above. Patient 1's map is also labeled as an interaction. |
| fig2a-example-neuron | blocked, data_missing | Yes, the latencies. The named unit gives 125 ms for both (cell 53). d' and the tests need trials. |
| fig8c-example-neuron | blocked, data_missing | Yes, direction and peak. The peak bin is 275 ms. Convex is higher at all depths over 0–800 ms, but not at depth 3 over 50–300 ms (cell 55). |
| fig8d-example-channel | blocked, data_missing | Yes, the first half. Convex is higher at each depth (cell 57). |
| 3d-latencies | blocked, data_missing | Partly bounded (problem 5). |
| fig2cd-mua-average | blocked, data_missing | Direction only. The bounds do not settle p < 0.001 (cell 59). |
| high-gamma-responsive, high-gamma-channels-prefer-intact, low-frequencies-less-selective | blocked, data_missing | Direction per channel only (cell 61). No trial variance, so no test or d'. |
| high-gamma-3d-selective, fig9-3d-preference-clustered | blocked, data_missing | Only a d' map and 14 and 11 unlabeled traces. No ANOVA or responsive count is possible. |
| rf-preferred-hemifield, rf-bilateral-units | blocked, data_missing | Only the 4 example maps and one average exist. |
| fig2b-responsive-units, fig2b-half-prefer-intact, sua-response-latency, sua-selectivity-latency, fig2cd-mua-prefer-intact | blocked, data_missing | No. |
| shape-selective-sua-mua, fig4-example-neuron, high-gamma-shape-selective | blocked, data_missing | No. |
| high-gamma-scrambling-clustered, mua-scrambling-clustered, fig8c-3d-selective-units, fig8c-mua-convex, stereo-behavior | blocked, data_missing | No. |

## B. Problems

1. **[affects a conclusion] Biased null in the broad-band test (cell 20, `sign_flip` against 1).**
   - Power is divided by the baseline per trial and then averaged, so its expected value exceeds 1 even with no response.
   - I simulated noise with no response, using 7-cycle Morlet wavelets and a 0–400 ms window. A 100 ms baseline gave about 2.4–3.4 at 5 Hz, 2.8–2.9 at 10 Hz and 1.2–1.4 at 80–120 Hz. A 200 ms baseline gave about 1.8–2.4 at 5–10 Hz and 1.1–1.2 at 80–120 Hz.
   - The theta, alpha and some beta results (patient 1 alpha peaks at 2.1–3.1) are therefore not clear evidence of a response. "100% of channels > 1" is not either.
   - High gamma (peaks of 1.65–3.5) is mostly well above the simulated bias.
   - The outcome under the criterion stands, because this is the paper's own normalization. The conclusion needs the caveat, and the notebook does not mention it.

2. **[affects a conclusion] Wrong statement about grid orientation (cell 46).**
   - The notebook says left/right orientation "does not affect the claims below". It does for the average single-unit map, which has 2/10 ipsilateral and 0/10 contralateral positions above half.
   - Flipping the columns would remove the ipsilateral response and make the claim partial.
   - The assumption looks right, because the claims file says Figure 7A marks two ipsilateral positions and the midline one below the fovea. The notebook should cite that instead.

3. **[does not affect a conclusion] Unused source discrepancy (cells 13, 25).** Patient 1's `lines_scr` differs from the workbook by up to 0.172 in the 100–150 ms bin, the bin that sets the 125 ms latency. By my estimate the workbook value could move patient 1's pooled latency to 175 ms. Patient 2 and the combined average should still give 125 ms. The workbook version was not run.

4. **[does not affect a conclusion] SE over channels (cells 14, 24).** That `se` is over channels is inferred, not documented. It departs from the claims file's trial-based SE. It is stated as an assumption and is reasonable, but the 125 ms result depends on pooling shapes and lines.

5. **[does not affect a conclusion] 3d-latencies bound is incomplete (cells 67–68).**
   - Selectivity is later than the response for every assumed SE, which is the criterion's partial condition. The notebook does not say so.
   - The bin-start reading is not shown. With an SE of 0.25 it would give 100 and 300 ms, which meets the criterion.
   - The claim stays blocked because the SE is unknown.

6. **[does not affect a conclusion] Channels are treated as independent (cells 20, 23).** There are 163 and 268 channels from 96-electrode arrays, so electrodes recur across sessions, and neighbors share signal. The p-values are too small as evidence. The criterion allows this reading.

7. **[does not affect a conclusion] Patient 2 channels 182–268 (cell 9).** Their first 100 samples do not average to 1 (off by up to 0.389). Onset at sample 100 is assumed for them, and no other window was searched. The split in cell 23 shows the same direction in both groups.

8. **[does not affect a conclusion] Baseline length (cell 9).** Patient 1's data are normalized over 200 ms, while the Methods say 100 ms. The notebook prints both facts but does not state the contradiction.

9. **[does not affect a conclusion] The ranking claims are mostly a recomputation.** The deposited 20-point curves are the ones behind Table 2, and 23 of 28 rows match it (cell 17). This confirms the paper's regression, not its selection, normalization or ranking. The rise of the ranked curves is also expected from using the same trials, as cell 26 says.

10. **[does not affect a conclusion] Unexplained mismatch (cell 17).** Patient 2's high-gamma neighbor slope for shapes is 0.0296, against 0.0285 in Table 2. It is within tolerance, but the text does not discuss it.

11. **[does not affect a conclusion] Trivial high-gamma RF test (cell 49).** Every position passes on normalized power. With power less 1, patient 1 has 0/10 ipsilateral positions at sigma 0. The criterion requires the notes to say this; I cannot see whether the removed text does.

12. **[does not affect a conclusion] Points in the claims file.** I found no misreading of the paper.
    - `fig5-scrambled-no-tuning` and `fig6cd-scrambled-no-tuning` require per-channel regression, but the data show the paper regressed the 20 means. The notebook's departure is justified.
    - The second fovea reading in `fig7-average-rf-bilateral` was added after viewing the figure, and it alone allows a full reproduction.

**Helper checks on synthetic input:**
- `sign_flip` had a false-positive rate of 0.047 and a family-wise rate of 0.043.
- `slope`, `slope_difference`, `rank_at`, `first_of_two` and `band_window` behaved as documented.
- `rf_area` returned the exact area of a ramp with linear and cubic interpolation. For a Gaussian of 627 deg² it gave 583 (linear), 628 (cubic) and 469 (nearest), so interpolation error cannot explain the gap to 473.

## C. What I could not check

- **Helpers that read the files.** I did not download the data, so parsing (`rankings`, `rf_maps`, `stereo_curves`) and `place_array` are checked only by reading and by their printed results. Printing the raw rows of each workbook would settle the parsing.
- **Low-frequency response in Figure 3.** This needs a null for the ratio bias, such as per-band time courses with pre-onset values, or a comparison with simulated noise.
- **Patient 1's latency with the workbook values.** This needs the workbook's `lines_scr` row and the latency recomputed from it.
- **Onset for patient 2's channels 182–268.** This needs their mean time course and a search for a window averaging exactly 1.
- **RF area with example 3 rescaled.** Its maximum is 1.741, not 1. Printing the four 5 × 5 maps would allow a check at a level of 0.5.
- **Array position.** The crosshair slices of Figures 1B and 8B could perhaps be matched to the deposited anatomy. The notebook did not try this. An overlay of the estimated position on those slices would help.
