The round-1 revision of `jernigan-2026-02` is finished. The entry re-ran cleanly from a fresh environment (371 s), and its checks report 0 errors. The outcomes are now 11 reproduced, 10 partially reproduced, 9 not reproduced and 15 blocked. Nothing is committed.

## Outcomes changed
All five now match the verifier's outcome.

| Claim | Was | Now | Why |
|---|---|---|---|
| `data-s1-unit-link` | not reproduced | partial | 80% and 75% of the table's unit numbers exist in the files, which meets the letter of the criterion; most of them name a different unit |
| `figs5-tip-of-shank` | not reproduced | partial | with the tip at the deep end, set 1 holds (32 of 45 selective units in the last quarter of the shank); set 2 fails |
| `figs3a-silhouette-selective-broad` | not reproduced | partial | the spread across neuropils holds; the 24% share does not |
| `figs6b-scramble-lateral` | not reproduced | partial | the part on shapes holds; the similar proportion does not |
| `scramble-mantel-null` | reproduced | partial | the null holds, but there is no correlation for it to remove |

## Corrected or added
- **Face space:** my own substitute is replaced by the procedure of the paper's reference 31 ([Tumulty et al. 2023](https://doi.org/10.1016/j.cub.2023.11.032), read from [this copy](https://par.nsf.gov/servlets/purl/10535808)). I also ran 17 other face distance matrices. None changes an outcome, and the results are worded as conditional on the space.
- **Body labels:** they match the image names in all 17 set 1 files, and the images themselves in the three files checked. Body variation is above chance in 27 of 33 cells here, but in none using the preprint's Table S2 values.
- **Face-against-body test:** it favours faces even with no effect. Shuffled data give a median F near 3.2, against 3.75 in Table S2.
- **Unit link:** about half of deliberately mismatched units pass my acceptance rule, and the notes now say so. Leaving out the three doubtful wasp cells changes no outcome, except that the set 1 counts behind `fig2g-localization-set1` and `wasp-cell-count` drop below tolerance.
- **Other requests:** I added the peak-window variants, further spline fits and per-bin means, the set 2 correlation, ties, and the preprint's list of set 3 units. The unsupported claim about unit order is gone.
- **New data finding (major):** in seven set 1 files the electrode locations are scattered along the shank and disagree with the published neuropils.
- **New findings about the paper:** three are added, covering the test bias, the body-context population and the missing face distances.

## Questions for a reader
Both are in `questions/jernigan-2026.yaml`:
1. Which end of the shank is the tip?
2. Should the body-context population be chosen by silhouette index? That gives 53 units and matches all three F values; the front wasp index gives 20 units and does not.

## Not done
- **patternize and mgcv:** I did not run the R packages. The notebook uses Python equivalents, recorded as deviations.
- **Table S2's body values:** I tried several groupings and could not reproduce them, so this is a question for the paper's authors.
- **Sets 3 and 4:** I did not recompute unit positions from the raw voltage. The verifier noted this would not be the paper's own unit selection, so those claims stay blocked.
