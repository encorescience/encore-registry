# bayles-2019 · claims · run 51995669263

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
ls -laR paper; wc paper/*; ls claims; grep -n '^#' docs/protocol.md; grep -n -i 'sparc' docs/archives.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; cat schemas/claims.schema.json
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 489 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 22000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +46001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/bayles-2019.yaml; grep -rl "SPARC:372\|0218133" --include=*.yaml --include=*.md --include=*.json . | head; head -60 claims/bayles-2018.yaml
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0218133
title: Sex differences in sympathetic gene expression and cardiac neurochemistry in Wistar Kyoto rats
datasets:
- archive: sparc
  id: '372'
  relation: primary
grep: ./.mcp.json: Permission denied
./targets/sparc.json
./papers/manifest.yaml
./papers/match/sparc-372.yaml
./papers/datasets/bayles-2019.yaml
./papers/keys.yaml
# Claims for Bayles, Olivas, Denfeld, Woodward, Fei, Gao & Habecker (2018), Scientific Reports,
# doi:10.1038/s41598-018-27306-3, on SPARC dataset 208 (doi:10.26275/etae-2vnq).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '60,1000p' claims/bayles-2018.yaml
```

```
<persisted-output>
Output too large (41.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c6669cad-b536-4606-9ddc-d4b209004bd3/tool-results/bcrvp9sd2.txt

Preview (first 2KB):
#      the limit needs the tissue weight, which the paper does not give.
#
# Inconsistencies in the paper.
#   (1) Table 3 prints Xist (X, female specific) as 12.06 and Ddx3y (Y) as -9.49, against its own
#       sign convention. The two rows' fold differences may have been exchanged. The order of
#       their p-values (1.98E-14 above 1.84E-14) is no evidence of it, as the table is sorted by the
#       FDR adjusted p-value and theirs are tied, as are those of 5530601H04Rik and Tcfl5. See table3-gene-list.
#   (2) Tcfl5 is higher in females in Table 3 (-0.45) and higher in males by qPCR (Results, and
#       Discussion, "more than twice as much"), while the text calls the agreement strong.
#   (3) Tcfl5 is lower in the SCG by about 2000-fold in the Results, about 1000-fold in the
#       Discussion.
#   (4) In Figure S2 the stars for ENC1 and Ret (***) look too strong for a t-test on the points
#       plotted. See figs2-subtype-genes.
#
# Tolerances. The stated SD (Tables 1 and 2) or SEM (body weight); otherwise 10%.
# Partial outcomes ("more than half", "one or two of three") are grading rules of this file, not of
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/sparc-372.yaml; grep -n -B3 -A25 '0218133' papers/manifest.yaml; python - <<'E'
import json
d=json.load(open('targets/sparc.json'))
def f(o):
    if isinstance(o,dict):
        if str(o.get('id')) in('372','SPARC:372') or '0218133' in json.dumps({k:v for k,v in o.items() if isinstance(v,(str,list)) and len(str(v))<3000}): print(json.dumps(o,indent=1)[:3000]); return
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
```

```
# Whether each paper SPARC:372 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: sparc
  id: '372'
date: '2026-12-26'
papers:
- doi: 10.1371/journal.pone.0218133
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: checks
  reason: The archive says the paper describes the dataset, and the paper names no dataset.
6232-    pdf: false
6233-    supplements: 1
6234-  sparc-372:
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR" && mkdir -p figs && cd figs && for i in 1 2 3 4 5; do curl -sL -m 60 -o g$i.png -w "$i %{http_code} %{size_download} %{content_type}\n" "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0218133.g00$i"; done; curl -sL -m 60 -o e.zip -w "%{http_code} %{size_download}\n" "https://europepmc.org/articles/PMC6564003/bin/pone.0218133.g001.jpg"; file *
```

Result: the fetched text is not kept.

**Agent**

My lookup of the dataset's title also printed part of its file list: names only, no contents. I'll disclose that in the claims file. The publisher did serve the figures, so I'll read those next.

**Agent calls Bash**

```bash
sed -n '85,330p' claims/bayles-2018.yaml
```

```
statistics:
  - {p: 0.001, p_relation: "<", n: not stated for this comparison; 6 male and 6 female mice in the study}
  expected:
  - {quantity: mean body weight of females, value: 22.8, tolerance: 0.3, unit: g}
  - {quantity: mean body weight of males, value: 29.0, tolerance: 0.5, unit: g}
  criterion: Reproduced when both means are within tolerance (the paper's SEM) and males are heavier
    at p < 0.001. The test is not named (O4). It is also open which animals are meant, (a) the
    sequenced set or (b) all animals including the second set used for neurochemistry.
- id: rnaseq-depth-and-mapping
  statement: Sequencing gave on average 60 M reads per sample, of which 82% mapped to unique
    transcripts and 11% to multiple sites.
  source: Methods, Bioinformatics, paragraph 1
  quote: Raw RNAseq data consisted of an average of 60 M reads per sample, and 82% of reads mapped to
    unique transcripts and 11% mapped to multiple sites
  expected:
  - {quantity: mean reads per sample, value: 60, tolerance: 6, unit: million reads}
  - {quantity: reads mapped uniquely, value: 82, tolerance: 8.2, unit: "%"}
  - {quantity: reads mapped to multiple sites, value: 11, tolerance: 1.1, unit: "%"}
  criterion: Means over samples from the STAR alignment (Methods, Bioinformatics, paragraph 1). The
    paper does not say whether the average is over (a) the 12 stellate samples or (b) these and the
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/figs" && (python3 -I -c "
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
for i in (1,3,4,5):
    im=Image.open(f'g{i}.png').convert('RGB'); im.thumbnail((1800,1800)); im.save(f'v{i}.png')
" || which convert magick); pwd; ls
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
/tmp/claude-1001/figs
e.zip
g1.png
g2.png
g3.png
g4.png
g5.png
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g1.png"
}
```

Result: no output.

## Prompt

[Image: original 4362x3616, displayed at 2000x1658. Multiply coordinates by 2.18 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g3.png"
}
```

Result: no output.

**Message**

[Image: original 3892x4551, displayed at 1710x2000. Multiply coordinates by 2.28 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g4.png"
}
```

Result: no output.

**Message**

[Image: original 3904x4465, displayed at 1749x2000. Multiply coordinates by 2.23 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g5.png"
}
```

Result: no output.

**Message**

[Image: original 2400x1978, displayed at 2000x1648. Multiply coordinates by 1.20 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd "$TMPDIR/figs"; for s in 001 002; do curl -sL -m 60 -o t$s.png -w "%{http_code} %{size_download} %{content_type}\n" "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0218133.t$s"; done; curl -sL -m 60 -o art.pdf -w "%{http_code} %{size_download} %{content_type}\n" "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0218133&type=printable"
```

**Agent calls Bash**

```bash
sed -n '330,700p' claims/bayles-2018.yaml
```

Result: the fetched text is not kept.

```
quote: there was significantly more expression of Ntng1 (Netrin G1), Tcfl5 (Cha), Ret (Ret) and Kcnn4 (K
    Ca 3.1) in male mice
  statistics:
  - {about: each of the four genes (the level per gene is in the figure image only), test: Student's t-test, p: 0.05, p_relation: "<", n: 6 male and 6 female}
  criterion: As fig3-qpcr-higher-in-females. Reproduced when all four genes are higher in males at p <
    0.05 under one reading of O5; partially reproduced when one to three are.
- id: fig3-th-no-sex-difference
  statement: Th expression relative to Gapdh did not differ between the sexes by qPCR and served as a
    negative control.
  source: Figure 3; Results, paragraph 4
  quote: While Th expression relative to Gapdh served as an effective negative control for sex differences
  criterion: A claim of absence, judged on the paper's test, Student's t-test on the ratio to Gapdh in
    left stellate, 6 M and 6 F (Methods, Statistics; Figure 3 legend), threshold p < 0.05. The ratio
    is the quantity plotted and is used for the outcome; delta Ct (O5) is a variant. Reproduced when
    p is not below 0.05. The size of the difference is given either way.
- id: discussion-tcfl5-twofold-male
  statement: Tcfl5 mRNA was more than twice as high in the stellate ganglia of males as of females.
  source: Discussion, paragraph 6; Figure 3
  quote: we saw more than twice as much Tcfl5 mRNA expression in the stellate ganglia of male mice
  criterion: Ratio of the male mean to the female mean of Tcfl5 relative to Gapdh, in left stellate by
[... 236 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/t001.png"
}
```

Result: no output.

**Message**

[Image: original 2250x446, displayed at 2000x396. Multiply coordinates by 1.13 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/t002.png"
}
```

Result: no output.

**Message**

[Image: original 2250x2538, displayed at 1773x2000. Multiply coordinates by 1.27 to map to original image.]

**Agent calls Bash**

```bash
python3 - <<'E'
import re,glob
t=open(glob.glob('paper/*.txt')[0]).read()
s=t.split('### Sheet S1 Top 100 F v M')[1].split('#####')[0]
r=[l.split(',') for l in s.splitlines() if l.startswith('ENSR')]
m=[x[1] for x in r];f=[x[5] for x in r]
print(len(r),len(set(m)&set(f)),set(m)^set(f))
for g in 'Slc6a2 Dbh Th Slc18a2 Ntrk1 Ngfr Npy Chrna3 Ache Maoa Ddc'.split(): print(g,g in m and m.index(g)+1,g in f and f.index(g)+1)
b=t.split('FDR adjusted p-value\n',1)[1].split('Genes that are the most')[0]
v=[x for x in b.split('\n') if x.strip()]
R=[v[i:i+5] for i in range(0,len(v),5)]
print(len(R),sum(float(x[2])>0 for x in R),sum(float(x[2])<0 for x in R),sum(x[1] in 'XY' for x in R))
for x in R:
  if x[1] in 'XY': continue
print([ (i+1,x[0]) for i,x in enumerate(R) if x[1] in 'XY'])
for x in R: print("  - {quantity: %s log2FC (male over female), value: %s, tolerance: %.3g, unit: log2}"%(x[0].replace(' ',''),x[2],abs(float(x[2]))*.1))
E
which pdftotext; python3 -c "import fitz"
```

Result: not kept, because it reads the paper's text.

**Agent**

The figures and tables are read, and Table 1's row labels contradict the text, so I'll record that. Writing the claims file now.

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'PY'
import re,glob
t=open(glob.glob('paper/*.txt')[0]).read()
b=t.split('FDR adjusted p-value\n',1)[1].split('Genes that are the most')[0]
v=[x for x in b.split('\n') if x.strip()]
R=[v[i:i+5] for i in range(0,len(v),5)]
assert len(R)==42
tab='\n'.join("  - {quantity: %s log2FC (male over female), value: %s, tolerance: %.3g, unit: log2}"%(x[0].replace(' ',''),x[2],abs(float(x[2]))*.1) for x in R)
names=', '.join(x[0].replace(' ','') for x in R)
import textwrap
names=textwrap.fill(names,95,subsequent_indent='    ')
s=open(__import__('sys').argv[1]).read().replace('@@TAB@@',tab).replace('@@NAMES@@',names)
open('claims/bayles-2019.yaml','w').write(s)
PY
cat > $TMPDIR/src.yaml <<'EOF'
# Claims for Bayles et al. (2019), PLoS ONE, doi:10.1371/journal.pone.0218133, "Sex differences in
# sympathetic gene expression and cardiac neurochemistry in Wistar Kyoto rats", on SPARC dataset 372.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by Europe PMC (PMC6564003, open access JATS,
# flattened), main text, Methods, Tables 1 to 3 and legends; of the supplement, the text of S1 to S10
# Figs and S1 Table (100 most expressed genes per sex). The images of Figures 1 to 5 and of Tables 1
# and 2 were not supplied under paper/ and were viewed at the publisher's site (journals.plos.org).
# Asterisks per gene or region, and values marked "read from the figure", come from those images.
# Not read:
#   S2 Table (raw counts, normalized CPM and statistics of all genes), which was not supplied. It
#   holds data and results; no method is said to be there. The numbers used below are in the main text.
#   S3 Table (the values behind S1 to S8 Figs), supplied but named only in the text and not opened.
# Of the dataset, the title and DOI were seen. The registry's own listing (targets/sparc.json) also
# printed the names of its first files when the title was looked up. No file was opened, and no
# criterion uses those names.
#
# Code. The paper links to no analysis code. It names its tools (Trimmomatic, STAR v020201 in two-pass
# mode, featureCounts v1.6.0, RNA-SeQC v1.1.8.1, R, TMM, voom, limma, Microsoft Excel, GraphPad Prism
# v6).
#
# Data the paper used. Wistar Kyoto rats, male and female, 16 to 18 weeks old.
#   RNA-seq. Right stellate ganglion of 5 males and 7 females, 12 libraries, 2 lanes of 6 samples.
#   Raw reads are in SRA PRJNA505849.
#   qPCR. TaqMan assays relative to Gapdh for Th, Ret, Hpca, Penk, Nr4a2, Htr2b, Htr3b and Egr1 (and
#   Slc18a1, plotted but with no assay listed), in right stellate and right SCG, 6 M and 6 F.
#   Neurochemistry, in a second set of animals, n = 6 per sex (5 for the female right atrium). NE, DHPG,
#   dopamine and DOPAC by HPLC, ACh by mass spectrometry, in atria, right ventricle, and base, mid and
#   apex of the left ventricle (pmol/mg), and in left and right stellate ganglia.
#   Western blots of TH and GAPDH in base and apex of the left ventricle, 6 M and 6 F.
#
# Expression pipeline, common to the RNA-seq criteria (Methods, Bioinformatics, paragraphs 1 to 3).
#   Strand-specific gene counts from STAR and featureCounts (Rnor_6, Ensembl release 92), multi-mapping
#   reads shared fractionally. A gene is kept when it exceeds 0.3 CPM in at least 5 samples. TMM
#   normalization, voom, limma gene-wise linear models comparing the sexes, empirical Bayes moderation,
#   FDR adjustment. Positive log2FC is higher in males (Table 2 legend).
#
# Details the paper leaves open, for every claim that uses them. Each is a deviation to record.
#   O1 Model terms. The Methods name only the sexes in the model. Sequencing lane is shown in Figure 2
#      and is not said to be a covariate. The model with sex alone is used; sex plus lane is a variant.
#   O2 FDR method. Named by reference only. Benjamini-Hochberg, the limma default, is used. Table 2
#      agrees with it over 15977 genes (Eif2s3y, 5.5E-14 x 15977 / 2 = 4.4E-10).
#   O3 Student or Welch. Statistics gives Student's t-test for qPCR and Welch's correction for "two
#      data sets with unequal variances", with no rule for calling variances unequal and no list of where
#      it was applied. The readings are (a) Student; (b) Welch; (c) Welch only where an F test of the two
#      variances has p < 0.05, else Student. The F test is what Prism reports beside a t-test; the paper
#      does not name it. For claims of absence, Student's test decides and Welch's is a variant.
#      Two-sided tests are a standard choice; the paper does not say.
#   O4 Scale of the qPCR test. Figures 3 and 4 plot the ratio to Gapdh; the scale tested is not given.
#      The readings are (a) the ratio, 2 to the power of minus delta Ct; (b) delta Ct. For claims of
#      absence, the ratio decides and delta Ct is a variant.
#   O5 Two-way ANOVA (Figure 1B). Statistics says "with repeated measures, with p values adjusted for
#      multiple comparisons". Region is read as the repeated factor within a heart and sex as the factor
#      between hearts. The adjustment is not named. The readings are (a) Sidak and (b) Bonferroni, over
#      the four comparisons of sex within a region, with the pooled error of the ANOVA, as in Prism.
#   O6 The female right atrium has n = 5 with no reason given. All values present are used.
#   O7 Western blots. The Methods have no section on them. The antibodies, the densitometry (software,
#      background, which of the TH bands) and the test are not given anywhere in the paper.
#
# Inconsistencies in the paper.
#   (1) Table 1 labels its rows "Female Male" in that order, but the Results and the legend say DOPAC is
#       higher and NE:DA lower in the female left ganglion, which fits only if the first value of each
#       left pair is the male one. The left values are read that way, by the text. The right pairs
#       cannot be settled, and both orders are named where they matter.
#   (2) Table 1 gives pmol/mg, but "Ganglia were homogenized without weighing" (Methods, HPLC). The
#       values may be per ganglion. The numbers are compared under either unit.
#   (3) The legend of Table 1 says "left atria" where the Results say left stellate ganglia.
#   (4) qPCR is said to use the sequenced ganglia (5 M, 7 F), but Figure 3 has n = 6 M and 6 F.
#   (5) The Results say NE was higher in "all regions of the heart"; Figure 1C has no asterisk for the
#       left atrium. See ne-higher-every-region.
#   (6) Nr4a2 is in bold in Table 2 as "confirmed by qPCR", but has no asterisk in Figure 3 and is not in
#       the Results' list of confirmed genes. See fig3-nr4a2-not-significant.
#   (7) Hpca, Egr1 and Htr2b are said to be in Table 2 ("top 50"), which has 42 genes and none of these.
#   (8) S6 Fig includes Htr3b, which Table 2 lists as different between the sexes, while the Results say no
#       gene of S1 to S8 Figs differs. See neurotransmission-genes-no-difference.
#   (9) Figure 5B is said to show SEM; the bars match the SD of the points plotted.
#
# Tolerances. The stated SEM where there is one; otherwise 10%. Partial outcomes are grading rules of
# this file, not of the paper.
schema_version: 2
paper: doi:10.1371/journal.pone.0218133
claims:
- id: body-weight-sex
  statement: Male rats were heavier than female rats of the same age (317 against 198.3 g).
  source: Methods, Animals
  quote: "Male rats were consistently heavier than female rats (Mean ± SEM: 198.3 ± 2.6 g for females and
    317 ± 8.9 g for males, p<0.001)"
  statistics:
  - {p: 0.001, p_relation: "<"}
  expected:
  - {quantity: mean body weight of females, value: 198.3, tolerance: 2.6, unit: g}
  - {quantity: mean body weight of males, value: 317, tolerance: 8.9, unit: g}
  criterion: Reproduced when both means are within tolerance (the paper's SEM) and males are heavier at p <
    0.001. The test is not named for this comparison; the t-test of Statistics is used under the readings
    of O3. It is also open which animals are meant, (a) the set used for RNA, (b) the set used for
    neurochemistry or (c) both. Reproduced if it holds under one.
- id: rnaseq-depth-and-mapping
  statement: Sequencing gave on average 74 M reads per sample, with 94% mapping to the reference genome.
  source: Methods, Bioinformatics, paragraph 1
  quote: Raw RNA-seq data consisted of an average of 74M reads per sample with 94% mapping to the reference
    genome
  expected:
  - {quantity: mean reads per sample, value: 74, tolerance: 7.4, unit: million reads}
  - {quantity: reads mapped to the genome, value: 94, tolerance: 9.4, unit: "%"}
  criterion: Means over the 12 samples from the STAR alignment (Methods, Bioinformatics, paragraph 1). Reads are
    paired-end (Methods, RNA-seq), and the paper does not say whether "reads" counts (a) read pairs or (b)
    single reads. Mapping is read as (i) uniquely mapped or (ii) uniquely and multiply mapped.
    Reproduced when both values are within tolerance under one combination.
- id: gene-filter-count
  statement: 15977 genes were retained after genes with extremely low counts were removed.
  source: Methods, Bioinformatics, paragraph 2
  quote: 15977 genes were retained after extreme low count filtering
  expected:
  - {quantity: genes retained, value: 15977, tolerance: 1597.7, unit: genes}
  criterion: A gene is kept when it has more than 0.3 CPM in at least 5 of the 12 samples (Methods,
    Bioinformatics, paragraph 2). CPM is taken from raw library sizes, as the filter precedes
    normalization. The paper says 0.3 CPM is a count of 7 to 8 in the smallest library, which checks the
    library sizes. The exact difference is reported, as the same counts and rule should give
    the same number.
- id: fig1b-ne-higher-female-ventricles
  statement: NE concentration was higher in females than in males in the right ventricle and in the base, mid
    and apex of the left ventricle.
  source: Figure 1B and legend; Results, paragraph 1
  quote: NE concentrations were higher in females than males in all areas of both the left and right ventricle
  statistics:
  - {about: right ventricle, test: two-way ANOVA with repeated measures, p: 0.01, p_relation: "<", corrected: multiple comparisons (method not named), n: 6 per sex}
  - {about: left ventricle base, test: two-way ANOVA with repeated measures, p: 0.01, p_relation: "<", corrected: multiple comparisons (method not named), n: 6 per sex}
  - {about: left ventricle mid, test: two-way ANOVA with repeated measures, p: 0.05, p_relation: "<", corrected: multiple comparisons (method not named), n: 6 per sex}
  - {about: left ventricle apex, test: two-way ANOVA with repeated measures, p: 0.05, p_relation: "<", corrected: multiple comparisons (method not named), n: 6 per sex}
  criterion: NE in pmol/mg per heart and region, two-way ANOVA with repeated measures on sex and the four
    regions, then females against males within each region with adjusted p (Statistics; Figure 1 legend;
    O5). Reproduced when females are higher at adjusted p < 0.05 in all four regions under one reading of
    O5; partially reproduced when they are in two or three. The means are reported beside those read from
    the figure (male and female, about 7.4 and 9.4 in the right ventricle, 4.3 and 6.1 base, 3.6 and 5.1
    mid, 3.2 and 5.0 apex), unjudged.
- id: fig1b-base-to-apex-gradient
  statement: NE concentration differed between regions of the ventricles, falling from base to apex.
  source: Results, paragraph 1; Figure 1B and legend
  quote: A base to apex gradient in NE concentration is a well-established feature of cardiac physiology [ 27 ]
    and our data confirmed this gradient for WKY rats (region-specific differences p<0.0001)
  statistics:
  - {about: difference between regions of the ventricle, test: two-way ANOVA with repeated measures, p: 0.0001, p_relation: "<", n: 6 per sex}
  criterion: The main effect of region in the ANOVA of fig1b-ne-higher-female-ventricles (O5). The regions
    entered are read as (a) right ventricle, base, mid and apex, as plotted, or (b) the three of the left
    ventricle, which form the gradient. The gradient is judged on the order of the means, base above mid
    above apex, over both sexes. Reproduced when the region effect has p < 0.0001 under one reading and
    the order holds; partially reproduced when only one does. The order within each sex is reported.
- id: fig1c-right-atrium-ne-ach
  statement: NE and ACh concentrations were both higher in the right atria of females than of males.
  source: Figure 1C and legend; Results, paragraph 1
  quote: Both NE and ACh were higher in the right atria of female rats compared to males
  statistics:
  - {about: NE in the right atrium, test: unpaired t-test, p: 0.01, p_relation: "<", n: 6 male and 5 female}
  - {about: ACh in the right atrium, test: unpaired t-test, p: 0.05, p_relation: "<", n: 6 male and 5 female}
  criterion: Per-animal pmol/mg in the right atrium, females against males, unpaired t-test (Figure 1 legend) at
    p < 0.05 under the readings of O3. Reproduced when both are higher in females under one reading;
    partially reproduced when one is. The means are reported beside those read from the figure (male and
    female, about 25 and 32 for NE, 8.4 and 10.5 for ACh), unjudged.
- id: fig1c-ne-ach-ratio-unchanged
  statement: The ratio of NE to ACh in the right atrium did not differ between the sexes.
  source: Figure 1C and legend
  quote: Both NE and ACh were higher in the right atria of female rats compared to males, while the ratio of NE
    to ACh did not change
  criterion: A claim of absence, judged on the paper's test, an unpaired t-test (Figure 1 legend; O3) of NE divided
    by ACh for each right atrium, 6 males and 5 females, threshold p < 0.05. Reproduced when p is not below
    0.05; not reproduced when it is. The two means are given either way (about 3.0 and 3.1 in the figure).
- id: ne-higher-every-region
  statement: NE concentration was higher in females than in males across all regions of the heart, the left
    atrium included.
  source: Results, paragraph 1; Figure 1B and 1C; also Introduction, paragraph 3
  quote: a higher concentration of NE was observed across all regions of the heart in females compared to males
  depends_on:
  - fig1b-ne-higher-female-ventricles
  - fig1c-right-atrium-ne-ach
  criterion: The sentence says "higher" and not "significantly higher", and Figure 1C shows no asterisk for the
    left atrium (about 14 in males and 16 in females). It is judged on direction. Reproduced when the
    female mean exceeds the male mean in all six regions (left atrium, right atrium, right ventricle, base,
    mid, apex). The unpaired t-test for the left atrium (Figure 1 legend; O3) is reported, and is
    expected from the figure not to reach p < 0.05. The Discussion (paragraph 2) does say "significantly
    higher NE throughout the heart"; that stronger reading is shown and does not decide the outcome.
- id: heart-no-dhpg
  statement: The NE metabolite DHPG was not detectable in any of the heart samples.
  source: Results, paragraph 1; also Discussion, paragraph 4
  quote: the NE metabolite DHPG was not detectable in any of the rat heart tissue samples
  criterion: Reproduced when no heart sample has a DHPG value above zero or above a detection limit stated with the
    data; an entry marked as not detected counts as below it. The paper gives no limit. If the dataset
    has chromatograms, the paper's own check is for a peak at or near 3.2 minutes, where DHPG standards
    eluted (Discussion, paragraph 4). If the dataset has no DHPG entry for the heart, its absence alone is not a test.
- id: table1-left-stellate-dopac-ratio
  statement: In the left stellate ganglion, females had higher DOPAC and a lower NE to dopamine ratio than males.
  source: Results, paragraph 2; Table 1
  quote: The dopamine metabolite DOPAC was significantly higher in left female stellate ganglia compared to
    males, and female left stellates also had a significantly lower NE to dopamine ratio than male left
    stellates
  statistics:
  - {about: DOPAC in the left stellate, test: Student's t-test, p: 0.05, p_relation: "<", n: 6 per sex}
  - {about: NE to dopamine ratio in the left stellate, test: Student's t-test, p: 0.01, p_relation: "<", n: 6 per sex}
  expected:
  - {quantity: DOPAC in the left stellate of males, value: 10.4, tolerance: 1.5, unit: pmol/mg as printed}
  - {quantity: DOPAC in the left stellate of females, value: 15.2, tolerance: 1.1, unit: pmol/mg as printed}
  - {quantity: NE to dopamine ratio in the left stellate of males, value: 17.1, tolerance: 0.7, unit: ratio}
  - {quantity: NE to dopamine ratio in the left stellate of females, value: 13.3, tolerance: 0.6, unit: ratio}
  criterion: Per-animal values, Student's t-test (Table 1 legend), p < 0.05. The sexes are assigned to the printed
    values by the text and not by the row labels (header, inconsistency 1), and the unit is open
    (inconsistency 2). The ratio is taken per animal, then averaged, as its SEM implies. Reproduced when
    the four means are within tolerance (the SEM of Table 1), DOPAC is higher and the ratio lower in
    females, each at p < 0.05; partially reproduced when one of the two differences holds.
- id: table1-stellate-no-other-differences
  statement: NE and dopamine in the stellate ganglia did not differ between the sexes on either side, and in the
    right ganglion neither did DOPAC or the NE to dopamine ratio.
  source: Results, paragraph 2; Table 1 and legend
  quote: Both NE and dopamine were detected in rat stellates, with similar levels in male and female ganglia (
    Table 1 ) ... Male and female right stellate ganglia exhibited similar levels of all detected
    catecholamines and their metabolites
  expected:
  - {quantity: NE in the left stellate of males, value: 185.9, tolerance: 31.8, unit: pmol/mg as printed}
  - {quantity: NE in the left stellate of females, value: 204.8, tolerance: 21.4, unit: pmol/mg as printed}
  - {quantity: dopamine in the left stellate of males, value: 10.9, tolerance: 1.8, unit: pmol/mg as printed}
  - {quantity: dopamine in the left stellate of females, value: 15.6, tolerance: 1.7, unit: pmol/mg as printed}
  criterion: A claim of absence, judged on Student's t-test (Table 1 legend), threshold p < 0.05, for six
    comparisons, NE and dopamine on the left, and NE, dopamine, DOPAC and the ratio on the right. Reproduced
    when none has p < 0.05; not reproduced when any does. The size of each difference and the agreement of the
    means with Table 1 (tolerance, its SEM) are given either way. The left values follow the text's order
    of the sexes (header, inconsistency 1). The right pairs are printed as NE 232.2 ± 7.9 and 210.9 ±
    10.4, dopamine 20.1 ± 2.6 and 17.5 ± 0.5, DOPAC 17.3 ± 4.3 and 11.4 ± 0.7, ratio 12.4 ± 1.3 and 12.2
    ± 0.9; they are compared as (a) male then female, the order the left row needs, and (b) female then
    male, the printed label.
- id: stellate-no-dhpg
  statement: DHPG was not detected in the stellate ganglia.
  source: Table 1, legend; also Discussion, paragraph 4 ("any of the rat tissue tested")
  quote: Norepinephrine (NE) and Dopamine (DA) concentrations were not different between the sexes, and the NE
    metabolite DHPG was not detected
  criterion: As heart-no-dhpg, for the stellate samples of both sides.
- id: fig2-mds-separates-sexes
  statement: Multidimensional scaling of the expression profiles clearly separates male from female stellate
    samples.
  source: Figure 2 and legend; Results, paragraph 3
  quote: MDS plot over 2 dimensions highlighting clear separation of sexes
  criterion: MDS of the log-CPM values of the 12 samples in two dimensions, distances approximating log2 fold
    changes (Figure 2 legend). The paper gives no measure of separation. The literal reading is used, that a
    straight line in the plot puts all males on one side and all females on the other. The genes behind the
    distances are not given. The readings are (a) limma plotMDS with its default of the 500 genes with the
    largest differences per pair, as limma is the package used; (b) all retained genes. Reproduced when
    such a line exists under one. Whether dimension 1 alone separates the sexes, as in the figure, is
    reported.
- id: sympathetic-genes-highly-expressed
  statement: Genes associated with sympathetic neurotransmission were among the most highly expressed genes in the
    right stellate ganglion.
  source: Results, paragraph 3; S1 Fig; S1 Table
  quote: Genes associated with sympathetic neurotransmission were among the most highly expressed genes
  criterion: The sentence names no genes and no cut. The genes used are the catecholaminergic ones the paragraph
    goes on to name (Th, Dbh, Slc18a2, Slc6a2), and the cut is the top 100 per sex, the only list of highly
    expressed genes the paper gives (S1 Table), on mean normalized CPM. Reproduced when all four are in the
    top 100 of both sexes; partially reproduced when two or three are. The outcome rests on this reading.
    The ranks of the other genes of S1 Fig are reported, unjudged.
- id: top100-genes-same-in-sexes
  statement: The 100 most highly expressed genes were almost identical in males and females (99 shared, counted
    from S1 Table).
  source: Results, paragraph 3; S1 Table
  quote: the top 100 most highly expressed genes were almost identical in males and females
  expected:
  - {quantity: genes in the top 100 of both sexes (counted from S1 Table), value: 99, tolerance: 9.9, unit: genes}
  criterion: The 100 genes with the highest average expression in each sex and the number in both lists. S1 Table
    gives averages on a CPM scale, so mean normalized CPM is used. It does not say whether that is (a)
    TMM-normalized CPM or (b) CPM from raw library sizes. Reproduced when the overlap is within tolerance
    under one. The ranks and averages are compared with S1 Table and reported.
- id: catecholaminergic-genes-no-difference
  statement: Expression of the catecholaminergic genes Th, Dbh, Slc18a2 and Slc6a2 did not differ between male and
    female stellate ganglia.
  source: Results, paragraph 3; also Discussion, paragraph 3
  quote: No significant differences were detected in the expression of catecholaminergic genes such as Th
    (tyrosine hydroxylase), Dbh (dopamine beta hydroxylase), Slc18a2 (vesicular monoamine transporter 2), or
    Slc6a2 (norepinephrine transporter)
  depends_on:
  - gene-filter-count
  criterion: A claim of absence, judged on the paper's expression test, limma with voom at FDR adjusted p < 0.05
    (Methods, Bioinformatics, paragraph 3; Results, paragraph 3; O1, O2). Reproduced when none of the four has
    FDR adjusted p < 0.05; not reproduced when any does. The log2FC and unadjusted p of each are given either
    way.
- id: neurotransmission-genes-no-difference
  statement: The other genes associated with neurotransmission shown in S1 to S8 Figs did not differ between the
    sexes.
  source: Results, paragraph 3; S1 to S8 Figs; also Discussion, paragraph 3
  quote: No significant differences were detected in the expression of catecholaminergic genes ... or other genes
    associated with neurotransmission ( S1 – S8 Figs, S2 Table )
  depends_on:
  - gene-filter-count
  criterion: A claim of absence, judged on the test of catecholaminergic-genes-no-difference for every gene labelled
    in S1 to S8 Figs that passes the filter. Reproduced when none has FDR adjusted p < 0.05; not reproduced
    when any does. The paper's own Table 2 lists one of these genes, Htr3b (S6 Fig), at FDR adjusted p =
    2.9E-02, so the sentence as written conflicts with the table. The result without Htr3b is shown as
    a variant, as is the narrower set of the Discussion (genes for "synthesis, storage, release, reuptake
    and metabolism of NE").
- id: vmat1-low-vmat2-high
  statement: Slc18a1 (VMAT1) trended higher in female stellate but was near the limit of detection (3.5 CPM), whereas
    Slc18a2 (VMAT2) was expressed at similarly high levels in both sexes (1600 CPM).
  source: Discussion, paragraph 3
  quote: Although expression of the VMAT1 gene trended toward an increase in female stellate, it's unlikely that
    this contributed to the difference in cardiac NE since its expression was near the limit of detection
    (3.5 CPM) whereas VMAT2, the major neuronal vesicular monoamine transporter, was expressed at similarly
    high levels (1600 CPM) in male and female ganglia
  expected:
  - {quantity: Slc18a1 mean expression, value: 3.5, tolerance: 0.35, unit: CPM}
  - {quantity: Slc18a2 mean expression, value: 1600, tolerance: 160, unit: CPM}
  criterion: Mean normalized CPM from the RNA-seq. The samples behind 3.5 CPM are not given. The readings are the
    mean over (a) all 12 samples or (b) the females, the sex the sentence speaks of. For Slc18a2, each sex's
    mean must be within tolerance. The trend is judged on direction only, Slc18a1 higher in females by
    RNA-seq, as the paper gives no test for it; the qPCR of Figure 3, where Slc18a1 is higher in females
    without an asterisk, is reported. Reproduced when both values and the direction hold under one reading;
    partially reproduced when the values hold and the direction does not.
- id: de-counts-fdr05
  statement: At FDR adjusted p < 0.05, 22 genes were more highly expressed in males and 20 in females.
  source: Results, paragraph 3; Table 2
  quote: Differential expression analysis identified 22 genes more highly expressed in males, and 20 genes more
    highly expressed in females with FDR-adjusted p < 0.05
  depends_on:
  - gene-filter-count
  expected:
  - {quantity: genes higher in males at FDR < 0.05, value: 22, tolerance: 2.2, unit: genes}
  - {quantity: genes higher in females at FDR < 0.05, value: 20, tolerance: 2, unit: genes}
  criterion: limma with voom on the 12 samples, sexes compared, FDR adjusted (Methods, Bioinformatics, paragraph 3;
    O1, O2). Reproduced when both counts are within tolerance.
- id: table2-gene-list
  statement: The 42 genes that differ between the sexes at FDR adjusted p < 0.05 are those of Table 2, with its
    log2 fold changes. They are @@NAMES@@.
  source: Table 2
  inferred: The gene names and values are in Table 2; the Results state only the counts and cite the table.
  statistics:
  - {about: Eif2s3y, test: limma moderated test, p: 4.4e-10, corrected: FDR, n: 5 male and 7 female}
  - {about: Penk, test: limma moderated test, p: 4.7e-03, corrected: FDR, n: 5 male and 7 female}
  - {about: Nr4a2, test: limma moderated test, p: 2.6e-02, corrected: FDR, n: 5 male and 7 female}
  - {about: Htr3b, test: limma moderated test, p: 2.9e-02, corrected: FDR, n: 5 male and 7 female}
  - {about: Nt5dc2 (the last gene listed), test: limma moderated test, p: 4.9e-02, corrected: FDR, n: 5 male and 7 female}
  depends_on:
  - de-counts-fdr05
  expected:
@@TAB@@
  criterion: The analysis of de-counts-fdr05. Reproduced when at least 38 of the 42 listed genes (90%, from the 10%
    rule) have FDR adjusted p < 0.05 and the 42 values are within tolerance; partially reproduced when the
    genes agree and some values do not. "Ddx3" on chromosome Y and "Eif2s3" on X are matched by name as
    printed and by chromosome, as other annotations call them Ddx3y and Eif2s3x.
- id: table2-sex-chromosomes-and-autosomes
  statement: The most differentially expressed genes were on the sex chromosomes, and autosomal genes also differed
    between the sexes.
  source: Table 2, legend
  quote: The most highly differentially expressed genes were located on the sex chromosomes, however autosomal genes
    were also significantly different between the sexes
  depends_on:
  - de-counts-fdr05
  expected:
  - {quantity: genes at FDR < 0.05 on chromosome X or Y (counted from Table 2), value: 16, tolerance: 1.6, unit: genes}
  - {quantity: genes at FDR < 0.05 on autosomes (counted from Table 2), value: 26, tolerance: 2.6, unit: genes}
  criterion: Genes at FDR adjusted p < 0.05 sorted by that p-value, as in Table 2, with chromosomes from Ensembl
    release 92 (Methods) or the dataset's own table. "Most highly differentially expressed" is read as the
    first twelve rows of Table 2, all on X or Y, before the first autosomal gene in row 13. Reproduced when
    the twelve smallest p-values are all on X or Y and both counts are within tolerance; partially reproduced
    when only one part holds.
- id: autosomal-fold-differences-small
  statement: The fold difference between the sexes was small for some differentially expressed genes, particularly
    those on autosomes.
  source: Results, paragraph 3; Table 2
  quote: the scale of fold difference between the sexes was small for some of the genes, particularly the ones on
    autosomes
  depends_on:
  - de-counts-fdr05
  expected:
  - {quantity: largest absolute log2FC among autosomal genes at FDR < 0.05 (Adgrf4 in Table 2), value: 1.01, tolerance: 0.101, unit: log2}
  criterion: The paper does not define "small". The size is taken from Table 2, where no autosomal gene exceeds an
    absolute log2FC of 1.01 while genes on X and Y reach 11.28. Reproduced when the largest autosomal value is
    within tolerance or below it.
- id: no-pathway-enrichment
  statement: The differentially expressed genes showed no significant pathway enrichment.
  source: Results, paragraph 3
  quote: Differentially expressed genes were dispersed across many gene families, with no significant pathway
    enrichment observed after Panther v13[ 29 ] and DAVID gene ontology analysis[ 30 ]
  data: with_inputs
  depends_on:
  - de-counts-fdr05
  criterion: A claim of absence on tests the paper names (Panther v13, DAVID) but does not describe. The gene list
    is read as the 42 genes at FDR adjusted p < 0.05. The background, the annotation sets, the correction and
    the threshold are not given and no result is shown. As absence is judged on the paper's own test, the claim
    is methods_underspecified unless those are found. A Panther and a DAVID test on the 42 genes may be
    shown, unjudged.
- id: table3-overlap-with-mouse
  statement: Of 12,289 genes compared between rat and mouse, very few showed a similar sex difference in the stellate
    ganglia of both. Table 3 lists four, Eif2s3y, Kdm5d, Kdm6a and Kdm5c.
  source: Results, paragraph 4; Table 3
  quote: There were 12,289 genes in common between the rat and mouse analysis ... very few genes exhibited similar
    sex-specific expression in stellate ganglia from both rat and mouse
  data: with_inputs
  statistics:
  - {about: Eif2s3y in rat, test: limma moderated test, p: 4.4e-10, corrected: FDR, n: 5 male and 7 female rats}
  - {about: Eif2s3y in mouse, test: limma moderated test, p: 2.3e-10, corrected: FDR}
  - {about: Kdm5c in rat, test: limma moderated test, p: 6.7e-03, corrected: FDR, n: 5 male and 7 female rats}
  - {about: Kdm5c in mouse, test: limma moderated test, p: 8.6e-04, corrected: FDR}
  depends_on:
  - de-counts-fdr05
  expected:
  - {quantity: genes in common between the rat and mouse analyses, value: 12289, tolerance: 1228.9, unit: genes}
  - {quantity: genes different between the sexes in both species, value: 4, tolerance: 0.4, unit: genes}
  - {quantity: Eif2s3y log2FC in mouse, value: 11.62, tolerance: 1.162, unit: log2}
  - {quantity: Kdm5d log2FC in mouse, value: 10.61, tolerance: 1.061, unit: log2}
  - {quantity: Kdm6a log2FC in mouse, value: -0.83, tolerance: 0.083, unit: log2}
  - {quantity: Kdm5c log2FC in mouse, value: -0.52, tolerance: 0.052, unit: log2}
  criterion: Genes matched by the same gene name in the two species, those without a counterpart or filtered out for
    low counts left out (Results, paragraph 4). A shared gene has FDR adjusted p < 0.05 in both and the same
    sign, which is the reading Table 3 supports. The mouse data are those of the authors' earlier study
    (ref 2). The mouse values of Table 3 differ from those that study printed (registry file
    claims/bayles-2018.yaml, Eif2s3y 11.16, Kdm5d 10.49, Kdm6a -0.79, Kdm5c -0.46), and this paper does not
    say how they were obtained. The readings are (a) the mouse results as published; (b) the mouse counts run
    through this paper's pipeline. Reproduced when the four genes are the shared ones and the count in
    common is within tolerance under one reading; the mouse values are compared and reported. Matching
    ignores case. X-linked Eif2s3 is named differently in the two annotations and so is not matched.
- id: top-genes-match-earlier-studies
  statement: The most highly expressed stellate genes match the most abundant genes of an earlier study of male rat
    stellates and of the authors' earlier mouse study.
  source: Discussion, paragraph 6
  quote: The most highly expressed stellate ganglion genes in the current study match the most abundant genes in the
    Bardsley study [ 8 , 9 ] and our earlier mouse study[ 2 ]
  data: with_inputs
  criterion: The paper gives no number of genes, measure or threshold for the match, and shows no comparison. The
    outside data are those of refs 8 and 9 (Wistar and SHR male rats) and ref 2 (mouse). No criterion can be
    taken from the paper, so the claim is methods_underspecified. If the outside lists are found, the overlap
    of the top 100 genes (S1 Table) may be shown, unjudged.
- id: fig3-qpcr-higher-in-males
  statement: By qPCR, Penk, Hpca and Htr3b were expressed more in the stellate ganglia of males than of females.
  source: Figure 3; Results, paragraph 5
  quote: PCR confirmed significantly higher expression of Penk , Hpca and Htr3b in the stellate ganglia of male rats
  statistics:
  - {about: Penk, test: Student's t-test, p: 0.05, p_relation: "<", n: 6 male and 6 female}
  - {about: Hpca, test: Student's t-test, p: 0.01, p_relation: "<", n: 6 male and 6 female}
  - {about: Htr3b, test: Student's t-test, p: 0.05, p_relation: "<", n: 6 male and 6 female}
  criterion: Expression as a ratio to Gapdh in right stellate, 6 M and 6 F (Figure 3 legend), t-test per gene
    (Statistics), p < 0.05. Reproduced when all three genes are higher in males at p < 0.05 under one reading of
    O3 and O4, the same for all genes; partially reproduced when one or two are.
- id: fig3-qpcr-higher-in-females
  statement: By qPCR, Egr1 and Htr2b were expressed more in the stellate ganglia of females than of males.
  source: Figure 3; Results, paragraph 5
  quote: and significantly higher expression of Egr1 and Htr2b in the stellate ganglia of female rats
  statistics:
  - {about: Egr1, test: Student's t-test, p: 0.05, p_relation: "<", n: 6 male and 6 female}
  - {about: Htr2b, test: Student's t-test, p: 0.01, p_relation: "<", n: 6 male and 6 female}
  criterion: As fig3-qpcr-higher-in-males. Reproduced when both genes are higher in females at p < 0.05 under one
    reading of O3 and O4; partially reproduced when one is.
- id: fig3-th-ret-similar
  statement: By qPCR, Th and Ret mRNA were similar in male and female stellate ganglia, as in the RNA-seq.
  source: Figure 3; Results, paragraph 5
  quote: Th and Ret mRNA were similar in both sexes confirming RNA-seq results
  criterion: A claim of absence, judged on the paper's test, Student's t-test on the ratio to Gapdh in right stellate,
    6 M and 6 F (Statistics; Figure 3 legend), threshold p < 0.05. Reproduced when neither gene has p < 0.05; not
    reproduced when either does. The size of each difference is given either way, with the RNA-seq log2FC and
    FDR adjusted p of both genes. Variants as in O3 and O4.
- id: fig3-nr4a2-not-significant
  statement: Nr4a2 (Nurr1), higher in females by RNA-seq, showed no significant sex difference by qPCR in the
    stellate.
  source: Figure 3 (panel Nurr1, no asterisk); Table 2
  inferred: Read from the image of Figure 3, where Nr4a2 is higher in females without an asterisk. No sentence states
    it, the Results leave Nr4a2 out of the confirmed genes, and Table 2 marks it in bold as confirmed by qPCR.
  criterion: A claim of absence, judged on Student's t-test on the ratio to Gapdh, 6 M and 6 F (Statistics; Figure 3
    legend), threshold p < 0.05. Reproduced when p is not below 0.05. The direction and size are given either
    way. Welch's test and delta Ct (O3, O4) are variants.
- id: qpcr-agrees-with-rnaseq
  statement: The qPCR and RNA-seq results were in strong agreement for the genes of interest.
  source: Figure 3, legend
  quote: There was strong agreement between RNA-seq and qPCR results for select genes of interest
  depends_on:
  - fig3-qpcr-higher-in-males
  - fig3-qpcr-higher-in-females
  criterion: The paper gives no measure of agreement. The reading used is that of its account in the Results, paragraph
    5, that genes chosen for a sex difference differ in the same direction by qPCR. For Penk, Hpca, Htr3b,
    Egr1, Htr2b and Nr4a2, the sign of the RNA-seq log2FC is compared with that of the qPCR difference.
    Reproduced when all six agree; partially reproduced when four or five do. The FDR adjusted p of each gene
    is reported, as only Penk, Htr3b and Nr4a2 are in Table 2. The outcome rests on this reading.
- id: fig4-scg-penk-htr3b
  statement: In the SCG, as in the stellate, Penk and Htr3b were lower in females than in males.
  source: Figure 4; Results, paragraph 6
  quote: The expression pattern of decreased Penk and Htr3b in female rats compared to males was conserved in stellate
    and the SCG
  statistics:
  - {about: Penk in the SCG, test: Student's t-test, p: 0.01, p_relation: "<", n: 6 male and 6 female}
  - {about: Htr3b in the SCG, test: Student's t-test, p: 0.05, p_relation: "<", n: 6 male and 6 female}
  criterion: Ratio to Gapdh in right SCG, 6 M and 6 F (Figure 4 legend), t-test per gene (Statistics), p < 0.05.
    Reproduced when both genes are lower in females at p < 0.05 under one reading of O3 and O4; partially
    reproduced when one is. The stellate half is judged in fig3-qpcr-higher-in-males.
- id: fig4-scg-no-difference-others
  statement: In the SCG, Hpca, Egr1 and Htr2b did not differ between the sexes.
  source: Figure 4; Results, paragraph 6
  quote: there was no significant difference between the sexes in the expression of Hpca , Egr1 , or Htr2b in the SCG
  criterion: A claim of absence, judged on Student's t-test on the ratio to Gapdh in right SCG, 6 M and 6 F
    (Statistics; Figure 4 legend), threshold p < 0.05. Reproduced when none of the three has p < 0.05; not
    reproduced when any does. The size of each difference is given either way. Th, Ret, Slc18a1 and Nr4a2,
    which also carry no asterisk in Figure 4, are reported. Variants as in O3 and O4.
- id: fig4-scg-higher-than-stellate
  statement: Relative to Gapdh, most of the genes were expressed at much higher levels in the SCG than in the stellate.
  source: Figure 4, legend
  quote: The gene expression levels of most genes were much higher relative to gapdh in the SCG compared to the stellate
  criterion: Mean ratio to Gapdh in right SCG divided by that in right stellate, for the nine genes of Figures 3 and 4,
    within each sex. The paper gives no test and no size for "much higher". It is judged on direction, as an
    assumption. Reproduced when more than half of the nine genes are higher in the SCG in both sexes. The
    ratios are reported (from about 1.7 for Hpca to about 30 for Penk in males, read from the figures).
- id: fig5-th-protein-no-difference
  statement: TH protein in the left ventricle, relative to GAPDH, did not differ between the sexes in the base, in the
    apex or in the average per heart.
  source: Figure 5; Results, paragraph 7; S9 and S10 Figs
  quote: There were no statistical differences in the TH levels of males compared to females in either the base or the
    apex of the left ventricle, nor was there a difference between sexes in the average TH content from each
    heart
  criterion: A claim of absence. TH divided by GAPDH of the same sample by densitometry, base and apex of 6 M and 6 F
    hearts, and the mean of the two per heart (Figure 5 legend). The test is not named; Student's t-test, the
    test Statistics gives for two groups, is used at p < 0.05 for each of the three comparisons, as an
    assumption, with Welch's as a variant. Reproduced when none has p < 0.05; not reproduced when any does. The
    means are given either way (per heart, about 0.51 in males and 0.38 in females in Figure 5B). If only
    images of the blots are available, the densitometry is open (O7), and the TH signal is read as (a) the
    main band or (b) both bands.
- id: sprague-dawley-no-sex-difference
  statement: In unoperated Sprague Dawley rats from an earlier study, cardiac NE did not differ between males and
    females.
  source: Discussion, paragraph 2
  quote: We did not observe significant male-female differences in cardiac NE content (LV Mid-wall, M 5.8±0.7 vs F
    6.8±0.4 pmol/mg, p = 0.3; RV, M 8.7±0.9 vs F 11.5±1.9 pmol/mg, p = 0.2)
  data: with_inputs
  statistics:
  - {about: NE in the left ventricle mid-wall, p: 0.3, n: 6 male and 4 female}
  - {about: NE in the right ventricle, p: 0.2, n: 6 male and 4 female}
  expected:
  - {quantity: NE in the left ventricle mid-wall of males, value: 5.8, tolerance: 0.7, unit: pmol/mg}
  - {quantity: NE in the left ventricle mid-wall of females, value: 6.8, tolerance: 0.4, unit: pmol/mg}
  - {quantity: NE in the right ventricle of males, value: 8.7, tolerance: 0.9, unit: pmol/mg}
  - {quantity: NE in the right ventricle of females, value: 11.5, tolerance: 1.9, unit: pmol/mg}
  criterion: A claim of absence on data of another study (ref 34), for which the paper names no deposit. The test is not
    named; Student's t-test is used at p < 0.05, with Welch's as a variant (O3). Reproduced when neither
    region has p < 0.05. The tolerance is the printed spread, read as the SEM. If the data of ref 34 cannot be
    found, the claim is data_missing.
EOF
python3 $TMPDIR/build.py $TMPDIR/src.yaml
python tools/claims_check.py claims/bayles-2019.yaml paper/*.txt
grep -n '—\|\brather\b' claims/bayles-2019.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/bayles-2019.yaml'))['claims']
ids={x['id'] for x in c}
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','expected','criterion')])
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
grep -n '2\.6E-02\|2\.9E-02\|4\.7E-03\|4\.9E-02\|6\.7E-03\|8\.6E-04' paper/*.txt | head -20; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/bayles-2019.yaml`: 35 claims, valid against the schema, with every quote found word for word. S2 Table was not supplied. I continued because no claim's numbers or methods rest on it.

The checker still exits non-zero on 5 p-values. It doesn't recognise the paper's `4.7E-03` style of printing. I confirmed all five by reading Tables 2 and 3.

**Text read**
- I read the version of record (Europe PMC, PMC6564003): main text, Methods, tables, the text of S1 to S10 Figs, and S1 Table.
- The images of Figures 1 to 5 and Tables 1 and 2 were not under `paper/`, so I viewed them on the PLOS site. The significance stars come from those images.
- The paper links to no analysis code.

**Counts**

| Field | Claims |
|---|---|
| Quote | 33 (the other 2 have an `inferred` note) |
| Statistics | 11 |
| Expected values | 13 |
| Criterion | 35 |

**Details left open, with the readings named**
- **RNA-seq model:** sex alone is used, with sequencing lane as a variant. The false discovery rate method is taken as Benjamini-Hochberg, which matches Table 2.
- **t-tests:** Student, Welch, or Welch only when variances differ. For qPCR, the test is run on the ratio to Gapdh or on delta Ct.
- **Figure 1B ANOVA:** Sidak or Bonferroni adjustment. The region effect uses four regions or only the three left ventricular ones.
- **Other choices:**
  - which animals were weighed
  - read pairs or single reads, and what counts as mapped
  - the genes behind the MDS distances
  - how CPM is normalized for the top 100 list
  - which samples give the VMAT1 value
  - where the mouse values come from
- **Terms with no definition:** "most highly expressed", "small", "much higher" and "strong agreement" each have a stated reading, which the outcome rests on.

**Contradictions in the paper**
- Table 1's row labels are the reverse of what the text says for the left ganglion. I followed the text there and named both orders for the right.
- Table 1 is in pmol/mg, although the ganglia were not weighed.
- S6 Fig includes Htr3b, which Table 2 lists as different between the sexes, against the claim that no such gene differs.
- Nr4a2 is marked as confirmed by qPCR but has no star in Figure 3.
- The left atrium has no star, although norepinephrine is said to be higher in all regions.

**Missing from the paper**
- **S2 Table:** all-gene counts and statistics, not supplied. S3 Table was supplied, but I left it unopened because it holds data.
- **Western blots:** there is no Methods section and no test is named.
- **Pathway enrichment and the match to earlier studies:** no usable method is given, so both are marked `methods_underspecified`.
- **Sprague Dawley comparison:** no data deposit is named.

**Disclosure:** looking up the dataset's title in `targets/sparc.json` also printed some of its file names. I opened no files and no criterion uses the names; the file's opening comment says so.

## End of run

31 turns, 4 minutes, $1.79 at API prices, result: success.
