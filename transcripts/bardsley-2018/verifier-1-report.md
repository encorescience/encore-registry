## A. Outcomes

There are 29 claims in the claims file: 26 tested and 3 blocked. My outcomes are 24 reproduced, 2 partially reproduced, 0 not reproduced and 3 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| geo-counts-link | reproduced | 8 of 8 samples match. 99.5% of genes match, and 100.0% of matched genes with counts are within 1% (cell 10). Cell 10's sample check is weak (B3), but I confirmed the mapping on GEO. |
| sequencing-depth | reproduced | The total is 345.6 M. The mean per sample and lane is 21.6 M, which fits reading (b). The paper's "per sample" wording is wrong: that mean is 43.2 M (cell 12). |
| table1-mapping-rate | reproduced | The mean rate is 74.75%, t-test p = 0.108, Mann-Whitney p = 0.200 (cell 14). With n = 4 per strain, the 4.4-point difference has a 95% CI of −1.3 to 10.1, so this is weak evidence of no difference. |
| figs1b-pca | reproduced | rlog with the top 500 genes gives 50.0% and 24.3%. VST also passes, at 51.1% and 22.7% (cell 16). log2(n+1) and all-gene readings fail, but the criterion needs only one reading. |
| table2-sympathetic-markers-high | reproduced | Dbh ranks 5 and 6, and Npy ranks 14 and 13. The four means equal the paper's, and both top-30 lists match in order (cell 19). |
| table2-markers-not-different | reproduced | Adjusted p for Dbh, Npy, Th and Snap25 is 0.345, 0.561, 0.593 and 0.498 (cell 21). |
| adrenergic-genes-high | reproduced | Readings (a) and (b) both hold on both scales. Slc6a2 ranks 264 and 200 on the normalised scale (cell 23). |
| deg-count | reproduced | 768 genes at alpha 0.1 and exactly 776 at alpha 0.05 (cell 25). |
| deg-direction | reproduced | 353 up and 423 down, exactly the Figure 2 legend. The Results' "55% up" is contradicted (cell 27). |
| fig2c-strains-separate | reproduced | All 12 combinations separate the strains (cell 29). This is expected, because the genes were selected for differing. |
| glial-fibroblast-markers | reproduced | The smallest per-sample counts are Vim 4968 and Gfap 197 (cell 31). |
| go-extracellular-ligand-gated | reproduced | 15 of 15 genes, adjusted p 3.01e-5, ranked first under every variant (cell 36). |
| go-phosphoric-ester-hydrolase | reproduced | Second in rank, largest count, 13 up and 20 down. 270 are unchanged under reading (b); reading (a) gives 304, outside tolerance (cell 38). |
| phosphatases-most-affected | partially_reproduced | GO annotation gives 21 of 33 (64%), but the name match gives 16 of 33 (48%) (cell 40). The criterion takes "the one both give" and they disagree, so "partially" is my judgement. |
| go-other-mf-groups | reproduced | All four groups pass with exact counts on the default background (cell 42). None passes on the tested-gene background. |
| go-cellular-component | reproduced | All five groups pass with exact counts on the default background (cell 44). Only axon part passes on the tested-gene background. |
| go-no-biological-process | reproduced | No group has adjusted p < 0.01; the lowest is 0.0116 (cell 46). This depends on the threshold: 15 groups pass at 0.05. |
| ligand-gated-channel-genes-changed | reproduced | 15 of 15 are significant and 10 of 10 stated directions match (cell 48). Gria3 (0.0491) and Grik2 (0.0478) are borderline. |
| fig4b-qpcr-confirms-trends | blocked (data_missing) | No qPCR data in the archive. |
| fig4b-qpcr-four-significant | blocked (data_missing) | Same. |
| b2m-unchanged | reproduced | Adjusted p is 0.286. Unadjusted p is 0.0485, and the SHR mean is about 22% higher (cell 50), so support for "no difference" is weak. |
| fig4c-human-expression | blocked (data_missing) | No human data in the archive. |
| pde-genes-changed | reproduced | Adjusted p is 0.031, 0.013 and 0.013, all in the stated directions (cell 52). |
| cgmp-pkg-genes-down | reproduced | Adjusted p is 0.0075 and 1.8e-9, both down (cell 54). |
| prkar1a-down | reproduced | log2FC −0.33, adjusted p 0.014 (cell 56). |
| cvd-genes-changed | reproduced | All three have adjusted p < 0.005, and each is listed in deposited KEGG pathways (cell 58). |
| kegg-pathways | partially_reproduced | On the default background with symbol ids, all five pass. Retrograde endocannabinoid signalling has 14 genes against 16 ± 1.6, so its count fails (cell 60). The deposited table matches the paper exactly (cell 61). |
| fig6b-shared-glutamate-genes | reproduced | 10 of 22 genes are shared, the same genes as the paper, including the four glutamate receptor genes (cell 63). |
| glutamate-genes-most-represented | reproduced | Gria1, Gria2 and Gria3 are in all five pathways. The glutamate receptor family has 25 occurrences; the next highest has 4 (cell 65). |

