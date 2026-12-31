**Checker result:** `claims/gaston-2023.yaml: 30 claims, 30 quotes, 14 statistical values, 0 problems`. It also reported 0 problems before my edits, with 29 claims.

**The file is ready for an attempt** (`ready: true`, dated 2026-12-29).

## Changes
- **Opening comment, `ROI` and `RATIO`:** the source is Results paragraph 4, not 3.
- **Opening comment, `D4`:** the edge detector's saturation constant had no value. Brodbeck et al. (2020), which the Methods cite, give C = 30. The code's default, no saturation, is now a variant. That paper also scales by 0.6, which supports reading (b).
- **Opening comment, `MAPTEST`:** the paper does not state its TFCE parameters. I added the Eelbrain 0.34 defaults.
- **`fig3b-effect-size-surprisal-single`:** the formula for d was called a standard choice. It now cites Table 1 of the companion eLife 2022 paper, whose numbers fit it.
- **`fig3-roi-hemispheres-single` and `fig3-roi-hemispheres-continuous`:** I added the printed bound, t ≤ 1.74. The single-word criterion now says the printed p = 0.110 fits the continuous-speech data.
- **`fig3b-ratio-single-words`:** removed "close to zero", which the paper does not say.
- **`fig4-effect-sizes-matched`:** removed "stay large", which the paper does not say of the matched data.
- **`fig5d-dipole-auditory-cortex`:** new claim for a finding stated in the Results that no claim covered.

I spot-checked the code-based details against TRF-Tools, Eelbrain, the OSF tables and eLife 2022, not every one. I did not look at the dataset.

## Still open
- **Syllable test:** the printed 28 degrees of freedom do not fit 18 participants, while p = 0.027 fits 17. The paper counts 453 monosyllabic words and the OSF table 436.
- **Probe accuracy:** the paper does not say how the participant with 13 correct answers enters the mean and SD.
- **Unrecoverable details:** neither the removed ICA components nor the identities of the 18 participants are given.
- **Maps judged by eye:** the peak-location measures for Figures 3A, 5B and 5D are assumptions. The Figure 5D test may be weak, because the component is computed only inside the surprisal region.
- **Figure 3 legend:** "almost all participants" comes with no count, so it has no claim of its own. The effect-size claims cover the same panels.
