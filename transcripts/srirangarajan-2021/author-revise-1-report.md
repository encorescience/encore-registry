The round 1 revision is finished, and two of the 28 outcomes changed, both to not reproduced. The final clean run passed in 37 minutes, `entry.py check` gives 0 errors, and the conclusions match that run's numbers. Nothing is committed.

## Outcomes
There are now 20 reproduced, 4 partially, 3 not reproduced and 1 blocked. In round 1 it was 21, 5, 1 and 1, and the verifier agreed with all of them.

| Claim | Before | Now | Reason |
|---|---|---|---|
| `fig3a-nacc-effect-size` | partially | not reproduced | p = 0.195; no reading, seed or variant gets below 0.05 |
| `fig5-acme` | reproduced | not reproduced | p = 0.057, just short; some simulation seeds and readings fall below 0.05 |

**Cause:** the verifier asked for a check of registration to MNI space, and it exposed a fault in my alignment. Sub-10 was badly misplaced and the other subjects were 2 to 3 mm off. Fixing it changed most imaging numbers, so the numbers the verifier reviewed are no longer the current ones.

**For round 2 to look at:**
- **Alignment:** I chose the fix on image agreement and seed stability, but I had already seen results from earlier versions. The record says so.
- **`figs3-scan-effect-persists`:** it stays reproduced, but now only with per-run effect size as the outcome (p = 0.003). On the contrast used in round 1 it would fail (p = 0.15). I made this change after seeing the results, and the claim is now marked as resting on an assumption.
- **Seed sensitivity:** `order-effects` and `tables2-nacc-activity` are now marked seed sensitive.

## Added or corrected
- **New outputs:**
  - registration check
  - NAcc time courses beside the authors'
  - a variant without regridding
  - listed slice times for all three protocols
  - the full grid of mediation readings by seed
  - the mediation code run on the authors' table, where it gives the paper's -0.046
- **Corrections:** the subject match count (11 of 12), slice timing of the first 12 s, and clearer wording on the MPFC and filtering results.
- **Question on the claims file:** the printed MPFC effect sizes come from hits minus misses, not the contrast the criterion uses. This is in `questions/srirangarajan-2021.yaml`.
- **Record:** the round is logged for all 28 claims, three findings are updated, and one is added at the end about Figure S3B.

## Not done
- **Paper figures:** no visual comparison, because the images were not supplied.
- **`meta-peak-location`:** it stays blocked as `other`, not the verifier's `data_missing`, which the protocol does not allow for this claim.
- **Remaining NAcc difference:** the response to +$5 at MB8 is still higher than published. The authors' mask, smoothing and filter can't be told apart without their images.
