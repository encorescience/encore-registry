## A. Outcomes

I used the setting the notebook fixes in advance: seed 0, S-a, H-a, V-a. The claims file has 38 claims; 29 are tested and 9 are blocked.

| Claim | Outcome | Reason |
|---|---|---|
| methods-impairment-counts | reproduced | 53, 11 and median 26, all exact (cell 15). |
| table1-moca-lower-in-pd | reproduced | 24.31 against 26.67, p = 0.00023 (cell 17). |
| table1-nih-lower-in-pd | blocked (data_missing) | No NIH-Toolbox scores in the archive. |
| fig2a-beta-power | partially_reproduced | P4 is the top electrode. S-a gives 0.324, just below the 0.333 bound, with p = 6e-5. S-b gives 0.366, which would be reproduced (B2). |
| fig2a-alpha-power | reproduced | P2 is the top electrode: 0.290 (S-a) and 0.286 (S-b), both p < 0.001. |
| fig2a-gamma-power | reproduced | C4 is the top electrode: 0.258 and 0.250, p about 0.002. |
| fig2a-delta-power | reproduced | P2 is the top electrode: 0.244 and 0.249, p < 0.003. |
| fig2a-theta-power | not_reproduced | At F5, S-a gives -0.154, p = 0.062. S-b gives -0.170, p = 0.039, which would be reproduced (B2). |
| fig2b-alpha-theta-ratio | reproduced | P4 is the top electrode at 0.362, p = 6e-6; 51 of 60 electrodes are significant. |
| fig2c-single-electrode-leapd | partially_reproduced | 7 of the 8 named electrodes exceed 0.369 (F4 is 0.326, rank 57), and 5 are in the best eight. All ten settings give partial. |
| fig2d-frequency-ranges | partially_reproduced | 6 of 8 fall on their side. This is fragile: H-b gives 5, and the other H-a seeds give 5, 3, 7 and 6. |
| fig2e-spectral-differences | reproduced | The LPC peak is at 9.55 Hz (impaired) and 10.75 Hz (normal). The raw density is higher in the normal group at 19 of 19 bins. |
| fig2f-theta-alpha-frequency | partially_reproduced | Slope 1.035 (a) and 1.036 (b), above the 0.99 bound, p about 1.5e-6; 4 participants left out. |
| fig2f-beta-amplitude | reproduced | The slope is positive with p from 0.0008 to 0.016 under every reading and scale. |
| table2-leapd-moca | reproduced | Mean 0.656, LOOCV 0.656, p = 1e-19. All H-a seeds agree; three of five H-b seeds give partial. See B1. |
| results-leapd-stronger-than-beta | reproduced | 0.656 against 0.324, Steiger z = 4.37, p = 1.3e-5; Fisher p = 1.2e-4. See B1. |
| table2-moca-pd-and-controls | not_reproduced | Controls (0.645) are higher than PD (0.598), the reverse of the claim, and outside tolerance. H-b gives partial (B3, B4). |
| results-moca-relation-with-confounds | blocked (data_missing) | GDS, LEDD and disease duration are absent. The testable part holds in cell 49: with sex, age and UPDRS, every p < 1e-5. |
| supptable2-shuffled-moca | reproduced | Median p 0.52; every setting is at least 0.39. |
| table2-out-of-sample-moca | blocked (data_missing) | The 32 participants are not in the archive. |
| table2-regression-fit | partially_reproduced | Both models have p < 0.001. R2 of 0.345 and 0.406 are below the bounds of 0.351 and 0.414, and R2 is lower in PD than in controls. |
| results-quadratic-better | reproduced | LR 14.3, p = 1.5e-4. Two of ten settings give partial. |
| results-no-pd-effect | reproduced | p = 0.46 and 0.65; no setting is below 0.05. |
| supptable2-shuffled-regression | reproduced | Median p 0.44 and 0.41. |
| results-out-of-sample-regression | blocked (data_missing) | As above. |
| suppfig1-nih-spectral-power | blocked (data_missing) | No NIH scores. |
| table2-nih-leapd | blocked (data_missing) | No NIH scores. |
| table2-nih-pd-and-controls | blocked (data_missing) | No NIH scores. |
| supptable2-shuffled-nih | blocked (data_missing) | No NIH scores. |
| table2-detection-all | partially_reproduced | AUC 0.847, accuracy 76.95 and sensitivity 85.65 are within tolerance. Specificity 70.4 is below 73.03. |
| fig3c-spectral-auc | reproduced | 0.680 and 0.605 (0.634 under S-b), both below 0.845. |
| table2-detection-pd-and-controls | partially_reproduced | At seed 0, 5 of 8 values are within tolerance and the pattern holds. This is very fragile (B3). |
| supptable2-shuffled-detection | reproduced | Median p 0.46, accuracy 49.5% and AUC 0.506, against the paper's 50.34% and 0.49. |
| suppfig3-balanced-groups | partially_reproduced | Reading (a): AUC 0.829, accuracy 77.3 and sensitivity 84.8 pass; specificity 69.8 is below 71.82. |
| table2-out-of-sample-detection | blocked (data_missing) | As above. |
| fig3e-number-of-electrodes | not_reproduced | Rho gains 21% beyond 10 electrodes (limit 10%). Nine of ten settings agree. |
| fig3e-truncation | partially_reproduced | Every measure rises with length (p < 1e-9), but only 3 of 6 values are within tolerance. |
| results-truncation-shuffled | reproduced | The lowest median p at any length is 0.38 (rho) and 0.40 (classes). |

