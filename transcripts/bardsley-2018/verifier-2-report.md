# Round 2 verifier report

Cell numbers are 0-based indices in the current notebook. My round-1 reasons, as quoted in the record, use the numbering of the stripped round-1 copy (its cell 40 is now cell 53, for example).

## 1. Outcomes

The claims file has 29 claims. The attempt record has 29 outcomes: 25 reproduced, 1 partially reproduced and 3 blocked. **I agree with all 29.**

| Claim | Outcome | Basis |
|---|---|---|
| geo-counts-link | agree, reproduced | 8 of 8 accessions, now taken from GEO's own files and record; 99.5% of genes matched; 100.0% within 1% (cell 10) |
| sequencing-depth | agree, reproduced | 345.6 M in total, 21.6 M per sample and lane (cell 13) |
| table1-mapping-rate | agree, reproduced, assumed | 74.75%, p = 0.108 (cell 16) |
| figs1b-pca | agree, reproduced | 50.0% and 24.3% (cell 19). By eye, the sample positions also match the paper's Supplementary Figure 1b. |
| table2-sympathetic-markers-high | agree, reproduced | Both top-30 lists match in order (cell 23) |
| table2-markers-not-different | agree, reproduced | Adjusted p 0.345 to 0.593 (cell 26) |
| adrenergic-genes-high | agree, reproduced | Both readings hold on both scales (cell 29) |
| deg-count | agree, reproduced | 768 and 776 (cell 32) |
| deg-direction | agree, reproduced | 353 up and 423 down (cell 35) |
| fig2c-strains-separate | agree, reproduced | 12 of 12 combinations with each gene list (cell 38) |
| glial-fibroblast-markers | agree, reproduced | Smallest counts 4968 and 197 (cell 41) |
| go-extracellular-ligand-gated | agree, reproduced | 15 genes, ranked first in all four variants (cell 47) |
| go-phosphoric-ester-hydrolase | agree, reproduced, assumed | 33 genes, 13 up, 20 down, 270 unchanged (cell 50) |
| phosphatases-most-affected | agree, reproduced, assumed | **Changed from round 1**, see below (cells 53, 54) |
| go-other-mf-groups | agree, reproduced, assumed | 20, 7, 27 and 19 genes (cell 57) |
| go-cellular-component | agree, reproduced, assumed | 29, 35, 37, 37 and 21 genes (cell 60) |
| go-no-biological-process | agree, reproduced | Lowest adjusted p 0.0116 (cell 63) |
| ligand-gated-channel-genes-changed | agree, reproduced | 15 of 15 significant, 10 of 10 directions (cell 66) |
| b2m-unchanged | agree, reproduced | Adjusted p 0.286; weak support (cell 69) |
| pde-genes-changed | agree, reproduced | Cell 72 |
| cgmp-pkg-genes-down | agree, reproduced | Cell 75 |
| prkar1a-down | agree, reproduced | Cell 78 |
| cvd-genes-changed | agree, reproduced | Cell 81 |
| kegg-pathways | agree, partially reproduced, assumed | All five pass; one count is 14 against 16 ± 1.6 (cell 84) |
| fig6b-shared-glutamate-genes | agree, reproduced | 10 of 22 (cell 89) |
| glutamate-genes-most-represented | agree, reproduced | 25 occurrences against at most 4 (cell 92) |
| fig4b-qpcr-confirms-trends, fig4b-qpcr-four-significant, fig4c-human-expression | agree, blocked (data_missing) | No qRT-PCR or human files, and 0 human subject rows (cell 95) |

**phosphatases-most-affected.** I now accept "reproduced", as an assumption.
- The two readings still disagree (21 of 33 and 16 of 33), and the criterion gives no rule for that case.
- GO annotation is the better reading. The name match misses Lpin2, Mtmr1 and Tmem55b, and it reaches 17 of 33 with the November 2017 names.
- Without the three doubtful members (Pfkl, Styxl1, Nt5dc1), 18 of 33 remain.
- `docs/protocol.md` was not among my materials, so I could not check the cited "author, step 1.6".

**Assumptions (six outcomes marked `assumed: true`).** All are stated and reasonable.
- **table1-mapping-rate:** the t-test is the paper's default, and the other tests agree.
- **The three GO claims other than phosphatases:** the default background gives the deposited totals exactly (cell 44).
- **kegg-pathways:** the deposited background of 8326 is close to all KEGG genes, not to the tested genes.
- **phosphatases-most-affected:** as above.

**Claims file.** I found no misreading of the paper that changes an outcome.

## 2. Sentences against the outputs

**Not supported, or too broad**

