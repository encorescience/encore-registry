## A. Outcomes

The claims file has 32 claims. My outcomes are 17 reproduced, 13 partially reproduced, 1 not reproduced and 1 blocked. "Adopted" means the notebook's main reading: 100 s filter, 1 mm voxels, named gyri, template grey matter, M6(a).

| Claim | My outcome | Reason |
|---|---|---|
| behav-accuracy | reproduced | Hit rate is 0.833 (limit 0.870) and false alarm rate 0.0110, both within tolerance (cell 24). |
| behav-dprime-category | reproduced | F(3,132) = 156.9 and scrambled is lowest. Words against objects gives p = 0.756 under (a), and 0.586 and 0.967 under (b) and (c). |
| behav-dprime-no-run-effect | reproduced, conditional | Run p = 0.841 and interaction p = 0.813, and all variants are non-significant. This holds only if run number is scan order (B1). |
| behav-rt-category | reproduced | F(3,123) = 6.50, p = 0.0004, in 42 subjects. |
| behav-rt-no-run-effect | reproduced, conditional | p = 0.870 and 0.364. Same condition as above (B1). |
| group-words-ventral-peak | reproduced | (-43, -51, -15), Z 8.41 against a limit of 8.47. It holds in all 24 readings. |
| group-objects-ventral-peak | partially_reproduced | (-39, -48, -19), Z 9.54. Y is 10 mm off and Z is too high, but the peak is significant. |
| group-ventral-objects-words-equal | reproduced, fragile | Z = 2.67 at the objects peak, with objects 77.0 against words 61.5. All 12 no-filter readings give Z 3.50 to 3.62, which is not reproduced (B5). |
| group-objects-lateral-peak | partially_reproduced | (-41, -77, -3) is within 6 mm, but Z 8.67 exceeds 8.25. |
| group-words-lateral-peak | partially_reproduced | (-35, -89, -5), Z 8.56. Z is outside tolerance, and the peak sits on the mask's Y = -89 edge. |
| group-lateral-objects-over-words | partially_reproduced | Z is 7.93 under (a) and 7.11 under (b), against 5.31 to 6.49. It is significant, and the cluster is bilateral. |
| words-over-consonants-group-only | reproduced | Group Z is 5.23. At Z > 3.09, 20 of 49 subjects have no active voxel, against 0 for words over fixation. R is 0.02 against 0.52. At Z > 5, 12 of 24 readings fail. |
| inter-words-all-have-peak | reproduced, narrow | The lowest peak is 3.24 (sub-08) against a limit of 3.15 (B4). |
| inter-words-rostrocaudal-spread | partially_reproduced | SDs are 5.21, 6.45 and 5.67. Y is largest, but Z exceeds 5.5. |
| inter-words-peak-anatomy | blocked (other: labelling method) | The T1 data exist. The atlas used has no sulci (B6). |
| inter-words-distance-to-group | not_reproduced, not robust | 12.17 and 13.695 mm against a lower limit of 13.7. It misses by 0.005 mm, and 22 of 24 readings reproduce (B2). |
| inter-objects-all-have-peak | reproduced | The lowest peak is 3.20 against 2.43. Two of 24 readings are partial, at 2.378. |
| inter-objects-peak-anatomy | partially_reproduced | Scaled to 45, 42.2 lateral occipital and 2.8 fusiform, against 26 and 19. Only the direction holds. |
| inter-objects-distance-to-group | partially_reproduced | 10.77 and 10.46 mm exceed 10.2 but are below words. All twelve 2 mm readings reproduce. |
| intra-peak-distance | partially_reproduced | Words 8.67 (limit 8.14) is out and objects 7.51 is in. 17 of 24 readings reproduce. |
| intra-peaks-same-place | partially_reproduced | Under (b), words 15.6 is in and objects 16.5 is out. The other readings span all three outcomes. |
| intra-peaks-far-apart | partially_reproduced | Words 12.9 is in and objects 8.3 is out. The other readings span all three outcomes. |
| fig3a-overlap-lowest-threshold | partially_reproduced | Words 0.699 is at the limit and objects 0.741 exceeds 0.678. Both are the highest of their five. |
| fig3a-overlap-falls-with-threshold | reproduced | The mean falls at every step in both regions. 18 of 48 readings are partial. |
| fig3a-overlap-highest-thresholds | reproduced, narrow | The region mean is 0.396 (limit 0.398) and 0.278; objects also pass. M6(b) gives not reproduced. |
| froi-missing-at-highest-threshold | partially_reproduced | (a) 2.8 and 12.9, (b) 13.8 and 20.2, against 8 and 18. More subjects lack an fROI for objects, and none lack one at 1.64. |
| fig4-fewer-and-separate-voxels | reproduced | The shared fraction falls (0.91 to 0.71, 0.93 to 0.63). Center distance rises (1.8 to 4.0 mm, 1.5 to 5.5 mm). |
| fig3b-contiguous-lowest-threshold | reproduced | 0.434 and 0.518 are within tolerance and highest, under every reading run. |
| fig3b-contiguous-highest-threshold | reproduced, fragile | Words 0.172 is exactly at the lower limit. Five of the eight M7 readings under M6(a) are partial (B3). |
| fig3b-similar-to-fig3a | partially_reproduced | The qualitative part holds. The gaps at Z > 1.64 are 0.265 and 0.223, above 0.165. |
| active-voxels-threshold-effect | reproduced | F(4,192) = 459.0 and 293.4. |
| active-voxels-no-run-effect | reproduced, conditional | All four adopted p values are at least 0.155, and the smallest over readings is 0.096. It depends on scan order (B1). |

