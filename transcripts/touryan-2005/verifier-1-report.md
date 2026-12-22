**Verifier report, round 1: Touryan, Felsen & Dan (2005) on CRCNS:pvc-2**

"Main reading" means O2 `continuous`, interval over 40 ranks, cells with correlated repeats, and the claim's seed. It gives 36 cells, 19 of them with at least one significant eigenvector.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2e-two-significant-eigenvectors | partially_reproduced | 12/19 = 0.632 is outside 0.72 ± 0.072, but two is the most common number and holds for more than half (cell 19). This holds in 6 of 8 readings. With `one` and all ranks it is 2/10 or 2/11, which would be not reproduced. The outcome rests on the rank window (B1). |
| fig2e-one-or-more-than-two | partially_reproduced | One eigenvector: 3/19 = 0.158, in tolerance. More than two: 4/19 = 0.211, outside 0.12 ± 0.04, and out under all five seeds (cell 21). No reading meets both. The claims file has no partial rule here, so "partially" is my judgment. |
| fig2c-oriented-on-off-subregions | reproduced | 19/19 cells have bandwidth below 90° and both lobes, in all 64 combinations (cell 25). The measure barely discriminates (B2). The support is really the images, where first and second eigenvectors are mostly clearly oriented. |
| fig2d-linear-rf-no-structure | reproduced | 18/19 cells are within mean + 10 SD, and at least 95% in every reading (cell 27). The limit is lenient: 7 cells exceed 3 SD, and a few maps show a visible central spot. |
| fig3a-gabor-profiles | reproduced | Median r² is 0.992 (sum) and 0.966 (cut). The largest frequency difference is 10%, and all 12 cells are below 20%. Every reading passes (cell 29). |
| fig3a-quadrature-phase | reproduced, resting on an assumption | The mean is 84.8 to 86.1°, inside 89.5 ± 5.8, with signs as computed. Not every sign choice is in tolerance (83.8 to 96.2, or 79.6 to 100.4). The SD is 9.5 to 13.1 against the paper's 5.8 (cell 31). |
| fig3b-polarity-invariant-response | reproduced | All 82 fits in 19 cells have b > 0 (cell 33). Only `one` with all ranks drops to 90 to 91% of cells, under two of the three bin choices. |
| fig3b-exponent | reproduced | The mean is 1.86 or 1.88 (equal width) and 1.71 (equal number), within 1.65 ± 0.35 (cell 35). Equal-width bins with all ranks fall just outside in most rows (2.00 to 2.13). |
| fig4b-preferred-orientation, fig4b-tuning-bandwidth, fig4-tuning-curve-dot-product | blocked: data_missing | See "Blocked claims" below. |
| fig5b-subregions-widen-at-low-cutoff | reproduced | Median subregion width goes 1.87, 2.19, 2.85 px and envelope 1.82, 2.21, 2.79 px from 60% to 20%. Every reading passes (cell 37). |
| fig5c-orientation-tuning-stable | reproduced, narrowly | The median change is 2.96 to 3.42° against a limit of 3.6° (cell 39), and all readings pass. However, 6 or 7 of 19 cells change by more than 10°, up to 32°. |
| fig5d-spatial-frequency-bias | reproduced | The median peak goes 0.313, 0.256, 0.183 cycles/pixel, and 19/19 cells are lower at 20% (cell 41). |
| fig6a-prediction-below-upper-bound | reproduced | 17 to 19 of 19 cells lie below the bound. The smallest fraction over all readings is 0.818 (cell 43). |
| fig6b-eigenvectors-beat-linear-rf | reproduced | The eigenvectors are better in 16 to 19 of 19 cells, p from 3.8e-6 to 2.1e-4 (cell 45). The 4 failing combinations of 48 have n = 7. |
| fig7 claims (all seven) | blocked: data_missing | See "Blocked claims" below. |
| fig8e-no-suppressive-eigenvectors | not_reproduced | At 100% cutoff, 030702.A.a03 has one suppressive eigenvector by both criteria under all five seeds and both windows. Other seeds add up to three more cells (cell 47). The criterion says "not reproduced when any does". At 35% there are none. The failure rests on one 87 spikes/s cell that may not be in the paper's sample. |
| fig8bc-simulated-suppression-needs-spikes | blocked: methods_underspecified | The outcome depends on the unstated sigma. Two at 15 spikes/s and none at 2 occurs in 7 of 24 settings, and in none with sigma 0.1 or 0.3 (cell 50). See B4. |
| fig8d-many-suppressive-subunits-missed | blocked: methods_underspecified | No suppressive eigenvector in 14/24 (window 40) or 13/24 (all ranks) settings, varying with sigma, power, repeats and seed (cell 52). |
| figs1-normalization-needed | partially_reproduced | Without normalization the projection is about 0.02 and nothing is significant. At 35% the two leading vectors span the subunits (0.94 to 0.97). At 100%, reading (a), they fall short (0.78 to 0.89). Exactly two are never significant: 4 to 11 are (cell 54). |
| figs2-second-criterion-reduces-false-positives | reproduced | False positives fall from 22–32 to 5–7 per simulation, and the true subunits are still found (projection at least 0.937) (cell 56). About five remain, and exactly two are never obtained. |
| methods-spatiotemporal-same-profile | partially_reproduced, fragile | The main reading gives 0.913 at the claim's seed, but 0.858 to 0.861 under the other four. Reading `one` with window 40 gives 0.866 or 0.899 (cell 58). A strict seed-only rule would say reproduced. The threshold is the claims file's own, and it has no partial rule. |

