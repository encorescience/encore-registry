# bayles-2018 · recorder · run 51984999350

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; ls summaries | tail -5; python tools/readme_row.py bayles-2018; ls -la transcripts/bayles-2018 attempts/bayles-2018-01.yaml claims/bayles-2018.yaml; grep -n -B3 -A40 'SPARC:208"' targets/dandisets.json | head -80
```

**Agent calls Bash**

```bash
cat claims/bayles-2018.yaml
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0166834-fbcd-480f-9ea7-355ac276bd24/tool-results/bigoys1z3.txt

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

```
<persisted-output>
Output too large (45.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0166834-fbcd-480f-9ea7-355ac276bd24/tool-results/b55cyz03u.txt

Preview (first 2KB):
# Claims for Bayles, Olivas, Denfeld, Woodward, Fei, Gao & Habecker (2018), Scientific Reports,
# doi:10.1038/s41598-018-27306-3, on SPARC dataset 208 (doi:10.26275/etae-2vnq).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by Europe PMC (PMC5997635, open access JATS,
# flattened), main text, Methods, Tables 1 to 3 and figure legends, and the Supplementary
# Information (MOESM1, docx, legends of Figures S1 to S9; the images of S1 and S2 were viewed).
# The text says a correction of 6/26/2019 "has been fixed in the paper".
# Not supplied and not read:
#   The Supplementary Dataset, a workbook cited by sheet (1, fold difference and p-values of all
#   genes; 2, the 100 most expressed genes; 4, comparison with younger mice; 5, subtype genes). It
#   holds results and no method is said to be there. The numbers used below are in the main text.
#   The images of Figures 1 to 4. There is no PDF, and the publisher and Europe PMC did not serve
#   the images. The significance level per gene (stars) in Figures 3 and 4 and the bar heights are
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/bayles-2018-01.yaml
```

```
<persisted-output>
Output too large (62.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0166834-fbcd-480f-9ea7-355ac276bd24/tool-results/bljqnu41f.txt

Preview (first 2KB):
schema_version: 3
id: bayles-2018-01
datasets:
- archive: sparc
  id: '208'
  version: '4'
  doi: 10.26275/etae-2vnq
  relation: primary
paper: doi:10.1038/s41598-018-27306-3
date: 2026-12-26
entry: bayles-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/bayles-2018/author-report.md
```

```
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
[... 58 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0166834-fbcd-480f-9ea7-355ac276bd24/tool-results/bigoys1z3.txt",
 "allow_large": true
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 517 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0166834-fbcd-480f-9ea7-355ac276bd24/tool-results/bljqnu41f.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: bayles-2018-01
3	datasets:
4	- archive: sparc
5	  id: '208'
6	  version: '4'
7	  doi: 10.26275/etae-2vnq
8	  relation: primary
9	paper: doi:10.1038/s41598-018-27306-3
10	date: 2026-12-26
11	entry: bayles-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1143 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0166834-fbcd-480f-9ea7-355ac276bd24/tool-results/b55cyz03u.txt",
 "allow_large": true
}
```

```
1	# Claims for Bayles, Olivas, Denfeld, Woodward, Fei, Gao & Habecker (2018), Scientific Reports,
2	# doi:10.1038/s41598-018-27306-3, on SPARC dataset 208 (doi:10.26275/etae-2vnq).
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record as served by Europe PMC (PMC5997635, open access JATS,
8	# flattened), main text, Methods, Tables 1 to 3 and figure legends, and the Supplementary
9	# Information (MOESM1, docx, legends of Figures S1 to S9; the images of S1 and S2 were viewed).
10	# The text says a correction of 6/26/2019 "has been fixed in the paper".
11	# Not supplied and not read:
12	#   The Supplementary Dataset, a workbook cited by sheet (1, fold difference and p-values of all
13	#   genes; 2, the 100 most expressed genes; 4, comparison with younger mice; 5, subtype genes). It
14	#   holds results and no method is said to be there. The numbers used below are in the main text.
15	#   The images of Figures 1 to 4. There is no PDF, and the publisher and Europe PMC did not serve
16	#   the images. The significance level per gene (stars) in Figures 3 and 4 and the bar heights are
17	#   therefore not recorded; the claims rest on the Results sentences and legends.
18	#   The reference list, which is empty in the text, so refs 3, 16, 21 and 23 are known by number.
19	# Of the dataset, only its title and description were seen ("RNA sequencing analyses and
20	# neurochemical measurements from mouse stellate ganglia with focus on sex differences").
[... 566 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/bayles-2018; ls -la; for f in *-report.md; do [ $f = author-report.md ] || { echo "=== $f"; cat $f; }; done
```

