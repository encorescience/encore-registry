## A. Outcomes per claim

The claims file has 28 claims. I counted outcomes from the notebooks' outputs, not from their summary tables: 13 reproduced, 6 partially reproduced, 1 not reproduced, 8 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| session-table-link | reproduced | nb1 cell 9: all 62 sessions and 35 subjects found, all ages agree, 62 of 62 cell counts exact, 33,412 in total. I checked the helper's copy of Supplementary files 1 and 2 against the .docx files, row by row: the flags match. |
| fig1b-sce-fraction-decreases | reproduced | nb1 cell 12: P5 55.0, P6 54.8, P12 33.5, r² 0.786, p 1.5e-11, 32 pups. Same result under all five seeds and with 100 surrogates. |
| fig1c-transient-frequency-minimum-p10 | reproduced | nb1 cell 14: r² 0.295 (reading a) and 0.302 (reading b). The fitted local minimum is at P10.29 (a) and P10.24 (b). |
| fig1s1a-cell-count-no-age-effect | reproduced | nb1 cell 16: KW = 11.45, p = 0.120, 8 groups. |
| fig1s1e-activity-stable | partially_reproduced | nb1 cell 18: the median of last minus first quarter is 0.069 (or 0.066), outside 0.072–0.088. It is within 0.08 of zero, which the criterion counts as partial. 32 mice, not 31. |
| fig1s1b-active-sleep-74 | reproduced | nb1 cell 20: 78.4% and 73.4% of scored time, mean 75.9%, within 74 ± 6. These are the two 1S 1B sessions; only 2 files in the archive hold a hypnogram. |
| fig1s1c-esw-not-changed-by-window | blocked (data_missing) | The archive's API lists 62 assets, all ophys NWB (variableMeasured: PlaneSegmentation, BehavioralEpochs). It has no electrophysiology. |
| fig1s1c-theta-peak-p11 | blocked (data_missing) | Same reason. |
| fig1s1c-esw-bilateral-synchrony | blocked (data_missing) | Same reason. |
| fig1s1f-limb-movements-both-sides | partially_reproduced | nb1 cell 25, with left limbs taken as ipsilateral: ipsi peak 3.08 is outside 3.6 ± 0.36; contra 2.89 is inside; contra is the smaller, so the ordering holds. With right limbs as ipsilateral the ordering fails. Chance level is 1.63–1.69 (median) or 1.82–1.89 (95th percentile) against the paper's 3.4, so neither reading comes close. |
| fig2a-pmth-switch-at-p9 | reproduced | nb1 cell 28: under readings a and b, P5–8 cross above the 95th line and P10–12 dip below the 5th line within 0–2 s, for all seeds. The test does not discriminate, though (problem 4). |
| fig2s1a-dff-pmth-switch | partially_reproduced | nb2 cell 6: the increase at P5–8 is clear. The decrease after P9 is not shown: over 0–2 s, P10, P12 and pooled P10–12 have means above the surrogate median and above their own pre-onset medians. The letter of the criterion ("any bin crosses") is met in both directions in 7 of 8 groups. |
| fig2s1b-twitches-complex-no-difference | not_reproduced | nb1 cell 38: after Bonferroni, 2 of 8 age groups differ (reading a) and 3 of 8 (reading b). The test is the claims file's assumption, since the paper names none. |
| fig2s1c-rem-and-wake-movements | reproduced | nb2 cell 8: both REM and wake movements cross the 95th line, and both are above the surrogate median in DF/F. The wake peak (3.42) is below the REM peak (6.25). |
| fig2b-post-movement-activity | reproduced | nb1 cell 31, reading b: all seven medians are within tolerance (73.5, 63.7, 61.8, 55.8 / 35.4, 36.1, 38.4), the 50% split holds and ANOVA p = 4.5e-180. Three expected values fall outside, but the criterion does not require them: F = 130 against 107.7 ± 10.8, the P9→P10 change of −16.8 against −13.5, and a mean decrease of 5.33 against 3.1. |
| fig2c-inhibiting-movements-sigmoid | partially_reproduced | nb1 cell 33, reading b with the free sigmoid: V50 9.026 and r² 0.819 are within tolerance. The P7 (11.6), P10 (61.7) and P12 (53.3) medians are outside. All P5–8 medians are below all P10–12 medians. |
| fig2d-immobility-cells-sigmoid | partially_reproduced | nb1 cell 36, with the criterion's strict ">": V50 8.593 is inside tolerance, r² 0.289 is outside. The code's "≥" variant gives V50 9.022 and r² 0.54, an exact match to the paper. That points to the paper having used "≥", so the claims file's choice of the Methods wording here looks like a misreading (problem 2). |
| fig3a-p5-8-both-types-activated | reproduced | nb1 cell 41: pyramidal baseline 0.52 and peak 2.10; interneuron baseline 2.22 and peak 7.89. Both types cross the 95th line; 17 mice, 33 sessions. |
| fig3b-p10-12-pyramidal-inhibited-interneurons-activated | reproduced | nb1 cell 42: pyramidal baseline 1.31 and trough 0.43, below the 5th line; interneuron baseline 3.92 and peak 10.83, above the 95th line; 7 mice, 9 sessions. |
| fig3s1e-labeled-and-inferred-interneurons | reproduced | nb2 cell 10: both groups are above the surrogate median; 24 sessions, 15 mice. |
| fig3s3-no-switch-in-extrahippocampal-inputs | blocked (data_missing) | The archive has no histology. |
| fig4b-syt2-rise-after-p9 | blocked (data_missing) | The archive has no histology. |
| fig4s1-no-axonal-signal-before-p9 | blocked (data_missing) | The only axon-GCaMP6s files are the 3 P9–10 sessions, so the P6 field of panel B is absent. Nobody checked whether the "+image" files of the GAD1-Cre tdTomato P5–8 sessions hold red-channel images (panel A); if they do, part of this claim could be tested. |
| fig4d-gabaergic-axons-active-after-movement | reproduced | nb2 cell 12: pooled minimum over 0–2 s is 0.235, above the surrogate median of 0.110, for all seeds. It assumes the ROIs are the pyAMNESIA branches; their counts (34, 36, 34) match N_Cells. |
| fig5c-crosscorrelogram-asymmetry | partially_reproduced | nb1 cell 45: P9–12 shows the drop (A_2s −0.323, minimum −0.239). For P5–8, A_2s of 0.137 is less than half of P9–12's. The P5–8 peak at 0.167 s fails the file's bound of one frame (0.118 s), but the lag axis is shifted (problem 1); corrected, the peak is about 0.11 s and would pass. |
| fig5s1a-movement-durations-lognormal | reproduced | nb1 cell 47, reading a: μ −0.372 and σ 0.636 at P5–8; μ −0.047 and σ 0.857 at P9–12. All four are within tolerance. |
| fig5b-model-strong-inhibition-undershoot | blocked (other) | The LIF C++ extension was not built because it needs libconfig++. The rate-model half passes (nb2 cell 15): with strong J_EI the peak is 2.34 against 3.82 with weak, and activity undershoots its baseline (0.89 < 1.49). |
| fig5c-model-correlogram-undershoot | blocked (other) | The LIF model was not run. The rate-model half passes (nb2 cell 16): the strong-J_EI minimum over (0, 5] s is −0.014 to −0.032; the weak-J_EI one stays above zero. |

