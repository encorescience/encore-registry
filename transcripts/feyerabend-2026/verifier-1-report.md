**Round 1 verification: DANDI:001776, Feyerabend, Pommer et al. (2026)**

The claims file has 39 claims. My outcomes are 18 reproduced, 9 partially reproduced, 8 not reproduced and 4 blocked. Where a criterion does not define "partial", I used it when a separable part of the claim holds, and I say so.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| etype-labels | reproduced | Matching on feature values links 464 of 464 paper cells (median 17 of 18 features equal, 3 for the next best). Amplifier (464/464), dendritic type (104/104) and age (70/70) agree independently. The group counts equal the paper's, but only because its labels are copied. The criterion's own fallback, reclassification, gives only partial: FSI 18 and 11 against 22 and 16 (cell 32). |
| cohort-qc | reproduced | 483 cells, 269 LPFC, 211 V1 (214 with three "NA" cells) and 51 animals, all within tolerance. The archive API also gives 483 files and 51 subjects. The 535 recorded neurons cannot be tested. |
| cohort-subjects | reproduced | 33 male, 18 female; ages 5.08, 1.52 and 18.06 match. I confirmed the sex counts through the API. |
| fig2b-aspiny-two-clusters | reproduced | At 15 neighbours, 75% of spiny cells lie near mouse EXC (57.5 to 75% over seeds). Aspiny cells split 50/50 between FSI and NFSI. |
| fig3b-marmoset-umap-better | not_reproduced | Both medians are within tolerance, but the direction is reversed: UMAP 84.3%, raw 88.6%, p = 2.3e-43. This holds for all seeds and forest variants. |
| fig3b-mouse-features-better | reproduced | UMAP 89.4%, raw 96.0%, p = 2.3e-83. |
| sfig4c-human-accuracy | not_reproduced | Medians 75.0% and 80.9% are within tolerance and below marmoset, but the required absence of a difference fails (p = 3.7e-81). |
| fig3d-ppv | partially_reproduced | The three PPVs are within tolerance (99.4, 93.8, 67.4). The EXC share of predicted NFSI is 24.5%, above the limit of 24.09%. "Partial" is my reading. |
| fig3e-dendritic-type-by-prediction | partially_reproduced | With the dataset's dendritic types, as the criterion asks, FSI and EXC hold but NFSI fails (7 of 18 or 10 of 22 spiny). All values fit only when the paper's own types fill the gaps (14 of 74, layers I to III). |
| layer-selection-450 | reproduced | 465 or 446 cells when cells without a layer are counted in. This is weak evidence, since 353 of 483 cells have no usable layer. |
| table1-feature-counts | not_reproduced | Under every reading in the claims file, FSI has at most 6 significant features (paper 8), so it is off by more than one. EXC 8 and NFSI 5 match. FSI reaches 7 only with the unlisted `burst_mean`, which would make it partial. |
| table1-exc-rin-rheobase | partially_reproduced | Rin medians (209.3, 471.7) and both tests hold. V1 rheobase is 30 pA, outside 25 ± 2.5. |
| table1-fsi-rin-rheobase | partially_reproduced | Rheobase direction holds (corrected p = 0.035), but the V1 median is 145 against 175 pA. The Rin medians fit, but corrected p = 0.060. |
| table1-nfsi-rin | reproduced | RinHD 489.8 and 612.3, corrected p = 0.0044. |
| fig4c-exc-ap-width | reproduced | 0.92 and 0.80 ms, corrected p = 1.2e-5. |
| fig4f-fsi-ap-width | reproduced | 0.34 and 0.26 ms, corrected p = 5.5e-4. |
| fig4f-nfsi-ap-width-no-difference | reproduced | Corrected p = 0.095. It is fragile: leaving out one animal gives uncorrected p down to 0.031. |
| fig4b-exc-length-rin | reproduced | RinHD tau -0.653, p = 1.7e-5, with n = 20 rather than 23. |
| fig4e-exc-surface-correlations | partially_reproduced | Both taus are within tolerance (0.557, 0.516), but capacitance p = 0.0011 misses p < 0.001. No reading meets everything. |
| fig4d-ap-width-mixed-model | reproduced | One reading meets every condition: RinSS, natural log, 9 levels (0.110, -0.336, -0.105, adjusted R² 0.327). |
| fig4h-fsi-rin-ap-width | reproduced | Tau 0.436 and 0.445, p ≤ 2.1e-4, n = 38. |
| fig4g-nfsi-rin-ap-width-no-correlation | reproduced | p = 0.58 (RinHD) and 0.24 (RinSS). |
| table1-sag-ratio-v1-higher | reproduced | Corrected p 1.2e-7, 0.0072 and 0.030, V1 higher in all three. |
| fig5a-burst-index | not_reproduced | With the Methods index, FSI corrected p = 0.17 and the V1 FSI median is outside tolerance. The criterion's "partial" needs the FSI test to hold. It would be partial only with `burst_mean`. |
| fig5a-burst-order | partially_reproduced | The order holds in both areas, but V1 NFSI is 0.508, above the limit of 0.503. Only `burst_mean` meets everything. |
| fig5b-adaptation | reproduced | This holds only under added reading (d), 1 minus (a): medians 0.775, 0.68, 0.46, 0.585; corrected p 0.008 and 0.011; NFSI 0.42. Listed readings (a) to (c) all fail. I accept (d) because it equals the paper's per-cell value in 79% of cells. |
| fig5d-burst-adaptation-correlation | partially_reproduced | Methods burst with AdaIdx gives the EXC pattern (V1 rho 0.612, LPFC p = 0.078). LPFC FSI is significant (p = 4.3e-4), where the paper finds no significance. |
| fig5c-lpfc-fsi-rheobase-bursts | not_reproduced | Reading (a) gives 6 LPFC and 0 V1 cells; (b) gives 13 and 2. Neither gives 3. |
| fsi-burst-latency-ahp | not_reproduced | The Methods index gives rho 0.337 for latency and 0.314 for the fast trough, both outside tolerance. No reading fits both. |
| fig5f-rheobase-model-fit | reproduced | Adjusted R² 0.729 and 0.739, p < 0.001. |
| fig5f-residual-burst-correlation | partially_reproduced | For all classified cells both rhos fit (-0.420, 0.329), but FSI p = 0.011 misses p < 0.008. |
| table1-other-area-differences | partially_reproduced | 6 of 7 comparisons hold. The LPFC EXC fI-slope is 0.048, outside 0.06 ± 0.006. |
| fig6b-exc-dendrite-length | not_reproduced | Three of four medians are outside tolerance and corrected p = 0.052. The direction agrees and uncorrected p is 0.029 and 0.023. Only 20 of 31 reconstructions are deposited (5 of 11 in V1), so this is weak evidence against the paper. |
| fig6b-exc-dendrite-endings | not_reproduced | Basal medians fit, apical ones (27, 17) do not, and corrected p = 0.052. The same missing files apply. |
| fig6b-exc-soma-depth | blocked (data_missing) | The histology columns shown are DendriticType, PyrID and SomaLayerLoc, with no depth. |
| fig6c-soma-depth-basal-length | blocked (data_missing) | Same missing depth. |
| fig6f-fsi-axon | blocked (data_missing) | One LPFC and two V1 FSI reconstructions; the smallest possible exact p is 0.667. |
| fig6e-fsi-dendrite-no-difference | blocked (data_missing) | Same three cells. A non-significant test could not support absence. |

