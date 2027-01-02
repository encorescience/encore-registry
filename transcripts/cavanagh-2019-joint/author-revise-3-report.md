Round 3 is recorded. One outcome changed and no proposals remain. The full re-run passed in 52 minutes, the entry check reports 0 errors, and nothing is committed.

**Changed outcome**

| Claim | Before | Now |
|---|---|---|
| `table3-eeg-reliability` | partially reproduced | **not reproduced**, still marked as depending on the seed |

The verifier agreed with this change. At the claim's seed, bilateral synchrony in the mTBI group is more reliable than theta power under both blink rules (0.179 against 0.132, and 0.261 against 0.127). The criterion's partial case needs it to be less reliable. Both power values are also far from the paper's .68 and .85.

**The outcome is fragile**

The notes and the notebook's conclusion now say so, including the two points the verifier asked for. The partial case would be met:
- in seven of the ten runs;
- with the draws of A trials averaged;
- without session 2 of patient 3026, which has an outlying value of -27.8 dB.

In none of the ten runs are both power values within tolerance of the paper's.

**Proposals still standing:** none. This was the only one, and `proposed` is removed. All other outcomes are unchanged.

**Re-run:** every printed result matches the previous executed copy; only run times and a temporary file path differ. This run was on an Intel processor, while the two runs compared in round 2 were on AMD. The values quoted for this claim are the same on both, which supports the round 2 fix for results that differed between machines. I added this to the round 3 record.

The attempt record, the entry README, and the notebook's conclusion and summary are updated to match. The notebook's code was not changed.
