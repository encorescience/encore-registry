**Scope.** I decided all 44 claims in the claims file from the notebook outputs: 26 reproduced, 6 partially reproduced, 12 blocked.

- `docs/protocol.md`, the page in `docs/archives/` and the attempt record were not in my directory. I could not check the notebook against the protocol, or my counts against the record.
- I ran the main helpers on synthetic data, and they behave correctly:
  - `em`/`bic` match scikit-learn to 1e-4, and the true cluster number is recovered.
  - `spca` recovers planted 10-bin components for all three ridge values.
  - `permutation_p` gives 4–6% false positives.
  - `lr_test` returns the notebook's three p-values.
  - `quality` and `pair_concentration` behave as described.
- I did not test `roi_table`, `montage`, `close_pairs` or `simulated_mosaic`.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| dataset-size | reproduced | 11,210 cells, 50 experiments [20]. |
| cells-per-field | reproduced | Mean 65.6 over all 171 fields, within 80 ± 20 [22]. It is 77.6 without the 27 fields of 3 cells or fewer. |
| ventral-chromatic-preference | reproduced, conditional | 78–87% of fields are negative under the three index readings [24]. This holds only if green was flashed first (B1). |
| immunolabel-counts | reproduced | Reading (a): 532 or 533, 104 double-labelled, 18 and 85, of 1,584, 905 and 1,912. All are within tolerance [26]. Only 886 cells have a ChAT rating. |
| spikes-predict-calcium | blocked (data_missing) | No spike data in the file. |
| cluster-numbers-bic | partially_reproduced | The main version gives 33 and 58, outside tolerance [29]. Two ridge values the criterion leaves open match both numbers: ridge 1 gives 26 and 49, ridge 0.01 gives 22 and 45 [30]. |
| clustering-consistency | reproduced | 0.964 (DS) and 0.967 (non-DS), against a null of 0.37 and 0.32 [32]. |
| joint-clustering-misses-ds-types | reproduced | G12 is separate under all five seeds. G2, 6, 16, 25, 26 and 29 never are. Median correlation with the split clustering is about 0.97 [34]. |
| gad-staining-separates-clusters | partially_reproduced | (b) gives 31/26/5/13 and (a) gives 29/26/5/9, against 30/26/5/8 [36]. The last count is outside 8 ± 0.8 under both. |
| groups-46-rgc-32-dac-14 | reproduced | All counts are exact [38]. |
| dac-fraction | reproduced | 37.1% and 50.6% [40]. |
| ds-and-nonds-groups | partially_reproduced | The eight DS groups rank highest at 100%, but G18 is also above 50%, at 63.7% [42]. |
| known-types-accounted-for | partially_reproduced | Follows from its dependencies: one partial, two reproduced. "All known types" cannot be tested. |
| fingerprint-group-sizes | reproduced | All seven counts are exact [44]. |
| groups-uniform-in-space | blocked (methods_underspecified) | No measure or decision rule exists. The evidence leans against the claim: shares differ between fields in 16 of 20 retinas, including experiment 17 (p ≈ 0.009), though V is only slightly above its null [46]. |
| broad-types-consistent-across-experiments | blocked (methods_underspecified) | RGC share ranges from 47 to 77%, with an s.d. of 8.0 against 2.9 from counting alone [48]. "Consistent" has no criterion. |
| coverage-factor-mean | reproduced | Fitted mean 2.38, s.d. 0.78, under the reading that also matches G12 and G17 [50]. Several other readings exceed 2.7, and every estimate is above 2.0. |
| high-cf-groups-hold-several-types | reproduced | 8.10 and 7.30 are both within tolerance, under one of eight readings [52]. |
| more-than-32-types | reproduced (premise only) | 32 groups. G12, G17 and G31 are at least 7.3 under all readings [54]. The number 40 is untested. |
| alpha-large-somata | reproduced | Medians 213, 201 and 242 µm², against 70 and 83 for the minis [56]. This is by construction. |
| mini-alpha-smaller-rf | reproduced | Medians 280/306 and 236/319, p = 0.01225 and 0.00025 [58]. |
| alpha-smi32-positive-mini-not | reproduced | 15/16 against 0/3 (p = 5e-4) and 6/6 against 0/15 (p = 5e-7) [60]. |
| sustained-off-alpha-moderate-smi32 | reproduced | G5 0.79, below 0.94 and 1.00 and above 0.04 [62]. The mean rating gives the same order. G5 against G8 is not significant (p = 0.22). |
| on-alpha-pv-positive-mini-not | reproduced | 16/26 and 1/37 [64]. |
| alpha-mini-independent-mosaics | blocked (methods_underspecified) | There is no decision rule and no field positions. Neither reading supports mosaics: no type is spaced more regularly than chance, and same-type fields overlap heavily [66]. If an outcome is forced, it is not_reproduced. |
| mini-alpha-smaller-arbours | blocked (data_missing) | No morphologies. |
| g10-local-edge-detector | reproduced | All four parts hold. Peaks at 1.42 and 2.45 s fit reading (b), and the stored ON-OFF index confirms those windows [6, 69]. |
| g11-reduced-leading-edge | reproduced | Index −0.41 against 0.08, leading edge 0.34 against 0.80 [71]. The second part fails with windows at the edge events (0.24 against 0.22), but the stored index excludes those windows. |
| g28-contrast-suppressed-on | reproduced | Step 0.53. The response falls below the pre-modulation level in both parts [73]. It is not below baseline, so only reading (b) holds. |
| g2-new-off-ds | reproduced | All conditions hold for G2 and G6 [75]. Stratification is untested. |
| ds-cells-share | reproduced | 1,757, 35.0%, 70.5% [79]. |
| dsi-does-not-separate-ds | reproduced | 44–48% of tuned cells are at or below 0.4, and 26–35% of cells above 0.4 are untuned [81]. |
| ds-groups-single-direction | blocked (data_missing) | No retinal orientation. |
| ds-groups-several-directions | blocked (data_missing) | Same reason. |
| os-cells-share | reproduced | 730 cells, 14.5%, under reading (a) [83]. Reading (b) gives 606. |
| os-enriched-groups | partially_reproduced | G1 28.0, G14 32.0 and G17 27.1, but G30 is 22.4, outside 30 ± 5. All four are above 14.5 [85]. |
| os-preferred-orientations | blocked (data_missing) | No retinal orientation. |
| g17-diverse-to-other-bars | blocked (data_missing) | No dark-bar or stationary-bar responses. |
| pv-line-many-types | reproduced | 173 cells, 23 retinas, 20 groups, 14 with at least 3 cells, over RGC groups [87]. |
| pcp2-line-types | reproduced | 15, 3, 6 and 3 [89]. |
| ipl-map-polarity-kinetics | blocked (data_missing) | No depth profiles. |
| ipl-map-jamb-exception | blocked (data_missing) | Same reason. |
| groups-span-polarity-and-locality | partially_reproduced | Polarity spans zero. The full-field index is positive in all 32 groups, so only two quadrants are filled [91]. |
| few-groups-prefer-high-frequency | blocked (methods_underspecified) | The paper's features are absent, and the outcome flips between variants: 16, 14, 15 and 17 of 32 groups [93]. |

