# cavanagh-2019-joint · verifier-1 · run 53247571516

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -50; ls docs docs/archives 2>/dev/null; wc $(find . -name '*.py' -o -name '*.ipynb' -o -name '*.y*ml' -o -name '*.md' -type f)
```

```
./cavanagh-2019-joint.yaml
./.env.test
./dpx.py
./eeg_dpx.py
./stats_dpx.py
./.idea
./.env.development.local
./reproduce_cavanagh_2019.ipynb
./.env.production
./.github
./.gitconfig
./.bash_profile
./.yarnrc.yml
./.vscode
./.env.local
./package-lock.json
./package.json
./.env.development
./paper/10.1007-s11682-019-00171-y.txt
./.mcp.json
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat cavanagh-2019-joint.yaml | head -480
```

```
# Claims for Cavanagh et al. (2019), Brain Imaging and Behavior, doi:10.1007/s11682-019-00171-y,
# "Joint analysis of frontal theta synchrony and white matter following mild traumatic brain injury".
# Data in OPENNEURO:ds005114.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md. The dataset's files were not opened; what its archive page says
# was read only as quoted in papers/match/openneuro-ds005114.yaml.
#
# Text read: the full text as served by PubMed Central (PMC6992511, JATS flattened), main text with
# Methods, Tables 1 to 3, footnote and figure legends. NOT READ: the supplement (Supplemental Figures 1 to
# 11, Supplemental Table 1), which is cited but was not supplied and could not be fetched. The main text
# states in words every result that a claim below takes from it. What is lost is the flow diagrams
# (Supplemental Figures 1 to 3, the N of each analysis), the numbers behind the FA null results
# (Supplemental Figure 8), the posterior electrode sites (Supplemental Figure 11) and the TOPF
# correlations (Supplemental Figure 10). The behavioral shift index (Supplemental Table 1) has no result in
# the main text, so it has no claim. No PDF or figure image was at hand, so values shown only inside
# figures are not given here.
# Table 3 drops the decimal point of some p values ("p=78"); they are recorded as 0.78 and so on. The quote
# checker reports 0.18, 0.33 and 0.82 as not found for that reason; they were confirmed by reading.
#
# Code read: the paper says "Data and code for this experiment are available on the PRED+CT website:
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
tail -n +481 cavanagh-2019-joint.yaml
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/aeb566bb-a6e6-4360-bc55-fc24ec179f95/tool-results/b0xi3s24g.txt

Preview (first 2KB):
  - about: bX minus aX accuracy, main effect of group
    test: mixed linear model
    statistic: F(1,72.85)=0.25
    p: 0.62
  - about: bX minus aX accuracy, group by session
    test: mixed linear model
    statistic: F(2,113.03)=1.40
    p: 0.25
  criterion: >-
    A claim of absence. bX minus aX for RT and for accuracy, as in B, each in the model of G. Reproduced when the main
    effect of group and the group by session interaction have p of 0.05 or more for both; not
    reproduced when any is below. The code uses the ratio bX / aX, shown as a variant.
- id: table3-task-reliability-range
  statement: >-
    The reliability of task performance over sessions varied widely across measures and groups, from .29 to
    .95.
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat dpx.py eeg_dpx.py
```

```
"""Loading OpenNeuro ds005114 (snapshot 1.0.0) for Cavanagh et al. (2019): tables, events, behavior, exclusions.

Where a choice comes from is said where it is made. "Claims X" is the shared method X of
claims/cavanagh-2019-joint.yaml, which cites the paper's Methods or its scripts; the same scripts are in the
snapshot's code/ folder (s1 = code/s1_DPX_Load_Data.m and so on).
"""
import io
import re
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
import scipy.io as sio

