The round 2 revision of `feng-2021-01` is finished. No outcome changed: still 18 reproduced, 11 partially reproduced and 10 not reproduced. One change is proposed for a third round. The full run passed (21 minutes), the entry check gives 0 errors, and I checked the numbers in the conclusions against the new outputs. Nothing is committed.

**Proposed change**
- **`fig4c-ii-correlation-grows`, from partially reproduced to reproduced.** The verifier asked why this claim is not judged on the single reading used for the other two Figure 4C claims. I found no reason in the criterion. On that reading the correlation grows in both regions (0.125 to 0.472 and 0.303 to 0.411).
- **Across all readings:** it grows in both regions in 34 of 48.
- **Against the change:** the growth is uncertain. The bootstrap interval for the left IFG is -0.31 to +0.47. The proposal says so.

**Corrected**
- All 12 sentences the verifier listed, and every number left over from an earlier run, in the conclusions, notes, measured values and round 1 responses.
- `fig3b-feedback-group-by-block` now says that the permutation extent decides the outcome, and what the two other tests alone would give. The regions left under each of the five seeds are printed (5 to 8 of 9).
- The question to the authors on contrast weights gave the wrong range of regions for the other contrasts. I found and fixed this myself.

**Added**
- **Wider group mask (54+):** the notebook, helper and record now state that missing participants are filled with their group's mean. I repeated all 284 rows that use this mask, counting only participants with data. The number of regions found changes in 7 rows, and no outcome rests on any of them. The new code matches direct model fits on synthetic data.
- **Round 2 record:** all 39 claims are entered, with the verifier's reasons and my replies.

**Not done, and why**
- **Question for a reader:** none filed, because the verifier found no misreading that changes an outcome.
- **Critical findings:** none to record, because no finding is rated critical.
- **Supplement:** it was never supplied, so the strategy model forms stay assumed and the gap to the deposited fits stays unexplained.
- **Assumption flag:** left off the four Figure 5 and 6 claims the verifier named. It called this acceptable, as no model changes those outcomes.
