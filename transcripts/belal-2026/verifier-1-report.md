**Verifier report, round 1: Belal et al. 2026 on DANDI:001832 (0.260611.2102)**

The claims file has 44 claims. My outcomes: 28 reproduced, 1 partially reproduced, 2 not reproduced, 13 blocked. The notebook's header table says 28 electrophysiology claims, 46 in all; the true counts are 26 and 44.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1ef-gabazine-reduces-chi-psc | reproduced | Cell 19: all four Holm p < 0.05 with gabazine smaller (0.00391, 0.03125, 0.00391, 0.03125). V and p equal the legend's. |
| fig2d-dspn-ispn-psc-similar | reproduced | Cell 21: W=42 and W=18, p=0.2198 for both, the same as the legend. |
| fig2e-slow-component-larger | not_reproduced | Cell 23: in dSPNs the slow component is larger in 0.4 of cells (0.3 to 0.4 over five seeds), not more than half. The paper's own per-cell table (Figure 2 amplitude 2 components.csv) also gives exactly 5/10. |
| fig2f-decay-similar-dspn-ispn | reproduced | Cell 25: Holm p 0.44 and 0.96, at or above 0.29 under every seed. |
| disc-fast-slow-decay-order-of-magnitude | partially_reproduced (fragile) | Cell 27, main seed: dSPN in range (8.0 and 11.4), iSPN out (27.0 and 23.4). Three seeds give "reproduced". This rests on fits that do not match the paper's (B1). With the paper's own per-cell decays, the ratios are 21.1/28.0 (dSPN) and 27.7/25.2 (iSPN), all outside 5 to 20. |
| disc-relative-amplitudes-similar | reproduced | Cell 29: p=0.49 under both readings and all seeds. |
| fig3d-delta-kd-reduces-charge | reproduced | Cell 31: W=60, p=0.01357, knockdown smaller. Same as the legend. |
| fig3d-delta-kd-amplitude-unchanged | reproduced | Cell 33: W=19, p=0.133. Same as the legend. |
| fig3e-delta-kd-slow-not-fast | reproduced | Cell 35, main (area) reading: slow p_holm=0.0136 with knockdown smaller; fast p_holm=0.60. Holds under all seeds. |
| fig3f-delta-kd-kinetics-unchanged | reproduced | Cell 37: adjusted p 0.34 and 0.60. |
| fig3jl-ngfi-evoked-psc-slow | reproduced | Cell 39: median \|peak\| 162 pA and 6 of 7 cells slow-dominated. Also holds with all 8 cells. |
| fig3l-ngfi-slow-matches-chi-slow | not_reproduced | Cell 41: NGFI slow decay median 295 ms against 150 ms for ChI-evoked, p=0.018 (0.006 to 0.018 over seeds). The paper's own tables give p=0.012. |
| 11 simulation claims (fig4cd ×2, figs2, fig4ef, fig5d, figs3, fig5ef, figs4, figs4ef, fig6, figs1) | blocked: other | The model is not on DANDI; it is public at msNEURON_Belal2026@003dbfe8. The notebook did not try to run it and gives "not_runnable", which is not an allowed reason. Testable in principle. |
| fig7c-ach-release-elevated-mcipark | reproduced (on a substitute model) | Cell 80: effect +0.23 dF/F, bootstrap p=0.016 to 0.020 over five seeds. This uses non-robust lmer in place of the criterion's rlmer (B2). The paper's rlmer p is 0.046. |
| fig7b-ach-transient-time-course | reproduced | Cell 82: both group traces fall below 10% of peak by 0.62 and 0.67 s. |
| fig8a-mcipark-th-loss | blocked: data_missing | I checked the archive: the assets are 184 icephys, 164 ophys, 4 RNAscope, a figure-metadata NWB and dataset_description.json. None hold TH immunostaining. |
| fig8d-mcipark-chi-psc-reduced | reproduced | Cell 43: W=0 and W=48, p=0.00067 for both. Same as the paper's statistics. |
| fig8e-mcipark-both-components-smaller | reproduced | Cell 45: p_holm=0.0013 for both components, all seeds. |
| fig8f-mcipark-kinetics-unchanged | reproduced | Cell 47: adjusted p 0.69 and 0.69. |
| fig9-cylinder-test-lesion | blocked: data_missing | I searched dataset_description.json (FigureMetadata) and the asset metadata of all 48 Figure 9 and 11 recordings for cylinder, limb or asymmetry: no scores anywhere. |
| fig9e-6ohda-chi-psc-amplitude-reduced | reproduced | Cell 51: W=6 and W=0, p_holm 0.0026 and 0.013. Same as the legend. |
| fig9f-6ohda-chi-psc-charge-reduced | reproduced | Cell 53: W=77 and W=30, p_holm 0.023 and 0.017. Same as the legend. |
| fig9g-6ohda-both-components-smaller | reproduced | Cell 55: all four 6-OHDA medians are lower (judged on direction, as the criterion says). iSPN fast adjusted p=0.052. |
| fig9h-6ohda-kinetics-unchanged | reproduced | Cell 57: every control against 6-OHDA adjusted p is 0.69 or higher. |
| figs5-independent-6ohda-reduced | reproduced | Cell 59: W=39, p=6.3e-7 and W=404, p=4.3e-7. Same as the legend. |
| figs5-independent-kinetics-unchanged | reproduced (borderline) | Cell 61: fast adjusted p=0.054 under the main seed, 0.09 to 0.14 under the others; slow 0.98. |
| fig10ef-npy-psc-unchanged | reproduced | Cell 65: smallest adjusted p is 0.10, and all values equal the legend's. |
| fig10g-npy-components-unchanged | reproduced | Cell 67: smallest control against 6-OHDA adjusted p is 0.10. |
| fig10h-npy-kinetics-unchanged | reproduced | Cell 69: all adjusted p are 0.95 or higher. |
| fig11b-beta2-reduced-ndnf | reproduced | Cell 89: effect −3.55 counts, bootstrap interval −5.4 to −2.0, p<0.001. Uses lmer (B2). |
| figs6-beta2-reduced-th | reproduced | Cell 91: effect −2.04, interval −4.5 to −0.97, p<0.001. Uses lmer. |
| figs6-beta2-reduction-similar-th-ndnf | reproduced | Cell 93: (a) TH/NDNF ratio 1.55, within a factor of two; (b) interaction p=0.15 to 0.20. Caveats in B2 and B3. |
| fig11f-ngfi-chi-charge-reduced-amplitude-not | reproduced | Cell 71: amplitude p=0.0556, charge p=0.0059. Same as the legend. |
| fig11-ngfi-currents-decay-faster | reproduced | Cell 73, reading (a): charge/\|peak\| is 77 against 53 ms, p=0.027. Reading (b), with fit settings the author assumed, gives p=0.056. |

