The round-1 revision is finished. Two outcomes changed, both to not reproduced, and I kept one outcome the verifier disagrees with. The clean run passed in 16 minutes, the entry check gives 0 errors, and every conclusion matches the new numbers. Nothing is committed or pushed.

The 30 claims now stand at 9 reproduced, 5 partially reproduced, 8 not reproduced and 8 blocked.

## Outcomes that changed
The verifier's main objection was right. Where a PPA section had no localizer voxels, my rule used the whole anatomical section, but the paper uses only significant voxels. This affected 9 of the 15 most anterior sections on the left. A section now needs at least 10 voxels significant in the localizer at p < .05, or it is left out for that participant.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig3a-lh-pattern-gradient` | partially reproduced | not reproduced | trend and interaction both p = .24 |
| `gradient-individual-participants` | reproduced | not reproduced | 9 of 14 participants show the trend (p = .21) |

- **When the rule was fixed:** I set it from voxel counts, before computing results with it but after seeing the old rule's results. The notebook says so and keeps the old rule as a variant.
- **Seed sensitivity:** both changed outcomes depend on the registration seed. `fig3b-cumulative-extent` is still reproduced, but now depends on the seed too.

## Disagreement kept
The verifier would give `fig3a-gradient-within-halves` partially reproduced. I kept reproduced because the protocol takes the claim's own seed. The conclusion now calls the evidence weak and gives the result for each seed.

## Added
- Threshold and voxel count for every section.
- Two other ways to weigh `sub-01`'s cut-off run. The left PPA effect depends on that participant, not on the cut-off run.
- Outcome counts over every combination of the open readings. Three more outcomes are now marked as resting on an assumption.
- Region overlays, peak coordinates, unthresholded group maps and motion plots.

## Corrected
- I had written that no SPID voxel passes the FDR. One does, but it fails the cluster-size minimum.
- The "PPA" label reaches the occipital pole. Leaving those voxels out, `fig2b-sp-above-na` and `pattern-scenes-over-objects` would be fully reproduced. I added that variant after seeing the results, so it decides nothing. It is now a question for the paper's authors.

## Not done
- **Paper's own labelling procedure:** its references 49 and 50 are not in the supplied text.
- **Two group-map readings:** they cannot change an outcome, because the SPID map is empty.
- **Figures 1 to 3, S1 Fig and S1 Table:** the images were not supplied, so they could not be compared.
- **Question for a reader:** none added, as the verifier found no misreading of the paper in the claims file.
