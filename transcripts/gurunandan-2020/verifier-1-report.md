**Round 1 verification: Gurunandan et al. 2020, ds003542 / ds003545 v1.0.0**

I count 32 claims in the claims file. My outcomes are 18 reproduced, 6 partially reproduced, 4 not reproduced and 4 blocked. They use the notebook's main selection of laterality indices (LIs), `marked`, meaning the authors' yellow values are left out.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| exp1-ln-proficiency | reproduced | Cell 19: 52.67 v 88.13, t(19.5) = -6.98, p = 1e-6. Both means are within tolerance. |
| exp1-groups-matched | reproduced | Cell 21: age p = 0.57, L1 p = 0.65, sex p = 0.59. IQ is not in the archive and was not tested; the outcome must say so. |
| exp2-ln-proficiency | not_reproduced | Cell 23: p = 0.32 (n = 19) and p = 0.68 (n = 24). The after-training column looks defective (B1), so this is not evidence against the paper. |
| exp1-accuracy-interaction | reproduced | Cell 26: F(1,27) = 29.92; Ln one-sided p = 0.0013; L1 p = 0.71. All sample variants agree. |
| exp1-fluency-interaction | blocked (data_missing) | There are no fluency scores or recordings. |
| exp1-rt-language | blocked (data_missing) | There are no response times. |
| exp2-accuracy-language-modality | reproduced | Cell 28: Language F(1,18) = 475, Modality F = 35.3, both in the stated direction. |
| exp2-fluency-language | blocked (data_missing) | As for Experiment I fluency. |
| exp2-rt-training | blocked (data_missing) | As for Experiment I response times. |
| fig2a-modality-differences | partially_reproduced | Cell 31: both comparisons with production hold. Reading v speech has p = 0.096 (signed rank) and 0.077 (rank sum). |
| fig2b-modality-differences | reproduced | Cell 33: all three tests are significant under both readings. Rank-sum W = 1099, 729.5 and 3840 equal the printed values. |
| fig2a-comprehension-variable-production-left | not_reproduced | Cell 35: the ranges are -0.69 to 0.75 (reading) and -0.47 to 0.61 (speech), short of ±0.8. The partial rule also fails, because production SD in L1 (0.237) exceeds speech SD (0.222). |
| fig2b-comprehension-variable-production-left | reproduced | Cell 37: both ranges pass and reading (a) holds. Reading's minimum is exactly -0.80, so this sits on the threshold. |
| l1-laterality-differs-between-experiments | reproduced | Cell 40, pooled: L1 gaps are 0.28 (mean) and 0.35 (median), against 0.11 and 0.00 for Ln. L1 is more left lateralized in Experiment I. |
| fig3a-l1-ln-correlation-reverses | reproduced | Cell 43: basic r = 0.43, 0.05, 0.24; advanced r = -0.59, -0.22, 0.21. Only the reading r in the advanced group is significant. |
| fig3b-l1-ln-correlation-reverses | not_reproduced | Cell 45: reading and speech reverse, but production also goes from 0.22 to -0.066. That fails both the full and the partial rule, on an r with p = 0.81. |
| fig3a-q-reading-speech-production | reproduced | Cell 47: q = 1.14, 0.28, 0.03. The sizes match only under reading (b). |
| fig3b-q-reading-speech-production | reproduced | Cell 49: q = 0.59, 0.46, 0.29. The sizes match only under reading (a). |
| fig4a-ldi-increase | reproduced | Cell 52, absolute value: p = 0.036, 0.020, 0.88, 0.045. The signed index does not support the claim. |
| fig4b-ldi-increase | reproduced | Cell 54, absolute value: V = 374.5, 15, 53, 78, equal to the printed values; p = 0.045, 0.008, 0.28, 0.33. |
| fig4a-d-reading-speech-production | partially_reproduced | Cell 56: medians give 1.39, 1.14, -0.57, so the order holds but the sizes do not. Production changes in the opposite direction. |
| fig4b-d-reading-speech-production | partially_reproduced | Cell 58: the order holds under all divisors, but speech is small (0.15 to 0.24), not medium. |
| exp2-hemisphere-switches | partially_reproduced | Cell 60: 7, 4 and 1 switches. Production is not 0. |
| exp2-dissociation-maintained | partially_reproduced | Cell 62: 13 of 17 stay opposite, and the median change of the others is above 0. |
| fig5ia-comprehension-production-differ | reproduced | Cell 65: MANOVA p = 0.0004 and 1.6e-8. |
| fig5ib-comprehension-production-differ | reproduced | Cell 67: MANOVA p = 2.9e-7 and 4.7e-13. |
| fig5ia-comprehension-production-dissociate | partially_reproduced | Cell 69: the index rises and distances are larger (p = 1.5e-10). The change is 5702% or 2008%, against 1042 ± 104. |
| fig5ib-comprehension-production-dissociate | reproduced | Cell 71: the robust fit gives +43.62% (tolerance 42.64 to 52.12), and the distance test has p = 9e-14. The covariance reading gives -58%. |
| fig5iia-reading-speech-same | reproduced | Cell 73: MANOVA p = 0.23 and 0.83. |
| fig5iib-reading-speech-same | reproduced | Cell 75: MANOVA p = 0.22 and 0.074. |
| fig5iia-reading-speech-converge | reproduced | Cell 77: the robust fit gives an 89.6% fall, and the test has p = 0.068 or 0.061. The median distance is larger in the advanced group. |
| fig5iib-reading-speech-converge | not_reproduced | Cell 79: the index falls by 56% or 74%, not 27%. Distances rise significantly (p = 0.003 and 0.007), opposite to the claim. |

