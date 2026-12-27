The round 1 revision of `nurminen-2026-01` is finished. `python tools/entry.py all entries/nurminen-2026` passes on the final files (16 and 12 minutes). I checked the numbers in the conclusions and notes against the executed output. Nothing is committed.

## Outcomes
The totals are now 22 reproduced, 24 partially reproduced and 7 not reproduced (before: 23, 23 and 7).

- **Changed:** `fig5ab-shared-variance-falls-to-rf` goes from reproduced to partially reproduced. The legend of Figure 5A normalizes only the diameter, so I now average shared variance without dividing by its value at the receptive field (RF). This is recorded as an assumption.
- **Kept, disagreement recorded:** the verifier would call these three reproduced:
  - `fig2d-near-surround-lowers-ig` (not reproduced)
  - `su-fano-falls-to-rf-in-most-units` (partially reproduced)
  - `fig5g-size-at-lowest-shared-variance` (partially reproduced)
- **New flag:** `su-near-surround-lowers-fano` is now marked as seed sensitive.

My original text and the verifier's copy differed because the same seed ends in different fits on different processors. The linear-algebra kernel is now fixed.

## Weak results
- **Best of five starts:** I first planned to take outcomes from the lowest-error fit of five starts. After seeing results both ways, I kept the single start, because the protocol asks for the claim's own seed. With the lowest-error fits, four outcomes would change:
  - `fig2b-ig-minimum-at-2rf` to not reproduced
  - `fig5f-far-surround-lowers-ig-shared-variance`, `fig5f-far-surround-sg-g-unchanged` and `fig5g-size-at-lowest-shared-variance` to reproduced
- **Failed rate fits:** `fig2d` would be reproduced without the two units whose rate fit does not converge. I kept them because the authors' own table has fits for them.

## Added or corrected
- **Mean matching:** units are now resampled too. The paper's test gives p < 0.05 in 96 to 100% of comparisons that have no real difference.
- **Amplification control:** it now matches the test, and finds an "increase" in 90% of units without a stimulus, against 57% with one.
- **Cross-validation:** folds are the same for every number of dimensions, and the error table is printed.
- **Other checks:** I added a check of the median test, a comparison of the rate-fit limits, more variants, and the 3-spike sample of single units.
- **Text and record:** the eye-movement text and trial numbers are corrected. Conclusions now give the outcome in the code's analysis window. The record has three new findings and the verification round for all 53 claims.

## Not done
- `fig3b` has no single-count or slope variant, and mean matching has no slope variant, because those measures do not fit the sliding-window analyses.
- The comparison without failed fits was not run for the three mean-matched Fano-factor claims or `fig3c`.
- I filed no question about the claims file, since the verifier found no misreading that changes an outcome.
