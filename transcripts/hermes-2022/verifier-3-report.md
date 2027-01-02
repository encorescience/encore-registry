# Verifier report, round 3

One claim carries a `proposed` outcome in the attempt record: `fig2de-csf-maximum`. **I agree with the change to not_reproduced.**

| Claim id | Recorded now | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|---|
| fig2de-csf-maximum | partially_reproduced (assumed) | not_reproduced | yes | – | The criterion needs both voxels to be local maxima by [SIGN] at about time zero, and it names no partial outcome. One of two voxels meets it under reading (b) and none under (a), with either filter (cell 17). |

## Checks behind the decision

**The numbers derive from the data (cells 12 and 17).**
- The two voxels come from the coordinates in the claims file. Their curves are computed from the raw scan.
- With the code's filter, the computed curves equal the authors' deposited ones (largest difference 0.000).
- Both voxels are reliable, with R2 of 73.2 and 82.7.

**The criterion is applied as written (cell 17).** The table uses the main filter, where 20% of the cycle is 0.244 s. The code's filter gives the same calls.

| Voxel | Type by [SIGN] | Time | (a) within 0.1 s | (b) within 20% of the cycle |
|---|---|---|---|---|
| Subarachnoid | maximum | 0.20 s | fails | meets |
| Lateral ventricle | minimum (fall 3.307, rise 3.207) | 0.20 s, its lowest point | fails on type | fails on type |

- `extremum` in `brainbeat.py` follows the [SIGN] rule in the claims file. The claims file says that this rule also applies to the measured curves of Figure 2.
- The new count treats the two voxels correctly. Type and time must both pass, and each draw uses the same heartbeats for both voxels.

**The choice was not made to reach the result.**
- The rule, both readings and the voxels are fixed in the claims file. The proposal removes an assumption that the attempt had added in its own favor.
- The redraws of heartbeats do not decide the outcome. They show how firm it is.

## How firm the outcome is

These points do not change my answer, but they should stay beside the outcome.

- **The failure under (b) rests on a near tie.** The rule calls the ventricle voxel a maximum in 42.6% of draws. Both voxels pass together in 36.7% of draws under (b) and 18.5% under (a) (cell 17).
- **The ventricle voxel does peak where the paper says.** Its highest point is at 0 s in at least 95% of draws, and the plot in cell 17 shows a clear peak there. The outcome means that the criterion is not met. It does not show that the paper's description of this voxel is wrong.
- **The failure under (a) does not depend on the ventricle voxel's type.** The subarachnoid peak at 0.20 s lies outside 0.1 s. Had the ventricle voxel been called a maximum, the claim would pass under (b) only.

## The text of the proposal

The reason in the record and the conclusion in cell 18 match the output of cell 17. They also state the case against the change fairly. The Discussion passage quoted in cell 18 is in the paper. I found no misreading of the paper in this claim's entry in the claims file.

Two small points, neither affecting the outcome:
- The joint shares (36.7% and 18.5%) come from the claim's own seed only, and the text does not say so. The ventricle voxel's own share varies from 38.8 to 43.3% over the five seeds, so the joint share may also move by a few points.
- "The paper names no rule for Figure 2" is right for a computable rule. The Discussion does describe a minimum as a rapid decline followed by a slow increase, and a maximum as the opposite. [SIGN] is a reasonable form of that description. Cell 18 quotes the passage.

## If the change is accepted

- **Counts:** the record now holds 41 outcomes: 30 reproduced, 8 partially reproduced, 1 not reproduced and 2 blocked. They would become 30, 7, 2 and 2.
- **Text to update:** the outcome and notes in the record, cell 18, the count and the row in cell 153, and the README row. All of these still describe the change as proposed.
- **Assumption:** `assumed: true` and the deviation that begins "Assumed, that a voxel with its peak at time zero…" should be removed, because the new outcome does not rest on that assumption. The note that the failure depends on the rule should stay.
