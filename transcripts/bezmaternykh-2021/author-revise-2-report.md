The round 2 revision is finished. The re-run passed in 57 minutes and `tools/entry.py check` reports 0 errors. I checked every conclusion and note against the new outputs. Nothing is committed.

## Outcomes
No outcome changed, and none is proposed for change: 5 reproduced, 5 partially reproduced and 37 not reproduced. The verifier agreed with all 47.

`s1-components` is now marked as resting on an assumption, because only one of its four readings gives "reproduced". That makes 25 assumed outcomes.

## Added
- **Tissue rule:** the signed rule is now listed as an assumption for `s1-components`, `s2-decrease-untreated-increase-treated` and `no-result-survives-correction`. The outcome under each rule is printed for the last two; it was already shown for `s1-components`. With absolute correlations, `s2-decrease-untreated-increase-treated` would be not reproduced in the main reading.
- **No time shift:** every pair and correlation claim now prints its outcome without a shift. This variant would change seven main-reading outcomes. One of them, `s2-tr-ic1-ic3`, would go from reproduced to not reproduced (p = 0.065), which the verifier had not listed.
- **Smaller outputs:**
  - reading counts by route
  - the brain slice shown for each component
  - a comparison of every voxel of the two recordings in finding 3
  - the t computed from the paper's printed values for pair 11-17

## Corrected
- **Verifier's text points:** all are fixed. They covered which route missed IC12, IC14 and IC17, what the normalisation route decides, the chance comparison, why two study 2 components are matched by region, the running time, sub-45 and the unclear sentences.
- **Same outcome, opposite change:** four conclusions now say that the change by the direct route has the opposite sign.
- **Round 1 labels:** B1 to B6 are now explained in the record.

## Findings
The verifier agreed that finding 1 is `critical`, and this is recorded. Finding 2 stays `major`, and its statement now gives the reason.

## Not done
- **GIFT or FNC toolbox comparison:** both need MATLAB, and the FNC toolbox is no longer available. It stays a declared limit that the missing components may come from this pipeline.
- **Reader question:** none was added, since the verifier found no misreading that changes an outcome.

The last digit of a few p-values changes between runs, so I quote those I found with fewer decimals.
