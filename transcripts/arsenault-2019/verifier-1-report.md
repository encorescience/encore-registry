**A. Outcomes** (the claims file has 20 claims)

| Claim | Outcome | Reason |
|---|---|---|
| fig1-detection-response | partially_reproduced | n = 23,538 matches, and the response is significant under both readings that can be run. But z is 22.74 under reading (b) and 36.83 under (c) (cell 20), and both are outside 17.79 ± 1.78. Reading (a) cannot be run because the per-trial −1000–0 ms baseline is not in the data. |
| fig1-detection-no-reward-difference | reproduced | Kruskal-Wallis χ² = 5.141, p = 0.2731 (cell 22), which is the paper's value exactly. All group medians are 1.0108. |
| fig1b-reward-probability-effect | reproduced | χ² = 1211.41, p = 5.36e-261 (cell 24), the paper's value exactly. The means rise with probability, from 0.9767 to 1.0762. |
| fig1b-all-pairs-differ | reproduced | All 10 pairs have p < 0.01 under both readings (cell 26). The weakest pair is 0% vs 25%: p = 0.0061 on ranks and 0.0011 on raw values. |
| fig1-all-sessions | blocked (metadata_insufficient) | The MUA file has no session, trial or electrode column (cells 5 and 16). I confirmed the file list on the archive. |
| supptable1-prediction-error-sign | reproduced | Signs are down, down, up, up, up, and every corrected p is below 0.01; the largest is 0.0041 at 25% (cell 28). The response means equal Supp. Table 1 to four decimals. |
| exp1-color-task-no-difference | blocked (data_missing) | The archive listing has no color-task file (6 files, cell 15, which I re-checked). |
| fig2d-control-vf-no-change | blocked (data_missing) | No fMRI files in the archive. |
| fig2e-paired-vf-increase | blocked (data_missing) | Same as above. |
| suppfig2-pitv-interaction | blocked (data_missing) | Same as above. |
| fig3-searchlight-pitv-post | blocked (data_missing) | Same as above. |
| exp2-color-task-no-difference | blocked (data_missing) | No color-task file. |
| exp2-parathreshold-dprime-level | blocked (data_missing) | The d′ file holds only one coherence, so the "next lower coherence" condition cannot be tested. The part that can be computed fits: mean pre-association d′ is M1 3.43 and M2 3.42 pooled, and 3.22–3.62 per field (cell 30), all inside 2.7–4.4. That rests on the file's coherence being 12%/6%, which was never checked (problem 3). |
| fig4f-dprime-interaction | reproduced | Random intercepts model: F = 5.511, df = 698, p = 0.01917, REML AIC 3249.44 with `monkey:round` (3251.44 with `monkey/round`). Random slopes model: AIC 3257.83, F = 4.678, df = 14.10. The direction is right: d′ rose 0.911 more in the paired field (cell 32). |
| suppfig4a-sensitivity-index-all-rounds | reproduced | 6/6 rounds under reading (ii), bin-by-bin difference (cell 34). The Supp. Fig. 4 legend's "sem … across bins" supports reading (ii). Under reading (i), field means, it is 5/6: M1 rd3 goes from 1.160 to 1.100. |
| fig4g-c-criterion-interaction | reproduced | Under the single grouping factor `monkey:round:coh` with full slopes: F = 16.688, df = 47.39, p = 1.69e-4, AIC 11862.86. Its intercepts model gives F = 22.954, df = 3462.8, AIC 11911.05. All six figures equal the paper's. The claims file's own readings, nested and crossed, give p = 0.11–0.31 (cell 36); see problem 1. |
| suppfig4b-bias-index-all-rounds | reproduced | 6/6 rounds decrease under both readings (cell 38). |
| fig5a-exp3-control-vf-no-change | blocked (data_missing) | No fMRI files. |
| fig5b-exp3-paired-vf-increase | blocked (data_missing) | No fMRI files. |
| no-frontoparietal-or-valence-changes | blocked (data_missing) | No fMRI files. |

No claim involves a chance level.

**B. Problems**

