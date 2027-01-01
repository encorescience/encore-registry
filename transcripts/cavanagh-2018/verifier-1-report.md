**Verifier report, round 1: doi:10.1016/j.clinph.2017.11.023, ds003490 v1.1.0**

I read the notebook, both helper modules, the claims file and the paper. I ran the helpers on synthetic data and queried the archive's file list and README. Outcomes are for the main reading (VEOG rule, `participants.tsv` labels) unless stated.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| table1-groups-matched | reproduced | No measure differs (smallest p = 0.20) and there are 16 men per group. Mean ages are 69.68 and 69.32 (cell 24). |
| target-counts-accurate | partially_reproduced | ON is 100% and OFF 91.7%. CTL is 95.8% because of one entry of 75, and one control has no count (cell 26). |
| updrs-no-medication-change | reproduced | t(24) = -1.02, p = 0.32; means 23.36 and 24.80, as printed in the paper. |
| years-dx-levodopa-dose | reproduced | Pearson r = 0.596, p = 0.0017. |
| fig1-standard-enhanced-in-pd | partially_reproduced | ON-CTL has a cluster at 262-1500 ms. OFF-CTL has none (largest mass 32, threshold 242), under every reading and seed. |
| fig1-novel-enhanced-on | reproduced | ON has clusters at 130-296 and 1050-1500 ms. OFF has none, but its difference has the same sign (1.34). |
| fig1-topography-frontal-midline | partially_reproduced | The difference is positive at both sites in 6 of 6 contrasts. No OFF contrast is significant at Fz or FCz (best p = 0.058). |
| p3a-trend-larger-in-pd | reproduced | ON t = 1.62, OFF t = 1.00; both positive and not significant. |
| p3a-highpass-1hz-reverses-trend | partially_reproduced | Both t values fall (0.37 and 0.65) but stay positive, so there is no reversal. |
| no-on-off-eeg-differences | reproduced | None of the five contrasts has a significant cluster under any reading or seed. |
| fig2a-controls-habituate | not_reproduced | No significant cluster. The 400-700 ms change is +0.80, p = 0.18, opposite to the described decline. |
| fig2a-on-sensitization | partially_reproduced | There is a significant cluster at 650-826 ms, but the last third is lower. This is the criterion's opposite-sign case. |
| fig2a-pd-ctl-change-differs | not_reproduced | Neither contrast has a significant cluster (p = 0.065 and 0.115), and both differences are negative. The template rule gives partially_reproduced. |
| fig2b-laplacian-frontal-midline | reproduced | Fz is significant in the map for ON (p = 0.023) and OFF (p = 0.002), with the voltage sign the criterion asks for. That sign is opposite to the paper's description. |
| fig2c-off-habituation-years-dx | partially_reproduced | First minus last gives rho = 0.40, p = 0.048, outside 0.50 ± 0.05. Without the outlier rho = 0.33, p = 0.12. |
| fig2c-on-no-correlation | reproduced | p = 0.16, n = 24. The size of rho is 0.29 against the paper's 0.10. |
| fig2c-off-correlation-frontal-midline | partially_reproduced | Fz is significant, but so are C5 and PO7, and the highest rho is at C5. |
| habituation-novel-only | reproduced | No cluster under (a) or (b). This is fragile: CTL standards at Fz have p = 0.052, and the template rule gives not_reproduced under both readings. |
| fig3a-novel-low-frequency-itpc | reproduced | Maximum ITPC is 0.484 at 2.41 Hz in controls, and 2.41 Hz over all sessions. |
| fig3b-controls-itpc-declines | reproduced | Cluster at 1.4-4.6 Hz, 0-1068 ms, first third higher, p = 0.003. |
| fig3b-pd-itpc-no-change | reproduced | Largest clusters have p = 0.54 (ON) and 0.86 (OFF). |
| fig3c-ctl-off-itpc-change | reproduced | Cluster at 1.5-3.3 Hz, CTL higher, p = 0.027. With the `.mat` medication labels p = 0.067, which is partial. |
| fig3d-ctl-on-itpc-uncorrected | reproduced | CTL is higher at p <= 0.05 at 315 of 6759 points in the band, and no cluster survives. The evidence is weak (problem 9). |
| fig4ab-pca-factors | reproduced | Factors peak at 364 ms (FCz), 510 ms (Fz) and 678 ms (Pz), in the required order. |
| fig4c-habituation-not-one-component | reproduced | Both late factors meet the criterion, with the sign opposite to the paper's description. The template rule gives partial. |
| fig5b-max-accuracy | reproduced | OFF novelty is 78% (78 to 82% over seeds), within 82 ± 8.2. OFF standard is higher (80%) under the main seed. |
| fig5a-novelty-best-condition | partially_reproduced | Novelty is highest in both states, but ON (64%) and OFF (80%) differ by 16 points. |
| fig5c-confidence-years-dx-on-only | reproduced | Spearman, novelty: ON 0.45, p = 0.023; OFF 0.34, p = 0.095. This holds under one correlation reading only (problem 5). |
| fig6b-tertiles-lower-difference-lowest | reproduced | Means are 72 (all), 62, 68 and 68 (thirds), and 44 (difference). O7(b) and O7(c) give partial; the criterion prefers O7(a). |
| fig6b-accuracy-increases-over-tertiles | reproduced | The mean rises 63, 68, 70 under reading (b). ON alone falls from 62 to 58. |
| fig6c-off-correlation-grows | partially_reproduced | Spearman rises 0.06, 0.34, 0.54, but the difference measure gives -0.02. |
| fig6c-on-correlation-falls | partially_reproduced | The main seed falls steadily (0.44, 0.24, 0.19). Three of the four other seeds do not, and two readings give not_reproduced (problem 3). |
| fig7-about-thirty-features | reproduced | The median over all 200 repeats is 33, reading (b). Reading (a) fails: OFF, all trials, is 20. |
| fig7-delta-most-discriminating | reproduced | Delta is highest in 4 of 4 contrasts under all five seeds. |
| fig7-midline-features | partially_reproduced | Midline is higher in 3 of 4 contrasts, and in 2 to 4 over seeds. |

