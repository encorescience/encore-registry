# itti-2006 · verifier-1 · run 51181964170

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | head -100; wc -c paper/* ; ls docs docs/* 2>/dev/null; cat *.y*ml *.json 2>/dev/null | head -c 40000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 itti-2006.yaml
```

```
# Claims for Itti (2006), Visual Cognition 14(4-8):959-984, on CRCNS eye-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
# only its description on crcns.org (paper/eye-1.data-description.txt) was read.
#
# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF). The
# extraction garbles "<" (as "B/"), ">=" (as "]/"), minus, degree and multiplication signs, so
# Tables 1 and 2 and Figures 1, 3, 4 and 5 were read from the rendered PDF pages. The paper has
# and cites no supplement.
#
# Code read: none. The paper links no code. It describes the model in outline and refers to Itti
# et al. (1998, 2003), Itti & Koch (2000, 2001a, 2001b) for the implementation; those papers were
# not supplied and were not read.
#
# Data the paper used (Methods, Human eye movement experiments).
# - A subset of a larger set of 50 clips and eight subjects, each watching some of the clips, with
#   four to six valid traces per clip. The subset is 15 clips (309 to 2083 frames each, 13,770
#   frames in all, 7 min 37.0 s) and three traces per clip, 45 traces, 324,036 valid samples.
# - Clips: outdoor scenes, video games, television news, commercials, sports and other content.
#   Two clips were drawn at random from each category with at least two clips, except the last (14
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 itti-2006.yaml
```

```
d for all 15, or for the ten of
    NS.NF and NS.F, whatever the values. Open details are those of table1-sf-salience and [feature
    maps].
- id: salience-better-than-each-feature
  statement: In the simplest variant the score is better for salience than for any of the individual
    features that contribute to it, which suggests that some gazed locations were salient for
    combined features.
  source: Results, paragraph on the first model variant; Table 1, NS.NF
  quote: It is interesting to note that the average metric was better for salience than for any of the
    individual visual features contributing to salience
  depends_on:
  - table1-nsnf-salience
  criterion: The common method (opening comment), NS.NF. Reproduced when the mean human score for
    salience (87.51% in Table 1) is lower than that of each of the five features (93.38 to 97.54%).
    The paper reports no test of this. The same order in NS.F and S.F, which Table 1 also shows, is
    reported. Open details are those of table1-nsnf-salience and [feature maps].
- id: salience-better-than-intensity
  statement: In all three variants the salience score is better than the score for intensity contrast
    alone.
  source: Discussion, paragraph 4; Table 1, rows Salience and Intensity
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 salience.py; wc *.py
```

**Agent calls Bash**

```bash
cat measures.py
```

```
"""Statistics of the scores from salience.py, following the criteria of claims/itti-2006.yaml.

A set of scores is {(variant, clip, observer): result of salience.score_clip}. Status codes of the traces
(data set's README): 0 fixation, 1 saccade, 2 and 3 the same during a blink, 4 smooth pursuit, 5 loss of
tracking. The tests are those of the claims file: two-sided sign
test over samples with ties dropped, and one-way ANOVA over samples. Bins of Figure 5: 0.25 wide, centred on
0 to 1.5 (claims file).
"""
import numpy as np
from salience import CATS, sign_test

VARIANTS = ("NS.NF", "NS.F", "S.F")
NAMES = ("salience",) + CATS


def valid(status, blinks=True):
    """Samples counted as valid: not lost tracking; with blinks=False also not blinks."""
    return (status != 5) & (blinks | ((status != 2) & (status != 3)))


[... 144 more lines not kept]
```

```
"""Loading CRCNS eye-1 and running the salience model of Itti (2006) at eye position.

Data set: crcns:eye-1/unversioned (doi:10.6080/K0TD9V7F). Files are read in place from the public
bucket, opening the zip archives with range requests; nothing is written to disk.

Where each parameter comes from. "Paper" is Itti (2006), Visual Cognition 14:959-984. "JEI" is Itti &
Koch (2001b), J Electronic Imaging 10:161-169, which the paper cites for the competition. "Toolkit" is
the iLab Neuromorphic Vision Toolkit (github.com/mezl/saliency at commit
2d930acb36611264761c2f93f11ed1d98db43d19), by the same laboratory; the paper does not cite it, so
what is taken from it is an ASSUMPTION for details that the paper and JEI leave open.

- 12 features in 5 categories, 9-level dyadic pyramids, centre scales 2-4, surround = centre + 3 or 4,
  map at scale 4, leaky integration with a 500 ms time constant: paper, Methods, Baseline model.
- One iteration of competition within each map, then one on the sum of a feature's six maps: paper,
  same section. Its form (map scaled to 0-1, difference of Gaussians with sigma 2% and 25% of the map
  width, strengths 0.5 and 1.5, inhibition of 2% of the maximum, truncated borders): JEI, eq. 3-5.
- How the features combine (the claims file's [implementation]). Three orders are computed.
  `R` (main): each category's features are summed into one map, which competes once more when it holds
  several features, is divided by its number of maps, and is added to the others without competition
  between categories. This is Itti, Koch & Niebur (1998), cited by the paper for the model ("conspicuity
[... 629 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
nb=json.load(open('reproduce_itti_2006.ipynb'))
for i,c in enumerate(nb['cells']):
  print('=====',i,c['cell_type']);print(''.join(c['source']))
  for o in c.get('outputs',[]):
    print('--out');print(''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('traceback','')))
">$TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
1415  16337 117111 /tmp/claude-1001/nb.txt
===== 0 markdown
# Reproducing Itti (2006) from CRCNS eye-1

**Paper.** Itti L (2006). Quantitative modelling of perceptual salience at human eye position. *Visual
Cognition* 14(4-8):959-984. [doi:10.1080/13506280500195672](https://doi.org/10.1080/13506280500195672). The
claims file was written from the version of record, and this attempt read the same text.

**Data set.** [CRCNS eye-1](https://crcns.org/data-sets/eye/eye-1), doi:10.6080/K0TD9V7F. The archive gives
no versions, so it is pinned as `unversioned`; there is no other version to compare with. The MD5 sums of the
four archives, from the bucket's own list, are printed in the data check.

**What it holds for this paper.** The 50 clips and all 235 eye traces of the experiment. It does not say which
15 clips and 45 traces the paper used.

**Outside inputs.** (1) The author's copy of the paper, archived by the Wayback Machine, embeds the photograph
of Figure 3 at its full 2048 x 1400 pixels. The third model variant (S.F) needs it. The file is checked against
its SHA-256 sum. (2) The iLab Neuromorphic Vision Toolkit (`github.com/mezl/saliency`, commit 2d930ac) was read
for filter details that the paper and its references leave open. No code of it is run here.

[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb.txt | head -c 29000
```

```
95.81   100.06   0.609  0.0e+00        95.45   100.03   0.617  0.0e+00        94.15   100.04   0.642  0.0e+00
orientation         95.11    99.99   0.623  0.0e+00        90.69   100.01   0.684  0.0e+00        86.72   100.05   0.693  0.0e+00
motion              93.02   100.02   0.725  0.0e+00        91.30   100.04   0.752  0.0e+00        85.62   100.02   0.765  0.0e+00
NS.F below NS.NF: salience 0.825 (p 0.0e+00); colour 0.462 (p 0.0e+00); flicker 0.775 (p 0.0e+00); intensity 0.672 (p 0.0e+00); orientation 0.635 (p 0.0e+00); motion 0.728 (p 0.0e+00)
S.F below NS.NF: salience 0.781 (p 0.0e+00); colour 0.383 (p 0.0e+00); flicker 0.585 (p 0.0e+00); intensity 0.463 (p 0.0e+00); orientation 0.511 (p 3.8e-37); motion 0.469 (p 1.2e-269)
S.F below NS.F: salience 0.713 (p 0.0e+00); colour 0.387 (p 0.0e+00); flicker 0.503 (p 4.1e-04); intensity 0.453 (p 0.0e+00); orientation 0.461 (p 0.0e+00); motion 0.445 (p 0.0e+00)
ANOVA human: salience F 61487.20 (p 0.0e+00); colour F 338.75 (p 8.6e-148); flicker F 25360.20 (p 0.0e+00); intensity F 498.41 (p 4.5e-217); orientation F 8071.15 (p 0.0e+00); motion F 8245.82 (p 0.0e+00)
ANOVA random: salience F 0.31 (p 7.3e-01); colour F 0.61 (p 5.5e-01); flicker F 0.65 (p 5.2e-01); intensity F 0.37 (p 6.9e-01); orientation F 0.10 (p 9.0e-01); motion F 0.14 (p 8.7e-01)
tails (human, random; share 0 to 0.75, share at 1): NS.NF 0.441/0.184, 0.447/0.592; NS.F 0.527/0.181, 0.394/0.598; S.F 0.773/0.224, 0.180/0.428
[52.4 min]

===== 22 code
paper = {"NS.NF": (87.51, 93.38, 93.71, 97.54, 93.80, 93.73), "NS.F": (81.85, 93.44, 87.13, 97.18, 87.02, 92.01),
         "S.F": (77.24, 95.85, 84.41, 97.34, 89.82, 90.11)}                       # Table 1, human scores
fig, ax = plt.subplots(figsize=(9, 3.6))
for i, (v, c) in enumerate(zip(M.VARIANTS, ("#0072B2", "#E69F00", "#009E73"))):
    ax.bar(np.arange(6) + 0.27 * (i - 1), table[main_name][v]["human"], 0.25, color=c, label=v)
    ax.plot(np.arange(6) + 0.27 * (i - 1), paper[v], "D", color="black", ms=5, lab
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 $TMPDIR/nb.txt | head -c 29000
```

```
line(f"{name}, reading ({q}) ({i}) {comb}", human_tasks([c for c in sel if per_clip[c] > 3], q), combine=comb)
T = human_tasks(A, "a")
line("A (a) (i), 260 samples dropped", T, onset=260)
line("A (a) (i), 289 samples dropped", T, onset=289)
line("A (a) (i), blinks left out", T, blinks=False)
line("A (a) (i), gaze in the border left out", T, border=False)
print("not readings of the paper, to see what the score depends on:")
line("A (a) (i), no temporal blurring", T, tau=0)
line("A (a) (i), blobs of 1.4 degrees", T, sd=1.4)
line("A (a) (i), blobs of 2.8 degrees", T, sd=2.8)
print(clock())
--out
paper: human 52.21, random 100.02; main reading (a) (i), seeds: random [99.99, 99.96, 100.02, 100.01, 99.97] , human 76.34
by observer: {'CZ': 79.4, 'JA': 72.4, 'JZ': 74.0, 'RC': 80.9}

--out
A, reading (a) (i) sum                                 45 traces: human 76.34, random 99.99, human below random in 0.844 of 319757, p 0.0e+00

--out
A, reading (a) (ii) max                                45 traces: human 75.52, random 100.00, human below random in 0.843 of 319830, p 0.0e+00
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 paper/*672.txt
```

**Agent calls Bash**

```bash
tail -c +29001 paper/*672.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/eye-1*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +86000 $TMPDIR/nb.txt | head -c 29500
```

```
es lower): colour +0.12 (0.466, p 1e-291), flicker -7.79 (0.777, p 0e+00), intensity -0.36 (0.673, p 0e+00), orientation -4.44 (0.633, p 0e+00), motion -1.74 (0.730, p 0e+00)
[border] b: gaze in the border left out            reproduced             NS.F minus NS.NF (share of samples lower): colour +0.13 (0.462, p 0e+00), flicker -7.57 (0.776, p 0e+00), intensity -0.36 (0.674, p 0e+00), orientation -4.48 (0.639, p 0e+00), motion -1.67 (0.730, p 0e+00)
[feature maps] b: features integrated              reproduced             NS.F minus NS.NF (share of samples lower): colour +0.17 (0.475, p 8e-177), flicker -9.40 (0.815, p 0e+00), intensity -0.38 (0.726, p 0e+00), orientation -4.07 (0.639, p 0e+00), motion -2.52 (0.774, p 0e+00)
[implementation] M: 12 features, equal weight      reproduced             NS.F minus NS.NF (share of samples lower): colour +0.13 (0.460, p 0e+00), flicker -7.70 (0.775, p 0e+00), intensity -0.36 (0.672, p 0e+00), orientation -5.98 (0.743, p 0e+00), motion -1.96 (0.772, p 0e+00)
[implementation] T: competition across categories  reproduced             NS.F minus NS.NF (share of samples lower): colour +0.12 (0.462, p 0e+00), flicker -7.70 (0.775, p 0e+00), intensity -0.36 (0.672, p 0e+00), orientation -4.42 (0.635, p 0e+00), motion -1.72 (0.728, p 0e+00)
[clips] a: selection B                             reproduced             NS.F minus NS.NF (share of samples lower): colour -0.08 (0.515, p 2e-61), flicker -8.14 (0.790, p 0e+00), intensity -0.34 (0.598, p 0e+00), orientation -4.39 (0.650, p 0e+00), motion -1.84 (0.737, p 0e+00)
one trace per clip, main setting                   reproduced             NS.F minus NS.NF (share of samples lower): colour +0.12 (0.449, p 8e-243), flicker -8.07 (0.781, p 0e+00), intensity -0.34 (0.667, p 0e+00), orientation -4.19 (0.642, p 0e+00), motion -1.83 (0.721, p 0e+00)
[K] b: 530 px                                      reproduced             NS.F minus NS.NF (share of samples lower): colour +0.15 (0.436, p 0e+
[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +115500 $TMPDIR/nb.txt; echo; echo =======; tail -c +27500 salience.py
```

```
P  P  P  P  P  P  P  R  P  P  P  P  P  P  P  P  P
table1-nsf-salience                          P  P  P  P  P  R  P  -  P  P  P  P  P  P  P  P  P
table1-sf-salience                           P  P  P  P  P  P  P  -  P  P  P  P  P  P  P  P  P
salience-better-than-each-feature            R  R  R  R  R  R  R  R  R  R  R  R  R  R  R  R  R
foveation-improves-salience                  R  R  R  R  R  R  R  -  R  R  R  R  R  R  R  R  R
foveation-improves-flicker-orientation       R  R  R  R  R  R  R  -  R  R  R  R  R  R  R  R  P
foveation-intensity-unchanged                N  N  N  N  N  N  N  -  N  N  N  N  N  N  N  N  N
table1-random-at-chance                      N  N  N  R  R  R  R  -  N  N  N  N  N  N  N  N  N
shifting-improves-salience                   R  R  R  R  R  R  R  -  R  R  R  R  R  R  R  R  R
table1-features-above-chance                 P  P  P  P  P  P  P  -  P  P  P  P  P  P  P  P  N
salience-better-than-intensity               R  R  R  R  R  R  R  -  R  R  R  R  R  R  R  R  R
shifting-feature-changes                     P  P  P  P  P  P  P  -  P  P  P  P  P  P  P  P  P
table2-variant-affects-human-scores          R  R  R  R  R  R  R  -  R  R  P  P  P  P  P  P  P
table2-variant-barely-affects-random         R  R  R  R  N  N  R  -  R  R  R  R  R  R  R  R  R
intensity-least-affected                     N  N  R  N  N  N  R  -  N  N  N  N  N  N  N  R  R
fig5-human-tail-towards-zero                 R  R  R  R  R  R  R  -  R  R  R  R  R  R  R  R  R
all-variants-between-humans-and-chance       N  N  N  N  N  N  N  -  N  N  N  N  N  N  N  N  N
total [53.5 min]


[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 paper/*672.txt | head -c 2500; python3 -c "import numpy,scipy,numba,cv2,pymupdf;print('ok')"; python3 -c "
import json,base64
nb=json.load(open('reproduce_itti_2006.ipynb'))
for i,c in enumerate(nb['cells']):
  for o in c.get('outputs',[]):
    d=o.get('data',{})
    if 'image/png' in d: open('$TMPDIR/f%d.png'%i,'wb').write(base64.b64decode(''.join(d['image/png'])));print(i)
"; curl -sS -m 60 "https://crcnsarchive.s3-us-west-2.amazonaws.com/eye-1/filelist.txt" | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 --version; (python3 -m venv v && v/bin/pip install -q numpy scipy numba opencv-python-headless pymupdf av fsspec requests aiohttp 2>&1 | tail -5); v/bin/python -c "import numpy,numba,cv2,av;print('ok')"
cat > ls.py <<'E'
import urllib.request,zipfile,io,collections
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/eye-1/crcns-eye1-%d.zip"
class R(io.RawIOBase):
    def __init__(s,u):
        s.u=u;s.p=0;s.n=int(urllib.request.urlopen(urllib.request.Request(u,method='HEAD')).headers['Content-Length'])
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0):
        s.p=o if w==0 else s.p+o if w==1 else s.n+o;return s.p
    def read(s,k=-1):
        if k<0:k=s.n-s.p
        if k==0 or s.p>=s.n:return b''
        d=urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':'bytes=%d-%d'%(s.p,min(s.n,s.p+k)-1)})).read();s.p+=len(d);return d
orig=[];stim=[]
for i in (1,2,3,4):
    n=zipfile.ZipFile(R(B%i)).namelist()
    c=collections.Counter('/'.join(x.split('/')[:3])+' *.'+x.rsplit('.',1)[-1] if x[-1]!='/' else 'dir' for x in n)
    print(i,len(n));[print('  ',k,v) for k,v in sorted(c.items())]
    orig+=[x for x in n if 'data-orig/' in x and x.endswith('.e-ceyeS')]
    stim+=[x.split('/')[-1][:-4] for x in n if '/stimuli/' in x and x.endswith('.mpg')]
print(len(orig),collections.Counter(x.split('/')[-2] for x in orig))
print(collections.Counter(s.rstrip('0123456789') for s in stim))
E
v/bin/python -I ls.py 2>&1 | head -150
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f41.png"
}
```

```
Python 3.13.18

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
ok
1 487
   CRCNS-DataShare/COPYRIGHT.txt *.txt 1
   CRCNS-DataShare/MPGSIZES.txt *.txt 1
   CRCNS-DataShare/README.txt *.txt 1
   CRCNS-DataShare/SUBJECTINFO.txt *.txt 1
   CRCNS-DataShare/SUMMARY.pdf *.pdf 1
   CRCNS-DataShare/filelist-sorted-short.txt *.txt 1
   CRCNS-DataShare/filelist-sorted.txt *.txt 1
   CRCNS-DataShare/filelist-vco.txt *.txt 1
   CRCNS-DataShare/matlab/auc.m *.m 1
   CRCNS-DataShare/matlab/datainfo.m *.m 1
   CRCNS-DataShare/matlab/doit.m *.m 1
   CRCNS-DataShare/matlab/getauc.m *.m 1
   CRCNS-DataShare/matlab/getkl.m *.m 1
   CRCNS-DataShare/matlab/kldistance.m *.m 1
[... 136 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
W=$PWD; cd $TMPDIR; nproc
v/bin/python -I ls.py 2>&1 | grep -v 'stimuli/\|thumbnails/\|mtv' | tail -45 | cut -c1-600 > ls.out &
cat > t1.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, salience as S
r=np.random.default_rng(0)
# sign test, area, metric
a=r.random(2000);print('sign',S.sign_test(a,a+.1)[:2],S.sign_test(a,a))if 0 else print('sign',S.sign_test(a,a+.1))
ar=S._area(0,0,40,30,48).reshape(30,40);print('area',ar.sum(),np.where(ar.any(0))[0][[0,-1]],np.where(ar.any(1))[0][[0,-1]])
# column order
maps=np.zeros((11,30,40),np.float32)+r.random((11,30,40)).astype(np.float32)
lin,D=S._columns(maps);I=lin.reshape(8,-1);D=D.reshape(10,-1);area=np.flatnonzero(ar)
h=np.full(S.NC,np.nan,np.float32);R=np.full((S.NC,2),np.nan,np.float32);b=np.zeros(1,np.float32)
cell=15*40+20
S._score(np.zeros_like(I),I,D,np.float32(0),area,cell,np.array([.1,.9],np.float32),h,R,ar.ravel()[area],b)
h=h[S._INV]
def m(x):x=x.ravel();A=x[area];return (A.max()-x[cell])/(A.max()-A.mean())
print('order R sal',np.isclose(h[0],m(maps[5:10].sum(0)),atol=1e-4),'M',np.isclose(h[1],m(maps[:5].sum(0)),atol=1e-4),'cats',[bool(np.isclose(h[3+k],m(maps[5+k]),atol=1e-4)) for k in range(5)],'int',[bool(np.isclose(h[8+k],m(maps[5+k]),atol=1e-4)) for k in range(5)],'M cats',[bool(np.isclose(h[13+k],m(maps[k]),atol=1e-4)) for k in range(5)])
# human-derived: all together, and one matching predictor
n=2400;t=np.zeros((n+270,4));t[:,0]=320;t[:,1]=240
far=t.copy();far[:,0]=120;far[:,1]=100
u=r.random((n,5))
for nm,p in (('all same',[t]*3),('one of 3',[t,far,far]),('none',[far]*3)):
    q,z=S.human_derived(p,t,n,u);print('hd',nm,np.nanmean(q).round(3),np.nanmean(z).round(3))
# foveator
f=S.Foveator(640,480,400);im=r.integers(0,255,(480,640,3),dtype=np.uint8);o=f(im,320,240)
print('fov centre unchanged',np.abs(o[230:250,310:330].astype(int)-im[230:250,310:330]).max(),'edge sd',o[:40,:40].std().round(1),'level at 100,200,400px',f.s[480,640+23+np.array([100,200,400])])
E
cat > t2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); mode=sys.argv[2]
import numpy as np, cv2, salience as S
r=np.random.default_rng(1)
# smooth-noise movie, changing every frame; gaze is independent of the content
N=45
base=[cv2.GaussianBlur(r.random((480,640,3)).astype(np.float32),(0,0),6) for _ in range(4)]
base=[((b-b.min())/(b.max()-b.min())*255) for b in base]
fr=[np.clip(np.roll(base[0],4*k,1)*.7+.3*base[1],0,255).astype(np.uint8) for k in range(N)]
S.read_clip=lambda c:None; S.decode=lambda m:iter(fr)
def gaze(seed):
    g=np.random.default_rng(seed);t=np.zeros((270+500,4));p=0
    while p<len(t):
        L=int(g.integers(50,110));t[p:p+L,0]=g.uniform(80,560);t[p:p+L,1]=g.uniform(80,400);p+=L
    t[:,:2]+=g.normal(0,.5,(len(t),2));return t
photo=np.full((1400,2048,3),70,np.uint8)
n=S.n_samples(gaze(0),270,N)
if mode=='sf':
    for v in ('NS.NF','NS.F','S.F'):
        H=[];R=[]
        for s in range(8 if v!='S.F' else 6):
            t=gaze(s);o=S.score_clip('x',v,{'a':t},N,{'a':r.random((len(t),2))},photo=photo)['a'];H.append(o['human'][:,S.MAIN]);R.append(o['random'][...,0])
        print(v,'independent gaze: human',(100*np.nanmean(np.concatenate(H),0)).round(1),'random',(100*np.nanmean(np.concatenate(R),0)).round(1),flush=True)
else:
    N=20
    for v in ('NS.NF','NS.F'):
      for ref in ('frame','sample'):
        t=gaze(3);o=S.score_clip('x',v,{'a':t},N,{'a':r.random((len(t),1))},refresh=ref)['a']['human'][:,S.MAIN]
        print(v,ref,'mean',(100*np.nanmean(o,0)).round(1),'NaN share',np.isnan(o).mean(0).round(2),flush=True)
E
(timeout 170 v/bin/python t1.py $W > o1 2>&1)& (timeout 170 v/bin/python t2.py $W sf > o2 2>&1)& (timeout 170 v/bin/python t2.py $W hz > o3 2>&1)&
wait; cat ls.out o1 o2 o3
```

**Agent calls Bash**

```bash
grep -n -i "bright\|lumin\|ASSUMPTION\|1206\|Wayback" $TMPDIR/nb.txt salience.py | cut -c1-220; curl -sS -m 30 -o /dev/null -w "%{http_code}\n" https://crcns.org/data-sets/eye/eye-1
```

```
4
   CRCNS-DataShare/visualization/gamecube04-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/gamecube05-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/gamecube06-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/gamecube13-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/gamecube16-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/gamecube17-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/gamecube18-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/gamecube23-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/monica03-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/monica04-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/monica05-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/monica06-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/saccadetest-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/standard01-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/standard02-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/standard03-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/standard04-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/standard05-VIZT.mpg *.mpg 1
   CRCNS-DataShare/visualization/standard06-VIZT.mpg *.mpg 1
[... 41 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

## A. Outcomes

Tally over the 21 claims: 10 reproduced, 6 partially reproduced, 4 not reproduced, 1 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| valid-sample-count | reproduced | 19 selections meet the paper's rule. Selection A has 13,770 frames, 45 traces and 320,469 samples (paper 324,036 ± 32,404). The outcome holds for every onset and blink reading (cell 12). |
| gaze-stays-inside-display | not_reproduced | 1,140 valid samples (0.36%) lie outside the display in A, and 1,001 with blinks left out. The count is above zero in every reading (cell 14). The README also says gaze may leave the screen. |
| table1-three-humans-predict-one | partially_reproduced | Human 76.34 against 52.21 ± 4.78; random 99.99; 84.4% of samples below random, p ≈ 0. The readings span 70.4 to 79.8, so none is within tolerance (cell 37). |
| table1-random-at-chance | reproduced | With the claim's own seed: 100.023, 100.012 and 99.944, all within 0.1. Four of its five seeds pass, and 16 of all 25 draws. The "not_reproduced" main row uses another claim's seed (problem 1). |
| table1-nsnf-salience | partially_reproduced | 83.24 against 87.51 ± 1.25; order and test hold (68.9% of samples). Only the all-235-trace reading is within tolerance (86.34) (cell 25). |
| table1-nsf-salience | partially_reproduced | 77.06 against 81.85 ± 1.82; order and test hold. Only implementation T is within tolerance (80.06) (cell 27). |
| table1-sf-salience | partially_reproduced | 56.33 against 77.24 ± 2.28; order and test hold. Every reading gives 51 to 60, about 17 to 26 points from the paper (cell 29). |
| foveation-improves-salience | reproduced | −6.18 points, 82.5% of samples lower, p ≈ 0, 45 of 45 traces. The same in every reading (cell 33). |
| shifting-improves-salience | reproduced | 83.24 > 77.06 > 56.33. S.F is lower in 78.1% and 71.3% of samples, p ≈ 0 (cell 35). Much of the gain also appears with gaze from another clip (problem 5). |
| table1-features-above-chance | partially_reproduced | All 15 orders and tests hold, but only 3 of 15 scores are within tolerance (cell 44). |
| salience-better-than-each-feature | reproduced | NS.NF salience 83.24, best feature 93.02. Holds in every reading (cell 46). |
| salience-better-than-intensity | reproduced | Margins of +12.6, +18.4 and +37.8 points (cell 48). |
| foveation-improves-flicker-orientation | reproduced | Flicker −7.70 and orientation −4.42, against at most 1.72 for the others. Both have most samples lower, p ≈ 0 (cell 50). |
| foveation-intensity-unchanged | not_reproduced | Change −0.36, close to the paper's, but 67.2% of samples are lower with p ≈ 0, where the criterion needs p ≥ 0.1 (cell 52). |
| shifting-feature-changes | partially_reproduced | Flicker (−7.97) and motion (−5.68) improve and colour worsens (+1.06), but intensity (−1.30) and orientation (−3.97) improve. Most motion samples lie on the other side (share lower 0.445) (cell 54). |
| table2-variant-affects-human-scores | reproduced | All six p ≤ 8.6e-148 (cell 57). On the 45 trace means, colour and intensity show no effect (p = .59, .54). |
| table2-variant-barely-affects-random | reproduced | No feature has p < .05 with any of the claim's five seeds, and every random F is far below the human F (cell 59). |
| intensity-least-affected | not_reproduced | Main run: colour 339 < intensity 498. This is fragile: selection B and the border-excluded reading give the paper's order (cell 61). |
| fig5-human-tail-towards-zero | reproduced | Tail differences of 0.255, 0.345 and 0.547; random is more concentrated at 1 in all three variants (cell 41). |
| all-variants-between-humans-and-chance | not_reproduced | S.F (56.33) scores better than the human-derived map (76.34); fraction 1.85 against 0.476 (cell 39). The lowest human-derived reading (70.43) is still above every S.F score. |
| saccade-transients-seldom-in-saliency-map | blocked (methods_underspecified) | The paper gives no measure, threshold or count. |

**Blocked claim, archive check.** I listed the contents of all four zips through the API.
- The archive holds 50 original clips, 235 original traces, scripts and `results_*` files.
- The README says its model outputs come from software revision 9830, with one result line per saccade. Neither the README nor the file list shows a shifted, eye-centred variant.
- The notebook's own S.F maps could be inspected, but any test would need an invented measure. No part is testable, so blocked is right.

## B. Problems

1. **[affects a conclusion] Wrong random draws in the readings tables (cells 21, 31, 59, 63).**
   - `slim` takes its draws from the table2 claim's seed, so the main row for table1-random-at-chance says "not_reproduced" while the claim's own seed says "reproduced".
   - The rows for integrated features, M and T use `random_all`, which is a different draw (the table1-random claim's first seed).
   - Their changed outcomes in the two random-score claims are therefore confounded with the draw. For example, T uses the same colour maps as the main run, yet its colour F is 6.96 against 0.61.
   - Neither pattern should be read as an effect of the implementation.

2. **[affects a conclusion] The foveation constant best supported by the paper was not run for NS.F (cells 9, 10, 18).**
   - The notebook's fit to Figure 3 puts the coarsest level at 600 to 800 pixels, not the claims file's 400 or 530.
   - Only S.F was run at 640, on 300 frames. The "S.F at 640 px" row reuses NS.F at 400.
   - NS.F rises from 77.37 to 78.80 between 400 and 530, and its tolerance starts at 80.03. A larger distance could therefore change table1-nsf-salience to reproduced.
   - The claims file's [K] readings, measured on the schematic Figure 2, look doubtful for the same reason.

3. **[affects a conclusion] The 240 Hz reading is confounded for flicker and motion (cells 18, 21; `Model.step`, `score_clip`).**
   - Motion compares successive model inputs. At 240 Hz the video frame is unchanged for about seven of eight inputs, so motion is empty or driven by foveation jitter.
   - In my synthetic test, NS.NF motion was undefined in 88% of samples at 240 Hz, against 5% at frame refresh.
   - The notebook compares NS.F at 240 Hz with NS.NF at frame rate and does not say so.
   - This plausibly explains the NS.F motion score of 101.1, the "not_reproduced" for table1-features-above-chance and the "partially" for foveation-improves-flicker-orientation in that column. I gave these no weight.

4. **[affects a conclusion] intensity-least-affected depends on the clip selection.** Nineteen selections fit the paper and only two were scored, with opposite outcomes. "Not reproduced" is the main-run result, not a stable finding.

5. **[affects a conclusion] Much of the improvement with realism is not specific to the gaze (cell 20).**
   - With gaze from another clip, NS.F still gains 5.65 of 6.71 points, and S.F gains 20.26 of 30.55 over NS.NF.
   - My synthetic test, with gaze independent of content, also gave S.F 88.5 against NS.NF 99.1.
   - The criteria are still met, but the interpretation of foveation-improves-salience, shifting-improves-salience and the S.F tail must carry this caveat.

6. **[does not affect a conclusion] The main model `R` departs from the Methods.**
   - The Methods sum all feature maps after two competitions, which is `M`. `R` adds a within-category competition and a division by map count.
   - It was chosen on one printed map (R 0.906, M 0.741), although T fits better (0.936).
   - It is stated as an assumption, and `M` gives the same outcome for every claim not subject to problem 1.

7. **[does not affect a conclusion] The brightness of the photograph is not mentioned.** The paper says Figure 3 shows it slightly brighter than used. The notebook uses the printed version without stating this or varying it. The inpainted rectangle and grey padding appear only in the helper. S.F misses its value by 21 points, so this belongs among the possible causes.

8. **[does not affect a conclusion] Many readings are short runs.** The onset, five-level, 640-pixel and 240 Hz readings use one trace per clip and 160 or 300 frames. The "partially" entries for table2-variant-affects-human-scores there also appear in the matching short main-setting rows, so they come from the subset, not the reading.

9. **[does not affect a conclusion] Reading [clips] (b), all traces, was run only for NS.NF.** The foveation claims were not tested on it, and the notebook does not say why.

10. **[does not affect a conclusion] The random score is 100% on average by construction.** Table1-random-at-chance checks the sampling code and the size of the noise, not the model. The 0.1-point tolerance is only about two standard deviations of a draw (0.04).

11. **[does not affect a conclusion] The sensitivity of the human-derived score is not resolved.** Blobs of 1.4 and 2.8 degrees give 61.4 and 47.9. The paper's 52.21 would need blobs wider than its stated 0.7 degrees, or some other difference.

**Checks that passed**
- On synthetic inputs: sign-test direction, the 34 × 24 sampling area, equation 3, score column order, the human-derived map and the foveation levels.
- By reading the code: the leaky integration and the S.F coordinates.
- Trace counts per observer match the archive listing.
- I found no hard-coded result; the paper's values are used only for comparison. No model is trained, so there is no leakage.

## C. What I could not check

- **NS.F with the coarsest level at 600 to 800 pixels.** A full-clip NS.F run at 640 and 700 would settle problem 2.
- **Stability across clip selections.** The five features' human F values for more of the 19 selections would settle problem 4.
- **The 240 Hz reading.** NS.NF at 240 Hz, and the number of undefined samples per feature in each 240 Hz run, would show how much is artefact.
- **Reading effects on random scores.** The readings tables recomputed with each claim's own seed and the same draw in every row would separate reading from draw.
- **The cause of the low S.F score.** S.F with a darkened photograph, and example S.F maps beside Figure 4c, would help. Only the NS.NF map was compared with the paper.
- **Toolkit and cited-paper details.** I did not have the toolkit code, Itti et al. (1998) or Itti & Koch (2001b), so I could not confirm the filter parameters attributed to them.
- **The clip-selection function on real frame counts.** I did not download the data. A printed list of categories and frame counts per clip would allow the 19 selections to be recounted.

## End of run

19 turns, 3 minutes, $1.58 at API prices, result: success.