**Archive check for blocked claims.** Dryad's API lists one version (615) with two files, the `.mat` and the README PDF. Their digests match the notebook's. The description mentions "morphological" metadata, but the variable list in [3] has only `structural` and `rois` images. Three points on what could be tested:

- **Direction claims:** within-retina agreement is testable, and [95] does it. G29 (0.27) is at least as concentrated as G6 (0.24), which goes against part of ds-groups-several-directions. The absolute directions cannot be tested.
- **Uniformity, broad types and high frequency:** these were computed. Only the decision rule or the original features are missing.
- **Spikes, arbours, IPL maps and dark bars:** no part is testable.

## B. Problems

1. **[affects a conclusion]** [23–24] Colour order is assumed to be green first. The text supports this ("green/blue" in the Results and Fig. 1), but the Methods say "blue and green". The file and `plotStamp.m` do not label the order; I downloaded the code and its sha256 matches the claims file. The reverse order flips every sign and the outcome. The notebook says so but does not report it as a second reading.
2. **[affects a conclusion]** [28–30] The main sparse-PCA version was chosen by a check that assumes the paper's feature numbers run in time order. That assumption is not stated.
   - The chosen version misses the paper's numbers, while two rejected ridge values match.
   - The variants used one seed and coarse grids (steps of 2 and 4).
   - Seeds alone move the optimum over 26–33 (DS) and 49–61 (non-DS), so neither the miss nor the matches are firm.