```
<persisted-output>
Output too large (31.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0166834-fbcd-480f-9ea7-355ac276bd24/tool-results/bww9latgk.txt

Preview (first 2KB):
total 548
drwxr-xr-x   2 runner runner   4096 Dec 26 17:48 .
drwxr-xr-x 564 runner runner  20480 Dec 26 17:48 ..
-rw-r--r--   1 runner runner   5882 Dec 26 17:48 author-report.md
-rw-r--r--   1 runner runner   2870 Dec 26 17:48 author-revise-1-report.md
-rw-r--r--   1 runner runner  76596 Dec 26 17:48 author-revise-1.md
-rw-r--r--   1 runner runner   2435 Dec 26 17:48 author-revise-2-report.md
-rw-r--r--   1 runner runner  82806 Dec 26 17:48 author-revise-2.md
-rw-r--r--   1 runner runner 177435 Dec 26 17:48 author.md
-rw-r--r--   1 runner runner   2888 Dec 26 17:48 claims-check-report.md
-rw-r--r--   1 runner runner  18551 Dec 26 17:48 claims-check.md
-rw-r--r--   1 runner runner   3272 Dec 26 17:48 claims-report.md
-rw-r--r--   1 runner runner  55153 Dec 26 17:48 claims.md
-rw-r--r--   1 runner runner  10819 Dec 26 17:48 verifier-1-report.md
-rw-r--r--   1 runner runner  29403 Dec 26 17:48 verifier-1.md
-rw-r--r--   1 runner runner   8522 Dec 26 17:48 verifier-2-report.md
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/bayles-2018; cat author-revise-1-report.md author-revise-2-report.md verifier-1-report.md
```

```
The round 1 revision of `bayles-2018-01` is finished. One outcome changed, and the entry re-ran and passes its checks with 0 errors. The attempt now stands at 16 claims reproduced, 5 partially reproduced and 14 blocked. I did not commit or push anything.

## Outcome changed
**`gene-filter-counts`** goes from reproduced (assumed) to partially reproduced, as the verifier judged. The 48795 matches the Ensembl annotation. The 19638 is only the row count of a table that was already filtered, so it was never recomputed. The verifier agreed with the other 34 outcomes, and they stay as they were.

## Added or corrected
- **Filter:** I removed the circular 0.1 CPM line. The notebook now shows that the deposited table stops just above the paper's limit, at 0.2007 CPM. Library sizes could grow only 0.37% before a retained gene failed.
- **Right atrial ACh:** the result now says that the paper's significant difference depends on removing one value it does not disclose. The notebook adds each mouse's value and the p-value with each animal left out.
- **Combined atria:** still reproduced, but the text now calls the result weak and says why.
- **Fourth red cell:** it is the DHPG/NE ratio of male mouse 3, right atrium. That sample was already excluded, so the ratio test is unchanged.
- **Male mouse 3's NE:** the notebook had said Table 1 implies this value was left out. It now says only that it may have been: the SD fits, but the mean is 0.07 too low.
- **Matching samples:** the next closest pairs are now printed, and none is an exact multiple.
- **Sheet 2:** its "top 100" lists run to 101 and 102 genes. The first 100 of each share 94, as computed here.
- **Versions:** checksums are now compared for all nine files. Five are the same in all four versions. The subject sheet, sample sheet, file manifest and readme match no earlier version.
- **Reader question:** `questions/bayles-2018.yaml` asks whether note O6 ("all values present are used") should stand. Four outcomes depend on it, 
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/bayles-2018; cat verifier-2-report.md claims-report.md claims-check-report.md
```

