# miltiadous-2021 · verifier-1 · run 51962874099

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; python3 -c "
import json,glob
for f in glob.glob('**/*.ipynb',recursive=True):
  nb=json.load(open(f)); print(f,len(nb['cells']), sum(len(json.dumps(c)) for c in nb['cells']))"
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:40 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:40 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 26 16:21 ./.env
-rw-r--r-- 1 runner runner       0 Dec 26 16:21 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 26 16:21 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 26 16:21 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 26 16:21 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 26 16:21 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 26 16:21 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 26 16:21 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:40 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:40 ./.github
-rw-r--r-- 1 runner runner       0 Dec 26 16:21 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:40 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:40 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 26 16:21 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:40 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:40 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:40 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 26 16:21 ./.yarnrc
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat miltiadous-2021.yaml
```

```
# Claims for Miltiadous et al. (2021), "Alzheimer's Disease and Frontotemporal Dementia: A Robust
# Classification Method of EEG Signals and a Comparison of Validation Methods", Diagnostics 11(8),
# 1437, doi:10.3390/diagnostics11081437, on OpenNeuro ds004504.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the open access full text served by Europe PMC (PMC8391578, JATS flattened to text):
# main text, Methods, Tables 1 to 5 and legends. The paper names no supplement. The flattened text
# drops Equations 1 to 4 and the two figures, so these were read from the same article's XML at
# Europe PMC and its images at PubMed Central. Equation 1 is accuracy = (TP + TN) / all, Equation 2
# sensitivity = TP / (TP + FN), Equation 3 specificity = TN / (TN + FP), and Equation 4 the standard
# deviation (SD) with divisor N, not N - 1. Figure 1 is the OpenViBE processing diagram, Figure 2
# the TP, TN, FP, FN table.
# Code: none linked. The Data Availability Statement says "Not applicable". Neither the OpenViBE
# scenario, the Python scripts nor the Weka files are public according to the paper.
#
# Data the paper used (Section 2.1, Table 1; values in brackets are SD).
# - 28 participants from the 2nd Department of Neurology, AHEPA General University Hospital of
#   Thessaloniki, one resting-state EEG each, seated, relaxed, eyes closed.
#     AD   10 (6 male, 4 female), age 70.5 (7.1), MMSE 19.7 (2.76), CDR 1 (0.54), 24 (9.88) months
[... 422 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

**Agent calls Bash**

```bash
cat ahepa.py wekafit.py
```

```
"""Loading and features for OpenNeuro ds004504, for the claims of Miltiadous et al. (2021).

M1 to M7 are the method items in the header of claims/miltiadous-2021.yaml, which cites the paper for each.

- MONTAGE (M1): the double banana of Section 2.1, computed from the referential recordings the dataset holds (a
  difference of two channels does not depend on their common reference). Section 2.2 counts 17 channels
  and does not list them. Readings: m1, the 16 lateral derivations and Fz-Cz; m2, the 16 and Cz-Pz.
- FS_OUT, BAND (M3): 500 to 250 Hz, then a Butterworth band-pass of 0.5 to 48 Hz (Section 2.2, paragraph 1).
  ORDER = 4 and zero phase are standard choices; the paper gives neither.
- EPOCHS (M4): 5 s with 2.5 s overlap; 2 s with 1 s and 10 s with 5 s were also tried (Section 2.2, paragraph 2).
- BANDS and features (M5): mean, variance, interquartile range and five band energies (Section 2.2, paragraph 2).
  How energy is computed is open. e1, mean FFT amplitude in the band; e2, mean FFT power in the band; e3, sum
  of squares after a band-pass filter of the band (same order, zero phase).
- Artifacts (M2): the raw recordings carry no marks, so nothing is removed (a2). The dataset's own cleaned
  recordings (derivatives/) are a variant.
"""
import concurrent.futures
import hashlib
import io
import itertools
[... 513 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/s.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
a=int(sys.argv[2]);b=int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
  print(f'=== {i} {c["cell_type"]}');print(''.join(c['source']))
  for o in c.get('outputs',[]):
    t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
    print('--- out');print(''.join(t)[:9000])
E
python3 $TMPDIR/s.py reproduce_miltiadous_2021.ipynb 0 20
```

```
=== 0 markdown
# Reproducing Miltiadous et al. (2021) from OpenNeuro ds004504

**Paper.** Miltiadous A, et al. (2021). Alzheimer's Disease and Frontotemporal Dementia: A Robust Classification Method of EEG Signals and a Comparison of Validation Methods. *Diagnostics* 11(8), 1437. [doi:10.3390/diagnostics11081437](https://doi.org/10.3390/diagnostics11081437). The claims file was written from the open access full text (PMC8391578).

**Dataset.** [ds004504](https://openneuro.org/datasets/ds004504/versions/1.0.9), snapshot 1.0.9, [doi:10.18112/openneuro.ds004504.v1.0.9](https://doi.org/10.18112/openneuro.ds004504.v1.0.9). The paper cites no dataset, so the most recent published snapshot is pinned. Its change log lists text and citation edits since 1.0.0 and one "Bug fix" (1.0.7) that it does not describe.

**What the dataset holds.** One eyes-closed resting EEG from each of 88 people (36 AD, 23 FTD, 29 controls) recorded at the hospital the paper names, with the same device. The paper used 28 people (10 AD, 10 FTD, 8 controls). They cannot be told apart here, and the FTD and control groups described in the paper do not match what is deposited (`table1-cohort`). The paper asks for a test of its method on "a larger, public dataset" (Section 4). This is such a test: every accuracy below is from all 88 people, and a difference from the paper can come from the people as well as from the method.

**Files read.** `participants.tsv` (id db9f8bf2720030e6b65753c0564cacc1360a7aad), `README` (e488148395c2497894f00a5bb26954ba9e961c52), the `*_eeg.json` sidecars, and the 88 raw `*_eeg.set` files (and, in the second notebook, the 88 cleaned ones under `derivatives/`). The id of each `.set` file holds its SHA-256, which is compared with the bytes read.

**Software.** Weka 3.8.5, the version the paper names, from Maven Central, pinned by checksum (`wekafit.py`).

**Three notebooks.** This one tests all claims but one with the first reading of each detail the paper leaves open. `readings
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/s.py reproduce_miltiadous_2021.ipynb 20 44
```

**Agent calls Bash**

```bash
python3 $TMPDIR/s.py readings_miltiadous_2021.ipynb 0 20;python3 $TMPDIR/s.py epoch_length_miltiadous_2021.ipynb 0 20
```

```
=== 20 markdown
## Random forests, FTD against controls

`lopo-ftdcn-random-forests`

> The best classification algorithm for FTD/CN classification was random forests with 86.3% accuracy and 7.1 SD

Section 4, paragraph 5; Table 3.
=== 21 code
headline("FTD/CN", "RF", 86.3, 7.1)
--- out
random forests, FTD/CN: mean accuracy 77.7% (SD 21.6, standard error 4.6) over 23 iterations; range 8.7 to 99.7
paper 86.3% (tolerance 7.1): 79.2 to 93.4; within: False
always answering the larger class: 55.4%
p3, first 23 pairs: 77.7% (SD 21.6)

Epochs of each held-out participant given the right class, %:
     count  mean   std  min   25%   50%   75%    max
CN    23.0  92.0  18.9  9.6  92.7  98.0  99.7  100.0
FTD   23.0  61.6  36.5  0.8  27.7  68.9  97.4   99.6
[... 366 more lines not kept]
```

```
=== 0 markdown
# Miltiadous et al. (2021): readings the paper leaves open, and seeds

A companion to `reproduce_miltiadous_2021.ipynb`, on the same data: OpenNeuro ds004504, snapshot 1.0.9 (doi:10.18112/openneuro.ds004504.v1.0.9). That notebook gives the paper, the choice of version and the outcomes. This one changes one detail of the main analysis at a time, as the header of the claims file asks, and repeats runs under other seeds.

| Open detail (claims file) | Main | Other readings here |
|---|---|---|
| M1, the 17th derivation | m1, Fz-Cz | m2, Cz-Pz |
| M5, energy of a band | e1, mean FFT amplitude | e2, mean FFT power; e3, sum of squares after a band-pass filter |
| M6, "maxFolds" = 8 | w1, forest depth 8 | w2, forest backfitting folds 8; w3, J48 pruning folds 8 |
| M7, pairs of held-out participants | p2 | p1, every pair, on a cohort of the paper's size; p3 is in the main notebook |

The ANN is left out of the readings and seeds, for time. No outcome is decided by it alone.
=== 1 code
import os
os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"
import time
import warnings
import zlib

[... 560 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('paper/10.3390-diagnostics11081437.txt').read()
i=s.find('\n## 2'); print(s[i:i+14000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('paper/10.3390-diagnostics11081437.txt').read()
i=s.find('\n## 2')+14000; print(s[i:i+12500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "import numpy,scipy,pandas" ; python3 - <<'E'
import urllib.request,json
q='{ snapshot(datasetId:"ds004504",tag:"1.0.9"){ files(recursive:true){filename size urls} } dataset(id:"ds004504"){ snapshots{tag created} } }'
r=json.load(urllib.request.urlopen(urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json","User-Agent":"generic-client"}),timeout=120))
F=r['data']['snapshot']['files']
print(len(F),r['data']['dataset']['snapshots'])
for f in F:
  n=f['filename']
  if '/' not in n or 'sub-001' in n: print(n,f['size'])
for n in('participants.tsv','README','CHANGES'):
  for f in F:
    if f['filename']==n:
      t=urllib.request.urlopen(f['urls'][0]).read().decode(); print('##',n); print(t[:6500])
E
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,pandas
ModuleNotFoundError: No module named 'numpy'
359 [{'tag': '1.0.0', 'created': '2023-02-17T08:50:15.000Z'}, {'tag': '1.0.1', 'created': '2023-02-17T09:17:19.000Z'}, {'tag': '1.0.2', 'created': '2023-03-02T11:41:02.000Z'}, {'tag': '1.0.3', 'created': '2023-04-24T13:04:53.000Z'}, {'tag': '1.0.4', 'created': '2023-04-27T09:57:20.000Z'}, {'tag': '1.0.5', 'created': '2023-05-29T08:26:28.000Z'}, {'tag': '1.0.6', 'created': '2023-07-13T08:04:48.000Z'}, {'tag': '1.0.7', 'created': '2024-02-27T09:50:57.000Z'}, {'tag': '1.0.8', 'created': '2024-10-30T09:15:12.000Z'}, {'tag': '1.0.9', 'created': '2026-05-20T06:34:51.000Z'}]
CHANGES 500
README 4168
dataset_description.json 2852
.gitattributes 385
participants.json 613
participants.tsv 1706
sub-001/eeg/sub-001_task-eyesclosed_channels.tsv 284
sub-001/eeg/sub-001_task-eyesclosed_eeg.json 868
sub-001/eeg/sub-001_task-eyesclosed_eeg.set 24022128
derivatives/sub-001/eeg/sub-001_task-eyesclosed_eeg.set 24357408
## participants.tsv
participant_id	Gender	Age	Group	MMSE
sub-001	F	57	A	16
sub-002	F	78	A	22
sub-003	M	70	A	14
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && v/bin/pip -q install numpy scipy pandas numba jpype1 jdk4py scikit-learn 2>&1 | tail -3; v/bin/python -c "import numpy,scipy,pandas,numba,jpype,jdk4py;print('ok')"
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/a.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, itertools, ahepa
fs=250; t=np.arange(fs*60)/fs
x=np.stack([10*np.sin(2*np.pi*10*t),4*np.sin(2*np.pi*6*t)+3])
F=ahepa.features(x,5,2.5); print('epochs',F.shape,'expected',int((60-5)/2.5)+1)
for d in range(2): print(dict(zip(ahepa.FEATURES,F[10,d].round(3))))
y=ahepa.preprocess(np.stack([10*np.sin(2*np.pi*10*np.arange(500*60)/500)+50*np.sin(2*np.pi*80*np.arange(500*60)/500)]),500); print('preproc sd (7.07 expected)',y[:,2000:-2000].std())
print(ahepa.matrix(np.zeros((3,18,18))).shape)
f=ahepa.snapshot(); p=ahepa.participants(f)
print([ahepa.subsets_matching_table1(p,g) for g in('FTD','CN')])
g=p[p.Group=='FTD']; M=g[g.Gender=='M'][['Age','MMSE']].to_numpy(float);W=g[g.Gender=='F'][['Age','MMSE']].to_numpy(float)
n=0;best=[]
wi=[W[list(c)] for c in itertools.combinations(range(len(W)),4)]; wi=np.array(wi)
for c in itertools.combinations(range(len(M)),6):
  a=np.concatenate([np.broadcast_to(M[list(c)],(len(wi),6,2)),wi],1); m=a.mean(1)
  ok=np.zeros(len(a),bool)
  for dd in(0,1):
    s=a.std(1,ddof=dd); ok|=(abs(m[:,0]-67.5)<=.0501)&(abs(s[:,0]-4.5)<=.0501)&(abs(m[:,1]-21.5)<=.0501)&(abs(s[:,1]-1.83)<=.00501)
  n+=ok.sum()
print('independent FTD matches',n)
E
cat > $TMPDIR/b.py <<'E'
import sys,time; sys.path.insert(0,'
import numpy as np, jpype, wekafit as wf
wf.start(); r=np.random.default_rng(0)
for tail in(0,1):
  bl=[]
  for i in range(6):
    b=r.normal(size=(60,136))+(i%2)*.25+r.normal(size=136)*.4
    if tail: b=np.exp(1.5*b)
    bl.append(b)
  T=wf.Table(bl,['A','B']*3,['A','B']); tr,te=[0,1,2,3],[4,5]
  X,y=T.arrays(tr);Z,yz=T.arrays(te); t0=time.time()
  m=jpype.JClass("weka.classifiers.functions.MultilayerPerceptron")(); m.setOptions(jpype.JArray(jpype.JString)(["-S","11"])); m.buildClassifier(T.join(tr))
  tt=T.join(te); w=np.array([m.distributionForInstance(tt.instance(k))[1] for k in range(len(Z))]); print('tail',tail,'weka s',round(time.time()-t0,1))
  for k in(np.float64,np.float32):
    q=wf.mlp_fit(X,y,11,500,k)(Z); print(k.__name__,'max diff',abs(q-w).max(),'label agreement',((q>.5)==(w>.5)).mean(),'acc',((q>.5)==yz).mean(),((w>.5)==yz).mean())
  for s in(1,99): print('J48 seed',s,wf._confusion('J48',T.join(tr),tt,s).tolist())
  for k,nm in((1,'kNN'),(5,'kNN k=5')): print(nm,wf._confusion(nm,T.join(tr),tt,0).tolist(),wf._count(yz,wf.knn_guess(X,y,Z,k)).tolist())
E
cd $TMPDIR; (timeout 170 v/bin/python a.py >a.log 2>&1)& (timeout 170 v/bin/python b.py >b.log 2>&1)& wait; cat a.log; grep -v WARN b.log
```

**Agent calls Bash**

```bash
cd  ls docs 2>&1; python3 - <<'E'
# p1 bound for RF FTD/CN from cell 21; 6 untested controls assumed perfect
fs,cn=61.6,92.0
print('CN mean if other six perfect',(23*cn+600)/29)
w=9727/29/(9727/29+6667/23)
for c in(cn,(23*cn+600)/29): print(round(w*c+(1-w)*fs,1))
# ANN needed to flip epoch-length (b),(c): 15 pairs mean deficit
print('ANN needed mean pts per problem b,c:',(65.54-64.95)*15/3,(83.07-82.55)*15/3)
E
```

```
epochs (23, 2, 18) expected 23
{'mean': np.float64(-0.0), 'variance': np.float64(50.0), 'iqr': np.float64(13.691), 'e1_delta': np.float64(0.0), 'e1_theta': np.float64(0.0), 'e1_alpha': np.float64(312.5), 'e1_beta': np.float64(0.0), 'e1_gamma': np.float64(0.0), 'e2_delta': np.float64(0.0), 'e2_theta': np.float64(0.0), 'e2_alpha': np.float64(1953125.0), 'e2_beta': np.float64(0.0), 'e2_gamma': np.float64(0.0), 'e3_delta': np.float64(0.004), 'e3_theta': np.float64(12.029), 'e3_alpha': np.float64(62499.999), 'e3_beta': np.float64(65.517), 'e3_gamma': np.float64(0.0)}
{'mean': np.float64(3.0), 'variance': np.float64(8.0), 'iqr': np.float64(5.621), 'e1_delta': np.float64(0.0), 'e1_theta': np.float64(125.0), 'e1_alpha': np.float64(0.0), 'e1_beta': np.float64(0.0), 'e1_gamma': np.float64(0.0), 'e2_delta': np.float64(0.0), 'e2_theta': np.float64(312500.0), 'e2_alpha': np.float64(0.0), 'e2_beta': np.float64(0.0), 'e2_gamma': np.float64(0.0), 'e3_delta': np.float64(4.228), 'e3_theta': np.float64(9999.989), 'e3_alpha': np.float64(0.004), 'e3_beta': np.float64(0.0), 'e3_gamma': np.float64(0.0)}
preproc sd (7.07 expected) 7.078032799021577
(3, 136)
[{'group': 'FTD', 'candidates': 23, 'subsets': 378378, 'age mean and SD match': 31, 'age and MMSE match': 0}, {'group': 'CN', 'candidates': 29, 'subsets': 1009800, 'age mean and SD match': 358, 'age and MMSE match': 358}]
independent FTD matches 0
tail 0 weka s 15.2
float64 max diff 3.885780586188048e-16 label agreement 1.0 acc 0.8416666666666667 0.8416666666666667
float32 max diff 7.050463104185667e-05 label agreement 1.0 acc 0.8416666666666667 0.8416666666666667
J48 seed 1 [[33.0, 27.0], [24.0, 36.0]]
J48 seed 99 [[33.0, 27.0], [24.0, 36.0]]
kNN [[48.0, 12.0], [20.0, 40.0]] [[48, 12], [20, 40]]
kNN k=5 [[55.0, 5.0], [20.0, 40.0]] [[55, 5], [20, 40]]
tail 1 weka s 14.9
float64 max diff 0.44432840192635714 label agreement 0.975 acc 0.525 0.55
float32 max diff 0.7678648971029716 label agreement 0.9583333333333334 acc 0.525 0.55
J48 seed 
[... 4 more lines not kept]
```

```
ls: cannot access 'docs': No such file or directory
CN mean if other six perfect 93.65517241379311
77.9
78.8
ANN needed mean pts per problem b,c: 2.950000000000017 2.59999999999998
```

**Agent**

## A. Outcomes

`docs/protocol.md` and `docs/archives/` were not among my files, so I could not read the protocol's rule for readings that disagree. Where the readings give different outcomes I use `partially_reproduced` and say so. "Main" means the first readings (m1, a2, e1, w1) with p2 pairing. All results come from 88 people, not the paper's 28.

| Claim | Outcome | Reason |
|---|---|---|
| table1-cohort | blocked (data_missing) | The 28 people are not identified. No FTD subset matches Table 1 (0 of 378,378), and no CN recording reaches 20 min (max 17.0; paper 20 to 23). |
| epoch-length-5s | partially_reproduced | (a) 5 s is best for trees AD/CN (72.96 vs 70.42 and 71.86), but 10 s is best for forests FTD/CN (70.33 vs 69.75, and under all five seeds). In (b) and (c) 10 s has the highest mean. Provisional, see B4. |
| lopo-adcn-decision-trees | reproduced | 76.0% is inside 72.7 to 84.3. Every full-cohort reading passes (73.9 to 78.6). The SD is 16.4 against the paper's 5.8. |
| lopo-ftdcn-random-forests | not_reproduced | 77.7% is below 79.2. All readings and seeds fail (75.8 to 77.7). |
| lopo-adcn-ranking | partially_reproduced | Forests are first (79.9) and trees second (76.0), the reverse of the paper. The last two are kNN and Naive Bayes. |
| lopo-ftdcn-ranking | partially_reproduced | Forests are first (77.7), but SVM is second, trees third and Naive Bayes last. Under m2, SVM edges out forests (76.6 vs 76.2), which would be not_reproduced. |
| lopo-adftd-low-accuracy | partially_reproduced | Only (ii) holds (53.7 vs 69.5 and 69.9). Trees score 56.2, below 62, and are not first. The SVM and Naive Bayes SDs are 6.6 and 8.8, below 9.9. |
| lopo-adftd-ftd-called-ad | partially_reproduced | More than half of FTD epochs are called AD for five of six classifiers (60.4 to 98.0%). Naive Bayes gives 3.8%. |
| table4-adcn-decision-trees | partially_reproduced (readings disagree) | Main passes (77.7 / 74.2), as do m2, e3 and w3. Under e2, sensitivity is 73.2 (a) or 72.7 (b), below 74.16. Main alone would be reproduced. |
| table4-ftdcn-random-forests | partially_reproduced (readings disagree) | Main fails both values (61.6 / 92.0; specificity limit 91.3). Under m2, e2, e3, w2 and w3 specificity is 90.1 to 90.8, so one value passes. Sensitivity is about 25 points low throughout. Main alone would be not_reproduced. |
| table4-other-pairs | partially_reproduced | Three of four values pass. Trees FTD/CN sensitivity is 57.6 against 82.2. |
| kfold-mostly-above-90 | partially_reproduced | Main gives 29 of 54 (27 to 39 needed). This is fragile in both directions, see B1 and B2. |
| table2-kfold-accuracies | partially_reproduced (readings disagree) | Main: forests trail kNN by 1.05, 1.34 and 4.85 points, so the order holds in no problem, and all three Naive Bayes values fail. Under e2 and e3 (two folds, no ANN) forests are first and Naive Bayes last in all three. Main alone would be not_reproduced. |
| kfold-exceeds-lopo | partially_reproduced | 16 of 18 differences are positive, with a mean of 16.5. Naive Bayes is negative for AD/CN and AD/FTD. |
| knn-adcn-kfold-inflation | partially_reproduced (readings disagree) | Main passes both (97.7 and 67.8). Under e2 and e3, 10-fold kNN is 78.7 and 79.3, below 86.4, though still above leave-one-patient-out (about 61 on six pairs). Main alone would be reproduced. |

The paper states no chance level. The notebook's larger-class reference is about 54 to 56%, and AD/FTD accuracies are close to it.

## B. Problems

1. **[affects a conclusion] Artifacts are left in, although the paper removed them** (main cells 4, 10 and 14; readings cell 7).
   - Reading a2 is a forced departure from the paper, not something its text allows. 67 of 88 raw files exceed 1000 µV.
   - The README sentence after the one printed in cell 10 tells users to use `derivatives/` if the missing marks are an issue. The notebook does not quote it.
   - On the cleaned files, one fold gives 42 of 54 scores above 90%, which would make `kfold-mostly-above-90` reproduced. ANN AD/CN rises from 76.9 to 94.3 and SVM from 75.4 to 93.3.
   - On six pairs, Naive Bayes AD/CN leave-one-patient-out rises from 51.9 to 76.8.
   - The low Naive Bayes, SVM and ANN results therefore cannot be put down to the paper's method. The cleaned files use ASR and ICA, so they are not the paper's method either. They need full runs and a prominent caveat.

2. **[affects a conclusion] The ANN is missing from the alternative readings, and the stated reason is wrong** (readings cell 0, "No outcome is decided by it alone").
   - Under e2 and e3 the other five classifiers give 24 of 45 above 90%.
   - `kfold-mostly-above-90` then needs at least 3 of 9 ANN scores above 90 to stay partial. The ANN had 0 of 9 in the main run, so not_reproduced is likely under those readings.

3. **[affects a conclusion] Band energy (e1, e2, e3) changes 10-fold outcomes** (readings cells 4, 6 and 8).
   - It affects `knn-adcn-kfold-inflation`, `table2-kfold-accuracies`, `table4-adcn-decision-trees`, `table4-ftdcn-random-forests` and probably `kfold-mostly-above-90`.
   - The text (Section 2.2, five filters, then energy) is closest to e3, yet e1 is main. The claims file's own check raises this.
   - The 10-fold readings use only two folds.

4. **[affects a conclusion] The epoch-length test is reduced and underpowered** (epoch notebook cells 3 to 6).
   - The criterion asks for 18 classifier-problem pairs. The ANN is absent, forests are absent at 2 s, and only 6 pairs or 2 folds are used.
   - 10 s leads 5 s by 0.59 points in (b) and 0.52 in (c) over 15 pairs. An ANN advantage for 5 s of about 3 points per problem would reverse either one and could give reproduced.
   - The differences in (a) are within about 1.3 standard errors. No m2, e2, e3 or w readings were run for this claim.

5. **[affects a conclusion] Near-ties are decided by seed or reading** (main cell 39; readings cells 6 and 8).
   - Forests miss the 1-point margin for AD/CN by 0.05. Three of four other seeds pass it on two folds, which would give partially_reproduced for `table2-kfold-accuracies`.
   - The m2 swap of SVM and forests in FTD/CN is 0.4 points.

6. **[does not affect a conclusion] p2 replaces p1, the claims file's first reading** (main cell 13).
   - The departure is disclosed and justified by run time. Six controls (sub-060 to sub-065) are never tested in FTD/CN.
   - From the per-person values in cell 21, forests FTD/CN would reach only about 78.8% even if those six were perfect, still below 79.2. This is an approximation, because it ignores changes in the training sets.

7. **[does not affect a conclusion] Results at the paper's sample size are weaker** (readings cell 9).
   - Trees AD/CN average 67.5% over three cohorts of 28, and p1 on cohort 0 gives 66.2%. Both are below 72.7.
   - The reproduced headline holds for the larger sample, and this should be stated beside it.

8. **[does not affect a conclusion] The ANN is subsampled and lightly validated** (main cells 12, 14 and 35).
   - It uses every second pair and 3 of 10 folds, and was compared with Weka for 5 passes only, not 500.
   - I compared 500 passes on small synthetic data. On well-behaved features the port matches Weka. On heavy-tailed features probabilities diverge (up to 0.77 in single precision), but labels agree for 96% and accuracy is 52.5% against 55%.

9. **[does not affect a conclusion] The J48 seed row is not a robustness check** (readings cell 6). It is identical to main in every column. In my synthetic test the seed did not change J48's confusion counts either.

10. **[does not affect a conclusion] `kfold` differs slightly from Weka's own routine.** It reseeds the training shuffle per fold (`seed + k`) instead of continuing one generator. Fold membership is unaffected.

**Checks that passed**
- Synthetic sines give the expected epoch count, variance, band placement and energies in `features`, and `preprocess` removes 80 Hz.
- `knn_guess` matches Weka's IBk.
- An independent search also finds 0 FTD subsets matching Table 1.
- I found no participant leakage in `lopo`. The leakage in 10-fold is the paper's design.
- The claims file's Table 2 to 4 values and its count of 44 of 54 match the paper. I found no misquotation, only the a2 and e1 issues above.

**Blocked claim, checked in the archive.** Snapshot 1.0.9 has 36 AD, 23 FTD and 29 CN, with only sex, age, group and MMSE in `participants.tsv`. The README does not mention the 28-person study or mark a subset. Group sizes of at least 10, 10 and 8 exist, but that does not test the claim. No part is testable.

## C. What I could not check

- **Figure 1, and Equations 1 to 4:** they are missing from the supplied text, so e1, e2 and the filter order drawn in the figure rest on the claims file.
- **Real-data results:** I did not download recordings or re-run the notebooks, as instructed.
- **Outputs that would settle the open points:**
  - all six classifiers on the cleaned recordings, with all p2 pairs and ten folds;
  - the ANN under m2, e2 and e3 in 10-fold;
  - full ten-fold runs for e2, e3 and several seeds;
  - all p2 pairs for SVM FTD/CN under e2 and e3, and for the two other Table 4 pairs under each reading;
  - the epoch-length averages over all 18 pairs, including the ANN and forests at 2 s;
  - p1 on all 88 people for the two headline results;
  - a 500-pass comparison of the ANN port with Weka on real epochs.

## End of run

14 turns, 3 minutes, $1.12 at API prices, result: success.
