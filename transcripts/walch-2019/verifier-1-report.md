**Verifier report, round 1: Walch et al. 2019 (doi:10.1093/sleep/zsz180) on PhysioNet sleep-accel 1.0.0**

The claims file has 19 claims. No attempt record was among my materials, so the counts and outcomes below come from the claims file and the three executed notebooks.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| cohort-demographics | reproduced | 31 subjects have motion, heart rate and labels (data_check cell 21). The dataset has no sex or age, so by the criterion the claim is judged on the count alone. |
| table1-psg-summary | partially_reproduced | Under reading (a), 5 of 7 means are within tolerance (cell 23). SOL is 12.98 against 14.97±1.5 and REM is 94.9 against 107.15±10.72. Reading (b) gets 1 of 7. |
| sw-all-features-best | reproduced | The all-features set has the highest mean AUC for 4 of 4 classifiers, by margins of 0.017 to 0.040 (sleep_wake cell 14). The same holds with 20 splits. |
| table2-5-sw-performance | reproduced | 31 of 32 values are within tolerance with 50 splits, and also with 20 (cell 9). The one miss is logistic regression, all features, wake correct at 0.9: 0.638 against 0.556. |
| sw-hr-lowest-motion-range | reproduced | HR-only wake correct at 0.9 runs 0.254 to 0.323 and motion-only 0.481 to 0.549, both inside the widened ranges. HR only is lowest in AUC and in wake correct for every classifier (cell 16). |
| sw-hr-adds-little | not_reproduced | The kNN gain at 0.95 is 0.061, just above 0.06. The kNN change in wake correct at 0.9 is 0.052, above the 0.05 bound, so the partial rule fails too (cell 18). Both misses are within about one standard error (0.005 to 0.007, cell 10), so they are fragile. |
| sw-clock-proxy-gain | partially_reproduced | Random forest gains 0.122, outside 0.126 to 0.154. Neural net gains 0.132, inside. Both are positive (cell 20). The result depends on the assumed 23:00 PSG start (problem 1). |
| sw-auc-nn-best | reproduced | Neural net with all features has AUC 0.872, the highest of the 16 pairs. Logistic regression with all features is 0.852. Both are within tolerance (cell 22). |
| sw-features-matter-more-than-classifier | reproduced | The largest spread across classifiers is 0.053, below the smallest spread across feature sets, 0.130 (cell 24). |
| sw-nn-headline | reproduced | At sleep correct 0.93: accuracy 0.903, wake correct 0.618, kappa 0.469. Kappa at 0.95 is 0.486. All are within tolerance under either kappa reading (cell 26). |
| table6-three-class | partially_reproduced | 6 of 8 values are within tolerance; reproduced needs 7 (three_class cell 7). The two misses are the neural net kappa, 0.220 against 0.277±0.028, and the highest kappa, 0.266 against 0.302±0.03. |
| three-class-hr-improves-nrem-rem | partially_reproduced | Under reading (a) the gains are 0.146, 0.117, 0.147 and 0.128: all positive, 2 in the range 0.135 to 0.275 (cell 12). Readings (b) and (c) do not give all four in range either. |
| three-class-motion-weakest | reproduced | Condition (1) holds: motion-only NREM and REM differ by 0.16 to 0.31, and every set with heart rate by at most 0.002. Condition (2) holds under reading (b) for 4 of 4 classifiers on both grids (cell 14). |
| loo-specificity-falls-with-tpr | blocked (other: not run) | The notebook gives "too large" as the reason. I checked the archive: it holds every file the test needs. The run is 31 neural-net fits, against 1,120 fits the notebooks already ran (800 in 61 min, 320 in 33 min). The claim is testable. |
| bland-altman-wake-error | blocked (other: not run) | Same as above. The run is 4 × 31 three-class neural-net fits, and the archive holds all the data. The claim is testable. |
| mesa-cohort | blocked (data_missing) | I listed the archive's files: it holds only LICENSE.txt plus motion, heart_rate, steps and labels for 31 subjects. MESA data are at NSRR. |
| mesa-sleep-wake | blocked (data_missing) | Testing needs MESA data. No part can be tested from sleep-accel. |
| mesa-clock-proxy-gain | blocked (data_missing) | As above. |
| mesa-three-class | blocked (data_missing) | Every value and comparison needs MESA results. |

