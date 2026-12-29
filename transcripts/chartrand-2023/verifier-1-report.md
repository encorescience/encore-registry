# Verification report, round 1: chartrand-2023 on DANDI:000630

I read the notebook outputs, the three helper modules, the claims file and the paper. I also:
- queried the DANDI API and read the paper's public code at commit 7777857, including its saved outputs
- ran `l1stats.py`, `l1tx.py` and two small functions of `l1ephys.py` on synthetic inputs

`docs/protocol.md` and `docs/archives/` were not among my files. Where a criterion defines only "reproduced", the split between partially and not reproduced is my judgement.

The claims file has 41 claims. My outcomes are 18 reproduced, 13 partially reproduced, 4 not reproduced and 6 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| dandiset-cell-link | reproduced | All 210 files match one row each. Age is equal in 208 of 208 and sex in 209 of 210 (the other is "unknown"). Most cells agree within 1% in 67 of 67 long-square features. Six cell names differ. |
| mouse-cell-link | partially_reproduced | 250 of 272 strict cells (91.9%) have a file, and those agree. The criterion needs all cells for "reproduced". |
| patchseq-counts | reproduced | 194 cells: 96, 35, 33, 15 and 15, all exact. |
| fig2c-subclass-ephys-differences | reproduced | FDR p is 7.9e-20 for sag and 3.0e-9 for initial rate, both below 1e-7. |
| fig2b-subclass-ephys-profiles | reproduced | All three orderings are True in cell 28. |
| figs3a-sag-adaptation | not_reproduced | R² is 0.273 (3rd/1st spike), 0.359 (4th/1st) and 0.356 (paper's values), against 0.74 ± 0.074. The slope is negative as stated. The paper's own saved output also gives R² = 0.359. |
| fig2c-lamp5-gradient | partially_reproduced | Initial rate passes (FDR 5e-5). Sag has the right sign but FDR 0.00197, above 0.001. It passes only when published values from other sites are added. |
| fig2d-subclass-morphology | partially_reproduced | Two of the three plotted features have FDR p < 1e-3. Dendrite branch number has 0.0034. |
| figs6-donor-condition-ephys | reproduced | No feature has FDR p < 0.05 for condition, sex or age. The condition test has low power (B8). |
| figs6a-tumor-dendrite-branching | blocked (metadata_insufficient) | Condition is known for 20 of 71 reconstructed cells. On those (7 against 13), p = 0.35, which is uninformative. |
| figs6c-region-ephys | reproduced | `input_resistance_ss` has FDR 0.0205, and no region is significantly below MTG. |
| fig3b-l1-cytoarchitecture | reproduced | MTG against TEa: thicker (FDR 1.6e-4), denser rather than less dense, smaller somata (6e-7). |
| fig3d-morphology-species | reproduced | With all subclasses (raw, Type I), axon contraction, branch number and axon above dendrites are all below 1e-7. Dendrite contraction has the right direction at 3e-6. |
| figs3c-size-similar | partially_reproduced | Human axons are wider, with no vertical or diameter difference. Human dendrites are narrower (134 against 184 µm, Mann-Whitney FDR 3e-4). |
| fig3d-ephys-species | blocked (methods_underspecified) | Directions and subclass counts hold. Reading (b) passes. Reading (a) fails for AP height (1.5e-37, and 2.35e-38 uncorrected). The criterion says disagreeing readings give this outcome. |
| fig3e-tea-validation | blocked (data_missing) | I confirmed that none of the 15 TEa sessions is in 000020, published or draft. |
| fig3f-a-type-conductance | blocked (data_missing) | Patch diameters are absent, so densities cannot be computed. A partial test was possible (B9). |
| figs3g-morphology-input-resistance | blocked (other) | The Brain Image Library download host also timed out for me at 55 s, on the root and on the paper's path. |
| figs3e-k-channel-genes | reproduced | All three genes are higher in mouse, and each has a pooled AP correlation at FDR < 0.05. See B10. |
| fig3g-variability-dimensions | reproduced | ε² for sag is 0.57 human against 0.23 mouse, and for upstroke adaptation 0.46 against 0.16. ISI adaptation and AHP features are larger in mouse. The feature counts (54 and 77) are not "similar", but that is outside the outcome. |
| fig4b-mc4r-sag-irregularity | reproduced | Under reading (a), FDR is 5e-19 for sag and 6.5e-5 for irregularity. ADARB2 MC4R alone also passes. |
| fig4b-adarb2-irregular-firing | partially_reproduced | Parts (ii), (iii) and (iv) hold under both readings of "faster". Part (i), ADARB2 against CHRNA4, has FDR 0.113. |
| fig4b-mc4r-axon | partially_reproduced | Branch frequency passes (1.5e-6). Path distance has 0.0029, above 1e-4. |
| fig4c-mc4r-genes | partially_reproduced | GRM5 and RELN are lower in ADARB2 MC4R. HTR1F does not mark the subclass: VIP PCDH20 (9.09) and VIP TSPAN12 (8.16) exceed ADARB2 MC4R (5.91). |
| fig4d-mouse-no-rosehip-ephys | not_reproduced | It fails under both readings. LAMP5 is 47% of irregular cells, not most. The largest LAMP5 group is Plch2 Dock5, not Ntn1 Npy2r. Four of 18 MC4R cells exceed 0.4. |
| fig5b-tnfaip8l3-ephys | reproduced | FDR is 0.0076 and 0.0051, both higher in TNFAIP8L3 (n = 2). |
| fig5b-tnfaip8l3-dendrites | partially_reproduced | Extents are 583 and 819 µm (FDR 0.017). Branch number has FDR 0.085. |
| fig5d-mouse-pax6-doublets | partially_reproduced | Depolarizing sag is highest (0.273). Initial rate (97.7 Hz, 2 cells) is below L1 VIP (171 Hz). |
| fig5c-cacna1g | reproduced (weak) | CACNA1G is higher than in the pooled other types, with AUC only about 0.67 and SST BAGE2 ranking first. NDNF is above 1 CPM in 49% of PAX6 CDH12 nuclei, so "NDNF−" barely holds. |
| fig1a-human-types-separated | not_reproduced | Median d′ is 3.39–3.45 in human against 3.59–3.61 in mouse. The measure is saturated (B1). |
| fig1b-three-subclasses | not_reproduced | Mouse gives 9 types, not 8. Human gives 10, but with VIP LBH in place of PAX6 TNFAIP8L3. The main list gives 1–2 groups. The repository list gives the paper's three groups in 1 of 5 seeds. |
| fig1d-four-homology-subclasses | reproduced | All 8 mouse types match their subclass. SST BAGE2 and VIP PCDH20 match types outside the eight. |
| fig1e-subclass-proportions | partially_reproduced | PAX6, LAMP5 and "other" pass, and L1 VIP has p = 1. MC4R (0.0054) and deeper types (0.0015) miss 0.001. |
| figs2a-patchseq-vs-snrnaseq | reproduced | All three stated differences have FDR < 0.05. The smallest MERFISH FDR is 0.186, matching "p > 0.18". |
| figs1d-marker-correlation | reproduced | r = 0.842–0.844 with the 715-gene list. This depends on the list (B2). |
| fig6a-ephys-dprime-subclass-structure | partially_reproduced | Mean within is below mean between in all seeds. Reading (a) always holds. Reading (b) fails with the claim's seed and one other. |
| fig6b-dprime-correlation | partially_reproduced | At the claim's seed r is 0.41–0.64, with 2 of 4 combinations in tolerance and all p < 0.05. Other seeds go down to r = 0.22, p = 0.19. |
| fig6c-subclass-distinctness-species | partially_reproduced | Human transcriptomic d′ exceeds mouse in only 1 of 5 seeds. Mouse VIP is the most distinct in electrophysiology and morphology. |
| fig6d-gmm-subclass-f1 | reproduced | F1 is 0.810, 0.674/0.693, 0.862 and 0.507, all in tolerance under both readings. |
| figs8a-classifier-cv | reproduced | Accuracy is 81.7–84.6%. It is 83.5% with donors kept apart and 23–34% with shuffled labels. |
| figs8b-classifier-holdout | blocked (data_missing) | No Amsterdam or Szeged file is in the dandiset. The variant on published features gives 76.9%, or 82.5% balanced, both in tolerance. |

## B. Problems

1. **[affects a conclusion] The d′ ceiling is misreported (cell 77, `_auc_dprime`).** An AUC of 1 is replaced by (n−1)/n, so d′ then depends on cell number.
   - With 13 cells per type that value is 2.501, which I confirmed synthetically. It is exactly the printed median for both species in all five seeds.
   - "Pairs at the ceiling 0.02–0.11" compares with the maximum, which can exceed 2.501, so it hides the saturation.
   - The fig1a result is therefore weak evidence against the paper. The same limit affects the transcriptomic d′ in fig6b and fig6c.
2. **[affects a conclusion] The marker list decides outcomes (cells 75, 79, 87, 98).**
   - The main list is derived by the author, although the repository publishes `human_markers.csv` (278 genes). No reason is given in the notebook.
   - The paper's code uses a 747-gene list that is not public, so 715 genes is a defensible stand-in, but this should be stated.
   - With the repository list, figs1d gives r = 0.926–0.928, just outside tolerance (upper limit 0.924).
3. **[affects a conclusion] Marker selection leaks into cross-validation (`pair_markers`, cell 77).** Markers are chosen using the labels of all reference cells, including test folds. This pushes d′ towards the ceiling.
4. **[affects a conclusion] The ZINB fit departs from the criterion (cell 98, `zinb_curves`).**
   - The criterion and Methods give a spline for phi. The helper uses kernel regression, as the paper's code does, but the notebook does not say so.
   - It fits 600 genes where the code's default is 2000. This is not stated or tested, and r varies strongly by seed.
5. **[affects a conclusion] The legend's exclusion rule is missed in fig6c (cell 100).**
   - The Fig. 6C legend says "Groups with N<10 excluded". The notebook uses mouse PAX6 (3–4 cells) and morphology groups of 4, 6 and 8.
   - Applying the rule would leave no mouse morphology pair, so "in all modalities" could not be tested.
   - The transcriptomic part would still fail on the matrices shown.
6. **[affects a conclusion] The fig3d-ephys-species criterion conflicts with itself.** It calls this result both "partially reproduced" (directions hold, not all below 1e-38) and "methods_underspecified" (readings disagree). I followed the last sentence. The notebook also drops 13 features from the reading (a) correction, but AP height fails before correction too.
7. **[affects a conclusion] The mouse cells for fig1e come from an outside table (cell 83).** The paper's table holds no deeper-type cells, so they come from general Allen metadata. The paper's saved output gives MC4R FDR 5.2e-4 and deeper types 1.5e-5, both passing. The miss may reflect the substitute.
8. **[does not affect a conclusion] The donor-condition test has low power (cell 34).** It uses 65 against 21 cells, where the paper's code had 152 against 42. The paper's AP-width effect (p = 0.03) is not seen (p = 0.32 for `width_ramp`). An absence on 86 of 194 cells is weaker than the paper's.
9. **[does not affect a conclusion] Partial tests of blocked claims were not run.**
   - fig3f: the ratio of A-type to D-type conductance does not need patch area. Sweeps exist for 18 human and 10 mouse LAMP5 cells (cell 56).
   - fig3e: 14 of the 15 Allen TEa cells have published features in `aibs_mouse_features_E.csv`. A variant like the one in figs8b was possible.
10. **[does not affect a conclusion] The gene and AP correlations are mostly a species difference (cell 93).** Within human no pair is significant, and within mouse only KCNH7 is. Pooling two species that differ in both variables produces a correlation.
11. **[does not affect a conclusion] `input_resistance_ss` is the least well recomputed feature.** Only 68% of cells are within 1%, yet it decides figs6c, and the test was not repeated on the paper's values. The paper's saved output gives FDR 0.029, which agrees.
12. **[does not affect a conclusion] Sweep QC thresholds were chosen by agreement with the paper's values.** This is disclosed in `l1ephys.py` and compared in cell 10 (0.949 against 0.881). No claim was rerun with the Methods' thresholds.
13. **[does not affect a conclusion] Outlier removal precedes cross-validation (cells 96, 104).** It uses all cells but no labels. In figs8a the code reading, without that step, also passes.
14. **[does not affect a conclusion] No chance level is given for the F1 search (cell 102).** It takes the best of about 3,500 subspaces. On pure noise with only 20 features I got 0.64 for a group of 86 in 177 and 0.36 for 28 in 177. The LAMP5 and "all others" scores are less impressive than they look.
15. **[does not affect a conclusion] Points in the claims file to report.**
    - figs3a does not mention that the paper's saved output gives R² = 0.359, not 0.74.
    - figs3c has no criterion, although the legend gives one: only axon Euclidean distance is significant, and all effects are below 0.12.
    - fig6c omits the N<10 rule.
    - fig5c omits that the paper says SST BAGE2 also matches the α7 signature.

**Checked without finding a problem:** `kruskal`, `dunn`, `two_sample`, `species_anova`, `nb_dprime`, `forest_dprime`, `irregularity` and `norm_diff` behave correctly on synthetic data. The axon branch frequency formula and the three Fig. 2D features match the paper's code.

## C. What I could not check

- **Feature extraction from NWB files.** I did not download data or run the IPFX-based functions, so I rely on the agreement table in cell 10. A per-cell table of recomputed against published values would allow a direct check.
- **Sensitivity to sweep QC.** The main electrophysiology tests rerun with the Methods' thresholds would show it.
- **How saturated d′ is.** The number of pairs with AUC exactly 1, and the raw AUC values, for fig1a, fig6b and fig6c would show it.
- **Stability of the ZINB curves.** The fitted phi and pi curves, plus one run with 2000 genes, would separate fitting noise from fold noise.
- **fig6c under the legend's rule.** A summary without groups below 10 cells is needed.
- **Mouse cells used in fig1e.** The overlap between the Allen metadata cells and the paper's table would show how close the substitute is.
- **fig3f.** Leak-subtracted currents per cell, or their A/D ratio, would allow the partial test.
- **Donor condition.** Data S1 is not in my files, so I could not check whether it fills the 108 cells without a condition.
