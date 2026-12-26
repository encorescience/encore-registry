## A. Outcomes

The claims file holds 26 claims: 20 tested in the notebook and 6 treated as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig1c-d1-prepost-ltd | reproduced | Cell 20: -32.28 ± 4.61%, t(9) = -6.49, P = 0.00011. Against 100%, P = 6e-5. No mV are deposited, but the percentages return the printed t. |
| fig1c-d2-prepost-no-change | reproduced | Cell 22: -12.81 ± 7.41%, t(5) = -1.82, P = 0.128. The 95% CI (-32 to 5) does not exclude a sizeable depression. |
| fig1c-d1-postpre-no-change | reproduced | Cell 24: -3.91 ± 13.70%, t(7) = -0.32, P = 0.756. One cell is at +86%. |
| fig1c-d2-postpre-no-change | reproduced | Cell 26: -3.84 ± 9.79%, t(5) = -0.61, P = 0.569. |
| fig2b-d1-supralinear-calcium | blocked (data_missing) | The four mean signals the criterion needs were not found. The pattern can be tested from the deposited ratios and holds: pre-post 1.249 (6 of 6 spines above 1), post-pre 0.778 (0 of 6), cell 29. |
| fig2b-d2-no-supralinear-calcium | blocked (data_missing) | Same reason. The ratios support the pattern: pre-post 0.996, post-pre 0.952. However, 3 of 6 and 4 of 6 spines are above 1. |
| fig2c-nonlinearity-anova | reproduced | Cell 29: D1 pre-post is highest. Interaction F(1,20) = 20.17, P = 0.00022, so the printed F is the interaction. |
| fig3a-nimodipine-blocks-ltd | reproduced | Cell 32: -4.15%, paired P = 0.742. Against control, P = 0.0034 with 8 cells and 0.00035 with 9. |
| fig3a-apv-spares-ltd | reproduced | Cell 34: -24.79 ± 4.35%, t(7) = -5.81, P = 0.00066. |
| fig3b-skf-reduces-ltd | partially_reproduced | Cell 37: the 20-30 min window gives -16.21%, outside -12.1 ± 3.1, with P = 0.021 against control. The 18-28 and 12-15 min windows are within tolerance and significant, so the outcome rests on the window assumption (B1). |
| fig3b-skf-nimodipine-ltp | reproduced | Cell 39: +53.23 ± 17.15%, paired P = 0.016. It exceeds control, SKF and nimodipine in every window and normalisation shown (P ≤ 0.011). |
| fig3c-apv-spares-ltp | reproduced | Cell 42: +70.23 ± 56.18%, t(9) = 0.363, P = 0.725. This is weak evidence: the group is not itself potentiated (P = 0.31), and its mean is 15% without one cell. |
| fig3c-nas-blocks-ltp | partially_reproduced | Cell 44: part (i) holds (P = 0.229) and the mean is within tolerance. Part (ii) fails in the main window (P = 0.126, or 0.058 on own baseline). The printed P = 0.046 comes from 12-15 min values, where the mean is 2.4%, outside tolerance. One other reading would pass (B2). |
| fig3e-nimodipine-blocks-supralinearity | reproduced | Cell 47: 1.253 against 1.030, t(11) = -2.565, P = 0.026. |
| fig3e-apv-spares-supralinearity | reproduced | Cell 49: 1.357 ± 0.091, t(10) = 1.008, P = 0.337. |
| fig4a-rectification-increase | reproduced | Cell 52: 122.17% and 109.69%. On absolute values, multivariate F(2,6) = 18.39, with LSD P = 0.040 and 0.0045. On normalised values the +2 s comparison is P = 0.087, but the criterion accepts either. |
| fig4b-uncaged-dopamine-profile | blocked (data_missing) | No voltammetry of uncaged dopamine was found in the four workbooks (cell 7). |
| fig4c-uncaged-dopamine-hyperpolarizes | reproduced | Cell 55: -14.78 and -0.22 mV, t(12) = -5.30, P = 0.00019. |
| fig4e-dopamine-2s-ltp | partially_reproduced | Cell 58: +27.19 ± 8.81% is within tolerance, but P = 0.054 against the six control cells deposited with the figure. With the Figure 3a nimodipine cells P = 0.015, so the outcome depends on the control group (B3). |
| fig4f-dopamine-2s-reverses-ltd | blocked (data_missing) | Only one uncaging set was found, and its n (5, 4, 7, 4) and means match the nimodipine set. |
| fig4f-dopamine-other-times-no-effect | blocked (data_missing) | Same reason. |
| fig4g-dopamine-other-times-no-ltp | reproduced | Cell 60: P = 0.653, 0.754 and 0.694, all means within tolerance. The +4 s mean is -4.74, opposite in sign to the printed 4.7. |
| fig5d-theta-stimulation-releases-dopamine | blocked (data_missing), provisional | A keyword scan found no theta data, but parts of the Figure 5 workbook were never shown (B4). |
| fig5f-cortical-stimulation-bicuculline | reproduced | Cell 65: 11.63 ± 9.24 nM, n = 7. Only 2 of 7 recordings are above zero. |
| fig5f-apv-reduces-dopamine | reproduced | Cell 67: 5.43 nM, reduction 53.3% from group means. It rests on one nonzero recording in APV; the difference has P = 0.57. |
| fig5f-own-protocol-no-dopamine | reproduced | Cell 69: all zero at 0.2 and 0.5 mA, n = 4. Currents from 0.01 up to 0.2 mA are not covered. |

