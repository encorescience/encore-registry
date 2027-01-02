# Verifier report, round 1: doi:10.1038/s41467-024-54244-8, ds005571 v1.0.1

The claims file holds 39 claims. By my count, 26 are tested with outputs and 13 have none.
- **Tested (26):** 20 reproduced, 4 partially_reproduced, 2 not_reproduced.
- **Blocked (13):** 8 of these could be tested with the archive as it stands.

Notebook short names: **BM** = `behaviour_msit_tms`, **BZ** = `behaviour_zenodo`, **FM** = `fmri_msit`.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1c-gng-early-faster | reproduced | BZ[9]: −12.2 ms, p = 0.00096, against −14.3 ± 5.7. |
| gng-early-less-accurate | reproduced | BZ[11], reading (b): 0.088, p = 1.7e-6, against 0.08 ± 0.02. Reading (a), real Nogo accuracy by sequence length, shows nothing (0.006, p = 0.77). See B7. |
| fig1d-gng-m3seq-best-model | partially_reproduced | BZ[15]: M3(seq) is lowest on DIC and LOOIC. M0 (240.1) and M1 (105.2) are within tolerance. M2 (81.1, limit 78.9) and M3(Q) (56.8, limit 57.0) are just outside. See B4. |
| fig1e-gng-expectation-slows-rt | reproduced | BZ[17]: beta1 35.5 (limit 35.0; five seeds 35.5 to 36.1), beta2 15.7, beta3 pMCMC 0.185, alpha 0.286. beta1 passes narrowly. |
| gng-expectation-improves-nogo | reproduced | BZ[19], reading (b): 1.47, pMCMC 0.0017, against 1.1 ± 0.93. Reading (a) is 0.042, outside. |
| gng-theta-above-half | reproduced | BZ[21]: theta 0.91, tail below 0.5 is 0, against 0.77 ± 0.24. |
| figs5-gng-replication-behaviour | reproduced | BZ[24]: RT −18.7 ms, p = 2.6e-8. Accuracy (b) 0.094, p = 1.1e-10. Accuracy (a) has p = 0.008, but 0.046 is outside tolerance. |
| figs5-gng-replication-model | reproduced | BZ[26]: M3(seq) has the lowest DIC, and beta1 is 50.5 against 51.7 ± 10.3. M3(Q) did not converge, but its best chain (147344) is still above M3(seq) (147253). |
| fig2c-msit-expectation-slower | reproduced | BM[11]: 70.65 ms [55.4, 85.9], p = 2.98e-8, almost identical to the paper. |
| msit-accuracy-incongruent | reproduced | BM[13]: incongruent 0.045 (p = 0.012) or 0.050 (p = 0.0036), against 0.06 ± 0.04. Congruent p is 0.11 or 0.28. |
| fig2d-msit-model-betas | partially_reproduced | BM[17]: both coefficients are positive with pMCMC 0. Conflict (0.38) is within tolerance. beta1 is 0.34 or 0.33 (halved 0.17), against 1.07 ± 0.36. |
| msit-m3q-best-model | reproduced | BM[19]: M3(Q) is lowest on DIC (1510.6) and LOOIC (1487.5). The M1 value is not usable; see B3. |
| msit-theta-below-half | reproduced | BM[21], reading (a): theta 0.04 to 0.05 in five seeds, tail 0. Reading (b) gives the opposite (0.945), so the result depends on the reading. |
| figs6-msit-replication-behaviour | partially_reproduced | BZ[28]: RT −55.3 ms holds. Incongruent accuracy (0.051, p = 0.001) holds, but "incongruent only" fails (congruent 0.039, p = 3e-5). beta1 is 0.36 or 0.53 against 1.08 ± 0.31, from fits that did not converge. |
| fig2e-expectation-sfg-parietal | not_reproduced | FM[12]: no significant cluster near any of the three peaks in any of five variants. Highest z within 8 mm is 2.31, 2.84 and 1.45 in the main run. See B2. |
| fig2e-expectation-peak-left-sfg | not_reproduced | FM[14]: no significant frontal cluster in any variant. The highest sub-threshold frontal voxel is at 46 42 18, on the right. |
| fig2e-conflict-fef-ifj | reproduced | FM[16]: a significant cluster at all four places in all five variants. Left IFJ z is 5.05 against 4.77. |
| fig2e-replication-expectation | blocked (data_missing) | The archive holds 29 subjects, 26 with BOLD. The 56 replication participants are absent. |
| fig3b-tms-late-slower | reproduced | BM[25], sham: 7.48 ms, p = 9.8e-5, n = 42, against 7.1 ± 3.1. |
| fig3c-theta-sfg-sequence-effect | reproduced | BM[27]: 3.92 ms, p = 0.011, against 2.5 ± 2.42. All six variants have p < 0.05. |
| fig3c-theta-ifj-no-effect | reproduced | BM[29]: −3.1 ms, p = 0.12. All variants have p ≥ 0.12. |
| fig3c-theta-sfg-over-ifj | reproduced | BM[31]: 7.04 ms, p = 0.007, against 4.8 ± 4.6. With labels from the delivered pulses p = 0.089; see B5. |
| fig3d-tms-expectation-slows-rt | partially_reproduced | BM[35]: beta1 is 22.7 or 23.1 with pMCMC 0, outside 14.3 ± 4. |
| tms-no-general-effect | reproduced | BM[37]: beta8 pMCMC 0.59 to 0.67, beta4 0.083 to 0.097. beta4 is close to the limit (0.06 in two seeds; the paper has 0.56). |
| fig3d-theta-sfg-enhances-expectation | reproduced | BM[39]: beta7 is 15.4 or 14.6 with pMCMC 0, against 9.3 ± 7.0. Pulse labels give 10.6, pMCMC 0.008. |
| tms-no-direct-accuracy-effect | reproduced | BM[41]: a5 = 0.061, pMCMC 0.67. a2, a3 and a4 are also null. |
| tms-theta-sfg-improves-nogo | reproduced | BM[43]: a1·beta7 = 0.41 (limit 0.49) and a1·beta1 = 0.65 (limit 0.69), both pMCMC 0.0013. |
| fig4a-theta-tms-over-sham, fig4b-theta-over-arrhythmic-trend, fig4c-theta-sfg-over-ifj, fig5a-expectation-theta, fig5b-expectation-pac, fig5c-theta-tms-expectation-power, fig5d-theta-tms-expectation-sfg-over-ifj, tms-no-pac-modulation | blocked (other: analysis not run) | No output exists. The data are present and readable, so `too_large` is not supported. **All eight could be tested**; see B1. |
| fig4a-source-right-lateral-pfc, fig4-conjunction-near-fmri-site, fig5a-source-right-lateral-pfc, fig5cd-alpha-right-frontolateral-source | blocked (data_unreadable) | I requested all 55 T1w/T2w files at their unversioned address and got 404 for each. The versioned address also failed for the four I sampled, and FM[6] shows it for all 55. Electrode positions exist for 3 of 45 sessions. Only a weaker template-head version could be run, which is not what the criterion asks. |

