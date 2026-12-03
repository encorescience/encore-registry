**Verifier report, round 1: Matran-Fernandez and Poli (2017) on PhysioNet ltrsvp 1.0.0**

The claims file has 26 claims. The notebooks test 22 and treat 4 as blocked. Cell numbers below are for `reproduce_matran_fernandez_2017.ipynb` (R) and `localisation_matran_fernandez_2017.ipynb` (Loc).

I checked the archive through its API and project page. Version 1.0.0 holds `RECORDS`, `SHA256SUMS.txt` and the 62 EDF files, nothing else. The page confirms 8 channels and no behavioural data.

**Context for every outcome below.** The EDF annotations end after 3 to 6 bursts per file (R cell 8). So the analyses run on 25 to 49 lateral trials per participant and rate. At 6 Hz, a group's test set holds a median of 9 trials (range 7 to 12; R cell 36).

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| lateral-target-counts | blocked (data_missing) | Only 99, 92 and 67 distinct targets per rate are annotated, out of 240 (R cell 18), and the archive has no other target list. The annotated targets agree in proportion: 53 of 99 lateral (0.54 against 0.60), and 23 of the 53 on the left (0.43 against 0.41). That does not test the counts. |
| table1-plane-counts | blocked (data_missing) | Confirmed in the archive: there are no behavioural files, and the annotations hold only onset, target flag and x. |
| fig4-n2pc-peak-amplitude | not_reproduced | Peaks are −0.86, −1.20 and −1.38 µV under epoch reading (a), and −0.63, −0.86 and −1.53 µV under (b). None is within tolerance, and 10 Hz has the largest peak, the reverse of the paper. No Bonferroni p is below 0.05 under any test reading (R cell 22). |
| fig4-n2pc-latency-shortens | reproduced | In the 200 to 400 ms window, the latencies are 359, 312 and 250 ms under (a) and 359, 312 and 234 ms under (b), which meets the criterion. It fails in the 170 to 300 ms window (R cell 23). The result is fragile because the "peaks" are small and depend on the window. |
| fig5-epoch-counts-by-distance | blocked (data_missing) | The counts are of epochs the files do not annotate. Recomputed on the annotated epochs: 4, 50, 42, 39 and 56 (R cell 26). |
| fig5-no-refractory-effect | blocked (data_missing) | I agree with blocking it. The test runs (p 0.21 to 0.32, R cell 27), but the 2-3 group has only 4 epochs, and every participant saw the same sequence, so those epochs are not independent. Taken literally (p ≥ 0.05), the claim would pass, but with no power behind it. The point estimates go against the claim (per-epoch minimum: median −0.17 µV in the 2-3 group against −3.1 µV in the rest). |
| table2-participant-auc | not_reproduced | 7 of 31 values are within tolerance; the five seeds give 6 to 10 (R cell 30). The criterion needs 26. |
| table2-median-auc | not_reproduced | 1 of 6 values is within tolerance: inner medians 0.586, 0.587 and 0.662; outer test medians 0.533, 0.600 and 0.700 (R cell 31). |
| table2-inner-outer-agree | not_reproduced | Under reading (a)(i), Wilcoxon p is 0.042 at 5 Hz and 0.049 at 6 Hz. Every one of the five seeds gives p ≤ 0.05 at some rate (R cell 32). |
| table2-no-rate-difference | reproduced | Kruskal-Wallis p = 0.447. The smallest p over all readings and seeds is 0.27 (R cell 33). This is an absence result with 10 or 11 participants per rate. |
| table2-top-quartile | not_reproduced | The pooled 75th percentile is 0.703, below the 0.795 needed; the share of values above 0.6 is 0.58 (R cell 34). |
| table3-accepted-groups | not_reproduced | 6 of 28 cells are within tolerance (6 to 12 across seeds). Run on the paper's own Table 2 values, the same code gives 28 of 28, so the method is right and the mismatch comes from Table 2 (R cell 37). |
| table4-cbci-auc | not_reproduced | 0 of 102 cells are within tolerance under every median and LDA reading. Cell medians range from 0.37 to 0.79, against the paper's 0.84 to 0.98 (R cell 39). |
| table4-selection-smaller-groups | not_reproduced | No cell reaches 0.95, or even 0.80 (R cell 40). |
| decision-fusion-beats-signal-fusion | not_reproduced | MC-cBCI is at least as good as SC-cBCI in 41% of cells and LDA-cBCI in 45%. The SC-cBCI gains are positive in only 26 of 34 cells (R cell 43). |
| table5-gain-over-average | not_reproduced | 1 of 102 cells is within tolerance, 80 are positive and 51 are significant (family a) (R cell 41). |
| table6-gain-over-best | not_reproduced | 0 of 102 cells are positive under every reading and seed; the range is −35.7 to −6.1 (R cell 42). |
| other-rates-similar | not_reproduced | 0% of Table 6 cells are positive at 5 Hz and at 10 Hz, and Table 5 is not all positive (111 of 138 cells at 5 Hz, 65 of 96 at 10 Hz) (R cell 44). |
| fig6-gain-tracks-similarity | partially_reproduced | The criterion's wording is met under reading (b) at the claim's seed (all 4 sizes) but not under (a) (0 of 4: the correlation with the mean is larger at every size). Under (b), the other seeds give 4, 1, 3 and 1 sizes (R cell 45). Reading (b) is partly circular (problem 3). |
| fig7-model-similar-gain | partially_reproduced | The two model-only checks pass by construction. The size-2 model-to-data Spearman is +0.187 (p 0.024) under (b) but +0.134 (p 0.11) under (a). The (b) pass shares the circularity of problem 3 (R cell 46). |
| table7-snn-localisation | not_reproduced | 2 of 6 values are within tolerance under scheme (a) and 4 of 6 under (b). 6 Hz is never the highest, and the mean correlations are −0.03, 0.02 and 0.11 (Loc cell 5). |
| snn-best-participant | not_reproduced | Under (a) at the claim's seed, participant 3 at 6 Hz is the highest, with correlation 0.402 (within tolerance) but slope 0.335 (outside 0.252 to 0.308). Under scheme (b) and the other four seeds, participant 9 at 10 Hz is the highest (Loc cell 6). |
| table8-cnn-correlation | not_reproduced | At most 2 of 24 values are within tolerance under any configuration. Correlation does not rise with group size, and 10 Hz is the highest rate (Loc cell 8). |
| table9-cnn-slope | not_reproduced | At most 3 of 24 values are within tolerance, and the other criterion conditions fail (Loc cell 9). |
| table10-slope-correlation-ratio | not_reproduced | At most 15 of 24 values are within tolerance. Single-user ratios are 0.72 to 1.32, outside the 0.4 to 0.65 band, and 6 Hz is never the highest (Loc cell 10). |
| fig9-best-group | partially_reproduced | With the regressor fitted on out-of-fold outputs, the best group reaches 0.685 / 0.526 (scheme a) or 0.751 / 0.633 (scheme b), both within tolerance, but it is a group of 4 at 10 Hz, not 7 at 6 Hz. With the in-sample regressor it is 0.530, which is not reproduced (Loc cell 11). A maximum over about 4,000 group correlations, each on a few test targets, carries little information. |

