**Verifier report, round 2: Even-Chen et al. 2019 on DANDI:000121 (0.261209.0511)**

**1. Outcomes**

The claims file has 24 claims and the attempt record has 24 outcomes. I agree with all 24 as recorded:

- **Reproduced (11):** channels-task-correlated, pca-variance, direction-regression-same-structure, onoff-predicts-kinematics, speed-axis-within-distance, distance-after-speed, ellipse-orientation, on-greater-than-off, relative-deviation-decreases, arc-error-distance-independent, distance-error-below-direction.
- **Partially reproduced (3):** r-trial-counts, delays-and-times, distance-error-and-plane-projection.
- **Not reproduced (9):** session-configurations, spatial-plane-variance, plane-timecourse, axes-nearly-orthogonal, speed-distance-projection, single-trial-variance, svm-ring-and-distance, svm-3rings-by-ring, projected-distance-error-matches-direction.
- **Blocked, data missing (1):** j-sessions-complete.

Only arc-error-distance-independent is marked `assumed: true`. The assumption is stated in the notes, the deviations, cell 84 and the README. It is reasonable, because the Methods say hyperparameters were searched on held-out trials. In round 1 I rated this claim partially reproduced. I now accept "reproduced" under the protocol's rule (claim's seed, the reading the paper supports), with two caveats:

- **It is sensitive to the seed.** J gives p < 0.05 at 2 of 5 seeds under O1 a and 1 of 5 under O1 b (cell 83).
- **The tuned reading tests on half the trials.** J has 761 to 780 test trials per ring against 1493 to 1519 under defaults, and R about 300 (cell 80). For a claim that something is absent, fewer trials favour p > 0.05. J's arc-error spread across rings is larger when tuned (2.95 to 3.28 cm) than with defaults (2.89 to 3.15 cm), so the higher p comes from the smaller sample, not from smaller differences. The notes should say this.

Speed-axis-within-distance holds only under O1 a. On-greater-than-off holds under O1 b, and under O1 a only with blocks 6, 8 and 10 and the neural-state axis. Both are allowed by the criteria.

**2. Sentences the outputs do not support**

- **Cell 69 and the on-greater notes:** "The outcome rests on readings b and O1 b." Cell 68 also prints "all seven significant pairs hold under (b) … O1 a O2 a-blk axis b".
- **Cell 69 and the on-greater notes:** "15 to 30 of the ring targets." Cell 68 row 72 has 31 (R, O1 a, a-blk). The range also mixes J's 24 ring targets with R's 36.
- **Cell 69:** "Reggie's 3-rings … p = 0.12 to 0.14, target axis." Under O1 a, cell 68 shows 0.108 and 0.115.
- **Cell 78:** "R's ring accuracy is 13.6 to 15.1%" with the grid search. Cell 77 row 57 shows 15.18.
- **Cell 87:** "The difference, 0.5 to 0.8 cm for J." The notes say 0.5 to 1.0 cm. Cell 86 gives 0.50 to 1.10 cm per ring (row 16: 3.47 − 2.37) and 0.57 to 0.89 cm pooled, so neither statement is right and the two disagree.
- **Cell 32:** "7 (J) or 8 to 10 (R) PCs are needed for 95%." Under O1 a, J needs 8 (cell 31).
- **Channels notes:** "units 96 to 191 in every file." Cell 9 prints the electrode groups of only 2 of the 15 files.
- **README:** "the units of the hand series (mm at 1000 Hz, updated at about 60 Hz)". No output shows this; 1000 Hz is only an assert in `evenchen.py`.
- **Deviations:** speed reading (a) "within 1% at every frame phase". No output shows this test. I re-ran it on a synthetic minimum-jerk reach: the peak comes out at 469.0 to 472.2 mm/s against a true 468.8, so the claim holds. The response's "471 to 472" range is slightly too narrow.

Everything else in the conclusions, the Summary, the README and the notes matches the printed numbers, including the 13.5% of R delays above 900 ms (cell 26) and the 1 of 24 joint pairing (cell 21).

**Round-1 reasons in the record:** they are in my words, mostly verbatim, with my round-1 problem points attached to the right claims. The delays-and-times reason is shortened: it leaves out my reaction-time numbers and the threshold-onset failures. The substance, that no single pairing met everything, is kept.

**3. Round-1 points**

Resolved:
- **1.** The block reading of R's 3-rings session is now run for every claim that uses it.
- **2.** The SVMs now run under O1 b.
- **3.** The `is_delay_task` crosstab is printed, the no-delay share is given both ways, and every pairing is checked jointly.
- **4.** Peak speed is now accurate (I verified this). New, but no conclusion depends on it: `xmax_a` now misses by up to 5 mm on the synthetic reach (4.48 to 5.52 cm against 5.00). Onoff holds under speed (b) as well.
- **5.** The plane is refit within each fold.
- **7.** With the block reading, all 912 trials are tested.
- **8.** The conclusion now says the tests use share reading (a) only.

All section C items were addressed: electrode groups (2 files only), the delay flag, the block runs, SVMs under O1 b, the split-half noise floor, and the column descriptions.

Remaining that bears on a conclusion: only the arc-error-distance-independent caveats in section 1 (the assumed tuned reading, seed sensitivity, smaller test sets).

**4. Critical findings**

No finding in the attempt record is rated `critical`. None should be: every problem listed is visible in the files' values or descriptions. The dandiset description notes the swapped line axes, and the delays and missing sessions show in the values.

One rating I would change, though it is not critical: finding 3 (Reggie has no trials without a delay) fits `minor` better than `major`. It shows in the values, and no main analysis needs those trials, since the paper discards them.
