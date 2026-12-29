**A. Outcomes** (37 claims in the claims file. The notebooks test 7 and treat 30 as blocked.)

| Claim | Outcome | Reason |
|---|---|---|
| intro-sls-gain | blocked (data_missing) | It needs raster and SLS recordings of the same cells. The archive holds one awake raster example, and none of the SLS trajectory folders comes from that reference (`ref8 rota-2630`). |
| fig2b-cytoplasm-higher-snr | blocked (data_missing) | There are no hand-drawn nuclear or cytoplasm regions. Reference movies may exist (see C1). |
| fig2c-pixel-snr-heterogeneous | blocked (data_missing) | Same as fig2b. It could be partly testable on the four anesthetized FOVs whose .mat files hold a `movie_doc` field (survey cell 14, has_movie=True for m01×2, m07, m09). |
| fig2e-snr-peak | blocked (data_missing) | The SNR curves need the raster series. However, the "pixels at peak" quantity is directly in `numero_puntos` for 31 FOVs and was not reported (see B6). |
| fig2-semiauto-beats-manual | blocked (data_missing) | There are no manual ROIs in the archive. |
| figs2-pixel-selection-stable | blocked (data_missing) | There are no long or quarter-length trajectory pairs. |
| figs2-scan-duration-stable | blocked (data_missing) | Same as above. |
| figs4-mirror-lag-and-position | blocked (data_missing) | The top level holds only `anesthetized/`, `awake/` and `raster_example/` (I confirmed this through the API). There are no galvo or pollen-grain files. |
| figs4jk-dwell-time-limit | blocked (data_missing) | There are no grid acquisitions. |
| figs5-repeated-scans-reliable | blocked (data_missing) | There are no grid acquisitions. |
| figs6abc-rate-vs-cells-surround | partially_reproduced | Part C holds: in 9 FOVs, surround 0 is faster than surrounds 1, 2 and 3 in 9/9, paired t p = 0.0012, 0.0016 and 0.0013 (cell 18). Parts A and B need slice data that are absent. `raster_example/.../SLS_trajectory` holds only trajectories of 3 to 12 cells from one awake FOV. |
| figs6d-expression-level | not_reproduced | Cell counts and pixels per cell do not differ (p 0.79/0.73 and 0.47/0.28). The low-expression cell count (61, or 62.7 under reading ii) is outside 39±19, and the high count (66, or 58.9) is outside 135±51. The acquisition rate goes the opposite way from the paper: low 24.2 Hz against high 40.2 Hz under reading (i), 30.5 against 35.8 Hz under (ii) (cell 21). Caveat: the paper's 8 FOVs cannot be identified. |
| fig3a-running-displacement | blocked (data_missing) | There are no quiet-wakefulness or anesthetized raster series. The one awake raster has `MotionCorrection/RigidShifts.txt`, which allows only the "≥3 µm when awake" part. |
| fig3b-large-artifacts-discarded | not_reproduced | Awake: 1/28 flagged under both readings, against the paper's 5/26. Anesthetized: 21/260 (a) or 13/260 (b), against 0/22 (cell 9). Awake stays at 1 or 2 flagged at thresholds 0.2 to 0.5 (cell 10), so no subset of 26 gives 5. |
| fig3de-pixel-reassignment | partially_reproduced | The count is within 10±8 only under reading (b): 14.6±13.7. Reading (a) gives 21.9±24.3, which is out of tolerance and would only rise with the one-frame step. The SNR rise (paired p ≈ 1e-160, Wilcoxon p ≈ 2e-236, 66% of ROIs higher) was shown only for open detail S reading (a) with global neuropil. The other readings of S were not run (B2). |
| fig3f-reassignment-tracks-y | blocked (other: not run) | This is not a data block. `data_summary.csv` flags `reference box`=1 for 192 acquisitions (the reference patch at the end of the trajectory), and NoRMCorre exists in Python (CaImAn). |
| fig3f-x-not-significant | blocked (other: not run) | Same as fig3f-reassignment-tracks-y. |
| fig4cd-neuropil-pc1-correlation | partially_reproduced | D holds under readings (a) and (b) at surrounds 0 to 3. C holds under (b) at surrounds 1 to 3 (0.607 to 0.754) but misses at surround 0: pooled mean r = 0.494 (cell 14). In the notebook's own matched-ROI set (cell 15), surround 0 gives 0.509, so the result at surround 0 depends on ROI selection (B3). |
| fig4f-neuropil-reduces-correlation | reproduced | All three strategies, under both scale readings, lower the median pairwise r from 0.658 to between 0.05 and 0.24, rank-sum p ≈ 0 (cell 17). |
| methods-pc1-variance | reproduced | All within tolerance: all pixels 15.8% (target 15.5±9.2), global neuropil 12.5% (12.4±7.7), local neuropil 34.5% (or 23.5% with surround ≥2 only; 33.4±15.1), ROI raster 63.5% (55.9±12.1) (cell 12). |
| fig5d-sls-higher-snr | blocked (data_missing) | There are no raster series of the same cells. |
| fig5e-more-responsive-cells | blocked (data_missing) | Same as fig5d. |
| fig5h-isolated-ap-snr | blocked (data_missing) | There is no juxtasomal recording. All 43 .abf files I listed sit in puff or stim folders, and the `ljs` (juxtasomal-named) folders of m05 have none. |
| fig5i-single-ap-accuracy | blocked (data_missing) | Same as fig5h. |
| figs7-temporal-downsampling | blocked (data_missing) | Same as fig5h. |
| figs7-spatial-downsampling | blocked (data_missing) | Same as fig5h. |
| photodamage-none | blocked (data_missing) | There are no juxtasomal recordings or hour-by-hour cell counts. |
| fig6bc-ensemble-rate | blocked (data_missing) | There is a single raster series (awake). Unpaired or paired tests against SLS are impossible. |
| fig6de-ensemble-rate-downsampled | blocked (data_missing) | Same as fig6bc. |
| fig7ab-event-rate | blocked (data_missing) | Same as fig6bc. |
| figs8ab-coactivity-threshold | blocked (data_missing) | Same as fig6bc. |
| figs8cd-time-to-peak | blocked (data_missing) | Same as fig6bc. |
| fig7cd-small-event-amplitude | blocked (data_missing) | Same as fig6bc. |
| figs9de-nmf-modules | blocked (data_missing) | Same as fig6bc. |
| figs9f-module-sparseness | blocked (data_missing) | Same as fig6bc. |
| svm-decoding | blocked (data_missing) | Same as fig6bc. No chance level can be compared. |
| figs1-layer4-expression | blocked (data_missing) | There is no histology. |

