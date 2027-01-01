I re-ran the one answered question. Of the 12 claims it affects, 4 outcomes changed and 8 stayed the same. Overall, 21 claims are now reproduced, 5 partially and 9 not (before: 18, 4 and 13).

The entry is locked, passes its checks and ran cleanly in 42 minutes, and the handover package is built. I did not verify my own work, and nothing is committed or pushed.

## The question and its answer

**Question (`good-learners-34`):** does "accuracy > 60% across all three learning pairs" mean above 60% in each pair, or on the mean of the three pairs?

**Answer:** the reader changed the claims file to allow both readings: (a) each pair, and (b) the mean of the pairs. The count is judged under either. The other claims on good learners are run with both groups, and (b) is adopted as an assumption where the outcomes differ.

**Effect:** the main group grows from 19 to 31 good learners (the paper has 34). It is 32 if omitted trials are left out. The notebook runs both groups and ends with a table of outcomes by group.

## Outcomes of the affected claims

| Claim | Before | Now | Key result now |
|---|---|---|---|
| `good-learners-34` | not reproduced | **partially reproduced** | 31 or 32 by (b), 19 by (a) |
| `rf-shuffled-labels` | not reproduced | **reproduced** (A, S) | 54.4% and 57.6% (paper 52%, 56%) |
| `fig6d-random-region-last` | not reproduced | **reproduced** (A, S) | last and negative in both groups, but fragile |
| `figs4-no-delta-value-correlation` | not reproduced | **reproduced** (A) | largest coefficient -0.049, bound 0.055 |
| `fig6b-accuracy-good` | reproduced | reproduced (A) | 71.3%, AUC 0.749 (paper 70%, 0.76) |
| `rf-better-for-good-learners` | reproduced | reproduced (A) | gain of 2.4 points, was 6.8 |
| `rf-oob-matches-validation` | partially reproduced | partially reproduced (A, S) | three of four errors within tolerance, was one |
| `fig6c-uncertainty-tracks-delta-value` | reproduced | reproduced (A) | R2 0.350, was 0.363 |
| `fig6d-ranking-good` | not reproduced | not reproduced (A, S) | putamen now first, caudate fourth |
| `figs3b-ranking-all` | not reproduced | not reproduced (A, S) | OC still just below the FFA |
| `figs5a-removal-no-effect` | reproduced | reproduced (A) | largest drop 0.96 points |
| `figs5b-isolated-sets-lower` | reproduced | reproduced (A) | lower in 6 of 6 comparisons |

A = rests on an assumption. S = changes with the random seed; this is new for `rf-oob-matches-validation` and `fig6d-ranking-good`.

## What the verifier should look at

- **Three outcomes depend on the choice of group:** `rf-shuffled-labels`, `fig6d-random-region-last` and `figs4-no-delta-value-correlation` are all not reproduced with the 19 participants of reading (a).
- **`fig6d-random-region-last` is the weakest "reproduced":**
  - It is judged on one forest per group, as in the authors' script. That is a second assumption.
  - In good learners the control variable is negative in only 2 of 5 forests. Averaged over forests, the claim is only partially reproduced, and no seed reproduces it in full.
  - The earlier version of the notebook did not show this average; it does now.

I added three questions for the paper's authors to the record:
- How were the 34 good learners chosen?
- Does Figure 6d (right) rest on one forest?
- Is an "optimal" choice defined by the feedback scheme or by each participant's own learned values?
