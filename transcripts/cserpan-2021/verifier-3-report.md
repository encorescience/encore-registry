# Verifier report, round 3: cserpan-2021-01

The claims file has 21 claims. The attempt record has 21 outcomes, and one carries a `proposed` entry. I reviewed only that one.

| Claim | Outcome now | Proposed | Agree | My outcome if different | Reason |
|---|---|---|---|---|---|
| reliability-5min-worse-than-10min | reproduced | partially_reproduced | **Yes**, with `seed_sensitive: true` and `assumed: true` kept | none | The criterion uses "the readings adopted in the two claims this depends on". These are per pair for 5 min (cells 51, 54) and pooled for 10 min (cells 42, 43). Under the claim's seed they give P = 0.0062 but 8 patients at 100%, where 9 to 11 are within tolerance (cells 56, 57). Only the test holds, which the criterion calls partially reproduced. |

This changes my round-2 view. I accepted reproduced then because of the other seeds and the limit, while noting that the basis was inconsistent.

## Checks

**1. The numbers derive from the data.**
- Cells 56 and 57 compute both reliabilities from the deposited accepted events, using all runs with the odd interval dropped. The signed rank test is paired over the 26 patients with a 10-min value.
- The two cells agree for the proposed combination: lower in 16, equal in 7, higher in 3, P = 0.0062, 8 patients at 100%.
- The values in the proposal match these outputs.

**2. The choice was not made to reach the result.**
- The seed is a checksum of the claim's name (cell 1), so it was not picked.
- The combination follows from the criterion's wording and the two earlier claims. The change goes against the more favourable outcome.
- The per-pair reading was adopted for reliability-5min-age because it meets that criterion under its seed and the pooled reading does not. That criterion allows this, but the choice then carries over to this claim.
- Under the claims' own seeds, no single 5-min pooling gives reproduced for both claims:

| 5-min pooling | reliability-5min-age (cell 51) | This claim, 10 min pooled (cell 56) |
|---|---|---|
| Pooled | not reproduced (P = 0.080) | reproduced (9 patients) |
| Per pair | reproduced (P = 0.0451) | partially reproduced (8 patients) |

Keeping reproduced for both means using a different 5-min reading for each, which the criterion rules out.

**3. The criterion is applied as written.**
- The direction and P < 0.05 hold in every combination shown in cell 56. Only the count fails.
- The count is taken over all 30 patients. The paper's sentence is about all 30, so this is right. The criterion does not say so outright, and its "patients that have both" refers to the test.
- I found no misreading of the paper in this claim. The quote, P = 0.004 and the 10 cases match the text.

## The argument against the change

The claim's seed is not typical.
- The other four seeds give 9 patients (P = 0.0056 to 0.0096), and so does the limit of many permutations (P = 0.0056). All of these would be reproduced (cell 57).
- The count of 8 arises because patient 12 is at 96.4% and patient 13 at 0% in the same run. Over the 60 further seeds in cell 52, patient 12 falls below 100% in only 5.

I still agree with the change. The attempt lets the claim's seed decide reliability-5min-age, where that seed is the favourable one: per pair, 26 of 60 further seeds reproduce it. The same rule must hold where the seed is unfavourable. The notes should keep the other seeds and the limit visible, so that "partially reproduced" is not read as a stable failure.

## What must change with the outcome

Several statements are true only for the pooled reading of both lengths:

1. **`measured`** should be 8, not 9. The main result in the notes should be P = 0.0062, lower in 16, higher in 3.
2. **Deviation on the runs.** "Table 1's intervals give the same outcome" becomes false. With the proposed readings they give 11 patients and P = 0.0068 under the claim's seed, and 10 or 11 patients with P < 0.05 under all five seeds (cell 56, odd interval dropped). That is reproduced, so the outcome would also rest on using all deposited runs.
3. **Deviation on the percentile.** It says products are pooled "for both interval lengths". It should say per pair for 5 min and pooled for 10 min.
4. **Deviation on the odd interval.** "With it kept the outcome is the same" stays true: 8 patients, P = 0.0038 (cell 56).
5. **Counts of outcomes that change with the runs.** Each gains this claim:
   - Finding 1 and the Summary (cell 86): "six" becomes seven.
   - Cell 83: "two" reliability claims becomes three.
   - Cell 86: "the other three" that do not rest on the runs becomes two.
6. **Other text.** These need the new outcome:
   - the results in cell 58 and the table in cell 86
   - the bullet in cell 86 that limits per pair to "the 5-min claim on age"
   - the README row and its paragraph on this comparison
   - the reliability-5min-age deviation "The other reliability claims use the pooled one"

## Not checked

`docs/protocol.md` was not in my materials. I take the rule that the claim's seed decides the outcome from cell 54 and the record. My agreement depends on that rule. If the protocol lets the limit of many permutations decide instead, this claim would be reproduced. I did not re-run the notebook or download the dataset.
