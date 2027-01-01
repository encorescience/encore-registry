# Verifier report, round 1: Pesnot Lerousseau et al. 2022, ds003922 v1.0.1

**Rule used for the TRF claims.** I judged each claim on the notebook's stated base, with R7 free, as the criteria say ("under one reading of R7"). Where another reading would change the outcome, I say so.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| judgments-weakly-correlated | reproduced | TOJ on CJ, raw proportions: β = 0.267 ± 0.076, p = 0.0008, in both the mixed and the ordinary model (cell 19). |
| fig2b-mcdcorr-predicts-causality | partially_reproduced | β is positive with p far below 0.001. T1 gives β 1.63 (within tolerance) but R² 0.67–0.71. T2 gives R² 0.93 but β 2.16. No allowed combination matches both (cell 23). |
| fig2c-mcdlag-predicts-order | reproduced | T1 gives β 0.994 and per-participant R² 0.763–0.771. T2 gives 1.014 and 0.778–0.784. Both are within tolerance. It fails if R² is 1 − SSE/SST from the random-intercept model (0.49). |
| corr-better-predictor-than-lag | partially_reproduced | T2: CORR is higher with p < 0.05 in every R² variant, but the differences (0.169–0.426) exceed 0.158. T1: no significant difference. The 0.151–0.153 match comes only from exchanging sequences 2 and 6, which is not an allowed reading. |
| table1-time-constants | partially_reproduced | τV > τA in 13 of 13. The means are 98.7, 69.5 and 991 ms, so only τA is within tolerance, under both links (cell 21). |
| suppfig2-rt-faster-causality | reproduced | CJ is faster by 0.111 s, p = 1e-31; over 13 means p = 0.012. The log-RT variant is not significant (p = 0.19). |
| epochs-kept | reproduced | 99.91% kept under both gradiometer units (tolerance 97.8–100). |
| fig3a-task-cluster | partially_reproduced | Left + cluster at 736–876 ms (p = 0.001) and right − cluster at 712–832 ms (p = 0.0007), with the right polarity and sides. Neither covers 700 ms and no limit is within tolerance. Mean absolute field on the right is larger in TOJ (26.0 against 24.0 fT). |
| suppfig5-cluster-without-removal | partially_reproduced | Both sides are significant (732–876 and 708–832 ms), but no limit matches in the base. |
| suppfig6-no-finger-effect | not_reproduced | Finger p = 0.024 and task × finger p = 0.008, with 3 clusters each, stable over seeds (cell 40). See problem 2. |
| fig3b-cluster-tracks-mcdcorr-causality | partially_reproduced | Base β = 1.82 fT, p = 0.049. None of 36 combinations is within 9.66 ± 4.03 with p < 0.05; 10 are positive with p < 0.05. |
| fig3b-no-mcdcorr-effect-order | reproduced | Base β = 0.37 fT, p = 0.64. 7 of 36 other combinations have p < 0.05, all with the signed measure. |
| fig3b-mcdcorr-by-task-interaction | not_reproduced | Base p = 0.23; none of 36 combinations is significant. |
| cluster-no-mcdlag-effect | partially_reproduced | CJ p = 0.50, but TOJ p = 0.012 (β = −1.99). |
| fig3c-activity-predicts-causal-report | reproduced | Interaction p = 0.014; CJ coefficient +0.096, p = 0.0099. The full model beats the simpler ones. |
| fig3c-activity-not-predict-order-report | reproduced | TOJ p = 0.052, which is borderline and far from the printed 0.90. |
| fig3d-cluster-sources | blocked (other) | Individual FreeSurfer and BEM reconstruction was not run. The data exist (see below). |
| suppfig4-late-cluster | not_reproduced | Left 1648–1752 ms has its onset out of tolerance. Right 1600–1712 ms has its onset in tolerance. Neither lasts to 1800 ms, and neither is joined to the first cluster. Only the variant without the paper's 1 Hz high-pass matches (1480 and 1448 ms, to the end). |
| suppfig4-late-cluster-no-behavior-link | not_reproduced | CJ p = 0.047, TOJ p = 0.009. In the variant without the high-pass, CJ p = 0.002. |
| suppfig4-late-cluster-reaction-time | not_reproduced | (a) p = 0.56, (b) p = 0.74, (c) p = 0.41. In the variant without the high-pass the sign is opposite to the claim. |
| suppfig4-late-cluster-sources | blocked (other) | As fig3d. |
| fig4b-audio-localizer-mcda | partially_reproduced | Bilateral cluster of 97 sensors, p = 0.0001. ρ is 0.261, 0.249 and 0.500 (cluster, all sensors, best sensor) against 0.15. It does match the deposited fig4.csv (0.256). |
| fig4b-visual-localizer-mcdv | partially_reproduced | Bilateral cluster of 99 sensors, p = 0.0001. ρ is 0.428, 0.415 and 0.729 against 0.11. |
| fig4b-causality-mcda | partially_reproduced | Significant and bilateral; ρ 0.193, 0.188 and 0.440 against 0.14 or 0.16. R3, R4, R5 and T2, each varied alone, give a matching ρ. |
| fig4b-causality-mcdv | partially_reproduced | Significant and bilateral; ρ 0.384, 0.372 and 0.689 against 0.18. Penalty 100 would match (0.170). |
| fig4b-causality-mcdcorr | not_reproduced | No significant positive cluster (p = 0.41); mean ρ = −0.034. R3, T2 and penalties of 1 or more give only 5–9 sensors. The R8 "match" is an artefact (problem 1). |
| fig4b-causality-no-mcdlag | not_reproduced | A positive cluster of 11 right frontal sensors, p = 0.0026, significant over all seeds. |
| fig4b-order-mcda | partially_reproduced | Significant and bilateral; ρ 0.186, 0.179 and 0.380 against 0.13. T2 and R4 would match. |
| fig4b-order-mcdv | partially_reproduced | Significant and bilateral; ρ 0.391, 0.383 and 0.684 against 0.16. Penalty 100 would match. |
| fig4b-order-mcdlag | not_reproduced | Base cluster p = 0.11 (2 sensors), best ρ 0.072. Significant frontal clusters appear in other readings (lags 0–1000, penalties 1 and 100), with ρ below tolerance. |
| fig4b-order-mcdcorr | not_reproduced | Base p = 0.16 (2 sensors); mean ρ = −0.032. The R8 result is the same artefact. |
| fig4c-unit-sources | blocked (other) | As fig3d. |
| fig4c-mcdlag-no-source | blocked (methods_underspecified) | No test is named, and no code is in the archive. |
| suppfig7-stable-across-halves | not_reproduced | MCD_CORR is not significant in either half in either task. |
| suppfig8-stable-ambiguous-stimuli | not_reproduced | MCD_CORR is absent in both tasks, and MCD_LAG is present in CJ and absent in TOJ. |
| suppfig9-sensitivity | reproduced | All 22 combinations above the line are significant in all five seeds. The analysis is circular, uncorrected, and uses this attempt's narrower cluster. |