### B. Problems

1. **[affects a conclusion]** Cells 11, 13 and 15, `fit_psc`: the port's two-component fits do not reproduce the paper's fast decays.
   - Cell 15 shows Figure 9 control fast decays within 10% of the paper's in only 3/10 (dSPN) and 1/6 (iSPN) cells. The iSPN median sits exactly on the 30 ms bound.
   - Cell 15 leaves out the Figure 2 tables, though four claims rest on the Figure 2 fits. I fetched them: the paper's dSPN fast decay median is 6.7 ms, the port's 17.75 ms. The iSPN and slow decays agree.
   - Seed spread (cell 13) reaches 13 to 220 ms in fast decays.
   - This drives disc-fast-slow-decay-order-of-magnitude. Other fit-based outcomes held up when I recomputed them on the paper's tables (fig2e, fig2f, disc-relative, fig3l).
2. **[affects a conclusion, in principle]** Cells 80, 87 and 93: `robustlmm::rlmer`, which the criterion names, is replaced by REML lmer. The reason given ("no Python implementation") is a tooling choice; R and robustlmm exist. For fig7c the paper's p is 0.046, so the robust fit could matter. Cell 80 also shows that slice means give a Mann–Whitney p of 0.152, and one control animal (0.186) drives much of the effect. The RNAscope outcomes are far from threshold.
3. **[does not affect a conclusion]** `lmm_reml`: with two nested random intercepts (Animal/field), L-BFGS-B stops with the field variance at its lower bound. On synthetic nested data (3 of 4 seeds), the REML criterion at statsmodels' estimate is lower: 375.7 against 378.4, for example. So the port is not at the optimum, and fixed effects shift by about 0.05 to 0.07. The one-level model (Figure 7) matches statsmodels exactly. This touches cells 89, 91 and 93. The "invalid value in log" warnings in cell 91 point to the same numerical problem. Given the intervals, it is unlikely to flip an outcome.
4. **[does not affect a conclusion]** Cell 0: the claim-count table is wrong (28 and 46 in place of 26 and 44). The simulation block reason "not_runnable" is not an allowed reason, and the notebook does not record any attempt to run the model.
5. **[does not affect a conclusion]** Cell 73(b): the NGFI fit settings (BF.LM, 100 starts, latency 25 ms, 400 ms window) are the author's own. The notebook says so, and the outcome rests on reading (a).
6. **[does not affect a conclusion]** Places where the claims file misreads the paper or code. Reported, not corrected:
   - fig9e calls the measure "gabazine-sensitive". The Figure 9 code analyses the antagonist level without gabazine subtraction (cell 48), and the port matches the paper's amplitudes to within 1%.
   - fig3jl speaks of "the recording" fitted with one component. The code and the paper's table have two (sub-m24d02000 and sub-m24d02006).
   - fig3e takes the printed fast-component statistic (W=23, p=0.26985) to be the area test. It equals the port's amplitude test (p=0.26985, with W=47 = 70−23); the port's area test gives p=0.60.
   - The Methods' "39–45 cells per condition" fits the TH cells only; there are 77 and 90 NDNF cells. The paper's RNAscope_analysis.R uses all NDNF+ cells, as the notebook does.
7. **[does not affect a conclusion]** Cells 76 and 77: the imaging frame rate in the files is 19.465 Hz against the Methods' 21.26 Hz. The notebook reports this.

### C. What I could not check

- **Per-cell fit values for Figures 2, 3B and 10.** The notebook does not print them, so I could only compare medians with the paper's tables. Adding the Figure 2 tau and amplitude tables to cell 15, and printing per-cell `C0` rows, would have shown problem B1 directly.
- **rlmer results for fig7c, fig11b and figs6.** An R run of the paper's script on the notebook's per-ROI and per-cell tables would settle B2. The notebook should also print its per-ROI peak values next to the paper's Figure 7 table.
- **Whether the Figure 7 response is an artifact.** Cell 82 puts the group peak at the stimulus frame itself (time to peak 0.0 s). I could not tell a real one-frame rise from a stimulus artifact. A per-ROI time-to-peak table, or the frames around the stimulus at higher resolution, would show which.
- **Simulation claims.** Not run, so none of the 11 could be judged.
