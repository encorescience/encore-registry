The verifier agreed with both proposed changes in round 3, so both outcomes are now changed. No proposals are left standing.

**Outcomes changed:**
- **`fig2d-yaw-lag-difference`**: from partially reproduced to not reproduced. The partial outcome depended on the random-time correction, which is not one of the criterion's readings. The verifier also noted that the paper's "time-lag" might mean distance before onset. Under that reading the uncorrected differences (+2.8, +12.6 and +7.7 ms) would meet the partial clause. I added this to `questions/liao-2023.yaml` for a reader and did not change the claim.
- **`fig5b-neck-phase-shifts`**: from not reproduced to partially reproduced. With reading (a) and the onset-train coherence, three shifts are within tolerance. The margin is narrow: CT clears its lower bound by 0.005 pi, and only one of the six combinations of readings gives three shifts. The conflict between this claim's criterion and the claims file's opening comment was already a reader question.

Both outcomes still carry `assumed: true`. Since I was told to change nothing else in the outcomes, the README and the notebook summary still mark both as "(assumption)". Each claim's `measured` value is also unchanged. For the lag claim it is still the corrected CW figure of 14.44 ms, even though the outcome no longer rests on that correction.

**Other updates:**
- `attempts/liao-2023-02.yaml`: `proposed` is removed from both claims and their notes and deviation text are updated. Round 3 is recorded under `verifications` with a result for each of the two claims.
- The notebook's two conclusion cells, the notebook summary and the entry README are updated to match.

`python tools/entry.py all entries/liao-2023` reported 0 errors and the notebook passed in 799 s. The executed notebook still prints the values the text cites. Nothing is committed.
