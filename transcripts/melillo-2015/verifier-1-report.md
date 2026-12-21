**A. Outcomes** (15 claims in `melillo-2015.yaml`; none was treated as blocked)

| Claim | My outcome | Reason |
|---|---|---|
| cohort | reproduced | Cell 14: 139 patients, 49 F / 90 M, 17 events (11 MI, 3 stroke, 3 syncope) are exact. Age 71.76 ± 6.95 is within tolerance. |
| table1-values | reproduced | Cell 16: all 20 testable values are within 10%. The other 10 variables (family history, diabetes, lipids, drugs) are not in the archive, which I confirmed from SHA256SUMS.txt. The criterion lists these as untestable. |
| table1-no-difference | reproduced | Cell 18: no p < 0.05 under Student/Pearson or Welch/Yates for the 10 testable variables. |
| chi2-feature-ranking | not_reproduced | Cell 23: the best median overlap is 4 of 10 (3 to 4 across seeds and readings), and CD and SampEn are in the top 3 in 0–5% of repeats. Partial needs an overlap of at least 5. |
| cfs-subset | not_reproduced | Cell 25: before SMOTE the subset is empty. After SMOTE the median overlap is 3, and the base-seed "most frequent" subset has 13 features with an overlap of 3. |
| fig1-rf-importance | not_reproduced | Cell 27: only 1 of the 9 selected features is in the RF top 10 under either measure (3 under reading a). Partial needs 6. |
| table2-best-feature-set | not_reproduced | Cell 29: "all" is the best set for all 6 classifiers by AUC and by accuracy, so only 2 of 6 match. Feature-set reading (2) was not run (problem 2). |
| table2-cv-performance | partially_reproduced | Cell 31: 20 of 24 values are within tolerance under reading a (SMOTE before the folds), which meets the ≥18 threshold. Under reading b (SMOTE inside each fold) only 6 of 24 hold and the AUCs are 52–60. So only the leaky procedure reproduces the paper's numbers. |
| table3-rf-test | not_reproduced | Cell 33: RF medians are AUC 54.9 and sensitivity 14.3, both outside tolerance, and SVM has the higher accuracy. This holds for all 5 seeds and reading a. RF accuracy (80.4%) is below the 87.5% of always predicting low risk. |
| table3-other-classifiers | not_reproduced | Cell 35: 6 of 20 values are within tolerance (6–8 across seeds), against a partial band of 10–15. The "subsets selected here" variant gives 11 (problem 3). |
| fig2-svm-highest-auc | not_reproduced | Cell 37: SVM is 5th of 6 by median test AUC (54.5). SVM first and RF second occurs in 5% of repeats. |
| table4-echographic | partially_reproduced | Cell 39: both AUCs match (63.5, 49.2). Under the accuracy-maximising cut-off both sensitivities are below 45% (11.8, 6.7), but only 2 of 8 values hold. |
| fig2-hrv-above-echo | not_reproduced | Cell 41: every HRV median AUC (52–59) is below LVMi (63.5 all patients, 63.0 test sets). LVMi > IMT holds, but the criterion's partial outcome needs the first part. |
| other-clinical-auc | partially_reproduced | Cell 43: DBP AUC is 0.42 and SBP is 0.55, both readings. Cholesterol is not in the archive. |
| fig3-tree-rules | not_reproduced | Cell 45: HRVTi is the root in 2 of 20 repeats (0–3 across seeds), and its threshold is never within 13.6 ± 1.36. |

**B. Problems**