```
# Verification report, round 2: Bayles et al. 2018, SPARC:208 v4

The claims file has 35 claims, and the attempt record has 35 outcomes with the same ids. They are 16 reproduced, 5 partially reproduced and 14 blocked. The README, the notebook summary, the result cells and the record agree on every outcome. I did not re-run the notebook or download data.

## 1. Outcomes

**I agree with all 35 outcomes.**

| Claims | Assumption the outcome rests on | Stated? | Reasonable? |
|---|---|---|---|
| figs1-scg-normalization | Bound of 0.022 | Yes | Yes. It comes from the claims file. |
| fig1-sympathetic-genes-high | Cut at 100 genes | Yes | Yes, but the outcome depends on it: 9 of 10 pass at 200 and 10 of 10 at 400 (cell 30). |
| top100-genes-same-in-sexes | Overlap of at least 90 | Yes | Yes. The overlap is 94. |
| table1-right-atrium-dhpg-ach, dhpg-right-over-left-atrium-females, dhpg-ne-ratio-atria-ventricles, combined-atria-higher-in-females | The three red-marked DHPG values are left out | Yes, with the all-values result | Yes. The workbook says "RED text = outlier", and leaving them out gives Table 1's DHPG means and SDs (cell 14). |
| combined-atria-higher-in-females | Also, only mice with both atria are used | Yes | Acceptable, but weak. DHPG p is 0.25 and 0.30 if one atrium is allowed (cell 76). |

- **Departure from the claims file.** The four neurochemistry outcomes do not follow note O6 ("All values present in the dataset are used").
  - Followed literally, O6 gives not reproduced for the first two and partially reproduced for the other two.
  - I accept the departure because O6 fits poorly with the paper's n = 4–6. It is disclosed, but a reader of the claims file still has to settle it.
- **Unflagged assumption.** table1-other-cardiac-no-sex-difference and table2-stellate-no-differences use Student's t-test, which O4 calls an assumption. Neither has `assumed: true`. It is stated under deviations and is reasonable. For the stellate claim, the support cited is th
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def walk(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and ('SPARC:208'==v or 'etae-2vnq' in v or 'bayles' in v.lower()) for v in o.values()) or 'SPARC:208' in o: print(p,json.dumps(o.get('SPARC:208',o),indent=1)[:3000])
        for k,v in o.items(): walk(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+'/'+str(i))
walk(d)
E
grep -n -A12 '"208"' targets/dandisets.json | head -40
ls -t summaries | head -3; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -3); do echo "== $f"; cat $f; done
grep -ln "SPARC\|sparc" docs/pilot-notes/*.md | head; ls docs/pilot-notes | grep bayles; head -5 docs/pilot-notes/knierim-2000-02.md
```

```
zhang-2021-01.md
zhao-2024-01.md
zhong-2026-01.md
== summaries/README.md
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== summaries/adams-2017-01.md
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== summaries/aimon-2019-01.md
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
docs/pilot-notes/pelot-2020-01.md
docs/pilot-notes/pelot-2020-02.md
docs/pilot-notes/xia-2021-01.md
# 001754 again, on the fixed draft (2026-10-15)

The first
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "208\b" targets/dandisets.json | grep -i -v "0002\|0012" | head; ls targets; grep -n -A14 -i "etae-2vnq\|s41598-018-27306" targets/* | head -50; grep -c assumed: attempts/bayles-2018-01.yaml; cat docs/pilot-notes/pelot-2020-01.md | head -20; grep -n -i "transcriptional profiling\|RNA sequencing\|title" transcripts/bayles-2018/claims.md | cut -c1-250 | head; awk 'length>85' docs/pilot-notes/zhao-2024-01.md | wc -l
```

