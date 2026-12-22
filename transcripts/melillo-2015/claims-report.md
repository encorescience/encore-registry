I wrote `claims/melillo-2015.yaml`. The checker (`tools/claims_check.py`) reports 15 claims, 12 quotes, 36 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record from Europe PMC (PMC4368686), with the main text, Methods, Tables 1 to 4 and the legends of Figures 1 to 3. Both supplements were read in full: S1 Appendix (nonlinear HRV measures) and S2 Appendix (data-mining methods, parameter ranges, SMOTE). There was no PDF, so the figures themselves were not seen. The paper links no code.

**Claims:** 15.
- 12 have quotes. The other 3 are marked inferred because their numbers appear only in tables: the Table 1 group values, the Table 2 cross-validation values and the Table 3 values for the classifiers other than RF.
- 4 claims carry statistics, 28 entries in all: 20 Table 1 p-values, and 95% confidence intervals for accuracy from Tables 3 and 4.
- All 15 have criteria.
- What they cover: the cohort; Table 1 values and the claim that the groups do not differ; chi-squared ranking; correlation-based subset selection; RF feature importance; the best feature set per classifier; Table 2 cross-validation results; the RF test result (85.7% accuracy, 71.4% sensitivity, 87.8% specificity); the other classifiers on the test set; SVM having the highest AUC; Table 4 echographic results; HRV classifiers beating echography on AUC; other clinical variables giving AUC below 0.5; and the Figure 3 decision tree.

**Details left open, with the readings named:**
- **Random draws:** the 5-minute segment, the 60/40 split, SMOTE, the folds and the classifier seeds are not recorded. Standard choice: rerun the whole pipeline with 20 seeds and judge on the median. Results rest on this choice.
- **What the denominators show:**
  - The split was stratified: the test set has 7 high-risk and 49 low-risk subjects.
  - SMOTE brought the training set to 73 high-risk instances before cross-validation. Readings: SMOTE applied once before cross-validation, or inside each fold.
- **Daytime window:** not defined. Standard choice 08:00 to 20:00.
- **RR series:** beat annotations from the dataset, or a standard QRS detector.
- **Features:**
  - Not given: the stationarity test, the definition of DIV, the recurrence-plot delay and minimum line length, and the correlation dimension estimator.
  - Chi-squared ranking: discretization by supervised MDL or by equal-frequency bins; ranking before or after SMOTE.
  - Correlation-based selection: the subset search is not given.
  - RF importance: mean decrease in impurity, or permutation importance.
- **Software and defaults:** the parameter names suggest Weka, but the paper does not name it. Not given: SVM C, MLP hidden layers and input scaling.
- **Choosing each classifier's configuration:** S2 says accuracy decided it, but the Table 3 configurations and the text match the highest AUC in Table 2. Both are named as readings.
- **Echographic rules:**
  - The cut-off is not given. Readings: Youden's index, maximum accuracy, or a cut-off chosen on the training set.
  - Which patients are scored: the text says the test set, but the Table 4 denominators (7/17 events for LVMi) imply all patients with a value. Both are named.
- **Other clinical AUC below 0.5:** how the paper scored the variables is not stated. The criterion uses the raw value, with higher values predicting an event. Under that reading, Table 1's group means suggest AUC above 0.5 for systolic pressure and cholesterol, so that claim may fail.
- **"The HRV-based classifier" beats echography:** read either as the best classifier or as every classifier.

**Inconsistencies in the paper, recorded and not resolved:**
- The LF threshold in the decision tree is 0.001 s² in the legend and 0.011 s² in the text.
- The LVMi accuracy of 69.5% lies outside its own printed CI (69.9 to 73.0).
- RF on all features uses 5 random features, below the lower bound log2(n)+1 that S2 gives.
- How the accuracy CIs were computed is not stated.

**Missing:** the main text's reference list is empty in the supplied text. The QRS detector [29], the stationarity test [30], the segment method [15] and the HRV software [43] are therefore known only by their citation numbers. No claim needed more than that, so claims were written.
