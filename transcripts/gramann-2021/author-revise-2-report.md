The round-2 revision of `gramann-2021-01` is finished: no outcome changed, and I proposed no changes. Both notebooks pass in a clean run (102 s and 45 min), `entry.py check` gives 0 errors, and nothing is committed.

## Outcomes
The count stays at 16 reproduced, 11 partially reproduced, 13 not reproduced and 3 blocked. The verifier agreed with 42 of 43.

**The one disagreement is `fig3-parietal-joyr`.** I kept it as partially reproduced and recorded the verifier's "not reproduced".
- **The verifier is right that the random draw of permutations decides it.** Only 38% of 200 repeated draws give partially reproduced; 62% give not reproduced.
- **An exact test gives partially reproduced, by the narrowest margin.** It uses all 4,096 sign patterns, so it has no random draw; 782 of 4,000 bins pass and 782 are needed.
- **Why I kept it:** the protocol uses the claim's own seed, and the exact test agrees with that seed.
- **How it is described now:** the text says the result is on the edge, that all four check seeds fail, and that it is no evidence about the paper's parietal source.

## Added
- **Permutation draws:** how often each Figure 3 outcome changes with the draw, separately from the clustering.
- **Plots:** the clusters the later claims actually use, and clearer plots of distance against velocity. I looked at the new and changed plots.
- **`fig2-occipital-physr-none`:** the missing shuffled-velocity test. No significant field lies within a single frequency band, so this "not reproduced" is weak evidence against the paper.
- **Two participants whose ICA stopped early:** leaving them out would turn `supp-rsa-eye` and `fig3-parietal-occipital-difference` into not reproduced.
- **Critical finding (repeated demographics):** the verifier agreed with the rating. The same file is in version 1.0.0, so both versions are now listed.

## Corrected
- I fixed the unsupported sentences the verifier listed in the notebooks, README and record, including two of my round-1 responses.
- I also fixed an error the verifier had not caught: the text misstated when the paper's significance threshold can mark a bin.

## Not done
- **Four more searches of 10,000 clusterings:** they would exceed the notebook time limit, so the spread at that size is still unknown.
- **Longer ICA for sub-06 and sub-12:** not run, so its effect on the clustering is untested.
- **Questions for a reader:** none added, because the verifier found no misreading in the claims file.
