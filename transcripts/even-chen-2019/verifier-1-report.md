**A. Outcomes (24 claims, from the claims file)**

| claim | outcome | reason |
|---|---|---|
| session-configurations | not_reproduced | The criterion needs every session's layout to match the Methods' date. In cells 10 and 12, Reggie's four line sessions have the opposite axis to the Methods, the x-axis line runs 0.52 to 12 cm with 1.04 cm spacing, and 2017-01-17 has an extra block of 8 ring targets. The condition counts do match (J 120, R 132) once that block is dropped. |
| r-trial-counts | partially_reproduced | Under reading (a), three counts are within tolerance (ring 3584, horizontal 4064, vertical 3842). The 3-rings count is 1340 against 912±91. Cell 14 shows that save_tag blocks 6, 8 and 10 hold exactly 912 trials, but no reading in the criterion selects blocks. |
| j-sessions-complete | blocked (data_missing) | I checked the archive: version 0.261209.0511 has 15 assets, 8 of them Jenkins (2 per configuration), and the release notes say the other 8 are not in the source. The two earlier versions have fewer files. Each count is a sum over four sessions, so no part can be tested. |
| delays-and-times | partially_reproduced | Holding: J delays 300 to 700 ms, J no-delay share 10.0% (0 ms trials only), reaction times J 338 to 353 and R 333/341 ms (frac onset), reach time reading (b) J 572 and R 485 ms, and R's correlation (p≈0). Failing: R delays run 400 to 1000 ms (1.1% outside 360 to 990), R has 0% no-delay trials, and J's correlation reaches p<1e-4 only with Pearson and threshold onset (r ≈ −0.04). Under threshold onset R's reaction time (343 to 347 ms) is out of tolerance, and J's Spearman p is 0.05 to 0.65 (cell 18). |
| channels-task-correlated | reproduced | J 73 (expected 74), R 80 to 81 (expected 80) under every reading (cell 24). |
| pca-variance | reproduced | All 12 values are within 10% under all four O1/O2 pairings (cell 26), e.g. J 52.5 to 92.3 and R 74.9 to 93.4. Note that reaching 95% takes 7 to 8 PCs, against the paper's 6 and 5. J uses 8 of 16 sessions. |
| spatial-plane-variance | not_reproduced | J 3-rings is 46 to 52% against 68.2±6.8 in every reading (cell 29). For R, the permutation p is about 0.004 and the random-plane test gives about 5400 of 10000 draws at or above the observed share (cell 30). |
| plane-timecourse | not_reproduced | The distance never drops below 10% of its onset value (minimum 11.8% for J, 20.7% for R; cell 32), so there is no convergence time. Divergence matches only under readings that differ by monkey. |
| direction-regression-same-structure | reproduced | Radius against distance: Spearman ρ 0.60 to 0.81, p≈0. Procrustes R² ≥ 0.998 in all readings (cell 34). |
| axes-nearly-orthogonal | not_reproduced | For R the x–y angle is 58 to 64°. J is within 10° of 90 under O1 a (cell 37). |
| onoff-predicts-kinematics | reproduced | Under the all-tasks reading, all four correlations are positive with p<0.05 (Spearman in all 8 combinations, cell 40). Under the Fig 2d reading (3-rings only), R's on-axis correlation fails (p 0.3 to 0.7). J's p-values are about 1e-13, far smaller than the paper's 1e-3. |
| speed-axis-within-distance | reproduced | Under O1 a: J 10/12 (tolerance 1.1) and R 11/12. Under O1 b it fails (J 8, R 8 to 9) (cell 42). |
| distance-after-speed | reproduced | r is positive with p≤1e-40 in both monkeys under every reading (cell 44). |
| speed-distance-projection | not_reproduced | J's ratio is 0.92 to 1.13 in all readings against 0.5±0.1 (cell 46). |
| single-trial-variance | not_reproduced | Plane share J 16 to 17% (expected 20±2), R 8.2% (expected 10±1); J speed 1.40 to 1.53% (cell 48). |
| ellipse-orientation | reproduced | Angle below 45°: J 35/48 and 82/120, R 30/48 and 99/132 (cell 50). |
| on-greater-than-off | reproduced | Holds only under the trial-level Welch reading with O1 b (cell 52). The per-target reading fails (J vertical p 0.26 to 0.67). The trial-level p-values (e.g. R horizontal 1e-107) do not resemble the paper's (4e-7). |
| relative-deviation-decreases | reproduced | ρ is −0.38 to −0.43 with p≈0, and the shortest-vs-longest Welch test gives p<1e-50, for both components in both monkeys (cell 54). |
| svm-ring-and-distance | not_reproduced | J ring direction 27 to 28% (tolerance floor 29.0). R distance 17 to 18.3% (floor 19.3). R ring direction 12.3 to 14.7% (floor 14.4), within only at O6 b with the claim's seed (cell 59). |
| svm-3rings-by-ring | not_reproduced | R gives 15 to 19 / 18 to 23 / 21 to 29% against 22/28/29. J is within under O6 a (cell 61). |
| arc-error-distance-independent | partially_reproduced | At O6 b with the claim's seed: J p=0.088, R p=0.195, and J's angular error falls from 42° to 19°. But under O6 a R has p<0.002 at every seed, and J has p<0.05 at 2 of 5 seeds under each O6 reading (cell 63). |
| distance-error-below-direction | reproduced | J distance error 2.39 cm against arc errors of 2.89 to 3.15 cm, p≤1e-8 under both readings, all seeds and both O6 readings (cell 65). |
| distance-error-and-plane-projection | partially_reproduced | The projected error is higher in both monkeys (p<1e-8). R reading (a) values fit under O6 a (2.52/3.04), but J's projected error is 2.61 to 2.65 against a floor of 2.73, and J full 2.39 sits at the edge of tolerance (cell 67). |
| projected-distance-error-matches-direction | not_reproduced | The projected distance error is lower than every ring's arc error, with p≤0.03 in all 120 tests (cell 69). |

