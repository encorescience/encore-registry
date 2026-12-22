# reichmann-2022 · claims · run 48180851279

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls; ls paper; wc -l docs/protocol.md; grep -n "^#" docs/protocol.md
```

```
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
protocol.lock
questions
[... 39 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 200
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat papers/datasets/reichmann-2022.yaml 2>/dev/null; ls entries | grep -i vtp5; ls entries/EBRAINS-VTP5-8J9 2>/dev/null; grep -rl "VTP5" --include=*.yaml . 2>/dev/null | grep -v node_modules | head; wc -c paper/*.txt; head -40 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -B2 -A12 -i "vtp5" targets/ebrains_choices.yaml | head -60; sed -n 40,400p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1186-s12915-022-01298-z.txt",
 "offset": 40,
 "limit": 80
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1186-s12915-022-01298-z.txt",
 "offset": 119,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 238,400p paper/*.txt | grep -v "^\s*$" | grep -n -i -E "availab|code|github|supplement|^##|=====|----" | head -60; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -E "^(##|=+|-{10,}|SUPPLEMENT|Supplement)" paper/*.txt | sed -n 1,200p | tail -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1186-s12915-022-01298-z.txt",
 "offset": 371,
 "limit": 56
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1186-s12915-022-01298-z.txt",
 "offset": 462,
 "limit": 40
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1045,1060p paper/*.txt; sed -n 1857,1870p paper/*.txt; sed -n 2037,2045p paper/*.txt; grep -rli "vtp5" queue targets papers summaries entries 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat papers/match/ebrains-vtp5-8j9.yaml; python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('datasets',d.get('items',[]))
for x in items:
  s=json.dumps(x)
  if 'VTP5' in s.upper(): print(json.dumps(x,indent=1)[:3000])
"
```

```
# Whether each paper EBRAINS:vtp5-8j9 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: vtp5-8j9
date: '2026-12-08'
papers:
- doi: 10.1186/s12915-022-01298-z
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names EBRAINS:vtp5-8j9 and no other dataset.
```

**Agent calls Bash**

```bash
cd  grep -n -i -B3 -A15 "vtp5" targets/ebrains.json | head -60
```

```
12994-   "catalystneuro": []
12995-  },
12996-  {
12997:   "id": "vtp5-8j9",
12998-   "kg_id": "fe3da318-c8aa-4c83-ba64-1f0c74b00700",
12999-   "name": "Fighting the mirror: Brain transcriptome of high and low mirror aggression zebrafish",
13000-   "url": "https://search.kg.ebrains.eu/instances/fe3da318-c8aa-4c83-ba64-1f0c74b00700",
13001:   "doi": "10.25493/VTP5-8J9",
13002-   "published_version": "v1",
13003-   "latest": true,
13004-   "versions": [
13005:    "10.25493/VTP5-8J9"
13006-   ],
13007-   "released": "2022-03-02",
13008-   "license": "Creative Commons Attribution 4.0 International",
13009-   "description": "Zebrafish, like many other animals, are not able to recognize themselves in the mirror and typically respond to their own reflection with aggression. In the current work, we have investigated the genetic basis of mirror aggression by using a classic forward genetics approach - selective breeding for high- and low mirror aggression zebrafish (HAZ and LAZ). For this AB wild-type zebrafish were characterised for their response to the mirror image and both aggressive and non-aggressive fish were inbred over generations. RNAseq analysis revealed that around 500 protein-encoding genes with diverse important biological functions were differentially expressed between the most aggressive HAZ and the least aggressive LAZ, suggesting a strong genetic contribution to this phenotype. DAVID pathway analysis showed that a number of diverse pathways are enriched in HAZ over LAZ including pathways related to immune function, oxidation-reduction processes and cell signalling. In addition, weighted gene co-expression network analysis (WGCNA) identified 12 modules of highly correlated genes that were significantly associated with aggression duration and/or experimental group.",
13010-   "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/pe3381-DataDescriptors_for_embargoed_data/EBRAINS-DataDescriptor_Mirror-aggression-genes-zebrafish.pdf",
13011-   "asset_
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -E "with_labels|with_inputs|elsewhere" docs/protocol.md | head -20; ls schemas;
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
161:     recordings of its own, or on other data, are `data: elsewhere` when they
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
279:   - `elsewhere` is for a claim whose data the dataset does not hold at
288:   - The notes of a `with_inputs` claim say which side a difference comes
299:     `data: elsewhere` instead (step 4).
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 236,
 "limit": 65
}
```

```
236	   for someone who takes the dataset today.
237	4. Decide what comes from outside the dataset. Data from elsewhere may be
238	   used only when the claims file says the paper relies on it, it is public,
239	   and it is pinned: a DOI, or a repository at a commit. Record each under
240	   `inputs` in the attempt. A claim whose outside input is not public is
241	   blocked with `data_missing`, and its notes say where you looked.
242	
243	   The registry judges the dataset, so claims that use outside data are
244	   kept apart:
245	   - Each claim says what its test uses: `data: dataset` (the default),
246	     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247	     `with_inputs` and `elsewhere` claims are counted apart, each group on
248	     its own; the others count towards what is said about the dataset.
249	   - `with_labels` is for outside sources that only name or map codes the
250	     dataset already holds, such as stimulus names for its stimulus codes.
251	     They bring in no measurements. A link claim must confirm the names, and
252	     the missing names are recorded as a finding (`metadata_insufficient`).
253	   - When outside data has to be matched to the dataset's cells, sessions
254	     or subjects, a claim of its own (`kind: link`) tests the link. Link
255	     claims are the registry's checks, not findings of the paper, so the
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat schemas/claims.schema.json | head -200
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 200,400p schemas/claims.schema.json; sed -n 1,60p tools/claims_check.py
```

```
"then": {
              "required": [
                "where"
              ]
            }
          }
        ]
      }
    },
    "checks": {
      "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "date",
          "kind",
          "ready"
        ],
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls claims | head -50; grep -l "elsewhere" claims/*.yaml | head -3; grep -h -A2 "data: elsewhere" claims/*.yaml | head -12
```

```
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
andreassen-2022.yaml
andrews-2024.yaml
arbabi-2023.yaml
armstrong-2026.yaml
asari-2009.yaml
ashworth-2025.yaml
athalye-2023.yaml
azcorra-2023.yaml
bakalar-2023.yaml
bech-2026.yaml
bellvila-2026.yaml
bennett-2024.yaml
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -l "written by an agent" claims/*.yaml | head -3; f=$(grep -l "written by an agent" claims/*.yaml | head -1); sed -n 1,40p $f
```

```
claims/alvarez-estevez-2022.yaml
claims/chan-2024.yaml
claims/dijk-2018.yaml
# Claims for Alvarez-Estevez and Rijsman (2022), PLOS ONE, doi:10.1371/journal.pone.0275530, on
# PhysioNet psg-ipa.
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-03, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC9522290, JATS
# flattened to paper/10.1371-journal.pone.0275530.txt). Main text, Methods, Results, Tables 1 to
# 4, figure legends and Discussion. No PDF was supplied; Figures 1 and 2 are bar plots of the
# medians that Tables 2 and 3 print, so they were not needed. The reference list is not in the
# extracted text. The supporting files were not supplied: S1 Appendix (scoring time per
# recording and per scorer, Tables A1-A4, Figs A1-A4), S2 Appendix (kappa per recording, Tables
# B1-B8), S3 Appendix (index ICC per recording, with paired Wilcoxon and Brown-Forsythe tests,
# Tables C1-C10), S4 Appendix (correlation analyses validating the selection of recordings) and
# S5 (the scoring EDF+ annotation files, ZIP). The paper's main results are all in Tables 2 to 4
# of the main text, which aggregate over the five recordings of each task, so claims were
# written for them; the per-recording results of S1 to S3 and the selection check of S4 have no
# claims, as their numbers were not available.
[... 23 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/reichmann-2022.yaml",
 "content": "# Claims for Reichmann, Pilic, Trajanoski & Norton (2022), BMC Biology, doi:10.1186/s12915-022-01298-z,\n# on EBRAINS VTP5-8J9 (\"Fighting the mirror: Brain transcriptome of high and low mirror aggression\n# zebrafish\").\n# Provenance: written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access, as served by Europe PMC (PMC9059464, JATS\n# flattened to paper/10.1186-s12915-022-01298-z.txt): main text, figure legends, Methods,\n# Declarations. Supplement read: Additional file 1 (MOESM1 docx, legends of Figs. S1 to S9 and\n# Tables 4 to 7 and 11) and Additional files 3 to 8 (MOESM3 to MOESM8 xlsx, Tables 1 to 3 and 8 to\n# 10; Tables 9 and 10 are stored beside the text as spreadsheets and list the genes of WGCNA module\n# magenta against the cohort 2 DEGs). No PDF was supplied, so values printed only inside figure\n# panels (the Pearson r and p of Fig. 2k and 2l, the star level of each panel of Figs. 1 and 2,\n# the gene counts in the Venn diagrams of Fig. 5 a to g, the module sizes and p values of Fig. 8a)\n# could not be read. Not supplied: Additional file 2 (MOESM2, \"Supporting data underlying Fig. 1-9\n# and Fig. S1-9\"), which holds the behavioural, morphometric and qPCR values and the per-fish\n# aggression durations. The claims on those data name it as where the data are.\n#\n# Code read: none. The paper links no analysis code. Reads were processed on a private Galaxy\n# instance (Trim Galore 0.4.3.1, RNA STAR 2.7.2b on GRCz11, HTSeq 0.9.1 on Ensembl 99 with\n# \"standard settings\"), then DESeq2 1.26 in R 3.6.3, DAVID 6.8 and the WGCNA R package following\n# the developers' step-by-step tutorial; behaviour statistics in SPSS 26 and GraphPad Prism 6.\n# Every method below comes from the Methods, the figure legends or the supplement legends.\n#\n# Data the paper used. Zebrafish (AB wild type, Leicester colony). F0: forty 4 to 7 month old fish\n# (22 females, 18 males) tested for 5 min mirror-induced aggression (MIA); the 3 most and 3 least\n# aggressive of each sex founded the high (HAZ) and low (LAZ) mirror aggression lines. F1 to F4:\n# juveniles (1 month) tested in an automatic 5 min MIA setup (n 34 to 100 per group); the 20 most\n# aggressive HAZ and 20 least aggressive LAZ retested as adults (3 months) in MIA (5 min, manual\n# scoring of biting and tail thrashing) and the next day in the novel tank diving test (5 min,\n# time in the top third). F4 adults also in open field, shoaling (9 shoals of 5), visually\n# mediated social preference and novel object boldness tests. 30 F4 HAZ (13 males, 17 females)\n# and 30 F4 LAZ (14 males, 16 females) were exposed to the mirror for 1 h (time interacting with\n# the mirror, distance travelled, time immobile; Ethovision XT12), killed, photographed for body\n# features (standard length, height at nape, stripe and interstripe widths and grayscale, fin\n# areas) and their brains collected. RNAseq (whole brain, NEBNext Single Cell/Low Input, paired\n# end 2 x 150 bp, Illumina, 48 samples): F0 founders (3 HAZ, 3 LAZ, unexposed), F4 unexposed (3\n# HAZ, 3 LAZ), F4 cohort 1 (6 HAZ and 6 LAZ with similar aggression after 1 h mirror; 3 to 4\n# females and 2 to 3 males per group), F4 cohort 2 (the 6 most aggressive female and male HAZ and\n# the 6 least aggressive female and male LAZ; 6 per group, 24 fish). A separate set of 1 h mirror\n# exposed HAZ and LAZ (n 6 per group) was used for qPCR of 6 genes. The EBRAINS dataset is\n# described as the RNAseq data of this study (\"RNAseq data ... are available in the ebrains data\n# repository\", Availability of data and materials); whether it holds counts, reads, sample sex,\n# cohort and per-fish aggression duration is the author's to find. Claims on RNAseq use the\n# dataset; claims on behaviour, body features and qPCR use Additional file 2 (data elsewhere or\n# with_inputs).\n#\n# Method details the paper leaves open, with the readings each criterion names.\n# 1. Counts. Use the deposited count tables when the dataset holds them. If counts must be made\n#    from reads, HTSeq \"standard settings\" leaves strandedness open (htseq-count default\n#    stranded=yes, or no, as the NEBNext low input kit is unstranded); readings (a) no, (b) yes.\n# 2. DESeq2 design. Not stated. Readings (a) one DESeq2 run per pairwise comparison on the\n#    samples of the two groups only; (b) one run per experiment (F0; F4 unexposed; cohort 1;\n#    cohort 2) with a group factor (HAZ, LAZ, or HAZf, HAZm, LAZf, LAZm in the cohorts) and\n#    contrasts. DESeq2 1.26 defaults are used otherwise (Wald test, Benjamini-Hochberg padj with\n#    independent filtering, unshrunken log2 fold changes), as no other setting is named.\n# 3. DEG threshold. Stated as padj < 0.05 and LFC > |2|. Main reading, padj < 0.05 from the\n#    default test of LFC = 0 and |log2FC| > 2 as a filter; variant, results() with\n#    lfcThreshold = 2. Whether a count is of protein-coding genes only (Ensembl 99 biotype\n#    protein_coding) is stated for cohorts 1 and 2 and F0, not for F4 unexposed, the sex\n#    comparisons or Fig. 5; for those the readings are (a) protein-coding only, (b) all genes.\n# 4. PCA. \"top 200 most variable genes\" on each comparison's samples; the transformation is not\n#    stated. Readings (a) vst, (b) rlog (DESeq2 plotPCA with ntop = 200 in either case).\n# 5. Hierarchical clustering of heat maps. Distance, linkage and scaling not stated. Standard\n#    choice (pheatmap defaults, Euclidean distance and complete linkage) on vst values of the\n#    comparison's DEGs; readings with and without row z-scoring.\n# 6. \"Most significant\" DEGs. Ranked by padj, ties by raw p, within the DEG set.\n# 7. WGCNA. The Results say cohort 2 was used; the Methods say the input was \"50% of most variable\n#    normalized genes\" with soft power 8 and otherwise standard parameters of the step-by-step\n#    tutorial (unsigned network, minimum module size 30, dynamic tree cut deepSplit 2, merging of\n#    eigengenes at 0.25 dissimilarity, Pearson correlation of eigengenes with traits and\n#    corPvalueStudent). The Results also say \"the differentially expressed genes of cohort 2\"\n#    were used; a module of 5093 genes cannot come from roughly 800 DEGs, so the main reading is\n#    the 24 cohort 2 samples with the 50% most variable genes. Normalization readings (a) vst,\n#    (b) rlog, (c) log2 of DESeq2 normalized counts plus 1. Whether genes with zero counts are\n#    dropped before taking the top 50% is open (readings, all genes; genes with any count).\n#    Group traits are coded as 0/1 indicators. Module colours are arbitrary labels, so a\n#    reproduced module is matched to the paper's by its trait pattern and, for magenta, by gene\n#    overlap with the lists in Additional files 7 and 8.\n# 8. DAVID. Version 6.8 is no longer served; the current DAVID release is the only one that can be\n#    run, so DAVID claims rest on that assumption. Input list, background and categories are not\n#    stated. Readings (a) all DEGs of the comparison (up and down together) against the default\n#    zebrafish background, (b) the same against the genes expressed in the cohort 2 samples.\n#    Functional annotation clustering at default (medium) stringency and default categories.\nschema_version: 2\npaper: doi:10.1186/s12915-022-01298-z\nclaims:\n- id: sequencing-depth\n  statement: The 48 samples gave 3.48E+09 raw reads, on average 42.9 million reads per sample after\n    trimming (14.2 to 125.0 million), of which on average 67.5% mapped uniquely to GRCz11.\n  source: Methods, Bioinformatics, paragraph 1\n  quote: The generated paired-end raw sequence data with 3.48 E+09 total number of reads ... We\n    reached on average 42.9 (stdev 20.3) Million reads (min 14.2 and max 125.0) over all 48 samples\n    after Trim Galore!. On average 67.5% (stdev 0.06%) of the reads could be successfully uniquely\n    mapped\n  expected:\n  - quantity: samples sequenced\n    value: 48\n    tolerance: 0\n  - quantity: total raw reads\n    value: 3.48e+09\n    tolerance: 3.48e+08\n  - quantity: mean reads per sample after trimming\n    value: 42.9\n    tolerance: 20.3\n    unit: million\n  - quantity: mean fraction of reads uniquely mapped\n    value: 67.5\n    tolerance: 6.75\n    unit: percent\n  criterion: Counts reads per sample in the deposited raw files (each pair counted as the paper\n    counts them; readings, read pairs or single reads, since 3.48E+09 over 48 samples is 7.25E+07,\n    the stated raw mean). The trimmed mean has the paper's stdev as tolerance. The mapping rate is\n    tested only if the dataset holds alignments or STAR logs, or the author can run STAR 2.7.2b on\n    GRCz11 within the run's limits; otherwise that value is blocked as not runnable. Reproduced\n    when every value tested is within tolerance.\n- id: f0-few-degs\n  statement: In the F0 founders without mirror exposure, only 6 protein-coding genes (ptgr1,\n    si:ch211-213a13.2, scg5, si:dkey-238k10.1, lonrf1 and si:ch211-76m11.3) are differentially\n    expressed between HAZ and LAZ, and the samples do not cluster by group in a PCA.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 1; Additional file 1, Fig. S2\n  quote: only 6 protein-coding genes ( prostaglandin reductase 1 ( ptgr1 ), si:ch211-213a13.2 ,\n    secretogranin V ( scg5 ), si:dkey-238k10.1 , LON peptidase N-terminal domain and ring finger 1 (\n    lonrf1 ) and si:ch211-76m11.3 ) were differentially expressed (padj < 0.05 and LFC > |2|). In\n    addition, no clustering of the HAZ and LAZ samples was evident by principal component analysis\n  expected:\n  - quantity: protein-coding DEGs, F0 HAZ against LAZ\n    value: 6\n    tolerance: 0.6\n  criterion: DESeq2 on the 6 F0 samples (3 HAZ, 3 LAZ), DEGs at padj < 0.05 and |log2FC| > 2,\n    protein-coding genes (Methods; legend of Fig. S2). Reproduced when the count is 6 and at least\n    5 of the 6 named genes are among them, and the PCA of the 200 most variable genes (Fig. S2b)\n    does not separate the groups, judged as no PC1 or PC2 threshold placing all 3 HAZ on one side\n    and all 3 LAZ on the other. Partially reproduced when the count is within 3 to 9 and at least\n    4 named genes are found. Readings for design, LFC test and transformation as in the header\n    (items 2 to 4).\n- id: fig3a-f4-baseline-pca\n  statement: In F4 fish not exposed to the mirror, a PCA of the 200 most variable genes separates\n    HAZ from LAZ along PC1, which explains 46% of the variance.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 2; Fig. 3a\n  quote: PCA revealed a clear separation of HAZ and LAZ along PC1 of the plot explaining 46% of the\n    total variance (Fig. 3 a)\n  expected:\n    quantity: variance explained by PC1, F4 unexposed\n    value: 46\n    tolerance: 4.6\n    unit: percent\n  criterion: PCA as in the legend of Fig. 3a (top 200 most variable genes, n = 3 per group).\n    Reproduced when the 3 HAZ and the 3 LAZ fall on opposite sides of a PC1 threshold and PC1\n    explains 46% within tolerance under the vst or the rlog reading (header, item 4).\n- id: fig3b-f4-baseline-degs\n  statement: At baseline, 85 genes are differentially expressed between F4 HAZ and LAZ, 22\n    upregulated and 63 downregulated in HAZ.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 2; Fig. 3b\n  quote: differential expression analysis showed 85 differentially expressed genes (DEGs) between\n    the two groups. Twenty-two of these DEGs were upregulated in HAZ compared to LAZ, while 63 DEGs\n    were downregulated (Fig. 3 b)\n  expected:\n  - quantity: DEGs, F4 unexposed HAZ against LAZ\n    value: 85\n    tolerance: 8.5\n  - quantity: DEGs up in HAZ\n    value: 22\n    tolerance: 2.2\n  - quantity: DEGs down in HAZ\n    value: 63\n    tolerance: 6.3\n  criterion: DESeq2 on the 6 F4 unexposed samples, padj < 0.05 and |log2FC| > 2 (legend of Fig.\n    3b). The text does not say whether only protein-coding genes are counted; readings (a)\n    protein-coding, (b) all genes, crossed with the LFC readings of the header (item 3).\n    Reproduced when, under one reading, all three counts are within tolerance.\n- id: fig3c-f4-baseline-clustering\n  statement: Hierarchical clustering on the baseline DEGs separates F4 HAZ from LAZ samples.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 2; Fig. 3c\n  quote: Hierarchical clustering of samples also revealed a clear separation between HAZ and LAZ\n    indicating similar transcriptional patterns within the 2 lines (Fig. 3 c)\n  depends_on:\n  - fig3b-f4-baseline-degs\n  criterion: Clustering of the 6 samples on the DEGs of fig3b-f4-baseline-degs, as in header item\n    5. Reproduced when the first split of the sample dendrogram puts the 3 HAZ on one side and the\n    3 LAZ on the other, under either scaling reading.\n- id: figs3-cohort1-similar-aggression\n  statement: The cohort 1 HAZ and LAZ chosen for RNAseq do not differ in time spent interacting\n    with the mirror during the 1 h test (LAZ 608.9 ± 108.2 s, HAZ 429.5 ± 91.58 s), distance\n    travelled or time immobile.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraphs 4 and 6; Additional file 1, Fig. S3\n  quote: Fish from the first cohort did not show any significant difference in behaviour during MIA\n    (Additional file 1 : Fig. S3)\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  expected:\n  - quantity: cohort 1 LAZ mean time interacting with the mirror\n    value: 608.9\n    tolerance: 108.2\n    unit: s\n  - quantity: cohort 1 HAZ mean time interacting with the mirror\n    value: 429.5\n    tolerance: 91.58\n    unit: s\n  criterion: A claim of absence, judged on the paper's test, the Mann-Whitney U test at P < 0.05\n    (legend of Fig. S3; Methods, Statistics), n = 6 per group, for each of the three measures.\n    Reproduced when none of the three tests is significant and both means are within their SEM;\n    not reproduced when any test is significant. Effect sizes are reported.\n- id: fig3d-cohort1-pca\n  statement: In cohort 1, PCA separates HAZ from LAZ along PC1, with no separate clusters for\n    males and females.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 5; Fig. 3d\n  quote: PCA again revealed a clear separation between HAZ and LAZ along PC1 of the plot, but no\n    separate clusters for male and female fish from the respective lines (Fig. 3 d)\n  criterion: PCA of the 12 cohort 1 samples on the 200 most variable genes (legend of Fig. 3d).\n    Reproduced when a PC1 threshold puts all HAZ on one side and all LAZ on the other, and within\n    each line the sexes are not separated by a PC1 or PC2 threshold; partially reproduced when at\n    most one sample is on the wrong side of the PC1 split. Readings vst and rlog (header, item 4).\n- id: fig3g-cohort1-female-degs\n  statement: In cohort 1, female HAZ have 243 protein-coding DEGs against female LAZ, 110\n    upregulated and 133 downregulated.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 5; Fig. 3g\n  quote: female high aggression zebrafish (HAZf) had 243 protein-coding DEGs (110 upregulated and\n    133 downregulated) compared to female low aggression zebrafish (LAZf) from this cohort (Fig. 3\n    g)\n  expected:\n  - quantity: protein-coding DEGs, cohort 1 HAZf against LAZf\n    value: 243\n    tolerance: 24.3\n  - quantity: up in HAZf\n    value: 110\n    tolerance: 11\n  - quantity: down in HAZf\n    value: 133\n    tolerance: 13.3\n  criterion: DESeq2, padj < 0.05 and |log2FC| > 2, protein-coding genes, cohort 1 females (3 to 4\n    per group, legend of Fig. 3g). Reproduced when, under one reading of the design and LFC test\n    (header, items 2 and 3), all three counts are within tolerance.\n- id: fig3h-cohort1-male-degs\n  statement: In cohort 1, male HAZ have 209 protein-coding DEGs against male LAZ, 97 upregulated and\n    112 downregulated.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 5; Fig. 3h\n  quote: male high aggression zebrafish (HAZm) had 209 protein-coding DEGs (97 upregulated and 112\n    downregulated) compared to male low aggression zebrafish (LAZm) (Fig. 3 h)\n  expected:\n  - quantity: protein-coding DEGs, cohort 1 HAZm against LAZm\n    value: 209\n    tolerance: 20.9\n  - quantity: up in HAZm\n    value: 97\n    tolerance: 9.7\n  - quantity: down in HAZm\n    value: 112\n    tolerance: 11.2\n  criterion: As fig3g-cohort1-female-degs, on the cohort 1 males (2 to 3 per group). Reproduced\n    when, under one reading, all three counts are within tolerance.\n- id: fig3ef-cohort1-clustering\n  statement: In cohort 1, hierarchical clustering on the DEGs separates HAZ from LAZ samples, for\n    females and for males.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 5; Fig. 3e and 3f\n  quote: hierarchical clustering revealed a clear separation of HAZ and LAZ samples for both male\n    and female fish (Fig. 3 e, f)\n  depends_on:\n  - fig3g-cohort1-female-degs\n  - fig3h-cohort1-male-degs\n  criterion: Per sex, clustering of that sex's cohort 1 samples on that comparison's DEGs (header,\n    item 5). Reproduced when, for both sexes, the first split of the dendrogram separates HAZ\n    from LAZ; partially reproduced for one sex.\n- id: figs4-cohort1-sex-degs\n  statement: In cohort 1, only 4 genes differ between female and male HAZ and 12 between female and\n    male LAZ.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 5; Additional file 1, Fig. S4\n  quote: only 4 genes were differentially expressed between HAZf and HAZm and 12 genes between LAZf\n    and LAZm indicating only minor sex-specific effects within the groups\n  expected:\n  - quantity: DEGs, cohort 1 HAZf against HAZm\n    value: 4\n    tolerance: 0.4\n  - quantity: DEGs, cohort 1 LAZf against LAZm\n    value: 12\n    tolerance: 1.2\n  criterion: DESeq2, padj < 0.05 and |log2FC| > 2 (legend of Fig. S4). Readings protein-coding or\n    all genes, crossed with the design and LFC readings (header, items 2 and 3). Reproduced when\n    both counts match under one reading; partially reproduced when both are below 20 (the paper's\n    point, few sex DEGs against hundreds between lines) but the counts differ.\n- id: figs5-cohort2-behaviour\n  statement: The cohort 2 fish differ extremely in mirror interaction between HAZ and LAZ (main\n    effect F(1,20) = 110.487, P < 0.001), with no sex difference; HAZ spent on average 1117.95 s in\n    the mirror zone and LAZ 3.93 s, half of the LAZ not interacting at all.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 6; Additional file 1, Fig. S5\n  quote: we detected extreme differences in mirror interaction between HAZ and LAZ (main effect\n    ... but no sex differences. HAZ spent on average 1117.95 s in the mirror zone during the testing\n    period, whereas LAZ interacted with the mirror for an average of only 3.93 s with half of the\n    LAZ fish not interacting with the mirror at all\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  statistics:\n  - about: HAZ against LAZ, time interacting with the mirror\n    test: two-way ANOVA, main effect of phenotype\n    statistic: F(1,20) = 110.487\n    p: 0.001\n    p_relation: \"<\"\n    n: 6 fish per group (HAZf, HAZm, LAZf, LAZm)\n  expected:\n  - quantity: HAZ mean time in the mirror zone\n    value: 1117.95\n    tolerance: 111.8\n    unit: s\n  - quantity: LAZ mean time in the mirror zone\n    value: 3.93\n    tolerance: 0.39\n    unit: s\n  - quantity: LAZ fish not interacting with the mirror\n    value: 6\n    tolerance: 0.6\n  criterion: Two-way ANOVA (phenotype by sex) on time interacting with the mirror, n = 6 per group\n    (legend of Fig. S5; Methods, Statistics). Reproduced when the phenotype effect has P < 0.001,\n    the sex effect has P >= 0.05, and the means and the count of LAZ with zero time are within\n    tolerance.\n- id: fig4a-cohort2-pca\n  statement: In cohort 2, PCA separates HAZ from LAZ along PC1, which explains 48% of the variance,\n    and males and females do not form separate clusters.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 6; Fig. 4a\n  quote: PCA revealed a clear separation of HAZ and LAZ along PC1 of the plot explaining 48% of the\n    total variance. In contrast, male and female zebrafish did not form separate clusters (Fig. 4\n    a)\n  expected:\n    quantity: variance explained by PC1, cohort 2\n    value: 48\n    tolerance: 4.8\n    unit: percent\n  criterion: PCA of the 24 cohort 2 samples on the 200 most variable genes (legend of Fig. 4a).\n    Reproduced when a PC1 threshold separates all HAZ from all LAZ, PC1 explains 48% within\n    tolerance, and within each line the sexes are not separated by a PC1 or PC2 threshold, under\n    the vst or the rlog reading (header, item 4).\n- id: fig4bc-cohort2-female-degs\n  statement: In cohort 2, female HAZ have 549 protein-coding DEGs against female LAZ, 266\n    upregulated and 283 downregulated, and clustering on them separates HAZ from LAZ.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 6; Fig. 4b and 4c\n  quote: female mirror fighters (HAZf) of this cohort had 549 protein-coding DEGs (266 upregulated\n    and 283 downregulated) compared to the least aggressive female LAZ (LAZf) ... Hierarchical\n    clustering of samples revealed a clear separation between HAZ and LAZ\n  expected:\n  - quantity: protein-coding DEGs, cohort 2 HAZf against LAZf\n    value: 549\n    tolerance: 54.9\n  - quantity: up in HAZf\n    value: 266\n    tolerance: 26.6\n  - quantity: down in HAZf\n    value: 283\n    tolerance: 28.3\n  criterion: DESeq2, padj < 0.05 and |log2FC| > 2, protein-coding genes, 6 HAZf and 6 LAZf (legend\n    of Fig. 4b). Reproduced when, under one reading of design and LFC test (header, items 2 and\n    3), all three counts are within tolerance and the first split of the sample dendrogram on\n    these DEGs separates HAZf from LAZf (item 5); partially reproduced when only one of the two\n    parts holds.\n- id: fig4de-cohort2-male-degs\n  statement: In cohort 2, male HAZ have 494 protein-coding DEGs against male LAZ, 251 upregulated\n    and 243 downregulated, and clustering on them separates HAZ from LAZ.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 6; Fig. 4d and 4e\n  quote: male mirror fighters (HAZm) of this cohort had 494 protein-coding DEGs compared to LAZm\n    (251 upregulated and 243 downregulated; Fig. 4 d, e) and hierarchical clustering of samples\n    also revealed a clear separation between HAZ and LAZ (Fig. 4 d)\n  expected:\n  - quantity: protein-coding DEGs, cohort 2 HAZm against LAZm\n    value: 494\n    tolerance: 49.4\n  - quantity: up in HAZm\n    value: 251\n    tolerance: 25.1\n  - quantity: down in HAZm\n    value: 243\n    tolerance: 24.3\n  criterion: As fig4bc-cohort2-female-degs, on 6 HAZm and 6 LAZm.\n- id: figs6-s7-top-degs-as3mt\n  statement: The most significant DEG between HAZ and LAZ of cohort 2 is as3mt in both sexes; the\n    10 most significant DEGs are as3mt, slc4a1ap, arl4ab, ptgr1, sccpdha.1, wdr1, dgcr2, ublcp1,\n    st6galnac3 and aacs in females, and as3mt, ptgr1, arl4ab, sccpdha.1, slc4a1ap, ublcp1, dgcr2,\n    fbxo31, aacs and st6galnac3 in males.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 7; Additional file 1, Figs. S6 and S7\n  quote: Strikingly, the most significant DEGs between conditions in both males and females is\n    as3mt indicating an important role during mirror fights independent of sex\n  depends_on:\n  - fig4bc-cohort2-female-degs\n  - fig4de-cohort2-male-degs\n  criterion: Ranking as in header item 6. Reproduced when as3mt ranks first in both sexes and at\n    least 8 of each sex's 10 named genes are in that sex's reproduced top 10; partially reproduced\n    when as3mt is first in one sex or within the top 3 in both, or when 6 or 7 of the named genes\n    are found per sex.\n- id: fig4f-cohort2-sex-overlap\n  statement: Most cohort 2 DEGs are shared between the sexes, 313 genes being DEGs in both HAZf\n    against LAZf and HAZm against LAZm; of the 25 and 100 most significant DEGs, 21 and 71 are\n    shared.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 7; Fig. 4f\n  quote: most DEGs between HAZf and LAZf (313 genes) of this cohort are also differentially\n    expressed between HAZm and LAZm and vice versa (Fig. 4 f). This overlap is also very high when\n    analysing, for example, the 25 most significant (21 differentially expressed in HAZf vs. LAZf\n    and HAZm vs. LAZm) or the 100 most significant DEGs in both comparisons (71 differentially\n    expressed\n  depends_on:\n  - fig4bc-cohort2-female-degs\n  - fig4de-cohort2-male-degs\n  expected:\n  - quantity: DEGs shared by the female and male cohort 2 comparisons\n    value: 313\n    tolerance: 31.3\n  - quantity: shared among the 25 most significant\n    value: 21\n    tolerance: 2.1\n  - quantity: shared among the 100 most significant\n    value: 71\n    tolerance: 7.1\n  criterion: Intersection of the DEG sets of the two claims named in depends_on. The text leaves\n    open how the top 25 and 100 are compared; readings (a) genes in both top-N lists, (b) genes of\n    one sex's top N that are DEGs in the other sex (either sex). Reproduced when the 313 overlap\n    and, under one reading, both top-N counts are within tolerance.\n- id: fig4ghi-cohort2-sex-degs\n  statement: Within cohort 2, female HAZ have 7 DEGs against male HAZ (5 up, 2 down) and female LAZ\n    5 against male LAZ (3 up, 2 down); three of them (f13a1a.1, iodothyronine deiodinase 2 and\n    phosphate cytidylyltransferase 1B, choline b) are shared by both comparisons.\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 7; Fig. 4g to 4i\n  quote: HAZf zebrafish had 7 DEGs (5 upregulated and 2 downregulated) compared to HAZm (Fig. 4 g)\n    and LAZf showed 5 DEGs (3 upregulated and 2 downregulated) compared to LAZm (Fig. 4 h). Three of\n    these DEGs\n  expected:\n  - quantity: DEGs, cohort 2 HAZf against HAZm\n    value: 7\n    tolerance: 0.7\n  - quantity: DEGs, cohort 2 LAZf against LAZm\n    value: 5\n    tolerance: 0.5\n  - quantity: DEGs shared by both sex comparisons\n    value: 3\n    tolerance: 0.3\n  criterion: DESeq2, padj < 0.05 and |log2FC| > 2, 6 per group (legends of Fig. 4g, 4h). Readings\n    protein-coding or all genes, crossed with design and LFC readings (header, items 2 and 3).\n    Reproduced when, under one reading, the three counts match and the three named genes are\n    the shared ones; partially reproduced when both counts are below 20 and f13a1a.1 is a DEG in\n    both comparisons.\n- id: fig5-stable-breeding-degs\n  statement: The DEGs between HAZ and LAZ without mirror exposure overlap by 32 to 42 genes with\n    each mirror-exposed comparison, with a core of 28 genes present in all comparisons; removing\n    ptgr1 and lonrf1, already DEGs in F0, leaves 26 genes changed by selective breeding (Table 1).\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 8; Fig. 5a to 5e; Additional file 3, Table 1\n  quote: These comparisons revealed an overlap of 32-42 DEGs (Fig. 5 a–d) with a core set of 28\n    genes present in all comparisons (Fig. 5 e). When subtracting genes that were already\n    differentially expressed in the F0 generation ( ptgr1 and lonrf1 ), 26 genes remained\n  depends_on:\n  - f0-few-degs\n  - fig3b-f4-baseline-degs\n  - fig3g-cohort1-female-degs\n  - fig3h-cohort1-male-degs\n  - fig4bc-cohort2-female-degs\n  - fig4de-cohort2-male-degs\n  expected:\n  - quantity: overlap of baseline DEGs with each mirror-exposed comparison (range)\n    value: 37\n    tolerance: 9.2\n  - quantity: core DEGs in all comparisons\n    value: 28\n    tolerance: 2.8\n  - quantity: core DEGs after removing F0 DEGs\n    value: 26\n    tolerance: 2.6\n  criterion: Intersections of the baseline DEG set with each of the four cohort 1 and cohort 2 DEG\n    sets (Fig. 5 a to d; the range 32 to 42 widened by 10% of each bound gives 28.8 to 46.2, encoded\n    above as 37 plus or minus 9.2), and of all five sets (Fig. 5e; the legend of Fig. 5e names only\n    the four mirror-exposed comparisons, so readings (a) all five sets, (b) the four mirror-exposed\n    sets intersected and then with baseline, give the same set). Reproduced when each pairwise\n    overlap is in range, the core count is within tolerance and at least 22 of the 26 genes of\n    Additional file 3, Table 1 are in the reproduced core.\n- id: mirror-induced-degs\n  statement: Removing the stable breeding DEGs and the cohort 1 against cohort 2 overlap from the\n    cohort 2 DEG lists leaves 395 DEGs in females and 372 in males, most likely induced by mirror\n    fighting (Tables 2 and 3).\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 8; Fig. 5f and 5g; Additional files 4 and 5\n  quote: This results in two lists of genes of 395 and 372 DEGs (Additional file 4 : Table 2,\n    Additional file 5 : Table 3) for females and males respectively, which are most likely induced\n    by mirror fighting\n  depends_on:\n  - fig5-stable-breeding-degs\n  expected:\n  - quantity: mirror-induced DEGs, females\n    value: 395\n    tolerance: 39.5\n  - quantity: mirror-induced DEGs, males\n    value: 372\n    tolerance: 37.2\n  criterion: Per sex, the cohort 2 DEGs minus the 26 stable genes of Table 1 and minus the DEGs\n    shared by cohort 1 and cohort 2 of that sex (Fig. 5f, 5g). Reproduced when both counts are\n    within tolerance and at least 80% of the genes in Additional files 4 and 5 are in the\n    reproduced lists.\n- id: figs8-qpcr-validation\n  statement: RNAseq and qPCR log2 fold changes of 6 DEGs between HAZm and LAZm correlate positively\n    (Pearson r = 0.869, p = 0.02).\n  source: Results, Selective breeding and mirror exposure strongly alter the brain transcriptome,\n    paragraph 9; Additional file 1, Fig. S8\n  quote: There was a significant positive correlation between the RNAseq and qPCR expression changes\n    (Pearson correlation coefficient of 0.869, p = 0.02)\n  data: with_inputs\n  depends_on:\n  - fig4de-cohort2-male-degs\n  statistics:\n  - test: Pearson correlation\n    statistic: r = 0.869\n    p: 0.02\n    n: 6 genes (as3mt, npy8br, cd164, ptgr1, fzd4, col12a1b)\n  expected:\n    quantity: Pearson r, RNAseq against qPCR log2 fold change\n    value: 0.869\n    tolerance: 0.087\n  criterion: The qPCR log2 fold changes (HAZm against LAZm, ddCq calibrated on the LAZm mean,\n    Methods, qPCR validation) come from Additional file 2 (publisher supplementary file\n    12915_2022_1298_MOESM2_ESM), measured on separate fish. The RNAseq log2 fold changes of the\n    6 genes come from the dataset, cohort 2 HAZm against LAZm (readings of header item 2).\n    Reproduced when r is within tolerance and p < 0.05.\n- id: fig6-david-female\n  statement: DAVID analysis of the cohort 2 HAZf against LAZf DEGs gives 8 enriched annotation\n    clusters (enrichment score at least 1.3); the top cluster (score 4.35) contains immune\n    response, with immunoglobulin (2.56) and chemokine (1.89) clusters also enriched.\n  source: Results, Pathway analysis reveals an enrichment of immune-related pathways, paragraph 1;\n    Fig. 6a\n  quote: revealing 8 significantly enriched annotation clusters (enrichment score ≥1.3) in HAZf\n    animals compared to LAZf from this cohort (Fig. 6 ). The most enriched annotation cluster for\n    the HAZf vs LAZf comparison (cluster 1, enrichment score: 4.35) contains the GO term “immune\n    response”\n  depends_on:\n  - fig4bc-cohort2-female-degs\n  expected:\n  - quantity: enriched clusters, HAZf against LAZf\n    value: 8\n    tolerance: 0.8\n  - quantity: enrichment score of the immune response cluster\n    value: 4.35\n    tolerance: 0.435\n  - quantity: enrichment score of the immunoglobulin cluster\n    value: 2.56\n    tolerance: 0.256\n  - quantity: enrichment score of the chemokine cluster\n    value: 1.89\n    tolerance: 0.189\n  criterion: DAVID functional annotation clustering of the DEGs, cutoff enrichment score 1.3\n    (Methods, Bioinformatics); version and input readings as in header item 8, so the outcome\n    rests on the current DAVID release. Reproduced when the top cluster contains immune response\n    and, under one input reading, a cluster with immunoglobulin terms and one with chemokine terms\n    reach 1.3 or more; the counts and scores are reported against the expected values, which are\n    matched when within tolerance. Partially reproduced when an immune cluster is enriched but\n    not first.\n- id: fig7-david-male\n  statement: DAVID analysis of the cohort 2 HAZm against LAZm DEGs gives 5 enriched clusters,\n    including an immunoglobulin and immune response cluster (score 1.66) and a TNFR cytokine\n    cluster (score 1.48).\n  source: Results, Pathway analysis reveals an enrichment of immune-related pathways, paragraph 2;\n    Fig. 7a\n  quote: in male animals when comparing HAZm with LAZm (cluster 4, enrichment score: 1.66, Fig. 7 a).\n    In addition, this comparison showed another enriched cluster (cluster 5, enrichment score:\n    1.48) related to cytokine action\n  depends_on:\n  - fig4de-cohort2-male-degs\n  expected:\n  - quantity: enriched clusters, HAZm against LAZm\n    value: 5\n    tolerance: 0.5\n  - quantity: enrichment score of the immunoglobulin cluster\n    value: 1.66\n    tolerance: 0.166\n  - quantity: enrichment score of the TNFR cluster\n    value: 1.48\n    tolerance: 0.148\n  criterion: As fig6-david-female, on the male DEGs. Reproduced when, under one input reading, a\n    cluster with immunoglobulin or immune response terms and a cluster with TNFR terms reach 1.3\n    or more.\n- id: fig67-david-oxidoreductase-membrane\n  statement: Both cohort 2 comparisons have an enriched oxidoreductase cluster (scores 2.71 in\n    females, 2.57 in males) and an enriched membrane cluster (1.99 and 2.13).\n  source: Results, Pathway analysis reveals an enrichment of immune-related pathways, paragraphs 3\n    and 4; Figs. 6a and 7a\n  quote: both comparisons (HAZf vs LAZf and HAZm vs LAZm) revealed an enriched cluster (enrichment\n    score: 2.71 and 2.57, respectively) containing the GO terms “oxidoreductase activity”\n  depends_on:\n  - fig4bc-cohort2-female-degs\n  - fig4de-cohort2-male-degs\n  expected:\n  - quantity: oxidoreductase cluster score, females\n    value: 2.71\n    tolerance: 0.271\n  - quantity: oxidoreductase cluster score, males\n    value: 2.57\n    tolerance: 0.257\n  - quantity: membrane cluster score, females\n    value: 1.99\n    tolerance: 0.199\n  - quantity: membrane cluster score, males\n    value: 2.13\n    tolerance: 0.213\n  criterion: As fig6-david-female. Reproduced when, under one input reading, both comparisons have\n    an oxidoreductase cluster and a membrane cluster at 1.3 or more; scores are compared with the\n    expected values.\n- id: david-sex-none\n  statement: DAVID finds no enriched pathway for HAZf against HAZm or LAZf against LAZm.\n  source: Results, Pathway analysis reveals an enrichment of immune-related pathways, paragraph 5\n  quote: As expected, due to the low number of DEGs, pathway analysis did not show any enriched\n    pathways for HAZf vs HAZm and LAZf vs LAZm\n  depends_on:\n  - fig4ghi-cohort2-sex-degs\n  criterion: A claim of absence, judged on the paper's test, DAVID functional annotation\n    clustering with cutoff 1.3 (Methods, Bioinformatics). Reproduced when no cluster reaches 1.3\n    in either comparison; not reproduced when one does.\n- id: immune-genes-up-in-haz\n  statement: Of the 4 differentially expressed chemokine receptors, xcr1a.1, xcr1b.1 and ccr11.1,\n    and both chemokine ligands cxcl12b and ccl35.2, are more highly expressed in male and female\n    HAZ than in LAZ, while ptgr1 is downregulated.\n  source: Discussion, paragraph 5; Figs. 6b to 6g and 7b to 7g\n  quote: 3 out of 4 differentially expressed chemokine receptors ( xcr1a.1 , xcr1b.1 , ccr11.1 ) and\n    both chemokine receptor ligands ( cxcl12b , ccl35.2 ) show higher expression in male and female\n    HAZ samples compared to respective LAZ samples\n  depends_on:\n  - fig4bc-cohort2-female-degs\n  - fig4de-cohort2-male-degs\n  criterion: Cohort 2 DESeq2 log2 fold changes, HAZ against LAZ, per sex. The text and Figs. 6\n    and 7 do not show every gene in both sexes (xcr1a.1 and cxcl12b in Fig. 6 only, ccl35.2 in\n    Fig. 7 only), so the sign is judged in both sexes and significance only where the figure\n    shows the gene. Reproduced when all five genes have positive log2FC in both sexes and ptgr1\n    negative in both, and each gene shown in a figure is a DEG there; partially reproduced when\n    four of the five do.\n- id: fig8a-wgcna-modules\n  statement: WGCNA on cohort 2 finds 18 co-expression modules of 41 to 5093 genes, of which 12 are\n    significantly associated with aggression duration or experimental group.\n  source: Results, Weighted gene co-expression network analysis reveals unique gene modules\n    associated with high and low mirror aggression, paragraph 1; Fig. 8a\n  quote: were able to identify 18 co-expression gene modules containing between 41 and 5093 genes\n    (Fig. 8 a) ... yielding 12 gene co-expression modules that were significantly associated with\n    aggression duration and/or the experimental groups\n  data: with_inputs\n  expected:\n  - quantity: modules\n    value: 18\n    tolerance: 1.8\n  - quantity: smallest module\n    value: 41\n    tolerance: 4.1\n    unit: genes\n  - quantity: largest module\n    value: 5093\n    tolerance: 509.3\n    unit: genes\n  - quantity: modules associated with duration or a group\n    value: 12\n    tolerance: 1.2\n  criterion: WGCNA as in header item 7 (Methods, Bioinformatics; soft power 8; 50% most variable\n    normalized genes of the 24 cohort 2 samples). Whether the grey (unassigned) module is among\n    the 18 is open; readings with and without it. Association is the Pearson correlation of\n    module eigengenes with the four 0/1 group indicators and with aggression duration, p < 0.05\n    (corPvalueStudent, as in the tutorial). Aggression duration per fish (time interacting with\n    the mirror in the 1 h test) is in Additional file 2 (publisher supplementary file\n    12915_2022_1298_MOESM2_ESM) unless the dataset holds it. Reproduced when, under one reading,\n    the module count and the associated count are within tolerance; the size range is reported.\n- id: fig8b-magenta-module\n  statement: One module (magenta) is associated with aggression duration and all four groups,\n    correlating strongly with aggression duration (r = 0.93), positively with HAZm and HAZf (r =\n    0.57 each) and negatively with LAZm (r = -0.59) and LAZf (r = -0.56).\n  source: Results, Weighted gene co-expression network analysis reveals unique gene modules\n    associated with high and low mirror aggression, paragraphs 1 and 2; Fig. 8a and 8b\n  quote: This is most obvious for module magenta that shows a very strong positive correlation with\n    aggression duration ( r p = 0.93), moderate positive correlations with HAZm ( r p = 0.57) and\n    HAZf ( r p = 0.57), but also moderate negative correlations with LAZm ( r p = − 0.59) and LAZf\n    ( r p = − 0.56)\n  data: with_inputs\n  depends_on:\n  - fig8a-wgcna-modules\n  expected:\n  - quantity: magenta eigengene against aggression duration, r\n    value: 0.93\n    tolerance: 0.093\n  - quantity: magenta against HAZm, r\n    value: 0.57\n    tolerance: 0.057\n  - quantity: magenta against HAZf, r\n    value: 0.57\n    tolerance: 0.057\n  - quantity: magenta against LAZm, r\n    value: -0.59\n    tolerance: 0.059\n  - quantity: magenta against LAZf, r\n    value: -0.56\n    tolerance: 0.056\n  criterion: The reproduced module matched to magenta is the one sharing the most genes with the\n    magenta gene lists of Additional files 7 and 8 (under paper/). Reproduced when, under one\n    reading of header item 7, its five correlations are significant (p < 0.05) with the signs\n    given and within tolerance; partially reproduced when all five are significant with the right\n    signs but some r fall outside tolerance.\n- id: magenta-deg-overlap\n  statement: 42.6% of the HAZf against LAZf DEGs (234 genes) and 49.8% of the HAZm against LAZm DEGs\n    (246 genes) are in module magenta, as are all 10 most significant DEGs and 90 and 85 of the 100\n    most significant DEGs of females and males.\n  source: Results, Weighted gene co-expression network analysis reveals unique gene modules\n    associated with high and low mirror aggression, paragraph 2; Additional files 7 and 8\n  quote: 42.6% of the DEGs (234 genes) between HAZf and LAZf and 49.8% of the DEGs (246 genes)\n    between HAZm and LAZm are part of this module ... Strikingly, all of the 10 most significant\n    DEGs from DESeq2 differential expression analysis are part of module magenta. In addition, 85\n    of the 100 most significant DEGs between HAZm and LAZm and 90 of the 100 most significant DEGs\n    between HAZf and LAZf are part of module magenta as well\n  data: with_inputs\n  depends_on:\n  - fig8b-magenta-module\n  - fig4bc-cohort2-female-degs\n  - fig4de-cohort2-male-degs\n  - figs6-s7-top-degs-as3mt\n  expected:\n  - quantity: female DEGs in magenta\n    value: 234\n    tolerance: 23.4\n  - quantity: male DEGs in magenta\n    value: 246\n    tolerance: 24.6\n  - quantity: top 100 female DEGs in magenta\n    value: 90\n    tolerance: 9\n  - quantity: top 100 male DEGs in magenta\n    value: 85\n    tolerance: 8.5\n  criterion: Intersections of the reproduced DEG sets with the reproduced magenta module. The\n    percentages 42.6 and 49.8 do not equal 234/549 and 246/494 (42.6% of 549 is 234 genes only if\n    the denominator is a set of about 549, which holds for females; 246/494 is 49.8%), so the\n    counts are the expected values. Reproduced when all four counts are within tolerance and the\n    10 most significant DEGs of each sex are all in the module; partially reproduced when the\n    counts hold but up to two of the top 10 fall outside.\n- id: fig8cd-darkred-lightyellow\n  statement: Module dark red correlates negatively with aggression duration (r = -0.69) and HAZm\n    (r = -0.52) and positively with LAZf (r = 0.65); module light yellow correlates positively\n    with aggression duration (r = 0.57) and HAZf (r = 0.61) and negatively with LAZm (r = -0.45).\n    They overlap less with the DEGs (dark red 17 male and 28 female DEGs, light yellow 8 and 15).\n  source: Results, Weighted gene co-expression network analysis reveals unique gene modules\n    associated with high and low mirror aggression, paragraphs 1 and 2; Fig. 8a, 8c and 8d\n  quote: Module dark red, which is negatively correlated with aggression duration ( r p = − 0.69)\n    and HAZm ( r p = − 0.52), but positively correlated with LAZf ( r p = 0.65) ... module light\n    yellow, which positively correlated with aggression duration ( r p = 0.57) and HAZf ( r p =\n    0.61), but negatively correlated with LAZm ( r p = − 0.45)\n  data: with_inputs\n  depends_on:\n  - fig8a-wgcna-modules\n  expected:\n  - quantity: dark red against aggression duration, r\n    value: -0.69\n    tolerance: 0.069\n  - quantity: dark red against HAZm, r\n    value: -0.52\n    tolerance: 0.052\n  - quantity: dark red against LAZf, r\n    value: 0.65\n    tolerance: 0.065\n  - quantity: light yellow against aggression duration, r\n    value: 0.57\n    tolerance: 0.057\n  - quantity: light yellow against HAZf, r\n    value: 0.61\n    tolerance: 0.061\n  - quantity: light yellow against LAZm, r\n    value: -0.45\n    tolerance: 0.045\n  - quantity: male DEGs in dark red\n    value: 17\n    tolerance: 1.7\n  - quantity: female DEGs in dark red\n    value: 28\n    tolerance: 2.8\n  - quantity: male DEGs in light yellow\n    value: 8\n    tolerance: 0.8\n  - quantity: female DEGs in light yellow\n    value: 15\n    tolerance: 1.5\n  criterion: No gene lists are published for these modules, so each is matched by its trait\n    pattern, the reproduced module other than magenta whose significant correlations have the\n    signs given (dark red, negative with duration and HAZm, positive with LAZf; light yellow,\n    positive with duration and HAZf, negative with LAZm). Reproduced when both patterns are found,\n    significant at p < 0.05, with r within tolerance; the DEG overlaps are reported against the\n    expected values. Partially reproduced when one pattern is found.\n- id: wgcna-duration-modules\n  statement: Seven modules are associated with aggression duration, ivory, magenta and light yellow\n    positively and dark slate blue, dark red, dark green and light cyan1 negatively.\n  source: Results, Weighted gene co-expression network analysis reveals unique gene modules\n    associated with high and low mirror aggression, paragraph 2; Fig. 8a\n  quote: Aggression duration was significantly associated with seven gene modules. Gene modules\n    ivory ... magenta and light yellow were positively correlated with mirror interaction, whereas\n    gene modules dark slate blue, dark red, dark green and light cyan1 were negatively correlated\n    with this behaviour\n  data: with_inputs\n  depends_on:\n  - fig8a-wgcna-modules\n  expected:\n  - quantity: modules associated with aggression duration\n    value: 7\n    tolerance: 0.7\n  - quantity: positively associated\n    value: 3\n    tolerance: 0.3\n  - quantity: negatively associated\n    value: 4\n    tolerance: 0.4\n  criterion: Count of reproduced modules whose eigengene correlates with aggression duration at p\n    < 0.05, by sign. Reproduced when, under one reading of header item 7, the counts match;\n    partially reproduced when the total is 5 to 9 with both signs present.\n- id: fig1b-f0-variation\n  statement: F0 fish vary widely in mirror aggression, from 0 to 178.06 s in the 5 min test, with\n    no difference between males and females.\n  source: Results, High mirror-induced aggression phenotype is heritable over generations,\n    paragraph 1; Fig. 1b\n  quote: These zebrafish exhibited a large variation in aggression ranging from 0 to 178.06 s during\n    a standard 5 min observation period with no differences between males and females\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  expected:\n  - quantity: maximum F0 aggression time\n    value: 178.06\n    tolerance: 17.8\n    unit: s\n  - quantity: minimum F0 aggression time\n    value: 0\n    tolerance: 0\n    unit: s\n  criterion: The sex comparison is a claim of absence; its test is not named in the text, and the\n    Methods give the Mann-Whitney U test for two-group differences at P < 0.05 (Statistics).\n    Reproduced when the range matches and that test finds no sex difference among the 40 F0 fish.\n- id: fig1c-f0-extremes\n  statement: The 10 most aggressive F0 fish spend significantly more time in aggressive display than\n    the 10 least aggressive.\n  source: Fig. 1c\n  quote: The 10 most aggressive F0 zebrafish spent significantly more time in aggressive display\n    than the 10 least aggressive F0 zebrafish\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  statistics:\n  - test: Mann-Whitney U test\n    p: 0.05\n    p_relation: \"<\"\n    n: 10 fish per group\n  criterion: Mann-Whitney U test (legend of Fig. 1), top 10 against bottom 10 F0 fish by aggression\n    time. Reproduced when P < 0.05 with the top 10 higher.\n- id: fig1dg-juvenile-heritability\n  statement: Juvenile HAZ are more aggressive than LAZ in the F1, F3 and F4 generations, but not in\n    F2.\n  source: Results, High mirror-induced aggression phenotype is heritable over generations,\n    paragraph 1; Fig. 1d to 1g\n  quote: F1 HAZ are on average more aggressive towards their mirror image than F1 LAZ at 1 month of\n    age (i.e. juvenile zebrafish, Fig. 1 d). Although F2 juvenile HAZ and LAZ did not show\n    differences in mirror aggression (Fig. 1 e), F3 and F4 juvenile fish did, again with HAZ being\n    on average more aggressive than LAZ (Fig. 1 f, g)\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  statistics:\n  - about: F1, F3 and F4 juveniles, HAZ against LAZ\n    test: Mann-Whitney U test\n    p: 0.05\n    p_relation: \"<\"\n    n: 85 to 96 (F1), 38 to 98 (F3), 34 to 90 (F4) fish per group\n  criterion: Mann-Whitney U test per generation at P < 0.05 (legend of Fig. 1). F2 is a claim of\n    absence on the same test (n = 100 per group). Reproduced when F1, F3 and F4 are significant\n    with HAZ higher and F2 is not significant; partially reproduced when three of the four\n    generations agree.\n- id: fig1hk-adult-heritability\n  statement: Preselected adult HAZ are more aggressive than preselected adult LAZ in every\n    generation from F1 to F4.\n  source: Results, High mirror-induced aggression phenotype is heritable over generations,\n    paragraph 1; Fig. 1h to 1k\n  quote: these preselected adult HAZ were more aggressive than the preselected LAZ in all\n    generations investigated\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  statistics:\n  - test: Mann-Whitney U test\n    p: 0.05\n    p_relation: \"<\"\n    n: 19 to 20 (F1), 14 to 20 (F2), 17 to 19 (F3), 15 to 19 (F4) fish per group\n  criterion: Mann-Whitney U test per generation at P < 0.05 (legend of Fig. 1). Reproduced when all\n    four are significant with HAZ higher; partially reproduced for three.\n- id: fig1-haz-increase-over-generations\n  statement: Mean aggression of HAZ, especially preselected adults, appears to increase over\n    generations, while juvenile LAZ stay stable and adult LAZ tend to increase.\n  source: Results, High mirror-induced aggression phenotype is heritable over generations,\n    paragraph 1; Fig. 1d to 1k\n  quote: it appears that HAZ (especially preselected adult fish) became more aggressive over\n    generations as suggested by increasing average times spent in an aggressive display. In\n    contrast, LAZ remained stable (juvenile fish) or tended to increase in average aggression\n    levels (adult fish)\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  criterion: The paper reports no test; it reads group means. Readings of \"increasing\" (a) the\n    means rise from each generation to the next, (b) the F4 mean exceeds the F1 mean. Reproduced\n    when, under one reading, the adult HAZ means increase and the juvenile HAZ means increase, and\n    the juvenile LAZ F4 mean is within 25% of the F1 mean (a standard choice for \"stable\", which\n    the paper does not define; the outcome rests on it). Means per group and generation are\n    reported.\n- id: fig1ln-prolonged-mirror\n  statement: In the 1 h mirror test, adult F4 HAZ are more aggressive than LAZ, with no difference\n    in distance travelled or time immobile.\n  source: Results, High mirror-induced aggression phenotype is heritable over generations,\n    paragraph 1; Fig. 1l to 1n\n  quote: HAZ were significantly more aggressive than LAZ without changes to locomotor activity (Fig.\n    1 l–n)\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  statistics:\n  - about: time interacting with the mirror, HAZ against LAZ\n    test: Mann-Whitney U test\n    p: 0.05\n    p_relation: \"<\"\n    n: 30 fish per group\n  criterion: Mann-Whitney U test at P < 0.05 (legend of Fig. 1). Reproduced when mirror time\n    differs with HAZ higher and distance travelled and time immobile do not differ (absence judged\n    on the same test).\n- id: fig2ad-anxiety\n  statement: Preselected adult HAZ and LAZ do not differ in time in the top zone of the novel tank\n    in F1 and F2, but in F3 and F4 HAZ spend more time in the top zone, indicating lower anxiety.\n  source: Results, Selective breeding for mirror aggression co-selects for anxiety, paragraph 1;\n    Fig. 2a to 2d\n  quote: Although these fish did not show differences in anxiety-like behaviour in the F1 and F2\n    generations (Fig. 2 a, b), further selective breeding led to changes in anxiety-like behaviour\n    between the groups. Specifically, in the F3 and F4 generations HAZ spent on average more time in\n    the top compartment of the NTD than LAZ\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  statistics:\n  - about: F3 and F4, HAZ against LAZ\n    test: Mann-Whitney U test\n    p: 0.01\n    p_relation: \"<\"\n    n: 13 to 21 fish per group\n  criterion: Mann-Whitney U test per generation (legend of Fig. 2; stars *** and ** are given for\n    F3 and F4, which panel has which is in the figure only, so P < 0.01 is the bound for both). F1\n    and F2 are claims of absence on the same test at P < 0.05. Reproduced when F3 and F4 have P <\n    0.01 with HAZ higher and F1 and F2 are not significant; partially reproduced when three of the\n    four agree.\n- id: fig2el-aggression-anxiety-correlation\n  statement: Aggression duration and time in the top zone correlate negatively in HAZ in F3 and F4,\n    with no correlation in F1 and F2.\n  source: Results, Selective breeding for mirror aggression co-selects for anxiety, paragraph 1;\n    Fig. 2e to 2l\n  quote: there was no correlation between aggression and anxiety in the F1 and F2 generations ...\n    However, analysis of the F3 and F4 generation revealed a significant negative correlation\n    between aggression duration and time in the top zone for HAZ (Fig. 2 k, l)\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  statistics:\n  - about: HAZ, F3 and F4\n    test: Pearson correlation\n    p: 0.05\n    p_relation: \"<\"\n    n: 18 to 20 HAZ per generation\n  criterion: Pearson correlation per line and generation at P < 0.05 (legend of Fig. 2; Methods,\n    Statistics). The r and p of Fig. 2k and 2l are printed in the panels only, which were not\n    available. Reproduced when the HAZ correlation is negative and significant in F3 and F4 and\n    no correlation is significant in F1 or F2 for either line (absence on the same test); LAZ in\n    F3 and F4 are reported (the legend says significant correlations are shown in the panels, so\n    any LAZ result is shown in Fig. 2g, 2h).\n- id: figs1-other-behaviour-similar\n  statement: F4 HAZ and LAZ do not differ in open field locomotion (distance, velocity, time\n    immobile, angular velocity), shoaling, social interaction or novel object boldness.\n  source: Results, Selective breeding for mirror aggression co-selects for anxiety, paragraph 2;\n    Additional file 1, Fig. S1\n  quote: We did not observe any other differences in behaviour including locomotor activity in the\n    open field test (distance moved, velocity, time spent immobile, and angular velocity), social\n    behaviour (shoaling and social interaction) and novel object boldness\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  criterion: A claim of absence. The legend of Fig. S1 names no test; the Methods (Statistics)\n    give the Mann-Whitney U test at P < 0.05 for two groups. Reproduced when none of the eight\n    measures (n = 12, 9 shoals, 12, 11 to 12 per group) differs on that test; not reproduced when\n    any does; effect sizes reported.\n- id: fig9ab-body-size\n  statement: HAZ used for RNAseq (cohort 2) are slightly bigger than LAZ independent of sex, in\n    standard length (F(1,20) = 9.269, p = 0.006) and height at nape (F(1,20) = 8.371, p = 0.009).\n  source: Results, HAZ and LAZ display morphometric differences, paragraph 1; Fig. 9a and 9b\n  quote: aggressive HAZ are slightly bigger than non-aggressive LAZ independent of sex as assessed by\n    standard length\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  statistics:\n  - about: standard length, phenotype main effect\n    test: two-way ANOVA\n    statistic: F(1,20) = 9.269\n    p: 0.006\n    n: 6 fish per group (HAZf, HAZm, LAZf, LAZm)\n  - about: height at nape, phenotype main effect\n    test: two-way ANOVA\n    statistic: F(1,20) = 8.371\n    p: 0.009\n    n: 6 fish per group\n  criterion: Two-way ANOVA (phenotype by sex) per measure (legend of Fig. 9; Methods, Statistics).\n    Reproduced when both phenotype main effects have p < 0.05 with HAZ larger and F within 10% of\n    the reported values; partially reproduced for one measure.\n- id: fig9df-stripes\n  statement: HAZ have darker 2D stripes (F(1,20) = 20.508, p < 0.001) and wider X1V interstripes\n    (F(1,20) = 10.195, p = 0.005), and female HAZ have narrower X1D interstripes than male HAZ and\n    female LAZ (sex by phenotype interaction F(1,20) = 10.674, p = 0.004); other coloration and\n    stripe widths are similar between lines.\n  source: Results, HAZ and LAZ display morphometric differences, paragraph 1; Fig. 9c to 9f;\n    Additional file 1, Fig. S9\n  quote: Body coloration as well as stripe and interstripe width was largely similar for HAZ and LAZ\n    ... but HAZ had darker 2D stripes\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  statistics:\n  - about: 2D stripe grayscale, phenotype main effect\n    test: two-way ANOVA\n    statistic: F(1,20) = 20.508\n    p: 0.001\n    p_relation: \"<\"\n  - about: X1V interstripe width, phenotype main effect\n    test: two-way ANOVA\n    statistic: F(1,20) = 10.195\n    p: 0.005\n  - about: X1D interstripe width, sex by phenotype interaction\n    test: two-way ANOVA followed by Tukey post hoc test\n    statistic: F(1,20) = 10.674\n    p: 0.004\n  criterion: Two-way ANOVA (phenotype by sex), Tukey post hoc test when the interaction is\n    significant (legend of Fig. 9). Reproduced when the three effects have p < 0.05 with the\n    stated directions (Tukey female HAZ below male HAZ and female LAZ for X1D) and no other stripe,\n    interstripe, fin or grayscale measure has a significant phenotype main effect.\n- id: figs9-sex-morphology\n  statement: Females have wider 1V and 2V stripes, narrower X0 and X1V interstripes and smaller anal\n    fins than males, and differ in 1V and 2V stripe colour, independent of mirror aggression\n    phenotype.\n  source: Results, HAZ and LAZ display morphometric differences, paragraph 1; Additional file 1,\n    Fig. S9; Fig. 9e\n  quote: females displaying larger 1V ... and 2V ... stripes than males independently of mirror\n    aggression phenotype, but smaller X0 ... and X1V ... interstripes\n  data: elsewhere\n  where: Additional file 2 of the paper (publisher supplementary file 12915_2022_1298_MOESM2_ESM,\n    doi:10.1186/s12915-022-01298-z), not supplied under paper/\n  statistics:\n  - about: 1V stripe width, sex main effect\n    test: two-way ANOVA\n    statistic: F(1,20) = 4.956\n    p: 0.038\n  - about: 2V stripe width, sex main effect\n    test: two-way ANOVA\n    statistic: F(1,20) = 28.687\n    p: 0.001\n    p_relation: \"<\"\n  - about: X0 interstripe width, sex main effect\n    test: two-way ANOVA\n    statistic: F(1,20) = 43.685\n    p: 0.001\n    p_relation: \"<\"\n  - about: X1V interstripe width, sex main effect\n    test: two-way ANOVA\n    statistic: F(1,20) = 10.827\n    p: 0.004\n  - about: anal fin area, sex main effect\n    test: two-way ANOVA\n    statistic: F(1,20) = 15.313\n    p: 0.001\n    p_relation: \"<\"\n  - about: 1V stripe grayscale, sex main effect\n    test: two-way ANOVA\n    statistic: F(1,20) = 5.002\n    p: 0.037\n  - about: 2V stripe grayscale, sex main effect\n    test: two-way ANOVA\n    statistic: F(1,20) = 6.806\n    p: 0.017\n  criterion: Two-way ANOVA (phenotype by sex) per measure, n = 6 per group (legend of Fig. S9).\n    Reproduced when all seven sex main effects have p < 0.05 with the stated directions (the\n    direction of the grayscale effects is not stated and is reported); partially reproduced for\n    five or six.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
p='claims/reichmann-2022.yaml'
s=open(p).read()
rep=[
("""  quote: revealing 8 significantly enriched annotation clusters (enrichment score ≥1.3) in HAZf
    animals compared to LAZf from this cohort (Fig. 6 ). The most enriched annotation cluster for
    the HAZf vs LAZf comparison (cluster 1, enrichment score: 4.35) contains the GO term “immune
    response”""",
"""  quote: 'revealing 8 significantly enriched annotation clusters (enrichment score ≥1.3) in HAZf
    animals compared to LAZf from this cohort (Fig. 6 ). The most enriched annotation cluster for
    the HAZf vs LAZf comparison (cluster 1, enrichment score: 4.35) contains the GO term “immune
    response”'"""),
("""  quote: in male animals when comparing HAZm with LAZm (cluster 4, enrichment score: 1.66, Fig. 7 a).
    In addition, this comparison showed another enriched cluster (cluster 5, enrichment score:
    1.48) related to cytokine action""",
"""  quote: 'in male animals when comparing HAZm with LAZm (cluster 4, enrichment score: 1.66, Fig. 7
    a). In addition, this comparison showed another enriched cluster (cluster 5, enrichment score:
    1.48) related to cytokine action'"""),
("""  quote: both comparisons (HAZf vs LAZf and HAZm vs LAZm) revealed an enriched cluster (enrichment
    score: 2.71 and 2.57, respectively) containing the GO terms “oxidoreductase activity”""",
"""  quote: 'both comparisons (HAZf vs LAZf and HAZm vs LAZm) revealed an enriched cluster (enrichment
    score: 2.71 and 2.57, respectively) containing the GO terms “oxidoreductase activity” ...
    (enrichment score: 1.99 and 2.13, respectively) in both HAZf vs LAZf and HAZm vs LAZm'"""),
("""    value: 37
    tolerance: 9.2""","""    value: 37.5
    tolerance: 8.7"""),
("encoded\n    above as 37 plus or minus 9.2)","encoded\n    above as 37.5 plus or minus 8.7)"),
("""    Intersections of the reproduced DEG sets with the reproduced magenta module. The
    percentages 42.6 and 49.8 do not equal 234/549 and 246/494 (42.6% of 549 is 234 genes only if
    the denominator is a set of about 549, which holds for females; 246/494 is 49.8%), so the
    counts are the expected values.""","""    Intersections of the reproduced DEG sets with the reproduced magenta module (the
    percentages are 234 of 549 and 246 of 494 DEGs, so the counts are the expected values)."""),
]
for a,b in rep:
    assert a in s, a[:60]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n "criterion: Intersections of the reproduced DEG" -A3 claims/reichmann-2022.yaml
```

```
Traceback (most recent call last):
  File "<stdin>", line 34, in <module>
AssertionError:     Intersections of the reproduced DEG sets with the reprod
739:  criterion: Intersections of the reproduced DEG sets with the reproduced magenta module. The
740-    percentages 42.6 and 49.8 do not equal 234/549 and 246/494 (42.6% of 549 is 234 genes only if
741-    the denominator is a set of about 549, which holds for females; 246/494 is 49.8%), so the
742-    counts are the expected values. Reproduced when all four counts are within tolerance and the
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
p='claims/reichmann-2022.yaml'
s=open(p).read()
rep=[
("""  quote: revealing 8 significantly enriched annotation clusters (enrichment score ≥1.3) in HAZf
    animals compared to LAZf from this cohort (Fig. 6 ). The most enriched annotation cluster for
    the HAZf vs LAZf comparison (cluster 1, enrichment score: 4.35) contains the GO term “immune
    response”""",
"""  quote: 'revealing 8 significantly enriched annotation clusters (enrichment score ≥1.3) in HAZf
    animals compared to LAZf from this cohort (Fig. 6 ). The most enriched annotation cluster for
    the HAZf vs LAZf comparison (cluster 1, enrichment score: 4.35) contains the GO term “immune
    response”'"""),
("""  quote: in male animals when comparing HAZm with LAZm (cluster 4, enrichment score: 1.66, Fig. 7 a).
    In addition, this comparison showed another enriched cluster (cluster 5, enrichment score:
    1.48) related to cytokine action""",
"""  quote: 'in male animals when comparing HAZm with LAZm (cluster 4, enrichment score: 1.66, Fig. 7
    a). In addition, this comparison showed another enriched cluster (cluster 5, enrichment score:
    1.48) related to cytokine action'"""),
("""  quote: both comparisons (HAZf vs LAZf and HAZm vs LAZm) revealed an enriched cluster (enrichment
    score: 2.71 and 2.57, respectively) containing the GO terms “oxidoreductase activity”""",
"""  quote: 'both comparisons (HAZf vs LAZf and HAZm vs LAZm) revealed an enriched cluster (enrichment
    score: 2.71 and 2.57, respectively) containing the GO terms “oxidoreductase activity” ...
    (enrichment score: 1.99 and 2.13, respectively) in both HAZf vs LAZf and HAZm vs LAZm'"""),
("""    value: 37
    tolerance: 9.2""","""    value: 37.5
    tolerance: 8.7"""),
("encoded\n    above as 37 plus or minus 9.2)","encoded\n    above as 37.5 plus or minus 8.7)"),
("""magenta module. The
    percentages 42.6 and 49.8 do not equal 234/549 and 246/494 (42.6% of 549 is 234 genes only if
    the denominator is a set of about 549, which holds for females; 246/494 is 49.8%), so the
    counts are the expected values.""","""magenta module (the
    percentages are 234 of 549 and 246 of 494 DEGs, so the counts are the expected values)."""),
]
for a,b in rep:
    assert a in s, a[:60]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/reichmann-2022.yaml paper/10.1186-s12915-022-01298-z.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -E "^\s{4,}[^-#].*: " claims/reichmann-2022.yaml; grep -n -E "^\s*(- )?[a-z_]+: .*: " claims/reichmann-2022.yaml | grep -v "^\S*#"
```

```
98:    value: 48
99:    tolerance: 0
101:    value: 3.48e+09
102:    tolerance: 3.48e+08
104:    value: 42.9
105:    tolerance: 20.3
106:    unit: million
108:    value: 67.5
109:    tolerance: 6.75
110:    unit: percent
129:    value: 6
130:    tolerance: 0.6
146:    quantity: variance explained by PC1, F4 unexposed
147:    value: 46
148:    tolerance: 4.6
149:    unit: percent
163:    value: 85
164:    tolerance: 8.5
166:    value: 22
167:    tolerance: 2.2
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
p='claims/reichmann-2022.yaml'
s=open(p).read()
rep=[("""  quote: Fish from the first cohort did not show any significant difference in behaviour during MIA
    (Additional file 1 : Fig. S3)""","""  quote: Fish from the first cohort did not show any significant difference in behaviour during MIA"""),
("""  quote: This results in two lists of genes of 395 and 372 DEGs (Additional file 4 : Table 2,
    Additional file 5 : Table 3) for females and males respectively, which are most likely induced
    by mirror fighting""","""  quote: This results in two lists of genes of 395 and 372 DEGs ... for females and males
    respectively, which are most likely induced by mirror fighting""")]
for a,b in rep:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/reichmann-2022.yaml paper/10.1186-s12915-022-01298-z.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i -E "rather|—" claims/reichmann-2022.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/reichmann-2022.yaml'))
c=d['claims'];print(len(c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))
from collections import Counter;print(Counter(x.get('data','dataset') for x in c))"; git status --short
```

```
43 11 43 26
Counter({'dataset': 23, 'elsewhere': 14, 'with_inputs': 6})
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/reichmann-2022.yaml
?? scripts
```

**Agent**

I wrote `claims/reichmann-2022.yaml` with 43 claims. The quote checker passes: 43 quotes, 20 statistical values, 0 problems.

**Text read:** the version of record from Europe PMC (PMC9059464, open-access JATS), which has the main text, Methods, figure legends and Declarations. The supplement under `paper/` was:
- Additional file 1: the legends of Figs. S1 to S9 and Tables 4 to 7.
- Additional files 3 to 8: Tables 1 to 3 and 8 to 10. Tables 9 and 10 list the genes of WGCNA module magenta.

The paper links no analysis code. The processing ran on a private Galaxy instance and in R (DESeq2 1.26, DAVID 6.8, WGCNA tutorial), so no repository was read.

**Claims:** 43. Every claim has a quote and a criterion, 26 have expected values and 11 have statistics.
- **23 use the dataset:** the RNAseq claims. These cover read depth, the F0 differentially expressed gene (DEG) count, the PCAs (46% and 48% on PC1), the DEG counts in each cohort and between the sexes, the top DEGs with as3mt first, the overlaps (313 shared, and the 28 and 26 core genes), the 395 and 372 mirror-induced lists, and the DAVID clusters and scores.
- **6 are `with_inputs`:** the qPCR correlation (r = 0.869) and the WGCNA claims. Their trait correlations need each fish's aggression duration, which is in Additional file 2 unless the dataset holds it.
- **14 are `elsewhere`:** all behaviour across generations, anxiety and its correlation, the other behaviour tests, the behaviour of the RNAseq cohorts, and body size and stripes. Their data are in Additional file 2.

**Details the paper leaves open, and the readings named:**
1. **HTSeq strandedness**, if counts must be made from reads: unstranded or stranded. The Methods say only "standard settings".
2. **DESeq2 design:** one run per pairwise comparison, or one run per experiment with a group factor and contrasts. DESeq2 1.26 defaults otherwise (unshrunken fold changes).
3. **The |LFC| > 2 cut:** a filter after the default test, or a test against the threshold (`lfcThreshold = 2`).
4. **Protein-coding only, or all genes,** where the text does not say: the F4 baseline count of 85, the sex comparisons, and Fig. 5.
5. **PCA transformation:** vst or rlog.
6. **Heat-map clustering:** a standard choice (Euclidean distance, complete linkage), with and without row z-scoring.
7. **Which DEGs are "most significant":** ranked by adjusted p, ties broken by raw p. This is a stated standard choice.
8. **WGCNA:**
   - Input: the Results say the cohort 2 DEGs, the Methods say the 50% most variable genes. A 5093-gene module rules out the DEGs, so the main reading is the 24 cohort 2 samples with the 50% most variable genes.
   - Normalization: vst, rlog, or log2 of normalized counts plus 1.
   - Whether zero-count genes are dropped first, and whether the unassigned (grey) module counts among the 18.
   - Module colours are arbitrary labels. Magenta is matched by gene overlap with Tables 9 and 10; dark red and light yellow by their pattern of trait correlations.
9. **DAVID:** version 6.8 is no longer served, so those claims rest on the current release. The background is either the default zebrafish genome or the genes expressed in cohort 2.
10. **Other readings:**
    - Top-25 and top-100 overlaps: genes in both top lists, or one sex's top genes that are DEGs in the other.
    - "Increasing over generations": a rise at every generation, or only F4 above F1. "Stable" is set at within 25%, a choice the paper does not make.
    - Raw read count: read pairs or single reads.

**Missing from what was supplied:**
- **Additional file 2** (MOESM2, the source data). It holds the behaviour, morphometric and qPCR values and each fish's aggression duration.
- **No PDF.** Values printed only inside figure panels could not be read: the r and p of Fig. 2k and 2l, which panels carry which significance stars in Figs. 1 and 2, the Venn diagram counts of Fig. 5, and the module sizes and p-values of Fig. 8a. So the Figs. 1 and 2 claims use p < 0.05 or p < 0.01 as bounds.
- **No sex-difference test is named** for F0 or for Fig. S1. Those criteria use the Mann-Whitney test that the Statistics section gives for two groups.

Nothing was committed. The repository has untracked dotfiles and a `scripts` folder that I did not create and left alone.

## End of run

27 turns, 6 minutes, $2.23 at API prices, result: success.
