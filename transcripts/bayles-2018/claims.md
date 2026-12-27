# bayles-2018 · claims · run 51967099146

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-018-27306-3.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat schemas/claims.schema.json; grep -rln "SPARC\|sparc" --include=*.md --include=*.yaml --include=*.json . | head -20
```

```
total 2412
drwxr-xr-x  2 runner runner    4096 Dec 26 15:30 .
drwxr-xr-x 20 runner runner    4096 Dec 26 15:30 ..
-rw-r--r--  1 runner runner 2416833 Dec 26 15:30 10.1038-s41598-018-27306-3.supp-41598_2018_27306_MOESM1_ESM.docx
-rw-r--r--  1 runner runner   37256 Dec 26 15:30 10.1038-s41598-018-27306-3.txt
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
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B3 -A40 "bayles-2018\|s41598-018-27306-3" papers/manifest.yaml | head -90; ls papers papers/datasets | grep -i "bayles\|^papers\|yaml" | head; cat papers/datasets/bayles-2018.yaml; grep -n -i -A6 "title\|description" papers/match/sparc-208.yaml | head -60
```

```
6190-    pdf: false
6191-    supplements: 0
6192-  sparc-208:
6193:  - doi: 10.1038/s41598-018-27306-3
6194-    status: stored
6195-    version: as served by europe_pmc
6196-    source: europe_pmc (PMC5997635, open access JATS)
6197-    pdf: false
6198-    supplements: 1
6199-  sparc-212:
6200-  - doi: 10.1113/jp278016
6201-    status: stored
6202-    version: author manuscript (the accepted version, in PubMed Central)
6203-    source: PubMed Central PMC6675632 (NCBI efetch XML)
6204-    pdf: false
6205-    supplements: 0
6206-  sparc-225:
6207-  - doi: 10.1038/s41598-021-03248-1
6208-    status: stored
6209-    version: as served by europe_pmc
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/sparc.json'))
def w(o):
    if isinstance(o,dict):
        if str(o.get('id'))in('208','SPARC:208'): print({k:(v if len(str(v))<1500 else str(v)[:1500]) for k,v in o.items() if k in('id','title','name','description','version','doi','papers')}); return
        for k,v in o.items():
            if k in('208','SPARC:208'): print(k,str(v)[:1500])
            else: w(v)
    elif isinstance(o,list):
        for v in o:w(v)
