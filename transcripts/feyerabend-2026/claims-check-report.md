The file is ready for an attempt. I corrected 14 points, added one claim, and left three points open.

**Checker result:** `claims/feyerabend-2026.yaml: 39 claims, 36 quotes, 82 statistical values, 0 problems` (it read 38 claims, 0 problems before my edits). The paper text is `paper/10.1038-s41467-026-73734-5.txt`, not `paper/feyerabend-2026.txt`.

**Changes, by claim:**
- **table1-feature-counts:** removed the statistics entry ("p < 0.05" with BH correction). It is the threshold used to count significant features, so it is a method, not a result. I recomputed the counts (8, 8, 5) and the summed effect sizes (3.08, 3.51, 1.11) from Supplementary Table 1, and they are right.
- **Nine Figure 4 and sag claims** (table1-nfsi-rin, fig4c, fig4e, fig4d, fig4f ×2, fig4h, fig4g, table1-sag-ratio-v1-higher): the paragraph numbers in `source` counted the Figure 4 legend as a paragraph. The other sections don't, so I renumbered them to count text paragraphs only.
- **fig5b-adaptation and the opening comment:** added a third reading for the adaptation measure, AdaRatB1B2. Supplementary Table 2 and the paper's code (MATFX, at the cited commit) define it.
- **fig5d-burst-adaptation-correlation:**
  - Added `p_relation "<"` for the printed "p < 0.5576".
  - The statement now says the FSI pattern was inverted between areas, as the paper says, with the larger correlation in LPFC (tau 0.305, p = 0.0514).
- **fig4d-ap-width-mixed-model:**
  - Added the reported adjusted R² of 0.304.
  - Named the Figure 4D legend's plain linear model as a variant. Its P(Cm) = 1.1e-5 matches the model without random effect in Supplementary Table 4, not the mixed model.
- **fig3d-ppv:** added the reported 21.9% (2871 true EXC among 13113 predicted NFSI).
- **fig5a-burst-order (new):** EXC have the largest burst indices, then NFSI, then FSI. This Results finding (Fig. 5A) had no claim.
- **cohort-subjects:** the statement gives the minimum and maximum age (1.52, 18.06 years), but `expected` lacked them; added.
- **fig4e-exc-surface-correlations:** added the paper's "particularly in LPFC" to the statement.
- **fig4b, fig4e, fig4h, fsi-burst-latency-ahp:** the paper reports these as "adj. p"; marked them corrected, with the method and family not stated.
- **fig5f-rheobase-model-fit:** the criterion fixed the cells as layers I to III without a source. The paper gives no cell set, so both "layers I to III" and "all classified cells" are now listed.
- **fig6c-soma-depth-basal-length:** the Benjamini-Hochberg family of four correlations is now marked as an assumption.
- **fig6f-fsi-axon:** "median path length" is not defined; added the median length of segments between branch points as a second reading.
- **fig6b-exc-dendrite-length:** the criterion said the seven-feature family reproduces Supplementary Table 3's corrected p-values. It does not for median basal length (0.004 raw, 0.008 corrected), so I reworded it and kept the family as a reading.

**Still open:**
- The Figure 3B legend labels both p-values "pmouse" (2.2e-82 and 2.7e-34), so it is unclear which is the marmoset's. The marmoset claim uses the Results bound (p < 0.0001), which either value meets.
- fig2b-aspiny-two-clusters judges a qualitative UMAP finding with a nearest-neighbour rule the paper does not give. The claim names it as a standard choice.
- Neither the Methods nor the code give the 2-component UMAP, the random forest settings, or how the test sets were drawn. The classifier claims rest on assumptions, as their criteria say.

**Ready:** yes. The `checks` entry is at the end of the file with `ready: true`. Only `claims/feyerabend-2026.yaml` changed; nothing is committed or pushed.
