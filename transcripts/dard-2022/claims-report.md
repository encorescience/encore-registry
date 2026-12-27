I wrote `claims/dard-2022.yaml` with 27 claims, and the quote checker passes: 27 quotes, 7 statistical values, 0 problems. Nothing is committed.

**Text read.** The version of record (open access JATS from Europe PMC, PMC9363116): main text, figure legends, Methods and Appendix 1. Supplementary files 1 and 2 (the per-session inclusion tables) are flattened into the same text file. I read the linked code at the commits the paper archives:
- CICADA at `2ef0c25d`, for the analyses the Methods name.
- The `somatic-inhibition` repo at `98b243e4`, which holds the models and the code for the experimental cross-correlogram and movement-duration fit.

**Claims.**
- 26 findings and 1 link (the dandiset's sessions and cell counts against Supplementary file 1).
- All 27 have quotes; none needed an `inferred` note.
- 7 claims carry statistics, 9 entries in all: linear regression, Kruskal-Wallis, signed-rank, two ANOVAs, and two Bonferroni post hoc tests.
- 20 claims have expected values and all 27 have criteria.
- The two model claims are `data: elsewhere`, pointing at the Software Heritage copy of the model code.

**Details the paper leaves open, and the readings named:**
- **Peri-movement histograms (Fig 2A, 3, 1-S1F):** how the chance-level percentiles are formed. Either constant lines from all bins pooled (the legend calls them "straight lines") or percentiles at each bin. Also which bins after onset count: 0 to 2 s, with 0 to 10 s as a variant.
- **Fig 3 baseline:** either the pre-onset median or the surrogate median.
- **Post-movement activity (Fig 2B, 2C):** either distinct cells active (as the Methods word it) or transient onsets summed over cells (as the code counts them).
- **Code defaults that differ from the Methods:** the inhibiting threshold is 40% in the Methods and 50% in the code; SCE surrogates are 300 in the Methods and 100 in the code. I followed the Methods.
- **Sigmoid function (Fig 2C, 2D):** a four-parameter Boltzmann sigmoid, or the same with bottom and top fixed. The basis is that "V50" is GraphPad Prism's name for the Boltzmann midpoint, and the paper ran its statistics in Prism.
- **Transient frequency duration (Fig 1C):** with or without invalid times.
- **Stability (1-S1E):** the sign of the change (last minus first quarter, first minus last, or absolute). Which 31 mice is also unspecified.
- **Immobility-associated cells (Fig 2D):** all cells, or pyramidal cells only.
- **DF/F:** the traces stored in the NWB files, or the code's (F - median)/median.
- **Cross-correlogram (Fig 5C):** the code fixes the computation but not the measure of the "drop". Readings: an asymmetry index over 1, 2 or 5 s, or a negative minimum at positive lags.
- **Lognormal fit (Fig 5-S1A):** which sessions. The tolerance on μ is log(1.1); the reason is given in the claim.
- **Twitches against complex movements (Fig 2-S1B):** the paper names no test. A Mann-Whitney test per age group is stated as an assumption.
- **eSW test (1-S1C):** the legend says a signed-rank test and the Methods a rank-sum test. I used the legend's and show the other as a variant.
- **Sleep sessions (1-S1B):** the legend says four sessions from two pups; Supplementary file 2 marks two sessions.

**Missing from the paper:**
- The figure source data (CICADA configuration files and numerical values) and the model parameter table (Figure 5 source data 1) are not in the text. I took the model parameters from the code's config files.
- Supplementary file 2's column labels for Figure 1 figure supplement 1 look shifted: its column "1S 1E" matches the panel F legend, and no column matches panel E. This is noted in the file's opening comment.

**Note on quotes.** I replaced em dashes in panel names with hyphens throughout, including inside quotes. The checker treats the two as the same character, but those quotes are no longer character-for-character copies of the paper.
