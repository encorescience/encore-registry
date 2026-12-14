# wang-2025 · reconcile · run 49139738025

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; grep -n "^#" docs/protocol.md | head -80
```

```
Sun Dec 13 17:28:56 UTC 2026
1:# Protocol for an attempt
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
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,42p docs/protocol.md; sed -n 483,766p docs/protocol.md
```

```
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts/ | grep wang; ls entries/wang-2025 earlier-entry; cat attempts/wang-2025-01.yaml; cat attempts/wang-2025-02.yaml
```

```
<persisted-output>
Output too large (230.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/66cd567c-ce0e-42b3-8654-a821fdcaf2c8/tool-results/bbsge45sa.txt

Preview (first 2KB):
wang-2019-01.yaml
wang-2021-01.yaml
wang-2024-01.yaml
wang-2025-01.yaml
wang-2025-02.yaml
earlier-entry:
README.md
entry.yaml
mapvideo.py
reproduce_wang_2025.ipynb
requirements.in
requirements.lock.txt

entries/wang-2025:
README.md
entry.yaml
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
for n in ['01','02']:
    d=yaml.safe_load(open(f'attempts/wang-2025-{n}.yaml'))
    print('=====',n, list(d.keys()))
    print(d['provenance'])
    for o in d['outcomes']:
        print(o['claim'], o['outcome'], o.get('blocked_by',''), 'measured=',o.get('measured'))
    for i,f in enumerate(d.get('findings',[]),1):
        print('--F',i, {k:v for k,v in f.items() if k!='statement'})
        print('   ', f.get('statement'))
EOF
```

```
===== 01 ['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications']
{'kind': 'agent', 'accountable': {'name': 'CatalystNeuro'}, 'agent': {'harness': 'Claude Code', 'model': 'claude-opus-5-5', 'protocol': 'pilot-18'}, 'runner': {'platform': 'GitHub Actions', 'url': 'https://github.com/catalystneuro/encore/actions/runs/44785187177'}}
link-authors-deposit reproduced  measured= None
data-scale reproduced  measured= [154948, 13]
fig2b-medulla-vs-midbrain blocked data_missing measured= None
fig2b-area-ordering blocked data_missing measured= None
edfig3-epochs blocked data_missing measured= None
fig2e-method-improvement blocked data_missing measured= None
fig2-ordering-across-methods blocked data_missing measured= None
edfig1-reliable-unpredicted blocked data_missing measured= None
fig3-thalamus-nonuniform blocked data_missing measured= None
fig3e-nearest-neighbor blocked data_missing measured= None
fig3f-thalamic-nuclei blocked data_missing measured= None
thalamus-ev-not-rate blocked data_missing measured= None
supfig2-noise-injection blocked data_missing measured= None
fig4b-medulla-leads blocked data_missing measured= None
edfig6-offset-ev-correlation blocked data_missing measured= None
fig5a-somatosensory-vs-alm blocked data_missing measured= None
fig5b-po-vs-vm blocked data_missing measured= None
fig5c-pretectal-vs-scm blocked data_missing measured= None
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
tools/blind.sh audit wang-2025 2>&1 | head -100
```

```
transcripts/wang-2025/author-revise-1.md:105:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/wang-2025/author-revise-2.md:78:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/wang-2025/author.md:52:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/wang-2025/author.md:187:Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).
transcripts/wang-2025/author.md:2922:                "runner": {"platform": "GitHub Actions", "url": "https://github.com/encorescience/encore-registry/actions/runs/49083362959"}},
```

**Agent calls Bash**

```bash
ls transcripts/wang-2025/; sed -n 95,110p transcripts/wang-2025/author-revise-1.md; sed -n 180,190p transcripts/wang-2025/author.md; sed -n 2910,2930p transcripts/wang-2025/author.md
```

````
attempt-01
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
[... 39 more lines not kept]
````

**Agent**

Blind audit hits are all benign (protocol's pilot-notes link, the README's description, the attempt's own runner URL). A quick extra grep to be sure:

**Agent calls Bash**

```bash
cd transcripts/wang-2025; grep -n -E "wang-2025-01|attempts/wang|earlier attempt|git log|pilot-notes.md" author.md author-revise-1.md author-revise-2.md | grep -v "^.*:9	" | head -20
```

```
author.md:2714: "content": "# Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025) from dandiset 000363\n\nTests the findings of [Wang et al. (2025)](https://doi.org/10.1038/s41593-025-02114-x) that can be\ntested on [DANDI:000363](https://dandiarchive.org/dandiset/000363/0.230822.0128), the Mesoscale\nActivity Map Dataset, at the version the paper cites (0.230822.0128). That version holds the\nNeuropixels units, the trials and the DeepLabCut jaw, nose and tongue tracking of 174 sessions from\n28 mice, but no video. The paper's main analyses predict activity and choice from an autoencoder\nembedding of the raw video, or from networks trained end to end on it. The newest version\n(0.231012.2129) has video for only 34 of the paper's 106 sessions, so those analyses are blocked.\n\n| Claim | Outcome |\n|---|---|\n| The authors' processed-data deposit links to the dataset (areas and sessions) | Reproduced |\n| More than 50,000 neurons in more than a dozen structures | Reproduced (rests on an assumption about the unit label) |\n| Choice decoding from the jaw and nose markers clusters by mouse (Fig. 6e) | Partially reproduced |\n| The 27 claims on the video embedding or end-to-end networks (Figs. 2 to 7, Extended Data, Supplementary) | Blocked: data missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nLabels come from the authors' Zenodo deposit (doi:10.5281/zenodo.16740783): the paper's grouping of\nCCF names into areas, the names of its 106 sessions, and the Allen hierarchy table. Every\nmeasurement comes from the dataset.\n\nChecks made on the data (in the notebook): the counts of subjects, sessions, trials, units and tracking\nseries; the CCF coordinates; the 3.4 ms frame interval of the tracking; that the tracking shares the\ntrial clock (tongue visibility rises at the go cue in all 106 sessions, and not with the go cue\nshifted 1 s); and, on
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/wang-2025; sed -n 124,135p author-revise-1.md; sed -n 96,104p author-revise-2.md
```

````
```

```
wang-2019-01.yaml
wang-2021-01.yaml
wang-2024-01.yaml
wang-2025-02.yaml
entries/wang-2025:
total 172
drwxr-xr-x   2 runner runner  4096 Dec 13 11:19 .
drwxr-xr-x 428 runner runner 20480 Dec 13 11:19 ..
-rw-r--r--   1 runner runner  3025 Dec 13 11:19 README.md
ls attempts | grep wang-2025; wc -l attempts/wang-2025-02.yaml entries/wang-2025/*; cat entries/wang-2025/entry.yaml entries/wang-2025/README.md
```

```
wang-2025-02.yaml
   842 attempts/wang-2025-02.yaml
    47 entries/wang-2025/README.md
    26 entries/wang-2025/entry.yaml
[... 1 more lines not kept]
````

**Agent**

Author was blind (wang-2025-01 absent from the checkout in every run). Now the earlier findings that 02 did not report (1, 2, 3, 5, 7). Let me see how the earlier attempt showed them.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('earlier-entry/reproduce_wang_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    src=''.join(c['source'])
    print(i,c['cell_type'],tags, src[:150].replace('\n',' | '))
EOF
grep -n "^def \|^[A-Z_]* = " earlier-entry/mapvideo.py; cat earlier-entry/entry.yaml
```

