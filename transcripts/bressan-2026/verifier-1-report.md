**A. Outcomes** (the claims file has 22 claims; the notebook tests 16 and treats 6 as blocked)

| Claim | My outcome | Reason |
|---|---|---|
| fig1e-peak-frequency | partially_reproduced | All 8 group×period peaks below 1 Hz fall in 0.2–0.4 Hz. Under every reading only 2 or 3 of 8 fall within 0.25±0.025; Control Stim peaks at 0.322 Hz (whole hour) or 0.396 Hz (thirds) (cell 22). |
| fig2d-control-stim-005hz-peak | reproduced (depends on reading) | With Stim taken as thirds, Control Stim has a local maximum at 0.0495 Hz and GENUS has none there and lower magnitude (0.0287 vs 0.0166). With Stim taken as the whole hour, the Control maximum is at 0.0653 Hz, outside the tolerance (cell 25). |
| figs5-fft-peak | not_reproduced | No FFT or Welch reading puts the peak within 0.025 Hz of the CWT peak (0/8 in every case). Peaks sit at 0.10–0.23 Hz or at the edge of the search range (cell 27). |
| fig2b-bfi-no-change | reproduced | Model 1: every EMM has p ≥ 0.09 and every GENUS−Control contrast has p ≥ 0.18, under both Stim readings (cell 29). The "within ±10%" fraction is only reported (1/50 throughout; 34/50 for ≥90% of the time). |
| fig2b-bfi-trends | reproduced | Group medians for Stim are −0.35% (Control) and −1.57% (GENUS); for 0min +1.42% and +2.68%. Pooled medians agree, as do the thirds readings (cell 31). |
| fig3b-sex-bfi | partially_reproduced | Male coefficient −0.045 [−0.078, −0.013], p = 0.009. The notebook's check finds it just outside −0.04±0.005; the thirds reading gives −0.047 (cell 33). |
| fig3c-genus-stim-vs-baseline | partially_reproduced (fragile) | EMM 0.118 [0.001, 0.236], about half of 0.26 and outside the paper's CI. p = 0.048 only under the adopted reading (whole hour, normalization a, age covariate) and the same reading without a covariate. It is p 0.09–0.28 under every other reading, and 0.29 with Bonferroni (cell 35). |
| fig3c-genus-vs-control-stim | reproduced | Contrast 0.27–0.29 under all 12 readings, within 0.32±0.13. Unadjusted p ≤ 1.1e−4; Tukey over six cells ≤ 0.0034 (cell 35). |
| fig3c-drop-stim-to-0min | not_reproduced | GENUS 0min − Stim is −0.009 to −0.062 with p ≥ 0.386 under every reading and adjustment (cell 35). |
| fig3c-genus-30min-vs-baseline | reproduced | EMM 0.158–0.175, inside [0.11, 0.35], unadjusted p 0.004–0.017 under every reading (cell 35). |
| fig3c-genus-vs-control-30min | reproduced | Contrast 0.19–0.21, inside [0.17, 0.40]. p ≤ 0.0055 with Tukey within a timepoint, where the family is two and Tukey equals unadjusted (cell 35). |
| fig2e-control-stim-vop-trend | reproduced | The Control group-mean LFO series over Stim averages −11.1% (normalization a) and −12.0% (normalization b) (cell 40). |
| fig3d-craniotomy-age-vop | blocked: data_missing | The archive holds no craniotomy date (asset metadata has only age in weeks, sex and session dates). Age stands in for it: −0.001, p = 0.051, which is not a test of the claim (cell 46). |
| fig3d-sex-vop-ns | reproduced (fragile) | Main reading: p = 0.064 (coefficient −0.134, i.e. −12.5%, not the paper's −15±1.5%). Under normalization b, p is 0.021–0.036 in every case, and thirds with age gives 0.0495 (cell 35). |
| figs6-vop-stable-during-stim | reproduced | No contrast among the Stim thirds reaches p < 0.05 under any reading: smallest unadjusted p = 0.232, smallest Tukey p = 0.455 (cell 42). |
| figs7-whisking-not-different | blocked: data_missing | Confirmed on the archive: 50 NWB files of about 1.2 MB each, with no video or whisking series. |
| fig4a-bfi-posterior-decrease | blocked: metadata_insufficient | The 73×73 maps have no atlas transform, landmarks, pixel size or window mask (cell 11), so they cannot be split into parcels. |
| fig4d-vop-during-stim-both-groups | blocked: metadata_insufficient | Same as fig4a. |
| fig4d-vop-30min-all-regions | blocked: metadata_insufficient | Same as fig4a. A whole-window variant could have been run (see C). |
| fig5b-24h-vop | partially_reproduced (variant normalization only) | Normalization a: GENUS EMM p = 0.051 (fails); contrast p = 0.026; reading (a) gives 19.1%, which matches. Normalization b: both tests pass (p = 0.021 and 0.023) but no reading gives 21±2.1% (24.6, 26.5, 31.0). The 24 h EMM is not below the 30 min EMM (cell 44). |
| fig5c-variability-control | blocked: data_missing | Confirmed on the archive: no 48–120 h recordings among the 50 assets. |
| figs11-isoflurane | blocked: data_missing | Confirmed on the archive: no isoflurane recording. |

**B. Problems**

1. **[affects a conclusion]** Cells 19–20, `long_rows` and `fit_model(covariate="age_days")`: Model 2's days-after-craniotomy covariate is replaced by `7*age_weeks`. That is coarse; the exact session dates are in the files, which would give exact day differences within each mouse. Within a mouse the substitute moves day for day with days after craniotomy, but between mice it differs by each mouse's age at surgery. The borderline p-values of fig3c-genus-stim-vs-baseline (0.048) and fig3d-sex-vop-ns (0.064; 0.0495 in one reading) both rest on this substitute model.
2. **[affects a conclusion]** Cell 20, the `ADOPT` choice: taking the whole Stim hour is the author's own choice; the paper does not say which 200 s of Stim it used. The notebook does run both readings, but the outcomes of fig3c-genus-stim-vs-baseline (significant only with the whole hour) and fig2d (reproduced only with thirds) flip with it.
3. **[affects a conclusion, magnitude untested]** Cells 9 and 36: 26 Stim series are linear interpolations from 2 Hz (19 Control, 7 GENUS); the paper reports 7+7. Control Stim dVOP averages −0.233 in the interpolated series and −0.056 in the rest. On a synthetic test I ran, linear interpolation from 2 Hz to 10 Hz alone lowers VOP by about 6%, biasing Stim dVOP down for these series. No sensitivity analysis was run (an indicator covariate, or excluding these series). The Control Stim EMM of −0.17 against the paper's implied ≈ −0.06 may come from this. The sign-based outcomes (fig2e, the Stim contrast) probably survive, since the non-interpolated Control mean is still negative.
4. **[does not affect a conclusion]** `vop.linear_interp_fraction` docstring and cell 5: they say interpolation by 5 gives 0.6 zero second differences. On a synthetic series it gives 0.8, since only 1 in 5 second differences is non-zero. The 0.5 threshold still separates the two kinds of series (a raw series gives 0.0).
5. **[does not affect a conclusion]** Cell 29: the paper's "within ±10% for most datasets" holds in 1/50 datasets under the strict reading. The notebook's "≥90% of time" variant (34/50) is its own threshold, though only reported. The criterion decides on the tests.
6. **[does not affect a conclusion]** Cell 27: the FFT "peak" is the argmax of the spectrum and lands on the edge of the search range (0.100 or 0.005 Hz), so it is not a local maximum. The outcome stands either way, since no reading puts any FFT peak near 0.25 Hz in more than 2 of 8 spectra.
7. **[does not affect a conclusion]** Cells 45–46: two blocked claims could be partly tested and were not. For fig3d-craniotomy-age-vop, a within-mouse slope of dVOP on days between sessions, computed from the session dates, needs no craniotomy date. For fig4d-vop-30min-all-regions, a whole-window per-session percent change in the VOA maps at 30 min needs no atlas. Neither meets the criterion, so blocked stands.
8. **[does not affect a conclusion]** Cell 38 still holds the author's "Result:" statements, although conclusion cells were said to be removed. My outcomes were formed from the outputs.
9. **Helper checks (no problems found).** `RandomInterceptLMM` matches the statsmodels REML fit (variances, estimates and SEs to 4 or more digits). Its Satterthwaite df gives the exact 9 and 29 on balanced synthetic designs. `tukey_p` matches the emmeans formula. The EMMs weight sex 0.5/0.5 and hold covariates at their mean, as emmeans does. The CWT gives magnitude 0.03 for a 3% sinusoid. VOP over 200 s and over the hour agree on stationary input (0.0171 vs 0.0173). The dark-frame cleaning is a stated standard choice.
10. **Claims file.** I found no place where it misreads the paper.

**C. What I could not check**

- **Effect of the interpolated Stim series.** Model 2's Stim EMMs and contrasts refit with an interpolation indicator, or without the 26 interpolated Stim series, would have settled point 3. So would the Control Stim spectrum near 0.05 Hz split by interpolation.
- **Exact age covariate.** Model 2 with days computed from session dates (age at first session plus elapsed days) instead of `7*weeks`.
- **Frequency grid.** I had no MATLAB to compare the `cwt` frequency grid. The 0.280 Hz grid point sits just outside 0.25±0.025, so a different grid offset could move individual peaks in fig1e. Printing the group-mean spectra values at 0.24–0.30 Hz would let a reader judge this. The Control Stim peaks are far outside the tolerance whatever the grid, so fig1e's outcome does not depend on it.
- **Maps.** A per-session whole-window VOA percent-change table by group and timepoint, as a partial look at the fig4 claims.
- **Exact sex coefficient.** The Model 1 male coefficient printed to more than 3 decimals, to confirm it is outside −0.04±0.005 (it prints as −0.045, flagged False).
