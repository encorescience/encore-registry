## A. Outcomes

The claims file has 25 claims. The notebook tests all 25 and blocks none. My outcomes are 18 reproduced, 5 partially reproduced, 2 not reproduced and 0 blocked.

"Code's gains" means the notebook's main runs (`clean`, `raw`). "Exact gains" means its `exact` variant.

| Claim | Outcome | Reason |
|---|---|---|
| outliers-in-13-of-20-files | not_reproduced | 19 of 20 recordings have a sample above 6 SD under both SD readings, against 13 ± 1.3 (cell 14). File 15, which should be clean, has one at 6.2 SD. Thirteen is reached only with post hoc rules (at least 3 samples, or above 8 SD). |
| fig4-wider-histogram-during-stimulus | reproduced | The SD is larger during the stimulus in 20 of 20 under all four readings, with ratios of 1.08 to 1.49 (cell 16). |
| fig4-gaussian-shape | reproduced | Overlap with the matched Gaussian is at least 0.912 everywhere, against the stated 0.90 assumption (cell 18). The outcome rests on that assumption, which is lenient (B9). |
| mean-response-near-zero | reproduced | The SD ratio is within 10% of 1/√n, and falls at every step, in 20 of 20 (cell 20). The peak reading gives only 4 to 7 of 20 within tolerance. |
| fig5-variance-peak-and-plateau | reproduced | Peak > steady > before in 20 of 20 on both the fitted and empirical curves, raw and clean. Empirical peak/steady is at least 1.97 (cell 22). |
| fig5-variance-undershoot-after-offset | partially_reproduced | On the empirical curve, undershoot and return hold in 12 of 20, which is "most" (cell 24). The 20 of 20 on the fitted curve is imposed by the model. |
| fig5-model-fits-variance | partially_reproduced | Both fits show all the features. The empirical curve shows the peak and plateau in 20 of 20 but the undershoot in only 12, and the criterion needs both in all 20 (cell 26). |
| fig6-energy-noise-falls-with-memory | reproduced | Reading (b) gives 0.428 > 0.221 > 0.117. Reading (a) fails because the Ts/2 decay raises its noise, as the criterion anticipates (cell 29). |
| fig6-likelihood-ratio-flat-baseline | reproduced | Under (b) the relative noise is 0.058, against 0.071 to 0.096 for the energy statistics. It fails under (a), 0.323 against 0.099 to 0.213 (cell 31). |
| fig6b-shapes-after-onset | reproduced | All three parts hold. Ts/32 falls to 0.39 of its early peak, and the maxima come at 18, 68 and 453 ms (cell 33). |
| fig6b-likelihood-ratio-drops-at-offset | reproduced | The likelihood ratio falls to −151 against a baseline of −16. Half-fall times are 7.7 ms, against 10.8, 37.5 and 147 ms for the energies. The slope measure agrees (cell 35). |
| fig7a-model-detector-90-percent | not_reproduced | With the code's gains, PFA is 2.9E-3 (part a) or 3.8E-3 (part b), only 2 to 3 times below the energy detector. That also misses the 1000-fold partial rule. Exact gains give PFA 0 (cell 37), so the outcome depends on the gains (B1). |
| fig7a-energy-detector-90-percent | reproduced | Ts/8 is first, at 0.00752 (a) and 0.00768 (b). The upper limit is 0.0077 (cell 39). |
| fig7-energy-near-optimal-from-one-percent | reproduced | The largest difference is 0.029, against a limit of 0.044. Exact gains give 0.043 (cell 41). |
| fig7-long-memory-lags | reproduced | Ts/2 is below both others at every PFA under 0.2. In part a it joins at 0.197, with a gap of 0.0098 at PFA 0.2. Part b misses narrowly, at 0.237 (cell 43). |
| fig8-outlier-saturates-model-detector | reproduced | The pulse at 77.38 s drives the likelihood ratio to about 16 times its stimulus maximum. The flags stay on for 412 ms (model) and 257 ms (energy). The order also holds at PFA 0.0035 (cell 45). |
| fig9a-energy-better-with-outliers | reproduced | Both energy detectors are above the model from PFA 0.0014 to 0.005 (a) and 0.0016 to 0.0039 (b) (cell 47). |
| energy-detector-less-affected-by-outliers | reproduced | In file 5 the model loses 0.97, against at most 0.58 for the energy detectors. The median reading (b) holds only for the code's gains in part a, and fails in the other three combinations (cell 49). |
| fig9b-model-better-after-removal | reproduced | It holds under reading (b), PFA 0 to 0.015, with margins of at least 0.0118. Over all PFA it fails by at most 0.0003. With exact gains it fails under both ranges (cell 52). |
| fig9b-detection-at-low-false-alarm | reproduced | In part b with Ts/32, PD is 0.928 for the model and 0.1975 for energy, both within tolerance. This is the only passing combination: part a gives 0.157 for energy, and exact gains give a model PD of 0 (cell 54). |
| outlier-removal-restores-roc | partially_reproduced | After removal the model leads in 14 of 19 recordings with outliers, up from 9. Files 1, 10, 13, 17 and 20 fail, and all were required (cell 56). The criterion defines no partial outcome, so that label is my judgment. |
| model-better-in-19-of-20 | partially_reproduced | The best count is 15 of 20 (PFA to 0.015). It is 5 to 9 of 20 over all PFA, against at least 17.1 needed (cell 58). |
| gap-large-only-at-low-false-alarm | reproduced | It holds in 19 of 20 in part b, all but file 1. Part a gives 18 of 20, one short. Exact gains give about 10 of 17 (cell 60). |
| recording-1-mixed-result | partially_reproduced | The curves cross at other PFAs: about 0.035 with Ts/2, 0.68 with 2Ts, and above 0.92 with Ts/16. No main run crosses within 0.45 to 0.55 (cell 62). |
| recording-1-lower-performance | reproduced | Recording 1 is lowest of the 20 for both detectors at both PFAs. At 0.01 the model has 0.029 against a median of 0.972, and energy 0.069 against 0.930 (cell 64). |

