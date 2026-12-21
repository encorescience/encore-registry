I wrote `claims/keith-2025.yaml`, and the quote checker passes on it with 0 problems. Nothing was committed.

**Text read:** the version of record, as open access JATS from Europe PMC (PMC11887805). That covers the Results, the figure legends, Tables 1 and 2, and the Methods. I also read the supplement, `sciadv.adt0780_sm.pdf` (figs. S1 to S8), from its extracted text. The Methods mention "an in-house developed R pipeline (GitHub link)" for the cFos analysis but give no URL, so I read no code.

**Claims:** 43, all with quotes, none marked `inferred`.
- **Statistics:** 41 claims carry them, 97 values in all. The two without are the claims of absence in Figs. 3C–D, 4A, 4G and 6G, for which the paper prints no p-value.
- **Criteria:** all 43 have one.
- **Expected values:** 4 claims have them:
  - 31 regions with reduced cFos, 21 of them cortical.
  - 15 of 21 cortical regions in the Emx1-Cre mice.
  - Four Fig. 3F LTP means I calculated from the per-slice values in Table 1, with their standard error as the tolerance.
  - Firing rates of 0.6 ± 0.27 Hz and 1.8 ± 0.54 Hz.
- **What they cover:** Barnes maze behaviour (Figs. 1B, 2B, 3B, 4E, 5A, 6A, 7A, 8A; figs. S1, S3, S4, S6, S7), light-sheet cFos (Figs. 1D, 2C, 5B; fig. S2), Cre recombination (Table 2), and PRC and SC-CA1 field recordings: I-O curves, paired-pulse ratios and TBS-LTP (Figs. 3 to 8; figs. S5, S6, S8).
- **Data:** every claim uses the paper's own data. The archive's file list names only I-O, PPR and LTP tables, so the behaviour and cFos claims are probably not testable on this dataset. I left that for the author to establish.

**Details the paper leaves open, with the readings named:**
- **LTP normalization:** Table 1 prints baseline values from 98.9 to 102.1, not exactly 100, so the baseline used is unclear. Readings: normalize to the full 15-min baseline and take the last 10 min as the baseline window, the same with the last 5 min, or use the full 15 min for both.
- **LTP windows:** the supplement says "30- and 60-minutes post-TBS". I read it as the 20–30 and 50–60 min windows of the main legends, with the single 30 and 60 min points as a variant.
- **I-O measure:** the Methods say fEPSP amplitude, the legends say fEPSP slope. Both are run. The post hoc test is Holm-Sidak in the legends and Tukey in the Methods; Holm-Sidak is used and Tukey shown as a variant.
- **PPR measure:** amplitude in the Methods, slope in the fig. S8 legend. Both are run.
- **cFos t-test:** Student's or Welch. Both are run.
- **Fig. 5B:** the legend's "column 1 and 2" is not identified. Readings: CNO-treated against Scn2a+/+, or Scn2a+/+ against Scn2a+/-.
- **Fig. 6A post hoc test:** Holm-Sidak in the Results, Tukey in the legend. Holm-Sidak is used, Tukey shown as a variant.
- **Table 2:** the cell-count thresholds for "none", "partial" and "strong" are not given.
- **CNO spiking (0.6 to 1.8 Hz):** the Methods do not describe how these recordings were made, and the paper does not give the number of cells.

**Missing from the paper:**
- The main-text PDF was not supplied, so the slice and animal counts printed inside the panels of Figs. 3 to 8 could not be read. The supplement panels do print theirs (figs. S5, S6, S8), and Table 1 gives 10 and 9 slices for Fig. 3F.
- The cFos R pipeline has no URL.
- Figs. 7A and 8A report Friedman tests for a third group (untreated KO mice without virus) that their legends do not list.
