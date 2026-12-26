# Bardsley et al. (2018) from SPARC:139

Tests the findings of [Bardsley et al. (2018)](https://doi.org/10.1038/s41598-018-26651-7) on
[SPARC:139](https://doi.org/10.26275/6b53-usyr), version 3. The dataset holds the results of the paper's RNAseq
comparison of stellate ganglia from spontaneously hypertensive (SHR) and Wistar rats: mean counts per strain, the
DESeq2 table, and the GO and KEGG enrichment tables. It has no per-sample data. The paper's counts for each sample
are in GEO (GSE110197) and are used where single samples are needed.

| Claim | Data | Outcome |
|---|---|---|
| geo-counts-link | with inputs (link) | reproduced |
| sequencing-depth | elsewhere | reproduced |
| table1-mapping-rate | elsewhere | reproduced (assumption) |
| figs1b-pca | elsewhere | reproduced |
| table2-sympathetic-markers-high | dataset | reproduced |
| table2-markers-not-different | dataset | reproduced |
| adrenergic-genes-high | dataset | reproduced |
| deg-count | dataset | reproduced |
| deg-direction | dataset | reproduced |
| fig2c-strains-separate | elsewhere | reproduced |
| glial-fibroblast-markers | with inputs | reproduced |
| go-extracellular-ligand-gated | with inputs | reproduced |
| go-phosphoric-ester-hydrolase | with inputs | reproduced (assumption) |
| phosphatases-most-affected | with inputs | reproduced (assumption) |
| go-other-mf-groups | with inputs | reproduced (assumption) |
| go-cellular-component | with inputs | reproduced (assumption) |
| go-no-biological-process | with inputs | reproduced |
| ligand-gated-channel-genes-changed | dataset | reproduced |
| b2m-unchanged | dataset | reproduced |
| pde-genes-changed | dataset | reproduced |
| cgmp-pkg-genes-down | dataset | reproduced |
| prkar1a-down | dataset | reproduced |
| cvd-genes-changed | dataset | reproduced |
| kegg-pathways | with inputs | partially reproduced (assumption) |
| fig6b-shared-glutamate-genes | with inputs | reproduced |
| glutamate-genes-most-represented | with inputs | reproduced |
| fig4b-qpcr-confirms-trends | dataset | blocked: data missing |
| fig4b-qpcr-four-significant | dataset | blocked: data missing |
| fig4c-human-expression | dataset | blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

An outcome marked as an assumption rests on a choice the paper does not state. The reasons, the differences from the
paper's method and the findings about the dataset are in
[`attempts/bardsley-2018-01.yaml`](../../attempts/bardsley-2018-01.yaml).

Checks made on the data: the strain means, base means, fold changes and p-values of the tables agree with each other;
the sign of the fold changes is that of the strain means; the samples match those in GEO by accession, name and strain; the DESeq2 table and the GO
tables are reproduced from the GEO counts and the annotation of April 2017.

- `reproduce_bardsley_2018.ipynb`: the analysis. It takes about a minute, and prints the time at its end.
- `stellate.py`: loading the files, and Python versions of the steps used from tximport 1.4.0, DESeq2 1.16.1 (two
  groups, with transcript length offsets) and clusterProfiler 3.4.4. Other notebooks can import it.