```
2739:   "published_version": "0.221208.1803",
5475:     "doi": "10.3758/s13415-024-01208-6",
5589:     "doi": "10.1117/1.nph.11.2.024208",
11790:   "published_version": "0.261208.2000",
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/bayles-2018-01.md <<'E'
# bayles-2018, Bayles et al. 2018

Sixteen claims reproduced on the dataset, five partially, none not reproduced
and 12 blocked, 11 for missing data and one, `rnaseq-depth-and-mapping`, as too
large to run; the two claims that also need outside inputs (`with_inputs`),
`expression-matches-younger-mice` and `no-pathway-enrichment`, are counted apart
and are blocked as `methods_underspecified`. Nine outcomes rest on an
assumption: the cut of 100 genes, the overlap of 90 and the bound of 0.022 for
three expression claims, Student's t-test for the neurochemistry, for which the
paper names no test, and, for four of those claims, leaving out three DHPG
values. The first verification round agreed with 34 of the 35 outcomes and gave
`gene-filter-counts` as partially reproduced where the record had reproduced;
the author took it. The second round agreed with all 35, and nothing was
proposed after it, so there was no third round. It pins version 4. The paper,
Bayles, Olivas, Denfeld, Woodward, Fei, Gao and Habecker (Scientific Reports,
doi:10.1038/s41598-018-27306-3), compares the stellate ganglia of 6 male and 6
female C57Bl6j mice by RNAseq, with qPCR in the stellate and the superior
cervical ganglion (SCG), and measures neurotransmitters in the heart and
stellates of a second set of animals. The claims were written from the version
of record and its Supplementary Information, without the images of Figures 1 to
4 or the Supplementary Dataset, and the paper links no analysis code. The
RNAseq comparison and most of the neurochemistry could be tested; the nine qPCR
claims, body weight and the absence of dopamine and DOPAC from the heart could
not. A Python port of TMM, voom and limma, run on the raw counts of the retained
genes with the authors' TMM factors, gives the deposited log2FC, p and FDR of
all 19638 genes to about five digits, and the counts of 12 and 9 genes at FDR <
0.05 and 70 and 34 at FDR < 0.2 are exact. The separation of the sexes by MDS,
the sex-chromosome genes at the top of the list and the lack of a sex difference
in the noradrenergic genes also reproduce. `table3-gene-list` is partial with
all 21 genes but 15 of 19 values, `fig1-sympathetic-genes-high` with 8 of 10
genes in the top 100 (Npy and Gch1 are outside), `figs2-subtype-genes` with five
of six genes (Enc1 has p = 0.064), and `gene-filter-counts` because the 19638 is
the row count of a table filtered before it was deposited. In the right atrium
DHPG is higher in females (p = 0.015) and ACh is not significantly so (p =
0.132), so `table1-right-atrium-dhpg-ach` is partial. The claims file's note O6
says to use all values present, but the author left out the three DHPG values
the workbook marks "RED text = outlier"; with all values,
`table1-right-atrium-dhpg-ach` and `dhpg-right-over-left-atrium-females` would
be not reproduced, and `dhpg-ne-ratio-atria-ventricles` and
`combined-atria-higher-in-females` partially reproduced. The verifier accepted
the departure, and whether O6 should stand is a question to a reader in
`questions/bayles-2018.yaml`. The combined-atria result is weak: its DHPG part
rests on five males and four females, and p is 0.25 and 0.30 if a mouse with one
value left out is represented by its other atrium. Round 1 also found that the
paper's ACh difference depends on a removal it does not disclose. Round 2 found
sentences the outputs did not support and two outcomes not marked as assumed,
which were corrected, and agreed that the finding on shared measurements is
critical; a minor finding on the deposited cardiac table was added after it and
was not seen by the verifier. The mapping claim would need 928 million reads
aligned, and SRA's 69.8 million reads per stellate run already miss the paper's
60 million if those are its raw reads. The author's work took about 20 minutes
and the notebook ran in 18 seconds at first; the first run failed on checksums
missing from the manifest, which was fixed.

In `Neurochem_data_individual_mice.xlsx` four pairs of samples share one
catecholamine measurement (critical): the NE and DHPG amounts of the left
ventricle of male mouse 4 equal those of the right ventricle of female mouse 4,
those of the left ventricle of male mouse 5 equal those of the left ventricle of
female mouse 5, and the left stellate NE, DOPAC and DA of female mice 3 and 5
are the right stellate's times one factor (0.9973 and 0.9941). The files do not
say which sample was measured, and no outcome changes without them.
`Table_3.docx`, like the paper's Table 3, exchanges the fold differences of
three pairs of genes, Xist and Ddx3y, Ntrk3 and Mitf, and 5530601H04Rik and
Tcfl5 (major); Sheet 1 of `Mouse_transcriptome_data.xlsx` is right, and with it
Tcfl5 is higher in males by RNAseq (0.64), as it is by qPCR in the paper. Tables
1 and 2 leave out two values that the workbook does not mark, the right atrial
ACh of male mouse 3 (11.13 pmol/mg) and the left stellate NE of male mouse 4
(25.7 pmol), and the first decides whether right atrial ACh differs between the
sexes (p = 0.132 with it, 0.040 without); the marked outliers are shown only by
font colour, which is lost when the sheet is read as a table (major). The
per-animal qPCR values behind Figures 3 and 4 are not in the dataset, which has
only the figures as images (major). Also missing are body weights, dopamine and
DOPAC entries for the heart, the counts of the 29157 removed genes and of the
pooled SCG library, the tissue weight of the right ventricle of female mouse 1,
and the gene ontology analysis the readme names. Nothing links the RNAseq
subjects to the columns of the expression sheet, and the number in the sample id
differs from the column's for 6 of 12 samples; the subject sheet gives every
mouse as 19 weeks old, where the paper says 16 to 19; and the deposited cardiac
table has no asterisk on right atrial DHPG, which the paper marks (all minor).
In the paper, Kcna2 (0.2100) and Ret (0.2095) are just above the FDR of 0.2 by
which it says the qPCR genes were chosen, and Table 2 states n = 6 where the
left stellate NE of males is the mean of five animals. Four questions are put to
the paper's authors: which neurochemistry values were left out and why, how the
left and right atria were combined, what measures lie behind "among the most
highly expressed", "almost identical", "significantly" and the match with
younger mice, and what the pathway analysis used and found.

The author's points on the protocol: it does not say whether an open detail in
the claims file's header binds the author when the data hold the authors' own
exclusion marks; `gene-filter-counts` could be tested only in part, and blocking
it would have blocked every claim that depends on it; some claims are marked
`data: dataset` although they need the raw reads in SRA, and an author cannot
change that field; there is no rule for pinning SRA and Ensembl, which the
registry does not read as archives; `docs/archives/sparc.md` says the manifest
gives every file's SHA-256, but several entries have none; Pennsieve's API gives
no object version for older files, so three findings on metadata sheets list
version 4 only; the severity table does not cover a wrong summary table beside
correct source data, which was rated major; and the handover keeps the text
under the findings and blocked claims, so the verifier sees some of the author's
reading in round 1.
E
cat > summaries/bayles-2018-01.md <<'E'
The paper's main RNAseq finding held up in this data: male and female mouse stellate ganglia differ in a small set of genes, with sex-chromosome genes differing most, while noradrenergic genes do not differ. In the heart, higher DHPG in the female right atrium held up once values the authors marked as outliers were left out. Higher acetylcholine there did not reach significance (p = 0.13), and the paper's result depends on removing one more value, which it does not disclose. Stellate neurotransmitter levels showed no sex difference, as reported. The qPCR confirmation of the gene differences, and the comparison with the superior cervical ganglion, could not be tested because the per-animal values are not in the dataset.
E
wc -w summaries/bayles-2018-01.md; awk 'length>80' docs/pilot-notes/bayles-2018-01.md; grep -n '—\|rather\|\*\*' docs/pilot-notes/bayles-2018-01.md summaries/bayles-2018-01.md; git status --short docs summaries claims attempts entries
```

