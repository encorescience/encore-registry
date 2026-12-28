I wrote `claims/huang-2017.yaml`, and the quote checker passes it: 24 claims, 24 quotes, 12 statistical values, 0 problems.

**Text read:** the version of record (PMC5370189), flattened from the publisher's XML. It includes the main text, Methods, all figure legends, the legend of the one figure supplement (Figure 8, figure supplement 1) and Table 1. The paper has no other supplementary file and links no analysis code. There was no PDF, and none was needed.

**Claims:** 24, all with quotes. 8 claims carry 12 statistics entries (Pearson correlations and paired t-tests), and all 24 have a criterion. Only two can be tested from the recordings alone: the electrode counts, and the spread of measured fields in depth versus cortical electrodes (SD 0.059 against 0.065 V/m). The pair counts in two other claims (N = 45 for P03; 405 cortical and 164 depth pooled) can also be checked from the recordings. Every model-based claim needs the head models rebuilt from the dataset's segmentations, because no model predictions are deposited. The claims on voltage linearity, frequency drop, session stability and DTI need data the dataset's description does not list.

**Details the paper leaves open, and the readings named:**
- **Distance between paired electrodes:** the localized coordinates, or the nominal spacing (10 mm for grids and strips, 5 mm for depth).
- **Counting pairs:** each electrode contributes its own pair, or each pair counts once.
- **Subject P014 (four electrode montages):** counted as ten subjects (montage A only, or the four averaged), or as 13 subject-montages. The paper's t(12) and t(10) imply 13 and 11 subject-montages.
- **Which data files:** the dataset's original files as the main reading, with its "Corrected" files as a variant.
- **t-tests on correlations:** on r itself or on Fisher's z of r. One- or two-sided is not stated; I assumed two-sided.
- **Conductivity fitting:** the start and bounds of the Pattern Search are not given; I assumed the literature values as the start.
- **Brain voxels for the maximum field:** gray and white matter, or gray matter only.
- **"Three configurations" (0.38 V/m) and the sample for the 95th percentile:** three readings are listed for each.
- **Distance bin for the depth result (0.21 V/m at normalized distance 0.25):** 0.01, 0.02 or 0.05.
- **Summaries the paper does not define:** how the frequency drop, the stability SD, linearity and the DTI comparison are summarized. Readings are given for each.

**Missing from the paper:**
- **The correction notice:** the published correction (doi:10.7554/eLife.35178) was not supplied. The dataset's description says its voltages were updated to follow that correction. The expected values are therefore those of the original paper and may differ from the corrected data.
- **Figure 2A legend:** the text has no panel A legend, so it does not say which of P014's montages is fronto-lateral and which is lateral occipital.
- **Skull threshold:** the per-subject threshold separating the two bone layers in the three-layer skull model is not reported.

I did not commit anything. The working tree also shows untracked files I did not create (`.bashrc`, `.idea`, `scripts` and others); I left them alone.
