`claims/scarano-2023.yaml` is ready for an attempt (`ready: true`). I checked it against the main text, Figures 1 to 4, Supplementary Figures 1, 5, 6 and 7, the supplement's legends, and the model code at commit c07d766. I did not look at the dataset.

**Checker:** `claims/scarano-2023.yaml: 32 claims, 32 quotes, 19 statistical values, 0 problems`

**Coverage:** every main finding has a claim, and no claim comes from outside the paper. No ids, expected values, tolerances or recorded statistics needed changing.

## Changes
- **Header, EAG normalization:** one bee's solvent response in Supplementary Fig. 1a is about -1.9 µV. Adding 1 still leaves a negative divisor, which flips that bee's ranks. The paper doesn't say how it handled this, so two readings are now named for the claims without IAA.
- **Header, model averaging window:** the notebook averages from 0.6 s before odour onset to 2.4 s after it, but the paper says it averages over the odour presentation. The paper's window is kept, and the notebook's is a variant.
- **Six model claims:** the file said the published run's output is not deposited, but the notebooks keep some printed values. The header and `where` fields now say so.
- **`fig3a-geosmin-low-response-map`:** the statement now follows the paper's wording, "various" glomeruli and inhibition in "at least" three.
- **`fig3a-glomerulus-28-not-significant`:** some outcomes were undefined, and they now count as partial.
- **`figs1f-mixture-below-sum`:** the bound for a partial outcome is marked as the file's own.
- **`fig4b-model-orn-mixture-suppression`:** the statement claimed more than the paper, which reports only commonalities with the EAG. One comparison is within 1%, so it now goes by the majority of ten seeds.
- **`figs6-monotonicity-width-correlation`:** the seed comparison was worded wrongly and is fixed. It also notes that the notebook's R values (0.775 and 0.783) differ in size from the legend's (-0.802 and -0.862).

## Still open
All of these are recorded in the file:
- The Methods give 48 bees per group, but the Figure 1 legend gives 48 dyads; the file uses dyads.
- The printed stinging p-values match uncorrected ones, although the paper says they are FDR-corrected.
- The paper doesn't say which imaging tests the FDR correction covers, or explain the sign of t for geosmin 10^-6 against 10^-3.
- The paper gives no threshold for a "responding" glomerulus. This makes `fig3a-geosmin-broader-than-floral` the weakest criterion, because its bar could fall close to zero.
- Several bounds are the file's own, because the paper judges those findings by eye.

My temporary downloads are still in `/tmp/claude-1001` (`p`, `c`, `s1.png`, `a.py`, `e.py`), because the cleanup command was denied. They are outside the repository, and nothing was committed or pushed.
