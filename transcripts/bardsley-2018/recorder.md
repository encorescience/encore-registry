# bardsley-2018 · recorder · run 51985748534

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo ==== ; python tools/readme_row.py bardsley-2018; ls -la transcripts/bardsley-2018 summaries | head -60; wc attempts/bardsley-2018-01.yaml claims/bardsley-2018.yaml transcripts/bardsley-2018/*report.md
```

```
<persisted-output>
Output too large (40.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/114fe4d2-9736-49ec-bbf8-43bbce42809e/tool-results/bo489s8ru.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and ('SPARC:139'==v or v=='bardsley-2018' or v=='139') for v in o.values()): print(json.dumps(o,indent=1)[:6000]); return
        for k,v in o.items():
            if k in('SPARC:139',): print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
cat claims/bardsley-2018.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/bardsley-2018-01.yaml"
}
```

```
<persisted-output>
Output too large (44.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/114fe4d2-9736-49ec-bbf8-43bbce42809e/tool-results/b00rp0zm3.txt

Preview (first 2KB):
# Claims for Bardsley, Davis, Ajijola, Buckler, Ardell, Shivkumar & Paterson (2018), Scientific
# Reports, doi:10.1038/s41598-018-26651-7, tested on SPARC:139.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The open access full text from Europe PMC (PMC5988725, JATS flattened, in
# paper/10.1038-s41598-018-26651-7.txt): main text, legends, Tables 1 and 2, Methods, and the
# supplement (41598_2018_26651_MOESM1_ESM.pdf, extracted text: Supplementary Figure 1 and
# Supplementary Tables 1 to 3). The images of the main figures were not supplied, so values printed
# only inside a figure (the top 20 genes of Fig. 2b, the Venn counts of Figs. 3b, 3c, 5 and 6b, the
# fold changes of Figs. 4b and 5b, the human expression of Fig. 4c) were not read and no number is
# expected for them. The text's reference list is empty; the Methods send the reader to reference 76
# "for details of quality control and further methodology", which was not supplied or read.
# The paper links no analysis code, so none was read. Its commands are those quoted in the Methods.
#
# The dataset, by its archive title and description only. SPARC:139 is described as stellate ganglia
[... 11 more lines not kept]
```

```
1	schema_version: 3
2	id: bardsley-2018-01
3	datasets:
4	- archive: sparc
5	  id: '139'
6	  version: '3'
7	  doi: 10.26275/6b53-usyr
8	  relation: primary
9	paper: doi:10.1038/s41598-018-26651-7
10	date: '2026-12-26'
11	entry: bardsley-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1212 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/114fe4d2-9736-49ec-bbf8-43bbce42809e/tool-results/bo489s8ru.txt
```

```
=== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
detection of early Parkinson's Disease using multiple characteristics of
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
PD logged at home with the Tappy app, passes them through LDA and an
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/114fe4d2-9736-49ec-bbf8-43bbce42809e/tool-results/bo489s8ru.txt
```

```
al because the CO2 shrimp at 20 min are
not in the deposit. Body size, seawater chemistry, mean depth and ERG amplitude
attenuation are blocked. The transcriptomic claims were tested on the authors'
saved DESeq2 and GSEA objects in `Squid.RData`, not re-run, as R,
clusterProfiler and the authors' AnnotationForge database were not available,
so they show agreement with the authors' saved results; a new cell confirmed
that the saved DESeq2 fits use the deposited counts. `fig4a-pca` gives PC1 35.0%
and PC2 15.0%, but chronic-OA lies within the range of the control samples on
PC2 (reproduced if spread means their SD), `rnaseq-assembly` lacks the mapping
rate, and `optic-lobe-no-ion-regulation` fails on three up-regulated chronic-OA
ion transport terms. The only outside input is the TSA record's sequence count.
Two questions to a reader, on the 36 sets of Figure 4B and the heatmap counts of
Figure 4F to 4H, were answered before round 1 by adding the readings of the
deposited script to the criteria, and both claims moved from partially
reproduced to reproduced. Round 1 found that the GSEA claims were not an
independent recomputation, that the shrimp two-way ANOVA took a copied column as
data, that the fig4a outcome hinged on the undefined spread and that the fig2g
test and its variant were in the wrong order; in reply a batch-coding bug in
reading (b) of fig4a was found and fixed, and three questions went to a reader
in `questions/allen-2026.yaml` (FFT rounding in fig3c, the spread in fig4a and
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/114fe4d2-9736-49ec-bbf8-43bbce42809e/tool-results/b00rp0zm3.txt
```

```
# Claims for Bardsley, Davis, Ajijola, Buckler, Ardell, Shivkumar & Paterson (2018), Scientific
# Reports, doi:10.1038/s41598-018-26651-7, tested on SPARC:139.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The open access full text from Europe PMC (PMC5988725, JATS flattened, in
# paper/10.1038-s41598-018-26651-7.txt): main text, legends, Tables 1 and 2, Methods, and the
# supplement (41598_2018_26651_MOESM1_ESM.pdf, extracted text: Supplementary Figure 1 and
# Supplementary Tables 1 to 3). The images of the main figures were not supplied, so values printed
# only inside a figure (the top 20 genes of Fig. 2b, the Venn counts of Figs. 3b, 3c, 5 and 6b, the
# fold changes of Figs. 4b and 5b, the human expression of Fig. 4c) were not read and no number is
# expected for them. The text's reference list is empty; the Methods send the reader to reference 76
# "for details of quality control and further methodology", which was not supplied or read.
# The paper links no analysis code, so none was read. Its commands are those quoted in the Methods.
#
# The dataset, by its archive title and description only. SPARC:139 is described as stellate ganglia
# of 15 to 16 week old Wistar and spontaneously hypertensive rats analysed by RNA sequencing,
# differential analysis and gene ontology analysis (Salmon, DESeq2, clusterProfiler). While reading
# the title in targets/sparc.json the reader also saw that listing's first lines, which name one
# derivative file (a table of averages per strain) and its size. No file was opened, and nothing
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/114fe4d2-9736-49ec-bbf8-43bbce42809e/tool-results/b00rp0zm3.txt
```

```
when at least two do. A group that
    passes before simplify but is dropped by it counts as passing, and is named. Background as in D3,
    annotation as in D4.
  depends_on:
  - deg-count
- id: go-cellular-component
  statement: >-
    Five cellular component groups are over-represented among the differentially expressed genes,
    namely axon part (29 genes), presynapse (35), lytic vacuole (37), lysosome (37) and postsynaptic
    membrane (21).
  source: Supplementary Table 2; Results, Gene Ontology Analysis, paragraph 1
  inferred: >-
    The Results say only that significant differences were found in the Cellular Component category and
    refer to the supplement for the groups. The five groups, their gene counts and adjusted p-values
    were read from Supplementary Table 2.
  statistics:
  - about: axon part (GO:0033267)
    test: GO over-representation test (clusterProfiler enrichGO)
    p: 0.0000811
    corrected: Benjamini-Hochberg
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B3 -A25 'SPARC:139"\|bardsley-2018' targets/dandisets.json | head -80; cat transcripts/bardsley-2018/author-report.md
```

**Agent calls Bash**

```bash
cd transcripts/bardsley-2018; ls; for f in $(ls *-report.md | grep -v '^author-report'); do echo "=== $f"; head -c 14000 $f; done
```

```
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
[... 67 more lines not kept]
```

```
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
=== author-revise-1-report.md
## Round 1 revision of `bardsley-2018-01`

I've answered every point in the verifier's report, and no outcome changed. The totals stay at 25 reproduced, 1 partially reproduced and 3 blocked. The entry ran clean in 65 s, its checks give 0 errors, and I updated the conclusions to match the new numbers. Nothing is committed.

### Outcomes
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rln '139' targets/*.json; grep -n -i 'bardsley\|SPARC:139\|s41598-018-26651' -r targets | cut -c1-600 | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:8] if isinstance(d,dict) else d[0])
import glob
for f in glob.glob('targets/*.json'):
    d=json.load(open(f))
    def w(o):
        if isinstance(o,dict):
            if str(o.get('id',o.get('dandiset','')))in('139','SPARC:139'): print(f,json.dumps(o,indent=1)[:3000])
            for v in o.values(): w(v)
        elif isinstance(o,list):
            for v in o: w(v)
    w(d)
E
grep -ln 'SPARC\|sparc' docs/pilot-notes/*.md | head -5; cat summaries/README.md summaries/andreassen-2022-01.md summaries/arsenault-2019-01.md summaries/adams-2017-01.md
```

```
targets/crcns.json
targets/dandisets.json
targets/dryad.json
targets/ebrains.json
targets/figshare.json
targets/openneuro.json
targets/osf.json
targets/physionet.json
targets/sparc.json
targets/zenodo.json
targets/sparc.json:11478:     "name": "Emma Bardsley",
targets/sparc.json:11496:     "doi": "10.1038/s41598-018-26651-7",
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
targets/sparc.json {
 "id": "139",
 "name": "RNA sequencing reveals novel transcripts from sympathetic stellate ganglia during cardiac sympathetic hyperactivity in rats",
 "url": "https://sparc.science/datasets/139?type=dataset",
 "doi": "10.26275/6b53-usyr",
 "published_version": "3",
 "latest": "3",
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 11465,11520p targets/sparc.json; python - <<'E'
import json
d=json.load(open('targets/sparc.json'))
e=[t for t in d['targets'] if str(t['id'])=='139'][0]
print({k:v for k,v in e.items() if k!='files'})
E
grep -c catalystneuro targets/dandisets.json targets/sparc.json; head -30 docs/pilot-notes/pelot-2020-01.md; grep -n "SHA\|title" -i claims/bardsley-2018.yaml | head -5; head -5 paper/*26651* 2>/dev/null | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > docs/pilot-notes/bardsley-2018-01.md <<'E'
# bardsley-2018, Bardsley et al. 2018

Eleven claims reproduced on the dataset, plus nine that also use outside
inputs (`with_inputs`: GEO counts, GO or KEGG annotation); none partially on
the dataset alone, plus one with those inputs; none not reproduced; and three
blocked, all for missing data. Four claims on the authors' GEO and SRA deposits
alone (`data: elsewhere`) and the link claim `geo-counts-link`, which the author
added, are counted apart, all five reproduced. Six outcomes rest on an
assumption: `go-phosphoric-ester-hydrolase`, `go-other-mf-groups`,
`go-cellular-component` and `kegg-pathways` on the default background of the
enrichment tests, `phosphatases-most-affected` on classing genes by GO
annotation, and `table1-mapping-rate` on an unpaired t-test. The first
verification round agreed with 28 of the 29 outcomes and gave
`phosphatases-most-affected` as partially reproduced where the record had
reproduced; the author kept it with the disagreement recorded, and the second
round agreed with all 29, so there was no third round. It pins version 3. The
paper, Bardsley, Davis, Ajijola, Buckler, Ardell, Shivkumar and Paterson, "RNA
Sequencing Reveals Novel Transcripts from Sympathetic Stellate Ganglia During
Cardiac Sympathetic Hyperactivity" (Scientific Reports,
doi:10.1038/s41598-018-26651-7), compares the transcriptomes of right stellate
ganglia from four spontaneously hypertensive (SHR) and four Wistar rats, and
reports 776 differentially expressed genes, over-represented ion channel,
phosphoric ester hydrolase and glutamate-related groups and pathways, and
qRT-PCR of 15 channel genes in rat and human ganglia. The RNAseq claims could be
tested; the three qRT-PCR claims, two in rat and one in human ganglia, could
not. The claims were written from the full text and supplement without the
images of the main figures, and the paper links no code. The dataset holds
result tables, so the differential expression claims were judged on the authors'
own DESeq2 table and checked by running the test again from the GEO counts, with
the R steps ported to Python (the test statistics correlate at 0.99995); the
raw reads were not quantified again, and the regularised log and variance
stabilising transformations were not compared with R. The dataset's adjusted
p-values give 768 genes, and filtering with alpha 0.05 gives the paper's 776,
353 up and 423 down in SHR. All 15 ligand-gated channel genes are significant,
and the ten with a stated direction have it. Extracellular ligand-gated ion
channel activity is the first molecular function group, with 15 genes and an
adjusted p of 3.01e-05, under either background; with the tested genes as
background none of the four groups of `go-other-mf-groups` passes for the
768-gene list and only one of the five cellular component groups does.
`kegg-pathways` is partial because retrograde endocannabinoid signalling has 14
genes, not 16: the authors' KEGG release could not be identified, and the March
2017 pathways used have 104 genes there against 155 in the deposited table,
which itself has all of the paper's counts. `phosphatases-most-affected` has 21
of 33 genes by GO annotation and 16 of 33 by gene name. The evidence for no
difference in mapping rate (p = 0.108, four samples per strain) and in B2m
(adjusted p 0.286, unadjusted 0.0485) is weak. Round 1 also found that the
sample match to GEO was circular and that the KEGG shortfall came from the
annotation; in reply samples were matched by accession against GEO's own record,
and a variant that adds 45 complex I genes to the pathway gave 16, but it was
built after seeing the deposited table and decides nothing. Round 2 found
sentences broader than the outputs, on the background, the phosphatase majority
and the KEGG variants, which were corrected. The author asked a reader no
questions. The author's work took about 27 minutes (16:13 to 16:40 UTC), and the
notebook ran in 41 s at first and 59 s at the end. The first port of DESeq2 gave
816 genes, not 768, until it followed the exact line search, and the first
version of the GO `simplify` step dropped tied groups; both were fixed during
the run.

The dataset has no qRT-PCR data, for the rat ganglia or the human ones, though
the paper reports both and the readme says the dataset is complete; GEO and SRA
hold RNAseq only, and the authors' data descriptor (doi:10.1038/sdata.2018.123)
shows the rat results only in a figure, so three claims are blocked (major). The
other findings on the data are minor. The dataset describes eight subjects and
eight samples but holds no value for any single sample, only means per strain
and test results; the readme points to GEO GSE110197, whose Salmon files
reproduce the strain means. 25 gene symbols in
`Differential_expression_WistarVsSHR.csv` were turned into dates by a
spreadsheet, and Mar-01 and Mar-02 each stand for two genes, so joining it to
`Average_per_strain.csv` by symbol loses these genes; the ensembl and name
columns tell them apart. The adjusted p-values were filtered with DESeq2's
default alpha of 0.1 and give 768 genes at 0.05 (350 up, 418 down), not 776. The
columns of that table have no description: the fold changes are of SHR relative
to Wistar, while the file name reads Wistar vs SHR, and they are shrunken
(log2FoldChange of Grin2b is 1.13, while the strain means give 2.38). The GO
tables list Cyct where the significant gene is Pde11a, and Myh8 where it is
Myh2. The GO and KEGG tables do not state the annotation release, the type of
gene id, the background or the cut-offs, and the biological process table lists
groups up to an adjusted p of 0.043 although the paper's cut-off is 0.01. The
strain of two of the four Wistar rats is spelled WIstar in `subjects.xlsx` and
`samples.xlsx`. In the paper, the Results give about 55% of the genes as
upregulated and 45% as downregulated, the reverse of the Figure 2 legend and of
the data; the enrichment tests were run on the 768 genes, not the 776; "~22
million reads per sample" is the depth of one sample on one lane, against 43.2
million read pairs per sample in the SRA; and Supplementary Table 1 lists Cyct
in place of Pde11a. Five questions are put to the paper's authors: whether the
default backgrounds of enrichGO and enrichKEGG were used, when enrichKEGG was
run and how genes were converted to Entrez ids, which test compared the mapping
rates, how genes were classed as phosphatases, and which table assigned
transcripts to genes.

The author's points on the protocol: the claims file did not mark which claims
need outside data, and `data`, `where` and `depends_on` were added to it with
the link claim; GEO and SRA, where the authors deposited this paper's data, are
not listed in `docs/archives.md`, and were treated as `elsewhere` or
`with_inputs`; inputs must have a DOI or a commit, which GEO, SRA and
Bioconductor files lack, so accessions and SHA-256 hashes were recorded, with no
hash for the SRA counts; it does not say whether porting a named R version is
acceptable, and the port was recorded as a deviation; it is unclear when to mark
`assumed` for a detail the paper omits but the deposited files show; and
`claims_check.py` reports seven p-values as not found that the claims file's
header already explains.
E
cat > summaries/bardsley-2018-01.md <<'E'
The paper's RNA sequencing findings largely hold up in this data, but its qRT-PCR confirmation and its evidence from human ganglia could not be tested, because those data are not in the dataset. Stellate ganglia of hypertensive and Wistar rats differ in the reported 776 genes, including all 15 ligand-gated ion channel genes the paper highlights. Ligand-gated channel activity is the top functional group, and the phosphodiesterase and cGMP signalling changes also reproduce. The KEGG pathway result holds in part: all five pathways are over-represented, but one has fewer genes than reported, most likely because the paper does not name its KEGG release. Several other enriched groups depend on the software's default background gene set, which the paper does not state.
E
wc -w summaries/bardsley-2018-01.md; grep -n -i 'rather\|—\|\*\*' docs/pilot-notes/bardsley-2018-01.md summaries/bardsley-2018-01.md; git status --short; awk 'length>80' docs/pilot-notes/bardsley-2018-01.md
```

```
121 summaries/bardsley-2018-01.md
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
?? docs/pilot-notes/bardsley-2018-01.md
?? scripts
?? summaries/bardsley-2018-01.md
```

**Agent**

The notes are written. The summary is 121 words, just over the limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/bardsley-2018-01.md <<'E'
The paper's RNA sequencing findings largely hold up in this data, but its qRT-PCR confirmation and its evidence from human ganglia could not be tested, because those data are not in the dataset. Stellate ganglia of hypertensive and Wistar rats differ in the reported 776 genes, including all 15 ligand-gated ion channel genes the paper highlights. Ligand-gated channel activity is the top functional group, and the phosphodiesterase and cGMP signalling changes also reproduce. The KEGG pathway result holds in part: all five pathways are over-represented, but one has fewer genes than reported, most likely because the paper names no KEGG release. Several other enriched groups depend on the software's default background, which the paper does not state.
E
wc -w summaries/bardsley-2018-01.md; git status --short docs summaries attempts claims entries
```

```
117 summaries/bardsley-2018-01.md
?? docs/pilot-notes/bardsley-2018-01.md
?? summaries/bardsley-2018-01.md
```

**Agent calls Read**

```json
{
 "file_path": "docs/pilot-notes/bardsley-2018-01.md"
}
```

```
1	# bardsley-2018, Bardsley et al. 2018
2	
3	Eleven claims reproduced on the dataset, plus nine that also use outside
4	inputs (`with_inputs`: GEO counts, GO or KEGG annotation); none partially on
5	the dataset alone, plus one with those inputs; none not reproduced; and three
6	blocked, all for missing data. Four claims on the authors' GEO and SRA deposits
7	alone (`data: elsewhere`) and the link claim `geo-counts-link`, which the author
8	added, are counted apart, all five reproduced. Six outcomes rest on an
9	assumption: `go-phosphoric-ester-hydrolase`, `go-other-mf-groups`,
10	`go-cellular-component` and `kegg-pathways` on the default background of the
11	enrichment tests, `phosphatases-most-affected` on classing genes by GO
12	annotation, and `table1-mapping-rate` on an unpaired t-test. The first
13	verification round agreed with 28 of the 29 outcomes and gave
14	`phosphatases-most-affected` as partially reproduced where the record had
15	reproduced; the author kept it with the disagreement recorded, and the second
16	round agreed with all 29, so there was no third round. It pins version 3. The
17	paper, Bardsley, Davis, Ajijola, Buckler, Ardell, Shivkumar and Paterson, "RNA
18	Sequencing Reveals Novel Transcripts from Sympathetic Stellate Ganglia During
19	Cardiac Sympathetic Hyperactivity" (Scientific Reports,
20	doi:10.1038/s41598-018-26651-7), compares the transcriptomes of right stellate
[... 82 more lines not kept]
```

**Agent**

One sentence ties the 3.01e-05 value to both backgrounds, but the record gives it only for the default one, so I'm correcting it.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/bardsley-2018-01.md",
 "old_string": "channel activity is the first molecular function group, with 15 genes and an\nadjusted p of 3.01e-05, under either background; with the tested genes as\nbackground none",
 "new_string": "channel activity is the first molecular function group, with 15 genes and an\nadjusted p of 3.01e-05, and is also first with the tested genes as background;\nwith that background none"
}
```

```
The file docs/pilot-notes/bardsley-2018-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

I wrote both files, `docs/pilot-notes/bardsley-2018-01.md` and `summaries/bardsley-2018-01.md`, and changed nothing else. Nothing is committed.

`targets/dandisets.json` has no entry for SPARC:139. I used the dataset's entry in `targets/sparc.json` instead. Its `catalystneuro` field is empty, so the notes have no conversion sentence. The paper's title also comes from that entry.

## Notes

# bardsley-2018, Bardsley et al. 2018

Eleven claims reproduced on the dataset, plus nine that also use outside inputs (`with_inputs`: GEO counts, GO or KEGG annotation); none partially on the dataset alone, plus one with those inputs; none not reproduced; and three blocked, all for missing data. Four claims on the authors' GEO and SRA deposits alone (`data: elsewhere`) and the link claim `geo-counts-link`, which the author added, are counted apart, all five reproduced. Six outcomes rest on an assumption: `go-phosphoric-ester-hydrolase`, `go-other-mf-groups`, `go-cellular-component` and `kegg-pathways` on the default background of the enrichment tests, `phosphatases-most-affected` on classing genes by GO annotation, and `table1-mapping-rate` on an unpaired t-test. The first verification round agreed with 28 of the 29 outcomes and gave `phosphatases-most-affected` as partially reproduced where the record had reproduced; the author kept it with the disagreement recorded, and the second round agreed with all 29, so there was no third round. It pins version 3. The paper, Bardsley, Davis, Ajijola, Buckler, Ardell, Shivkumar and Paterson, "RNA Sequencing Reveals Novel Transcripts from Sympathetic Stellate Ganglia During Cardiac Sympathetic Hyperactivity" (Scientific Reports, doi:10.1038/s41598-018-26651-7), compares the transcriptomes of right stellate ganglia from four spontaneously hypertensive (SHR) and four Wistar rats, and reports 776 differentially expressed genes, over-represented ion channel, phosphoric ester hydrolase and glutamate-related groups and pathways, and qRT-PCR of 15 channel genes in rat and human ganglia. The RNAseq claims could be tested; the three qRT-PCR claims, two in rat and one in human ganglia, could not. The claims were written from the full text and supplement without the images of the main figures, and the paper links no code. The dataset holds result tables, so the differential expression claims were judged on the authors' own DESeq2 table and checked by running the test again from the GEO counts, with the R steps ported to Python (the test statistics correlate at 0.99995); the raw reads were not quantified again, and the regularised log and variance stabilising transformations were not compared with R. The dataset's adjusted p-values give 768 genes, and filtering with alpha 0.05 gives the paper's 776, 353 up and 423 down in SHR. All 15 ligand-gated channel genes are significant, and the ten with a stated direction have it. Extracellular ligand-gated ion channel activity is the first molecular function group, with 15 genes and an adjusted p of 3.01e-05, and is also first with the tested genes as background; with that background none of the four groups of `go-other-mf-groups` passes for the 768-gene list and only one of the five cellular component groups does. `kegg-pathways` is partial because retrograde endocannabinoid signalling has 14 genes, not 16: the authors' KEGG release could not be identified, and the March 2017 pathways used have 104 genes there against 155 in the deposited table, which itself has all of the paper's counts. `phosphatases-most-affected` has 21 of 33 genes by GO annotation and 16 of 33 by gene name. The evidence for no difference in mapping rate (p = 0.108, four samples per strain) and in B2m (adjusted p 0.286, unadjusted 0.0485) is weak. Round 1 also found that the sample match to GEO was circular and that the KEGG shortfall came from the annotation; in reply samples were matched by accession against GEO's own record, and a variant that adds 45 complex I genes to the pathway gave 16, but it was built after seeing the deposited table and decides nothing. Round 2 found sentences broader than the outputs, on the background, the phosphatase majority and the KEGG variants, which were corrected. The author asked a reader no questions. The author's work took about 27 minutes (16:13 to 16:40 UTC), and the notebook ran in 41 s at first and 59 s at the end. The first port of DESeq2 gave 816 genes, not 768, until it followed the exact line search, and the first version of the GO `simplify` step dropped tied groups; both were fixed during the run.

The dataset has no qRT-PCR data, for the rat ganglia or the human ones, though the paper reports both and the readme says the dataset is complete; GEO and SRA hold RNAseq only, and the authors' data descriptor (doi:10.1038/sdata.2018.123) shows the rat results only in a figure, so three claims are blocked (major). The other findings on the data are minor. The dataset describes eight subjects and eight samples but holds no value for any single sample, only means per strain and test results; the readme points to GEO GSE110197, whose Salmon files reproduce the strain means. 25 gene symbols in `Differential_expression_WistarVsSHR.csv` were turned into dates by a spreadsheet, and Mar-01 and Mar-02 each stand for two genes, so joining it to `Average_per_strain.csv` by symbol loses these genes; the ensembl and name columns tell them apart. The adjusted p-values were filtered with DESeq2's default alpha of 0.1 and give 768 genes at 0.05 (350 up, 418 down), not 776. The columns of that table have no description: the fold changes are of SHR relative to Wistar, while the file name reads Wistar vs SHR, and they are shrunken (log2FoldChange of Grin2b is 1.13, while the strain means give 2.38). The GO tables list Cyct where the significant gene is Pde11a, and Myh8 where it is Myh2. The GO and KEGG tables do not state the annotation release, the type of gene id, the background or the cut-offs, and the biological process table lists groups up to an adjusted p of 0.043 although the paper's cut-off is 0.01. The strain of two of the four Wistar rats is spelled WIstar in `subjects.xlsx` and `samples.xlsx`. In the paper, the Results give about 55% of the genes as upregulated and 45% as downregulated, the reverse of the Figure 2 legend and of the data; the enrichment tests were run on the 768 genes, not the 776; "~22 million reads per sample" is the depth of one sample on one lane, against 43.2 million read pairs per sample in the SRA; and Supplementary Table 1 lists Cyct in place of Pde11a. Five questions are put to the paper's authors: whether the default backgrounds of enrichGO and enrichKEGG were used, when enrichKEGG was run and how genes were converted to Entrez ids, which test compared the mapping rates, how genes were classed as phosphatases, and which table assigned transcripts to genes.

The author's points on the protocol: the claims file did not mark which claims need outside data, and `data`, `where` and `depends_on` were added to it with the link claim; GEO and SRA, where the authors deposited this paper's data, are not listed in `docs/archives.md`, and were treated as `elsewhere` or `with_inputs`; inputs must have a DOI or a commit, which GEO, SRA and Bioconductor files lack, so accessions and SHA-256 hashes were recorded, with no hash for the SRA counts; it does not say whether porting a named R version is acceptable, and the port was recorded as a deviation; it is unclear when to mark `assumed` for a detail the paper omits but the deposited files show; and `claims_check.py` reports seven p-values as not found that the claims file's header already explains.

## Summary

The paper's RNA sequencing findings largely hold up in this data, but its qRT-PCR confirmation and its evidence from human ganglia could not be tested, because those data are not in the dataset. Stellate ganglia of hypertensive and Wistar rats differ in the reported 776 genes, including all 15 ligand-gated ion channel genes the paper highlights. Ligand-gated channel activity is the top functional group, and the phosphodiesterase and cGMP signalling changes also reproduce. The KEGG pathway result holds in part: all five pathways are over-represented, but one has fewer genes than reported, most likely because the paper names no KEGG release. Several other enriched groups depend on the software's default background, which the paper does not state.

## End of run

16 turns, 2 minutes, $1.17 at API prices, result: success.
