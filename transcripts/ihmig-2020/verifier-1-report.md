**Verifier report, round 1: Ihmig et al. (2020) on PHYSIONET:ecg-spider-clip 1.0.0**

The claims file lists 25 claims. I took the archive file list and project description from the PhysioNet API and project page, and did not download the dataset.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| records-57 | reproduced | Cell 18: 57 records in groups 2, 3 and 4 (20, 18 and 19 subjects). Median length is 37.42 min, inside 35 ± 3.5. |
| table1-sb-observations | blocked (data_missing) | The archive's SHA256SUMS lists no ratings file, and no trigger ID carries a rating (cell 8), so the two-level counts cannot be tested. The three-level counts could have been tested (see section B, item 2). |
| table1-clip-based-observations | reproduced | Cell 20: 331, 496 or 497, 1985, and 2973 or 2975 against 341, 512, 2051 and 3075. All are within tolerance under both medium-clip readings. |
| table1-subject-based-observations | reproduced | Cell 21: every count is within tolerance for both HR2 and EDA2. Class shares are 38.2–38.4 / 38.0–38.2 / 23.6 against 38 / 38 / 24. |
| relevant-features | partially_reproduced (provisional) | Cell 41, which ran only 3 of the 5 settings. The RSP condition fails no matter what the two SB runs would add: BRavNN is selected in all 3 runs. The named-feature condition (5 of 6) holds only because ties are counted, which makes the "six most often selected" a list of ten. BRNmean added 1.07 and 1.35 points. |
| table5-sb-two-level | blocked (data_missing) | The ratings are not in the archive. |
| table5-hr1-two-level | partially_reproduced | Cell 25: accuracy is within tolerance in 15 of 24 reading combinations, including all-(a) at 81.8. Kappa never reaches tolerance (max 0.663, needed at least 0.702). |
| table5-eda2-two-level | not_reproduced | Cell 27: accuracy is 68.7–74.1 under every reading, below the 76.77 floor. TLR is 55–61 against 84.3. |
| table5-sb-three-level | blocked (data_missing) | The ratings are not in the archive. |
| table5-hr2-three-level | not_reproduced | Cell 29: accuracy is 48.1–53.5 against 72.3 ± 7.23, and kappa is at most 0.286. The majority-class share is 38.3%, so the result is above that level. The paper states no chance level. |
| table4-sb-nn50-three-level | blocked (data_missing) | The ratings are not in the archive. |
| table3-hr1-60s-bagged | reproduced | Cell 31: all values are within tolerance in 22 of 24 combinations. All-(a) gives 85.5 / 83.9 / 87.1, and every seed stays within tolerance. The values sit about 5 points below the paper's. |
| table3-hr2-60s-bagged | reproduced | Cell 33: all values are within tolerance in 37 of 48 combinations. All-(a) gives 83.0 / 84.7 / 80.3. |
| table3-hr1-60s-svm | partially_reproduced | Cell 35: accuracy is within tolerance in 7 of 16 combinations (max 84.0). THR is at most 73.8 against a floor of 75.78. |
| table4-sb-60s-bagged | blocked (data_missing) | The ratings are not in the archive. |
| table4-sb-60s-tree | blocked (data_missing) | The ratings are not in the archive. |
| table4-sb-60s-svm | blocked (data_missing) | The ratings are not in the archive. |
| kappa-bands | not_reproduced | The notebook marks this claim blocked, but the band test fails without the SB models. EDA2 two-level kappa is at most 0.436, below 0.61 (cell 27). HR2 three-level kappa is at most 0.286, below 0.41 (cell 29). |
| two-level-above-three-level | blocked (data_missing) | Every 60 s three-level row is SB. At 10 s, HR2 (at most 53.5) is below the non-SB two-level results, but the SB rows decide the outcome. |
| bagged-trees-most-suitable | blocked (data_missing) | Cell 43: Bagged Trees is highest in 1 of the 3 testable settings, by margins under 1.5 points with one seed. Two more settings could give 1, 2 or 3 of 5, so every outcome is still possible. |
| sb-comparable-to-hr | blocked (data_missing) | Both pairs need the SB models. |
| fig6-roc-eda2 | not_reproduced | Cell 37: AUC is at most 0.821 (floor 0.837), and FPR_high is at least 39 against 16 ± 1.6. |
| fig7-roc-hr2 | not_reproduced | Cell 39: AUCs reach at most 0.745, 0.651 and 0.794 (floors 0.774, 0.783 and 0.819). The FPRs are outside tolerance. |
| online-playback | blocked (other) | The authors' application is not published, and the paper gives no timing. |
| literature-comparison | blocked (data_missing) | It depends only on the two SB Table 5 claims. |

