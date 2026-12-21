I've answered every point in the round-1 report, re-run the entry, and recorded the round under `verifications`. `python tools/entry.py all entries/braunwarth-2026` gives 0 errors and the notebook passes in 57 s. Nothing is committed.

**Outcome changes**
- **`sample`**: changed from reproduced to partially reproduced, for the verifier's reasons. The counts of 26 and 23 hold only on a sample chosen to match Table 1, and the older group's sex counts are reversed (14 men and 9 women in the files, 9 and 14 in Table 1).
- **The 11 EEG claims**: still blocked, but the reason is now `data_missing` instead of `metadata_insufficient`, as the verifier gave it.
- **Marked as resting on the reconstructed sample**: `acc-feedback-condition`, `rt-age`, `rt-learning-block` and `rt-feedback-condition` now carry `assumed: true`. Their outcomes did not change, but they differ on some near-tie samples (see below).
- **All other outcomes are unchanged**, and the verifier agreed with each of them.

**What I added or corrected**
- **Near-tie samples (problem 1)**: a new cell (`sample-dependence`) re-runs every behavioural claim on the 15 samples whose Table 1 statistics are within 0.1 of the printed ones, and counts outcomes over the 154 samples within 0.2.
  - `acc-age-interactions` (partially reproduced) and `acc-blocks-within-groups` (reproduced) come out the same on all 15.
  - `acc-age-by-block` is the most fragile: 12 of the 15 would give not reproduced. `rt-learning-block` would be fully reproduced on 4 of the 15.
  - The recorded outcomes are still those of the exact match, which is the best-supported sample.
- **First languages (asked for in part C)**: they match Table 1 for the older group. The younger group is off by one participant (23 German and 1 Persian in the files, against 22 German and 2 Farsi). Everyone excluded in any near-tie sample speaks German, so this check cannot tell the reconstruction from its near ties. I added this as a new minor finding, at the end of the list.
- **Trigger or photodiode channel (part C)**: I read 301.eeg whole. No channel looks like a trigger channel, and no channel's largest jumps line up with more than 27 of the 720 E-Prime onsets. A positive control with steps added after each onset matches 716 to 718. The other 52 EEG files were not checked.
- **Smaller fixes**:
  - The text no longer says the `cognitive-tests` t values confirm the sample; that match is circular. The outcome now rests on the full set of participants with behavioural data, where it also holds.
  - The reversed sex counts are noted as more likely a column swap in Table 1.
  - The float32 EEG layouts are now excluded, because their values are implausible.
  - The `acc-age-by-block` totals now judge the "no difference" tests at uncorrected p in every row.
  - The leftover template conditions are removed.
  - The `rt-feedback-condition` text now says its criterion names no partial outcome.
- **Also updated**: the README, the notebook header and summary, finding 1, finding 3, and the questions to the authors.

**What I did not change**
- **Problem 7** (criteria that list t tolerances they don't use, and no partial outcome for `rt-feedback-condition`) is about how the criteria are built, not a place where the claims file misreads the paper. I followed the criteria as written and added no question to `questions/braunwarth-2026.yaml`.
- **The rest of the report**: I did not change any claim, and nothing in the report called for a new question to a reader.
