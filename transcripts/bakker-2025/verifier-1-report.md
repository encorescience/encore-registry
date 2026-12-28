**A. Outcomes**

The claims file has 27 claims. The notebook tests 9 of them and marks 18 blocked (cell 0 table, cell 40). The dandiset holds one Sham mouse (M32) and one CaCl mouse (M34), each with A1 only. Every "group" value below therefore comes from a single mouse.

| Claim | Outcome | Reason |
|---|---|---|
| fig2-nvc-present-rest | reproduced | In M32 (cell 22), HbO rises by +5.26 uM and HbR changes by -2.13 uM. The signs hold for every pathlength ratio from 1 to 20, and M34 shows the same. "All mice similar" can only be checked on one Sham mouse. |
| fig2b-hbo-delay-1s | reproduced | Cell 24: the HbO delay is 1.000 s and the HbT delay 0.867 s, both inside 1.0 ± 0.25 s. HbR reaches a minimum at +1.47 s, after the GCaMP peak. The result depends on the assumed pathlengths: with a 620/535 nm pathlength ratio of 1 or 2, HbO (1.40 or 1.33 s) and HbT (0.67 or 0.73 s) fall outside the tolerance. |
| fig2-back-to-baseline-5s | reproduced | Cell 26: at +5 s, GCaMP, HbO and HbR are at 0.012, 0.075 and 0.180 of their peak deviation, all below 0.25. HbR is the closest to the limit, and pathlength variants were not run for this claim. |
| fig2a-gcamp-dip-and-undershoot | reproduced | Cell 28: the reference is -0.0023. The dip (-0.0101 at -1.40 s) and the undershoot (-0.0200 at +1.67 s) are both below it and below 0. The one Sham mouse shows both. |
| fig10-unfiltered-similar | reproduced | Cell 30: the unfiltered curves show the dip and the undershoot, and the HbO peak comes at +1.07 s, after the GCaMP peak. Filtered and unfiltered curves correlate at 1.000, 0.999 and 1.000. |
| fig4b-hbo-detected-curves | reproduced | Cell 32: locked to HbO events, the HbO peak is larger (8.77 vs 3.82 uM) and the GCaMP peak smaller (0.0329 vs 0.0589). HbO at the GCaMP peak (+1.11) is above its value 2 s earlier (-1.27). |
| fig8cd-detection-matches | not_reproduced | Cell 34: preceded is 63.3 / 57.9 / 68.7% (paper 50.5 / 49.6 / 51.5) and followed is 31.1 / 29.7 / 32.4% (paper 10.8 / 10.6 / 11.1). All six values are outside tolerance, in the main run and in both variants. See B1. |
| fig8ef-random-matches | not_reproduced | Cell 36, random "followed": 9.88% for all mice (paper 5.1 ± 0.51), Sham 10.67, CaCl 9.09, all outside tolerance. Random "preceded": 23.15% for all mice, 0.07 outside 25.8 ± 2.58; Sham 25.39 is inside, CaCl 20.90 is outside. Both random values are below the observed ones. The paper's chance level for "followed" (5.1%) is about half the notebook's (9.9%), which fits the excess of HbO onsets in B1. |
| fig8ab-gcamp-more-events | not_reproduced | Cell 38: the GCaMP:HbO onset ratio is 2.55 to 2.63 under every reading (2.86 to 2.88 without morphology, 1.89 with equal pathlengths), against 10 ± 2.5. |
| table1-nvc-differs-between-areas | blocked (data_missing) | The test needs 17 Sham mice across 8 atlas ROIs. There is one Sham mouse and no atlas, bregma or lambda (cell 17, confirmed). |
| fig3c-gcamp-right-higher-than-left | blocked (data_missing) | The post hoc test needs many mice. A one-mouse comparison of the two hemispheres split at the midline could be described, but it cannot decide the claim. |
| fig3c-motor-lowest-gcamp-peak | blocked (data_missing) | Needs atlas ROIs and a group test. |
| fig3c-hbo-sensory-visual-higher | blocked (data_missing) | Same reason. |
| fig3c-hbr-retrosplenial-highest | blocked (data_missing) | Same reason. |
| fig3c-no-hemisphere-difference-hemodynamics | blocked (data_missing) | Same reason. A one-mouse description is possible, as for the GCaMP hemisphere claim. |
| fig3c-delay-retrosplenial-longest | blocked (data_missing) | Same reason. |
| fig3c-strength-homotopic-differences | blocked (data_missing) | Same reason. |
| fig9-ultrasound-diameter-change | blocked (data_missing) | The archive lists 6 files, all imaging NWB, with no ultrasound (confirmed through the API). |
| table2-nvc-no-group-difference | blocked (data_missing) | There is one mouse per group and A1 only, so A1 to A3 across 14 and 17 mice cannot be tested. |
| fig11-nvc-no-group-difference-areas | blocked (data_missing) | Same as table2, and there are no ROIs. |
| fig6a-rsn-homotopic-retrosplenial-visual | blocked (metadata_insufficient) | The seeds sit at atlas-ROI centroids, and the files hold neither an atlas nor seed positions (confirmed: scratch, stimulus, analysis and intervals are empty). |
| fig6a-hbr-higher-connectivity | blocked (metadata_insufficient) | The 8 seeds cannot be placed. A proxy without seeds (mean pixel-pair correlation per modality in the two mice) could have been reported, but it would not meet the criterion. |
| fig6a-sensory-motor-gcamp-stronger | blocked (metadata_insufficient) | Same as the other two fig6a claims. |
| table3-rsn-no-group-difference | blocked (data_missing) | A Mann-Whitney test with one mouse per group is meaningless, and A2 and A3 are absent. |
| table4-rsn-stable-over-time | blocked (data_missing) | Only A1 is present. |
| fig13-gsr-same-conclusion | blocked (data_missing) | It depends on table3 and table4. |
| fig7-movement-no-group-difference | blocked (data_missing) | There is one mouse per group and A1 only. The movement masks are present (507 and 959 moved frames), but no test is possible. |

