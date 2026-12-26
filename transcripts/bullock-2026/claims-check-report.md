The claims file is **ready** for an attempt. I corrected it from the paper and the authors' code (commit 5172e0b).

**Checker:** `claims/bullock-2026.yaml: 51 claims, 51 quotes, 50 statistical values, 0 problems`. Before my edits it had 50 claims, 50 quotes and 45 values, also with 0 problems.

## Changes, by claim
- **Sliding-window claims:** the criteria did not say what counts as one observation in the t-test. The Methods imply one mean per trial, but the code uses every time sample, which can change how many channels pass. Both are now readings, defined once in the opening comment. This covers:
  - `fig2b-lfp-positive-only`
  - `fig2c-su-inc-dec-counts`
  - `fig2c-su-stimulus-modulation`
  - `fig2d-lfp-peak-times`, `fig2d-gp-lfp-peaks-later`
  - `fig2e-su-peak-times`, `fig2e-su-peak-no-region-difference`
- **Opening comment, trial selection:** the 10-trial rule for LFP sites was credited to the code alone. The Results state it for both modalities.
- **`figs7-beta-desynchronization`:** the band was a conventional 13 to 30 Hz. It is now 12 to 30 Hz, from the authors' group script.
- **`fig3a-lfp-no-loudness-scaling`:** the criterion missed that the legend says loudness levels were "determined within-participant". This is now quoted, with thirds over pooled runs as a variant. I also added the missing STN soft against middle p-value (0.26).
- **`fig3b-su-no-loudness-scaling`:** I added the four other p-values from the quoted legend.
- **`fig2d-lfp-speech-activation` (new):** the rise of average LFP activity before and through speech is a main finding and had no claim. The paper names no test for it, so the criterion uses the one in the code.

I also recomputed Barnard's test. It gives 0.048 for the unit counts in the code, 0.34 for those in the text, and 0.37 for the LFP counts, as the file says.

## Still open
- **Speech-modulated units:** the text gives 23 of 55, while the code's counts imply 29. Both are kept as readings.
- **Supplement:** it was not supplied, so claims on Supplementary Figs. 1, 2, 4, 5, 7, 9, 10 and 11 rest on the main text and code.
- **No test or measure named in the paper:** outcomes for these six claims will rest on the readings stated in their criteria:
  - `figs7-beta-desynchronization`
  - `fig2d-stimulus-no-lfp-response`
  - `fig2c-su-stimulus-modulation`
  - `fig1f-warping-aligns-intensity`
  - `fig4a-lfp-component-time-course`
  - `fig4-noise-component-stable`
- **Total variance of the noise components:** the paper calls it similar in LFP and units, but gives numbers only in the Fig. 4 pie charts. It has no claim.
