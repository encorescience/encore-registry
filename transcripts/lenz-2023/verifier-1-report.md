**A. Outcomes** (26 claims in the claims file, all tested: 25 reproduced, 1 not reproduced, 0 blocked)

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-scl-microglia-increase | reproduced, only on reading (b) | Corrected for 2 pairs, sor/pcl/rad p = 0.040/0.016/0.003 (cell 10). With 3 pairs sor is p = 0.061, which would be partially reproduced. The authors' stored sheets use 2 pairs (cell 6). |
| fig1b-ecl-microglia-increase-lcm | reproduced | 268.9 vs 119.8 per mm², p = 0.0005 (a) and 0.0004 (b) (cell 11). |
| fig1b-microglia-unchanged-elsewhere | reproduced | 0 of 4 comparisons significant under either reading (cell 12). SCL in lcm is still +71 per mm² (+59%) with n = 7 and 9, so this is weak evidence of no change. |
| fig2b-scl-asymmetric-degeneration | reproduced | sor p = 1.8e-6 and rad p = 1.8e-4, means higher (cell 17). Counts only; the share could not be run. |
| fig2b-ecl-asymmetric-degeneration-lcm | reproduced | 24 vs 0.4 boutons per image, p = 3.7e-6 (cell 18). Counts only. |
| fig2b-asymmetric-unaffected-elsewhere | reproduced | All three p ≥ 0.95 under (a) (cell 19). |
| fig2c-symmetric-unaffected | reproduced | Smallest p = 0.34 under (a) (cell 20). Only 4 of 107 values are non-zero. |
| fig3c-control-stable-rad-lcm | reproduced | rad p = 0.87/0.73 and lcm p = 0.073/0.095, normalized/raw (cell 23). lcm falls by 7–8% and is close to the threshold. |
| fig3c-control-increase-sor | reproduced | +5.1%, p = 0.032 normalized; +4.3%, p = 0.039 raw (cell 24). The stricter reading holds. |
| fig3c-spine-loss-all-layers | reproduced | 6 of 6 tests significant with a decrease, on both raw and normalized data (cell 25). |
| fig3c-rad-scl-stronger-than-ecl | reproduced, only on reading (a) | Normalized p = 0.0166, matching the paper's 0.02. Raw p = 0.17 (cell 26). |
| fig3c-lcm-only-ecl-below-control | reproduced, only on reading (a) | Normalized ECL p = 0.041 and SCL p = 0.48. Raw ECL p = 0.21 would be not reproduced (cell 27). |
| fig4c-deg-overlap | reproduced | 1988/870/810, exact (cell 31). This recounts the deposited DESeq2 output; it is not a new analysis. |
| fig4d-no-discordant-genes | reproduced | 0 of 1988 genes have opposite signs (cell 32). |
| fig4e-common-mitochondrial-oxidative | reproduced on the default background | Both kinds of term are present under (a) and (b) (cell 36). On background (ii), "annotated" gives no oxidative term (partial), while "all" gives both kinds. |
| fig4f-synapse-terms-ecl-only | reproduced on the default background only | ECL-only has 4 synapse terms shown and 7 in all; SCL-only has 0 (cell 38). On background (ii) ECL-only has none, which would be not reproduced. |
| fig4f-oxidative-terms-scl | reproduced on the default background only | One term, "oxidoreductase complex", p = 4.4e-5 (cell 40). None on background (ii). |
| figs1-synapse-terms-both | reproduced, only on default background and all terms | 7 (SCL) and 9 (ECL) synapse terms (cells 34, 42). None among the TOP-6 terms, and none on background (ii). |
| fig5cd-ecl-sepsc-increase | reproduced | All four measures higher, largest p = 0.0085 (a) (cell 45). |
| fig5cd-scl-sepsc-unchanged | reproduced | All p = 1 under (a) and ≥ 0.74 under (b) (cell 46). |
| fig6bc-ca3-silencing-no-change | reproduced | p = 0.27, 0.087, 0.11 and 0.62 (cell 51). |
| fig6c-ca3-amplitude-frequency-no-change | **not reproduced** | The criterion makes the pooled variance decide, and the 15 pA bin has p = 0.031 (cell 54). With each bin's own variance, the authors' stored choice, no bin is significant (smallest p = 0.74). See B1. |
| fig6ef-ec-silencing-mepsc-increase | reproduced | All four higher, largest p = 0.018 (cell 52). |
| fig6f-ec-amplitude-frequency | reproduced | 18 bins (pooled) or 2 bins (own variance) significant, all with CNO higher (cell 55). |
| fig7b-oxrna-increase-all-layers | reproduced | 6 of 6 comparisons, largest p = 0.0035 (cell 62). With one value per presumed culture, 3 of 6. |
| fig7b-oxrna-rad-scl-above-ecl | reproduced | p = 0.033 on visual fields (cell 63). With one value per presumed culture, p = 0.83. |

**B. Problems**

