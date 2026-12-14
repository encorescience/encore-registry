I made the blind attempt and recorded it. I did not verify it myself, and nothing is committed.

- **Entry:** `entries/even-chen-2019/`, with the notebook, the helper `evenchen.py`, the README, `entry.yaml` and the locked requirements.
- **Record:** `attempts/even-chen-2019-02.yaml`.
- **Checks:** `tools/entry.py check` reports 0 errors. `all` passed from a clean environment in 600 s. The handover is built in `executed/even-chen-2019/handover/`.
- **Blindness:** I did not come across any earlier attempt's results.

**1. Outcomes** (dandiset 000121, version 0.261209.0511, as the prompt asked)

| Claim | Outcome |
|---|---|
| session-configurations | partially reproduced (R's horizontal and vertical dates are exchanged) |
| r-trial-counts | partially reproduced (ring and vertical within 10%; horizontal and 3-rings not) |
| j-sessions-complete | not reproduced (8 of J's 16 sessions are in the dandiset) |
| delays-and-times | partially reproduced |
| channels-task-correlated | reproduced (73 and 80, against 74 and 80) |
| pca-variance | reproduced |
| spatial-plane-variance | partially reproduced (4 of 7 values; shuffle p 0.003 and 0.069) |
| plane-timecourse | partially reproduced (R diverges at 140 ms, against 75) |
| onoff-predicts-kinematics | reproduced |
| speed-axis-within-distance | reproduced, resting on an assumption |
| distance-after-speed | reproduced |
| speed-distance-projection | not reproduced (ratios 1.09 and 1.15, against about 0.5) |
| single-trial-variance | not reproduced |
| ellipse-orientation | reproduced |
| on-greater-than-off | partially reproduced (5 of 6 pairs) |
| relative-deviation-decreases | reproduced |
| svm-ring-and-distance | not reproduced (1 of 4 accuracies in tolerance, all lower than the paper's) |
| svm-3rings-by-ring | partially reproduced |
| arc-error-distance-independent | not reproduced (ANOVA p < 1e-9 in both monkeys) |
| distance-error-and-plane-projection | partially reproduced |

No claim is blocked, and no outcome changes across the five seeds.

**2. What the data show**

- **Missing sessions:** J's sessions of 2015-09-29, 09-30, 10-07, 10-08, 10-26, 10-27, 2016-01-29 and 02-02 are not in the dandiset (major). All 7 of R's sessions are there.
- **R's line tasks:** the files put horizontal targets on 2017-01-15 and 16 and vertical on 17 and 18, the reverse of the Methods. The dandiset's description notes this (minor).
- **Delays:** trials without a delay are 19.6% of J's trials and 0.2% of R's, where the paper says 10%. R's delays reach 1000 ms, where the paper says 900 (minor).
- **Target spacing:** R's horizontal targets are 10.4 mm apart (5.2 to 120 mm), not 1 cm (minor).
- **J's reaction time:** in J's files it does not depend on the delay (r = -0.006), even for trials without a delay. The paper reports a negative correlation for both monkeys. The target times check out, but I could not establish whether `go_cue_time` marks the go cue in J's files (minor).
- **R's 3-rings trials (about the paper):** the session holds 1340 trials. The paper's 912 match exactly the successful delayed trials of save_tag blocks 6, 8 and 10, and the paper does not say which trials it used.
- **Checks that passed:** units 96 to 191 are now labelled PMd and carry the delay-period target signal. Spikes and trials share a clock in every session, and no session was deposited twice.
- **Assumption and question for the paper's authors:** for speed-axis-within-distance, R's horizontal and vertical distances differ, so I grouped them by rank (1 to 12). The question of how the authors grouped them is recorded as a `methods_unavailable` finding.
- **Questions to a reader:** none.

**3. Where the protocol or claims file did not fit**

1. j-sessions-complete has no criterion or expected values. I judged it on whether all four sessions per configuration are present, with counts within 10%, and chose that before seeing the counts. It is recorded as a deviation.
2. The claims file was written against an older version of the data. It says J has no horizontal sessions and "only vertical sessions" for the speed claim; this version has J horizontal. I tested the claims as written and reported J horizontal values separately, outside the criteria.
3. The spatial-plane criterion asks for 1000 shuffles, but the paper reports p < 1e-4. With 1000 shuffles the smallest possible p is 0.001, so the paper's p-value cannot be reached by the claims file's own test. I noted this.
4. The criterion uses 1 to 12 cm distance groups, which do not exist for R's horizontal targets. This is the assumption above.
5. For delays-and-times, the criterion does not say whether times include trials without a delay. I averaged over all successful center-out trials and showed delayed trials alone as a variant; both give the same outcome.

**4. Runtime and failures**

The notebook runs in 10 minutes and peaks at 1.1 GB of memory. The run took about an hour (08:04 to 09:02 UTC). Nothing failed in the final run. `entry.yaml` gives the runtime as 12 minutes, an estimate I left unchanged so as not to invalidate the run stamp.