```
0 markdown [] # Reproducing Wang et al. (2025) from DANDI:000363 |  | Paper. Wang ZA, Kurgyis B, Chen S, Kang B, Chen F, Liu Y, Liu D, Svoboda K, Li N, Druckmann S | (202
1 code [] import os | os.environ["OMP_NUM_THREADS"] = "1" | os.environ["OPENBLAS_NUM_THREADS"] = "1" | os.environ["MKL_NUM_THREADS"] = "1" | import collections | import j
2 markdown [] ## Data check |  | Each check of the metadata against the values is stated under its output.
3 code ['sanity'] info = pd.DataFrame([{ |     "path": s["path"], "key": s["key"], "subject": s["subject"], "mouse": s["key"].split("_")[0], |     "units": len(s["units"]["
4 markdown [] All 174 sessions have the three side-camera markers. The trial table has 28 subjects, as the paper's | Methods state (28 mice); the files' `subject/desc
5 code ['sanity'] # Duplicate recordings: identical trial start times, spike times or jaw traces in two files. | for col in ["fp_trials", "fp_spikes", "fp_jaw"]: |     dup 
6 code ['sanity'] # Marker frames and their clock. | print("Marker frame interval (ms): median over sessions", np.round(info.frame_dt_ms.median(), 4), |       "; range", np
7 markdown [] The marker timestamps advance by exactly 3.4 ms within a trial, a frame rate of 294 Hz where | the Methods say 300 Hz; the video is recorded per trial (
8 code ['sanity'] # Clock check: the tongue (DeepLabCut likelihood > 0.9) against the trial table's go cue and the | # lick events, true and shifted in time. | rel = np.arr
9 markdown [] In most sessions the tongue appears only after the go cue of the trial table, and it is visible at | nearly every lick event, while lick times shifted b
10 code ['sanity'] # Sessions where the check fails: scan the shift of the lick times from -1 to 1 s. | flag = info.assign(contrast=post - pre, at_licks=lk[0.0].values) | fl
11 code [] # The frame spacing of the flagged sessions, without the licks: frames per trial video against trial | # duration, in every session of the two mice; and
12 markdown [] In se
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,160p earlier-entry/mapvideo.py
```

```
"""Loading and measures for Wang et al. (2025) on DANDI:000363 (Mesoscale Activity Map).

Streams NWB files from the archive; nothing is written to disk.

Where each parameter comes from:
- DANDI version 0.230822.0128: the version the paper cites (ref. 30's DANDI DOI
  10.48324/dandi.000363/0.230822.0128).
- Trial exclusions (photoinhibition, free water, early licks, no response): Methods,
  "Trial selection and cross-validation". Correct trials only, 20-fold stratified
  cross-validation for behavioural prediction: same passage.
- Delay epoch -1.2 to 0 s from the go cue: claims file opening comment (the code's epochs).
- Marker outliers by a five-sigma threshold on frame-to-frame velocity, imputed from nearby
  frames: Methods, "Neural recording and video" paragraph ("We identified outliers by a
  five-sigma threshold on velocity across frames and imputed outliers from nearby frames").
  Linear interpolation is the imputation used here, a standard choice (the Methods say other
  imputations did not change the results).
- Five-frame feature window t-6.8 to t+6.8 ms: claims file, fig6a-choice-from-video reading (a)
  (Methods, Prediction of neural activity); single frame is reading (b).
- L2 logistic regression with the penalty chosen by nested 5-fold cross-validation from
  C in 0.01, 0.1, 1, 10, 100: claims file, fig6a reading of the decoder and the grid of
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 335,460p earlier-entry/mapvideo.py; sed -n 489,560p earlier-entry/mapvideo.py
```

```
def tongue_filled(f, ts_cut=0.9):
    """Tongue position, outliers cleaned among the visible frames, and set to its mean value
    while not visible (likelihood <= 0.9; Methods)."""
    xy, ts, lk = load_marker(f, "Tongue")
    xy = xy.astype(float)
    vis = lk > ts_cut
    out = np.empty_like(xy)
    if vis.sum() > 10:
        cv, _ = clean_marker(xy[vis], ts[vis])
        out[vis] = cv
        out[~vis] = cv.mean(0)
    else:
        out[:] = 0.0
    return out, ts


def session_summary(asset, seed, seed_resp=None):
    """Everything the notebook uses from one session, read in one pass.
    seed: the fig6e claim's seed for the delay-epoch choice decoders; they are also run under
    seed + 1000 ... 4000 (reading (a) only) for the seed check. seed_resp: the seed of
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/wang-2025/entry.yaml; grep -n "^def \|^[A-Z_]* = " entries/wang-2025/map_video.py; cat entries/wang-2025/requirements.in; ls executed/wang-2025/ 2>/dev/null
```

```
Exit code 2
schema_version: 1
name: wang-2025
type: reproduction
title: Movement encoding across the brain from the Mesoscale Activity Map (Wang et al. 2025)
description: Tests the findings of Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li and Druckmann
  (2025) that can be tested on dandiset 000363 at the version the paper cites (0.230822.0128), which
  holds the Neuropixels units, trials and DeepLabCut jaw, nose and tongue tracking of 174 sessions
  from 28 mice, but no video. It links the authors' processed-data deposit to the dataset, counts the
  units and structures, and decodes choice from the jaw and nose markers to test the mouse-specific
  clustering of Fig. 6e. The analyses that rest on the autoencoder embedding or end-to-end networks
  of the raw video are blocked; the newest version has video for 34 of the paper's 106 sessions.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_wang_2025.ipynb
  title: Reproducing Wang et al. (2025) from dandiset 000363
  runtime_minutes: 45
helpers:
- map_video.py
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 86,215p entries/wang-2025/map_video.py; sed -n 395,418p entries/wang-2025/map_video.py
```

```
# ---------------------------------------------------------------- archive access
@lru_cache(maxsize=None)
def list_assets(version: str = VERSION) -> list[dict]:
    """All assets of a version: path, size, asset_id."""
    out, url = [], f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=200"
    while url:
        d = requests.get(url, timeout=60).json()
        out += d["results"]
        url = d.get("next")
    return sorted(out, key=lambda a: a["path"])


def s3_url(asset_id: str) -> str:
    r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60)
    return r.url


def open_nwb(asset: dict) -> h5py.File:
    """Stream one NWB file (h5py over remfile; nothing is downloaded to disk)."""
    return h5py.File(remfile.File(s3_url(asset["asset_id"])), "r")
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/wang-2025/reproduce_wang_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    src=''.join(c['source'])
    print(i,c['cell_type'],tags, src[:200].replace('\n',' | '))