w(d)
E
unzip -l paper/*.docx; grep -rniE "supplement" docs/protocol.md docs/*.md tools/*.py .github/workflows/papers.yml | grep -iE "missing|xlsx|spreadsheet|skip|not (read|text)|MOESM" | cut -c1-400 | head -40; grep -liE "supplementary (dataset|data|table).*(not (supplied|provided|available|under|in paper))|MOESM[2-9]" claims/*.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for f in chantranupong-2023 crandall-2026 duszkiewicz-2024 jones-2026 lu-2019 mackevicius-2020 masoli-2020 kalogriopoulos-2024; do echo "== $f"; grep -niE "supplementary (dataset|data|table)|MOESM[2-9]" claims/$f.yaml | head -5; done; sed -n 160,180p docs/pipeline.md; sed -n 298,310p docs/pilot-notes.md
mkdir -p $TMPDIR/d; cd $TMPDIR/d; unzip -oq paper/*.docx; python3 -c "
from PIL import Image
for i in (1,2):
    im=Image.open(f'word/media/image{i}.tif');print(im.size);im.convert('RGB').save(f'i{i}.png')"; pwd
```

Result: not kept, because it reads the paper's text.

**Agent calls WebSearch**

```json
{
 "query": "Bayles 2018 Scientific Reports stellate ganglia sex differences Author Correction s41598-018-27306-3 correction 2019"
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/d; which convert magick ffmpeg tiff2png libreoffice; python3 -c "import cv2" ; pip download pillow 2>&1 | tail -1; for n in 1 2 3 4; do curl -sSL -o fig$n.png -w "%{http_code} %{content_type} %{size_download}\n" "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41598-018-27306-3/MediaObjects/41598_2018_27306_Fig${n}_HTML.jpg"; done; ls -la
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
D=$TMPDIR/d; mkdir -p $TMPDIR/py $TMPDIR/w; pip install -q --target $TMPDIR/py $D/pillow*.whl 2>&1|tail -1
cat > $TMPDIR/w/c.py <<E
import sys,os
sys.path.insert(0,os.environ['TMPDIR']+'/py')
from PIL import Image
d=os.environ['TMPDIR']+'/d/'
for i in (1,2):
    im=Image.open(d+f'word/media/image{i}.tif').convert('RGB');print(im.size);im.thumbnail((1800,1800));im.save(d+f's{i}.png')
E
python3 -I $TMPDIR/w/c.py
head -c 600 $D/fig1.png; echo
curl -sSL -A "Mozilla/5.0" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5997635/supplementaryFiles?includeInlineImage=true" -o $D/s.zip -w "%{http_code} %{content_type} %{size_download}\n"; unzip -l $D/s.zip
```

Result: the fetched text is not kept.

**Agent**

The publisher and Europe PMC both failed to serve the main figures, so I'll leave them and use the legends and Results text. The supplement's figures I do have.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/s2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/s1.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
head -60 claims/masoli-2020.yaml; sed -n 1,40p claims/lu-2019.yaml; sed -n 625,665p claims/lu-2019.yaml; grep -h "^  where:" claims/*.yaml | grep -iE "SRA|GEO" | head
```

```
# Claims for Masoli, Tognolina, Laforenza, Moccia & D'Angelo (2020), Communications Biology,
# doi:10.1038/s42003-020-0953-x, on EBRAINS dataset CHJG-7QC (doi:10.25493/CHJG-7QC).
#
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-16, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access in Europe PMC (PMC7210112, JATS full text),
# main text, figure legends and Methods; the Supplementary Information PDF (42003_2020_953_MOESM1,
# supplementary notes, Supplementary Tables 1 to 3, Supplementary Figures 1 to 8) and the
# description of additional files (MOESM3). The Supplementary Data workbook (source data of the
# main figures, per MOESM3) is not under paper/ and was not read; no method rests on it.
#
# Code read: the paper's code link, the Brain Simulation Platform live paper
# (github.com/HumanBrainProject/hbp-bsp-live-papers, 2019/masoli_et_al_2019/masoli_et_al_2019.html).
# At the current commit (435e5c4) the page is an empty redirect; it was read at commit ef2fd6a
# (2020-06-08). It holds no analysis code for the recordings: it links the GrC morphology, four
# optimized models in the HBP Model Catalog (regular firing b5fd29e5-8ebe-41ec-bf03-b78a16e6eb3d,
# mild adapting 06b397c2-629a-47b9-81a3-a5948dd12dde, strong adapting
# 17f396e1-8100-491c-8d85-07600923dc61, accelerating aba7b853-e22b-4cd3-8e54-1496649bb2bd) and one
# example recording per subtype, by file name: regular "200918_0001 CC step" with "200918_0000
[... 126 more lines not kept]
```

**Agent**

I have what I need, so I'm writing the claims file.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/gen.py <<'E'
T3=[("Uty",10.56),("Gm27520",-7.41),("Gm29650",7.33),("Kdm5d",10.49),("Eif2s3y",11.16),("Tsix",-8.30),("Kdm6a",-0.79),("Eif2s3x",-0.57),("1810041L15Rik",-0.38),("Kdm5c",-0.46),("Ntrk3",-0.36),("Mitf",-0.80),("Eps8l1",-1.07),("5530601H04Rik",0.64),("Tcfl5",-0.45),("Slco3a1",0.34),("Efhd1",-0.77),("Ntng1",0.34),("Acat2",0.30)]
def e(q,v,t,u=None): return f"  - {{quantity: {q}, value: {v}, tolerance: {t}"+(f", unit: {u}" if u else "")+"}\n"
t3="".join(e(f"{g} log2 fold difference (male minus female)",v,round(abs(v)*.1,3),"log2") for g,v in T3)
C={("male","right atrium"):((4.8,2.3),(3.1,.9),(5.7,1.7)),("female","right atrium"):((6.9,2.1),(6.1,1.8),(9.3,2.9)),
("male","left atrium"):((3.8,1.3),(3.0,1.6),(4.8,1.8)),("female","left atrium"):((5.9,3.2),(3.2,.9),(6.1,2.8)),
("male","right ventricle"):((3.9,.6),(.5,.1),(1.5,.2)),("female","right ventricle"):((3.9,1.2),(.4,.1),(1.8,.3)),
("male","left ventricle"):((3.2,.3),(.6,.1),(.8,.2)),("female","left ventricle"):((2.9,.2),(.5,.1),(.9,.1))}
def heart(pred):
    return "".join(e(f"{a} in the {c} of {s}s",v[i][0],v[i][1],"pmol/mg") for (s,c),v in C.items() for i,a in enumerate(("NE","DHPG","ACh")) if pred(c,a))
S={("male","left"):((61.1,3.7),(19.7,4.3),(6.7,1.5),(6.4,3.2)),("female","left"):((59.0,9.9),(18.0,3.4),(6.7,1.9),(7.1,1.9)),
("male","right"):((54.7,7.5),(20.6,2.9),(7.2,1.4),(7.2,3.9)),("female","right"):((61.6,9.2),(18.4,2.7),(7.2,1.5),(7.8,1.5))}
stel="".join(e(f"{a} in the {c} stellate of {s}s",*v[i],"pmol/ganglion") for (s,c),v in S.items() for i,a in enumerate(("NE","ACh","dopamine","DOPAC")))
sexd=lambda c,a:c=="right atrium" and a!="NE"
import sys
t=open(sys.argv[1]).read()
for k,v in {"@T3@":t3,"@RA@":heart(sexd),"@REST@":heart(lambda c,a:not sexd(c,a)),"@STEL@":stel}.items():
    assert k in t; t=t.replace(k+"\n",v)
open(sys.argv[2],"w").write(t)
E
cat > $TMPDIR/w/t.yaml <<'E'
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
#   therefore not recorded; the claims rest on the Results sentences and legends.
#   The reference list, which is empty in the text, so refs 3, 16, 21 and 23 are known by number.
# Of the dataset, only its title and description were seen ("RNA sequencing analyses and
# neurochemical measurements from mouse stellate ganglia with focus on sex differences").
#
# Code. The paper links to no analysis code. It names its tools (Trimmomatic, STAR v020201 in
# two-pass mode, RNA-SeQC v1.1.8.1, R, TMM, voom, limma, GraphPad Prism v6, Excel).
#
# Data the paper used. C57Bl6j mice, 6 male and 6 female, 16 to 19 weeks old.
#   RNAseq. Left stellate ganglion of each animal, 12 libraries (MST male, FST female), and one
#   pooled SCG library (10 mice) used in the normalization only. Raw reads are in SRA SRP130366.
#   qPCR. TaqMan assays for Gapdh, Th, Kcna1, Kcna2, Kcnn4, Tcfl5, Ntrk3, Slc18a1, Ntng1 and Ret, in
#   left stellate RNA of the sequenced animals and in left SCG of additional animals (6 M, 4 F; 3 F
#   for Ret). The paper reports no result for Kcna1.
#   Neurochemistry. A second set of animals. NE, DHPG, dopamine and DOPAC by HPLC, ACh by mass
#   spectrometry, in left and right atria and ventricles (pmol/mg, n = 4 to 6) and in left and right
#   stellate ganglia (pmol/ganglion, n = 6).
#
# Expression pipeline, common to the RNAseq criteria (Methods, Bioinformatics, paragraphs 1 to 3).
#   Raw gene counts from STAR (GRCm38, Ensembl release 86). Genes at no more than 0.2 CPM in at
#   least 7 of the 12 stellate samples removed. TMM normalization with the SCG pool included (RNAseq
#   section; Figure S1). voom, then limma gene-wise linear models comparing the sexes, empirical
#   Bayes moderation, FDR adjustment. Sign of a difference, positive is more in males (Table 3).
#
# Details the paper leaves open, for every claim that uses them. Each is a deviation to record.
#   O1 SCG pool in the model. It is in the normalization and "not included in any analyses". The
#      readings are (a) TMM factors with the pool, then the pool dropped before voom; (b) the pool
#      kept through voom as its own group, with the male against female contrast tested.
#   O2 FDR method. Named by reference only. Benjamini-Hochberg, the limma default, is used. Table 3
#      agrees with it over 19638 genes (Uty, 8.98E-17 x 19638 = 1.76E-12).
#   O3 "Fold difference" in Table 3. Methods define log2FC and use "fold difference" for the linear
#      ratio, but Table 3 holds negative values and values between -1 and 1, which a linear ratio
#      cannot take. Read as log2FC.
#   O4 Test for neurochemistry, body weight and stellate against SCG. Statistics names Student's
#      t-test for qPCR male against female only. It is the only test named in the main text and is
#      used here, unpaired, as an assumption. No correction for multiple comparisons is described,
#      so none is applied. Two-sided tests are a standard choice; the paper does not say.
#   O5 Scale of the qPCR test. Figures 3 and 4 plot the ratio to Gapdh; the scale tested is not
#      given. The readings are (a) the ratio, 2 to the power of minus delta Ct; (b) delta Ct.
#   O6 Animals left out of Table 1. n is 4 to 6 per group with no reason given. All values present
#      in the dataset are used.
#
# Inconsistencies in the paper.
#   (1) Table 3 prints Xist (X, female specific) as 12.06 and Ddx3y (Y) as -9.49, against its own
#       sign convention. Their p-values are also out of order (1.98E-14 above 1.84E-14). The two
#       rows' values may have been exchanged. See table3-gene-list.
#   (2) Tcfl5 is higher in females in Table 3 (-0.45) and higher in males by qPCR (Results, and
#       Discussion, "more than twice as much"), while the text calls the agreement strong.
#   (3) Tcfl5 is lower in the SCG by about 2000-fold in the Results, about 1000-fold in the
#       Discussion.
#   (4) In Figure S2 the stars for ENC1 and Ret (***) look too strong for a t-test on the points
#       plotted. See figs2-subtype-genes.
#
# Tolerances. The stated SD (Tables 1 and 2) or SEM (body weight); otherwise 10%.
schema_version: 2
paper: doi:10.1038/s41598-018-27306-3
claims:
- id: body-weight-sex
  statement: Male mice were heavier than female mice (29.0 against 22.8 g).
  source: Methods, Animals
  quote: "Male mice were consistently heavier than female mice (Mean ± SEM: 22.8 ± 0.3 g for females
    and 29.0 ± 0.5 g for males, p < 0.001)"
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
    SCG pool. Reproduced when all three values are within tolerance under one reading.
- id: gene-filter-counts
  statement: Of 48795 genes with raw counts, 19638 were kept after removing genes with extremely low
    counts.
  source: Methods, Bioinformatics, paragraph 1
  quote: Raw counts were determined for 48795 genes ... 19638 genes were retained after extreme low
    count filtering
  expected:
  - {quantity: genes with raw counts, value: 48795, tolerance: 4879.5, unit: genes}
  - {quantity: genes retained, value: 19638, tolerance: 1963.8, unit: genes}
  criterion: A gene is removed when it has no more than 0.2 CPM in at least 7 of the 12 stellate
    samples (Methods, Bioinformatics, paragraph 1). CPM is taken from raw library sizes, as the
    filter precedes normalization in the Methods. Reproduced when both counts are within tolerance.
    The exact difference is reported, as the same counts and rule should give the same number.
- id: figs1-scg-normalization
  statement: Including the pooled SCG reference sample did not materially change the normalization
    factors of the 12 stellate samples.
  source: Figure S1; Methods, RNAseq
  quote: The SCG reference sample did not significantly affect the normalization of the 12 stellate
    ganglia samples
  criterion: TMM scale factors of the 12 stellate samples computed with and without the SCG pool, as
    plotted in Figure S1 against a line that runs through equal values. The paper names no test or
    threshold for "significantly". The bound used is read from the image of Figure S1, where the
    largest departure from equality is about 0.02. Reproduced when no sample's two factors differ by
    more than 0.022 (0.02 widened by 10%), as an assumption. The counts of the pool are needed.
- id: fig1-sympathetic-genes-high
  statement: Genes for noradrenergic synthesis, storage, uptake and catabolism (Th, Ddc, Gch1, Dbh,
    Slc18a2, Slc6a2, Maoa), Npy and the NGF receptor genes Ngfr and Ntrk1 were among the most highly
    expressed genes in left stellate ganglia of both sexes.
  source: Figure 1; Results, paragraph 1
  quote: The genes most closely associated with sympathetic neuron function were among the most highly
    expressed genes in both male and female left stellate ganglia
  criterion: Mean normalized log10 CPM per sex (Figure 1 legend), genes ranked within each sex among
    the genes kept by the filter. "Among the most highly expressed" is not defined. The readings are
    (a) within the 100 most highly expressed genes, the only cut the paper names (Results, paragraph
    1); (b) within the top 10% of retained genes, a conventional bound that is not in the paper.
    Reproduced when all ten genes meet one reading in both sexes, partially reproduced when more
    than half do. Each gene's rank is reported, with Actb, Tubb3 and Gapdh for reference as in
    Figure 1.
- id: noradrenergic-genes-no-sex-difference
  statement: The genes associated with noradrenergic function, including Th, were expressed at similar
    levels in male and female stellate ganglia.
  source: Discussion, paragraph 3; also Discussion, paragraph 1, and Figure 1
  quote: Although the genes associated with noradrenergic function were expressed at similar levels in
    male and female ganglia, sex differences were observed in potentially important functional
    classes of genes
  depends_on:
  - fig1-sympathetic-genes-high
  criterion: A claim of absence, judged on the paper's expression test (limma with voom, FDR adjusted
    p < 0.05, Methods, Bioinformatics, paragraph 2, and Table 3). The genes are the noradrenergic
    ones listed in Results, paragraph 1 (Th, Ddc, Gch1, Dbh, Slc18a2, Slc6a2, Maoa). Reproduced when
    none has FDR adjusted p < 0.05 between the sexes; not reproduced when any does. The log2FC of
    each is given either way, with the paper's looser FDR of 0.2, and with Npy, Ngfr and Ntrk1, as
    variants. Open details are O1 and O2.
- id: top100-genes-same-in-sexes
  statement: The 100 most highly expressed genes were almost identical in males and females.
  source: Results, paragraph 1 (citing Supplementary data, Sheet 2)
  quote: The 100 most highly expressed genes were almost identical between sexes
  criterion: The 100 genes with the highest mean normalized expression in each sex, and the number in
    both lists. The paper does not say how genes are averaged. The readings are (a) mean normalized
    CPM; (b) mean log CPM, the quantity of Figure 1. "Almost identical" has no threshold. An overlap
    of at least 90 genes is used, from the registry's 10% rule, and is an assumption. Reproduced when
    the overlap is at least 90 under one reading. The overlap is reported under both.
- id: expression-matches-younger-mice
  statement: The relative abundance of sympathetic marker genes, and of other gene classes relevant to
    sympathetic nerve function, matched earlier RNAseq data from younger mice.
  source: Results, paragraph 1 (citing Supplementary data, Sheet 4, and Figures S3 to S9)
  quote: The relative abundance of genes encoding sympathetic markers matched the patterns of
    expression reported in previous RNAseq analyses carried out in younger mice whose sympathetic
    neurons were heterozygous for the transcription factors Hand2 or Gata3
  data: with_inputs
  criterion: The paper compares graphs and defines no measure, test or threshold for the match, and
    the graph of the comparison (Sheet 4) was not supplied. The outside data are those of refs 3 and
    23, which the text names by number only. No criterion can be taken from the paper, so the claim is
    methods_underspecified unless Sheet 4 or those references fix one. If the outside data are
    found, the values of the Figure 1 genes in both sources may be shown side by side, unjudged.
- id: sry-not-detected
  statement: Sry expression was not detected in the stellate ganglia.
  source: Discussion, paragraph 8
  quote: In our study, we found no difference in TH expression between the sexes, and SRY expression was
    not detected in the stellate ganglia
  criterion: "Not detected" is not defined. The readings are (a) no reads counted for Sry in any of the
    12 samples; (b) Sry removed by the paper's low-count filter (Methods, Bioinformatics, paragraph
    1). Reproduced when one holds. The counts per sample are reported.
- id: fig2-mds-separates-sexes
  statement: Multidimensional scaling of the expression profiles clearly separates male and female
    stellate samples.
  source: Figure 2; Results, paragraph 3
  quote: MDS plot over 2 dimensions highlighting clear separation of sexes
  criterion: MDS of the 12 samples' normalized log-CPM values in two dimensions, distances in log2 fold
    difference (Figure 2 legend). The paper gives no measure of separation. The literal reading is
    used, that a straight line in the two-dimensional plot puts all males on one side and all females
    on the other. Reproduced when one exists. The function and the number of genes behind the
    distances are not given. The readings are (a) limma plotMDS with its default of the 500 genes with
    the largest differences per pair, as limma is the package used; (b) all retained genes. The
    legend names only stellate samples, so the SCG pool is left out. Whether one dimension alone
    separates the sexes is reported.
- id: de-counts-fdr05
  statement: At FDR adjusted p < 0.05, 12 genes had greater expression in females and 9 in males.
  source: Results, paragraph 3; Table 3
  quote: at a FDR adjusted p-value < 0.05, 12 genes had greater expression in females, and 9 greater in
    males
  depends_on:
  - gene-filter-counts
  expected:
  - {quantity: genes higher in females at FDR < 0.05, value: 12, tolerance: 1.2, unit: genes}
  - {quantity: genes higher in males at FDR < 0.05, value: 9, tolerance: 0.9, unit: genes}
  criterion: limma with voom on the 12 stellate samples, sexes compared, as in Methods, Bioinformatics,
    paragraph 2. Open details are O1 and O2. Reproduced when both counts are within tolerance under
    one reading of O1.
- id: de-counts-fdr20
  statement: At FDR adjusted p < 0.2, 70 genes had greater expression in females and 34 in males.
  source: Results, paragraph 3
  quote: At a FDR adjusted p-value < 0.2, 70 genes had greater expression in females, and 34 greater in
    males
  depends_on:
  - gene-filter-counts
  expected:
  - {quantity: genes higher in females at FDR < 0.2, value: 70, tolerance: 7, unit: genes}
  - {quantity: genes higher in males at FDR < 0.2, value: 34, tolerance: 3.4, unit: genes}
  criterion: The same analysis as de-counts-fdr05 at the second threshold the paper gives. Reproduced
    when both counts are within tolerance under one reading of O1.
- id: table3-gene-list
  statement: The 21 genes that differ between the sexes at FDR adjusted p < 0.05 are Uty, Gm27520,
    Gm29650, Kdm5d, Eif2s3y, Xist, Ddx3y, Tsix, Kdm6a, Eif2s3x, 1810041L15Rik, Kdm5c, Ntrk3, Mitf,
    Eps8l1, 5530601H04Rik, Tcfl5, Slco3a1, Efhd1, Ntng1 and Acat2, with the differences of Table 3.
  source: Table 3
  quote: Genes significantly different between the sexes at a FDR adjusted p-value < 0.05 are listed in
    Table 3
  statistics:
  - {about: Uty, test: limma moderated test, p: 1.76e-12, corrected: FDR, n: 6 male and 6 female}
  - {about: Kdm6a, test: limma moderated test, p: 3.26e-07, corrected: FDR, n: 6 male and 6 female}
  - {about: Ntrk3, test: limma moderated test, p: 0.0100, corrected: FDR, n: 6 male and 6 female}
  - {about: Tcfl5, test: limma moderated test, p: 0.0122, corrected: FDR, n: 6 male and 6 female}
  - {about: Ntng1, test: limma moderated test, p: 0.0442, corrected: FDR, n: 6 male and 6 female}
  - {about: Acat2 (the last gene listed), test: limma moderated test, p: 0.0456, corrected: FDR, n: 6 male and 6 female}
  depends_on:
  - de-counts-fdr05
  expected:
@T3@
  criterion: The analysis of de-counts-fdr05, with "fold difference" read as log2FC (O3). Reproduced
    when at least 19 of the 21 listed genes (90%, from the 10% rule) have FDR adjusted p < 0.05 and
    the 19 values under expected are within tolerance; partially reproduced when the genes agree and
    some values do not. Xist and Ddx3y are judged apart, as their printed signs contradict the
    table's convention. The readings are (a) as printed, Xist 12.06 and Ddx3y -9.49; (b) the two
    rows' values exchanged, Xist -9.49 and Ddx3y 12.06; (c) only the signs wrong, Xist -12.06 and
    Ddx3y 9.49; each within 10%. Which one holds is reported and does not change the outcome.
- id: table3-sex-chromosomes-and-autosomes
  statement: The most differentially expressed genes were on the sex chromosomes, and autosomal genes
    also differed between the sexes.
  source: Table 3, legend
  quote: The most differentially expressed genes were located on the sex chromosomes, however autosomal
    genes were also significantly different between the sexes
  depends_on:
  - de-counts-fdr05
  expected:
  - {quantity: genes at FDR < 0.05 on chromosome X or Y (counted from Table 3), value: 12, tolerance: 1.2, unit: genes}
  - {quantity: genes at FDR < 0.05 on autosomes (counted from Table 3), value: 9, tolerance: 0.9, unit: genes}
  criterion: Genes at FDR adjusted p < 0.05 ordered by that p-value as in Table 3, with the chromosome
    of each from Ensembl release 86 (Methods) or the dataset's own table. "Most differentially
    expressed" is read as the first ten rows of Table 3, all on X or Y, before the first autosomal
    gene in row 11. Reproduced when the ten smallest p-values are all on X or Y and both counts are
    within tolerance; partially reproduced when only one part holds.
- id: top8-largest-fold
  statement: The eight most significantly different genes also had the largest fold differences.
  source: Results, paragraph 4; Table 3
  quote: The top 8 most statistically significantly different genes also clearly had the largest fold
    difference, representing sex chromosome specific genes
  depends_on:
  - de-counts-fdr05
  criterion: Genes ranked by p-value and by absolute log2FC from the analysis of de-counts-fdr05. It is
    not said among which genes the fold difference is largest. The readings are (a) the genes at FDR
    adjusted p < 0.05, those of Table 3, which the sentence describes; (b) all retained genes.
    Reproduced when the eight smallest p-values are also the eight largest absolute log2FC under one
    reading.
- id: no-pathway-enrichment
  statement: The differentially expressed genes showed no strong evidence of considerable pathway
    enrichment.
  source: Results, paragraph 3 (data not shown)
  quote: There was no strong evidence of considerable pathway enrichment among the differentially
    expressed genes using Panther v13 25 and Ingenuity Pathway Analysis (Qiagen) (data not shown)
  data: with_inputs
  depends_on:
  - de-counts-fdr05
  - de-counts-fdr20
  criterion: A claim of absence on tests the paper names (Panther v13, Ingenuity Pathway Analysis) but
    does not describe. The gene list (FDR < 0.05 or FDR < 0.2), the background, the annotation sets,
    the threshold and what counts as "strong" or "considerable" are not given, and the results are
    not shown. As absence is judged on the paper's own test, the claim is methods_underspecified.
    A Panther test on both gene lists may be shown, unjudged.
- id: fig3-qpcr-higher-in-females
  statement: By qPCR, Slc18a1 (VMAT1), Ntrk3 (TrkC) and Kcna2 (Kv1.2) were expressed more in the left
    stellate ganglia of females than of males.
  source: Figure 3; Results, paragraph 4
  quote: there was significantly more expression of Slc18a1 (VMAT1), Ntrk3 (TrkC), and Kcna2 (K v 1.2) in
    the stellate ganglia of female mice
  statistics:
  - {about: each of the three genes (the level per gene is in the figure image only), test: Student's t-test, p: 0.05, p_relation: "<", n: 6 male and 6 female}
  criterion: Expression as a ratio to Gapdh in left stellate, 6 M and 6 F (Figure 3 legend), Student's
    t-test per gene (Methods, Statistics), p < 0.05. Reproduced when all three genes are higher in
    females at p < 0.05 under one reading of O5; partially reproduced when one or two are.
- id: fig3-qpcr-higher-in-males
  statement: By qPCR, Ntng1 (Netrin G1), Tcfl5 (Cha), Ret and Kcnn4 (KCa3.1) were expressed more in the
    left stellate ganglia of males than of females.
  source: Figure 3; Results, paragraph 4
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
    qPCR (Figure 3). Reproduced when it is above 2. The RNAseq result has the opposite sign in Table 3
    (-0.45) and is shown beside it.
- id: qpcr-agrees-with-rnaseq
  statement: The sex differences found by qPCR were in strong agreement with those found by RNAseq.
  source: Results, paragraph 4; Figure 3 legend
  quote: Despite small fold differences detected by RNAseq, expression by qPCR was highly consistent with
    RNAseq data
  depends_on:
  - fig3-qpcr-higher-in-females
  - fig3-qpcr-higher-in-males
  - de-counts-fdr20
  criterion: The paper gives no measure of agreement. The reading used is the one its account implies,
    that each gene chosen from the RNAseq result at FDR adjusted p < 0.2 (Results, paragraph 4)
    differs in the same direction by qPCR. For Slc18a1, Ntrk3, Kcna2, Ntng1, Tcfl5, Ret and Kcnn4,
    the sign of the RNAseq log2FC is compared with the sign of the qPCR difference. Reproduced when
    all seven agree and all have FDR adjusted p < 0.2; partially reproduced when more than half
    agree. By the paper's own numbers Tcfl5 disagrees. The outcome rests on this reading.
- id: fig4-scg-sex-differences
  statement: In the SCG, Slc18a1 (VMAT1), Ret and Ntng1 (Netrin G1) differed between the sexes, in the
    same direction as in the stellate.
  source: Figure 4; Results, paragraph 5; Discussion, paragraph 5
  quote: the only genes that exhibited differential expression in male vs female SCG were the genes encoding
    VMAT1, Ret and Netrin G1
  statistics:
  - {about: each of the three genes (the level per gene is in the figure image only), test: Student's t-test, p: 0.05, p_relation: "<", n: 6 male and 4 female (3 female for Ret)}
  criterion: Ratio to Gapdh in left SCG, 6 M and 4 F, 3 F for Ret (Figure 4 legend), Student's t-test per
    gene (Methods, Statistics), p < 0.05. The Discussion (paragraph 5) gives "a consistent difference
    between the sexes" for Ntng1 and Ret, so the direction is that of Figure 3, higher in males; for
    Slc18a1 the text gives no direction in the SCG and it is reported. Reproduced when all three
    genes differ at p < 0.05, with Ntng1 and Ret higher in males, under one reading of O5; partially
    reproduced when one or two do.
- id: fig4-scg-no-difference-others
  statement: In the SCG, the other genes that differed in the stellate (Ntrk3, Kcna2, Kcnn4 and Tcfl5) did
    not differ between the sexes.
  source: Figure 4; Results, paragraph 5
  quote: Most of the genes that were differentially expressed in stellate ganglia were expressed to a similar
    degree in SCG from male and female mice, including the genes encoding potassium channels
  criterion: A claim of absence, judged on the test of fig4-scg-sex-differences, on the ratio to Gapdh as
    plotted, threshold p < 0.05. Reproduced when none of the four genes has p < 0.05; not reproduced
    when any does. The size of each difference is given either way, and delta Ct (O5) is a variant.
- id: fig4-scg-lower-expression
  statement: Ntng1, Ret and Tcfl5 were expressed much less in the SCG than in the stellate, Tcfl5 by about
    2000-fold.
  source: Figure 4; Results, paragraph 5
  quote: the genes encoding Netrin G1, Ret and Cha had much lower expression in the SCG relative to the
    stellate, (by approximately 2000-fold for Cha)
  criterion: Mean ratio to Gapdh in left stellate divided by that in left SCG (Figures 3 and 4). The size
    for Tcfl5 has two readings, (a) 2000 (Results, paragraph 5) and (b) 1000 (Discussion, paragraph
    6), each within 10%. The sexes to use are not given, so the ratio is taken (i) over both sexes
    pooled, (ii) in males and (iii) in females. "Much lower" has no size for Ntng1 and Ret; it is
    judged on the direction, with Student's t-test at p < 0.05 (O4), and the ratio is reported.
    Reproduced when all three genes are lower in the SCG at p < 0.05 and the Tcfl5 ratio matches one
    reading; partially reproduced when only the direction holds for all three.
- id: slc18a1-ntrk3-similar-in-ganglia
  statement: Slc18a1 and Ntrk3 were expressed at similar levels in the stellate and the SCG.
  source: Discussion, paragraph 5; Figure 4
  quote: The expression of Slc18a1 (VMAT1) and Ntrk3 (TrkC) was similar in the stellate and SCG
  criterion: A claim of absence for which the paper names no test. The only one it names, Student's
    t-test at p < 0.05, is used on the ratio to Gapdh, stellate against SCG (O4), as an assumption. The
    comparison is made within each sex, as Figures 3 and 4 show the sexes apart, and pooled over the
    sexes as a variant. Reproduced when neither gene differs at p < 0.05 in either sex; not
    reproduced when any does. The ratios are given either way.
- id: table1-right-atrium-dhpg-ach
  statement: Females had higher levels of DHPG and ACh in the right atrium than males.
  source: Table 1; Results, paragraph 2
  quote: Female mice had higher levels of DHPG and ACh in the right atrium of the heart than males
  statistics:
  - {about: DHPG in the right atrium, p: 0.05, p_relation: "<", n: 4 to 6 per group}
  - {about: ACh in the right atrium, p: 0.05, p_relation: "<", n: 4 to 6 per group}
  expected:
@RA@
  criterion: Per-animal pmol/mg in the right atrium, male against female, with Student's t-test (O4) at p <
    0.05 (Table 1 legend). Reproduced when the four means are within tolerance (the SD of Table 1) and
    both DHPG and ACh are higher in females at p < 0.05; partially reproduced when one is. Because the
    SDs are wide, the means are also compared with the table at its printed precision.
- id: dhpg-right-over-left-atrium-females
  statement: In females, DHPG was higher in the right atrium than in the left atrium.
  source: Results, paragraph 2; Table 1
  quote: There was also a significantly higher level of DHPG, the primary neuronal metabolite of NE, in the
    right atrium of female mice when compared to both the male right atrium and the female left atrium
  criterion: DHPG in pmol/mg, right against left atrium of females. The test is not named (O4). The
    readings are Student's t-test (a) unpaired and (b) paired by animal, as both atria come from the
    same mice (Methods, Animals). Reproduced when the right atrium is higher at p < 0.05 under one.
- id: table1-other-cardiac-no-sex-difference
  statement: Cardiac NE, DHPG and ACh were otherwise similar in males and females, with no difference in
    the ventricles or in right atrial NE.
  source: Table 1 and legend; Results, paragraph 2; Discussion, paragraph 2
  quote: Cardiac neurotransmitter levels were generally similar between the sexes, except for the right atrium
    where females had significantly higher levels of ACh
  expected:
@REST@
  criterion: A claim of absence, judged on the test of table1-right-atrium-dhpg-ach (O4), threshold p <
    0.05, for the ten comparisons of male and female in Table 1 that carry no asterisk. Reproduced when
    none has p < 0.05; not reproduced when any does. The means are compared with Table 1 (tolerance,
    its SD), and the size of each difference is given either way.
- id: dhpg-ne-ratio-atria-ventricles
  statement: The ratio of DHPG to NE was higher in the atria than in the ventricles in both sexes.
  source: Results, paragraph 2
  quote: The DHPG to NE ratio was significantly higher in the atria compared to the ventricles in both sexes
  criterion: DHPG divided by NE for each animal and chamber, atria against ventricles, within each sex, with
    Student's t-test (O4) at p < 0.05. The paper does not say how sides are treated. The readings are
    (a) right and left values pooled as separate observations; (b) each animal's mean over the two
    sides; (c) right atrium against right ventricle and left against left, both required. Each is run
    unpaired and paired by animal. Reproduced when the atria are higher at p < 0.05 in both sexes
    under one reading; partially reproduced when that holds in one sex only.
- id: combined-atria-higher-in-females
  statement: With left and right atria combined, NE, DHPG and ACh concentrations were all higher in females.
  source: Discussion, paragraph 2 (data not shown)
  quote: If the left and right atria were combined, there was a significantly higher concentration of NE, DHPG
    and ACh in the atria of female mice
  criterion: Male against female with Student's t-test (O4) at p < 0.05, for each of the three. How the atria
    were combined is not given. The readings are (a) right and left values pooled as separate
    observations; (b) the mean of each animal's two concentrations; (c) total content over total
    tissue weight per animal, if weights are available. Reproduced when all three are higher in females
    at p < 0.05 under one reading; partially reproduced when one or two are.
- id: heart-no-dopamine-dopac
  statement: Dopamine and DOPAC were not detected in the heart.
  source: Discussion, paragraph 2; Results, paragraph 2
  quote: In contrast, we did not detect dopamine or DOPAC in the heart
  criterion: Reproduced when no atrial or ventricular sample has a dopamine or DOPAC value above the detection
    limit of about 0.05 pmol (Methods, HPLC analysis). An entry marked as not detected counts as below
    it. If the dataset has no such measurements for the heart, their absence alone is not a test.
- id: table2-stellate-no-differences
  statement: NE, ACh, dopamine and DOPAC in the stellate ganglia did not differ between the sexes or between
    the left and right ganglion.
  source: Table 2 and legend; Results, paragraph 2
  quote: No differences in neurotransmitter levels were detected in the stellate ganglia between the left and
    right side, or between the sexes
  expected:
@STEL@
  criterion: A claim of absence. The paper names no test for it; Student's t-test at p < 0.05 is used (O4),
    unpaired, for males against females on each side and for left against right in each sex, 16
    comparisons. Reproduced when none has p < 0.05; not reproduced when any does. The means are compared
    with Table 2 (tolerance, its SD), the size of each difference is given either way, and left against
    right paired by animal is a variant.
- id: stellate-dopamine-dopac-detected
  statement: Dopamine and its metabolite DOPAC were readily detected in the stellate ganglia of both sexes.
  source: Results, paragraph 2; Table 2
  quote: we found readily detectable levels of dopamine and its primary metabolite DOPAC in stellates from both
    sexes
  criterion: Reproduced when dopamine and DOPAC are above the detection limit of about 0.05 pmol (Methods, HPLC
    analysis) in every stellate sample measured. Samples below it are counted and reported; partially
    reproduced when more than half of the samples in each sex are above it.
- id: stellate-no-dhpg
  statement: DHPG was not detected in the stellate ganglia.
  source: Results, paragraph 2; Discussion, paragraph 2
  quote: DHPG was not detected in the stellate ganglia
  criterion: Reproduced when no stellate sample has a DHPG value above the detection limit of about 0.05 pmol
    (Methods, HPLC analysis). An entry marked as not detected counts as below it. If the dataset has no
    DHPG entry for the stellate, its absence alone is not a test.
- id: figs2-subtype-genes
  statement: At least six genes that mark neuronal subtypes in single-cell data differed between the sexes in
    normalized counts. Ret, Enc1, Ptger3 and Ltk were higher in males, and Slc18a1 and Npy2r in females.
  source: Figure S2; Results, paragraph 6 (directions read from the image of Figure S2)
  quote: the average normalized gene counts of at least 6 genes were significantly different between the sexes,
    including Ret and genes related to the NA4 and NA5 subtypes of sympathetic neurons
  statistics:
  - {about: Ret, test: Student's t-test, p: 0.001, p_relation: "<", n: 6 male and 6 female}
  - {about: Slc18a1, test: Student's t-test, p: 0.01, p_relation: "<", n: 6 male and 6 female}
  - {about: Npy2r, test: Student's t-test, p: 0.01, p_relation: "<", n: 6 male and 6 female}
  - {about: Enc1, test: Student's t-test, p: 0.001, p_relation: "<", n: 6 male and 6 female}
  - {about: Ptger3, test: Student's t-test, p: 0.01, p_relation: "<", n: 6 male and 6 female}
  - {about: Ltk, test: Student's t-test, p: 0.001, p_relation: "<", n: 6 male and 6 female}
  criterion: Normalized counts of the six genes of Figure S2, 6 M and 6 F, Student's t-test per gene (Figure S2
    legend), p < 0.05. The normalized count is not defined; the readings are (a) TMM-normalized CPM and
    (b) raw counts divided by the TMM-scaled library size and brought to a common library size, which
    give the same t-test. Reproduced when all six differ at p < 0.05 in the stated directions;
    partially reproduced when more than half do. The unadjusted and FDR adjusted limma p-values are
    shown as variants, as the stars of the figure may come from them. The subtype of each gene is a
    label from Furlan et al. (ref 4), printed on the figure, and is not tested.
E
python3 -I $TMPDIR/w/gen.py $TMPDIR/w/t.yaml claims/bayles-2018.yaml && python tools/claims_check.py claims/bayles-2018.yaml paper/10.1038-s41598-018-27306-3.txt
grep -nE "—|–|[Rr]ather" claims/bayles-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
t=open('t.yaml').read()
t=t.replace('criterion: "Not detected" is not defined.','criterion: The paper does not define "not detected".')
open('t.yaml','w').write(t)
E
cd - >/dev/null
python3 -I $TMPDIR/w/gen.py $TMPDIR/w/t.yaml claims/bayles-2018.yaml && python tools/claims_check.py claims/bayles-2018.yaml paper/10.1038-s41598-018-27306-3.txt
grep -nE "—|–|[Rr]ather" claims/bayles-2018.yaml
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/bayles-2018.yaml'));c=d['claims'];ids={x['id'] for x in c}
print(len(c),*(sum(k in x for x in c) for k in('quote','statistics','criterion','expected')))
print([y for x in c for y in x.get('depends_on',[]) if y not in ids], len(ids))
for x in c:
  if 'expected' in x: print(x['id'],len(x['expected']))
  for s in x.get('statistics',[]): assert isinstance(s['p'],float),s
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/bayles-2018.yaml';t=open(p).read()
a='source: Discussion, paragraph 8\n';assert t.count(a)==1
t=t.replace(a,'source: Discussion, paragraph 9\n')
b='# Tolerances. The stated SD (Tables 1 and 2) or SEM (body weight); otherwise 10%.\n';assert b in t
t=t.replace(b,b+'# Partial outcomes ("more than half", "one or two of three") are grading rules of this file, not of\n# the paper.\n')
open(p,'w').write(t)
E
python tools/claims_check.py claims/bayles-2018.yaml paper/10.1038-s41598-018-27306-3.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/bayles-2018.yaml` with 35 claims, and the checker reports 0 problems. All 35 have a quote and a criterion, 7 have statistics (18 p-values), and 10 have expected values. Two of the claims have no testable criterion in the paper (listed under "What is missing").

## Text read
- **Main text:** the version of record from Europe PMC (PMC5997635), including Methods, Tables 1 to 3 and legends.
- **Supplement:** the Supplementary Information docx (MOESM1). I also viewed the images of Figures S1 and S2.
- **Code:** the paper links to no analysis code.
- **Outside the paper:** one web search on the 2019 correction noted in the text. It is a [Publisher Correction](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6592886/) that restored missing supplementary files; I read only the search extract.

## What is missing
- **Supplementary Dataset (workbook):** it holds the all-gene statistics, the top 100 genes, the comparison with younger mice and the subtype genes. I judged that writing the claims did not depend on it, because the reported numbers are in the main text. If you read the stop rule more strictly, supply it and rerun.
- **Images of Figures 1 to 4:** no PDF was supplied and downloads failed. Significance stars per gene in Figures 3 and 4 are therefore recorded only as p < 0.05.
- **Reference list:** it is empty in the text.
- **Claims with no usable criterion:** `expression-matches-younger-mice` has no measure of the match, and `no-pathway-enrichment` has no described test. Both are marked `methods_underspecified`.

## Details the paper leaves open

| Detail | Readings named |
|---|---|
| Pooled SCG (superior cervical ganglia) sample in the model | dropped before voom, or kept as its own group |
| Test for neurochemistry, body weight, and stellate against SCG | Student's t-test, the only one named in the main text; paired and unpaired where animals are shared |
| Scale of the qPCR test | ratio to Gapdh, or delta Ct |
| Genes used for the MDS plot | limma's top 500 default, or all retained genes |
| Combining atria, and sides in the DHPG to NE ratio | pooled values, per-animal means, then total content over weight (atria) or side by side (ratio) |
| "Among the most highly expressed" | top 100, or top 10% |
| "Almost identical" top 100 lists | overlap of at least 90, ranked by mean CPM or mean log CPM |
| Animals averaged for body weight; samples for read depth | sequenced set or all animals; with or without the SCG pool |
| Sry "not detected" | zero reads, or removed by the low-count filter |

The FDR method is taken as Benjamini-Hochberg, which matches Table 3. The top 10% cut, the overlap of 90, the Figure S1 bound of 0.022 and the partial-outcome rules are my assumptions, and the file says so.

## Inconsistencies in the paper
- **Table 3 signs:** Xist and Ddx3y have signs that contradict the table's own convention. Three readings are named.
- **Tcfl5 direction:** it is higher in females by RNAseq but higher in males by qPCR, so `qpcr-agrees-with-rnaseq` may not fully reproduce.
- **Tcfl5 in the SCG:** it is about 2000-fold lower in the Results and about 1000-fold lower in the Discussion. Both are accepted.
- **Figure S2 stars:** those for Ret and Enc1 look too strong for a t-test on the plotted points.

## End of run

21 turns, 4 minutes, $1.48 at API prices, result: success.
