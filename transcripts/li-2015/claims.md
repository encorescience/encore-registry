# li-2015 · claims · run 52322087689

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims/li-2015 claims | head -80; wc paper/*.txt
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
awk '/Reader/{f=1} f' docs/protocol.md | sed -n '30,330p' | head -c 29000
```

```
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
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims/li-2015 claims | head -80; wc paper/*.txt; cat schemas/claims.schema.json; ls targets* 2>/dev/null | head; grep -rl "nature14178" --include=* . 2>/dev/null | grep -v '^./.git/' | head -20
```

Result: not kept, because it reads the paper's text.

**Agent**

I'll read the paper in full. I won't open the earlier attempts or transcripts, since they contain results from the data.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature14178.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat papers/datasets/li-2015.yaml; cat claims/li-2015/000010.yaml | head -c 29000
```

```
total 7612
drwxr-xr-x  2 runner runner    4096 Dec 28 15:28 .
drwxr-xr-x 21 runner runner    4096 Dec 28 15:28 ..
-rw-r--r--  1 runner runner 7657148 Dec 28 15:28 10.1038-nature14178.pdf
-rw-r--r--  1 runner runner   71323 Dec 28 15:28 10.1038-nature14178.txt
-rw-r--r--  1 runner runner   27878 Dec 28 15:28 alm-1.data-description.txt
-rw-r--r--  1 runner runner   23164 Dec 28 15:28 alm-2.data-description.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/nature14178
datasets:
- archive: dandi
  id: '000010'
  relation: primary
- archive: crcns
  id: alm-1
  relation: primary
- archive: crcns
  id: alm-2
  relation: primary
[... 475 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28900 claims/li-2015/000010.yaml
```

```
ver
    both trial types in that window or (y) divided by the lick left rate; the onset, the start
    of the earliest window from which the population contra-selectivity stays significantly
    above 0 (two-tailed t-test across neurons, P < 0.05) until the go cue, with windows stepped
    by 10 ms (a standard choice; it moves the onset by at most 10 ms). The paper does not say
    which time a 200 ms window stands for, which moves the onset by up to 200 ms; readings are
    the window's (p) start, (q) centre and (r) end. Reproduced when, under one reading, the PT test gives P < 0.05 with positive
    selectivity, the IT test P >= 0.05, and the three expected values are within tolerance;
    partially reproduced when the two tests come out so but a value falls outside under every
    reading.
- id: imaging-selectivity-counts
  statement: In two-photon imaging of ALM (59 fields of view, 4 mice), 58% of cells (2,740 of
    4,706) were task-related and 57% of those (1,575) trial-type selective, with a slight
    majority of contra-preferring cells (61%, 971 of 1,575).
  source: Methods, Calcium imaging data analyses, paragraphs 2 and 4; Results, A movement command
    emerges in the pyramidal tract neurons, paragraph 3
  quote: This criterion identified 58% (2,740/4,706) cells as task related ... 57% (1575/2740) of
    task related cell are trial-type selective ... Overall, imaging detected a slight majority of
    contra-preferring neurons (61%, 971/1,575)
  expected:
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 claims/li-2015/crcns-alm-1.yaml
```

```
# Claims for Li, Chen, Guo, Gerfen & Svoboda (2015), Nature 519, 51-56, "A motor cortex circuit for
# motor planning and movement", doi:10.1038/nature14178, on CRCNS data set alm-1
# (doi:10.6080/K0RF5RZT).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-07,
# protocol as stated in docs/protocol.md (Reader), version pilot-13.
#
# Text read: the version of record, as text extracted from the PDF supplied under paper/ (main
# text, Methods, legends of Figures 1 to 5 and Extended Data Figures 1 to 7). The paper has no
# separate Supplementary Information. The extraction prints "=" as "5", "<" as ",", ">" as ".",
# "±" as "6" and a minus sign as "2"; quotes keep these glyphs as printed. PDF pages 2, 3 and 5
# were opened to read Fig. 1d, 2c, 2d, 3e, 3f, 3i and 5b, which the text garbles.
#
# Code. The paper links no analysis code. The data set's description says it holds MATLAB scripts;
# they are files of the data set and were not read. Every method below is from the paper's text.
#
# Data the paper used. 52 mice (age > P60). Behaviour, whisker-based object location
# discrimination, head-fixed (n = 42 mice in the Results): pole at an anterior (lick left) or
# posterior (lick right) position; sample epoch 1.3 s from pole movement onset to 0.1 s after pole
# retraction onset; delay epoch 1.3 s; auditory go cue (3.4 kHz, 0.1 s); response by licking one of
# two lickports; licks before the cue are "lick early" trials. Photoinhibition of ALM (Fig. 1), 5
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29500 claims/li-2015/crcns-alm-1.yaml
```

```
expected:
  - quantity: onset of PT contra-selectivity before the go cue
    value: 570
    tolerance: 100
    unit: ms
  - quantity: PT spike rate modulation
    value: 34
    tolerance: 3.4
    unit: "%"
  - quantity: IT spike rate modulation
    value: -19
    tolerance: 1.9
    unit: "%"
  - quantity: all task-selective neurons, spike rate modulation
    value: 8
    tolerance: 0.8
    unit: "%"
  depends_on:
  - tagging-counts
  - fig2-selective-fraction
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 claims/li-2015/crcns-alm-2.yaml
```

```
# Claims for Li, Chen, Guo, Gerfen & Svoboda (2015), "A motor cortex circuit for motor planning
# and movement", Nature 519, 51-56, doi:10.1038/nature14178, on CRCNS alm-2 (doi:10.6080/K04M92GX).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-07,
# protocol as stated in docs/protocol.md (version pilot-13), Reader steps 1 to 4.
#
# Text read: the version of record (PDF supplied by a person, extracted to text), main text, figure
# legends, Methods and the legends of Extended Data Figures 1 to 7. The paper has no other
# supplement. The PDF pages could not be rendered here (no renderer installed), so no figure was
# read as an image; values printed only inside panels (the stars of Fig. 1d and 5b, the curves of
# Fig. 3f) are not claimed as numbers. The extraction garbles some symbols ("5" for "=", "," for
# "<", "." for ">", "2" for a minus sign, "m" for micro); quotes copy the text as extracted.
#
# Code read: none. The paper links no code. The data descriptor says the dataset holds a folder
# "analyses_scripts" (Demo_figure_summary.m, said to reproduce Fig. 4g,h; Demo_figure_example_ROIs.m,
# Fig. 4e). That folder is one of the dataset's files, which a reader does not open, so every
# method below is taken from the paper alone; the author may read those scripts and cite them for
# a detail this file names as open. The data descriptor (alm-2, version 0.6) was read only to know
# what the dataset holds; no claim comes from it.
#
# The data the paper used, as it reports them. Head-fixed mice in a whisker-based object location
[... 512 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29500 claims/li-2015/crcns-alm-2.yaml
```

```
a-selectivity per neuron is the firing rate difference, lick right minus lick
    left, correct trials, averaged across neurons (Methods, Electrophysiology data analyses);
    "all task-selective neurons" are the 912 selective putative pyramidal neurons of
    fig2-selective-fraction (black curve of Fig. 3f). The test is a two-tailed t-test against 0
    across neurons of the spike count difference (Results). The paper does not define the window
    of the test, the "spike rate modulation (%)", the rule for the onset, or whether the tagged
    neurons are all of them or only the selective ones. Readings, window (i) from 570 ms before
    the response epoch to its onset, (ii) the last 570 ms before the go cue plus the response
    epoch; modulation (a) the population mean difference divided by the population mean rate of
    the two trial types, times 100, (b) the per-neuron difference divided by that neuron's mean
    rate, times 100, averaged; onset, the first time from which the PT population
    contra-selectivity (200 ms window, as Fig. 2c) stays significantly above 0 (two-tailed
    t-test, P < 0.05) until the response epoch; neurons (a) all 45 PT and 27 IT, (b) only the
    selective ones. Reproduced when, under one reading, PT neurons give P < 0.05 with positive
    selectivity, IT and all task-selective neurons give P > 0.05, and the expected values hold;
    partially reproduced when the tests hold but a value is outside tolerance.
- id: fig5-pt-stimulation-contra-bias
  statement: Subthreshold photostimulation of PT neurons during the delay epoch, and also during the
    sample epoch, biased licking to the contralateral direction, with an effect that grew
    monotonically with laser power.
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28500 paper/alm-1.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/alm-2.data-description.txt; which pdftoppm; python -c "import fitz; print(fitz.__doc__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature14178.pdf",
 "pages": "1-5"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature14178.pdf",
 "pages": "10-16"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "^  datasets:" claims/*.yaml | head; grep -n -B3 -A4 "^  datasets:" $(grep -l "^  datasets:" claims/*.yaml | head -1) | head -40; python -c "import pypdfium2" ; which mutool gs pdftoppm convert; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(str(d)[:300])"; grep -n -A12 '000010' targets/dandisets.json | head -40
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
{'schema_version': 1, 'generated': '2026-11-05T14:39:45+00:00', 'source': 'https://api.dandiarchive.org/api', 'counts': {'public_dandisets': 672, 'with_a_paper': 295, 'with_a_published_version': 254, 'papers': 312, 'converted_by_catalystneuro': 51}, 'targets': [{'dandiset': '000003', 'name': 'Physio
206:   "dandiset": "000010",
207-   "name": "A motor cortex circuit for motor planning and movement",
208-   "published_version": "0.220126.1905",
209-   "asset_count": 158,
210-   "size_gb": 40.01,
211-   "data_standards": [
212-    "Neurodata Without Borders (NWB)"
213-   ],
214-   "species": [
215-    "House mouse"
216-   ],
217-   "approaches": [
218-    "electrophysiological approach",
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/pk && python -m pip install -q --target $TMPDIR/pk pymupdf 2>&1 | tail -3; mkdir -p $TMPDIR/img && PYTHONPATH=$TMPDIR/pk python -c "
import fitz,os
d=fitz.open('paper/10.1038-nature14178.pdf')
print(len(d))
for i in [1,2,3,4,5,9,10,14,15]:
    d[i-0 if i<9 else i].get_pixmap(dpi=150).save(os.environ['TMPDIR']+f'/img/p{i+1}.png')
"; ls $TMPDIR/img; echo $TMPDIR
```

**Agent calls Bash**

```bash
curl -s -m 60 https://api.dandiarchive.org/api/dandisets/000010/versions/0.220126.1905/ | python -c "
import json,sys;d=json.load(sys.stdin);print(d.get('name'));print(d.get('description'));print(d.get('assetsSummary'));print(d.get('relatedResource'))"
```

**Agent calls Bash**

```bash
sed -n '45,230p' paper/alm-2.data-description.txt; git log --oneline -3; ls questions/li-2015* questions/li-2015 2>/dev/null; ls papers | head; grep -rn "datasets:" docs/*.md | head
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 20,75p docs/paper-first.md; PYTHONPATH=$TMPDIR/pk python -W ignore -c "
import pymupdf,os
d=pymupdf.open('paper/10.1038-nature14178.pdf')
T=os.environ['TMPDIR']
for i in [11,13]:
    d[i].get_pixmap(dpi=150).save(T+f'/img/p{i+1}.png')
R=pymupdf.Rect
r=d[1].rect; print(r)
"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p2.png"
}
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "/tmp/claude-1001/img/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p10.png"
}
```

Result: no output.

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
 "file_path": "/tmp/claude-1001/img/p15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p16.png"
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
PYTHONPATH=$TMPDIR/pk python -W ignore -c "
import pymupdf,os
d=pymupdf.open('paper/10.1038-nature14178.pdf')
T=os.environ['TMPDIR'];R=pymupdf.Rect;k=595.2/1240
def c(p,x0,y0,x1,y1,n,dpi=350): d[p].get_pixmap(dpi=dpi,clip=R(x0*k,y0*k,x1*k,y1*k)).save(T+'/img/'+n)
c(1,780,115,980,470,'f1d.png'); c(1,590,1270,980,1420,'f2c.png'); c(2,270,970,990,1360,'f3.png',300)
c(2,480,1110,630,1210,'f3in.png',500)
"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p12.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p14.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
ls $TMPDIR/img
```

```
f1d.png
f2c.png
f3.png
f3in.png
p10.png
p11.png
p12.png
p14.png
p15.png
p16.png
p2.png
p3.png
p4.png
p5.png
p6.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f1d.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f2c.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f3in.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
PYTHONPATH=$TMPDIR/pk python -W ignore -c "
import pymupdf
d=pymupdf.open('paper/10.1038-nature14178.pdf')
# vector bars on Fig 2d,2e,3e,3i,3f,3j
for p in (1,2):
  for g in d[p].get_drawings():
    r=g['rect']
    if g.get('fill') and 5<r.width<16 and 5<r.height<70: print(p+1,[round(v,2) for v in r],[round(c,2) for c in g['fill']],g['type'])
"; sed -n 1,400p questions/li-2015/000010.yaml | head -c 100
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/v.py <<'E'
import sys;sys.path.insert(0,'/tmp/claude-1001/pk')
import pymupdf,math
d=pymupdf.open('paper/10.1038-nature14178.pdf')
def binom_le(k,n,p): return sum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in range(k+1))
def ipsi_more(c,n): # P(ipsi>contra) among n resampled
    return sum(math.comb(n,i)*(c/n)**i*(1-c/n)**(n-i) for i in range(n+1) if n-i>i)
print('PT 24/38',ipsi_more(24,38),'IT 10/23',ipsi_more(10,23),'pyr 427/912',ipsi_more(427,912))
for p,(y0,y1) in ((2,(540,660)),(1,(600,690))):
  for g in d[p].get_drawings():
    r=g['rect']
    if r.y1<y0 or r.y0>y1: continue
    n=len(g['items'])
    if n>60: print('CURVE',p+1,[round(v,1) for v in r],g.get('color'),g.get('fill'),n)
    elif n<=2 and g.get('color') and g['type']=='s' and (r.width<4 or r.height<4) : print('line',p+1,[round(v,2) for v in r],[round(c,2) for c in g['color']],n)
E
python -W ignore $TMPDIR/v.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import sys;sys.path.insert(0,'/tmp/claude-1001/pk')
import pymupdf
d=pymupdf.open('paper/10.1038-nature14178.pdf')
def pts(p,rect,col):
  out=[]
  for g in d[p].get_drawings():
    r=g['rect']
    if g.get('color') and all(abs(a-b)<.02 for a,b in zip(g['color'],col)) and len(g['items'])>200 and pymupdf.Rect(rect).intersects(r):
      for it in g['items']:
        for q in it[1:]:
          if hasattr(q,'x'): out.append((q.x,q.y))
  return sorted(out)
def bins(P,t,v,edges):
  r=[]
  for a,b in edges:
    s=[v(y) for x,y in P if a<=t(x)<b]; r.append((a,b,round(sum(s)/len(s),2) if s else None))
  return r
W=[(-3,-2.6),(-2.6,-1.3),(-1.3,-.57),(-.57,0),(-1.3,0),(-.57,1.3),(-.57,1.5),(0,1.3),(0,.4)]
tp=lambda x:(x-228.39)/22.87-2+0 if False else (x-228.39)/22.87
P=pts(2,(150,540,275,635),(.077,.652,.315)); print('PT %',bins(P,tp,lambda y:(604.19-y)/.7435,W))
step=[(-1.0+.05*i,-.95+.05*i) for i in range(30)]; print([ (round(a,2),v) for a,b,v in bins(P,tp,lambda y:(604.19-y)/.7435,step)])
ti=lambda x:(x-400.79)/22.87
I=pts(2,(325,540,450,635),(.726,.325,.624)); print('IT %',bins(I,ti,lambda y:(604.1-y)/.515,W))
tc=lambda x:(x-378.48)/22.92
S=pts(1,(300,615,425,664),(.137,.122,.125)); print('2c sel',bins(S,tc,lambda y:(653.88-y)/8.66,W)); print(max((v(y),t) for (x,y) in S for t in [tc(x)] for v in [lambda y:(653.88-y)/8.66]))
G=pts(1,(300,615,425,664),(.658,.666,.676)); f=lambda y:(653.86-y)/24.02
print('2c corr',bins(G,tc,f,W+[(-1.3,-.65),(-.65,0),(-.2,0),(0,.1)])); print('max',max((f(y),tc(x)) for x,y in G))
E
python -W ignore $TMPDIR/c.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rn "claims_check\|claims-check" .github tools/runner 2>/dev/null | head -20; grep -n "def \|datasets" tools/entry.py | grep -n dataset | head -20
grep -rln "read from Fig\|printed in the figure\|from the figure" claims/*.yaml | head -5
python - <<'E'
import math
def p(r,n):
    t=abs(r)*math.sqrt((n-2)/(1-r*r)); return math.log10(math.erfc(math.atanh(abs(r))*math.sqrt(n-3)/math.sqrt(2)))
for r in(-.12,-.47,-.43):
    print(r,[(n,round(p(r,n),2)) for n in(400,450,500,550,570,600,650,912)])
def chi(a,b,c,d,y):
    n=a+b+c+d; return n*(max(abs(a*d-b*c)-y*n/2,0))**2/((a+b)*(c+d)*(a+c)*(b+d))
for y in(0,1):
    x=chi(122,60,83,91,y);print('chi2',x,math.erfc(math.sqrt(x/2)))
for k,n in((122,182),(83,174),(971,1575)):
    s=sum(math.comb(n,i) for i in range(max(k,n-k),n+1))/2**n;print(k,n,'two-sided',min(1,2*s))
E
```

```
.github/workflows/attempt-sequence.yml:33:  claims-check:
.github/workflows/attempt-sequence.yml:36:    with: {paper: "${{ inputs.paper }}", role: claims-check, model: "${{ inputs.model }}"}
.github/workflows/attempt-sequence.yml:41:    needs: claims-check
.github/workflows/papers.yml:5:# paper (`claims`), checking it against the paper (`claims-check`), or answering an attempt's
.github/workflows/papers.yml:38:        options: [paper-match, claims, claims-check, answer]
tools/runner/chain.sh:147:workflow_of(){ case "$1" in paper-match|claims|claims-check|answer) echo papers.yml;; *) echo attempt.yml;; esac; }
tools/runner/chain.sh:416:  step claims-check
tools/runner/chain.sh:484:# checked claims (the checkpoint), so a rebase replays the branch's claims, claims-check and answer commits onto
tools/runner/describe.py:386:    if {"claims", "claims-check"} <= roles and "author" not in roles:
tools/runner/describe.py:427:    past_claims = lambda chain: any(x[2] not in ("claims", "claims-check") for x in chain)
3:88:def dataset_id(record: dict) -> str | None:
4:90:    paper's own claims file (claims/<paper>.yaml) and for an attempt on several datasets."""
5:91:    if record.get("datasets"):
6:92:        return str(record["datasets"][0]["id"]) if len(record["datasets"]) == 1 else None
7:97:def dataset_ids(record: dict) -> list[str]:
8:99:    return [str(d["id"]) for d in record.get("datasets") or ([record["dataset"]] if record.get("dataset") else [])]
20:279:        for used in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else []):
21:329:        # except for these two kinds, which must say; and in an attempt on several datasets a finding about the data
22:330:        # names the datasets it is about (docs/protocol.md, the attempt record).
23:331:        import datasets as archive_datasets
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import yaml
E_=['000010','crcns-alm-1']; I_=['000010','crcns-alm-2']; ALL=['000010','crcns-alm-1','crcns-alm-2']
C=[]
def ex(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u: d['unit']=u
    return d
def st(p,rel=None,test=None,about=None,n=None,statistic=None):
    d={}
    if about: d['about']=about
    if test: d['test']=test
    if statistic: d['statistic']=statistic
    d['p']=p
    if rel: d['p_relation']=rel
    if n: d['n']=n
    return d
def c(id,statement,source,quote,ds,criterion,expected=None,stats=None,dep=None):
    J=lambda s:' '.join(s.split())
    d=dict(id=id,statement=J(statement),source=J(source),quote=J(quote))
    if stats: d['statistics']=stats
    if expected: d['expected']=expected
    d['criterion']=J(criterion)
    if dep: d['depends_on']=dep
    d['datasets']=list(ds)
    C.append(d)
R1='Results, ALM is required for movement planning'
R2='Results, ALM contains neurons with bilateral selectivity'
R3='Results, Pyramidal tract neurons control directional licking'
R4='Results, A movement command emerges in the pyramidal tract neurons'
R5='Results, Pyramidal tract neurons drive upcoming movements'
ME='Methods, Electrophysiology data analyses'
MC='Methods, Calcium imaging data analyses'
MB='Methods, Behavioural data analyses'

c('behaviour-performance','''Mice in the object location discrimination task performed at 78.4% correct on average,
 and fewer than 13% of responses came before the go cue.''',R1+', paragraph 1',
 '(mean per cent correct, 78.4%; responses before the go cue, ,13%)',ALL,
 '''Performance is the fraction of correct reports, excluding lick early trials (Methods, Behavioural data
 analyses). The paper's average is over its 42 task mice, which are all its mice except the 10 used only for
 anatomy (Methods, Mice). By their descriptions the datasets hold the 19 electrophysiology and 4 imaging mice,
 so the test is on part of the paper's sample and the notes say so. Open, with readings. How the mean is taken,
 (a) over mice of per-mouse performance, (b) over sessions, (c) all trials pooled. Which trials enter, (i)
 trials without photostimulation, (ii) all trials. Trials with no lick after the cue, which the Methods do not
 list as excluded, (x) kept as not correct, (y) left out as not being reports. Reproduced when, under one
 combination, the per cent correct is within tolerance and the lick early fraction is below 14.3% (the bound
 of 13% widened by 10%). If a dataset does not mark lick early trials, the second part is reported as untested
 there.''',[ex('mean per cent correct',78.4,7.84,'%')])

c('fig1d-delay-inhibition-ipsi-bias','''Unilateral photoinhibition of ALM during the delay epoch biases licking to the
 ipsilateral side. Inhibiting left ALM raises performance on lick left trials and lowers it on lick right
 trials, and inhibiting right ALM does the reverse.''',R1+', paragraph 2; Figure 1d',
 '''Inhibiting left ALM caused a tendency to lick the left port, resulting in increased performance in 'lick left'
 trials and decreased performance in 'lick right' trials (Fig. 1d). The reversed pattern of bias was observed when
 inhibiting right ALM.''',E_,
 '''Performance per trial type is the fraction correct without lick early trials, and the change is
 photoinhibition minus control (Methods, Behavioural data analyses). P is the fraction of 10^4 bootstrap
 rounds, each resampling with replacement animals, then sessions within animal, then trials within session,
 that give a change of the opposite sign (one-tailed, same section). Fig. 1d marks all four delay epoch changes
 as significant (stars read from the PDF). Reproduced when all four have the stated sign at P < 0.05; partially
 reproduced when the fall on contralateral trials holds in both hemispheres but a rise on ipsilateral trials
 does not, or when both changes hold in one hemisphere only. The data are the photoinhibition behaviour of 8
 mice (5 VGAT-ChR2-EYFP, 3 PV-ires-Cre x ReaChR), which no dataset description names.''',None,
 [st(.001,'<','one-tailed test, bootstrap','left ALM, lick right performance falls (stars, Fig. 1d)','8 mice'),
  st(.01,'<','one-tailed test, bootstrap','left ALM, lick left performance rises (stars, Fig. 1d)','8 mice'),
  st(.001,'<','one-tailed test, bootstrap','right ALM, lick left performance falls (stars, Fig. 1d)','8 mice'),
  st(.05,'<','one-tailed test, bootstrap','right ALM, lick right performance rises (stars, Fig. 1d)','8 mice')])

c('fig1d-sample-inhibition-smaller','''The ipsilateral bias is smaller when ALM is photoinhibited during the sample epoch
 than during the delay epoch.''',R1+', paragraph 2; Figure 1d',
 'This ipsilateral bias was smaller when photoinhibiting during the sample epoch.',E_,
 '''Trials and performance changes as in fig1d-delay-inhibition-ipsi-bias. The paper gives no measure of the
 bias and no test of sample against delay. Readings, (a) the fall in performance on contralateral trials; (b)
 the change on ipsilateral trials minus the change on contralateral trials. Reproduced when the bias for sample
 epoch inhibition is smaller than for delay epoch inhibition in both hemispheres; partially reproduced in
 one. In Fig. 1d the only sample epoch change with a star is the rise on lick right trials with right ALM
 inhibition (P < 0.05).''',dep=['fig1d-delay-inhibition-ipsi-bias'])

c('units-classification','''1,408 single units were recorded from left ALM in 19 mice over 99 sessions. By spike width 124
 were fast-spiking (under 0.35 ms), 1,245 putative pyramidal (over 0.45 ms) and 39 intermediate, which were
 excluded.''',ME+', paragraph 1; '+R2+', paragraph 1; Extended Data Figure 1a',
 '''A total of 1,408 single units were recorded across 99 recording sessions. ... defined as fast-spiking neurons
 (124/1,408) and units with spike width .0.45 ms as putative pyramidal neurons (1,245/1,408).''',E_,
 '''Spike width is the trough-to-peak interval of the mean spike waveform (Methods). Fast-spiking below 0.35 ms,
 putative pyramidal above 0.45 ms, intermediate from 0.35 to 0.45 ms. Reproduced when every count is within
 tolerance. If a dataset also labels cell types, the labels are compared with the widths and the disagreements
 counted.''',
 [ex('single units',1408,140.8),ex('recording sessions',99,9.9),ex('mice',19,1.9),ex('fast-spiking units',124,12.4),
  ex('putative pyramidal units',1245,124.5),ex('intermediate units',39,3.9)])

c('fig2-selective-fraction','''73% (912 of 1,245) of putative pyramidal neurons distinguished the trial types in at least
 one trial epoch.''',R2+', paragraph 1; '+ME+', paragraph 2',
 '''A large fraction (73%, 912/1,245) of neurons distinguished trial types (P , 0.05, two-tailed t-test, not
 corrected for multiple comparisons)''',E_,
 '''Per neuron, the spike counts of lick right and lick left trials are compared in the sample, delay and response
 epochs with a two-tailed t-test, P < 0.05, uncorrected; a neuron significant in any epoch is selective
 (Methods). Correct trials only (Methods, "Only trials in which mice correctly reported pole locations were
 included"). The sample epoch is 1.3 s from pole movement onset, the delay epoch the 1.3 s before the go cue
 (Methods, Behaviour). These details are open, and their readings apply to every electrophysiology claim of
 Figs 2 and 3. Response epoch, whose length no passage gives, (r1) 1.3 s after the go cue, like the other
 epochs, (r2) 1.5 s, the window for a lick after the cue (Methods, Behaviour). Lick early trials, (e1) left out,
 as from performance (Methods, Behavioural data analyses), (e2) kept when the report was correct. Trials with
 light on the axons for tagging, which the paper does not mention among task trials, (t1) kept, as the Methods
 name no filter but correct reports, (t2) left out. Equal variances are assumed, the standard form of the
 t-test; Welch's is a variant. Reproduced when both values are within tolerance under one combination.''',
 [ex('selective putative pyramidal neurons',912,91.2),ex('fraction selective',.73,.073)],dep=['units-classification'])

c('fig2d-preparatory-perimovement','''Among the 912 selective neurons, 219 had selective preparatory activity only. The
 others had peri-movement activity, alone or together with preparatory activity, in groups of 389 and 304.''',
 R2+', paragraph 1; Figure 2d',
 '''subsets of neurons showed selective preparatory activity (Fig. 2b, left column; Fig. 2d, 219/912 neurons),
 peri-movement activity during the response epoch (Fig. 2b, right column; 389/912), or both (Fig. 2b, middle
 column; 304/912).''',E_,
 '''Preparatory means selective in the sample or delay epoch, peri-movement selective in the response epoch
 (Methods), by the test and readings of fig2-selective-fraction. The paper disagrees with itself on the two
 larger groups. Readings, (a) the text, 389 peri-movement only and 304 both; (b) Fig. 2d, whose bars, measured
 from the PDF, are 0.240 preparatory only, 0.427 both and 0.333 peri-movement only, that is 219, 389 both and
 304 peri-movement only. Reproduced when all three counts are within tolerance under (a) or (b) and one
 combination of the other readings. The notes say which of (a) and (b) holds.''',
 [ex('preparatory only',219,21.9),ex('larger peri-movement group (peri-movement only in the text, both in Fig. 2d)',389,38.9),
  ex('smaller peri-movement group (both in the text, peri-movement only in Fig. 2d)',304,30.4)],dep=['fig2-selective-fraction'])

c('fig2c-selectivity-time-course','''Selectivity emerges in the sample epoch, increases through the delay epoch and is
 largest at the beginning of the response epoch.''',R2+', paragraph 1; Figure 2c, bottom; Extended Data Figure 1d, f',
 '''Selectivity emerged in the sample epoch, increased throughout the delay epoch, and reached a maximum at the
 beginning of the response epoch''',E_,
 '''Two measures of the paper. (1) The number of putative pyramidal neurons significantly selective in 200 ms
 windows of spike counts, two-tailed t-test, P < 0.05 (Extended Data Fig. 1f legend); its bars are 100 ms
 apart, so that is the step. (2) The population selectivity of the selective neurons, the spike rate on
 preferred minus non-preferred trials, the preferred type set from 10 trials and the difference taken on the
 remaining trials (Methods), in a 200 ms averaging window (Fig. 2c legend). Which 10 trials is not given; a
 random draw is the standard choice, repeated to show that it does not matter. Whether they are 10 in all or 10
 of each type is open, and both are run. The paper gives no rule for "emerged", "increased" or "beginning"; the
 following is a reading made here. For each measure, the last 200 ms of the sample epoch exceed the 200 ms
 before sample onset, the last 200 ms of the delay exceed its first 200 ms, and the maximum falls within 0.5 s
 after the go cue (it is at about 0.2 s in Fig. 2c). Reproduced when this holds for both measures; partially
 reproduced for one.''',dep=['fig2-selective-fraction'])

c('fig2c-population-dynamics','''Individual neuron responses are dynamic although selectivity is stable at the level of
 the population.''',R2+', paragraph 1; Figure 2c, bottom; Extended Data Figure 2a; '+ME+', paragraph 2',
 '''Individual neuron responses were dynamic, despite stable selectivity at the level of the population (Fig. 2c,
 bottom panel and Extended Data Fig. 2a).''',E_,
 '''The paper's measure is the population response correlation, Pearson's correlation between the population
 response vector at each time and that at the go cue, all neurons treated as recorded together, each neuron's
 response mean-subtracted and normalized to the variance of its response over the trial in 200 ms bins
 (Methods; Fig. 2c legend). The paper gives no number and no threshold. Read from the PDF, the curve averages
 about -0.1 over the sample epoch, 0.1 over the first half of the delay and 0.4 over its second half, and is 1
 at the cue. Judged on that shape, a reading made here. Reproduced when the mean correlation is below 0.5 in the
 sample epoch and in the first half of the delay, and higher in the second half, while the population
 selectivity of fig2c-selectivity-time-course stays above 0 from the end of the sample epoch to the go cue. Open
 details, each with its readings. The neurons, (a) the selective neurons, which Fig. 2c shows, (b) all putative
 pyramidal neurons. The vector, (c) the two trial types' responses joined, (d) their difference. The
 normalization, (v) division by the variance, as written, (s) by the standard deviation. The bin at the cue, (p)
 starting at it, (q) centred on it, (r) ending at it. The outcome is the one these readings give; where they
 differ it follows the reader's rule for open details (docs/protocol.md, Reader, step 3).''',
 dep=['fig2-selective-fraction','fig2c-selectivity-time-course'])

c('ed2c-error-trials-predict-choice','''On error trials ALM activity predicts the direction the mouse licked. Most selective
 neurons switch their trial-type preference, so selectivity on error trials is negatively correlated with
 selectivity on correct trials in the sample, delay and response epochs.''',R2+', paragraph 1; Extended Data Figure 2b, c',
 '''On error trials, when mice licked in the opposite direction to the instruction provided by object location
 (Fig. 1a), a majority of ALM neurons switched their trial type preference to predict the licking direction, as
 indicated by the negative correlations (r, Pearson's correlation).''',E_,
 '''For each selective neuron and epoch, selectivity is the firing rate on lick right minus lick left trials, on
 correct trials and on error trials (Extended Data Fig. 2c legend). Error trials are labelled by the instructed
 type (pole position), which negative correlations require. Pearson's r across neurons. The legend says 912
 neurons, but r = -0.12 with P = 0.004 corresponds to about 570, so neurons were left out by a rule the paper
 does not give. Readings, neurons with at least (a) 1, (b) 5 or (c) 10 error trials of each type. The tolerance
 of r is its 95% sampling interval at 570 neurons, since the paper gives no spread and 10% of -0.12 is below its
 printed precision. Reproduced when, under one reading, r is negative with P < 0.05 in all three epochs and
 within tolerance, and more than half of the neurons have opposite signs on correct and error trials in the
 delay and response epochs; partially reproduced when the signs of r hold and another part fails.''',
 [ex('r, sample epoch',-.12,.08),ex('r, delay epoch',-.47,.065),ex('r, response epoch',-.43,.07)],
 [st(.004,None,"Pearson's correlation",'sample epoch (printed in Extended Data Fig. 2c)',None,'r = -0.12'),
  st(1e-27,'<',"Pearson's correlation",'delay epoch (printed in Extended Data Fig. 2c)',None,'r = -0.47'),
  st(1e-22,'<',"Pearson's correlation",'response epoch (printed in Extended Data Fig. 2c)',None,'r = -0.43')],
 ['fig2-selective-fraction'])

c('fig2e-equal-contra-ipsi','''Contra-preferring and ipsi-preferring neurons are present in equal proportions among the
 selective putative pyramidal neurons of left ALM (427 and 485 in Fig. 2c).''',R2+', paragraph 2; Figure 2c, e',
 'The contra-preferring and ipsi-preferring neurons were present in equal proportions (Fig. 2c, e).',E_,
 '''A selective neuron is contra-preferring when its total spike count over the three epochs is higher on lick
 right than on lick left trials (Methods). The counts are printed on the axes of Fig. 2c, and the bars of Fig. 2e
 measure 0.468 and 0.532, the same split. A claim of absence. The paper reports no test for Fig. 2e. The test it
 gives for this question in Fig. 3f, j is used, a bootstrap over neurons with P the fraction of resamples with
 more ipsi-preferring than contra-preferring neurons, one-tailed (Methods). Reproduced when that test finds no
 majority of contra-preferring neurons (P >= 0.05) and both counts are within tolerance under one combination of
 the readings of fig2-selective-fraction; partially reproduced when only the test agrees. A two-sided binomial
 test is a variant.''',[ex('contra-preferring neurons',427,42.7),ex('ipsi-preferring neurons',485,48.5)],dep=['fig2-selective-fraction'])

c('ed1-no-population-contra-bias','''The overall spike count of the recorded population shows no significant contralateral
 bias (P = 0.13).''',R2+', paragraph 2; Extended Data Figure 1',
 '''Significant contralateral bias also did not appear in the overall spike count across the recorded population
 of neurons (Extended Data Fig. 1; P 5 0.13, two-tailed t-test against 0).''',E_,
 '''A claim of absence, judged on the paper's two-tailed t-test against 0, at P < 0.05, of the spike count
 difference per neuron (lick right minus lick left, correct trials). Which neurons and which window are open.
 Neurons, (a) the selective neurons, for which the Results report the same P = 0.13 with Fig. 3, (b) all
 putative pyramidal neurons ("the recorded population"). Window, (i) the three epochs together, the count that
 sorts neurons by preference (Methods), (ii) the window of fig3f-pt-contra-selectivity. Reproduced when the test
 is not significant under any reading, not reproduced when it is under all. Where they differ, (i) decides, as
 it is the "overall spike count". The mean difference is given either way.''',None,
 [st(.13,None,'two-tailed t-test against 0')],['fig2-selective-fraction'])

c('contra-ipsi-selectivity-forms','''Contra-preferring neurons include a majority of the neurons with large spike count
 differences, while ipsi-preferring neurons more often express their selectivity through suppression on
 contra trials.''',MC+', paragraph 4; Extended Data Figure 1d',
 '''Contra-preferring neurons include a majority of the neurons with large spike count differences, whereas
 ipsi-preferring neurons tend to express their selectivity more often through contra-suppression.''',E_,
 '''The paper reports no test and defines neither "large" nor contra-suppression. Per selective putative pyramidal
 neuron, the spike count difference over the three epochs on correct trials, sorted as in
 fig2e-equal-contra-ipsi. Readings for large, the neurons in (a) the top quarter, (b) the top tenth of absolute
 differences. Contra-suppression, read from Extended Data Fig. 1d, where the rate of ipsi-preferring neurons on
 contra trials falls below its level before the sample epoch, is a rate over the three epochs on lick right
 trials below the rate before sample onset; its counterpart in contra-preferring neurons is the same on lick
 left trials. Reproduced when contra-preferring neurons are more than half of the large group and the fraction
 suppressed on non-preferred trials is higher in ipsi-preferring than in contra-preferring neurons; partially
 reproduced when one part holds. If (a) and (b) differ, the reader's rule for open details applies.''',dep=['fig2e-equal-contra-ipsi'])

c('ed1-fast-spiking-properties','''Fast-spiking neurons have higher baseline firing rates and are less selective than
 putative pyramidal neurons.''',ME+', paragraph 1; Extended Data Figure 1b to e',
 '''Fast-spiking neurons had higher baseline firing rates and were less selective than putative pyramidal neurons
 (Extended Data Fig. 1).''',E_,
 '''The paper reports no test and defines neither measure. Baseline, the firing rate before sample onset, (a) over
 the last 0.4 s, the span Extended Data Fig. 1b, d plots, (b) over all recorded time before it. Selectivity, (i)
 the absolute rate difference between trial types over the three epochs divided by the sum of the two rates,
 (ii) the absolute rate difference itself. The fraction of selective neurons cannot be what is meant. Extended
 Data Fig. 1c prints n = 99 selective fast-spiking neurons, 80% of 124, against 73% of putative pyramidal
 neurons; it is reported as a variant. Correct trials. Reproduced when the mean and median baseline are higher
 and the mean and median selectivity lower in fast-spiking neurons; partially reproduced when only the baseline
 part holds. If (i) and (ii) differ, the reader's rule for open details applies. A two-sided rank-sum test is a
 variant.''',dep=['units-classification'])

c('tagging-counts','''Of 73 neurons activated antidromically from pyramidal tract (PT) axons, 45 passed the collision test, 22
 failed and 6 could not be tested. Of 134 activated from intratelencephalic (IT) axons, 27 passed, 106 failed and
 1 could not be tested.''',ME+', paragraph 3; '+R4+', paragraph 1; Extended Data Figure 5f',
 '''Neurons that passed the collision test were classified as pyramidal tract neurons (45/73) or intratelencephalic
 neurons (27/134). Neurons that failed the test were classified as pyramidal-tract-activated (22/73) or
 intratelencephalic-activated (106/134)''',E_,
 '''Counts by the outcome of the collision test, in which antidromic spikes are absent when preceded by spontaneous
 spikes (Methods). The paper gives no numerical rule for passing, so the counts are taken from the labels a
 dataset gives. Reproduced when all four are within tolerance; partially reproduced when the PT and IT counts are
 and the two failed groups are not labelled or differ.''',
 [ex('PT neurons, passed',45,4.5),ex('IT neurons, passed',27,2.7),ex('PT-activated neurons, failed',22,2.2),ex('IT-activated neurons, failed',106,10.6)])

c('antidromic-latencies','''PT neurons had shorter antidromic latencies than IT neurons (means 2.7 and 4.6 ms). Both had shorter
 latencies and less jitter (0.1 and 0.2 ms) than activated neurons that failed the collision test (latency 8.3
 and 9.8 ms, jitter 2.8 and 2.4 ms).''',ME+', paragraph 3; '+R4+', paragraph 1; Extended Data Figure 5e',
 '''shorter mean antidromic spike latencies (pyramidal tract neurons, 2.7 ms; intratelencephalic neurons, 4.6 ms) and
 smaller temporal jitter (mean s.d. of the antidromic spike latency, pyramidal tract neurons, 0.1 ms;
 intratelencephalic neurons, 0.2 ms) than the pyramidal-tract-activated (mean latency, 8.3 ms; jitter, 2.8 ms) and
 intratelencephalic-activated neurons (mean latency, 9.8 ms; jitter, 2.4 ms).''',E_,
 '''Latency is the time from light pulse onset (time 0 in Fig. 3d and Extended Data Fig. 5g) to the antidromic
 spike, and jitter its s.d. over pulses, per neuron, then averaged over neurons (Methods). Pulses came in pairs 10
 ms apart every 500 ms (Methods, Electrophysiology). The paper gives no rule for which pulses and spikes count.
 Pulses, (a) the first of each pair, as Extended Data Fig. 5g treats the second as conditioned, (b) both.
 Spikes, (i) the first spike after the pulse within 10 ms, (ii) the same within 20 ms, as Extended Data Fig. 5e
 has latencies above 10 ms, for the first pulse only, (iii) only spikes in the evoked peak of the neuron's
 latency histogram. Pulses preceded by a spontaneous spike (collisions) are left out. Jitters of 0.1 and 0.2 ms
 are printed to one digit, so their tolerance is half that digit. Reproduced when, under one combination, the PT
 and IT values are within tolerance and so are those of the failed groups; partially reproduced when the PT and
 IT latencies are within tolerance and in order but another value is outside or its group is not labelled.''',
 [ex('PT mean latency',2.7,.27,'ms'),ex('IT mean latency',4.6,.46,'ms'),ex('PT mean jitter',.1,.05,'ms'),ex('IT mean jitter',.2,.05,'ms'),
  ex('PT-activated mean latency',8.3,.83,'ms'),ex('IT-activated mean latency',9.8,.98,'ms'),ex('PT-activated mean jitter',2.8,.28,'ms'),ex('IT-activated mean jitter',2.4,.24,'ms')],
 dep=['tagging-counts'])

c('ed5g-it-second-pulse-jitter','''After a conditioning pulse, IT neurons respond to a second light pulse 10 ms later with less
 temporal jitter.''',ME+', paragraph 3; Extended Data Figure 5g',
 '''following a conditioning stimulus, the responses of intratelencephalic neurons to a second light pulse (10 ms later)
 showed less temporal jitter (Extended Data Fig. 5g).''',E_,
 '''Per IT neuron, the s.d. of the antidromic spike latency after the first and after the second pulse of each pair,
 with the spike readings (i) and (iii) of antidromic-latencies. The paper reports no test and shows the
 population histogram. Reproduced when the mean jitter over IT neurons is lower for the second pulse and most
 IT neurons show the decrease; partially reproduced when one of the two holds. A two-sided Wilcoxon signed-rank
 test is a variant.''',dep=['antidromic-latencies'])

c('fig3e-pt-it-both-activity-types','''Both PT and IT neurons show preparatory and movement-related activity.''',R4+', paragraph 2; Figure 3e, i',
 '''Both intratelencephalic and pyramidal tract neurons displayed preparatory and movement-related activity (Fig. 3e,
 i)''',E_,
 '''The selective PT and IT neurons are sorted as in fig2d-preparatory-perimovement, with its readings except those
 of the labels (Fig. 3e legend, "sorted by preparatory vs. peri-movement activity"). Reproduced when each cell
 type has neurons with preparatory selectivity and neurons with peri-movement selectivity; partially reproduced
 for one cell type. The fractions are reported beside those of the bars, measured from the PDF. PT, 0.18
 preparatory only, 0.42 both, 0.39 movement only, which fit 7, 16 and 15 of 38 selective neurons. IT, 0.22, 0.57
 and 0.22, which fit 5, 13 and 5 of 23.''',dep=['tagging-counts','fig2d-preparatory-perimovement'])

c('fig3f-pt-contra-preferring','''Contra-preferring neurons outnumber ipsi-preferring neurons among PT neurons (P < 0.05) but not
 among IT neurons (P = 0.74).''',R4+', paragraph 2; Figure 3f, j, insets',
 '''Contra-preferring neurons outnumbered ipsi-preferring neurons for the pyramidal tract neurons (Fig. 3f; P , 0.05,
 bootstrap, Methods), but not the intratelencephalic neurons (Fig. 3j, P 5 0.74).''',E_,
 '''Preference from the total spike count over the three epochs, lick right against lick left, correct trials
 (Methods). Neurons are resampled with replacement and P is the fraction of resamples with more ipsi-preferring
 than contra-preferring neurons, one-tailed (Methods); 10^4 resamples, the number given for the behavioural
 bootstrap. The neurons are the selective ones, as the Methods sort only selective neurons by preference. The
 figure agrees. The inset bars measure 0.632 and 0.435, which are 24 of 38 and 10 of 23, the selective neurons of
 Fig. 3e, i, and this bootstrap on 10 of 23 gives P = 0.74 as printed. All 45 PT and 27 IT neurons are a variant.
 Reproduced when PT gives P < 0.05 and IT P >= 0.05 under one combination of the readings of
 fig2-selective-fraction; partially reproduced when one of the two holds. The fractions are reported beside those
 of the insets.''',None,
 [st(.05,'<','bootstrap, one-tailed','PT neurons, more contra-preferring'),st(.74,None,'bootstrap, one-tailed','IT neurons, more contra-preferring')],
 ['tagging-counts','fig2-selective-fraction'])

c('fig3f-pt-contra-selectivity','''Contralateral selectivity emerges in the PT population 570 ms before the response epoch (34% spike
 rate modulation, P < 0.05), but not in IT neurons (-19%, P = 0.40) nor in all task-selective neurons (8%, P =
 0.13).''',R4+', paragraph 2; '+R5+', paragraph 1; Figure 3f, j',
 '''Robust contralateral selectivity (the spike count difference for lick right trials and lick left trials) emerged in
 pyramidal tract neuron responses starting 570 ms before the response epoch (Fig. 3f; 34% spike rate modulation; P ,
 0.05, two-tailed t-test against 0 in spike counts), but not for intratelencephalic neurons (219% ... spike rate
 modulation; P 5 0.40) nor for all task-selective neurons (8% spike rate modulation; P 5 0.13)''',E_,
 '''Contra-selectivity is the firing rate on lick right minus lick left trials per neuron, correct trials, averaged
 over neurons (Methods), in a 200 ms window (the averaging window of Fig. 2c). The test is a two-tailed t-test
 against 0 of the spike count differences across neurons (Results). The text file prints -19% as "219%". Open
 details, each with its readings. Neurons, (a) the selective PT and IT neurons (Methods, "averaged across the
 selective neurons"), (b) all of them (Fig. 3f legend, "across all pyramidal tract neurons"). Window of the test
 and the modulation, (i) 570 ms before the go cue to the cue, (ii) 570 ms before the cue to the end of the response
 epoch; the curves of Fig. 3f, j, measured from the PDF, average about 31% (PT) and -14% (IT) over (i) and 20% and
 -17% over (ii). Modulation, the population mean difference divided by one rate per cell type, since the per cent
 axes of Fig. 3f, j are the left axes times a constant (about 6.5 spikes per s for PT and 4.5 for IT); that rate
 is the population mean over both trial types, (x) in the window, (y) over the whole trial, (z) before sample
 onset. Onset, the first time from which the PT contra-selectivity stays significantly above 0 (t-test across
 neurons, P < 0.05) until the cue, a reading made here, with a 200 ms window named by its (p) start, (q) centre or
 (r) end, in steps of 10 ms (a standard choice). Reproduced when, under one combination, PT gives P < 0.05 with
 positive selectivity, IT and all task-selective neurons give P >= 0.05, and the four values are within tolerance;
 partially reproduced when the three tests come out so and a value does not.''',
 [ex('PT onset before the go cue',570,57,'ms'),ex('PT spike rate modulation',34,3.4,'%'),ex('IT spike rate modulation',-19,1.9,'%'),ex('all task-selective neurons, spike rate modulation',8,.8,'%')],
 [st(.05,'<','two-tailed t-test against 0 in spike counts','PT neurons'),st(.4,None,'two-tailed t-test against 0 in spike counts','IT neurons'),st(.13,None,'two-tailed t-test against 0 in spike counts','all task-selective neurons')],
 ['tagging-counts','fig2-selective-fraction'])

c('reaction-time','''The reaction time after go cue onset was 61.1 +/- 10.5 ms (mean +/- s.d. across mice).''',R5+', paragraph 1',
 'reaction time post cue onset across mice: 61.1 6 10.5 ms, mean 6 s.d.',E_,
 '''Reaction time comes from mouth movements monitored with a photodiode and an infrared laser diode (Methods,
 Behaviour), from go cue onset. The tolerance is the paper's spread across mice. Open details, each with its
 readings. The mice are not named; those a dataset holds with this signal are used. Trials, (a) correct trials,
 (b) all trials with a lick after the cue and none before. Per mouse, (i) the mean, (ii) the median. The movement
 time, for which the paper gives no rule, (k) the first crossing of a fixed level of the signal after the cue, (z)
 the first time it leaves its range before the cue by a number of s.d.; the level and the number are open too,
 so results are given over a range of each. Reproduced when the mean across mice is within tolerance under the
 readings the author can support from the signal, marked as an assumption. Lick contacts at the lickport are a
 later event and a variant only.''',[ex('mean reaction time across mice',61.1,10.5,'ms')])

c('imaging-task-related','''Of 4,706 imaged cells, 58% (2,740) were task-related.''',MC+', paragraph 2',
 'This criterion identified 58% (2,740/4,706) cells as task related.',I_,
 '''A cell is task-related when a Kruskal-Wallis test across 0.33 s bins (five frames) during the task rejects equal
 fluorescence at P < 0.01 in contra or in ipsi trials (Methods). Fluorescence is the cell's minus 0.7 times its
 neuropil's, dF/F0 with F0 the mean over the 0.5 s before trial start, and only cells at least 5% brighter than
 their neuropil are kept (Methods). Open details, whose readings apply to every imaging claim. The trials, (a)
 correct trials only, as for the electrophysiology, (b) all trials with a report, by instructed type. The
 response epoch, (r1) 1.3 s after the go cue, like the other epochs, (r2) 1.5 s, the lick window (Methods,
 Behaviour), (r3) 3 s, about what Fig. 4e, g plot. The bins of "the task", (i) from sample onset to the end of the
 response epoch, (ii) from trial start to that end. The "start of each trial" for F0, (s1) the start of the trial
 record, (s2) pole movement onset ("At the beginning of each trial, the vertical pole moved", Methods, Behaviour).
 Whether the cells deposited already passed the 5% filter is checked, not assumed. Reproduced when all three
 values are within tolerance under one combination.''',
 [ex('cells',4706,470.6),ex('task-related cells',2740,274),ex('fraction task-related',.58,.058)])

c('imaging-trial-type-selective','''Of the task-related cells, 57% (1,575 of 2,740) were trial-type selective.''',MC+', paragraph 2',
 '57% (1575/2740) of task related cell are trial-type selective.',I_,
 '''Task-related cells whose dF/F response differs between contra and ipsi trials by a Wilcoxon rank sum test, P <
 0.05 (Methods). The response compared is open. Readings, (a) mean dF/F over the sample, delay and response epochs
 together, the "average calcium signal during the trial epochs" that sets preference (Results), (b) mean dF/F in
 each epoch, selective when any differs, as for spikes (Methods, Electrophysiology data analyses). The readings of
 imaging-task-related apply. Reproduced when both values are within tolerance under one combination.''',
 [ex('trial-type selective cells',1575,157.5),ex('fraction of task-related cells selective',.57,.057)],dep=['imaging-task-related'])

c('imaging-overall-contra-majority','''A slight majority of the selective imaged cells were contra-preferring (61%, 971 of 1,575).''',MC+', paragraph 4',
 'Overall, imaging detected a slight majority of contra-preferring neurons (61%, 971/1,575)',I_,
 '''Selective cells are sorted into contra-preferring and ipsi-preferring "based on their average calcium signal during
 the trial epochs" (Results, A movement command emerges in the pyramidal tract neurons, paragraph 3). Readings, (a)
 the sign of the contra minus ipsi difference of mean dF/F over the three epochs together, (b) its sign in the
 epoch where it is largest in size. These apply to every imaging claim that uses preference. Lick right trials are
 contra trials, as the left ALM was imaged. Reproduced when both values are within tolerance under one combination.''',
 [ex('contra-preferring cells',971,97.1),ex('fraction contra-preferring',.61,.061)],dep=['imaging-trial-type-selective'])

c('fig4f-both-types-every-fov','''Contra-preferring and ipsi-preferring neurons were found in all 59 fields of view, from 4 mice.''',R4+', paragraph 3; Figure 4f',
 'Contra-preferring and ipsi-preferring neurons were observed in all fields of view (Fig. 4f; Methods).',I_,
 '''With the cells of imaging-overall-contra-majority, reproduced when there are 59 fields of view from 4 mice and
 each has at least one contra-preferring and one ipsi-preferring cell, under one combination of the readings. The
 counts describe the recordings, so their tolerance is 0. The number of fields missing a type is reported.''',
 [ex('fields of view',59,0),ex('mice',4,0)],dep=['imaging-overall-contra-majority'])

c('fig4f-nearest-neighbour-not-clustered','''The probability that a neuron's nearest neighbour shares its preference was not different from data
 with shuffled labels (P = 0.34).''',R4+', paragraph 3; '+MC+', paragraph 3',
 '''The probability that nearby neurons share the same selectivity was not different from randomized data (P 5 0.34,
 bootstrap, Methods).''',I_,
 '''A claim of absence, on the paper's test. The probability that the nearest neighbour of each contra-preferring or
 ipsi-preferring cell is of the same response type is compared with that after shuffling the type labels; P is
 the fraction of shuffles with a larger probability (Methods). Reproduced when P >= 0.05, not reproduced when P <
 0.05. The paper does not say among which cells the neighbour is sought, (a) the selective cells or (b) all cells
 of the field, a non-selective one not counting as the same; nor whether labels are shuffled (i) within each field
 of view or (ii) across all. All are run, and where they differ the reader's rule for open details applies; (ii)
 also picks up differences between fields, which are not spatial clustering. Distances between cell centres in the
 imaging plane, 10^4 shuffles (standard choices). Both probabilities are reported.''',None,
 [st(.34,None,'bootstrap, shuffled response type labels')],['imaging-overall-contra-majority'])

c('fig4f-nearest-same-type-distance-chance','''The distance between nearest neurons of the same preference was not different from chance (P = 0.61), so
 contra-preferring and ipsi-preferring neurons are spatially intermingled.''',R4+', paragraph 3; '+MC+', paragraph 3',
 '''The distance between nearest neurons with the same selectivity was also not different from chance (P 5 0.61, bootstrap).
 Contra-preferring and ipsi-preferring neurons were thus spatially intermingled.''',I_,
 '''A claim of absence, on the paper's test. The distance from each contra-preferring or ipsi-preferring cell to the
 nearest cell of its type in the field of view is compared with that after randomizing the labels; P is the
 fraction of randomizations with a smaller distance (Methods). Reproduced when P >= 0.05, not reproduced when P <
 0.05. Open, how distances are summarized over cells, (a) mean, (b) median, and the shuffle, (i) or (ii) of
 fig4f-nearest-neighbour-not-clustered; all are run, with the same rule where they differ. 10^4 randomizations (a
 standard choice). Both distances are reported.''',None,
 [st(.61,None,'bootstrap, randomized response type labels')],['imaging-overall-contra-majority'])

c('fig4g-quarter-selective','''In layer 5, about a quarter of the labelled PT (182 of 534) and IT (174 of 542) neurons were
 selective.''',R4+', paragraph 4; Figure 4g',
 '''Approximately a quarter of the labelled pyramidal tract (182/534) and intratelencephalic (174/542) neurons were selective
 (Methods).''',I_,
 '''PT neurons are those labelled by RetroBeads from the pons, IT neurons those labelled by CTB-647 from the right ALM
 (Methods), in fields of view imaged 450 to 700 um deep, the paper's definition of layer 5 (Results). Selective as in
 imaging-trial-type-selective, with its readings. The printed counts are 34% and 32%, a third and not a quarter; the
 counts are what is tested. Reproduced when all four are within tolerance under one combination. A dataset copy
 without imaging depth cannot make this selection; all labelled cells are then a variant, not a reading.''',
 [ex('labelled PT neurons',534,53.4),ex('labelled IT neurons',542,54.2),ex('selective PT neurons',182,18.2),ex('selective IT neurons',174,17.4)],dep=['imaging-trial-type-selective'])

c('fig4h-pt-contra-preferring','''Among selective layer 5 PT neurons more were contra-preferring than ipsi-preferring (67%, 122 of 182; P <
 0.001).''',R4+', paragraph 4; Figure 4g, h',
 '''we observed more contra-preferring than ipsi-preferring neurons in the pyramidal tract neuron population (67%, 122/182,
 Fig. 4g, h; P , 0.001, binomial test)''',I_,
 '''The selective PT neurons of fig4g-quarter-selective, sorted as in imaging-overall-contra-majority. Binomial test of
 the number contra-preferring against 0.5 (Fig. 4h legend). Its side is not stated and does not matter at the printed
 counts (two-sided P = 5 x 10^-6); two-sided is used. Reproduced when, under one combination of the readings, P <
 0.001 with a contra majority and both values are within tolerance; partially reproduced when the test holds and a
 value does not.''',[ex('contra-preferring PT neurons',122,12.2),ex('fraction of selective PT neurons contra-preferring',.67,.067)],
 [st(.001,'<','binomial test',None,'182 selective PT neurons')],['fig4g-quarter-selective','imaging-overall-contra-majority'])

c('fig4h-it-no-bias','''Among selective layer 5 IT neurons there was no majority of contra-preferring neurons (48%, 83 of 174; P > 0.05).''',
 R4+', paragraph 4; Figure 4g, h',
 'but not in the intratelencephalic neurons (fraction of contra-preferring neurons: 48%, 83/174; Fig. 4g, h).',I_,
 '''A claim of absence, on the paper's binomial test of the number contra-preferring against 0.5 (Fig. 4h legend),
 two-sided as in fig4h-pt-contra-preferring, for the selective IT neurons of fig4g-quarter-selective. Reproduced when P
 >= 0.05 and both values are within tolerance under one combination of the readings; partially reproduced when P >= 0.05
 and a value is outside; not reproduced when P < 0.05 under all.''',
 [ex('contra-preferring IT neurons',83,8.3),ex('fraction of selective IT neurons contra-preferring',.48,.048)],
 [st(.05,'>','binomial test',None,'174 selective IT neurons')],['fig4g-quarter-selective','imaging-overall-contra-majority'])

c('fig4h-pt-more-contra-than-it','''PT neurons were more likely to be contra-preferring than IT neurons (P < 0.001).''','Figure 4h legend',
 'Pyramidal tract neurons were more likely to be contra-preferring compared to intratelencephalic neurons',I_,
 '''Chi-squared test (Fig. 4h legend) of the 2 x 2 table of cell type by preference, from the cells of
 fig4h-pt-contra-preferring and fig4h-it-no-bias. A continuity correction is not mentioned; at the printed counts P <
 0.001 with and without it, so it is run without and shown with. Reproduced when P < 0.001 with the PT fraction higher,
 under the combination of readings that serves those two claims; partially reproduced when 0.001 <= P < 0.05.''',None,
 [st(.001,'<','chi-squared test',None,'182 selective PT and 174 selective IT neurons')],['fig4h-pt-contra-preferring','fig4h-it-no-bias'])

NOD='''The data are the photoactivation behaviour of transgenic mice, which no dataset description names.'''
c('fig5b-pt-delay-activation-contra-bias','''Subthreshold photostimulation of PT neurons during the delay epoch biases licking to the contralateral
 side. In left ALM it lowers performance on lick left trials, and in right ALM on lick right trials.''',R5+', paragraph 2; Figure 5b',
 '''Subthreshold stimulation of pyramidal tract neurons in the left ALM produced a rightward bias, resulting in a decrease
 in performance in the lick left trials and vice versa (Fig. 5).''',E_,
 '''Performance, bootstrap and P as in fig1d-delay-inhibition-ipsi-bias (Methods, Behavioural data analyses), for the
 Sim1_KJ18-Cre x Ai32 mice. The powers pooled are open, as the paper contradicts itself. Readings, (a) 0.12 to 0.8 mW
 (Fig. 5 legend), (b) powers under 0.25 mW (Results, "subthreshold"). Reproduced when performance on ipsilateral trials
 falls at P < 0.05 in both hemispheres under one reading; partially reproduced in one hemisphere. The number of mice is
 also unclear. The Methods give 7 for behaviour, and Extended Data Fig. 6b, a breakdown of the same data, shows 4. '''+NOD,None,
 [st(.001,'<','one-tailed test, bootstrap','left ALM, lick left performance falls (stars, Fig. 5b)'),st(.001,'<','one-tailed test, bootstrap','right ALM, lick right performance falls (stars, Fig. 5b)')])

c('fig5b-pt-sample-activation-contra-bias','''Stimulation of PT neurons during the sample epoch also causes a significant contralateral bias.''',R5+', paragraph 3; Figure 5b',
 '''Notably, stimulation of pyramidal tract neurons during the sample epoch also caused a significant contralateral bias (Fig.
 5b).''',E_,
 '''As fig5b-pt-delay-activation-contra-bias, on sample epoch photostimulation trials. Fig. 5b has a star for this only in
 left ALM (lick left trials, P < 0.01) and none in right ALM. Reproduced when performance on lick left trials falls at P
 < 0.05 with left ALM stimulation; the right ALM result is reported.''',None,
 [st(.01,'<','one-tailed test, bootstrap','left ALM, lick left performance falls (stars, Fig. 5b)')],['fig5b-pt-delay-activation-contra-bias'])

c('ed6b-pt-dose-response','''The effect of PT photostimulation on licking depends monotonically on laser power.''',R5+', paragraph 2; Extended Data Figure 6b',
 'The effect size was monotonically dependent on laser power (Extended Data Fig. 6b).',E_,
 '''Delay epoch photostimulation only, per mouse and hemisphere, as Extended Data Fig. 6b plots (0.12 and 0.24 mW, and
 0.8 mW in one mouse). The effect is the performance change on ipsilateral trials, the ones the stimulation impairs
 (Results). Reproduced when it does not shrink at any step of power in any curve; partially reproduced when that holds
 for more than half of the curves. A mean over mice at each power is not used, as different mice were tested at
 different powers.''',dep=['fig5b-pt-delay-activation-contra-bias'])

c('ed6d-it-activation-inconsistent','''Subthreshold photostimulation of IT neurons also changes behaviour, but the changes vary across mice and depend
 non-monotonically on laser intensity.''',R5+', paragraph 4; Extended Data Figure 6c, d',
 '''Subthreshold photostimulation of the intratelencephalic neurons also caused behavioural changes, but these varied across
 mice and depended non-monotonically on laser intensity (Extended Data Fig. 6d).''',E_,
 '''Delay epoch photostimulation of the Tlx_PL56-Cre x Ai32 mice, performance change per mouse, hemisphere, trial type and
 power (Extended Data Fig. 6d). A change counts when it lies outside the 95% interval of changes on data resampled from
 control trials only, with trial numbers matched, 10^4 times (Extended Data Fig. 6 legend). The paper gives no test of
 the inconsistency. Reproduced when some change counts, mice differ in the trial type impaired or in the sign of a
 counted change for the same hemisphere, and some curve of a mouse tested at two or more powers is not monotonic;
 partially reproduced when a change counts and one of the other two holds. '''+NOD)

c('ed3e-high-power-contra-licking','''High-power unilateral photostimulation of PT or IT neurons in ALM triggers contralateral licking with short
 latency, as premature licks in trained mice, and also in untrained mice.''',R3+', paragraph 2; Extended Data Figure 3e, f',
 '''Unilateral photostimulation of ALM intratelencephalic or pyramidal tract neurons ('high' power, 0.8 mW, 2 ms pulses at 20
 Hz, Methods) triggered contralateral licking with short latencies (Extended Data Fig. 3e), even in untrained mice (Extended
 Data Fig. 3f)''',E_,
 '''Trained mice, sample and delay epoch stimulation combined, the fraction of trials with an early lick to each side per
 power (Extended Data Fig. 3e legend); untrained mice, the fraction of trials with a lick to each side per power
 (Extended Data Fig. 3f). The paper gives no test and no latency. Reproduced when, for each cell type, contralateral
 early licks are more frequent at 0.8 mW than without light and than ipsilateral ones, and in untrained mice
 contralateral licks exceed ipsilateral ones at the highest power; partially reproduced when one cell type or one group
 of mice shows it. The latency is reported. '''+NOD)

c('ed3g-vm1-whisker-not-licking','''Photostimulating the vibrissal motor cortex causes whisker protraction but not licking.''',R3+', paragraph 2; Extended Data Figure 3e to g',
 '''Photostimulating the vibrissal motor cortex (anterior 1 mm, lateral 1 mm) caused whisker protraction but not licking
 (Extended Data Fig. 3e-g)''',E_,
 '''Whisker azimuthal angle during stimulation against the 500 ms before it, per mouse (Extended Data Fig. 3g legend, 6
 mice), and the fraction of trials with a lick against trials without light (Extended Data Fig. 3e, f). The paper
 reports no test. Reproduced when the whisker angle rises in every mouse and licking does not rise in most mice. The
 paper's own figure has exceptions, one trained mouse with contralateral early licks on nearly half the trials at 0.8 mW
 and one untrained mouse with licks on about a fifth. '''+NOD)

c('ed7-pt-activation-persistent','''Subthreshold stimulation of left ALM PT neurons during the sample epoch, with simultaneous recordings, changes ALM
 activity and causes a contralateral bias, both lasting for seconds after the photostimulus ends.''',R5+', paragraph 3; Extended Data Figure 7',
 '''Simultaneous recordings and optogenetics revealed that subthreshold stimulation of pyramidal tract neurons caused changes in
 ALM activity and a directional bias that persisted for seconds after cessation of the photostimulus (Extended Data Fig. 7).''',E_,
 '''Two mice, eight sessions, 91 neurons (Extended Data Fig. 7a legend); sessions and mice describe the recordings, so
 their tolerance is 0. The paper reports no test. (1) Behaviour, performance on photostimulation minus control trials
 falls on lick left trials and rises on lick right trials in each mouse (Extended Data Fig. 7b). (2) Activity after the
 light, in the delay epoch, on correct trials. Readings for the change, (a) neurons whose spike counts differ between
 photostimulation and control trials of the same type, by the paper's two-tailed t-test at P < 0.05, in excess of the
 5% expected by chance (binomial test, a choice made here), (b) the contra-selectivity of contra-preferring and
 ipsi-preferring neurons, sorted by preference, on control against photostimulation trials (Extended Data Fig. 7d), by
 a paired t-test across neurons, a choice made here. Reproduced when (1) holds and (2) holds under one reading;
 partially reproduced when one of them holds. No dataset description names these stimulation trials.''',
 [ex('mice',2,0),ex('sessions',8,0),ex('neurons',91,9.1)])

c('ed3-anatomy-it-pt-separate','''Retrograde tracers in the ipsilateral pontine nucleus and the contralateral ALM label non-overlapping populations of PT
 and IT neurons (fewer than 4% doubly labelled, 2 mice), which are intermingled in layer 5B.''',R3+', paragraph 1; Extended Data Figure 3d',
 '''Injection of retrograde tracers in the ipsilateral pontine nucleus and the contralateral ALM labelled non-overlapping
 populations of intratelencephalic neurons and pyramidal tract neurons (Extended Data Fig. 3d) (doubly labelled neurons, ,4%,
 n 5 2 mice). Intratelencephalic and pyramidal tract neurons were spatially intermingled in layer 5B''',E_,
 '''Counts of labelled neurons in ALM sections. Reproduced when doubly labelled neurons are under 4.4% (the bound of 4%
 widened by 10%) and both types occur in layer 5B. The denominator is open. Readings, (a) all labelled neurons, (b)
 labelled PT neurons, (c) labelled IT neurons. The paper names no deposit of the histology, and no dataset description
 mentions it. The labels of the imaging datasets are a different experiment and do not decide this claim.''')

HEAD='''Claims for Li, Chen, Guo, Gerfen & Svoboda (2015), "A motor cortex circuit for motor planning and
movement", Nature 519, 51-56, doi:10.1038/nature14178, across its three datasets, DANDI 000010,
CRCNS alm-1 and CRCNS alm-2.
Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
protocol as stated in docs/protocol.md (Reader, steps 1 to 4).

Text read. The version of record, as text extracted from the PDF under paper/ (main text, Methods,
legends of Figures 1 to 5 and of Extended Data Figures 1 to 7). The paper has no other supplement.
The figures were read from the PDF, except Extended Data Figs 4, 8 and later, which hold no result
used here or do not exist. Values said to be "measured" are bar heights and curves of the PDF's
drawings, scaled by their axes. The extraction prints "=" as "5", "<" as ",", ">" as ".", "+/-" as
"6" and a minus sign as "2"; quotes keep these glyphs. The r and P values of
ed2c-error-trials-predict-choice are printed only inside Extended Data Fig. 2c, so
tools/claims_check.py does not find them in the text; they were read from the PDF.

Code. The paper links none. The descriptions of alm-1 and alm-2 mention MATLAB scripts that
reproduce the figures. They are files of the datasets, so they were not opened and no method below
comes from them; an author may use them to settle a detail named as open.

Earlier claims files. The three files under claims/li-2015/ were read, and ids are reused where a
finding is the same. Where one of them joined findings that are separate here, the ids are
  fig2e-no-contra-bias-spikes -> fig2e-equal-contra-ipsi, ed1-no-population-contra-bias
  imaging-selectivity-counts (imaging-overall-counts) -> imaging-task-related,
    imaging-trial-type-selective, imaging-overall-contra-majority
  fig4f-spatially-intermingled (fig4-imaging-intermingled) -> fig4f-both-types-every-fov,
    fig4f-nearest-neighbour-not-clustered, fig4f-nearest-same-type-distance-chance
  fig4h-pt-contra-imaging (fig4h-imaging-pt-contra-bias) -> fig4g-quarter-selective,
    fig4h-pt-contra-preferring, fig4h-it-no-bias, fig4h-pt-more-contra-than-it
  ed3e-high-power-contra-licking -> itself and ed3g-vm1-whisker-not-licking (new id)
The other ids are those of the 000010 file, or of the alm-1 file for ed5g-it-second-pulse-jitter
and contra-ipsi-selectivity-forms. Earlier attempts and their results were not read.

The data the paper used, as it reports them.
- Task. Head-fixed mice (42) report the position of a pole, felt with the whiskers, by licking right
  (posterior pole) or left (anterior). Sample epoch 1.3 s, from pole movement onset to 0.1 s after
  its retraction onset; delay epoch 1.3 s; auditory go cue (3.4 kHz, 0.1 s); response. Licks before
  the cue are "lick early" trials. Lick right is contralateral to the recorded and imaged left ALM.
- Electrophysiology (Figs 2, 3, Extended Data Figs 1, 2, 5). Left ALM, 32-channel silicon probes,
  1,408 single units, 99 sessions, 19 mice (9 Sim1_KJ18-Cre, 3 Rbp4-Cre and 4 Tlx_PL56-Cre injected
  with Cre-dependent ChR2, 1 Sim1_KJ18-Cre x Ai32, 2 Tlx_PL56-Cre x Ai32). Spike times and
  waveforms, trial type and outcome, epoch times, mouth movements, light on PT axons (reticular
  formation) or IT axons (right ALM) in pulse pairs for tagging, with a collision test.
- Two-photon imaging (Fig. 4). GCaMP6s in left ALM, 15 Hz, 59 fields of view of 400 or 600 um, 4
  C57Bl/6Crl mice, 4,706 cells; PT neurons labelled by RetroBeads from the left pons, IT neurons by
  CTB-Alexa 647 from the right ALM; imaging depth 450 to 700 um for layer 5.
- Photoinhibition behaviour (Fig. 1), 8 mice. Photoactivation behaviour (Fig. 5, Extended Data Figs
  3, 6), 7 Sim1_KJ18-Cre x Ai32 (PT) and 7 Tlx_PL56-Cre x Ai32 (IT) mice, 0.06 to 0.8 mW; untrained
  mice, 6. PT photoactivation with recordings (Extended Data Fig. 7), 2 mice, 8 sessions, 91 neurons.
- Anatomy (Extended Data Figs 3, 4), 10 mice.

Which dataset a claim rests on. By their archive descriptions, alm-1 holds the electrophysiology (19
mice, 99 sessions) and alm-2 the imaging (4 mice, 59 sessions). 000010 is described only as "Data
from" the paper, with 23 subjects, 158 files, and both units and imaging planes among its variables,
which fits both experiments together. So electrophysiology claims name 000010 and crcns-alm-1, and
imaging claims 000010 and crcns-alm-2. The CRCNS sets and 000010 are then two deposits of the same
recordings. They are not independent samples, each recording counts once, and either deposit is enough
to test a claim when it holds what the claim needs; a difference between them is a finding.
The photoinhibition, the photoactivation, the recordings of Extended Data Fig. 7 and the anatomy are
named in no dataset description. The paper's data statement names one CRCNS deposit
(doi:10.6080/K0RF5RZT) and does not say which experiments it holds, and gives no other archive. Those
claims therefore name 000010 and crcns-alm-1, not `elsewhere`; whether the data are there is for the
author to find.

Open details. A criterion names the readings the paper allows. For a reported number, a match under
one combination of readings is enough. For a detail of method, the outcome is the one all readings
give, and where they differ the author adopts the best supported one as an assumption
(docs/protocol.md, Reader, step 3). The readings of trials and epochs shared by the
electrophysiology claims are in fig2-selective-fraction, those shared by the imaging claims in
imaging-task-related, and those of preference in imaging-overall-contra-majority.

Not claimed, as minor. The conduction velocities (6.5 and 2.3 m/s), the counts of suppressed neurons
(Extended Data Fig. 5f) and the axonal projections (Extended Data Figs 3a to c, 4).'''
body=yaml.safe_dump(dict(schema_version=2,paper='doi:10.1038/nature14178',claims=C),sort_keys=False,allow_unicode=True,width=98)
open('claims/li-2015.yaml','w').write('\n'.join(('# '+l).rstrip() for l in HEAD.split('\n'))+'\n'+body)
print(len(C),sum('quote' in x for x in C),sum('statistics' in x for x in C),sum('criterion' in x for x in C),sum('expected' in x for x in C))
ids={x['id'] for x in C}; print([d for x in C for d in x.get('depends_on',[]) if d not in ids])
E
python $TMPDIR/w.py && python tools/claims_check.py claims/li-2015.yaml paper/10.1038-nature14178.txt; grep -niE "—|–|\brather\b" claims/li-2015.yaml; head -c 300 claims/li-2015.yaml; grep -n "datasets:" -A3 claims/li-2015.yaml | head -5; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/w.py'; s=open(p).read()
a='''The figures were read from the PDF, except Extended Data Figs 4, 8 and later, which hold no result
used here or do not exist. Values'''
assert a in s
s=s.replace(a,'''The figures were read from the PDF, except Extended Data Fig. 4 (images of ChR2 expression). Values''')
b='''ed2c-error-trials-predict-choice are printed only inside Extended Data Fig. 2c, so
tools/claims_check.py does not find them in the text; they were read from the PDF.'''
assert b in s
s=s.replace(b,'''ed2c-error-trials-predict-choice are printed only inside Extended Data Fig. 2c and were read from the
PDF, so tools/claims_check.py reports P = 0.004 as not found in the text.''')
open(p,'w').write(s)
E
python $TMPDIR/w.py; python tools/claims_check.py claims/li-2015.yaml paper/10.1038-nature14178.txt
python - <<'E'
import yaml,re
raw=open('claims/li-2015.yaml').read(); d=yaml.safe_load(raw)
print([ (x['id'],s) for x in d['claims'] for s in x.get('statistics',[]) if x['id'].startswith('ed2c')])
print([l for l in raw.split('\n') if re.search(r'—|–|\brather\b',l)], max(map(len,raw.split('\n'))))
E
sed -n 85,135p claims/li-2015.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/li-2015.yaml` with 38 claims across the three datasets. It passes the schema, and all 38 quotes match the text. The checker still exits non-zero on one value: P = 0.004, which is printed only inside Extended Data Fig. 2c. I read it there from the PDF.

**Text read:** the version of record, meaning the main text, Methods and all figure legends; there is no other supplement. I also read the figures from the PDF, except Extended Data Fig. 4, using a renderer installed in the temp folder. The paper links no code. The MATLAB scripts in the CRCNS sets are dataset files, so I didn't open them, nor the earlier attempts or transcripts.

| | Count |
|---|---|
| Claims | 38 |
| With quotes | 38 |
| With statistics | 12 |
| With criteria | 38 |
| With expected values | 18 |

**Datasets:**
- **Electrophysiology** claims name `000010` and `crcns-alm-1`.
- **Imaging** claims name `000010` and `crcns-alm-2`.
- **Overall performance** names all three.
- `000010` appears to hold the same recordings as the two CRCNS sets. I inferred this from its description only.

**What the figures settled or corrected:**
- **Fig. 3f, j insets:** they count selective neurons only, 24 of 38 PT (pyramidal tract) and 10 of 23 IT (intratelencephalic). The paper's bootstrap on 10 of 23 gives its printed P = 0.74.
- **Fig. 2d:** it contradicts the text, which swaps the 389 and 304 groups. Both readings are named.
- **Extended Data Fig. 1c:** more fast-spiking neurons are selective (80%) than pyramidal ones (73%), so "less selective" must mean something else.
- **Extended Data Fig. 6b:** the dose response is judged per mouse, because mice were tested at different powers.
- **"About a quarter" selective:** the printed counts give about a third. The counts are what is tested.

**Details left open, with the readings named:**

| Detail | Readings |
|---|---|
| Response epoch | 1.3 or 1.5 s; also 3 s for imaging |
| Trials: spikes | early-lick trials and tagging-light trials, each kept or dropped |
| Trials: imaging | correct only, or all with a report |
| 78.4% performance | averaged over mice, sessions or trials; with or without photostimulation and no-lick trials |
| Population correlation | neurons, vector, normalization, bin at the cue |
| Error trials | at least 1, 5 or 10 of each type |
| P = 0.13 bias test | neurons and window |
| "Large" differences; fast-spiking selectivity | two readings each |
| Antidromic spikes | which pulses and which spikes count |
| 570 ms onset and % modulation | neurons, test window, divisor rate, window label |
| Reaction time | mice, trials, mean or median, threshold rule |
| Imaging | task bins, F0 start, response compared, preference rule |
| Spatial tests | neighbour pool, shuffle scope, mean or median |
| PT stimulation powers | 0.12 to 0.8 mW, or under 0.25 mW |
| Smaller sample-epoch bias; activity change after PT stimulation; double-label denominator | two or three readings each |

**Missing from the paper or the dataset descriptions:**
- **Data not described:** no dataset description names the photoinhibition, photoactivation, Extended Data Fig. 7 recordings or anatomy. Those claims name `000010` and `crcns-alm-1`, and the author must check whether the data are there.
- **Rules not given:** there is no numerical rule for passing the collision test, for reaction time or for selectivity onset. Several qualitative findings have no reported test, and the criteria mark the rules I set for them.

## End of run

43 turns, 6 minutes, $3.18 at API prices, result: success.