EOF
```

```
0 markdown [] # Wang et al. (2025) on DANDI:000363 |  | Paper. Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide analysis reveals movement encoding structured across and within brai
1 code [] import os, io, json, re, time, zlib, zipfile, pickle, pickletools, resource, collections, warnings | os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1") | war
2 markdown [] ## Data check |  | Every session's metadata, units table columns (classification, quality, annotation, rate, probe target), trial table and tracking series are read from the 174 files of the pinned versio
3 code [] assets = mv.list_assets(mv.VERSION) | with ThreadPoolExecutor(8) as ex: |     metas = list(ex.map(mv.session_meta, assets)) | for m in metas: |     m["name"] = mv.session_name(m) | print(f"read {len(metas)} fil
4 code ['sanity'] print("files", len(assets), "| total size %.1f GB" % (sum(a['size'] for a in assets) / 1e9)) | print("subjects (subject_id)", len({m['subject_id'] for m in metas}), "| mice (subject description)", len({
5 markdown [] Checks of the description against the values, stated: |  | - 28 subjects and 174 sessions; the subject descriptions hold the authors' mouse names (SC011 to SC067), which the session identifiers repeat (`S
6 code ['decoder-check'] # check of the decoder helpers on synthetic data (fit_logistic against scikit-learn, _auc against roc_auc_score, chance level) | from sklearn.linear_model import LogisticRegression | from sklearn.metrics 
7 markdown [] ## Video: what the dataset holds |  | The paper's embedding and end-to-end analyses (Figs. 2 to 7) start from the raw side-view video. The pinned version has none. The newest version, 0.231012.2129, adds 
8 code [] # authors' deposit (Zenodo), read by range requests; the pickle is checked to reference numpy only | dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT)) | area2anno = json.loads(dep.read("area2anno.jso
9 code ['finding-video
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/wang-2025/reproduce_wang_2025.ipynb'))
for i in (1,3,8,14,24):
    print('----',i); print(''.join(nb['cells'][i]['source']))
print(nb['metadata'])
EOF
```

```
---- 1
import os, io, json, re, time, zlib, zipfile, pickle, pickletools, resource, collections, warnings
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import numpy as np, pandas as pd, remfile
from scipy import stats
import matplotlib.pyplot as plt
import map_video as mv

PAPER = "wang-2025"
def seed_of(claim): return zlib.crc32(f"{PAPER}/{claim}".encode())
T0 = time.time()
print("dataset", mv.DANDISET, "version", mv.VERSION, "| video version read for timing only:", mv.VIDEO_VERSION)
---- 3
assets = mv.list_assets(mv.VERSION)
with ThreadPoolExecutor(8) as ex:
    metas = list(ex.map(mv.session_meta, assets))
for m in metas:
    m["name"] = mv.session_name(m)
[... 46 more lines not kept]
```

**Agent**

Checking the earlier findings 02 did not report (1, 2, 3, 5, 7) needs a new notebook. First, timing a read of one session's tracking:

**Agent calls Bash**

```bash
cd entries/wang-2025; ls ../../.venv* ../../venv 2>/dev/null | head -3; which python; time python - <<'EOF'
import time, numpy as np, map_video as mv
a=mv.list_assets(mv.VERSION)
print(len(a)); print([x['path'] for x in a if 'sub-440959' in x['path']])
t=time.time()
x=[x for x in a if 'sub-440959' in x['path']][0]
f=mv.open_nwb(x)
g=f["acquisition/BehavioralTimeSeries/Camera0_side_TongueTracking"]
print(g["data"].shape, g["data"].chunks, g["timestamps"].chunks)
ts=g["timestamps"][:]; print(time.time()-t)
lk=g["data"][:,2]; print(time.time()-t)
print(list(f["acquisition/BehavioralEvents"].keys()))
EOF
```

```
Exit code 1
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'

real	0m0.022s
user	0m0.018s
sys	0m0.004s
```

**Agent calls Bash**

```bash
cd  sed -n 1,60p tools/entry.py | head -80; ls ~/.cache 2>/dev/null; ls executed 2>/dev/null | head
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd  uv venv -q -p 3.13 $TMPDIR/venv && uv pip install -q -p $TMPDIR/venv/bin/python -r entries/wang-2025/requirements.lock.txt && echo ok; date -u
```

```
ok
Sun Dec 13 17:30:06 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/wang-2025; time $TMPDIR/venv/bin/python - <<'EOF'
import time, numpy as np, map_video as mv
a=mv.list_assets(mv.VERSION)
print(len(a)); print([x['path'] for x in a if 'sub-440959' in x['path']])
t=time.time()
x=[x for x in a if 'sub-440959' in x['path']][0]
f=mv.open_nwb(x)
g=f["acquisition/BehavioralTimeSeries/Camera0_side_TongueTracking"]
print(g["data"].shape, g["data"].chunks, g["timestamps"].chunks)
ts=g["timestamps"][:]; print(time.time()-t)
lk=g["data"][:,2]; print(time.time()-t)
print(list(f["acquisition/BehavioralEvents"].keys()))
print(f["general/subject/description"][()], f["session_start_time"][()])
EOF
```

```
174
['sub-440959/sub-440959_ses-20190219T121506_behavior+ecephys+ogen.nwb', 'sub-440959/sub-440959_ses-20190220T134256_behavior+ecephys+ogen.nwb', 'sub-440959/sub-440959_ses-20190221T140717_behavior+ecephys+ogen.nwb', 'sub-440959/sub-440959_ses-20190222T130111_behavior+ecephys.nwb', 'sub-440959/sub-440959_ses-20190223T173853_behavior+ecephys+ogen.nwb', 'sub-440959/sub-440959_ses-20190224T133648_behavior+ecephys+ogen.nwb', 'sub-440959/sub-440959_ses-20190225T142613_behavior+ecephys+ogen.nwb', 'sub-440959/sub-440959_ses-20190226T140636_behavior+ecephys+ogen.nwb']
(791592, 3) None None
1.6799449920654297
4.864263534545898
['delay_start_times', 'delay_stop_times', 'go_start_times', 'go_stop_times', 'left_lick_times', 'photostim_start_times', 'photostim_stop_times', 'presample_start_times', 'presample_stop_times', 'right_lick_times', 'sample_start_times', 'sample_stop_times', 'trialend_start_times', 'trialend_stop_times']
b'SC011' b'2019-02-19T12:15:06-06:00'

real	0m5.969s
user	0m3.681s
sys	0m0.111s
```

**Agent**

Reading is cheap (~5 s per session), so the new notebook can scan all 174 sessions. Running the scan as a script first to get the numbers:

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cat > $TMPDIR/w/scan.py <<'EOF'
import numpy as np, map_video as mv

FRAME = 0.0034   # the step of the marker timestamps within a trial video, as the earlier finding states it


def _str(a):
    return [mv._s(x) for x in a]


def at_licks(ts, vis, licks, tol):
    """Fraction of lick events with the tongue visible (likelihood > 0.9) within one frame."""
    k = np.clip(np.searchsorted(ts, licks), 1, len(ts) - 2)
    ok = np.abs(ts[k] - licks) < tol
    return float(np.mean(vis[k[ok]] | vis[k[ok] - 1] | vis[k[ok] + 1])) if ok.any() else np.nan


def scan(asset):
    f = mv.open_nwb(asset)
    mouse = mv._s(f["general/subject/description"][()])
    st0 = mv._s(f["session_start_time"][()])
    name = f"{mouse}_{st0[5:7]}{st0[8:10]}{st0[2:4]}"
    t = f["intervals/trials"]
    tr = {c: (_str(t[c][:]) if t[c].dtype == object else t[c][:].tolist())
          for c in ("start_time", "stop_time", "outcome", "early_lick", "photostim_onset", "free_water", "auto_water")}
    start, stop = np.array(tr["start_time"]), np.array(tr["stop_time"])
    go = mv.go_cues(f, tr)
    g = f["acquisition/BehavioralTimeSeries/Camera0_side_TongueTracking"]
    ts, lk = g["timestamps"][:], g["data"][:, 2]
    licks = np.sort(np.concatenate([f[f"acquisition/BehavioralEvents/{s}_lick_times/timestamps"][:]
                                    for s in ("left", "right")]))
    f.close()
    vis = lk > 0.9
    d = np.diff(ts)
    within = d[d <= 0.01]
    gaps = np.where(d > 0.01)[0]
    s, e = np.r_[0, gaps + 1], np.r_[gaps, len(ts) - 1]
    k = np.clip(np.searchsorted(start, ts[s], side="right") - 1, 0, len(start) - 1)
    seg = np.cumsum(np.isin(np.arange(len(ts)), s[1:]))
    t2 = ts[s][seg] + (ts - ts[s][seg]) * 2.0          # each video stretched by 2 from its first frame
    shifts = np.round(np.arange(-1.0, 1.0001, 0.01), 2)
    scan_ = np.array([at_licks(ts, vis, licks + sh, 2 * FRAME) for sh in shifts])
    per = []
    for a, b in zip(s, e):
        L = licks[(licks >= ts[a]) & (licks <= ts[b])]
        if len(L):
            kk = np.clip(np.searchsorted(ts, L), a + 1, b - 1)
            per.append(np.mean(vis[kk] | vis[kk - 1] | vis[kk + 1]))
    per = np.array(per)
    correct = mv.good_trials(tr) & (np.array(tr["outcome"]) == "hit") & np.isfinite(go)
    kg = np.clip(np.searchsorted(ts, go[correct]), 0, len(ts) - 1)
    return dict(
        path=asset["path"], mouse=mouse, session=name, trials=len(start), trial_videos=len(s),
        frames_per_video=float(np.median(e - s + 1)),
        trial_s=float(np.median((stop - start)[k])),
        video_start_after_trial_s=float(np.median(ts[s] - start[k])),
        frame_ms=float(np.median(within) * 1000), at_3_4ms=float(np.mean(np.abs(within - FRAME) < 1e-6)),
        marker_s=float(np.sum(ts[e] - ts[s])),
        licks=len(licks), at_licks=at_licks(ts, vis, licks, 2 * FRAME),
        best_shift=float(shifts[np.nanargmax(scan_)]), at_licks_best_shift=float(np.nanmax(scan_)),
        at_licks_stretch2=at_licks(t2, vis, licks, 4 * FRAME),
        videos_with_licks=len(per), videos_match=int(np.sum(per > 0.8)), videos_mismatch=int(np.sum(per < 0.3)),
        correct=int(correct.sum()),
        correct_with_frames=int(np.sum(np.abs(ts[kg] - go[correct]) < 2 * FRAME)),
    )
EOF
cp $TMPDIR/w/scan.py $TMPDIR/w/run.py; cat >> $TMPDIR/w/run.py <<'EOF'
if __name__ == "__main__":
    import pandas as pd, time
    from concurrent.futures import ThreadPoolExecutor
    t=time.time()
    assets = mv.list_assets(mv.VERSION)
    with ThreadPoolExecutor(8) as ex:
        rows = list(ex.map(scan, assets))
    df = pd.DataFrame(rows); df.to_pickle(f"{__import__('os').environ['TMPDIR']}/w/scan.pkl")
    print(time.time()-t)
EOF
cd entries/wang-2025 && PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/w/run.py
```

```
1001.8185641765594
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && $TMPDIR/venv/bin/python - <<'EOF'
import pandas as pd; pd.set_option('display.width',250); pd.set_option('display.max_columns',30); pd.set_option('display.max_rows',200)
df=pd.read_pickle('scan.pkl')
print(df.describe().T[['min','50%','max']])
bad=df[(df.at_licks<0.8)|(df.correct_with_frames<0.9*df.correct)]
print(bad.drop(columns=['path']))
print(df[df.mouse.isin(['SC011','SC022','SC026'])].drop(columns=['path']))
print(df.frames_per_video.median(), df.at_3_4ms.min(), df.at_3_4ms.median())
EOF
date -u
```

```
min          50%          max
trials                     264.000000   534.000000   800.000000
trial_videos                 7.000000   530.000000   800.000000
frames_per_video           934.000000  1900.750000  3834.000000
trial_s                      4.818300     4.943775     6.555500
video_start_after_trial_s    0.000000     0.000000     0.000000
frame_ms                     3.400001     3.400001     3.400001
at_3_4ms                     0.999738     1.000000     1.000000
marker_s                    47.559208  3453.893953  5170.843227
licks                      585.000000  2487.000000  7634.000000
at_licks                     0.062857     1.000000     1.000000
best_shift                  -0.170000    -0.010000     0.880000
at_licks_best_shift          0.118644     1.000000     1.000000
at_licks_stretch2            0.006939     0.052844     1.000000
videos_with_licks            7.000000   482.000000   787.000000
videos_match                 0.000000   480.000000   787.000000
videos_mismatch              0.000000     0.000000   117.000000
correct                     36.000000   255.500000   502.000000
correct_with_frames          4.000000   246.500000   502.000000
     mouse       session  trials  trial_videos  frames_per_video  trial_s  video_start_after_trial_s  frame_ms  at_3_4ms     marker_s  licks  at_licks  best_shift  at_licks_best_shift  at_licks_stretch2  videos_with_licks  videos_match  \
[... 58 more lines not kept]
```

**Agent**

All four data findings (1, 2, 3, 5) reproduce on 0.230822.0128 with the earlier numbers. Now finding 7 (session selection), from the authors' pickle:

**Agent calls Bash**

```bash
cd entries/wang-2025 && $TMPDIR/venv/bin/python - <<'EOF'
import zipfile, remfile, pickle, pickletools, pandas as pd, map_video as mv, os
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
raw = dep.read("cal4cat-delay.pickle")
globs = {arg for op, arg, pos in pickletools.genops(raw) if op.name in ("GLOBAL", "STACK_GLOBAL")}
print(globs)
cal = pickle.loads(raw); keys=[str(k) for k in cal]; print(len(keys), keys[:3])
df=pd.read_pickle(os.environ['TMPDIR']+'/w/scan.pkl')
pm={k.split('_')[0] for k in keys}; dm=set(df.mouse)
print(len(dm), len(df), len(pm), sorted(dm-pm), sorted(pm-dm))
names=set(df.session); print(sum("_".join(k.split('_')[:2]) in names for k in keys))
EOF
```

```
{'numpy.core.multiarray _reconstruct', 'numpy dtype', 'numpy ndarray'}
106 ['SC026_080519', 'SC026_080619', 'SC026_080819']
28 174 21 ['SC011', 'SC013', 'SC015', 'SC016', 'SC017', 'SC022', 'SC023'] []
106
```

**Agent**

Finding 7 also still holds (106 sessions of 21 mice; the same seven mice absent). Now the schema:

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
def find(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in ('reconciliation','finding','findings') : print(path+'/'+k); print(json.dumps(v,indent=1)[:6000])
            find(v,path+'/'+k)
find(s)
print(s.get('$defs',{}).keys())
EOF
```

```
/properties/verifications/items/properties/findings
{
 "description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).",
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "finding",
   "agrees"
  ],
  "properties": {
   "finding": {
    "description": "The finding's number in this record's `findings`, from 1.",
    "type": "integer",
    "minimum": 1
   },
   "agrees": {
    "description": "Whether the verifier agreed that the outputs show the finding and that it is critical.",
    "type": "boolean"
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('attempts/wang-2025-01.yaml'))
for v in d['verifications']:
    print(v.get('round'), v.get('findings'))
EOF
grep -n "on_prompt" -r attempts/ | head -5; tail -30 attempts/wang-2025-02.yaml
```

```
None None
None [{'finding': 1, 'agrees': True, 'reason': "The printed outputs show it. Cell 8: the tongue-after-go-cue contrast is negative in 5 sessions. Cell 10: as deposited, the tongue is visible at 0.063 to 0.132 of lick events; the best fraction at any shift within 1 s is 0.484; stretching the timestamps by 2 gives 0.999 to 1.0. These sessions have 934 to 946 frames per trial video, against a median of 1904. Caveat: 6.8 ms apart is inferred from the x2 stretch, not measured; these sessions have video in 0.231012.2129 (cell 14), which could confirm it directly. The rating is right: signals on different clocks, the marker time base half as long as the trial table's, and nothing in the files labels it. The short videos are visible in the data but do not reveal the timing error. Any marker-to-event analysis of these sessions would come out wrong, although none of them is in the authors' 106.", 'response': "Kept critical. On the caveat, cell 11 (new) checks the spacing without the licks: in all 13 sessions of SC011 and SC022 the trials last as long (median 4.83 to 4.90 s) and each trial video starts at its trial's start, but the five flagged sessions hold 934 to 946 frames per video against 1864 to 1886 in the other eight, which at the other sessions' video span gives 6.76 to 6.81 ms a frame. It also reads the later version's video of SC011_022419: 444 side-view series of 937 frames (median) with no timing of their own (a starting time with a rate of 1.0, no timestamps), so the video cannot measure the spacing directly. The finding's statement now says the spacing is inferred from the frame counts and the licks, not read from the video."}]
attempts/malfatti-2026-02.yaml:1162:  found: on_prompt
attempts/malfatti-2026-02.yaml:1173:  found: on_prompt
attempts/zhu-2023-02.yaml:721:  found: on_prompt
attempts/zhu-2023-02.yaml:731:  found: on_prompt
attempts/tingley-2018-02.yaml:646:  found: on_prompt
  - claim: edfig10-subtraction-consistent
    agrees: true
    outcome
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 700,740p attempts/zhu-2023-02.yaml; grep -n "^reconciliation" -A60 attempts/zhu-2023-02.yaml | head -90
```

```
are not in the list, and 2.0/0.5 differs from the lobule IV and V target (2.1/0.5) by 0.1 mm. The site at 2.5/3.0
    holds 254 cells and is as near the Crus 1 target as the Crus 2 one.'
- kind: methods_unavailable
  statement: Which region does each recording site belong to? The dataset has no unit positions, so this attempt
    assigned units by the lobule their craniotomy targeted. The vermis site at 4.1 mm posterior (lobules VII, VIII
    and IX) and the site at 2.5 mm posterior, 3.0 mm lateral are not settled by their coordinates; this attempt
    assumed output-dominant and lateral Crus 2 for them, under which the Purkinje cells per region match the paper's
    103, 74 and 67. Could the authors confirm, or deposit the CCF coordinates of the units?
- kind: data_missing
  severity: major
  notebook: reproduce_zhu_2023.ipynb
  output: finding-laser-missing
  statement: In 13 of the 161 task files with photostimulation trials (1,294 such trials) the laser_power trace
    gives no reading of the stimulated epoch. In 12 it holds no value (NaN) 0.1 s after the sample or the delay
    onset of any photostimulation trial, and none anywhere in the 5 s of the first three such trials of each file;
    in the 13th (BAYLORZJA08, 2021-12-12) the one photostimulation trial has no pole times. As PhotostimulationType
    only marks stimulated trials, which epoch was stimulated in these files cannot be read, and they drop out of
    the Figure 5 analysis.
- kind: metadata_insufficient
  about: data
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "earlier_findings" -A3 entries/zhu-2023/entry.yaml; python - <<'EOF'
import json
nb=json.load(open('entries/zhu-2023/earlier_findings.ipynb'))
for i,c in enumerate(nb['cells'][:6]):
    print('----',i,c['cell_type'],c.get('metadata',{}).get('tags'))
    print(''.join(c['source'])[:700])
EOF
```

```
19:- path: earlier_findings.ipynb
20-  title: Earlier findings of zhu-2023-01 checked on version 0.230826.0140
21-  runtime_minutes: 11
22-helpers:
---- 0 markdown None
# Earlier findings of zhu-2023-01, checked on version 0.230826.0140

The earlier attempt (zhu-2023-01) and the blind attempt (zhu-2023-02) both tested version 0.230826.0140 of
[DANDI:000572](https://dandiarchive.org/dandiset/000572/0.230826.0140). This notebook checks, on that version,
the findings of zhu-2023-01 that zhu-2023-02 did not report (3 and 6), and the parts of findings 4, 7 and 8 that
its findings do not state. Each section opens with the earlier statement. Findings 1, 2, 5 and 9 to 11 and the
other parts of 4, 7 and 8 are reported by zhu-2023-02 itself and are not checked here. The file list and the
streaming helpers are those of `zhu2023.py`.
---- 1 code ['sanity']
import time
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
[... 46 more lines not kept]
```

**Agent**

Writing the notebook `entries/wang-2025/earlier_findings.ipynb`:

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/mknb.py <<'PYEOF'
import nbformat as nbf
scan_src = open(__import__('os').environ['TMPDIR'] + '/w/scan.py').read()
scan_src = scan_src.replace("import numpy as np, map_video as mv\n\n", "")
md = nbf.v4.new_markdown_cell
def code(src, tag=None):
    c = nbf.v4.new_code_cell(src)
    if tag:
        c.metadata["tags"] = [tag]
    return c

cells = [md("""# Earlier findings of wang-2025-01, checked on version 0.230822.0128

The earlier attempt (wang-2025-01) and the blind attempt (wang-2025-02) both tested version 0.230822.0128 of
[DANDI:000363](https://dandiarchive.org/dandiset/000363/0.230822.0128). This notebook checks, on that version,
the findings of wang-2025-01 that wang-2025-02 did not report: 1, 2, 3, 5 and 7. Each section opens with the
earlier statement. Findings 4, 6 and 8 are reported by wang-2025-02 itself and are not checked here. The file
list, the streaming and the paper's trial exclusions are those of `map_video.py`.

One pass reads, from each of the 174 files, the trial table, the go cues, the lick times and the tongue
tracking (timestamps and DeepLabCut likelihood). A trial video is a run of tracking frames with no gap over
10 ms. The tongue is counted as visible at a lick when its likelihood exceeds 0.9 at the nearest frame or
one of its neighbours, the earlier attempt's test."""),
code("""import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import pickle, pickletools, zipfile, remfile

import map_video as mv

T0 = time.time()
print("dandiset", mv.DANDISET, "version", mv.VERSION)


""" + scan_src + """

assets = mv.list_assets(mv.VERSION)
with ThreadPoolExecutor(16) as ex:
    S = pd.DataFrame(list(ex.map(scan, assets)))
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
print(f"read {len(S)} files of {S.mouse.nunique()} mice in {time.time() - T0:.0f} s")
print("trials per file: min %d, median %d, max %d" % (S.trials.min(), S.trials.median(), S.trials.max()))
print("trial videos per file: min %d, median %d, max %d" % (S.trial_videos.min(), S.trial_videos.median(), S.trial_videos.max()))
print("lick events per file: min %d, median %d, max %d" % (S.licks.min(), S.licks.median(), S.licks.max()))
print("files where the tongue is visible at under 80% of lick events:", (S.at_licks < 0.8).sum())""", "sanity"),
md("""## Finding 1

Earlier statement: "In five sessions, sub-440959 (SC011) on 2019-02-24, 2019-02-25 and 2019-02-26 and sub-442571
(SC022) on 2019-02-27 and 2019-02-28, the DeepLabCut marker timestamps advance 3.4 ms per frame but the video
frames are 6.8 ms apart. As deposited, the tongue is visible at 6 to 13% of the lick events, and no shift of the
lick times within 1 s brings this above 0.49; stretching each trial's marker timestamps by 2 from its first frame
puts the tongue at 99.9 to 100% of the licks. Their trial videos hold 934 to 946 frames (median per session),
against 1864 to 1886 in the other eight sessions of the same two mice, although the trials last as long (median
4.83 to 4.90 s in all 13) and each video starts at its trial's start; the median over all sessions is 1904. [...]
The markers of these sessions are on a time base half as long as the trial table's, and nothing in the files
shows it; any analysis of movement around task events in them comes out wrong."

The table gives every session of SC011 and SC022: the median frames per trial video, the median trial duration,
the median time from a trial's start to its video's first frame, the share of lick events with the tongue visible
as deposited, the best share over shifts of the lick times from -1 to 1 s (and that shift), and the share with
each trial video's timestamps stretched by 2 from its first frame."""),
code("""cols = ["session", "trials", "trial_videos", "frames_per_video", "trial_s", "video_start_after_trial_s",
        "at_licks", "best_shift", "at_licks_best_shift", "at_licks_stretch2"]
print(S[S.mouse.isin(["SC011", "SC022"])][cols].round(4).to_string(index=False))
short = S.frames_per_video < 1200
print("\\nsessions with under 1,200 frames per trial video:", short.sum(), sorted(S.session[short]))
print("median frames per trial video over all 174 sessions (median of the per-session medians):", S.frames_per_video.median())
print("in those sessions: tongue at licks %.3f to %.3f; best over shifts %.3f to %.3f; stretched by 2 %.4f to %.4f"
      % (S.at_licks[short].min(), S.at_licks[short].max(), S.at_licks_best_shift[short].min(),
         S.at_licks_best_shift[short].max(), S.at_licks_stretch2[short].min(), S.at_licks_stretch2[short].max()))
print("in the other sessions of SC011 and SC022: frames per video %.1f to %.1f"
      % tuple(S.frames_per_video[S.mouse.isin(["SC011", "SC022"]) & ~short].agg(["min", "max"])))""", "earlier-finding-1"),
md("""The five sessions are still the only ones with half the frames per trial video (934 to 946, against 1864 to
1886 in the other eight sessions of the two mice), with trials as long (median 4.85 to 4.90 s) and each video
starting at its trial's start. As deposited the tongue is visible at 6.3 to 13.2% of lick events, at most 48.4%
under any shift within 1 s, and at 99.9 to 100% once each trial video's timestamps are stretched by 2. Still
present."""),
md("""## Finding 2

Earlier statement: "In sub-455219 on 2019-08-07 (SC026_080719) the tongue is visible at 60% of lick events: 214
trial videos match the licks and 117 do not, and the session has 539 trial videos for 630 trials, so some videos
are probably attached to the wrong trials. The cause was not established."

A trial video matches the licks when the tongue is visible at over 80% of the lick events inside it, and does not
when at under 30%."""),
code("""cols = ["session", "trials", "trial_videos", "licks", "at_licks", "best_shift", "at_licks_best_shift",
        "videos_with_licks", "videos_match", "videos_mismatch"]
print(S[S.mouse == "SC026"][cols].round(4).to_string(index=False))
other = S[(S.frames_per_video >= 1200)]
print("\\nsessions (other than the five of finding 1) with any trial video not matching the licks:",
      sorted(other.session[other.videos_mismatch > 0]))""", "earlier-finding-2"),
md("""In SC026_080719 the tongue is still visible at 59.7% of lick events, with no better shift; 214 trial videos
match the licks and 117 do not, and the file has 539 trial videos for 630 trials. It is the only session apart
from the five of finding 1 with any trial video that does not match its licks. Still present."""),
md("""## Finding 3

Earlier statement: "Marker frames are missing for whole trials in two sessions: sub-484676 on 2021-04-13
(SC066_041321) has markers for 7 trial videos (49 s) of 550 trials, and sub-484674 on 2021-05-05 (SC065_050521)
lacks them for 140 of its 354 correct trials. The files do not say so."

Correct trials are those left by the paper's exclusions (`map_video.good_trials`) with a hit outcome and a go cue;
a correct trial has marker frames when a frame lies within 6.8 ms of its go cue. `marker_s` is the total span of
the trial videos in seconds."""),
code("""cols = ["session", "trials", "trial_videos", "marker_s", "correct", "correct_with_frames"]
S["correct_without_frames"] = S.correct - S.correct_with_frames
print(S[S.session.isin(["SC066_041321", "SC065_050521"])][cols + ["correct_without_frames"]].round(1).to_string(index=False))
lack = S[(S.frames_per_video >= 1200) & (S.correct_without_frames > 0)]
print("\\nother sessions (outside the five of finding 1) with correct trials lacking marker frames:")
print(lack[cols + ["correct_without_frames"]].round(1).to_string(index=False))""", "earlier-finding-3"),
md("""SC066_041321 still has 7 trial videos (47.6 s of markers) for 550 trials, and SC065_050521 lacks marker frames
at the go cue of 140 of its 354 correct trials. Nothing in either file marks the trials without markers. Still
present."""),
md("""## Finding 5

Earlier statement: "The marker timestamps step by exactly 3.4 ms within a trial (99.9% of intervals to the
microsecond), a frame rate of 294 Hz, where the paper states 300 Hz; they look written from a nominal rate, not
measured."

The intervals between consecutive frames within a trial video (10 ms or less), in each of the 174 files."""),
code("""print("median interval within a trial video (ms): min %.6f, max %.6f over the files"
      % (S.frame_ms.min(), S.frame_ms.max()))
print("share of intervals within 1 us of 3.4 ms: min %.5f, median %.5f over the files"
      % (S.at_3_4ms.min(), S.at_3_4ms.median()))
print("files where every interval is 3.4 ms to the microsecond:", (S.at_3_4ms == 1).sum(), "of", len(S))
print("frame rate implied: %.1f Hz" % (1 / 0.0034))""", "earlier-finding-5"),
md("""The timestamps still step by 3.4 ms within a trial video: in every file the median interval is 3.400001 ms and
at least 99.97% of the intervals are within a microsecond of it, a rate of 294.1 Hz against the paper's 300 Hz.
Still present."""),
md("""## Finding 7

Earlier statement: "The dataset holds 174 sessions of 28 mice; the authors' Fig. 6 and 7 file names 106 sessions
of 21 mice, and seven mice (SC011, SC013, SC015, SC016, SC017, SC022, SC023) have none. The Methods say 28 mice,
and the Results give 105 sessions for Fig. 2c-e and 106 for Fig. 6, without saying which sessions were used or
why the others were left out."

The session names of `cal4cat-delay.pickle` in the authors' deposit (doi:10.5281/zenodo.16740783), read by range
requests after checking that the pickle references numpy only, against the dataset's sessions named as the
authors name them (mouse_MMDDYY)."""),
code("""dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
raw = dep.read("cal4cat-delay.pickle")
globs = {arg for op, arg, pos in pickletools.genops(raw) if op.name in ("GLOBAL", "STACK_GLOBAL")}
assert all(g.startswith("numpy") for g in globs), globs
paper_sessions = [str(k) for k in pickle.loads(raw)]
paper_mice = {s.split("_")[0] for s in paper_sessions}
print("dataset: %d sessions of %d mice" % (len(S), S.mouse.nunique()))
print("deposit: %d sessions of %d mice; %d of them match a dataset session"
      % (len(paper_sessions), len(paper_mice), sum("_".join(s.split("_")[:2]) in set(S.session) for s in paper_sessions)))
left = sorted(set(S.mouse) - paper_mice)
print("mice with no session in the deposit:", len(left), left)
print("their sessions in the dataset:", S.mouse.isin(left).sum())
print(f"notebook run time {(time.time() - T0) / 60:.1f} min")""", "earlier-finding-7"),
md("""The deposit still names 106 sessions of 21 mice, all of them in the dataset, out of its 174 sessions of 28 mice;
SC011, SC013, SC015, SC016, SC017, SC022 and SC023 have none. The paper is unchanged, so its account of the
sessions is as the earlier statement gives it. Still present."""),
]
nb = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}})
nbf.write(nb, "entries/wang-2025/earlier_findings.ipynb")
PYEOF
python $TMPDIR/w/mknb.py && echo done
```

```
done
```

**Agent**

Add it to entry.yaml, then lock, check and run:

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/wang-2025/entry.yaml",
 "old_string": "  runtime_minutes: 45\nhelpers:",
 "new_string": "  runtime_minutes: 45\n- path: earlier_findings.ipynb\n  title: Earlier findings of wang-2025-01 checked on version 0.230822.0128\n  runtime_minutes: 17\nhelpers:"
}
```

```
The file entries/wang-2025/entry.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  git diff --stat; python tools/entry.py lock entries/wang-2025 2>&1 | tail -3; git diff --stat; date -u; python tools/entry.py all entries/wang-2025 2>&1 | tail -15; date -u
```

```
entries/wang-2025/entry.yaml | 3 +++
 1 file changed, 3 insertions(+)
wrote wang-2025/requirements.lock.txt (Python 3.13, with hashes)
 entries/wang-2025/entry.yaml | 3 +++
 1 file changed, 3 insertions(+)
Sun Dec 13 17:48:44 UTC 2026
Installed kernelspec registry-wang-2025 in executed/wang-2025/.venv/share/jupyter/kernels/registry-wang-2025
0 error(s)
pass  reproduce_wang_2025.ipynb  (2422 s)
pass  earlier_findings.ipynb  (1034 s)
Sun Dec 13 18:46:33 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/wang-2025/earlier_findings.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        print('----',c['metadata'].get('tags'))
        for o in c.get('outputs',[]):
            print(o.get('text', o.get('data',{}).get('text/plain','')) if isinstance(o.get('text'),str) else ''.join(o.get('text',[])))
EOF
```

```
---- ['sanity']
dandiset 000363 version 0.230822.0128

read 174 files of 28 mice in 1024 s
trials per file: min 264, median 534, max 800
trial videos per file: min 7, median 530, max 800
lick events per file: min 585, median 2487, max 7634
files where the tongue is visible at under 80% of lick events: 6

---- ['earlier-finding-1']
     session  trials  trial_videos  frames_per_video  trial_s  video_start_after_trial_s  at_licks  best_shift  at_licks_best_shift  at_licks_stretch2
SC011_021919     437           437            1864.0   4.8317                        0.0    1.0000       -0.01               1.0000             0.0095
SC011_022019     525           525            1886.0   4.8996                        0.0    1.0000       -0.01               1.0000             0.0390
SC011_022119     521           521            1876.0   4.8650                        0.0    1.0000        0.00               1.0000             0.0424
SC011_022219     571           571            1871.0   4.8577                        0.0    0.9997       -0.01               0.9997             0.0178
SC011_022319     448           448            1865.5   4.8385                        0.0    1.0000       -0.01               1.0000             0.0249
SC011_022419     444           444             937.0   4.8676                        0.0    0.1316        0.49               0.4074             0.9995
SC011_022519     481           481             934.0   4.8498                        0.0    0.0833        0.42               0.1250             1.0000
SC011_022619     440           440             938.0   4.8745                        0.0    0.0656        0.27               0.1186             0.9995
SC022_022719     540           540             946.0   4.8936                        0.0    0.0629        0.52               0.4059             1.0000
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py run -h | head -30; $TMPDIR/venv/bin/python -c "
import pandas as pd,os; S=pd.read_pickle(os.environ['TMPDIR']+'/w/scan.pkl'); o=S[(S.frames_per_video>=1200)&(S.videos_mismatch>0)]; print(o[['session','videos_with_licks','videos_mismatch','at_licks']])"
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
[... 26 more lines not kept]
```

**Agent**

Others have 1 to 4 mismatching videos each, against 117 in SC026_080719. Updating the cell and its conclusion:

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat as nbf
p='entries/wang-2025/earlier_findings.ipynb'
nb=nbf.read(p,4)
c=nb.cells[6]; assert c.metadata.get('tags')==['earlier-finding-2']
c.source = c.source.replace('''print("\\nsessions (other than the five of finding 1) with any trial video not matching the licks:",
      sorted(other.session[other.videos_mismatch > 0]))''','''mis = other[other.videos_mismatch > 0].sort_values("videos_mismatch", ascending=False)
print("\\nsessions (other than the five of finding 1) with any trial video not matching the licks:", len(mis))
print(mis[["session", "videos_with_licks", "videos_mismatch", "at_licks"]].round(4).to_string(index=False))''')
assert 'mis = other' in c.source
nb.cells[7].source = """In SC026_080719 the tongue is still visible at 59.7% of lick events, with no better shift; 214 trial videos
match the licks and 117 do not, and the file has 539 trial videos for 630 trials. Apart from the five sessions of
finding 1, it is the only one where the tongue is visible at under 80% of lick events; 14 other sessions have 1 to
4 trial videos that do not match their licks, and the tongue at over 99% of their lick events. Still present."""
nb.cells[4].source = nb.cells[4].source.replace("at 99.9 to 100% once","at 99.95 to 100% once")
nbf.write(nb,p)
EOF
grep -c "99.95" entries/wang-2025/earlier_findings.ipynb; date -u; python tools/entry.py all entries/wang-2025 2>&1 | tail -4; date -u
```

```
1
Sun Dec 13 18:46:50 UTC 2026
Installed kernelspec registry-wang-2025 in executed/wang-2025/.venv/share/jupyter/kernels/registry-wang-2025
0 error(s)
pass  reproduce_wang_2025.ipynb  (2325 s)
pass  earlier_findings.ipynb  (1022 s)
Sun Dec 13 19:42:49 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/wang-2025/earlier_findings.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code' and c['metadata'].get('tags')!=['earlier-finding-1']:
        print('----',c['metadata'].get('tags'))
        for o in c.get('outputs',[]):
            print(''.join(o.get('text',[])))
EOF
```

```
---- ['sanity']
dandiset 000363 version 0.230822.0128

read 174 files of 28 mice in 1017 s
trials per file: min 264, median 534, max 800
trial videos per file: min 7, median 530, max 800
lick events per file: min 585, median 2487, max 7634
files where the tongue is visible at under 80% of lick events: 6

---- ['earlier-finding-2']
     session  trials  trial_videos  licks  at_licks  best_shift  at_licks_best_shift  videos_with_licks  videos_match  videos_mismatch
SC026_080519     561           561   2902    1.0000       -0.01                1.000                559           559                0
SC026_080619     611           611   3313    1.0000       -0.01                1.000                609           609                0
SC026_080719     630           539   3219    0.5970        0.00                0.597                535           214              117
SC026_080819     750           750   4060    0.9998       -0.01                1.000                746           746                0

sessions (other than the five of finding 1) with any trial video not matching the licks: 15
     session  videos_with_licks  videos_mismatch  at_licks
SC026_080719                535              117    0.5970
SC066_041921                596                4    0.9958
[... 36 more lines not kept]
```

**Agent**

Notebook outputs match its text. Now the protocol changes, from docs/pilot-notes.md:

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/pilot-notes.md | tail -30
```

```
1:# Pilot notes
16:## Protocol pilot-3 (2026-10-13)
59:## Protocol pilot-4 (2026-10-14)
88:## Protocol pilot-5 (2026-10-14)
113:## Protocol pilot-6 (2026-10-14), at the end of the pilot
138:## After the pilot: the first batch (2026-10-14)
156:## Protocol pilot-7 (2026-10-15): data in other archives
218:## Protocol pilot-8 (2026-10-19): the paper's own words
281:## Protocol pilot-9 (2026-10-20): the full text or nothing
320:## Protocol pilot-10 (2026-10-20): the reader and the author
381:## Protocol pilot-12 (2026-10-27): blind repeat attempts
403:## Protocol pilot-13 (2026-10-31): a notebook may take an hour
414:## Protocol pilot-14 (2026-11-09): papers first, and every dataset a paper rests on
```

**Agent calls Bash**

```bash
cd  grep -n -i "pilot-1[89]\|pilot-20" docs/pilot-notes.md docs/*.md | head -40; wc -l docs/pilot-notes.md
```

```
docs/protocol.md:3:Version: `pilot-20`. Record this version in the attempt's provenance.
docs/protocol.md:618:  Attempts made before `pilot-20` could also record a check that passed, as
docs/protocol.md:622:  Attempts made before `pilot-19` were not asked for a finding's code or
docs/protocol.md:626:  Attempts made before `pilot-18` did not rate their findings. A later review
423 docs/pilot-notes.md
```

**Agent calls Bash**

```bash
cd  sed -n 400,423p docs/pilot-notes.md; git log --oneline -5 -- docs/pilot-notes.md docs/protocol.md
```

```
their opening words.


## Protocol pilot-13 (2026-10-31): a notebook may take an hour

CI used to fail a notebook that took more than 30 minutes, and the limit was
shaping results more than it should. Authors cut shuffles and fits short to
stay under it (000447, 000678), split analyses across notebooks (000467),
dropped neurons (000579) or recorded claims as `too_large` (000458, 000248),
and 000673's verifier-2 run failed when its LFP notebook took 42 minutes. The
limit is now 60 minutes a notebook (`tools/entry.py --max-minutes`), with CI's
run job raised to 240 minutes to fit an entry's notebooks. The aim stays
under ten minutes, and the author's time budget is unchanged.

## Protocol pilot-14 (2026-11-09): papers first, and every dataset a paper rests on

Records were filed by dataset, so a paper whose data are split across dandisets
(Semenov 2026 on 7, Churchland 2010 on 4) was tested once per dandiset, each
time with its own claims, and a paper that reuses a dataset had nowhere to go.
Records are now filed by paper (docs/paper-first.md): one claims file for the
[... 5 more lines not kept]
```

**Agent**

pilot-notes.md has no section after pilot-14, so I'll take the pilot-19 and pilot-20 changes from protocol.md's own text and report the gap. Now the record:

**Agent calls Bash**

```bash
cd  grep -n "^[a-z_]*:" attempts/wang-2025-02.yaml; grep -n "^findings:" -A3 attempts/wang-2025-02.yaml; awk 'NR>=1 && /^verifications:/{print NR}' attempts/wang-2025-02.yaml
```

```
1:schema_version: 3
2:id: wang-2025-02
3:datasets:
9:paper: doi:10.1038/s41593-025-02114-x
10:date: '2026-12-13'
11:entry: wang-2025
12:provenance:
23:inputs:
36:outcomes:
557:findings:
632:verifications:
557:findings:
558-- kind: data_missing
559-  about: data
560-  severity: major
632
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wang-2025-02.yaml",
 "offset": 610,
 "limit": 24
}
```

```
610	  about: paper
611	  statement: 'The trial groups of the paper''s Figs. 6 and 7 (cal4cat-delay.pickle in the authors'' deposit) hold 0 to 57
612	    (median 27) fewer trials per session than the correct trials left by the exclusions the Methods state (photoinhibition,
613	    free water, early licks, no response). The difference is reconstructed in the notebook (cell authors-trials). The authors
614	    keep trials flagged auto_water, use only trials with the 1.2 s delay, and leave out the first 10 trials of each session;
615	    this matches the deposit''s left and right trial counts in 97 of 106 sessions and its trial numbers in the one session
616	    that gives them. None of the three rules is in the paper. Questions for the authors: are these the rules, what removes
617	    the 1 to 3 further trials in the other 9 sessions, and do the same rules apply to the other analyses?'
618	- kind: methods_unavailable
619	  about: paper
620	  statement: 'The choice decoder of Fig. 6 is not described and its code is not public. For the single-marker decoding of
621	    Fig. 6e, questions for the authors: which marker coordinates were used (x and y, or one value per marker, as the 15 features
622	    for three markers in the activity prediction and the jaw height of Fig. 7b suggest), over which frames, which classifier
623	    and penalty, whether the session AUC pools the out-of-fold predictions or averages the fold AUCs, which trials, and at
624	    which time bins the delay-epoch AUC was averaged. The readings run here give scores from 6.63 to 19.01 against 12.57;
625	    the mean of the fold AUCs gives 7.80 and the pooled out-of-fold AUC 13.68 under the same reading, and the fold seed alone
626	    moves the score by up to 6.7.'
627	- kind: methods_unavailable
628	  about: paper
629	  statement: 'The paper says it analysed more than 50,000 neurons but not which units it counts. In the dataset the paper''s
[... 4 more lines not kept]
```

**Agent**

Verifying subject ids and the paper's session counts before writing the statements:

**Agent calls Bash**

```bash
cd  $TMPDIR/venv/bin/python -c "
import pandas as pd,os; S=pd.read_pickle(os.environ['TMPDIR']+'/w/scan.pkl'); print(S[S.session.isin(['SC011_022419','SC022_022719','SC026_080719','SC065_050521','SC066_041321'])][['session','path']].to_string())"; ls paper* 2>/dev/null | head; find . -path ./executed -prune -o -name "*.txt" -path "*wang*2025*" -print 2>/dev/null | head
```

```
session                                                                 path
18   SC011_022419  sub-440959/sub-440959_ses-20190224T133648_behavior+ecephys+ogen.nwb
26   SC022_022719  sub-442571/sub-442571_ses-20190227T134351_behavior+ecephys+ogen.nwb
39   SC026_080719  sub-455219/sub-455219_ses-20190807T134913_behavior+ecephys+ogen.nwb
147  SC065_050521  sub-484674/sub-484674_ses-20210505T170309_behavior+ecephys+ogen.nwb
161  SC066_041321  sub-484676/sub-484676_ses-20210413T112028_behavior+ecephys+ogen.nwb
paper:
10.1038-s41593-025-02114-x.supp-41593_2025_2114_MOESM1_ESM.pdf
10.1038-s41593-025-02114-x.txt

papers:
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
./entries/wang-2025/requirements.lock.txt
```

**Agent calls Bash**

```bash
cd  grep -o -i ".\{120\}\(105\|106\) sessions.\{80\}\|.\{100\}28 mice.\{60\}" paper/10.1038-s41593-025-02114-x.txt | head; grep -o -i ".\{60\}300 Hz.\{40\}" paper/10.1038-s41593-025-02114-x.txt | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -o -i ".\{80\}\(300 \?Hz\|300 frames\|300-Hz\).\{40\}" paper/10.1038-s41593-025-02114-x.txt | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -o -i ".\{80\}\(frame rate\|fps\|frames per second\|\bHz\b\).\{60\}" paper/10.1038-s41593-025-02114-x.txt | head -8; grep -n "300" entries/wang-2025/map_video.py | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -o -i ".\{300\}a stride of 3.4 ms.\{100\}" paper/10.1038-s41593-025-02114-x.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
t=open('paper/10.1038-s41593-025-02114-x.txt').read(); i=t.find('a stride of 3.4 ms'); print(t[i-500:i+60])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
import re
t=open('paper/10.1038-s41593-025-02114-x.txt').read(); m=re.search(r'stride of\s+3\.4', t); print(m); print(t[m.start()-500:m.end()+60] if m else '')"
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper's Methods bin spikes at a 3.4 ms stride while stating 300 Hz video; I'll note that in finding 11. Inserting the five on-prompt findings before `verifications:`:

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/wang-2025-02.yaml",
 "old_string": "    label (and which sessions) the count uses, and how units without a CCF annotation in the files were assigned to areas.'\nverifications:",
 "new_string": "    label (and which sessions) the count uses, and how units without a CCF annotation in the files were assigned to areas.'\n- kind: other\n  about: data\n  severity: critical\n  found: on_prompt\n  notebook: earlier_findings.ipynb\n  output: earlier-finding-1\n  statement: In five sessions, SC011 (sub-440959) on 2019-02-24, 2019-02-25 and 2019-02-26 and SC022 (sub-442571) on\n    2019-02-27 and 2019-02-28, the DeepLabCut tracking holds 934 to 946 frames per trial video (median per session),\n    against 1864 to 1886 in the other eight sessions of the same two mice, although the trials last as long (median 4.83\n    to 4.90 s in all 13) and each trial video starts at its trial's start. The timestamps still advance 3.4 ms a frame.\n    As deposited, the tongue is visible (likelihood over 0.9) at 6.3 to 13.2% of the lick events, and at 48.4% at most\n    with the lick times shifted by any amount within 1 s; with each trial video's timestamps stretched by 2 from its first\n    frame it is visible at 99.95 to 100%. The tracking of these sessions is on a time base half as long as the trial\n    table's, and nothing in the files shows it, so any analysis of movement around task events in them comes out wrong.\n- kind: other\n  about: data\n  severity: major\n  found: on_prompt\n  notebook: earlier_findings.ipynb\n  output: earlier-finding-2\n  statement: In SC026 (sub-455219) on 2019-08-07 the tongue is visible at 59.7% of lick events, and no shift of the lick\n    times within 1 s does better. The tongue is visible at over 80% of the licks inside 214 trial videos and at under 30%\n    inside 117, and the file has 539 trial videos for 630 trials, so some videos are probably attached to the wrong trials.\n    The cause was not established. No other session with full-length trial videos has more than 4 trial videos that do\n    not match their licks.\n- kind: data_missing\n  about: data\n  severity: major\n  found: on_prompt\n  notebook: earlier_findings.ipynb\n  output: earlier-finding-3\n  statement: Tracking frames are missing for whole trials in two sessions, and the files do not say so. SC066 (sub-484676)\n    on 2021-04-13 has 7 trial videos (47.6 s of tracking) for 550 trials, so 347 of its 351 correct trials have no frame\n    at the go cue; SC065 (sub-484674) on 2021-05-05 has 412 trial videos for 660 trials and no frame at the go cue of 140\n    of its 354 correct trials.\n- kind: metadata_error\n  about: data\n  severity: minor\n  found: on_prompt\n  notebook: earlier_findings.ipynb\n  output: earlier-finding-5\n  statement: The tracking timestamps step by exactly 3.4 ms within a trial video (at least 99.97% of the intervals within\n    a microsecond of it in every file, and all of them in 170 of the 174 files), a frame rate of 294.1 Hz, where the paper\n    states 300 Hz video (and bins spikes with a stride of 3.4 ms). They look written from a nominal rate, not measured.\n- kind: selection_undocumented\n  about: paper\n  found: on_prompt\n  statement: The dataset holds 174 sessions of 28 mice; the authors' file for Figs. 6 and 7 (cal4cat-delay.pickle in their\n    deposit) names 106 sessions of 21 mice, and seven mice (SC011, SC013, SC015, SC016, SC017, SC022 and SC023, with 37\n    sessions) have none. The Methods say 28 mice, and the Results give 105 sessions for Fig. 2c-e and 106 for Fig. 6,\n    without saying which sessions were used or why the others were left out.\nverifications:"
}
```

```
The file attempts/wang-2025-02.yaml has been updated successfully.
```

**Agent**

Now the reconciliation block at the end of the record:

**Agent calls Bash**

```bash
cd  tail -c 200 attempts/wang-2025-02.yaml | od -c | tail -3; cat >> attempts/wang-2025-02.yaml <<'EOF'
reconciliation:
  earlier: wang-2025-01
  date: '2026-12-13'
  blind: true
  findings:
  - finding: 1
    status: still_present
    now: 8
    note: The five sessions of SC011 and SC022 still hold 934 to 946 frames per trial video against 1864 to 1886 in the
      other eight of the two mice, and the tongue is visible at 6.3 to 13.2% of lick events as deposited and 99.95 to 100%
      with the timestamps stretched by 2 (earlier_findings.ipynb, cell earlier-finding-1). The clock check of wang-2025-02
      covered only the authors' 106 sessions, which include none of the five.
  - finding: 2
    status: still_present
    now: 9
    note: SC026_080719 still has 539 trial videos for 630 trials, with the tongue visible at 59.7% of lick events, 214 trial
      videos matching the licks and 117 not (earlier_findings.ipynb, cell earlier-finding-2). wang-2025-02 decoded this
      session and its clock check, a rise of tongue likelihood at the go cue averaged over trials, did not flag it.
  - finding: 3
    status: still_present
    now: 10
    note: SC066_041321 still has 7 trial videos (47.6 s of tracking) for 550 trials, and SC065_050521 has no frame at the
      go cue of 140 of its 354 correct trials (earlier_findings.ipynb, cell earlier-finding-3).
  - finding: 4
    status: still_present
    now: 1
    note: Finding 1 of wang-2025-02 reports the same gap, no video in 0.230822.0128 and video in 0.231012.2129 for 71 sessions,
      34 of the paper's 106, with 72 having none in any version. The missing per-frame embeddings are stated in its blocked
      outcomes (cell embeddings-available), not in a finding.
  - finding: 5
    status: still_present
    now: 11
    note: Within a trial video the median interval is 3.400001 ms in every file and at least 99.97% of intervals are within
      a microsecond of 3.4 ms, 294.1 Hz against the paper's 300 Hz (earlier_findings.ipynb, cell earlier-finding-5).
      wang-2025-02 printed the 3.4 ms interval in its clock check but did not report it.
  - finding: 6
    status: still_present
    now: 2
    note: Finding 2 of wang-2025-02 reports the same split, anno_name filled only for units whose classification is good (and
      the one session where it is NaN) and empty for all 200,922 unlabelled units, and that classification and unit_quality
      are different labels; its finding 7 asks which label the paper's count uses.
  - finding: 7
    status: still_present
    now: 12
    note: The authors' file still names 106 sessions of 21 mice of the dataset's 174 sessions of 28 mice, with SC011, SC013,
      SC015, SC016, SC017, SC022 and SC023 absent (earlier_findings.ipynb, cell earlier-finding-7). wang-2025-02 uses the 106
      sessions and reports their trial selection (finding 5), not the session selection.
  - finding: 8
    status: still_present
    now: 6
    note: Finding 6 of wang-2025-02 asks the same questions on the undescribed Fig. 6 choice decoder (classifier, frames,
      penalty, pooled or fold-averaged AUC), with scores of 7.80 for fold-averaged and 13.68 for pooled AUCs against the paper's
      12.57, where the earlier finding gave 6.4 to 6.8 and 7.6 to 7.9.
  outcomes: []
  protocol: wang-2025-01 followed pilot-18 and wang-2025-02 pilot-20. docs/pilot-notes.md has no section after pilot-14, so
    the changes are read from docs/protocol.md. From pilot-19 a finding about the data names the notebook and cell that show
    it and the versions it was seen in, and wang-2025-02's data findings carry these where the earlier ones carry none.
    From pilot-20 a check that passed is no longer recorded as a finding rated none; the earlier record has no such finding,
    so this removed nothing from the comparison. Neither change touches the claims or how outcomes are judged, and the
    three tested claims have the same outcomes in both attempts.
EOF
python tools/entry.py check entries/wang-2025 2>&1 | tail -5
```

```
0000260       w   h   i   c   h       t   h   e       n   o   t   e   s
0000300       c   i   t   e   .   '  \n
0000310
0 error(s)
```

**Agent**

Checking a claim in my note for finding 2 (that 02 decoded SC026_080719):

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/wang-2025/earlier_findings.ipynb'))
EOF
cd entries/wang-2025 && $TMPDIR/venv/bin/python - <<'EOF'
import zipfile, remfile, pickle, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
keys=[str(k) for k in pickle.loads(dep.read("cal4cat-delay.pickle"))]
for s in ['SC026_080719','SC065_050521','SC066_041321']:
    print(s, [k for k in keys if k.startswith(s)])
EOF
```

```
SC026_080719 []
SC065_050521 []
SC066_041321 []
```

**Agent**

None of the flagged sessions are in the authors' 106, so my note on finding 2 was wrong. Correcting it:

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/wang-2025-02.yaml",
 "old_string": "      videos matching the licks and 117 not (earlier_findings.ipynb, cell earlier-finding-2). wang-2025-02 decoded this\n      session and its clock check, a rise of tongue likelihood at the go cue averaged over trials, did not flag it.",
 "new_string": "      videos matching the licks and 117 not (earlier_findings.ipynb, cell earlier-finding-2). The session is not among the\n      authors' 106, the only sessions the clock check of wang-2025-02 covered."
}
```

```
The file attempts/wang-2025-02.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/wang-2025-02.yaml",
 "old_string": "      go cue of 140 of its 354 correct trials (earlier_findings.ipynb, cell earlier-finding-3).",
 "new_string": "      go cue of 140 of its 354 correct trials (earlier_findings.ipynb, cell earlier-finding-3). Neither is among the\n      authors' 106 sessions, the only ones wang-2025-02 read the tracking of."
}
```

```
The file attempts/wang-2025-02.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  sed -i "s/      authors' 106 sessions, the only ones wang-2025-02 read the tracking of./      authors' 106 sessions, the only ones whose tracking wang-2025-02 analysed./" attempts/wang-2025-02.yaml; grep -n "analysed\.\|clock check of wang" attempts/wang-2025-02.yaml; grep -n "—\|rather\|\*\*" attempts/wang-2025-02.yaml entries/wang-2025/earlier_findings.ipynb | head; python - <<'EOF'
import yaml
d=yaml.safe_load(open('attempts/wang-2025-02.yaml'))
r=d['reconciliation']; print(len(r['findings']), [(f['finding'],f['status'],f['now']) for f in r['findings']], len(d['findings']))
EOF
python tools/entry.py check entries/wang-2025 2>&1 | tail -3; git status --short; date -u
```

```
1441:      with the timestamps stretched by 2 (earlier_findings.ipynb, cell earlier-finding-1). The clock check of wang-2025-02
1448:      authors' 106, the only sessions the clock check of wang-2025-02 covered.
1454:      authors' 106 sessions, the only ones whose tracking wang-2025-02 analysed.
8 [(1, 'still_present', 8), (2, 'still_present', 9), (3, 'still_present', 10), (4, 'still_present', 1), (5, 'still_present', 11), (6, 'still_present', 2), (7, 'still_present', 12), (8, 'still_present', 6)] 12
0 error(s)
 M attempts/wang-2025-02.yaml
 M entries/wang-2025/entry.yaml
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
?? earlier-entry/
?? entries/wang-2025/earlier_findings.ipynb
?? scripts
[... 1 more lines not kept]
```

**Agent**

The record checks clean. Untracked dotfiles have appeared at the repo root that were not in the starting git status; checking what they are before saying anything:

**Agent calls Bash**

```bash
cd  ls -la .bash_profile .bashrc .gitconfig .mcp.json .profile .ripgreprc .zprofile .zshrc; ls -la .idea .vscode scripts | head
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 17:19 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 17:19 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 17:19 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 17:19 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 17:19 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 17:19 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 17:19 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 17:19 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 17:19 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 17:19 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 17:19 scripts
```

**Agent**

## Reconciliation of wang-2025-02 with wang-2025-01

The `reconciliation` block is written in `attempts/wang-2025-02.yaml`. The new notebook `entries/wang-2025/earlier_findings.ipynb` is listed in `entry.yaml`. `tools/entry.py all` passed: 0 check errors, `reproduce_wang_2025.ipynb` ran in 2325 s and `earlier_findings.ipynb` in 1022 s. The final `check` after editing the record also gave 0 errors. Nothing is committed.

**1. Blind: yes.** `blind.sh audit` printed five lines. Three are the protocol's link to pilot-notes.md, one is the registry README and one is this attempt's own runner URL. When the author listed the attempts folder in its runs, it saw only `wang-2025-02.yaml`, and its report says it saw no earlier attempt.

**2. Earlier findings**

All eight earlier findings are still present; none is fixed.

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Tracking on half the time base in 5 SC011/SC022 sessions (critical) | still_present, checked in the new notebook | 8 (added, on_prompt) |
| 2 | SC026_080719: 539 trial videos for 630 trials, tongue visible at 59.7% of licks | still_present, checked | 9 (added) |
| 3 | Whole trials without tracking frames (SC066_041321, SC065_050521) | still_present, checked | 10 (added) |
| 4 | No video in the cited version | still_present | 1 |
| 5 | Timestamps step exactly 3.4 ms (294.1 Hz, paper says 300 Hz) | still_present, checked | 11 (added) |
| 6 | Only classification-good units have a CCF annotation | still_present | 2 |
| 7 | Session selection (106 sessions of 21 mice) not documented | still_present, checked | 12 (added) |
| 8 | Fig. 6 choice decoder not described | still_present | 6 |

wang-2025-02 missed earlier findings 1 to 3 because it read the tracking only for the authors' 106 sessions. None of the flagged sessions is among them.

**3. New findings in wang-2025-02:** 3, 4, 5 and 7.

**4. Outcomes that changed:** none. All three tested claims have the same outcome in both attempts, so `outcomes` is empty. The measured values do differ:
- **data-scale:** 154948 against 90324. The earlier attempt counted all sessions and the blind one only the paper's 106.
- **fig6e-marker-clustering:** 6.83 against 7.8.

**5. What did not fit the protocol**
- **No notes for the protocol versions in question:** `docs/pilot-notes.md` has no section after pilot-14, so nothing covers pilot-19 or pilot-20. I took the changes from `docs/protocol.md` itself (pilot-19 asks findings for their notebook, cell and versions; pilot-20 stops recording passed checks) and say so under `protocol`.
- **Critical finding not reviewed in this attempt:** added finding 8 keeps the critical rating. The earlier attempt's verifier agreed with that rating, but no verifier of this attempt has reviewed it, so the site will not show it as critical until one does.
- **Paper detail on finding 11:** the paper also bins spikes with a 3.4 ms stride while stating 300 Hz video. I put this in finding 11's statement.

Untracked entries such as `.bashrc` and `scripts` now show in `git status` at the repo root. They are not real files (each is a /dev/null device the sandbox puts in place), and I did not touch them. They should not be committed.

## End of run

53 turns, 136 minutes, $2.28 at API prices, result: success.
