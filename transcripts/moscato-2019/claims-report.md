I've written `claims/moscato-2019.yaml` with 22 claims, and the quote checker passes on it (22 quotes, 26 statistical values, 0 problems). Nothing is committed.

**Text read.** The version of record from Europe PMC (PMC6414422, open-access XML flattened to text), with the Methods, Results and all figure legends. The only supplementary item is Figure S1 (ChR2 expression); its legend is in the text, its image was not supplied, and no result depends on it. There was no PDF. The paper links no code and says its data are "available on request".

**Claims.** All 22 have quotes and criteria, 14 carry statistics, and none is `inferred`. They cover:
- spontaneous firing rate
- the split into burst-first and pause-first units
- burst and pause latencies, and the delayed pause after a burst
- the pause-then-burst rebound
- the blocker effects on bursts, pauses and oscillation frequency
- the optogenetic effects on the pause and on oscillation frequency
- the two oscillation clusters, and how burst-first and pause-first units differ within them
- the lack of correlation between oscillations and spontaneous firing
- the changes after theta stimulation in bursts and pauses, the stability controls and the time course
- the linear and Lorentzian fits of change against oscillation frequency
- the optogenetics points falling outside the control fits (Fig. 7)
- the slice check in Figure S1

The dataset's description says it holds only the optogenetics recordings, so most claims probably can't be tested on it. They are kept because the protocol asks for all the main findings.

**Details left open, with the readings named:**
- **Pre-stimulus window for the 2 SD detection threshold:** about 1 s (as plotted in Fig. 1C), or the whole 2 s interval between puffs.
- **Peak amplitude:** the highest bin minus basal rate, or the highest bin alone.
- **Pause depth:** basal rate minus the lowest bin, or the mean drop below basal across the pause bins.
- **Latency and duration:** to the first bin over threshold, with the latency to the peak bin as a variant.
- **Periods compared for blockers and optogenetics:** the whole blocks, or 15 min windows (as the paper uses for theta stimulation).
- **SD used for the theta-stimulation change threshold:** across 1-min PSTHs, or across single trials.
- **Autocorrelation:** which part of the PSTH, 5 or 15 ms bins, and frequency as the inverse lag of the first side peak with magnitude as its height.
- **k-means settings:** none given; standard settings are used and marked as a standard choice.
- **Points the Lorentzian is fitted to:** the low-frequency units only, or those plus the high-frequency mean points. The control n = 20 in Fig. 7 supports the second.
- **What the fit's F-test compares:** against a constant, or against the linear fit.
- **Rules fixed by me, recorded as deviations:** the stability-control windows, the test for "returned to baseline within 30 min", and the Figure S1 rate comparison.

**Missing from the paper:**
- **The Lorentzian equation** is lost in the extracted text; only its parameter names (y0, A, w, fc) survive. I used OriginPro's Lorentz form, which those names match. Any parameterization of the same curve gives the same fit, so this shouldn't change outcomes.
- **The fit width w** is never printed, so the control curves can't be rebuilt from the paper. The Fig. 7 claim needs the control units' data.
- **The SD threshold for the optogenetics claims** comes from the stability controls, which the dataset is not described as holding. Without them those claims can be at most partially reproduced, measured against the control changes the paper reports.
- **Inconsistencies kept as printed:**
  - the pause-first count is 25 in one place and 24 in another;
  - the low-frequency pause-first count is 19 in one place and 17 in another;
  - the Fig. 2C fit is R² = 0.89, p < 0.001 in the text but 0.87, p = 0.001 in the legend;
  - one linear fit is printed as R² = −0.07, which can't be a squared correlation, so it is not matched;
  - Fig. 7 has two p-values (0.03 and 0.0028) whose comparison is unclear, so both are recorded.
