**Checker result:** `claims/epp-2025.yaml: 63 claims, 59 quotes, 33 statistical values, 1 problems`. The one problem is `figs6-replication-pls`, p = 0.03. I confirmed it by reading: the legend of Fig. S6 prints ".03", and the supplement is not in the text file.

I read the full text, the supplement (including panels S1 to S4 and S6 to S8) and the code at the commit the file cites. I did not look at the data. The main figures were not available as images.

## Changes by claim
- **Shared method D:** the average CBV correction applies only to the 30 subjects with one contrast scan. The other 10 use their own measured CALC CBV.
- **Shared method G:** the native-space code computes the BOLD change in a different order, now added as a reading.
- **Opening comment:** the notes on which figures and stored outputs were seen are updated.
- **`fig5-task-regression-concordant`:** the OEF share tolerance goes from 3 back to 1.6. Stored code output gives 15.9% and 84.1%, so the printed 87% for CBF is probably a misprint. It stays as the paper's value.
- **`figs5-semiquantitative-calc-negative`:** the 0% and -0.6% match the GLM mask values in Fig. S1, and the readings now say so.
- **`figs3a-cbf-peak-range`:** the code's mean n-ratio is added as a reading.
- **`figs2c-calc-rest-positive`:** T2* and the negative masks are added, as the quoted sentence covers them.
- **`figs2f-mem-positive-in-dmn`:** the printed 54% is added as an expected value.
- **`figs8-control-masks`:** the six printed shares and the sign rule are added.
- **`figs3e-cbf-stable-6min`, `fig5d-cmro2-cbf-correlation`:** one missing reading is added to each.
- **Notes or printed sizes only:**
  - `fig2b-calc-negative-near-zero`
  - `figs1-glm-masks-confirm`
  - `fig2c-native-calc-negative-none`
  - `fig2d-auditory-clusters-opposed`
  - `fig3c-discordant-share-dmn`
  - `figs2g-mem-negative-none`
  - `fig4b-mixed-voxels-cbf`
  - `figs6-replication-pls`
- **New claims for uncovered findings:**
  - `figs2-pls-other-contrasts`
  - `fig3b-positive-voxels-above-unity`
  - `figs6-replication-small-cbf`
  - `fig4b-voxel-class-location`

## Still open
- **Cluster counts (Fig. 2d):** the authors fused clusters by eye and give no rule.
- **PET comparisons (Fig. S3b, c):** these were made by eye, so any test rests on an assumption.
- **Vague terms:** the paper sets no limits for "equally", "similar", "stable" or "cluster". The criteria say where they set one.
- **MEM-negative voxels (Fig. S2f):** the legend says they are mainly in the VAN, but the pie chart shows DAN 42% and VAN 11%. No claim rests on this.

**Ready:** yes, the file is fit for an attempt (`ready: true`). Nothing was committed or pushed.
