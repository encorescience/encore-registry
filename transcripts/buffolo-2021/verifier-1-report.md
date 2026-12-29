Checked against the claims file and the paper text. The dataset was not downloaded and the notebook was not re-run. `docs/protocol.md` is not among my materials, so its rules are applied only as the task and the claims file restate them.

## A. Outcomes

The claims file has 42 claims. The notebook tests 4 and lists 38 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig1e-neuron-rest-protein-up | not_reproduced | Cell 16: Stim is higher (1.267 vs 1.000, n = 6 and 6), but Student t gives p = 0.0541 (95% CI -0.006 to 0.539). Mann-Whitney gives 0.132 exact, 0.109 and 0.128 by normal approximation. Both forms of the KS test call both groups normal, so the t test applies, and every reading of the criterion misses p < 0.05. |
| fig1h-neuron-nuclear-bcatenin-up | reproduced | Cell 18: 1.551 vs 1.000, Student t p = 0.0004, exact Mann-Whitney p = 0.0002. It holds within each normalisation block (p = 0.015 and 0.003). This depends on treating 26 and 30 values as independent points (B1). |
| fig6b-control-excitatory-density-down | not_reproduced | Cell 21: the mean is lower with IL-1β (0.518 vs 1.203), but the ANOVA comparison gives uncorrected p = 0.157, and 0.94, 0.47 and 0.31 under the three families. All listed variants and Dunn's test (uncorrected p = 0.064) also miss 0.05. |
| fig6b-rest-ko-occludes-excitatory-density | reproduced, by the letter of the criterion | Cell 22: p = 0.143 uncorrected, and 0.86, 0.43 and 0.29 corrected. The evidence for occlusion is weak: the claim depends on fig6b-control, which fails. The differences are similar (-0.50 in Cre, -0.69 in ΔCre), and the interaction p is 0.754. |
| fig3a, fig3b (IL-1β selective) | blocked: data_missing | Only control and IL-1β 24 h are deposited. IL-1β is raised (cell 24: p = 0.0002 for mRNA, 0.0035 for protein), but selectivity needs the other cytokines and the mix. |
| fig3c-il1b-rest-mrna-fast | blocked: data_missing | The criterion is decided at 20 min, which is absent. |
| fig3d-il1b-rest-protein-24h | blocked: data_missing | The 24 h half points the paper's way (p = 0.0035, two-group t test). The 20 min group and the ANOVA are missing. |
| fig6bd-rest-ko-synapse-density-up | blocked: data_missing | The inhibitory counts are absent. The excitatory half can be tested (B4). |
| The other 33 claims | blocked: data_missing | No sheet matches them. |

**Archive check.** The Zenodo API shows one version and one file (15,225 bytes, matching MD5), and the description lists no other data. A title search found no companion record. The sheet headings in cell 3 support the notebook's list of missing panels. Only the five partly covered claims (fig3a, 3b, 3c, 3d and 6bd) can be tested in part.

## B. Problems

1. **[affects a conclusion] Cells 17 and 18, unit of analysis for fig1h.**
   - The claims file reads four plotted points per group, but the record has 26 and 30 values, probably cells or fields. The legend's unit is "at least n = 3 independent experiments".
   - The notebook states the assumption but not that it risks pseudoreplication. With the two block means as units, p = 0.190, although n = 2 per group has almost no power.
   - "Reproduced" holds for the deposited values, not for independent experiments.

2. **[affects a conclusion] Cells 19 and 22, the occlusion claim.** "Reproduced" comes from a non-significant result while the effect it should abolish is also non-significant. Any conclusion should state the failed dependency and the interaction p of 0.754.

3. **[does not affect a conclusion] Cells 19 to 21, the normality rule.**
   - The paper's Methods prescribe Kruskal-Wallis/Dunn for non-normal data. Lilliefors rejects normality in three of the four groups (p = 0.001 each).
   - The notebook calls the ANOVA "the paper's test" and lists Dunn among variants that do not decide, without mentioning the rule. Plain KS is not shown here, unlike in cells 16 and 18.
   - The Figure 6 legend and the criterion do name ANOVA, and Dunn's corrected p is at least 0.129 for both claims.

4. **[does not affect a conclusion] Cells 23 to 25, fig6bd.**
   - The notebook does not say what its excitatory result implies. Under the criterion's test, p is 0.257, 0.129 and 0.086 for the three families, so full reproduction is already ruled out and the best possible outcome is partial.
   - This is sensitive to the model. My block-adjusted ANOVA, rebuilt from the rounded means in cell 21, gives uncorrected p of about 0.006, or about 0.03 after multiplying by 6.

5. **[does not affect a conclusion] `two_way(block=True)` is never called.** From the printed summaries, an additive block term gives uncorrected p of about 0.29 for IL-1β in ΔCre and 0.07 in Cre. Neither tested outcome changes.

6. **[does not affect a conclusion] Cells 11 and 12, missing ΔCre vehicle values.**
   - The inference that four low counts (1, 0, 0, 0) were used for normalisation and then left out is well supported: all 96 nonzero values fit exactly one block, and the refilled mean is 1.0.
   - It remains an inference. Restoring the values weakens the ΔCre effect (uncorrected p = 0.291).
   - `STEPS` and the β-catenin divisors were found from the data. This is disclosed for `STEPS` in the module docstring, and they feed only variants.

7. **[does not affect a conclusion] Cell 24, control variance.** The t tests use controls that are all 1 (protein) or mostly one repeated value (mRNA), which understates the variance. Cell 14 says so, but cell 24 does not repeat it. The one-sample tests give p = 0.006 and 0.048, so the protein result is marginal.

8. **[does not affect a conclusion] Cell 4, column mapping.** The mapping rests on headings only. The IL-1β protein columns are headed "Unstimulated/Stimulated", not vehicle/IL-1β, and cell 4 does not mention this. It touches blocked claims only.

9. **[does not affect a conclusion] Cells 0 and 5.** The claim status table and the `have` dictionary are typed by hand, not derived from the data. I checked them against the claims file and the printed headings and found no error.

10. **[does not affect a conclusion] Claims file, Figure 6b.**
    - The criterion says the legend leaves open whether a point is one count or a mean. The panel b legend says "the mean number of excitatory boutons", which leans towards a mean.
    - The Figure 5 and 6 criteria also omit the Kruskal-Wallis/Dunn rule.
    - All quotes in the claims file match the paper text.

**Checks that passed**
- `exact_mann_whitney`, `compare`, `dunn` and the type III ANOVA match independent calculations on synthetic data, including ties.
- The headline p-values recompute from the printed statistics.
- Nothing is simulated, no train/test split or chance level applies, and I found no hard-coded result.

## C. What I could not check

- **Raw cell values and blank positions**, because the dataset was not to be downloaded. A printout of each sheet with row numbers would allow it.
- **Match to the published panels.** Significance marks, bar heights and point counts are only in the figures, and the main figures are not in `paper/`. A table of deposited n and means beside those read from Figures 1e, 1h and 6b would show whether these are the plotted data.
- **Coverslip, dendrite, cell or preparation for any value.** The record does not name them, so reading (ii) for Figure 6b cannot be run and the effective n for Figure 1h is unknown.
- **Block assignment of zeros in `add_blocks`**, including its special case for row 4. A printout of row, value, block and count for all 102 VGLUT values would allow it.
- **Robustness of the excitatory half of fig6bd.** Dunn's test for Cre Veh vs ΔCre Veh and the output of `two_way(block=True)` would settle it.
