I wrote `claims/mazor-2020.yaml` with 37 claims. The checker finds 0 problems: the schema is valid, every quote is found and every p-value is found. Nothing was committed.

**Text and code read**
- **Paper:** the published eLife article as served by PubMed Central (PMC7170652), with Methods, all legends and Appendices 1 to 11. No PDF was supplied and I saw no figures.
- **Authors' code:** `matanmazor/detectionVsDiscrimination_fMRI` at 300b454, including its pre-registration and pre-registered results documents.
- **Generic pipeline:** `metacoglab/MetaLabCore` at 5b540b3.
- **Data:** the authors' repository also holds behavioural and region-of-interest (ROI) data. I saw those file names in its listing but opened none of the files. I did not read the results stored in the live scripts.

**Counts**

| | Claims |
|---|---|
| With a quote | 37 |
| With a criterion | 37 |
| With statistics (46 p-values) | 22 |
| With expected values | 8 |
| Needing outside data (`with_inputs`: atlas masks) | 13 |
| Pure simulations, no recordings needed | 3 |

**Details left open, with the readings named in the file**
- **Exclusions:** trial-miss and accuracy rates per task or per run; motion from the first volume or as a range.
- **Response times:** mean of raw times, or exponential of the mean log time.
- **First-level model:**
  - filter and autocorrelation are set to SPM defaults
  - physiological regressors: a standard model, or none
  - orthogonalization of modulators: off or on
  - missing trial types: rebalance the contrast, or drop the participant
- **ROIs:**
  - atlas thresholds: as distributed, or 25% and 50%
  - cluster ROIs: from this analysis, or from the authors' NeuroVault map
  - small-volume correction: by voxel or by cluster
- **Switch against repeat trials:** neither the model nor the pairing of trials is described; two readings of each.
- **Other tests:**
  - the zROC fit
  - the discrimination baseline for metacognitive sensitivity
  - the test for button presses
  - the correlation type and threshold for metacognitive efficiency
  - the correction in Appendix 3
  - the median split and correction for decoding

**Choices of mine, not the paper's**
- An imaging cluster counts as the same one if it contains the printed peak voxel.
- The simulation claims are judged by t-tests, because the paper reports none.

**Missing from the paper or its code**
- There are no preprocessing or design-matrix scripts, ROI masks, zROC fit or switch/repeat analysis.
- The mean sensitivity areas and the zROC slopes appear only in figures, so the file gives no expected values for them, apart from the discrimination slope of 1 stated in the text.

**Inconsistencies recorded in the file**
- The behavioural code swaps the clockwise and anticlockwise labels relative to the experiment code.
- Decoding is printed with t(29), but the run counts give 29 participants, which would be t(28).
- The ventral striatum is described as showing a positive confidence effect, but the authors' own results table gives p = 0.093.
