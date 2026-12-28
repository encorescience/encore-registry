I've written `claims/cross-2024.yaml`, and the quote checker passes it: 29 claims, 29 quotes, 98 statistical values, 0 problems. The file has no em dashes, no "rather", and no ": " inside a plain scalar. Nothing is committed.

**Text read**
- **Paper:** the version of record from Europe PMC (PMC11473960, open access), including the Methods and the legends of Figures 1 to 5.
- **Supplement:** MOESM1, Supplementary Tables 1a to 11, the whole-brain text and Appendix A, the dance experience scoring.
- **Figures:** there was no PDF of the main paper, so I read Figures 2, 4 and 5 from their legends and the Results only.
- **Code:** the only scripts the paper points to are inside the OSF:byje6 project itself. They are files of the dataset, so I did not read them. The opening comment notes the R, lme4, emmeans and SPM8/MarsBaR versions the Methods give.

**Claims**
- 29 claims, all quoted: 8 on the behavioural ratings, 6 on the fMRI ratings, 11 on the regions of interest and 4 on the whole-brain analysis.
- 23 have statistics, all 29 have a criterion, and 9 have expected values, with tolerances taken from the supplementary 95% CIs or set at 10% for the R² values.

**Details the paper leaves open, with the readings named**
- **Year in the behavioural models:** the Methods make it a fixed effect, but Supplementary Table 1a fits it as a random intercept and prints no test of it. Readings: fixed, or random. The paper's "main effect of year" can only be tested under the fixed reading.
- **How the p-values of fixed effects were computed:** Satterthwaite, Kenward-Roger, or Wald.
- **What "post hoc" means for a main effect:** the contrast of one factor averaged over the other, or Tukey pairwise contrasts of the four cells. The fMRI gaze p = 0.067 appears in no pairwise row, which points to the averaged contrast.
- **The Figure 5 post hoc tests:** slopes of the rating within each condition from the fitted model, or correlations between rating and ROI response within each condition.
- **Centring of ratings in the three-way ROI models:** over the whole sample, or within each participant.
- **Whether the three-way ROI models include age and dance:** the Methods say "the same models" (which include them), but the tables show no age or dance terms. Both are run.
- **How the enjoyment–togetherness correlation was controlled:** togetherness as a predictor in the enjoyment model, or a partial correlation.
- **The whole-brain rating analysis:** how the ratings enter the first-level model is not described.
- **fMRI rating direction:** half the participants used a reversed 1 to 4 button mapping. Whether the deposited ratings are already on one scale is left to the author.
- **fMRI sample size:** the Methods say 19 participants; every supplementary table says 20. Both are run.

**Where the paper contradicts itself (recorded in the claims)**
- **Age and dance in the togetherness models:** the text says age predicts behavioural togetherness positively, but Table 1a prints −0.26. For the fMRI sample, the text says age is negative and dance positive, but Table 2a shows age not significant (p = 0.174) and dance negative (p = 0.022).
- **Behavioural togetherness post hoc:** the togetherness block of Table 1b is a copy of Table 2b's fMRI block (same rows, df 63.16). So the behavioural post hoc values are printed nowhere, and the text's "all ps < 0.001" stands unsupported.
- **Smaller slips:** the text cites Supplementary Table 3 for the ROI coordinates, which are in Table 10. The behavioural sample is given as both 106 and 105.

**Missing from the paper**
- The Methods say separate analyses of the 2012 and 2023 samples are in the supplement; they are not there. For claim `beh-years-similar` I fixed the test from the paper's own model, fitted to each year separately.
- Figures 2, 4 and 5 were not seen.
- The whole-brain table marks only the calcarine cluster as surviving correction for synchrony, and lists no clusters for the asynchronous > synchronous contrast the text describes. The claim is judged on what the table supports.
