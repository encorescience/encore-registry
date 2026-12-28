I wrote `claims/bardsley-2018.yaml` with 28 claims, and all 28 quotes match the paper word for word. The checker still exits non-zero on 7 p-values, only because it doesn't recognise how the paper prints them (`2.90 × 10⁻³`, `1.13E-03`). I confirmed each by reading and listed them in the file's header.

**Text read**
- I read the Europe PMC open-access full text (PMC5988725): main text, legends, Tables 1 and 2, and Methods.
- I also read the extracted text of the supplement: Fig. S1 and Tables S1 to S3.
- The paper links no analysis code.

**Claims**

| | Number |
|---|---|
| Claims | 28 |
| With a quote | 28 |
| With statistics | 9 (23 p-values) |
| With expected values | 11 |
| With a criterion | 28 |
| Needing outside annotation (`with_inputs`, GO or KEGG) | 9 |

**Details the paper leaves open, with the readings named**
- **DESeq2 filtering:** results at the default alpha of 0.1, or at 0.05.
- **"Mean Counts" in Table 2:** normalised or unnormalised counts.
- **Enrichment background:** all annotated genes, or only the genes tested.
- **GO and KEGG release:** not stated, so use the nearest one obtainable and name it.
- **KEGG cut-off:** unadjusted p < 0.01 with q < 0.05, or adjusted p < 0.05. The stated 0.01 can't apply to adjusted p, because reported pathways reach 0.0286.
- **qRT-PCR t-test scale:** ΔCT, log2 fold change or linear amount.
- **Set out within single claims:**
  - the mapping-rate test
  - the PCA transformation and genes
  - the clustering scale and distance
  - what counts as "high", "detected" or "present in human"
  - how phosphatases are classed
  - how "most heavily over-represented" is measured

**Contradictions in the paper**
- **Direction of change:** the Results say about 55% of the 776 genes are up in SHR, but the Fig. 2 legend says 353 up and 423 down. Both are named as readings.
- **Read depth:** "~22 million reads per sample" fits reads per lane, not the stated total of 345 million over eight samples.
- **Pde11a:** the text places it in GO:0042578, but Table S1 doesn't list it there.
- **Neuroactive ligand-receptor pathway:** the text and Table S3 give different IDs and p-values. I followed the table.

**Missing**
- **Main figure images:** these were not supplied, so values printed only in figures have no expected numbers. That covers the top 20 genes (no claim written), the fold changes in Figs. 4b and 5b, and the human expression in Fig. 4c.
- **Bold markers in Table 2:** the text loses the bold, so that claim rests on the four markers named in the prose.
- **Reference 76:** the Methods cite it for further methodology, but it was not supplied and the reference list is empty.

**Dataset exposure:** while checking the archive title in `targets/sparc.json`, I also saw one derivative file's name and size. I opened no data files, and nothing in the claims was chosen from it. The header says so.