```
118 summaries/bayles-2018-01.md
?? docs/pilot-notes/bayles-2018-01.md
?? summaries/bayles-2018-01.md
```

**Agent**

# bayles-2018, Bayles et al. 2018

Sixteen claims reproduced on the dataset, five partially, none not reproduced and 12 blocked, 11 for missing data and one, `rnaseq-depth-and-mapping`, as too large to run; the two claims that also need outside inputs (`with_inputs`), `expression-matches-younger-mice` and `no-pathway-enrichment`, are counted apart and are blocked as `methods_underspecified`. Nine outcomes rest on an assumption: the cut of 100 genes, the overlap of 90 and the bound of 0.022 for three expression claims, Student's t-test for the neurochemistry, for which the paper names no test, and, for four of those claims, leaving out three DHPG values. The first verification round agreed with 34 of the 35 outcomes and gave `gene-filter-counts` as partially reproduced where the record had reproduced; the author took it. The second round agreed with all 35, and nothing was proposed after it, so there was no third round. It pins version 4. The paper, Bayles, Olivas, Denfeld, Woodward, Fei, Gao and Habecker (Scientific Reports, doi:10.1038/s41598-018-27306-3), compares the stellate ganglia of 6 male and 6 female C57Bl6j mice by RNAseq, with qPCR in the stellate and the superior cervical ganglion (SCG), and measures neurotransmitters in the heart and stellates of a second set of animals. The claims were written from the version of record and its Supplementary Information, without the images of Figures 1 to 4 or the Supplementary Dataset, and the paper links no analysis code. The RNAseq comparison and most of the neurochemistry could be tested; the nine qPCR claims, body weight and the absence of dopamine and DOPAC from the heart could not. A Python port of TMM, voom and limma, run on the raw counts of the retained genes with the authors' TMM factors, gives the deposited log2FC, p and FDR of all 19638 genes to about five digits, and the counts of 12 and 9 genes at FDR < 0.05 and 70 and 34 at FDR < 0.2 are exact. The separation of the sexes by MDS, the sex-chromosome genes at the top of the list and the lack of a sex difference in the noradrenergic genes also reproduce. `table3-gene-list` is partial with all 21 genes but 15 of 19 values, `fig1-sympathetic-genes-high` with 8 of 10 genes in the top 100 (Npy and Gch1 are outside), `figs2-subtype-genes` with five of six genes (Enc1 has p = 0.064), and `gene-filter-counts` because the 19638 is the row count of a table filtered before it was deposited. In the right atrium DHPG is higher in females (p = 0.015) and ACh is not significantly so (p = 0.132), so `table1-right-atrium-dhpg-ach` is partial. The claims file's note O6 says to use all values present, but the author left out the three DHPG values the workbook marks "RED text = outlier"; with all values, `table1-right-atrium-dhpg-ach` and `dhpg-right-over-left-atrium-females` would be not reproduced, and `dhpg-ne-ratio-atria-ventricles` and `combined-atria-higher-in-females` partially reproduced. The verifier accepted the departure, and whether O6 should stand is a question to a reader in `questions/bayles-2018.yaml`. The combined-atria result is weak: its DHPG part rests on five males and four females, and p is 0.25 and 0.30 if a mouse with one value left out is represented by its other atrium. Round 1 also found that the paper's ACh difference depends on a removal it does not disclose. Round 2 found sentences the outputs did not support and two outcomes not marked as assumed, which were corrected, and agreed that the finding on shared measurements is critical; a minor finding on the deposited cardiac table was added after it and was not seen by the verifier. The mapping claim would need 928 million reads aligned, and SRA's 69.8 million reads per stellate run already miss the paper's 60 million if those are its raw reads. The author's work took about 20 minutes and the notebook ran in 18 seconds at first; the first run failed on checksums missing from the manifest, which was fixed.

