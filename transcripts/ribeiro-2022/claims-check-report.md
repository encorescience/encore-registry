**Checker result:** `claims/ribeiro-2022.yaml: 75 claims, 75 quotes, 82 statistical values, 0 problems`. It was 73 claims and 0 problems before my edits.

**What I checked:** I read every claim against the full text. I also checked the criteria that cite code against the paper's Matlab scripts, at the commit the header names. I opened no `.mat` file and no dataset data. No expected value or printed statistic was wrong.

**Changes, by claim**
- **Header:**
  - The scripts do name 5000 permutations; the file said the number was not given.
  - It now says p < 0.05 is recorded where the paper only says "significant" after correction.
  - Detail D credited the Methods with single-trial spectral settings they do not give; the code now settles it.
  - One more odd degrees of freedom, t(71), is listed.
- **`fig2f-cnv-variability-parieto-occipital`:** the panel-letter mismatch is between the Results and the legend. Nothing shows the legend is wrong.
- **`fig3a-cnv-rt-correlation`, `fig11a-adjusted-cnv-rt-more-electrodes`:** the p-values at C5 were recorded as corrected, which the legends do not say. I removed that.
- **`fig5s1-eeg-fit-quality-correlates`:** the code does not run the per-group test at FCz that the criterion cited. The criterion now rests on the text, with the code's choices as variants.
- **`fig7s1-pd-variability-slow-frequency`:**
  - The 0.4394 Hz peak cannot be the mean of two groups, so I restated it.
  - I added the missing correlation with the aperiodic fit and a partial outcome.
- **`fig8-cnv-adjusted-other-channels`:** no channel left for the exponent now counts as partially reproduced, because the paper reports two.
- **`fig12a-cnv-pd-correlation`:** I added that the adjustment is fitted on the matched trials, and that the code's colour scale points to negative correlations.
- **`fig12b-cnv-pd-correlation-window-and-adjustment`:** the directions of the two interactions are now part of the criterion.
- **New claims:** `fig2c-cnv-strongest-at-fcz` and `fig7b-aperiodic-other-channels`. The Results state both findings, but no claim covered them.

**Still open**
- The marked electrodes and the r and p values printed in Figure 7 appear only in the images, which I did not have. The scalp-region readings and the "more than half" limits are the file's own.
- It is unclear whether the stars at C5 and FCz (Figures 3, 11 and 11 supplement 1) refer to corrected p-values.
- The code does not say what the 0.4394 Hz average peak was taken over.
- The Methods and the code differ on which trials went into Figures 9 and 10. Both readings are named, but only the authors can say which was used.

**Ready:** yes, `ready: true` is recorded under `checks`. Nothing was committed or pushed.
