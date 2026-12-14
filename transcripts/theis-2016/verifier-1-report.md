**A. Outcomes** (24 claims, as listed in `theis-2016.yaml`)

| Claim | My outcome | Reason |
|---|---|---|
| table1-datasets | not_reproduced | Main cell 9: the deposit holds 60 traces from 50 cells (63,322 spikes), against 90 from 73. That fits the descriptor, which says the deposit is a training subset. Rates match on ds1, 3 and 4 but not on ds2 (1.82/1.79 vs 2.47) or ds5 (5.79 vs 4.87). The criterion allows "partial" only when every present dataset matches in rate. The mismatch may come from the subset, not the paper. |
| fig2a-stm-best-correlation | blocked (other) | None of the six competitors was run. Open detail 1 offers reading (a), public implementations (e.g. a successor of PP13, or a fast-oopsi port), and reading (b), VP10/VP09/OD13 from their public Matlab code. Neither was attempted, so this is not a data block. |
| fig2b-stm-best-information-gain | blocked (other) | Same as fig2a. |
| stm-correlation-improvement | blocked (other) | Needs SI08 and PP13. SI08 (an SVM, per the Methods) and a PP13 successor could have been built. |
| stm-information-improvement | blocked (other) | Same as above. |
| figs1-auc-similar | blocked (other) | Same as above. `S.auc` is ready and checked. |
| figs1-stm-svm-auc | blocked (other) | Needs SI08 and an SVM on the STM features; neither was attempted. |
| fig3-correlation-decays-with-bin-width | partially_reproduced | Main cells 13 and 18: for the STM, mean correlation rises with bin width on all four datasets (Spearman rho +1.00; e.g. ds1 0.298 at 10 ms → 0.803 at 500 ms). LNP, ML-NN and the raw trace behave the same way. Only one of the seven Table 2 algorithms was run, so the scope is partial. |
| fig3-stm-best-fine-bins | blocked (other) | Needs PP13 and SI08. The STM's ds1 curve crosses 0.4 between 20 and 30 ms (0.393 at 20 ms, 0.455 at 30 ms), not at ~17 ms. That STM is under-converged (see B3). |
| fig3-vp10-fine-bins | blocked (other) | VP10 and YF06 were not run. |
| fig4-nn-marginal-gain | reproduced | Main cell 17: reading (b) holds for both network sizes, both measures and all four datasets (NN−STM correlation between −0.002 and +0.013; 2 SEM between 0.026 and 0.042). Reading (a) fails for both sizes: p = 0.047 and 0.012 for the (10, 5) network; p = 0.034, 0.016 and 0.0034 for (5, 3). On ds4 the result holds under all five seeds (checks notebook, cell 6). |
| fig4-stm-better-than-lnp | partially_reproduced | Main cell 15: the STM mean is above the LNP mean everywhere. p < 0.05 on ds1–3 for both measures, but on ds4 p = 0.078 for correlation and 0.5 for information gain (gain difference +0.037, 2 SEM 0.224). Across seeds on ds4, the correlation p ranges from 0.031 to 0.078 (2 of 5 seeds significant); the information-gain p is never significant. ds4 has only n = 6 here (paper: 9). |
| stm-insensitive-k-m | blocked (other) | Run on ds4 only (checks notebook, cell 8), where both readings fail: the range of the 16 means is 0.0185 against 2 SEM of 0.0119, and the smallest p is 0.0156 at (2, 2), the floor for n = 6. The criterion is met if any one dataset passes, so ds4 alone cannot decide it. Datasets 1–3 were not run. |
| fig5a-training-set-saturation | blocked (too_large, overstated) | Main cell 20 estimates 22.9 h. ds3 (75 min) and ds4 (10 min) were affordable. Sizes above 10 cells, which the readings never use, make up most of the ds2 cost. The deposited subset caps training sets at 10 (ds1), 7 (ds3) and 5 (ds4) cells. |
| fig5b-training-spikes-saturation | blocked (too_large) | Not run. In the deposit, training sets exceed 10,000 spikes only on ds1–3, and only slightly (totals 13.7k, 15.9k and 16.4k), so this was testable at best in part. |
| fig5cd-firing-rate-independence | blocked (other) | Compares the STM with the competitors, which were not run. |
| fig6-generalization | blocked (other) | Comparative, and the competitors were not run. The STM cross-dataset runs alone were feasible but cannot decide the claim. |
| fig7de-awake-generalization | blocked (other) | Same as fig6. |
| fig7f-motion-no-impairment | blocked (data_missing) | Confirmed on the archive. The `cai-3/` listing holds only `live/data.zip` (MD5 502dfa93…, matching), `checksums.md5`, `filelist.txt` and the description in docx and pdf. The zip holds `.mat`/`.pck` files whose described fields are calcium, spikes, spike_times, fps and cell_num. There is no ball velocity. |
| figs6-svoboda-on-par | blocked (other) | Data elsewhere (cai-1, never loaded or pinned), and VP10 was not run. |
| discussion-correlation-ceiling | blocked (other) | Depends on fig2a. One part is testable: the best of the seven is at least the STM, whose dataset means are 0.499, 0.439, 0.428 and 0.452. All are at least 0.36, so the lower bound holds on every dataset. The upper bound (0.66) needs the competitors. |
| fig8b-simulated-performance | blocked (other) | Simulated data and competitors; neither was attempted. |
| fig8c-simulation-not-predictive | blocked (other) | Depends on fig8b and fig2a. |
| supervised-among-best | blocked (other) | Depends on fig2a and fig2b. |

