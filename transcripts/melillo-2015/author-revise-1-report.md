I've finished the round-1 revision. One outcome changed: **table2-best-feature-set goes from not reproduced to partially reproduced.** The entry re-ran cleanly twice (about 30 min each) and the checks pass.

**The outcome change (verifier problems 2 and 4).** The claim names two ways to pick the feature sets: (1) the paper's own subsets and (2) the subsets selected in this attempt. Only (1) had been run.
- Way (2) is now run. The text's choice of set is best for NB, RF and SVM, 3 of 6. The criterion counts 3 of 6 as partial.
- Way (1) still matches 2 of 6.
- The cross-validation now has 16 repeats instead of 10. The claims file asks for 20, but 20 would take the notebook to about an hour, over the time limit. Only the base seed was run, so I don't know how much the seed matters for this claim.

**Other changes:**
- **table2-cv-performance:** with 16 repeats, 21 of 24 values are within tolerance when SMOTE is applied before the folds (20 before), and 5 of 24 when SMOTE runs inside each fold, with AUCs of 48 to 53. Still partially reproduced.
- **chi2-feature-ranking (problem 1):** only features with a non-zero score are now ranked. Before SMOTE, the MDL discretisation gives no feature a non-zero score, so it ranks nothing (overlap 0) instead of returning the file's order. Still not reproduced.
- **table3-other-classifiers (problem 3):** the subsets selected here (the criterion's variant) now appear for each seed: 11, 10, 9, 9 and 9 of 20 values within tolerance, with no sensitivity within tolerance. I kept not reproduced, judged on the paper's subsets, because the criterion names those as the configuration and the selected subsets only as a variant.
- **table4-echographic (problem 7):** the missing test-set cut-off rules are added; they hold 2 or 3 of 8 values, so it stays partially reproduced. As extra checks outside the criterion:
  - An LVMi cut-off of 146 g/m² gives exactly the paper's counts (7 of 17 events, 82 of 111 without). No IMT cut-off gives its counts.
  - Guideline cut-offs flag nearly every patient.
- **Records without a stationary segment (problem 6):** the notebook now breaks these down by class. All 12 records without a stationary usable segment are low risk. In the variant that uses the dataset's own beat annotations, 5 of the 29 records with no features are high risk.
- **fig1-rf-importance (problem 8):** permutation importance on the test set is added as a variant. It also puts 1 of 9 features in the top 10, so the outcome is unchanged.
- **Wording fixes:**
  - The tie in "most frequent subset" for cfs-subset is now stated (problem 5).
  - The helper's description of the beat series is corrected (problem 9).
  - The 46-year-old patient is named in the cohort conclusion (problem 10).
- The record now has the round-1 `verifications` block, and the README and notebook summary carry the new outcome and numbers.

**Not done:**
- I added no reader questions. The verifier reported no place where the claims file misreads the paper.
- AB's median test AUC was 58.3 in the first run and is 58.0 in both runs of this revision. I did not find the cause; the record says so. It changes no outcome.
- The beat-annotation variant still computes features only for stationary windows. I documented this instead of recomputing, because it is only a variant and the verifier judged that it affects no conclusion.
- Untracked dotfiles (`.bashrc`, `.profile`, `.idea`, `scripts` and others) appeared at the repo root during this run. I did not create them on purpose, and I left them alone.
