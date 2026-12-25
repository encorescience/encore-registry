I wrote `claims/gardner-2022.yaml`. The quote checker reports 27 claims, 27 quotes, 19 statistical values and 0 problems.

**Text read:** the version of record, open access, as Europe PMC serves it (PMC8810387, JATS XML flattened). That covers the main text, the figure and Extended Data legends, and the Methods. I also read the one supplement, `41586_2021_4268_MOESM1_ESM.pdf`: per-cell tuning plots and the Supplementary Methods on the six principal components and on persistent cohomology.

**Code:** the paper's Code availability statement points to figshare 16764508, but all six versions of that deposit hold only data files. The analysis code is in the authors' GitHub repository, erikher/GridCellTorus at commit ce920c1. Its README cites the paper, but the paper does not link it. I recorded that it differs from the Methods in two places: it uses k = 1,000 for the denoising step where the Methods say 1,500, and it only computes bars up to dimension 1. Both are named as variants.

**Dataset mismatch:** EBRAINS R5FR-EDG is the deposit for Vollan et al. 2025, from the same lab. Nothing I read maps this paper's rats Q, R and S to it, so the author has to establish whether those recordings are in it. The opening comment says this.

**Claims:** 27, all quoted, and every one has a criterion. 15 have expected values; tolerances follow the paper's s.e.m. where it gives one, and 10% otherwise. 10 record statistics: the shuffle tests (P < 0.001), the per-module Wilcoxon signed-rank tests, and the Kruskal–Wallis and Dunn tests. One claim, the simulated CAN models and ideal tori, is `data: with_inputs`.

**Details the paper leaves open, with the readings named:**
- **Torus bar count:** either exactly the toroidal bars (one 0D, two 1D, one 2D) exceed the shuffle maximum, or at least those do.
- **Number of WW modules with a torus:** read as all six.
- **"Sharp drop" after the sixth principal component:** the largest absolute decrease between consecutive components, or the largest ratio.
- **GLM fold construction:** contiguous thirds or interleaved samples.
- **GLM module count:** the sentence says 5 of 6 in each environment; the listed statistics give 6 of 6 in OF and 5 of 6 in WW.
- **Common parametrization values (16.0°, r = 0.95):** the mean over both mappings, the OF mapping alone, or the WW mapping alone.
- **Shuffle for sleep information content:** not in the Methods or the code. Readings are a random time rotation or a permutation across bins, judged against either the 95th percentile or the mean of the shuffles. Also whether the modules counted are only those with a torus or all of them.
- **R1 in SWS:** the text leaves it out; the code uses its bursty cells. The code's version is a variant.
- **Which 618 cells (grid-score comparison):** pure grid cells of the WW recordings (619 by the Fig. 2 counts), or pure and conjunctive.
- **Extended Data Fig. 8d values:** R1 cells only (as the text says) or all modules pooled (as the legend's counts suggest), and whether T and N cells are decoded on the bursty-cell torus or the module's own torus.
- **Autocorrelogram window and smoothing** for the cell classes, and ToMATo's merge threshold.
- **Peak-count smoothing width:** every width from 1 to 10 bins; "vast majority" read as at least 80%.
- **Rate binning for SWS pairwise correlations.**
- **DBSCAN eps:** each value from 0.6 to 1.0.
- **Which R2 day the 0.67 m and 0.72 m rhombus sides come from.**

**Thresholds I chose, marked as assumptions** (the paper reports no measure for these): spike width differing by class, the SWS correlation structure within classes, the T-cell ring matching head direction, "consistent" rhombus geometry across conditions, and bar clarity in the noiseless simulations.

**Missing from the paper:** no text or Methods are missing. Three tables appear only as images and no PDF of the main paper was available, so I could not read them and no claim uses their numbers: Extended Data Fig. 2g (cell counts per module), 5e (rhombus sides and angles) and 9C (sleep times). The code the paper says is on figshare is not there.