**Blocked claims, checked against the archive.**
- **Available:** the file list has a T1w image for all 13 participants, and every T1w.json has fiducial coordinates. Coordsystem files for all 13 and 8 empty-room recordings are also there.
- **Missing:** there are no FreeSurfer derivatives and no code.
- **What follows:** the source claims are not blocked by missing data. "Not runnable" is a tooling and time limit. An approximate test on MNE's fsaverage template was possible, but it would depart from the Methods.

## B. Problems

1. **[affects a conclusion] `meg_stats.trf`, "R8 unscaled signals" (cells 52–72).** This variant is a numerical artefact and not a ridge fit on unscaled signals.
   - **Cause:** the helper drops directions with `ev > ev[-1] * 1e-12`. Unscaled, the units' standard deviations are about 2e2 (A), 4e2 (V), 2e21 (CORR) and 2e10 (LAG). I found that 126 of 504 directions survive, all from MCD_CORR, so A, V and LAG are removed.
   - **Test:** on synthetic data driven by A and V only, the helper's unscaled mode gives MCD_CORR ρ = +0.32. An exact unscaled ridge gives −0.24, the same as the z-scored fit.
   - **Consequence:** the 91–92 sensor MCD_CORR clusters in cells 62 and 72 must not be cited as support, and the R8 rows for MCD_A, MCD_V and MCD_LAG in AV blocks are also invalid. R8 was in effect never tested. At these penalties a correct version should be close to the base.

