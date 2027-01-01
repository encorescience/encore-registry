I wrote `claims/gurunandan-2020.yaml` with 32 claims and did not commit it. The file validates and every quote is found in the text. `claims_check.py` still exits non-zero on two p-values the paper itself misprints ("0.00,001" and "0.00,004"). I recorded them as 0.00001 and 0.00004 and noted this in the file.

**Text read**
- I read the article as served by PubMed Central (PMC7726546): Introduction, Methods, Table 1, Results, Discussion and figure legends.
- The text cites no supplement and links no analysis code.
- On OpenNeuro I read only the titles, readmes and reference fields. They match ds003542 to Experiment I and ds003545 to Experiment II. They also say the derivatives folders hold the laterality indices behind these results.

**Counts**

| | Number |
|---|---|
| Claims | 32 (15 Experiment I, 16 Experiment II, 1 both) |
| With quotes | 32 |
| With statistics | 21 (45 p-values) |
| With criteria | 32 |
| With expected values | 6 |

**Missing from what was supplied**
- There was no PDF and no figure images, so these figure-only values were not read:
  - r and Cohen's q (Figure 3)
  - Cohen's d (Figure 4)
  - joint distribution difference (JDD) index values (Figure 5)
  - means and SDs (Figures 1, 2 and 4)
- The eight Figure 3 and Cohen's d claims are therefore judged on sign, order and size words. If the figures are supplied, their values should be added.

**Details the paper leaves open, with the readings named**
- **Modality comparisons:** the text says signed-rank, but two printed W values exceed the maximum for that test. The readings are signed-rank as written, or rank-sum.
- **Laterality index, if recomputed:**
  - The contrast is condition against baseline, or production against the repetition control.
  - The toolbox mean is plain, trimmed or weighted.
- **"Bilateral", "left" and "full range":** no bounds are given. The readings are mean ± SD against 0, or the conventional ±0.2. I set "full range" as at least -0.8 to 0.8.
- **Large, medium and small effects:** Cohen's benchmarks, used as lower bounds or as nearest values.
- **Dissociation tests:** the signed index or its absolute value.
- **Cohen's d:**
  - Experiment I uses the difference in medians or in means.
  - Experiment II has three possible divisors; Table 1 agrees best with the SD before training.
- **MANOVA:** classical, or an ANOVA-type statistic as the fractional degrees of freedom suggest. The classical test decides the "no difference" claims.
- **JDD index:** the data ellipse is a sample covariance or a robust t fit, and "overlap" is a fall in the index or a rise in 1 minus the index.
- **Cluster separation:** the unit is not stated. The printed W and V only fit all point-to-point distances, so that is the reading to run.
- **Behavior:**
  - Reaction times are from correct or all trials, by mean or median.
  - Trials without a response count as errors or not.
  - The paper does not say which subjects are missing.
- **Experiment II proficiency:** the degrees of freedom imply 24 subjects, but the final sample is 19. Both are readings.
- **Descriptive Discussion claims (three):** the paper gives no test or counts, so the criteria name their own readings.

**Inconsistencies in the paper, noted in the file**
- In Experiment I the dissociation increase is significant for production (p = 0.022) but not for speech (p = 0.579). The paper still calls the production effect small and the speech effect medium.
- The reading and speech convergence sentence prints "comprehension–production overlap". I read it as reading and speech overlap.
