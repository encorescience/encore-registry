**Verifier report, round 1: Arbabi et al. 2023 (doi:10.1016/j.isci.2023.107329)**

There are 30 claims in `arbabi-2023.yaml`. The attempt record was not among my materials, so I took each outcome the notebooks give from their header tables and cell outputs.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1-microglial-markers-in-neurons | blocked (data_missing) | Not run in any notebook. The archive check found only `*_icephys.nwb` files in 000020 (4,435), 000023 (318) and 000209 (291), and no transcriptomes. |
| fig1-umap-clustering-by-contamination | blocked (data_missing) | Same reason. |
| fig1eh-mean-contamination-scores | reproduced | scores_scala [4]: means are 0.346, 0.192, 0.145 and 0.138; SDs are 0.251, 0.220, 0.141 and 0.141. All are within tolerance and the human mean is the highest. |
| fig2a-donor-differences-human | reproduced | berg [11]: 29 donors, p = 4.3e-06. |
| fig2b-histology-iba1-gfap | reproduced | berg [13]: the high group has the higher median for both markers (+0.084, +0.089). p = 0.0666 and 0.101, against the paper's 0.067 and 0.10. |
| fig2c-break-in-time | reproduced | berg [15]: R = -0.318 (within 0.033 of -0.33), p = 3.7e-7. |
| figs2b-seal-resistance | reproduced | berg [17]: R = -0.143 (within 0.015 of -0.15), p = 0.019. |
| fig2d-gouwens-subclass | reproduced | gouwens [12]: p = 1e-8, and all 6 of 6 pairs are ordered as the claim says. |
| fig2e-gouwens-ttype | reproduced | gouwens [14]: one test across 41 t-types, p = 2.2e-8. |
| figs3-gouwens-layer | reproduced | gouwens [16]: p = 4.6e-7. |
| figs5c-scala-ttype | reproduced | scores_scala [6]: glutamatergic p = 1.8e-12; GABAergic p = 0.097. |
| figs5d-gouwens-scala-matched-types | reproduced | scores_scala [8]: median per t-type gives R = 0.393 (within 0.038). Pvalb Vipr2 is highest in both datasets. The mean variant gives R = 0.22. |
| figs5a-scala-depth | reproduced | scores_scala [10]: R = -0.148 and -0.271, both p < 0.05. |
| fig2f-human-variance-partition | partially_reproduced | berg [19]. Under the criterion's main cell set (t-types of 20 or more cells, which is in the Methods), donor is 18.02, seal 1.41, medical condition 1.66→1.01 and total 30.6, all outside tolerance; donor is largest and break-in time second. Every value matches the paper exactly (20.28, 9.25, 2.36/2.40, 2.16, 1.66, total 34.8) only in the variant "all t-types, cells with F-a features". |
| fig2f-gouwens-variance-partition | reproduced | gouwens [18]: animal 2.88, t-type 2.12, total 5.32. The other terms are each under 1%. This holds under R-a and R-b and in both cell sets. |
| figs5e-scala-variance-partition | reproduced | scores_scala [12]: all four values are within tolerance under both readings, and the other terms are each under 2%. |
| fig3a-patchseq-contamination-signature | blocked (data_missing) | Transcriptomes are not in any of the dandisets (archive checked). |
| fig3a-general-and-distinct-signatures | blocked (data_missing) | Same reason. |
| fig3c-human-enrichment | blocked (data_missing) | Same reason. |
| figs6c-mouse-enrichment-similar | blocked (data_missing) | Same reason. |
| fig4c-human-example-cells | reproduced | berg [21]: all eight values are within tolerance and all four signs match, under both F-a and F-b. |
| fig4ab-human-frem3-correlations | reproduced | berg [23], F-a with log10 input resistance: R = -0.223 (p = 0.009) and 0.176 (p = 0.041). The other three combinations fail. |
| fig4a-human-variance-explained | reproduced | berg [25], F-a with log10 input resistance: score 4.99%, depth 5.08%. The other three combinations fail. |
| fig4def-mouse-pvalb-sema3e | reproduced | gouwens [20], F-a with the code's filters: R = -0.209/-0.206 and 0.178, both p < 0.05. In the example pair, the high-score cell stops at 2 and 4 spikes (last spike at 0.07 and 0.12 s); the low-score cell fires 43 and 64. Under F-b the resting-potential p is 0.067, so F-b fails. |
| fig4g-human-mixed-models | reproduced | berg [27]: betas -0.695, 0.586 and 0.687, all p < 0.05, under F-a and F-b. These agree with the code's own `aibs_ephys_assocs.csv`. |
| fig4g-gouwens-mixed-models | blocked (too_large), contested | No outputs. The data are present and readable (problem 1). |
| fig4g-gouwens-fi-slope-trend | blocked (too_large), contested | Same as above. |
| figs7-scala-mixed-models | reproduced | scores_scala [14]: -0.618, -0.407 and 0.997, all p < 0.05, under ML and REML. |
| link-berg-dandi | partially_reproduced | berg [3, 9]: 0 of 278 cells are in 000209 and 278 of 278 are in 000023. Each subject holds one donor, and 93.5% of cells have every feature equal. The criterion's fallback rule then gives "partially reproduced". |
| link-gouwens-dandi | reproduced | gouwens [8]: 4,435 of 4,435 cells match a file and each subject holds one animal. All features are equal for 98.3% of the 176 cells extracted, and seal resistance is equal for 4,413 of 4,413. |

