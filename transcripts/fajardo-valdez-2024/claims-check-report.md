The claims file for `fajardo-valdez-2024` is **ready** for an attempt (`ready: true`).

**Checker:** `claims/fajardo-valdez-2024.yaml: 37 claims, 36 quotes, 27 statistical values, 0 problems`

Many expected values appear only in figures. I checked them against the journal's figure and supplement images and the repository's maps at the cited commit. They hold up, including the 53 and 8 pairs of Figure 4, the edges of Figure 3, and the p-values and sample lists. I did not view S4E Fig, and no claim uses it. I did not open the dataset.

## Changes by claim
- **fig3-nbs-dmn-tpn-anticorrelation-lost:** the statement was softer than the Results, so it now uses their wording. The passage behind the criterion is now cited.
- **s3-covariates:** the criterion misreported Methods, which say "age at diagnosis" for this analysis. Corrected.
- **ps-negative-fc-pairs-in-tle:** new claim. The Discussion sentence about PCC-C.POS goes on to two more edges that no claim covered.
- **fig6c-insula-seeds** (also applies to the other two fig6c claims):
  - The file called the repository maps "corrected", which neither the paper nor the repository says. This is now named as a standard choice.
  - The location of the contralateral seed's voxels is now complete.
- **fig2-scores-lower-in-tle:** tied p-values hint at a step-wise correction, where the text says Bonferroni. Holm is added as a variant only.
- **accuracy-wmi-correlation:** added the implied sample size, about 48.
- **fig6a-bold-score-correlation:** added the p-value printed in the figure.
- **contralateral-frontal-operculum-greater:** added the missing `depends_on`.
- **Opening comment:** added two inconsistencies, the implied group sizes for Figure 6B, and two findings left unclaimed, with reasons.

## Still open
- **s3-covariates:** the paper does not give the onset value used for controls or the source of the hippocampal volumes.
- **fig3-edges-fdr:** the text and Figure 3A name PCG-I.INS, but Figure 3D marks PCG-C.INS. The claim follows the text.
- **contralateral-frontal-operculum-greater:** the paper's next sentence and Figure 5C contradict this finding. It is tested as written.
- **Task fMRI claims (fig5, fig6a, fig6b):** the load regressors, smoothing and ROI coordinates are not specified, and the repository has no code for them. These claims rest on the named readings.
- **Behavioural tests:** the degrees of freedom match no sample the paper describes.
