I wrote `claims/zeydabadinezhad-2023.yaml`. The checker passes with 0 problems. Nothing was committed.

**Text read**
- I read the version of record (Europe PMC JATS, PMC10691721): main text, Methods and all nine supplement files (S1 to S9 Figs).
- There is no PDF under `paper/`. Numbers printed only inside Figs 1 to 5, plus Fig 8 and Table 2, came from the publisher's open-access figure images.
- The paper links no analysis code. I read only the titles and descriptions of SPARC:537 and the paper's Zenodo record, not their data.

**Counts**

| | Claims |
|---|---|
| Total | 22 |
| With a quote | 22 |
| With a criterion | 22 |
| With expected values | 14 |
| With statistics | 4 |

**Details left open, with the readings named in the file**
- **Window step:** 40 s as written, or 20 s. Neither gives the paper's sample totals, so non-overlapping windows are shown as a variant.
- **Percentage of signal removed:** counted over both thresholds or only the second. How the replacement mean is taken also has two readings.
- **Feature computation:** 2 kHz or downsampled, and two Welch settings. Entropy and complexity parameters are not given, so package defaults are used.
- **Data for selection and scoring:** the 80% training set, or all samples.
- **Random Forest:** default or tuned parameters (the search space is not given), and impurity or permutation importance.
- **"Bootstrapped" scores:** resampled samples, or resampled fold scores.
- **Selectors:** settings and feature scaling are not given, so library defaults are used.
- **Single claims:**
  - baseline group for RMS and dominant frequency (DF)
  - DF search band
  - which features count as amplitude or entropy
  - F-score averaging
  - SVM kernel
  - random feature draws
  - what "not informative enough" means for DF alone

**Missing from the paper**
- Analysis code, the tuning search space and the resample counts are missing.
- There is no number or test for the "DF alone" claim, and no test for selected against all features or for Random Forest against other classifiers.

**Inconsistencies in the paper, noted in the file**
- The text says VNS samples outnumber baseline at 10 Hz, but the counts are 53 VNS and 61 baseline.
- The stated 19.2% discarded does not match 77 of 300 samples.
- The row labels of Fig 1b appear to be wrong.
- The order of the two KS statistics for 10 Hz (1.0 and 0.872) does not fit Fig 3.
