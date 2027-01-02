The round-1 revision of `hemmerling-2023-01` is finished. `tools/entry.py all` ran the whole notebook in 54.7 minutes, and the check gives 0 errors. Every conclusion was compared with the executed outputs. Nothing is committed or pushed.

## Outcomes
The tally is now 12 reproduced, 12 partially, 4 not and 1 blocked.

| Claim | Before | Now | Why |
|---|---|---|---|
| `c7-most-active-segment` | not | partially | C7 now has the largest mean share, after the pulse fix below |
| `rostrocaudal-peak-c7` | not | partially | The verifier was right: the paper's own Figure S4 supports placing each slice in its most probable segment |
| `beta-peak-decreases-with-n` | reproduced | partially | Lower in 4 of 5 panels on the new numbers; two of five seeds would still give reproduced, so it is marked `seed_sensitive` |

The verifier's outcomes for the first and third rows were given on the old numbers.

**Disagreement kept:** `mvc-right-detectable-small-n` stays reproduced, where the verifier says partially. The first n participants decide every sample-size claim, and they meet the criterion. The result now calls this weak evidence, because random samples and 2D threshold-free cluster enhancement (TFCE) would both give partially.

## Errors corrected
- **Pulse detection:** in 13 of 52 scans the second bump of the pulse wave was counted as a beat. I fixed this and modelled all scans again, so every group-map number is new. I counted the 13 during development; the notebook says "about a quarter".
- **Dorsal-ventral line:** when the number of rows was even, the extra row went to the wrong side compared with the paper's drawing.
- **Slice height:** a small error in the target height moved slices by at most 0.33 voxel.

## Added
- **Sensitivity section:** it covers slice height, the Spinal Cord Toolbox's (SCT) own disc labels, image scaling, 15 s blocks and 2D TFCE.
- **Checks the verifier asked for:** pulse, in-plane alignment, session matching and mask versions, plus the map and leave-one-out test of the deactivated cluster.
- **Findings:** two new ones, on the form of the version 1.0.0 mask files and on the undescribed slice placement.
- **Verification record:** round 1 is recorded for all 29 claims.

## Main weakness
Six outcomes change if the slices are moved by 1 to 4 mm. The paper's data seem to lie higher in the template than mine, and most of the six would move closer to the paper if I raised the slices. I kept the height given by the discs, because changing it to match would be tuning to the result.

## Not done
- The left-hand force (MVC) values cannot be tested against this dataset.
- The maps were not compared with Figures 2 to 7 of the paper.
- Smaller samples were not run with scaled images or 15 s blocks.
- The notebook reads only one of the old mask files to its end; for the others it compares the first volume.

One read-only command, which printed a saved tool output, was denied by the permission system. I read the same text from my own copy, so nothing is missing.
