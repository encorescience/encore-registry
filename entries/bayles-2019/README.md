# Bayles et al. (2019) from SPARC dataset 372

Tests the findings of [Bayles et al. (2019)](https://doi.org/10.1371/journal.pone.0218133) on
[SPARC:372](https://sparc.science/datasets/372), version 1 ([doi:10.26275/lcqj-dvpi](https://doi.org/10.26275/lcqj-dvpi)): the
neurochemistry of the heart and stellate ganglia of male and female Wistar Kyoto rats, and RNA-seq of the right stellate ganglion.

| Claim | Outcome |
|---|---|
| rnaseq-depth-and-mapping | reproduced (second notebook) |
| gene-filter-count | reproduced, for the retained genes only |
| fig1b-ne-higher-female-ventricles | reproduced |
| fig1b-base-to-apex-gradient | reproduced |
| fig1c-right-atrium-ne-ach | reproduced with n = 5, on the assumption that Female Rat 3 is the atrium left out; not with all six |
| fig1c-ne-ach-ratio-unchanged | reproduced |
| ne-higher-every-region | reproduced |
| heart-no-dhpg | not reproduced, taking any value above zero as detected |
| table1-left-stellate-dopac-ratio | reproduced |
| table1-stellate-no-other-differences | reproduced |
| stellate-no-dhpg | reproduced |
| fig2-mds-separates-sexes | reproduced |
| sympathetic-genes-highly-expressed | reproduced, with the top 100 as the cut |
| top100-genes-same-in-sexes | reproduced |
| catecholaminergic-genes-no-difference | reproduced |
| neurotransmission-genes-no-difference | not reproduced, for Htr3b alone |
| vmat1-low-vmat2-high | not reproduced, for the Slc18a1 value alone |
| de-counts-fdr05 | reproduced |
| table2-gene-list | reproduced |
| table2-sex-chromosomes-and-autosomes | reproduced |
| autosomal-fold-differences-small | reproduced |
| table3-overlap-with-mouse | reproduced, with the authors' mouse data |
| fig5-th-protein-no-difference | blocked, methods underspecified |
| no-pathway-enrichment, top-genes-match-earlier-studies | blocked, methods underspecified |
| body-weight-sex, sprague-dawley-no-sex-difference | blocked, data missing |
| fig3-qpcr-higher-in-males, fig3-qpcr-higher-in-females, fig3-th-ret-similar, fig3-nr4a2-not-significant, qpcr-agrees-with-rnaseq | blocked, data missing |
| fig4-scg-penk-htr3b, fig4-scg-no-difference-others, fig4-scg-th-similar, fig4-scg-higher-than-stellate | blocked, data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

## Checks made

The deposited CPM follow from the raw counts and TMM, and the deposited statistics from limma with sex alone. Chromosome Y genes
agree with the sex labels of the expression columns. Copies of a table in several files hold the same values. The runs in SRA
follow the order of the expression columns (r = 0.976 between pairs sequenced and reads counted). When the same
bases are unknown in both, the first reads of the files map at the rate of reads from their middle (83.6% and 83.5% over the 12 libraries); read in full, the
first reads map at 97.2%. The HPLC workbook has no comment, exclusion note or detection limit.

## Problems in the dataset

- `sub-Female-Rat-1` is listed as male, and all rats as Wistar with the RRID of the Wistar strain, where the paper and the dataset's title have Wistar Kyoto.
- Six female right atria are deposited and none is marked as excluded; the paper's NE and ACh differences need one left out.
- qPCR values, densitometry and body weights are not in the dataset. qPCR is there as images of two figures.
- Seven heart samples have DHPG above zero, where the paper says none was detected.
- The stellate values are per ganglion and labelled pmol/mg in the table made from them; one right ganglion has no values.
- 22 gene names have become dates, the female RNA-seq samples have no key to the subjects, the neurochemistry sheets are repeated in up to four files, and the analysis report in `docs` describes another run (14850 genes, from other counts).

## Files

- `reproduce_bayles_2019.ipynb`: every claim but one. About a minute.
- `reads_bayles_2019.ipynb`: depth, mapping rate and lanes, from the reads in SRA PRJNA505849. Five to ten minutes, depending on how fast the read archive answers.
- `wky.py`: loading, statistics, limma, MDS and densitometry. `reads.py`: reads and alignment.

The record, with reasons and differences from the paper's method, is
[`attempts/bayles-2019-01.yaml`](../../attempts/bayles-2019-01.yaml).
