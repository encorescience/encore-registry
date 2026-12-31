The round-1 revision is finished. The verifier's doubt about where the DRN mask sat exposed a real registration error, so I corrected it and recomputed every regional and voxel-wise result. The entry's clean run passes in 35 minutes, `entry.py check` gives 0 errors, and all 22 conclusions match the record. Nothing is committed or pushed.

**The error**
- The optic fibre, which the registration doesn't use, is visible in the anatomical scans. It showed that ANTs' affine fit had stretched the template front to back.
- Two sessions, 572-8 (fluoxetine) and 647-1 (restraint), were about four slices off.
- A size-preserving linear fit replaces it. The fibre now ends at the top of the atlas DRN in 49 of 51 sessions. The exceptions are 573-1, whose images miss part of the DRN, and 652-1, whose anatomical scan has dark vessels.

**Outcomes changed**

| Claim | Before | Now | Why |
|---|---|---|---|
| `figs9e-no-response-without-chr2` | not reproduced | reproduced | No region is significant under any of the five registrations. |
| `figs12e-htr2c-correlation` | reproduced | partially reproduced | It explains 36.1% of the variance, above the 33.9% limit. |

- **Totals:** 11 reproduced, 8 partially reproduced, 2 not reproduced and 13 blocked.
- **`fig2a-adaptation`:** still reproduced, but now in the short protocol, which the claims file favours (2.70 to 1.65%).
- **`fig5b-fluoxetine-voxelwise`:** still reproduced, but marked seed-sensitive. Its peri-hippocampal part is one voxel, and none under one registration.

**Added**
- **DRN checks:** the fibre overlay for each session, DRN results in the fibre's slice alone, counts of DRN voxels tested, and a DRN trace test that doesn't use the response model.
- **Rebound:** values per mouse, a baseline before the first block, and a synthetic check. The claim now rests on the long protocol. Against the earlier baseline the overshoot is not significant (p = 0.684).
- **Other outputs:** the missing readings under all five registrations, the literal result for `figs14-normalised-no-difference` (not reproduced) beside its blocked status, and BROCCOLI source lines in the helper.
- **Records:** one new minor finding (session 573-1's coverage) and two questions for a reader in `questions/grandjean-2019.yaml`.

**Not done, and why**
- **`fig5c-fluoxetine-regions`** stays not reproduced, with the disagreement recorded. The verifier would accept the one reading that passes, but the protocol asks for the reading the paper best supports. The passing reading also counts two differences from the same scan as independent.
- **Motion radius** stays open, as nothing in the paper fixes it. It is a question for the authors.
- **Response model** is unchanged, because it follows the claims file.

Round 2 should look closely at the new registration, since every regional number depends on it.
