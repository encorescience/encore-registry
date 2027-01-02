**The claims file for `sable-meyer-2026` is ready for an attempt** (`ready: true`).

**Checker result:** `54 claims, 52 quotes, 79 statistical values, 0 problems`

I checked the claims against the paper's text and against its code at the commit the file cites. I did not open the dataset's data.

**Changes by claim**
- **`exp1-geometric-model-dominates`**: the criterion cited a t-test between the two weights that the code does not run there, and the paper names no test. It now has two readings: a t-test on each participant's difference, and the Wilcoxon test the code's figure uses by default. I also added how the Methods define each participant's dissimilarity.
- **`exp1-other-cnns`**: its paired t-test was in neither the paper nor the code. It now uses the same two readings.
- **`exp1-unnamed-shapes`**: the criterion now names the t-test, which the code does run for these shapes.
- **`rsa-fmri-cluster-table`**: added the corrected p-values from Appendix 1, table 2.
- **`meg-participants-intruder-task`**: added the missing test of the slope against 0 (p < 1e-10).
- **`meg-decoding-regularity`**: now says that p < 0.05 is the cluster test's threshold, not a reported result.
- **`meg-source-cnn`, `meg-source-geometric`, `meg-rsa-skeleton`, `meg-rsa-dino`**: added a reading for the sensors used, because the Methods say magnetometers only and the code uses both types. The first two also now say why "one per hemisphere" is expected.
- **Opening comment**:
  - Added details on decoding normalization and source reconstruction.
  - Added two places where the paper disagrees with itself: the intruder run length, and how many adult ROIs hold in children.

**What remains open**
- **`exp1-models-uncorrelated`**: the matrices stored in the code give r² = 0.035, just under the printed 0.04. The claim is judged on p > 0.05, so I left it unchanged.
- **Methods the paper does not settle**: these stay as named readings. They are t or z maps, the crossnobis noise covariance, the high-variance confounds, and how to match a cluster to a printed peak.
- **Cut-offs for partial reproduction**: counts such as 8 of 10 clusters are the file's own choices, not the paper's.
- **Side remarks without a claim**: there are three, two on the skeleton metrics and one on the aIPS response profile. The paper gives no numbers or test for them.
- **Figures**: no PDF was supplied, so values printed only in figures were not checked.
