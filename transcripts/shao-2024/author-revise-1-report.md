The round-1 revision of `shao-2024-01` is done. One outcome changed, the full re-run passed in 47 minutes, and the entry's checks report 0 errors. The record now has 19 claims reproduced, 17 partially reproduced and 3 not reproduced. Nothing is committed.

## Outcome changed
`fig1d-gm-cbf-higher-in-females` goes from partially reproduced to **reproduced**. My code rejected any model that also held an age x sex term, which the criterion does not ask for.

Read as worded, 4 of 24 readings hold. This is fragile: over the five seeds 4, 0, 1, 1 and 1 readings hold. It is marked as resting on an assumption and as seed sensitive.

The verifier's table agreed with all 39 original outcomes, including this one, so round 2 should look at it closely.

## Corrected
- **A false statement of mine:** the entry said the adopted MARS readings were fixed before any result was seen. The author transcript shows trial fits on the real gray matter data came first. This is corrected in `claims.py`, the notebook and the record.
- **Mask for the voxel-wise claims:** the reason is now stated, along with the fact that it was chosen after both results were seen.
- **Slope rule:** requiring both sexes' slopes to match is now a stated assumption on three claims, with the alternatives shown.
- **Brain maps:** the gray anatomical background of the T maps was blank and now shows.

## Added
- **Sex differences averaged over ages:** in gray matter they match the paper in all 24 readings, for both ATT and CBF. They are not the criterion's sex term, so they decide nothing.
- **Age groups split at 63/64:** no outcome changes, and the putamen gets weaker (p = 0.12).
- **Frontal overlap by label (Figure 5B):** it holds with the inferior frontal gyrus alone.
- **The five scans where CBF does not follow gray matter:** the maps are not misplaced.
- **Results without the odd data:** one result moves. Without the six scans of race code 0, Figure 5B finds two of three regions.
- **An independent MARS program (`mars-earth`, a new pinned dependency):** it finds no age x sex term for ATT in any region, where my code finds one in 11 of 14. Failures of the free models are therefore weak evidence against the paper.

## Not done
- **Comparison with SAS:** it cannot be run here.
- **Which brain volume is right:** the supplied and estimated volumes disagree mainly in 26 scans, and I could not settle which is wrong. The voxel-wise region counts are the same with either.
- **Questions for a reader:** none, since neither the verifier nor I found a place where the claims file misreads the paper.