**Archive check for the blocked claims.** Both the published version and the draft hold 483 assets. In the published version all are NWB files, with no separate morphology or histology file. The asset metadata I viewed names no depth field. I did not open the files, so what is inside them rests on the notebook. Only descriptive values for three FSI could be given. The Source Data depths in cell 92 (tau 0.020 for basal length, n = 18) are rightly not used to judge.

**Chance level.** The paper states none for any selection.

## B. Problems

1. **[affects a conclusion]** `cell_features`, cells 52 to 58, 74, 78, 82: `burst_mean` was found by comparing with the paper's Source Data, and it contradicts the Methods' hero-sweep definition. Only the code comment says how it was found; the notebook labels it "as in the Source Data". It must not decide an outcome. It would raise feature-counts and burst-index to partial, and burst-order to reproduced.
2. **[affects a conclusion]** `cell_features`: Supplementary Table 2 defines the hero sweep as the one closest to 65% of the maximal rate. `burst_65`, `AdaIdx_65` and `heroLat_65` are computed but never shown. This open reading could change the burst claims, fig5d and the residual correlation.
3. **[affects a conclusion]** Cell 56: reading (d) is not in the claims file and was adopted after seeing the data. The notebook does declare it as an assumption. Without it, fig5b is not reproduced.
4. **[affects a conclusion]** Cell 40: the failed FSI Rin test depends on a few cells. Rin is 1117 against the paper's 448 MOhm in one LPFC cell, and 591 against 269 in one V1 cell. Leaving out the cells below layer III gives corrected p = 0.047. RinHD equals the paper's in only 80% of cells. I compared `input_resistance` with MATFX `getRin.m` and found no porting error. The unpublished manual sweep curation is a possible cause, but this was not traced.
5. **[affects a conclusion]** Cell 34: the dataset lacks 99 of the 203 dendritic types. The fit that meets tolerance uses the paper's labels and mostly its own types, so it largely checks the paper against itself.
6. **[affects a conclusion]** `classifier_data`: marmoset FSI and NFSI test labels are the paper's e-type labels, limited to aspiny cells. Those labels came from its UMAP classifier, so the truth is partly circular. This is called an assumption only in a code comment. It should favour UMAP, so it does not explain the reversed result. The 70 named test cells and their labels are loaded, but no run uses them.
7. **[affects a conclusion]** Cells 17 to 30: the classifier differs from the paper's in several ways.
   - 333 of 401 human cells are missing from the embedding.
   - The scaling is inferred.
   - The mouse pool has 1341 cells, not 1462, so the training set is simply everything outside the test draw.
   - Forest settings are assumed.

   The first and last are stated. The smaller pool is not flagged as a deviation. The reversed fig3b result is therefore not a clean refutation.
