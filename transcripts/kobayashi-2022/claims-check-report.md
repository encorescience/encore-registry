`claims/kobayashi-2022.yaml` is ready for an attempt (`ready: true`). I corrected four criteria and notes. No statement, number, tolerance, quote, source or id changed.

**Checker result**
- **Supplied text:** `25 claims, 24 quotes, 38 statistical values, 35 problems`. There are no schema errors. All 35 problems are "not found" lines for quotes and P values from the SI legends, which the `.txt` does not contain.
- **With the SI added:** 0 problems. I ran it again with the SI legend passages transcribed from the PDF into a temporary file, and also checked them by eye against the PDF.

I also read the linked OSF code file, whose sha256 matches the one recorded, and the file describes it correctly. I did not open the OSF data folder or the dataset.

**Changes**
- **Opening comment, tail of the test:** it said all printed P values are one-tailed. The evidence covers only the unequal trials, so the statement is now limited to them.
- **`figs2c-equity-warmth-competence`** (also used by `figs2d-equity-by-payoff`): the criterion now notes that the printed P values (.009 and .022) equal two-tailed t-test values for the printed r. This does not settle the tail, so both readings stay.
- **`fig2b-ofc-trait` (Method R):** the Methods' term "cluster-level permutation test" had been left out. I added it, and the criterion says the corrected TFCE P decides.
- **`disc-no-mpfc-trait`:** the criterion now says what follows if its two region definitions disagree.

**Still open** (recorded under `checks`)
- **Searchlight analysis:** the paper does not give the distance used for character count, the covariance shrinkage, the gray-matter and group masks, or how close a cluster must be to a printed peak. The file names its choices as assumptions or readings.
- **Medial prefrontal cortex and hippocampus:** the paper does not bound either region or name an atlas. The Harvard-Oxford labels are an assumption.
- **Payoff 14-6 in Figure S2a:** its printed values are identical to those for all advantageous trials together, which may be a copying error in the paper. The expected value stays as printed.

Each of the paper's main findings has a claim, and no claim comes from another source. Nothing was committed or pushed.