**Archive check of the blocked claims.**
- ds004584 has one snapshot, 1.0.0, with 149 participants. The `participants.tsv` columns are GROUP, ID, EEG, AGE, GENDER, MOCA, UPDRS and TYPE, and there is no phenotype file.
- I also looked at ds004574, ds004579 and ds004580, which appear to come from the same group. They have no NIH, GDS, LEDD or duration columns either.
- All nine blocks are justified. Only the confounds claim is partly testable, and cell 49 does that.

## B. Problems

1. **[affects a conclusion] The reproduced LEAPD-MoCA correlation is no better than chance once the search is counted (cells 33 and 43).**
   - Repeating the whole search on shuffled scores gives a combined LOOCV rho of 0.60 to 0.72 (mean 0.662) and an AUC of 0.81 to 0.88 (mean 0.836). The real data give 0.656 and 0.845.
   - Putting the search inside outer folds gives rho 0.22, AUC 0.62 and accuracy 53.7%, below the 57% from calling everyone normal.
   - This follows the paper's procedure, so the criterion outcomes stand. They must not be read as evidence that LEAPD indexes cognition. The same applies to every claim built on the combined index, including its advantage over beta power and the detection claims.
   - The paper's randomization test keeps the parameters fixed, so it cannot detect this. "Reproduced" on the shuffled claims does not rule out overfitting.
   - The null uses 10 shuffles and the nested estimate one split. That is enough for the direction, not for a precise p.

2. **[affects a conclusion] The reading labelled best supported for spectra (S-a) decides two outcomes against the evidence (cells 21 and 29).**
   - S-b gives 0.366, 0.286, 0.250, 0.249 and -0.170. The paper prints 0.37, 0.29, 0.25, 0.25 and -0.17.
   - S-a misses beta and theta. S-b would make both reproduced.
   - The claims file also takes its Welch settings from `display_psdB.m` but not the normalization that, by its own account, the function calls.
   - The preset rule should stand, since switching now would be choosing by outcome. The conclusion should say that the paper probably used S-b.

3. **[affects a conclusion] Several outcomes depend on the arbitrary fold seed (cells 35, 47 and 65).**
   - table2-detection-pd-and-controls: the claimed pattern holds in only one of five H-a seeds, the deciding one, and in 4 of 10 settings. At seed 0 the control AUC is lower by only 0.01.
   - table2-moca-pd-and-controls: H-a gives not_reproduced for seeds 0, 1 and 2, and partial for seeds 3 and 4.
   - fig2d-frequency-ranges: at P6, CP2 and F4, the best bands above and below 20 Hz differ by about 0.01 in rho, so the chosen band is mostly noise.

4. **[affects a conclusion] H-a as the best supported reading is debatable (claims file, header H).** The Methods word the cost function as "Spearman's rho correlation" with no age adjustment. At seed 0, H-b would change fig2d to not_reproduced and table2-moca-pd-and-controls to partial. Both are shown.

5. **[does not affect a conclusion] An unexplained data check (cell 4).** Two recordings correlate at 0.671 at Cz after differencing. The notebook neither names the pair nor explains it. Shared line noise is possible, but distinct checksums do not exclude overlapping data.

6. **[does not affect a conclusion] Filter form (`design`, `_filtfilt`).** The helper uses second-order sections.
   - On synthetic data, SciPy's transfer-function form of `butter(6, band)` was unstable for 2–7, 4–9, 3–10 and 2–17 Hz at 500 Hz. It was stable for 2–29, 7–28 and 17–27 Hz.
   - If the authors used that form, their search over low bands would differ. The helper's choice is the sound one, but the notebook does not mention the issue.
   - `butter(6, band)` is a 12th-order bandpass, applied twice. "6th order" could also mean `butter(3, band)`, which was not run.

7. **[does not affect a conclusion] Averaged and pooled p-values (cells 43, 47 and 53).** The p-values in the "mean" rows, and those pooled over 100 rounds, have no inferential meaning. The criteria correctly use the LOOCV p.

8. **[does not affect a conclusion] Extreme recording kept (cell 7).** sub-087 has a median electrode SD of 3366, against a typical 23. Keeping it follows the paper, but its influence is not shown.

**Checks that passed.**
- On synthetic inputs, these agreed with independent implementations: filter plus Burg LPC, k-fold and leave-one-out indices, partial Spearman, AUC, regression, the random-intercept LR and the search objective. The largest gap was 3.5e-5, in one reflection coefficient of a 2–7 Hz band.
- The notch works, and there are 406 bands.
- Subspaces are fitted on training participants only. The only leakage is the paper's own parameter selection.
- Every claims-file quote matches the paper text.
- I found no clear misreading of the paper, only the debatable labels in B2 and B4.

## C. What I could not check

- **The 2020 MATLAB code**, which is the source for Burg, the filter, the notch, the Welch settings, the band step and stratification. Quoting the relevant lines, especially whether `create_filter.m` returns [b,a] or sections, would settle B6.
- **`docs/protocol.md` and `docs/archives/`**, which are not in my directory. I worked from the task text.
- **The 0.671 correlation.** Printing the pair, and its correlation after low-pass filtering, would settle it.
- **A p-value for LEAPD against the search-matched null.** At least 100 shuffles of the full search (about 8 s each, judging from cell 12) and several nested splits would give one.
- **Sensitivity to filter order and minimum bandwidth.** This needs a rerun with `butter(3, band)` and with narrower bands.
- **Figures 2 and 3 of the paper.** I did not view the images, so the values read by eye in the fig2d, fig2e and fig3e criteria are unverified.
- **The notebook run itself.** I did not re-run it or download any EEG. The outputs are taken as executed.
