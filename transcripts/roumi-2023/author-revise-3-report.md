Round 3 is recorded: three outcomes changed and one proposal stands. However, the required re-run did not pass, because the MEG notebook took 72 minutes against the 60-minute limit.

## Outcomes changed (verifier agreed)

| Claim | Was | Now | Note |
|---|---|---|---|
| `fig6s2-complexity-controlled-standard` | reproduced | partially reproduced | The positive cluster has p = 0.050, just not below the limit. |
| `fig3s1-standard-trials-network` | not reproduced | reproduced | This holds by the letter of the criterion only; the paper's "much smaller" network is not reproduced. |
| `fig3b-ips-chunk-number` | partially reproduced | reproduced | The left side is at the threshold (p = 0.042). |

## Proposal that stands (verifier disagreed)

`fig7b-delay-with-complexity` stays partially reproduced. The proposed change to reproduced remains, with the verifier's view added:
- **Main objection:** the significant latency (p = 0.018) mostly falls on ripples before the projection turns negative. The notebook now prints this, and the projection is still positive in six of the seven sequences.
- **Steadier reading:** taking the lowest value that follows gives p = 0.051.

I added a question for a reader on how the maximum and minimum should be defined.

## The re-run
- **Result:** every cell of both notebooks ran without error, and the fMRI notebook passed in 28 minutes. `entry.py all` still marks the entry as failed because of the MEG notebook's time.
- **Numbers:** apart from timings and the lines I added, every printed value matches the previous run, which passed in 58 and 24 minutes. The machine was about 20% slower this time.
- **Failed speed-up:** I tried to make the MEG code faster, but it crashed in a second full run, so I withdrew it. There was no time for a third run.
- **State of the entry:** the notebooks and code are exactly those of the complete run. Only the run times in `entry.yaml` and the README were updated afterwards. `entry.py check` gives 0 errors.
- **Still open:** the MEG notebook can go over the limit again on a slow machine.

The notebooks, README, attempt notes and `questions/roumi-2023.yaml` are updated to match. The notebooks now also print the processor and say which statements rest on runs made outside them. Nothing was committed.