## B. Problems

1. **[affects a conclusion]** `dard.crosscorr_session`, nb1 cell 45 (fig5c). The lag axis is shifted. It is built as `linspace(-w/fs, w/fs, 2w)`, which has no zero point and puts true zero lag at +½ step.
   - My synthetic test: a true lag of 0 peaks at +0.059 s, and a true lag of 0.118 s peaks at 0.177 s (8.5 Hz).
   - The same `linspace` is in the paper's code (`correlations_exp.py` lines 156–159, which I checked), so the notebook copied it faithfully.
   - The notebook's own check in cell 44 showed the error (true 0.94 s gave 1.01 s), but it was not discussed.
   - Consequences: the P5–8 "centred" test fails only because of this shift, and A_T at P5–8 is biased positive.
2. **[affects a conclusion]** `dard.immobility_cells`, nb1 cell 36 (fig2d). Neither comparison is clean:
   - With ">", a cell whose onsets all fall in rest frames can never be flagged, because its 99th-percentile threshold equals its total onset count (synthetic test).
   - With "≥", every cell with no onsets is flagged (threshold 0, count 0). That is 1,977 cells here.
   - Neither variant was reported with silent cells excluded. The outcome turns on which comparison is used.
3. **[affects a conclusion]** nb2 cells 3 and 6 (fig2s1a). `above_median` only tests whether any bin crosses the surrogate median, and that is true in both directions for almost every group. The notebook printed no direction-specific test (for example, the 0–2 s mean against the pre-onset baseline). By the means it did print, P10 and P12 rise after movement.
4. **[affects a conclusion]** nb1 cell 28 (fig2a) has the same both-directions problem:
   - P10–12 also cross the 95th line at the onset bin (maxima at 0.01–0.24 s).
   - P6–8 also dip below the 5th line.
   - Over 0–2 s, the P10 mean (1.30) is above the surrogate median (1.23).
   
   The letter of the criterion is met, but the test is weak evidence for the switch.