No claim is treated as blocked. The archive lists 632 files and 75 `.set` recordings, plus the `code/` tables and scripts the notebook uses, so I agree that none needs blocking.

## B. Problems

1. **[affects a conclusion] Weak blink-component selection (`blink_components`, cells 8 and 10).**
   - The VEOG rule correlates components with an unfiltered, drifting VEOG. In 25 of 75 recordings the best correlation is below 0.2, and in 14 it is below 0.1. The component removed there may not be the blink.
   - Correlation of Fp1/Fp2 with the VEOG stays above 0.5 in 5 recordings.
   - The outcome changes with the blink rule for fig2a-pd-ctl-change-differs, habituation-novel-only, fig4c, fig6c-off, fig6c-on and fig7-delta.
   - The rule comes from the paper's script and both readings were run. No band-limited VEOG was tried as a check.

2. **[affects a conclusion] Direction of the change over trials (cells 45 to 58, 77).**
   - Every PD-CTL difference at Fz is negative for last minus first. Controls rise and ON falls, the reverse of the paper's words.
   - The data fit the paper's figures if they were plotted as first minus last.
   - "Reproduced" for fig2b and fig4c means only that a difference exists in the notebook's own direction. It does not support "less habituation in PD".
   - More years since diagnosis go with a larger drop in the last third. Any conclusion must say so.

3. **[affects a conclusion] fig6c-on depends on the seed (cell 96).** The claim's own seed gives reproduced and three of four further seeds give partial. O3(b) and O8 (the code's trial order) give not_reproduced. Reporting only the claim seed overstates the result.

4. **[affects a conclusion] Correlation readings are handled inconsistently (cells 86, 94, 96).**
   - `fig5c` returns the best of Spearman and Pearson. `fig6c_off` and `fig6c_on` return Spearman only (`res[0]`), and the notebook does not say why.
   - For fig6c-off, Pearson gives reproduced under the main seed, with a difference correlation of 0.01. Three of four further seeds also give reproduced.
   - The partial outcome rests on whether a near-zero correlation is above or below zero.

