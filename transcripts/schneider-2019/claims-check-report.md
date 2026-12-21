The claims file is ready for an attempt. I added the check entry with `ready: true`. Nothing was committed or pushed.

**Checker result:** `claims/schneider-2019.yaml: 23 claims, 21 quotes, 54 statistical values, 0 problems`, both before and after my edits.

**Changes, by claim**
- **fig2a-horizontal-clusters-permutation** (fig2a-vertical-clusters-permutation and figs7cd-retinotopically-matched-clusters reuse its readings): the file read the reported P as twice the share of permuted t at or above the empirical t. That reading cannot produce S3's vertical result in Results paragraph 7 (t = -4.44, P = 0.018). P is now read as twice the smaller of the two tail shares. Significance is still decided by the 97.5th percentile rule from the Methods.
- **fig2b-physical-similar-pattern:** the statement said "the same qualitative pattern"; the paper says "similar", so I changed it.
- **tables2-physical-modulation:** Table S2 doesn't say what its standard error is taken over, and the Fig. 2B legend uses cross-validation folds. Both readings, perceptual periods or folds, are now named as open.
- **tables2-ambiguous-modulation, tables2-physical-modulation, figs6-consistency-voxel-number, figs10-directional-autocorrelation:** these pass rules are not the paper's. Each criterion now says so.
- **fig1b-group-modulation:** applying the SI trough-to-peak measure to the group averages is not in the paper. The criterion now says this is a choice made in the file.
- **figs10-directional-autocorrelation:** reading (b) said only "several levels". It is now the levels 0.1, 0.5 and 0.9. That is the one set that keeps the paper's two levels and matches the SI's spacing bounds of 0.4 and 0.8 of thickness.
- **figs8-prf-no-coverage-difference:** the SI does not define the overlap measure or the trajectory images beyond "binary images". Readings for both are now named.
- **behaviour-perceptual-periods:** the statement gives the across-subject SDs (1.9 and 2.4 s) but `expected` lacked them. I added them with a 10% tolerance, and the pass rule now covers all six values.

The statements, sources, statistics and Table S1 to S3 values all match the paper. Every main finding has a claim, and none comes from outside the paper.

**Open, recorded under `checks`**
- The intervals in Fig. 3B and Fig. 4D are drawn only in the main figures, and the main PDF is not under `paper/`, so they could not be read.
- The physical-motion GLM's reported degrees of freedom imply eight model parameters whatever the number of runs. The paper does not say what they are, so the design is left to the degrees-of-freedom check in physical-clusters.