## B. Problems

1. **[affects a conclusion] Eight EEG claims are blocked without a valid reason** (`eeg_tms_cells.py`, header and status table).
   - The stated reason is `too_large`, yet the same file expects a run of "about 20 minutes" and says it was stopped for time.
   - The archive lists 45 `.eeg` files, 65.0 GB in total. A range request to one succeeded, and `eeg.py` already streams them session by session.
   - The run should be completed, or the reason restated as "not run".

2. **[affects a conclusion] The fMRI expectation null rests on a Q regressor that may differ from the paper's** (FM[10], `behaviour.alpha_mean`).
   - Fitted alphas are 0.22 to 0.45, so the 0.015 floor in the paper's code never applies. That floor suggests some of the authors' alphas were near zero.
   - BM[17] shows beta1 rising to 0.85 at alpha 0.05 and 1.62 at alpha 0.015. The text's 1.07 therefore fits a slow-learning Q, not the one used here.
   - Both allowed F4 readings were run and both use fast learning. No fMRI run used a low alpha.
   - My not_reproduced outcomes follow the criterion, but the conclusion must state this limit.

3. **[affects a conclusion] Several Bayesian fits did not converge.**
   - BZ[13], MSIT replication: 788 divergent steps with R-hat 1.14 when alpha is estimated, and R-hat up to 1.94 when it is fixed. beta1 and its pMCMC of 0.087 in BZ[28] are not usable. The claim stays partial because of the accuracy result.
   - BM[15], M1: R-hat 4.12, and DIC 3285 against LOOIC 1585. M1 has not been fairly compared with M3(Q). The notebook calls M2 "the next best" without that check, and BM[19] does not show the DIC per chain.
   - Many short-seed fits have R-hat of 1.05 to 1.28. BM[33] reaches 1.21.

4. **[affects a conclusion] DIC noise exceeds the tolerances for fig1d** (BZ[15]).
   - M3(seq)'s DIC ranges over 33.7 across five fits, while the tolerances are 6.3 to 23.3.
   - M3(Q) misses by 0.2 and M2 by 2.2. Longer chains could turn partial into reproduced, or move M1 outside.
   - 1200 samples were kept where the paper keeps 3000.

