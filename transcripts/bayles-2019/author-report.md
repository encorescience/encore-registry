The attempt on bayles-2019 is written and its checks pass (0 errors, both notebooks run). Of 36 claims, 19 are reproduced, 3 are not reproduced and 14 are blocked. The handover package is built, I have not verified my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| rnaseq-depth-and-mapping | reproduced: 74.5 M reads, 97.3% mapped (minimap2 on a sample of SRA reads) |
| gene-filter-count | reproduced for the retained genes: all 15977 pass; removed genes are not deposited |
| fig1b-ne-higher-female-ventricles, fig1b-base-to-apex-gradient | reproduced |
| fig1c-right-atrium-ne-ach | reproduced, **on an assumption** (one female atrium left out) |
| fig1c-ne-ach-ratio-unchanged, ne-higher-every-region | reproduced |
| heart-no-dhpg | **not reproduced**: 7 of 72 heart samples are above zero (assumption: no detection limit is given) |
| table1-left-stellate-dopac-ratio, table1-stellate-no-other-differences, stellate-no-dhpg | reproduced |
| fig2-mds-separates-sexes, top100-genes-same-in-sexes | reproduced |
| sympathetic-genes-highly-expressed | reproduced, **on an assumption** (cut at the top 100) |
| catecholaminergic-genes-no-difference | reproduced |
| neurotransmission-genes-no-difference | **not reproduced**: Htr3b differs, as in the paper's own Table 2 |
| vmat1-low-vmat2-high | **not reproduced**: Slc18a1 is 4.04 CPM against 3.5; the rest holds |
| de-counts-fdr05, table2-gene-list, table2-sex-chromosomes-and-autosomes, autosomal-fold-differences-small | reproduced: 22 and 20 genes, all 42 of Table 2 |
| table3-overlap-with-mouse | reproduced, using the authors' mouse data (SPARC:208) |
| fig5-th-protein-no-difference | blocked, methods underspecified: apex p is 0.033 to 0.061 depending on the densitometry |
| no-pathway-enrichment, top-genes-match-earlier-studies | blocked, methods underspecified |
| body-weight-sex, sprague-dawley-no-sex-difference | blocked, data missing |
| Nine qPCR claims (five `fig3` and `qpcr-agrees`, four `fig4`) | blocked, data missing: only images of the figures are deposited |

## 2. The dataset, assumptions and questions

**Problems rated major:**
- `sub-Female-Rat-1` is listed as male.
- All 24 rats are listed as Wistar, with that strain's RRID, not Wistar Kyoto.
- Six female right atria are deposited and none is marked as excluded, while the paper uses five.
- There are no qPCR values per animal.
- The Western blots are images only, with no densitometry.

**Problems rated minor:**
- Stellate values are per ganglion but labelled pmol/mg.
- One right ganglion has no values.
- Seven heart samples have DHPG above zero.
- ACh is given in pmol/mL with no homogenization volume.
- 22 gene names have become dates.
- The female RNA-seq columns have no key to the subjects.
- The neurochemistry tables are deposited several times.
- The analysis report in `docs` describes a different run.
- Body masses and the filtered-out genes are missing.

**Assumptions:**
- **Right atrium:** the one left out is Female Rat 3, because only then do the means match Figure 1C. With all six, neither NE nor ACh differs (p = 0.19 and 0.65).
- **DHPG:** any value above zero counts as detected.
- **"Most highly expressed":** this means the top 100 genes.

**Questions for the paper's authors:**
- Which atrium was left out, and why?
- What was the DHPG detection limit?
- How was the TH densitometry done, and with which test?
- What gene list, background and thresholds were used for the pathway analysis and for the match with earlier studies?
- Which genes and what cut does "most highly expressed" refer to?

**About the paper:** Table 3's mouse values match a run on 10 of the 12 mice, which the paper does not say. I asked a reader no questions.

## 3. Where the protocol was unclear

1. **Claims file against the data.** O6 says to use all values present, but it assumes five atria and there are six. I ran both and adopted the paper's n = 5 as an assumption. The verifier should look at this one first.
2. **Data in another archive.** The depth claim defaults to `data: dataset`, but its reads are in SRA. The protocol calls that `elsewhere`, yet only readers edit the claims file. I tested it, listed SRA under `inputs`, and left the file alone; a reader may want to change the field.
3. **One-sided tests.** Nothing covers a filter whose rejected genes are not deposited. Blocking it would also block every expression claim that depends on it. I recorded it as reproduced and stated the limit.
4. **Figures deposited as data.** The protocol does not say whether an image of the paper's own bar chart can test a claim. I treated that as circular and blocked those claims.
5. **Choosing a method by its result.** It is not said whether the paper's printed means may settle an open method. I used them to identify the atrium, but not to pick a densitometry scale, where they fit less clearly.
6. **Assumptions set by the claims file.** It is unclear whether these need `assumed: true`. I set it for the DHPG and top-100 claims.
7. **Substituted software.** `not_runnable` and "substituted model" overlap when the paper's aligner cannot be installed. I substituted minimap2 and recorded a deviation.

## 4. Runtime and failures

- **Runtime:** the run took about 45 minutes. The main notebook takes 19 s and the reads notebook 2.5 to 5 minutes.
- **European Nucleotide Archive:** its file server refused https connections several times, and one early run failed on that. The helper now retries and alternates with http, but a re-run could still be slowed by it.
- **STAR:** I did not try to run it.
- **Before committing:** `git status` shows sandbox placeholders at the repository root (`.bashrc`, `.mcp.json`, `.vscode` and others). They are not part of the attempt, so stage only `entries/bayles-2019/` and `attempts/bayles-2019-01.yaml`.
