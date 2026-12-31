I revised `li-2020-01` after round 1, and six outcomes changed. The 26 claims are now 12 reproduced, 4 partially reproduced, 8 not reproduced and 2 blocked (before: 8, 7, 9 and 2). `entry.py all` passes with 0 errors, the record matches the executed notebook, and the handover package is built. Nothing is committed.

## Outcomes that changed
The verifier agreed with every outcome, but found that using all 35 trials per run was the weaker-supported choice. I agreed: the base now leaves out the 197 trials marked -1. The GLM function the paper names skips those trials, and HOMER writes negative marks for trials it excludes.

| Claim | Before | Now |
|---|---|---|
| `fig4a-exec-right-ifg-pmv` | not reproduced | reproduced (p 0.036) |
| `fig4-exec-left-not-significant` | not reproduced | reproduced (smallest p 0.063) |
| `fig5a-obs-control-right-ifg-pmv` | not reproduced | reproduced (p 0.031) |
| `figs3-obs-complex-against-baseline` | partially reproduced | reproduced (all five regions) |
| `fig6b-obs-complexity-bilateral-m1` | partially reproduced | not reproduced (left 0.128, right 0.460) |
| `hbr-lags-hbo-in-execution` | partially reproduced | not reproduced (lag 0.38 s) |

**Round 2 should look hardest at this change.** I made it knowing both sets of results, and it moves four outcomes towards the paper and two away. The notebook, record and README say so. Each of the six conclusions says the paper does not settle it and gives the result with all 35 trials.

## Added or corrected
- **Who is included:** every tested claim now reports how its outcome holds when any three participants are left out, since the paper may have excluded three it does not name. For `fig4a`, 865 of the 1330 possible sets lose significance.
- **What each outcome rests on:** the label now separates claims where the readings disagree from claims where only the choice of participants matters.
- **Checks on every tested claim:**
  - Using the trigger pulse times for sub-6101 run-1 changes no outcome.
  - Keeping trials cut off by the end of a run turns `fig4a`, `fig5a` and `hbo-peaks-earlier-in-execution` into not reproduced.
  - A signed-rank test in place of the t test changes `fig5a` to not reproduced and `exec-left-ipl-right-sts-uncorrected` to reproduced.
- **Right MOG outlier:** it is sub-6107, driven by run-2, on a channel just above the signal limit. Without them the corrected p is 0.063, still not significant.
- **Comparison with HOMER:** I ran HOMER's own optical density, motion correction and GLM functions in GNU Octave on three recordings. They matched the Python versions to rounding error. This was done outside the notebook.
- **Metadata and blocked claims:** the notebook now lists every SNIRF metadata field, and none gives handedness or digitization. The need for MATLAB is no longer given as a reason for blocking.

## Not done
- **Reader questions:** none added, because the verifier found no misreading in the claims file.
- **Image-peak claim (`fig8-11-image-peak-windows`):** I did not try an approximation from group mean optode positions, because the criterion needs each participant's own.
- **Only the authors can settle:** whether the marked trials were excluded, and which three participants were left out. Both are recorded as questions to them.
- **Condition names:** matching Easy and Difficult to the paper's simple and complex still rests on the names alone.