DATASET, VERSION = "ds005114", "1.0.0"
PAPER = "cavanagh-2019-joint"
_QUERY = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
[... 553 more lines not kept]
```

**Agent calls Bash**

```bash
cat stats_dpx.py; cat paper/*.txt | head -c 45000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json
n=json.load(open('reproduce_cavanagh_2019.ipynb'))
for i,c in enumerate(n['cells']):
    print(f'\n#### [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        t=''.join(t); print('--- OUT', list(o.get('data',{}).keys())); print(t[:9000])
E
python3 $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 45000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/aeb566bb-a6e6-4360-bc55-fc24ec179f95/tool-results/b7855v6ep.txt

Preview (first 2KB):
  1739  18437 140384 /tmp/claude-1001/nb.txt

#### [0] markdown
# Reproducing Cavanagh et al. (2019) from OpenNeuro ds005114

**Paper.** Cavanagh JF and others (2019). Joint analysis of frontal theta synchrony and white matter following mild traumatic brain injury. *Brain Imaging and Behavior*. [doi:10.1007/s11682-019-00171-y](https://doi.org/10.1007/s11682-019-00171-y). The claims file was written from the full text in PubMed Central (PMC6992511), without the supplement, and from the authors' shared scripts.

**Dataset.** [OpenNeuro ds005114](https://openneuro.org/datasets/ds005114/versions/1.0.0), snapshot 1.0.0 (doi:10.18112/openneuro.ds005114.v1.0.0). The paper cites no version of it (it points to PRED+CT, accession d010). Snapshot 1.0.0 is the only one published, so it is the one used. Files are read at the address of their pinned object version, into memory. The `id` of each file read for a figure or a table is printed in the data check.

**What the dataset holds.** Raw EEG of the DPX task with its triggers for 91 participant folders over three sessions, and under `code/` the authors' scripts, the table of questionnaires and test scores that the scripts load (`BigAgg_4DPX.mat`), and some group-level results of the diffusion and joint ICA analyses. It holds no diffusion data of any participant.

**Method.** The letters A to K and O1 to O7 are those of the shared methods and open details in the head of `claims/cavanagh-2019-joint.yaml`. Details that the file lacks were read in the snapshot's own copy of the authors' scripts, which are cited where used. The seed of each claim is `zlib.crc32(b"cavanagh-2019-joint/<claim id>")`, and results that rest on random draws are repeated at the seed plus 1000, 2000, 3000 and 4000.

| Claim | Status |
|---|---|
| tabl
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 481,700p cavanagh-2019-joint.yaml | head -c 29000
```

```
- about: bX minus aX accuracy, main effect of group
    test: mixed linear model
    statistic: F(1,72.85)=0.25
    p: 0.62
  - about: bX minus aX accuracy, group by session
    test: mixed linear model
    statistic: F(2,113.03)=1.40
    p: 0.25
  criterion: >-
    A claim of absence. bX minus aX for RT and for accuracy, as in B, each in the model of G. Reproduced when the main
    effect of group and the group by session interaction have p of 0.05 or more for both; not
    reproduced when any is below. The code uses the ratio bX / aX, shown as a variant.
- id: table3-task-reliability-range
  statement: >-
    The reliability of task performance over sessions varied widely across measures and groups, from .29 to
    .95.
  source: Results, Task Performance; Table 3, reliability columns
  quote: >-
    Reliabilities for RT and accuracy spanned a wide range across measures and groups (.29 to .95)
  expected:
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 701,960p cavanagh-2019-joint.yaml | head -c 29000
```

```
also gives Spearman's, shown as a variant. Reproduced when the mTBI correlation is negative with p < 0.055
    (K) and the control correlation has p of 0.05 or more. Partially reproduced when the mTBI correlation is
    within tolerance of -.34 but its p is higher. The control value of -.04 has no tolerance of its own, as it
    stands for the absence of a relation. Both readings of O1 are run.
- id: suppfig7-recovery-by-hemisphere
  statement: >-
    The relation of session 1 synchrony to FrSBe recovery in the mTBI group was strongest on the left side,
    with the same trend on the right.
  source: Results, Identifying the Functional EEG Network, paragraph 2 (Supplemental Figure 7)
  quote: >-
    This pattern was most robust on the left side, but right sided ISPC had the same general trend
  criterion: >-
    As fig5-synchrony-predicts-recovery, in the mTBI group, for left (FCz-F5) and right (FCz-F6) ISPC apart. No
    numbers or test of the difference are given in the main text. Reproduced when both correlations are
    negative and the left one is stronger. Both readings of O1 are run.
- id: suppfig6-f5-misses-peak-session3
  statement: >-
    At session 3 the F5 electrode was not at the spatial peak of phase synchrony with FCz.
  source: Discussion, Limitations, paragraph 2 (Supplemental Figure 6)
  quote: >-
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
cat stats_dpx.py
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/nb.txt
```

```
"""Statistics for Cavanagh et al. (2019): the mixed model (Claims G, O2, O4) and the reliabilities (H, O3).

The model is the one Table 3's degrees of freedom point to: REML, session repeated within participant with a
first-order autoregressive residual covariance, F tests with Satterthwaite denominator degrees of freedom.
"""
import numpy as np
from scipy import optimize, stats


def _hessian(f, x, h=1e-3):
    n, f0 = len(x), f(x)
    H, e = np.zeros((n, n)), np.eye(n) * h
    for i in range(n):
        for j in range(i, n):
            if i == j:
                H[i, i] = (f(x + e[i]) - 2 * f0 + f(x - e[i])) / h ** 2
            else:
                H[i, j] = H[j, i] = (f(x + e[i] + e[j]) - f(x + e[i] - e[j]) - f(x - e[i] + e[j])
                                     + f(x - e[i] - e[j])) / (4 * h * h)
    return H
[... 162 more lines not kept]
```

```
#### [0] markdown
# Reproducing Cavanagh et al. (2019) from OpenNeuro ds005114

**Paper.** Cavanagh JF and others (2019). Joint analysis of frontal theta synchrony and white matter following mild traumatic brain injury. *Brain Imaging and Behavior*. [doi:10.1007/s11682-019-00171-y](https://doi.org/10.1007/s11682-019-00171-y). The claims file was written from the full text in PubMed Central (PMC6992511), without the supplement, and from the authors' shared scripts.

**Dataset.** [OpenNeuro ds005114](https://openneuro.org/datasets/ds005114/versions/1.0.0), snapshot 1.0.0 (doi:10.18112/openneuro.ds005114.v1.0.0). The paper cites no version of it (it points to PRED+CT, accession d010). Snapshot 1.0.0 is the only one published, so it is the one used. Files are read at the address of their pinned object version, into memory. The `id` of each file read for a figure or a table is printed in the data check.

**What the dataset holds.** Raw EEG of the DPX task with its triggers for 91 participant folders over three sessions, and under `code/` the authors' scripts, the table of questionnaires and test scores that the scripts load (`BigAgg_4DPX.mat`), and some group-level results of the diffusion and joint ICA analyses. It holds no diffusion data of any participant.

**Method.** The letters A to K and O1 to O7 are those of the shared methods and open details in the head of `claims/cavanagh-2019-joint.yaml`. Details that the file lacks were read in the snapshot's own copy of the authors' scripts, which are cited where used. The seed of each claim is `zlib.crc32(b"cavanagh-2019-joint/<claim id>")`, and results that rest on random draws are repeated at the seed plus 1000, 2000, 3000 and 4000.

| Claim | Status |
|---|---|
| table1-sample-and-attrition | tested |
| table1-groups-differ-premorbid-iq | tested |
| table1-neuropsychology | tested |
| table2-injury-characteristics | tested |
| fig1-more-symptoms-in-mtbi | tested |
| table3-only-nsi-converges | tested |
| rivermead-no-ch
[... 424 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29000
```

```
xes>
--- OUT []
               score  n ctl  n mTBI     ctl    mTBI      t      p  paper ctl  paper mTBI  in tolerance
                 age     32      52 29.5938 28.9615 0.2710 0.7871      29.59       28.96          True
           education     32      52 14.7812 13.5385 2.2997 0.0240      14.78       13.53          True
         WAIS Coding     32      52 10.5312  9.2308 2.2285 0.0286      10.53        9.23          True
           WAIS Span     32      52 11.0312  9.5192 2.6372 0.0100      11.03        9.52          True
HVLT-R Trials 1 to 3     32      52  9.0104  7.7692 3.5630 0.0006       9.01        7.77          True
 HVLT-R Delay Recall     32      52 48.6562 37.9038 4.0254 0.0001      48.66       37.90          True


#### [22] markdown
## Injury characteristics (Table 2)

`table2-injury-characteristics`. The mTBI patients were assessed a median of 10 days after injury, with a median loss of consciousness of 4.5 minutes; most had a Glasgow Coma Scale of 15 and about half a loss of memory. Motor vehicle accidents were the most common cause (52%).

No quote; the claims file says: "Numbers from Table 2. The text says only that it details the injury characteristics." (Table 2)

Quartiles follow MATLAB's `quantile` (the sorted values at (i - 0.5)/n), as the authors' script s3 was run in MATLAB. The mechanism is free text in `code/BigAgg_4BIDS.xlsx`.

[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/nb.txt | head -c 29000
```

```
0.858       0.630   0.86    True    True
     RT controls 21         0.790      0.789       0.556   0.74    True    True
     RT     mTBI 19         0.938      0.935       0.834   0.95    True    True
   dAcc controls 21         0.509      0.504       0.257   0.55    True    True
   dAcc     mTBI 21         0.712      0.731       0.452   0.76    True    True
    dRT controls 21         0.580      0.578       0.315   0.71   False   False
    dRT     mTBI 21        -0.112     -0.106      -0.035   0.29   False   False

Variant, ratio bX / aX (values in tolerance: 3 under (a), 4 under (b)):
measure    group  n  (a) ICC(A,k)  (b) alpha  single ICC  paper  ok (a)  ok (b)
     RT controls 21         0.790      0.789       0.556   0.69   False   False
     RT     mTBI 19         0.938      0.935       0.834   0.86    True    True
    Acc controls 21         0.746      0.746       0.494   0.74    True    True
    Acc     mTBI 19         0.836      0.858       0.630   0.95   False    True
    qRT controls 21         0.540      0.538       0.282   0.55    True    True
    qRT     mTBI 21         0.145      0.141       0.053   0.76   False   False
   qAcc controls 21         0.515      0.512       0.262   0.71   False   False
   qAcc     mTBI 21         0.717      0.736       0.458   0.29   False   False

Variant, rows exchanged and ratio (values in tolerance: 6 under (a), 6 under (b)):
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87001 $TMPDIR/nb.txt | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +116001 $TMPDIR/nb.txt | head -c 29000
```

```
")
--- OUT []
O1  seed +  forming p   n  cluster p  sum |t|  clusters p<.05  largest at Hz  at ms  4.6 Hz largest at ms  mean in window  cluster holds  in theta
 a       0       0.05 175        NaN    0.000               0          3.111    280                   110          -0.004          False     False
 a       0       0.01 175        NaN    0.000               0          3.111    280                   110          -0.004          False     False
 a    1000       0.05 175        NaN    0.000               0          1.023   1000                   390          -0.003          False     False
 a    1000       0.01 175        NaN    0.000               0          1.023   1000                   390          -0.003          False     False
 a    2000       0.05 175        NaN    0.000               0          3.368    270                   380           0.000          False     False
 a    2000       0.01 175        NaN    0.000               0          3.368    270                   380           0.000          False     False
 a    3000       0.05 175        NaN    0.000               0          3.368    270                   190           0.006          False     False
 a    3000       0.01 175        NaN    0.000               1          3.368    270                   190           0.006          False     False
 a    4000       0.05 175      1.000   12.286               0          3.368    280                   450           0.005          False     False
 a    4000       0.01 175        NaN    0.000               0          3.368    280                   450           0.005          False     False
 b       0       0.05 175        NaN    0.000               0         20.922    270                   110          -0.005          False     False
 b       0       0.01 175        NaN    0.000               1         20.922    270                   110          -0.005          False     False
 b    1000       0.05 175      1.000   19.885               0         19.32
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 paper/*.txt
```

```
group False ; power in tolerance False
criterion, O1 (b), seed +3000: icc: all six ISPC below 0.5 True, and below the power of the same group True; alpha: all six ISPC below 0.5 True, and below the power of the same group True ; power in tolerance False
criterion, O1 (b), seed +4000: icc: all six ISPC below 0.5 True, and below the power of the same group True; alpha: all six ISPC below 0.5 True, and below the power of the same group True ; power in tolerance False

--- OUT ['image/png', 'text/plain']
<Figure size 648x288 with 2 Axes>
--- OUT []
mTBI participant farthest from the mean: 3026 [0.800000011920929, -26.399999618530273, 1.399999976158142] dB; reliability of power in mTBI without this one: ICC {'a': np.float64(0.462), 'b': np.float64(0.416)}


#### [65] markdown
## Synchrony and recovery (Figure 5)

`fig5-synchrony-predicts-recovery`. In the mTBI group, higher bilateral theta synchrony at session 1 went with a larger fall in FrSBe score from session 1 to session 2 (r = -.34). There was no such relation in the controls (r = -.04).

Paper: "bilateral session 1 ISPC was able to predict future recovery in FrSBe scores within the mTBI group (r(31)=−.34, p=.05, R 2 =.12) whereas there was no meaningful relationship in the control group (r(23)=−.04, p=.86, R 2 =0)" (Results, Identifying the Functional EEG Network, paragraph 2; Figure 5)

#### [66] code
fr = kept.assign(change=kept.FrSBe_2 - kept.FrSBe_1)[["id", "change"]].dropna()
def recovery(claim, cols):
[... 295 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/l.py <<'E'
import sys; sys.path.insert(0,'.')
import dpx
f=dpx.files(); print(len(f))
for k,v in sorted(f.items()):
    if not k.startswith('sub-'): print(v['size'],k)
import collections
print(collections.Counter(k.split('/')[-1].split('_')[-1] for k in f if k.startswith('sub-')))
print(collections.Counter(k.split('/')[2] for k in f if k.startswith('sub-') and k.count('/')>2))
E
python3 $TMPDIR/l.py
python3 - <<'E'
import json
n=json.load(open('reproduce_cavanagh_2019.ipynb'))
print([(i,c.get('execution_count')) for i,c in enumerate(n['cells']) if c['cell_type']=='code'])
O=("Fp1 Fz F3 F7 FT9 FC5 FC1 C3 T7 TP9 CP5 CP1 Pz P3 P7 O1 Oz O2 P4 P8 TP10 CP6 CP2 Cz C4 T8 FT10 FC6 FC2 F4 F8 Fp2 AF7 AF3 AFz F1 F5 FT7 FC3 FCz C1 C5 TP7 CP3 P1 P5 PO7 PO3 POz PO4 PO8 P6 P2 CP4 TP8 C6 C2 FC4 FT8 F6 F2 AF4 AF8 CPz").split()
K=[i for i in range(64) if i not in (4,9,20,26)]
L=[O[i] for i in K]; print(len(L),[L[i-1] for i in (36,40,50)], L.index('F5')+1,L.index('F6')+1)
E
python3 -c "import statsmodels,scipy,picard" ; curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds005114\"){snapshots{tag created}}}"}'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas requests statsmodels python-picard matplotlib 2>&1 | tail -3
cat > $TMPDIR/l.py <<'E'
import json,urllib.request,collections
q='{snapshot(datasetId:"ds005114",tag:"1.0.0"){files(recursive:true){filename size directory}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"content-type":"application/json","User-Agent":"python-client"})
f=[x for x in json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"] if not x["directory"]]
print(len(f))
for x in sorted(f,key=lambda x:x["filename"]):
    if not x["filename"].startswith("sub-"): print(x["size"],x["filename"])
print(collections.Counter(x["filename"].split("_")[-1] for x in f if x["filename"].startswith("sub-")))
E
python3 $TMPDIR/l.py
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
1865
63 .datalad/config
427 .gitattributes
36 CHANGES
889 README
14082 code/APPLE_DPX.m
9912 code/BEH_DPX.m
4818 code/BV_Chanlocs_60.mat
375221 code/BigAgg_4BIDS.xlsx
26808 code/BigAgg_4DPX.mat
28884480 code/CTL_IC4_z0.nii
28884480 code/CTL_IC4_z2.5.nii
28884480 code/CTL_IC4_z2_JHUmask.nii
28884480 code/CTL_IC4_z4.nii
28884480 code/CTL_IC4_z4_JHUmask.nii
28884480 code/CTL_IC4_z5.nii
6748509 code/JHU-ICBM-FA-1mm.nii.gz
1946 code/JHU-WhiteMatter-LABELS-1mm.nii.txt
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s; cat > $TMPDIR/g.py <<'E'
import json,urllib.request,sys
from concurrent.futures import ThreadPoolExecutor
q='{snapshot(datasetId:"ds005114",tag:"1.0.0"){files(recursive:true){filename size directory urls}}}'
H={"content-type":"application/json","User-Agent":"python-client"}
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),H)
f={x["filename"]:x for x in json.load(urllib.request.urlopen(r,timeout=50))["data"]["snapshot"]["files"]}
def g(k):
    d=urllib.request.urlopen(urllib.request.Request(f[k]["urls"][0],headers={"User-Agent":"python-client"}),timeout=50).read()
    open(sys.argv[1]+"/"+k.split("/")[-1].replace(" ","_"),"wb").write(d)
with ThreadPoolExecutor(8) as e: list(e.map(g,[k for k in f if k.startswith("code/") and (k.endswith(".m") or k.endswith("READ ME.txt"))]+["README"]))
E
python3 -I $TMPDIR/g.py $TMPDIR/s; cd $TMPDIR/s; cat README READ_ME.txt; grep -n "load(\|save(\|MEGA_FA_SYNCH\|MEGA_4jICA\|csvread\|ica_fuse" s[0-9]*.m STEP3*.m; echo; sed -n 1,140p s8b*.m | cut -c1-220
```

```
Dot Probe Continuous Performance Task in control & sub-acute mild TBI.   Published here: https://pubmed.ncbi.nlm.nih.gov/31368085/    For CTL and sub-acute mTBI: Session 1 was from 3 to 14 days post-injury and was the only session with MRI. MRI will be uploaded later (bug issues on upload).  Session 2 was ~2 months (1.5 to 3) and Session 3 was ~4 months (3 to 5) following Session 1.   There was A LOT of subject attrition over timepoints.   Same samples as reported here: https://psycnet.apa.org/record/2020-66677-001   https://pubmed.ncbi.nlm.nih.gov/31344589/  10.1016/j.neuropsychologia.2019.107125   Task included in Matlab programming language.   Data collected 2016-2018 in the Center for Brain Recovery and Repair at the UNM Health Sciences Center.  Check the .xls sheet under code folder for *LOTS* more meta data.   Analysis scripts are included.  - James F Cavanagh 04/29/2024
When this project began (2014!) a future focus on data sharing was not considered.  So data are imperfectly organized for this purpose.  C'est la vie.

All data are the output of STEP2_DPX_PostProc.m.   These are highly processed data that are called by the STEP3_Manuscript_DPX.m script.   

So you should at least be able to re-create the findings from the manuscript.

Files are labeled: ID _ session _ task _ Process _ Reference(L=Laplacian, V=Volt) .mat  (e.g. 3001_1_DPX_TFandERPs_L.mat)

In the future, I would need to convert the raw data to .mat data so it could be run through STEP1 and people could clean it as they see fit,
 and then input into STEP2 so they could process it as they like.  But that day is not today.

s1_DPX_Load_Data.m:6:load([homedir,'BigAgg_4DPX.mat']);
s1_DPX_Load_Data.m:95:                load([num2str(subno),'_',num2str(ti),'_DPX_TFandERPs_V.mat'],'ERP','TRL_ct','RT','VECTOR');
s1_DPX_Load_Data.m:99:                load([num2str(subno),'_',num2str(ti),'_DPX_TFandERPs_L.mat'],'ISPC','SYNCH_TOPO','POWER','POWER_TOPO');  
s1_DPX_Load_Data.m:109:            load([behsavel
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cd  export OMP_NUM_THREADS=1; cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np,pandas as pd, stats_dpx as S, eeg_dpx as E, dpx
import statsmodels.formula.api as smf
rng=np.random.default_rng(1)
# null calibration of mixed(), dropout, AR1
ps=[]
for k in range(120):
    rows=[]
    for i in range(70):
        e=np.zeros(3); e[0]=rng.normal()
        for j in (1,2): e[j]=.6*e[j-1]+.8*rng.normal()
        for s in range(3):
            if s==0 or rng.random()>.25: rows.append((e[s],i%2,s+1,i))
    d=pd.DataFrame(rows,columns=["y","mtbi","session","id"]); r=S.mixed(d)
    ps.append([r["terms"][t]["p"] for t in ("group","group:session")])
print("null rejection", (np.array(ps)<.05).mean(0), "rho",r["rho"], S.show(r))
# bilateral b reading vs complete; reliability vs formula
M=rng.normal(size=(30,1))+rng.normal(size=(30,3))*.7
k=3; print(S.reliability(M), "alpha", k/(k-1)*(1-M.var(0,ddof=1).sum()/M.sum(1).var(ddof=1)))
# events parser
c=[1,37,51,41,7,37,57,42,8,38,62,43,2,52,41,3,37,51,7,37,63,43]
ev=pd.DataFrame({"value":[f"S{x:3d}" for x in c],"onset":np.arange(len(c))*.5})
print(dpx.trials(ev)); print({a:b for a,b in dpx.behavior(dpx.trials(ev)).items()})
# wavelet kernel : peak freq and phase
t=(-2000+np.arange(1250)*4)/1000
K=E.kernels(np.arange(300,701,4),range(50)); x=np.cos(2*np.pi*E.FREX[19]*t)
p=(np.abs(np.einsum("t,fto->fo",x,K))/np.abs(K).sum(1)).mean(1); print("peak",E.FREX[p.argmax()],E.FREX[19])
# interpolation / laplacian with synthetic montage
class C: pass
m=C.__new__(E.Montage) if False else object.__new__(E.Montage)
i=np.arange(60)+.5; ph=np.arccos(1-i/60*1.2); th=np.pi*(1+5**.5)*i
m.unit=np.c_[np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)]
m.cos=np.clip(1-((m.unit[:,None]-m.unit[None])**2).sum(-1)/2,-1,1)
f=m.unit[:,0]*m.unit[:,2]+.5*m.unit[:,1]; T=m.interpolation(np.array([10,25])); print("interp",(T@f)[[10,25]],f[[10,25]])
L=m._laplacian(); y2=m.unit[:,0]*m.unit[:,1]; inn=m.unit[:,2]>.3; print("lap l=2 corr/gain (expect +6)",np.corrcoef((L@y2)[inn],y2[inn])[0,1],np.polyfit(y2[inn],(L@y2)[inn],1)[0], "const",np.abs(L@np.ones(60)).max())
# epoch rejection: single-channel artefact
D=rng.normal(size=(200,60,500))*10; D[5,30]*=40; D[9]*=3; b=E.bad_epochs(D); print("1-channel 40x artefact rejected:",b[5],"; all-channel 3x:",b[9],b.sum())
for a in (5,10,20):
    D=rng.normal(size=(200,60,500))*10*rng.lognormal(0,.4,size=(200,1,1)); D[5,30]*=a; print(a,E.bad_epochs(D)[5])
E
$TMPDIR/v/bin/python $TMPDIR/t.py
```

```
null rejection [0.04166667 0.04166667] rho 0.6750919589274131 group F(1,71.54) = 0.25, p = 0.6210; group:session F(2,104.06) = 0.25, p = 0.7810
{'n': 30, 'icc': np.float64(0.8777530369207039), 'alpha': np.float64(0.874632095271087), 'single': np.float64(0.7053092172414889)} alpha 0.8746320952710871
   onset      B  cue_ok probe  probe_ok     rt
0    0.0  False     1.0    aX       1.0  500.0
1    2.0   True     1.0    bX       0.0  500.0
2    4.0   True     0.0    bX       1.0  500.0
3    6.0  False     NaN    aY       1.0  500.0
4    7.5  False     1.0    aX       NaN    NaN
5    9.0   True     1.0    bY       1.0  500.0
{'acc_aX': np.float64(1.0), 'rt_aX': np.float64(500.0), 'n_aX': 1, 'acc_aY': nan, 'rt_aY': nan, 'n_aY': 0, 'acc_bX': np.float64(0.5), 'rt_bX': np.float64(500.0), 'n_bX': 2, 'acc_bY': np.float64(1.0), 'rt_bY': np.float64(500.0), 'n_bY': 1}
peak 4.6270705618430465 4.6270705618430465
interp [0.46275837 0.40875259] [0.46278703 0.40856034]
lap l=2 corr/gain (expect +6) 0.999999478397434 5.995507214491922 const 3.056044306504191e-11
1-channel 40x artefact rejected: True ; all-channel 3x: True 2
5 False
10 False
20 False
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; grep -v '^\s*%' s8_DPX*.m | sed -n 1,95p | cut -c1-200; echo =====REV; cut -c1-170 STEP2_DPX_PostProc_REVISIONS.m | grep -n "chans\|ISPC\|SYNCH\|randperm\|BadTr\|38\|37" | head -50; echo ====RT2D; cat Run_Thresh_2D.m | cut -c1-170; grep -rn "MEGA_FA_SYNCH_corr" . | head
```

```
clear *FAdirs *dirFlags *subFolders *FAdirlist si URSI *fadi inhere *B_list;

CTL_jICAdir='Z:\EXPERIMENTS\mTBICoBRE\jICA\FA 2Groups\CTL\';
CTL_FAdirs=dir(CTL_jICAdir);
CTL_dirFlags = [CTL_FAdirs.isdir];
CTL_subFolders = CTL_FAdirs(CTL_dirFlags);
for CTL_fadi=3:length(CTL_subFolders); % b/c of . and ..
    CTL_FAdirlist(CTL_fadi-2)=str2num(CTL_subFolders(CTL_fadi).name(end-4:end));
end

mTBI_jICAdir='Z:\EXPERIMENTS\mTBICoBRE\jICA\FA 2Groups\mTBI\';
mTBI_FAdirs=dir(mTBI_jICAdir);
mTBI_dirFlags = [mTBI_FAdirs.isdir];
mTBI_subFolders = mTBI_FAdirs(mTBI_dirFlags);
for mTBI_fadi=3:length(mTBI_subFolders); % b/c of . and ..
    mTBI_FAdirlist(mTBI_fadi-2)=str2num(mTBI_subFolders(mTBI_fadi).name(end-4:end));
end

FAdirlist=[CTL_FAdirlist,mTBI_FAdirlist];

[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; sed -n 140,375p s8b*.m | cut -c1-190
```

```
MEGA_jICA_SYNCH{groupi}(si-2,:)=nanmean(SYNCH_Masked(:,2:3),1);
        MEGA_nonweighted_SYNCH{groupi}(si-2,:)=nanmean(SYNCH(find(tx2disp==400):find(tx2disp==700),2:3),1);
        
        clear FA SYNCH FA_Masked SYNCH_Masked ;
    end
    
end


%%  Save masks

% ###########
component=4;
Zthresh_FA=4;
% ###########
FA_template=load_nii('Z:\EXPERIMENTS\mTBICoBRE\jICA\FA\M87108029\tbdti_FA.nii');

clear jICA_FA FA_template.img;
jICAoutput=load_nii([jICAdir,'\JHU_joint_comp_ica_feature_2_group_1.nii']);   
jICA_FA=squeeze(jICAoutput.img(:,:,:,component)); 
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; echo ==STEP2; grep -v '^\s*%' STEP2_DPX_PostProc.m | cut -c1-190 | sed -n 1,330p
```

```
==STEP2

clear all; clc
addpath('Z:\EXPERIMENTS\mTBICoBRE\EEG\');
savedir='Z:\EXPERIMENTS\mTBICoBRE\EEG\DPX Processed\';

load('Z:\EXPERIMENTS\mTBICoBRE\EEG\BV_Chanlocs_60.mat');

datadir='Z:\EXPERIMENTS\mTBICoBRE\EEG\DPX Preproc\';
[D_DAT,D_HDR,D_ALL]=xlsread('Z:\F\mTBICoBRE\ANALYSIS\QUALITY_CHECK.xlsx','DPX_ICAs');
FILEENDER='_DPX.mat';

cd(datadir);

srate=500;
tx=-2000:1000/srate:6998;
B1=find(tx==-300);  B2=find(tx==-200);
T1=find(tx==-500);  T2=find(tx==1000);
tx2disp=-500:2:1000;

[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; echo ==s2; cut -c1-170 s2*.m; echo ==APPLE; cut -c1-180 APPLE_DPX.m | sed -n 1,260p
```

```
==s2

% Kill 2 mTBI with out LOC        
badidx=find(IDENTITY.DEMO(:,1)==3004);
IDENTITY.DEMO(badidx,:)=NaN; IDENTITY.TBI(badidx,:)=NaN; IDENTITY.NP(badidx,:)=NaN; IDENTITY.QUEX(badidx,:)=NaN; IDENTITY.QUEXDIFF(badidx,:)=NaN; clear badidx; 
badidx=find(IDENTITY.DEMO(:,1)==3056);
IDENTITY.DEMO(badidx,:)=NaN; IDENTITY.TBI(badidx,:)=NaN; IDENTITY.NP(badidx,:)=NaN; IDENTITY.QUEX(badidx,:)=NaN; IDENTITY.QUEXDIFF(badidx,:)=NaN;  clear badidx; 

% Kill people with pre-existing head injuries
badidx=find(IDENTITY.DEMO(:,1)==3024);
IDENTITY.DEMO(badidx,:)=NaN; IDENTITY.TBI(badidx,:)=NaN; IDENTITY.NP(badidx,:)=NaN; IDENTITY.QUEX(badidx,:)=NaN; IDENTITY.QUEXDIFF(badidx,:)=NaN;  clear badidx; 
badidx=find(IDENTITY.DEMO(:,1)==3053);
IDENTITY.DEMO(badidx,:)=NaN; IDENTITY.TBI(badidx,:)=NaN; IDENTITY.NP(badidx,:)=NaN; IDENTITY.QUEX(badidx,:)=NaN; IDENTITY.QUEXDIFF(badidx,:)=NaN;  clear badidx; 

% Kill *sessions* if they had an intervening head injury
for si=1:length(IDENTITY.DEMO)
    if IDENTITY.DEMO(si,1)==3034 && IDENTITY.DEMO(si,2)==3
        badidx=si;
        IDENTITY.DEMO(badidx,:)=NaN; IDENTITY.TBI(badidx,:)=NaN; IDENTITY.NP(badidx,:)=NaN; IDENTITY.QUEX(badidx,:)=NaN;  IDENTITY.QUEXDIFF(badidx,:)=NaN; 
        clear badidx; 
[... 317 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; echo ==BEH; cut -c1-170 BEH_DPX.m; echo ==s1; sed -n 80,175p s1*.m | cut -c1-170; echo ==REACTIVE; cut -c1-170 REACTIVE_4_REVISION.m
```

```
==BEH
%% DPX JFC
clear all; clc

datadir='Y:\EEG_Data\mTBICoBRE\';
saveloc='Z:\EXPERIMENTS\mTBICoBRE\MANUSCRIPT DPX\Beh\';

sx_dirs=dir([datadir,'M*']);   
for sxi=1:length(sx_dirs)
    for ses=1:3
        sessdir=[datadir,sx_dirs(sxi).name,'\eegBehavior\RawBehaviorEEG\ses',num2str(ses),'\'];
        sx_sess{sxi}{ses}=dir([sessdir,'*Block*_DPX.mat']);    % 3001, 3002 #1 have 6 blocks.  Just ignore these ones.
        % ------------ get data
        if ~isempty( sx_sess{sxi}{ses} )
            BEH=[];
            for blocki=2:length( sx_sess{sxi}{ses} );  % block 0 is practice
                load([sessdir,sx_sess{sxi}{ses}(blocki).name]);
                BEH=[BEH;DATA]; clear DATA;
            end
            sx_data{sxi}{1,ses}=BEH;  clear BEH;
[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/h.py <<'E'
import json,urllib.request,zlib,struct
H={"content-type":"application/json","User-Agent":"python-client"}
q='{snapshot(datasetId:"ds005114",tag:"1.0.0"){files(recursive:true){filename size urls}}}'
f={x["filename"]:x for x in json.load(urllib.request.urlopen(urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),H),timeout=50))["data"]["snapshot"]["files"]}
def rng(u,a,n): return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"python-client","Range":f"bytes={a}-{a+n-1}"}),timeout=50).read()
for k in ("MEGA_FA_SYNCH_corr","MEGA_4jICA_SYNCH","MEAN_FA_4MASK"):
    u,s=f[f"code/{k}.mat"]["urls"][0],f[f"code/{k}.mat"]["size"]; p=128
    while p<s:
        t,n=struct.unpack("<II",rng(u,p,8)); b=rng(u,p+8,min(n,3000)); d=zlib.decompressobj().decompress(b,400) if t==15 else b
        # tag(8) flags(16) dims tag(8)+dims
        nd=struct.unpack("<I",d[28:32])[0]//4; dims=struct.unpack("<%di"%nd,d[32:32+4*nd]); o=32+4*nd+(4*nd)%8
        a,l=struct.unpack("<II",d[o:o+8]); name=d[o+4:o+4+(a>>16)] if a>>16 else d[o+8:o+8+l]
        print(k,"class",d[16],"dims",dims,name,"compressed",n); 
        if d[16]==1: print("   first cell header",struct.unpack("<12I",d[o+(8 if a>>16 else 8+l+(-l)%8):][:48]))
        p+=8+n
E
python3 -I $TMPDIR/h.py
cd $TMPDIR/s; echo ==s8head; sed -n 1,35p s8_DPX*.m | cut -c1-170; grep -n "Space_ROI" *.m | head; echo ==s6c; cut -c1-170 s6c*.m; echo ==STEP1; grep -n "rmbase\|reref\|epoch(\|filt\|select\|resample" STEP1*.m; grep -n "QUEXDIFF" s1*.m s3*.m | head -5; grep -n "TOPF\|NP(" s1*.m | head; echo ==s7c; grep -n "CLUSTERS\b.*=\|CLUSTERS_HDR\|1.9477\|2.0812\|<16\|>=16\|0.25\|CLUSTERS{" s7c*.m | head -30
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; echo ==s6b; cut -c1-180 s6b*.m | head -110; echo ==s6; cut -c1-170 s6_*.m | head -120
```

```
MEGA_FA_SYNCH_corr class 1 dims (1, 2) b'MEGA_FA_SYNCH_corr' compressed 12575827
   first cell header (14, 115536680, 6, 8, 1, 0, 5, 8, 1, 2, 1, 0)
MEGA_4jICA_SYNCH class 1 dims (1, 2) b'MEGA_4jICA_SYNCH' compressed 331997
   first cell header (14, 150248, 6, 8, 6, 0, 5, 8, 25, 751, 1, 0)
MEAN_FA_4MASK class 6 dims (182, 218, 182) b'MEAN_FA_4MASK' compressed 411326
==s8head
%% Select these for jICA
clear *FAdirs *dirFlags *subFolders *FAdirlist si URSI *fadi inhere *B_list;

CTL_jICAdir='Z:\EXPERIMENTS\mTBICoBRE\jICA\FA 2Groups\CTL\';
CTL_FAdirs=dir(CTL_jICAdir);
CTL_dirFlags = [CTL_FAdirs.isdir];
CTL_subFolders = CTL_FAdirs(CTL_dirFlags);
for CTL_fadi=3:length(CTL_subFolders); % b/c of . and ..
    CTL_FAdirlist(CTL_fadi-2)=str2num(CTL_subFolders(CTL_fadi).name(end-4:end));
end

mTBI_jICAdir='Z:\EXPERIMENTS\mTBICoBRE\jICA\FA 2Groups\mTBI\';
mTBI_FAdirs=dir(mTBI_jICAdir);
mTBI_dirFlags = [mTBI_FAdirs.isdir];
[... 141 more lines not kept]
```

```
==s6b
%% For ANOVA or ICC
UNIQUE_SX=unique(IDENTITY.DEMO(~isnan(IDENTITY.DEMO(:,1)),1));
for sxi=1:length(UNIQUE_SX)
    thisguy=UNIQUE_SX(sxi);
    
    FIRST=[]; SECOND=[]; THIRD=[];
    
    FIRST=find(logical( double(IDENTITY.DEMO(:,1)==thisguy) .* double(IDENTITY.DEMO(:,2)==1) ));
    SECOND=find(logical( double(IDENTITY.DEMO(:,1)==thisguy) .* double(IDENTITY.DEMO(:,2)==2) ));
    THIRD=find(logical( double(IDENTITY.DEMO(:,1)==thisguy) .* double(IDENTITY.DEMO(:,2)==3) ));
     
    % for standard models
    if ~isempty(FIRST)  % B/C of bad EEG
        EEG_FORANOVA(sxi,1)=IDENTITY.DEMO(FIRST,1);                                          EEG_FORANOVA_HDR{1}='subno';
        EEG_FORANOVA(sxi,2)=IDENTITY.DEMO(FIRST,find(strcmp('session',IDENTITY_DEMO_HDR)));  EEG_FORANOVA_HDR{2}='session';
        EEG_FORANOVA(sxi,3)=IDENTITY.DEMO(FIRST,find(strcmp('group',IDENTITY_DEMO_HDR)));    EEG_FORANOVA_HDR{3}='group';
        
        t1=300; t2=600;  Space_ROI=FCz; 
        timewin=find(tx2disp==t1):find(tx2disp==t2);  % At 4.5 Hz for now
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id: " cavanagh-2019-joint.yaml; python3 -c "
import json;n=json.load(open('reproduce_cavanagh_2019.ipynb'));t=''.join(n['cells'][0]['source']);print(t.count('| tested |'),t.count('| blocked'))
s=' '.join(''.join(c['source']) for c in n['cells']);print([(k,k in s) for k in ('MEGA_FA_SYNCH_corr','AF8','BAD','zscore','13.42','QUALITY')]); print(181/182**.5)"
grep -n "BAD" $TMPDIR/s/STEP1*.m | head -4; grep -rn "LOM\|Mechanism" $TMPDIR/s/s3_*.m | head
```

```
33
25 8
[('MEGA_FA_SYNCH_corr', False), ('AF8', False), ('BAD', False), ('zscore', False), ('13.42', False), ('QUALITY', True)]
13.41661263156593
33:nansum(IDENTITY.TBI(Acute_Sx,7)) % LOM y/n
```

**Agent**

**Verifier report, round 1: Cavanagh et al. 2019, ds005114 1.0.0**

The claims file has 33 claims; the notebook treats 25 as tested and 8 as blocked. I ran the helper functions on synthetic inputs. From the archive I used the file list, the text of the `.m` scripts and READMEs, and the headers of three `.mat` files. I did not download the dataset or re-run the notebook.

The criteria don't say how to combine seeds. Where seeds or O1 readings (blink components) disagree, I used the outcome that holds in most of the 10 runs (2 readings × 5 seeds).

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| table1-sample-and-attrition | reproduced | All six counts are exact, and so are the numbers of women (cell 17). |
| table1-groups-differ-premorbid-iq | reproduced | Means 105.38 and 94.51, p = 0.0007 (cell 19). |
| table1-neuropsychology | reproduced | All means match. The five scores are lower in mTBI (p from 0.0001 to 0.029), and age has p = 0.79 (cell 21). |
| table2-injury-characteristics | reproduced | All seven values are in tolerance (cell 23). Loss of memory is 29 against 27. Motor vehicle is 48.1% and depends on a text match (B12). |
| fig1-more-symptoms-in-mtbi | reproduced | Group F is 10.15, 13.06 and 15.21, identical to Table 3, with mTBI higher on all three (cell 25). |
| table3-only-nsi-converges | reproduced | Interaction p is 0.009 for NSI, 0.63 for FrSBe and 0.78 for BDI. The NSI gap falls from 19.0 to 11.6. With session continuous, NSI has p = 0.059 (cell 27). |
| rivermead-no-change | reproduced | ANOVA p = 0.885. The slope variant gives the paper's t = 0.41, p = 0.69 (cell 29). |
| table3-questionnaire-reliability | reproduced | All seven values are in tolerance under both readings (cell 31). |
| nsi-dimensions-correlated | reproduced | All four readings fall within 0.702 to 0.924 (cell 33). |
| fig3b-slower-rt-in-mtbi | not_reproduced | mTBI is slower (655 against 596 ms), but p = 0.097, and 0.08 to 0.11 in the variants (cell 37). |
| fig3a-accuracy-not-different | not_reproduced | Accuracy differs: F = 6.87, p = 0.011 (cell 39). This and the previous row fit Table 3 with its RT and accuracy rows exchanged (cell 44). |
| table3-no-control-specific-deficit | reproduced, fragile | The main p values are 0.89, 0.20, 0.069 and 0.13. The accuracy group effect becomes p = 0.033 with the task program's bX codes and 0.043 with recordings of 100 cues or more (cell 41). |
| table3-task-reliability-range | not_reproduced | 3 of 8 values are in tolerance under (a) and 4 under (b); five are needed. With the rows exchanged it is 6 of 8 (cell 43). |
| fig4ac-theta-power-cue-effect | reproduced | The cluster holds in 18 of 20 runs, and the peak lies in 4 to 8 Hz in all 20. Seed +4000 fails at forming p < .05 (p = 0.064 and 0.066) (cell 50). |
| fig4eg-theta-synchrony-cue-effect | not_reproduced | No significant cluster covers the window in any run. The window mean is about -0.005 (p = 0.42 to 0.48), and the peak is never in 4 to 8 Hz (cell 52). |
| fig4d-theta-power-no-group-effect | reproduced | The smallest p over readings and seeds is 0.114 (cell 56). |
| fig4h-bilateral-synchrony-no-group-effect | reproduced | The smallest p is 0.055 (cell 58). |
| table3-left-synchrony-group-by-session | not_reproduced | Interaction p is 0.19 or more and group p is 0.22 or more in every run (cell 60). |
| table3-right-synchrony-no-group-effect | reproduced | The smallest p is 0.089 (cell 62). |
| table3-eeg-reliability | partially_reproduced, weak | All ISPC values are below 0.5. They are below the same group's power value in 6 of 10 runs. Power is far off: 0.10 in mTBI against 0.85 (cell 64). |
| fig5-synchrony-predicts-recovery | not_reproduced | mTBI r runs from -0.20 to +0.10, with p of 0.28 or more (cell 66). |
| suppfig7-recovery-by-hemisphere | not_reproduced | Both correlations are negative, with left stronger, in 2 of 10 runs (cell 68). Those two include the claim's seed under (b), so that run alone would say reproduced. |
| suppfig6-f5-misses-peak-session3 | reproduced | F5 is the peak in 0 of 20 cases (cell 70). The test is weak (B10). |
| suppfig11-no-posterior-difference | reproduced, low confidence | FCz-C5/C6 is null in all 10 runs. CPz-P5/P6 fails at the claim's seed (p = 0.006 to 0.040) but not at the other four. I relied on the sites in the authors' revision script, CP3/CP4, which are null in 9 of 10 (cell 72). On a literal reading at the claim's seed, this is blocked (methods_underspecified). |
| suppfig8-no-subject-specific-abnormalities | reproduced, last step only | p = 0.875, 0.590, 0.073 and 0.438, from the authors' deposited cluster counts (cell 74). |
| suppfig8-no-fa-group-difference | blocked: data_missing | There are no FA maps. The region half agrees: 2 of 48 regions, binomial p = 0.70 (cell 76). |
| fig6ab-one-component-separates-groups | blocked: data_missing | No participant FA, loadings or component time courses are deposited. |
| fig6b-left-synchrony-lower-in-mtbi | blocked: data_missing | The IC #4 time course and right-side ISPC are absent. Unweighted deposited left ISPC is lower in mTBI (p = 0.040, cell 48). |
| topf-does-not-explain-synchrony | blocked: data_missing | One testable part contradicts the paper (B4). |
| fig6c-fa-correlates-with-left-synchrony | blocked: data_missing | Needs each participant's FA. |
| fig6c-weaker-correlation-in-mtbi | blocked: data_missing | Same. |
| fig6d-fewer-voxels-in-mtbi | blocked: data_missing | The deposited maps meet the criterion under O6 (b) only (B3). |
| fig6e-lower-fa-in-mtbi | blocked: data_missing | Needs each participant's FA. |

**Archive check for the blocked claims**
- The snapshot has 1865 files. No image is in a participant folder, and the README says the MRI "will be uploaded later".
- The notebook never mentions `code/MEGA_FA_SYNCH_corr.mat` (12.6 MB). Its header shows one cell per group; the first cell's size fits two whole-brain maps. These look like group-level maps, not participant FA, so the blocks stand.

## B. Problems

1. **[affects a conclusion] The EEG pipeline matches the authors' output poorly (cell 48).**
   - Session 1 left ISPC correlates at only r = 0.36 to 0.45 with the deposited values. The median time-course r is 0.25 to 0.29, against 0.62 between two of the notebook's own random draws.
   - The random choice of A trials therefore does not explain the gap.
   - The deposited values show a group difference (p = 0.040) and r = -0.29 with recovery in mTBI.
   - The failures of the left-synchrony, fig4eg, fig5 and suppfig7 claims may partly reflect preprocessing, and should be worded that way.

2. **[affects a conclusion] Reading (b) is adopted where the O1 readings disagree (cell 45).**
   - This decides suppfig7 and table3-eeg-reliability at the claim's seed.
   - The reason given is true: `APPLE_DPX.m` removes the template components for its check figure. But the outcomes also flip between seeds, so one reading at one seed should not settle them.

3. **[affects a conclusion] Deposited derived results are treated inconsistently (cells 74 and 76).**
   - The cluster claim is "tested" from the authors' counts, while fig6d is "blocked" although the deposited IC #4 maps give its voxel counts.
   - Those counts fall with threshold, mTBI is below controls from |z| of 3 up, and the ratio goes from 1.02 to 0.85.
   - There is a defensible difference: the cluster file has participant-level values, while fig6d only re-reads a group result. The notebook should say so, and should say that the cluster claim was checked only at its last step.
   - Both maps peak at 13.42. That is the largest z possible along a dimension of 182 voxels, (n-1)/√n, so these are the column-wise z-scores of O6 (b). High-threshold counts partly reflect mask geometry, which the notebook does not mention.

4. **[affects a conclusion] TOPF and FrSBe change (cells 76 and 77).**
   - In the mTBI patients of the joint ICA, r = -0.49, p = 0.009, n = 27. Among all mTBI patients, p = 0.33.
   - The criterion says not reproduced when any test has p < 0.05, so the choice of sample could decide the claim without any FA data.
   - The paper's sentence sits in the joint ICA section, which favors the 61-participant sample. This needs more weight than "decides no outcome".

5. **[affects a conclusion] Extreme power values remain in the data (cells 50 and 64).**
   - Participant 3026 has -26.4 dB at session 2, and three recordings exceed 10 dB.
   - Without 3026, mTBI power reliability rises from about 0.10 to 0.42 to 0.46, still far from 0.85.
   - The group models for power (fig4d) were not rerun without these recordings. Extra noise makes a null result easier to obtain.

6. **[affects a conclusion] Recordings the authors marked "BAD" cannot be excluded.**
   - `STEP2_DPX_PostProc.m` skips sessions marked BAD in `QUALITY_CHECK.xlsx`, which is not deposited.
   - The notebook says the file is missing, but only as the blink list, not as an exclusion list.
   - Session 1 has 68 participants, as in the paper. Sessions 2 and 3 cannot be confirmed.

7. **[affects a conclusion] The code slip on bX probes (cells 11, 12 and 41).**
   - Code 62 is scored as bX and 63 as bY, the reverse of the task program. I confirmed the slip in STEP2 and `BEH_DPX.m`.
   - Using the scripts' codes as the main analysis follows the claims file. But the "no control-specific deficit" result depends on the slip, and the conclusion should say so.

8. **[does not affect a conclusion] Trigger timing (cell 47).** The check did not establish the clock for 23 of 181 recordings, including all sessions of 3010, 3031 and 3032. No analysis without them is shown.

9. **[does not affect a conclusion] `s6b_DPX_Synch4Stats.m` stacks F5 with AF8, not F6, in its mixed-model file.** Neither the notebook nor the claims file mentions this. The paper's text says F6, so the notebook's choice is right. It may bear on Table 3's bilateral and right rows.

10. **[does not affect a conclusion] suppfig6 is close to unfalsifiable as specified (cell 70).** The peak is usually FC1, next to the seed FCz. F5 also misses the peak in sessions 1 and 2, so nothing is specific to session 3.

11. **[does not affect a conclusion] Cell 4 says the probe shares are those of the Methods.** They are bX 10.3% and bY 8.3%, against 12.5% and 5%. The slip in B7 explains this, but the sentence is wrong.

12. **[does not affect a conclusion] The motor vehicle category is the author's own text match (cell 23).** Two of the three groupings shown are in tolerance (48.1% and 55.8%); car accidents alone (38.5%) are not.

13. **[does not affect a conclusion] The claims file's header is out of date.** It says `BEH_DPX` and `Run_Thresh_2D` are not available, but the snapshot has both. I found no place where the claims file misreads the paper.

**Helper checks that passed**
- `mixed`: 4% false positives for both terms on 120 null datasets.
- `reliability`: alpha matches the textbook formula.
- `trials` and `behavior`: correct on a hand-made event list.
- `kernels`: peaks at the right frequency.
- `interpolation` and `_laplacian`: recover known spherical functions.
- `bad_epochs`: in noisy data, misses a single-channel artifact of 5 to 20 times the noise. The rule is the authors' own, but it could let outliers like those in B5 through.

There is no training and test split, so leakage does not arise. No claim involves a selection with a stated chance level.

## C. What I could not check

- **Cause of the mismatch in B1.** Needed: agreement with the deposited ISPC by processing step, for example without ICA removal, or with epochs convolved end to end as in STEP2.
- **Effect of outliers on fig4d.** Needed: the group models without the recordings beyond 10 dB.
- **Effect of uncertain trigger timing.** Needed: the synchrony results without the 23 recordings.
- **Channel order of `BV_Chanlocs_60.mat`.** The code assumes it equals `ORDER[KEEP]`. The scripts' indices for FCz, F5, F6, CP3 and CP4 agree with that; printing the labels would settle it.
- **That the deposited synchrony is F5.** `s8` saves the first site of `Space_ROI`, which is set outside the script. Quoting the line that sets it would settle this.
- **ICA shortcut.** The claimed agreement of 0.995 or more with a fuller fit is "not shown here"; the three comparisons should be printed.
- **The supplement.** The posterior sites, the participant flow and the TOPF plots were not available.

## End of run

29 turns, 6 minutes, $2.38 at API prices, result: success.
