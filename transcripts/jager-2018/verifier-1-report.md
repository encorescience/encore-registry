**A. Outcomes** (26 claims in the claims file: 22 tested in `reproduce_jager_2018.ipynb`, 4 in `reproduce_jager_2018_tpehgdb.ipynb`; no claim is treated as blocked)

| Claim | Outcome | Reason |
|---|---|---|
| tpehgt-composition | partially_reproduced | Cell 19: 15 of 16 values hold. All counts and week means match exactly. The mean length of non-pregnant intervals is 102.2 s against 92 ± 9.2 s. |
| labor-split-counts | reproduced | Cell 21: the "at most 3 weeks" boundary gives 35/12/41/12 exactly. |
| fig5-6-example-spectrograms | reproduced | Cell 24: t011 is higher than p006 for S3 and TOCO on both measures and both filter orders (ratios 2.99 to 37). |
| fig7-b1-peak-frequency | not_reproduced | Cell 27: reading (a) gives 1.014 to 1.439 Hz and reading (b) 1.000 to 1.871 Hz. Neither lies within 1.08 to 1.65 Hz. |
| harmonics-b2-b3 | reproduced | Cell 29: both harmonics match in 44 of 84 intervals (0.524), against 0.29 in the preterm reference. This is one interval above the threshold. |
| table1-contraction-pa-b1 | not_reproduced | Cell 31: at most 5 of 16 values within tolerance under any reading, and the group order fails in every reading. |
| table1-dummy-pa-b1 | not_reproduced | Cell 33: at most 8 of 16 within tolerance (order 2), and the group order fails. |
| table1-ratio-toco-s2 | not_reproduced | Cell 36: TOCO>S2 order holds in 1 of 4 cases (main reading) and 3 of 4 (order 2). Values within tolerance: 1 of 8 (main). |
| fig13-dummy-above-contraction | partially_reproduced | Cell 38: 11 of 12 EHG pairs hold in every reading; S2 preterm labor fails (0.88). The TOCO ratios fit the range except preterm nonlabor in the main reading (0.576). |
| fig13-s1-strongest-dummy | reproduced | Cell 40: S1 is highest in 4 of 4 groups in every reading. |
| term-above-preterm-pa-b1 | partially_reproduced | Cell 42: at the claim's seed 4 of 6 cases hold (S2 and S3 contraction p = 0.011). The other seeds give 6 of 6. Contraction p of 0.008 to 0.011 sits far from the printed ≤1e-3. |
| fig13-term-labor-drop | reproduced | Cell 44: all four TOCO conditions hold in every reading. |
| fig15-nonpregnant-like-preterm | partially_reproduced | Cell 46: 3 of 4 signals under every reading; TOCO is closer to term. |
| fig15-dummy-more-separable | partially_reproduced | Cell 48: dummy is higher for S2, S3 and TOCO and not for S1 (0.109 against 0.474), at all 5 seeds. All six values are about 3 to 4 times the printed ones. |
| fig16-se-b1-toco | partially_reproduced | Cell 50: under O1a, (i) and (ii) hold and (iii) fails in 3 of 4 groups. The digital reading fails (i), and the mV reading is degenerate. |
| table2-pa-top-ranked | reproduced | Cell 52: the top three features are PA in 4 of 4 rankings, for every seed and both O1 readings. |
| table3-pa-b1-classification | not_reproduced | Cell 54: 10 of 12 CA within tolerance (both S2+TOCO contraction CAs are out). The all-contraction AUC is 62.9 against 76.8. The all-interval ordering is reversed at every seed. |
| table4-s2-se-b2-most-selected | partially_reproduced (weak) | Cell 58: at the claim's seed under O1a, S2 SE_B2 is selected in 7 of 8 tasks but only ties for most often selected, and it is never 1st or 2nd. The digital reading fails at the claim's seed (S2 SE_B3 8 against 7). |
| table5ab-preterm-term-classification | reproduced (fragile) | Recomputed from cell 63 (see problem 1). Digital reading with the selection rerun at the claim's seed: all 8 CA and AUC values within tolerance. Dummy minus contraction CA is +2.36 and +2.30, but the sign flips in one variant at 3 of the other 4 seeds. |
| table5cd-labor-nonlabor-classification | reproduced | Recomputed from cell 65. Digital reading with the paper's subsets: 8 of 8 values within tolerance at all 5 seeds, and S2+S3 dummy CA is above contraction CA at all seeds. O1a fails (contraction S2+S3 AUC ≈ 97 > 96.57). |
| table6-nonpregnant-one-toco-feature | not_reproduced | Cell 60: no task selects a single TOCO SE in B2 or B3 under either reading. Under the digital reading, 3 of 4 tasks select a single feature, but it is TOCO SE_B1. S2+S3 counts are within tolerance in at most 2 of 4. |
| table7-nonpregnant-classification | reproduced | Cell 67: under the digital reading, 8 of 8 CA ≥ 98 for both feature sources at every seed. The paper's subset gives np-p contraction S2+S3 CA 99.06, matching the paper exactly. Caveat in problem 2. |
| tpehgdb-pa-top-ranked | not_reproduced | tpehgdb notebook, cell 9: the first feature is an SE at every seed (first PA at rank 3 to 5). Caveat in problem 3. |
| tpehgdb-se-most-selected | not_reproduced | tpehgdb notebook, cell 11: at the claim's seed the early task has 2 SE in the top 8 (needs 4). Both tasks hold only at offset 3000. |
| tpehgdb-table10-classification | reproduced | tpehgdb notebook, cell 13: every setting is within tolerance at every seed (early 99.3 to 100% CA, all records 94.4 to 95.7% CA, AUC 98.8 to 99.3%). |
| tpehgdb-outperforms | not_reproduced | tpehgdb notebook, cell 16: 10-fold CA for all records is 94.60, not above 96.25, at every seed. |

