# Round 1 revision: freedberg-2020-01

**No outcome changed: 5 reproduced, 8 partially reproduced, 3 not reproduced, none blocked.** The verifier agreed with all 16. The full run passed in 33 minutes, `check` gives 0 errors, and I committed nothing.

## The main correction
The 44 lost review-by-eye entries came from a bug in my ICA code. The covariance was summed in single precision, so round 2 kept up to five components of rounding noise per recording. How many it kept depended on the processor, which is also why the text had gone stale.

- **Fix:** it is now summed in double precision, and round 2 has the expected number of components in every recording.
- **Stability:** I re-ran four participants with a different processor setting. No combination changed its outcome in the nine claims checked.
- **Review by eye:** I matched its 185 entries to the corrected components by map and time course, without judging them again.
    - 137 are found and applied.
    - 47 were rounding noise.
    - One had no single counterpart and was dropped.
- **Effect:** no outcome depends on the review by eye any more; the verifier found three that did.

## What else changed
- **Seed sensitivity:** `fig5-repeatability-duration` and `fig6-no-common-early-epoch` are now marked as depending on the random seed. `fig6-rise-onsets` no longer is, and `hjorth-does-not-change-results` still is.
- **Weak support:** the number of passing combinations now stands beside each such outcome. Four rest on very few of the 64:

| Claim | Combinations |
|---|---|
| `fig6-similarity-decay` | 1 |
| `fig6-common-epochs` | 2 |
| `fig6-m1-dlpfc-dissimilar-until-112` | 2 |
| `fig6-rise-onsets` | 4 |

- **Round 1 of ICA:** the text now names the outcomes that depend on which components round 1 rejects. After the fix there are four, not the verifier's five:
    - `fig1-sham-lower-amplitude` would be reproduced.
    - `fig6-early-similarity-by-comparison` and `fig6-m1-dlpfc-dissimilar-until-112` would be partially reproduced.
    - `fig6-rise-onsets` would not be reproduced.
- **Raw kurtosis:** I ran the similarity analysis with this reading. It would lose `fig6-common-epochs`, `fig6-rise-onsets` and `fig6-similarity-decay`, so this choice matters more than the verifier thought.
- **Smaller fixes:**
    - A combination with no M1-DLPFC cluster now counts as not reproduced.
    - The note on zero differences is corrected.
    - `fig1-active-amplitude` is marked as resting on an assumption.
- **Outputs added for the verifier:**
    - channels removed in each recording
    - artifact size at each electrode, which fits the M1/PPC and active/sham labels
    - each participant's average before and after each ICA round
    - maps, time courses and spectra of the reviewed components

## Not done
- **Summed p-values still decide:** the claims file requires that test, so the usual summed statistic stays a variant.
- **No new reader question:** the verifier's point about round 1 had already been put to a reader, who left the claims file as it is.
- **Raw kurtosis is incomplete:** it was not run for the amplitudes, the maps or the Hjorth claim.
- **Matching is not in the notebook:** I matched the old review entries to the new components while preparing. The notebook says so and shows the result.
