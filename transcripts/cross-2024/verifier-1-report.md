**Verifier report, round 1: Cross et al. (2024), OSF:byje6**

The claims file has 29 claims. 25 were tested and 4 are blocked. I checked the archive listing myself through the OSF API: 83 files, only the `osfstorage` provider and no child components. I ran the helper's `LMM` on synthetic data and compared it with statsmodels under both ML and REML. The fixed effects agree to 1e-15 and the SEs to 1e-6. The Satterthwaite df come out as expected for a balanced design: 57 within and 18 between under REML, 60 and 20 under ML. `cell_vector`'s trend vectors and the Tukey/studentized-range step are also correct.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| beh-enjoyment-synchrony | reproduced | Cell 17: estimate 0.818 (CI 0.702 to 0.934), t = 13.84, p < 1e-33 under both year readings and all p readings. Post hoc (a) and (b) both give p < 0.001. |
| beh-enjoyment-no-gaze | reproduced | Cell 19: gaze p = 0.112 to 0.113 and interaction p = 0.766 under every reading. |
| beh-enjoyment-covariates | reproduced | Cell 21: with year fixed, year −1.42, p ≈ 5e-6. Age (p = 0.36 / 0.50) and dance (p = 0.36) are not significant under either year reading. |
| beh-togetherness-main-effects | reproduced | Cell 23: 1.682, 0.686 and 0.372, all inside the paper's CIs. p < 0.05 under both year readings. |
| beh-togetherness-posthoc | reproduced | Cell 25: all five claimed contrasts are positive, and the largest Tukey p is 3.0e-5. |
| beh-togetherness-covariates | reproduced | Cell 27, year random: age −0.258 (per SD, matching −0.26 ± 0.22), p = 0.020 (Satterthwaite 0.025), which is reading (b), the negative sign. Dance p = 0.528. This holds only with year random; with year fixed, age p = 0.134. |
| beh-variance-explained | reproduced | Cell 29, year random: marginal R² 0.0731 and 0.3695; conditional 0.861 and 0.751. With year fixed, enjoyment's marginal R² is 0.233. |
| beh-years-similar | partially_reproduced | Cell 31: reading (b), same signs, holds; reading (a) fails because the togetherness interaction is 0.70 (p = 0.001) in 2012 but 0.09 (p = 0.66) in 2023. No effect is significant with opposite signs. The criterion does not say what to conclude when the readings differ. |
| fmri-enjoyment-synchrony | reproduced | Cell 35: 0.628 (CI 0.488 to 0.767), p ≈ 1e-12, with 20 participants. |
| fmri-enjoyment-gaze-trend | reproduced | Cell 37: gaze 0.134 with p = 0.059 / 0.060 / 0.056 (all ≥ 0.05). Interaction, age and dance all have p > 0.12. The post hoc (a) p is 0.060 against the paper's 0.067 (see B1). |
| fmri-enjoyment-togetherness-correlation | partially_reproduced | Cell 39: reading (a), the LMM, gives a positive effect with p = 0.0023, under 0.05 but not under 0.001. Reading (b), the partial r, gives r = 0.21, p = 0.066. "Every reading" at p < 0.001 is therefore not met. Variant (c), p = 0.0008, is the author's own addition and is not a claims-file reading. |
| fmri-togetherness-main-effects | reproduced | Cell 41: synchrony 1.010 and gaze 0.394, both within tolerance and p < 1e-5. Post hoc (a) p < 1e-5; interaction p = 0.795. |
| fmri-togetherness-covariates | partially_reproduced | Cell 43: age +0.101 (p = 0.174) and dance −0.172 (p = 0.021). This matches Supplementary Table 2a, not the text. |
| fmri-variance-explained | reproduced | Cell 45: 0.4546 and 0.6367. |
| aon-gaze | reproduced | Cell 49: all 12 named ROIs are positive with p < 0.05 under all three p readings. None of the other 7 is significant. |
| aon-synchrony | reproduced | Cell 51: 4 of 4 with the stated sign and p < 0.05 under every reading. |
| aon-age-right-sts | reproduced | Cell 53: +0.407, p = 0.027 (Satterthwaite 0.037). |
| aon-lifg-interaction | reproduced | Cell 55: left IFG 0.257, p = 0.028, and the only AON ROI with an interaction. Gaze within synchronous p = 0.0014, within asynchronous p = 0.854. Six-pair Tukey gives 0.0074 and 0.998. |
| tom-gaze-right-sts | reproduced | Cell 57: 0.108, p = 0.025. |
| tom-synchrony | reproduced | Cell 59: vmPFC p = 0.048 / 0.049 / 0.044, dmPFC 0.049 / 0.050 / 0.045, right TPJ −0.142 with p = 0.004. The stated sign holds under every reading. |
| tom-no-interaction-covariates | reproduced | Cell 61: the smallest p across the 27 terms is 0.116. |
| aon-enjoyment-no-interaction | reproduced | Cell 65: no ROI has p < 0.05 under any of the four covariate × centring readings; the minimum is 0.186. |
| aon-togetherness-asynchronous | reproduced | Cell 67: under grand centring, with or without covariates, all 8 ROIs are negative with p < 0.05. Per-synchrony-level emtrends give 6 of 8 ROIs, more than half. The result does not hold under within-participant centring (0 of 8) or the correlation readings (2 of 8). The criterion asks for one reading only. |
| tom-enjoyment-left-tpj | reproduced (on the emtrends reading) | Cell 69: three-way −0.301, p = 0.034, left TPJ only. Emtrends slope in sync-toward −0.165, p = 0.052, and the other cells have p ≥ 0.14. The correlation reading fails (sync-toward r = −0.15, p = 0.53). If "(both Fig. 5 readings)" means both must hold, this becomes partially_reproduced. |
| tom-togetherness-left-tp | partially_reproduced | Cell 71: three-way −0.433, p = 0.046, left TP only (p = 0.050 with covariates). The post hoc fails: the async-toward slope has p = 0.255. The only cell with p < 0.05 is sync-away (0.208, p = 0.049), the same cell as in the authors' own deposited `tom_togetherness_estimates.csv`. |
| wholebrain-synchrony | blocked (data_missing) | My own API listing shows no images or contrast maps. The only files are .mov stimuli, CSVs, the .Rmd/.R files, one SPM preprocessing template `.m`, an .Rproj and the supplement .docx. There are no child components. |
| wholebrain-gaze | blocked (data_missing) | Same as above; no part can be tested. |
| wholebrain-no-interaction | blocked (data_missing) | Same as above. |
| wholebrain-parametric-ratings | blocked (data_missing) | Same as above. The preprocessing template alone does not let any part be tested. |

