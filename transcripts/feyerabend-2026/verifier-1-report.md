**Verifier report, round 1: Feyerabend, Pommer et al. 2026 on DANDI:001776 (0.261007.1914)**

The claims file holds 39 claims. Of these, 30 were tested and 9 were blocked. My outcomes: 14 reproduced, 3 partially reproduced, 13 not reproduced, 9 blocked.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| etype-labels | partially_reproduced | Cell 19: the total is 437 against 450, which is within 10%, and 5 of 6 groups are within 10%. LPFC FSI is 18 against 22, which is not. The labels were linked through feature values, which is neither method the criterion allows (Problem 1). |
| cohort-qc | reproduced | Cell 22: 483 cells, 51 subjects, 269 PFC and 211 V1. The 3 cells with location NA are V1 in the Source Data, giving 214. All are within tolerance. |
| cohort-subjects | reproduced | Cell 24: 33 male and 18 female, median age 5.08, minimum 1.52, maximum 18.06. All match exactly. |
| layer-selection-450 | reproduced | Cell 26: 465 cells (starting from 483, cells without a layer kept) and 439 (starting from the linked cells) are both within 45 of 450. This is nearly vacuous: 353 of 483 cells have no layer, so the selection removes only 18. |
| table1-feature-counts | not_reproduced | Cell 29: FSI has 4 significant features against 8 under all six readings, which is outside the "within one" partial rule. EXC has 7 or 8. |
| table1-exc-rin-rheobase | reproduced | Cell 31, RinHD reading: Rin 199.9 / 464.5 and rheobase 90 / 27 are within tolerance, with p_BH < 1e-4 in the stated direction. |
| table1-fsi-rin-rheobase | not_reproduced | Cell 33: Rin p_BH is 0.10 (RinHD) and 0.08 (RinSS). LPFC rheobase is 87.5 against 77.5 ± 7.75. Only 18 and 15 cells against the paper's 22 and 16. |
| table1-nfsi-rin | reproduced | Cell 35, RinHD reading: 467.2 / 605.2 are within tolerance, p_BH 0.0004, V1 higher. |
| fig4c-exc-ap-width | reproduced | Cell 37: 0.94 / 0.80 ms, p_BH < 1e-4, LPFC wider. |
| fig4f-fsi-ap-width | reproduced | Cell 39: 0.34 / 0.26 ms, p_BH 0.0005. |
| fig4f-nfsi-ap-width-no-difference | reproduced | Cell 41: p_BH 0.11, which is at least 0.05 as the absence claim requires. |
| fig4b-exc-length-rin | reproduced | Cell 49: tau −0.662 against −0.715 ± 0.0715, p 8e-5. Only 17 cells against the paper's 23. |
| fig4e-exc-surface-correlations | not_reproduced | Cell 51: the tau for AP width is 0.548 but p is 0.0023, above 0.001. The tau for capacitance is 0.72–0.77 against 0.502. LPFC alone is not significant for AP width. |
| fig4d-ap-width-mixed-model | not_reproduced | Cell 53: the V1 coefficient is −0.24 against −0.354 and the interaction −0.07 against −0.109, both with p > 0.1. Adjusted R² is 0.16 against 0.304. 169 cells and 7 amplifier levels. |
| fig4h-fsi-rin-ap-width | reproduced | Cell 55: tau 0.448 (RinHD) and 0.456 (RinSS), p < 5e-4, 33 cells. |
| fig4g-nfsi-rin-ap-width-no-correlation | reproduced | Cell 57: Kendall p is 0.72 (RinHD) and 0.28 (RinSS). |
| table1-sag-ratio-v1-higher | reproduced | Cell 43: all three p_BH < 0.01 with V1 higher, and the medians are within tolerance. |
| fig5a-burst-index | not_reproduced | Cell 59: the FSI test fails (p_BH 0.115) and the V1 FSI median is 0.408 against 0.330 ± 0.033. The EXC result and the NFSI absence hold. |
| fig5a-burst-order | partially_reproduced | Cell 61: EXC > NFSI > FSI holds in both areas. The V1 NFSI median is 0.5035 against 0.457 ± 0.0457, outside by 0.001. |
| fig5b-adaptation | not_reproduced | Cell 63: no reading gives both EXC and FSI corrected p < 0.05 in the stated directions with matching medians. |
| fig5d-burst-adaptation-correlation | not_reproduced | Cell 65: the V1 EXC rho is 0.638 (AdaIdx) or −0.488 (AdaRatB1BLast), neither within 0.566 ± 0.057. The LPFC FSI p is below 0.01 under every reading. |
| fig5c-lpfc-fsi-rheobase-bursts | not_reproduced | Cell 67: reading (a) gives 4 of 18 LPFC FSI, reading (b) gives 11 of 18 with 2 V1 cells. The claim needs 3 and 0. |
| fsi-burst-latency-ahp | not_reproduced | Cell 69: rho 0.31 (p 0.08) for latency, and 0.26 or 0.16 for the troughs. |
| fig5f-rheobase-model-fit | reproduced | Cell 71: adjusted R² for EXC is 0.795 / 0.794 and for FSI 0.722 / 0.751, all within tolerance, all p < 1e-9. |
| fig5f-residual-burst-correlation | not_reproduced (narrowly) | Cell 73: in the layer I–III set, FSI p is 0.0083 against the bound of 0.008 and EXC rho is 0.303. In all classified cells, EXC rho is 0.316 against a lower limit of 0.3168. |
| table1-other-area-differences | not_reproduced | Cell 45: 3 of 7 comparisons hold, and partial needs 4. |
| fig6b-exc-dendrite-length | not_reproduced | Cell 75: the medians (3301 / 1823 apical) are out of tolerance and p_BH is 0.051. The dataset holds only 15 LPFC and 5 V1 reconstructions against 20 and 11. |
| fig6b-exc-dendrite-endings | not_reproduced | Cell 77: apical endings 27 / 17 are out of tolerance and p_BH is 0.051 and 0.052. Same data shortfall. |
| fig3e-dendritic-type-by-prediction | not_reproduced | Cell 83: 45.5% (10 of 22) of predicted NFSI are spiny, or 38.9% (7 of 18) in the layer I–III set, against 20.3% (15 of 74). Dendritic type exists only for 110 Western cells (Problem 11). |
| fig6b-exc-soma-depth | blocked: metadata_insufficient | Cell 14: histology holds only DendriticType, PyrID and SomaLayerLoc. The SWC soma coordinates were computed but never inspected. |
| fig6c-soma-depth-basal-length | blocked: metadata_insufficient | Same as above. |
| fig6f-fsi-axon | blocked: data_missing | Cell 79: there are 0 LPFC FSI reconstructions (2 in V1). Confirmed: the 2 PFC reconstructions without an apical dendrite are labelled NFSI. |
| fig6e-fsi-dendrite-no-difference | blocked: data_missing | Same as above. |
| sfig2-amplifier-ap-height | blocked: metadata_insufficient | Cell 81: none of the HEKA or unnamed-amplifier cells has a DendriticType. A variant using interneuron labels points the same way as the claim (HEKA AP height higher, p 5e-13; width not different) but is not the criterion. |
| fig2b-aspiny-two-clusters | blocked: other (not attempted) | No data reason: the AIBS data are public and the marmoset features exist. Fully testable. |
| fig3b-marmoset-umap-better | blocked: other (not attempted) | Same as above. |
| fig3b-mouse-features-better | blocked: other (not attempted) | Same; this one needs almost nothing from the marmoset data. |
| sfig4c-human-accuracy | blocked: other (not attempted) | Same as above. |
| fig3d-ppv | blocked: other (not attempted) | Same as above. |