### B. Problems

1. [affects a conclusion] The 'low' class and the normalization baselines (`windows`, `rest_bounds`) come from the exposure session's closing rest, not the biofeedback-session rest the paper names (paper lines 103, 105, 109, 251, 255). The assumption is stated in cell 0 and is reasonable. The project page's Triggers.txt description names BIOFEEDBACK-REST as the resting phase, and the authors' Data Description says they used the timestamps to assign clips and the resting phase. The notebook does not cite that sentence. Still, the substitution is the main uncontrolled difference behind the failed claims. Cell 16 shows that clip HR is only 0.17–6.25 bpm above this rest. The rest begins 83–235 s after the last clip (cell 9). TLR is low (EDA2 55–61, HR2 39–49). A rest taken on another day, as the paper describes, would likely separate more easily. So the not_reproduced outcomes for table5-eda2, table5-hr2, fig6, fig7 and kappa-bands are conditional on this substitution.
2. [does not affect a conclusion] table1-sb-observations (cells 0 and 20): the three-level SB counts need no ratings. Every clip just before a rating is either high or medium, and those clips are the 4th, 8th, 12th and 16th by trigger start time. The expected counts are about 56 × 7 = 392 (60 s) and 56 × 42 = 2352 (10 s), against 398 and 2392. The notebook did not run them. The claim stays blocked because its criterion needs all four counts.
3. [affects a conclusion] kappa-bands is marked blocked in cell 0, but outputs the notebook already has decide it as not_reproduced (see the table).
4. [affects a conclusion] relevant-features (cell 41): counting ties toward the "six most often selected" makes the list ten features long, and that is what lets the named-feature condition pass. Under strict tie-breaking the result could be anywhere from 2 to 4 of 6. Selection ran under all-(a) readings and one seed only.
5. [affects a conclusion, possibly] `classifier("Quadratic SVM")` fixes kernel scale at 1 and labels this [standard], meaning it cannot change a result. It can change one. As I recall, though I have not checked it here, MATLAB Classification Learner's Quadratic SVM preset uses KernelScale 'auto'. The THR shortfall that makes table3-hr1-60s-svm only partial may depend on this setting.
6. [does not affect a conclusion] `impute` takes medians over the full set before cross-validation. This is minor leakage, affecting about 32 of roughly 7000 values for the six features.
7. [does not affect a conclusion] `rate_series` turns sample indices into seconds with FS = 100 without checking for dropped samples. VP70's ECG file holds 7% fewer samples than its other files (cell 11), so its HR is biased; the rest normalization partly cancels the bias. Beat detection also has artifacts: 1.6% of beat-to-beat HR falls outside 40–180 bpm, and HRavNN reaches 65 s (cells 4 and 15). The paper describes no beat cleaning either.
8. [does not affect a conclusion] The clock check (cell 6) is weak. Contrast at shift 0 is positive in only 30 of 57 subjects, and 18 of 57 subjects peak within ±3 s. Alignment is supported at the pooled level and by the clip-order HR pattern in cell 16, not per subject.
9. [does not affect a conclusion] `labels_subject_based` labels a clip with a NaN mean as medium without comment. The VP41 GSR gap is filtered across by `filtfilt`.
10. Helpers I tested on synthetic inputs behaved correctly: `rate_series` (both modes), `or_events`, `_norm_diffs`, `windows` (rest3/rest5 bounds), `metrics`, `run_cv` with by-subject folds and the SVM decision function.
11. Claims file: I found no misreading of the paper. The thresholds in relevant-features and bagged-trees-most-suitable are the reader's own, as the file's checks section already says.

### C. What I could not check, and the output that would have settled it

- How much the 'low' substitution matters: per-subject rest-versus-clip HR and EDA, and a run with 'low' taken from the first 3 min of the rest.
- The three-level SB counts: counts of the 4th, 8th, 12th and 16th clips plus rest windows.
- Whether NeuroKit's Pan-Tompkins matches Sedghamiz's: a per-subject artifact rate, and HR results after artifact removal.
- The SVM kernel-scale sensitivity: a run of table3-hr1-60s-svm with a heuristic kernel scale.
- relevant-features without the tie choice: selection under the other readings and seeds, with the full per-feature counts for a strict top six.
- bagged-trees-most-suitable robustness: the per-setting accuracy spread over several seeds.
