# Bayles et al. (2018) from SPARC dataset 208

Tests the findings of [Bayles et al. (2018)](https://doi.org/10.1038/s41598-018-27306-3) on
[SPARC:208](https://sparc.science/datasets/208), version 4 ([doi:10.26275/etae-2vnq](https://doi.org/10.26275/etae-2vnq)).
The dataset holds the gene counts and differential expression table of 12 left stellate ganglia, and the neurotransmitter
values of 12 other mice.

| Claim | Outcome |
|---|---|
| body-weight-sex | Blocked: data missing |
| rnaseq-depth-and-mapping | Blocked: too large |
| gene-filter-counts | Partially reproduced |
| figs1-scg-normalization | Reproduced, on an assumption |
| fig1-sympathetic-genes-high | Partially reproduced, on an assumption |
| noradrenergic-genes-no-sex-difference | Reproduced |
| top100-genes-same-in-sexes | Reproduced, on an assumption |
| expression-matches-younger-mice | Blocked: methods underspecified |
| sry-not-detected | Reproduced |
| fig2-mds-separates-sexes | Reproduced |
| de-counts-fdr05 | Reproduced |
| de-counts-fdr20 | Reproduced |
| table3-gene-list | Partially reproduced |
| table3-sex-chromosomes-and-autosomes | Reproduced |
| top8-largest-fold | Reproduced |
| no-pathway-enrichment | Blocked: methods underspecified |
| fig3-qpcr-higher-in-females | Blocked: data missing |
| fig3-qpcr-higher-in-males | Blocked: data missing |
| fig3-th-no-sex-difference | Blocked: data missing |
| discussion-tcfl5-twofold-male | Blocked: data missing |
| qpcr-agrees-with-rnaseq | Blocked: data missing |
| fig4-scg-sex-differences | Blocked: data missing |
| fig4-scg-no-difference-others | Blocked: data missing |
| fig4-scg-lower-expression | Blocked: data missing |
| slc18a1-ntrk3-similar-in-ganglia | Blocked: data missing |
| table1-right-atrium-dhpg-ach | Partially reproduced, on an assumption |
| dhpg-right-over-left-atrium-females | Reproduced, on an assumption |
| table1-other-cardiac-no-sex-difference | Reproduced, on an assumption |
| dhpg-ne-ratio-atria-ventricles | Reproduced, on an assumption |
| combined-atria-higher-in-females | Reproduced, on an assumption |
| heart-no-dopamine-dopac | Blocked: data missing |
| table2-stellate-no-differences | Reproduced, on an assumption |
| stellate-dopamine-dopac-detected | Reproduced |
| stellate-no-dhpg | Reproduced |
| figs2-subtype-genes | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from
the paper's method.

The differential expression analysis repeats the authors' table to about five digits, from raw counts to FDR. Table 3 of the paper exchanges
the fold differences of three pairs of genes. In the neurochemistry workbook, four pairs of samples share one catecholamine
measurement. Four outcomes rest on leaving out the values the authors marked as outliers, and all six comparisons of the
neurochemistry on Student's t-test, as the paper names no test for them.

Checks that passed: the sex of each expression sample by Xist and Ddx3y, whole-number counts, the normalized CPM against the
counts, unique gene ids, no repeated expression profile, and the same data files in all four versions of the dataset, by checksum.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bayles-2018-01.yaml`](../../attempts/bayles-2018-01.yaml).

- `reproduce_bayles_2018.ipynb`: the analysis. It takes one to two minutes.
- `stellate.py`: loading the files, and Python versions of TMM, voom with limma, and plotMDS. Other notebooks on this dataset can import it.
