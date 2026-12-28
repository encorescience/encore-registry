## A. Outcomes

`docs/protocol.md` and `docs/archives/` were not among my files, so I could not read the protocol's rule for readings that disagree. Where the readings give different outcomes I use `partially_reproduced` and say so. "Main" means the first readings (m1, a2, e1, w1) with p2 pairing. All results come from 88 people, not the paper's 28.

| Claim | Outcome | Reason |
|---|---|---|
| table1-cohort | blocked (data_missing) | The 28 people are not identified. No FTD subset matches Table 1 (0 of 378,378), and no CN recording reaches 20 min (max 17.0; paper 20 to 23). |
| epoch-length-5s | partially_reproduced | (a) 5 s is best for trees AD/CN (72.96 vs 70.42 and 71.86), but 10 s is best for forests FTD/CN (70.33 vs 69.75, and under all five seeds). In (b) and (c) 10 s has the highest mean. Provisional, see B4. |
| lopo-adcn-decision-trees | reproduced | 76.0% is inside 72.7 to 84.3. Every full-cohort reading passes (73.9 to 78.6). The SD is 16.4 against the paper's 5.8. |
| lopo-ftdcn-random-forests | not_reproduced | 77.7% is below 79.2. All readings and seeds fail (75.8 to 77.7). |
| lopo-adcn-ranking | partially_reproduced | Forests are first (79.9) and trees second (76.0), the reverse of the paper. The last two are kNN and Naive Bayes. |
| lopo-ftdcn-ranking | partially_reproduced | Forests are first (77.7), but SVM is second, trees third and Naive Bayes last. Under m2, SVM edges out forests (76.6 vs 76.2), which would be not_reproduced. |
| lopo-adftd-low-accuracy | partially_reproduced | Only (ii) holds (53.7 vs 69.5 and 69.9). Trees score 56.2, below 62, and are not first. The SVM and Naive Bayes SDs are 6.6 and 8.8, below 9.9. |
| lopo-adftd-ftd-called-ad | partially_reproduced | More than half of FTD epochs are called AD for five of six classifiers (60.4 to 98.0%). Naive Bayes gives 3.8%. |
| table4-adcn-decision-trees | partially_reproduced (readings disagree) | Main passes (77.7 / 74.2), as do m2, e3 and w3. Under e2, sensitivity is 73.2 (a) or 72.7 (b), below 74.16. Main alone would be reproduced. |
| table4-ftdcn-random-forests | partially_reproduced (readings disagree) | Main fails both values (61.6 / 92.0; specificity limit 91.3). Under m2, e2, e3, w2 and w3 specificity is 90.1 to 90.8, so one value passes. Sensitivity is about 25 points low throughout. Main alone would be not_reproduced. |
| table4-other-pairs | partially_reproduced | Three of four values pass. Trees FTD/CN sensitivity is 57.6 against 82.2. |
| kfold-mostly-above-90 | partially_reproduced | Main gives 29 of 54 (27 to 39 needed). This is fragile in both directions, see B1 and B2. |
| table2-kfold-accuracies | partially_reproduced (readings disagree) | Main: forests trail kNN by 1.05, 1.34 and 4.85 points, so the order holds in no problem, and all three Naive Bayes values fail. Under e2 and e3 (two folds, no ANN) forests are first and Naive Bayes last in all three. Main alone would be not_reproduced. |
| kfold-exceeds-lopo | partially_reproduced | 16 of 18 differences are positive, with a mean of 16.5. Naive Bayes is negative for AD/CN and AD/FTD. |
| knn-adcn-kfold-inflation | partially_reproduced (readings disagree) | Main passes both (97.7 and 67.8). Under e2 and e3, 10-fold kNN is 78.7 and 79.3, below 86.4, though still above leave-one-patient-out (about 61 on six pairs). Main alone would be reproduced. |

The paper states no chance level. The notebook's larger-class reference is about 54 to 56%, and AD/FTD accuracies are close to it.

## B. Problems

1. **[affects a conclusion] Artifacts are left in, although the paper removed them** (main cells 4, 10 and 14; readings cell 7).
   - Reading a2 is a forced departure from the paper, not something its text allows. 67 of 88 raw files exceed 1000 µV.
   - The README sentence after the one printed in cell 10 tells users to use `derivatives/` if the missing marks are an issue. The notebook does not quote it.
   - On the cleaned files, one fold gives 42 of 54 scores above 90%, which would make `kfold-mostly-above-90` reproduced. ANN AD/CN rises from 76.9 to 94.3 and SVM from 75.4 to 93.3.
   - On six pairs, Naive Bayes AD/CN leave-one-patient-out rises from 51.9 to 76.8.
   - The low Naive Bayes, SVM and ANN results therefore cannot be put down to the paper's method. The cleaned files use ASR and ICA, so they are not the paper's method either. They need full runs and a prominent caveat.

