The claims file for `bonnevie-2013` is **ready for an attempt** (`ready: true`).

**Checker:** `claims/bonnevie-2013.yaml: 41 claims, 41 quotes, 31 statistical values, 0 problems`. It gave the same line before and after my edits.

I checked all 41 claims against the text and supplement, and opened the PDF pages for Figures 3 to 8 and equations 1 and 2. No expected value, tolerance or recorded statistic was wrong. Every main finding has a claim, and none comes from outside the paper.

**Changes, by claim**
- **`cell-sample`**: marked the best supported reading of the 26 head-direction cells. 24 + 6 + 26 = 56 is close to the 55 cells in the directional tests.
- **`fig1c-ca1-recovery`, `suppfig8-border-cells`**: the file credited the paired test to the Statistics section, which says only "two-tailed". The pairing is now explained by the paper's other tests.
- **`fig2b-grid-criterion-loss`**: noted that 25.2% is 36 of 143 cells.
- **`fig2c-above-chance-until-40`**: the statement now limits "slightly above the 50th percentile" to the final values, as the paper does.
- **`grid-loss-similar-across-layers`**: noted that the printed 142 degrees of freedom do not fit 143 cells in three groups.
- **`dynamic-autocorrelation-pass-rate`**: removed a time window the sentence does not state. The quote now covers both the 10-s and 60-s results.
- **`fig5b-rate-predicts-grid-loss`, `fig5b-rate-predicts-directionality`**: experiments are now the deciding unit, and cells are a reported variant. The figure axis says "per experiment", and the printed p-values fit about 27 units.
- **`suppfig7-grid-loss-by-rate-quartile`**: named the rate window as open, because the Results and the legend differ.
- **`hd-cell-rate-marginal-drop`**: noted that the Fig. 5a panel pools head-direction and border cells.
- **`spatial-modulation-in-lowest-grid-scores`**: extended the quote to the stability result.
- **`theta-frequency-decrease`**: said where the 30 to 160 min window comes from.
- **`fig8b-model-excitatory-drive`**: named a misprint in equation 1 (`si` for `sj`) and stated how the offset in equation 2 is read.
- **Opening comment**: noted the dynamic autocorrelation code the authors thank N. Burgess for; the paper gives no address for it.

**What remains open** (each is named in the file)
- The paper's cell counts disagree: 273 recorded, 173 classified, 126 or 143 grid cells, 222 shuffled.
- The paper does not say how a 30 to 160 min value is formed from blocks, or which baseline is used outside the grid scores.
- Settings for the dynamic maps and the theta spectra are not given.
- The Methods and Results define a theta peak differently; the file follows the Results.
- The model's time constant is only in ref. 31, which was not supplied.
- The rules for "marginally", for the time of the minimum, and for the model's two regimes are the file's own, and it says so.

Nothing was committed or pushed.