In `Neurochem_data_individual_mice.xlsx` four pairs of samples share one catecholamine measurement (critical): the NE and DHPG amounts of the left ventricle of male mouse 4 equal those of the right ventricle of female mouse 4, those of the left ventricle of male mouse 5 equal those of the left ventricle of female mouse 5, and the left stellate NE, DOPAC and DA of female mice 3 and 5 are the right stellate's times one factor (0.9973 and 0.9941). The files do not say which sample was measured, and no outcome changes without them. `Table_3.docx`, like the paper's Table 3, exchanges the fold differences of three pairs of genes, Xist and Ddx3y, Ntrk3 and Mitf, and 5530601H04Rik and Tcfl5 (major); Sheet 1 of `Mouse_transcriptome_data.xlsx` is right, and with it Tcfl5 is higher in males by RNAseq (0.64), as it is by qPCR in the paper. Tables 1 and 2 leave out two values that the workbook does not mark, the right atrial ACh of male mouse 3 (11.13 pmol/mg) and the left stellate NE of male mouse 4 (25.7 pmol), and the first decides whether right atrial ACh differs between the sexes (p = 0.132 with it, 0.040 without); the marked outliers are shown only by font colour, which is lost when the sheet is read as a table (major). The per-animal qPCR values behind Figures 3 and 4 are not in the dataset, which has only the figures as images (major). Also missing are body weights, dopamine and DOPAC entries for the heart, the counts of the 29157 removed genes and of the pooled SCG library, the tissue weight of the right ventricle of female mouse 1, and the gene ontology analysis the readme names. Nothing links the RNAseq subjects to the columns of the expression sheet, and the number in the sample id differs from the column's for 6 of 12 samples; the subject sheet gives every mouse as 19 weeks old, where the paper says 16 to 19; and the deposited cardiac table has no asterisk on right atrial DHPG, which the paper marks (all minor). In the paper, Kcna2 (0.2100) and Ret (0.2095) are just above the FDR of 0.2 by which it says the qPCR genes were chosen, and Table 2 states n = 6 where the left stellate NE of males is the mean of five animals. Four questions are put to the paper's authors: which neurochemistry values were left out and why, how the left and right atria were combined, what measures lie behind "among the most highly expressed", "almost identical", "significantly" and the match with younger mice, and what the pathway analysis used and found.

