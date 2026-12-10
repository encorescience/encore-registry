I wrote `claims/reichmann-2022.yaml` with 43 claims. The quote checker passes: 43 quotes, 20 statistical values, 0 problems.

**Text read:** the version of record from Europe PMC (PMC9059464, open-access JATS), which has the main text, Methods, figure legends and Declarations. The supplement under `paper/` was:
- Additional file 1: the legends of Figs. S1 to S9 and Tables 4 to 7.
- Additional files 3 to 8: Tables 1 to 3 and 8 to 10. Tables 9 and 10 list the genes of WGCNA module magenta.

The paper links no analysis code. The processing ran on a private Galaxy instance and in R (DESeq2 1.26, DAVID 6.8, WGCNA tutorial), so no repository was read.

**Claims:** 43. Every claim has a quote and a criterion, 26 have expected values and 11 have statistics.
- **23 use the dataset:** the RNAseq claims. These cover read depth, the F0 differentially expressed gene (DEG) count, the PCAs (46% and 48% on PC1), the DEG counts in each cohort and between the sexes, the top DEGs with as3mt first, the overlaps (313 shared, and the 28 and 26 core genes), the 395 and 372 mirror-induced lists, and the DAVID clusters and scores.
- **6 are `with_inputs`:** the qPCR correlation (r = 0.869) and the WGCNA claims. Their trait correlations need each fish's aggression duration, which is in Additional file 2 unless the dataset holds it.
- **14 are `elsewhere`:** all behaviour across generations, anxiety and its correlation, the other behaviour tests, the behaviour of the RNAseq cohorts, and body size and stripes. Their data are in Additional file 2.

**Details the paper leaves open, and the readings named:**
1. **HTSeq strandedness**, if counts must be made from reads: unstranded or stranded. The Methods say only "standard settings".
2. **DESeq2 design:** one run per pairwise comparison, or one run per experiment with a group factor and contrasts. DESeq2 1.26 defaults otherwise (unshrunken fold changes).
3. **The |LFC| > 2 cut:** a filter after the default test, or a test against the threshold (`lfcThreshold = 2`).
4. **Protein-coding only, or all genes,** where the text does not say: the F4 baseline count of 85, the sex comparisons, and Fig. 5.
5. **PCA transformation:** vst or rlog.
6. **Heat-map clustering:** a standard choice (Euclidean distance, complete linkage), with and without row z-scoring.
7. **Which DEGs are "most significant":** ranked by adjusted p, ties broken by raw p. This is a stated standard choice.
8. **WGCNA:**
   - Input: the Results say the cohort 2 DEGs, the Methods say the 50% most variable genes. A 5093-gene module rules out the DEGs, so the main reading is the 24 cohort 2 samples with the 50% most variable genes.
   - Normalization: vst, rlog, or log2 of normalized counts plus 1.
   - Whether zero-count genes are dropped first, and whether the unassigned (grey) module counts among the 18.
   - Module colours are arbitrary labels. Magenta is matched by gene overlap with Tables 9 and 10; dark red and light yellow by their pattern of trait correlations.
9. **DAVID:** version 6.8 is no longer served, so those claims rest on the current release. The background is either the default zebrafish genome or the genes expressed in cohort 2.
10. **Other readings:**
    - Top-25 and top-100 overlaps: genes in both top lists, or one sex's top genes that are DEGs in the other.
    - "Increasing over generations": a rise at every generation, or only F4 above F1. "Stable" is set at within 25%, a choice the paper does not make.
    - Raw read count: read pairs or single reads.

**Missing from what was supplied:**
- **Additional file 2** (MOESM2, the source data). It holds the behaviour, morphometric and qPCR values and each fish's aggression duration.
- **No PDF.** Values printed only inside figure panels could not be read: the r and p of Fig. 2k and 2l, which panels carry which significance stars in Figs. 1 and 2, the Venn diagram counts of Fig. 5, and the module sizes and p-values of Fig. 8a. So the Figs. 1 and 2 claims use p < 0.05 or p < 0.01 as bounds.
- **No sex-difference test is named** for F0 or for Fig. S1. Those criteria use the Mann-Whitney test that the Statistics section gives for two groups.

Nothing was committed. The repository has untracked dotfiles and a `scripts` folder that I did not create and left alone.