2. **[affects a conclusion] The ANN is missing from the alternative readings, and the stated reason is wrong** (readings cell 0, "No outcome is decided by it alone").
   - Under e2 and e3 the other five classifiers give 24 of 45 above 90%.
   - `kfold-mostly-above-90` then needs at least 3 of 9 ANN scores above 90 to stay partial. The ANN had 0 of 9 in the main run, so not_reproduced is likely under those readings.

3. **[affects a conclusion] Band energy (e1, e2, e3) changes 10-fold outcomes** (readings cells 4, 6 and 8).
   - It affects `knn-adcn-kfold-inflation`, `table2-kfold-accuracies`, `table4-adcn-decision-trees`, `table4-ftdcn-random-forests` and probably `kfold-mostly-above-90`.
   - The text (Section 2.2, five filters, then energy) is closest to e3, yet e1 is main. The claims file's own check raises this.
   - The 10-fold readings use only two folds.

4. **[affects a conclusion] The epoch-length test is reduced and underpowered** (epoch notebook cells 3 to 6).
   - The criterion asks for 18 classifier-problem pairs. The ANN is absent, forests are absent at 2 s, and only 6 pairs or 2 folds are used.
   - 10 s leads 5 s by 0.59 points in (b) and 0.52 in (c) over 15 pairs. An ANN advantage for 5 s of about 3 points per problem would reverse either one and could give reproduced.
   - The differences in (a) are within about 1.3 standard errors. No m2, e2, e3 or w readings were run for this claim.

5. **[affects a conclusion] Near-ties are decided by seed or reading** (main cell 39; readings cells 6 and 8).
   - Forests miss the 1-point margin for AD/CN by 0.05. Three of four other seeds pass it on two folds, which would give partially_reproduced for `table2-kfold-accuracies`.
   - The m2 swap of SVM and forests in FTD/CN is 0.4 points.

6. **[does not affect a conclusion] p2 replaces p1, the claims file's first reading** (main cell 13).
   - The departure is disclosed and justified by run time. Six controls (sub-060 to sub-065) are never tested in FTD/CN.
   - From the per-person values in cell 21, forests FTD/CN would reach only about 78.8% even if those six were perfect, still below 79.2. This is an approximation, because it ignores changes in the training sets.

7. **[does not affect a conclusion] Results at the paper's sample size are weaker** (readings cell 9).
   - Trees AD/CN average 67.5% over three cohorts of 28, and p1 on cohort 0 gives 66.2%. Both are below 72.7.
   - The reproduced headline holds for the larger sample, and this should be stated beside it.

8. **[does not affect a conclusion] The ANN is subsampled and lightly validated** (main cells 12, 14 and 35).
   - It uses every second pair and 3 of 10 folds, and was compared with Weka for 5 passes only, not 500.
   - I compared 500 passes on small synthetic data. On well-behaved features the port matches Weka. On heavy-tailed features probabilities diverge (up to 0.77 in single precision), but labels agree for 96% and accuracy is 52.5% against 55%.

9. **[does not affect a conclusion] The J48 seed row is not a robustness check** (readings cell 6). It is identical to main in every column. In my synthetic test the seed did not change J48's confusion counts either.

10. **[does not affect a conclusion] `kfold` differs slightly from Weka's own routine.** It reseeds the training shuffle per fold (`seed + k`) instead of continuing one generator. Fold membership is unaffected.

**Checks that passed**
- Synthetic sines give the expected epoch count, variance, band placement and energies in `features`, and `preprocess` removes 80 Hz.
- `knn_guess` matches Weka's IBk.
- An independent search also finds 0 FTD subsets matching Table 1.
- I found no participant leakage in `lopo`. The leakage in 10-fold is the paper's design.
- The claims file's Table 2 to 4 values and its count of 44 of 54 match the paper. I found no misquotation, only the a2 and e1 issues above.

**Blocked claim, checked in the archive.** Snapshot 1.0.9 has 36 AD, 23 FTD and 29 CN, with only sex, age, group and MMSE in `participants.tsv`. The README does not mention the 28-person study or mark a subset. Group sizes of at least 10, 10 and 8 exist, but that does not test the claim. No part is testable.

## C. What I could not check

- **Figure 1, and Equations 1 to 4:** they are missing from the supplied text, so e1, e2 and the filter order drawn in the figure rest on the claims file.
- **Real-data results:** I did not download recordings or re-run the notebooks, as instructed.
- **Outputs that would settle the open points:**
  - all six classifiers on the cleaned recordings, with all p2 pairs and ten folds;
  - the ANN under m2, e2 and e3 in 10-fold;
  - full ten-fold runs for e2, e3 and several seeds;
  - all p2 pairs for SVM FTD/CN under e2 and e3, and for the two other Table 4 pairs under each reading;
  - the epoch-length averages over all 18 pairs, including the ANN and forests at 2 s;
  - p1 on all 88 people for the two headline results;
  - a 500-pass comparison of the ANN port with Weka on real epochs.
