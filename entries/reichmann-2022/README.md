# Reichmann, Pilic, Trajanoski & Norton (2022) from EBRAINS VTP5-8J9

Tests the findings of [Reichmann et al. (2022)](https://doi.org/10.1186/s12915-022-01298-z) on
[EBRAINS VTP5-8J9](https://doi.org/10.25493/VTP5-8J9), version v1, which holds the raw paired-end
RNAseq reads of 48 zebrafish brains (181.5 GB) and four sample sheets. It holds no count tables,
and aligning the reads does not fit the run, so the 30 claims on sequencing depth and gene
expression are blocked as too large. The 14 behavioural and morphometric claims are tested on the
paper's Additional file 2.

| Claim | Outcome |
|---|---|
| Sequencing depth and gene expression: DEGs, PCA, clustering, DAVID, WGCNA, qPCR comparison (30 claims) | Blocked: too large |
| Cohort 1 HAZ and LAZ behave alike in the 1 h mirror test | Reproduced |
| Cohort 2 HAZ and LAZ differ extremely in mirror interaction, sexes alike | Reproduced |
| F0 aggression ranges from 0 to 178.06 s, with no sex difference | Not reproduced |
| The 10 most aggressive F0 fish exceed the 10 least aggressive | Reproduced |
| Juvenile HAZ more aggressive in F1, F3 and F4, not F2 | Reproduced |
| Adult HAZ more aggressive in F1 to F4 | Reproduced |
| HAZ aggression rises over generations, LAZ stable or rising | Reproduced (rests on an assumption) |
| F4 HAZ more aggressive in the 1 h test, locomotion alike | Reproduced |
| HAZ spend more time in the top zone in F3 and F4, not F1 and F2 | Reproduced |
| Aggression and time in the top zone correlate negatively in HAZ in F3 and F4 | Not reproduced |
| HAZ and LAZ alike in open field, shoaling, social and boldness tests | Reproduced |
| HAZ are larger | Reproduced |
| HAZ have darker 2D stripes and differ in X1V and X1D interstripe widths | Not reproduced (rests on an assumption) |
| Sex differences in stripes and anal fin | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The F0 sex comparison finds a difference (Mann-Whitney P = 0.040) on the 39 fish of Additional
file 2; the paper states 40, and with the missing male at 14.5 s or less the difference is not
significant. The HAZ correlations in F3 and F4 are significant but positive, as the paper's reading
(aggressive HAZ are less anxious) implies, where its text says negative.
HAZ have the higher 2D stripe grayscale values; the dorsal stripes (1D and 2D) score far below
the whole body, so higher values were taken as lighter and HAZ 2D stripes as lighter, against the
paper's "darker". The 2V stripe panel (S9h) scores above the whole body, which weakens this
inference. The paper does not state the scale, so this rests on an assumption. Additional file 2 also holds the paper's
RNAseq tables, including normalized counts for cohort 2; they are not used, as the claims file
has the RNAseq claims use the dataset, and this is asked of a reader.

Checks made on the dataset: the file list against the descriptor (48 samples, a read 1 and a read
2 file each, two sequencing batches on one flowcell lane each), 150 bp reads with paired headers in the first records of every file (every read of the
smallest sample, F0_LAZ7, so that sample's files are untrimmed),
no two samples sharing reads at the start of their files, every sample sheet row matched to a
FASTQ pair, and the batch 1 sample sheet's mirror times equal to the paper's Additional file 2.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/reichmann-2022-01.yaml`](../../attempts/reichmann-2022-01.yaml).

- `reproduce_reichmann_2022.ipynb`: the analysis. It takes about three minutes, most of it reading
  the heads of the FASTQ files, timing the stream and reading the smallest sample in full.
- `mirror.py`: listing and reading the dataset's files, reading Additional file 2, and the
  paper's tests (Mann-Whitney U, two-way ANOVA with Tukey, Pearson). Other notebooks on this
  dataset can import it.
