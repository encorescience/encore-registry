**A. Outcomes** (36 claims in the claims file: 19 reproduced, 0 partially reproduced, 3 not reproduced, 14 blocked)

Cell numbers are 0-based indices in `reproduce_bayles_2019.ipynb`; "reads" means `reads_bayles_2019.ipynb`.

| Claim | Outcome | Reason |
|---|---|---|
| body-weight-sex | blocked (data_missing) | Cell 7 finds 0 values under body mass. The archive file list has no other weight file. |
| rnaseq-depth-and-mapping | reproduced | Reads cell 6: 74.53 M single reads; 97.3% mapped, 85.2% uniquely mapped (window 84.6 to 103.4). The mapping half is weak evidence (B4). |
| gene-filter-count | reproduced, weakly | Cell 38: all 15977 genes in the table pass the rule, and 0.3 CPM is a count of 7.55. The rejected genes are not deposited, so the rejection step is untested (B2). |
| fig1b-ne-higher-female-ventricles | reproduced | Cell 23: females are higher in all four regions; the largest adjusted p with the pooled error is 0.045 (Sidak) or 0.046 (Bonferroni). The mid region is marginal. |
| fig1b-base-to-apex-gradient | reproduced | Cell 25: under reading (a) the region effect has p = 1.4e-15, and base > mid > apex. The left ventricle alone gives p = 0.0028 (B5). |
| fig1c-right-atrium-ne-ach | reproduced, only at the paper's n = 5 | Cell 27: without Female Rat 3, NE p = 0.0019 and ACh p = 0.026. With all six females, p = 0.19 and 0.65 (B1). |
| fig1c-ne-ach-ratio-unchanged | reproduced | Cell 28: p = 0.84 with 5 females and 0.33 with 6. |
| ne-higher-every-region | reproduced | Cell 30: the female mean is higher in all six regions. The stronger "significantly higher" wording fails for the left atrium (p = 0.20). |
| heart-no-dhpg | not_reproduced | Cells 14 and 32: 7 of 72 heart samples have DHPG above zero (0.013 to 0.130 pmol/mg), and no detection limit is stated. |
| table1-left-stellate-dopac-ratio | reproduced | Cell 35: DOPAC 10.40 and 15.19 (p = 0.026); ratio 17.09 and 13.31 (p = 0.0018). All four means are within tolerance. |
| table1-stellate-no-other-differences | reproduced | Cell 36: the smallest Student p of the six comparisons is 0.086 (left dopamine). Means match Table 1 read as male then female. |
| stellate-no-dhpg | reproduced | Cell 33: all 23 measured ganglia are marked "ND". |
| fig2-mds-separates-sexes | reproduced | Cell 40: a line separates the sexes under both readings, and dimension 1 alone does too. |
| sympathetic-genes-highly-expressed | reproduced | Cell 42: Slc6a2, Dbh, Th and Slc18a2 rank between 2 and 51 in both sexes. |
| top100-genes-same-in-sexes | reproduced | Cell 43: 99 genes are shared under both CPM readings. |
| catecholaminergic-genes-no-difference | reproduced | Cell 52: the smallest FDR is 0.20 (Dbh). |
| neurotransmission-genes-no-difference | not_reproduced | Cell 53: Htr3b has FDR 0.029, and the criterion fails if any gene is significant. Without Htr3b none is. The paper's own Table 2 already conflicts with the sentence. |
| vmat1-low-vmat2-high | not_reproduced | Cell 55: Slc18a1 is 4.04 CPM (all) or 4.69 (females), against 3.5 ± 0.35. Slc18a2 (1620 and 1562) and the direction hold, but partial credit requires both values to hold. |
| de-counts-fdr05 | reproduced | Cell 45: 22 and 20 genes. |
| table2-gene-list | reproduced | Cell 47: 42 of 42 genes are significant, 42 of 42 values are within tolerance, and there are no extra genes. |
| table2-sex-chromosomes-and-autosomes | reproduced | Cell 49: the first twelve are all on X or Y; counts are 16 and 26. |
| autosomal-fold-differences-small | reproduced | Cell 50: the largest autosomal value is 1.005 (Adgrf4). |
| no-pathway-enrichment | blocked (methods_underspecified) | The paper gives no background, annotation sets, correction or threshold. |
| table3-overlap-with-mouse | reproduced | Cell 57: 12214 or 12114 genes in common (12289 ± 1229), and exactly the four named genes are shared under both readings. |
| top-genes-match-earlier-studies | blocked (methods_underspecified) | The paper gives no number of genes, measure or threshold. |
| fig3-qpcr-higher-in-males | blocked (data_missing) | Only an image file is deposited; there are no per-animal qPCR values. |
| fig3-qpcr-higher-in-females | blocked (data_missing) | Same. |
| fig3-th-ret-similar | blocked (data_missing) | Same. The RNA-seq side (cell 52) has FDR 0.99 for Th and 0.46 for Ret. |
| fig3-nr4a2-not-significant | blocked (data_missing) | Same. |
| qpcr-agrees-with-rnaseq | blocked (data_missing) | Only the RNA-seq signs are available (cell 52). |
| fig4-scg-penk-htr3b | blocked (data_missing) | Only an image file is deposited. |
| fig4-scg-no-difference-others | blocked (data_missing) | Same. |
| fig4-scg-th-similar | blocked (data_missing) | Same. |
| fig4-scg-higher-than-stellate | blocked (data_missing) | Same. |
| fig5-th-protein-no-difference | blocked (methods_underspecified) | Cell 60: apex p is 0.047 and 0.033 on grey level, 0.061 and 0.056 on optical density. The verdict depends on a scale the paper does not give. Base and per-heart mean are never significant. |
| sprague-dawley-no-sex-difference | blocked (data_missing) | The paper names no deposit. My SPARC searches (Sprague Dawley, Habecker, infarct norepinephrine) found no such dataset. |

