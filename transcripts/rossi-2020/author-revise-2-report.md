## Round-2 revision of `rossi-2020-01`

**No outcome changed, and none is proposed for change.** The verifier agreed with all 24: 7 reproduced, 10 partially reproduced, 7 not reproduced, 0 blocked. This includes `table3-spearman-5min`, where it disagreed in round 1. A third round is not needed.

The entry passes `check` and a clean run (1,005 s). Outcomes and measured values are the same as before, and they match the new outputs.

### Corrected
- **`rmssd-30s-trivial-es`:** the conclusion wrongly said that all matching readings use windows on the clock. Under the claim's seed they start at the first beat; clock windows match only at seed +1000.
- **Summary:** it said two outcomes depend on the choice of reading. It now covers all of them, with counts.
- **Assumption flag:** the verifier asked for it on `sdnn-bias-grows-shorter-window` and `missing-values-small-effect`. I now set it wherever the readings do not all give the outcome. That also flags `data-5min-windows`, `sdnn-window-length-over-missing` and `fig1-ultrashort-lose-vlf`, for 16 in total.
- **Deviations:** they now name the rule that was written after a first run. They also say the main spectrum was chosen after round 1, when the 5 min results were known. This matters for `table3-spearman-5min`, which spectrum (c) would make partially reproduced.
- **`preproc-artifact-fraction`:** the text now gives the kamath result without user 4 (1.37 ± 1.41%), where the SD is within tolerance but the mean is not.
- **Round-1 reasons:** I restored the two sentences the verifier found missing.

### Added outputs
- **All claims:** a table counts how many readings give each outcome.
- **Repeated recordings:** the check now covers whole recordings, and no run of 50 intervals occurs twice.
- **acar rule:** it flags every beat after the first nine flagged in a row, in all 22 recordings.
- **User 4:** 18.8% of intervals are about twice their neighbours, against at most 0.5% in any other participant.
- **Dataset page:** a search of its text finds no mention of the recording holes.
- **Earlier HF value:** the 1483 cited in round 1 is now shown by an output.

### Not done
- **Claims file:** I did not change it. Both points the verifier repeats (windows by beat time, and the journal of reference 23) were already in `questions/rossi-2020.yaml`, so I added no new question.
- **Critical findings:** none is rated `critical` and the verifier would raise none, so the round has no `findings` entries.
- **Weak reproductions:** `sdnn-no-systematic-error`, `rmssd-30s-trivial-es` and `missing-values-small-effect` remain weak, and the notebook says so.

Nothing was committed or pushed.