### B. Problems

1. **[does not affect a conclusion]** `LMM.contrast` and `pairwise_tukey`, cells 35, 37 and 41: the fMRI rating post hoc tests use the ML variance–covariance matrix with Satterthwaite df. emmeans uses a REML refit with Kenward-Roger df, as cell 41 itself shows: Table 2b's t-values 3.773 and 3.413 are reproduced only by the REML refit. This explains the gaze post hoc p of 0.060 against the paper's 0.067. No outcome changes.
2. **[does not affect a conclusion]** Module docstring and `LMM.table`: the claims file's Kenward-Roger reading is not run. A residual-df reading, which the claims file does not list, is added and used as the main column. The residual-df reading is well supported: it reproduces Table 2a's p-values (for example 0.059, 0.124 and 0.165). For the balanced REML ROI models, KR df equal Satterthwaite's 57. The borderline cases (dMPFC, vmPFC, left TP) are below 0.05 under every reading run.
3. **[does not affect a conclusion]** Cell 10: the 19-participant fMRI run the criterion asks for was not done. Leaving out sID 3, 8 or 16 gives 9 women and mean age 22.74, with SD 2.47 against the reported 2.50, so near-matching subsets do exist. Every criterion passes "under one of" 19 or 20, and the tables report N = 20.
4. **[does not affect a conclusion]** `slopes` and `cell_corr`, cells 63 to 71: the Fig. 5 post hoc tests run only under grand centring without covariates. They were not run under the other three model readings. Part one of aon-togetherness-asynchronous already fails under within-participant centring, and grand centring is the Rmd's own choice.
5. **[does not affect a conclusion]** Cell 39: variant (c), the within-participant partial r with p = 0.0008, is the only variant below 0.001. It must not be read as meeting the criterion.
6. **[affects a conclusion; this is a paper/data inconsistency, not a code error]** tom-togetherness-left-tp, cell 71: the authors' own deposited emtrends put the p = 0.049 slope at sync.c = +0.5, gaze.c = −0.5 (synchronous, facing away, under the Rmd coding the notebook uses). The paper labels it asynchronous, facing toward. Either the paper mislabels the cell, or the ROI file's condition coding differs from the one assumed. The notebook's main-effect signs match the paper, and the left TPJ cell label matches too, which points to a label error in the paper.
7. **[does not affect a conclusion]** The claims file says nothing on the outcome when the readings disagree for beh-years-similar, or on whether "(both Fig. 5 readings)" in tom-enjoyment-left-tpj and tom-togetherness-left-tp means both must hold. It also omits the residual-df (sjPlot) p reading that the tables actually match. These gaps leave the beh-years-similar and tom-enjoyment-left-tpj outcomes open to judgement.

### C. What I could not check

- **The Rmd.** I could not see `double_dancer_final.Rmd` (version 2), so the cited line numbers are unchecked: `scale()` on age and dance, ML versus REML, `(1|year)`, the emmeans calls, and the coding of `synchrony`/`synchromy`/`eyegaze` in the ROI files. Cell 8's exact match to the deposited emmeans/emtrends output supports the model and coding equivalence, but it cannot tell whether "+0.5 = synchronous / facing toward" is the true label in the ROI files. A printout of the raw `sync`/`synchrony`/`eyegaze` values per file, with their mapping and the matching Rmd lines, would settle problem 6.
- **Kenward-Roger p-values** on REML refits for the fMRI rating and behavioural models. With these added, the 0.067 post hoc and the KR reading could be checked.
- **The 19-participant fits**, which would be settled by a leave-one-out table of the fMRI rating and ROI estimates and p-values.
- **The Fig. 5 post hoc tests** under the covariate and within-centring readings, as a table.