**B. Problems**

1. [affects a conclusion] **fig3f blocked for the wrong reason** (survey cell 0, the status table). The notebook says "blocked (not run: NoRMCorre)", but that is a tool choice, not missing data. The reference-patch flag (`reference box`, 192 acquisitions) is never examined, and the reassignment needed is already computed in `sls.reassignment`. Both fig3f claims should have been attempted.
2. [affects a conclusion] **fig3de runs only one reading of open detail S** (sls cell 18, `sls.reassignment`). The claims file says the outcome is the one all readings of S give. The notebook skipped the dF/F0 reading, arguing it "changes only through the offset". But `signal_snr` on the raw trace is max(F)/SD(baseline), so it is dominated by the F0 offset. dF/F0 removes exactly that offset, so the two readings can disagree. Only global neuropil (reading a) was used; the local-PC1 and weighted-PC1 readings were not run.
3. [affects a conclusion] **fig4cd pools all ROIs per surround** (sls cell 14). The Figure 4C legend gives the same n = 172 ROIs from 11 SLS at each surround value, which implies matched ROIs across surrounds. With pairwise-matched ROIs (cell 15), surround 0 gives r = 0.509, which passes reading (b), against 0.494 pooled. The run over the same ROIs at all four surrounds is missing.
4. [does not affect a conclusion] **Pixel classes at small surrounds** (`classify_pixels`). On surround-0 and surround-1 trajectories, the 2 to 4 px "surround" pixels are other cells' path segments, not a designed surround. They feed the local neuropil (fig4cd C at surround 0/1, fig4f local, the local-neuropil value of methods-pc1-variance) and the fig3de pool. The Methods say the local strategy applies only for surround > 1, which the notebook shows only as a variant (23.5%, still within tolerance).
5. [does not affect a conclusion] **Awake segmentations not read** (`read_mat`). Six of 37 .mat files fail, five of them awake. For the format-5 files the parser requires the field `A` and the failures are parser errors (IndexError, missing `A`), not missing data. As a result, 21 of the 28 awake acquisitions and 3 of the 4 awake mice drop out of fig4cd, fig4f, fig3de and methods-pc1-variance. Also, `has_movie` is hard-coded False for format-5 files, so the 716 MB m18 .mat file was never checked for a movie.
6. [does not affect a conclusion] **Blocked claims with unexplored data.**
   - Fig2 (cell 0): the `movie_doc` fields (≈1 GB .mat files for m01 ×2, m07, m09) and the `reference box` / `reference ROIs` columns were never inspected.
   - fig2e: per-cell semi-automatic pixel counts (`numero_puntos`) exist for 31 FOVs.
   - fig3a: one awake raster with NoRMCorre shifts exists.
   - The ".abf = air puff TTL" label (survey cell 10) is asserted, not checked.