8. **[does not affect a conclusion]** `classifier_data`: PPCA is fitted on all cells, including test cells. This is unsupervised leakage. The paper excludes test data from the UMAP and does not say so for PPCA.
9. **[does not affect a conclusion]** Cell 28: the same 68 human cells are tested in every repetition, so the p-value reflects repeated fits and not new cells.
10. **[does not affect a conclusion]** Cell 72: grouping by device text plus experimenter is the author's way to reach 9 levels, and is not stated as an assumption. The fit on the paper's own values supports it (log likelihood 80.10 against 80.02). Device text alone (7 levels) fails.
11. **[does not affect a conclusion]** `_spikes`, cell 78: Supplementary Table 2 defines the fast trough within 1.5 ms after the spike returns to threshold. Only the code's 5 ms window from the peak was run. The latency rho fails anyway.
12. **[does not affect a conclusion, as far as shown]** `cell_features`: Supplementary Table 2 gives tau as the maximum, at 66% of the drop. The notebook follows the code (smallest step, 63%). `tau_max` is computed and never shown. It could shift the capacitance results in fig4d and fig4e.
13. **[does not affect a conclusion, as far as shown]** `_spikes`: MATFX `int4APs.m` removes events less than 1 ms apart. The port omits this, although the docstring says "ported line by line".
14. **[does not affect a conclusion, as far as shown]** `quality`: the holding-current limit of 300 is applied to raw `bias_current`, which is in amperes for one institution (up to 877 pA, cell 102). The limit never acts there. MATFX has the same flaw, and the Methods do not list this limit.
15. **[does not affect a conclusion]** Cell 85: "p_bh with soma depth at p = 1" is the worst case. With the paper's raw p of 0.013, all four corrected values are 0.049. With the notebook's own 0.22 they are 0.061. The medians fail either way.
16. **[does not affect a conclusion]** Cell 76: the rule "three or more APs with a first ISI under 20 ms", which gives exactly 3 and 0, is the author's own and must not be used to judge.
17. **[does not affect a conclusion]** Cells 36 to 60: cells from one animal are treated as independent, as in the paper. On animal medians, FSI Rin (p = 0.31), FSI rheobase (0.16) and NFSI Rin (0.38) are not significant.
18. **[does not affect a conclusion]** Claims file, to report only:
    - It treats the MATFX hero-sweep rule as an implementation of the 65% wording. The code uses 0.65 of the range, or half the range when the rheobase rate is below 10, which is a different rule.
    - It does not note the 1.5 ms trough window or the 66% tau definition.
    - Its adaptation readings omit the form that matches the published medians.

**Checks that passed.** On synthetic data, `bh`, `ranksum`, `robust_line`, `mixed_model`, `morphology`, `_spikes` and `_sub` gave the expected results. `bh` returns the paper's corrected tau values. Cell 36 returns the paper's Rin p-values and effect sizes from its own values.

## C. What I could not check

- **Hero-sweep readings:** the burst, adaptation and residual results with the `_65` features, printed beside the current ones.
- **FSI Rin outliers:** the I-V points and passing sweeps of the two discrepant cells, with the test repeated without them.
- **Tau definition:** fig4d and fig4e with `tau_max` and the 66% point.
- **Port omissions:** the number of spikes under 1 ms apart, and of sweeps above 300 pA holding after unit conversion.
- **Histology in all files:** the notebook lists the columns for two files only. The union over all 483 would settle the depth question.
- **Unexplained SWC types 16 to 29:** cell 99 lists them without identifying them. If any trace the pia or layer borders, soma depth might be recoverable. Their coordinates or a plot would show this.
- **Classifier truth:** accuracy on the 70 named test cells with the Source Data's own labels, and the agreement of those labels with the ones used.
- **Matching:** the features and outcomes of the 7 cells whose lead over the next best match is under 3.
- **Source Data file:** I did not open it, so values read from it rest on the notebook's printouts.
