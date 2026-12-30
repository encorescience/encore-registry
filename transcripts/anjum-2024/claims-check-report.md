**The claims file is ready for an attempt (`ready: true`).** I found no wrong expected value, tolerance or p-value.

**Checker:** `claims/anjum-2024.yaml: 38 claims, 35 quotes, 43 statistical values, 0 problems`. Before my edits it had 37 claims and 34 quotes, also with 0 problems.

I checked the numbers against the text, Table 2 and the supplement. I also read the images of Figures 2 and 3, the Reporting Summary, and the files of the group's 2020 code that the criteria rely on.

**Changes to the header**
- **Validation (V):** the file said only that indices are pooled, but the legend of Supplementary Table 1 says the 100 repeats "were averaged". Both readings are now named. Pooling is marked best supported, because the printed F-statistics and p-values need it.
- **Spectral power (S):** reading S-b now names the right copy of `psd_signal.m`. Three of the five copies in the 2020 code have the normalization commented out.
- **Text read:** it now records that the Reporting Summary was read. It changes no claim.

**Changes by claim**
- `fig2e-spectral-differences`: added "regardless of whether they have PD", which the paper says and the statement left out. The split by PD is shown but does not decide.
- `table2-regression-fit`: the criterion now uses both validation readings.
- `supptable2-shuffled-regression`: new claim. The paper says regressions on shuffled MoCA scores were not significant, and no claim covered it.
- `suppfig1-nih-spectral-power`: removed "only weakly to moderately", which the paper does not say.
- `table2-nih-pd-and-controls`: the criterion now notes that the missing correlations in controls hold for leave-one-out only. Supplementary Table 1 marks the k-fold values as significant.
- `supptable2-shuffled-detection`: added the missing outcome (partially reproduced) for a non-significant median p with a mean outside tolerance.
- `results-truncation-shuffled`: "at chance at every truncation" now reads "not statistically significant", as in the paper.

**Still open**
- This paper's own code is not available. The filter, LPC and spectral estimators, notch width and band step rest on the 2020 code.
- The paper does not say where the data of the 32 out-of-sample participants are. Three claims need them.
- The 100 shuffles and the median rule are the file's choice; the paper reports one shuffle.
- The test behind z = -4.4 is not named, and the degrees of freedom of F(1,91) do not follow from the covariates listed.
- The paper says Pearson correlations gave similar results but prints no numbers, so there is no claim for it.

I did not open the dataset's data, and nothing was committed or pushed.