1. **Cell 58 and the go-other-mf-groups notes:** "None passes when the background is the tested genes (adjusted p 0.017 to 0.056)".
   - This is true only for the 768-gene list. With the 776-gene list, glutamate receptor activity passes at 0.0093 (cell 57).
   - The round-1 fix to the background produced this result. The record's response says only that the variant rows changed.
   - The Summary (cell 102) has the same fault: "go-other-mf-groups, four of the five groups of go-cellular-component, and the KEGG pathways pass only, or pass in full only, with the default background". For go-other-mf-groups, "pass in full only" would be correct.

2. **Cell 55 and the phosphatases notes:** "Reading (a) keeps a majority when its weakest members are left out".
   - This holds for each exclusion separately (18 of 33 each).
   - Leaving out both sets removes five genes (Ptpn7, Ptprn2, Styxl1, Pfkl, Nt5dc1) and gives 16 of 33, not a majority. I derived this from the table in cell 54.
   - Ptpn7 and Ptprn2 carry phosphatase EC numbers, so the outcome stands. The sentence should say "either set".
   - The record's response repeats the claim: "Reading (a) keeps 18 of 33 when its weakest members are left out."

3. **Cell 87 and the KEGG notes:** "with the tested genes, three of the five pass (ids from symbols) or none (ids from Ensembl)".
   - This is true for the 768-gene list. With the 776-gene list, four pass with symbol ids (cell 84).

**Stated more firmly than shown**

4. **Cell 11 and the geo-counts-link notes:** "so the authors' gene table is newer than the one used here". This is an inference from 78 of 86 symbols. Finding 16 words it better: "seems to be newer".

**Not shown by any printed output**

5. **Finding 1:** "the readme says the dataset is complete". **Finding 2:** "The readme says so and points to GEO GSE110197". The README is listed in cell 3, but its text is never printed.
6. **Blocked-claim notes:** the search of the data descriptor (doi:10.1038/sdata.2018.123) is not in the notebook. "The same recordings" is also the wrong word for RNAseq samples.
7. **KEGG deviations:** the statements on EGSEAdata 1.8.0 and 1.14.0 are not printed, which the record admits. "KEGG keeps no old releases online" is not shown either.
8. **Cell 87:** Ndufa4l2 and Ndufv3 "are subunits of mitochondrial complex I". Cell 86 selects genes by the name pattern "Nduf", so this is a classification by name only.
9. **README:** "It takes about a minute" is not printed. Cell 1 reports only the 14 s of loading.

All other sentences in the conclusions, Summary, README and notes agree with the outputs. The notes of the 26 tested claims repeat the conclusions word for word, apart from the added questions to the authors.

**Round-1 reasons.** The record gives them in my own words for all 29 claims, with general problems 1 to 5, 7 and 8 attached to the claims they concern. Problems 6, 9 and 10 are only summarised under `reviewed`, fairly. The record should note that the quoted cell numbers belong to the round-1 copy.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Phosphatase name match | Resolved: fragility stated, sources given in cell 54. Wording in item 2 above remains. |
| 2. KEGG release | Resolved as far as possible: the tie, the 0.0506 and the cause are stated. The rebuilt pathway gives 16 genes and is labelled as deciding nothing (cell 86). |
| 3. Circular sample match | Resolved (cell 10) |
| 4. Background dependence | Resolved in substance. Wording in items 1 and 3 above remains. |
| 5. Universe for the 776-gene list | Resolved (cell 45: 12,975 against 13,572 genes) |
| 6. 776-gene list for KEGG and clustering | Resolved (cells 38, 84, 89) |
| 7. Eight dropped genes | Resolved (cell 38) |
| 8. Fth1 untested | Resolved (cells 26, 27) |
| 9. Independence | Resolved: stated in the Summary |
| 10. Claims file | No change needed. The 95% and 1% limits remain the author's own. |

**What remains that bears on a conclusion**
- The three wording corrections in items 1 to 3. None changes an outcome.
- The authors' KEGG release is still unidentified, so kegg-pathways stays partial because of the annotation input.
- How the paper classed phosphatases is unknown, so that outcome stays an assumption.

**Still unchecked, with no sign of a problem**
- `rlog` and `vst` have not been compared with R. The match to Supplementary Figure 1b makes an error that matters unlikely.
- The raw reads were not quantified again.

## 4. Critical findings

**No finding is rated `critical`.** The record has 16 findings: 1 major, 7 minor and 8 without a severity, which concern the paper or its methods. None gives `versions` or `fixed_in`.

I would not raise any of them to critical:
- **Finding 3 (date symbols, cell 97)** and **finding 6 (Cyct and Myh8, cell 100)** are wrong labels, but the files reveal both. The `ensembl` and `name` columns identify the date genes, and the DESeq2 table shows that Cyct and Myh8 are not significant. Minor is right.
- **Finding 4 (768 against 776, cell 98)** is a filtering choice, not wrong data. Minor is right.
- **Finding 1 (no qRT-PCR data, cell 95)** blocks three claims, and a user would notice. Major is right.
