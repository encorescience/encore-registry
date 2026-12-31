I wrote `claims/aminoff-2015.yaml` with 30 claims, and nothing was committed. The file passes the schema check. All 30 quotes and 42 statistical values are found when the checker gets both the paper text and the supplement text.

**Text read:** the version of record as PubMed Central serves it (PMC4467091), including the Methods and legends, plus the S1 Supporting Methods PDF. The paper links no analysis code.

**Counts**

| | Claims |
|---|---|
| With a quote | 30 |
| With statistics | 15 |
| With expected values | 8 |
| With a criterion | 30 |

**Quote check needs both files:** four claims quote the supplement (`tables2-missed-trials-runs-1-2`, `tables3-movement-runs` and the two `figs2-` claims). Run against the `.txt` alone, the checker reports those four quotes as not found. I checked them against text extracted from the PDF.

**Open details shared by several claims** (O1 to O8 in the opening comment, cited in the criteria):
- **O1, ROI threshold:** the paper says "typically" FWE p < .01. Either a participant without an ROI is left out, or a looser, unstated level is used for them. The degrees of freedom favour the looser level.
- **O2, ROI borders:** an anatomical mask, or the cluster around the peak.
- **O3, FDR:** voxel-wise, or SPM8's peak FDR.
- **O4, beta scale:** raw, or percent signal change.
- **O5, sidedness:** not stated. I fixed it as two-sided because the printed p-values fit that.
- **O6, PPA subregion mask:** the Methods and Results differ. The Methods are the main reading and the Results are a variant.
- **O7, parahippocampal labelling:** the procedure of references 49 and 50, or another anatomical label.
- **O8, extent of the fifth, lingual section:** all contiguous posterior voxels, or only those inside the PPA ROI.

**Open details in single claims** (readings are in each criterion):
- **Behaviour:** how test scores are pooled, what "above chance" means for one participant, which test scores define the learner groups, and which participant drives the right PPA correlation.
- **Whole-brain maps:** the atlas, how regions are named, whether k = 10 also applies to the overlap, and what "uniquely" means.
- **Pattern and PPA analyses:** how the mean r is computed, how the PPA splits into halves, what "highly reliable" means, and which voxel grid was counted.
- **Supplement:** the response window for missed trials, the definition of cumulative movement, the GLM for all six runs, and the test behind Figure S2.

Rules for "partially reproduced", and the sign test for individual participants, are mine and are labelled that way.

**Missing from the supplied paper:**
- **Figures and tables:** the images of Figures 1 to 3, S1 Fig and S1 Table. The Results state their findings, so I went ahead and read no values from them.
- **References:** the reference list.
- **Right PPA:** the paper gives no statistic for the missing interaction in average activity.

**For the second reader:**
- **Rounded p-values:** several printed "p <" bounds are rounded exact values. For example, F(1,14) = 4.38 gives .0551 but is printed as < .055. I recorded them as printed and allowed for the rounding in that criterion.
- **Dataset contents:** I read the registry's match record, which says runs 3 to 6 and the learning tests are not evident in the dataset. I did not open the dataset or change any criterion because of it, and the file says so.