The author's points on the protocol: it does not say whether an open detail in the claims file's header binds the author when the data hold the authors' own exclusion marks; `gene-filter-counts` could be tested only in part, and blocking it would have blocked every claim that depends on it; some claims are marked `data: dataset` although they need the raw reads in SRA, and an author cannot change that field; there is no rule for pinning SRA and Ensembl, which the registry does not read as archives; `docs/archives/sparc.md` says the manifest gives every file's SHA-256, but several entries have none; Pennsieve's API gives no object version for older files, so three findings on metadata sheets list version 4 only; the severity table does not cover a wrong summary table beside correct source data, which was rated major; and the handover keeps the text under the findings and blocked claims, so the verifier sees some of the author's reading in round 1.

---

The paper's main RNAseq finding held up in this data: male and female mouse stellate ganglia differ in a small set of genes, with sex-chromosome genes differing most, while noradrenergic genes do not differ. In the heart, higher DHPG in the female right atrium held up once values the authors marked as outliers were left out. Higher acetylcholine there did not reach significance (p = 0.13), and the paper's result depends on removing one more value, which it does not disclose. Stellate neurotransmitter levels showed no sex difference, as reported. The qPCR confirmation of the gene differences, and the comparison with the superior cervical ganglion, could not be tested because the per-animal values are not in the dataset.

## End of run

14 turns, 1 minutes, $1.05 at API prices, result: success.