No chance level is stated in the paper. For three classes, though, the share of NREM epochs among valid epochs is 17789/25492 = 0.698 (cell 3). The best accuracies of 0.657 to 0.709 are therefore at or below what labelling every epoch NREM would score. The best-accuracy items in table6 carry little information; the kappas carry it, and that is where the claim falls short.

### B. Problems

1. **[affects a conclusion]** `clock_proxy_series` / `load_all(psg_start_hours=(23.0,))` in sleep_wake and three_class cell 2. The dataset has no clock time of day, so every clock-proxy claim rests on an assumed 23:00 PSG start. That hour is plausible given the paper's "lights out at habitual bedtime", but only 23:00 was run. Features for 22:00, 00:00 and 01:00 were built (data_check cell 2) and correlate 0.85 to 0.97 with 23:00 (cell 11), yet no models were trained on them. Two outcomes sit right at their thresholds:
   - sw-clock-proxy-gain: the random forest gain misses tolerance by 0.004.
   - table6-three-class: one more value within tolerance would make it reproduced, and the highest kappa (0.266) is 0.006 below its lower bound.

   The cosine variant was not run either. The claims file lists it as a variant only.
2. **[affects a conclusion]** data_check cell 0 marks loo-specificity-falls-with-tpr and bland-altman-wake-error as "blocked: too large for this run". Nothing supports that: the data are present and the compute is a small fraction of what was already run.
3. **[does not affect a conclusion]** sleep_wake cell 26 compares kappa reading (b), at 0.95, with 0.449. The criterion says reading (b) is the Discussion's 0.455, which Table 5 confirms is its value at 0.95. The measured 0.486 is within tolerance either way.
4. **[does not affect a conclusion]** three_class cell 12 computes reading (c) on the code's grid (0 to 0.95) only. The criterion says the Figure 4 grid. On the paper grid, the cell 14 values give gains of 0.105 to 0.133, so still not all in range.
5. **[does not affect a conclusion]** sleep_wake cell 7: logistic regression gives identical results for motion and for motion+HR, in every metric at every target. A cheap synthetic check shows the likely cause: an L1 penalty at C=0.001 zeroes the small-scale HR feature, and C=0.001 is the chosen C in 180 of the logistic regression fits. This matches the code, but the paper's Table 2 shows the two sets differing (0.819 against 0.83), and the 80 L2 fits are not explained. Problem 5 is the one I could not resolve.
6. **[does not affect a conclusion]** `three_class_search` silently drops any target the wake binary search cannot reach. On a synthetic, perfectly separable input it returns accuracy 0.103 and kappa 0. This matches the code, and real probabilities are continuous, but the notebook never shows how many targets converged per split.
7. **[does not affect a conclusion]** `build_subject` and data_check cell 16: 7 of 31 label files cover less than 7 h (3.5 to 6.3 h), although the paper describes an 8-hour PSG. This drives the low TST and REM in table1. Reading (a) also drops unscored epochs from the sequence, which shortens SOL; counting them as wake gives SOL 19.16 (cell 24). The criterion was followed.
8. **[does not affect a conclusion]** Subject 7749105 keeps only 118 of 960 epochs because motion stops after 67 min (cell 15). It is included, as in the code.

I tested `sleep_metrics`, `three_class`, `smooth_gauss`, `max2epochs`, `window_indices`, `sw_at_tpr` (which matches an empirical quantile threshold exactly), `OvRLogistic` and the float epoch-flooring in `build_subject` on synthetic inputs, and all behaved as described. There is no leakage between training and test sets: feature normalization is per subject, and grid search uses training data only.

### C. What I could not check

- Whether another PSG start hour (22:00, 00:00, 01:00) or the cosine feature changes sw-clock-proxy-gain, table6-three-class or the all-features values of table2-5. Fix: a table of those values from model runs at each hour.
- The two leave-one-out claims. Fix: the LOO runs themselves.
- Why the motion and motion+HR logistic regressions are identical. Fix: per-fit chosen penalty and coefficients.
- How often the three-class wake search failed to converge. Fix: a count of converged targets per split.
- Whether the Python activity-count port matches the MATLAB counts used at publication. The deposit holds no reference counts, so a per-subject comparison against the MATLAB output would be needed.
