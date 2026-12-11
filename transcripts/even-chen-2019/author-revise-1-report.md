I've finished the round-1 revision. The entry passes its checks and the full notebook ran cleanly in 17 minutes. Its numbers are identical to the run the conclusions were written from.

**Outcomes changed**
- **r-trial-counts**: not reproduced → partially reproduced. My first conclusion was wrong: the horizontal count (4064) is inside 3699 ± 370. Three of the four counts match; the 3-rings count (1340 against 912) fails under every reading the criterion names.
- **delays-and-times**: not reproduced → partially reproduced. One pairing of the 24 now gives all four times and both correlations together. Reggie's delays (up to 1000 ms) and his missing no-delay trials still fail.
- **distance-error-and-plane-projection**: not reproduced → partially reproduced. The increase is significant in both monkeys and Reggie's values match; Jenkins's projected error (2.58 to 2.65 cm) stays below its band.
- **arc-error-distance-independent**: kept as reproduced, resting on the tuned-hyperparameter assumption and marked seed sensitive. I recorded the verifier's disagreement (it would say partially). The protocol takes the outcome under the claim's own seed and the reading the paper best supports, and that reading gives p > 0.05 for both monkeys under every new variant.

**Added or corrected**
- **Reggie's 3-rings session**: a new reading limited to blocks 6, 8 and 10, the paper's 912 trials, shown for every claim that uses this session. For the SVMs I tuned the classifiers on the session's other 428 trials, so all 912 are tested. It changes no outcome.
- **SVMs**: all classifiers now run under both readings of the day's average rate (O1 a and b), and the chance levels are printed. For the plane-projected classifier the plane is refit without each fold's test trials, which removes the label leak.
- **Hand speed**: reading (a) now differences position between the tracker's frames. On a synthetic reach it gives 471 to 472 mm/s against a true 469 at every frame phase.
- **New sanity cell**: it prints each file's electrode groups (units 96 to 191 are PMd), the descriptions of the trial columns used (`target_held_time` is an event time), and the rig's `is_delay_task` flag against the delays. The flag is true for both the 0 ms and the 1 ms trials, so it does not settle which count as no-delay; the notes give the share both ways (10.0% and 19.6%).
- **plane-timecourse**: added the split-half noise floor the verifier asked for. It is 11 to 12% of the onset distance for Jenkins and 18 to 19% for Reggie, at or above the 5% and 10% thresholds. The outcome stays not reproduced because the criterion fixes those thresholds.
- **Record**: I updated the conclusions, summary, README, the record's notes, the measured values and one finding statement, and recorded round 1 under `verifications`.

**Not done**
- I added no question to `questions/even-chen-2019.yaml`, because the verifier reported no place where the claims file misreads the paper.
- No finding is rated critical, so there was nothing for the round-2 finding review.
- I did not change anything for the verifier's problem 6 (Jenkins has only 8 of his 16 sessions), because those files are not in the archive. Problem 9 reported helpers it found correct, so it needed no change.

Nothing is committed, as instructed.