5. **[affects a conclusion]** `load_session` DF/F, which feeds fig2s1a, fig2s1c, fig3s1e and fig4d. Per-cell median F is as low as 0.027 and DF/F reaches 4,775 (nb2 cell 2). The summed DF/F per bin can therefore be dominated by a few cells, and no robustness check was run.
6. **[does not affect a conclusion]** Movement definition, all PMTH and ratio cells. Movements are all labels except the sleep labels, including startles and "X"-prefixed labels, with `twitches_blumberg` excluded; this matches `nwb_utils.load_all_periods`, which I checked. Counts per age still differ from the paper: P5 1,163 against 1,519 and P7 1,900 against 2,067, while P9 matches exactly (1,272). The difference is unexplained.
7. **[does not affect a conclusion]** nb1 cell 38 (fig2s1b). The criterion's variant (twitch-only against complex-only PMTHs) was not run. The mapping of labels to twitches and complex movements is the author's reading of the label names; it is stated in the helper's docstring.
8. **[does not affect a conclusion]** nb1 cell 31. The Bonferroni post hoc uses separate two-sample t-tests × 28, not the pooled-variance test Prism uses after ANOVA. It is only reported.
9. **[does not affect a conclusion]** nb1 cells 23–25 (fig1s1f). The paper does not say which side the window was on, so running both limb assignments is reasonable. The chance level is about half the paper's under both readings.
10. **[does not affect a conclusion]** nb1 cell 20 (fig1s1b). Scored hypnogram time (about 1,966 s) is longer than the imaging span (about 1,563 s). Whether the state epochs overlap was not checked.
11. **[does not affect a conclusion]** `dard.sce_fraction`. A transient that spans two SCE peaks is counted twice; the count is capped only at the cell's total number of transients (synthetic test).
12. **[does not affect a conclusion]** Helper comment on `SUPP2_COLUMNS`. It says the header has two "2S 1A,B" columns; the .docx has one. The helper duplicates it, and all flags match.
13. **[does not affect a conclusion]** fig5b and fig5c-model. The block is environmental: libconfig++ is available from apt or conda, so the LIF half could be run.

## C. What I could not check, and the output that would settle it

- **DF/F series in the files (reading a of the DF/F claims):** a listing of the keys under `fluorescence_all_cells` for one file.
- **Red-channel images (fig4s1, panel A):** the image objects in the "+image" files of the GAD1-Cre P5–8 sessions.
- **fig1s1b denominator:** for each hypnogram, the duration of the union of epochs against the sum, and the hypnogram's start and end against the imaging span.
- **Movement counts (problem 6):** counts per age and label before any movement is dropped, to compare with the paper's 1,519 / 766 / …
- **fig2d:** fractions and sigmoid fits with silent cells excluded, under both ">" and "≥".
- **fig5c:** the P5–8 peak lag and A_T with the lag axis corrected to zero-centred frame lags.
- **DF/F claims:** results with low-median-F cells excluded, or with per-cell z-scored traces.
- **CICADA details (per-cell SCE fraction, chance lines):** I could not compare these against the CICADA source; per-function references to the CICADA commit would settle them.