1. [affects a conclusion] Cell 36, fig4g. The reproduction depends on a random-effects structure that is not among the claims file's readings: one grouping factor, monkey×round×coherence (30 levels). The notebook states it as an added reading. Under readings (a) nested and (b) crossed, the slopes model is not significant (F = 2.9–4.4, p = 0.11–0.31), so the claim would not reproduce. I accept the added reading because it matches all six reported numbers for both models, which pins down what the paper fit. For fig4f too, the exact AIC (3249.44) comes from `monkey:round`, not from the claims file's `monkey/round`. Claims-file gap to report: its readings for both models leave out the structure the paper apparently used.
2. [does not affect a conclusion] `Lmm.fit` and cell 36. The nested and crossed slope fits look unreliable. They are singular, the Hessian has a negative minimum eigenvalue (crossed full −4.77, nested interaction −0.97), Satterthwaite df are about 1.1–1.3, and the 30-parameter fits get only L-BFGS-B with no polish and no check across starts. Their p-values should not be read as solid evidence against the claim.
3. [affects a conclusion: the partial values of exp2-parathreshold] `PARATHRESHOLD` and cells 10/18. The coherence of the d′ file (12% for M1, 6% for M2) is assumed and never checked. Cell 18 shows a mismatch it does not follow up:
   - M1's d′ has 18 empty bins, yet M1's c at 12% is complete (360/360).
   - M2's d′ is complete, yet M2's c at 6% has bins missing.

   d′ and c from the same hit and false-alarm rates should be missing in the same bins. fig4f is unaffected, because 702 bins − 4 fixed effects = 698 df ties the file to the paper's own analysis.
4. [affects a conclusion: reproduced vs partial for suppfig4a] Cell 34. The two readings give different outcomes (6/6 vs 5/6). The notebook reports both but does not argue from the legend which one the paper used.
5. [does not affect a conclusion] `load_mua`. Pairing trials across windows by row order is an assumption. The notebook's evidence is weak (same-row r = 0.483 against 0.41 for neighbouring rows). Stronger support it does not mention: the per-probability signed-rank p-values in cell 28, uncorrected, match Supp. Table 1 at 50%, 75% and 100% (4.0e-44 vs 4.67e-44; 1.01e-119 vs 1.12e-119; 4.5e-176 vs 4.18e-176). That match also suggests the paper's printed p-values are not ×5 Bonferroni-corrected. Under ×5 correction the notebook's values are about 5 times the paper's.
6. [does not affect a conclusion] Cell 23. Reading (b), non-normalized MUA, cannot be run. The argument that ranks don't change rests on the step sizes in cell 9. The exact χ² match makes this moot.
7. [does not affect a conclusion] Cell 3. The notebook never reads or summarizes `DataDescriptor.pdf`. That file might state the d′ coherence, the row order, or session boundaries, which bear on problem 3 and on fig1-all-sessions.

Helper checks on synthetic data: `signrank` agrees with scipy's `wilcoxon` (no continuity correction, ties present). `tukey_kramer_on_ranks` keeps the family-wise error near nominal under the null (0.06 at α = 0.05, 400 simulations).

**C. What I could not check**

- **DataDescriptor.pdf:** I did not read it (no dataset download). If it says what the d′ file's coherence is, or where sessions begin, that could unblock part of fig1-all-sessions and settle problem 3. A notebook cell printing its text would let me check this.
- **d′ coherence:** Cross-checking the d′ file against the c file at 12%/6% would confirm or refute the assumption. One such check: bins with d′ = 7.438 should have c = 0 in the same bin, and missing bins should coincide.
- **Convergence of the nested and crossed fits (fig4g):** Not shown. Deviance from several starting values, or an lme4 fit of the same formulas, would settle it.
- **Kenward-Roger df (fig4f, fig4g):** Not computed in the notebook.
- **Other EBRAINS records:** The KG search API returned 404 for this dataset, so I checked only the data-proxy file list. I could not see whether the fMRI or color-task data sit in another EBRAINS record. The paper says Supp. Tables 2 and 3 are in the publisher's Source Data file, which is outside this dataset.
