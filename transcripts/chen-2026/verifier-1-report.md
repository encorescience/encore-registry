**Verifier report, round 1: Chen, He et al. 2026, DANDI:001933 v0.261203.1325**

My outcomes for the 18 claims are 10 reproduced, 6 partially reproduced, 2 not reproduced and 0 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| `source-data-link` | not_reproduced | Cell 13: parts 1 to 3 match at 1.00, 0.527 and 0.527. Part 4 on the plain integral, the claims file's measure, matches 0 of 27 mice, and the criterion needs at least 50% in every part. If the integral is divided by duration, part 4 is 15/27 (0.556) and the outcome becomes partially_reproduced. |
| `fig6e-anxa1-evoked-reduced` | reproduced | Cell 19: 64 and 56 stimulations, mean 54.3 against 128.0, p = 1.3e-20 (paper 1.10e-20). It also holds over mouse means (p = 0.00086). |
| `fig6e-anxa1-evoked-per-mouse` | reproduced | Cell 21: 7 of 8 under all four readings, and 3743 is the exception. |
| `supp7c-anxa1-evoked-all-powers` | reproduced | Cell 23: G2019S is lower at all four powers, p from 1.9e-13 to 1.3e-20. |
| `fig6f-anxa1-spontaneous-reduced` | reproduced | Cell 27: 1064 and 798 transients exactly, 57 to 285 per mouse, p = 4.8e-72. |
| `fig6f-anxa1-spontaneous-per-mouse` | partially_reproduced | Cell 29: 5 of 8 on the integral under every reading; 4652 fails as well as 3743 and 4651. The duration-normalised measure gives the paper's 6 of 8 and its exact exceptions under the Student readings (see B1). |
| `supp8c-calb1-spontaneous-not-reduced` | reproduced, marginally | Cell 31: p = 0.0509, d = 0.08, counts 896 and 635, both within tolerance. The G2019S mean is lower, whereas in the published values it is higher (cell 14). See B1 and B2. |
| `supp8e-calb1-evoked-reduced` | reproduced | Cell 33: 56 and 40 stimulations, p from 4.4e-7 to 6.3e-10 at the four powers. |
| `supp8e-calb1-few-mice-reduced` | partially_reproduced | Cell 35, 0.5 mW: 7, 6, 4 and 4 of 7 under readings a to d. The best reading gives 4, which the criterion scores as partial. |
| `cohens-d-anxa1-larger` | not_reproduced | Cell 37: Anxa1 d = 2.05 is within tolerance. Calb1 d = 1.40 is not (paper 0.76), and the ratio of 1.47 is below 2. |
| `fig1d-lrrk2-enriched-vulnerable` | reproduced | Cell 40: 16 sections, Aldh1a1+ higher, unpaired p = 4.65e-6 (paper 0.0008). |
| `fig2b-rab3-phosphorylation` | partially_reproduced | Cell 42: 282 altered peptides (median normalised, reading b) is within 289 ± 28.9. RAB3 T86 is altered in the wrong direction, higher with MLi-2 (difference -0.69, p = 0.024). This depends on B4. |
| `fig2eg-prab3-increased` | reproduced | Cell 45: all four comparisons hold. The adjusted p-values 0.0202, 0.0069, 0.0036 and 0.0415 equal the paper's, with n = 10 and 7. |
| `fig3d-rim-binds-unphosphorylated` | partially_reproduced | Cell 47: RIM1, RIM2 and RILPL1 hold. RILPL2 has no value in any of the six RAB3A runs, so the paired test cannot be computed and 3 of 4 hold. |
| `fig4d-fewer-active-zones` | partially_reproduced | Part A holds for both effects (cell 50: p = 6.4e-5 and 0.0301). Part B holds for neither (cell 51: p = 0.24 for the percentage, 0.56 and 0.20 for the area readings). |
| `fig4i-rim1-reduced` | reproduced | Cell 53: synaptosomes p = 0.0245, S1 p = 0.90, SNc p = 0.94, n = 6 per genotype. |
| `fig5-bassoon-vulnerable-axons` | partially_reproduced | Cell 55: 5 of 6 parts hold with the duplicated WT section counted once. Aldh1a1+ density then has p = 0.058. As deposited, all 6 hold. |
| `fig5j-no-axon-loss` | reproduced | Cell 57: 12 and 12 sections, p = 0.117, d = 0.67. |

**Chance level:** the paper states none for any selection.

**Blocked claims:** the notebook treats none as blocked. The archive API confirms 27 assets, all photometry, in this version.

## B. Problems

1. **[affects a conclusion] The spontaneous measure; claims file opening comment and cell 24.**
   - The legends of Figure 6F and Supplementary Figure 8C call it the "**normalized** integral of GRAB-DA3m ΔF/F". The claims file does not mention this word, and cell 24 argues against dividing by duration without citing it.
   - The published Anxa1 values equal the integral divided by the number of samples, with one common factor for all 15 mice (cell 13). That measure also returns the paper's p-values: 2.75e-177 for the group, 0.0084 for 4651 and 0.965 for 3743.
   - The legends call the evoked measure "normalized" too, so the word alone does not specify division by duration. The Methods mention only scaling.
   - With `per_duration`, `fig6f-anxa1-spontaneous-per-mouse` becomes reproduced, `source-data-link` becomes partially_reproduced, and `supp8c-calb1-spontaneous-not-reduced` becomes not_reproduced (p = 2.5e-9). I scored by the claims file, but the conclusions should state this dependence.

