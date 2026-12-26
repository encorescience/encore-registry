The round 1 revision for `speed-2020-01` is finished: two outcomes changed, and I found and corrected an error in my first version. The entry re-ran in 37 s and its checks pass with 0 errors. Nothing is committed.

## Correction to my first version
My record said the authors' script `Fig1f.m` does not give the numbers of Fig. 1f. That was wrong. Run as written, it gives all of them:

| Measure | Script | Paper |
|---|---|---|
| Hits | +26% | +27% |
| Misses | -50% | -50% |
| False alarms | -16% | -16% |
| d' | 1.13 to 1.63 | 1.1 to 1.6 |
| Criterion | 0.371 to 0.218 | 0.37 to 0.22 |

However, the script sums over trial positions, so its "trials 1 to 3" and "4 to 6" are two groups of mice. The verifier could not see this because the notebook did not print the scripts. Finding 2 is rewritten to say so. **Please have round 2 look at it closely, since it is a serious statement about the paper.** The three behaviour outcomes stay the same, tested over trial positions.

## Outcomes
There are now 15 reproduced, 6 partially reproduced, 7 not reproduced and 22 blocked.
- **`fig4-arousal-does-not-explain-enhancement`:** changed from reproduced to partially reproduced. The mean and peak measures disagree in every window tried.
- **`fig7c-vm-depolarization`:** changed from reproduced to partially reproduced. The tonic part holds, but the transient averages 0.50 mV, not 2.2. The script's formula is positive however the neurons are labelled.
- **`text-lfp-same-time-constant`:** kept as blocked, with the disagreement recorded. The verifier would give not reproduced. The protocol blocks a claim that depends on a blocked one.

## Added or corrected
- **Behaviour:** mice now carry the outcomes, with an exact test that exchanges trial groups within mice. The old leave-one-out test gave p < 0.05 in 31 to 69% of exchanges.
- **Noise correlations:** the tests are repeated at the paper's number of pairs, where p < 0.05 in only 4 to 8% of draws. These four outcomes are now marked as resting on an assumption.
- **Requested outputs:**
  - the relevant script lines
  - the Fig. 7d windows that pass
  - the membrane potential results on matched neurons
- **Other checks:** LFP noise before the stimulus, and spike p-values if the rows are resampled averages.
- **Fragile results:** the text now says that late > early for RS neurons depends on the bin alignment, and that the 108% in Fig. 7d comes from the script's formula only.
- **Findings:** the one on mismatched tests is corrected, and a new one says the behaviour file does not name its sessions.
- **Reader question:** `questions/speed-2020.yaml` asks about the quote for `fig3ef-late-greater-than-early`.

## Not done
- What a row is in the spike, noise correlation and pupil arrays cannot be recovered from the files. It stays a stated assumption or a question for the authors.
- I did not ask a reader whether the Fig. 7c transient is a mean or a peak. The paper leaves that open, so it is a question for the authors.