**Blocked claims, checked in the archive.** I listed the zip's central directory without downloading any data file.
- **Figure 4:** there are 48 2D cells and 61 1D cells, with no shared folder and no shared recording date. All 133 `tune` files belong to 1D cells. The derived curves exist, but there is nothing to compare them with.
- **Figure 7:** the 2D runs are only equalpower, randomphase and whitenednatural. No cell-specific matched stimulus is present, and `EqualVarGWN_Movie` has no runs. The claims file excludes the other two stimuli as substitutes.
- **What could be tested in part:** only the natural-image half of fig7-success-rate and fig7-linear-rf-no-structure. The 14 cells are not identified, so neither half can decide its claim. For context, only 19 of 36 cells here have a significant eigenvector, against 14/14 in the paper.

## B. Problems

1. **[affects a conclusion]** Cells 16 and 19, `n_significant`: the 40-rank window was chosen after a first run with all ranks gave few cells. The notebook says so and shows both readings.
   - The choice is defensible, since Figures 2A, 2B and 8 plot 40 ranks. It is still post hoc.
   - It changes the sample from 7 to 19 cells, and most later claims inherit it.
   - The claims file does not name this open detail.
2. **[affects a conclusion]** Cell 25, `lobes`, and the fig2c criterion: the measure has almost no power.
   - I ran the helpers on eigenvectors from random spike trains over synthetic 1/f² images, with a fixed contrast-response function. 92% passed (60 runs), and 100% passed the lobe test.
   - The 19/19 is therefore weak evidence. The notebook has no such control.
   - The 20% lobe level is the author's own, and is stated.
3. **[affects a conclusion]** Cell 58, `spatiotemporal_match`: the result flips with the seed of the significance test. It also keeps the spatial analysis's number of eigenvectors instead of testing significance in the spatiotemporal one. Many low matches come with high span (030716.A.b02: 0.71 against 0.99), so they reflect rotation within the pair, not a changed subspace.
4. **[does not affect a conclusion]** Cell 50: the printed count ignores whether the vectors are the model's subunits.
   - In the 7 settings that meet the count, the projection at 15 spikes/s is only 0.35 to 0.76.
   - No setting both recovers the subunits (at least 0.9) and fails at 2 spikes/s.
   - The claims file's criterion has the same gap, although its statement says "recovers".
5. **[affects a conclusion]** Cell 54: `found` accepts two or more significant vectors and tests the leading two. The criterion says "the two significant eigenvectors". Under the strict wording no condition passes.
6. **[does not affect a conclusion]** `n_significant`: when fewer than three differences remain among the 40, it falls back to all ranks. This is stated. Some cells with many first-criterion passes are unstable across seeds (030704.A.g01: 0 or 3; 040304.A.f05: 2 or 0).
7. **[does not affect a conclusion]** Cell 29: the r² threshold of 0.8 is weak, since my random-train eigenvectors gave a median of 0.82. The frequency condition does discriminate: about half of the random pairs pass, against 12/12 cells here.
8. **[does not affect a conclusion]** `Cell.data`: cells shown two ensembles are pooled (3 of the 19). The paper describes repeats of one ensemble. This is neither stated as an assumption nor varied. Five cells also have five repeats, where the paper has two to four.
9. **[does not affect a conclusion]** `validate`: the number of eigenvectors, and which cells enter, come from all 24,000 images, including the held-out block. The eigenvectors, response functions and linear RF use training images only.
10. **[does not affect a conclusion]** Cell 5: simple cells cannot be excluded, because there are no grating responses. The notebook gives a variant without the cell whose linear RF exceeds control, and fig2e stays partial.
11. **[does not affect a conclusion]** Cell 6: 14 of 40 cells peak at delay 0, not at the paper's delay. The paper's delay is used throughout, as the claims file requires, and no delay-0 variant is shown.
12. **[does not affect a conclusion]** Cell 25: two significant eigenvectors beyond the third are not drawn. The criterion asks for all of them.

**Helper tests that passed:** on a synthetic energy cell the code found exactly two eigenvectors (projections at least 0.985), orientation 135.3° (true 135°), frequency 0.199 (true 0.2) and phase difference 90 to 92°. `fit_power` recovered its parameters, and the upper-bound formula matches the claims file. I found no misreading of the paper in the claims file beyond the omissions in B1 and B4.

## C. What I could not check

- **Whether the suppressive eigenvector of 030702.A.a03 is real.** A plot of its 40 smallest eigenvalues with the control bounds, and an image of the eigenvector, would settle this.
- **Whether fig2c exceeds chance on the real stimuli.** The same measure on eigenvectors from the notebook's own random spike trains is needed.
- **Which 25 cells the paper used, and which are complex.** Nothing in the file list says.
- **Whether the 2D logs hold a measured orientation.** Cell 12 lists fields such as `Orientaion` and `OriX` but prints no values. Printing them per cell would show whether any part of fig4b-preferred-orientation is testable.
- **The effect of pooling ensembles and of delay 0.** The fig2e table for one ensemble per cell, and at delay 0, would show it.
- **Figures S1 and S2.** They are not supplied, so the two claims on them rest on the claims file's model.
- **The numbers themselves.** I did not re-run the notebook, as instructed. The outcomes rely on its printed outputs.
