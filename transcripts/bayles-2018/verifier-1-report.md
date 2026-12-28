# Verification report, round 1: Bayles et al. 2018, SPARC:208 v4

The claims file has 35 claims. The notebook tests 21 and blocks 14. `docs/` (protocol and archive page) and the attempt record were not in the directory, so I worked from the instructions given. I did not re-run the notebook or download any data file.

## A. Outcomes

### Tested claims

| Claim | My outcome | Reason |
|---|---|---|
| gene-filter-counts | partially_reproduced | Ensembl 86 has 48795 genes, an exact match (cell 24). The 19638 is the row count of a table that was already filtered. The filter removes 0 of those rows, which is consistent but does not recompute the number. The removed genes' counts are not deposited. |
| figs1-scg-normalization | reproduced | The largest factor difference is 0.0177, against a bound of 0.022 (cell 26). The 12 factor pairs match the points in the Figure S1 image. The bound is an assumption of the claims file. |
| fig1-sympathetic-genes-high | partially_reproduced | 8 of 10 genes are in the top 100 in both sexes. Gch1 (ranks 329 and 264) and Npy (155 and 135) are not (cell 28). This rests on the assumed cut of 100. |
| noradrenergic-genes-no-sex-difference | reproduced | None of the 7 genes has FDR < 0.05. The smallest is 0.385 (cell 30). |
| top100-genes-same-in-sexes | reproduced | The overlap is 94 of 100 under both readings, against an assumed threshold of 90 (cell 32). |
| sry-not-detected | reproduced | Reading (b) holds: Sry is in the annotation and absent from the retained table (cell 34). Reading (a), zero reads, cannot be tested, and the counts per sample cannot be reported. |
| fig2-mds-separates-sexes | reproduced | A line separates the sexes under both readings, and neither dimension does so alone (cell 36). Only 1.3% and 1.9% of six-and-six splits are separable. |
| de-counts-fdr05 | reproduced | 12 and 9 genes, exact (cell 38). |
| de-counts-fdr20 | reproduced | 70 and 34 genes, exact (cell 40). |
| table3-gene-list | partially_reproduced | All 21 genes are significant, but only 15 of 19 values are within tolerance. Ntrk3/Mitf and 5530601H04Rik/Tcfl5 are exchanged in the printed table. Xist/Ddx3y fit reading (b) (cell 42). |
| table3-sex-chromosomes-and-autosomes | reproduced | 12 genes are on X or Y and 9 on autosomes. The ten smallest p-values are all on X or Y (cell 44). |
| top8-largest-fold | reproduced | The same eight genes appear under both readings (cell 46). |
| table1-right-atrium-dhpg-ach | partially_reproduced (assumed) | Without the red-marked values, DHPG p = 0.015 and ACh p = 0.132, with all four means within tolerance (cell 51). The outcome depends on exclusions; see problem 1. |
| dhpg-right-over-left-atrium-females | reproduced (assumed) | Unpaired p = 0.0095 without the marked values (4 against 6 mice); paired p = 0.09. With all values, p = 0.108 and 0.137, which is not_reproduced (cell 53). |
| table1-other-cardiac-no-sex-difference | reproduced | 0 of 10 comparisons have p < 0.05, the smallest being 0.083. All means are within the SD of Table 1 (cell 55). None of these cells is red-marked. |
| dhpg-ne-ratio-atria-ventricles | reproduced (assumed) | Without the marked values, readings (a) and (b) hold in both sexes, paired and unpaired. With all values only females pass (male p = 0.159), which is partially_reproduced (cell 57). |
| combined-atria-higher-in-females | reproduced (assumed, fragile) | Reading (b) gives NE 0.029, DHPG 0.0065, ACh 0.010, and reading (c) also passes. Reading (a) fails. With all values DHPG fails, which is partially_reproduced (cell 59). |
| table2-stellate-no-differences | reproduced | 0 of 16 comparisons have p < 0.05, the smallest being 0.185. Left NE in males is 55.2, outside 61.1 ± 3.7, but the criterion decides on p (cell 61). |
| stellate-dopamine-dopac-detected | reproduced | All 24 values of each are far above 0.05 pmol, with a minimum of 3.48 (cell 63). |
| stellate-no-dhpg | reproduced | All 24 entries read "ND" (cell 65). |
| figs2-subtype-genes | partially_reproduced | All six directions match, but Enc1 has p = 0.064, so 5 of 6 pass (cell 48). Log-CPM would give 6 of 6, but the criterion specifies normalized counts. |

### Blocked claims

I listed the version 4 files through the Pennsieve API. The list matches cell 3.

