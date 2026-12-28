I wrote `claims/connolly-2024.yaml` with 20 claims, and it is ready for the second reader.

**Text read**
- I read the version of record in full (Europe PMC, PMC11296028).
- I also read the supplement, `mmc1.docx` (Supplementary Figure 1, Tables S1 to S5). It is the authors' manuscript with tracked changes, so I kept insertions and ignored deletions, including two superseded versions of Figures 3 and 4.
- There was no PDF, and the paper links no code; it only names SPSS v.27.
- Of the dataset, I read only the archive title and description.

**Counts**

| Claims | Quotes | Inferred | With statistics | With expected values | With a criterion |
|---|---|---|---|---|---|
| 20 | 16 | 4 | 9 (44 p-values) | 10 | 19 |

- **Quotes:** all 16 are found word for word in the paper text.
- **Checker:** run on the paper text alone, it exits with 34 "VALUE NOT FOUND" lines. All are p-values printed only in Tables S2 and S4. With the supplement's extracted text added, it reports 0 problems.

**Details the paper leaves open, with the readings named**
- **What the GEE (the paper's repeated-measures model) clusters on:** animal, hemisphere (GIN only) or block. With only two animals, the overall phase test is singular when clustered by animal.
- **GEE working correlation:** independent (the SPSS 27 default) or exchangeable. The distribution, link and covariance are also unstated and take the SPSS defaults.
- **Seizures crossing a period boundary:** three ways of counting them.
- **Mean duration when a period has no seizures:** zero or missing.
- **What the table means are taken over:** pooled blocks, or animal/hemisphere means.
- **Artifact fluctuation (Supplementary Figure 1):** no measure is given, so two amplitude readings are named. The comparison itself is my stand-in and is marked as a deviation.
- **Other choices of mine:** the ANOVA unit is taken as the block. "Therapeutic effect" is read as a significant decrease during stimulation compared with before. "Partially reproduced" for Tables 1 and 2 means more than half of the means match.

**Missing from the paper**
- There is no seizure detection rule, only manual marking. Without the authors' marks, the seizure claims have no method defined by the paper.
- The number of blocks per setting is not printed.
- The behavior and histology claims need notes, video or sections; the recordings cannot test them.

**Conflicts inside the paper, recorded in the file**
- For 7 Hz Full ADMES, the abstract says seizure frequency rose compared with post-stimulation; the Results say compared with pre-stimulation (p = 0.036). I followed the Results.
- The text cites Table S3 for the comparison between settings, which is in Table S4.
- Table S5 appears to have two blocks swapped and a 2.20 that does not fit the pooled 0.18.
- Some Table S3 values cannot be squared with Table 1, and some Figure 4D boxes cannot be squared with Table 2.
