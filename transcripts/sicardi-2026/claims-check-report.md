The claims file is ready for an attempt (`ready: true`). The quote checker passes before and after my edits; the final result line is: `claims/sicardi-2026.yaml: 34 claims, 34 quotes, 26 statistical values, 0 problems`. The statistical values went from 28 to 26 because I removed two threshold entries. I changed no claim ids and did not commit.

The file covers all of the paper's main findings, and every claim comes from this paper. The text holds the Nature Communications version with its three supplements.

**Changes, by claim**
- **fig8b-excluded-nuclei:** the nuclei that must be kept are now the 18 with functional connectograms in Figs 4–7 and Supp Fig 1. The earlier list of 15 left out the VOLT, MnPO and SuM.
- **fc-no-sex-difference / ica-no-sex-difference:** these are claims of absence, so each now has one deciding reading. For FC that is FDR across all comparisons, which the Reporting Summary states. For ICA it is TFCE, which is what FSL dual_regression outputs. The other readings are kept as variants.
- **fig8a-novel-hypothalamic-components:** Table 1 has no diagonal band label. The criterion now uses a DSURQE label of that name if one exists, and otherwise the basal forebrain (122-BF).
- **fig8cd-significant-connections, fig3bc-sli-right:** I removed their `statistics`. The p-values there are thresholds that select connections or count nuclei, not results.
- **fig4-7-wdsc:** added an open choice: all functional pairs, or only the significant ones the Methods say were retained.
- **fig2b-mpn-volume, fig2b-volumes-male-larger, fig2c-so-volume-left:** the scale of the normalized volumes is not printed. The values fit percent of brain volume, so both ratio and percent are compared.
- **ndi-range:** Table S1 itself has the VLPO (0.609 and 0.508) and the male VOLT (0.622) below the stated 0.7 to 0.9 range. I noted this and added pooled and per-sex means as readings.
- **fig2e-pmv-fa-female, fig2e-mpn-mpoa-fa-male:** added the reported means and SEMs as expected values.
- **fig2f-lpo-odi-male:** the statement says there is no NDI change in males, and the criterion now tests that.
- **noddi-no-sex-difference:** the statement claimed the LPO was the only NODDI effect. Table S2 also shows lateralization in males for the MBs ODI (p = 0.0043) and the VLPO NDI (p = 0.0152), so I cut the statement back to what the paper says about sex differences.
- **sc-no-sex-difference:** the criterion now names which connections are tested and the family. Benjamini-Hochberg and NBS are added as variants.
- **fig3de-lha-connections:** the Fig 3e legend says no threshold was used there. Both unthresholded and thresholded tractography are now readings, where it had only the thresholded one.
- **arh-vmh-me-structural:** extended the quote to cover the ME connections the statement claims.
- **fig9c-ins-gly-male:** noted that Table S3 gives the male SEM as 0.436, against 0.7 in the Results.

**Still open**
- The n per sex in the Fig 2b and 2c legends differs from the Results (6 or 7).
- The figures could not be viewed, so values shown only in panels are not recorded. These are the wDSC for each nucleus and the edges in Fig 8.
- Several thresholds and rules are not in the paper and are handled as named readings: the ICA map thresholds, what "strong" means, the wDSC formula, and how network-based statistics (NBS) was set up.
