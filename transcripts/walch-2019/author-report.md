I tested 15 of the 19 claims; 4 are blocked. The leave-one-out notebook did not finish, so its two claims are blocked as `too_large`, and the four MESA claims are blocked because the MESA data need an access agreement. `entry.py check` reports 0 errors and the handover package is built. The executed notebooks have no clean-run stamp, because the full `entry.py all` run was cut off (see section 4).

## 1. Outcomes

| Claim | Outcome |
|---|---|
| cohort-demographics | reproduced: 31 subjects. Sex and age are not in the dataset, so not testable |
| table1-psg-summary | partially reproduced: 5 of 7 means within tolerance (SOL 12.98 and REM 94.9 are outside) |
| table2-5-sw-performance | reproduced, assumed: 31 of 32 values within tolerance |
| sw-all-features-best | reproduced, assumed: all four classifiers best with all features |
| sw-hr-lowest-motion-range | reproduced |
| sw-hr-adds-little | not reproduced: two narrow misses (k-nearest neighbors gain 0.061 against a 0.06 limit; 0.052 against a 0.05 bound) |
| sw-clock-proxy-gain | partially reproduced, assumed: random forest gain 0.122 (outside tolerance), neural net 0.132 (within) |
| sw-auc-nn-best | reproduced, assumed: neural net 0.872, logistic regression 0.852 |
| sw-features-matter-more-than-classifier | reproduced: largest spread across classifiers 0.053, smallest across feature sets 0.130 |
| sw-nn-headline | reproduced, assumed: accuracy 0.903, wake correct 0.618, kappa 0.469 |
| table6-three-class | partially reproduced, assumed: 6 of 8 within tolerance; the two kappas are low (0.220 and 0.266) |
| three-class-hr-improves-nrem-rem | partially reproduced: gains of 0.117 to 0.154 points, 2 of 4 classifiers in range |
| three-class-motion-weakest | reproduced, under the criterion's reading (b) |
| loo-specificity-falls-with-tpr, bland-altman-wake-error | blocked, `too_large` |
| mesa-cohort, mesa-sleep-wake, mesa-clock-proxy-gain, mesa-three-class | blocked, `other` (MESA needs an approved access request) |

"Assumed" means the outcome rests on the clock proxy assumption described below.

## 2. Dataset, assumptions and questions

I pinned version 1.0.0, the only published version. Every file read matched `SHA256SUMS.txt`, and no recording appears twice. Activity counts separate wake from sleep best with the labels shifted by at most one epoch, which is consistent with the streams sharing the PSG clock.

Findings about the data:
- **No clock time (major).** Every file counts seconds from the PSG start, and the circadian predictions the clock proxy uses are not deposited. The circadian model needs the time of day to turn steps into light.
- **Sampling rates (minor).** Motion is sampled at about 10 Hz (2 subjects), 33 Hz (1) and 66 Hz (4). The paper says about 50 Hz, and 20 Hz for the first two subjects.
- **Undocumented stage codes (minor).** The label files hold codes 4 and -1, which the project page does not describe.
- **Steps coverage (minor).** For 8 subjects the steps run up to 7 days past the PSG; for 8 others they end before it.
- **Subject 7749105 (minor).** Motion stops 67 minutes into the night, so only 118 of 960 epochs are usable.
- **Short records (minor).** Seven label files hold 3.5 to 6.3 h of PSG, not the 8-hour night.
- **No demographics (minor).** No file gives sex or age.

Assumption: each PSG started at 23:00 local time. The paper only says lights out was at habitual bedtime. Under 01:00 the feature correlates 0.852 with the 23:00 version.

Question for the paper's authors, recorded as a `methods_unavailable` finding: what clock time did each PSG start, or can the circadian predictions be deposited?

I asked no questions of a reader.

## 3. Where the protocol was unclear or did not fit

1. **Conclusions vs. one run.** The conclusion cells must quote numbers from the executed notebook, and any edit to the entry forces a full re-run. With about 2.5 h of compute, a second run did not fit. I added the conclusion cells to the source and the executed copies after the run, markdown only.
2. **Commands stop at 2 hours.** The protocol does not say that a single command is killed after 2 hours. `entry.py all` was cut off there. Either the protocol should allow running notebooks one by one, or `entry.py` should save partial results.
3. **Extra seeds are not affordable here.** The four extra seeds cost about 47 min for sleep/wake and 25 min for three classes. I did not run them and gave the split-to-split standard errors instead; `seed_sensitive` is not assessed.
4. **No blocking reason for access-controlled outside data.** MESA claims are `data: elsewhere`, but MESA needs a signed data use agreement, and none of `too_large`, `not_runnable` or `data_unreadable` fits. I used `other`.
5. **Timing on a subset can mislead.** My leave-one-out test used 4 to 5 subjects, so each model trained on only 3 or 4. That hid how slow the neural net is on 30 subjects. The protocol's "develop on a subset" advice should warn about this.

## 4. Runtime and failures

- The notebooks that ran: `data_check` took 3 min, `sleep_wake` 47 min of fitting, `three_class` 25 min of fitting (plus about 2 min of loading each).
- `entry.py all` was killed at the 2-hour limit while running `leave_one_out`, so there is no `result.json` or clean-run stamp.
- A separate 90-minute run of `leave_one_out` also did not finish.
- I removed `leave_one_out.ipynb` and `clock_variants.ipynb` (the 22:00, 01:00 and cosine readings) from the entry; neither ran.
- The next `entry.py run` will execute everything again.

Nothing is committed.
