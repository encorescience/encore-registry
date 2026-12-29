The claims file for `omelyusik-2026` is ready for an attempt (`ready: true`). I corrected eight points and left six open.

**Checker**
- **Paper `.txt` alone:** `56 claims, 56 quotes, 51 statistical values, 15 problems`. All 15 are quotes or p-values that appear only in the supplement (`.docx`).
- **With the supplement's text added:** `56 claims, 56 quotes, 51 statistical values, 0 problems`.

I also read supplement Figures S1 and S3 to S18, and the paper's code at the two commits the file names.

**Changes**
- **Opening comment:**
  - It now names the dataset version the paper cites (ds006136 v1.0.0).
  - The paper's cluster-test windows ran to the end of the trial, further than the code's plotted range. The longer range is added as a variant.
  - It now gives the filter order for the beta phase in phase-burst coupling (PBC). It also warns that later toolbox commits redefine PBC, so the pinned commit must be used.
- **`fig5a-dpli-correct`, and `fig5a-dpli-incorrect` which follows it:** the main cluster quantile is now 0.95, to match the legend's p < 0.05. The code's 0.975 is now the variant.
- **`fig5b-pbc-delay-raw`:** I removed a p < 0.001 that belongs to a different test, the trial-balanced ANOVA in Figure S9a.
- **`figs17c-mu7-pbc`:** the source now also names Figure S18, which the quoted sentence cites.
- **`mu7-performance`:** the criterion now says the comparison with the other cohorts is reported but does not decide the outcome.

**Still open**
- The images of main Figures 1 to 5 were not supplied, so any p-value printed only on those panels is not recorded.
- `figs8b-parallel-dynamics` is judged by a measure the paper does not apply to this finding, so its outcome rests on an assumption.
- `figs12-mutual-information`: the estimator cannot be recovered from the paper or the code.
- `figs15c-missouri-mtg-anticorrelation`: the paper contradicts itself on RMTG (r = -0.008 in 8 of 14 channels, against r = -0.04 in 8 of 12). Both are kept as readings.
- `figs5-short-window-correlations`: "not patient-specific" is printed with ps < 0.05, which would usually mean the opposite. That test does not decide the outcome.
- The main findings all have claims. A few secondary results shown only in the supplement (Figures S15a, S15b, and the RMFG panels of S7b and S7c) do not.

Nothing was committed or pushed.