| Claim | My outcome | Could any part be tested? |
|---|---|---|
| body-weight-sex | blocked, data_missing | No weight file is listed. Cell 19 says no sheet holds weights. |
| rnaseq-depth-and-mapping | blocked, too_large | Partly. ENA lists single-end runs averaging 69.8 M reads over 12 and 71.4 M over 13, both outside 60 ± 6. If "raw reads" means the SRA reads, the claim's first value already fails. The 82% and 11% need an alignment. |
| expression-matches-younger-mice | blocked, methods_underspecified | Sheet 4 is shown unjudged, as the claims file allows. |
| no-pathway-enrichment | blocked, methods_underspecified | No enrichment output is deposited. The optional unjudged Panther test was not run. |
| fig3-qpcr-higher-in-females, fig3-qpcr-higher-in-males, fig3-th-no-sex-difference | blocked, data_missing | There are no per-animal values. Bars and SEMs could be read from `Figure_3.tif`, but that only re-reads the published figure. |
| discussion-tcfl5-twofold-male | blocked, data_missing | A ratio of bar heights could be read from `Figure_3.tif`, with the same limit. |
| qpcr-agrees-with-rnaseq | blocked, data_missing | Only the RNAseq half. Its signs match the text's qPCR directions in 7 of 7 genes (cell 72). |
| fig4-scg-sex-differences, fig4-scg-no-difference-others, fig4-scg-lower-expression, slc18a1-ntrk3-similar-in-ganglia | blocked, data_missing | As for Figure 3, using `Figure_4.tif`. |
| heart-no-dopamine-dopac | blocked, data_missing | The heart sheets have no such column. The criterion says absence alone is not a test. |

## B. Problems

1. **[affects a conclusion]** `values`, cells 51, 53, 57 and 59: outcomes depend on which values are left out.
   - The notebook departs from note O6 by dropping three red-marked DHPG values. It states this and shows both versions.
   - I find the choice reasonable. The workbook says "RED text = outlier", the paper gives n = 4–6, and the exclusion recovers the printed DHPG means.
   - table1-right-atrium-dhpg-ach takes three different outcomes. It is not_reproduced with all values and partially_reproduced without the marked ones. It is reproduced if male mouse 3's unmarked ACh is also dropped (p = 0.040).
   - That ACh value is the highest among males (about 11.1), and the paper's significance depends on its undisclosed removal. This belongs in the outcome's reason.

2. **[affects a conclusion]** Cell 59: the combined-atria result also depends on complete cases. Dropping a mouse's marked right atrium also discards its left atrium, leaving DHPG n = 5 and 4. With one atrium allowed, DHPG p is 0.247 and 0.298. The criterion's wording supports using both atria, but the result is weak.

3. **[affects a conclusion]** Cell 24: the retained-gene count is circular. The filter runs on a table that already passed it, with library sizes summed over retained genes only. The "0.1 CPM keeps 19638" line cannot come out otherwise and is not evidence.

4. **[does not affect a conclusion]** Cells 0 and 5: the introduction says four cells are red, including one ratio, but the output lists three. `_COLUMNS` does not load the ratio column, so the fourth is never identified. If it belongs to a sample other than the three excluded, the ratio test in cell 57 ignores an author-marked outlier. The p-values for readings (a) and (b) are small enough that a change is unlikely.

5. **[does not affect a conclusion]** Cells 14 and 49: the notebook says Table 1 implies male mouse 3's right atrial NE was left out, but cell 14 shows this only for ACh. My back-calculation from rounded outputs supports it: about 4.74 ± 2.28 without the mouse, against 4.8 ± 2.3 printed and 4.95 ± 2.10 with all six.

6. **[does not affect a conclusion]** Cells 10 and 11: four sample pairs share catecholamine measurements, which is a real data-integrity problem. The affected ventricle, ratio and stellate tests were repeated without them and hold under at least one reading. The statement that other pairs agree "at best to about 1 in 1000" is not shown. Two further pairs fall within 1e-3 and are not printed.

7. **[does not affect a conclusion]** Cell 26: the output contains an unstated finding. Factors computed without the pool, but with sMST5 as TMM reference, match the deposited ones to 0.0003. The with/without difference is therefore almost entirely a change of reference sample.

8. **[does not affect a conclusion]** Cell 32: Sheet 2 lists 101 and 102 genes for a "top 100", with 96 shared, against 94 computed. The notebook does not explain this.

9. **[does not affect a conclusion]** Cell 69: the block for size considers only a full alignment. A read subsample with a sparse STAR index might estimate the 82% and 11% within the runner's memory. I did not test this.

10. **[does not affect a conclusion]** Cell 8: "the files the analysis uses are the same in all four versions" was checked for five files. Cell 1 reads nine.

11. **[does not affect a conclusion]** Claims file, O6: "all values present are used" fits poorly with Table 1's n = 4–6, which implies that values were left out. I found no other misreading that changes an outcome.

**Code checks that passed**
- On synthetic counts, `tmm` recovered known scaling within 0.6%. `voom_limma` gave a null p < 0.05 rate of 0.050 and a fold-change correlation of 0.99.
- `mds`, `low_count`, `values` and `t_unpaired` behaved as expected.
- On the real data, the limma port matches the deposited log2FC, p and FDR to about 1e-5 (cell 21).
- Units and header columns match the sheets. There is no train/test step.

## C. What I could not check

- **The fourth red cell.** Printing its address and sample, and the cell 57 tests without it, would settle problem 4.
- **Whether 19638 follows from the filter.** This needs the 48795-gene raw count table, which is not deposited. Printing how far library sizes could grow before a retained gene fails would give a partial check.
- **SCG pool readings.** Reading (b) of O1 and the with-pool factors from raw counts need the pool's counts, which are not deposited.
- **Sry reads per sample.** These need the unfiltered counts.
- **The two looser matching pairs.** Printing the output of `shared_measurements(neuro, 1e-3)` would show them.
- **Male mouse 3's NE.** A line for it in cell 14 would confirm my back-calculation.
- **Workbook contents.** Font colours, headers and missing columns are taken from the notebook's outputs.
- **Protocol compliance and recorded outcomes.** `docs/protocol.md`, the archive page and the attempt record were not supplied.
