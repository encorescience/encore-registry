The claims file for `polonenko-2025` is **ready for an attempt** (`ready: true`). I corrected a few gaps in the criteria and opening notes, and no statement, quote, source, printed statistic or expected value was wrong.

**Checker, after my edits:** `claims/polonenko-2025.yaml: 28 claims, 28 quotes, 13 statistical values, 0 problems`

I checked it against the full text and the linked code at the pinned commit. No figure images were supplied, so I saw none. I did not open any data.

**Changes by claim**
- **`fig3-clear-abr-all-conditions`**: the paper gives no rule for "clear", so using a 0 dB waveform SNR is now marked as an assumption. I also cited the Discussion passage that supports judging each participant.
- **`fig3-waves-i-and-iii-visible`**: the criterion now mentions the wavelet section of the plotting code. It is meant to show how often early waves appear, but it counts nothing and sets no rule.
- **`fig5a-fast-recording-clean-to-minus3`**: I added a third reading, that "90% of recordings" pools the 75 recordings of the three conditions.
- **`extreme-snrs-amplitude-slope`**: the tolerance goes from 10 to 9.97, which is the 10% the file says it uses.
- **Opening comment**:
  - The code exports both wave V amplitudes for the mixed models.
  - A male participant's slope must include the male change of slope. This affects `fig4b-slope-proportional-to-clean-amplitude` and the Figure 6 variants.
  - The paper's "with increasing SNR" is noted as a slip for decreasing SNR.
  - The Methods also test latency and amplitude themselves against the speech thresholds. The paper prints no values for these, so they stay unclaimed.

**Still open**
- **Wave V amplitudes:** the Methods and the deposited code differ on how wave V is picked and filtered, so it is unclear which gave the printed values. The readings and the code variant stay in the file.
- **Mixed models:** the type of ANOVA, the degrees of freedom method and the random-effect correlation are unknown, because the R script is not in the repository.
- **Figure 6B:** the printed r = 0.13 may be for the intercept, which the code uses, and not the slope, which the text names.
- **Waves I and III:** the paper does not say how it judged them present in a participant, or how it compared wave III across conditions.

Only the claims file was changed, and nothing was committed.
