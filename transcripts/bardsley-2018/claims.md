# bardsley-2018 · claims · run 51966154609

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md; awk '/^#+ .*[Rr]eader/{p=1} /^#+ .*[Aa]uthor/{p=0} p' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -rl "SPARC\|sparc" claims docs targets* registry* 2>/dev/null | head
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
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p paper/10.1038-s41598-018-26651-7.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '331,$p' paper/10.1038-s41598-018-26651-7.txt; ls -la paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/bardsley-2018.yaml; cat docs/archives/sparc.md | head -80; head -50 claims/xia-2021.yaml
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41598-018-26651-7
title: RNA Sequencing Reveals Novel Transcripts from Sympathetic Stellate Ganglia During Cardiac Sympathetic
  Hyperactivity
datasets:
- archive: sparc
  id: '139'
  relation: primary
# SPARC

- **Datasets.** A dataset on the SPARC Portal (`sparc.science`), the data
  portal of the NIH SPARC program on the peripheral nervous system and the
  organs it controls. SPARC publishes through Pennsieve Discover, and a
  dataset is named by its Pennsieve Discover id:
  `https://sparc.science/datasets/206` is `SPARC:206`, in folders
  `sparc-206`. Many SPARC datasets are computational models, scaffolds or
  tools, not experiments. So the registry's list, `targets/sparc.json`, is
  built from chosen ids by `tools/build_sparc_targets.py`. For now it holds
  three experimental datasets whose paper is in PubMed Central, to test the
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '395,620p' paper/10.1038-s41598-018-26651-7.txt | head -c 29000; ls -la paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '621,$p' paper/10.1038-s41598-018-26651-7.txt | grep -v '^$' | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '364,395p' paper/10.1038-s41598-018-26651-7.txt; echo =======; awk '/^##### Supplement/{p=1}p' paper/10.1038-s41598-018-26651-7.txt | sed -n '1,90p'; which pdftoppm; python -c "import fitz; print(fitz.__doc__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 40 "https://api.pennsieve.io/discover/datasets/139" | python3 -c "import json,sys; d=json.load(sys.stdin); print({k:d.get(k) for k in ('name','description','version','doi','tags')})"; ls papers | head; grep -n -A40 '"139"' targets/sparc.json | head -60
```

Result: the fetched text is not kept.

**Agent**

I have most of the text now. One stretch, the Figure 3 and 4 legends and the qRT-PCR section, was truncated in the output, so I'm reading that next.

**Agent calls Bash**

```bash
sed -n '380,391p' paper/10.1038-s41598-018-26651-7.txt; sed -n '80,112p' <(awk '/^##### Supplement/{p=1}p' paper/10.1038-s41598-018-26651-7.txt); grep -n -i "github\|code avail\|Slc6a2\| 76 " paper/*.txt | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
up="Pde6b"
import re
t=dict(MF1="Acpp, Adora1, Ctdspl2, Dusp15, Enpp3, Fbp1, Gdpd3, Hmox1, Lpin2, Mtmr1, Napepld, Nt5dc1, Cyct, Pde2a, Pde6b, Pdxp, Pfkl, Pgap1, Phospho1, Plcxd2, Pld3, Ppm1f, Psph, Ptp4a1, Ptpdc1, Ptpn5, Ptpn7, Ptprn2, Ptpro, Sgpp2, Smpdl3b, Styxl1, Tmem55b")
print(len(t['MF1'].split(',')))
r=[78.66,75.57,78.38,75.18,70.63,78.47,68.50,72.60]
print(sum(r)/8,sum(r[:4])/4,sum(r[4:])/4)
n=[35509076,30112270,34634784,33764576,31194868,25820298,32573670,34026720]
print(sum(n),sum(n)/8, sum(a/b*100 for a,b in zip(n,r)))
print(353/776,423/776)
E
```

```
33
74.74875 76.94749999999999 72.55
257636262 32204532.75 345582113.8422653
0.45489690721649484 0.5451030927835051
```

**Agent calls Bash**

```bash
python3 - <<'E'
L=[l.strip() for l in open('paper/10.1038-s41598-018-26651-7.txt') if l.strip()]
i=[k for k,l in enumerate(L) if l=='Mean Counts'][1]+1
j=next(k for k,l in enumerate(L) if l.startswith('The table includes a list of the top 30'))
c=L[i:j]; print(len(c))
rows=[c[k:k+4] for k in range(0,len(c),4)]
for n,r in enumerate(rows,1): print(n,r)
w={r[0] for r in rows}; s={r[2] for r in rows}; print(len(w&s),w-s,s-w)
G={'c':"Gnai3, Gria3, Prkg2, Kcnj3, Gria2, Grin2b, Gria1, Camk2d, Gucy1a3, Gnb3, Prkacb, Cacna1c, Adcy10, Gng7",'d':"Ddc, Gnai3, Kif5b, Kif5a, Gria3, Kcnj3, Gria2, Grin2b, Gria1, Mapk14, Camk2d, Prkacb, Gnb3, Slc18a1, Cacna1c, Gng7",'g':"Gnai3, Grik1, Grik2, Gria3, Kcnj3, Gria2, Grin2b, Gria1, Grm7, Gnb3, Prkacb, Cacna1c, Gng7"}
G={k:set(v.split(', ')) for k,v in G.items()}
print(sorted(G['c']&G['d']&G['g']),len(G['c']|G['d']|G['g']))
E
grep -lis "clusterprofiler\|gene ontology\|KEGG" claims/*.yaml | head; for f in $(grep -lis "clusterprofiler\|KEGG" claims/*.yaml | head -3); do grep -n -i "KEGG\|with_inputs\|clusterprofiler" $f | head -12; done
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-018-26651-7.supp-41598_2018_26651_MOESM1_ESM.pdf",
 "pages": "2-3"
}
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/bardsley-2018.yaml <<'E'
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
# below was chosen from it.
#
# Data the paper used, as it reports them. RNAseq: right stellate ganglia of four male 16-week-old
# SHR and four age-matched male Wistar rats (one ganglion per sample, RIN 8.5 or more), SMARTer
# amplification, HiSeq 4000, 2 x 75 bp, each sample on two lanes. Samples 1 to 4 are Wistar and 5 to
# 8 SHR (Table 1). Raw FASTQ files are in the NCBI SRA (SRP132271) and quantified data in GEO
# (GSE110197). qRT-PCR: "four independent" ganglia per strain, 15 genes plus B2m and Gapdh, three
# replicates per sample; the Methods say the left ganglia were used "for matched qRT-PCR". Human
# qRT-PCR: stellates of three donors (two left and two right), the same 15 genes.
#
# The paper's pipeline, used by the claims below (Methods, Quasi-mapping; Differential Expression
# Analysis; Gene ontology and KEGG analysis).
# - Salmon 0.8.2 quasi-mapping, library type ISR, --posBias --gcBias --dumpEq, both lanes of a sample
#   together, index from the UCSC rn6 refMrna.fa.gz.
# - tximport 1.4.0 to gene level; DESeq2 1.16.1, Wistar against SHR; significance at a
#   Benjamini-Hochberg (BH) adjusted p < 0.05; lfcShrink applied to the log fold changes afterwards.
# - clusterProfiler 3.4.4, enrichGO and enrichKEGG, on the genes with adjusted p < 0.05; BH
#   correction, "cut-off levels of p < 0.01 and q < 0.05"; redundant GO terms removed with simplify
#   (cut-off 0.7, deciding variable the adjusted p-value).
#
# Details the paper leaves open, named D1 to D6 and cited by the claims.
# D1 DESeq2 settings. The design formula, any pre-filtering of low counts and the alpha given to
#    independent filtering are not stated. The design can only be strain, as no other factor is
#    described. Readings for the filtering (a) results() at its default alpha of 0.1, then adjusted
#    p < 0.05; (b) results() with alpha = 0.05. No pre-filtering is mentioned, so none is applied.
# D2 Scale of "Mean Counts" (Table 2) and which mean. Readings (a) mean over a strain's four samples
#    of the DESeq2 size-factor normalised counts; (b) mean of the unnormalised gene-level counts.
# D3 Background (universe) of the enrichment tests. Readings (a) the clusterProfiler default, all
#    genes annotated in the ontology or in KEGG; (b) all genes tested by DESeq2.
# D4 Annotation release. The versions of the rat GO annotation and of KEGG are not stated, and both
#    change with time. Use the release nearest to the paper that can be obtained, and name it. The
#    annotation is an outside input, so these claims are data with_inputs.
# D5 Cut-offs. The Methods give p < 0.01 and q < 0.05, but three of the KEGG pathways the paper
#    reports have adjusted p between 0.0196 and 0.0286. So the 0.01 cannot be on the adjusted p for
#    KEGG. Readings (a) unadjusted p < 0.01 with q < 0.05; (b) adjusted p < 0.05. For GO the Results
#    and Supplementary Tables 1 and 2 say adjusted p < 0.01, which is used there.
#    Set-size limits of the tests are not stated; the defaults of the named version are standard.
# D6 qRT-PCR test. An unpaired two-tailed Student's t-test (Results; Methods, Statistical Analysis).
#    The scale it was run on is not stated. Readings (a) delta-CT values (gene minus B2m); (b) log2
#    fold change of each sample relative to the Wistar mean; these give the same p; (c) the linear
#    relative amount 2^-ddCT. Technical replicates are averaged first, a sample being one ganglion.
#
# Places where the paper disagrees with itself.
# - Direction of the 776 genes. Results say about 55% up and 45% down in SHR; the Figure 2 legend says
#   353 up and 423 down, which is 45% up and 55% down. See deg-direction.
# - "~22 million reads per sample" does not fit "~345 million" over eight samples (43 million each); it
#   fits 16 sample-lanes. See sequencing-depth.
# - Pde11a is named as a gene of GO:0042578 in the text, but Supplementary Table 1 does not list it
#   there (it lists 33 genes, one of them printed "Cyct"). See go-phosphoric-ester-hydrolase.
# - "Neuroactive ligand-receptor interaction" is rno04724, p.adj 0.0259 in the text (the values of the
#   glutamatergic synapse) and rno04080, p.adj 0.0286 in Supplementary Table 3. The table is followed.
#
# Statistics given only as "2.86E-02", "1.13E-03" and the like in the supplementary tables are not
# recognised by tools/claims_check.py in that printed form; they were confirmed by reading.
schema_version: 2
paper: doi:10.1038/s41598-018-26651-7
claims:
- id: sequencing-depth
  statement: >-
    Sequencing of the eight stellate ganglia gave about 345 million paired-end reads in total, about
    22 million per sample as the paper states it.
  source: Results, Study Design, paragraph 1; Table 1
  quote: >-
    Using the HiSeq 4000 sequencing platform, we generated ~345 million reads of 75-bp paired-end
    RNAseq data, i.e. ~22 million reads per sample
  expected:
  - quantity: total reads over the eight samples
    value: 345
    tolerance: 34.5
    unit: million
  - quantity: mean reads per sample (or per sample and lane, see criterion)
    value: 22
    tolerance: 2.2
    unit: million
  criterion: >-
    The total is the sum over samples of the reads Salmon processed, or, where only Table 1's
    quantities exist, of mapped reads divided by mapping rate (Table 1 legend defines the rate as
    assigned reads relative to total reads). The second number can be read as (a) the mean per sample
    or (b) the mean per sample and lane, as each sample was run on two lanes with about 15 to 25
    million reads per lane (Methods, cDNA library preparation for RNA Sequencing). Reproduced when the
    total is within tolerance and the second number is under one reading.
- id: table1-mapping-rate
  statement: >-
    On average 74.75% of reads mapped to the rat transcriptome, and the mapping rate did not differ
    significantly between Wistar and SHR.
  source: Results, Quasi-mapping and Differential Expression Analysis, paragraph 1; Table 1
  quote: >-
    We obtained an average number of mapped reads (74.75%) that was not significantly different
    between groups
  expected:
  - quantity: mean mapping rate over the eight samples
    value: 74.75
    tolerance: 7.475
    unit: "%"
  criterion: >-
    The mean of the eight per-sample Salmon mapping rates (Table 1), and a comparison of the four
    Wistar with the four SHR rates. The paper does not name the test for this comparison. Its
    Statistical Analysis section, written for the qRT-PCR data, uses an unpaired Student's t-test
    when data pass a normality test and a nonparametric test otherwise, at p < 0.05. Readings (a)
    unpaired two-tailed t-test on the rates; (b) Mann-Whitney test on the rates; (c) either test on
    the numbers of mapped reads, the other column of Table 1. Reproduced when the mean is within
    tolerance and the difference is not significant in (a), the paper's default test. The size of the
    difference and the results of (b) and (c) are reported; the outcome rests on the assumption that
    (a) was the test.
- id: figs1b-pca
  statement: >-
    In a principal component analysis of the log-normalised expression, the first two components
    explain 50% and 24% of the variance and show the variation between Wistar and SHR samples.
  source: >-
    Supplementary Figure 1b; Results, Quasi-mapping and Differential Expression Analysis, paragraph 1
  quote: >-
    A Principal Component (PCA) plot demonstrates the variation of the stellate ganglia transcriptome
    between Wistar and SHR strains (b)
  expected:
  - quantity: variance explained by PC1
    value: 50
    tolerance: 5
    unit: "%"
  - quantity: variance explained by PC2
    value: 24
    tolerance: 2.4
    unit: "%"
  criterion: >-
    PCA of the eight samples' DESeq2 values "with log normalisation" (Results). The transformation and
    the genes used are not stated. Readings for the transformation (a) DESeq2's regularised log; (b)
    its variance-stabilising transformation; (c) log2 of normalised counts plus one. The genes are the
    500 most variable, the default of DESeq2's plotPCA, since the axis labels have that function's
    form; all genes are the other reading. Judged on the expected values; reproduced when both are
    within tolerance under one reading. Whether PC1 or PC2 separates the strains is reported.
- id: table2-sympathetic-markers-high
  statement: >-
    Markers of sympathetic neurons, such as Dbh and Npy, are among the 30 most highly expressed genes
    in the stellate ganglia of both strains.
  source: Results, Quasi-mapping and Differential Expression Analysis, paragraph 1; Table 2
  quote: >-
    we identified that markers consistent with sympathetic neurons were among the most highly
    expressed genes in both strains (e.g. Dopamine-β hydroxylase, Dbh; and Neuropeptide Y, Npy
  expected:
  - quantity: Dbh mean counts, Wistar
    value: 365271.5768
    tolerance: 36527
    unit: counts
  - quantity: Dbh mean counts, SHR
    value: 299093.8225
    tolerance: 29909
    unit: counts
  - quantity: Npy mean counts, Wistar
    value: 166746.7384
    tolerance: 16675
    unit: counts
  - quantity: Npy mean counts, SHR
    value: 192441.4061
    tolerance: 19244
    unit: counts
  criterion: >-
    Genes are ranked by mean count within each strain (Table 2, "top 30 genes and their respective
    mean counts"), under the two scales of D2. Reproduced when, under one scale, Dbh and Npy are in
    the top 30 of both strains and the four means are within tolerance; partially reproduced when the
    ranks hold and a mean does not. The overlap of the full top 30 lists with Table 2 is reported. Th
    is in the printed top 30 of Wistar only.
- id: table2-markers-not-different
  statement: >-
    None of the sympathetic or neuronal markers among the 30 most highly expressed genes differs
    significantly between Wistar and SHR.
  source: Table 2 legend
  quote: >-
    No significant difference was found for any of the sympathetic or neuronal markers in this list.
  criterion: >-
    A claim of absence, judged on the paper's test, DESeq2 with BH adjusted p < 0.05 (Methods,
    Differential Expression Analysis; D1). The markers are in bold in Table 2, which the text read
    here does not keep. The genes the paper names in words as such are Dbh, Npy (Results), Th and
    Snap25 (Discussion, paragraph 3), all in Table 2, and these decide the claim. Reproduced when
    none of the four is significant, not reproduced when any is. The adjusted p and fold change are
    given for them and, as a variant, for every other gene of Table 2.
- id: adrenergic-genes-high
  statement: >-
    Transcripts for adrenergic synthesis (Dbh, Th), neurotransmission (Snap25) and noradrenaline
    reuptake (Slc6a2) are present at high levels in the stellate ganglia.
  source: Discussion, paragraph 3
  quote: >-
    We observed high levels of transcripts involved in pathways governing adrenergic synthesis (e.g.
    Dbh , Th ), neurotransmission (e.g. Snap25 ) and reuptake (e.g. Slc6a2)
  criterion: >-
    The paper gives no threshold for "high". Table 2 supports it for Dbh, Th and Snap25 by rank of
    mean counts; Slc6a2 is in neither list of Table 2. Readings (a) in the 30 highest mean counts of
    at least one strain, as Table 2 lists them, for Dbh, Th and Snap25, with the rank of Slc6a2
    reported; (b) all four genes above the median mean count of the genes detected (mean count above
    zero) in both strains. The scale is D2. Reproduced when both hold. If only one holds, the outcome
    is that of the reading adopted, as an assumption.
- id: deg-count
  statement: 776 genes are differentially expressed between the stellate ganglia of SHR and Wistar rats.
  source: >-
    Results, Quasi-mapping and Differential Expression Analysis, paragraph 1; Figure 2a
  quote: >-
    The differential expression analysis identified 776 differentially expressed genes in the stellate
    ganglia
  expected:
  - quantity: differentially expressed genes, BH adjusted p < 0.05
    value: 776
    tolerance: 77.6
    unit: genes
  criterion: >-
    The number of genes with BH adjusted p < 0.05 in the DESeq2 comparison of four SHR with four
    Wistar samples (Methods, Differential Expression Analysis), with no fold-change threshold, as none
    is stated. Settings as in D1. Reproduced when the count is within tolerance under one reading.
- id: deg-direction
  statement: >-
    The differentially expressed genes are split about 55% to 45% between the two directions; the
    Results say most are upregulated in SHR, while the Figure 2 legend counts 353 up and 423 down.
  source: >-
    Results, Quasi-mapping and Differential Expression Analysis, paragraph 1; Figure 2a legend
  quote: >-
    approximately 55% of genes were upregulated and 45% downregulated in the SHR ... The Venn diagram
    represents the total number of upregulated gene transcripts (353) and downregulated transcripts
    (423) in the SHR stellate ganglia, identified by DESeq2 analysis
  criterion: >-
    Among the genes of deg-count, the numbers with positive and negative log2 fold change of SHR
    relative to Wistar. The paper contradicts itself, so there are two readings (a) the legend, 353 up
    and 423 down; (b) the Results, about 55% up and 45% down, which is 423 up and 353 down of 776.
    Each count has a tolerance of 10%. Reproduced when both counts match under one reading, and the
    notes say which. The sign of the comparison is fixed from the data's strain labels, and checked
    against Grin2b, which the paper reports as upregulated in SHR (Discussion, paragraph 3).
  depends_on:
  - deg-count
- id: fig2c-strains-separate
  statement: >-
    Clustering on the differentially expressed genes separates the SHR samples from the Wistar
    samples.
  source: Figure 2c legend
  quote: >-
    The dendrogram depicts overall similarity of the samples within this geneset, highlighting the
    distinction between strains as well as between samples within strains
  criterion: >-
    Hierarchical clustering of the eight samples on the expression of the differentially expressed
    genes (Figure 2c legend). Reproduced when the first split of the sample dendrogram puts the four
    Wistar samples in one branch and the four SHR in the other. The expression scale, distance and
    linkage are not stated. Readings for the scale (a) log-normalised values, as for the PCA; (b)
    those values standardised per gene. For the distance, Euclidean or one minus Pearson correlation,
    with complete linkage as a standard choice. All combinations are shown and the outcome is the one
    they all give. The genes were chosen for differing between the strains, so the separation is
    expected; the notebook says so.
  depends_on:
  - deg-count
- id: glial-fibroblast-markers
  statement: >-
    The ganglia also contain transcripts of other cell types, including the fibroblast marker vimentin
    and the astrocyte marker GFAP.
  source: Limitations, paragraph 1
  quote: >-
    we identified several markers of fibroblasts and astrocytes including vimentin and glial
    fibrillary acidic protein (GFAP) respectively
  criterion: >-
    Reproduced when Vim and Gfap are detected in the RNAseq data of both strains. The paper sets no
    detection threshold. Readings (a) a mean count above zero in each strain; (b) a count of at least
    one in every sample. The outcome is the one both give; the mean counts are reported.
- id: go-extracellular-ligand-gated
  statement: >-
    The most significantly over-represented molecular function group among the differentially expressed
    genes is extracellular ligand-gated ion channel activity (GO:0005230), with 15 genes.
  source: Results, Gene Ontology Analysis, paragraph 1; Figure 3a; Supplementary Table 1
  quote: >-
    The most highly significant GO group within the MF category was identified as ‘extracellular
    ligand-gated ion channel activity’ (Fig. 3 ; GO:0005230; p .adj = 3 × 10 −5 )
  statistics:
  - test: GO over-representation test (clusterProfiler enrichGO)
    p: 0.00003
    corrected: Benjamini-Hochberg
  expected:
  - quantity: differentially expressed genes in GO:0005230
    value: 15
    tolerance: 1.5
    unit: genes
  data: with_inputs
  criterion: >-
    enrichGO on the Molecular Function ontology with the genes of deg-count, BH correction and
    simplify at 0.7 (Methods, Gene ontology and KEGG analysis), groups accepted at adjusted p < 0.01
    (Results; Supplementary Table 1). Reproduced when GO:0005230 passes, has the lowest adjusted p of
    the simplified groups, and its gene count is within tolerance; partially reproduced when it passes
    but is not first or its count is outside. Background as in D3, annotation as in D4. The overlap
    with the 15 genes of Supplementary Table 1 is reported.
  depends_on:
  - deg-count
- id: go-phosphoric-ester-hydrolase
  statement: >-
    Phosphoric ester hydrolase activity (GO:0042578) is the second most significant molecular function
    group and has the most differentially expressed genes, 13 upregulated and 20 downregulated, with
    270 of its genes unchanged.
  source: >-
    Results, Differential Expression of Phosphoric Ester Hydrolase Activity Genes; Results, Gene
    Ontology Analysis, paragraph 1; Figures 3 and 5; Supplementary Table 1
  quote: >-
    The ‘phosphoric ester hydrolase activity’ (GO:0042578) GO group was found to contain the highest
    number of differentially expressed genes in the MF category. We identified 13 upregulated genes
    including Pde6b and 20 downregulated mRNA transcripts including Pde11a and Pde2a (Figs 3 and 5 ).
    The expression of 270 genes in this group was unchanged.
  statistics:
  - test: GO over-representation test (clusterProfiler enrichGO)
    p: 0.000172
    corrected: Benjamini-Hochberg
  expected:
  - quantity: upregulated genes in GO:0042578
    value: 13
    tolerance: 1.3
    unit: genes
  - quantity: downregulated genes in GO:0042578
    value: 20
    tolerance: 2
    unit: genes
  - quantity: unchanged genes in GO:0042578
    value: 270
    tolerance: 27
    unit: genes
  data: with_inputs
  criterion: >-
    Same test as go-extracellular-ligand-gated. Reproduced when GO:0042578 passes adjusted p < 0.01,
    has the largest gene count of the simplified groups, and the three counts are within tolerance;
    partially reproduced when it passes and one of the other parts fails. "Unchanged" can be read as
    (a) all other genes annotated to the group, or (b) those of them tested by DESeq2. Background as
    in D3, annotation as in D4.
  depends_on:
  - deg-count
- id: phosphatases-most-affected
  statement: >-
    Most of the differentially expressed genes in the phosphoric ester hydrolase group encode
    phosphatases.
  source: Results, Differential Expression of Phosphoric Ester Hydrolase Activity Genes
  quote: >-
    Within this family, we identified that most of the affected transcripts were those encoding
    phosphatase enzymes.
  data: with_inputs
  criterion: >-
    Reproduced when more than half of the differentially expressed genes of GO:0042578 encode
    phosphatases. The paper does not say how a gene was classed. Readings (a) annotated in GO to
    phosphatase activity (GO:0016791), a child of GO:0042578; (b) named a phosphatase in the gene's
    official description. The outcome is the one both give.
  depends_on:
  - go-phosphoric-ester-hydrolase
- id: go-other-mf-groups
  statement: >-
    Four further molecular function groups are over-represented, namely organic acid binding (20
    genes), glutamate receptor activity (7), gated channel activity (27) and carboxylic acid binding
    (19).
  source: Results, Gene Ontology Analysis, paragraph 1; Supplementary Table 1
  quote: >-
    ‘organic acid binding’ (Supplementary Table 1 ; GO:0043177; p .adj = 2.90 × 10 −3 ), ‘glutamate
    receptor activity’ (Supplementary Table 1 ; GO:0008066; p .adj = 2.90 × 10 −3 ), ‘gated channel
    activity’ (Supplementary Table 1 ; GO:0022836; p .adj = 3.59 × 10 −3 ) and ‘carboxylic acid
    binding’ (Supplementary Table 1 ; GO:0031406; p .adj = 4.93 × 10 −3 )
  statistics:
  - about: organic acid binding
    test: GO over-representation test (clusterProfiler enrichGO)
    p: 0.0029
    corrected: Benjamini-Hochberg
  - about: glutamate receptor activity
    test: GO over-representation test (clusterProfiler enrichGO)
    p: 0.0029
    corrected: Benjamini-Hochberg
  - about: gated channel activity
    test: GO over-representation test (clusterProfiler enrichGO)
    p: 0.00359
    corrected: Benjamini-Hochberg
  - about: carboxylic acid binding
    test: GO over-representation test (clusterProfiler enrichGO)
    p: 0.00493
    corrected: Benjamini-Hochberg
  expected:
  - quantity: differentially expressed genes in GO:0043177
    value: 20
    tolerance: 2
    unit: genes
  - quantity: differentially expressed genes in GO:0008066
    value: 7
    tolerance: 0.7
    unit: genes
  - quantity: differentially expressed genes in GO:0022836
    value: 27
    tolerance: 2.7
    unit: genes
  - quantity: differentially expressed genes in GO:0031406
    value: 19
    tolerance: 1.9
    unit: genes
  data: with_inputs
  criterion: >-
    Same test as go-extracellular-ligand-gated. Reproduced when all four groups have adjusted p < 0.01
    and their counts are within tolerance; partially reproduced when at least two do. A group that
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
  quote: >-
    We identified significant differences between the SHR and Wistar transcriptome in the following GO
    categories: Molecular Function (MF) and Cellular Component (CC).
  statistics:
  - about: axon part (GO:0033267)
    test: GO over-representation test (clusterProfiler enrichGO)
    p: 0.0000811
    corrected: Benjamini-Hochberg
  - about: presynapse (GO:0098793)
    test: GO over-representation test (clusterProfiler enrichGO)
    p: 0.00113
    corrected: Benjamini-Hochberg
  - about: lytic vacuole (GO:0000323)
    test: GO over-representation test (clusterProfiler enrichGO)
    p: 0.00121
    corrected: Benjamini-Hochberg
  - about: lysosome (GO:0005764)
    test: GO over-representation test (clusterProfiler enrichGO)
    p: 0.00121
    corrected: Benjamini-Hochberg
  - about: postsynaptic membrane (GO:0045211)
    test: GO over-representation test (clusterProfiler enrichGO)
    p: 0.00408
    corrected: Benjamini-Hochberg
  expected:
  - quantity: differentially expressed genes in axon part
    value: 29
    tolerance: 2.9
    unit: genes
  - quantity: differentially expressed genes in presynapse
    value: 35
    tolerance: 3.5
    unit: genes
  - quantity: differentially expressed genes in lytic vacuole
    value: 37
    tolerance: 3.7
    unit: genes
  - quantity: differentially expressed genes in lysosome
    value: 37
    tolerance: 3.7
    unit: genes
  - quantity: differentially expressed genes in postsynaptic membrane
    value: 21
    tolerance: 2.1
    unit: genes
  data: with_inputs
  criterion: >-
    enrichGO on the Cellular Component ontology, otherwise as go-extracellular-ligand-gated, at
    adjusted p < 0.01 (Supplementary Table 2 legend). Reproduced when all five groups pass with counts
    within tolerance; partially reproduced when at least three do. A group dropped only by simplify
    counts as passing, and is named. Background as in D3, annotation as in D4.
  depends_on:
  - deg-count
- id: go-no-biological-process
  statement: No biological process group is over-represented among the differentially expressed genes.
  source: Results, Gene Ontology Analysis, paragraph 1; Supplementary Table 1 legend
  quote: >-
    There were no significantly different GO groups in the Biological Process (BP) category between
    Wistar and SHR.
  data: with_inputs
  criterion: >-
    A claim of absence, judged on the paper's test, enrichGO on the Biological Process ontology with
    the genes of deg-count and BH adjusted p < 0.01 (Supplementary Table 1 legend). Reproduced when no
    group passes, not reproduced when any does. The background is not stated (D3); the default one is
    used as the paper mentions no other, which is an assumption, and the other is shown as a variant.
    Annotation as in D4. The lowest adjusted p and the number of groups passing are reported.
  depends_on:
  - deg-count
- id: ligand-gated-channel-genes-changed
  statement: >-
    In SHR ganglia the glutamate receptor subunits Grin2b and Gria3 are upregulated and Gria1, Gria2,
    Grik1 and Grik2 downregulated; Htr3a, Htr3b, Chrnb4 and Glrb are also downregulated, and P2rx3,
    P2rx4, P2rx6, Gabra1 and Gabra2 are changed.
  source: Discussion, paragraph 3; Figure 4a and 4b
  quote: >-
    upregulation of the NMDA receptor (R) NR2 subunit ( Grin2b ) and AMPA GluA3 subunits ( Gria3 ); as
    well as downregulation of AMPA GluA1 and GluA2 subunits ( Gria1 , 2 ) and Kainate 1 and 2 R
    subunits ( Grik1 , 2 respectively) ... we also identified significant changes in the transcript
    expression levels of purinergic Rs ( P2rx3 , 4 , 6 ) and GABA A R subunits (Gabra1 , Gabra2) . We
    also observed a significant downregulation of the ionotropic serotonin type 3 R subunits ( Htr3a ,
    Htr3b ), nicotinic acetylcholine R β4 subunit ( Chrnb4) and the chloride (Cl − )-permeable glycine
    channel β subunit ( Glrb )
  statistics:
  - about: each of the 15 genes, SHR against Wistar
    test: DESeq2 differential expression
    p: 0.05
    p_relation: "<"
    corrected: Benjamini-Hochberg
    n: 4 SHR and 4 Wistar rats
  criterion: >-
    DESeq2 with BH adjusted p < 0.05 (Methods, Differential Expression Analysis; D1) and the sign of
    the log2 fold change of SHR relative to Wistar. Reproduced when all 15 genes are significant and
    the ten with a stated direction have it; partially reproduced when at least 8 of the 15 are
    significant with no stated direction contradicted. The text gives no direction for the P2rx and
    Gabra genes, whose fold changes are reported.
- id: fig4b-qpcr-confirms-trends
  statement: >-
    qRT-PCR in stellate ganglia of the two strains gives the same direction of change as RNAseq for
    all 15 selected ligand-gated ion channel genes.
  source: >-
    Figure 4b legend; Results, Differential Expression of Extracellular Ligand-Gated Ion Channel
    Genes, Confirmation by qRT-PCR
  quote: >-
    The RNAseq trends for up- or downregulation of each gene was confirmed with q RT-PCR
  criterion: >-
    For each of the 15 genes, the sign of the mean qRT-PCR log2 fold change of SHR relative to Wistar,
    by the delta-delta-CT method normalised to B2m (Figure 4 legend; Methods, Two-Step Quantitative
    Real-Time PCR), is compared with the sign of the RNAseq log2 fold change. Reproduced when the
    signs agree for all 15, partially reproduced for 12 to 14. Normalisation to Gapdh, which the
    Methods also describe, is shown as a variant.
- id: fig4b-qpcr-four-significant
  statement: >-
    Of the 15 genes tested by qRT-PCR, only Chrnb4, Gria1, Grik1 and Grin2b differ significantly
    between SHR and Wistar.
  source: >-
    Figure 4b legend; Results, Differential Expression of Extracellular Ligand-Gated Ion Channel
    Genes, Confirmation by qRT-PCR
  quote: >-
    only Chrnb4 (p < 0.05 ) , Gria1 (p < 0.001 ) , Grik1 (p < 0.05 ) and Grin2b (p < 0.05 ) were
    significantly different to the expression levels measured in Wistar samples
  statistics:
  - about: Chrnb4
    test: unpaired two-tailed Student's t-test
    p: 0.05
    p_relation: "<"
    n: 4 Wistar and 4 SHR ganglia
  - about: Gria1
    test: unpaired two-tailed Student's t-test
    p: 0.001
    p_relation: "<"
    n: 4 Wistar and 4 SHR ganglia
  - about: Grik1
    test: unpaired two-tailed Student's t-test
    p: 0.05
    p_relation: "<"
    n: 4 Wistar and 4 SHR ganglia
  - about: Grin2b
    test: unpaired two-tailed Student's t-test
    p: 0.05
    p_relation: "<"
    n: 4 Wistar and 4 SHR ganglia
  criterion: >-
    Unpaired two-tailed t-test of SHR against Wistar for each gene, normalised to B2m, at p < 0.05
    without correction, as none is mentioned (Results; Figure 4 legend; Methods, Statistical
    Analysis). The scale tested is open (D6). Reproduced when, under one scale, exactly these four
    genes are significant; partially reproduced when at least three of the four are and at most two
    others are.
- id: b2m-unchanged
  statement: >-
    The housekeeping gene B2m, used to normalise the qRT-PCR data, does not differ in expression
    between the strains in the RNAseq data.
  source: Figure 4 legend
  quote: >-
    there was no difference in B2m expression between strains in the RNAseq dataset
  criterion: >-
    A claim of absence, judged on the paper's test, DESeq2 with BH adjusted p < 0.05 (Methods,
    Differential Expression Analysis; D1). Reproduced when B2m is not significant, not reproduced when
    it is. Its fold change is reported.
- id: fig4c-human-expression
  statement: >-
    The 15 ligand-gated ion channel genes, coding for glutamate, GABA, purinergic, glycine, serotonin
    and nicotinic receptor subunits, are expressed in human stellate ganglia.
  source: >-
    Figure 4c; Results, Extracellular Ligand-Gated Ion Channel Genes Are Expressed in Human
    Sympathetic Stellate Ganglia; Discussion, paragraph 3
  quote: >-
    we detected the presence of glutamate (AMPA, NMDA and Kainate) and GABA receptor subunits which
    have not been previously identified within the human sympathetic stellate ganglia (Fig. 4 ). We
    also identified the presence of purinergic, glycinergic and serotonergic receptors.
  criterion: >-
    qRT-PCR of human stellate samples (three donors), delta-CT relative to B2m (Figure 4 legend;
    Methods, Two-Step Quantitative Real-Time PCR). The paper gives no rule for presence. Readings (a)
    a CT value within the 40 cycles run in at least one donor sample; (b) in every donor sample; in
    each case with the no reverse transcriptase control, where given, not amplifying or amplifying
    later. Reproduced when all 15 genes are present under one reading; partially reproduced when at
    least 12 are.
- id: pde-genes-changed
  statement: >-
    Among phosphodiesterase genes, Pde6b is upregulated and Pde2a and Pde11a are downregulated in SHR
    ganglia.
  source: >-
    Results, Differential Expression of Phosphoric Ester Hydrolase Activity Genes; Discussion,
    paragraph 5; Figure 5
  quote: >-
    we identified 33 significantly differentially expressed transcripts, including downregulation of
    Pde11a and Pde2a transcripts and upregulation of Pde6b (Fig. 5 )
  statistics:
  - about: each of the three genes, SHR against Wistar
    test: DESeq2 differential expression
    p: 0.05
    p_relation: "<"
    corrected: Benjamini-Hochberg
    n: 4 SHR and 4 Wistar rats
  criterion: >-
    DESeq2 with BH adjusted p < 0.05 (Methods, Differential Expression Analysis; D1) and the sign of
    the log2 fold change of SHR relative to Wistar. Reproduced when all three genes are significant in
    the stated direction, partially reproduced when two are.
- id: cgmp-pkg-genes-down
  statement: >-
    Transcripts for the soluble guanylyl cyclase alpha subunit (Gucy1a3) and the type II
    cGMP-dependent protein kinase (Prkg2) are significantly downregulated in SHR ganglia.
  source: Discussion, paragraph 5
  quote: >-
    We observed that the transcripts encoding the soluble guanylyl cyclase 1 soluble subunit α (
    Gucy1a3 ) and the cGMP-dependent Protein Kinase (PKG) type II subunit ( Prkg2 ) are significantly
    downregulated in SHR ganglia.
  statistics:
  - about: each of the two genes, SHR against Wistar
    test: DESeq2 differential expression
    p: 0.05
    p_relation: "<"
    corrected: Benjamini-Hochberg
    n: 4 SHR and 4 Wistar rats
  criterion: >-
    DESeq2 with BH adjusted p < 0.05 (Methods, Differential Expression Analysis; D1) and a negative
    log2 fold change of SHR relative to Wistar. Reproduced when both genes meet it, partially
    reproduced when one does. Gucy1a3 may be listed under its newer symbol Gucy1a1.
- id: prkar1a-down
  statement: >-
    The protein kinase A regulatory subunit gene Prkar1a is downregulated in SHR ganglia.
  source: Discussion, paragraph 6
  quote: >-
    Of particular relevance to this study is the finding that Protein Kinase A regulatory subunit 1a (
    Prkar1a ) is downregulated in these cell types.
  criterion: >-
    DESeq2 with BH adjusted p < 0.05 (Methods, Differential Expression Analysis; D1) and a negative
    log2 fold change of SHR relative to Wistar. Reproduced when Prkar1a meets both.
- id: cvd-genes-changed
  statement: >-
    Genes previously associated with hypertension and cardiovascular disease, Grm7, Gnb3 and Cacna1c,
    are among the differentially expressed genes in the over-represented pathways.
  source: Discussion, paragraph 6; Supplementary Table 3
  quote: >-
    Several genes that we identified within these pathways have been previously associated with
    hypertension and CVDs. These include the class III metabotropic glutamate receptor 7 ( Grm7 ) 50 ,
    51 , G-protein β3 subunit ( Gnb3 ) 52 – 55 and the voltage gated L-type Ca 2+ Cannel α subunit (
    Cacna1c )
  criterion: >-
    Reproduced when all three genes have BH adjusted p < 0.05 in the DESeq2 comparison (Methods,
    Differential Expression Analysis; D1), partially reproduced when two do. The paper states no
    direction, so the fold changes are reported. The earlier association with disease is from the
    literature and is not tested.
- id: kegg-pathways
  statement: >-
    The most over-represented KEGG pathways among the differentially expressed genes are circadian
    entrainment (14 genes), dopaminergic synapse (16), retrograde endocannabinoid signalling (16),
    glutamatergic synapse (13) and neuroactive ligand-receptor interaction (23).
  source: >-
    Results, KEGG Functional Enrichment Pathways are Impaired in SHR Stellate Ganglion, paragraph 1;
    Figure 6a; Supplementary Table 3
  quote: >-
    ‘Circadian Entrainment’ (rno04713; p . adj = 0.004); ‘Dopaminergic Synapse’ (rno04728; p . adj =
    0.004); ‘Retrograde Endocannabinoid Signalling’ rno04723; p . adj = 0.0196); ‘Glutamatergic
    Synapse’ (rno04724; p . adj = 0.0259) and ‘Neuroactive Ligand-receptor Interaction’ (rno04724; p .
    adj = 0.0259) as the most over-represented pathways in the hypertensive strain
  statistics:
  - about: circadian entrainment (rno04713)
    test: KEGG over-representation test (clusterProfiler enrichKEGG)
    p: 0.00424
    corrected: Benjamini-Hochberg
  - about: dopaminergic synapse (rno04728)
    test: KEGG over-representation test (clusterProfiler enrichKEGG)
    p: 0.00424
    corrected: Benjamini-Hochberg
  - about: retrograde endocannabinoid signalling (rno04723)
    test: KEGG over-representation test (clusterProfiler enrichKEGG)
    p: 0.0196
    corrected: Benjamini-Hochberg
  - about: glutamatergic synapse (rno04724)
    test: KEGG over-representation test (clusterProfiler enrichKEGG)
    p: 0.0259
    corrected: Benjamini-Hochberg
  - about: >-
      neuroactive ligand-receptor interaction (rno04080), as in Supplementary Table 3; the text prints
      0.0259
    test: KEGG over-representation test (clusterProfiler enrichKEGG)
    p: 0.0286
    corrected: Benjamini-Hochberg
  expected:
  - quantity: differentially expressed genes in circadian entrainment
    value: 14
    tolerance: 1.4
    unit: genes
  - quantity: differentially expressed genes in dopaminergic synapse
    value: 16
    tolerance: 1.6
    unit: genes
  - quantity: differentially expressed genes in retrograde endocannabinoid signalling
    value: 16
    tolerance: 1.6
    unit: genes
  - quantity: differentially expressed genes in glutamatergic synapse
    value: 13
    tolerance: 1.3
    unit: genes
  - quantity: differentially expressed genes in neuroactive ligand-receptor interaction
    value: 23
    tolerance: 2.3
    unit: genes
  data: with_inputs
  criterion: >-
    enrichKEGG for rat with the genes of deg-count and BH correction (Methods, Gene ontology and KEGG
    analysis), cut-offs as in D5. Reproduced when all five pathways pass, circadian entrainment and
    dopaminergic synapse have the two lowest adjusted p-values among pathways with at least 10 genes
    (Supplementary Table 3 leaves out those with fewer), and the counts are within tolerance;
    partially reproduced when at least three of the five pass. Background as in D3, annotation as in
    D4. Morphine addiction (rno05032, 11 genes, adjusted p 0.0286), the sixth pathway of Supplementary
    Table 3, is reported.
  depends_on:
  - deg-count
- id: fig6b-shared-glutamate-genes
  statement: >-
    The circadian entrainment, dopaminergic synapse and glutamatergic synapse pathways share many of
    the same differentially expressed genes, including genes of glutamate signalling.
  source: >-
    Results, KEGG Functional Enrichment Pathways are Impaired in SHR Stellate Ganglion, paragraph 2;
    Figure 6b; Supplementary Table 3
  quote: >-
    Importantly, many of the same genes were represented in each of these groups, therefore we
    combined the KEGG signalling pathways (Circadian Entrainment, Dopaminergic Synapse and
    Glutamatergic Synapse)
  expected:
  - quantity: >-
      differentially expressed genes common to the three pathways, counted by the reader from the gene
      lists of Supplementary Table 3
    value: 10
    tolerance: 1
    unit: genes
  data: with_inputs
  criterion: >-
    The intersection of the differentially expressed genes of the three pathways. In Supplementary
    Table 3 it is Cacna1c, Gnai3, Gnb3, Gng7, Gria1, Gria2, Gria3, Grin2b, Kcnj3 and Prkacb, of 22
    genes in the union. Reproduced when the count is within tolerance and the intersection includes
    the glutamate receptor genes Gria1, Gria2, Gria3 and Grin2b. Annotation as in D4.
  depends_on:
  - deg-count
- id: glutamate-genes-most-represented
  statement: >-
    Within the over-represented KEGG pathways, genes of glutamate signalling are the most heavily
    over-represented.
  source: Discussion, paragraph 4
  quote: >-
    Within these KEGG enrichment pathways, the genes associated with glutamate signalling were the
    most heavily over-represented genes
  data: with_inputs
  criterion: >-
    The paper gives no measure. Its basis is the gene lists of Supplementary Table 3. Readings (a) the
    glutamate receptor genes (Gria1, Gria2, Gria3, Grin2b, Grik1, Grik2, Grm7) include genes that
    occur in as many of the five pathways of kegg-pathways as any other gene does; (b) as a family
    they have more occurrences over the five pathways than any other receptor or channel family
    (GABA-A, purinergic, nicotinic, adrenergic, calcium or potassium channel genes). The outcome is
    the one both give; when they differ it rests on the reading adopted, as an assumption.
  depends_on:
  - kegg-pathways
E
python tools/claims_check.py claims/bardsley-2018.yaml paper/10.1038-s41598-018-26651-7.txt
grep -n "—\|–\|[Rr]ather" claims/bardsley-2018.yaml; git status --short
grep -n "^## \|^[A-Z].\{60\}" paper/*.txt | sed -n '/## Discussion/,/## Methods/p' | cut -c1-90
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/bardsley-2018.yaml'))['claims']
for k in ('quote','statistics','expected','criterion'): print(k,sum(k in x for x in c))
print(sum(x.get('data')=='with_inputs' for x in c))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/bardsley-2018.yaml'; s=open(p).read()
a='''# Statistics given only as "2.86E-02", "1.13E-03" and the like in the supplementary tables are not
# recognised by tools/claims_check.py in that printed form; they were confirmed by reading.
'''
b='''# tools/claims_check.py does not recognise seven p-values in the form the paper prints them, and each
# was confirmed by reading. They are 0.0029 twice (printed 2.90 x 10-3), 0.00113, 0.00121 twice and
# 0.00408 (printed 1.13E-03 and so on, Supplementary Table 2) and 0.0286 (printed 2.86E-02,
# Supplementary Table 3).
'''
assert a in s; open(p,'w').write(s.replace(a,b))
E
grep -n -i "2.90 × 10\|2.90E-03\|1.13E-03\|1.21E-03\|4.08E-03\|2.86E-02" paper/*.txt | cut -c1-60
python tools/claims_check.py claims/bardsley-2018.yaml paper/10.1038-s41598-018-26651-7.txt | tail -1
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/bardsley-2018.yaml` with 28 claims, and all 28 quotes match the paper word for word. The checker still exits non-zero on 7 p-values, only because it doesn't recognise how the paper prints them (`2.90 × 10⁻³`, `1.13E-03`). I confirmed each by reading and listed them in the file's header.

**Text read**
- I read the Europe PMC open-access full text (PMC5988725): main text, legends, Tables 1 and 2, and Methods.
- I also read the extracted text of the supplement: Fig. S1 and Tables S1 to S3.
- The paper links no analysis code.

**Claims**

| | Number |
|---|---|
| Claims | 28 |
| With a quote | 28 |
| With statistics | 9 (23 p-values) |
| With expected values | 11 |
| With a criterion | 28 |
| Needing outside annotation (`with_inputs`, GO or KEGG) | 9 |

**Details the paper leaves open, with the readings named**
- **DESeq2 filtering:** results at the default alpha of 0.1, or at 0.05.
- **"Mean Counts" in Table 2:** normalised or unnormalised counts.
- **Enrichment background:** all annotated genes, or only the genes tested.
- **GO and KEGG release:** not stated, so use the nearest one obtainable and name it.
- **KEGG cut-off:** unadjusted p < 0.01 with q < 0.05, or adjusted p < 0.05. The stated 0.01 can't apply to adjusted p, because reported pathways reach 0.0286.
- **qRT-PCR t-test scale:** ΔCT, log2 fold change or linear amount.
- **Set out within single claims:**
  - the mapping-rate test
  - the PCA transformation and genes
  - the clustering scale and distance
  - what counts as "high", "detected" or "present in human"
  - how phosphatases are classed
  - how "most heavily over-represented" is measured

**Contradictions in the paper**
- **Direction of change:** the Results say about 55% of the 776 genes are up in SHR, but the Fig. 2 legend says 353 up and 423 down. Both are named as readings.
- **Read depth:** "~22 million reads per sample" fits reads per lane, not the stated total of 345 million over eight samples.
- **Pde11a:** the text places it in GO:0042578, but Table S1 doesn't list it there.
- **Neuroactive ligand-receptor pathway:** the text and Table S3 give different IDs and p-values. I followed the table.

**Missing**
- **Main figure images:** these were not supplied, so values printed only in figures have no expected numbers. That covers the top 20 genes (no claim written), the fold changes in Figs. 4b and 5b, and the human expression in Fig. 4c.
- **Bold markers in Table 2:** the text loses the bold, so that claim rests on the four markers named in the prose.
- **Reference 76:** the Methods cite it for further methodology, but it was not supplied and the reference list is empty.

**Dataset exposure:** while checking the archive title in `targets/sparc.json`, I also saw one derivative file's name and size. I opened no data files, and nothing in the claims was chosen from it. The header says so.

## End of run

18 turns, 4 minutes, $1.32 at API prices, result: success.
