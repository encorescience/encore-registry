**A. Outcomes**

| Claim | My outcome | Reason |
|---|---|---|
| zenodo-recordings-link | reproduced | 95 of 95 names match. Frame counts agree, 27 of them only as time points × 12. Pixel against dF/F r is 0.990 to 0.999 in all 8 neurons checked (cells 8, 18). Only 4 recordings were pixel-checked. |
| awa-recording-sample | reproduced | The curated set has 39 worms. 100% / 92% / 100% fall in the widened ranges for minutes, sequences and neurons (cell 20). All 50 FC134 recordings miss on count and on sequences (86%). |
| fig1b-directed-turns | blocked (data_missing) | No freely crawling recordings are deposited (see "Blocked claim" below). |
| figs1-ventral-turn-bias | reproduced | Without FC121 the ventral share is 0.650 (p 1.6e-23), chi-square p is 1.1e-25, and variance is 0.066 against a simulated 95th percentile of 0.026. FC111 alone also passes (cell 22). Counts are not comparable with the paper's. |
| fig2c-command-projection | reproduced | REV is above FWD in 50 of 50 recordings under both readings (cell 24). |
| fig2d-command-complex | reproduced | 9 or 11 classes exceed 0.77, all 8 named classes are in the top 12, and OLQ and URY are positive (cell 28). Three to five of the counted classes have 3 neurons or fewer. |
| fig2f-headswing-complex | not_reproduced | Only 3 classes have \|mean r\| > 0.45, against 5 to 7 required. SMDD is top, SMDV is −0.77, and the 12+ part holds (cell 30). See B4. |
| fig2h-turn-split | reproduced | Headswing AUROC is 0.092 (dF/F) and 0.071 (derivative), against 0.517 and 0.257 for command (cell 32). |
| fig2j-period-nesting | reproduced | D is 0.162 (code) or 0.142 (methods), p < 1e-4, and the near-integer share is above the shuffle (cell 34). See B9. |
| figs1d-nesting-correct-trials | not_reproduced | No named reading reaches p < 0.05: COMBINED gives 0.102 and 0.085, own decoder at best 0.063 (cell 53). Two rescaled variants give 0.038 and 0.046. The test is underpowered (0.62). |
| fig3c-awa-response | reproduced | t = −8.123, 189 trials, 35 worms (cell 37). |
| fig3ef-awa-shifts-rev-timing | reproduced (by the letter, weak) | One combination of 20 passes: `low` start, all trials, last onset, AWA-worm control, D 0.317 (cell 41). See B5. |
| fig3g-turn-delay | reproduced | Medians are 45 to 54 s, with 78 to 88% of trials inside 27 to 99 s (cell 43). |
| fig3h-phase-biases-turn | not_reproduced | No reading has both beta in −0.652 to −0.796 and LLR p < 0.05. The nearest is −0.662 at p 0.080 (cell 45). The table the paper used is not deposited. |
| fig3i-decode-at-stim | reproduced (paper's trial table only) | Gains are 0.086, 0.158 and 0.143, and set 2 beats set 0 by 0.077 (cell 49). Features computed from the recordings fail: set 4 gains 0.005 or less on curated trials. |
| fig3j-decode-with-rev-onset | reproduced (paper's trial table only) | Gains are 0.188 and 0.260, the difference is 0.081, and set 5 beats set 2 (cell 51). It fails from own features and with the curation table's turn labels. |
| figs4a-reversal-delay | not_reproduced | COMBINED trials give 0.247 and 0.299, against 0.19 and 0.44. No reading has both shares in tolerance (cell 55). |
| fig4bc-fwd-rev-amplitude-frequency | partially_reproduced | Frequency r is 0.252, p 0.026 (criterion, methods). Amplitude is at best 0.407, below 0.423 (cell 59). This rests on one reading. |
| rev-headswing-internalized | reproduced | All three measures hold for criterion/methods, filtered and unfiltered, and criterion/code filtered (cell 68). Attenuation fails in the paper's own fits (p 0.27). |
| fig4d-fwd-rev-phase-uncorrelated | not_reproduced (fragile) | The criterion's fits give r +0.36 (p 3.5e-06) and +0.27 (p 3.3e-04) (cell 61). The passing "table settings" fits are invalid (B1). The no-smoothing and cropped variants pass at p 0.60 and 0.66. |
| fig4fgh-early-late-rev | not_reproduced | At most one of the three r values is in tolerance under any reading: amplitude 0.433, table settings/code (cell 63). |
| fig4jk-phase-stratifies-turn | not_reproduced | REV statistics of 1.41 to 1.75 and FWD of 0.94 to 1.18 are all outside tolerance. Both p < 0.05 and REV > FWD hold in every reading (cell 66). |
| fig5cg-stimulation-terminates-rev | partially_reproduced | SMDV, nrV and nrD pass. SMDD has D 0.198 in tolerance but p 0.053 (cell 72). See B3. |
| fig5g-riv-terminates-rev | not_reproduced | D is 0.365 against 0.248 ± 0.025 (cell 75). It does match the 0.368 printed by the paper's own notebook, so the published D looks like an error. |
| fig5l-no-turn-bias | reproduced | Manual labels give p 0.298 (cell 77). Stored states for RIA alone give p 0.020, which the conclusion should state. |
| fig5i-termination-loading | not_reproduced | Best r is about +0.3 (loading size) with p > 0.05, and signed loading gives about 0 (cell 81). See B2. |
| fig5ij-command-neurons-predict-halt | partially_reproduced | OLQV 0.805 and RMEV 0.773 pass. URX 0.476 fails, and AVA 0.609 is just over 0.6 (cell 83). |
| fig5k-ramp-time-constant | not_reproduced | Readings (a) and (b) give r −0.04 to −0.08 on 461 REVs (cell 87). See B7. |
| fig5m-headswing-predicts-turn | reproduced | Main decoder at onset: headswing (methods) 0.67, SMDV 0.85 (cell 85). The code projection gives 0.44. |
| fig6c-model-nesting | not_reproduced | D is 0.343 only with the code's +0.5 shift, and 0.188 without it. Coupled ratios cluster at half-integers: 0.35 lie within 0.25 of an integer, against 0.50 if flat (cell 89). See B8. |

**Blocked claim (fig1b).**
- I queried the DANDI API. Version 0.251015.0312 has 95 NWB assets totalling 774 GB, one per session. All 95 match whole-brain recordings on Zenodo.
- Zenodo holds the 95 matching pickles and one zip of tables. Neither archive has tracking data.
- One part could be tested without raw data. `figure_1.ipynb` cell 2 contains the binned angle counts (148 V, 159 D) and prints 77.33. Those counts would allow the statistic and a corrected label permutation. The notebook has no section for this claim and does not say so.

**B. Problems**

1. **[affects a conclusion] Frozen frequency in the "table 1215" fits** (`dunn.sine_fit`, `FITS["table 1215"]`, cells 57, 59, 61).
   - With bounds of 0.5 to 1.5 × 0.18, the start value sits at the midpoint. The arcsine transform makes it about 1e-16, so Nelder-Mead's 5% step is effectively zero.
   - On noiseless synthetic sines with true w of 0.10 to 0.26, the fit returned w = 0.1800 every time. Moving the bound to 1.5001 freed it.
   - The notebook's "w at a bound 0%", against 5% for the paper's fits, fits this.
   - Figure 4C and 4D results under "table settings" are therefore invalid. Figure 4D has no other passing evidence except the extra variants.
   - The other settings also often miss the optimum. In 80 noisy synthetic cases, 23 to 39% had a cost more than 5% above a grid search.

2. **[affects a conclusion] Unscaled PCA for the Figure 5 loadings** (`dunn.command_pca`, cells 15, 79, 81).
   - `pca_wrapper` defaults to `USE_STANDARD_SCALER=True`, and the Figure 5 decoder code calls it that way. Only Figure 2 switches it off.
   - The notebook never runs the standardized version.
   - Its AVA loading is 0.423 against the deposited 0.159, and loading sizes correlate with the paper's at only 0.60. Fig5i was therefore not tested with the loadings the code implies.

3. **[affects a conclusion] Frame-rate rounding in the Figure 5 KS test** (`dunn.rev_trials`, cell 70).
   - The paper's code divides stimulation times by the frame rate rounded to 2 decimals, but control durations by the exact rate. This breaks ties. The notebook uses the exact rate throughout.
   - In synthetic data the rounding usually raised D slightly. It moved p from 0.05–0.06 to below 0.05 in 4 of 10 cases.
   - The paper has SMDD D 0.213, p 0.030, and the notebook has 0.198, p 0.053. This detail may decide between partially reproduced and reproduced, and it was not run.

4. **[affects a conclusion] One reading of "correlation magnitude" missing** (cell 30, and the claims file).
   - The paper's "correlation magnitude threshold of 0.45" could mean mean |r| rather than |mean r|.
   - `abs_r` is computed but its count above 0.45 is not printed. RIV (−0.40) and RMDD (0.39) could cross.

5. **[affects a conclusion] The passing fig3ef reading is weak** (cell 41).
   - It has 252 trials and 48 worms, against 213 and 39.
   - Taking only the last onset before a REV shortens times by construction, and the control has no such selection.
   - The set closest to the paper's (209 trials, 39 worms, every onset) gives D 0.15 to 0.24, outside tolerance.

6. **[affects a conclusion] Half of the "halt" stimulations came after the REV had ended** (cell 73).
   - 73 stimulations listed as halts begin in a TURN state and are scored as 0 s.
   - Without them, nrD is not significant (p 0.43), and nrV and SMDD end within 5 s less often than control. This supports only a weak conclusion for fig5cg.

7. **[affects a conclusion] Figure 5K readings are narrow** (cell 87, and the claims file).
   - Fits start at REV onset, so the fast rise dominates (tau about 5 s). The paper describes slow ramping or decay during the REV. A fit to the plateau alone was not tried.
   - The growing-exponential variant gives r +0.60, inside tolerance. But tau exceeds the REV duration in every case, so the correlation is largely mechanical.
   - The paper's 167 REVs are not identified; the notebook uses 461.

8. **[affects a conclusion] The claims file misses part of the Figure 6 offset.** `figure_6.ipynb` cell 7 adds +0.5 to the coupled ratios in the plotted histogram too, but not in the KS test. The published integer peaks therefore depend on the offset, and the KS D compares unshifted with shifted data. The notebook (cell 89) mentions only the k = 0 shift.

9. **[does not affect a conclusion] Figure 2J nesting is only partly specific** (cell 35). With time-shifted peaks, the near-integer share is not exceeded for the code projection (p 0.279). KS D is not exceeded for the methods projection (p 0.083).

10. **[does not affect a conclusion] Decoder p-values** (cells 47 to 51). The permutation treats 2,000 fold accuracies from about 100 trials as independent. This follows the paper but makes p ≈ 1e-5 uninformative. Set 0's gain also falls to 0.076, below tolerance, under one seed.

11. **[does not affect a conclusion] Figure 4H rotation search** (cell 64). It gives p < 0.05 in 100% of random pairings, so the paper's test cannot support that part of the claim.

12. **[does not affect a conclusion] Undeclared deviation** (`dunn.headswing_pca`). The code detrends dF/F before computing the projection; the helper projects undetrended data. On synthetic data the difference is a pure linear ramp (r 0.999).

13. **[does not affect a conclusion] Unsourced choices** (cells 57, 79). The decoder's use of the volume before onset does match the code, but no passage is cited. The "recovered" table settings are asserted without showing how they were recovered.

Helper checks that passed on synthetic input: `extrema_phase`, `permutation_p`, `control_durations`, and `knn_cv` (0.694 against 0.691 from scikit-learn). By reading, the model equations and parameters match `figure_6.ipynb`. I did not run the model.

**C. What I could not check**

- **Fit agreement:** whether the notebook's sine fits match the paper's per REV. A table correlating w, phase and amplitude with the deposited fits would show it, along with the spread of fitted w per setting.
- **Figure 4 curation:** whether the deposited curation table holds usable "Bad activity" or "head lift" columns. The paper's filter reduces 25 worms to 15 or 16. Printing that table's columns and non-empty counts would settle it.
- **SMDD with the code's rounding:** needs one extra line in cell 72.
- **Fig5i with standardized PCA loadings:** needs a second loading column in cell 81.
- **Fig2f by mean |r|:** needs the count of classes with `abs_r` > 0.45 in cell 30.
- **Projection scale for Figures 2J and S1D:** the projections table is not deposited, so the units behind the 0.05 prominence cannot be confirmed.
- **Pixel link beyond 4 of 95 recordings:** `pixel_check` on one neuron in each remaining recording would show it.
