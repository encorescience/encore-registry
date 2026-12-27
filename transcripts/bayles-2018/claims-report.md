I wrote `claims/bayles-2018.yaml` with 35 claims, and the checker reports 0 problems. All 35 have a quote and a criterion, 7 have statistics (18 p-values), and 10 have expected values. Two of the claims have no testable criterion in the paper (listed under "What is missing").

## Text read
- **Main text:** the version of record from Europe PMC (PMC5997635), including Methods, Tables 1 to 3 and legends.
- **Supplement:** the Supplementary Information docx (MOESM1). I also viewed the images of Figures S1 and S2.
- **Code:** the paper links to no analysis code.
- **Outside the paper:** one web search on the 2019 correction noted in the text. It is a [Publisher Correction](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6592886/) that restored missing supplementary files; I read only the search extract.

## What is missing
- **Supplementary Dataset (workbook):** it holds the all-gene statistics, the top 100 genes, the comparison with younger mice and the subtype genes. I judged that writing the claims did not depend on it, because the reported numbers are in the main text. If you read the stop rule more strictly, supply it and rerun.
- **Images of Figures 1 to 4:** no PDF was supplied and downloads failed. Significance stars per gene in Figures 3 and 4 are therefore recorded only as p < 0.05.
- **Reference list:** it is empty in the text.
- **Claims with no usable criterion:** `expression-matches-younger-mice` has no measure of the match, and `no-pathway-enrichment` has no described test. Both are marked `methods_underspecified`.

## Details the paper leaves open

| Detail | Readings named |
|---|---|
| Pooled SCG (superior cervical ganglia) sample in the model | dropped before voom, or kept as its own group |
| Test for neurochemistry, body weight, and stellate against SCG | Student's t-test, the only one named in the main text; paired and unpaired where animals are shared |
| Scale of the qPCR test | ratio to Gapdh, or delta Ct |
| Genes used for the MDS plot | limma's top 500 default, or all retained genes |
| Combining atria, and sides in the DHPG to NE ratio | pooled values, per-animal means, then total content over weight (atria) or side by side (ratio) |
| "Among the most highly expressed" | top 100, or top 10% |
| "Almost identical" top 100 lists | overlap of at least 90, ranked by mean CPM or mean log CPM |
| Animals averaged for body weight; samples for read depth | sequenced set or all animals; with or without the SCG pool |
| Sry "not detected" | zero reads, or removed by the low-count filter |

The FDR method is taken as Benjamini-Hochberg, which matches Table 3. The top 10% cut, the overlap of 90, the Figure S1 bound of 0.022 and the partial-outcome rules are my assumptions, and the file says so.

## Inconsistencies in the paper
- **Table 3 signs:** Xist and Ddx3y have signs that contradict the table's own convention. Three readings are named.
- **Tcfl5 direction:** it is higher in females by RNAseq but higher in males by qPCR, so `qpcr-agrees-with-rnaseq` may not fully reproduce.
- **Tcfl5 in the SCG:** it is about 2000-fold lower in the Results and about 1000-fold lower in the Discussion. Both are accepted.
- **Figure S2 stars:** those for Ret and Enc1 look too strong for a t-test on the plotted points.
