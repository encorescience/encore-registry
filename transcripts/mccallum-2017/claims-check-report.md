**Checker:** `claims/mccallum-2017.yaml: 30 claims, 30 quotes, 11 statistical values, 0 problems`

The file is **ready for an attempt** (`ready: true`). I checked it against the full text and supplement text, and checked its UMS2000 statements against the commit it cites. Every main finding in the text has a claim, and none comes from another paper. Nothing was committed.

## Changes
- **Opening comment, sorting:**
  - Named as open which clusters Figure 4 and Tables 1 and 2 rest on. The Methods say spikes were separated by hand in the UMS2000 `splitmerge_tool` GUI, which the file did not mention. The leading reading is the fuzzy c-means clusters.
  - Added the threshold's sign. UMS2000 detects below zero, while the paper takes local maxima.
- **Opening comment, left out:** added two Discussion remarks that have no measure behind them (respiratory rhythm, and thresholds that "stabilized at one month").
- **`fig3-hypoxia-repeatable-days`:** the statement was too strong. It now says "possibility of identifying", as the paper does.
- **`fig4b-crosscorrelation-trend`:**
  - A negative slope no longer counts as reproduced, because either sign would have passed.
  - The zero-lag bin is left out, and the regression is marked as an assumption.
- **`fig2b-impedance-stable`, `fig2c-snr-stable`:** the test is now named as in the Methods. `fig2b-impedance-stable` also gained an outcome for a flat slope with an average outside tolerance.
- **`suppfig5-no-triboelectric-noise`:** each electrode type is judged on the periods when its own leads were moved.
- **`fig1f-vagus-16-weeks`:** noted that the legend mentions a hypoxia trigger on activity it calls spontaneous.
- **`fig5-vagus-gastric-bursts`:** the two trigger pulses now define the period before infusion.
- **`fig6-7-no-inflammation`:** restored "significant" to the statement on OSP expression.

## Still open
- **Figures:** no figure was seen, so the firing rates in the table inside Figure 3d are not recorded as expected values.
- **Sorting:** the paper does not give the spike threshold, filter family or hand-sorting steps. Outcomes for Figures 3 and 4 and Tables 1 and 2 will rest on assumptions.
- **Findings judged by eye:** the limits for `fig3c-two-groups`, `fig4a-pc-stable`, `fig5-vagus-gastric-bursts` and `suppfig5-no-triboelectric-noise` are this file's choices. `fig6-7-no-inflammation` has no outcome rule, because the paper gives none.