**Archive check of the blocked claims.** The API lists 43 files for version 1.
- **qPCR:** the only qPCR-named files are `PCR_gene_expression_stellate.tif` and `PCR_gene_expression_SCG.tif`. Bar heights could be digitized, but that would re-read the paper's figures, not test them.
- **Body weight, densitometry, enrichment:** no file is named for any of these.
- **Partly testable:** only the TH blots, which the notebook ran.

**B. Problems**

1. **[affects a conclusion]** Cells 12, 26 and 27: the omitted right atrium was identified by matching Figure 1C, so agreement of the means is not independent evidence.
   - The significance of both NE and ACh depends entirely on this omission. Leaving out any other female gives p > 0.2.
   - The choice is reasonable: the legend says n = 5, and one omission matches both means. By my calculation from the printed values, Female Rat 3 also exceeds the two-sided 5% Grubbs limit (1.887) for NE (1.92) and ACh (2.01).
   - The paper reports no exclusion. The claims file is ambiguous: O6 says to use all values, while the criterion says 5 females. The conclusion must state both results.
2. **[affects a conclusion]** Cell 38: the filter test is nearly circular, because the table was already filtered. "15977 pass" shows consistency, not that filtering the full gene set gives 15977. The notebook says so in cell 37; the conclusion should too.
3. **[affects a conclusion]** Cells 59 and 60, `density`: the outcome changes with the intensity scale.
   - Some bands reach grey level 0, so saturation is likely and the volumes are unreliable.
   - The band windows and background positions are the author's own, stated as "standard choices", and their sensitivity was not tested.
   - The per-heart means (0.34 and 0.32 for grey, main band) do not recover Figure 5B (about 0.51 and 0.38). This supports blocked over either verdict.
4. **[does not affect a conclusion]** `reads.py`, reads cell 6: minimap2 replaces STAR, on the first 4000 pairs of each file, not a random sample. The substitution is stated and reasonable. The unique rate passes by only 0.6 points and the tolerance is wide, so this is not a check of the 94% itself.
5. **[does not affect a conclusion]** Cells 23 and 25: the p < 0.0001 region effect needs the right ventricle in the model, although the claimed gradient is within the left ventricle. No sphericity correction is shown. The conclusion should report p = 0.0028 for the left ventricle.
6. **[does not affect a conclusion]** Cells 14 and 32: the seven DHPG values are small (0.2 to 1.8% of NE) and could be integration noise. No chromatogram is deposited to check the 3.2-minute peak. The criterion still gives not_reproduced.
7. **[does not affect a conclusion]** Reads cell 8: with lane as a covariate the counts are 20 and 18, but only 36 of 42 Table 2 genes stay significant, below the 38 required. Sex alone is justified, as it matches the deposited statistics to about 1e-10.
8. **[does not affect a conclusion]** Cell 18: the deposited report describes a different run (14850 genes kept, 19 up and 19 down, 12084 in common with mouse). The notebook prints this without explaining it.
9. **[does not affect a conclusion]** Cell 57: under both main readings, mouse Kdm5c is -0.46, outside -0.52 ± 0.052. The 10-mouse variant matches Table 3 much better (11.62, 10.61, -0.83, -0.53), which suggests the paper used 10 mice. These values are reported only, not judged.
10. **[does not affect a conclusion]** Cells 61 and 62: only the mouse comparison is shown. SPARC:139 (Davis, Bardsley, Paterson; Wistar and SHR stellate RNA-seq) appears to hold the Bardsley data of refs 8 and 9 and is not mentioned. The claim stays blocked for lack of a criterion.
11. **[does not affect a conclusion]** Cell 58 says the files do not state that lane k is the same heart on both blots. The Figure 5 legend partly supports the pairing ("base and apex from the same hearts"), though it does not give lane order.
12. **[does not affect a conclusion]** Cell 20 describes the PCR images but never displays them. The search in cell 19 covers spreadsheets only, not the Word or PDF files.

**Checks that passed**
- `tmm`, `voom` and `limma` match the deposited CPM to 5e-15, log2FC to 1.5e-11 and log10 p to 3e-10 (cells 4 and 45).
- I recomputed the pooled-error t values of `mixed_anova` from the printed SEMs, and they agree.
- The ACh conversion (pmol/mL × 0.3 mL / mg) follows the Methods and reproduces the figure's means.
- Expression sex labels are confirmed by chromosome Y genes.
- No claim involves training and test data.
- I found no place where the claims file misreads the paper, apart from the O6 ambiguity in B1.

**C. What I could not check**

I did not run the helper functions on synthetic inputs, because numpy and scipy are not installed here. I relied on reading the code, the notebook's agreement with deposited values, and hand recalculation.

| Not checked | Output that would allow it |
|---|---|
| That the PCR images hold only bars, with no individual points or values | Display both `.tif` files |
| Whether `DE_gender_RAT.pdf` contains enrichment settings or explains its different gene count | Print its section headings, sample list and any enrichment text |
| Column headers and units of the heart sheets, which `heart` reads by position | Print the first three rows of each heart sheet |
| Any annotation on Female Rat 3, or a detection limit for DHPG | Print all text cells and comments in the HPLC workbook |
| Whether any figure labels were missed when matching genes in S1 to S8 Figs | Print the labels with no match in the expression table |
| Sensitivity of the blot result to window and background, and the extent of saturation | A table of apex p over several windows, and the count of pixels at 0 per band |
| Whether the first 4000 pairs are representative | Mapping rates for a second block from the middle of each file |
