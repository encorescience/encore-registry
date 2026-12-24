# valerio-2024 · claims · run 50970188760

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; awk '/^#+ .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000; ls -la paper claims; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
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

**Agent calls Bash**

```bash
ls -la paper claims; wc paper/*.txt; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; ls papers papers/datasets 2>/dev/null | grep -i -C1 valerio; cat papers/datasets/valerio-2024.yaml; ls claims | grep -i valerio; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1,330p' paper/*.txt | cut -c1-9000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 58000 paper/*.txt | tail -c +29001
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +58001 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pdftotext -layout paper/*.pdf $TMPDIR/s.txt; wc $TMPDIR/s.txt; head -c 29000 $TMPDIR/s.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and supplement are all present. Next I'll read the rest of the supplement, including Table S1.

**Agent calls Bash**

```bash
sed -n '/=== page 8 ===/,$p' paper/*.txt; python -c "import fitz; print(fitz.__doc__)"; python -c "import pypdf"; which pdftoppm mutool gs
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "dryad" claims/*.yaml | tail -8; f=$(ls -t claims/*2024.yaml | head -1); echo $f; head -c 14000 claims/bennett-2024.yaml
```

```
claims/liao-2023.yaml
claims/longcore-2024.yaml
claims/perrenoud-2022.yaml
claims/schapiro-2024.yaml
claims/schwab-2020.yaml
claims/wang-2024.yaml
claims/windolf-2025.yaml
claims/zemel-2023.yaml
claims/zheng-2024.yaml
# Claims for Bennett, Ouellette, Ramirez et al. (2024), "SHIELD: Skull-shaped hemispheric implants
# enabling large-scale electrophysiology datasets in the mouse brain", Neuron 112, 2869-2885, on
# dandiset 001051.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, protocol
# pilot-10 as stated in docs/protocol.md.
#
# Text read: the version of record (PDF supplied by a person, extracted to paper/...txt), main text,
# figure legends, STAR Methods (pages e1 to e8) and the supplemental information (legends of Figures
# S1 to S6). The supplement holds figure legends only; its numbers are quoted from those legends.
#
# Code read: https://github.com/AllenInstitute/SHIELD_Dynamic_Gating_Analysis at commit 3c09a0dc
[... 180 more lines not kept]
```

**Agent**

Table S1 needs checking on the page, since the text garbles its layout. I'll also fetch only the archive's title and description, through DataCite, which lists no files.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1126-sciadv.adi7624.supp-sciadv.adi7624_sm.pdf",
 "pages": "3-11"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 https://api.datacite.org/dois/10.5061/dryad.rn8pk0pj5 | python -I -c "
import json,sys
a=json.load(sys.stdin)['data']['attributes']
print(a['titles'],a['version'],a['published'],a['relatedIdentifiers']);[print(d['descriptionType'],d['description']) for d in a['descriptions']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
git ls-remote https://github.com/espenhgn/CSDplotter; ls docs; grep -n -i "dryad" docs/archives.md | head; grep -l "ANOVA" claims/schwab-2020.yaml claims/zheng-2024.yaml claims/wang-2024.yaml
```

```
ea083be8ffe4581950f0da672d59512748f8982b	HEAD
ea083be8ffe4581950f0da672d59512748f8982b	refs/heads/master
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
queue.md
replicates.md
8:this file (`docs/archives.md, "Dryad"`): that section is now
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/py $TMPDIR/csd $TMPDIR/img; pip install -q --target $TMPDIR/py pymupdf 2>&1 | tail -2
cat > $TMPDIR/r.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/py')
import fitz,glob
d=fitz.open(glob.glob('paper/*.pdf')[0])
for i in (2,3,5,6,8,10): d[i].get_pixmap(dpi=110).save(f'{sys.argv[1]}/img/p{i+1}.png')
E
python $TMPDIR/r.py $TMPDIR; ls $TMPDIR/img; echo $TMPDIR
curl -sS -m 60 -L https://github.com/espenhgn/CSDplotter/archive/ea083be8ffe4581950f0da672d59512748f8982b.tar.gz | tar xz -C $TMPDIR/csd; find $TMPDIR/csd -name '*.m' | head -40; f=$(find $TMPDIR/csd -iname '*standardCSD*' | head -1); cat "$f"; git status --short
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/tab.py <<'E'
import re,math,glob
t=open(glob.glob('paper/*.txt')[0]).read().split('=== page 11 ===')[1].split('S5I')[-1]
nums=[x.strip() for x in t.split('A1         Odd')[1].split('\n') if re.match(r'^\s*-?\d\.\d+\s*$',x)]
r,R2,p=nums[:45],nums[45:90],nums[90:135]
assert len(nums)==135
N={'ICC':[71,44,106,82],'MGV':[140,95,87,43],'A1':[96,183,154,183]}
rows=[(f,a,g,N[a][i]) for f in('3B','3D','3F') for a in N for i,g in enumerate(('P20','P30','P40','P50'))]
rows+=[(f,'MGV','WN P50',132) for f in('S5A','S5B','S5C')]+[(f,'A1','WN P50',448) for f in('S5D','S5E','S5F')]+[(f,'A1','Odd P50',306) for f in('S5G','S5H','S5I')]
T=[(*q,float(a),float(b),float(c)) for q,a,b,c in zip(rows,r,R2,p)]
if __name__=='__main__':
  for f,a,g,n,x,y,z in T:
    s=abs(x)*math.sqrt((n-2)/(1-x*x)); pn=math.erfc(s/math.sqrt(2))
    bad=abs(x*x-y)>.0006 or abs(pn-z)>.03
    print(f,a,g,n,x,y,z,'r2=%.4f p~%.4f'%(x*x,pn),'<<<' if bad else '')
E
python $TMPDIR/tab.py
python - <<'E'
for k,v,d in [('1F',[71,44,106,82],302),('1G',[140,95,87,43],364),('1H',[96,183,154,183],615),('1I20',[71,140,96],309),('1I30',[44,95,183],321),('1I40',[106,87,154],346),('1I50',[82,43,183],307),('5Ds',[6,23,12,7,20,11],78),('5Di',[9,12,10,6,20,13],64),('5Dd',[81,148,132,170,325,282],1137),('6D',[101,142,80,105],424),('5G FS',[11,27,10,26,50,35],398),('5G RS',[70,121,122,144,275,247],398),('5F FS',[12,30,14,27,69,39],0),('5F RS',[84,153,140,156,379,267],0)]: print(k,sum(v)-1,d)
E
```

Result: not kept, because it reads the paper's text.

**Agent**

Those checks locate the misprints: Table S1 has five rows whose r, R squared and p disagree, and four printed df values don't match the unit counts. Now writing the claims file.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import sys,re; sys.path.insert(0,sys.argv[1])
from tab import T
def stats(fig,areas=None):
    out=[]
    for f,a,g,n,r,R2,p in T:
        if f not in fig or (areas and a not in areas): continue
        rs='r = -0.210' if f=='S5E' else f'r = {r:.4f}'
        out.append(f"""  - about: CSI against {dict(zip(('3B','3D','3F','S5A','S5B','S5C','S5D','S5E','S5F','S5G','S5H','S5I'),('spontaneous activity','bandwidth','threshold')*4))[f]}, {a} {g} (Figure {f})
    test: Pearson correlation, two-tailed
    statistic: {rs}, R squared = {R2:.4f}
    p: {p:.4f}""")
    return '\n'.join(out)
def exp(ctrl):
    name={'3B':'spontaneous activity','3D':'bandwidth','3F':'threshold','S5A':'spontaneous activity','S5B':'bandwidth','S5C':'threshold','S5D':'spontaneous activity','S5E':'bandwidth','S5F':'threshold','S5G':'spontaneous activity','S5H':'bandwidth','S5I':'threshold'}
    out=[]
    for f,a,g,n,r,R2,p in T:
        if f.startswith('3')!=ctrl: continue
        out.append(f"""  - quantity: Pearson r of CSI with {name[f]}, {a} {g} (Figure {f})
    value: {r}
    tolerance: {max(.005,round(abs(r)*.1,4))}""")
    return '\n'.join(out)
s=open(sys.argv[1]+'/t.yaml').read()
s=re.sub(r'^@S (.*)$',lambda m:stats(*eval(m[1])),s,flags=re.M)
s=re.sub(r'^@E (.*)$',lambda m:exp(eval(m[1])),s,flags=re.M)
open('claims/valerio-2024.yaml','w').write(s)
E
cat > $TMPDIR/t.yaml <<'E'
# Claims for Valerio, Rock, Jenni, Ferro and Barkat (2024), "Sequential maturation of
# stimulus-specific adaptation in the mouse lemniscal auditory system", Science Advances 10, eadi7624,
# whose data are in DRYAD:rn8pk0pj5.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as open access JATS in Europe PMC (PMC10776000), flattened to text,
# with main text, figure legends and Materials and Methods, and the supplementary PDF (Figures S1 to S7
# with legends, Table S1). Supplement pages 3, 4, 6, 7, 9 and 11 were also read as page images, for the
# significance marks of Figures S2, S4 and S6 and for the layout of Table S1. No PDF of the main text
# was supplied, so the marks and box plots of the main figures were not seen; what is said of them comes
# from the legends and the text.
#
# Archive description read: the title and description of the Dryad record, through DataCite. That
# description includes a guide to the files (per-unit values by figure panel, for Figures 1F to 1H, 2A,
# 2C, 2D, 3A, 3C, 3E, 4C, 4E, 4H, 5D, 5F, 5G and 6C to 6H). No file, and no value, was opened or seen.
# No criterion below takes a method from it.
#
# Code read: the paper links no analysis code of its own ("custom software in MATLAB"). It links one
# toolbox, https://github.com/espenhgn/CSDplotter (read at commit
# ea083be8ffe4581950f0da672d59512748f8982b), of which it used an adapted, unpublished version of
# my_standardCSD.m. That function takes the negative second spatial derivative of the potential times a
# conductivity, with optional repetition of the end contacts (Vaknin) and optional spatial filtering. It
# settles nothing about how units, CSI or tests were handled. The layers were assigned by hand.
#
# Data the paper used, as it reports them. Awake, head-fixed, passively listening mice, C57BL/6J, both
# sexes, in age groups P20, P30, P40 and P50 (P50 and older). Acute silicon probe recordings (1 x 32 in
# ICC, 4 x 16 in MGV and A1) at 24,414 Hz, sorted with KiloSort and Phy; "unit" is a single or multiunit.
#   Control units kept for CSI (Figure 1F to 1H legend).
#     ICC  P20 71 (5 mice), P30 44 (5), P40 106 (5), P50 82 (6)
#     MGV  P20 140 (5), P30 95 (6), P40 87 (5), P50 43 (5)
#     A1   P20 96 (7), P30 183 (6), P40 154 (5), P50 183 (7)
#   Exposed from P20 to P50, recorded at P50. White noise (WN, 75 dB SPL, continuous), MGV 132 units (5
#     mice), A1 448 (7 mice). Oddball (Odd, 11 and 16.5 kHz, 3 hours a day), A1 306 (4 mice).
#   Optogenetics, light off and light on in the same units. PV-ChR2, MGV P20 101 units (7 mice), P30 142
#     (7), P40 80 (6), P50 105 (5), and ICC P40 163 (6). Ntsr1-Arch, MGV P40 71 (5).
#   Stimuli. Oddball paradigm of 10 sequences with 1 to 10 standards before a deviant, each repeated 15
#     times in random order (975 tones, 825 standards and 150 deviants), 50 ms tones at 65 dB SPL, 300 ms
#     from offset to next onset, f2/f1 = 1.5, presented twice with f1 and f2 swapped. Pure tones of 4 to
#     64 kHz in 0.1-octave steps and 0 to 80 dB SPL in 5 dB steps, twice each, for the frequency response
#     area (FRA).
#   Measured per unit: SI f1, SI f2, CSI, spontaneous activity, bandwidth at 60 dB SPL, response
#     threshold, best frequency, cortical layer, peak-to-trough time.
#
# Shared method, cited in the criteria as M1 to M6.
#   M1, units (Methods, Data analysis; Results, SSA matures sequentially, paragraph 2). FRA d' > 0.5, BF
#     from 4 to 64 kHz, onset latency below 15 ms (ICC), 30 ms (MGV) or 35 ms (A1), threshold below 70 dB
#     SPL, a significant response to the standard, the deviant or both, and SI above 0 for both f1 and
#     f2. SI of exactly 1 is kept. Open. The paper names no test, level or baseline for "significant
#     responses", so its text allows no particular reading; where the dataset identifies the units the
#     paper kept, those are the units, and a selection made from spikes rests on an assumption.
#   M2, CSI (Results, paragraphs 2 and 3; Methods, Data analysis). Spike rate 0 to 60 ms from tone onset.
#     SI fi = [DT(fi) - ST(fi)] / [DT(fi) + ST(fi)], and CSI = [DT(f1) + DT(f2) - ST(f1) - ST(f2)] /
#     [DT(f1) + DT(f2) + ST(f1) + ST(f2)], DT and ST the responses to the deviant and the standard. Rates
#     are averaged over the 15 repetitions of each sequence and then over the 10 sequences. Open, when CSI
#     is computed from spikes, how the several standards of a sequence are combined. Readings (a) mean
#     over the standards within each sequence, then over the 10 sequences; (b) mean over all 825
#     standards. The first-standard CSI of the Methods (analysis ii) is a variant; the figure cited for it
#     (fig. S3D) is not in the supplement, and no result of it is given.
#   M3, comparisons among groups (Methods, Statistical analysis; "ordinary", Figure 1 legend). One-way
#     ANOVA with equal variances over units, then Holm-Sidak's multiple comparisons, two-sided, at 0.05,
#     one unit one observation. The df printed in the legends is the total df (units minus 1). Open, the
#     family of comparisons that Holm-Sidak corrects. Readings (a) all pairs of the groups in the ANOVA;
#     (b) only the pairs the claim names.
#   M4, control against exposed mice (Methods, Statistical analysis; Figure 4 legend). Unpaired Student's
#     t test over units, two-sided at 0.05. The two-sided form is not stated and is the standard choice.
#   M5, light on against light off (Methods, Statistical analysis; Figure 6 legend). Paired Student's t
#     test over units, two-sided (not stated, the standard choice) at 0.05.
#   M6, functional properties (Results, SSA maturation does not correlate, paragraphs 1 to 3; Methods,
#     Data analysis). The FRA is taken from 0 to 60 ms from tone onset, smoothed by a 4 x 4 median
#     filter, and bounded at 20% of the maximal response. Bandwidth is the range of frequencies the unit
#     responds to at 60 dB SPL; threshold is the lowest sound level that triggers a response to a pure
#     tone. Open. The unit of bandwidth, readings (a) octaves, as the tones are spaced, (b) kHz. The
#     window of spontaneous activity is not given and the text allows no particular reading, so a value
#     computed from spikes rests on an assumption.
#   Correlations of a property with CSI are Pearson, two-tailed, per area and age (Table S1 legend).
#
# Places where the paper disagrees with itself, found from its text alone.
#   Figure 1I prints df = 309 at P20, where its unit counts give 306. Figure 5D prints df = 64 for the
#     input layer (counts give 69), Figure 6D df = 424 (427), and Figure 5G f = 2.21, df = 398, which
#     matches no grouping of its counts.
#   Figure 4C prints "n.s., P < 0.05" for control against WN P50; n.s. and the text make it P > 0.05.
#   Figure 4H gives A1 "P20 versus P30/P40/P50, P < 0.0001"; Figures 1H and 4E, on the same units, and
#     the text have P20, P30 and P40 each against P50, which is followed.
#   Figure S4 names a one-way ANOVA for the fit parameters; the Methods name a Kruskal-Wallis test.
#   Figure S4E gives MGV the same f and df (12.58, 364) as Figure 1G.
#   Table S1 rows whose r, R squared and p do not agree. A1 P50 bandwidth (r = -0.2180; R squared and p
#     fit r = -0.0218), Odd A1 bandwidth (p = 0.5130; r with 306 units gives about 0.02), A1 P40 bandwidth
#     and A1 P30 threshold (R squared only), and ICC P30 spontaneous activity (p printed 0.0001, smaller by
#     r; taken as a bound).
#
# Not made claims: the example unit of Figure 1E (CSI = 0.344), the example rasters, the anatomical and
# tonotopic identification of the areas (Figure S1), and the interpretation of the results as prediction
# error, which the paper offers as a possibility.
schema_version: 2
paper: doi:10.1126/sciadv.adi7624
claims:
- id: fig1f-icc-csi-stable
  statement: In ICC the common SSA index (CSI) is low and does not change significantly from P20 to P50.
  source: Results, SSA matures sequentially along the central auditory system, paragraph 3; Figure 1F
  quote: ICC units have low deviance sensitivities (small CSIs), which do not change significantly across
    adolescence
  statistics:
  - test: one-way ANOVA with multiple comparisons (Holm-Sidak)
    statistic: f = 0.51, df = 302
    p: 0.05
    p_relation: ">"
    n: P20 71, P30 44, P40 106, P50 82 units
  criterion: A claim of absence, judged on the paper's test (M3) of per-unit CSI (M1, M2) across the four
    ages. Reproduced when the ANOVA has p >= 0.05 and no pair of ages differs at adjusted p < 0.05; not
    reproduced otherwise. The group means and the recomputed f and total df are reported beside the
    printed ones. That CSI is low is judged in fig1i-icc-lowest.
- id: fig1g-mgv-csi-drops-p30
  statement: In MGV the CSI is strong at P20, decreases significantly by P30 and is stable at P40 and P50.
  source: Results, SSA matures sequentially along the central auditory system, paragraph 3; Figure 1G;
    pairs in Figure 4C legend
  quote: In MGV, P20 units have a strong CSI. However, at P30, deviance sensitivity significantly
    decreases and stabilizes for the P40 and P50 groups
  statistics:
  - about: MGV across ages; P20 against each of P30, P40 and P50
    test: one-way ANOVA with multiple comparisons (Holm-Sidak)
    statistic: f = 12.58, df = 364
    p: 0.0001
    p_relation: "<"
    n: P20 140, P30 95, P40 87, P50 43 units
  criterion: Per-unit CSI (M1, M2) by the paper's test (M3); the pairs are those of the Figure 4C legend.
    Reproduced when the ANOVA has p < 0.05, P20 is higher than each of P30, P40 and P50 at adjusted p <
    0.05, and no pair among P30, P40 and P50 differs at adjusted p < 0.05 (stable). Partially reproduced
    when P20 exceeds P30 significantly but another part fails. Not reproduced otherwise.
- id: fig1h-a1-csi-drops-p50
  statement: In A1 the CSI is strong from P20 to P40 and drops significantly at P50.
  source: Results, SSA matures sequentially along the central auditory system, paragraph 3; Figure 1H;
    pairs in Figure 4E legend
  quote: For A1 units, CSI is strong from P20 to P40 but significantly drops at P50, showing a decrease in
    deviance sensitivity at this later maturation stage
  statistics:
  - about: A1 across ages; each of P20, P30 and P40 against P50
    test: one-way ANOVA with multiple comparisons (Holm-Sidak)
    statistic: f = 28.05, df = 615
    p: 0.0001
    p_relation: "<"
    n: P20 96, P30 183, P40 154, P50 183 units
  criterion: Per-unit CSI (M1, M2) by the paper's test (M3); the pairs are those of the Figure 4E legend.
    Reproduced when the ANOVA has p < 0.05 and P50 is lower than each of P20, P30 and P40 at adjusted p <
    0.05. Partially reproduced when it is lower than one or two of them. Not reproduced otherwise. The
    pairs among P20, P30 and P40 are reported without being judged, as the text does not say that they
    are equal.
- id: fig1-sequential-maturation
  statement: SSA matures sequentially along the lemniscal pathway, before P20 in ICC, by P30 in MGV and
    only by P50 in A1.
  source: Results, SSA matures sequentially along the central auditory system, paragraph 5; Figure 1F to 1H
  quote: Our data suggest an earlier development of ICC (<P20), whereas MGV refines until P30 and A1 later
    in time (≥P50), showing a sequential maturation of SSA across the central auditory system.
  depends_on:
  - fig1f-icc-csi-stable
  - fig1g-mgv-csi-drops-p30
  - fig1h-a1-csi-drops-p50
  criterion: The paper draws this from the three area results and gives no further test. Reproduced when
    all three claims it depends on are reproduced; partially reproduced when the MGV decrease at P30 and
    the A1 decrease at P50 against P40 both hold but another part fails; not reproduced otherwise.
- id: fig1i-icc-lowest
  statement: ICC has a significantly lower CSI than MGV and A1 at every age.
  source: Results, SSA matures sequentially along the central auditory system, paragraph 4; Figure 1I
  quote: ICC presents a significantly lower CSI compared to the other areas across ages
  statistics:
  - about: P20, ICC versus MGV/A1
    test: one-way ANOVA with multiple comparisons (Holm-Sidak)
    statistic: f = 46.83, df = 309
    p: 0.001
    p_relation: "<"
  - about: P30, ICC versus MGV; the legend also gives P = 0.007 and P = 0.022 without saying for which pairs
    test: one-way ANOVA with multiple comparisons (Holm-Sidak)
    statistic: f = 20.97, df = 321
    p: 0.022
  - about: P40, ICC versus MGV/A1
    test: one-way ANOVA with multiple comparisons (Holm-Sidak)
    statistic: f = 62.75, df = 346
    p: 0.001
    p_relation: "<"
  - about: P50, ICC versus MGV; the pair that carries P = 0.007 or P = 0.022 is not stated
    test: one-way ANOVA with multiple comparisons (Holm-Sidak)
    statistic: f = 10.39, df = 307
    p: 0.022
  criterion: Per-unit CSI (M1, M2); at each age a one-way ANOVA over the three areas (M3; Figure 1I
    legend). Reproduced when ICC is lower than MGV and lower than A1 at adjusted p < 0.05 at all four
    ages, eight comparisons. Partially reproduced when five to seven hold, naming those that fail. Not
    reproduced otherwise. The p-values recorded for P30 and P50 are the largest the legend gives, since
    it does not say which pair has which.
- id: fig1i-a1-against-mgv
  statement: The CSI of A1 is similar to that of MGV at P20 and P50 and higher than that of MGV at P30 and
    P40.
  source: Results, SSA matures sequentially along the central auditory system, paragraph 4; Figure 1I
  quote: A1 presents similar (P20 and P50) or stronger (P30 and P40) CSI as compared to MGV
  criterion: The same ANOVA and comparisons as fig1i-icc-lowest (M3; Figure 1I legend), pair A1 against
    MGV. Reproduced when A1 is higher at adjusted p < 0.05 at P30 and at P40 and the pair does not differ
    at adjusted p < 0.05 at P20 and at P50. Partially reproduced when two or three of the four ages come
    out so. Not reproduced otherwise. The legend does not say which p-value belongs to this pair, so none
    is recorded.
- id: figs2a-si-distributions
  statement: SI values for f1 and f2 cluster close to 0 in ICC at all ages, are scattered in MGV at P20 and
    lower from P30, and are scattered in A1 from P20 to P40 with a clear decrease only at P50.
  source: Results, SSA matures sequentially along the central auditory system, paragraph 2; Figure S2A
  quote: In ICC, neurons show a weak SSA across the ages studied (P20 to P50), with SI f 1 and SI f 2
    values clustered close to 0. In MGV, P20 mice show a scattered distribution of SI values for both
    frequencies. However, at P30, P40, and P50, the values decrease.
  criterion: The paper shows scatter plots and names no measure or test. Open, the summary of "clustered
    close to 0" and "decrease". Readings (a) the median and (b) the mean of SI f1 and of SI f2 per area
    and age (M1, M2), the two summaries the paper draws in its box plots. Reproduced when, for both
    frequencies, ICC is below MGV and A1 at every age, MGV at P30, P40 and P50 is below MGV at P20, and
    A1 at P50 is below A1 at P20, P30 and P40. Partially reproduced when this holds for one frequency
    only. Not reproduced otherwise.
- id: figs2c-csi-without-si-1
  statement: The developmental changes of CSI are the same when units that respond to a frequency only as
    deviant (SI = 1) are removed.
  source: Results, SSA matures sequentially along the central auditory system, paragraph 4; Figure S2C
  quote: the results were similar when including all units (including those with SI f i < 0; fig. S2B) or
    when removing units responding to a frequency only in the deviant and not in the standard position (SI
    f i = 1; fig. S2C)
  statistics:
  - about: MGV, P20 against each of P30, P40 and P50 (three marks in Figure S2C)
    test: one-way ANOVA with multiple comparisons
    statistic: f = 11.31, df = 273
    p: 0.001
    p_relation: "<"
    n: P20 97, P30 75, P40 64, P50 38 units
  - about: A1, each of P20, P30 and P40 against P50 (three marks in Figure S2C)
    test: one-way ANOVA with multiple comparisons
    statistic: f = 17.54, df = 416
    p: 0.001
    p_relation: "<"
    n: P20 59, P30 118, P40 103, P50 137 units
  criterion: The units of M1 with SI f1 and SI f2 both below 1 (Figure S2C legend), tested as in M3 within
    each area. Reproduced when ICC shows no pair of ages differing at adjusted p < 0.05 (f = 0.58, df =
    230, n.s.), MGV at P20 is higher than at P30, P40 and P50, and A1 at P50 is lower than at P20, P30 and
    P40, each at adjusted p < 0.05. Partially reproduced when two of the three areas come out so. Not
    reproduced otherwise. Figure S2C also marks A1 P20 against P30 (one mark), which is reported.
- id: figs2b-csi-all-units
  statement: The developmental changes of CSI are similar when all units are included, also those with a
    negative SI.
  source: Results, SSA matures sequentially along the central auditory system, paragraph 4; Figure S2B
  quote: the results were similar when including all units (including those with SI f i < 0; fig. S2B)
  criterion: All units of M1 without the condition on SI (counts in the Figure S2B legend, ICC 218, 226,
    295, 261, MGV 269, 208, 275, 121, A1 225, 434, 340, 346 at P20, P30, P40, P50). Figure S2B is a
    scatter plot and the paper reports no test on these units; the test of Figure 1 (M3) is used, since
    the sentence compares with those results. Reproduced when ICC shows no pair of ages differing at
    adjusted p < 0.05, MGV at P20 is higher than at P30, P40 and P50, and A1 at P50 is lower than at P20,
    P30 and P40, each at adjusted p < 0.05. Partially reproduced when two of the three areas come out so.
    Not reproduced otherwise.
- id: figs2de-both-sexes
  statement: The decrease of A1 CSI at P50 is found in female and in male mice.
  source: Results, SSA matures sequentially along the central auditory system, paragraph 4; Figure S2D and
    S2E
  quote: The results were not sex specific (fig. S2, D and E)
  statistics:
  - about: females, P20 against P50 (pair read from Figure S2D)
    test: one-way ANOVA with multiple comparisons
    statistic: f = 5.85, df = 270
    p: 0.001
    n: P20 65, P30 129, P40 34, P50 43 cells
  - about: females, P40 against P50 (pair read from Figure S2D)
    test: one-way ANOVA with multiple comparisons
    p: 0.0075
  - about: females, P30 against P50 (value printed in Figure S2D)
    test: one-way ANOVA with multiple comparisons
    p: 0.09
  - about: males, each of P20, P30 and P40 against P50 (pairs read from Figure S2E)
    test: one-way ANOVA with multiple comparisons
    statistic: f = 21.45, df = 344
    p: 0.001
    p_relation: "<"
    n: P20 31, P30 54, P40 120, P50 140 cells
  criterion: A1 units of M1 split by the sex of the mouse, tested as in M3 within each sex (Figure S2D and
    S2E legend). Reproduced when, in each sex, P50 is lower than P20 and than P40 at adjusted p < 0.05 and,
    in males, than P30 as well. Partially reproduced when that holds in one sex only. Not reproduced
    otherwise. The test is run within sexes as the paper did; it reports no interaction of sex and age.
- id: figs3-bf-sampling
  statement: The changes in CSI are not explained by which best frequencies were sampled in each group or by
    the distance of the best frequency from the deviant tone.
  source: Results, SSA matures sequentially along the central auditory system, paragraph 4; Figure S3B and
    S3C
  quote: We also verified that these changes in CSI were not due to different neuronal sampling among the
    different age groups or areas (fig. S3, A and B) nor choice of f 1 and f 2 (BF distance to deviant;
    fig. S3C).
  criterion: The paper shows scatter plots of CSI against BF and against the distance of BF from the
    deviant, titled as not correlated, with no coefficient. Its Methods name the Pearson correlation for
    relations of functional properties and experimental parameters with CSI across ages and areas
    (Statistical analysis), and that is the test, per area and age, two-tailed at 0.05 as in Table S1. A
    claim of absence, reproduced when no area and age is significant for either variable, not reproduced
    when any is. Open, which deviant the distance is taken from, since each unit has two, and its unit.
    Readings (a) each deviant frequency separately, in octaves; (b) the nearer of the two, in octaves.
- id: fig2a-adaptation-first-trials
  statement: Responses to the standard adapt within the first few trials of a session, at all ages and in all
    areas.
  source: Results, Adaptation of the responses to the standard, paragraph 1; Figure 2A
  quote: It was clear that the adaptation to the standard happened within the first few trials of each
    session (975 trials) across ages and areas
  criterion: The population average response to each standard, normalized to the first standard of the
    session (Figure 2A legend; Methods, Data analysis). The paper gives no measure of when adaptation is
    complete, except that most of it falls in the first repetition of each sequence, 65 tones or 22.7 s
    (Results, paragraph 2). Open, the summary compared. Readings (a) the decrease from the first standard
    to the mean of those in the first 22.7 s is larger than any further decrease from that mean to the
    mean of the standards from 22.7 to 100 s; (b) the time constant tau of the fit of
    figs4-exponential-fits is below 22.7 s. Reproduced when this holds in all 12 groups of area and age,
    partially when it holds in 7 to 11, not reproduced otherwise.
- id: fig2a-steady-state-gap-a1
  statement: The difference between the steady-state responses to the standard and to the deviant is larger in
    A1 than in MGV or ICC.
  source: Results, Adaptation of the responses to the standard, paragraph 1; Figures 2A, S4A and S4B
  quote: the difference between the steady-state responses of the standard and the deviant tones was larger
    in A1 than in MGV or ICC
  criterion: The steady state is the asymptote a of the exponential fit (Methods, Data analysis; Figure S4C),
    and the difference is a of the deviant minus a of the standard, each normalized to its own first tone.
    The paper reports no test. Open, how ages are combined. Readings (a) the mean difference over the four
    ages; (b) the difference at each age. Reproduced when A1 exceeds both MGV and ICC, under (b) at every
    age. Partially reproduced when A1 exceeds only one of them under (a), or both at two or three ages
    under (b). Not reproduced otherwise.
- id: figs4-exponential-fits
  statement: Time constants and asymptotes of single exponential fits to the standard and deviant responses
    differ significantly across ages, but the fits are poor and the changes do not match those of CSI.
  source: Results, Adaptation of the responses to the standard, paragraph 1; Figure S4A to S4D
  quote: found that both the time constants (tau) and the asymptotes (coefficient a ) were changing
    significantly across age groups (fig. S4, A to D). However, these changes cannot fully explain the
    changes observed in SSA ... the data were not well fitted by a single exponential function as reflected
    in the low r 2 values
  statistics:
  - about: three-mark pairs of ages in Figure S4C and S4D; other pairs carry one or two marks or n.s.
    test: one-way ANOVA with multiple comparisons in the legend, Kruskal-Wallis in the Methods
    p: 0.001
    p_relation: "<"
    n: 1000 iterations per group
  criterion: The average response normalized to the first tone, over the first 75 standards or 25 deviants,
    is fitted with (1 - a) exp(-t/tau) + a in 1000 iterations of 80% of the data drawn with MATLAB
    datasample, and the 1000 values of a and tau are compared across ages within each area (Methods, Data
    analysis). The test is the Kruskal-Wallis test of the Methods; the ANOVA of the legend is a variant.
    Open. What is resampled, readings (a) units, (b) tones; both with replacement, the default of
    datasample. Bounds and starting values of the fit are not given; a standard least-squares fit is used
    and said to be one. Reproduced when the test has p < 0.05 for a and for tau, for standard and deviant,
    in MGV and in A1, the areas whose CSI changes, and the ages do not order the standard asymptote as the
    inverse of mean CSI in both areas. Partially reproduced when only the tests hold. Not reproduced
    otherwise. The p-values depend on the number of iterations, which the notebook should say. The paper
    prints no r2, so the r2 of each fit is reported and not judged.
- id: figs4e-csi-without-first-repetitions
  statement: The developmental changes of CSI remain when the first repetition of each sequence, where most of
    the adaptation happens, is removed.
  source: Results, Adaptation of the responses to the standard, paragraph 2; Figure S4E
  quote: The results show the same developmental changes of CSI for ICC, MGV, and A1 (fig. S4E)
  statistics:
  - about: MGV, P20 against each of P30, P40 and P50 (pairs read from Figure S4E)
    test: one-way ANOVA with multiple comparisons
    statistic: f = 12.58, df = 364
    p: 0.001
    p_relation: "<"
    n: P20 140, P30 90, P40 93, P50 42 units
  - about: A1, each of P20, P30 and P40 against P50 (pairs read from Figure S4E)
    test: one-way ANOVA with multiple comparisons
    statistic: f = 25.07, df = 618
    p: 0.001
    p_relation: "<"
    n: P20 97, P30 186, P40 154, P50 182 units
  criterion: CSI (M2) from repetitions 2 to 15 of each sequence, 65 tones left out (Figure S4E legend),
    tested as in M3. The unit counts differ from Figure 1, so SI above 0 is applied to the recomputed
    values. Reproduced when ICC shows no pair of ages differing at adjusted p < 0.05 (f = 0.31, df = 304,
    n.s.), MGV at P20 is higher than at P30, P40 and P50, and A1 at P50 is lower than at P20, P30 and P40,
    each at adjusted p < 0.05. Partially reproduced when two of the three areas come out so. Not reproduced
    otherwise.
- id: fig2c-deviant-grows-with-standards
  statement: The response to the deviant increases with the number of standards that precede it.
  source: Results, Adaptation of the responses to the standard, paragraph 3; Figure 2C
  quote: Our results show an increase in response to the deviant with the number of preceding standard
  criterion: Per unit, the rate to the deviant f2 (0 to 60 ms) after 2 to 10 standards divided by the rate
    after 1 standard, shown as mean and SEM over the units of Figure 1 (Figure 2C legend; Methods, Data
    analysis). The paper reports no test and does not say whether the increase holds in every group.
    Open, what an increase is. Readings (a) the group mean is above 1 at each of 2 to 10 preceding
    standards; (b) the group mean after 10 standards is above that after 2, and that after 2 is above 1.
    Reproduced when it holds in all 12 groups of area and age, partially when it holds in 7 to 11, not
    reproduced otherwise. Open also, the order of averaging. Readings (i) divide within each unit, then
    average; (ii) divide the group means. Under (i) a unit with no response after 1 standard has no defined
    ratio and is left out.
- id: fig2d-standard-flat-within-sequence
  statement: The response to the standard does not change with the number of standards before it, at any age.
  source: Results, Adaptation of the responses to the standard, paragraph 3; Figure 2D
  quote: the response to the standard does not change across the sequences (0 to 9 preceding standards) and
    ages
  criterion: Per unit, the rate to the standard f2 (0 to 60 ms) after 1 to 9 standards divided by the rate
    after none, shown as mean and SEM over the units of Figure 1 (Figure 2D legend; Methods, Data
    analysis). A claim of absence for which the paper names no test. Open, the test. Readings (a) the
    one-way ANOVA with Holm-Sidak comparisons that the Methods use elsewhere (M3), across positions 1 to 9
    within each area and age, and across ages within each area; (b) the plotted error, each group mean at
    positions 1 to 9 within one SEM of 1. Reproduced when, under a reading, no group departs. Not
    reproduced when any does. If (a) and (b) disagree the choice rests on an assumption, and the largest
    departure from 1 is given either way. The order of averaging is open as in
    fig2c-deviant-grows-with-standards.
- id: fig3a-spontaneous-stable
  statement: Spontaneous activity does not change from P20 to P50 in ICC, MGV or A1.
  source: Results, SSA maturation does not correlate, paragraph 2; Figure 3A
  quote: We first compared the spontaneous activity of neurons in all three areas to determine whether it was
    changing across age and confirmed that this property remains similar during juvenile development
  statistics:
  - about: ICC across ages
    test: one-way ANOVA with multiple comparisons
    statistic: f = 0.14, df = 302
    p: 0.05
    p_relation: ">"
  - about: MGV across ages
    test: one-way ANOVA with multiple comparisons
    statistic: f = 0.91, df = 364
    p: 0.05
    p_relation: ">"
  - about: A1 across ages
    test: one-way ANOVA with multiple comparisons
    statistic: f = 2.52, df = 615
    p: 0.05
    p_relation: ">"
  criterion: A claim of absence, judged on the paper's test (M3; Figure 3A legend) of per-unit spontaneous
    activity (M6) across ages, within each area, in the units of Figure 1. Reproduced when no ANOVA has p <
    0.05 and no pair of ages differs at adjusted p < 0.05 in any area; not reproduced when any does.
- id: fig3c-bandwidth-across-ages
  statement: Tuning bandwidth at 60 dB SPL is larger in ICC at P40 and in A1 at P50 than at the other ages,
    and is otherwise stable, including in MGV.
  source: Results, SSA maturation does not correlate, paragraph 2; Figure 3C
  quote: We found that bandwidth significantly increases in ICC at P40 and in A1 at P50, while it stays
    stable otherwise
  statistics:
  - about: ICC, P20 versus P40 (ANOVA f = 7.48, df = 302)
    test: one-way ANOVA with multiple comparisons
    p: 0.0001
  - about: ICC, P30 versus P40
    test: one-way ANOVA with multiple comparisons
    p: 0.0063
  - about: ICC, P40 versus P50
    test: one-way ANOVA with multiple comparisons
    p: 0.0490
  - about: MGV across ages
    test: one-way ANOVA with multiple comparisons
    statistic: f = 1.24, df = 363
    p: 0.05
    p_relation: ">"
  - about: A1, P20 versus P50 (ANOVA f = 14.52, df = 603)
    test: one-way ANOVA with multiple comparisons
    p: 0.0003
  - about: A1, P30 versus P50, and P40 versus P50
    test: one-way ANOVA with multiple comparisons
    p: 0.0001
    p_relation: "<"
  criterion: Per-unit bandwidth (M6) by the paper's test (M3; Figure 3C legend). The printed df are 1 (MGV)
    and 12 (A1) below the unit counts, so units without a bandwidth at 60 dB SPL are taken as left out.
    Reproduced when ICC at P40 is larger than at P20, P30 and P50, A1 at P50 is larger than at P20, P30 and
    P40, each at adjusted p < 0.05, and no other pair of ages in any area differs. Partially reproduced
    when ICC at P40 exceeds P20 and A1 at P50 exceeds P20 but another part fails. Not reproduced otherwise.
- id: fig3e-threshold-decreases
  statement: The response threshold is stable in ICC and decreases from P20 to P50 in MGV and in A1.
  source: Results, SSA maturation does not correlate, paragraph 3; Figure 3E
  quote: Although the threshold is stable in ICC, it decreases significantly in MGV and A1 during adolescence
    (between P20 and P50 groups
  statistics:
  - about: ICC across ages
    test: one-way ANOVA with multiple comparisons
    statistic: f = 1.18, df = 302
    p: 0.05
    p_relation: ">"
  - about: MGV, P20 versus P50 (ANOVA f = 4.45, df = 364)
    test: one-way ANOVA with multiple comparisons
    p: 0.0043
  - about: A1, P20 versus P50 (ANOVA f = 4.68, df = 615)
    test: one-way ANOVA with multiple comparisons
    p: 0.0012
  criterion: Per-unit threshold (M6) by the paper's test (M3; Figure 3E legend). Reproduced when no pair of
    ages differs in ICC and P50 is lower than P20 in MGV and in A1, each at adjusted p < 0.05. Partially
    reproduced when two of the three areas come out so. Not reproduced otherwise.
- id: fig3b-csi-spontaneous-uncorrelated
  statement: CSI is not related to spontaneous activity across ages and areas.
  source: Results, SSA maturation does not correlate, paragraph 3; Figure 3B; Table S1
  quote: our data indicate that SSA maturation does not relate to spontaneous activity, bandwidth, or
    threshold changes of the auditory neurons
  statistics:
@S ('3B',)
  criterion: A claim of absence, judged on the paper's test, the two-tailed Pearson correlation of per-unit
    CSI (M1, M2) with spontaneous activity (M6) at 0.05, per area and age (Table S1 legend). Reproduced
    when none of the 12 is significant, not reproduced when any is. The paper's own Table S1 has two
    significant correlations here (ICC P30 and MGV P20), so an exact match with the table does not support
    the sentence as written; the size of each correlation is reported.
- id: fig3d-csi-bandwidth-uncorrelated
  statement: CSI does not correlate with tuning bandwidth at any age in any area.
  source: Results, SSA maturation does not correlate, paragraph 2; Figure 3D; Table S1
  quote: bandwidth does not correlate with CSI across all ages and nuclei studied ( Fig. 3D and table S1),
    indicating that changes in bandwidth cannot explain the observed maturation in SSA
  statistics:
@S ('3D',)
  criterion: A claim of absence, judged on the paper's test, the two-tailed Pearson correlation of per-unit
    CSI (M1, M2) with bandwidth (M6) at 0.05, per area and age (Table S1 legend). Reproduced when none of
    the 12 is significant, not reproduced when any is. The paper's own Table S1 has a significant
    correlation at A1 P30 (p = 0.0013), so an exact match with the table does not support the sentence as
    written; the size of each correlation is reported.
- id: fig3f-csi-threshold-uncorrelated
  statement: CSI does not correlate with response threshold in MGV or A1, where the threshold decreases.
  source: Results, SSA maturation does not correlate, paragraph 3; Figure 3F; Table S1
  quote: this decrease does not correlate with changes in CSI, neither in MGV nor in A1
  statistics:
@S ('3F',),('MGV','A1')
  criterion: A claim of absence, judged on the paper's test, the two-tailed Pearson correlation of per-unit
    CSI (M1, M2) with threshold (M6) at 0.05, per age in MGV and in A1 (Table S1 legend). Reproduced when
    none of the eight is significant, not reproduced when any is. The paper's own Table S1 has significant
    correlations at A1 P40 and A1 P50, so an exact match with the table does not support the sentence as
    written; the size of each correlation is reported, with those of ICC.
- id: tables1-control-coefficients
  statement: Table S1 gives the Pearson coefficients of CSI with spontaneous activity, bandwidth and threshold
    for the 12 control groups, most of them small.
  source: Table S1, rows Fig. 3B, 3D and 3F
  inferred: Numbers from Table S1; no sentence of the text states them.
  expected:
@E True
  criterion: The Pearson coefficient over the units of each group (Table S1 legend; M1, M2, M6). The tolerance
    is 10% of the printed value but not less than 0.005, as 10% of a coefficient near zero would be finer
    than a rounding of the inputs. The A1 P50 bandwidth row disagrees with itself; readings (a) r =
    -0.2180 as printed, (b) r = -0.0218, which its R squared (0.0005) and p (0.7726) imply. Reproduced when
    all 36 are within tolerance, that row under either reading. Partially reproduced when at least 18 are.
    Not reproduced otherwise.
- id: fig4c-wn-mgv-unchanged
  statement: Continuous white noise from P20 to P50 does not change the CSI of MGV units at P50.
  source: Results, Auditory experience affects SSA maturation in A1 but not in MGV, paragraph 1; Figure 4C
  quote: Compared to the control P50 group, the WN-exposed P50 mice did not show any difference in the CSI
    values of MGV units
  criterion: A claim of absence, judged on the paper's test, the unpaired t test (M4; Figure 4 legend) of
    per-unit CSI (M1, M2) in control P50 (43 units) against WN-exposed P50 (132 units, 5 mice). Reproduced
    when p >= 0.05, not reproduced when p < 0.05, with the difference of means given either way. The legend
    prints "n.s., P < 0.05", read as P > 0.05 from "n.s." and the text, so no p-value is recorded.
- id: fig4e-wn-a1-prevents-decrease
  statement: Continuous white noise from P20 to P50 prevents the decrease of A1 CSI at P50, leaving exposed mice
    with CSI above controls and closer to that of younger mice.
  source: Results, Auditory experience affects SSA maturation in A1 but not in MGV, paragraph 1; Figure 4E
  quote: WN exposure during adolescence prevented the decrease of deviance sensitivity at P50, with the
    exposed group showing CSI values closer to the younger control mice
  statistics:
  - about: control P50 versus WN P50
    test: unpaired t test
    p: 0.0001
    p_relation: "<"
    n: 183 control and 448 WN-exposed units (7 mice each)
  criterion: Per-unit CSI (M1, M2), control P50 against WN-exposed P50 by the unpaired t test (M4; Figure 4
    legend). "Closer" is read on the group means that the box plots show, as the paper names no test for
    it. Reproduced when the WN mean is higher at p < 0.05 and lies nearer to the mean of the P40 control
    group than to that of the P50 control group. Partially reproduced when only the first holds. Not
    reproduced otherwise. "Younger control mice" can also be read as P20, P30 and P40 pooled, which is the
    second reading.
- id: fig4h-oddball-a1-prevents-decrease
  statement: Daily exposure to the oddball paradigm from P20 to P50 also prevents the decrease, with a larger A1
    CSI at P50 than in controls.
  source: Results, Auditory experience affects SSA maturation in A1 but not in MGV, paragraph 2; Figure 4H
  quote: overexposure to surprising sounds during adolescence also prevented the decrease of SSA at P50 in A1,
    with the oddball-exposed group showing significantly larger CSI values than the control group
  statistics:
  - about: control P50 versus Odd P50
    test: unpaired t test
    p: 0.0001
    p_relation: "<"
    n: 183 control units (7 mice) and 306 Odd-exposed units (4 mice)
  criterion: Per-unit CSI (M1, M2), control P50 against Odd-exposed P50 by the unpaired t test (M4; Figure 4
    legend). Reproduced when the Odd mean is higher at p < 0.05, not reproduced otherwise.
- id: figs5-wn-properties
  statement: White noise exposure does not change spontaneous activity, bandwidth or threshold in MGV, nor
    bandwidth in A1, and slightly lowers the threshold in A1.
  source: Results, Auditory experience affects SSA maturation in A1 but not in MGV, paragraph 3; Figure S5A to
    S5F
  quote: The WN-exposed mice did not show alterations in spontaneous activity, bandwidth, or threshold in MGV
    nor in bandwidth in A1, as compared to control mice. Although the response threshold in A1 was slightly
    decreased in WN-exposed mice
  statistics:
  - about: threshold, A1, control against WN-exposed (Figure S5F)
    test: unpaired Student's t test
    p: 0.035
  - about: spontaneous rate, bandwidth and threshold in MGV, spontaneous rate and bandwidth in A1 (n.s. in each)
    test: unpaired Student's t test
    p: 0.05
    p_relation: ">"
  criterion: Per-unit properties (M6) of control P50 against WN-exposed P50 by the unpaired t test (M4; Figure
    S5 legend). Reproduced when the A1 threshold is lower in exposed mice at p < 0.05 and the other five
    comparisons have p >= 0.05. Partially reproduced when the A1 threshold result holds and one or two of
    the others are significant, or when all five are n.s. and the threshold is not lower. Not reproduced
    otherwise.
- id: figs5-odd-properties
  statement: Oddball exposure increases bandwidth in A1 and leaves spontaneous activity and threshold unchanged.
  source: Results, Auditory experience affects SSA maturation in A1 but not in MGV, paragraph 3; Figure S5G to
    S5I
  quote: In the oddball-exposed mice, the bandwidth was increased compared to control mice but again without any
    correlation to CSI values, whereas spontaneous activity and the response threshold were unchanged
  statistics:
  - about: bandwidth, A1, control against Odd-exposed (Figure S5H)
    test: unpaired Student's t test
    p: 0.009
  - about: spontaneous rate, A1, control against Odd-exposed (Figure S5G)
    test: unpaired Student's t test
    p: 0.05
    p_relation: ">"
  criterion: Per-unit properties (M6) of control P50 against Odd-exposed P50 by the unpaired t test (M4; Figure
    S5 legend). The legend labels panels G and I as WN-exposed A1; Table S1 and the text have them as
    Odd-exposed, which is followed. Reproduced when bandwidth is larger in exposed mice at p < 0.05 and the
    other two comparisons have p >= 0.05. Partially reproduced when bandwidth is larger and one of the
    others is significant. Not reproduced otherwise.
- id: figs5-exposed-csi-uncorrelated
  statement: The properties that changed with exposure, the A1 threshold after white noise and the A1 bandwidth
    after oddball exposure, do not correlate with CSI.
  source: Results, Auditory experience affects SSA maturation in A1 but not in MGV, paragraph 3; Figure S5F and
    S5H; Table S1
  quote: it was not correlated to CSI values (fig. S5, A to F, and table S1). In the oddball-exposed mice, the
    bandwidth was increased compared to control mice but again without any correlation to CSI values
  statistics:
@S ('S5F','S5H')
  criterion: A claim of absence, judged on the paper's test, the two-tailed Pearson correlation over exposed
    units at 0.05 (Table S1 legend; M1, M2, M6). Reproduced when neither is significant, not reproduced when
    either is. The printed p = 0.5130 for the Odd bandwidth does not follow from its r (-0.1320) with 306
    units, which gives about 0.02, so a match with the printed r would count against the sentence.
- id: tables1-exposed-coefficients
  statement: Table S1 gives the Pearson coefficients of CSI with spontaneous activity, bandwidth and threshold
    for the exposed groups.
  source: Table S1, rows Fig. S5A to S5I
  inferred: Numbers from Table S1; no sentence of the text states them.
  expected:
@E False
  criterion: The Pearson coefficient over the exposed units of each group (Table S1 legend; M1, M2, M6), with the
    tolerance of tables1-control-coefficients. Reproduced when all nine are within tolerance, partially
    reproduced when at least five are, not reproduced otherwise.
- id: fig5d-deep-layers-decrease
  statement: Within A1, CSI decreases significantly at P50 in the deep layers only; the input layer shows no
    decrease and the superficial layers a tendency that is not significant.
  source: Results, A1 SSA maturation is observed in deep but not input cortical layers, paragraph 1; Figure 5D
  quote: Only the deep layers showed a significant decrease in CSI at P50, whereas this decrease was not
    observed in the input layer. In superficial layers, there was a tendency for a similar decrease, but it
    was not significant
  statistics:
  - about: deep layers, control ages and exposed groups; the legend also gives P = 0.0120 for one unnamed pair
    test: one-way ANOVA with multiple comparisons
    statistic: f = 32.29, df = 1137
    p: 0.0001
    p_relation: "<"
    n: control P20 81, P30 148, P40 132, P50 170, WN 325, Odd 282 units
  - about: superficial layers
    test: one-way ANOVA with multiple comparisons
    statistic: f = 2.29, df = 78
    p: 0.05
    p_relation: ">"
    n: control P20 6, P30 23, P40 12, P50 7, WN 20, Odd 11 units
  - about: input layer
    test: one-way ANOVA with multiple comparisons
    statistic: f = 0.68, df = 64
    p: 0.05
    p_relation: ">"
    n: control P20 9, P30 12, P40 10, P50 6, WN 20, Odd 13 units
  criterion: Per-unit CSI (M1, M2) by layer, a unit's layer being that of the channel with its largest spike,
    against the largest short-onset sink of the CSD (Methods, Data analysis; assigned by hand). Open, the
    groups in the ANOVA. Readings (a) the six groups together, as the printed df of the superficial and
    deep layers imply; (b) the four control ages, as the legend and Methods say ("across age"), with M3 for
    the pairs. Reproduced when, in deep layers, P50 is lower than each of P20, P30 and P40 at adjusted p <
    0.05, and in input and superficial layers P50 does not differ from any of them. Partially reproduced
    when, in deep layers, P50 is lower than one or two of them and the other layers show no difference. Not
    reproduced otherwise. The superficial means are reported for the tendency.
- id: fig5d-exposure-deep-only
  statement: White noise and oddball exposure change the CSI of A1 only in the deep layers.
  source: Results, A1 SSA maturation is observed in deep but not input cortical layers, paragraph 1; Figure 5D
  quote: For the exposed mice, both the WN and Odd groups showed significant differences with the control group
    in deep layers only
  statistics:
  - about: deep layers, exposed against control P50; the legend does not say which pair has P < 0.0001 and which
      P = 0.0120
    test: one-way ANOVA with multiple comparisons, or unpaired t test
    p: 0.0120
  criterion: Per-unit CSI (M1, M2) by layer as in fig5d-deep-layers-decrease, control P50 against WN and
    against Odd. Open, the test. Readings (a) the unpaired t test, which the Figure 5 legend gives for
    comparisons across exposure (M4); (b) the Holm-Sidak comparisons of an ANOVA over all six groups, which
    the printed df imply. Reproduced when both exposed groups are higher than control in deep layers at p <
    0.05 and neither differs in superficial or input layers. Partially reproduced when both differ in deep
    layers and one also differs elsewhere, or only one differs in deep layers and none elsewhere. Not
    reproduced otherwise.
- id: fig5f-both-cell-types
  statement: In A1, both regular spiking (RS) and fast spiking (FS) units show a lower CSI at P50 and a higher CSI
    in the exposed P50 groups than in P50 controls.
  source: Results, A1 SSA maturation is observed in deep but not input cortical layers, paragraph 2; Figure 5F
  quote: For both cell populations, CSI decreased at P50 and significantly increased in the P50 groups of WN- and
    Odd-exposed mice
  statistics:
  - about: marked pairs of Figure 5F; the legend does not name them
    test: one-way ANOVA across age, unpaired t test across exposure
    p: 0.0001
    p_relation: "<"
    n: FS control 12, 30, 14, 27, WN 69, Odd 39; RS control 84, 153, 140, 156, WN 379, Odd 267 units
  - about: one pair marked as a trend, not named in the legend
    test: one-way ANOVA across age, unpaired t test across exposure
    p: 0.06
  criterion: Per-unit CSI (M1, M2) by cell type, FS for a peak-to-trough time below 0.6 ms and RS otherwise
    (Methods, Data analysis). Within each type, the four control ages by M3 and control P50 against each
    exposed group by M4 (Figure 5 legend). One pair has only P = 0.06, and the legend does not say which.
    Open, what "decreased at P50" covers. Readings (a) P50 against each of P20, P30 and P40; (b) P50
    against P40, the step at which A1 changes. Reproduced when, in both types, the P50 mean is lower for the
    pairs of the reading and both exposed means are higher than control, all at p < 0.05 with at most one
    pair between 0.05 and 0.10. Partially reproduced when that holds in one type only. Not reproduced
    otherwise.
- id: fig5g-both-cell-types-deep
  statement: The same changes with age and exposure are found in RS and FS units of the deep layers.
  source: Results, A1 SSA maturation is observed in deep but not input cortical layers, paragraph 2; Figure 5G
  quote: We observed similar results for units belonging to the deep layers ( Fig. 5G ) and to the other layers,
    although the number of units in each subgroup was small.
  statistics:
  - about: marked pairs of Figure 5G; the legend does not name them
    test: one-way ANOVA across age, unpaired t test across exposure
    statistic: f = 2.21, df = 398
    p: 0.0001
    p_relation: "<"
    n: FS control 11, 27, 10, 26, WN 50, Odd 35; RS control 70, 121, 122, 144, WN 275, Odd 247 units
  - about: another marked pair of Figure 5G, not named
    test: one-way ANOVA across age, unpaired t test across exposure
    p: 0.0023
  criterion: As fig5f-both-cell-types, with its readings, on deep-layer units only (layers as in
    fig5d-deep-layers-decrease). The legend does not say which pairs are significant, and its f and df match
    no grouping of its counts, so the direction of every pair is reported. Reproduced when, in both types,
    the P50 mean is lower for the pairs of the reading and both exposed means are higher than control, all
    at p < 0.05. Partially reproduced when all directions hold but some pairs are not significant. Not
    reproduced otherwise. The other layers have no panel and are not tested.
- id: figs6b-a1-silencing
  statement: Light activation of PV cells lowers the firing of A1 units at every age, across all layers and in the
    deep layers.
  source: Figure S6A and S6B; Results, Corticothalamic projections are implicated in SSA maturation, paragraph 1
  quote: Average spike rates of A1 neurons without the light (light off) and with the light on across age for
    neurons situated in all layers (P20, 74 cells; P30, 70 cells; P40, 62 cells; P50, 18 cells) or in deep
    layers only
  statistics:
  - about: light off against light on, all layers at each age, and deep layers at P20, P30 and P40
    test: paired Student's t test
    p: 0.0001
    p_relation: "<"
    n: all layers 74, 70, 62, 18 cells; deep layers 33, 45, 40, 9 cells (P20, P30, P40, P50)
  - about: light off against light on, deep layers at P50 (pair read from Figure S6B)
    test: paired Student's t test
    p: 0.005
  criterion: Mean spike rate per A1 unit with light off and light on by the paired t test (M5; Figure S6B
    legend), in PV-ChR2 mice. Reproduced when the rate is lower with light on at p < 0.05 in all eight
    comparisons, partially reproduced when in five to seven, not reproduced otherwise. Open, the window and
    the recording the rate is taken from. Readings (a) 0 to 60 ms from tone onset, the window the Methods
    fix for responses; (b) the 400 ms light periods of the laser calibration protocol (Methods, Auditory
    stimulations).
- id: figs6d-genotypes-similar
  statement: Without light, MGV CSI does not differ between wild-type and PV-ChR2 mice at any age.
  source: Results, Corticothalamic projections are implicated in SSA maturation, paragraph 1; Figure S6D
  quote: We verified that the CSI values in the MGV were not different between wild-type and PV-ChR2 mice without
    light stimulation (fig. S6D)
  statistics:
  - about: P20
    test: unpaired Student's t test
    p: 0.104
    n: 140 wild-type and 101 PV-ChR2 units
  - about: P30
    test: unpaired Student's t test
    p: 0.383
    n: 95 wild-type and 142 PV-ChR2 units
  - about: P40
    test: unpaired Student's t test
    p: 0.897
    n: 87 wild-type and 80 PV-ChR2 units
  - about: P50
    test: unpaired Student's t test
    p: 0.144
    n: 43 wild-type and 105 PV-ChR2 units
  criterion: A claim of absence, judged on the paper's test, the unpaired t test (M4; Figure S6D legend) of
    per-unit light-off CSI (M1, M2) at each age. Reproduced when p >= 0.05 at all four ages, not reproduced
    when any is below, with the differences of means given.
- id: fig6c-a1-silencing-lowers-mgv-csi
  statement: Silencing A1 with light significantly reduces the CSI of MGV units at P20, P30, P40 and P50.
  source: Results, Corticothalamic projections are implicated in SSA maturation, paragraph 1; Figure 6C
  quote: For all age groups, CSI in MGV was significantly reduced upon optogenetic inhibition of A1
  statistics:
  - about: P20, light off versus light on
    test: paired t test
    p: 0.0001
    n: 101 units, 7 mice
  - about: P30, light off versus light on
    test: paired t test
    p: 0.0001
    p_relation: "<"
    n: 142 units, 7 mice
  - about: P40, light off versus light on
    test: paired t test
    p: 0.0003
    n: 80 units, 6 mice
  - about: P50, light off versus light on
    test: paired t test
    p: 0.0004
    n: 105 units, 5 mice
  criterion: Per-unit CSI (M2) with light off and with light on, by the paired t test at each age (M5; Figure 6C
    legend). Reproduced when CSI is lower with light on at p < 0.05 at all four ages, partially reproduced
    when at two or three, not reproduced otherwise. Open, whether SI above 0 is required in light off only or
    in both conditions, which the paper does not say. Readings (a) light off only; (b) both.
- id: fig6c-delta-csi-size
  statement: The reduction of MGV CSI by A1 silencing grows slightly with age, from 0.127 at P20 to 0.157 at P50,
    without a significant change.
  source: Results, Corticothalamic projections are implicated in SSA maturation, paragraph 4; Figure 6C
  quote: Although not significant, we observe an increasing effect of corticothalamic projections in regulating
    MGV SSA during this developmental period (ΔCSI means ± SEM in Fig. 6C , P20 = 0.127 ± 0.039, P30 = 0.132 ±
    0.029, P40 = 0.146 ± 0.038, and P50 = 0.157 ± 0.043)
  depends_on:
  - fig6c-a1-silencing-lowers-mgv-csi
  expected:
  - quantity: mean CSI light off minus light on, MGV P20
    value: 0.127
    tolerance: 0.039
  - quantity: mean CSI light off minus light on, MGV P30
    value: 0.132
    tolerance: 0.029
  - quantity: mean CSI light off minus light on, MGV P40
    value: 0.146
    tolerance: 0.038
  - quantity: mean CSI light off minus light on, MGV P50
    value: 0.157
    tolerance: 0.043
  criterion: Mean over units of CSI light off minus CSI light on at each age; tolerances are the paper's SEM.
    The paper does not name the test behind "not significant". Open. Readings (a) the one-way ANOVA with
    Holm-Sidak comparisons across ages that it uses for CSI (M3); (b) the Pearson correlation of the
    per-unit difference with age group, which it uses for relations with CSI (Methods, Statistical
    analysis). Reproduced when all four means are within tolerance, they rise in the order P20, P30, P40,
    P50, and the test finds no difference at 0.05. Partially reproduced when the means are within tolerance
    but the order or the absence fails. Not reproduced otherwise.
- id: fig6d-no-maturation-with-light
  statement: With A1 silenced, MGV CSI no longer decreases after P20.
  source: Results, Corticothalamic projections are implicated in SSA maturation, paragraph 1; Figure 6D
  quote: When comparing CSI for all ages for the light on condition, we no longer observe a significant decrease at
    P30, P40, or P50 compared to the P20 group
  statistics:
  - test: one-way ANOVA with multiple comparisons
    statistic: f = 1.60, df = 424
    p: 0.05
    p_relation: ">"
    n: P20 101, P30 142, P40 80, P50 105 units
  criterion: A claim of absence, judged on the paper's test (M3; Figure 6D legend) of per-unit light-on CSI (M2)
    across the four ages. Reproduced when the ANOVA has p >= 0.05 and P20 does not differ from P30, P40 or
    P50 at adjusted p < 0.05, not reproduced otherwise. The same test on the light-off CSI of these units is
    shown beside it, as "no longer" compares with the decrease seen without light. The printed df is 3 below
    the unit counts; the units left out are not named.
- id: fig6f-icc-unaffected
  statement: Silencing A1 does not change the CSI of ICC units at P40.
  source: Results, Corticothalamic projections are implicated in SSA maturation, paragraph 2; Figure 6F
  quote: We did not observe any effect of A1 manipulation in ICC SSA at P40 when comparing the light off and light
    on conditions
  statistics:
  - about: light off versus light on, ICC P40
    test: paired t test
    p: 0.05
    p_relation: ">"
    n: 163 units, 6 mice
  criterion: A claim of absence, judged on the paper's test, the paired t test of per-unit CSI (M2, M5; Figure 6F
    legend). Reproduced when p >= 0.05, not reproduced when p < 0.05, with the mean difference given.
- id: fig6h-l6-corticothalamic
  statement: Inhibiting Ntsr1-expressing layer 6 corticothalamic neurons of A1 significantly reduces the CSI of MGV
    units at P40.
  source: Results, Corticothalamic projections are implicated in SSA maturation, paragraph 3; Figure 6H
  quote: we observed a significant CSI decrease in inhibition of corticothalamic projections, supporting the results
    obtained for the PV-ChR2 mice
  statistics:
  - about: light off versus light on, MGV P40, Ntsr1-Arch mice
    test: paired t test
    p: 0.05
    p_relation: "<"
    n: 71 units, 5 mice
  criterion: Per-unit CSI (M2) with light off and with light on by the paired t test (M5; Figure 6H legend).
    Reproduced when CSI is lower with light on at p < 0.05, not reproduced otherwise.
- id: figs6e-a1-csi-pv-chr2
  statement: In PV-ChR2 mice, A1 CSI is lower at P50 (0.47) than at P20 (0.64).
  source: Figure S6E legend; means in Discussion, paragraph 4
  quote: In our study, the reduction of MGV CSI upon light activation goes from about 20% [0.13 (ΔCSI in MGV)/0.64
    (CSI in A1) of PV-ChR2 mice; fig. S6E] at P20 to about 34% [0.16 (ΔCSI in MGV)/0.47 (CSI in A1) of PV-ChR2
    mice; fig. S6E] of A1 CSI at P50 ... CSI values in A1 for PV-ChR2 mice at P20 (n= 25) and P50 (n=68), *,
    p=0.014, unpaired student t-test
  expected:
  - quantity: mean A1 CSI, PV-ChR2 mice, P20
    value: 0.64
    tolerance: 0.064
  - quantity: mean A1 CSI, PV-ChR2 mice, P50
    value: 0.47
    tolerance: 0.047
  statistics:
  - about: P20 against P50
    test: unpaired Student's t test
    p: 0.014
    n: 25 units at P20 and 68 at P50
  criterion: Per-unit A1 CSI (M1, M2) in PV-ChR2 mice at the two ages, by the unpaired t test (M4; Figure S6E
    legend). The light condition is not stated and is read as light off, the condition the paper calls
    control. Reproduced when both means are within tolerance and P50 is lower at p < 0.05, partially
    reproduced when only one of the two parts holds, not reproduced otherwise.
- id: fig7-reduction-relative-to-a1
  statement: The reduction of MGV CSI by A1 silencing, as a share of A1 CSI, rises from about 20% at P20 to about
    34% at P50.
  source: Discussion, paragraph 4; Figure 7 legend
  quote: the reduction of MGV CSI upon light activation goes from about 20% [0.13 (ΔCSI in MGV)/0.64 (CSI in A1) of
    PV-ChR2 mice; fig. S6E] at P20 to about 34%
  depends_on:
  - fig6c-delta-csi-size
  - figs6e-a1-csi-pv-chr2
  expected:
  - quantity: mean MGV CSI reduction over mean A1 CSI, P20
    value: 20
    tolerance: 2
    unit: "%"
  - quantity: mean MGV CSI reduction over mean A1 CSI, P50
    value: 34
    tolerance: 3.4
    unit: "%"
  criterion: The ratio the Discussion writes out, the mean light-off minus light-on CSI of MGV (Figure 6C) over
    the mean A1 CSI of PV-ChR2 mice (Figure S6E), at each age. Reproduced when both are within tolerance,
    partially reproduced when only one is but P50 exceeds P20, not reproduced otherwise. The paper reports no
    test of the rise.
- id: figs7-ear-movement
  statement: Tones evoke an ear movement that is the same for deviant and standard tones and does not differ across
    ages.
  source: Results, Corticothalamic projections are implicated in SSA maturation, paragraph 5; Figure S7C
  quote: we were able to identify an ear movement associated with the sound presentation, but this response was the
    same for deviant and standard tones and did not differ across ages
  statistics:
  - about: pre- against post-stimulus, for standard and for deviant tones, at P20 and at P50
    test: Wilcoxon signed-rank test
    p: 0.0001
    p_relation: "<"
    n: 5 animals with 2 sessions each, per age
  - about: deviant against standard, P20
    test: Wilcoxon rank sum test
    p: 0.1925
  - about: deviant against standard, P50
    test: Wilcoxon rank sum test
    p: 0.3533
  criterion: The vertical position of the point at the top of the ear, tracked at 30 Hz with DeepLabCut (positions
    below 0.85 confidence filled by linear interpolation; Methods, Body movement tracking), high-pass filtered
    and z-scored, aligned to tone onset, -100 to 0 ms against 0 to 100 ms (Figure S7 legend). Open. The
    high-pass cutoff is not given, and the text allows no particular reading. The unit of observation,
    readings (a) tones; (b) sessions. The test across ages is not named; the ages compared in the figure are
    P20 and P50, and the rank sum test of the Methods is used between them. Reproduced when all four
    signed-rank tests have p < 0.05, neither rank sum test of deviant against standard does, and the ages do
    not differ. Partially reproduced when the evoked movement holds but one absence fails. Not reproduced
    otherwise.
- id: pupil-snout-unchanged
  statement: Pupil size and snout movement do not change after standard or deviant tones.
  source: Results, Corticothalamic projections are implicated in SSA maturation, paragraph 5
  quote: Pupil size and snout movements did not change following standard or deviant sound stimuli.
  criterion: A claim of absence; the paper shows no data for it. The test is the one the Methods name for the video
    analysis, the Wilcoxon signed-rank test of pre- against post-stimulus responses (Statistical analysis).
    Reproduced when p >= 0.05 for pupil size and for snout movement, after standards and after deviants; not
    reproduced when any is below. Open, the windows. Readings (a) those of the ear, -100 to 0 ms and 0 to 100
    ms (Figure S7 legend). No other window is given, and the pupil is slower than this, so the window is
    stated as an assumption. The unit of observation is open as in figs7-ear-movement.
E
python $TMPDIR/gen.py $TMPDIR && python tools/claims_check.py claims/valerio-2024.yaml paper/10.1126-sciadv.adi7624.txt; grep -nE "—|rather" claims/valerio-2024.yaml
python -c "
import yaml;d=yaml.safe_load(open('claims/valerio-2024.yaml'))['claims']
print(len(d),[sum(k in c for c in d) for k in('quote','inferred','statistics','expected','criterion')])
ids={c['id'] for c in d};print([x for c in d for x in c.get('depends_on',[]) if x not in ids])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import re,glob
t=open(glob.glob('paper/*.txt')[0]).read()
for m in re.finditer(r"</?[A-Za-z!?][^<>]*>",t): print(m.start(),len(m[0]),repr(m[0][:60]),'...',repr(m[0][-60:]))
E
grep -rn "claims_check" .github tools docs --include=* | head -20; grep -ln "tag strip\|strips\|<P[0-9]" claims/*.yaml | head
sed -i "s/^@S ('3B',)$/@S (('3B',),)/;s/^@S ('3D',)$/@S (('3D',),)/;s/^@S ('3F',),('MGV','A1')$/@S (('3F',),('MGV','A1'))/;s/^@S ('S5F','S5H')$/@S (('S5F','S5H'),)/" $TMPDIR/t.yaml
python $TMPDIR/gen.py $TMPDIR; python tools/claims_check.py claims/valerio-2024.yaml paper/*.txt
sed 's/(<P20)/(\&lt;P20)/' paper/10.1126-sciadv.adi7624.txt > $TMPDIR/esc.txt; diff paper/*.txt $TMPDIR/esc.txt | wc -l; echo ESC; python tools/claims_check.py claims/valerio-2024.yaml $TMPDIR/esc.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import sys
p=sys.argv[1]+'/t.yaml'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
R('# Claims for Valerio, Rock, Jenni, Ferro and Barkat (2024), "Sequential maturation of\n','# Claims for Valerio et al. (2024), "Sequential maturation of\n')
R('# 2C, 2D, 3A, 3C, 3E, 4C, 4E, 4H, 5D, 5F, 5G and 6C to 6H). No file','# 2C, 2D, 3A, 3C, 3E, 4C, 4E, the Odd group of A1, 5D, 5F, 5G, 6C, 6D, 6F and 6H). No file')
R('# Code read: the paper links','''# Quote check: tools/claims_check.py takes the text from "(<P20), whereas MGV refines" to the next ">", in the
# Figure 3 legend, for one markup tag and drops it (6,790 characters), so on the stored text it reports ten
# quotes from that stretch as not found. They are word for word. On a copy of the text in which only that "<"
# is escaped as "&lt;", the same checker finds every quote and value.
#
# Code read: the paper links''')
a=s.index('  - about: P20, ICC versus MGV/A1\n'); b=s.index('  criterion: Per-unit CSI (M1, M2); at each age a one-way')
s=s[:a]+'''  - about: pairs with three marks in Figure 1I; the legend does not name them
    test: one-way ANOVA with multiple comparisons (Holm-Sidak), one per age
    statistic: P20 f = 46.83, df = 309; P30 f = 20.97, df = 321; P40 f = 62.75, df = 346; P50 f = 10.39, df = 307
    p: 0.001
    p_relation: "<"
  - about: the pair with two marks in Figure 1I; the legend does not name it
    test: one-way ANOVA with multiple comparisons (Holm-Sidak)
    p: 0.007
  - about: the pair with one mark in Figure 1I; the legend does not name it
    test: one-way ANOVA with multiple comparisons (Holm-Sidak)
    p: 0.022
'''+s[b:]
R(''' The p-values recorded for P30 and P50 are the largest the legend gives, since
    it does not say which pair has which.''',''' The legend lists ICC against MGV and A1 at P20 and P40, and
    against MGV only at P30 and P50; the text says "the other areas across ages", which is followed. Its
    p-values may belong to pairs of A1 and MGV.''')
R('''  - about: deep layers, exposed against control P50; the legend does not say which pair has P < 0.0001 and which
      P = 0.0120
''','''  - about: pairs with three marks in Figure 5D; the legend does not name them
    test: one-way ANOVA with multiple comparisons, or unpaired t test
    p: 0.0001
    p_relation: "<"
  - about: a pair with one mark in Figure 5D; the legend does not name it
''')
R('''; the ANOVA of the legend is a variant.
    Open.''','''; the ANOVA of the legend is a variant.
    Open.''')
a=s.index('Reproduced when the test has p < 0.05 for a and for tau'); b=s.index('The p-values depend on the number of iterations')
s=s[:a]+'''Reproduced when the test across ages has p < 0.05
    for a and for tau, for standard and deviant, in all three areas (12 tests), partially reproduced when in
    7 to 11, not reproduced otherwise. The paper names no measure for "cannot fully explain", so the values
    are shown beside mean CSI and that part is not judged. '''+s[b:]
R('MGV, P20 against each of P30, P40 and P50 (three marks in Figure S2C)','MGV, P20 against each of P30, P40 and P50 (three marks in Figure S2C, defined in the S2E legend)')
R('A1, each of P20, P30 and P40 against P50 (three marks in Figure S2C)','A1, each of P20, P30 and P40 against P50 (three marks in Figure S2C, defined in the S2E legend)')
open(p,'w').write(s)
E
python $TMPDIR/fix.py $TMPDIR && python $TMPDIR/gen.py $TMPDIR
python tools/claims_check.py claims/valerio-2024.yaml paper/*.txt; echo ESC; python tools/claims_check.py claims/valerio-2024.yaml $TMPDIR/esc.txt
grep -nE "—|rather" claims/valerio-2024.yaml; awk 'length>125' claims/valerio-2024.yaml
python -c "
import yaml;d=yaml.safe_load(open('claims/valerio-2024.yaml'))['claims']
print(len(d),{k:sum(k in c for c in d) for k in('quote','inferred','statistics','expected','criterion')})
for c in d:
  if c['id'] in('fig1i-icc-lowest','figs4-exponential-fits','fig3f-csi-threshold-uncorrelated','fig5d-exposure-deep-only'): print(yaml.dump(c,width=130))"
git status --short claims tools paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/valerio-2024.yaml'; s=open(p).read()
for a,b in [("the changes do not match those of CSI","the changes cannot fully\n    explain those of CSI"),
 ("are shown beside mean CSI and that part is not judged. The p-values","are shown beside mean CSI and that part is not judged.\n    The p-values")]:
    n=s.count(a) if a in s else 0
    if not n:
        import re; m=re.search(r"changes\s+do not match\s+those of CSI",s); print(m); s=s.replace(m[0],"changes cannot fully explain\n    those of CSI")
    else: s=s.replace(a,b)
open(p,'w').write(s)
E
grep -n -A6 "id: figs4-exp" claims/valerio-2024.yaml; python tools/claims_check.py claims/valerio-2024.yaml $TMPDIR/esc.txt; sed -n 1,40p claims/valerio-2024.yaml; rm -rf $TMPDIR/py $TMPDIR/csd $TMPDIR/img
```

```
316:- id: figs4-exponential-fits
317-  statement: Time constants and asymptotes of single exponential fits to the standard and deviant responses
318-    differ significantly across ages, but the fits are poor and the changes cannot fully
319-    explain those of CSI.
320-  source: Results, Adaptation of the responses to the standard, paragraph 1; Figure S4A to S4D
321-  quote: found that both the time constants (tau) and the asymptotes (coefficient a ) were changing
322-    significantly across age groups (fig. S4, A to D). However, these changes cannot fully explain the
claims/valerio-2024.yaml: 46 claims, 44 quotes, 93 statistical values, 0 problems
# Claims for Valerio et al. (2024), "Sequential maturation of
# stimulus-specific adaptation in the mouse lemniscal auditory system", Science Advances 10, eadi7624,
# whose data are in DRYAD:rn8pk0pj5.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as open access JATS in Europe PMC (PMC10776000), flattened to text,
# with main text, figure legends and Materials and Methods, and the supplementary PDF (Figures S1 to S7
# with legends, Table S1). Supplement pages 3, 4, 6, 7, 9 and 11 were also read as page images, for the
# significance marks of Figures S2, S4 and S6 and for the layout of Table S1. No PDF of the main text
# was supplied, so the marks and box plots of the main figures were not seen; what is said of them comes
# from the legends and the text.
[... 28 more lines not kept]
```

**Agent**

I wrote `claims/valerio-2024.yaml` with 46 claims. It passes the schema, but the quote checker reports 10 quotes as not found when run on the stored text. The quotes are word for word; the cause is a checker bug, described below. Nothing was committed.

**Text read**
- I read the version of record (Europe PMC JATS, PMC10776000): main text, legends and Methods. I also read the supplement (Figures S1 to S7, Table S1), with some pages as images.
- The paper links no analysis code of its own. I read the one toolbox it links, CSDplotter at commit `ea083be8`, and it settles no open choice.
- I read the Dryad title and description. The description includes a column guide by figure panel, but I opened no file and saw no values.

**Claims**

| Claims | Quotes | Inferred | Statistics | Expected values | Criteria |
|---|---|---|---|---|---|
| 46 | 44 | 2 (Table S1 coefficients) | 31 | 5 | 46 |

**Quote checker**
- `tools/claims_check.py` reads "(<P20), whereas … P >" as one markup tag and drops 6,790 characters of the Results.
- With that single "<" escaped in a temporary copy, the unmodified checker finds all 44 quotes and 93 statistical values, with 0 problems.
- I kept the quotes and left the tool alone; the file header explains this. The second reader will see the same 10 reports.

**Left open, with the readings named**
- **CSI from spikes:** standards averaged within each sequence, or over all 825.
- **Holm-Sidak family:** all pairs, or only the pairs the claim names.
- **Bandwidth unit:** octaves or kHz.
- **SI summary (S2A):** median or mean.
- **BF distance (S3C):** from each deviant, or from the nearer one.
- **Adaptation speed (2A):** size of the early decrease, or the fitted time constant.
- **Steady-state gap (2A):** averaged over ages, or at each age.
- **Exponential fits (S4):** units or tones resampled.
- **Figures 2C and 2D:** what counts as an increase (2C), which test shows no change (2D), and the order of averaging (both).
- **Layer ANOVA (5D):** six groups or four ages; for exposure effects, t test or Holm-Sidak.
- **Cell types (5F, 5G):** P50 against every younger age, or against P40 only.
- **"Younger control mice" (4E):** P40, or P20 to P40 pooled.
- **Optogenetics:** SI above 0 in light off only or in both conditions (6C); the test behind "not significant" (ΔCSI: ANOVA or Pearson); the rate window (S6B: 0 to 60 ms or the 400 ms light periods).
- **Movement (S7):** tones or sessions as the unit; the ear's windows are assumed for pupil and snout.
- **No reading possible from the text:** the "significant response" test, the spontaneous activity window, the high-pass cutoff for ear movement, and the exponential fit's bounds and starting values.

**Conflicts within the paper, flagged in the file**
- The text says CSI does not correlate with spontaneous activity, bandwidth or threshold, but Table S1 has significant correlations for each. Data matching the table would therefore give "not reproduced" for those three claims.
- Five Table S1 rows disagree with themselves, notably A1 P50 bandwidth and oddball-exposed A1 bandwidth.
- The printed df do not match the unit counts in Figures 1I (P20), 5D (input layer), 5G and 6D.
- Figure 4C prints "n.s., P < 0.05". The age pairs in the Figure 4H legend conflict with Figures 1H and 4E.

**Missing from the paper**
- No main-text PDF was supplied, so I did not see the main figures. The legends do not say which pairs carry the marks in Figures 1I, 5D, 5F and 5G.
- Figure S3D is cited in the Methods but is not in the supplement.
- No r² values are printed for the fits, and no data are shown for pupil or snout.

## End of run

29 turns, 6 minutes, $2.27 at API prices, result: success.
