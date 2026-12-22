# sicardi-2026 · author-revise-2 · run 50943821551

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/sicardi-2026/verifier-2-report.md; ls entries/sicardi-2026 transcripts/sicardi-2026 questions
```

```
Tue Dec 22 01:32:10 UTC 2026
**Verifier report, round 2: sicardi-2026-01**

Cell numbers are 0-based indices into `reproduce_sicardi_2026.ipynb`, counting markdown cells. Counts come from the claims file and the attempt record: 34 claims, 12 tested and 22 blocked (`data_missing`).

The main problem is that the ICA outputs in the re-executed notebook do not match the text written about them. Cells 48–50 and 54–56 give different components, seed counts and dual-regression results from those in the conclusions, the Summary and the record. The record's fix for this (float64 on one BLAS thread) did not make the ICA reproducible across machines. The FC numbers all match.

### 1. Outcomes and assumptions

- **fmri-dataset-link, partially_reproduced: agree.** Cells 3, 7 and 9 show 12 mice (7 F, 5 M), each with 2 runs × 400 frames at TR 1.5 s. Table S5 in the paper does list 6 F and 6 M for fMRI, as the notes say.
- **atlas-24-nuclei, partially_reproduced: I now accept it.** The criterion asks for 24 nuclei with separate left and right labels, and cell 18 shows 20 of the 24 with both plus the extra ZI.
  - Claims-file issue, reported and not corrected: the claim takes "left and right labelled apart" to cover midline structures (ME, MnPO, SuM, VOLT). The paper cannot mean that.
