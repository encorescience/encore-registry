**Verifier report, round 1: Gado & Gamer (2025), OSF:mc85y**

The claims file has 36 claims. The notebook tests all 36 and treats none as blocked. I judge 33 reproduced and 3 partially reproduced.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| sample-exp1 | reproduced | Cell 12: 48 kept, age 23.06 (SD 3.28), range 18–32, all female. |
| sample-exp2 | reproduced | Cell 12: 48 kept, age 23.48 (SD 3.96), range 19–37, all female. |
| ratings-likeability | reproduced | Cells 14 and 16: F = 209.54 and 177.85, matching the paper exactly; friendly rated higher. |
| ratings-fear | reproduced | Cell 18: F = 48.04 and 55.08, exact; unfriendly rated higher. |
| ratings-anger | reproduced | Cell 20: F = 98.14 and 99.83, exact; unfriendly rated higher. |
| ratings-attractiveness-behavior | reproduced | Cell 22: all four F values exact, including the df of 92 for previous behavior; 4 of 4 hold. |
| ratings-fear-spai | reproduced | Cell 24: SPAI F = 7.16 (p = .010) and 7.72 (p = .008), both slopes positive. |
| ratings-fear-interaction-exp2 | reproduced | Cell 26: F = 6.17, p = .017; the slope against SPAI is 10.57 for the unfriendly agent and 2.22 for the friendly one. |
| ratings-other-effects-ns | reproduced | Cell 28: no other SPAI term or Condition × SPAI term has p < .05. |
| acq-hr-exp1 | **partially_reproduced** | The notebook says reproduced (cell 32), based on one seed. The early acceleration cluster is 11 samples long and sits exactly at the discrete critical length of 10 to 11. It is significant in only 2 of the 5 seeds in cell 32 (p = .038 and .048) and in 0 of the 5 reruns in cell 40 (p = .051), so 2 of 10 runs in all. The deceleration cluster is significant in every run. "One significant cluster in that pattern" is the claims file's rule for a partial outcome. |
| acq-hr-exp2 | reproduced | Cell 34: two condition clusters (0.6–2.1 s rising, 3.4–5.0 s falling), significant under all five seeds. |
| acq-pupil | reproduced | Cell 36: the Exp 1 cluster covers 90% of the window; Exp 2 has one significant cluster (2.3–4.8 s); unfriendly is higher in both. |
| acq-scr-none | reproduced | Cell 38: no significant condition cluster under reading (b), reading (a) or the LMM variant. This rests on only 17 and 16 complete pairs (see B4). |
| acq-physio-no-spai | reproduced | Cell 40: no SPAI or interaction cluster under either reading. The smallest p is .064 (Exp 2 heart rate, interaction). |
| physio-data-quality | partially_reproduced | Cell 42: the excluded counts (6, 6, 7, 7, 0, 0) and the ECG and EDA means match. The pupil usable-data means are 96.91% and 95.85% against the paper's 89.81% and 88.23%. |
| acq-dwell-roi | reproduced | Cell 46: F = 254.71 and 286.84, exact; head > body. |
| acq-dwell-condition | reproduced | Cell 48: F = 9.02 and 12.66, exact; unfriendly > friendly for both head and body. |
| acq-dwell-spai-exp2 | reproduced | Cell 50: Exp 2 F = 4.81, p = .029, negative coefficient. Exp 1 p = .958. |
| acq-shifts-condition | reproduced | Cell 52: F = 15.21 and 24.29, exact; unfriendly higher. |
| acq-shifts-roi-exp1 | reproduced | Cell 54: F = 19.96; head 11.58 vs body 8.96 shifts. |
| test-dwell-exp1 | reproduced | Cell 56: F = 5.86, p = .017; friendly higher. |
| test-shifts-exp1 | reproduced | Cell 58: condition F = 8.95; interaction F = 3.88 (p = .051) with a positive slope. |
| test-shifts-roi | reproduced | Cell 60: F = 30.55 and 53.08; body > head. |
| test-gaze-exp2-ns | reproduced | Cell 62: only the ROI term of the shifts model has p < .05. Dwell-time condition F = 1.28. |
| dist-exp1-phase | reproduced | Cell 64: F = 30.75; test > habituation. |
| dist-exp1-three-way | reproduced | Cell 66: F = 5.09, p = .026; slope +0.73 m per SD of SPAI. |
| dist-exp1-phase-condition-ns | reproduced | Cell 68: F = 2.58, p = .111. |
| dist-exp2-condition | **partially_reproduced** | Cell 70: reading (a), the code's selection, gives F(1, 46) = 4.44, matching Table S6 exactly. Reading (b), every test-phase sample as the Methods say, gives F(1, 92) = 0.51, p = .478. The result holds under one of the two readings the paper allows (see B2). |
| dist-exp2-visible | reproduced | Cell 72: F = 5.66, p = .022; unfriendly higher. |
| dist-exp2-spai-ns | reproduced | Cell 74: neither term has p < .05 in any of the three models (smallest p = .082); the SPAI slope is negative in all. |
| room-time-ns | reproduced | Cell 76: every term has p ≥ .05; the F values and df (163, 90) match Table S7. |
| fov-time-exp2 | reproduced | Cell 78: F(1, 91) = 3.17, p = .078; friendly 49.4 s vs unfriendly 39.6 s; no SPAI term significant. |
| clicks-exp1 | reproduced | Cell 80: F = 11.70; friendly higher; both SPAI terms have p > .5. |
| supp-hr-phase | reproduced | Cell 84: Exp 1 phase F = 14.32 (habituation higher); test-phase t = 0.99, p = .324; Exp 2 phase p = .076. |
| supp-scl-phase | reproduced | Cell 86: all parts hold. Exp 1 phase 30.12 and phase × SPAI 4.19; Exp 2 phase 21.86 and condition 3.49; Holm p is .034 for alone vs friendly and .168 for friendly vs unfriendly. |
| supp-pupil-phase | reproduced | Cell 88: Exp 2 phase F = 25.89 (test wider); the smallest p of any other term is .089. |