3. **[affects a conclusion]** [65–67] The mosaic claim is labelled "tested", while uniformity, which also lacks a measure, is labelled "blocked". The p < 0.05 rule is the author's own. Simulated power is 0.47 for 32 cells (G24 has 38) and 0.70 for 55 cells with 25% misplaced. A null result is therefore weak for G24, and moderately weak for G8 and G9.
4. **[affects a conclusion]** `montage` [46, 66] places fields using receptive field centres minus soma positions. It never shows that the two share axis order and sign. [8] had to flip `rf_map` vertically to match the stimulus, so a mismatch is plausible. Same-type somata 8 µm apart in [66] also suggest placement errors.
5. **[does not affect a conclusion]** [50] The scan area includes 27 fields with 3 cells or fewer. This follows the paper's wording. Leaving them out would raise coverage factors by about 19% (G12 ≈ 9.6, G17 ≈ 8.7, fitted mean ≈ 2.8), and all three would then miss tolerance. The matches are fragile, and this is not reported.
6. **[does not affect a conclusion]** [32, 34] Consistency and joint clustering ran under one feature version and one cell selection only. The criterion carries over the open points of cluster-numbers-bic. The joint BIC search used steps of 5 and one seed.
7. **[does not affect a conclusion]** [36] Reading (a) is an approximation. It drops six clusters picked by group and soma area, including G19, which is not one of the Methods' five alpha clusters. It misses the fourth count by one cluster.
8. **[does not affect a conclusion]** [42, 75] The 100% DS shares are by construction, because DS cells were clustered separately. The notebook does not say this.
9. **[does not affect a conclusion]** [17] G18's DS cluster (106 cells) is larger than its non-DS cluster (65). This contradicts the paper's stated reason for merging it. It is a discrepancy between data and paper, not a coding error.
10. **[does not affect a conclusion]** [85] Seven groups that the paper does not name (G5, 7, 9, 3, 20, 4 and 11) have a higher OS share than G30. The output shows this, but no text points it out.
11. **[does not affect a conclusion]** [60] Reading (b), one regression over all groups, was not run and this is not stated. For a saturated model the likelihood-ratio contrast is identical.
12. **[does not affect a conclusion]** [77] A typed string states three outcomes. It is not derived from data, and it left author conclusions in my copy. I reached the same three independently.
13. **[does not affect a conclusion]** [10, 91] The stored full-field index does not follow the Methods' formula (median difference 0.108). Both versions were run and agree.
14. **[does not affect a conclusion]** [80] The "more than a fifth both ways" cut is the author's own. It is stated as an assumption and is reasonable.
15. **[does not affect a conclusion]** [48] Percentages are of grouped cells only. The legend's "percentage of cells" could also mean all recorded cells, which was not run.
16. **[does not affect a conclusion]** Claims file, alpha-large-somata: 136 µm² is attributed to cells in RGC and uncertain clusters. The Methods say "total soma size distribution". The data give 136.5 for all cells and 165.8 for RGC and uncertain groups [56]. The alpha medians exceed both.

## C. What I could not check

- **Colour order:** a stimulus record or README line naming the first flash would settle B1.
- **Cluster numbers:** full BIC curves for ridge 1 and 0.01, at step 1 and with several seeds, would show whether those matches are stable.
- **Montage:** the within-field correlation of soma x and y with receptive field x and y, plus a map of experiment 17 to compare with Fig. 1a2.
- **Coverage factor:** a row without the near-empty fields.
- **Joint clustering and consistency:** the same outputs under ridge 1 and for all recorded cells.
- **High-frequency claim:** the group counts under the other sparse-PCA versions.
- **README statements:** I did not download the README, so the notebook's quotations from it (stain codes, `sel_idx`, missing variables) are unchecked. Printing the passages would help.
- **Later `ret2p-matlab` code and the SpaSM copy:** I did not open either. I checked `spca` only on synthetic data, not against those sources.
- **Figures and Supplementary Information:** not supplied. The sets in Fig. E3e, the directions in Fig. 4c and the maps in Figs. 2d and 3 remain unseen.