- **fig8b-excluded-nuclei, partially_reproduced: agree.** Cell 21 shows 5 of the 6 excluded nuclei below 6 voxels, and 4 of the 18 retained nuclei also below 6.
- **fc-no-sex-difference, reproduced: agree, with little power.** Cell 26: smallest BH p 0.675; the floor of 264 pairs is shown, and 12 reach it.
- **fig8cd-significant-connections, reproduced: agree, under reading (b) only.** Cell 30: 59 of 153 (8c) and 120 of 2556 (8d) under (b); reading (a) gives 0 for 8d; the t-test variant gives 42 and 13.
- **fc-arh-vmh, reproduced: agree on the deposited placement.** Cell 34. The atlas-shift variant makes it not significant (cell 44), and the notes say so.
- **fc-subiculum-mpoa and fc-lha-dmh, not_reprod
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "" docs/protocol.md | sed -n '1,400p' | grep -n -i -E "step 6|Hand over|round 2|proposed|^.*## " | head -60
```

```
43:43:## Reader
45:45:### 1. Get the paper
59:59:### 2. Read the paper's code
69:69:### 3. Write the claims file
165:165:### 4. Data from outside the paper's own recordings
173:173:### 5. Check
186:186:### 6. Answer questions
190:190:not say what the paper says (author, step 1.6, and "Hand over for
199:199:## Author
205:205:(step 6).
215:215:### 1. Establish what can be tested
304:304:     (step 6; see also chance levels, under "Record the attempt").
354:354:     claims file (reader, step 6), and a later run, `author-answers`,
374:374:### 2. Check the data against its description
398:398:### 3. Write the entry
```

**Agent calls Bash**

```bash
grep -n "^##" docs/protocol.md; wc -l docs/protocol.md
```

```
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
811:### Round 3: proposed changes
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,215p docs/protocol.md; sed -n 483,676p docs/protocol.md; sed -n 795,819p docs/protocol.md
```

````
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested
### 4. Lock, check and run

```bash
[... 216 more lines not kept]
````

**Agent calls Bash**

```bash
cd entries/sicardi-2026; cat entry.yaml README.md; wc -l hypo.py; grep -n "def \|ica\|ICA\|thread\|float64\|seed" hypo.py | head -80
```

```
schema_version: 1
name: sicardi-2026
type: reproduction
title: Resting-state fMRI of the mouse hypothalamus on the HypoAtlas (Sicardi et al. 2026)
description: Tests the resting-state fMRI findings of Sicardi, Labouré-Santavicca, Prévot, Ciobanu and
  colleagues (2026) on EBRAINS dataset YWYK-MGF, which holds two runs of 12 mice normalized to the
  HypoAtlas. It places the paper's hypothalamic segmentation, merged into the DSURQE atlas, on the
  series, checks which nuclei survive at functional resolution, and tests sex differences, significant
  connections, lateralization and group ICA networks. The paper's ex vivo anatomy, diffusion,
  tractography and MRS data are not public.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_sicardi_2026.ipynb
  title: Reproducing Sicardi et al. (2026) from EBRAINS:YWYK-MGF
  runtime_minutes: 43
helpers:
- hypo.py
related:
- id: ebrains:YWYK-MGF/v1
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/sicardi-2026/reproduce_sicardi_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if 42<=i<=61:
        print(f"===== {i} {c['cell_type']} {c.get('metadata',{}).get('tags')}")
        print(''.join(c['source']))
EOF
```

```
===== 42 markdown None
**Result: reproduced.** No intercept and no sex effect of fLi is significant after BH correction over
the 15 nuclei, under either overall mean or any edge-cut and censoring reading (smallest corrected p
0.323 for the intercepts and 0.155 for sex). Uncorrected, the PMv intercept is below 0.05 under reading
(a) of the main pipeline. The one-sample Wilcoxon variant finds none (smallest corrected p 0.183). With
the atlas moved by -1 voxel on z, none either (smallest corrected p 0.771 for the intercepts, 0.379 for
sex; the PMv and PMd have no voxel there). The test has little power: the index divides by a mean z
near zero, whose smallest absolute value is 0.0001 (MPN), so fLi reaches 198, and 11 of the 180
mouse-nucleus values exceed 5 in absolute value against a median of 0.60. A few such values inflate the
variance of each OLS fit, so the absence of an effect says little.
===== 43 markdown None
## Variant: the atlas one voxel lower on z

The CSF contrast of the alignment check (fmri-dataset-link) is largest with the atlas moved by -1
functional voxel (0.173 mm) along z, not at the deposited placement. The deposited placement stays the
main analysis, as the dataset is described as normalized to the HypoAtlas; this variant repeats the
voxel counts of fig8b-excluded-nuclei and the main-reading FC tests (fc-no-sex-difference,
fig8cd-significant-connections, fc-arh-vmh, fc-subiculum-mpoa, fc-lha-dmh, fli-no-lateralization) with
every label, the CSF mask included, moved so. Same ROIs, cleaning and tests; 20 edge volumes, censored.
===== 44 code ['variant-zshift']
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la executed/sicardi-2026/ 2>&1; python - <<'EOF'
import json,glob
f=glob.glob('executed/sicardi-2026/*.ipynb')
print(f)
nb=json.load(open(f[0]))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code' and i>=44:
        print(f"===== {i}")
        for o in c.get('outputs',[]):
            print(''.join(o.get('text','')) if 'text' in o else o.get('data',{}).get('text/plain',''))
EOF
```

```
total 336
drwxr-xr-x 3 runner runner   4096 Dec 22 01:07 .
drwxr-xr-x 3 runner runner   4096 Dec 22 01:32 ..
-rw-r--r-- 1 runner runner    319 Dec 22 01:07 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 22 00:21 .venv
-rw-r--r-- 1 runner runner 323304 Dec 22 01:07 reproduce_sicardi_2026.ipynb
-rw-r--r-- 1 runner runner    173 Dec 22 01:07 result.json
['executed/sicardi-2026/reproduce_sicardi_2026.ipynb']
===== 44
           AHA  ARH  AVPV  DMH  LA  LHA  LPO  MBs  ME  MnPO  MPN  MPOA  PeVN  PH  PMd  PMv  PVH  SCN  SO  SuM  VLPO  VMH  VMPO  VOLT
deposited   46   18     1   33  11  175   86   60   6     4   22    62     5  26    3    5   16    3   5   34     4   66     4     6
shifted     46    6     1   33  10  166   81   46   0     4   22    48     5  26    0    0   16    1   3   34     1   52     0     4

shifted: of the paper's six excluded, below 6: 6 of 6 ([] at 6 or more); of the 18 retained, at 6 or more: 13 of 18; retained below 6: ['SO', 'PMv', 'PMd', 'VOLT', 'MnPO']

ROIs with no voxel after the move: ['PMv_L', 'PMv_R', 'PMv', 'PMd_L', 'PMd_R', 'PMd']

hypothalamic ROI voxels, deposited -> shifted: {'MPOA': '62->48', 'LPO': '86->81', 'MPN': '22->22', 'PVH': '16->16', 'SO': '5->3', 'AHA': '46->46', 'LA': '11->10', 'LHA': '175->166', 'VMH': '66->52', 'ARH': '18->6', 'DMH': '33->33', 'PH': '26->26', 'PMv': '5->0', 'PMd': '3->0', 'MBs': '60->46', 'VOLT': '6->4', 'MnPO': '4->4', 'SuM': '34->34'}

fc-no-sex-difference, shifted: smallest BH p over 5214 pairs 0.714; significant at 0.05: 0
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; wc -l attempts/sicardi-2026-01.yaml questions/sicardi-2026.yaml; grep -n "^[a-z_]*:\|^- claim\|^  - claim\|  claim:\|round:" attempts/sicardi-2026-01.yaml | head -80
```

```
Tue Dec 22 01:32:58 UTC 2026
  690 attempts/sicardi-2026-01.yaml
   38 questions/sicardi-2026.yaml
  728 total
1:schema_version: 3
2:id: sicardi-2026-01
3:datasets:
9:paper: doi:10.64898/2026.01.08.698542
10:date: 2026-12-21
11:entry: sicardi-2026
12:provenance:
23:inputs:
34:outcomes:
35:- claim: fmri-dataset-link
54:- claim: atlas-24-nuclei
66:- claim: fig8b-excluded-nuclei
87:- claim: fc-no-sex-difference
123:- claim: fig8cd-significant-connections
148:- claim: fc-arh-vmh
165:- claim: fc-subiculum-mpoa
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,450p attempts/sicardi-2026-01.yaml
```

```
<persisted-output>
Output too large (30.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b085d9ce-c37b-485b-9d59-538786032cf2/tool-results/b3qsy0wc0.txt

Preview (first 2KB):
schema_version: 3
id: sicardi-2026-01
datasets:
- archive: ebrains
  id: YWYK-MGF
  version: v1
  doi: 10.25493/YWYK-MGF
  relation: primary
paper: doi:10.64898/2026.01.08.698542
date: 2026-12-21
entry: sicardi-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/sicardi-2026-01.yaml",
 "offset": 200,
 "limit": 290
}
```

```
200	    p is 0.323 for the intercepts and 0.940 for sex with overall mean (a), and 0.722 and 0.155 with (b). Uncorrected,
201	    only the PMv intercept is below 0.05 (p 0.022, reading a). The one-sample Wilcoxon variant finds none (smallest
202	    corrected p 0.183). With the atlas moved by -1 voxel on z, none either (smallest corrected p 0.771 for the intercepts
203	    and 0.379 for sex; PMv and PMd have no voxel there). The test has little power: the denominator, a mean z near
204	    0, reaches 0.0001 for one mouse (MPN), where fLi is 198, and 11 of the 180 mouse-nucleus values exceed 5 in
205	    absolute value against a median of 0.60; such values inflate the variance of each fit, so the absence says little.'
206	  deviations:
207	  - The pipeline and assumptions of fc-no-sex-difference. The hemisphere is every ROI with a side label on that
208	    side except the ROI itself, as the claims file says.
209	  - The atlas placement as deposited is the main analysis. The alignment check's CSF contrast peaks with the atlas
210	    0.2 mm lower on z (-1.15 functional voxels, ratio 1.462 against 1.421 at 0), so a variant moves every label,
211	    the CSF mask included, by -1 voxel on z and repeats the test.
212	- claim: figs3-known-networks
213	  outcome: partially_reproduced
214	  assumed: true
215	  seed_sensitive: true
216	  notebook: reproduce_sicardi_2026.ipynb
217	  output: claim:figs3-known-networks
218	  notes: Under threshold (a), z > 2, the naming rule finds three of the four networks among the 30 components (default
219	    mode, component 16 with 575 of 1109 suprathreshold voxels in the cingulate areas; hippocampus, 11; lateral cortex,
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 100,150p entries/sicardi-2026/hypo.py; sed -n 285,380p entries/sicardi-2026/hypo.py; cat executed/sicardi-2026/.clean-run.json executed/sicardi-2026/result.json; nproc; free -g
```

```
"Insular region: not subdivided", "Lateral parietal association cortex",
    "Primary motor cortex", "Medial entorhinal cortex", "Piriform cortex",
    "Primary somatosensory cortex: barrel field", "Primary somatosensory cortex: dysgranular zone",
    "Primary somatosensory cortex: forelimb region", "Primary somatosensory cortex: trunk region",
    "Secondary somatosensory cortex", "Temporal association area", "Primary visual cortex",
    "Primary visual cortex: monocular area", "Secondary visual cortex: lateral area",
    "Secondary visual cortex: mediomedial area",
    "Ventral nucleus of the endopiriform claustrum", "Ventral tenia tecta",
    "Anterior olfactory nucleus", "Subiculum", "Medial amygdala"]
CSF_NAMES = ["lateral ventricle", "third ventricle", "fourth ventricle", "cerebral aqueduct"]


def open_url(url):
    return fsspec.open(url, "rb", block_size=2**22).open()


def fmri_files():
    """List the dataset's files from the data proxy: {(subject, run): (bold path, motion path)}."""
    with open_url(PROXY + FMRI_KG + "?limit=500") as f:
        objs = pd.read_json(f, typ="series")["objects"]
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/sicardi-2026/reproduce_sicardi_2026.ipynb'))
for i,c in enumerate(nb['cells'][:42]):
    if c['cell_type']=='code':
        s=''.join(c['source'])
        print(f"===== {i} {c.get('metadata',{}).get('tags')} lines={s.count(chr(10))}")
        print(s[:600])
EOF
```

```
===== 1 None lines=16
import os, sys, time, zlib, resource
os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
import pandas as pd
from scipy import stats, ndimage
from scipy.sparse.csgraph import connected_components
import matplotlib
import matplotlib.pyplot as plt
from threadpoolctl import threadpool_limits
import hypo

SUBSET = None  # None runs every subject
PAPER = "sicardi-2026"
def seed(claim):
    return zlib.crc32(f"{PAPER}/{claim}".encode())
t0 = time.time()
pd.set_option("display.width", 200, "display.max_columns", 50, "display.max_rows", 200)
===== 3 None lines=14
files, objs = hypo.fmri_files()
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/dev; python - <<'EOF'
import json,os
nb=json.load(open('entries/sicardi-2026/reproduce_sicardi_2026.ipynb'))
src=[]
for i,c in enumerate(nb['cells'][:48]):
    if c['cell_type']=='code' and i not in (27,44):
        src.append(f"# ---- cell {i}\nprint('CELL {i}', flush=True)\n"+''.join(c['source']).replace("\nmatplotlib","\n#matplotlib") )
src.append("""
import pickle
np.save(os.environ['TMPDIR']+'/dev/Xcat.npy', Xcat)
pickle.dump(dict(ica_lab=ica_lab, ica_mask=ica_mask, vox=vox, names=names, males=males, subjects=subjects, fshape=fshape,
  subj_len={s: len(subj_data[s]) for s in subjects}), open(os.environ['TMPDIR']+'/dev/meta.pkl','wb'))
print('saved', flush=True)
""")
open(os.environ['TMPDIR']+'/dev/prep.py','w').write('\n'.join(src))
EOF
grep -n "plt\.\|display(" $TMPDIR/dev/prep.py | head
```

```
182:fig, axs = plt.subplots(2, 2, figsize=(11, 9))
195:fig.tight_layout(); plt.show()
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; date -u; MPLBACKEND=Agg timeout 3000 ../../executed/sicardi-2026/.venv/bin/python $TMPDIR/dev/prep.py > $TMPDIR/dev/prep.log 2>&1; echo exit $?; date -u; tail -5 $TMPDIR/dev/prep.log
```

```
Tue Dec 22 01:33:20 UTC 2026
exit 1
Tue Dec 22 01:33:21 UTC 2026
CELL 1
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/prep.py", line 12, in <module>
    import hypo
ModuleNotFoundError: No module named 'hypo'
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; date -u; PYTHONPATH=. MPLBACKEND=Agg timeout 3000 ../../executed/sicardi-2026/.venv/bin/python $TMPDIR/dev/prep.py > $TMPDIR/dev/prep.log 2>&1; echo exit $?; date -u; tail -5 $TMPDIR/dev/prep.log
```

```
Tue Dec 22 01:33:24 UTC 2026
exit 1
Tue Dec 22 01:34:26 UTC 2026
    ) from e
FileNotFoundError: [Errno %s not found. The URL contains glob characters: you maybe needed
to pass expand=True in fsspec.open() or the storage_options of 
your library. You can also set the config value 'open_expand'
before import, or fsspec.core.DEFAULT_EXPAND at runtime, to True.] https://data-proxy.ebrains.eu/api/v1/public/datasets/44a0194f-febb-425a-ae6a-dd1321f586d3?limit=500
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; date -u; PYTHONPATH=. MPLBACKEND=Agg timeout 3000 ../../executed/sicardi-2026/.venv/bin/python $TMPDIR/dev/prep.py > $TMPDIR/dev/prep.log 2>&1; echo exit $?; date -u; tail -5 $TMPDIR/dev/prep.log
```

```
Tue Dec 22 01:34:29 UTC 2026
exit 0
Tue Dec 22 01:41:06 UTC 2026
map values over all components, percentiles 0.1 1 5 50 95 99 99.9: [-3.17 -2.21 -1.52 -0.04  1.63  2.84  5.12]
share of voxels with z > 2 per component: median 0.027, range 0.021 to 0.044 (a Gaussian gives 0.023); excess kurtosis median 2.1
threshold (a): suprathreshold voxels per component, median 879, range 679 to 1411
threshold (b): suprathreshold voxels per component, median 2537, range 992 to 8444
saved
```

**Agent calls Bash**

```bash
grep -n "FastICA\|group ICA\|ICA voxels\|concatenated" $TMPDIR/dev/prep.log; lscpu | grep -i "model name\|flags" | cut -c1-200
```

```
606:ICA voxels: 32091
607:concatenated data (8640, 32091) 2.22 GB
608:  FastICA seed 1194360463: 18 iterations, converged: True
609:group ICA in 8 s; variance explained by the 30 PCs: 0.050
Model name:                              AMD EPYC 9V45 96-Core Processor
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush mmx fxsr sse sse2 ht syscall nx mmxext fxsr_opt pdpe1gb rdtscp lm constant_tsc
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/exp1.py <<'EOF'
import numpy as np, os, time, warnings, zlib
from sklearn.decomposition import FastICA
from sklearn.utils.extmath import randomized_svd
from threadpoolctl import threadpool_limits
X = np.load(os.environ['TMPDIR']+'/dev/Xcat.npy', mmap_mode='r')
X = np.asarray(X)
sd = zlib.crc32(b"sicardi-2026/fig8a-novel-hypothalamic-components")
def run(X, tol, svd="rand"):
    with threadpool_limits(1):
        U, S, Vt = randomized_svd(X, 30, random_state=sd)
        ica = FastICA(n_components=30, whiten="unit-variance", random_state=sd, max_iter=20000, tol=tol)
        M = ica.fit_transform(Vt.T)
    M = (M - M.mean(0)) / M.std(0)
    return M, ica.n_iter_, Vt
def match(A, B):
    C = np.abs(np.corrcoef(A.T, B.T)[:30, 30:])
    from scipy.optimize import linear_sum_assignment
    r, c = linear_sum_assignment(-C)
    return C[r, c], (c == r).mean()
rng = np.random.default_rng(0)
Xp = X * (1 + 1e-12 * rng.standard_normal(X.shape))
for tol in [1e-3, 1e-5, 1e-7]:
    t = time.time()
    A, na, Va = run(X, tol); B, nb, Vb = run(Xp, tol)
    cc, same = match(A, B)
    print(f"tol {tol}: iters {na} {nb}; Vt diff {np.abs(np.abs(Va)-np.abs(Vb)).max():.2e}; matched |r| min {cc.min():.4f} median {np.median(cc):.4f}; same order {same:.2f}; {time.time()-t:.0f}s", flush=True)
EOF
cd entries/sicardi-2026; date -u; ../../executed/sicardi-2026/.venv/bin/python $TMPDIR/dev/exp1.py; date -u
```

```
Tue Dec 22 01:41:22 UTC 2026
tol 0.001: iters 18 45; Vt diff 8.17e-14; matched |r| min 0.2773 median 0.7502; same order 0.07; 17s
tol 1e-05: iters 113 64; Vt diff 8.17e-14; matched |r| min 0.5121 median 0.9755; same order 0.07; 17s
tol 1e-07: iters 184 90; Vt diff 8.17e-14; matched |r| min 0.4871 median 0.9774; same order 0.07; 17s
Tue Dec 22 01:42:16 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls papers/ | head -3; f=$(ls claims/sicardi-2026* 2>/dev/null || find . -path ./executed -prune -o -name "sicardi-2026*.yaml" -print | grep -i claim); echo $f; git check-ignore -v executed/sicardi-2026/reproduce_sicardi_2026.ipynb
```

```
authors.yaml
datasets
institutions.yaml
claims/sicardi-2026.yaml
.gitignore:6:executed/	executed/sicardi-2026/reproduce_sicardi_2026.ipynb
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/sicardi-2026.yaml'))
cl=d['claims'] if 'claims' in d else d
for c in cl:
    if c['id'] in ('figs3-known-networks','fig8a-novel-hypothalamic-components','ica-no-sex-difference'):
        print(yaml.safe_dump(c, sort_keys=False, width=120))
print([k for k in d if k!='claims'])
EOF
cat questions/sicardi-2026.yaml
```

```
id: ica-no-sex-difference
statement: The resting-state networks found by group ICA do not differ between males and females in FSL dual regression.
source: Results, Insights into the functional connectivity of the mouse hypothalamus, paragraph 1; Methods, Independent component
  analysis
quote: "No sex differences were observed in the restingstate networks identified by group ICA97 using FSL\u2019s dual regression102"
data: with_inputs
depends_on:
- fmri-dataset-link
criterion: A claim of absence, judged on the paper's test as far as the Methods give it. Melodic group ICA with 30 components
  on all 13 mice pooled (Methods, Independent component analysis), then FSL dual_regression with an unpaired two-group design
  (male against female) in randomise. The permutation count and the inference are not given. As a claim of absence it is judged
  on (a) the output FSL dual_regression itself gives, TFCE family-wise corrected p < 0.05, with 5000 permutations (a common
  choice, not stated), over all 30 components; (b) voxelwise corrected p < 0.05 is shown as a variant. Reproduced when no
  component has a voxel significant in either direction under (a). The Methods also ran ICA on each sex apart; those maps
  are not used for the test.

id: fig8a-novel-hypothalamic-components
statement: Group ICA of the rs-fMRI finds components extending into hypothalamic regions not described before, including one
  involving the diagonal bands of Broca and the lateral preoptic area.
source: Results, Insights into the functional connectivity of the mouse hypothalamus, paragraph 1; Figure 8a; Discussion,
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; grep -n "vox_labels\|^males\|males =\|mot_cols =" $TMPDIR/dev/prep.py | head
```

```
Tue Dec 22 01:42:54 UTC 2026
64:vox_labels = labels_func[vox]
289:    roi_vox[name] = np.flatnonzero(np.isin(vox_labels, ids) & common)
311:mot_cols = ["mov1", "mov2", "mov3", "rot1", "rot2", "rot3"]
333:males = np.array([sex[s] == "M" for s in subjects])
511:ica_mask = common & ~np.isin(vox_labels, csf_ids)
512:ica_lab = vox_labels[ica_mask]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev/cells; cat > $TMPDIR/dev/cells/c50.py <<'EOF'
# seed dependence of the ICA claims: the group ICA under 19 other seeds (the claim's seed plus 1000 to 19000)
from scipy.optimize import linear_sum_assignment
def match_r(A, B):
    # |r| between each component of A and its best partner in B (one-to-one)
    C = np.abs(np.corrcoef(A.T, B.T)[:30, 30:])
    r_, c_ = linear_sum_assignment(-C)
    return C[r_, c_]
def ica_counts(m2):
    out = {}
    for r in "ab":
        sup2 = thr_maps(m2, r)
        kn2 = known(name_components(sup2, False))
        hits = [c for c in range(30) if (sup2[:, c] & is_lpo).any() and (sup2[:, c] & is_bf).any()]
        out[r] = (len(kn2), sorted(kn2), len([c for c in hits if c not in kn2.values()]))
    return out
seed_rows = []
for k in range(0, 20):
    sd = seed("fig8a-novel-hypothalamic-components") + 1000 * k
    m2 = maps if k == 0 else group_ica(sd)[0]
    o = ica_counts(m2)
    seed_rows.append(dict(seed=sd, networks_a=o["a"][0], networks_b=o["b"][0], networks_best=max(o["a"][0], o["b"][0]),
                          missing_a=",".join(sorted(set(GROUPS) - set(o["a"][1]))) or "-",
                          novel_lpo_bf_a=o["a"][2], novel_lpo_bf_b=o["b"][2]))
seeds_tab = pd.DataFrame(seed_rows)
print(seeds_tab.to_string(index=False))
print("networks found under one reading (the criterion's best of a and b), number of seeds of 20:",
      seeds_tab.networks_best.value_counts().sort_index().to_dict())
print("networks found under (a):", seeds_tab.networks_a.value_counts().sort_index().to_dict(),
      "; under (b):", seeds_tab.networks_b.value_counts().sort_index().to_dict())
print("fig8a components under (a), range over seeds:", seeds_tab.novel_lpo_bf_a.min(), "to", seeds_tab.novel_lpo_bf_a.max(),
      "; seeds with none:", int((seeds_tab[["novel_lpo_bf_a", "novel_lpo_bf_b"]].max(axis=1) == 0).sum()))
# how far the ICA moves with a numerical difference of the size of rounding: the claim's seed, with the 30
# PCA dimensions multiplied by (1 + 1e-12 x Gaussian noise) before FastICA
for pk in range(3):
    m2, _ = group_ica(seed("fig8a-novel-hypothalamic-components"), perturb=pk)
    rr = match_r(maps, m2)
    o = ica_counts(m2)
    print(f"perturbation {pk}: |r| of the 30 components with their best match in the unperturbed run, min {rr.min():.2f}, "
          f"median {np.median(rr):.2f}, below 0.9: {int((rr < 0.9).sum())}; networks (a) {o['a'][0]}, (b) {o['b'][0]}; "
          f"fig8a components (a) {o['a'][2]}")
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json,os
nb=json.load(open('entries/sicardi-2026/reproduce_sicardi_2026.ipynb'))
s=''.join(nb['cells'][47]['source'])
old='''def group_ica(sd):
    # float64 and one BLAS thread: the first run of this notebook, in float32 with threaded BLAS, gave
    # different components on another machine with the same seed
    with threadpool_limits(1):
        U, Sv, Vt = randomized_svd(Xcat, 30, random_state=sd)
'''
new='''def group_ica(sd, perturb=None):
    # FastICA here is sensitive to differences of the size of rounding (see the seed cell below), so the
    # components can differ between machines with the same seed; perturb (a seed) multiplies the PCA
    # output by (1 + 1e-12 x Gaussian noise) to show how far
    with threadpool_limits(1):
        U, Sv, Vt = randomized_svd(Xcat, 30, random_state=sd)
        if perturb is not None:
            Vt = Vt * (1 + 1e-12 * np.random.default_rng(perturb).standard_normal(Vt.shape))
'''
assert old in s
s=s.replace(old,new)
open(os.environ['TMPDIR']+'/dev/cells/c47.py','w').write(s)
tail=s[s.index('def group_ica'):]
h='''import os, sys, time, zlib, math, pickle, warnings
import numpy as np, pandas as pd
from scipy import stats
from threadpoolctl import threadpool_limits
import hypo
from sklearn.decomposition import FastICA
from sklearn.utils.extmath import randomized_svd
from sklearn.mixture import GaussianMixture
def seed(claim): return zlib.crc32(f"sicardi-2026/{claim}".encode())
T=os.environ['TMPDIR']+'/dev/'
Xcat=np.load(T+'Xcat.npy')
globals().update(pickle.load(open(T+'meta.pkl','rb')))
'''
cells=[tail, ''.join(nb['cells'][48]['source']), ''.join(nb['cells'][49]['source']), open(os.environ['TMPDIR']+'/dev/cells/c50.py').read()]
open(os.environ['TMPDIR']+'/dev/harness.py','w').write(h+'\n'.join(cells))
EOF
cd entries/sicardi-2026; date -u; PYTHONPATH=. ../../executed/sicardi-2026/.venv/bin/python $TMPDIR/dev/harness.py 2>&1 | grep -v "^   component" | tail -60; date -u
```

```
Tue Dec 22 01:43:29 UTC 2026
25           931            21          124             0             166    620  lateral cortex  0.178303
26           808            16           32             0             257    503  lateral cortex  0.318069
27           851            19          277             0             149    406     hippocampus  0.325499
28           841             0            9             1             644    187  lateral cortex  0.765755
29           735             6          283            23              50    373     hippocampus  0.385034
DSURQE labels named for the diagonal band: [] -> the basal forebrain is used: [52, 152]
LPO voxels: 86 basal forebrain voxels: 414
threshold (a): components with LPO and basal forebrain voxels: [2, 6, 7, 10, 13, 21]; not one of the four networks: [2, 6, 7, 10, 13, 21]
threshold (b): components with LPO and basal forebrain voxels: [0, 2, 3, 4, 5, 6, 7, 9, 10, 11, 13, 14, 18, 21, 22, 25, 26, 27, 29]; not one of the four networks: [0, 2, 3, 4, 5, 6, 7, 9, 10, 11, 13, 14, 18, 21, 22, 25, 26, 27]
threshold (a): chance that a component meets the rule, mean over the 30 components: random voxels 0.91, randomly translated map 0.16; expected number of the 30 by chance 27.3 and 4.9
threshold (b): chance that a component meets the rule, mean over the 30 components: random voxels 0.99, randomly translated map 0.40; expected number of the 30 by chance 29.7 and 11.9
  FastICA seed 1194361463: 29 iterations, converged: True
  FastICA seed 1194362463: 57 iterations, converged: True
  FastICA seed 1194363463: 27 iterations, converged: True
  FastICA seed 1194364463: 36 iterations, converged: True
  FastICA seed 1194365463: 24 iterations, converged: True
  FastICA seed 1194366463: 34 iterations, converged: True
  FastICA seed 1194367463: 52 iterations, converged: True
  FastICA seed 1194368463: 45 iterations, converged: True
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/sicardi-2026/reproduce_sicardi_2026.ipynb'))
for i in (16,):
    print(''.join(nb['cells'][i]['source']))
EOF
grep -n "9600\|43 min\|about 43" attempts/sicardi-2026-01.yaml entries/sicardi-2026/README.md entries/sicardi-2026/reproduce_sicardi_2026.ipynb | cut -c1-200
```

```
**Result: partially reproduced.** The dataset holds 12 mice (7 named female, 5 male), not 13, each with
two runs of 400 frames at TR 1.5 s on a grid that shares the HypoAtlas origin. The atlas lies on the
series within about one functional voxel. The CSF to tissue contrast of the mean EPI is largest with
no shift along x and the slice axis (1.419), but along z it is largest with the atlas moved by -1
voxel (1.464 against 1.419); in 40 um steps the ratio peaks at -1.15 voxels (-0.20 mm, 1.462) on a
broad plateau from about -2.1 to -0.5 voxels, and is 1.421 at 0. The contrast measure cannot tell an
offset of this size from the shape of the ventricles at this resolution, and moving the atlas by -1
voxel puts parts of the ventral nuclei (ARH, ME, PMv, PMd) outside the voxels nonzero in every run,
which the deposited placement does not (variant below). The deposited placement is kept as the main
analysis, and the variant with the atlas moved is reported for every FC claim. All 807 HypoAtlas
voxels on the functional grid are nonzero in every run. The sex split is neither Table S5's (6 and 6)
nor the archive's (6 male, 7 female).
attempts/sicardi-2026-01.yaml:111:    censors 2 of 9600 frames, and results without censoring are shown and agree.
entries/sicardi-2026/README.md:47:- `reproduce_sicardi_2026.ipynb`: the analysis. It takes about 43 minutes: about 7 to stream the 24
entries/sicardi-2026/reproduce_sicardi_2026.ipynb:1684:    "removing 2 of 9600 frames (FD > 0.05 mm). The atlas is the HypoAtlas over the DSURQE labels, merged here; three Table 1\n",
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/sicardi-2026/reproduce_sicardi_2026.ipynb'))
for o in nb['cells'][13]['outputs']:
    print(''.join(o.get('text','')))
print(''.join(nb['cells'][13]['source']))
EOF
```

```
median over runs of the Spearman correlation of FD with DVARS shifted by a lag (frames):
-5   -0.008
-4   -0.027
-3    0.007
-2   -0.019
-1    0.112
 0    0.376
 1    0.116
 2   -0.007
 3    0.009
 4   -0.026
 5   -0.007
runs whose largest correlation is at lag 0: 24 of 24
FD (mm): median 0.0037, 95th percentile 0.0156, max 0.0880; frames above 0.05 mm: 2 of 9576 (0.0%)
censored frames per run: {'sfemale1-3': 0, 'sfemale1-4': 0, 'sfemale2-3': 0, 'sfemale2-4': 0, 'sfemale3-3': 0, 'sfemale3-4': 0, 'sfemale4-3': 0, 'sfemale4-4': 2, 'female51-3': 0, 'female51-4': 0, 'female52-3': 0, 'female52-4': 0, 'sfemale6-3': 0, 'sfemale6-4': 0, 'irsmale1-3': 0, 'irsmale1-4': 0, 'irsmale2-3': 0, 'irsmale2-4': 0, 'irsmale3-3': 0, 'irsmale3-4': 0, 'irsmale4-3': 0, 'irsmale4-4': 0, 'irsmale5-3': 0, 'irsmale5-4': 0}

iv = np.argwhere(vox)
cent = iv.mean(axis=0)
coords_mm = (iv - cent) * np.array(fzooms[:3])
lags = range(-5, 6)
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json,os
p='entries/sicardi-2026/reproduce_sicardi_2026.ipynb'
nb=json.load(open(p))
T=os.environ['TMPDIR']+'/dev/cells/'
def setsrc(i, s):
    lines=s.rstrip('\n').split('\n')
    nb['cells'][i]['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
setsrc(47, open(T+'c47.py').read())
c50=open(T+'c50.py').read()
# keep the maps of the four seeds and the perturbations for the dual regression cell
c50=c50.replace('''seed_rows = []
for k in range(0, 20):
    sd = seed("fig8a-novel-hypothalamic-components") + 1000 * k
    m2 = maps if k == 0 else group_ica(sd)[0]
''','''seed_rows, other_maps = [], {}
for k in range(0, 20):
    sd = seed("fig8a-novel-hypothalamic-components") + 1000 * k
    m2 = maps if k == 0 else group_ica(sd)[0]
    if 1 <= k <= 4:
        other_maps[f"seed {sd}"] = m2
''').replace('''    m2, _ = group_ica(seed("fig8a-novel-hypothalamic-components"), perturb=pk)
''','''    m2, _ = group_ica(seed("fig8a-novel-hypothalamic-components"), perturb=pk)
    other_maps[f"claim's seed, perturbation {pk}"] = m2
''')
setsrc(50, c50)
s=''.join(nb['cells'][56]['source'])
old_loop=s[s.index('for k in range(1, 5):'):]
new_loop='''# the four other seeds of the seed cell, then the claim's seed with the three perturbations of rounding size
for lab_, m2 in other_maps.items():
    D2 = dual_regression(m2)
    T2 = hypo.tstats(D2, males)
    ob = np.array([[hypo.tfce_max(sg * T2[c], pidx, box) for sg in (1, -1)] for c in range(30)])
    nt_, _ = hypo.perm_null(D2, sub_perms, pidx, box, steps=50, workers=3)
    p_tf = (nt_ >= ob[None] - 1e-9).mean(0)
    p_all = (nt_.reshape(len(sub_perms), -1).max(axis=1)[:, None] >= ob.ravel()[None] - 1e-9).mean(0)
    tmx = np.array([[(sg * T2[c]).max() for sg in (1, -1)] for c in range(30)])
    tt = np.stack([hypo.tstats(D2, lab).max(axis=1) for lab in perms]), np.stack([(-hypo.tstats(D2, lab)).max(axis=1) for lab in perms])
    p_t = np.stack([(tt[0] >= tmx[None, :, 0] - 1e-9).mean(0), (tt[1] >= tmx[None, :, 1] - 1e-9).mean(0)], axis=1)
    print(f"{lab_}: TFCE FWE p<0.05 (100 relabelings) in {(p_tf < 0.05).sum()} component-directions, smallest p {p_tf.min():.3f}; "
          f"corrected over all 60, smallest p {p_all.min():.2f}, below 0.05: {(p_all < 0.05).sum()}; "
          f"voxelwise FWE p<0.05 (792) in {(p_t < 0.05).sum()}, smallest {p_t.min():.4f}")'''
s=s.replace(old_loop,new_loop).replace("# seed dependence: the group ICA under the four other seeds, then dual regression and the test; the TFCE",
  "# seed dependence: the group ICA under four other seeds and three perturbations, then dual regression and the test; the TFCE")
setsrc(56, s)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
print(s)
EOF
git diff --stat
```

```
# seed dependence: the group ICA under four other seeds and three perturbations, then dual regression and the test; the TFCE
# null from 99 random relabelings (seeded from this claim) to keep the run short, the voxelwise null
# from all 792
print("main seed: TFCE FWE p<0.05 in", int((drt.p_fwe_tfce < 0.05).sum()), "component-directions; voxelwise", int((drt.p_fwe_t < 0.05).sum()))
def dual_regression(M):
    Mg = M - M.mean(0)
    out = []
    for s in subjects:
        x = subj_data[s] - subj_data[s].mean(axis=1, keepdims=True)
        tc = np.linalg.lstsq(Mg, x.T, rcond=None)[0].T
        tc = (tc - tc.mean(0)) / tc.std(0)
        out.append(np.linalg.lstsq(tc, x - x.mean(0), rcond=None)[0])
    return np.stack(out)
rng = np.random.default_rng(seed("ica-no-sex-difference"))
sub_perms = [males] + [rng.permutation(males) for _ in range(99)]
# the four other seeds of the seed cell, then the claim's seed with the three perturbations of rounding size
for lab_, m2 in other_maps.items():
    D2 = dual_regression(m2)
    T2 = hypo.tstats(D2, males)
    ob = np.array([[hypo.tfce_max(sg * T2[c], pidx, box) for sg in (1, -1)] for c in range(30)])
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git diff entries/ | head -30; date -u
```

```
diff --git a/entries/sicardi-2026/reproduce_sicardi_2026.ipynb b/entries/sicardi-2026/reproduce_sicardi_2026.ipynb
index 61114345..c590c223 100644
--- a/entries/sicardi-2026/reproduce_sicardi_2026.ipynb
+++ b/entries/sicardi-2026/reproduce_sicardi_2026.ipynb
@@ -1265,11 +1265,14 @@
     "    subj_data[s] = x\n",
     "Xcat = np.concatenate([subj_data[s] for s in subjects])\n",
     "print(\"concatenated data\", Xcat.shape, f\"{Xcat.nbytes / 1e9:.2f} GB\")\n",
-    "def group_ica(sd):\n",
-    "    # float64 and one BLAS thread: the first run of this notebook, in float32 with threaded BLAS, gave\n",
-    "    # different components on another machine with the same seed\n",
+    "def group_ica(sd, perturb=None):\n",
+    "    # FastICA here is sensitive to differences of the size of rounding (see the seed cell below), so the\n",
+    "    # components can differ between machines with the same seed; perturb (a seed) multiplies the PCA\n",
+    "    # output by (1 + 1e-12 x Gaussian noise) to show how far\n",
     "    with threadpool_limits(1):\n",
     "        U, Sv, Vt = randomized_svd(Xcat, 30, random_state=sd)\n",
+    "        if perturb is not None:\n",
+    "            Vt = Vt * (1 + 1e-12 * np.random.default_rng(perturb).standard_normal(Vt.shape))\n",
     "        ica = FastICA(n_components=30, whiten=\"unit-variance\", random_state=sd, max_iter=2000, tol=1e-3)\n",
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; timeout 6600 python tools/entry.py all entries/sicardi-2026 > $TMPDIR/dev/run.log 2>&1; echo exit $?; date -u; tail -20 $TMPDIR/dev/run.log
```

```
Tue Dec 22 01:48:38 UTC 2026
exit 0
Tue Dec 22 02:27:48 UTC 2026
Installed kernelspec registry-sicardi-2026 in executed/sicardi-2026/.venv/share/jupyter/kernels/registry-sicardi-2026
0 error(s)
pass  reproduce_sicardi_2026.ipynb  (2335 s)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/sicardi-2026/reproduce_sicardi_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code' and i>=47:
        print(f"===== {i}")
        for o in c.get('outputs',[]):
            t=''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))
            print('\n'.join(l for l in t.split('\n') if not l.startswith('   component ') or i!=49 or True)[:6000])
EOF
```

```
===== 47
ICA voxels: 32091

concatenated data (8640, 32091) 2.22 GB

  FastICA seed 1194360463: 18 iterations, converged: True

group ICA in 8 s; variance explained by the 30 PCs: 0.050
map values over all components, percentiles 0.1 1 5 50 95 99 99.9: [-3.17 -2.21 -1.52 -0.04  1.63  2.84  5.12]
share of voxels with z > 2 per component: median 0.027, range 0.021 to 0.044 (a Gaussian gives 0.023); excess kurtosis median 2.1

threshold (a): suprathreshold voxels per component, median 879, range 679 to 1411
threshold (b): suprathreshold voxels per component, median 2537, range 992 to 8444

===== 48
{'default mode': 1376, 'hippocampus': 2255, 'hypothalamus': 701, 'lateral cortex': 5980} voxels per group
threshold (a), the four groups: networks found 3 of 4: {'default mode': 24, 'hippocampus': 29, 'lateral cortex': 19}
threshold (a), groups plus other: networks found 2 of 4: {'default mode': 24, 'lateral cortex': 19}
threshold (b), the four groups: networks found 3 of 4: {'default mode': 24, 'hippocampus': 29, 'lateral cortex': 28}
threshold (b), groups plus other: networks found 2 of 4: {'default mode': 24, 'lateral cortex': 28}
[... 183 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/sicardi-2026-01.yaml",
 "offset": 34,
 "limit": 166
}
```

```
34	outcomes:
35	- claim: fmri-dataset-link
36	  outcome: partially_reproduced
37	  notebook: reproduce_sicardi_2026.ipynb
38	  output: claim:fmri-dataset-link
39	  notes: The dataset holds 12 mice, not 13; 7 are named female and 5 male, against 6 and 6 in Table S5 and 6 male
40	    and 7 female in the archive's description. Sex is read from the file names; nothing in the files records it,
41	    so whether the missing male is one of the two mice named female51 and female52 cannot be checked (their images
42	    show they are two different mice). Every mouse has two runs (run 03 and run 04) of 400 frames at TR 1.5 s, on
43	    one grid of 72 x 54 x 55 voxels of 0.173 x 0.35 x 0.173 mm whose origin is the HypoAtlas's. The atlas lies on
44	    the series within about one voxel. The ratio of the mean EPI in the ventricles to that in the other atlas labels
45	    is largest with no shift along x and the slice axis (1.419); along z it is largest with the atlas moved by -1
46	    voxel (1.464). In 40 um steps it peaks at -1.15 voxels (-0.20 mm, 1.462) on a broad plateau from about -2.1
47	    to -0.5 voxels and is 1.421 at 0. Moving the atlas by -1 voxel puts parts of the ARH, ME, PMv and PMd outside
48	    the voxels nonzero in every run, which the deposited placement does not, so the deposited placement is kept
49	    and the move is shown as a variant for every FC claim. A figure shows the label edges on the mean EPI under
50	    both. All 807 HypoAtlas voxels on the functional grid are nonzero in every run. The dependent claims are tested
51	    on the 12 mice; their sex comparisons have 5 males and 7 females where the paper had 13 mice.
52	  deviations:
53	  - The paper's brain masks (RS2-Net) are not deposited; the voxels nonzero in every run stand for their intersection.
[... 146 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/sicardi-2026-01.yaml",
 "offset": 484,
 "limit": 210
}
```

```
484	  - claim: ica-no-sex-difference
485	    agrees: true
486	    outcome: not_reproduced
487	    reason: 'Not reproduced (low confidence). Cell 41: TFCE FWE p < 0.05 in 3 component-directions (smallest p 0.0177).
488	      This is a Python substitute for Melodic and dual_regression, and 3 of 60 is exactly the count expected by
489	      chance, because the criterion corrects within each component only. Other seeds give 1 to 3 (cell 42).'
490	    response: Outcome kept. After the re-run (float64 ICA) one component-direction passes (p 0.023), and 1, 1, 3
491	      and 2 under the other seeds. The notebook now prints the chance level (3 expected; P of at least one 0.95)
492	      and a variant corrected over all 60 (smallest p 0.756), and the criterion's per-component correction is asked
493	      of a reader in questions/sicardi-2026.yaml.
494	  - claim: fig8a-novel-hypothalamic-components
495	    agrees: true
496	    outcome: reproduced
497	    reason: 'Reproduced (near-vacuous). Cell 37: under z > 2, 6 components outside the four networks contain at
498	      least one LPO voxel and one basal forebrain voxel. Component 29 (piriform, olfactory tubercle, basal forebrain,
499	      accumbens) is the only convincing one. A random 880-voxel map would meet the one-voxel rule about 90% of the
500	      time.'
501	    response: Outcome kept. After the re-run 8 components meet the rule. The notebook now computes the chance level
502	      two ways (random voxels 0.91 per component; a randomly translated map 0.16, 4.7 of 30 expected), the notes
503	      state both, and the one-voxel rule is asked of a reader in questions/sicardi-2026.yaml.
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
a=json.load(open('executed/sicardi-2026/reproduce_sicardi_2026.ipynb'))
import subprocess
b=json.loads(subprocess.run(['git','show','HEAD:entries/sicardi-2026/reproduce_sicardi_2026.ipynb'],capture_output=True,text=True).stdout)
# compare outputs of cells < 46 against previous executed? previous executed copy overwritten; instead print key outputs
def out(i): return '\n'.join(''.join(o.get('text','')) for o in a['cells'][i].get('outputs',[]) if 'text' in o)
for i in (9,13,26,30,34,41):
    t=out(i); print(i, t[:700].replace('\n',' | ')[:700]); print()
EOF
```

```
9 subjects in the files: 12 | described: 13 (6 male, 7 female) | sex | F    7 | M    5 | 

13 median over runs of the Spearman correlation of FD with DVARS shifted by a lag (frames): | -5   -0.008 | -4   -0.027 | -3    0.007 | -2   -0.019 | -1    0.112 |  0    0.376 |  1    0.116 |  2   -0.007 |  3    0.009 |  4   -0.026 |  5   -0.007 | runs whose largest correlation is at lag 0: 24 of 24 | FD (mm): median 0.0037, 95th percentile 0.0156, max 0.0880; frames above 0.05 mm: 2 of 9576 (0.0%) | censored frames per run: {'sfemale1-3': 0, 'sfemale1-4': 0, 'sfemale2-3': 0, 'sfemale2-4': 0, 'sfemale3-3': 0, 'sfemale3-4': 0, 'sfemale4-3': 0, 'sfemale4-4': 2, 'female51-3': 0, 'female51-4': 0, 'female52-3': 0, 'female52-4': 0, 'sfemale6-3': 0, 'sfemale6-4': 0, 'irsmale1-3': 0, 'irsmale1-4': 0, '

26 males 5 females 7 | [20 vol, censored] pairs: 528 within the hypothalamus, 4686 with the rest; smallest uncorrected p 0.0025; uncorrected p<0.05: 280 |    all together: smallest BH p 0.675 (('MPN_L', 'ARH_L')); significant at 0.05: 0 |    within hypothalamus: smallest BH p 0.667, significant 0; with the rest: smallest BH p 0.657, significant 0 |    largest |male - female| mean z: +0.179 (('MnPO', 'CA1Rad_L')); median |difference| 0.031 | [20 vol, uncensored] pairs: 528 within the hypothalamus, 4686 with the rest; smallest uncorrected p 0.0025; uncorrected p<0.05: 282 |    all together: smallest BH p 0.693 (('MPN_L', 'ARH_L')); significant at 0.05: 0 |    within hypothalamus: smallest BH p 0.

30 nuclei, left and right combined: ['MPOA', 'LPO', 'MPN', 'PVH', 'SO', 'AHA', 'LA', 'LHA', 'VMH', 'ARH', 'DMH', 'PH', 'PMv', 'PMd', 'MBs', 'VOLT', 'MnPO', 'SuM'] | [20 vol, censored] combined reading a 8c:   39 of  153 pairs at BH p<0.01 (38 positive, 1 negative); smallest uncorrected p 0.00049 | [20 vol, censored] combined reading a 8d:    0 of 2556 pairs at BH p<0.01 (0 positive, 0 negative); smallest uncorrected p 0.00049 | [20 vol, censored] combined reading b 8c:   59 of  153 pairs at BH 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python - <<'EOF'
import json
p='entries/sicardi-2026/reproduce_sicardi_2026.ipynb'
nb=json.load(open(p))
def src(i): return ''.join(nb['cells'][i]['source'])
def setsrc(i, s):
    lines=s.rstrip('\n').split('\n')
    nb['cells'][i]['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
def rep(i, old, new):
    s=src(i); assert old in s, (i, old[:40]); setsrc(i, s.replace(old,new))
rep(16, """broad plateau from about -2.1 to -0.5 voxels, and is 1.421 at 0. The contrast measure cannot tell an
offset of this size from the shape of the ventricles at this resolution, and moving the atlas by -1
voxel puts""", """broad plateau from about -2.1 to -0.5 voxels, and is 1.421 at 0. Moving the atlas by -1
voxel puts""")
s=src(46)
a=s.index("The group ICA runs in float64"); b=s.index("On the map scale")
setsrc(46, s[:a]+"""The group ICA does not give the same components on every machine. FastICA on these data is sensitive
to numerical differences of the size of rounding: with the 30 PCA dimensions multiplied by (1 + 1e-12 x
Gaussian noise), as the seed cell below does three times, 18 to 21 of the 30 components correlate below
0.9 with their best match in the unperturbed run. Differences of that size arise between machines, so the
same seed gives other components, other component numbers and other counts elsewhere, and running in
float64 on one BLAS thread, as here, does not prevent it: the copy the second verifier read gave other
components than this one. The component numbers in the conclusions are those of this executed copy. The
seed cell gives the spread over 20 seeds and three perturbed runs, and the conclusions say how each
outcome fares across them.

"""+s[b:])
setsrc(51, """**Result: reproduced.** Under threshold (a), six components have suprathreshold voxels in both the
LPO and the basal forebrain (standing for the diagonal band, which DSURQE does not label): components
2, 6, 7, 10, 13 and 21, none of them one of the three network components (24, 29 and 19). The one most
like Figure 8a is component 2, with 125 of its 1049 voxels in the basal forebrain and 3 in the LPO, and
the amygdala, piriform cortex and olfactory tubercle; component 6 has the most LPO voxels (12 of 679,
with 45 in the basal forebrain). Under (b), 18 components meet the rule. Over 20 seeds the count under
(a) is 4 to 12, never 0, and the three perturbed runs give 7, 8 and 7, so the outcome holds in every run.

The criterion's one-voxel rule is weak. A component's suprathreshold voxels placed at random would meet
it with probability 0.91 on average (27.3 of 30 expected). Moving each component's own map by a random
translation, which keeps its spatial clustering, gives 0.16 (4.9 of 30 expected), so the 6 found are
close to this chance level. The result says little more than that some components reach the ventral
forebrain; it does not show a component like the one in Figure 8a.""")
setsrc(52, """**Result: partially reproduced.** Under threshold (a), z > 2, the naming rule finds three of the four
networks among the 30 components (default mode, component 24, with 592 of its 1100 suprathreshold
voxels in the cingulate areas; hippocampus, 29; lateral cortex, 19) and no hypothalamic component;
threshold (b) finds the same three (lateral cortex, 28). The outcome depends on the run. Over 20 seeds,
10 find all four under (a) and 10 find three, missing the hypothalamus each time; (b) finds three under
19 seeds and two under one. With the claim's seed and the data perturbed at the size of rounding, two
of the three runs find all four under (a). Whether a hypothalamic network is named is close to even
chances, and this copy's partial outcome is one draw of it. The rule names most components after the
lateral cortex, the largest group (22 of 30 under (a)); with voxels outside the four groups counted as
a fifth group, only two networks are found under either threshold.""")
setsrc(57, """**Result: not reproduced.** Under the deciding reading, TFCE with family-wise correction over voxels
within each component and all 792 relabelings, one component-direction shows a sex difference at
p < 0.05 (component 18, female > male, p 0.0025); the voxelwise variant finds the same one. With the
group ICA redone under four other seeds (TFCE null from 100 relabelings), 3, 2, 6 and 2
component-directions pass; with the claim's seed and the three perturbations of rounding size, 3, 2 and
0. So 7 of these 8 runs give not reproduced, and one, a perturbed run of the claim's seed, gives
reproduced.

This outcome is weak evidence of a sex difference. The criterion fails on any one of 60 tests (30
components, two directions), each corrected only over voxels, as FSL dual_regression reports them, so
about 3 would pass by chance alone; if the tests were independent, at least one would pass with
probability 0.95. Corrected over all 60 component-directions (a variant), the smallest p is 0.088 with
the claim's seed and 0.07 to 0.96 in the seven other runs, none below 0.05; in the copy the second
verifier read, one component-direction passed this correction (p 0.008). The ICA and dual regression
are a Python substitute for FSL's, and the comparison has 5 males and 7 females.""")
rep(60, "| figs3-known-networks | partially reproduced (3 of 4 networks; seed sensitive; Python substitute for Melodic) |",
        "| figs3-known-networks | partially reproduced (3 of 4 networks with the claim's seed, 4 of 4 under 10 of 20 seeds; Python substitute for Melodic) |")
rep(60, "| fig8a-novel-hypothalamic-components | reproduced (a weak rule; Python substitute for Melodic) |",
        "| fig8a-novel-hypothalamic-components | reproduced (a weak rule, met near its chance level; Python substitute for Melodic) |")
rep(60, "| ica-no-sex-difference | not reproduced (1 of 60 tests, at chance level; Python substitute for Melodic and dual regression) |",
        "| ica-no-sex-difference | not reproduced (1 of 60 tests with the claim's seed, at chance level; 7 of 8 other runs agree; Python substitute for Melodic and dual regression) |")
rep(60, "removing 2 of 9600 frames", "removing 2 of 9576 frames")
rep(60, """The group ICA moves with small numerical differences (a
float32 run on another machine named four networks where this one names three).""",
"""The group ICA is sensitive to numerical differences of the
size of rounding, so its components and counts differ between machines with the same seed; the ICA
outcomes are given with their spread over 20 seeds and three perturbed runs.""")
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff --stat
```

```
Tue Dec 22 02:28:49 UTC 2026
 entries/sicardi-2026/reproduce_sicardi_2026.ipynb | 152 ++++++++++++++--------
 1 file changed, 99 insertions(+), 53 deletions(-)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/sicardi-2026/reproduce_sicardi_2026.ipynb'
nb=json.load(open(p))
def src(i): return ''.join(nb['cells'][i]['source'])
def setsrc(i, s):
    lines=s.rstrip('\n').split('\n')
    nb['cells'][i]['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
def rep(i, old, new):
    s=src(i); assert old in s, (i, old[:40]); setsrc(i, s.replace(old,new))
rep(57, """0. So 7 of these 8 runs give not reproduced, and one, a perturbed run of the claim's seed, gives
reproduced.""", """0. Of these eight runs, the claim's seed included, seven give not reproduced, and one, a perturbed run
of the claim's seed, gives reproduced.""")
rep(60, "7 of 8 other runs agree;", "6 of 7 other runs agree;")
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff entries/ | tail -5; grep -n "runtime" entries/sicardi-2026/entry.yaml
```

```
+    "size of rounding, so its components and counts differ between machines with the same seed; the ICA\n",
+    "outcomes are given with their spread over 20 seeds and three perturbed runs.\n",
     "\n",
     "What was found about the dataset. 12 mice (7 named female, 5 male) where the description says 13\n",
     "(6 male, 7 female) and Table S5 lists 12 (6 female, 6 male). The data descriptor gives the strain as\n",
16:  runtime_minutes: 43
```

**Agent**

Now README and entry.yaml.

**Agent calls Bash**

```bash
cd entries/sicardi-2026; python - <<'EOF'
p='README.md'; s=open(p).read()
R=[("| Strong ARH-VMH functional connectivity | Reproduced |", "| Strong ARH-VMH functional connectivity | Reproduced (not with the atlas moved one voxel on z) |"),
("| Group ICA recovers four known networks | Partially reproduced (3 of 4; seed sensitive) |", "| Group ICA recovers four known networks | Partially reproduced (3 of 4; 4 of 4 under 10 of 20 seeds) |"),
("""Reporting Summary. FSL cannot be installed in the entry's environment, so the group ICA and dual
regression are a Python substitute, run in float64 on one BLAS thread because its components moved
with small numerical differences between machines. The dataset""", """Reporting Summary. FSL cannot be installed in the entry's environment, so the group ICA and dual
regression are a Python substitute. Its FastICA is sensitive to numerical differences of the size of
rounding, so the same seed gives other components and counts on another machine; the ICA outcomes are
given with their spread over 20 seeds and three perturbed runs. The dataset"""),
("It takes about 43 minutes", "It takes about 40 minutes")]
for a,b in R:
    assert a in s, a[:50]; s=s.replace(a,b)
open(p,'w').write(s)
p='entry.yaml'; s=open(p).read(); s=s.replace("runtime_minutes: 43","runtime_minutes: 39"); open(p,'w').write(s)
EOF
git diff README.md | head -40
```

```
diff --git a/entries/sicardi-2026/README.md b/entries/sicardi-2026/README.md
index 442c1c3f..4de6bf97 100644
--- a/entries/sicardi-2026/README.md
+++ b/entries/sicardi-2026/README.md
@@ -15,11 +15,11 @@ MRS of the paper are available from its authors on request and are not tested.
 | ME, SCN, VLPO, VMPO, AVPV and PeVN too small at fMRI resolution | Partially reproduced |
 | No sex difference in functional connectivity | Reproduced |
 | Significant connections among the nuclei and with the rest of the brain | Reproduced |
-| Strong ARH-VMH functional connectivity | Reproduced |
+| Strong ARH-VMH functional connectivity | Reproduced (not with the atlas moved one voxel on z) |
 | Subiculum-MPOA functional connectivity | Not reproduced |
 | LHA-DMH functional connectivity | Not reproduced |
 | No functional lateralization | Reproduced |
-| Group ICA recovers four known networks | Partially reproduced (3 of 4; seed sensitive) |
+| Group ICA recovers four known networks | Partially reproduced (3 of 4; 4 of 4 under 10 of 20 seeds) |
 | ICA components involving the LPO and the diagonal band | Reproduced |
 | No sex difference in the ICA networks (dual regression) | Not reproduced |
 | Structure-function coupling (wDSC) | Blocked: data missing |
@@ -31,8 +31,9 @@ reasoning and the differences from the paper's method.
 The deposited series are RABIES outputs before confound correction, so the cleaning (smoothing,
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; timeout 6000 python tools/entry.py all entries/sicardi-2026 > $TMPDIR/dev/run2.log 2>&1; echo exit $?; date -u; tail -4 $TMPDIR/dev/run2.log
```

```
Tue Dec 22 02:29:09 UTC 2026
exit 0
Tue Dec 22 03:07:36 UTC 2026
Installed kernelspec registry-sicardi-2026 in executed/sicardi-2026/.venv/share/jupyter/kernels/registry-sicardi-2026
0 error(s)
pass  reproduce_sicardi_2026.ipynb  (2295 s)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/sicardi-2026/reproduce_sicardi_2026.ipynb'))
def out(i): return '\n'.join(''.join(o.get('text','')) for o in nb['cells'][i].get('outputs',[]) if 'text' in o)
print(out(47)); print(out(48)[:600]); print(out(49)[:400]); 
o=out(50); print(o[o.index('networks found under one'):])
print(out(55)); print(out(56)); print(out(59))
EOF
```

```
ICA voxels: 32091

concatenated data (8640, 32091) 2.22 GB

  FastICA seed 1194360463: 18 iterations, converged: True

group ICA in 8 s; variance explained by the 30 PCs: 0.050
map values over all components, percentiles 0.1 1 5 50 95 99 99.9: [-3.17 -2.21 -1.52 -0.04  1.63  2.84  5.12]
share of voxels with z > 2 per component: median 0.027, range 0.021 to 0.044 (a Gaussian gives 0.023); excess kurtosis median 2.1

threshold (a): suprathreshold voxels per component, median 879, range 679 to 1411
threshold (b): suprathreshold voxels per component, median 2537, range 992 to 8444

{'default mode': 1376, 'hippocampus': 2255, 'hypothalamus': 701, 'lateral cortex': 5980} voxels per group
threshold (a), the four groups: networks found 3 of 4: {'default mode': 24, 'hippocampus': 29, 'lateral cortex': 19}
threshold (a), groups plus other: networks found 2 of 4: {'default mode': 24, 'lateral cortex': 19}
threshold (b), the four groups: networks found 3 of 4: {'default mode': 24, 'hippocampus': 29, 'lateral cortex': 28}
threshold (b), groups plus other: networks found 2 of 4: {'default mode': 24, 'lateral cortex': 28}
           n_sup  default mode  hippocampus  hypothalamus  l
DSURQE labels named for the diagonal band: [] -> the basal forebrain is used: [52, 152]
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas 2>/dev/null || ls; grep -rn "proposed\|verifications" --include=*.json --include=*.yaml -l . 2>/dev/null | grep -i schema | head
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
./tools/api_schemas/common.schema.json
./schemas/attempt.schema.json
./schemas/claims.schema.json
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
def find(o, path=''):
    if isinstance(o, dict):
        for k,v in o.items():
            if k in ('verifications',): print(path+'/'+k, json.dumps(v, indent=1)[:3500])
            find(v, path+'/'+k)
    elif isinstance(o, list):
        for i,v in enumerate(o): find(v, path+f'[{i}]')
find(s)
EOF
```

```
/properties/verifications {
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
     "person",
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python - <<'EOF'
p='attempts/sicardi-2026-01.yaml'; s=open(p).read()
def rep(old,new,count=1):
    global s
    assert s.count(old)==count, (s.count(old), old[:60]); s=s.replace(old,new)
rep("""censors 2 of 9600 frames, and results""", """censors 2 of 9576 frame-to-frame displacements, and results""")
# figs3 notes
a=s.index("  output: claim:figs3-known-networks\n  notes: "); b=s.index("  deviations:", a)
s=s[:a]+"""  output: claim:figs3-known-networks
  notes: Under threshold (a), z > 2, the naming rule finds three of the four networks among the 30 components (default
    mode, component 24 with 592 of 1100 suprathreshold voxels in the cingulate areas; hippocampus, 29; lateral cortex,
    19) and no hypothalamic component; threshold (b) finds the same three (lateral cortex, 28). The ICA gives other
    components on other machines with the same seed, so the spread over runs matters more than these numbers. Over
    20 seeds (the claim's seed plus 0 to 19000), 10 find all four under (a) and 10 find three, the hypothalamus being
    the one missed; (b) finds three under 19 and two under one. With the claim's seed and the PCA output perturbed
    by a relative 1e-12, two of three runs find all four under (a). In the copy the second verifier read, the claim's
    seed found three and the seeds plus 1000 to 4000 found four each. Whether a hypothalamic network is named is
    close to even chances. The rule names 22 of 30 components after the lateral cortex, the largest group (5980
    voxels); counting the voxels outside the four groups as a fifth group, two networks are found under either
    threshold. The substitute's maps are scaled by their spatial standard deviation, so z > 2 keeps 2.1 to 4.4%
    of each map's voxels (median 2.7%; a Gaussian gives 2.3%), close to a fixed top share, unlike Melodic's noise-normalized
    z.
"""+s[b:]
old_dev="""  - The group ICA runs in float64 on one BLAS thread. The first run used float32 and threaded BLAS, and the same
    seed gave different components on another machine (4 networks named there, 3 on the first verifier's copy and
    3 here), so the ICA outcomes are sensitive to small numerical differences.
"""
new_dev="""  - The group ICA (scikit-learn FastICA, run in float64 on one BLAS thread) is sensitive to numerical differences
    of the size of rounding. With the PCA output multiplied by (1 + 1e-12 x Gaussian noise), 18 to 21 of the 30
    components correlate below 0.9 with their best match in the unperturbed run, so the same seed gives other components
    on other machines (each executed copy so far has differed). The outcome is taken from the claim's seed as the
    claims file fixes it, with the spread over 20 seeds and three perturbed runs in the notes.
"""
rep(old_dev,new_dev,2)
# fig8a notes
a=s.index("  output: claim:fig8a-novel-hypothalamic-components\n  notes: "); b=s.index("  deviations:", a)
s=s[:a]+"""  output: claim:fig8a-novel-hypothalamic-components
  notes: 'DSURQE has no diagonal band label, so the basal forebrain stands for it, as the criterion says. Under
    threshold (a), 6 components have suprathreshold voxels in both the LPO and the basal forebrain (2, 6, 7, 10,
    13 and 21), and none of them is one of the three network components (24, 29 and 19). Component 2 has 125 basal
    forebrain and 3 LPO voxels of 1049, with the amygdala, piriform cortex and olfactory tubercle; component 6 has
    the most LPO voxels (12 of 679, with 45 in the basal forebrain). Under (b), 18 components meet the rule. Over
    20 seeds the count under (a) is 4 to 12, never 0, and the three perturbed runs of the claim''s seed give 7,
    8 and 7, so the outcome holds in every run. The criterion''s one-voxel rule is met by chance often: a component''s
    suprathreshold voxels placed at random meet it with probability 0.91 on average (27.3 of 30 expected), and
    each component''s own map moved by a random translation, which keeps its clustering, meets it with probability
    0.16 (4.9 of 30 expected). The 6 found are close to the second chance level, and the result says little about
    a component like the one in Figure 8a. A reader is asked whether the rule should ask for more (questions/sicardi-2026.yaml).'
"""+s[b:]
# ica notes
a=s.index("  output: claim:ica-no-sex-difference\n  notes: "); b=s.index("  deviations:", a)
s=s[:a]+"""  output: claim:ica-no-sex-difference
  notes: 'Dual regression of the 30 group maps, then per component a two-sample t test of male against female stage-2
    maps, both directions, with family-wise correction over voxels by all 792 relabelings of the 12 mice. Under
    TFCE (the deciding reading) one component-direction has a voxel at p < 0.05 (component 18, F>M, p 0.0025); the
    voxelwise maximum-t variant finds the same one. With the group ICA redone under the seed plus 1000 to 4000 (TFCE
    null from 100 relabelings), 3, 2, 6 and 2 component-directions pass, so the outcome is the same under all five
    seeds. With the claim''s seed and the PCA output perturbed by a relative 1e-12 (three runs), 3, 2 and 0 pass,
    so one of these eight runs would give reproduced. These are 60 tests each corrected only over voxels, as FSL
    dual_regression reports them: about 3 would pass by chance, and at least one would pass with probability 0.95
    if they were independent. Corrected over all 60 component-directions (a variant), the smallest p is 0.088 with
    the claim''s seed and 0.07 to 0.96 in the seven other runs, none below 0.05; in the copy the second verifier
    read (other components, same seed), two component-directions passed within components (5 and 14, M>F) and
    one passed across all 60 (p 0.008). The outcome follows the criterion, but the evidence for a sex difference
    is at chance level in this copy, on 5 males and 7 females; a reader is asked whether the criterion should correct
    across components (questions/sicardi-2026.yaml).'
"""+s[b:]
rep("""(5) Were
    the dual-regression results corrected across the 30 components? Corrected only within components, 1 of 60 component-directions
    passes here; corrected across all 60, none does.""", """(5) Were
    the dual-regression results corrected across the 30 components? Corrected only within components, 1 of 60 component-directions
    passes in this attempt's executed copy; corrected across all 60, none does (smallest p 0.088). The group ICA
    substitute gives other components on other machines, and in another copy 2 passed within components and 1 across
    all 60.""")
# round-1 responses: mark numbers as those of revision 1
rep("""      of a reader in questions/sicardi-2026.yaml.
  - claim: fig8a-novel-hypothalamic-components""", """      of a reader in questions/sicardi-2026.yaml. (The numbers are those of revision 1's run; the ICA gives other
      components on other machines, and round 2 records those of the current copy.)
  - claim: fig8a-novel-hypothalamic-components""")
rep("""      state both, and the one-voxel rule is asked of a reader in questions/sicardi-2026.yaml.
""", """      state both, and the one-voxel rule is asked of a reader in questions/sicardi-2026.yaml. (Numbers of revision
      1's run; see round 2.)
""")
rep("""      the other seeds, as the verifier found.
""", """      the other seeds, as the verifier found. (Numbers of revision 1's run; see round 2.)
""")
open(p,'w').write(s)
EOF
grep -n "2.8%\|median 2.8\|27.3\|4.7" attempts/sicardi-2026-01.yaml
```

```
Tue Dec 22 03:08:09 UTC 2026
31:    mapping c19eaf378a1adebb060b6739ecc817289efedadad34f7d1bd934d809dc46c4a4), and the helper refuses other content.
258:    suprathreshold voxels placed at random meet it with probability 0.91 on average (27.3 of 30 expected), and
295:- claim: fig4-7-wdsc
452:    fixed share), the notebook prints the map percentiles and the share above 2 (median 2.8%), and the notes say
519:      two ways (random voxels 0.91 per component; a randomly translated map 0.16, 4.7 of 30 expected), the notes
567:  - claim: fig4-7-wdsc
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/sicardi-2026.yaml'))
for c in d['claims']:
    if c['id']=='atlas-24-nuclei': print(yaml.safe_dump(c, sort_keys=False, width=120))
EOF
ls paper; grep -il "left and right\|bilateral" paper/* | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i "left and right\|bilateral\|hemisphere" paper/10.64898-2026.01.08.698542.txt | head -20; grep -n -i "median eminence\|midline" paper/10.64898-2026.01.08.698542.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1268,1278p paper/10.64898-2026.01.08.698542.txt; sed -n 170,176p paper/10.64898-2026.01.08.698542.txt; sed -n 155,160p paper/10.64898-2026.01.08.698542.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the questions file.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='questions/sicardi-2026.yaml'; s=open(p).read()
def rep(old,new):
    global s
    assert old in s, old[:50]; s=s.replace(old,new)
rep("""  why: In this attempt 1 of 60 component-directions passes under the deciding reading (component 4,
    p 0.023), which makes the claim not reproduced, while the chance of at least one pass among 60
    independent tests is 0.95. Corrected over all 60 component-directions the smallest p is 0.756,
    which would make it reproduced.""", """  why: In this attempt's executed copy 1 of 60 component-directions passes under the deciding reading
    (component 18, p 0.0025), which makes the claim not reproduced, while the chance of at least one
    pass among 60 independent tests is 0.95. Corrected over all 60 component-directions the smallest p
    is 0.088, which would make it reproduced. The attempt's ICA gives other components on other
    machines, and in another copy one component-direction passed even across all 60 (p 0.008), so a
    correction across components would decide this claim.""")
rep("""  why: The claim is reproduced here with 8 components meeting the rule, but random placement predicts
    27 of 30 and a randomly translated map 4.7 of 30. A stricter rule could make the outcome depend on
    whether one component (component 18 here, with 243 basal forebrain and 9 LPO voxels of 1405) is
    counted, and so could change it.""", """  why: The claim is reproduced here with 6 components meeting the rule (4 to 12 over 20 seeds), but
    random placement predicts 27 of 30 and a randomly translated map 4.9 of 30. A stricter rule could
    make the outcome depend on whether one component (component 2 in this attempt's executed copy, with
    125 basal forebrain and 3 LPO voxels of 1049) is counted, and so could change it.""")
s=s.replace("""# Questions from attempt sicardi-2026-01 (author revision after verifier round 1, 2026-12-21) about""",
"""# Questions from attempt sicardi-2026-01 (author revisions after verifier rounds 1 and 2, 2026-12-21 and 2026-12-22) about""")
s=s.rstrip('\n')+"""
- claim: atlas-24-nuclei
  asked: 2026-12-22
  question: The criterion reproduces the claim when the 24 nuclei have separate left and right
    labels. Four of the 24 are midline structures (the ME, MnPO, SuM and VOLT), which have one label
    each in the deposited segmentation, and this attempt therefore records the claim as partially
    reproduced. Does the paper mean that every nucleus, midline ones included, has a left and a right
    label, or only that paired nuclei were labelled by side? If the latter, should the criterion ask
    for separate labels only for the paired nuclei?
  passage: Methods, Segmentation of hypothalamic nuclei, "A numerical label and a dedicated color were
    assigned to each nucleus, distinguishing left and right nuclei in order to be able to perform
    lateralization studies later"; Results, the MnPO "on the dorsal midline" (Fig. 1a).
  why: The second verifier reported that the claim takes left and right labelled apart to cover the
    midline structures, which the paper cannot mean. With 20 paired nuclei labelled by side, the
    four midline ones single, and a 25th structure (the zona incerta) added, the outcome would be
    reproduced or partially reproduced depending on this reading.
"""
open(p,'w').write(s)
EOF
python -c "import yaml;yaml.safe_load(open('questions/sicardi-2026.yaml'))" && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd  sed -i 's/    four midline ones single, and a 25th structure (the zona incerta) added, the outcome would be\n//' questions/sicardi-2026.yaml; python - <<'EOF'
p='questions/sicardi-2026.yaml'; s=open(p).read()
old="""    four midline ones single, and a 25th structure (the zona incerta) added, the outcome would be
    reproduced or partially reproduced depending on this reading."""
assert old in s
s=s.replace(old,"""    four midline ones single, and a 25th structure (the zona incerta) added, the outcome may depend
    on this reading.""")
open(p,'w').write(s)
EOF
tail -5 questions/sicardi-2026.yaml; grep -n "^- claim:" attempts/sicardi-2026-01.yaml | awk -F': ' '{print $2}' | tr '\n' ' '
```

```
lateralization studies later"; Results, the MnPO "on the dorsal midline" (Fig. 1a).
  why: The second verifier reported that the claim takes left and right labelled apart to cover the
    midline structures, which the paper cannot mean. With 20 paired nuclei labelled by side, the
    four midline ones single, and a 25th structure (the zona incerta) added, the outcome may depend
    on this reading.
fmri-dataset-link atlas-24-nuclei fig8b-excluded-nuclei fc-no-sex-difference fig8cd-significant-connections fc-arh-vmh fc-subiculum-mpoa fc-lha-dmh fli-no-lateralization figs3-known-networks fig8a-novel-hypothalamic-components ica-no-sex-difference fig4-7-wdsc fig2b-mpn-volume fig2b-volumes-male-larger volume-no-other-dimorphism fig2c-so-volume-left fig2d-fa-female-higher md-rd-no-difference ndi-range fig2e-lpo-fa-right fig2e-pmv-fa-female fig2e-mpn-mpoa-fa-male fig2f-lpo-odi-male noddi-no-sex-difference sc-no-sex-difference fig3bc-sli-right fig3de-lha-connections arh-vmh-me-structural fig9c-gaba-male fig9c-naa-male fig9c-ins-gly-male mrs-no-other-differences mrs-serine-detected
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='attempts/sicardi-2026-01.yaml'; s=open(p).read().rstrip('\n')+'\n'
blocked = "fig4-7-wdsc fig2b-mpn-volume fig2b-volumes-male-larger volume-no-other-dimorphism fig2c-so-volume-left fig2d-fa-female-higher md-rd-no-difference ndi-range fig2e-lpo-fa-right fig2e-pmv-fa-female fig2e-mpn-mpoa-fa-male fig2f-lpo-odi-male noddi-no-sex-difference sc-no-sex-difference fig3bc-sli-right fig3de-lha-connections arh-vmh-me-structural fig9c-gaba-male fig9c-naa-male fig9c-ins-gly-male mrs-no-other-differences mrs-serine-detected".split()
ica_resp = """The ICA cannot be made the same on every machine. The notebook now shows that multiplying the PCA output
      by (1 + 1e-12 x Gaussian noise) changes 18 to 21 of the 30 components (|r| below 0.9 with their best match),
      so the statement that float64 on one BLAS thread fixed it is withdrawn from cell 46, the README, the Summary
      and the deviations. The seed cell now runs 20 seeds and three perturbed runs of the claim's seed, and the
      dual-regression seed cell adds the correction over all 60 component-directions and the perturbed runs. The
      conclusions, notes, Summary, finding 6 item (5) and the questions were rewritten from this executed copy, which
      differs again from the copy the verifier read; the component numbers are those of this copy and the notes say
      so."""
r = [
("fmri-dataset-link", True, "partially_reproduced", "Cells 3, 7 and 9 show 12 mice (7 F, 5 M), each with 2 runs x 400 frames at TR 1.5 s. Table S5 in the paper does list 6 F and 6 M for fMRI, as the notes say.", "No change."),
("atlas-24-nuclei", True, "partially_reproduced", "I now accept it. The criterion asks for 24 nuclei with separate left and right labels, and cell 18 shows 20 of the 24 with both plus the extra ZI. Claims-file issue, reported and not corrected: the claim takes \"left and right labelled apart\" to cover midline structures (ME, MnPO, SuM, VOLT). The paper cannot mean that.", "Outcome kept, and the claim is not changed. The claims-file point is added to questions/sicardi-2026.yaml as a question for a reader, citing the Methods passage on left and right labels."),
("fig8b-excluded-nuclei", True, "partially_reproduced", "Cell 21 shows 5 of the 6 excluded nuclei below 6 voxels, and 4 of the 18 retained nuclei also below 6.", "No change."),
("fc-no-sex-difference", True, "reproduced", "Agree, with little power. Cell 26, smallest BH p 0.675; the floor of 264 pairs is shown, and 12 reach it.", "No change to the outcome. The notes' 2 of 9600 frames is corrected to 2 of 9576, as cell 13 prints."),
("fig8cd-significant-connections", True, "reproduced", "Agree, under reading (b) only. Cell 30, 59 of 153 (8c) and 120 of 2556 (8d) under (b); reading (a) gives 0 for 8d; the t-test variant gives 42 and 13.", "No change."),
("fc-arh-vmh", True, "reproduced", "Agree on the deposited placement. Cell 34. The atlas-shift variant makes it not significant (cell 44), and the notes say so. The reproduced outcome depends on the atlas placement; the README row \"Reproduced\" carries no caveat, though the Summary does.", "Outcome kept. The README row now reads \"Reproduced (not with the atlas moved one voxel on z)\"."),
("fc-subiculum-mpoa", True, "not_reproduced", "Agree. Cell 36.", "No change."),
("fc-lha-dmh", True, "not_reproduced", "Agree. Cell 38.", "No change."),
("fli-no-lateralization", True, "reproduced", "Agree, with little power. Cell 41.", "No change."),
("figs3-known-networks", True, "partially_reproduced", "Agree on the main seed. Cell 48 finds 3 of 4 networks. But cell 50 shows all four other seeds finding 4 of 4, so the outcome depends more on the seed than the record says. The text's components (default mode 16, hippocampus 11, lateral cortex 0), seed counts (3, 3, 4 and 3), component 16 with 575 of 1109, 24 of 30 named after the lateral cortex and median 2.8% do not match cells 47, 48 and 50 (components 7, 13 and 26; 4, 4, 4 and 4; component 7 with 579 of 1092; 23; 0.027). figs3 reaches 4 of 4 networks under 4 of the 5 seeds.", ica_resp + """ Outcome kept on the claim's seed, which in this copy finds 3 of 4 (components 24, 29 and 19, no hypothalamic
      one). Over 20 seeds 10 find all four and 10 find three, and two of the three perturbed runs find four; the
      notes give this spread and keep seed_sensitive. No change of outcome is proposed, as the claim's seed gives
      the partial outcome here and the spread over seeds is even."""),
("fig8a-novel-hypothalamic-components", True, "reproduced", "Agree. Cell 49 has 10 qualifying components, and the rule is weak. The text's eight components, the four network components (8, 12, 13, 14, 18, 20, 22, 26), component 18 with 243 basal forebrain and 9 LPO voxels of 1405 (in cell 49 component 18 has LPO 4 and BF 1 of 881; the component described is component 0, LPO 8, BF 229 of 1406), 4.7 of 30 and 27.3 do not match cell 49 (10 found, 4.8 and 27.2).", ica_resp + """ Outcome kept. In this copy 6 components meet the rule under (a) (component 2 is the one most like Figure 8a),
      4.9 are expected from randomly translated maps, and every one of 20 seeds and three perturbed runs gives 4 or
      more."""),
("ica-no-sex-difference", True, "not_reproduced", "Agree; the outputs support it more strongly than the notes do. Cell 55 shows two component-directions, component 5 M>F (p 0.0013) and component 14 M>F (p 0.0063), and the voxelwise test finds the same two; cell 56 prints 2, 2, 2 and 2 for the other seeds; corrected over all 60, cell 55 prints 0.008 with 1 below 0.05, so the outcome is no longer at chance level, though on a Python substitute with 5 vs 7 mice. The float64-on-one-thread fix did not make the ICA reproducible across machines, and the conclusions describe a run that is not the one deposited.", ica_resp + """ Outcome kept. In this copy one component-direction passes (component 18, F>M, p 0.0025) and none passes the
      correction over all 60 (smallest p 0.088); the four other seeds give 3, 2, 6 and 2 and the three perturbed runs
      3, 2 and 0, so seven of eight runs give not reproduced. The notes say that the copy the verifier read had one
      component-direction passing even across all 60, and the question to a reader now says that this correction
      would decide the claim. No change of outcome is proposed."""),
]
r += [(c, True, "blocked", "The 22 blocked claims, agree.", "No change.") for c in blocked]
def q(t):
    return "'" + t.replace("'", "''") + "'"
import textwrap
def wrap(key, t, ind):
    body = q(t) if (': ' in t or t.startswith(('"',"'")) or ' #' in t) else t
    lines = textwrap.wrap(body, 112 - ind, break_long_words=False, break_on_hyphens=False)
    return f"{' '*ind}{key}: " + ("\n" + ' '*(ind+2)).join(lines) + "\n"
out = """- date: '2026-12-22'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
"""
out += wrap("reviewed", "Round 2. The full executed notebook of revision 1 as the workflow re-ran it, with the conclusions and the summary, the helper module, the claims file and the attempt record, with the paper. Report in transcripts/sicardi-2026/verifier-2-report.md; cell numbers in the reasons are 0-based indices into that notebook, counting markdown cells. No finding is rated critical, and the verifier said none should be: finding 1 (subject count, major) is shown by cell 9 and rated right, findings 2 to 4 (minor) are rated appropriately, and the sanity output of finding 2 shows the 24 motion-table columns. Points without a claim of their own, with the response. Cell 16 said the contrast measure cannot tell an offset of this size from the shape of the ventricles, which no output shows; the sentence is removed. The Summary and the fc notes said 2 of 9600 frames where cell 13 says 2 of 9576; corrected. The README said about 43 minutes where cell 59 printed 46.2; it now says about 40, from this run (38.1 min), and entry.yaml 39. Section C (no TFCE comparison with FSL randomise, no Melodic maps, the sex of female51 and female52 cannot be checked) stays open, as FSL cannot be installed in the entry's environment and the files do not record sex.", 2)
out += "  results:\n"
for c, ag, oc, reason, resp in r:
    out += f"  - claim: {c}\n    agrees: {'true' if ag else 'false'}\n    outcome: {oc}\n"
    out += wrap("reason", reason, 4)
    if resp.startswith("The ICA"):
        out += "    response: " + resp.replace("\n      ", " ") .replace("  ", " ") + "\n"
    else:
        out += wrap("response", resp, 4)
open(p,'w').write(s+out)
EOF
python - <<'EOF'
import yaml
d=yaml.safe_load(open('attempts/sicardi-2026-01.yaml'))
v=d['verifications'][-1]; print(len(v['results'])); print(v['results'][9]['response'][:300])
EOF
```

```
34
The ICA cannot be made the same on every machine. The notebook now shows that multiplying the PCA output by (1 + 1e-12 x Gaussian noise) changes 18 to 21 of the 30 components (|r| below 0.9 with their best match), so the statement that float64 on one BLAS thread fixed it is withdrawn from cell 46, t
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import textwrap,re
p='attempts/sicardi-2026-01.yaml'; L=open(p).read().split('\n')
out=[]
for l in L:
    if l.startswith('    response: The ICA') and len(l)>116:
        body=l[len('    response: '):]
        assert ': ' not in body, body
        w=textwrap.wrap(body, 108, break_long_words=False, break_on_hyphens=False)
        out.append('    response: '+w[0]); out += ['      '+x for x in w[1:]]
    else: out.append(l)
open(p,'w').write('\n'.join(out))
print(max(len(l) for l in out))
EOF
date -u; python tools/entry.py check entries/sicardi-2026 2>&1 | tail -20
```

```
153
Tue Dec 22 03:09:22 UTC 2026
0 error(s)
```

**Agent calls Bash**

```bash
cd  ls tools; python tools/entry.py --help 2>&1 | head -20
```

```
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
build_zenodo_targets.py
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd  timeout 120 python tools/entry.py run entries/sicardi-2026 2>&1 | tail -3; git status --short
```

```
pass  reproduce_sicardi_2026.ipynb  (2295 s, reused)
reused the executed copies of 2026-12-22 03:07 UTC: nothing the run reads has changed since (hash 1713b76c6bfe). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/sicardi-2026-01.yaml
 M entries/sicardi-2026/README.md
 M entries/sicardi-2026/entry.yaml
 M entries/sicardi-2026/reproduce_sicardi_2026.ipynb
 M questions/sicardi-2026.yaml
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
?? scripts
```

**Agent calls Bash**

```bash
cd  ls -la .bash_profile .bashrc .gitconfig .mcp.json .profile .ripgreprc .zprofile .zshrc scripts .idea .vscode 2>&1 | head -30
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 01:21 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 01:21 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 01:21 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 01:21 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 01:21 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 01:21 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 01:21 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 01:21 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 01:21 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 01:21 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 01:21 scripts
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/sicardi-2026/reproduce_sicardi_2026.ipynb'
nb=json.load(open(p))
s=''.join(nb['cells'][52]['source'])
old="""With the claim's seed and the data perturbed at the size of rounding, two
of the three runs find all four under (a)."""
assert old in s
s=s.replace(old,"""With the claim's seed and the PCA output perturbed at the size of
rounding, two of the three runs find all four under (a).""")
lines=s.split('\n'); nb['cells'][52]['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
date -u; timeout 6000 python tools/entry.py all entries/sicardi-2026 > $TMPDIR/dev/run3.log 2>&1; echo exit $?; date -u; tail -2 $TMPDIR/dev/run3.log
```

```
Tue Dec 22 03:09:47 UTC 2026
exit 0
Tue Dec 22 03:47:36 UTC 2026
0 error(s)
pass  reproduce_sicardi_2026.ipynb  (2257 s)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/sicardi-2026/reproduce_sicardi_2026.ipynb'))
def out(i): return '\n'.join(''.join(o.get('text','')) for o in nb['cells'][i].get('outputs',[]) if 'text' in o)
print(out(48).split('\n')[1]); print(out(49).split('\n')[2]); 
o=out(50); print(o[o.index('networks found under one'):o.index('networks found under one')+200])
print([l for l in out(50).split('\n') if l.startswith('perturbation')])
print(out(55).split('\n')[-4:]); print([l[:90] for l in out(56).split('\n') if l.strip()]); print(out(59))
EOF
```

```
threshold (a), the four groups: networks found 3 of 4: {'default mode': 24, 'hippocampus': 29, 'lateral cortex': 19}
threshold (a): components with LPO and basal forebrain voxels: [2, 6, 7, 10, 13, 21]; not one of the four networks: [2, 6, 7, 10, 13, 21]
networks found under one reading (the criterion's best of a and b), number of seeds of 20: {3: 10, 4: 10}
networks found under (a): {3: 10, 4: 10} ; under (b): {2: 1, 3: 19}
fig8a components under (a)
['perturbation 0: |r| of the 30 components with their best match in the unperturbed run, min 0.39, median 0.80, below 0.9: 21; networks (a) 4, (b) 3; fig8a components (a) 7', 'perturbation 1: |r| of the 30 components with their best match in the unperturbed run, min 0.40, median 0.85, below 0.9: 18; networks (a) 3, (b) 3; fig8a components (a) 8', 'perturbation 2: |r| of the 30 components with their best match in the unperturbed run, min 0.20, median 0.77, below 0.9: 20; networks (a) 4, (b) 3; fig8a components (a) 7']
['smallest TFCE FWE p: 0.0025; smallest voxelwise FWE p: 0.0025', 'expected under no sex difference: 60 x 0.05 = 3 component-directions; P(at least 1 of 60) = 0.95 if the 60 tests were independent', 'corrected over all 60 component-directions: smallest p 0.088; below 0.05: 0', '']
['main seed: TFCE FWE p<0.05 in 1 component-directions; voxelwise 1', 'seed 1194361463: TFCE FWE p<0.05 (100 relabelings) in 3 component-directions, smallest p 0', 'seed 1194362463: TFCE FWE p<0.05 (100 relabelings) in 2 component-directions, smallest p 0', 'seed 1194363463: TFCE FWE p<0.05 (100 relabelings) in 6 component-directions, smallest p 0', 'seed 1194364463: TFCE FWE p<0.05 (100 relabelings) in 2 component-directions, smallest p 0', "claim's seed, perturbation 0: TFCE FWE p<0.05 (100 relabelings) in 3 component-directions,", "claim's seed, perturbation 1: TFCE FWE p<0.05 (100 relabelings) in 2 component-directions,", "claim's seed, perturbation 2: TFCE FWE p<0.05 (100 relabelings) in 0 component-directions,"]
notebook ru
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "38.1 min" attempts/sicardi-2026-01.yaml; sed -i 's/from this run (38\.1 min)/from this run (37.5 min)/' attempts/sicardi-2026-01.yaml; grep -c "37.5 min" attempts/sicardi-2026-01.yaml; python tools/entry.py check entries/sicardi-2026 2>&1 | tail -2; date -u
```

```
721:    says about 40, from this run (38.1 min), and entry.yaml 39. Section C (no TFCE comparison with FSL randomise,
1
0 error(s)
Tue Dec 22 03:47:49 UTC 2026
```

**Agent calls Bash**

```bash
cd  git diff -U0 | grep "^+" | grep -n -i "—\|rather" | head
```

```
(Bash completed with no output)
```

**Agent**

No outcome changed and I proposed no changes. The ICA numbers in the text now match a fresh run; the entry re-ran cleanly (37.5 min) and `entry.py check` reports 0 errors.

**The main point: the group ICA cannot be made the same on every machine.** I tested this directly. Multiplying the PCA output by (1 + 1e-12 × Gaussian noise), about the size of rounding, changes 18 to 21 of the 30 components (each correlates below 0.9 with its best match in the unperturbed run). The earlier fix (float64 on one BLAS thread) does not prevent this, so I withdrew that claim from cell 46, the README, the Summary and the deviations. On one machine the result is repeatable: three runs here gave the same numbers. In their place:
- The seed cell now runs 20 seeds plus three perturbed runs of the claim's seed.
- The dual-regression cell adds the correction over all 60 component-directions, and the perturbed runs.
- The conclusions say the component numbers belong to this executed copy only.

**ICA outcomes, rewritten from this run's outputs:**
- **figs3-known-networks** stays partially reproduced. The claim's seed finds 3 of 4 networks and no hypothalamic one. Over 20 seeds it is an even split: 10 find all four, 10 find three. Two of the three perturbed runs find four.
- **fig8a-novel-hypothalamic-components** stays reproduced. Six components meet the rule here, and every seed and perturbed run gives 4 or more. But randomly moved maps would meet it 4.9 times by chance, so six is close to chance.
- **ica-no-sex-difference** stays not reproduced. One component-direction passes here (component 18, F>M, p 0.0025), and none passes the correction across all 60 (smallest p 0.088). Seven of the eight seed and perturbed runs give the same outcome. One perturbed run finds no difference, which would make it reproduced; the notes say so. They also say that in the copy the verifier read, one difference survived the correction across all 60.

**Other corrections:**
- **Cell 16:** removed the sentence no output supported.
- **Frame count:** "2 of 9600 frames" is now "2 of 9576", as cell 13 prints.
- **Runtime:** the README now says about 40 minutes, and `entry.yaml` says 39.
- **README:** the fc-arh-vmh row now notes that the result does not hold with the atlas moved one voxel on z.
- **Finding 6, item (5):** rewritten from this run's numbers.
- **Round-1 responses:** the ICA ones now say their numbers came from revision 1's run.

**Questions file:** I added the verifier's point on atlas-24-nuclei as a question for a reader: four midline nuclei (ME, MnPO, SuM, VOLT) have one label each, and the paper cannot mean they should have two. The claim is unchanged. I also updated the numbers in the two existing questions.

**Record:** round 2 is under `verifications`, with all 34 claims (the verifier agreed with every outcome), its reasons in its words and my responses. No finding is rated critical and the verifier said none should be, so the round has no `findings` list.

**Not done:** the verifier's section C is still open. There is no comparison with FSL randomise and no Melodic maps, because FSL cannot be installed in the entry's environment. The sex of the mice named female51 and female52 cannot be checked, because the files do not record sex.

If the workflow re-runs the notebook on another machine, the ICA numbers will change again. The text says so and gives the spread across runs for each ICA claim.

## End of run

55 turns, 136 minutes, $3.25 at API prices, result: success.