The paper states no chance levels, so there was nothing to compare.

### B. Problems

1. **[affects a conclusion]** Cells 32 and 40 (`run_cluster`, `sig_clusters`): acq-hr-exp1 is judged on the first of five seeds, but the notebook's own repeats disagree. The two-cluster result appears in 2 of 10 runs (the per-seed counts are [2, 1, 1, 2, 1] and [1, 1, 1, 1, 1]). The cell 40 rerun is never reconciled with cell 32. The early cluster's Monte Carlo p is about .04–.05, so with 1000 permutations the outcome is effectively a coin flip. The code's OLS variant (reading (a)) is just as borderline, at p = .045.
2. **[affects a conclusion]** Cell 70: the two readings of dist-exp2-condition give opposite outcomes. The criterion says to judge "under each reading" but gives no rule for combining them; this is a gap in the claims file, reported here and not corrected. The paper's df (1, 46) and its F identify the code's selection as what was reported. The analysis the Methods describe ("every time point") does not show the effect, and the claims file elsewhere follows the Methods where Methods and code disagree. The effect therefore depends on dropping the roughly 13,900 samples in which both agents are visible at once.
3. **[does not affect a conclusion]** Cells 9 and 42: the pupil usable-data share is computed only one way: the `Proportion` column, averaged over the phases `check_physio` keeps. The Methods describe 50 Hz sample-level missingness, with phases over 25% missing excluded. The notebook never tries another phase selection or the sample-level definition to explain the 7-point gap. The outcome is partial either way.
4. **[does not affect a conclusion]** Cells 10, 30 and 38 (`acq_data`): the skin conductance Ns (34 and 31 participants; 17 and 16 with both interactions) do not match the Figure 3 legend (37 and 41). The SCR check drops 0 and 2 interactions, not the drop the claims file says produces the legend's N. The data file evidently already omits interactions. The judged complete-pairs test runs on about 17 participants, so this absence claim has low power. The direction is consistently unfriendly < friendly, and Exp 2 reaches p = .069 under reading (a).
5. **[does not affect a conclusion]** Cell 42: 5 of the 6 Exp 1 ECG exclusions and 4 of the 6 Exp 2 exclusions are participants absent from `hr.csv`. The notebook counts them as excluded for less than 75% usable data, but never checks why they are absent.
6. **[does not affect a conclusion]** Cell 0: the notebook says the code is "in the project's GitHub add-on" and that the paper names the project for its code. The claims file says the OSF project holds no code and the paper does not link the repository. The OSF API lists `osfstorage` as the node's only file provider, which supports the claims file.
7. **[does not affect a conclusion]** Cell 36: the Exp 1 pupil arrays hold 47 participants, against 48 in the file and 48 in the legend. One participant has no friendly or unfriendly pupil trace, and this is not mentioned.
8. **[does not affect a conclusion]** Cell 12: `scores_summary` has 59 and 69 rows, against the 64 and 70 recruited (IDs 3, 12, 33, 45, 46 and 20 are absent). The included counts are unaffected.

I tested the helper module on synthetic inputs (imported without its `fsspec` dependency, so no data was loaded):
- `contr_poly` and `holm` match R.
- `rm_ancova` gives the same F and df as `vsc.lmm` for complete pairs.
- `cluster_test` flagged 3 of 20 null datasets at 200 permutations, which is within sampling noise of 5%.

The LMM reproduces the paper's F and df to two decimals throughout, including the Satterthwaite df in Tables S6, S7 and S9–S11.

### C. What I could not check

- **Gaze definitions.** `gaze.csv` is pre-aggregated (`Gaze Proportion`, `Switches`), so the claims file's definitions of the dwell window and the shift count cannot be checked against data. It would help to output how `Gaze Proportion` sums per participant and agent across ROIs, set against the window lengths in `events.csv`.
- **Pupil usable data.** The definition behind `Proportion` is unknown. It would help to output the usable share recomputed under the other plausible phase sets, with and without interactions and acquisition, and per 50 Hz sample if available.
- **acq-hr-exp1 permutation p.** A pooled estimate over all 10 seeds, or a single run with 10,000 permutations, would settle the early cluster's p.
- **Skin conductance N.** The participant IDs in `eda_interaction.csv` per interaction, set against the EDA exclusions, would show how the legend's N of 37 and 41 arises.
- **ECG absences.** The participant IDs missing from `hr.csv` and `hr_interaction.csv`, with any reason the dataset records, would confirm the six exclusions.
