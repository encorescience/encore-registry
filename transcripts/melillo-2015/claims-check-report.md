I made five corrections to `claims/melillo-2015.yaml` and added the check entry; the file is ready for an attempt.

**Checker result** (same before and after my edits): `claims/melillo-2015.yaml: 15 claims, 12 quotes, 36 statistical values, 0 problems`

**Changes, by claim**
- **table3-rf-test:** The statement called RF, with its AUC of 88.8%, "the best of the six classifiers". That reads as the best AUC, but SVM's is higher (90.1%), and the paper claims RF is best only on accuracy, sensitivity and specificity. I reworded it to match Results paragraph 4.
- **table2-best-feature-set:** The statement said SVM and RF do best with all features; the paper only says they "performed well" with all features. I reworded it and marked the pass thresholds as the file's own, not the paper's.
- **fig1-rf-importance:** The criterion said the importance ranking used the Table 3 RF settings, which the paper never says. That is now named as a choice. I also noted that CD and SampEn ranking first and second comes only from the order of the Figure 1 legend, because the figure itself wasn't seen.
- **table4-echographic:** The IMT accuracy tolerance was 10% (6.19), justified by a problem that only affects LVMi (its printed CI doesn't contain its own value). The IMT CI is fine, so the tolerance is now the distance to its far bound, 4.6, as in Table 3. I also noted that the paper never states the direction (that a higher value predicts an event) and gave the reasons for that reading.
- **table1-no-difference:** I recomputed the chi-square p-values from the Table 1 counts. The standard chi-square without correction gives the printed p for sex (0.277), but neither that nor the Yates-corrected version gives most of the other printed p-values. The criterion now says so.

Everything else matched the paper: all expected values in Tables 1 to 4, the test and training group sizes the file infers from the percentages, the Figure 1 legend order, the paragraph numbers in the sources, and which Table 2 rows were carried into Table 3. All main findings have a claim, and none comes from outside the paper.

**Still open**
- Which chi-square test and t-test the paper used for Table 1.
- The twelve Table 2 rows that weren't carried into Table 3 have no expected values; they only feed the best-feature-set claim.
- The paper doesn't record its random draws (segment, split, oversampling, folds, seeds). Every performance claim therefore rests on the file's assumption of taking the median over 20 repeats.

**Ready:** yes. Nothing was committed.
