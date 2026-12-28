I checked `claims/bressan-2026.yaml` against the paper and made nine changes. The file is ready for an attempt, with the open points listed below.

**Checker:** `claims/bressan-2026.yaml: 22 claims, 22 quotes, 20 statistical values, 0 problems`. Before my changes it was 21 claims and 0 problems.

**Changes, by claim:**
- **Opening comment, tests:** the file said as fact that tests of a model estimate against zero are unadjusted. The Methods name a Tukey adjustment but do not say whether it covers these tests, and an adjustment could push the p = 0.04 results above 0.05. It now lists two readings: unadjusted, and Bonferroni.
- **fig1e-peak-frequency:** the criterion accepted the peak in three of four periods. That threshold is not in the paper and contradicted the statement, so it now requires all four periods in both groups.
- **fig2b-bfi-no-change:** the reported fraction of datasets within ±10% now uses the 20 s moving average from the Figure 2 legend.
- **fig2b-bfi-trends:** the median decides, since it is the centre of the Figure 2B boxplots. The per-group reading now requires the trend in both groups.
- **fig3b-sex-bfi:** tolerance widened from 0.004 to 0.005 (half the last printed digit). At 0.004 it would reject values the paper itself would print as -0.04.
- **fig3d-craniotomy-age-vop:** tolerance widened from 0.0002 to 0.0005, for the same reason.
- **fig2e-control-stim-vop-trend:** removed "returns to Baseline by 30 min" from the statement. The cited sentence does not say it, the criterion never tested it, and the maps claim (fig4d-vop-30min-all-regions) already covers it. The criterion now uses the group mean that the Figure 2E legend names; the median is reported.
- **figs6-vop-stable-during-stim:** the file called it open whether the 14 datasets recorded at 2 Hz during stimulation are included. The Methods say they were interpolated to 10 Hz before analysis, so they are included.
- **figs5-fft-peak (new claim):** the paper's check that a Fourier transform gives the same peak frequency (Results paragraph 3, Supplementary Figure S5; Discussion paragraph 2) had no claim.

**Still open:**
- **No supplement:** it is not in the text. The tests for the stimulation-hour, whisking and isoflurane claims, and the Fourier settings for the new claim, are the file's own choices, so any outcome on them rests on assumptions.
- **Garbled Methods equations:** the readings used (BFI = 1/K², a full treatment-by-timepoint interaction, natural log) fit the numbers in the Results but cannot be confirmed from the text.
- **Copy error in the paper:** the interval printed for the 0.32 stimulation contrast repeats the one before it. The tolerance comes from the percent interval instead.
- **Descriptive claims:** the thresholds in the brain-region map claims and the "gradual increase" in fig5c-variability-control are readings of sentences the paper backs with no test.

Nothing was committed.
