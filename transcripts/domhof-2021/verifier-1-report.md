**A. Outcomes**

The claims file has 29 claims. The notebooks test 14 and treat 15 as blocked.

| Claim | Outcome | Reason |
|---|---|---|
| table1-parcel-counts | reproduced | In both datasets all 19 parcel counts match Table 1. There are 200 subjects with the same folder names, and every BOLD file is 4 × (1200 × N) (bold_check cell 10). The recomputed session FC equals the deposited FC to 5e-9. No HCP identifiers are deposited, so matching to SubjectIDList.txt is not required by the criterion. |
| gamma-better-than-gaussian | reproduced | Mean KS, gamma against normal: SC 0.0640 vs 0.0702, PL 0.0453 vs 0.0613, FC 0.0284 vs 0.0700 (cell 14). This is fragile (problem 2). |
| fig2a-sc-degree-shape-range | reproduced | Atlas 16 = 1.065 (target 1.1 ± 0.11) and is the lowest; atlas 6 = 8.070 (target 8.1 ± 0.81) and is the highest (cell 16). |
| fig2-sc-pl-shape-scale-opposing | reproduced | Pearson r is −0.717 (SC) and −0.913 (PL); Spearman agrees (cell 18). |
| fig2cd-sc-modularity-clustering-granularity | reproduced | Correlation with N: SC modularity +0.878, SC clustering −0.695 (cell 20). |
| fig2gh-pl-efficiency-pathlength-opposing | reproduced | PL efficiency vs path length r = −0.989. None of the six measures reaches the bound of \|r\| > 0.732 against 1/N; the largest is 0.602 (cell 22). |
| fig3-fc-granularity | reproduced | Correlation with 1/N: FC degree scale −0.780, modularity −0.839, clustering +0.908, all past the bound, with modularity and clustering in opposite directions. FC path length (−0.565) does not pass (cell 24). |
| fig3a-fc-shape-atlases-5-11 | reproduced | Atlases 5 (11.60) and 11 (10.45) have the two largest median FC degree shapes (cell 26). |
| fig4-granularity-inverse-better | not_reproduced | R² against N is higher than R² against 1/N for 7 of 14 measures (cell 28). Reproduced needs 0 and partial allows at most 3. Some margins are large, e.g. FC degree scale 0.704 vs 0.609. |
| fig4-granularity-residuals | not_reproduced | The FC modularity ratio is 0.544, above the 0.5 threshold. The other three are below it (0.272, 0.358, 0.419), and 8 of the other 10 measures are above 0.7 (cell 30). The result is borderline and rests on the threshold the claims file fixed (problems 1 and 6). |
| fig5-subject-correlations-across-parcellations | reproduced | The lowest high-group median, 0.816 (rho SC,FC), is above the highest low-group median, 0.785 (FC degree scale) (cell 32). |
| fig5ef-craddock38-lower | reproduced | Atlas 5 has the lowest mean correlation for 3 of 4 metrics: FC degree scale, modularity and clustering (cell 34). |
| fig7a-granularity-correlations | reproduced | All 6 of 6 named correlations pass \|r\| > 0.7319 (136 tests, 17 df). The narrowest is rho SC,FC at 0.757 (cell 36). |
| fig7d-pc1-variance | reproduced | PC1 explains 47.98% and PC2 35.64% (cell 38). |
| fig6a, fig6c, fig4op, fig6b, fig7a-metric-gof-correlations, fig7c, fig7e, figs7, fig7b, figs8, figs9a, fig8a, fig8d, fig9, fig10 (15 claims) | blocked (too_large) | No simulated FC or goodness-of-fit is deposited (my own query of the archive API agrees; see section C). Rerunning 19 × 200 × 3072-point grid searches per model is out of reach, even if cell 40's estimate is several times too high. For fig7b, the part that does not depend on the PC sign can be checked and holds (problem 5). |

**B. Problems**

