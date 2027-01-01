I wrote `claims/gherman-2018.yaml`. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- **Paper:** the eLife full text as served by PubMed Central (PMC6199131), with Methods and all figure and supplement legends, plus Supplementary file 1 (the two activation tables). There was no PDF, so I saw no figures.
- **Code:** `plot_code_Sep2018.m` from the paper's Dryad deposit. Dryad refused the download, so I used Zenodo's open copy, which has the same DOI and md5. The script only plots stored values. The deposit has no preprocessing, decoder, race model fit, GLM or test code.
- **Not opened:** the derived data in that zip, and every file of ds002739. The paper cites ds001512, which the archive says was re-uploaded as ds002739.

**Counts**

| | Number |
|---|---|
| Claims | 46 (44 findings, 2 link checks) |
| With quotes | 45 (the other is a link check) |
| With statistics | 23 |
| With criteria | 46 |
| With expected values | 14 |

**Details the paper leaves open** (readings named in the file)
- **Behaviour:**
  - correlation type: Pearson or Spearman, raw or Fisher z
  - which trials count as the "preceding five"
  - which trial pairs and bins the choice-repetition test uses
- **EEG:**
  - "three highest/lowest ratings": of the scale, or of those the subject used
  - decoder penalty, and how a window becomes one value per trial
  - whether the window's end or its centre must fall 100 ms before the mean response time
  - number of heartbeat-artifact (BCG) components removed
  - out-of-sample values for Medium trials
  - topography normalisation, and the baseline for rating-locked data
  - scaling of the component before the accuracy regression
  - alpha sensors
- **Tests:** the test between confidence groups (paired t, with or without Bonferroni) and the type of mediation bootstrap.
- **fMRI:**
  - regressor demeaning and scaling
  - duration of the "active rating" boxcar
  - temporal derivatives
  - filtering of the regressors, and which ones count towards the variance inflation factor
  - PPI seed voxels and centring
- **Race model:** no response deadline or random seed is given. The fit is repeated over at least 10 seeds, and a 1.5 s deadline is shown as a variant.

**Missing from the paper**
- **No numerical rule:** the paper gives none for "tended to", "poor", "largely identical", the topography, or how close a peak must be. I set these limits, and the file says so. Examples are 8 mm for peaks and three quarters of a table's peaks.
- **No coordinates:** the posterior cingulate and rating-phase EEG clusters have none, so an atlas is used.
- **No statistics:** the two null results on choice repetition print none.
- **Inconsistencies, noted in the file:**
  - The EEG window is 271 ms before the mean response time in one place and 287 ms in another.
  - The text lists amygdala/hippocampus and anterior insula in the decision phase, but Supplementary Table 1 does not.
