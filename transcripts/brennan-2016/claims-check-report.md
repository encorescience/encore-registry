**Checker result:** `claims/brennan-2016.yaml: 25 claims, 25 quotes, 24 statistical values, 0 problems` (run again after my edits)

The file is **ready** for an attempt (`ready: true`). I read it against the paper's full text. The statements, quotes, sources, expected values and p-values all agree with it. The flattened Table 1 allows only the column placement the file uses. Every main finding has a claim, and none comes from outside the paper.

**Changes, all to criteria**
- **`table1-roi-timecourse-counts`:**
  - The preference for peaks near the pars opercularis applies whenever several peaks fit, not only similar ones. I corrected the wording.
  - Three open details that could change the counts now have readings. They are how the 50% rule works across several gyri, whether the temporal pole label counts, and where the boundary at Heschl's gyrus lies.
- **`fig4-cfg-surprisal-all-rois`:** The paper describes HRF convolution only for the syntactic predictors and Word Rate. Convolving word frequency and prosodic breaks is now marked as an assumption.
- **`table1-ratl-pos-bigram-cfg-surprisal` and `table1-lipl-lprem-cfg-surprisal-only`:** The "no other predictor" half is now judged on one comparison order, reading (a), as the protocol requires for absence. Reading (b) is shown as a variant.
- **`fig5-cfg-surprisal-uncorrected-trends`:** The paper prints 0.423 and 0.277 only as "p corrected". The criterion now says that treating them as cluster-level values is read from Methods 2.6.
- **`checks`:** I added the entry with these changes and the open points below.

**Still open**
- **Supplement not supplied:** Tables S1, S2, S3 and S8 and Section S.3 could settle the region centres, the comparison order, the type of corrected p-value and the signs of the whole-brain effects. They could also add claims on the reversed order and on region size.
- **Figures not seen:** For the two Figure 4 node-count claims, I could not check whether "significant" means both predictors or at least one. Both readings stay in the file.
- **`whole-brain-mg-no-clusters-liberal`:** The paper does not define a "coherent cluster". The 50-voxel size is an assumption, and the criterion says so.

I did not look at the dataset's data, and nothing was committed or pushed.
