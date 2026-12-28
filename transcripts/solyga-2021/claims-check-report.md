**Checker:** `claims/solyga-2021.yaml: 52 claims, 52 quotes, 58 statistical values, 0 problems` (same line before and after my edits).

I read the full text and compared it with every claim. I also checked the criteria's code citations against the scripts and README of the authors' Zenodo code record (same md5 as in the header). I did not open the notebook or any data file.

**Changes, by claim**
- **`fig1j-control-neural`**: there was no outcome for "no effect, but a cell count out of tolerance". That case is now partially reproduced.
- **`fig1s3-hit-rate-laser-offset` and `fig1s3-hit-rate-controls`**: the legend never says the paired panels are the two ramps, nor which experiment panels m and o show. Both are now marked as inferences, with their basis.
- **`fig1s4-reaction-time-laser`**: "paired" was cited to the legend, but it comes from Statistical analysis.
- **`fig1s4-reaction-time-ramps`**: same citation fix. The laser-off choice had no source and the sessions were not named, so the two possible session sets are now readings.
- **`fig2s1-ramp-effect-in-mgb`**: the Results do give a direction for this figure. It is now cited in the source and the criterion.
- **`fig3c-offset-late-decode-better`**: which trials enter the decoder (laser-on trials, tone durations) is now named as open, with readings.
- **`fig4b-onset-offset-aaf-mgb`**: removed "made by eye", which is not in the paper or its code.
- **`fig6b-mgb-duration`**: removed an invented bound (rho below 0.1) for a partial outcome, and added the missing dependency on `fig6e-aaf-duration`.
- **`fig7s2-noise-no-duration-increase`**: added the 500 to 2000 ms interval set as a reading, since the figure's own panels name it.

No statement, quote, statistic or expected value needed correcting. The main findings all have claims, and none comes from another source.

**Still open (recorded under `checks`)**
- The number of onset-offset cells differs between figures, and the paper does not explain why.
- The printed p < 0.0001 for rho = 0.01 does not fit the sample size. It is recorded as printed and not used to judge.
- Figure 8 figure supplement 1a, 1b and 1f (latency and decay comparisons) show only stars, with no result stated in the text, so they have no claim. No PDF was available to read the panels.
- The microphone measurement of the spectral splatter is a stimulus control and has no claim of its own.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.
