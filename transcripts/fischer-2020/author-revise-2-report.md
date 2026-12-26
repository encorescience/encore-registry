The round-2 revision of `fischer-2020-01` is finished. The final `python tools/entry.py all entries/fischer-2020` passed with 0 errors in 293 s. Between the last two full runs, only the printed timings differ. Nothing is committed.

## Outcomes
No outcome changed and none is proposed for change. The verifier agreed with all 55: 2 reproduced, 2 partially reproduced, 1 not reproduced, 50 blocked. Round 2 is recorded for every claim. No finding is rated critical, so the round has no findings to record.

## Corrected
- **Activity reading (b):** my statement that no neuron is active under it was wrong. The count is now printed: one of 438 expert ROIs is active (0.51 transients/min), and none is engaged. No outcome depends on it.
- **Trial numbers (Figure 6F):** "much of the difference" now has sizes. With equal trial numbers the error difference falls by about half on short trials and a third on long ones.
- **Short-trial match (Figure 6F):** the text now says that both means fall within tolerance only when trials are averaged first, and only under the claim's own seed.
- **Figure 6C and 6D:** "far below" is gone. The text says that choosing neurons in either session favours that session, so the comparison within sessions is undecided.
- **Task score:** the text says the stricter outcome is a judgement. It also says the deposited plots are weak evidence, because they show naive sessions and no task score.
- **Naive sessions:** taking the earlier session of each mouse as naive is now called an assumption wherever it is used.
- **README:** it now says "mostly equal sizes", reports that the expert sessions fail the reward-position check, and gives a run time of about five minutes.

## Added
- **New printed outputs:** the share of larger responses with and without training, how far each difference shrinks at equal trial numbers, and tolerance by seed.
- **Pupil files:** the contents of the separate pupil files are now printed. Two of them have more rows than the main aligned files, so they must be joined by time. This is added to finding 5.

## Not done
- **Deposited plots:** the notebook still does not show them, because entries may not read figures from files. I read both plots again and the quoted values are right.
- **Question for a reader:** none was added, as the verifier found no misreading of the paper that changes an outcome.
- **For the authors:** which lick the task score uses is still open, and only they can answer it.
