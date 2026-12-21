**A. Outcomes**

| Claim | Outcome | Reason |
|---|---|---|
| participant-flow | reproduced | Cell 19: 9 randomized to INI, 6 to placebo and 14 analysed, all exact. The 16 dataset rows match the 16 who consented; the 21 contacted cannot be tested. |
| medications | blocked (data_missing) | The archive (SHA256SUMS.txt) holds only PD-Table1/2, the data dictionary, LICENSE and 15 reference PDFs. No column in either table records medication. |
| table1-demographics | not_reproduced | Cell 21: 13 of 14 values are within tolerance. Placebo disease duration is 5.17 against 4.6 (tolerance 0.46; SD 2.0 against 1.7). The claims file removed partial-reproduction rules. Levodopa equivalent dose is not in the dataset. |
| table1-groups-similar | reproduced | Cell 23: the smallest p across every KS and chi-squared reading is 0.278. Sex (0.334) and race (likelihood-ratio 0.278) match the printed p. The KS p values (0.46–0.66) do not match the printed 0.59/0.67/0.72. Levodopa equivalent dose cannot be tested. |
| baseline-outcomes-similar | not_reproduced | Cell 29: all eight means are within tolerance. FAS fails on both readings the criterion allows: M1 p = 0.021, and baseline alone with age p = 0.041 (0.037 without age, Welch 0.026). Only M2 gives p ≥ 0.05 for all four, and M2 tests change, not baseline. |
| fas-total-ini-better-than-placebo | reproduced | Cell 31: under the adopted M1, p = 0.0214 (printed 0.02). The four means are within tolerance, INI rises by 2.25 and placebo falls by 2.0. Under M2, p = 0.27, which would make it partial (see B1). |
| fas-percent-change | reproduced | Cell 33, reading (a): INI 5.81% (5.6 ± 0.56) and placebo −6.09%, within tolerance of both −6.5 and −6.4. |
| fas-letters | reproduced | Cells 25/35: under M1, S p = 0.025, F 0.090, A 0.083, and all 12 means are within tolerance. In the data the placebo F and A means fall, against the paper's sentence; the criterion does not judge that. |
| fas-within-group-unchanged | reproduced | Cell 37: paired p = 0.370 (INI) and 0.491 (placebo), identical to the printed values. |
| fas-effect-size | reproduced | Cell 39: d = 1.306 (pooled SD) and 1.325 (mean of SDs), both within 1.33 ± 0.133. |
| fas-within-normal-range | reproduced | Cell 41: all four group means lie in 24.8–52.2 (reading a); 27 of 28 subject scores do (reading b). |
| hy-decreased-ini | reproduced | Cell 43: 2.625 to 2.000, paired p = 0.0383. |
| hy-placebo-unchanged | reproduced | Cell 45: means equal, p = 1.000. |
| hy-between-groups-no-difference | reproduced | Cell 47: M1 0.673, M2 0.114, M3 0.215, all ≥ 0.05. No reading reproduces the printed 0.91. |
| updrs3-decreased-ini | reproduced | Cell 49: 31.5 to 25.625, p = 0.022. |
| updrs3-placebo-unchanged | reproduced | Cell 51: means within tolerance, p = 0.824 ≥ 0.05. The printed p is 0.27 (see B3). |
| updrs1-trend-ini | reproduced | Cell 53: 9.625 to 8.125, p = 0.072 (printed 0.07). |
| bradykinesia-trend-ini | reproduced | Cell 55: 13.125 to 10.25 from the recorded score (reading a), p = 0.087 (printed 0.08). |
| updrs-between-groups-no-difference | reproduced | Cell 57: M1 gives 0.183, 0.890 and 0.755, matching the printed values; every reading is ≥ 0.05. |
| moca-bdi-no-difference | reproduced | Cell 59: M1 MoCA 0.205 and BDI 0.200, all readings ≥ 0.05, and the four post-treatment means are within tolerance. |
| gait-unchanged | reproduced | Cell 61: the smallest p over the six paired tests and M1–M3 is 0.105, and the baseline means are within tolerance under gait-speed reading (a). "Within normal limits" is not judged, as the criterion says. |
| vitals-unchanged | blocked (data_missing) | The archive has no post-treatment SBP, DBP or HR (cells 3/11; checked against the file list and the column list). Glucose, 2 of the 8 tests, can be tested and holds (cell 63): p = 0.055 (INI) and 0.446 (placebo), with the means within tolerance. |
| msa-case-stable | reproduced | Cell 65: 16 of 16 values match exactly for the INI subject with MSA. The dataset codes this subject as a man, while the paper says female (cell 16). |
| safety-no-hypoglycemia | blocked (data_missing) | The archive holds no adverse event records, only the label "Excluded Adverse event". The glucose listing (minimum 63 mg/dL) is shown, and the criterion sets no threshold for it. |

