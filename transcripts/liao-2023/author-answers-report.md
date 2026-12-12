The reader's answers moved two claims from partially reproduced to reproduced, and the third affected claim stays reproduced. The entry was locked, checked (0 errors) and run from a clean environment; the notebook passed in 697 s. The handover package is in `executed/liao-2023/handover/`. I did not verify my own work, and nothing is committed or pushed.

**Question 1: fig1f-pitch-three-gaussians.** I asked whether the criterion should use the fit in the authors' script `figure_1_FG.m` (cross-entropy between the histogram density and the mixture) in place of least squares.
- **What the answer changed:** the reader amended the claims file. The criterion now uses the script's fit, 3 degree bins from -90 to 90 degrees, the script's 29 rats and samples pooled across them. Least squares is kept as a variant that does not decide. The same script fits Figure 1G, so the reader amended fig1g-yaw-single-gaussian to match: 3 degree bins, mean removed per file, the same fit, with the script's 16 rats as a variant.
- **fig1f-pitch-three-gaussians:** now reproduced, earlier partially reproduced. The thresholds come out at -17.6 and 44.09 degrees with r2 = 0.983, all within tolerance (paper: -16.5, 43.5, 0.983). Under the old least-squares criterion there was no upper threshold.
- **Added variant:** pooling every session file of the 29 rats gives -18.0 and 44.4 degrees, also within tolerance. Averaging per-rat densities at 3 degree bins, or using all 33 rats, falls outside tolerance.
- **fig1g-yaw-single-gaussian:** reproduced, earlier reproduced. The Gaussian SD is 19.68 degrees (paper: 19.7) with r2 = 0.9915 (paper: 0.992). The 16-rat variant and least squares also fall within tolerance.

**Question 2: fig1h-sniff-frequency-by-state.** I asked whether the criterion should use the fit in `figure_1_H.m` and name the Kolmogorov-Smirnov test.
- **What the answer changed:** the criterion now uses the script's fit on 0.25 Hz bins and a per-rat two-sample Kolmogorov-Smirnov test. Least squares, the t-test and the Mann-Whitney test are variants that do not decide.
- **fig1h-sniff-frequency-by-state:** now reproduced, earlier partially reproduced. Foraging is centred at 10.70 Hz (SD 1.54), with a minor component at 5.45 Hz (SD 1.75) and a main-component weight of 0.90. Rearing is centred at 8.09 Hz (SD 1.44). All seven values are within tolerance. Foraging is higher with p < 0.001 in 32 of 33 rats under the Kolmogorov-Smirnov test, and under the other two tests as well. Under least squares the SDs (1.07 and 1.20 Hz) were outside tolerance.

**Files changed:**
- **Notebook:** the criterion text, decision lines and conclusions for the three claims, plus the summary table.
- **`attempts/liao-2023-02.yaml`:** outcomes, measured values and notes for the three claims, each with a "What the answer changed" passage and the earlier outcome. I also edited the description of the authors' code under `inputs`.
- **`entries/liao-2023/README.md`:** the outcome table.

The other 28 claims were not affected and their outcomes are unchanged.
