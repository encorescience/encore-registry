The answer to the verifier's round 1 report on `larosa-2025-01` is done. The final clean run passes with 0 errors in 692 s, and the record validates against the schema. Nothing is committed or pushed.

## Outcomes
One outcome changed. `fig4b-stressed-more-escapes` goes from blocked to **not reproduced, resting on an assumption**, as the verifier asked. All eight readings in the claims file fail, and the same kind of rule is accepted for approaches. The rule hardly follows the paper's own escape scores (controls leave first in 43 to 63% of bouts, 11% in the paper), so this is weak evidence against the paper, and the text says so.

The totals are now 22 reproduced, 2 partially reproduced, 6 not reproduced and 8 blocked. They match the verifier's table; its header sentence says 21, 3, 6 and 8, which does not match that table.

## Added or corrected
- **Interaction test window:** every claim is now tested on the sessions as marked and on the first 150 s, and four outcomes differ between the two. The bout result of Figure 4A is now described as confounded by session length.
- **Matching of neurons across sessions:**
  - I added a test on made-up sessions, the rotations used, the 30 degree search, overlays and a comparison with the paper's values per mouse.
  - The agreement per mouse is weak, so the three reactivation outcomes cannot be separated from the matching.
- **Zone times:** they now stand beside the paper's TopScan times, which they follow weakly (rank correlation 0.25 to 0.46).
- **Ensemble size (Figure 3C):** the conclusion says that the authors' own rule reproduces the figure.
- **10% ensemble:** the main test now uses all 72 recordings; the outcome is the same.
- **Spatial information:** the mismatch is explained, and 68 of 69 cohousing recordings now match the paper's table. The last looks like a slipped decimal in the paper's supplement.
- **Shuffle test:** the count is now stable at 44 of 69. It was 44 or 45 depending on rounding.
- **Record:** the round is under `verifications` with 38 results, and three new findings on the paper's supplement are at the end. The README is updated.

## Not done
- **CellReg itself was not run**, as it needs MATLAB. The Python rewrite stays, with its limits stated.
- **Recordings still count as independent** in the deciding tests, as the paper and the criteria have it. Results with one value per mouse are shown, and the summary names those that lose significance.
- **No reader question was filed**, as the verifier found no misreading that changes a test.
