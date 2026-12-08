**A. Outcomes**

| Claim | My outcome | Reason |
|---|---|---|
| fig2a-nqi-pd-vs-controls | blocked (data_missing) | Sex, age and education are in neither GT table (cell 9). PhysioNet's file list (SHA256SUMS) and project page list only the two GT csvs, the zip, nqDataLoader.py and readme.ipynb, so I confirmed this on the archive. A partial test is possible: medians are PD > control in 288/288 combinations, and a typing-speed-only model gives p = 3.6e-4 (cell 59). |
| table1-nqi-means | partially_reproduced | Mann-Whitney p < 0.001 in 288/288 combinations. No combination puts both means in tolerance: the control mean is never within 0.060 ± 0.006 (best is 0.067, with max132) (cell 32). |
| table1-nqi-covariates-not-significant | blocked (data_missing) | Three of the four covariates are not in the archive. Typing speed is, and its p in the nQi + typing speed model could have been printed, but cell 59 prints only the nQi term. |
| fig2b-denovo-vs-controls | blocked (data_missing) | Same reason as fig2a. Typing-speed-only variant: p = 0.003 (all controls) and 0.008 (De-novo controls), de-novo PD higher. |
| fig2b-early-pd-vs-controls | blocked (data_missing) | Same reason. Variant: p = 0.0017 (all controls) and 0.016 (Early-PD controls). |
| fig3-nqi-auc | reproduced | AUC is 0.735 to 0.802 across all 288 combinations and 5 seeds, all within 0.81 ± 0.08. CI of the first combination: DeLong 0.678 to 0.875 (cell 34). The claim's "best of the three measures" fails: alternating finger tapping (AFT) has AUC 0.833 against nQi in 0/288 combinations, and the deposited nqScore (0.807) loses too. The criterion does not test this part (see B1). |
| table4-early-pd-auc | reproduced | 198/288 combinations reach ≥ 0.828 (range 0.756 to 0.915), stable across seeds (cell 36). The plain reading (raw features, /108) gives 0.816, just outside. |
| table4-denovo-auc | reproduced | 288/288 within 0.77 ± 0.077 (0.728 to 0.771) (cell 38). |
| window-level-auc | reproduced | 132/144 within 0.79 ± 0.03. First combination: 0.783, CI 0.756 to 0.810, 1083 windows (cell 40). |
| fig3-aft-auc | partially_reproduced | AUC 0.833 on 37 PD and 39 controls, inside the 0.095 tolerance by 0.012 but above the paper's whole CI (0.64 to 0.83). The adjusted p cannot be computed (no demographics). The notebook calls the claim blocked, but its AUC half was tested. |
| fig3-skt-auc | reproduced | AUC 0.609 against 0.61 ± 0.10 (cell 20). The adjusted p cannot be computed, and the criterion does not require it. |
| fig3-nqi-vs-aft-delong | not_reproduced | nQi's AUC is lower than AFT's in all 288 combinations (z −1.35 to −0.71, p 0.18 to 0.48). Deposited nqScore: z = −0.66 (cell 51). The notebook marks this blocked through its dependency, but the test ran and needs no covariates. |
| fig3-nqi-vs-skt-delong | partially_reproduced | p is never below 0.001 (range 0.0089 to 0.099). 252/288 combinations have p < 0.05 with nQi higher. Deposited nqScore: p = 0.0059 (cell 49). |
| fig3-aft-vs-skt-delong | reproduced | AFT 0.833 vs single key tapping 0.605, DeLong p = 0.0020 (paper 0.008), which meets the criterion (cell 24). The notebook's "blocked" label is not justified. |
| table1-aft-means | reproduced | PD 95.37, controls 128.99, p = 6e-7 (cell 16). |
| table1-skt-means | reproduced | PD 162.88, controls 170.85, p = 0.085, so the difference is not significant, as claimed (cell 18). |
| table1-updrs-means | reproduced | Means 20.61 and 1.92, p = 1.9e-15, AUC 1.0 (cell 14). |
| table2-equal-cost-cutoff | reproduced | 64/288 combinations put all four values in tolerance, under every seed (45 to 66). Deposited nqScore gives exactly 0.078, 30/12/36/7 (cell 43). |
| table2-fn-cost-double-cutoff | reproduced | 29/288 combinations (20 to 36 across seeds). Deposited score matches the paper exactly (cell 45). |
| table2-fp-cost-double-cutoff | reproduced | 48/288 combinations (42 to 53 across seeds). Deposited score matches exactly (cell 47). |
| table3-combined-matched | blocked (data_missing) | Sex, age, education and disease duration are absent; I confirmed this on the archive. The testable part (typing speed) is within tolerance with Mann-Whitney p = 0.28 to 0.35 (cell 55). |
| table3-denovo-matched | blocked (data_missing) | As above. Typing speed is within tolerance, p = 0.48 to 0.54 (cell 56). |
| table3-early-pd-matched | blocked (data_missing) | As above. Typing speed is within tolerance, p = 0.33 to 0.48 (cell 57). |
| typing-duration | reproduced | 14.10 min (SD 2.91) per test, 14.33 per subject (cell 53). |

