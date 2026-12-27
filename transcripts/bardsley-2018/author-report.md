The attempt on Bardsley et al. (2018) is finished and handed over. Of 29 claims, 25 are reproduced, 1 is partially reproduced and 3 are blocked. The entry's checks pass with 0 errors and the notebook runs clean in 41 s. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

"Assumed" means the outcome rests on a choice the paper does not state.

| Claim | Data | Outcome | Key result |
|---|---|---|---|
| geo-counts-link (added by me) | with inputs | reproduced | 8 of 8 samples and 99.5% of genes match; strain means agree within 1% |
| sequencing-depth | elsewhere | reproduced | 345.6 M read pairs; 21.6 M per sample and lane |
| table1-mapping-rate | elsewhere | reproduced, assumed | 74.75%; strains p = 0.108 |
| figs1b-pca | elsewhere | reproduced | PC1 50.0%, PC2 24.3% |
| table2-sympathetic-markers-high | dataset | reproduced | the four means are those of Table 2 |
| table2-markers-not-different | dataset | reproduced | adjusted p 0.34 to 0.59 |
| adrenergic-genes-high | dataset | reproduced | both readings hold |
| deg-count | dataset | reproduced | 768 as deposited; 776 with alpha 0.05 |
| deg-direction | dataset | reproduced | 353 up, 423 down with alpha 0.05, as in the Figure 2 legend |
| fig2c-strains-separate | elsewhere | reproduced | all 12 method combinations agree |
| glial-fibroblast-markers | with inputs | reproduced | Vim and Gfap detected in every sample |
| go-extracellular-ligand-gated | with inputs | reproduced | 15 genes, adjusted p 3.01e-05, ranked first |
| go-phosphoric-ester-hydrolase | with inputs | reproduced, assumed | 13 up, 20 down, 270 unchanged |
| phosphatases-most-affected | with inputs | reproduced, assumed | 21 of 33 by GO; 16 of 33 by gene name |
| go-other-mf-groups | with inputs | reproduced, assumed | 20, 7, 27, 19 genes |
| go-cellular-component | with inputs | reproduced, assumed | 29, 35, 37, 37, 21 genes |
| go-no-biological-process | with inputs | reproduced | lowest adjusted p 0.0116 |
| ligand-gated-channel-genes-changed | dataset | reproduced | 15 of 15 significant |
| b2m-unchanged | dataset | reproduced | adjusted p 0.286 |
| pde-genes-changed | dataset | reproduced | Pde6b up; Pde2a and Pde11a down |
| cgmp-pkg-genes-down | dataset | reproduced | Gucy1a3 and Prkg2 down |
| prkar1a-down | dataset | reproduced | adjusted p 0.014 |
| cvd-genes-changed | dataset | reproduced | Grm7, Gnb3 and Cacna1c significant |
| kegg-pathways | with inputs | partially reproduced, assumed | all five pass; one has 14 genes, not 16 |
| fig6b-shared-glutamate-genes | with inputs | reproduced | 10 of 22 genes shared |
| glutamate-genes-most-represented | with inputs | reproduced | Gria1 to Gria3 in all five pathways |
| fig4b-qpcr-confirms-trends | dataset | blocked, data missing | no qRT-PCR data |
| fig4b-qpcr-four-significant | dataset | blocked, data missing | no qRT-PCR data |
| fig4c-human-expression | dataset | blocked, data missing | no human data |

## 2. The dataset, assumptions and questions

**Findings about the data** (one major, the rest minor):
- **Major:** the qRT-PCR data for rat and human ganglia are missing, although the readme calls the dataset complete. I also looked in GEO, SRA and the companion data paper.
- There are no values for single samples; they are only in GEO GSE110197.
- 25 gene symbols in the DESeq2 table were turned into dates, and two of those dates each stand for two genes.
- The adjusted p-values give 768 genes, not the paper's 776, because they were filtered with alpha 0.1.
- The fold changes are shrunken and of SHR relative to Wistar, which is not documented.
- The GO tables list Cyct where the significant gene is Pde11a, and Myh8 where it is Myh2.
- The GO and KEGG tables do not state the annotation release, id type, background or cut-offs.
- The strain of two rats is spelled "WIstar".

**Inconsistencies in the paper:**
- The Results reverse the up and down split given in the Figure 2 legend.
- "22 million reads per sample" is the depth per sample and lane.
- The enrichment tests used the 768 genes, not the 776.
- Supplementary Table 1 lists "Cyct" in place of Pde11a.

**Assumptions:**
- **Enrichment background:** every annotated gene, as the deposited tables indicate. Against only the tested genes, none of the four go-other-mf-groups pass. One of five cellular component groups and at most three of five KEGG pathways still do.
- **Mapping rates:** compared with an unpaired t-test.
- **Phosphatases:** classed by GO annotation.

**Questions for the paper's authors:**
1. Were the default backgrounds of enrichGO and enrichKEGG used?
2. When was enrichKEGG run, and how were genes converted to Entrez ids?
3. Which test compared the mapping rates?
4. How were genes classed as phosphatases?
5. Which table assigned transcripts to genes?

**Questions to a reader:** none.

## 3. Points on the protocol

1. **Missing `data` fields.** The claims file did not mark which claims need outside data. I added `data`, `where` and `depends_on` to it, plus the link claim. No statement, expected value or criterion changed.
2. **Data in GEO and SRA.** The authors deposited these for this paper, but `docs/archives.md` does not list either archive. I treated them as `elsewhere` or `with_inputs`. If the registry comes to read GEO, the paper should be listed on GSE110197.
3. **Pinning.** Inputs must have a DOI or a commit, which GEO, SRA and Bioconductor files lack. I recorded accessions, and SHA-256 hashes for the four archive files. The SRA counts come from a live service and have no hash in the record.
4. **Old R software.** The protocol does not say whether porting a named R version is acceptable. I ported the steps to Python and recorded it as a deviation. The test statistics correlate at 0.99995 with the deposited ones.
5. **When to mark `assumed`.** It is unclear for a detail the paper omits but the deposited files show, such as the enrichment background. I marked it only where the readings differ, with one exception: the mapping-rate test, where every reading agrees.
6. **`claims_check.py`.** It reports 7 p-values as not found in the paper text. The claims file's header already notes this, so I left them.

## 4. Runtime and failures

- **Time:** the work took about 27 minutes of the five hours, from 16:13 to 16:40 UTC.
- **Fixed during the run:**
  - Bioconductor refused Python's default web client, so I read it through fsspec.
  - My first DESeq2 port gave 816 genes, not 768, until I followed its exact line search.
  - My first version of the GO `simplify` step dropped tied groups.
- **Not done:** I read only version 3 of the dataset, so I cannot say whether earlier versions share these problems. The KEGG release the authors used could not be found; I used the one of 7 March 2017.