**B. Problems**

1. [affects a conclusion] The three fig8 claims fail for a reason that probably lies in how the pipeline was rebuilt, and the notebook does not look into it. HbO onsets are too frequent compared with GCaMP onsets (3.7 vs 9.6 per minute, cell 6). I filtered white noise at 3 Hz and at 1 Hz (4th-order zero-phase Butterworth) and counted onsets at z ≥ 1.95: the ratio was 2.8. The observed 2.6 is therefore about what the two filter bandwidths give on their own. The paper's ratio of about 10 implies that its signals differ from this rebuild somewhere, for example in the unpublished umIT steps, the filter design or the hemodynamic correction. None of these assumptions was varied for the event counts. The not_reproduced outcomes for fig8cd, fig8ef and fig8ab stand as computed, but they may be judging the rebuilt pipeline more than the data. methods_underspecified would be a defensible alternative outcome.
2. [does not affect a conclusion] `beer_lambert`: Prahl's extinction coefficients are base-10, but the absorbance is computed as -ln(R/R0) and no factor of 2.303 is applied. I checked this on synthetic input: a 1 uM change is recovered as 2.30 uM. So every uM value is 2.3 times too large, and the statement in cell 7 that the values are "consistent with the units assumed" is wrong by that factor. Signs, delays, ratios and z-scored events are unaffected.
3. [does not affect a conclusion] `PATHLENGTH_CM` (0.04 and 0.4 cm) is the author's assumption, which the notebook states. fig2b passes only when the 620/535 nm pathlength ratio is 5 or more (cell 24). A ratio around 10 is in line with common practice, so the assumption is reasonable. The pathlength sweep was not run for fig2-back-to-baseline-5s or fig4b-hbo-detected-curves.
4. [does not affect a conclusion] `find_shift` / cell 13: the two cameras are aligned by translation only. In M32 the remaining misalignment is up to (-4, -8) pixels, and the paper fixes registrations by hand when they are off by more than 3 pixels. This degrades the hemodynamic correction and HbO/HbR pixel by pixel. Whole-brain curves are barely affected, and pixel-wise matching would be pushed down, not up as observed.
5. [does not affect a conclusion] `STEP = 2`: the closing and opening act on a 256 × 256 grid, so a 3 × 3 element covers about 6 × 6 native pixels. This is a stated deviation, bracketed by the run without morphology. Running at full resolution on a sub-region was possible and was not done. fig8 fails either way.
6. [does not affect a conclusion] `match_fraction` / `random_onsets`: the criterion says random onsets without a full 2 s window should be skipped, and they are not. This touches about 0.7% of draws.
7. [does not affect a conclusion] fig10 has little power as specified. A 3 Hz zero-phase filter applied to averages over more than 10⁶ events cannot create or remove a ~0.3 Hz oscillation, so correlations of 1.000 were to be expected. The 0.08 Hz normalization is a more likely source of oscillation, and it is applied to both curves. This is a limit of the claims-file criterion, not a coding error.
8. [does not affect a conclusion] Claims-file reading of fig8cd: the Fig. 8 legend says "followed by the HbO timecourse reaching the detection threshold", which could mean HbO above threshold at any frame and not only an HbO onset. That reading would raise the match rates, so it cannot rescue the claim.
9. [does not affect a conclusion] Cells 3 and 17 printed the contents of processing, analysis and intervals but not of scratch, stimulus or general. I checked them: they hold nothing beyond device, subject and imaging-plane metadata.

The remaining helper functions passed my synthetic tests: `match_fraction` gave the expected fractions in both directions with exact window edges, `event_curves` aligned correctly, and `local_maxima`/`first_max_from`, onset detection and the `random_onsets` range all behaved as intended.

**C. What I could not check, and the outputs that would have let me**

- Whether back-to-baseline and the HbO-locked comparison hold under other pathlength ratios. Printing cells 26 and 32 for each ratio in `RATIOS` would settle it.
- Where the excess of HbO onsets comes from. Onset rates per pixel under other filter orders or types, under the uncorrected GCaMP, and on a full-resolution sub-region would show it, as would the paper's Fig. 8A/B counts, which are only in the figure and not in the text.
- Whether a better camera alignment changes the fig8 match rates. A rerun with affine registration, or with only the well-aligned blocks, would show it.
- The figures themselves. I did not view the embedded images and relied on the printed values and ranges.