**B. Problems**

1. [affects a conclusion] Header cell 0 and the claim table: 17 of the 24 claims are marked blocked for "competitors not runnable" (this includes the dependent claims). That was never attempted. The claims file's open detail 1 explicitly allows two routes:
   - (a) public implementations: a PP13 successor via CaImAn/OASIS, a Python port of fast-oopsi, or SI08 and YF06 rebuilt from the Methods;
   - (b) VP10, VP09 and OD13 from their public Matlab code, e.g. under Octave.

   The notebook shows no install attempt and no failure. As a result, the paper's central claims (fig2a and fig2b, the improvements, AUC, fig3 lead and VP10, fig5cd, fig6, fig7de, the ceiling, supervised-among-best) are undecided by choice, not by data.
2. [affects a conclusion] Main cell 20 and checks-notebook cell 8, compute estimates:
   - The K, M estimate (263 min) assumes 200 iterations, but the grid runs at ITER_KM = 100, so the real cost is about half. Dataset 3 alone was clearly affordable, and that claim only needs one dataset to pass.
   - The fig5a estimate counts training sizes up to n−1, but the readings need only sizes up to 10, and the ds3 and ds4 runs were cheap.

   These claims are blocked by choice.
3. [does not affect a conclusion] `spikeinf.train_predict` via main cell 11: the STM stops at 200 L-BFGS iterations (c2s allows up to 3000). In the checks notebook (cell 4), a ds1 fold rises from 0.578 at 200 iterations to 0.597 at 600, so every absolute STM value is biased low (fig3 curves, the ceiling values, the fig3 bin-width crossing). The ML-NN gets only 100 iterations, but in the same check it gains less from more iterations than the STM does (+0.006 vs +0.019), so the fig4 conclusions are not overturned.
4. [does not affect a conclusion] fig4-nn reading (b), main cell 17: the Loftus–Masson SEM is pooled over STM, NN and LNP. That matches Figure 4's bars (legend: STM, NN, LNP), but the large STM–LNP interaction inflates the error bar. With STM and NN alone, 2 SEM is about √2·sd(diff)/√n, and case-level results like p = 0.0034 (nn5 information gain, ds1) suggest reading (b) could fail there. The outcome depends on this figure-consistent choice.
5. [does not affect a conclusion] Checks-notebook cell 8, reading (b): each test's direction is picked from the sign of the mean difference, and the 15 tests are uncorrected. The one "significant" pair (p = 0.0156) is the n = 6 floor.
6. [does not affect a conclusion] Main cell 3: in the lag check, the peak sits at −40 ms on ds2 and ds4 (calcium increments lead spikes), and is scattered from −80 to +360 ms on ds3. This was printed but never discussed. The centred 1 s window makes it harmless for the STM.
7. [does not affect a conclusion] ds4 spike_times include spikes outside the trace (41 in total). Binned counts are used and both are reported, as the criterion asks.
8. [does not affect a conclusion] Main cell 11: the LNP time ("1031 s") is cumulative because `t` is not reset. Cosmetic.

On the helpers, I checked against c2s at 9f12398 and on synthetic data:
- STM, LNP and ML-NN analytic gradients match finite differences (max error 5e-7).
- `auc` equals sklearn's AUC with spikes expanded n times.
- `downsample` and the Loftus–Masson SEM are correct.
- `information_gain` reproduces c2s `evaluate`, including the bits/s conversion and the pooled baseline. It is about 0 for a shuffled predictor and positive for the true rate.
- Window 101, centre 50, Poisson/exponential STM, geometric averaging, 1000 spikes/s cap and mean padding all match c2s.
- PCA is fit on training folds only. Leave-one-cell-out uses cell_num on ds3 and ds5. The 1,770-pair duplicate scan found no leakage.

I found no misreading of the paper in the claims file. The Figure 4 legend confirms the STM-vs-LNP Wilcoxon test and the three models shown.

**C. What I could not check**

- **Per-trace values:** per-trace correlation and information gain for STM, NN and LNP are not printed. With them I could recompute reading (b) using a two-condition (STM, NN) Loftus–Masson SEM, and the Wilcoxon tests.
- **Convergence:** it was checked on only one fold per dataset. Rerunning a whole dataset (e.g. ds3) at c2s's 3000-iteration budget would show whether the fig4 and fig3 conclusions hold for a converged STM.
- **`.pck` files:** they were never opened. A key listing of `data.5.train.preprocessed.pck` would confirm the archive has no velocity or extra field; the descriptor says the fields are the same.
- **Competitor implementations:** there is no record of any attempt to install or run them. Printed attempts (pip, Octave) or their failures would turn the 17 "blocked (other)" outcomes into a justified block or a test.
- **Figure-only values:** the paper's bar heights and significance markers for Figures 2–8 were not available to me, so no comparison with figure-only values was possible.