1. **[affects a conclusion]** `connectomes.modularity` returns Q* evaluated on the aggregated matrix `Ac = HᵀAH`, not on the original matrix. For signed FC, aggregation nets positive against negative weights within and between communities. Each Louvain level then also recomputes ν⁺, ν⁻ and the negative weight from those netted weights.
   - On synthetic signed matrices the returned Q* is 0.469, 0.547 and 0.504, while `signed_modularity(F, labels)` on the original matrix gives 0.457, 0.542 and 0.484 (checked against a brute-force Rubinov–Sporns formula).
   - SC is unaffected because it has no negative weights; on positive graphs it matched NetworkX exactly.
   - The docstring says this is what the code's `modified_louvain` does, which I cannot verify. If the code evaluates Q* on the original FC, every FC-modularity number differs. That matters most for the borderline fig4-granularity-residuals ratio (0.544 against 0.5), and also enters fig3, fig4, fig5, fig7a and fig7d.
   - The near-exact match of fig7d (47.98 / 35.64) suggests the group medians are close to the paper's.
2. **[does not affect a conclusion]** gamma-better-than-gaussian (cell 14) holds only on the pooled reading. Per subject, gamma beats the normal for only 2.2% of FC fits and 54.8% of SC fits. Pooled, gamma wins in just 10 of 19 parcellations for SC degree. The pooled reading follows the Supplementary Data Sheet, so the outcome stands, but it is method-sensitive. FC was pooled over the four sessions only; a concatenated-FC reading was not run.
3. **[does not affect a conclusion]** In `path_measures`, closeness is 1 / mean over reachable nodes, and isolated nodes are dropped (the "Mean of empty slice" warnings show such nodes in 17 of 19 atlases). NetworkX `closeness_centrality` would scale these values by (n_r − 1)/(n − 1) and give isolated nodes 0; on a 10-node synthetic graph the difference was about 12%. The claims file implies a manual 1/mean, and the notebook never reports how many subjects have isolated nodes.
4. **[does not affect a conclusion]** The cost estimate in cell 40 multiplies by 4 sessions for both models. At least the neural mass simulation does not depend on the session FC, so the estimate is up to 4 times too high. It also times a numpy loop rather than the C++ code. The too_large outcome still stands.
5. **[does not affect a conclusion]** fig7b is marked blocked, but cell 38 already settles the part that does not depend on sign. The PC2 loadings of SC degree shape (+0.357), PL closeness shape (+0.351) and FC degree shape (+0.329) share a sign, and PL efficiency (−0.315) has the opposite one. Only the sign convention, which needs goodness-of-fit, is untestable, and the notebook does not say so.
6. **[does not affect a conclusion]** In fig4-granularity-residuals the ratio is exactly √(1 − R²) on 1/N, so it duplicates the fig4 R² values. The 0.5 cut-off is the claims file's own. The paper's text ("lower scale than the raw data") holds for all four segregation measures, whose ratios are all below 1. This is not a misreading by the claims file, but the outcome rests on a threshold the paper does not give.
7. **[does not affect a conclusion]** `bold_check` cell 11 builds its null FC without z-scoring. This does not change a Pearson correlation.

I found no leakage, unit or data-provenance errors: every number comes from the loaded zips. My checks of `bonferroni_r` (p exactly 0.05 at the bound), `clustering` and the shortest paths against NetworkX, `pca` and `r2_line` all agree with the claims file.

**C. What I could not check**

- **The paper's code (commit 92db808).**
  - Whether `modified_louvain` evaluates Q* on the compressed or the original matrix. Adding FC modularity recomputed with `signed_modularity(FC, final_labels)`, and the fig3, fig4, fig7a and fig7d outputs under it, would settle problem 1.
  - Whether FC clustering is taken on the arctanh-positive matrix.
  - How closeness handles disconnected nodes. A count of subjects with isolated PL nodes per atlas, and the medians under NetworkX closeness, would settle problem 3.
- **Paper values shown only in figures.** I could not compare the R² values of Figure 4 or the Data Sheet KS values (no PDF tools here, and the legends carry no numbers).
- **Contents of the BOLD zips.** My API listing confirms both datasets hold only per-parcellation zips plus PDFs. The notebook, however, enumerated only the `.tsv` entries inside the BOLD zips. Printing the set of top-level folders and file types of each BOLD zip would confirm that no simulated output sits inside them. I did not read the zip indices because that would mean downloading part of the dataset.
- **Demographics and identities.** The demographic summary (96 male, 28.5 ± 3.5 years) and the HCP subject identities cannot be checked, because no identifiers are deposited.