5. **[affects a conclusion] fig5c is weak evidence for "ON but not OFF" (cell 86).**
   - Pearson gives not_reproduced in the main reading.
   - ON 0.45 and OFF 0.34 are close, and no test compares them.
   - Without the patient with most years, OFF novelty becomes significant (0.43, p = 0.037).
   - The signed score shows no relation (ON 0.09), so absolute distance also counts confidently misclassified patients. The outcome meets the criterion but should carry these limits.

6. **[affects a conclusion] Medication label conflict for one patient (cells 6 and 15).** The dataset's files disagree for sub-018. Using `participants.tsv` is reasonable, since it gives the paper's 13 ON-first patients. The `.mat` labels change fig3c, fig5c, fig7-about-thirty-features and fig7-delta.

7. **[affects a conclusion] fig7-about-thirty-features is unstable (cell 101).** The overall median runs from 23 to 33 over seeds, and one seed gives partial. Single-contrast medians run from 11 to 58.5. It passes only under pooled reading (b).

8. **[does not affect a conclusion] Target counts (cell 26).**
   - Each patient's single set of counts is assigned to the first visit's medication state. This is not stated as an assumption or checked. OFF is then 11 of 12 people, not 25.
   - The rule for a partial outcome (two of three values match) is the author's own, as the criterion gives none.

9. **[does not affect a conclusion] fig3d has little evidence behind it (cell 73).** Only 4.7% of band points pass, and the largest cluster has p = 0.91. The criterion accepts any single point, so it is easy to meet by chance.

10. **[does not affect a conclusion] Text does not match the output (cell 10).** It gives the standard N1 as 138 ms and the median VEOG correlation as 0.26. Cells 9 and 8 print 140 ms and 0.29.

11. **[does not affect a conclusion] Undeclared limit in the PCA matching (`match`, cell 75).** Late factors must peak by 1000 ms. This is not in the criterion or stated as an assumption. Factor 5 (1038 ms) is the only late factor it excludes in the main reading, and the three required factors are found without it.

12. **[does not affect a conclusion] Accuracies after feature removal (cell 101).** They are measured on the same held-out pairs that guided the removal, so they are optimistic. This follows the paper's method, and no claim uses them. The main classifier has no leakage, because `_normalised` uses training pairs only.

13. **[does not affect a conclusion] Trial counts differ from the paper (cell 80).** Matched counts are 27 to 29, against the paper's 23 to 29. This suggests lighter epoch rejection than the authors had.

**Claims file against the paper.** All 35 quotes are found in the text, and I found no misreading that changes a test. The fig2b and fig4c criteria take the sign from the notebook's own fig2a result, so they can pass against the paper's direction.

**Helper checks on synthetic data.** None showed a fault:
- The SVM matches scikit-learn (largest decision-value difference 0.0004), and accuracy on noise is 49.8%.
- Cluster-test false positives are 4.7% (between groups) and 6.3% (within).
- Tertiles, ITPC frequency, Laplacian, interpolation, PCA peak recovery and ICA separation behave as expected.
- The 20 Hz low-pass has a gain of about 1.08 to 1.11 below 1 Hz, similar to scipy's `firls` design. It applies equally to all groups.

## C. What I could not check

- **Fidelity to the scripts.** I did not download the `code/` files, so I relied on the claims file for Step1 to Step8, APPLE_PDDys and Run_Thresh. Printing the cited lines would settle this, above all the bad-channel, epoch and VEOG rules, the plotting sign in Step3 and the PCA steps in Step7.
- **Whether the removed components are blinks.** Component maps, or correlations with a 1 to 20 Hz VEOG, for the 25 recordings below 0.2 would show it. So would a rerun of the Fz claims with that filtered VEOG.
- **Which visit the target counts belong to.** The notebook shows no source for this.
- **Whether ON and OFF correlations differ (fig5c, fig6c).** A paired bootstrap of the difference, and outcome shares over many seeds, would show it.
- **That the VEOG rule was fixed before results were seen (cell 5).** Nothing in the materials shows this.