## B. Problems

1. **[affects a conclusion] Run order is unverified (cells 19, 20, 28, 32, 92).**
   - Run 1 is the same list in all 48 subjects with stimulus names, but the paper says lists were counterbalanced across runs. "Run" may therefore mean list, not time.
   - The two subjects with exchanged events files (sub-42, sub-49) are consistent with files having been renumbered.
   - The archive has no scans or participants file to settle it. All three no-run-effect claims depend on this. Cell 20 says "two claims", but there are three.

2. **[affects a conclusion] inter-words-distance-to-group turns on rounding and one mask choice (cell 58, `region`, `NAMED`).**
   - The claims file's stated rule, 1.96 x 5.2 / sqrt(45), gives 1.52, not the printed 1.5. With 1.52 the limit is 13.68 and the adopted 13.695 passes.
   - The adopted ventral outline leaves out Harvard-Oxford label 23 (inferior lateral occipital). I counted 1,779 in-brain voxels of the ventral box under that label, before the grey matter cut. The lateral mask does include label 23.
   - All 12 box readings reproduce. A "not reproduced" conclusion must say it is not robust.

3. **[affects a conclusion] The adopted M7 reading is not declared as an assumption (cell 0, `measure` default `("cluster", True, 26)`).** Cell 0 lists only M1, M2, M4 and M6. This choice decides fig3b-contiguous-highest-threshold.

4. **[affects a conclusion] First-level Z values are inflated (cell 6, `film`).**
   - The notebook's noise check gives a Z SD of 1.13 to 1.15 with the adopted filter. I found 1.09 to 1.16 on synthetic noise, including white noise. Without the filter it is 1.03 to 1.08.
   - Degrees of freedom are not reduced for the filter. The notebook discloses the inflation but does not carry it into any claim.
   - Dividing sub-08's 3.24 by 1.14 gives about 2.8, which would make inter-words-all-have-peak partial. The no-filter readings lessen this concern.
   - Inflation also pushes missing-fROI counts down, and probably overlap up. Both deviate from the paper in that direction.

5. **[affects a conclusion] group-ventral-objects-words-equal depends on the filter assumption and on location (cell 41).** The mask-mean variant gives Z = 4.60, and 36% of mask voxels exceed 3.09. The test voxel is 10 mm from the printed peak, and the contrast at the printed peak is not shown.

6. **[affects a conclusion] The reason given for blocking inter-words-peak-anatomy is incomplete (cell 55).**
   - The same TemplateFlow bucket the notebook reads serves the Destrieux 2009 atlas on fsaverage, with surfaces. It has separate labels for the lateral occipito-temporal sulcus, the fusiform gyrus and the inferior temporal gyrus.
   - An approximate test was therefore possible, though it would not be FreeSurfer on each subject's scan. T1 scans exist for 48 of 49 subjects.

7. **[does not affect a conclusion] sub-21's gyral label uses sub-16's anatomy (`warp_atlas`, `peak_labels`, cells 56 and 62).** The two subjects share one T1, confirmed by file id. The grey matter code handles this, but the labels do not, and it is not stated. One peak cannot change 46 against 3.

8. **[does not affect a conclusion] Weak checks on event timing (cells 4, 5, 11).**
   - sub-43 run 2 fits best at a -4.5 s shift, after a reconstruction of its events. The text says "nearly every run" and does not name it.
   - Among runs called unswapped, the smallest margin is 0.004, and that run is not identified.

9. **[does not affect a conclusion] Some readings are not independent tests.**
   - For the lateral mask, "box" and "gyri" are identical once grey matter is applied, so its 24 readings are really 12 (cell 6).
   - The two response-window readings in cell 24 cannot differ, because recorded times stop at 999 ms.

10. **[does not affect a conclusion] FSL is replaced throughout by custom code.** This is disclosed. On synthetic inputs, `t_to_z`, `fixed_effects`, `consistency`, `contiguous` and `flame1` behaved correctly. `realign` reduced displacement from 0.59 to 0.02 voxels.

11. **[does not affect a conclusion] Claims file.** I found no misreading of the paper. The objects distance tolerance of 1.0 is also rounded, from 1.02, without effect.

## C. What I could not check

- **Scan order.** No archive file gives it. Nothing in the notebook could settle it unless the image headers hold times. Printing the header description fields would show whether they do.
- **Whether the adopted reading was fixed before scoring,** as cell 0 says. A dated record would be needed.
- **sub-43's event repair.** The clock profile for each candidate pass in both runs would show it.
- **Which 45 subjects the paper used.** The archive does not say. A resampling of 45 from 49 would show how stable the count claims are.
- **Effect of Z inflation.** Rerunning the claims with Z rescaled by the noise SD, or with degrees of freedom reduced for the filter, would show it.
- **Ventral mask with label 23 included.** The words distance under that outline would show whether B2 is only a masking effect.
- **Objects over words at the printed peak (-40, -58, -20).** Its Z value would settle the location part of B5.
- **Registration quality by eye.** Only summary numbers are given. Overlays for a few subjects, including sub-21, would help.
- **`segment`, `register` and `warp_atlas`.** I did not test these, as ANTs was not installed here.
- **`docs/protocol.md` and `docs/archives/`.** They were not among my materials, so I followed the instructions as given in the request.