2. **[affects a conclusion] Cell 40, `suppfig6-no-finger-effect`.**
   - The criterion leaves the observations open (13 participants, or participant by sequence where all cells exist). Only the first was run.
   - Cells are averaged over trials without balancing sequences. Response depends strongly on sequence, so "finger" is confounded with the stimulus. Without unisensory removal, the smallest-p finger cluster is at 48–84 ms (68 sensors), which looks sensory.
   - The not_reproduced outcome follows the base criterion, but it may not reflect a finger effect.

3. **[affects a conclusion] TRF base settings (cell 52, `trf` defaults).** Lags 0–500 ms, nested penalty and z-scoring are the author's choices, but the notebook never states them as assumptions. For MCD_A and MCD_V the choice decides between partial and full reproduction (see A).

4. **[does not affect a conclusion] `fit_tau` and `BOUNDS`, cell 21.**
   - 3–4 participants sit at the author's search bounds (τA = 10 ms or τAV = 3000 ms), so the means of τV and τAV depend on those bounds.
   - The search is not fully converged: seed 3 gives other means, and the ten repeats differ by up to 69 log-likelihood units.
   - The partial outcome stands. All T2 readings inherit these values.

5. **[does not affect a conclusion] Sequences 2 and 6, cells 9, 17 and 23.**
   - Exchanging them lowers the negative log likelihood under Table 1 from 5797 to 5325. It also brings R² and the R² difference close to the paper's.
   - This suggests the authors' fit used exchanged labels. The photodiode supports the notebook's mapping.
   - The exchange was not carried into the time-constant fit, fig3b or the TRFs, so its effect there is unknown.

6. **[does not affect a conclusion] Cell 33.** The criterion requires a larger absolute response in CJ. This fails on the right side and should be stated with the outcome.

7. **[does not affect a conclusion] Topography.** "Posterior" is judged against y = 0 without showing the mean sensor position. The MCD_V clusters cover 98–100 of 102 sensors, with centres at y = −0.2 to −0.3 cm. Their score-weighted centres are at y = +0.9 to +1.0 cm, in front. "Posterior" is not demonstrated.

8. **[does not affect a conclusion] Cross-validation design (the paper's own).** The left-out sequence is still in the training set from 12 other participants. The scores therefore show reproducible stimulus-locked responses, not generalisation to new sequences.

9. **[does not affect a conclusion] Smaller points.**
   - Peak-to-peak rejection uses −200 to 1800 ms from the trigger, not from the first event (`load_subject`).
   - TRF variants fix the penalty at 1e-6 as "the base's choice in most folds", but CJ chose 1e-4 in all 78. The R2 grid shows no difference.
   - Unisensory removal per run, and scoring only within each half for suppfig7, are named in the claims file but were not run.
   - The blink component left participant Cb140229's EOG correlation unchanged (0.26 to 0.29).

10. **[does not affect a conclusion] Claims file.** It repeats the paper's statement that the code is in the dataset. The archive holds none, as cell 13 shows. I found no misreading of the paper that changes an outcome.

**Helper checks that passed on synthetic input.**
- Model units equal direct convolution, up to a constant scale.
- `lmm` matches statsmodels.
- `glmm` recovers a known slope with correct standard errors.
- The sign-flip and F cluster tests hold their error rate (0.03 and 0.05 over 60 null runs each).
- The z-scored `trf` recovers MCD_CORR when it is present (ρ = 0.21) and gives a negative score when it is absent.

## C. What I could not check

- **SSS, ICA and filtering on real data.** `check_sss` is described as run outside the notebook. Its printed value and the ICA maps would have helped.
- **A correct R8.** Needed: the unscaled fit without the eigenvalue cutoff, with the number of directions kept, the unit standard deviations and the penalty chosen.
- **The finger confound.** Needed: the participant by sequence ANOVA, or sequence-balanced cell averages, with cell counts per sequence.
- **Whether exchanging sequences 2 and 6 explains Table 1, fig3b and the MCD_CORR TRF.** Needed: those three analyses with the exchange.
- **How far the time constants depend on the bounds.** Needed: a fit with wider bounds and the log likelihood for each seed.
- **Topography.** Needed: the mean sensor position and the cluster maps with significant sensors marked. Cell 74 shows scores only.
- **Source claims.** No source output exists to check.