**Blocked claims, checked in the archive.**
- Neither file list contains audio, behavioural, log or source-data files.
- All 364 comprehension events files have only `onset`, `duration`, `trial_type` and `correct`. Every word trial has a duration of 2 s, so it does not encode response time.
- All 316 production events files have only `onset`, `duration` and `trial_type`, which codes blocks.
- No part of the four claims can be tested.

## B. Problems

1. **[affects a conclusion] Cells 8 and 23, exp2-ln-proficiency.** `Ln_ses-02` is 46 for all eight subjects from sub-17 to sub-24, including 5 of the final 19.
   - I confirmed this in the archive's `participants.tsv`. The other Table 1 scores for the same 19 match exactly.
   - The conclusion must attribute the failure to this column.
   - The subset without these subjects (p = 0.0005) is a post hoc variant and cannot upgrade the outcome.
2. **[affects a conclusion] Cells 71 and 77, reading dependence.** fig5ib-dissociate passes only with the robust ellipse. fig5iia-converge also passes only with that fit, and only as "fall of the index". The conclusions must say so.
3. **[affects a conclusion] Cells 37, 45, 49, 52, 54, 71 and 77, dependence on selection.**
   - Outcomes change under `all` for fig2b-variable, fig3b-correlation, fig3a-q, fig4a-ldi, fig5ib-dissociate and fig5iia-converge.
   - They change under `final` for fig2b-variable, fig3b-q, fig4b-ldi and fig5ib-dissociate.
   - fig2a-modality is reproduced only under `rule`.
   - `marked` is a justified main choice: the README states it, and it returns the printed W and V in Experiment II exactly.
4. **[does not affect a conclusion] Cells 31, 52 and 65, Experiment I selection.** `marked+rule`, not `marked`, returns the printed fig4a values (584.5, 41, 88, 53.5) and the basic-group F of 11.73. It appears to be what the authors used. All main outcomes are the same under it.
5. **[does not affect a conclusion] Cell 31, Experiment I Figure 2.** No selection returns the printed W.
   - The printed 421 is close to the notebook's speech v production value (413.5 to 419), not reading v production (786 or 787). The two labels may be swapped in the paper.
   - By my normal approximation, W = 1998.5 with p = 0.021 fits about 56 and 57 values. The workbook has at most 56 per modality, and sub-07's comprehension LIs are missing.
   - The failed reading v speech test may therefore reflect incomplete deposited data.
6. **[does not affect a conclusion] `robust_scatter`.** The docstring cites `stat_ellipse`, but the function iterates to 1e-8. From memory, the R routine behind it stops at 0.01.
   - On synthetic data with n = 16 the axis moved by a median of 0.04°, and by 0.25° at the 95th percentile.
   - fig5ib is only 1 percentage point inside its tolerance, so a shift of about 0.2° in one axis could flip it.
7. **[does not affect a conclusion] Cells 6 and 13, final sample of Experiment I.** The 29 subjects match the paper on group sizes only. Advanced sex is 10 F / 5 M against 8 F / 7 M, and the mean ages differ. Cell 6 should call this an unconfirmed assumption. Results for all scanned subjects agree.
8. **[does not affect a conclusion] Cell 11.** The raw-string pattern `\\.wav` looks for a literal backslash, so it can never find a .wav file. My own search found none.
9. **[does not affect a conclusion] Cell 24.** Wrong and missing responses share the code 0, so one BEHAVIOR reading cannot be run. The notebook states this correctly.
10. **[does not affect a conclusion] Claims file, final sample.** It says the final sample of 19 is the one to analyse in Experiment II. The printed Figure 2 and 4 statistics come from the workbook with 21 comprehension subjects. The `final` selection is therefore not what the paper did for the LIs.
11. **[does not affect a conclusion] Claims file, fig5iib-converge.** It states "a significant fall in cluster separation". The paper says only "post-training change" beside "converged further", so the direction is an inference. If only significance were required, the test part would hold, but 27.13% would still be missed. The outcome would then be partial.

**Checks that passed.**
- `manova` equals an independent Wilks' lambda F.
- `ats` has a false-positive rate of 0.050 on values and 0.044 on ranks under the null. On ranks it returns the printed F of 22.96, 21.67 and 38.94.
- `ldi`, `signed_rank` and the `jdd` angles are correct on synthetic inputs.
- The squared-t shortcuts for two-level ANOVA effects are valid.
- There is no train/test step, so leakage does not arise, and I found no hard-coded results.

## C. Could not check

- **LI workbook.** I did not download it, so the yellow marks, the sheet-to-modality mapping and the raw values are unchecked at source. A printed table of all LI rows with their marks would allow this.
- **The LIs themselves.** They were not recomputed from images, so the contrast and toolbox mean remain unverified. The notebook discloses this.
- **Figure-only values (r, q, d, index).** The figures were not supplied, so these claims rest on words and benchmark sizes.
- **Causes of selection flips.** For most claims only the outcome is printed for non-main selections. Printing p, q, d and index values for each selection would show how close each flip is.
- **Robust-fit sensitivity.** Printing the fig5ib percentage at a convergence tolerance of 0.01 would settle B6.