**Archive check.** The Figshare API lists one version with four files. Their names, ids and MD5s match the helper module. The linked collection (4064669) returned only this item, so no other file there could unblock a claim.

## B. Problems

1. **[affects a conclusion]** The time origin of "20-30 min" is weakly supported (cells 5 and 6, `striatum.py` docstring).
   - The trial-by-trial check uses the D2 pre-post sheet, whose window is "not labelled" in `GROUPS`. It shows the authors averaged 10.3 to 20.3 min of that block. It does not show what "20-30 min" means elsewhere.
   - The docstring says the check "supports" the label reading, which overstates it. Cell 6 is more careful.
   - The assumption is reasonable, but fig3b-skf-reduces-ltd turns on it: partial at 20-30 min, reproduced at 18-28 min.

2. **[affects a conclusion]** No NAS window is established as the Methods' window (cell 44, `GROUPS`).
   - If labels count from the start of pairing, 15-25 min is 5 to 15 min after pairing ends. If they count from its end, the 11-20 min window is nearly the Methods' window.
   - The notebook makes 15-25 min the main window without giving a reason. It is the one that returns the printed paired test.
   - At 11-20 min on own baseline, all parts of the criterion hold: mean 9.48%, paired P = 0.47, group P = 0.034. On "after - 100" the group test gives P = 0.067.
   - The outcome therefore depends on window and normalisation and should be marked as resting on an assumption.

3. **[affects a conclusion]** The nimodipine control group for Figure 4e is ambiguous (cells 10, 13, 58).
   - Six cells are deposited, the printed df implies seven, and Figures 3a and 3d have eight and nine.
   - All were run, giving P = 0.054, 0.015 and 0.019. The deposited figure control is the best reading, but the dependence must be stated.
   - Cell 10 supports the notebook's finding that the printed df and P come from a comparison with seven constants of 100. For +2 s that gives P = 0.0094.

4. **[affects a conclusion]** The "data missing" evidence for Figure 5d is incomplete (cell 7).
   - Fig5 `Sheet2` (D8:Q33) and columns M to V of `Sheet1` are never printed or described.
   - The scan looks for a few words in text cells only. It would miss numeric blocks headed by currents such as 5 to 30, and "µA" was not a search term.

5. **[does not affect a conclusion]** The same scan underlies the Figure 2b, 4b and 4f blocks.
   - It does not check for embedded pictures or charts.
   - For 4f, the group counts and matching means make absence likely.

6. **[does not affect a conclusion]** The Figure 2b claims are marked blocked without saying that their qualitative half can be tested from the deposited ratios (cells 0 and 17).

7. **[does not affect a conclusion]** Column identities are asserted and headers are not printed (cell 3, `nl`; also `GROUPS`, `SUMMARY_3D`, `UNCAGING`).
   - For Figure 2c, ratios computed from the printed group means (1.26, 0.98, 0.81, 0.95) match the assigned columns (1.249, 0.996, 0.778, 0.952).
   - Most other groups match their printed mean, SEM and n.

8. **[does not affect a conclusion]** The main change measure is "after - 100", not each cell over its own baseline (`change`). The claims file's M1 says "relative to baseline". Both are shown, and only NAS is sensitive to the choice.

9. **[does not affect a conclusion]** Reading O2 b (mV) cannot be run. The notebook says so for O1 (cell 18) but not for the between-group tests.

10. **[does not affect a conclusion]** For +2 s uncaging, the within-cell variant tests against 100% (cell 58). Cell 15 shows per-cell basal values exist, so a paired test on own baseline was possible. The averaging window of the Figure 4 groups is not stated.

11. **[does not affect a conclusion]** Baselines have fewer values than 10 min at 0.05 Hz implies, 15 to 18 instead of 30 (cell 15). This is reported but unexplained.

**Checks that passed**
- The univariate part of `rm_anova` matches statsmodels on synthetic data. The multivariate part has a 5.5% false positive rate under the null and returns F = 18.36 from the rounded printed values.
- `between` matches a hand calculation, and `change`, `change_ratio` and `paired` behave as documented.
- The µM to nM conversion is correct.
- Results come from the per-cell ranges. The authors' pasted statistics are not used as results.
- There is no model fitting, so no train/test leakage, and the paper states no chance level.

**Claims file.** I found no misreading of the paper that changes a test. Its notes on conflicting printed statistics are right: t(12) = 2.16 gives a two-sided P of 0.052, not 0.009.

## C. What I could not check

- **Cell ranges and labels.** I did not open the workbooks, as instructed. Printing the header and label cells beside every range would settle B7.
- **Figure 5d.** A dump of fig5 `Sheet2` and `Sheet1` columns M to V would confirm or overturn the block.
- **Figures 2b, 4b and 4f.** A list of all text cells per sheet, plus any embedded images and charts, would confirm absence. The two large Figure 4 sheets matter most.
- **Window origin.** Printing time columns or text around each window label would help, especially the NAS "920-1500 sec" cell and the SKF note "20-30 minutes after".
- **Figure 4 windows.** Averages of the "Fig 4 ANOVA" per-cell values beside the `UNCAGING` values, with any time labels, would show which window was used.
- **Upstream measurements.** EPSP amplitudes in mV, calcium transients, EPSCs and voltammograms were not found, so amplitude extraction, the nonlinearity formula and the dopamine zeros (possibly a detection threshold) cannot be verified.
- **Protocol documents.** `docs/protocol.md`, `docs/archives/` and the attempt record are not in this directory. I worked from your instructions and the claims file. The count of 26 is from the claims file, and the tested/blocked split is from the notebook's status table, which I checked against its cells.