**B. Problems**

1. [affects a conclusion] Cells 8 and 20 use all 1340 of R's 3-rings trials. Cell 14 shows that blocks 6, 8 and 10 give exactly the paper's 912, and the dandiset description says so too. That selection was never run for the claims that use R 3-rings: svm-3rings-by-ring, arc-error-distance-independent, distance-error-below-direction (R), spatial-plane-variance (R 3-rings), on-greater-than-off (R 3-rings) and onoff reading (b).
2. [affects a conclusion] Cells 55 to 57 run every SVM on `MAIN` (O1 a, O2 a) only. O1 is open and changes other results here (speed-axis count 10 → 8). R ring accuracy (14.56 against a floor of 14.4) and the arc-error ANOVA are at the edge of their thresholds, so O1 b could change those outcomes.
3. [affects a conclusion] delays-and-times, cell 18. The J 1 ms delay trials (9.6%) are excluded from the analysis as no-delay trials, yet the no-delay fraction is judged on 0 ms trials only. Counting both gives 19.6%, outside tolerance. The notebook never reads the `is_delay_task` column, which would settle this. Also, no single onset/speed pairing satisfies both the reaction-time tolerance and the J correlation; the cell does not check this.
4. [does not affect a conclusion] `hand_kinematics` reading (a) resamples the 60 Hz sample-and-hold signal at an arbitrary phase. On a synthetic minimum-jerk reach, the peak speed came out at 540 against a true 469 mm/s at one phase (465 at others), and `xmax_a` was off by up to 3 mm. Reading (b) was accurate to within 2%, and every claim gives the same outcome under both readings.
5. [does not affect a conclusion] Cell 57: the plane features for the projected distance SVM (`P2`) come from a plane fit with the target labels of every trial, including the test folds. The leak is small (12 coefficients), and the projected error is still higher.
6. [does not affect a conclusion] J results rest on 8 of 16 sessions, so J's SVM training sets are about half the paper's. This probably explains part of J's ring-accuracy shortfall, but R fails on its own.
7. [does not affect a conclusion] Cell 56 holds out 30% of R's 3-rings trials for the O6 b grid search. This is a stated assumption of the author's own, and it shrinks R's per-ring test set to about 300 trials. R also fails under O6 a.
8. [does not affect a conclusion] Cell 30 tests significance only for share reading (a), averaged over tasks. The shares fail under every reading anyway.
9. Helpers I checked on synthetic inputs and found correct: `fit_plane`, `on_off`, `classify_layout`, and the angle wrap-around in the 3-rings and ring direction code. I found no unit errors: rates in spikes/s, positions in cm, speeds in mm/s with the 50 mm/s onset threshold.
10. Chance levels: the paper states none, and the notebook shows none for the SVMs. By design they are 1/24, 1/36, 1/12 and 1/16. The clock check in cell 6 shows 1/8, which matches its data.

**C. Not checked, and the output that would allow it**

- Whether units 96 to 191 really are PMd. The code relies on the electrode-group `location` string. A printout of the group names and locations per unit range, and of the M1 groups, would show this.
- Whether the J 1 ms trials and R's missing no-delay trials are no-delay trials by the rig's own flag. A crosstab of `is_delay_task` against delay (0, 1 ms, ≥300 ms) per session would answer it.
- R 3-rings results restricted to blocks 6, 8 and 10: the plane shares, the SVM per ring, the arc ANOVA and on/off.
- The SVM claims under O1 b.
- Whether the 5% and 10% convergence thresholds in plane-timecourse can be reached at all. A split-half noise floor of the condition delay states in the plane, in cm, alongside cell 32, would show whether the failure comes from the data or from the threshold.
- What `target_held_time` means (reach time reading c): an event time or a rig setting. Printing the column descriptions would tell.
