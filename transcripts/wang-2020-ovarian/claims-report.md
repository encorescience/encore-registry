I wrote `claims/wang-2020-ovarian.yaml` with 25 claims. The checker reports 0 problems: all 23 quotes and all 45 statistical values were found in the text.

**Text read**
- I read the published article as served by PubMed Central (PMC7425921), including the Methods, Tables 1 to 5 and all legends. I also read supplementary tables S1 to S4.
- The paper links no analysis code.
- For the dataset I read only its title and README, not its files.

**Claims**

| | Count |
|---|---|
| Claims | 25 |
| With a quote | 23 |
| Marked `inferred` (read from Tables 3 and 5) | 2 |
| With statistics | 21 |
| With expected values | 9 |
| With a criterion | 25 |

**Details the paper leaves open, with the readings named**
- **Cluster-forming threshold:** voxel p < 0.001 or p < 0.005. The smallest printed peak (T = 3.41) is compatible with 0.001, which I name as best supported.
- **Normalisation to MNI space:** the paper describes no such step. The readings are the T1 segmentation deformation (best supported), DARTEL or an EPI template.
- **Covariates for the hormone analyses:**
  - Voxelwise regressions use age plus the other hormone, or age alone.
  - Pearson correlations are partial or zero-order. Several printed p-values in Table 3 fit the partial form, while the VTA-OFC one fits zero-order.
- **ROI-to-ROI strength:** the mean of the seed's map over the target sphere, or the correlation of the two spheres' mean time series.
- **Group comparison of the brain maps:** with or without age as a covariate.
- **Standard choices, to be recorded:** Fisher Z maps, slice timing reference, masks and no global signal regression. The printed 0.001 to 0.08 Hz filter is followed, with 0.01 to 0.08 Hz as a variant.

**Rules that are mine, not the paper's** (labelled so in the file)
- A cluster matches a printed one if it has a voxel within 6 mm of a printed peak.
- A "trend" gets partial credit up to p < 0.10.

**Inconsistencies in the paper, noted in the file**
- The printed partial eta squared values (0.557 and 0.856) do not follow from their F values, which give 0.091 and 0.198.
- The PROG level labelled "-1 SD" (7.210) is not the mean minus one SD. "High" PROG in the text is the +2 SD row.
- S4 Table repeats three intervals from S2 Table.
- The abstract states the E2 and BIS correlations as found, but the Results give only non-significant tendencies (p = 0.066 and 0.170).

**Missing**
- No PDF or images were supplied, so I did not see Figs 1 to 4 or S1 to S3 Figs. No claim needed them.
- The paper gives no values for the "no other moderating effects" tests or for the whole-brain group comparison. Those two claims are judged on the test alone.