### B. Problems

1. **[affects a conclusion] Cells 18–19, `match_rows`.** The labels were linked by feature values, not by cell identifier or by re-running the classifier as the etype-labels criterion requires. Pass 1 accepts a pair if only 3 of 9 features agree, and 17 pairs agree on only 3. The area check (453 of 456 agree, and area is not used in the matching) supports the link overall. Still, the 8 Source Data rows left unlinked and the shortfall in LPFC FSI (18 against 22) are never explained. Every FSI claim is underpowered as a result: FSI Rin, burst index, median instantaneous rate and latency all fall near the threshold.
2. **[affects a conclusion] Cells 19–20.** The cross-area set keeps 333 linked cells that have no layer. The paper's own 450-cell set (Source Data sheet "Figure 4", 434 rows matched in cell 20) was built but never used as a variant. 16 cells kept here are not in the paper's set, and 4 cells in it are removed.
3. **[affects a conclusion] `cell_features`, Vrest.** Vrest is the mean over passing long-pulse sweeps. Supplementary Table 2 says "all sweeps". Agreement with the Source Data is 9% within rounding, with a median offset of 0.43 mV. That offset is about the size of the NFSI RMP area difference (0.5 mV), so it bears on table1-other-area-differences and table1-feature-counts.
4. **[affects a conclusion] `subthreshold` / `cell_features`, tau.** The code takes tau from the least-negative step, at 63% of a single-exponential fit. Supplementary Table 2 says the maximum tau over steps deflecting 2 to 11 mV, at 66%. Only 24% of tau values agree with the Source Data within rounding. This produces the NFSI tau significance (p_BH 0.048), which is not in the paper's list. Tau also enters capacitance (fig4d, fig4e) and leaves the mixed model with 169 cells against 190.
5. **[affects a conclusion] Cell 63, adaptation.** The paper's Table 1 "adap. index" medians (0.775, 0.585) equal the Source Data Figure 5 "AdaptationRate", which matches none of the three readings cell by cell. The Source Data Table 1 "AdaptationIndex" column is AdaIdx (91% agreement). The claims file's readings (a)–(c) may all miss the paper's measure; this is a gap in the claims file. The notebook never compared 1 − AdaRatB1BLast cell by cell, although its group medians come close.
6. **[does not affect a conclusion] Cell 59, burst index.** Only 16% of per-cell burst values agree with the Source Data. AdaIdx comes from the same hero sweep and agrees 91%, so the hero sweep is right and the paper's burst values do not follow its stated formula. The diagnostic `burst_mean_to_hero`, which is in no source, reproduces the FSI result (p_BH 0.015, medians 0.417 / 0.327). It was correctly not used to judge.
7. **[does not affect a conclusion] `cell_features`, burst readings.** The Methods burst index (1 − x) and the MATFX variant (1 − x/2) are monotone transforms of each other, so their rank tests are identical by construction. Only the medians differ, so the variant is not a real alternative reading for the tests.
8. **[does not affect a conclusion] Cell 53.** The amplifier levels are Patchmaster software versions, and every Göttingen UMG cell shares one unnamed level. The plain least-squares fit gives the same coefficients, still far from the paper's.
9. **[does not affect a conclusion] Cell 49.** The Benjamini-Hochberg correction runs across the four readings, which is not the family the claims file names (the Figure 4 correlations). The p-values are so small that this does not matter.
10. **[does not affect a conclusion] Cell 75.** The BH family has 6 features instead of 7 because soma depth is missing. The selection by apical dendrite includes one NFSI-labelled cell and two unlinked ones. The medians fail regardless.
11. **[affects a conclusion] Cell 83.** In the dataset, dendritic type exists only for Western cells (110, against 212 in the Source Data, with 79 typed NFSI there). The fig3e result therefore reflects a biased subset of the deposit, and the notebook does not say so.
12. **[affects a conclusion] Cell 0 table.** The five classifier claims are recorded as blocked, but nothing in the data blocks them. They should be recorded as not attempted.
13. **[does not affect a conclusion] Cell 25.** The text says 458 linked cells; the output shows 456. The claims file's reading was the 464 UMAP cells.

