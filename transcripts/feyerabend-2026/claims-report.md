I wrote `claims/feyerabend-2026.yaml`, and the quote checker passes it: 38 claims, 35 quotes, 83 statistical values, 0 problems. Nothing is committed.

**Text read**
- The published version, open access through Europe PMC (PMC13402634): main text, figure legends, Table 1 and Methods.
- The Supplementary Information PDF: Supplementary Figures 1 to 6 and Supplementary Tables 1 to 5.
- The Source Data file, Reporting Summary and peer review file were not in `paper/`, so I did not read them.
- Code: MATFX (github.com/mfeyerab/MATFX), main branch at commit b825115; the dev branch (c7f4f0e) uses the same formulas. It does the quality control and computes the electrophysiological features. The paper links no code for the PPCA/UMAP, the random-forest classifier, the statistics or the morphology analysis.

**Claims**
- 38 in all: 37 findings and 1 link claim (`etype-labels`, which matches each cell to its EXC/FSI/NFSI label).
- 35 have quotes; 2 are marked `inferred` (the other Table 1 differences, and the EXC soma depth).
- 28 carry statistics, 32 have expected values, and all 38 have a criterion.
- 6 claims need the Allen Institute mouse and human data (`with_inputs`): the UMAP and the classifier claims. Most claims comparing V1 and LPFC need the per-cell type labels (`with_labels`), which come from the Source Data file or from re-running the classifier. 5 claims use the dataset alone: the cohort counts, the excitatory-cell morphology and the amplifier effect.
- One correction is fixed from the tables: Benjamini-Hochberg is applied across the three cell types of each feature. This reproduces every corrected p-value in Supplementary Table 1. The summed effect sizes (3.08, 3.51 and 1.11) are sums over the significant features only.

**Details the paper leaves open, with the readings named**
- **Input resistance:** steady-state (Figure 2 legend) or highest-deflection (used in the rheobase model).
- **Burst index:** the Methods use 1 − first ISI / mean of the remaining ISIs. The code halves the first ISI; that is listed as a variant.
- **Hero sweep:** Supplementary Table 2 says "closest to 65% of the sweep with max firing rate". The code's rule is followed as its implementation.
- **Adaptation ("adap. index" in Table 1, "adaptation ratio" in Results):** either last-bin over first-bin spike counts (AdaRatB1BLast), or the hero-sweep adaptation index without the first ISI (AdaIdx).
- **Starting set for the 450 layer I to III cells:** the 483 cells that passed QC, or the 464 kept for the UMAP.
- **Cell sets for the correlations:** which 23 excitatory cells; which cells for Figure 3E.
- **Log base for capacitance** in the mixed model: natural or base 10.
- **Normalized soma depth:** over cortical thickness or over the layer III boundary.
- **AHP trough:** fast or slow trough.
- **Burst at rheobase:** two or more APs with a short first ISI, or simply two or more APs.
- **Correction family for the FSI morphology tests:** the three dendrite or axon features, or all six.
- **Not given at all, so treated as assumptions:** the random forest settings, the effect size used in Supplementary Figure 2E, and Neurolucida's definitions of surface and path length.

**Missing or inconsistent in the paper**
- The Source Data file holds the per-cell labels, and it was not available. If it has no cell identifiers that match the dataset, the labels must be rebuilt with the classifier, whose code is not published.
- Table 1 prints the LPFC FSI latency as the same value as V1 (14.3); I used 34.16 from Supplementary Table 1.
- Supplementary Table 5 (two-way ANOVAs with a "Species" factor) is cited nowhere and its factor is not explained, so I made no claim from it.
