**The claims file is ready for an attempt**, after the corrections below. Nothing is committed.

**Checker result:** `claims/mandelkow-2017.yaml: 37 claims, 37 quotes, 2 statistical values, 2 problems`

All quotes match. The two problems are p-values whose typography was lost in the text. I confirmed both by reading:
- **`p(t1122)≪1010`:** read as p far below 1e-10. The exponent's minus sign is missing in the text.
- **`p(t82)<1%`:** p < 0.01.

**New claims**
- `related-classifiers-peak-near-3mm`: the Abstract and Discussion give the 3 mm peak for related classifiers too, and only LDA had a claim.
- `lda-highest-searchlight-ca`: the Results say LDA was also best for local classification, and only the global part had a claim.

**Changes by claim**
- **Opening comment:**
  - It now notes the lost sign before "1024" in the Figure 3 legend.
  - Powers of two for the region sizes (fROI) are now called a standard choice.
  - A new item [H] says where the paper does not state the smoothing.
- `tsnr-lr-twice-hr`: the ratio is now reported.
- `fig3-peak-lr-3mm-large-froi`: a peak at 2 or 4 mm with a large fROI had no outcome; it is now partially reproduced.
- `fig3-hr-higher-small-froi`: corrected a wrong statement about the smallest size discussed, and added the 1024-voxel reading.
- `lda-above-nearest-neighbour-classifiers`: the highest accuracies are now reported against 100%.
- `supfig10-searchlight-lr-higher`: restored the paper's "<18 mm" limit to the statement and quote.
- `supfig11-searchlight-ca-correlates-with-smoothness`: now cites [H].
- `fig5-lda-searchlight-improves-to-12mm`: notes that the Discussion contradicts the Results; the Results are followed.
- `fig6-hr-only-granular-low-reproducibility-pcs`: joining the runs in time is marked as a choice, and the HR/LR component match is reported.
- `fig7-granular-pcs-where-lr-is-better`: the set of 100 locations is marked as not from the paper.
- `supfig15-motion-weakly-related-to-ca`: cites the Discussion's "insignificant".
- `fig8c-mean-gaze-similarity-correlates-with-mean-ca`: adds the mean as a second reading beside the median.
- `fig8c-gaze-difference-follows-resolution-effect`: says the part on subject 4 is inferred from one sentence.

**Still open**
- The supplement was not supplied, so the claims that rest on it are judged on main-text sentences.
- Mandelkow et al. (2016), the paper's fuller methods description, was not supplied. It may settle the runs used for voxel selection, how the PCA is fitted, and the variance of the Naive Bayes classifier.
- Several cut-offs, such as 90% for "almost everywhere" and "broad", are the claims file's own and are labelled so. The paper gives no number.
- I did not check the opening comment's account of the archive's description, since it is not in the paper.
