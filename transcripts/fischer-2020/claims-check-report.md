`claims/fischer-2020.yaml` is ready for an attempt, and I recorded `ready: true` in its `checks` entry. I read the paper's text in full. I also viewed the figures at eLife and read the `MTH3.m` source code, because many criteria use values taken from them. I did not look at the dataset's data.

**Checker result:** `claims/fischer-2020.yaml: 55 claims, 55 quotes, 39 statistical values, 0 problems` (before my edits: 54 claims, 54 quotes, 37 values, 0 problems).

**Changes by claim**
- **`licking-spatially-modulated`**: I dropped the demand that every session exceed 3, because the paper reports only the mean.
- **`inactivation-speed-licks-unchanged`**: the file misread panel H's legend, which refers to panel D, not G. The Wilcoxon test for speed and licks is now marked as an assumption.
- **`inactivation-label-shuffle`**: the criterion now says the direction comes from the panel, since the legend does not give it.
- **`task-engaged-neurons`**: I noted that the Results and Methods word the 25% rule differently. The Methods are followed.
- **`trial-outcome-amplitude`, `trial-outcome-robustness`**: the paper's second definition of a transient (at least 500 ms) is now a named reading.
- **`layers-synchronous-transients`** (and `layers-asynchronous-transients`, which uses it): I added the missing transient definition and stated that all recorded neurons are used.
- **`fig3h-landmark-lower-error`**: the error taken from the averaged correlation maps, as in the Results, is now a named variant.
- **`fig3g-code-sharpens-at-landmark`**: I replaced a limit on where the maximum must fall, which the paper does not give. The landmark is now compared with the early and reward slices, as the Results do.
- **`fig3g-decline-after-landmark`**: this is a new claim for a finding in the Discussion that had none. Its measure is an assumption and says so.
- **`fig4d-all-types-reduced`**: the overall Kruskal-Wallis test and the corrected pairwise tests are now separate entries.
- **`fig4h-decoupled-higher-error`**: I added the legend's t-test to the statistics.
- **`fig5d-black-box-responses`**: the statement now gives the values without "slightly active" and "silent". The 1.5 s window is now a reading of the movement window, not of the response.

**Still open (the paper does not settle these)**
- The normalisation in Figures 4C, 4D and 7H is not stated, so the slopes in `fig7h-axons-steeper-slope` may not match.
- The neuron counts disagree across the text, the panels and the layer split.
- The 0.5% of speed-modulated neurons on short trials does not fit n = 29, and no significance level is given.
- The Figure 6F bars disagree with the legend for long trials (about 7.0 against 5.7 cm).
- Some findings have no measure in the paper: single peaks, even tiling, layer similarity and stable brightness. Their limits are the file's own choices, and each criterion says so.