1. **[affects a conclusion]** fig6c, cells 54 and 57, `rm_anova`; also the claims file.
   - The outcome turns on the variance used by Sidak's test. The stored CA3 p-values (0.94 and 0.74) match each bin's own variance, so the failure does not contradict the test the authors ran.
   - The claims file calls pooled variance the standard choice. That is doubtful here, because bin variances run from zero in empty bins to large near 15 pA. In my own synthetic null data with such bins, the pooled test gave at least one false positive in about 29% of 500 runs, against 1% with own variance. This is illustrative, not fitted to the data.
   - The conclusion should state the criterion's outcome and this caveat together.
2. **[affects a conclusion]** The authors used different variances for the two arms of Figure 6: pooled for EC, own for CA3 (cells 56–57). The paper does not say so. With one rule for both arms, pooled gives EC 18 and CA3 1 significant bins; own gives EC 2 and CA3 0. The contrast between arms survives, but "no significant differences" for CA3 depends on the choice.
3. **[affects a conclusion]** Enrichment background, cells 33–34. The two Figure 4F claims and figs1 hold only on g:Profiler's default background.
   - Inferring that the authors used the default is reasonable: the paper mentions no custom background, and (ii) gives no 4F terms.
   - It identifies what the authors probably did, not that the enrichment is sound. Against genes expressed in this tissue, the synaptic enrichment disappears. The conclusions must say so.
4. **[affects a conclusion]** figs1, cell 42. Cell 33 argues for the background but gives no reason for preferring "all significant terms" over "TOP-6". The outcome depends on this, and the legend of Figure S1 is unavailable.
5. **[affects a conclusion]** fig1b-scl, cell 10. The claims file calls the 3-pair reading the best supported by the paper; the stored sheets show 2 pairs for Figure 1. The reproduction in sor rests on that evidence. The authors also ranked all layers in one test (cell 14, sor p = 0.025), which the legend does not say.
6. **[affects a conclusion]** fig3c-rad and fig3c-lcm, cells 26–29. Both hold only for normalized density. The stored "absolute" endpoint sheets for sor and lcm were actually run on the normalized tables, so the deposit has no raw endpoint test for lcm. The notebook's raw result (p = 0.21) is new information.
7. **[does not affect a conclusion]** Pseudoreplication, cells 47–48 and 61–63. Cells, fields, segments and images are treated as independent, as in the paper. The oxRNA culture breakdown relies on a guessed order of fields. The notebook labels it as a guess, and it should not decide an outcome.
8. **[does not affect a conclusion]** fig4f-oxidative, cell 40. The only match is a cellular-component term next to respiratory-chain terms. It meets the "oxid" name rule but is thin support for "oxidative modifications".
9. **[does not affect a conclusion]** Cells 2, 4 and 15 say groups, units and counts were checked against the README. The code only hashes the README and never prints it.
10. **[does not affect a conclusion]** Cell 30 takes the 150-count filter as already applied, without checking. I checked Supplementary Tables S1 and S2: the minimum base means are 150.02 and 150.05. Their gene sets equal S3, S4 and S5 exactly.
11. **[does not affect a conclusion]** g:Profiler build 14312d5d was used where the paper names bf42210. The notebook discloses this.
12. **[does not affect a conclusion]** `top6` filters by term size before ranking. Ranking first would leave almost no GO terms, so the notebook's order is the sensible one, but it is not stated as a choice.
13. **[does not affect a conclusion]** Cell 59. Seven cells have bins summing to over 10% less than their stated frequency. Rescaling leaves the pattern unchanged (CA3 1 and 0 bins, EC 17 and 2).

Code checks:
- `wilcoxon`, `mannwhitney`, `dunn` and `rm_anova` matched independent calculations on synthetic data. This included ties for Wilcoxon and Dunn, and unequal groups for the ANOVA.
- Results come from the loaded files or the g:Profiler response. The paper's numbers appear only as comparison values.
- There is no training/test split, so no leakage question. The paper states no chance level.
- I found no misreading of the paper in the claims file, apart from the debatable "standard choice" in B1.

**C. What I could not check**

- **Blocked claims:** the notebook has none. Dryad's file list for 234802 shows seven Prism files and a README, with digests identical to 227087.
- **Share of degenerating synapses (Figure 2, reading ii):** the notebook says the files hold no total synapse counts. The file list and table titles fit that, but I did not open the files. Printing every table and column title would settle it.
- **README statements** on units and "count per image": printing the README would have let me check them.
- **Parsing of the Prism files:** I did not download the data, so I relied on the n values, ranges and matches to the stored p-values. Printing the first rows of each table would help.
- **Stored-sheet parsing** (`stored_sheets`, `stored_sphericity`) reads an undocumented binary format. The sphericity reading is supported by the p-value match in cell 57. Printing the raw items of the two ANOVA sheets would confirm it.
- **Terms shown in Figures 4E, 4F and S1, and the significance stars:** no figure images or Figure S1 legend were supplied.
- **Culture-level results:** the notebook reports no culture labels in the tables.
- **DESeq2 itself:** it was not rerun; the reads are in GEO (GSE223096), not in this deposit.
- **`docs/protocol.md` and `docs/archives/`** were not in the directory, so I followed the instructions in the request.
- **Enrichment:** I re-queried g:Profiler's archive for the default background only, using the published gene lists. The significant-term counts matched cell 34. I did not repeat background (ii).
