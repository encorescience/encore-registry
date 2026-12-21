I checked `claims/dard-2022.yaml` against the paper and corrected it. The file is ready for an attempt.

**Checker:** before my edits it reported `27 claims, 27 quotes, 7 statistical values, 0 problems`. After them it reports `claims/dard-2022.yaml: 28 claims, 28 quotes, 7 statistical values, 0 problems`.

I also read Supplementary files 1 and 2. They give exactly 62 sessions, 35 mice and 33,412 cells, and their counts per panel agree with the figure legends, with two exceptions noted below.

**Changes, by claim:**
- **Cell selection** (fig1b-sce-fraction-decreases, fig1c-transient-frequency-minimum-p10, fig1s1f-limb-movements-both-sides, fig2a-pmth-switch-at-p9, fig2b-post-movement-activity): the criteria now say cells classified as noise are removed, which the Methods (Cell-type prediction) state.
- **fig1s1e-activity-stable:** the criterion restricted the analysis to "mice with movement-free imaging", which the paper never says. It now uses the 59 sessions from 32 mice in the 1B/1C columns of Supplementary file 1 and reports the count.
- **fig1s1c-theta-peak-p11:** added the Methods' LFP preprocessing (downsampling, band-pass, common reference). The recording channel and the spectral window length are now named as open, with a default and a variant.
- **fig2s1c-rem-and-wake-movements:** the statement includes the smaller response after wake movements, from the Discussion. The criterion only reported it; it is now required for a full result.
- **fig2b-post-movement-activity:**
  - The 3.1 value is renamed a mean decrease, as the paper describes it.
  - The criterion notes that Supplementary file 1 marks 5 P12 mice where the legend says three.
- **fig2c-inhibiting-movements-sigmoid:** the statement said the proportion is "low" before P9; the paper says "stable". Changed to "stable".
- **fig2d-immobility-cells-sigmoid:** the threshold is now "above" the 99th percentile, as the Methods say. The code's "at or above" is a variant.
- **fig4s1-no-axonal-signal-before-p9:** the criterion judged absence with pyAMNESIA segmentation, which the paper did not use for this. It is now judged on the mean images, as the paper shows them, with pyAMNESIA as a variant.
- **fig5c-crosscorrelogram-asymmetry:** the bounds for "symmetric and centred" are now labelled as this file's own choices, since the paper gives none.
- **fig1s1f-limb-movements-both-sides:** the criterion now says the paper does not define the 0 to 10 s window used for the peak.
- **Added fig1s1c-esw-bilateral-synchrony:** the paper reports that early sharp waves (eSWs) stay synchronised between the two hippocampi, with a delay, and no claim covered it.

**Open:**
- The text gives the eSW delay two ways, "12 ms" and "peak at 0.087 s". Both are kept as readings.
- fig2s1b-twitches-complex-no-difference: the paper names no test for this "no difference" claim. The Mann-Whitney test in the criterion is an assumption, and the file says so.
- fig1s1e-activity-stable: the supplementary tables do not show which 31 mice the paper used.
- I did not check the code line references (CICADA and the somatic-inhibition model code) or the model parameters against the repositories.
- The paper's slight increase in LFP power below 20 Hz has no claim, because the paper gives no number or test for it.

I added the checks entry with `ready: true`. Nothing was committed or pushed.