No selection in the paper states a chance level. All classification sets are balanced, so chance is 50%.

**B. Problems**

1. [affects a conclusion] `judge5` (cells 63 and 65) has a scoring bug. `within += (CA check) + (AUC check)` adds two numpy bools, which numpy treats as a logical OR, so each task adds at most 1. A synthetic check confirmed it: two True values sum to 1. As a result, "values within (of 8)" can never exceed 4. Both Table 5 claims look like failures in the notebook. Recounted from the printed values, table5ab is 8 of 8 (digital reading, selection rerun) and table5cd is 8 of 8 (digital reading, paper's subsets).
2. [affects a conclusion] The digital-units reading of O1 (`interval_features`, `SE_PREFIX` "digital") sets r = 0.15 ADU. The non-pregnant records are stored at 13107 ADU/mV against 819 for pregnant records, so their tolerance is 16 times smaller in mV. Relative to the segment SD it is about 0.007 SD against about 0.09 SD (cell 50 SDs). The near-perfect separation in table7, the SE-only selections in table6, and the fig16 failure of (i) under this reading follow from the storage gain, not the physiology. The exact 99.06% match suggests the paper had the same artefact, so table7 counts as reproduced. The notebook does not say this. A tolerance fixed in mV for every record (0.15/819 mV) would separate gain from signal. For the pt and ln tasks every record has gain 819, so this does not affect Tables 2, 4 and 5.
3. [affects a conclusion] Undefined sample entropies are filled with ln(K(K−1)/2), about 13.9 per interval and about 20.3 per whole record (cell 16; tpehgdb cell 3). The notebook calls this "a standard choice"; it is not, and it is the author's own assumption. In the tpehgdb data all 21 affected records are term records. The early-record ranking's top four (S3 SE_B3, S2 SE_B1, S2 SE_B3, S2 SE_B2) and the all-record top feature (S1 SE_B3, 14 filled) are exactly the columns with filled values. In the Bhattacharyya criterion, the variance-ratio term 0.5·ln((v1+v2)/(2√(v1v2))) grows sharply with a few outliers near 20, so the SE-first rankings that fail tpehgdb-pa-top-ranked are probably an imputation artefact. The same filling drives the S2+S3 non-pregnant selections in table6 (S3 SE_B2/B3, 46 and 47 of 53 filled), though table6 fails on its S2+TOCO part regardless.
4. [affects a conclusion] The tpehgdb notebook runs only the digital reading of O1. O1a was skipped on runtime grounds (estimated 2.5 h with three processes, cell 6). That is not prohibitive, and O1 changes the SE features that decide tpehgdb-pa-top-ranked and tpehgdb-se-most-selected.
5. [does not affect a conclusion] The adopted reading is stated inconsistently. Cell 0 says outcomes rest on the digital reading, cell 17 says they rest on O1a, and the tpehgdb notebook says the main notebook adopts the digital reading.
6. [does not affect a conclusion] SMOTE and ADASYN are applied before cross-validation, and selection (O9b) runs on the whole balanced set before CV. This follows M6 and the paper, but it inflates CA and AUC. The tpehgdb variant with ADASYN inside the folds (`cv_qda_inner`, tpehgdb cell 14) gives Se 0 and AUC exactly 50.00. That points to a degenerate QDA (rank-deficient covariance with a 1e-9 ridge), so the variant does not test what it claims to.
7. [does not affect a conclusion] fig7: in 24 of 123 values the B1 "peak" is the lower band edge (1.000 to 1.04 Hz), i.e. the tail of B0 and not a component. The claims file's measure (maximum within B1) admits these points. That is a weakness of the criterion; the notebook applies it correctly.
8. [does not affect a conclusion] Bhattacharyya values are about 3 to 4 times Table 2's (cell 48). The formula in `bhattacharyya` matches the Gaussian Bhattacharyya distance; I checked it on synthetic data (0.1246 against the expected 0.125). The paper's scale is therefore some other quantity (O8). Rankings are unaffected.
9. [does not affect a conclusion] Several outcomes rest on ties or margins: table4 (a tie at 7), harmonics (44 of 84), and the term-above-preterm p-values straddling 0.01 across seeds.

These checked out: `sample_entropy` matches a brute-force Richman-Moorman implementation exactly, `QDA` agrees with sklearn's predictions, `_FoldStats.mce` equals a looped QDA cross-validation error, and `spectrum`/`band_measures` recover planted peaks. The pooled t-test, the labor rule, the M2 filtering order (cell 6, order 4 fits the depositors' filtered channels in 124 of 124 cases), and the claim seeds also follow the claims file.

**C. What I could not check**

- Whether problem 3 drives the tpehgdb rankings. Needed output: per-feature undefined counts by class and early/later group, and the Bhattacharyya ranking with those records excluded (or with SE capped).
- tpehgdb claims under O1a. Needed output: the ranking and selection with r = 0.15·SD.
- The gain artefact (problem 2). Needed output: table6, table7 and fig16 rerun with one tolerance in mV for all records.
- Corrected Table 5 counts. Needed output: a fixed `judge5` printing CA and AUC hits separately.
- fig7 with only true local maxima inside B1 (edge maxima excluded).
- QDA posterior diagnostics for `cv_qda_inner`, to explain why the inside-fold variant degenerates.
- The non-pregnant interval length (102 s against 92 s). Cell 13 shows boundaries shared with term records; I could not check which annotation set the paper's 92 s came from. The paper is silent on this.