5. **[affects a conclusion] Deposited TMS labels contradict the delivered pulses in five sessions** (BM[5]: sub-05, sub-11 twice, sub-13 twice).
   - With corrected labels, SFG over IFJ loses significance (5.29 ms, p = 0.089).
   - The outcome under the criterion stands, but the conclusion must carry this. The other TMS claims survive the correction.

6. **[affects a conclusion] The TMS beta1 discrepancy is not investigated** (BM[33], BM[35]).
   - beta1 is 22.7 here against 15.1 in Supplementary Table 5, although tau matches (1.01).
   - The MSIT model was also fitted to the Zenodo table. There it gives 0.233 and 0.249, matching Supplementary Table 3 (0.226 and 0.246), which supports the sampler.
   - No such fit was run for the TMS model, so data and method differences cannot be separated. The R-code variant that updates Q with the current trial was not run either.

7. **[does not affect a conclusion] Accuracy reading (b) is close to circular** (`gng_late_early`, BZ[11], BZ[24]). Every commission error falls in the early set by construction. The claims file allows this reading, but the conclusion should say that the direct test (a) finds nothing in Experiment 1.

8. **[does not affect a conclusion] The RT effect in MSIT is not present in both trial types.** In incongruent trials alone it reverses: −20.3 ms, p = 0.004 (BM[11]), and lower minus higher +14.8 ms, p = 0.04 (BZ[28]). This contradicts the replication's "faster for both sequences" and should be stated.

9. **[does not affect a conclusion] The fMRI pipeline is a substitute for FSL** (`fmri.py`).
   - Differences: AR(1) in place of FILM, EPI registered directly to the template, and no temporal derivatives, which the FEAT interface adds by default. The docstring does not mention the last.
   - The conflict contrast serves as a positive control and succeeds at all four places.

10. **[does not affect a conclusion] The BOLD headers disagree with the paper.** TR is 2.21 s against 2.39 s, and voxels are 2.97 × 2.97 × 4.02 mm against 3 mm (FM[3], FM[7]). The notebook uses the header values, which is right.

11. **[does not affect a conclusion] The onset shift for sub-01, sub-19 and sub-26 is an assumption.** It is well supported by FM[5]; for sub-26, variance explained rises from 0.027 to 0.155. Results without the shift are not shown.

12. **[does not affect a conclusion] The participant count differs from the paper.** There are 21 participants with both sites, against 22. BZ[6] explains it: Zenodo participant 8 merges two people.

13. **[does not affect a conclusion] The unrun EEG window may include the first Go.** BM[3] gives a last-pulse-to-Go delay as short as 0.57 s, while `eeg.T_POST` runs to 0.8 s. Check this before running.

**Claims file.** I found no misreading that changes an outcome. Its account of the conflict between the text and Supplementary Tables 3 and 5 is correct.

**Helper checks on synthetic input**
- **Wiener density:** integrates to the closed-form choice probabilities.
- **Gradients:** match finite differences for every model except MSIT M1. My M1 test point lies near a non-positive boundary, where the density has a hard wall. That may also explain the stuck chain.
- **Motion correction:** recovers known shifts to within 0.04 mm.
- **First-level GLM:** recovers known effects, with a null t SD of 1.05 to 1.07.
- **FLAME substitute:** 5.0% of null voxels exceed z = 1.645.
- **Cluster test:** 0 false positives in 60 null runs, so it is not liberal and may be somewhat conservative.

## C. What I could not check

- **Whether a slow-learning Q restores the SFG and parietal clusters.** Needed: FM[12] repeated with alpha fixed at 0.015 and 0.05.
- **How close the main expectancy run came to significance.** Needed: the sizes and p-values of its sub-threshold clusters. FM[12] prints only "none".
- **The true M1 fit for the MSIT.** Needed: DIC per chain, or a refit with R-hat near 1.
- **Whether the low-alpha MSIT models fit worse than the estimated ones.** Needed: their DIC, which is computed but not printed.
- **The source of the TMS beta1 gap.** Needed: the Equation 10 fit on `Behavioral_TMS.csv`, and the fitted alphas beside the authors'.
- **Whether the fig1d differences truly fall outside tolerance.** Needed: all five models over several seeds with at least 3000 samples.
- **Registration quality per participant.** Needed: an overlay or a similarity value. The printed mask overlap is 1.0 for everyone and tells nothing.
- **All EEG results.** Needed: an executed EEG notebook.
- **Claims-file statements on the R, JAGS and LAN code and on figure panels.** Neither the code nor the figure images were among my materials.
