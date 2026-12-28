The claims file for `feierstein-2006` is ready for an attempt (`ready: true`), after corrections to 13 of its 39 claims.

**Checker:** `claims/feierstein-2006.yaml: 39 claims, 38 quotes, 1 statistical values, 0 problems`, both before and after my edits. I also read Figures 1, 3 to 9, S1, S2 and S4 from the rendered PDF.

**Changes**
- **`fig8b-outcome-selective`**: one reading of the denominator was impossible. Units modulated in the outcome epoch number at most about 408, fewer than the paper's 463. It is now units modulated in any epoch (about 473). I added the dependency on `epoch-modulation`.
- **`epoch-modulation`**: the ten-trial minimum was applied as if the paper stated it here, but the paper states it only for selectivity. Leaving out or keeping smaller trial types are now two readings.
- **Three multiple-odor claims (`multiodor-*`) and the header**: added an open detail, BLOCKS. The paper does not say whether the opening two-odor block enters these tests.
- **`fig6d-same-sign-both-directions`, `fig7a-no-correlation-with-bias`, `fig7bc-current-choice-only`**: paragraph numbers corrected to 5, 6 and 6.
- **`example-cells`**: added the Figure S2 neuron, which no claim covered, and the return-movement counts of Figure 4D. Figure 4D's 95 and 86 trials match Figure 5A's correct trials, although its legend says errors are included, so both counts are named.
- **`fig7bc-current-choice-only`, `figs4ab-example-cells`, `figs3-equal-water`**: the R2 formula, the reading of the unit names and the choice of test are now marked as not given by the paper.
- **`tetrode-yield`, `figs1-balanced-rate-changes`**: a source added for counting per session, and the description of the Figure S1B peaks corrected.

No expected value, tolerance, quote or claim id changed. The main findings all have claims, and none comes from outside the paper.

**Still open (recorded under `checks`)**
- The paper does not explain the 463 denominator, the 39 and 36 multiple-odor units, or why 40 units are jointly selective in one sentence and 36 in the next.
- The text gives 8 of 221 units whose best model includes past choices, but Figure 7B shows about 18. The claim keeps the text's number.
- The return-movement window, the position of the 250 ms windows and the SEM of the cross-validated R2 are undefined. The criteria name readings.
- The expected values for Figures 4C and 6D are counts of overlapping points read off the plots.
- The bounds for "roughly balanced" and "very little drift" are the file's own, and are marked so.

The temporary files (page images, a PDF library and my edit script) are still in `$TMPDIR`, because the cleanup command was blocked. Nothing was committed or pushed.
