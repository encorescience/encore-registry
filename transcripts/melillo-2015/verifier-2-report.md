**Round-2 verification: Melillo et al. 2015 (PLoS ONE) on PhysioNet shareedb 1.0.0**

Cell numbers below are indices in the re-executed notebook. Its numbering differs from round 1.

### 1. Outcomes

The claims file has 15 claims and the attempt record has 15 outcomes.

| Claim | Record | Agree? | Basis (cell) |
|---|---|---|---|
| cohort | reproduced | yes | 14: every count exact, age 71.76 ± 6.95 |
| table1-values | reproduced | yes | 17: 20 of 20 testable values within 10% |
| table1-no-difference | reproduced | yes | 20: no p < 0.05 under either pair of tests |
| chi2-feature-ranking | not_reproduced | yes | 26: median overlap 3 (3 to 4 over seeds); partial needs 5 |
| cfs-subset | not_reproduced | yes | 29: median overlap 3 under all 5 seeds; every subset chosen once |
| fig1-rf-importance | not_reproduced | yes | 32: 1 of 9 in the top 10 under all three measures (0 to 2 over seeds; reading a 3, 0, 1) |
| table2-best-feature-set | partially_reproduced (was not_reproduced) | yes | 35: reading (2) gives 3 of 6 by AUC and by accuracy, the partial band |
| table2-cv-performance | partially_reproduced | yes | 38: 21 of 24 under SMOTE reading a; I recounted the values against the tolerances |
| table3-rf-test | not_reproduced | yes | 41: AUC 54.9, sensitivity 14.3; SVM has the highest accuracy |
| table3-other-classifiers | not_reproduced | yes | 44: 6 of 20 (6 to 8 over seeds) |
| fig2-svm-highest-auc | not_reproduced | yes | 47: SVM is 5th; no seed puts SVM and RF in the top two |
| table4-echographic | partially_reproduced | yes | 50: AUCs match; the accuracy cut-off gives both sensitivities below 45% |
| fig2-hrv-above-echo | not_reproduced | yes | 53: 0 of 6 classifiers above LVMi under either reading |
| other-clinical-auc | partially_reproduced | yes | 56: DBP 0.420 and SBP 0.550; cholesterol is absent |
| fig3-tree-rules | not_reproduced | yes | 59: HRVTi is the root in 2 of 20 repeats, thresholds 18.7 and 11.4 |

On table3-other-classifiers, the selected-subsets variant gives 11, 10, 9, 9, 9 over the seeds, so 3 of 5 seeds are below the band even under the variant. Judging on the paper's subsets, which the criterion names as the configuration, is right.

**Assumptions.** Every outcome marked `assumed: true` states its assumption in `deviations`, and the assumptions are reasonable: the gqrs RR series, the artefact rule, the stationarity test and window, the feature definitions, scikit-learn in place of Weka, the RF importance measures, and SAMME with a re-implemented C4.5.

For cfs-subset, the record replaces the criterion's "subset most often selected" with the median overlap, because all 20 subsets tie. That is stated and reasonable. However, the record sets `seed_sensitive: true` while the rule it actually applies gives 3 under every seed (see the cell 30 quote below).

### 2. Statements the outputs do not support

- **Cell 51:** "each of the eight readings run … holds 2 or 3 of the 8 values". Cell 50 shows six readings: two over all patients and four on the test sets.
- **Cell 30:** "which would be a partial result, so the outcome depends on the seed". The same cell then says "the median overlap, 3 under every seed, settles the outcome". The two sentences contradict each other. Under the rule applied, cell 29 shows no seed dependence.
- **Cell 62 (Summary):** "(the annotations were run as a variant and give the same outcomes)". No reading-a output exists for table2-best-feature-set, table2-cv-performance, fig2-svm-highest-auc or fig2-hrv-above-echo. For fig3-tree-rules, cell 59 prints only the root counts for reading a.
- **README:** "about 30 minutes … half of it reading the 139 ECGs … and detecting beats". Cell 1 gives 572 s of the 30.9 min total in cell 61, which is about 31%.
- **Attempt record, finding 7 (`about: paper`):** "Here that procedure gives Table 2-like values (20 of 24 within 10%), while SMOTE inside each training fold gives AUCs of 52 to 60%". These are round-1 numbers. Cell 38 now shows 21 of 24, and reading-b AUCs of 47.9 to 52.6.
- **Attempt record, finding 1:** "where the ECG has one beat per 0.97 s". The gqrs beats in cell 9 are 126 to 130 samples apart at 128 Hz, about 0.99 s.
- **Attempt record, cohort notes:** "49 F (one more coded m), 90 M". This reads as a 50th female. Cell 4 shows F 49, M 89, m 1, so the "m" patient is one of the 90 males.
- **Attempt record, table3-other-classifiers notes:** "AB's median AUC was 58.3 in the first run and is 58.0 in both runs of this revision". Only the 58.0 can be checked (cells 41 and 44). The note also implies unexplained run-to-run variation.

Every other sentence I checked in the conclusions, the Summary, the README and the notes matches the printed numbers.

**Round-1 reasons.** The `verifications` block restates my round-1 reasons accurately, as close paraphrases with my problem numbers.

### 3. Round-1 points

Resolved:
- **1:** MDL-before now ranks nothing and gives overlap 0 (cell 26).
- **2:** reading (2) is now run (cell 35).
- **3:** the variant is printed per seed with sensitivities, and the judging basis is stated (cell 44).
- **5:** the tie is stated in the conclusion and notes.
- **6:** segment type by class is printed; the 12 records are all low risk, and 5 of the 29 imputed records under reading a are high risk (cell 23).
- **7:** all readings are now crossed and the cut-off scan is added (cell 50).
- **8:** test-set permutation importance is added (cell 32).
- **9:** the `sharee.py` docstring now names gqrs (reading b) as the main analysis.
- **10:** patient 02328 is named in cell 15 and in finding 4.

Partly resolved:
- **4:** 16 cross-validation repeats instead of 20, one seed only. This is stated. It does not threaten table2-cv-performance (21 of 24, a margin of 3).

What remains that bears on a conclusion:
- **table2-best-feature-set partial result.** It sits at the bottom of the partial band. The third match is NB with the CFS set, which wins in 11 of 16 repeats, on one seed, with 16 repeats. The RF and SVM matches are robust (16 and 13 of 16). Seed sensitivity is untested. If NB flips, the outcome falls to not_reproduced.
- **cfs-subset seed flag.** The `seed_sensitive` flag and the cell 30 wording should be reconciled with the median rule. This does not change the outcome.

### 4. Critical findings

No finding in the attempt record is rated `critical`.

I checked whether finding 1 (the beat annotations mark 2 to 3 beats per heartbeat) should be critical. Its cell (9) shows what it states: 37 of 139 records above 1.5 marks per beat, 11 above 2.5, 40 above 120 marks per minute, a maximum of 198.9, and 0.26 s triplets in record 02226. However, ANNOTATORS labels the annotations "unaudited", and the values themselves show the problem (RR intervals of 0.26 s, rates near 200 per minute). It changed the main analysis, which had to switch to gqrs. `major` is the right rating.
