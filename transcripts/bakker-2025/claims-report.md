I wrote `claims/bakker-2025.yaml`: 27 claims. It parses, matches the schema, and every quote matches the text word for word. The checker still exits non-zero on 8 p-values (details below). Nothing is committed.

**Text read**
- The version of record, open access, from Europe PMC (PMC11792086, JATS flattened). It includes the Methods, figure legends and Appendices A to K, which are the paper's supplement (Tables 1A, 1B and 2 in full).
- No PDF was supplied. The cells of Tables 3 and 4 are flattened into a long list, so I relied on their legends and the Results sentences that state their outcome.
- Code: github.com/marl1bakker/CaCl_P2 at commit ebeb6fe. It settled the event detection, how each of the nine coupling parameters is defined, the choice of test for each, the FDR step, the seeds (3×3 pixels at each region's centroid), the correlation and frame exclusion, and the matching within 2 s.
- The hemodynamic correction and the HbO/HbR computation run through Labeo's umIT package, which is not in that repository; I did not read it.

**Counts**
- 27 claims, all with quotes.
- 12 have statistics.
- All 27 have criteria; 4 also have expected values: the ~1 s HbO delay, the matched-activation percentages, the random-timing percentages, and the ~10× ratio of GCaMP to HbO events.

**Checker result.** The 8 flagged values are Table 2's p-values and one Table 1B value (1.77E−02). They are printed in a form like `9.44E−01`, which the checker cannot match. I checked each one against the tables by reading.

**Details the paper leaves open, and the readings named**
- **Group summary for "highest/lower/larger" (Figs 3C, 6A):** median over mice, or mean.
- **The ~1 s delay:** median of per-mouse delays, mean, or the delay of the group-average curve. The tolerance is 0.25 s because the paper gives the value only as approximate.
- **"~10 times more often":** ratio of group means, mean of per-mouse ratios, or median of per-mouse ratios; all mice or Sham only. Tolerance 25%, for the same reason.
- **Which sensory–motor pairs:** the two same-side pairs, or all four.
- **"Higher connectivity" in HbR:** compared on the group-average matrix, or per mouse.
- **Movement counts:** moved frames with the 1 s padding the code adds, or without it as a variant.
- **No threshold in the paper:** "strong/weak correlation", "back around baseline", the dip and undershoot shape, and "very similar" unfiltered curves. The thresholds in those criteria are mine, and each criterion says so.

**Gaps and inconsistencies in the paper**
- **Motor-cortex claim vs its own table:** the text says the motor region's GCaMP peak is lower than every other region on its side. Table 1B gives p = 0.27 for left motor vs left visual. It also says this difference "disappeared" when measured by the increase, but three increase comparisons stay below 0.05. Both are recorded in that claim's criterion.
- **Unexplained mice:** 34 mice are listed, but the groups add up to 15 CaCl + 17 Sham. The paper never says what happened to the other 2.
- **No tests for some findings:** the per-area group comparison (Fig 11) and the GSR result have no statistics in the paper.
- **The dataset may be small:** the archive summary lists 1 subject and 3 files, and the code's README calls the DANDI data "Example data". If so, the group claims can't be tested there. I left that for the author to establish and did not look at the data.
