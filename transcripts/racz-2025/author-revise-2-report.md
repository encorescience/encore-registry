The round-2 revision is written and every point in the report is answered. However, `python tools/entry.py all entries/racz-2025` did not complete, and I found an error in my own ICA that leads me to propose two outcome changes. `entry.py check` gives 0 errors.

## Outcomes
All 16 verified outcomes are unchanged in the record.

While following up the verifier's point about the ports, I found that my ICA starts from a learning rate of 0.00016. The authors' template script calls EEGLAB's `pop_runica`, which passes 0.001. I kept the reviewed analysis and added `ica_learning_rate.ipynb`, which repeats the 14 claims that depend on the ICA with 0.001. Two outcomes differ and are under `proposed` for a third round:

| Claim | Recorded | Proposed | Why |
|---|---|---|---|
| `fig4-da-variability-reduced` | partially reproduced | not reproduced | unadjusted p is 0.0821 with filter (a) and 0.0541 with (b) |
| `fig4-vn-tendency` | reproduced | partially reproduced | with filter (a) the HC mean is 0.1436, just over the 0.1429 limit; filter (b) still gives reproduced |

`fig4-val-fp-dmn-not-significant` stays partially reproduced only if DMN is judged by its mean, as the paper reports it. By medians it would be not reproduced; the notes say so.

## Corrected or added
- **Components removed:** the 0.822 agreement with nothing removed now stands beside the 0.490. On components found in the authors' cleaned epochs, my port of MARA rejects 11%, which speaks against a gross error in that port.
- **SM explanation:** the claim that the difference "lies in the components removed" is gone, and the cause is stated as unsettled.
- **Duplicate recording:** I left out each patient in turn. The count of 29 bimodal channels also appears without three unrelated patients, so the "counted twice" explanation was wrong and is corrected.
- **Critical finding 1:** the rating stays, and it now says "at least one participant" and cites the second cell.
- **Smaller points:** the README's condition on the filter's gain, the marking of assumed claims, the "printed digits" wording, the DA note and the round-1 reasons are all fixed.

## Not done, and why
- **Full run:** `entry.py all` was cut off at the two-hour command limit after the first two notebooks. I ran the third separately with the same command and environment. There is therefore no clean-run stamp.
- **Runtime:** the main notebook took 62 minutes this time, over the 60-minute limit (49 minutes in the previous run).
- **Executed copies:** the re-run moved some last digits but no outcome. I corrected the text of the first two notebooks afterwards, so their executed copies have the right outputs but older wording. The code is identical.
- **MATLAB comparison:** the ports still could not be compared with EEGLAB and MARA in MATLAB.
- **Reader questions:** none added, as the verifier found no misreading in the claims file.

`ica_learning_rate.ipynb` is a new, untracked file, so the workflow's commit must include it. The changes under `tools/` were there before I started.
