I checked the claims file for `nardo-2022`. It is fit for an attempt (`ready: true`), with the open details below.

**Checker result:** `claims/nardo-2022.yaml: 16 claims, 14 quotes, 3 statistical values, 0 problems`, both before and after my edits. The paper text is `paper/10.3390-s22134886.txt`, not `paper/nardo-2022.txt`.

**Changes, by claim:**
- **Header:** the paper gives "Daubechies of order 4 (factorization in 6 levels)" for the CWT mother wavelet, not for the denoising step. The header now says the denoising wavelet and number of levels are not stated, and that db4 with 6 levels is an assumption.
- **sim-detection-accuracy:** the paper does not say how detections were matched to the ground truth. The criterion now says its overlap rule is set here.
- **sim-ae-stable-above-5db:** the paper says only "A statistical analysis". The criterion keeps the multi-group test from Methods 2.4 and adds the three pairwise tests as a variant.
- **fig8-cwt-dt-population:** the paper does not say whether the population test is on subject means or on all strides pooled. The criterion now names this as open, uses subject means, and shows pooled strides as a variant.
- **fig7-early-stance-late-swing:** the old rule required early stance and late swing to be the two highest phases, which the paper never claims. It says only that co-contraction occurs in both and that the late-swing rate is high. I loosened the rule to match and marked the measure as set here.
- **fig9-max-frequency-swing-higher:** the paper also states variability within strides, so the criterion now reports the spread over strides within each subject as well as the range across subjects.
- **fig10-min-frequency-variable-in-stance:** the paper gives no measure of variability, so the criterion now says the SD across bars is set here.

**Checked and correct as written:** all sources and paragraph numbers, and the Table 1 means and SDs. The Table 2 summary rows match a recomputation from the per-subject values, and so do the 34.5% and 33.6% improvements. SNR rises in all 60 Table 2 signals. The recorded p-values are results, not thresholds. Every main finding has a claim, and nothing comes from outside the paper.

**Still open:**
- **Inconsistent tolerances:** the Table 1 means use the reported SD as tolerance, while the Table 2 means use 10% even though Table 2 also gives SDs. The original author gave a reason, so I left it.
- **Details the paper leaves out:** which of the dataset's 31 subjects is dropped, which leg is used, how SNR is estimated, the double-threshold (DT) detector settings, the CWT scales, and how co-contractions are grouped across strides for Figures 7 to 10. The header names readings for each.
- **Figures not seen:** there is no PDF, so no claim could be checked against the plotted values in Figures 4 and 7 to 10.

Only `claims/nardo-2022.yaml` was changed, and nothing was committed.