2. **[affects a conclusion] The Calb1 data are not the published data; cells 7, 12 and 13.**
   - None of 384 traces and none of 384 integrals match. The published integrals themselves give d = 0.76, and 2 of 7 mice under reading d (cell 14).
   - The four Calb1 results therefore test different signals. The Cohen's d failure and the "4 of 7" count should not be read as errors in the paper's arithmetic.

3. **[affects a conclusion] Cell 7's heading says more than its test shows.**
   - It says the Calb1 recordings "are not the ones behind" Supplementary Figure 8D. The test shows only that the processed values differ.
   - The best correlations of 0.952 to 0.999 (cell 12) are searched over all stretches of all files. They do not separate a different recording from the same one processed differently.

4. **[affects a conclusion] Normalisation in `fig2b-rab3-phosphorylation`; cells 41 to 43.**
   - The criterion is silent, and the author chose sample-median normalisation after seeing both results, which the notebook states.
   - I find it reasonable: the median absolute mismatch with the published differences, after the sign flip, is 0.004, against 0.62 for the abundances as deposited. Median, mean and total normalisation all give partial.
   - As deposited, 1694 or 1810 peptides are altered and the outcome would be not_reproduced.

5. **[affects a conclusion] The vehicle and MLi-2 labels conflict between deposits; cell 43.**
   - The published volcano differences are the negative of the PRIDE differences (r = -1.000). Either the PRIDE column names or the paper's direction is swapped, and the notebook cannot tell which.
   - The paper's own table also gives 254 altered peptides at the stated thresholds, not 289.

6. **[affects a conclusion] The criterion of `fig3d-rim-binds-unphosphorylated` does not match the paper's evidence for RILPL2.**
   - The paper reports the paired t-test only for RIM2 and RILPL1 (Figure 3E, 3F). RIM1 and RILPL2 rest on the limma volcano plot (Figure 3D).
   - RILPL2 is detected in 6 of 6 p-RAB3A runs and 0 of 6 RAB3A runs, which supports the claim. The limma table (p = 2.6e-11) and the imputed variant (p < 2e-7) agree. The partial outcome comes from the test chosen.

7. **[affects a conclusion] Part B of `fig4d-fewer-active-zones` does not recover the published level; cell 51.**
   - It finds about 52% (WT) and 46% (GS) bassoon-positive, against 21% and 12% in the source data. The notebook prints both but does not compare them.
   - The null result shows that the written procedure does not regenerate the values. It is weak evidence against the effect.
   - The port is not the cause. I ran `fiji.py` against ImageJ 1.54f on six synthetic images: background within 1 grey level, and identical thresholds, particle counts, areas and perimeters.

8. **[affects a conclusion] `supp8c-calb1-spontaneous-not-reduced` sits on the threshold.** p = 0.0509 against 0.05, and the code's window as written gives 1.8e-5. Over mouse means p = 0.41. "Reproduced" should carry this caveat.

9. **[does not affect a conclusion] Published power labels; cell 12.** For mice 3742 and 4885, the traces published as 0.5 mW are the trains now labelled 0.25 mW. The claims file's remark that 4885's traces match epochs labelled 0.5 mW does not hold for this version.

10. **[does not affect a conclusion] Pooling.** Stimulations, transients, sections and areas are treated as independent, as in the paper. Mouse-level checks are given for Figures 1D, 4D/4E (images) and 6 and most Calb1 tests, but not for Figure 5.

11. **[does not affect a conclusion] Figure 1D p-value; cell 40.** The legend's unpaired test does not give 0.0008. The paired test over sections (0.00076) and the unpaired test on mouse means (0.00082) both round to it.

12. **[does not affect a conclusion] Legend counts.** Figure 4E has 51 G2019S areas deposited against 57 in the legend. Figure 5E has 21 G2019S Aldh1a1+ sections against 20. The deposited counts reproduce the paper's p-values.

**Code checks that passed:** `onsets`, `evoked`, `transients` (against a brute-force version), `compare` and `pooled` behaved as documented on synthetic inputs. I found no hard-coded results and no train/test leakage, since nothing is fitted.

## C. What I could not check

1. **Whether the Calb1 files are other recordings or reprocessed ones.** Needed: the correlation of each published Calb1 trace with the dandiset trace at its matched onset, for both the processed and the raw 470 nm signal.
2. **Train durations for 3742 and 4885.** Cell 10 prints train shape by power only for 4558 and 671. In 4558 some powers use 0.33 s trains and others 0.51 s, which changes the light-on integral. Needed: train duration by mouse and power for all 27 files.
3. **Source-data columns read by position.** Exact p-value matches confirm the columns for Figures 2E, 2G, 4E, 4I, 5D, 5E, 5G and 5H. Figures 4J, 4L and 5J have no published p-value to match. Needed: the header rows of those blocks.
4. **Why Part B differs from the published percentages.** Needed: published and recomputed values side by side per mouse, and the percentages with positivity measured on the unsubtracted image.
5. **Statements about the paper's code and the reader's answers.** The MATLAB repository and `questions/chen-2026.yaml` were not in my materials, so I relied on the notebook's description. Needed: the relevant lines quoted in the notebook.
6. **Direction of the phosphoproteomics labels.** Needed: the PXD065006 sample-to-file annotation, if the deposit has one.