Helper functions I tested on synthetic inputs behaved correctly:
- `rank_biserial`: the sign is positive when V1 is larger.
- Benjamini-Hochberg correction: correct.
- `swc_measures`: lengths, endings, path lengths and segment lengths are correct.
- `rin`: returns 200 MΩ for a 200 MΩ linear cell.
- `detect_spikes`: finds all 3 spikes.

### C. What I could not check, and which output would have settled it

- **Why LPFC FSI is 18 rather than 22.** Needed: label × area counts for the Source Data "Table 1" and "Figure 4" sheets, and the labels and areas of the 8 unlinked rows.
- **Soma depth (fig6b-exc-soma-depth, fig6c).** Needed: SWC `soma_xyz` and the coordinate ranges per reconstruction, to see whether the coordinates are referenced to the pia. The archive's asset metadata does not answer this; I checked via the API.
- **The paper's adaptation measure.** Needed: a cell-by-cell comparison of 1 − AdaRatB1BLast (and other candidates) with Figure 5 AdaptationRate.
- **Effect of the Vrest and tau definitions.** Needed: Vrest computed over all sweeps compared with the Source Data, and the NFSI RMP and tau tests rerun on the Source Data's per-cell values.
- **Sensitivity to the cell selection.** Needed: all Table 1 comparisons run on the paper's 450-cell set (`in_fig4`).
- **Morphology checks.** Needed: dendritic surface and capacitance compared with the Source Data Figure 4E values. Only lengths were checked (18 of 24 within 1 µm).
- **Feature extraction as a whole.** I could not rerun it and relied on the cell 18 agreement table. Burst index (13%), tau (24%) and Vrest (9%) are the weak features.