## B. Problems

1. **[affects a conclusion]** `_step`, `detector_setup`, cells 9, 37, 52, 54, 58, 60: the choice of Kalman gains decides several claims.
   - M6 asks for filters "with the covariance of the fitted model", which is the exact version. The main runs use the code's approximation, which drops a covariance term.
   - Exact gains reproduce fig7a-model but break both fig9b claims and the gap claim. Neither choice reproduces all of them.
   - I scored every claim on the code's gains. Picking gains claim by claim would be wrong, and the dependence should be stated for each claim.
2. **[affects a conclusion]** Cells 52 and 54: with exact gains, the file 5 model PD is 0 at PFA 1.178E-4 after outlier removal, and this is not explained.
   - On synthetic data from the model, exact gains did slightly better than the code's gains, so the cause is probably in the data (for example pulse flanks left below 6 SD) and not the implementation.
   - Cell 37 lists the false alarm moments for file 15 only.
3. **[affects a conclusion]** Cell 12 contradicts cell 11.
   - The text says the likelihood search "raised the likelihood in all 20 recordings; 5 stopped at the limit". The output says 1 fit failed and 6 stopped at the limit.
   - File 20 had 0 iterations and 0 gain, so its detector runs on first-stage parameters, without the second stage M5 requires.
   - File 20 is one of the failures in the restores and 19-of-20 claims. Fixing it could give at most 16 of 20, so my outcomes would not change, but the counts could.
4. **[does not affect a conclusion]** `fit_model`, cell 11: six fits (files 4, 7, 9, 11, 12, 19) stopped at the 150-iteration cap, which is the author's own and not listed among the choices in the `mua.py` header. Files 9, 11 and 12 fail the all-PFA comparison, so the effect of the cap should have been checked.
5. **[does not affect a conclusion]** `fit_variance`, `fit_filter`, `fit_model`: several choices are the author's own and not stated as assumptions.
   - They include the parameter bounds, the 0 to 60 ms delay grid, the spectral floors and weights, the ±3 search box and the 256-sample segments.
   - R0 sits at its lower bound of 0.05 in the first-stage fit of files 1, 5, 11, 15 and 16. With R0 that small, the fitted undershoot almost vanishes (the highest fitted minimum is 0.998 of baseline), so the 20 of 20 on the fitted curve means little.
6. **[does not affect a conclusion]** `plan`: the exact and code variants leave out files 10 to 12, so their counts are out of 17. This is disclosed. Even if all three passed, the exact count would reach at most 14.
7. **[does not affect a conclusion]** `survey`, `preprocess`: only file 20 is band-pass filtered, on the premise that the other channels were already filtered.
   - `survey` computes the supporting numbers (`below250`, `above3500`), but no cell prints them.
   - Indirect support: the `code` run filters every file and gives nearly the same Ts/8 result for file 15 (0.0075).
8. **[does not affect a conclusion]** `fit_model` against `detector_setup`: parameters are fitted with the exact likelihood and then used with the approximate gains. The mismatch is not stated.
9. **[does not affect a conclusion]** Cell 18: the 90% overlap rule is a weak test. In my synthetic check a Laplace distribution scores 0.86 and a t distribution with 5 degrees of freedom scores 0.91, which passes. File 20 scores 0.912 with an excess kurtosis of 2.4.
10. **[does not affect a conclusion]** Cell 0: the table marks `fig6-energy-noise-falls-with-memory` as resting on an assumption, but that section states none.
11. **[does not affect a conclusion]** Claims file, outliers criterion: a single sample just above 6 SD counts as an outlier. The paper describes "very intense" pulses and does not say it counted this way, which the criterion admits. Files 15, 16, 18 and 19 each qualify on one sample at 6.1 to 6.8 SD. I found no misquotation of the paper.

**What held up**
- `_loglik` matches a brute-force Gaussian likelihood, apart from a constant start-up offset of about 2.5 log units.
- `_bank` matches a naive version to about 1E-5 under both gains.
- `Roc` matches brute force at every PFA.
- The reported numbers derive from the loaded data. I found no leakage beyond what the paper itself allows, and part b excludes the 10 fitted stimuli.
- The archive listing shows all 20 recordings, and their ETags match the MD5s in the notebook.
- The energy memories I checked in the supplement legends match `MEM`.
- The paper states no chance level for a selection, so there was none to compare.

**Blocked claims:** none, so there was nothing to test against the archive.

## C. What I could not check

- **Choices attributed to the authors' code** (gains, registers 60 to Ns + 64, prior, 1.32 weak-response rule, channel list, 5 SD rule). The zip is a dataset file, which I did not download. Printing the relevant MATLAB lines and the channel table would settle this.
- **Why file 20's likelihood search failed.** Printing the optimizer's message, the starting likelihood and the gradient norm would show it, as would a rerun from another start.
- **Why exact gains fail in file 5 at low PFA.** A list of false alarm times, with the voltage around them, would show whether outlier remnants cause it.
- **Whether the channels used in files 1 to 19 were already filtered.** Printing `below250` and `above3500` would show it.
- **Whether the six capped fits had converged.** A run with a higher cap, or the final likelihood change, would show it.
- **Agreement with the supplement's per-file curves.** Its figures are not in the materials as images.