**B. Problems**

1. [affects a conclusion] Cells 25/31, `between_group_readings`. The adopted reading M1 is stated as an assumption, and it is the best-supported one: it reproduces the printed p within 0.01 for 10 of 16 measures. But M1 tests the groups' average over both visits. For FAS, the groups already differ at baseline (cell 29: baseline p = 0.041), while the group-by-time test (M2) gives p = 0.27. The "reproduced" verdict for fas-total, and the S-word part of fas-letters, therefore reproduce the printed statistic and not a treatment effect. The notebook prints both numbers but never sets them side by side. Under M2, fas-total would be partially_reproduced and fas-letters not_reproduced.
2. [affects a conclusion] Cell 21. The placebo disease-duration mean is outside tolerance (5.17 against 4.6). The values [3, 3, 5, 5, 7, 8] differ from what the paper's mean and SD imply. This is a difference between the data and the paper, not a code error, but it decides table1-demographics.
3. [does not affect a conclusion] Cell 25. The placebo paired-t p values for UPDRS I/II/III (0.844, 0.082, 0.824) differ from the printed 1.0, 0.18 and 0.27, although the means match. HY M1 (0.673 against 0.91), MoCA M1 (0.205 against 0.15) and stride M1 (0.372 against 0.19) also differ. Every claim of absence still holds.
4. [does not affect a conclusion] Cell 61. The claims criterion defines stride as 4 m over the number of steps. The notebook uses the dataset column instead, which is 144 in (3.66 m) over steps, and gait speed is 5 m over duration (cell 13). A 4 m stride is a near-constant rescaling (step × stride is 144–147), so the p values would hardly change, but this variant was not run.
5. [does not affect a conclusion] Cell 23 / `ks_readings`. Neither exact nor asymptotic KS reproduces the printed p. On synthetic n = 3 versus 3 inputs, `method="asymp"` returns 0.0 while exact returns 0.10. This is harmless at the study's sample sizes.
6. [does not affect a conclusion] Cell 0 marks vitals-unchanged as blocked, but its glucose half was tested and holds. The status could have said partial testing.
7. [does not affect a conclusion] Claims-file reading: no misreadings found. The cited values (Table 2 p values, Table 1 values, the FAS SDs 8.2/7.1) match `paper/`. Not covered by any claim: the paper's post-treatment gait speeds (INI 1.1, placebo 1.3) look swapped relative to the data (1.29, 1.11).

Helper functions checked on synthetic data: M1 and M2 match independent OLS fits on the subject sum and on the change; Cohen's d readings (a) and (c) match hand calculations; the chi-squared readings run correctly.

**C. Not checked**

- Which JMP model gives HY 0.91 and the placebo UPDRS paired p values. An output listing per-subject placebo UPDRS I/II/III, or a JMP-style RM-MANOVA (Wilks' test on both visits with age) for HY, would have let me check this.
- Whether `pre1_*` is the screening visit. A dated visit field, if any exists, would settle it. It only matters for MoCA and the walk, and cell 27 shows no conclusion changes.
- The source of the placebo disease-duration difference. Printing each subject's duration from PD-Table2 `Disease_Dur` beside PD-Table1 was covered by the agreement check in cell 7, so the two tables agree with each other; the difference is between the data and the paper.
- What the printed 95% intervals bound. The claims file does not judge them.
