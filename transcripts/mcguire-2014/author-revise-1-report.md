I've answered every point in the round-1 report and re-run the entry from clean: it passes in 41 minutes. All 39 tested outcomes match the record, and the entry check gives 0 errors. Nothing is committed.

## Outcomes
The tally is now 25 reproduced, 10 partially reproduced, 4 not reproduced and 3 blocked. One outcome changed:

- **`fig6b-residual-in-common-rois`: partially reproduced to reproduced.** I changed nothing in this analysis. The run the verifier saw gave p = 0.0078 for left parietal. This run, on a different type of processor, gives 0.0070, and the threshold is 0.0071.
- **Why I changed it:** the criterion is applied as written to the run of record. A new cell shifts the regions by a tenth of a voxel, and the criterion then holds in 5 of 7 positions. Round 2 should look at this one closely.

## Kept, but fragile
- **`fig2c-reward-learning` and `fig6a-residual-update-dmfc`:** both depend on my extra rule of also dropping the update that ends in an invalid placement. Under the plain rule the first would be partial and the second not reproduced. I kept the rule as a stated assumption, and the question to the authors now asks about it.
- **`figs5b-ppi-by-region`:** it passes only on the number of regions, with the fourth at p = 0.0498, and the regions are not the paper's.
- **`fig5c-individual-differences-reward`:** with the 6 mm spheres, it holds only with the BLOCK response shape.

## Added or corrected
- **New outputs:**
  - a comparison of the invalid-trial rules
  - outcomes of each map claim by response shape (HRF)
  - 9 mm spheres for every analysis of the common regions
  - the preprocessing checks that were computed but never printed
- **Inferior DMFC region (`fig6c`):** the search is now limited to rostral and inferior cingulate. The outcomes are the same, but it may still not be the paper's region.
- **`fig6a-residual-clusters-not-model-factors`:** the verdict now rests on the superior cluster alone.
- **Wording:** results on the common regions, especially the negative ones, now say they apply to the spheres, not to the paper's clusters.

## Not done
- **No comparison with FSL and AFNI:** they can't be installed in the locked environment.
- **No question for a reader:** the verifier found no misreading in the claims file.
