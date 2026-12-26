The attempt on bayles-2018 is finished and ready for verification. Of its 35 claims, 17 are reproduced, 4 partially reproduced and 14 blocked. The entry passes its checks, and I have not verified my own work or committed anything.

## 1. Outcomes

A star marks an outcome that rests on a stated assumption.

| Claim | Outcome |
|---|---|
| gene-filter-counts | reproduced* (48795 and 19638) |
| figs1-scg-normalization | reproduced* |
| fig1-sympathetic-genes-high | partially reproduced* (8 of 10 genes in the top 100) |
| noradrenergic-genes-no-sex-difference | reproduced |
| top100-genes-same-in-sexes | reproduced* (94 of 100) |
| sry-not-detected | reproduced |
| fig2-mds-separates-sexes | reproduced |
| de-counts-fdr05 | reproduced (12 and 9, exact) |
| de-counts-fdr20 | reproduced (70 and 34, exact) |
| table3-gene-list | partially reproduced (all 21 genes, 15 of 19 values) |
| table3-sex-chromosomes-and-autosomes | reproduced |
| top8-largest-fold | reproduced |
| figs2-subtype-genes | partially reproduced (5 of 6; Enc1 p = 0.064) |
| table1-right-atrium-dhpg-ach | partially reproduced* (DHPG p = 0.015, ACh p = 0.13) |
| dhpg-right-over-left-atrium-females | reproduced* |
| table1-other-cardiac-no-sex-difference | reproduced |
| dhpg-ne-ratio-atria-ventricles | reproduced* |
| combined-atria-higher-in-females | reproduced* |
| table2-stellate-no-differences | reproduced |
| stellate-dopamine-dopac-detected | reproduced |
| stellate-no-dhpg | reproduced |
| body-weight-sex, heart-no-dopamine-dopac | blocked: data missing |
| Nine qPCR claims (three fig3, three fig4, discussion-tcfl5-twofold-male, qpcr-agrees-with-rnaseq, slc18a1-ntrk3-similar-in-ganglia) | blocked: data missing |
| expression-matches-younger-mice, no-pathway-enrichment | blocked: methods underspecified |
| rnaseq-depth-and-mapping | blocked: too large |

## 2. Findings, assumptions and questions

**The dataset**
- **Expression analysis:** it repeats from the raw counts of the retained genes. My Python version of TMM, voom and limma gives the deposited p-value of every gene to about five digits.
- **Critical:** four pairs of neurochemistry samples share one catecholamine measurement. Two pairs are ventricles of different mice, and two are the left and right ganglia of one mouse. Leaving them out changes no outcome.
- **Major:** Table 3 exchanges the fold differences of three pairs of genes, both in the paper and in `Table_3.docx`. Corrected, Tcfl5 is higher in males by RNAseq, which agrees with the qPCR text.
- **Major:** Tables 1 and 2 leave out two values that the workbook does not mark as outliers. One of them decides whether right atrial ACh differs between the sexes (p = 0.13 with it, 0.040 without).
- **Major:** the per-animal qPCR values are missing.
- **Minor:**
  - Body weights, heart dopamine and DOPAC, the counts of removed genes and of the SCG pool, and the gene ontology results are missing.
  - No table links the subjects to the columns of the expression sheet.
  - Every mouse is listed as 19 weeks old, where the paper says 16 to 19.

**The paper**
- Kcna2 and Ret have an FDR just above the 0.2 the paper gives for choosing genes.
- Table 2 says n = 6 where one mean comes from five animals.
- SRA lists 69.8 M reads per sample, against the paper's 60 M.

**Main assumption.** I left out the three DHPG values the workbook marks "RED text = outlier". The claims file's note O6 says to use all values present. Four outcomes rest on this choice, and the results with all values are shown beside them.

**Questions for the paper's authors**
- Which neurochemistry values were left out, and why?
- How were the left and right atria combined?
- What do "most highly expressed", "almost identical" and "significantly" mean in numbers, and how was the match with younger mice measured?
- What were the inputs, thresholds and results of the pathway analysis?

**Questions for a reader:** none.

## 3. Protocol points

1. The protocol does not say whether an "open detail" in the claims file's header (O6) binds the author when the data hold the authors' own exclusion marks. I treated it as open, recorded the assumption and ran every reading.
2. `gene-filter-counts` could only be tested in part, and blocking it would have blocked every claim that depends on it. I tested what was possible and marked the outcome as assumed.
3. Some claims are marked `data: dataset` although they need the raw reads in SRA, and an author cannot change that field. I blocked the mapping claim as `too_large`, because the reads are public.
4. SRA and Ensembl are not archives the registry reads, and there is no rule for pinning them. I pinned the Ensembl release with a checksum and listed the SRA run accessions.
5. `docs/archives/sparc.md` says the manifest gives every file's SHA-256, but several entries have none. I computed the checksums and compared the main data files with Pennsieve's API, where they match across all four versions.
6. That API gives no object version for older files, so three findings about metadata sheets list version 4 only.
7. The severity table does not cover a wrong summary table beside correct source data. I rated the Table 3 finding `major`.
8. The handover removes the result cells but keeps the text under the findings and blocked claims, so the verifier sees some of my reading in round 1.

## 4. Runtime and failures

The notebook runs in 18 seconds, and the work took about 20 minutes. The first run failed on the missing checksums (point 5), which I fixed. The STAR alignment was not tried: it means 928 M reads and about 30 GB of memory by my estimate, on a 16 GB runner.

`git status` also lists untracked files such as `.bashrc`, `.mcp.json`, `.vscode` and `scripts`. I did not create them, and most look like sandbox placeholders. The workflow should commit only `entries/bayles-2018/` and `attempts/bayles-2018-01.yaml`.