**Blocked claims, checked on the archive.** I browsed the main folders of versions 1 to 3 through the API.
- They hold only the differential expression, GO and KEGG tables, metadata and (from version 2) thumbnails. There is no `primary/` folder.
- Version 3 lists 0 human subject records.
- GEO GSE110197 has only the eight rat RNAseq samples.
- My SPARC searches found no other dataset by Bardsley or Paterson.
- No part of the three claims can be tested. Only the RNAseq side of fig4b exists, and cell 48 already shows it.

## B. Problems

1. **[affects a conclusion] Cell 40, reading (b).** The result depends on a literal match for "phosphatase" in the dataset's `name` column, and it misses a majority by one gene (16 of 33; 17 needed).
   - It counts Enpp3, a pyrophosphatase/phosphodiesterase.
   - It misses lipin 2, myotubularin related protein 1 and Tmem55b. From memory, Tmem55b's newer official name includes "4-phosphatase"; I did not look this up.
   - The notebook should state this fragility. The criterion also gives no outcome for when the readings disagree.

2. **[affects a conclusion] Cells 60–61, KEGG release.** The March 2017 release is not the one the authors used.
   - The background is 8189 genes against 8326. Rno04723 has 104 genes against 155, and rno04924 is absent.
   - The missing genes, Ndufa4l2 and Ndufv3, explain the 14 against 16. The partial outcome therefore reflects the annotation input, not a failure of the paper's result.
   - "Two lowest adjusted p" holds only as a three-way tie with rno04723 (0.00201 each).
   - With Ensembl-derived ids, rno04080 misses adjusted p < 0.05 (0.0506).

3. **[does not affect a conclusion] Cell 10, circular sample match.** It compares `subject_id` with the GEO title, and both come from `samples.xlsx`. `geo_quant` discards the GSM accession, so the match by accession that the criterion asks for is never made. I checked GEO's file list and sample records, and all eight accessions, names and strains agree.

4. **[does not affect a conclusion] Cells 34–46 and 60, background choice (D3).** On the tested-gene background, go-other-mf-groups fails completely and go-cellular-component keeps one group of five. For KEGG, three of five pathways pass with symbol ids and none with Ensembl ids.
   - The default background is well justified for GO: the deposited totals (15722, 17243, 16263) match exactly.
   - The conclusions should still say that these enrichments depend on it.

5. **[does not affect a conclusion] Cell 34, universe for gene set (b).** Set (b) uses alpha 0.05 but is tested against the universe from alpha 0.1 (14240 genes, not 13586). Only variant rows are affected.

6. **[does not affect a conclusion] Main gene list.** GO, KEGG and clustering use the 768-gene list as the main one, although 776 is the paper's number. The GO deposits match the 768 list. Set (b) was run for GO but not for KEGG or fig2c.

7. **[does not affect a conclusion] Cell 29.** 8 of the 768 genes are dropped because their symbols do not match. At least some are date-corrupted symbols (cell 69 lists three significant ones). The cell prints the count but not the reason.

8. **[does not affect a conclusion] Cell 21.** Fth1, a Table 2 gene, has no p-value. The line "Of these at padj < 0.05: []" passes over it without saying it was untested. It is not one of the four deciding markers.

9. **[does not affect a conclusion] Independence.** The differential expression claims read the authors' own results table. Cell 7 mitigates this by recomputing from GEO counts: the Wald statistic correlates at 0.99995, with 762 significant genes against 760. The recomputation still starts from the authors' Salmon output, not from the reads.

10. **[does not affect a conclusion] Claims file.**
    - The `geo-counts-link` criterion was written by the notebook's author, and the second reader's check does not mention it. Its 95% and 1% limits are the author's own.
    - The header treats the missing Pde11a in Supplementary Table 1 as a contradiction. Cell 72 shows "Cyct" and Pde11a share one Ensembl id, so it is a labelling error.
    - I found no misreading of the paper that changes an outcome.

**Helper tests on synthetic data.** I found no errors.
- `deseq2` gave an observed FDR of 5.1% at a 5% target, and 5.4% of null genes had p < 0.05.
- Size factors were recovered within about 1%.
- `bh`, `enrich` (against Fisher's exact test), the Wang similarity and `simplify` with ties all gave the expected values.
- `rlog` and `vst` agree with log2 at high counts.

No model is trained, so train/test leakage does not arise. The paper states no chance levels.

## C. What I could not check

- **Exact agreement of `rlog` and `vst` with R's DESeq2 1.16.1.** The PCA match depends on them. A saved R `rlog` matrix, or its differences from this one, would settle it.
- **The KEGG result under the authors' release.** Rerunning cell 60 with rno04723 set to its later 155-gene membership and the 8326-gene background would show whether the count and ranking are recovered.
- **KEGG and clustering with the 776-gene list.** Add those rows to cells 60 and 29.
- **Which genes the paper calls phosphatases, and which Table 2 markers are in bold.** The figure images and bold formatting were not in the text I read. A per-gene classification with a source for each of the 33 genes would help the first.
- **Salmon quantification from the raw reads.** Neither the notebook nor I ran it. The mapped counts do match Table 1 to within 2 reads.