7. [does not affect a conclusion] **Pixel size differs across FOVs** (survey cell 8). The .xml files give 0.305 µm/px for m22 to m26 against 0.73 µm/px elsewhere, yet figs6d reading (ii) pools their pixels-per-cell counts. Reading (i) also fails, so the outcome stands.
8. [does not affect a conclusion] **figs6d rate test** (survey cell 21). The pairing by fluorescence rank and surround is the author's assumption. The direction of the unpaired results is opposite to the claim, and the printed output does not mark this; the outcome is not_reproduced either way.
9. [does not affect a conclusion] **Reference patch not excluded** (`process`). Reference-patch pixels are not removed before computing PC1 of all pixels and the background class, so they can contaminate the artifact scan and the global neuropil.
10. [does not affect a conclusion] **Coarse reassignment window step.** `reassignment` moves the window by 5 s instead of one frame, as the notebook states. Count reading (a) can only grow with a finer step (it is already out of tolerance); reading (b) is an average over windows and should be insensitive to the step.

**Helper checks on synthetic data**
- `ar2_window_corr` matches brute-force per-window AR(2) least squares (max difference 1e-14).
- `rolling_corr` is exact.
- `pc1` matches a full SVD (variance explained 0.54287 in both; score correlation 1.0).
- `reassignment` under a null with identical pixels gives count (b) = N/2 and a *lower* SNR after (151 against 160). So the SNR gain in fig3de is not built in by selection, but the count mostly scales with the size of the surround pool, consistent with by-surround counts of 7 → 18 → 30 (cell 19).

**C. What I could not check, and the output that would have let me**

1. What `movie_doc` holds in the large .mat files (array shape and dtype; whether it is the raster reference t-series) and what the `reference box` / `reference ROIs` columns mean. Printing these would settle whether fig2b, fig2c, fig2e and fig3f are testable.
2. The fig2e pixel count: the per-cell mean and SD of `numero_puntos` pooled over cells, compared with 48±32.
3. The fig4cd panel C and D means on the set of ROIs present at all four surrounds 0 to 3.
4. fig3de signal SNR on dF/F0, and with the local-PC1 and weighted-PC1 neuropil, before and after reassignment.
5. The channel list and sampling rate of one .abf header, to confirm there is no juxtasomal channel.
6. The maximum rigid displacement in µm from `raster_example/.../RigidShifts.txt`, for the awake part of fig3a.
7. Per-acquisition artifact traces for the awake series, to judge whether the 0.3 threshold behaves at line rates of 11 to 120 Hz the way it did in the paper's frames. The paper does not state the frame definition.