### B. Problems

1. **[affects a conclusion]** gouwens header, fig4g-gouwens-mixed-models and fig4g-gouwens-fi-slope-trend. The "too large" block rests on a 60-minute notebook limit. But the notebook says the full extraction already ran in a preparatory run (76 min with 4 processes), and F-a alone is estimated at 49 min. The archive holds all 4,435 files, and the notebook shows them readable (seal for 4,431 files; full features for 176). Both claims could be tested under F-a in a separate notebook or with more workers.
2. **[affects a conclusion]** berg [19], fig2f-human-variance-partition. The outcome depends on which cell set is used.
   - The set labelled "all t-types (code)" keeps 8 cells for which, per the notebook's own comment in [15], the paper's table has no seal or date. The set labelled "variant" is the one the code's data flow would produce, and it matches the paper exactly.
   - The evidence for those 8 cells is indirect: [9] shows the recording date equal for 270 of 278 cells and 8 seal mismatches. The notebook never prints that these are the cells whose F-a extraction failed.
   - The Methods do state the filter of 20 or more cells for Berg, so the claims file's main set is a fair reading. The paper's own numbers, however, come from the unfiltered set. This is a Methods/code inconsistency, not a misreading.
3. **[does not affect a conclusion]** `variance_partition`, reading R-a. For a continuous term (seal, age, break-in time), a "random intercept on its values" gives almost every cell its own level, so the term's variance cannot be told apart from the residual. R-a therefore collapses to R-b, and the outputs are identical except for depth and t-type. For continuous terms R-a is not a distinct reading.
4. **[does not affect a conclusion]** `mouse_cells` maps age "9 wks" to P90 and "6 wks" to P60; the correct values are 63 and 42 days. The code may have done the same, but I could not check. Age explains 0.03% in the model.
5. **[does not affect a conclusion]** berg [21]. The paper's per-cell scores for the two example cells are 0.812 and 0.072, while the text says 1.00 and 0.06. Donor, t-type, depths and features all match, so these are the right cells. The notebook does not note the mismatch, and the criterion does not test the scores.
6. **[does not affect a conclusion]** fig4ab, fig4a-human-variance-explained and fig4def pass under one combination out of 4 to 8 (two feature readings, raw or log10 input resistance, filters). The criterion allows this, and F-a with log10 is the code's choice. But all three fail under F-b, so the results are fragile.
7. **[does not affect a conclusion]** gouwens [18]. The access-resistance variant that the criterion asks for is not shown. The seal-resistance reading passes on its own.
8. **[does not affect a conclusion]** `fit_lmm` and `coef` give Wald z p-values in place of Satterthwaite t; the notebook states this. The closest case is the Scala GABAergic input resistance, p = 0.0484, against the code's 0.0494; both are below 0.05.
   - I tested `fit_lmm` on synthetic data with two crossed random intercepts (n = 1,500). It matched statsmodels' ML fit: betas 0.507/-0.281, variance components 0.398/0.163, and log-likelihood -2275.08 in both.
   - `r2_nakagawa` matched the formula computed by hand, and `break_in_hours` gave the expected hours (0, 2.5, 0, NaN).
9. **[does not affect a conclusion]** link-berg-dandi. 000209 holds 18 files from donors shared with 000023, dated 2018 (from the archive's asset metadata). The notebook did not check whether these are re-exports of the paper's cells under new session ids. The criterion matches by session id, so the outcome stands.
10. **[does not affect a conclusion]** Transcriptome claims. The archive check confirms they are not in DANDI. However, the notebooks did test other `elsewhere` claims from external repositories, and the Allen counts are public, so blocking these six is a scope choice. The recorded reason is in the attempt record, which I could not see.

### C. What I could not check

- **The paper's code repository** was not available to me. So I could not check the age mapping, the claim that the Scala code passes `REML = FALSE` to `tidy()`, the definition of Scala trough as threshold plus AHP, or the Gouwens t-type splitting.
- **The 8 cells in fig2f-human.** It would help to add an output listing, for the scored cells, `error_fa != ""` alongside the paper table's NaN `qc_recording_date` and `qc_seal_gohm`. That would confirm the variant set is the paper's set.
- **The Gouwens block.** The timing log of the preparatory run would show whether F-a alone over all 4,193 cells fits the limit.
- **Possible duplicates in 000209.** The asset metadata of 000023 has no session start dates. Session start times or cell specimen ids for the 18 shared-donor files of 000209 against 000023 would rule duplicates in or out.
- **The fig4c scores.** Printing the other score columns of `human_qcMetrics.csv` for the two example cells would explain 1.00/0.06 against 0.81/0.07.