### B. Problems

1. **[affects a conclusion] Reduced data, all claims (R cells 8 and 36).** Every quantitative "not_reproduced" rests on roughly a quarter of the paper's training trials (about 27 against about 108 lateral trials per participant) and on 7 to 12 test trials per group-split. With so few trials, AUC levels fall and become coarse, and comparisons against the best member are biased downward, because the maximum of several noisy AUCs is inflated. The notebook documents the truncation. The outcome reasons for the level-matching claims (Tables 2 to 10) should say that the published data, not the paper's method, failed. The sign and direction failures stand regardless: Table 6 never positive, the N2pc largest at 10 Hz.
2. **[affects a conclusion] Seed sensitivity, fig6 (R cell 45).** Fig 6 passes under (b) for only 2 of 5 seeds (the claim's seed and the second). SC-cBCI runs under one seed only (R cell 36).
3. **[affects a conclusion] Circular reading (b), fig6 and fig7 (R cells 45 and 46).** The data gain is the MC AUC minus the maximum of the members' test AUCs. Reading (b) correlates that gain with the SD of the same test AUCs. At a fixed mean, the maximum rises with the SD, so a negative gain-to-SD correlation appears even if the cBCI carries no information. In fig7 under (b), both the model gain and the data gain contain −max(member test AUC). The independent reading (a) fails both claims. The claims file allows (b) without noting this.
4. **[does not affect a conclusion] Inconclusive clock check (R cell 14).** At zero shift the lateralisation AUC is 0.42 (SD 0.18 over 11 files), while at +0.5 s it is 0.61. The coarse shift grid (±0.2 s and wider) could not detect a fixed display delay of tens of milliseconds. Such an offset would move the N2pc peaks and latencies.
5. **[does not affect a conclusion] Annotation parser, `parse_edf`.** On a synthetic EDF+, a second annotation inside a single TAL is dropped: `T=0` at 1.2 s was lost. Nothing suggests it happens in these files (annotations equal images plus burst starts plus END markers, R cell 12), but the notebook never checks.
6. **[does not affect a conclusion] C at the grid's lower edge (`svm_inner`, R cell 30).** C = 0.001 is chosen in most splits on unscaled µV features, so the optimum may lie below the grid. The grid is the claims file's choice.
7. **[does not affect a conclusion] Inner-fold AUCs (`svm_inner`, `inner_auc_mean`).** These are computed on folds of 2 to 4 trials, and the C is chosen to maximise the same fold mean, which is optimistic. The resulting fold SDs (0.29 to 0.47) are much larger than the paper's 0.02 to 0.08. The paper's SDs cannot be fold-level SDs, yet the claims file reads Table 2 as "mean and SD over the 100 inner test folds" and uses the paper's SD as the tolerance. This is a claims-file misreading, reported here, not corrected.
8. **[does not affect a conclusion] No artefact handling (R cell 16; `features`).** Participant 6's P7 channel (SD 600 to 3,800 µV) and the near-flat P8 channels of participants 6 and 8 enter the unscaled P7-P8 feature. Blink removal was impossible without frontal channels, which the notebook states.
9. **[does not affect a conclusion] KS tests across group-splits (`cells`, R cell 38).** The test treats overlapping group-splits as independent samples (n up to 2,520), so its p-values are anti-conservative.
10. **[does not affect a conclusion] Distance definition, fig5 (R cell 25).** The paper divides epochs "on the basis of the number of non-targets separating two targets", while the claims file and notebook use the difference in image positions, without listing the other reading. The claim is blocked either way.

### C. What I could not check

- **The truncation itself**, which I did not download. I would need, per file, the annotation signal's bytes per record, the number of TALs per record, and a dump of the first and last annotated records, to show the space is full and no TAL was missed.
- **Onset alignment at fine resolution.** A shift scan from −100 to +100 ms in 1-sample steps for the PO7/PO8 contra-minus-ipsi response would settle it.
- **The Fig 4 and Fig 5 waveforms.** The plots are images only; a printed grand-average contra-minus-ipsi table per rate and reading would let me check them.
- **The 4 "2-3" epochs.** Their trial ids and participants are not printed, so I could not check how many distinct trials they are.
- **Fig 6 and fig7 without the circularity.** A variant that takes the best member from the inner-loop AUCs while keeping the SD from test AUCs, or the reverse, would show whether the pass survives.
- **SC-cBCI under the other four seeds.** Only the claim's seed was run.
