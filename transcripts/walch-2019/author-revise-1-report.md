I ran all five notebooks again, but not with `python tools/entry.py all`, so there is no clean-run stamp. One claim changed outcome: `loo-specificity-falls-with-tpr` went from blocked to reproduced (resting on the 23:00 assumption). All other outcomes are unchanged. `entry.py check` reports 0 errors, the handover package is rebuilt, and round 1 is recorded under `verifications`.

**Why `entry.py all` was not used.** The full entry takes about 4 hours on this runner (sleep_wake 101 min, three_class 56, clock_variants 40, leave_one_out 28, data_check 4.5). That is past the 2-hour limit on a single command, and background processes are killed when a command ends. So I ran each notebook on its own with the same `nbconvert` call `entry.py` uses, in the entry's locked environment. The workflow's run will be the clean one. sleep_wake and three_class are over the 60-minute notebook guideline here, and sleep_wake is over the 80-minute limit the checks allow. If the pull request's runner is as slow as this one, that check will fail.

**What I added or fixed for each verifier point:**
1. **PSG start hour (problem 1).** New `clock_variants.ipynb` refits the all-features models at 22:00, 00:00 and 01:00, paired with 23:00 on the first 6 splits. Two outcomes depend on the hour:
   - `sw-clock-proxy-gain` would become reproduced at 00:00 (random forest about 0.132, neural net about 0.126).
   - `table6-three-class` would become reproduced at 22:00 (neural net kappa about 0.254, highest kappa about 0.315).
   - Under 01:00, `sw-auc-nn-best` would become partial.

   These are estimates from 6 paired splits, not full runs. I kept every outcome under the 23:00 assumption, marked assumed, and wrote the dependence into the notes and findings 1 and 8. The cosine variant was not run.
2. **Leave-one-out (problem 2).** New `leave_one_out.ipynb`: the median per-subject wake correct falls at each step (0.889, 0.819, 0.716, 0.660). `bland-altman-wake-error` stays blocked as `too_large`. The notebook times one three-class fit at 106 s, which puts the 124 fits at about 55 minutes on four processes, and more when four run at once. It did not fit in this run. I recorded the verifier's disagreement.
3. **Kappa reading (b)** is now compared with 0.455 (measured 0.484, within tolerance).
4. **Reading (c)** is now computed on the Figure 4 grid: gains of 0.105 to 0.133, none in range.
5. **Identical logistic regressions.** A new cell in `data_check.ipynb` shows that all 50 motion+HR fits chose C 0.001 with the l1 penalty, which sets the HR coefficient to exactly 0.
6. **Unreached search targets.** `three_class.ipynb` now prints how many targets each fit reached: 116 of 320 fits miss at least one, and the fewest reached is 11 of 20.

**Other corrections.**
- The record's numbers for `three-class-hr-improves-nrem-rem` were stale (0.154 and 0.375). They are now 0.117 to 0.147 in points and 0.265 to 0.348 relative.
- The neural net results differ slightly between runners because of floating point. Re-run values replaced the old ones everywhere (for example, neural net all-features AUC 0.871 instead of 0.872). No outcome moved.
- In `walch.py`, the grid search no longer refits the best model the code then discarded; the model is the same. Cohen's kappa in the three-class search is now computed in numpy.

**Not done.**
- The MESA claims stay `blocked_by: other`, where the verifier gave `data_missing`. The protocol never uses `data_missing` for a `data: elsewhere` claim; the reason is recorded.
- No reader questions were added: the verifier reported no place where the claims file misreads the paper.
- The four extra seeds were not run, for time, so `seed_sensitive` is still not assessed.