1. **[does not affect a conclusion]** `selection_and_test`, cell 23, MDL "before SMOTE" reading. No feature gets a nonzero chi² (median 0). The stable argsort therefore returns the first 10 entries of `FEATURES`. The "overlap 4, range 4-4" is an artefact of list order, not a ranking.
2. **[affects a conclusion]** Cell 29 / `cv_table`. The criterion of table2-best-feature-set names two feature-set readings: (1) the paper's subsets and (2) the subsets selected here. Only (1) was run. C4.5 "all" beats "chi2" by under 2 AUC points, so reading (2) could reach 3 matches, which is partial.
3. **[affects a conclusion]** Cell 35, table3-other-classifiers. The criterion names "the subsets selected here" as a variant, and that variant gives 11 of 20 at the base seed, inside the partial band. The notebook does not report this variant per seed and does not say whether it counts. I judged on the primary reading: all 11 hits are accuracies, specificities and the MLP AUC, with no sensitivity within tolerance. The outcome depends on how the variant is treated.
4. **[does not affect a conclusion]** Cell 20, `N_CV = 10`. The claims file asks for 20 repeats, and the Table 2 cross-validation used 10. The 20-of-24 count has a margin of 2 over the threshold (for example, MLP accuracy 84.6 against a limit of 85.9), so 20 repeats are unlikely to drop it below 18.
5. **[does not affect a conclusion]** Cell 25, `cfs_summary`. Every subset is unique ("times" = 1), so the criterion's "subset most often selected" is an arbitrary pick. The median overlap of 3 settles the outcome.
6. **[does not affect a conclusion]** `draw_segments` / cell 20. Under gqrs, 7 records use a window with fewer than 95% clean intervals and 5 use a non-stationary window. This is stated in the docstring but not in the claims file. Under reading a, 29–30 records are wholly imputed with the training median, because non-stationary windows get no features. The notebook does not show how many of these are high-risk subjects.
7. **[does not affect a conclusion]** Cell 39. The cut-off × patients readings are not fully crossed: Youden and accuracy cut-offs on the test set, and an accuracy cut-off from the training set, were not run. Guideline LVH/IMT cut-offs were also not tried; they could explain the paper's exact denominators (7/17, 82/111). No reading approaches 6 of 8 values.
8. **[does not affect a conclusion]** `selection_and_test`. Permutation importance is computed on the training subjects that the RF was trained on (in-sample). The measure is a reading the claims file leaves open, and MDI fails too.
9. **[does not affect a conclusion]** The `sharee.py` docstring says the RR series is reading a (dataset annotations), but the notebook's main analysis is gqrs (reading b). The docstring is stale. The notebook explains the choice well: cell 9 shows the annotations mark 2–3 beats per heartbeat in 37 records.
10. **[does not affect a conclusion]** Neither the claims file nor the notebook mentions that `info.txt` has a 46-year-old patient (record 02328, shown in cell 11), although the paper says patients were aged 55 and over.

Code checks that passed:
- Synthetic tests: DFA ≈ 0.5 on white noise and ≈ 1.4 on Brownian noise; SampEn ≈ 2.16 on white noise; Lomb LF power matches A²/2; RQA DET/Lmax/Lmean equal a brute-force count; the daytime grid runs 08:00–19:50; `_add_errs` follows Weka's formula.
- Training and test data stay separate: imputation uses training medians, SMOTE and feature selection run on training data only, and the test set is 7 + 49 with no oversampling.
- Classifier parameters match Tables 2 and 3.
- The second "SBP" column is correctly read as DBP.

**C. What I could not check**

- Whether the 12 fallback or non-stationary records (and the 29 imputed records under reading a) include high-risk subjects. A count by class of `segment` type per repeat would show this.
- The table3-other-classifiers variant count per seed. An `other_count(med(rs, "here") + SVM)` line for each seed would show it.
- Table 2 best-set under reading (2). Cross-validation rows on the "here" subsets would settle it.
- Whether a fixed clinical cut-off reproduces the Table 4 denominators. A scan listing (cut-off, TP, TN) for LVMi and IMT on all patients, and sex-specific LVH cut-offs, would show this. I did not download `info.txt`.
- Whether gqrs beats are right in records where the annotations disagree. A per-record agreement table, or a plot for the 7 records with no usable window, would show this.
- I did not re-run the pipeline, so all values above are the notebook's stored outputs.
- The archive's file list (SHA256SUMS.txt) holds only `info.txt`, RECORDS, README, ANNOTATORS, Figure1.jpg and the .dat/.hea/.qrs files. That confirms cholesterol, drugs, diabetes and family history are absent.