That is 24 claims: 13 reproduced, 3 partially reproduced, 1 not reproduced, 7 blocked.

**B. Problems**

1. [affects a conclusion] Claims file, fig3-nqi-auc. The statement includes "the best of the three motor measures", but the criterion tests only the AUC. The notebook's own output (cell 34) shows nQi below AFT in 0/288 combinations. I mark the claim reproduced because the criterion says so, but the comparative half fails, so this is a misreading of the paper by the claims file.
2. [affects a conclusion] Cells 22, 24 and 50 to 51. fig3-aft-auc, fig3-aft-vs-skt-delong and fig3-nqi-vs-aft-delong are labelled "run, blocked". Only the adjusted p of fig3-aft-auc needs missing data. Both DeLong tests ran on the deposited scores and their criteria are decidable: one reproduced, one not reproduced.
3. [affects a conclusion] fig3-aft-auc, cell 22. The AUC of 0.833 sits at the edge of tolerance and outside the paper's CI. The deposited AFT scores give a higher AUC than the paper reports, and even the variant that keeps all 85 subjects with mean imputation gives 0.811. This difference also drives problem 1 and the not_reproduced outcome of fig3-nqi-vs-aft-delong. The notebook reports the numbers but does not flag the discrepancy.
4. [does not affect a conclusion] Recomputed nQi is not the paper's nQi. Its Spearman correlation with the deposited nqScore is 0.68 to 0.85, and its spread is narrower (PD SD 0.049 against the paper's 0.085) (cells 28 and 32). The deposited nqScore reproduces Table 1 and Table 2 exactly, so the gap comes from unrecovered method details, not from the data. table1-nqi-means and the nQi DeLong tests are judged on the recomputed scores, as the claims file directs.
5. [does not affect a conclusion] `window_features`. v_de is computed between consecutive kept keys, so a pair separated by a dropped key such as Shift is treated as consecutive. Using the loader's key filter as a variant changed the AUC by less than 0.001 (cell 30).
6. [does not affect a conclusion] Outcomes are chosen as "any of 288 combinations" (or 144) and, for Table 2, also over two Youden readings. The criteria allow this, but the many comparisons make a near match likely. For example, the first matching 1/1 combination falls outside tolerance under 2 of the 5 seeds, although other combinations match under every seed. The two Youden readings give identical results throughout, since 43/42 ≈ 1.
7. [does not affect a conclusion] Data finding in cells 3 and 7: in 8 of 31 Early-PD subjects the two typing files are 5 to 50 days apart, against the Methods' 7 to 30.

On helpers: I tested `roc_auc`, `delong` (SE against a bootstrap), `delong_test`, `youden_cutoff` (cost direction) and `window_features` (histogram bins, v_de, the 30-press threshold) on synthetic inputs, and all behaved correctly. Training and test cohorts are disjoint, and feature and target scaling use only the training cohort, so there is no leakage. The paper states no chance level other than an AUC of 0.5.

**C. What I could not check, and the output that would have let me**

- table1-nqi-covariates-not-significant: the typing-speed coefficient and p from the nQi + typing speed model in cell 59 (the one covariate the archive holds).
- fig3-nqi-auc and fig3-aft-auc: DeLong and bootstrap CIs across all combinations, not only the first one.
- The AFT discrepancy (problem 3): AFT AUC under other handling of the 9 missing subjects, and per-cohort AFT means against Table 1's cohort values, if the paper's supplement gives them.
- Table 2: which O4 reading the matching combinations come from, as a count by reading for each row. Cells 43 to 47 print only the counts for the /108 target.
- The cell 27 output is cut off in the saved notebook beyond row 37. I relied on the summaries in cells 28 to 51.
