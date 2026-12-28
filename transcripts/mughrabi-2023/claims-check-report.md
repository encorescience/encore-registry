`claims/mughrabi-2023.yaml` is ready for an attempt. I corrected ten points and left three open. The `checks` entry is added with `ready: true`, no claim ids changed, and nothing was committed.

**Checker result:** `28 claims, 28 quotes, 3 statistical values, 1 problems`

The one problem is p = 0.026 in `figs1a-eo-blood-above-pbs`. The value is correct: it is printed only in the Figure S1a image, which I read. The checker searches text only, so it will keep flagging it.

**Changes to the header**
- **Heart rate and breathing code:** the file said the paper's code has no heart rate or breathing comparison, but it does (`compute_physio_mean` in `UTExperiment.m`).
- **Smoothing:** the file treated the Methods' 5 ms filter as the same as the code's 50 samples. They may differ about tenfold, so this is now named as open, and the code's 50 samples are used.
- **Oxidation potential (also `fig4c-eo-similar`):** `main.m` takes it from the recording with the latest peak, not the largest as the file said. The largest stays the main result, following `FCSVCompare.m`, and the latest is a variant.
- **Unpaired t tests:** the Methods say "two-tailed" only for the paired test, so using it for the unpaired tests is now stated as a choice.

**Changes by claim**
- **`figs1bc-ne-transient-not-saline`:** added the injected volume and concentration from the legend.
- **`fig2a-spns-latency`:** "several minutes" now needs 120 s or more; a longest duration of 60 to 120 s counts as partial. The limit is a reading, since the paper gives no number.
- **`fig3c-distal-vagotomy`, `fig3d-proximal-vagotomy`:** the 10 s baseline had no source, so I replaced it with the code's 5 s baseline and rate measure.
- **`fig4de-ranges`:** the pooled conditions are now named, with and without saline. Leaving out the 3 min stimulation of Figure 5 is stated as an assumption.
- **`vns-heart-rate-drop`:** removed an invented 2 SD threshold. Both rates now use the Methods' paired t test.
- **`fig5c-variance-explained`:** squared Spearman's rho can no longer decide the claim, because the Methods use the power model for the regression.

The paper's main findings each have a claim, and none comes from another source.

**Still open**
- **Main figures not seen:** Figures 1 to 5 were not supplied, and the publisher and Europe PMC refused the downloads. The p-values and r² values printed only in Figures 2 to 5 are still not recorded.
- **`fig2c-reserpine-abolishes`:** the paper says the signal is "absent", but its test shows only that it is lower. The number of animals with zero signal is reported to cover this.
- **Heart rate and breathing measure:** `UTExperiment.m` was written for other experiments, and nothing shows the paper used it for these responses.
