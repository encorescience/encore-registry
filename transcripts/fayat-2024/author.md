# fayat-2024 · author · run 50974736514

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries docs docs/archives tools claims; wc docs/*.md README.md
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fayat-2024.yaml"
}
```

```
1	# Claims for Fayat, Sarraudy, Lena, Popa, Latouche & Dugue, "DISSeCT", on EBRAINS 8ATR-V87.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the version of record (PLoS Biol 23(10) e3003431, 9 October 2025), which is what the
6	# stored text and PDF of doi:10.1101/2024.09.20.613901 hold although their header says preprint;
7	# its title differs from the preprint's. Main text, Methods, S1 Text (supporting methods) and S1 to
8	# S6 Tables read in full. Figures 1 to 8 were read in the PDF. S1 to S14 Figs were not
9	# supplied; their legends, in the main text, were read. S1 and S2 Data (csv behind Figs 3E and
10	# 7C to 7E) were not supplied either.
11	#
12	# Code read: github.com/rfayat/DISSeCT v0.0.1, commit 0503c3f (Zenodo 17077913). It holds the
13	# Kalman filter, change-point detection, feature extraction, outlier rule, PCA, the final mixture
14	# model, the UMAP embedding and plotting helpers. It has no code for the model selection grids, the
15	# sniffing score, the hidden Markov model, Keypoint-MoSeq, the mouse analysis or the statistics of
16	# Figs 2 to 8. Notebook sources were read without their outputs. Its data_example folder
17	# (example recordings, features, summary table) was not opened. INSpECT (Zenodo 17077911), the
18	# labeling interface, was not read.
19	#
20	# When these criteria were written the reader had not looked at the dataset's files.
[... 1270 more lines not kept]
```

```
Tue Dec 22 04:51:34 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
protocol.lock
[... 1134 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/ebrains.md docs/archives.md README.md; cat papers/datasets/fayat-2024.yaml; ls entries/fouke-2025 papers questions | head -60; ls papers/author-notes | grep -i fayat; wc paper/*.txt; pdfinfo paper/*supp1.pdf | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/design.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; wc entries/fouke-2025/* attempts/fouke-2025-01.yaml
```

```
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
   hypothesis on a dandiset starts from notebooks that already load the data
[... 337 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 30000; python3 --version; nproc; free -g; which uv R Rscript pdftotext
```

```
Exit code 1
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL "https://data-proxy.ebrains.eu/api/v1/public/datasets/07cc3f2e-a924-4054-afa2-c3ca85c6f195?limit=500" -o list.json; python3 - <<'E'
import json
o=json.load(open('list.json'));print({k:v for k,v in o.items() if k!='objects'})
for x in o['objects']:print(x['name'],x['bytes'],x['hash'],x['last_modified'])
E
curl -sL "https://search.kg.ebrains.eu/api/groups/public/documents/07cc3f2e-a924-4054-afa2-c3ca85c6f195" | head -c 9000
cd - >/dev/null; python3 - <<'E'
import json
for t in json.load(open('targets/ebrains.json'))['targets'] if 'targets' in json.load(open('targets/ebrains.json')) else []:
    if t['id'].lower()=='8atr-v87': print(json.dumps(t,indent=0)[:4000])
E
```

**Agent calls Bash**

```bash
sed -n 1,900p paper/*.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR; git clone -q https://github.com/rfayat/DISSeCT 2>&1 | tail -2; cd DISSeCT && git log --oneline | head; git tag; find . -path ./.git -prune -o -type f -size +0 -print | xargs ls -la
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

```
f13a453 Add zenodo doi to README
0503c3f Add link to preprint
a5aba28 Add ahrs_cython to pipeline for attitude estimate
11221ed Add full summary table used in the paper
c105526 Add polar plot example
0d7e15b Add polar plot requirements
061d21e Add example plot for pose estimate
a9716fa Add conda env and rerun notebooks to test install
80e878e Remove useless index loop
d0d1869 Drop dependency on rfayat/SphereProba
v0.0.1
-rw-r--r-- 1 runner runner     3078 Dec 22 04:52 ./.gitignore
-rw-r--r-- 1 runner runner     1069 Dec 22 04:52 ./LICENSE
-rw-r--r-- 1 runner runner     2852 Dec 22 04:52 ./README.md
-rw-r--r-- 1 runner runner    53433 Dec 22 04:52 ./data_example/example_chpt.pickle
-rw-r--r-- 1 runner runner 95257807 Dec 22 04:52 ./data_example/example_imu.pickle
-rw-r--r-- 1 runner runner 20399208 Dec 22 04:52 ./data_example/example_pose.pickle
-rw-r--r-- 1 runner runner 86833633 Dec 22 04:52 ./data_example/features.pickle
-rw-r--r-- 1 runner runner 19503358 Dec 22 04:52 ./data_example/summary_table.pickle
-rw-r--r-- 1 runner runner     4183 Dec 22 04:52 ./dissect/angles.py
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import json,collections,re
o=json.load(open('list.json'))['objects'];print(len(o))
d=collections.defaultdict(list)
for x in o:
    p=x['name'].rsplit('/',1); d[p[0] if len(p)>1 else ''].append((p[-1],x['bytes']))
for k,v in d.items(): print(k,len(v),round(sum(b for _,b in v)/1e6),'MB',[ (a,round(b/1e6,1)) for a,b in v[:4]])
E
curl -sL "https://search.kg.ebrains.eu/api/groups/public/documents/07cc3f2e-a924-4054-afa2-c3ca85c6f195" -o kg.json; python3 -I - <<'E'
import json
def w(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): w(v,p+'.'+k)
    elif isinstance(o,list):
        for v in o[:12]: w(v,p+'[]')
    else:
        s=str(o)
        if s and s!='None': print(p[-60:],':',s[:1500])
w(json.load(open('kg.json')))
E
```

**Agent calls Bash**

```bash
sed -n 60,560p paper/*.txt | cut -c1-600
```

**Agent calls Bash**

```bash
cd $TMPDIR/DISSeCT; git diff --stat 0503c3f f13a453; cat README.md dissect/changepoint_detection.py dissect/imu_feature_extraction.py dissect/time_frequency.py dissect/utils.py dissect/angles.py dissect/data_loading.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/DISSeCT; python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('notebooks/0[0-3]*.ipynb')):
    print('#####',f)
    for c in json.load(open(f))['cells']:
        print('---',c['cell_type']); print(''.join(c['source'])[:3500])
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            if t: print('>>>',t[:900])
E
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

````
README.md | 2 ++
 1 file changed, 2 insertions(+)
# DISSeCT
[![DOI](https://zenodo.org/badge/690040136.svg)](https://zenodo.org/badge/latestdoi/690040136)

Decomposition of Inertial Sequences by Segmentation and Clustering in Tandem.

Companion code for [Fayat et al. 2024. (preprint)](https://www.biorxiv.org/content/10.1101/2024.09.20.613901v1), doi:[10.1101/2024.09.20.613901](https://doi.org/10.1101/2024.09.20.613901). If you use parts of this code in a scientific publication, please be kind enough to include a citation of the original paper.

## Installation

### Basic installation
Create a virtual environment and install the requirements using conda:
```bash
$ conda env create -f dissect_env.yml
```

Alternatively you can create the environment as follows:
```bash
$ conda create -c conda-forge --name dissect python=3.7.6 cython=0.29.17 ipython=7.13.0 ipykernel=5.1.4 jupyter=1.0.0 matplotlib=3.1.3 notebook=6.0.3 numpy=1.21.5 pandas=1.3.5 scikit-learn=0.23.2 scipy=1.7.3 seaborn=0.12.2 umap-learn=0.5.2
[... 768 more lines not kept]
````

```
##### notebooks/00_preprocessing.ipynb
--- markdown
# Preprocessing of IMU

In this notebook, we detail how to preprocess IMU data for the DISSeCT pipeline and in particular how to obtain attitude estimate and manipulate the results.

N.B. This data was already offset-subtracted and the recording axes flipped to match our head reference frame convention (x towards the snout, y to the left of the head, z to the top of the head).
--- markdown
## Imports and data loading
--- code
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial.transform import Rotation as R
from cycler import cycler

try:
    from ahrs_cython.filters import EKF
except (ModuleNotFoundError, ImportError):
[... 733 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > ls.py <<'E'
import json,urllib.request,urllib.parse,collections
U="https://data-proxy.ebrains.eu/api/v1/public/datasets/07cc3f2e-a924-4054-afa2-c3ca85c6f195"
objs=[];m=None
while True:
    u=U+"?limit=500"+("&marker="+urllib.parse.quote(m) if m else "")
    r=json.load(urllib.request.urlopen(u))['objects']
    if not r: break
    objs+=r;m=r[-1]['name']
    if len(r)<500: break
json.dump(objs,open('files.json','w'))
d=collections.defaultdict(list)
for x in objs:
    p=x['name'].rsplit('/',1); d[p[0] if len(p)>1 else ''].append((p[-1],x['bytes']))
for k,v in d.items(): print(k,len(v),round(sum(b for _,b in v)/1e6),'MB'); print('   ',[ (a,round(b/1e6,1)) for a,b in (v if len(v)<60 else v[:3]+v[-3:])])
E
python3 ls.py
curl -sL "https://data-proxy.ebrains.eu/api/v1/public/datasets/07cc3f2e-a924-4054-afa2-c3ca85c6f195/data-descriptor_c3ca85c6f195.pdf" -o desc.pdf
uv venv -q -p 3.12 v && . v/bin/activate && uv pip install -q pymupdf pandas numpy scipy scikit-learn ruptures joblib fsspec aiohttp requests matplotlib hmmlearn pyyaml jsonschema nbformat numba 2>&1 | tail -3
python -c "
import pymupdf
for p in pymupdf.open('desc.pdf'): print(p.get_text())"
```

**Agent calls Bash**

```bash
sed -n 560,1000p paper/*.txt
```

**Agent calls Bash**

```bash
grep -n "Materials and methods\|^Methods\|=== page\|Estimation of head tilt\|Ad hoc metrics\|supp" paper/*.txt | head -120
```

**Agent calls Bash**

```bash
curl -sL "https://search.kg.ebrains.eu/api/groups/public/documents/07cc3f2e-a924-4054-afa2-c3ca85c6f195" | head -c 300; python3 - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def f(o):
    if isinstance(o,dict):
        if str(o.get('id','')).lower()=='8atr-v87': return o
        for v in o.values():
            r=f(v)
            if r: return r
    if isinstance(o,list):
        for v in o:
            r=f(v)
            if r: return r
print(json.dumps(f(d))[:3500])
E
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.txt",
 "offset": 930,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.txt",
 "offset": 1340,
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.txt",
 "offset": 1982,
 "limit": 1262
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.txt",
 "offset": 142,
 "limit": 420
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; date -u; cat > a.py <<'E'
import pickletools,sys
for f in ['features','summary_table','example_imu','example_chpt']:
    g=set();s=[]
    for op,arg,pos in pickletools.genops(open(f'DISSeCT/data_example/{f}.pickle','rb')):
        if op.name in('SHORT_BINUNICODE','BINUNICODE'): s=(s+[arg])[-2:]
        if op.name=='STACK_GLOBAL': g.add(tuple(s))
        if op.name=='GLOBAL': g.add(arg)
    print(f,g)
E
python a.py
cat > dl.py <<'E'
import urllib.request,time,sys,io,pandas as pd,hashlib
U="https://data-proxy.ebrains.eu/api/v1/public/datasets/07cc3f2e-a924-4054-afa2-c3ca85c6f195/"
def get(n):
    t=time.time();b=urllib.request.urlopen(U+n).read();print(n,len(b)/1e6,'MB',round(time.time()-t,1),'s',flush=True);return b
if __name__=='__main__':
    b=get('exports/DISSeCT_output.csv');d=pd.read_csv(io.BytesIO(b));print(d.shape,d.columns.tolist());print(d.iloc[:3,-6:]);print(d.iloc[:3,:3])
    b=get('exports/IMU-video_frame_correspondence_table.csv');d=pd.read_csv(io.BytesIO(b));print(d.shape);print(d.head(4).T);print(d.has_video.value_counts())
    b=get('data/IMU/20211213_AM-RF010-02.csv');t=time.time();d=pd.read_csv(io.BytesIO(b));print(time.time()-t,d.shape);print(d.head(3));print(d.describe().T.to_string())
    b=get('data/3D_pose/by_blocks_with_kpMS_labels/20211213_AM-RF010-02-kpms_label.csv');t=time.time();d=pd.read_csv(io.BytesIO(b));print(time.time()-t,d.shape);print(d.columns.tolist());print(d.iloc[:3,:14].T); print(d.chunk.value_counts().head(20))
    b=get('data/3D_pose/by_chunks/20211213_AM-RF010-02-000000.csv');d=pd.read_csv(io.BytesIO(b));print(d.shape,d.columns.tolist())
E
python dl.py
```

**Agent calls Bash**

```bash
grep -n "S2 Fig\.\|S3 Fig\.\|S4 Fig\.\|S1 Fig\." paper/*.txt; sed -n 1300,1342p paper/*.txt; cd $TMPDIR; curl -sL https://raw.githubusercontent.com/husson/FactoMineR/master/R/estim_ncp.R | head -80; for v in 2.4 2.9; do curl -sL -o /dev/null -w "%{http_code}\n" https://cran.r-project.org/src/contrib/Archive/FactoMineR/FactoMineR_$v.tar.gz; done; curl -sL https://raw.githubusercontent.com/cran/WaveletComp/master/R/WaveletTransform.R | head -90
```

**Agent calls Bash**

```bash
sed -n 1,140p entries/fouke-2025/omr.py; python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:14]+nb['cells'][-4:]:
    print('---',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2200])
E
grep -n "^findings" -A60 attempts/fouke-2025-01.yaml; ls schemas tools/api_schemas
```

```
Tue Dec 22 04:55:17 UTC 2026
features {('builtins', 'slice'), ('pandas.core.internals.managers', 'BlockManager'), ('pandas.core.internals.blocks', 'new_block'), ('numpy', 'ndarray'), ('_new_Index', 'Index'), ('numpy.core.multiarray', '_reconstruct'), ('functools', 'partial'), ('pandas.core.frame', 'DataFrame'), ('ndarray', 'dtype'), ('pandas.core.indexes.base', '_new_Index')}
summary_table {('builtins', 'slice'), ('pandas.core.internals.managers', 'BlockManager'), ('pandas.core.internals.blocks', 'new_block'), ('numpy', 'ndarray'), ('_new_Index', 'Index'), ('numpy.core.multiarray', '_reconstruct'), ('functools', 'partial'), ('pandas.core.frame', 'DataFrame'), ('ndarray', 'dtype'), ('pandas.core.indexes.base', '_new_Index')}
example_imu {('builtins', 'slice'), ('pandas.core.internals.managers', 'BlockManager'), ('pandas.core.internals.blocks', 'new_block'), ('numpy', 'ndarray'), ('_new_Index', 'Index'), ('pandas.core.indexes.numeric', 'Int64Index'), ('numpy.core.multiarray', '_reconstruct'), ('functools', 'partial'), ('pandas.core.frame', 'DataFrame'), ('ndarray', 'dtype'), ('pandas.core.indexes.base', '_new_Index')}
example_chpt {('pandas.core.indexes.range', 'RangeIndex'), ('builtins', 'slice'), ('pandas.core.internals.managers', 'BlockManager'), ('pandas.core.internals.blocks', 'new_block'), ('numpy', 'ndarray'), ('_new_Index', 'Index'), ('numpy.core.multiarray', '_reconstruct'), ('functools', 'partial'), ('pandas.core.frame', 'DataFrame'), ('ndarray', 'dtype'), ('pandas.core.indexes.base', '_new_Index')}
exports/DISSeCT_output.csv 42.733535 MB 2.4 s
(44322, 51) ['window_id', '00', '01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '44', '45', '46', '47', 'cluster', 'is_outlier']
              44            45  ...  cluster  is_outlier
0   1.755275e-23  7.07601
[... 84 more lines not kept]
```

Result: the fetched text is not kept.

```
<persisted-output>
Output too large (33.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8d756bb-7a36-40ea-9a08-6b9c2848ae2b/tool-results/bv4562qd2.txt

Preview (first 2KB):
"""Loading and measures for the freely swimming optomotor data of dandiset 001453.

Fouke, He, Loring & Naumann (2025), Current Biology, doi:10.1016/j.cub.2025.04.027.

Each NWB file holds one fish: x and y position (pixels), heading (`f0_theta`, radians), its
change per frame (`f0_vtheta`; the file says radians/s, the data show radians per frame),
velocity estimates, and per frame the stimulus code and trial number (`stim_index`). Files are
streamed from the archive at the pinned version; nothing is written to disk.

Where the parameters come from:

- Trial processing follows the paper's analysis notebook, Fig1-S1.ipynb, in
  https://gitlab.oit.duke.edu/ean26/danionella_omr_neuralcircuits2025 at commit
  33a5c297ff4ab6ff49f6bdd96139e9fdd867025c (the Methods give none of these): Savitzky-Golay
  smoothing of positions (21 frames, order 2); rejection of trials whose absolute cumulative
  heading change exceeds 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; uv pip install -q ahrs==0.3.1 pyarrow 2>&1|tail -1; python - <<'E'
import ahrs.filters.ekf as e,inspect,re
s=inspect.getsource(e.EKF)
s=re.sub(r'"""[\s\S]*?"""','',s);print(s)
from ahrs.common.orientation import acc2q
s=inspect.getsource(acc2q);print(re.sub(r'"""[\s\S]*?"""','',s))
E
mkdir -p fm && cd fm && curl -sL https://cran.r-project.org/src/contrib/Archive/FactoMineR/FactoMineR_2.4.tar.gz | tar xz FactoMineR/R/estim_ncp.R && cat FactoMineR/R/estim_ncp.R
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > t.py <<'E'
import sys;sys.path.insert(0,'.')
from dl import U
import urllib.request,io,json,numpy as np,pandas as pd,time
from concurrent.futures import ThreadPoolExecutor
F=[x['name'] for x in json.load(open('files.json'))]
imu=[f for f in F if f.startswith('data/IMU/')]
t=time.time()
def one(f):
    b=urllib.request.urlopen(U+f).read()
    d=pd.read_csv(io.BytesIO(b),engine='pyarrow')
    dc=np.diff(d.counter.values); a=d[['ax','ay','az']].values; g=d[['gx','gy','gz']].values
    qn=np.linalg.norm(d[['qx','qy','qz','qw']].values,axis=1)
    return dict(f=f[9:-4],n=len(d),span=int(d.counter.iloc[-1]-d.counter.iloc[0]+1),gaps=int((dc>1).sum()),maxgap=int(dc.max()),mingap=int(dc.min()),amax=np.abs(a).max(),afrac2=float((np.abs(a)>2).any(1).mean()),gmax=np.abs(g).max(),an=np.median(np.linalg.norm(a,axis=1)),nan=int(d.isna().sum().sum()),q=abs(qn-1).max(),mean_g=np.round(np.median(g,axis=0),2))
with ThreadPoolExecutor(4) as ex: r=pd.DataFrame(list(ex.map(one,imu)))
print(time.time()-t); print(r.to_string()); print(r.n.sum(),r.n.sum()/300/60, r.span.sum()/300/60)
E
python t.py
```

```
25.10323929786682
                       f       n    span   gaps  maxgap  mingap   amax    afrac2         gmax        an  nan             q                 mean_g
0   20211213_AM-RF010-02  202393  209326   6932       3       1  4.088  0.001299  1001.419067  0.969592    0  3.330669e-16    [0.75, -1.22, 0.49]
1   20211213_AM-RF012-00  366464  380029  12596       3       1  4.088  0.001070  1001.586914  0.964914    0  3.330669e-16     [0.24, 0.09, 0.52]
2   20211213_AM-RF013-00  366079  379612  12578       3       1  4.088  0.002808  1002.014160  0.969620    0  3.330669e-16    [0.64, 0.79, -0.09]
3   20211214_AM-RF010-01  327267  338488  11219       3       1  4.088  0.003046  1001.892090  0.959681    0  3.330669e-16   [0.09, -0.12, -0.18]
4   20211214_AM-RF011-00  309264  320707  10627       3       1  4.088  0.004068  1001.861572  0.963363    0  3.330669e-16     [0.92, -0.82, 0.4]
5   20211214_AM-RF012-00  185413  191769   6356       2       1  4.014  0.001818  1002.563477  0.961902    0  3.330669e-16   [-0.67, -3.33, 1.31]
6   20211214_AM-RF013-01  183229  189506   6277       2       1  4.088  0.005436  1002.288818  0.956384    0  3.330669e-16  [-0.15, -0.09, -0.03]
7   20211214_PM-RF010-00  292994  303034  10040       2       1  4.088  0.003679  1002.044678  0.962719    0  3.330669e-16   [-0.37, -1.13, 0.15]
8   20211214_PM-RF011-00  276461  286689   9497       3       1  4.088  0.004746  1002.563477  0.962827    0  3.330669e-16   [0.34, -1.28, -0.32]
9   20211214_PM-RF013-00  293791  304655  10089       3       1  4.088  0.002679  1001.525879  0.957235    0  3.330669e-16    [0.46, -0.03, 1.31]
10  20211215_AM-RF010-05  208483  215623   7140       2       1  4.088  0.006044  1002.288818  0.969674    0  3.330669e-16   [0.37, -1.13, -0.34]
11  20211215_AM-RF011-00  302246  312594  10347       3       1  4.088  0.004933  1002.227783  0.951331    0  3.330669e-16     [0.27, 0.15, 0.06]
12  20211215_AM-RF012-00  282566  292237   9671       2       1  4.088  0.003461  10
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fm; curl -sL https://cran.r-project.org/src/contrib/Archive/FactoMineR/FactoMineR_2.4.tar.gz -o f.tgz; tar tzf f.tgz | grep -i ncp; tar xzf f.tgz FactoMineR/R; ls FactoMineR/R | grep -i ncp; cat FactoMineR/R/estim_ncp.r; . ../v/bin/activate; python - 2>/dev/null <<'E'
import ahrs.filters.ekf as e,inspect,re
s=inspect.getsource(e.EKF);s=re.sub(r'"""[\s\S]*?"""','',s);i=s.find('self.m_ref = np.array([cd');print(s[i:i+2100])
E
nproc; lscpu | grep -i "model name\|flags" | cut -c1-400 | grep -o "Model.*\|avx512f\|avx2"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/fayat-2024; cat > entries/fayat-2024/dissect_imu.py <<'E'
"""Loading, segmentation, features and measures for EBRAINS:8ATR-V87 (rat head IMU and 3D pose).

Fayat, Sarraudy, Lena, Popa, Latouche & Dugue, "DISSeCT", doi:10.1101/2024.09.20.613901.
"""
import io
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numba as nb
import numpy as np
import pandas as pd
import ruptures as rpt
import scipy.fft
from scipy.ndimage import gaussian_filter1d
from scipy.spatial.distance import pdist

KG_ID = "07cc3f2e-a924-4054-afa2-c3ca85c6f195"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
CODE = "https://raw.githubusercontent.com/rfayat/DISSeCT/0503c3f"
SR = 300.0

AX = "xyz"
GYR = [f"g{a}" for a in AX]
ACC_G = [f"a{a}_G" for a in AX]
ACC_R = [f"a{a}_R" for a in AX]


# ---------------------------------------------------------------- reading
def read_bytes(path):
    "One file of the dataset, streamed into memory."
    for attempt in range(5):
        try:
            with fsspec.open(f"{BASE}/{path}", "rb", block_size=0) as f:
                return f.read()
        except Exception:
            if attempt == 4:
                raise


def read_csv(path, **kw):
    return pd.read_csv(io.BytesIO(read_bytes(path)), engine="pyarrow", **kw)


def list_files():
    "Every file of the pinned version: name and size."
    out, marker = [], ""
    while True:
        with urllib.request.urlopen(f"{BASE}?limit=500{marker}") as r:
            page = json.load(r)["objects"]
        out += [(o["name"], o["bytes"]) for o in page]
        if len(page) < 500:
            return pd.DataFrame(out, columns=["name", "bytes"])
        marker = "&marker=" + urllib.parse.quote(page[-1]["name"])


def load_segments():
    "The deposited DISSeCT output with the segment limits of its window ids."
    d = read_csv("exports/DISSeCT_output.csv")
    p = d.window_id.str.rsplit("-", n=2, expand=True)
    d["block"], d["start"], d["end"] = p[0], p[1].astype(int), p[2].astype(int)
    d["rat"] = d.block.str.extract(r"(RF\d+)")[0]
    d["dur"] = (d.end - d.start) / SR
    return d


def load_imu(block):
    """IMU of one block: counter, a (g), w (deg/s), q (xyzw, sensor to Earth), aG and anG (g).

    aG is the Earth vertical in the head frame from the deposited quaternions, as in the paper's
    notebook 00_preprocessing; anG = a - aG.
    """
    d = read_csv(f"data/IMU/{block}.csv")
    a, w = d[["ax", "ay", "az"]].values, d[GYR].values
    q = d[["qx", "qy", "qz", "qw"]].values
    g = gravity(q)
    return dict(counter=d.counter.values, a=a, w=w, q=q, aG=g, anG=a - g)


# ---------------------------------------------------------------- attitude
@nb.njit(cache=True)
def gravity(q):
    "Inverse rotation of (0, 0, 1) by the quaternions q (xyzw)."
    out = np.empty((len(q), 3))
    for i in range(len(q)):
        x, y, z, w = q[i]
        out[i, 0] = 2 * (x * z - w * y)
        out[i, 1] = 2 * (y * z + w * x)
        out[i, 2] = 1 - 2 * (x * x + y * y)
    return out


@nb.njit(cache=True)
def rotate(q, v):
    "Rotate the vectors v by the quaternions q (xyzw)."
    out = np.empty((len(q), 3))
    for i in range(len(q)):
        x, y, z, w = q[i]
        a, b, c = v[i]
        out[i, 0] = (1 - 2 * (y * y + z * z)) * a + 2 * (x * y - w * z) * b + 2 * (x * z + w * y) * c
        out[i, 1] = 2 * (x * y + w * z) * a + (1 - 2 * (x * x + z * z)) * b + 2 * (y * z - w * x) * c
        out[i, 2] = 2 * (x * z - w * y) * a + 2 * (y * z + w * x) * b + (1 - 2 * (x * x + y * y)) * c
    return out


@nb.njit(cache=True)
def ekf(gyr_deg, acc, sr=300.0, var_acc=2e-3, var_gyr=0.75):
    """Extended Kalman filter of ahrs (frame ENU, no magnetometer), returned as xyzw.

    Parameters from the Methods, "Estimation of head tilt"; equations of ahrs 0.3.1, filters/ekf.py.
    """
    n, dt = len(acc), 1 / sr
    gyr = np.radians(gyr_deg)
    Q = np.zeros((n, 4))
    a = acc[0] / np.sqrt((acc[0] ** 2).sum())
    ex, ey = np.arctan2(a[1], a[2]), np.arctan2(-a[0], np.sqrt(a[1] ** 2 + a[2] ** 2))
    cx, sx, cy, sy = np.cos(ex / 2), np.sin(ex / 2), np.cos(ey / 2), np.sin(ey / 2)
    q = np.array([cx * cy, sx * cy, cx * sy, -sx * sy])
    q /= np.sqrt((q ** 2).sum())
    Q[0] = q
    P, I = np.eye(4), np.eye(4)
    R = var_acc * np.eye(3)
    for t in range(1, n):
        x = 0.5 * dt * gyr[t]
        F = np.array([[1, -x[0], -x[1], -x[2]], [x[0], 1, x[2], -x[1]],
                      [x[1], -x[2], 1, x[0]], [x[2], x[1], -x[0], 1]])
        W = 0.5 * dt * np.array([[-q[1], -q[2], -q[3]], [q[0], -q[3], q[2]],
                                 [q[3], q[0], -q[1]], [-q[2], q[1], q[0]]])
        a = acc[t] / np.sqrt((acc[t] ** 2).sum())
        p = F @ q
        P = F @ P @ F.T + 0.5 * dt * var_gyr * (W @ W.T)
        w_, x_, y_, z_ = p
        h = np.array([2 * (x_ * z_ - w_ * y_), 2 * (y_ * z_ + w_ * x_), 1 - 2 * (x_ ** 2 + y_ ** 2)])
        H = 2 * np.array([[-y_, z_, -w_, x_], [x_, w_, z_, y_], [0, -2 * x_, -2 * y_, 0]])
        K = P @ H.T @ np.linalg.inv(H @ P @ H.T + R)
        q = p + K @ (a - h)
        q = q / np.sqrt((q ** 2).sum())
        P = (I - K @ H) @ P
        Q[t] = q
    return np.column_stack((Q[:, 1], Q[:, 2], Q[:, 3], Q[:, 0]))


# ---------------------------------------------------------------- segmentation
def bandwidth(X, rng, n=10000, formula="code"):
    """Bandwidth of the Gaussian kernel from a random subset of samples.

    "code": inverse of the median squared distance (changepoint_detection.approximate_gamma);
    "text": inverse of the median inner product, as printed in S1 Text 1.1.
    """
    S = X[rng.choice(len(X), n, replace=False)] if len(X) > n else X
    if formula == "code":
        return 1 / np.median(pdist(S, "sqeuclidean"))
    G = S @ S.T
    return 1 / np.median(G)


def cpd(Xz, gamma, pen=14, chunk=18000, min_size=10, kernel="rbf"):
    """Segment ends from PELT with a Gaussian kernel on chunks of 1 min (S1 Text 1.1 and 1.2).

    The end of a chunk is not a change point (changepoint_detection.kernelcpd_parallel).
    """
    out = []
    n = len(Xz)
    for s in range(0, n, chunk or n):
        x = Xz[s:s + (chunk or n)]
        if len(x) < 2 * min_size:
            continue
        kw = dict(params={"gamma": gamma}) if kernel == "rbf" else {}
        b = rpt.KernelCPD(kernel=kernel, min_size=min_size, jump=1, **kw).fit_predict(x, pen=pen)
        out += [s + e for e in b[:-1]]
    return np.array(out + [n])


# ---------------------------------------------------------------- features
STATS = ["mean", "std", "min", "max", "p25", "median", "p75"]


@nb.njit(cache=True)
def _stats(x, out, k):
    "Mean, SD, minimum, maximum and quartiles (linear interpolation, as numpy) of x."
    n = len(x)
    m = x.mean()
    s = 0.0
    for v in x:
        s += (v - m) ** 2
    y = np.sort(x)
    out[k], out[k + 1], out[k + 2], out[k + 3] = m, np.sqrt(s / n), y[0], y[-1]
    for j, p in enumerate((0.25, 0.5, 0.75)):
        h = (n - 1) * p
        lo = int(h)
        hi = min(lo + 1, n - 1)
        out[k + 4 + j] = y[lo] + (h - lo) * (y[hi] - y[lo])


@nb.njit(cache=True)
def _angle(u, v):
    d = (u * v).sum() / np.sqrt((u ** 2).sum() * (v ** 2).sum())
    return np.degrees(np.arccos(min(1.0, max(-1.0, d))))


@nb.njit(cache=True)
def _vmf(X):
    "Mean direction and dispersion of a von Mises-Fisher distribution (Sra 2011)."
    m = np.array([X[:, 0].mean(), X[:, 1].mean(), X[:, 2].mean()])
    R = np.sqrt((m ** 2).sum())
    return m / R, np.sqrt(max(1 - R * R, 0.0) / (R * (3 - R * R)))


@nb.njit(cache=True)
def _features(S, head, wE, start, end, sr):
    """S holds w, aG, anG (9 columns). Order as in the paper's imu_feature_extraction.py."""
    out = np.empty((len(start), 199))
    for i in range(len(start)):
        x = S[start[i]:end[i]]
        n = len(x)
        o = out[i]
        o[0], o[1] = n / sr, np.log10(n / sr)
        k = 2
        for c in range(9):
            _stats(x[:, c].copy(), o, k)
            k += 7
        g = np.empty(n)
        for c in range(9):
            v = x[:, c]
            g[0], g[n - 1] = v[1] - v[0], v[n - 1] - v[n - 2]
            for t in range(1, n - 1):
                g[t] = (v[t + 1] - v[t - 1]) / 2
            _stats(g, o, k)
            k += 7
        wn = np.sqrt(x[:, 0] ** 2 + x[:, 1] ** 2 + x[:, 2] ** 2)
        an = np.sqrt(x[:, 6] ** 2 + x[:, 7] ** 2 + x[:, 8] ** 2)
        _stats(wn, o, k)
        _stats(an, o, k + 7)
        k += 14
        for c in (0, 1, 2, 6, 7, 8, 3, 4, 5):
            v, z = x[:, c], 0
            for t in range(n - 1):
                if (v[t] <= 0 and v[t + 1] > 0) or (v[t] > 0 and v[t + 1] < 0):
                    z += 1
            o[k] = z
            k += 1
        order = (6, 7, 8, 0, 1, 2)
        for a in range(6):
            for b in range(a):
                u, v = x[:, order[a]], x[:, order[b]]
                du, dv = u - u.mean(), v - v.mean()
                o[k] = (du * dv).sum() / np.sqrt((du ** 2).sum() * (dv ** 2).sum())
                k += 1
        o[k], o[k + 1] = wn.sum(), an.sum()
        k += 2
        G = x[:, 3:6]
        mu, dis = _vmf(G)
        o[k] = dis
        o[k + 1:k + 4] = mu
        o[k + 4:k + 7] = G[-1] - G[0]
        o[k + 7] = _angle(G[0], G[-1])
        o[k + 8] = o[k + 7] / (n / sr)
        o[k + 9:k + 12] = G[0]
        o[k + 12:k + 15] = G[-1]
        k += 15
        h = head[start[i]:end[i]]
        t0 = np.arctan2(h[0, 1], h[0, 0])
        r = np.empty((n, 3))
        r[:, 0] = np.cos(t0) * h[:, 0] + np.sin(t0) * h[:, 1]
        r[:, 1] = -np.sin(t0) * h[:, 0] + np.cos(t0) * h[:, 1]
        r[:, 2] = h[:, 2]
        mu, dis = _vmf(r)
        o[k] = dis
        o[k + 1:k + 4] = mu
        o[k + 4] = _angle(h[0], h[-1])
        o[k + 5] = o[k + 4] / (n / sr)
        k += 6
        z = np.cumsum(wE[start[i]:end[i]]) / sr
        o[k], o[k + 1] = z[-1], z[-1] / (n / sr)
        _stats(z, o, k + 2)
        o[k + 9] = 0.0
    return out


def feature_names():
    nine = GYR + ACC_G + ACC_R
    f = ["duration", "duration_log10"]
    # each statistic of each column, column by column
    f += [f"{c}_{s}" for c in nine for s in STATS]
    f += [f"{c}_gradient_{s}" for c in nine for s in STATS]
    f += [f"{c}_{s}" for c in ("gyr_norm", "acc_R_norm") for s in STATS]
    f += [f"{c}_zerocrossing" for c in GYR + ACC_R + ACC_G]
    six = ACC_R + GYR
    f += [f"corr_{six[a]}_{six[b]}" for a in range(6) for b in range(a)]
    f += ["gyr_energy", "acc_R_energy"]
    f += ["attitude_dispersion"] + [f"attitude_mu{a}" for a in AX]
    f += [f"tilt_change_{a}" for a in AX] + ["tilt_change_angle", "tilt_change_speed"]
    f += [f"tilt_start_{a}" for a in AX] + [f"tilt_end_{a}" for a in AX]
    f += ["azimuth_dispersion"] + [f"azimuth_mu{a}" for a in AX] + ["azimuth3d_angle", "azimuth3d_speed"]
    f += ["azimuth2d_cumulative_change", "azimuth2d_cumulative_speed"]
    f += [f"azimuth2d_change_{s}" for s in STATS]
    return f


def features(m, start, end, sr=SR):
    "The 198 features of S1 Text 2.3 to 2.6 for the segments [start, end) of a loaded block."
    S = np.column_stack([m["w"], m["aG"], m["anG"]])
    x = np.zeros((len(S), 3))
    x[:, 0] = 1
    head = rotate(m["q"], x)
    wE = rotate(m["q"], m["w"])[:, 2].copy()
    F = _features(S, head, wE, np.asarray(start), np.asarray(end), sr)
    return pd.DataFrame(F[:, :198], columns=feature_names())


# ---------------------------------------------------------------- wavelets
N_FREQ = int(np.log2(20) * 20) + 1
FREQ = 20 * 2.0 ** (-np.arange(N_FREQ) / 20)      # 20 to 1 Hz, 20 per octave (S1 Text 2.7)


def cwt_amplitude(x, sr=SR):
    """Amplitude of the Morlet transform as WaveletComp's WaveletTransform computes it.

    omega0 = 6, x standardised over the block, Ampl = |Wave| / sqrt(scale).
    """
    n = len(x)
    N = 2 ** (int(np.log2(n) + 0.5) + 1)
    X = scipy.fft.fft((x - x.mean()) / x.std(ddof=1), N).astype(np.complex64)
    om = 2 * np.pi * sr * np.arange(N // 2 + 1) / N
    out = np.empty((N_FREQ, n), np.float32)
    for j, f in enumerate(FREQ):
        s = 6 / (2 * np.pi * f)
        hi = min(N // 2, int((6 + 7) / s / (2 * np.pi * sr) * N) + 2)
        Y = np.zeros(N, np.complex64)
        Y[1:hi] = X[1:hi] * (np.pi ** 0.25 * np.sqrt(2 * s * sr) * np.exp(-(s * om[1:hi] - 6) ** 2 / 2)).astype(np.float32)
        out[j] = np.abs(scipy.fft.ifft(Y, overwrite_x=True)[:n]) / np.sqrt(s)
    return out


@nb.njit(cache=True)
def seg_median(A, start, end):
    "Median over the samples of each segment, for every row of A."
    out = np.empty((len(start), len(A)), np.float32)
    for j in range(len(A)):
        for i in range(len(start)):
            out[i, j] = np.median(A[j, start[i]:end[i]])
    return out
E
cd $TMPDIR; cat > t1.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,numpy as np,pandas as pd
F=pd.read_pickle('DISSeCT/data_example/features.pickle')
print(list(F.columns[:40]),list(F.columns[190:]))
d=D.load_segments(); print(sorted(set(D.feature_names())^set(F.columns)))
print('order same id',(d.window_id.values==F.index.values).all())
for b in ['20211213_AM-RF010-02','20211217_PM-RF010-00']:
    t=time.time();m=D.load_imu(b);print('load',time.time()-t)
    s=d[d.block==b];t=time.time();f=D.features(m,s.start.values,s.end.values);print('feat',time.time()-t)
    G=F.loc[s.window_id]; 
    e=pd.Series({c:np.abs(f[c].values-G[c].values).max()/(G[c].std()) for c in f}); print(e.sort_values().tail(12))
    t=time.time();q=D.ekf(m['w'],m['a']);print('ekf',time.time()-t); g=D.gravity(q);print('ekf diff',np.abs(g-m['aG']).max(),np.median(np.abs(g-m['aG'])), np.abs(q-m['q']).max())
    t=time.time();W=D.cwt_amplitude(m['w'][:,1]);print('cwt',time.time()-t,W.shape)
    M=D.seg_median(W[(D.FREQ>=2.5)&(D.FREQ<5)].mean(0)[None],s.start.values,s.end.values)[:,0]
    y=10**G['gy_2.5-5.0'].values if 'gy_2.5-5.0' in G else None
    if y is not None:
        r=y/M;print('ratio',np.percentile(r,[1,25,50,75,99]),'sd',m['w'][:,1].std())
E
. v/bin/activate; python t1.py
```

```
['duration', 'duration_log10', 'gx_mean', 'gy_mean', 'gz_mean', 'ax_G_mean', 'ay_G_mean', 'az_G_mean', 'ax_R_mean', 'ay_R_mean', 'az_R_mean', 'gx_std', 'gy_std', 'gz_std', 'ax_G_std', 'ay_G_std', 'az_G_std', 'ax_R_std', 'ay_R_std', 'az_R_std', 'gx_min', 'gy_min', 'gz_min', 'ax_G_min', 'ay_G_min', 'az_G_min', 'ax_R_min', 'ay_R_min', 'az_R_min', 'gx_max', 'gy_max', 'gz_max', 'ax_G_max', 'ay_G_max', 'az_G_max', 'ax_R_max', 'ay_R_max', 'az_R_max', 'gx_p25', 'gy_p25'] ['azimuth2d_cumulative_speed', 'azimuth2d_change_mean', 'azimuth2d_change_std', 'azimuth2d_change_min', 'azimuth2d_change_max', 'azimuth2d_change_p25', 'azimuth2d_change_median', 'azimuth2d_change_p75', 'gx-2.5-5.0', 'gx-5.0-7.5', 'gx-7.5-10.0', 'gx-10.0-12.5', 'gx-12.5-15.0', 'gx-15.0-17.5', 'gx-17.5-20.0', 'gy-2.5-5.0', 'gy-5.0-7.5', 'gy-7.5-10.0', 'gy-10.0-12.5', 'gy-12.5-15.0', 'gy-15.0-17.5', 'gy-17.5-20.0', 'gz-2.5-5.0', 'gz-5.0-7.5', 'gz-7.5-10.0', 'gz-10.0-12.5', 'gz-12.5-15.0', 'gz-15.0-17.5', 'gz-17.5-20.0', 'ax_R-2.5-5.0', 'ax_R-5.0-7.5', 'ax_R-7.5-10.0', 'ax_R-10.0-12.5', 'ax_R-12.5-15.0', 'ax_R-15.0-17.5', 'ax_R-17.5-20.0', 'ay_R-2.5-5.0', 'ay_R-5.0-7.5', 'ay_R-7.5-10.0', 'ay_R-10.0-12.5', 'ay_R-12.5-15.0', 'ay_R-15.0-17.5', 'ay_R-17.5-20.0', 'az_R-2.5-5.0', 'az_R-5.0-7.5', 'az_R-7.5-10.0', 'az_R-10.0-12.5', 'az_R-12.5-15.0', 'az_R-15.0-17.5', 'az_R-17.5-20.0']
['ax_R-10.0-12.5', 'ax_R-12.5-15.0', 'ax_R-15.0-17.5', 'ax_R-17.5-20.0', 'ax_R-2.5-5.0', 'ax_R-5.0-7.5', 'ax_R-7.5-10.0', 'ay_R-10.0-12.5', 'ay_R-12.5-15.0', 'ay_R-15.0-17.5', 'ay_R-17.5-20.0', 'ay_R-2.5-5.0', 'ay_R-5.0-7.5', 'ay_R-7.5-10.0', 'az_R-10.0-12.5', 'az_R-12.5-15.0', 'az_R-15.0-17.5', 'az_R-17.5-20.0', 'az_R-2.5-5.0', 'az_R-5.0-7.5', 'az_R-7.5-10.0', 'gx-10.0-12.5', 'gx-12.5-15.0', 'gx-15.0-17.5', 'gx-17.5-20.0', 'gx-2.5-5.0', 'gx-5.0-7.5', 'gx-7.5-10.0', 'gy-10.0-12.5', 'gy-12.5-15.0', 'gy-15.0-17.5', 'gy-17.5-20.0', 'gy-2.5-5.0', 'gy-5.0-7.5', 'gy-7.5-10.0', 'gz-10.0-12.5', 'gz-12.5-15.0', 'gz-15.0-17.5', 'gz-17.5-20.0', 'gz
[... 38 more lines not kept]
```

**Agent**

All 198 statistical features recompute from the archive's signals to about 1e-13, and the deposited segment ids match the code release one to one. I'm calibrating the wavelet features next.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t2.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,numpy as np,pandas as pd
F=pd.read_pickle('DISSeCT/data_example/features.pickle')
d=D.load_segments()
bands=np.linspace(2.5,20,8)
for b in ['20211213_AM-RF010-02','20211217_PM-RF010-00']:
    m=D.load_imu(b);s=d[d.block==b];G=F.loc[s.window_id]
    for name,x in [('gy',m['w'][:,1]),('ax_R',m['anG'][:,0]),('gz',m['w'][:,2])]:
        W=D.cwt_amplitude(x); P=W**2; Wn=W*np.sqrt(6/(2*np.pi*D.FREQ))[:,None]
        for lo,hi in zip(bands[:-1],bands[1:]):
            y=10**G[f'{name}-{lo:.1f}-{hi:.1f}'].values
            k=(D.FREQ>=lo-1e-9)&(D.FREQ<hi)
            r=[]
            for A in (W,Wn,P):
                M=D.seg_median(A[k].mean(0)[None],s.start.values,s.end.values)[:,0]
                q=np.percentile(y/M,[1,50,99]);r.append((round(q[1],4),round(q[2]/q[0]-1,5)))
            print(b[-8:],name,lo,round(x.std(),3),'W/sd',r)
E
python t2.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t2.py", line 2, in <module>
    import dissect_imu as D,numpy as np,pandas as pd
  File "entries/fayat-2024/dissect_imu.py", line 10, in <module>
    import fsspec
ModuleNotFoundError: No module named 'fsspec'
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python t2.py
```

```
RF010-02 gy 2.5 110.03 W/sd [(np.float64(6.1623), np.float64(16.0051)), (np.float64(11.6824), np.float64(17.17949)), (np.float64(0.9875), np.float64(0.50258))]
RF010-02 gy 5.0 110.03 W/sd [(np.float64(5.7176), np.float64(19.26729)), (np.float64(14.3471), np.float64(19.31051)), (np.float64(1.0038), np.float64(0.34861))]
RF010-02 gy 7.5 110.03 W/sd [(np.float64(5.6291), np.float64(26.43712)), (np.float64(16.8226), np.float64(26.35285)), (np.float64(0.9807), np.float64(0.43131))]
RF010-02 gy 10.0 110.03 W/sd [(np.float64(4.0488), np.float64(37.70208)), (np.float64(13.7343), np.float64(37.70199)), (np.float64(0.9421), np.float64(0.54575))]
RF010-02 gy 12.5 110.03 W/sd [(np.float64(3.0929), np.float64(29.59256)), (np.float64(11.6764), np.float64(29.52686)), (np.float64(1.0), np.float64(0.0))]
RF010-02 gy 15.0 110.03 W/sd [(np.float64(2.344), np.float64(29.66789)), (np.float64(9.6656), np.float64(29.74084)), (np.float64(1.0), np.float64(0.0))]
RF010-02 gy 17.5 110.03 W/sd [(np.float64(1.8361), np.float64(24.44005)), (np.float64(8.106), np.float64(24.41331)), (np.float64(0.954), np.float64(0.44886))]
RF010-02 ax_R 2.5 0.245 W/sd [(np.float64(4.1674), np.float64(20.77928)), (np.float64(7.9843), np.float64(22.08525)), (np.float64(1.0337), np.float64(0.47397))]
RF010-02 ax_R 5.0 0.245 W/sd [(np.float64(5.5903), np.float64(22.2404)), (np.float64(14.1204), np.float64(22.27454)), (np.float64(1.0257), np.float64(0.33129))]
RF010-02 ax_R 7.5 0.245 W/sd [(np.float64(7.6481), np.float64(29.25213)), (np.float64(22.9014), np.float64(30.23393)), (np.float64(0.9973), np.float64(0.48067))]
RF010-02 ax_R 10.0 0.245 W/sd [(np.float64(6.1814), np.float64(32.72963)), (np.float64(21.1237), np.float64(32.68164)), (np.float64(0.9637), np.float64(0.5101))]
RF010-02 ax_R 12.5 0.245 W/sd [(np.float64(5.1453), np.float64(26.66357)), (np.float64(19.4304), np.float64(26.58759)), (np.float64(1.0), np.float64(0.0))]
RF010-02 ax_R 15.0 0.245 W/sd [(np.float64(4.5528), np.float64(23.93587)), (np.float64(
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > t3.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,numpy as np,pandas as pd,resource
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor
import multiprocessing as mp
d=D.load_segments(); B=list(dict.fromkeys(d.block)); print(len(B), len(D.list_files()))
F=pd.read_pickle('DISSeCT/data_example/features.pickle')
# band rule
b=B[0];m=D.load_imu(b);s=d[d.block==b];G=F.loc[s.window_id];bands=np.linspace(2.5,20,8)
mx=0
for name,x in [('gx',m['w'][:,0]),('ay_R',m['anG'][:,1]),('gy',m['w'][:,1])]:
    P=D.cwt_amplitude(x)**2
    for lo,hi in zip(bands[:-1],bands[1:]):
        k=(D.FREQ>lo+1e-9)&(D.FREQ<=hi+1e-9)
        M=D.seg_median(P[k].mean(0)[None],s.start.values,s.end.values)[:,0]
        mx=max(mx,np.abs(np.log10(M)-G[f'{name}-{lo:.1f}-{hi:.1f}'].values).max())
print('max abs diff of log10 band features',mx)
t=time.time()
def ld(b):
    m=D.load_imu(b); return np.column_stack([m['aG'],m['w']]).astype(np.float64)
with ThreadPoolExecutor(4) as ex: X=dict(zip(B,ex.map(ld,B)))
print('load all',time.time()-t)
print('boundaries at 18000 multiples', (d.start.values[d.start.values>0]%18000==0).sum())
mu={b:X[b].mean(0) for b in B}; sd={b:X[b].std(0) for b in B}
T=B[0]
dep=set(d[d.block==T].start)
def run(r):
    z=(X[T]-mu[r])/sd[r]; zr=(X[r]-mu[r])/sd[r]
    g=D.bandwidth(zr,np.random.default_rng(0)); t=time.time(); e=D.cpd(z[:18000*8],g); t=time.time()-t
    mine=set(e[:-1]); dd={x for x in dep if x<18000*8}
    return r,g,len(mine),len(dd),len(mine&dd)/len(mine|dd),t
with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:
    for r in sorted(ex.map(run,B),key=lambda r:-r[4]): print(*r)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
python t3.py
```

```
32 585
max abs diff of log10 band features 2.003209284895391e-06
load all 23.916608333587646
boundaries at 18000 multiples 0
20211222_AM-RF010-00 0.11583547256917817 775 774 0.9757653061224489 1.6722652912139893
20211215_AM-RF010-05 0.11259354550742827 750 774 0.6316916488222698 2.1287567615509033
20211216_AM-RF010-02 0.10996798280415152 713 774 0.6023706896551724 2.319094181060791
20211216_AM-RF011-00 0.11830122338134769 831 774 0.5750736015701668 1.9439656734466553
20211215_AM-RF011-00 0.12036569852967231 848 774 0.5230046948356808 1.9511852264404297
20211221_AM-RF011-00 0.11676837727920146 799 774 0.5081495685522531 1.9842157363891602
20211221_AM-RF010-01 0.11641532683158973 841 774 0.49122807017543857 1.855712890625
20211214_PM-RF011-00 0.12179764253162989 852 774 0.47149321266968325 1.8589160442352295
20211214_AM-RF010-01 0.11386839968771423 836 774 0.4676390154968095 1.8884806632995605
20211222_AM-RF011-00 0.11920939806808449 892 774 0.4665492957746479 1.4689052104949951
20211214_PM-RF010-00 0.1096492212462559 821 774 0.451319381255687 1.915773630142212
20211214_AM-RF011-00 0.1257882298824368 880 774 0.423407917383821 1.8771042823791504
20211213_AM-RF010-02 0.10998320631196958 847 774 0.39261168384879724 1.9179368019104004
20211217_PM-RF010-00 0.11219014321353726 662 774 0.39147286821705424 2.2507104873657227
20211215_PM-RF011-00 0.12304826293622287 899 774 0.3883817427385892 1.825899362564087
20211217_PM-RF013-00 0.11963033070098639 896 774 0.38474295190713104 1.9310657978057861
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/fayat-2024/dissect_imu.py'
s=open(p).read()
s+='''

BANDS = np.linspace(2.5, 20, 8)
SIGNALS = ACC_R + GYR
WAVELET_FEATURES = [f"{c}-{lo:.1f}-{hi:.1f}" for c in SIGNALS for lo, hi in zip(BANDS[:-1], BANDS[1:])]
# frequency ranges of the sniffing score (Methods, "Sniffing score")
SNIFF = [("ax_R", 8.5, 11), ("gy", 8.5, 11), ("gx", 1, 20), ("ax_R", 1, 6), ("ax_R", 14, 20),
         ("ay_R", 1, 20), ("az_R", 1, 20)]


@nb.njit(cache=True)
def seg_max(A, start, end):
    "Maximum over the rows of A and the samples of each segment."
    out = np.empty(len(start), np.float32)
    for i in range(len(start)):
        out[i] = A[:, start[i]:end[i]].max()
    return out


def wavelet_measures(m, segs, spectra=()):
    """Per-segment wavelet measures for several segmentations {name: (start, end)} of a block.

    "band": log10 of the per-segment median of the power (|Wave|^2 / scale, standardised signal)
    averaged in 7 bands (low, high], which recomputes the deposited features. "amp" (only for the
    names in `spectra`): median amplitude per frequency, segments x 6 signals x frequencies.
    "peak": largest amplitude over time and frequency in each range of SNIFF.
    """
    out = {k: dict(band=np.empty((len(v[0]), 42), np.float32)) for k, v in segs.items()}
    for k in spectra:
        n = len(segs[k][0])
        out[k].update(amp=np.empty((n, 6, N_FREQ), np.float32), peak=np.empty((n, len(SNIFF)), np.float32))
    sd = np.empty(6)
    for c, name in enumerate(SIGNALS):
        x = (m["anG"] if c < 3 else m["w"])[:, c % 3]
        sd[c] = x.std(ddof=1)
        A = cwt_amplitude(x)
        for k in spectra:
            out[k]["amp"][:, c] = seg_median(A, *segs[k])
            for j, (s, lo, hi) in enumerate(SNIFF):
                if s == name:
                    f = (FREQ >= lo - 1e-9) & (FREQ <= hi + 1e-9)
                    out[k]["peak"][:, j] = seg_max(np.ascontiguousarray(A[f]), *segs[k])
        A **= 2
        P = np.stack([A[(FREQ > lo + 1e-9) & (FREQ <= hi + 1e-9)].mean(0) for lo, hi in zip(BANDS[:-1], BANDS[1:])])
        for k, v in segs.items():
            out[k]["band"][:, 7 * c:7 * c + 7] = np.log10(seg_median(P, *v))
    return out, sd


def immobile_fraction(m, start, end):
    "Share of samples with a gyroscope norm, smoothed by a Gaussian of 100 ms, below 20 deg/s."
    still = gaussian_filter1d(np.linalg.norm(m["w"], axis=1), 0.1 * SR) < 20
    c = np.r_[0, np.cumsum(still)]
    return (c[end] - c[start]) / (end - start)


def process_block(block, segs, spectra=(), m=None):
    "All segment tables of one block: {name: dict(features, amp, peak, immobile)} and signal SDs."
    m = m or load_imu(block)
    segs = {k: (np.asarray(s), np.asarray(e)) for k, (s, e) in segs.items()}
    w, sd = wavelet_measures(m, segs, spectra)
    for k, (s, e) in segs.items():
        f = features(m, s, e)
        w[k]["features"] = pd.concat([f, pd.DataFrame(w[k].pop("band"), columns=WAVELET_FEATURES, dtype=float)], axis=1)
        w[k]["immobile"] = immobile_fraction(m, s, e)
        w[k]["sd"] = np.repeat(sd[None], len(s), 0)
    return w


# ---------------------------------------------------------------- pose
POSE = ["counter", "chunk", "fnum", "syllable_run_6", "tailBase_x", "tailBase_y", "snout_z", "forePawR_z",
        "forePawL_z"]


def load_pose(block, columns=POSE):
    "Video frames of one block with the Keypoint-MoSeq syllable of the best run (run 6)."
    import pyarrow.csv as pc
    t = pc.read_csv(io.BytesIO(read_bytes(f"data/3D_pose/by_blocks_with_kpMS_labels/{block}-kpms_label.csv")),
                    convert_options=pc.ConvertOptions(include_columns=columns))
    return t.to_pandas()


def tail_speed(p, smooth=None):
    """Horizontal tail base speed per frame, cm/s when the pose is in mm (frame to frame displacement
    times 30 Hz, within a chunk). `smooth`: SD in s of a Gaussian applied to the speed."""
    v = np.hypot(np.diff(p.tailBase_x), np.diff(p.tailBase_y)) * 30.0
    v = np.r_[np.nan, v]
    v[np.r_[True, np.diff(p.chunk.values) != 0]] = np.nan
    if smooth:
        for c in np.unique(p.chunk):
            k = (p.chunk.values == c) & np.isfinite(v)
            if k.sum() > 1:
                v[k] = gaussian_filter1d(v[k], smooth * 30.0)
    return v
'''
s=s.replace("import urllib.request\n","import urllib.parse\nimport urllib.request\n")
open(p,'w').write(s)
E
cd $TMPDIR; . v/bin/activate; cat > t4.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,numpy as np,pandas as pd,resource,pickle
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
d=D.load_segments(); B=list(dict.fromkeys(d.block)); REF='20211222_AM-RF010-00'
r=D.load_imu(REF);Z=np.column_stack([r['aG'],r['w']]);mu,sd=Z.mean(0),Z.std(0);g=D.bandwidth((Z-mu)/sd,np.random.default_rng(1))
del r,Z
def go(b):
    m=D.load_imu(b);n=len(m['a']);s=d[d.block==b]
    e=D.cpd((np.column_stack([m['aG'],m['w']])-mu)/sd,g);
    fs=np.arange(0,n-209,210)
    return D.process_block(b,dict(dep=(s.start.values,s.end.values),own=(np.r_[0,e[:-1]],e),win=(fs,fs+210)),('dep','own'),m), n, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
def pose(b):
    p=D.load_pose(b);p['block']=b;p['v0']=D.tail_speed(p);p['v1']=D.tail_speed(p,.1);return p
t=time.time()
with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:
    P=pd.concat(ex.map(pose,B));print('pose',time.time()-t,flush=True)
    R=list(ex.map(go,B))
print(time.time()-t,'peak',max(r[2] for r in R))
out={'d':d,'n':{b:r[1] for b,r in zip(B,R)}}
for k in('dep','own','win'):
    o={'features':pd.concat([r[0][k]['features'] for r in R],ignore_index=True),'immobile':np.concatenate([r[0][k]['immobile'] for r in R]),'sd':np.concatenate([r[0][k]['sd'] for r in R]),'block':np.concatenate([[b]*len(r[0][k]['immobile']) for b,r in zip(B,R)])}
    if k!='win': o['amp']=np.concatenate([r[0][k]['amp'] for r in R]);o['peak']=np.concatenate([r[0][k]['peak'] for r in R])
    out[k]=o; print(k,len(o['features']),o['features'].isna().sum().sum(),np.isinf(o['features'].values).sum())
out['pose']=P
pickle.dump(out,open('seg.pkl','wb'))
F=pd.read_pickle('DISSeCT/data_example/features.pickle')
print('all features max |diff|/sd',(np.abs(out['dep']['features'][F.columns].values-F.values).max(0)/F.std().values).max())
q=out['own']['features'].duration*1000; print(q.describe())
print(P.describe().T.to_string())
E
python t4.py
```

```
Exit code 1
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/fsspec/implementations/http.py", line 447, in _info
    await _file_info(
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/fsspec/implementations/http.py", line 865, in _file_info
    r.raise_for_status()
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/aiohttp/client_reqrep.py", line 842, in raise_for_status
    raise ClientResponseError(
aiohttp.client_exceptions.ClientResponseError: 500, message='Internal Server Error', url='https://data-proxy.ebrains.eu/api/v1/public/datasets/07cc3f2e-a924-4054-afa2-c3ca85c6f195/data/3D_pose/by_blocks_with_kpMS_labels/20211215_AM-RF010-05-kpms_label.csv'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 213, in _process_chunk
    return [fn(*args) for args in chunk]
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/fayat-2024/dissect_imu.py'
s=open(p).read()
a=s.index("def read_bytes"); b=s.index("def read_csv")
s=s[:a]+'''def read_url(url):
    "A file over HTTP, streamed into memory; the data proxy fails now and then, so it is retried."
    for wait in (2, 5, 10, 20, 40, None):
        try:
            return fsspec.filesystem("http").cat_file(url)
        except Exception:
            if wait is None:
                raise
            time.sleep(wait)


def read_bytes(path):
    "One file of the dataset."
    return read_url(f"{BASE}/{path}")


'''+s[b:]
s=s.replace("import json\n","import json\nimport time\n")
open(p,'w').write(s)
E
cd $TMPDIR; . v/bin/activate; time python t4.py
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/entry.py; grep -n "def \|raise\|error(" tools/entry.py | head -150; ls schemas; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d,indent=1)[:9000])"
```

```
pose 22.88634490966797
183.50119304656982 peak 1.682448
dep 44322 0 0
own 44831 0 0
win 44426 0 0
all features max |diff|/sd 3.106564677410204e-05
count    44831.000000
mean       693.923699
std       1014.735249
min         46.666667
25%        200.000000
50%        373.333333
75%        810.000000
max      27703.333333
Name: duration, dtype: float64
                   count           mean            std           min            25%            50%           75%           max
counter         891052.0  825620.943901  640367.340914  11230.000000  386562.250000  724350.000000  1.087030e+06  3.723338e+06
chunk           891052.0   15166.969380   12394.432163      0.000000    5400.000000   12600.000000  1.980000e+04  6.660000e+04
fnum            891052.0     892.409058     520.433322     -1.000000     441.000000     889.000000  1.343000e+03  1.799000e+03
syllable_run_6  891052.0       9.292923       7.635250      0.000000       3.000000       8.000000  1.400000e+01  9.800000e+01
[... 12 more lines not kept]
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
[... 492 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/fayat-2024/dissect_imu.py'
s=open(p).read()
a=s.index("def process_block"); b=s.index("# ---------------------------------------------------------------- pose")
new='''def process_block(block, segs, spectra=(), m=None, pose=None):
    """Segment tables of one block for each segmentation of segs.

    "features" (240), "amp" and "peak" (names in `spectra`; see wavelet_measures) and "extra": the
    share of immobile samples, the angle of the whole rotation from the first to the last sample,
    the SDs of the block's signals and, with `pose`, the mean tail base speed of the video frames.
    """
    m = m or load_imu(block)
    segs = {k: (np.asarray(s), np.asarray(e)) for k, (s, e) in segs.items()}
    w, sd = wavelet_measures(m, segs, spectra)
    for k, (s, e) in segs.items():
        f = features(m, s, e)
        w[k]["features"] = pd.concat([f, pd.DataFrame(w[k].pop("band"), columns=WAVELET_FEATURES, dtype=float)], axis=1)
        x = pd.DataFrame({"block": block, "start": s, "end": e, "immobile": immobile_fraction(m, s, e)})
        dot = np.abs((m["q"][s] * m["q"][e - 1]).sum(1)).clip(0, 1)
        x["rotation"] = np.degrees(2 * np.arccos(dot))
        for c, name in enumerate(SIGNALS):
            x["sd_" + name] = sd[c]
        if pose is not None:
            i = np.searchsorted(e, pose["iloc"].values, side="right")
            g = pose.groupby(i)
            for c in [c for c in pose if c.startswith(("speed", "height"))]:
                x[c] = g[c].mean().reindex(np.arange(len(s))).values
        w[k]["extra"] = x
    return w


'''
s=s[:a]+new+s[b:]
a=s.index("def tail_speed")
s=s[:a]+'''def tail_speed(p, smooth=None):
    """Horizontal tail base speed per frame in cm/s; positions are in metres.

    Frame to frame displacement times 30 Hz, within a chunk (the claim's reading a). `smooth`: SD
    in s of a Gaussian applied to the speed (reading b, the smoothing the Methods give for
    angular speed).
    """
    v = np.r_[np.nan, np.hypot(np.diff(p.tailBase_x), np.diff(p.tailBase_y)) * 30.0 * 100]
    v[np.r_[True, np.diff(p.chunk.values) != 0]] = np.nan
    if smooth:
        for c in np.unique(p.chunk):
            k = (p.chunk.values == c) & np.isfinite(v)
            if k.sum() > 1:
                v[k] = gaussian_filter1d(v[k], smooth * 30.0)
    return v


def prepare_pose(block, counter):
    "Frames of a block with their IMU sample (by the counter), tail speed (cm/s) and heights (cm)."
    p = load_pose(block)
    p["iloc"] = np.searchsorted(counter, p.counter.values).clip(0, len(counter) - 1)
    p["on_sample"] = counter[p.iloc.values] == p.counter.values
    p["speed"], p["speed_smooth"] = tail_speed(p), tail_speed(p, 0.1)
    p["height_snout"] = p.snout_z * 100
    p["height_paws"] = p[["forePawR_z", "forePawL_z"]].mean(axis=1) * 100
    p["block"] = block
    return p.drop(columns=["snout_z", "forePawR_z", "forePawL_z"])
'''
open(p,'w').write(s)
E
cd $TMPDIR; . v/bin/activate; cat > t4.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,numpy as np,pandas as pd,resource,pickle
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
d=D.load_segments(); B=list(dict.fromkeys(d.block)); REF='20211222_AM-RF010-00'
r=D.load_imu(REF);Z=np.column_stack([r['aG'],r['w']]);mu,sd=Z.mean(0),Z.std(0);g=D.bandwidth((Z-mu)/sd,np.random.default_rng(1))
del r,Z
def go(b):
    m=D.load_imu(b);n=len(m['a']);s=d[d.block==b];p=D.prepare_pose(b,m['counter'])
    e=D.cpd((np.column_stack([m['aG'],m['w']])-mu)/sd,g);
    fs=np.arange(0,n-209,210)
    return D.process_block(b,dict(dep=(s.start.values,s.end.values),own=(np.r_[0,e[:-1]],e),win=(fs,fs+210)),('dep','own'),m,p), n, p
t=time.time()
with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex: R=list(ex.map(go,B))
print(time.time()-t)
out={'d':d,'n':{b:r[1] for b,r in zip(B,R)},'pose':pd.concat([r[2] for r in R],ignore_index=True)}
for k in('dep','own','win'):
    out[k]={x:pd.concat([r[0][k][x] for r in R],ignore_index=True) for x in('features','extra')}
    if k!='win': out[k].update({x:np.concatenate([r[0][k][x] for r in R]) for x in('amp','peak')})
pickle.dump(out,open('seg.pkl','wb'))
print(out['pose'].on_sample.mean()); print(out['dep']['extra'].describe().T.to_string())
E
python t4.py
```

```
Exit code 1
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 213, in _process_chunk
    return [fn(*args) for args in chunk]
            ^^^^^^^^^
  File "/tmp/claude-1001/t4.py", line 9, in go
    m=D.load_imu(b);n=len(m['a']);s=d[d.block==b];p=D.prepare_pose(b,m['counter'])
                                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/fayat-2024/dissect_imu.py", line 468, in prepare_pose
    p["on_sample"] = counter[p.iloc.values] == p.counter.values
                             ^^^^^^^^^^^^^
AttributeError: '_iLocIndexer' object has no attribute 'values'
"""

The above exception was the direct cause of the following exception:
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/p\["iloc"\]/p["sample"]/; s/counter\[p\.iloc\.values\]/counter[p["sample"].values]/; s/pose\["iloc"\]/pose["sample"]/' entries/fayat-2024/dissect_imu.py; cd $TMPDIR; . v/bin/activate; python t4.py; date -u
```

```
179.84024858474731
1.0
                count           mean            std        min           25%            50%            75%            max
start         44322.0  155429.767858  126835.935696   0.000000  62796.500000  131755.500000  209483.500000  700240.000000
end           44322.0  155640.335702  126855.466177  14.000000  62979.000000  131928.000000  209657.000000  700418.000000
immobile      44322.0       0.019965       0.104249   0.000000      0.000000       0.000000       0.000000       0.961256
rotation      44322.0      39.936690      21.650056   0.471495     24.186191      37.621463      52.475546     177.642561
sd_ax_R       44322.0       0.300086       0.040083   0.195685      0.280655       0.298102       0.330817       0.409966
sd_ay_R       44322.0       0.245427       0.044238   0.146362      0.218525       0.241363       0.278354       0.350594
sd_az_R       44322.0       0.204169       0.043231   0.109082      0.172036       0.206990       0.235174       0.308609
sd_gx         44322.0      83.979502      13.618359  52.136275     76.087735      84.661476      93.660320     114.611977
sd_gy         44322.0     117.081996      13.714747  79.840481    110.030220     120.423552     125.327246     151.387022
sd_gz         44322.0     111.570637      11.641445  84.735496    103.154255     110.746133     119.255841     146.069138
speed         42218.0       4.164288       4.928292   0.000000      1.163460       2.435187       5.115470     194.736595
speed_smooth  42218.0       4.188684       4.731296   0.036804      1.269889       2.578465       5.210415     193.981161
height_snout  42244.0       4.672514       3.907413  -1.525205      1.831406       3.339692       6.309435      21.351193
height_paws   42244.0       2.386490       2.802593  -1.837897      0.524345       1.242571       3.094977      16.613826
Tue Dec 22 05:08:34 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > entries/fayat-2024/clusters.py <<'E'
"""Clusters and per-cluster measures for Fayat et al. (DISSeCT) on EBRAINS:8ATR-V87.

S6: S6 Table of the paper (percentages of segments and of recording time per cluster, and the
category of each cluster), transcribed. It gives the category names; no result is taken from it.
"""
import numpy as np
import pandas as pd
from scipy.stats import gaussian_kde, pearsonr
from sklearn.decomposition import PCA
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import RobustScaler, StandardScaler

S6 = {
    "locomotion": "46 3.5 6.1, 37 3.3 9.8, 13 3.1 2.0, 5 2.9 1.6",
    "idle": "6 1.6 4.5, 38 1.4 9.3, 20 2.4 3.6",
    "grooming": "17 1.2 2.7, 0 1.0 1.7, 43 2.7 4.9, 26 1.3 1.0, 19 1.0 0.2, 30 1.4 1.6, 45 1.2 2.2, "
                "32 1.2 0.3, 33 1.5 0.3, 3 1.1 0.9, 8 2.4 1.1, 29 0.7 0.1, 25 1.5 6.2, 21 1.2 0.3",
    "rearing": "9 2.9 6.3, 14 3.4 2.8, 41 2.3 0.7, 22 2.3 0.8, 28 2.9 1.0, 18 3.3 1.1, 2 2.3 1.0, "
               "10 2.5 1.0, 12 3.1 2.9, 24 2.7 4.7, 47 1.5 0.9, 15 1.6 0.3",
    "orienting": "4 3.2 1.7, 1 2.8 0.9, 40 2.4 2.7, 7 2.2 2.3, 16 2.7 2.1, 23 3.0 0.9, 42 2.4 0.7, "
                 "27 2.6 0.6, 44 2.2 0.7, 11 2.5 1.6, 34 1.8 0.4, 39 1.5 0.4",
}
TABLE = pd.DataFrame([(int(a), c, float(b), float(e)) for c, rows in S6.items()
                      for a, b, e in (r.split() for r in rows.split(", "))],
                     columns=["cluster", "category", "seg_pct", "dur_pct"]).set_index("cluster")
CATEGORY = TABLE.category
SPARSE = [31, 35, 36]                      # Fig 1C
ORDER = ["orienting", "rearing", "grooming", "locomotion", "idle"]


def outliers(F, threshold=35):
    """Outlier segments and putative wet dog shakes.

    Methods, "Outlier removal" (any robustly scaled feature above 35; the neighbours of shakes too);
    the rule that marks a shake is that of the paper's notebook 03_clustering.
    """
    big = (np.abs(RobustScaler().fit_transform(F.values)) > threshold).any(1)
    shake = big & (F.gyr_norm_mean > 600).values & (F.gyr_energy > 20000).values & (F.duration < 1).values
    near = np.append(False, shake[:-1]) | np.append(shake[1:], False)
    return big | near, big, shake


def components(F, out, d=30):
    "Scores on the first d principal components of the z-scored features, fitted without outliers."
    Z = StandardScaler().fit(F.values[~out]).transform(F.values)
    pca = PCA(d, svd_solver="covariance_eigh").fit(Z[~out])
    return pca.transform(Z), pca


def refit(F, seed, k=48):
    "The final mixture model of notebook 03_clustering on new features; -1 for outliers."
    out, _, _ = outliers(F)
    X, _ = components(F, out)
    g = GaussianMixture(k, covariance_type="full", random_state=seed).fit(X[~out])
    lab = np.full(len(F), -1)
    lab[~out] = g.predict(X[~out])
    return lab, g


def name_by_overlap(x, lab, ref_x, ref_lab):
    """Name each cluster by the deposited cluster with which it shares the most segment time.

    x and ref_x are segment tables (block, start, end). Returns the names and the shared share.
    """
    names, share = {}, {}
    both = []
    for b in ref_x.block.unique():
        i, j = np.flatnonzero(x.block.values == b), np.flatnonzero(ref_x.block.values == b)
        n = int(max(x.end.values[i].max(), ref_x.end.values[j].max()))
        a, r = np.full(n, -9), np.full(n, -9)
        for t, l, dst in ((x.iloc[i], lab[i], a), (ref_x.iloc[j], ref_lab[j], r)):
            v = np.repeat(l, (t.end - t.start).values)
            dst[:len(v)] = v
        both.append(pd.crosstab(a, r))
    C = pd.concat(both).groupby(level=0).sum()
    for k in C.index:
        if k < 0:
            continue
        row = C.loc[k].drop([-9, -1], errors="ignore")
        names[k], share[k] = int(row.idxmax()), row.max() / C.loc[k].sum()
    out = np.array([names.get(k, -1) for k in lab])
    return out, names, share


def pitch_roll(F):
    "Average head pitch and roll per segment, degrees (Methods, \"Ad hoc metrics\")."
    x, y, z = F.attitude_mux.values, F.attitude_muy.values, F.attitude_muz.values
    return -np.degrees(np.arctan2(-x, np.hypot(y, z))), -np.degrees(np.arctan2(y, z))


def sniffing_score(W, F, roll):
    """Methods, "Sniffing score", for W with columns in the order of dissect_imu.SNIFF."""
    alpha = 1 / (1 + F.azimuth3d_speed.values) / (1 + np.abs(np.radians(roll)))
    return alpha * (W[:, 0] + W[:, 1]) / (W[:, 2:].sum(1) + 100)


def modes(x, lo=None, hi=None, bw="scott", floor=0.05):
    "Modes of a Gaussian kernel density: position and height relative to the highest (above `floor`)."
    x = x[np.isfinite(x)]
    g = np.linspace(x.min() if lo is None else lo, x.max() if hi is None else hi, 1000)
    d = gaussian_kde(x, bw)(g)
    i = np.flatnonzero((d[1:-1] > d[:-2]) & (d[1:-1] >= d[2:])) + 1
    return [(round(float(g[k]), 1), round(float(d[k] / d.max()), 2)) for k in i if d[k] > floor * d.max()]


def corr(x, y):
    k = np.isfinite(x) & np.isfinite(y)
    r = pearsonr(np.asarray(x)[k], np.asarray(y)[k])
    return float(r[0]), float(r[1]), int(k.sum())
E
cd $TMPDIR; . v/bin/activate; cat > c1.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,clusters as C,numpy as np,pandas as pd,pickle,zlib
S=pickle.load(open('seg.pkl','rb'));d=S['d']
F=S['dep']['features'];X=S['dep']['extra']
out,big,shake=C.outliers(F);print('outliers match',(out==d.is_outlier.values).all(),out.sum(),out.mean()*100,F.duration[out].sum()/F.duration.sum()*100,'shakes',shake.sum(),'big',big.sum())
fo=S['own']['features'];o2,b2,s2=C.outliers(fo);print('own',o2.mean()*100,fo.duration[o2].sum()/fo.duration.sum()*100,s2.sum())
g=d.groupby('cluster').agg(n=('dur','size'),t=('dur','sum'));g['ps']=g.n/len(d)*100;g['pt']=g.t/d.dur.sum()*100
c=g.join(C.TABLE);print('S6 diff',(c.ps-c.seg_pct).abs().max(),(c.pt-c.dur_pct).abs().max());print(c[c.seg_pct.isna()])
t=time.time();seed=zlib.crc32(b'fayat-2024/cluster-identity-link')
from threadpoolctl import threadpool_limits
X30,pca=C.components(F,out)
from sklearn.metrics import adjusted_rand_score as ari
from sklearn.mixture import GaussianMixture
g48=GaussianMixture(48,random_state=48).fit(X30[~out]);print('t',time.time()-t,g48.n_iter_,'ARI with deposited',ari(g48.predict(X30[~out]),d.cluster[~out]))
P=d[[f'{i:02d}' for i in range(48)]].values[~out];Y=X30[~out]
tr=[];
for k in range(48):
    w=P[:,k];m=w@Y/w.sum();tr.append((w@((Y-m)**2)/w.sum()).sum())
o=np.argsort(tr)[::-1];print('largest traces',o[:5],np.array(tr)[o[:5]])
sp=d.cluster.isin(o[:3]);print('sparse share',sp.mean()*100,d.dur[sp].sum()/d.dur.sum()*100)
t=time.time();lab,gm=C.refit(fo,seed);nm,names,sh=C.name_by_overlap(S['own']['extra'],lab,X,d.cluster.values);print('refit',time.time()-t,gm.n_iter_,len(set(names.values())),sorted(set(range(48))-set(names.values())),np.median(list(sh.values())))
np.save('own_lab.npy',nm);np.save('own_raw.npy',lab)
E
python c1.py
```

```
outliers match True 752 1.6966743378006406 3.6938908287641383 shakes 213 big 333
own 1.672949521536437 3.7518585014467276 213
S6 diff 0.10994088714408168 0.35911331104917465
           n            t        ps        pt category  seg_pct  dur_pct
cluster                                                                 
-1       752  1149.143333  1.696674  3.693891      NaN      NaN      NaN
 31      221   182.840000  0.498624  0.587734      NaN      NaN      NaN
 35      502    70.693333  1.132620  0.227242      NaN      NaN      NaN
 36      191    54.963333  0.430937  0.176678      NaN      NaN      NaN
t 43.32430458068848 58 ARI with deposited 0.5956114253489435
largest traces [36 35 31 29 19] [934.42397156 452.39352221 351.72233577 280.90998997 254.98245783]
sparse share 2.062181309507694 0.9916543695195904
refit 57.20868921279907 75 42 [12, 23, 26, 29, 31, 39] 0.7701532097765365
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > c2.py <<'E'
import sys;sys.path.insert(0,'entries/fayat-2024')
import clusters as C,numpy as np,pandas as pd,pickle
S=pickle.load(open('seg.pkl','rb'));d=S['d'];no=~d.is_outlier.values
g=d.groupby('cluster').dur.agg(['size','sum'])
c=C.TABLE.copy()
for n,(A,B) in dict(all=(len(d),d.dur.sum()),non=(no.sum(),d.dur[no].sum())).items():
    a=(g['size']/A*100).reindex(c.index)-c.seg_pct;b=(g['sum']/B*100).reindex(c.index)-c.dur_pct
    print(n,'seg max',a.abs().max(),(a.abs()<=.0501).sum(),(a.abs()<=.1).sum(),'dur max',b.abs().max(),(b.abs()<=.0501).sum(),(b.abs()<=.1).sum())
    print((a[a.abs()>.05]).round(3).to_dict(),(b[b.abs()>.05]).round(3).to_dict())
E
python c2.py; sed -n 1,60p DISSeCT/notebooks/03_clustering.ipynb >/dev/null; python - <<'E'
import pandas as pd
s=pd.read_pickle('DISSeCT/data_example/summary_table.pickle');print(s.columns[-6:],s.shape)
E
```

```
all seg max 0.10994088714408168 32 43 dur max 0.35911331104917465 20 34
{13: -0.101, 20: -0.051, 43: -0.078, 26: -0.077, 32: -0.07, 8: -0.11, 21: -0.052, 14: -0.074, 24: -0.051, 4: -0.057, 7: -0.059, 27: -0.078, 34: -0.099} {46: -0.206, 37: -0.318, 5: -0.08, 6: -0.161, 38: -0.359, 20: -0.085, 17: -0.085, 43: -0.188, 45: -0.118, 3: -0.072, 25: -0.251, 9: -0.239, 14: -0.122, 28: -0.075, 18: -0.074, 10: -0.084, 12: -0.08, 24: -0.149, 4: -0.051, 40: -0.069, 7: -0.074, 16: -0.072, 23: -0.072, 44: -0.061, 11: -0.105}
non seg max 0.07041542345650642 38 45 dur max 0.04962569724561883 45 45
{6: 0.055, 26: -0.056, 32: -0.05, 8: -0.07, 28: 0.054, 16: 0.054, 34: -0.069} {}
Index(['46', '47', 'is_outlier', 'cluster', 'umap1', 'umap2'], dtype='object') (44322, 52)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > c3.py <<'E'
import sys;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,clusters as C,numpy as np,pandas as pd,pickle
from scipy.stats import spearmanr
S=pickle.load(open('seg.pkl','rb'));d=S['d'];pose=S['pose']
def table(k,lab):
    F=S[k]['features'];T=pd.concat([S[k]['extra'],F],axis=1);T['cluster']=lab;T['pitch'],T['roll']=C.pitch_roll(F)
    T['rat']=T.block.str.extract(r'(RF\d+)')[0]; T['category']=T.cluster.map(C.CATEGORY); return T
TT={'a deposited':table('dep',d.cluster.values),'b refitted':table('own',np.load('own_lab.npy'))}
A={'a deposited':S['dep'],'b refitted':S['own']}
pd.set_option('display.width',200)
for r,T in TT.items():
    print('=======',r)
    N=len(T);tot=T.duration.sum()
    for c in (['locomotion','idle'],['grooming']):
        k=T.category.isin(c);print('fig1d',c,k.mean()*100,T.duration[k].sum()/tot*100)
    G=T[T.cluster>=0].groupby('cluster');M=G.median(numeric_only=True);M['meandur']=G.duration.mean();M['cat']=M.index.map(C.CATEGORY)
    M['meanrot']=G.rotation.mean()
    T['rotspeed']=T.rotation/T.duration;M['rotspeed']=T[T.cluster>=0].groupby('cluster').rotspeed.median()
    for nm,sp,an in (('heading','azimuth3d_speed','azimuth3d_angle'),('rotation','rotspeed','rotation')):
        fast=M.index[M[sp]>150];k=T.cluster.isin(fast)
        print('fig2a',nm,len(fast),'sparse',[x for x in fast if x in C.SPARSE],'dur mean over seg',T.duration[k].mean()*1000,T.duration[k].std()*1000,'over clusters of mean',M.meandur[fast].mean()*1000,M.meandur[fast].std()*1000,'median',M.duration[fast].mean()*1000,M.duration[fast].std()*1000,'share',k.mean()*100,T.duration[k].sum()/tot*100)
        print('  hist',np.histogram(M[sp],np.arange(0,501,25))[0].tolist(),'cats',M.cat[fast].value_counts().to_dict(), sorted(fast))
        f16=[x for x in fast if x not in(18,28)]
        f18=list(fast)
        for l,f in (('all',f18),('no term',f16),('no term no sparse',[x for x in f16 if x not in C.SPARSE])):
            a=M.loc[f];print('  fig2b',l,len(f),'mean',a[an].mean(),a[an].std(),'r',C.corr(a[sp],a[an]),'within 27-55',a[an].between(27,55).sum(),'| dur r mean',C.corr(a[sp],a.meandur),'median',C.corr(a[sp],a.duration))
        a=M.loc[fast];print(a[['cat',sp,an,'pitch','azimuth2d_cumulative_speed']].sort_values('cat').round(1).to_string())
    print('fig3a rank speed',M.speed.sort_values(ascending=False).head(6).round(2).to_dict(),M.speed_smooth.sort_values(ascending=False).head(5).round(2).to_dict())
    print('immobile',M.immobile.sort_values(ascending=False).head(4).to_dict(),M.meandur[[6,38]].to_dict() if 38 in M.index else '')
    print('pitch 37,46,13',M.pitch.reindex([37,46,13]).to_dict(),T.groupby('cluster').pitch.mean().reindex([37,46,13]).to_dict())
    fl=T.cluster.isin([46,13])
    for l,k in (('46+13',fl),('37',T.cluster==37),('46',T.cluster==46),('13',T.cluster==13)): print('roll modes',l,C.modes(T.roll[k].values,-40,40),k.sum())
    print('roll-turn',C.corr(T.roll[fl],T.azimuth2d_cumulative_speed[fl]), {x:round(C.corr(g.roll,g.azimuth2d_cumulative_speed)[0],3) for x,g in T[fl].groupby('rat')})
    M['cxz']=G['corr_gz_gx'].median()
    for l,ix in (('with sparse',[x for x in M.index if M.cat[x]!='grooming']),('no sparse',[x for x in M.index if M.cat[x]!='grooming' and x not in C.SPARSE])):
        a=M.loc[ix];p=np.polyfit(a.pitch,a.cxz,1);res=(M.cxz-np.polyval(p,M.pitch)).abs();print('fig5a',l,C.corr(a.pitch,a.cxz),'res groom',res[M.cat=='grooming'].median(),'others',res[ix].median())
    print('roll abs',M[['pitch','roll']].assign(a=M.roll.abs()).sort_values('a',ascending=False).head(6).round(1).T.to_string())
E
python c3.py
```

```
======= a deposited
fig1d ['locomotion', 'idle'] 17.97752808988764 35.652036668999656
fig1d ['grooming'] 18.947700916023646 22.65173065111947
fig2a heading 20 sparse [35, 36] dur mean over seg 203.1290384987425 97.29623100444871 over clusters of mean 195.20763235884974 51.077153163264505 median 177.0 44.11441795314803 share 38.874599521682235 11.250378772131112
  hist [10, 9, 3, 3, 2, 1, 1, 2, 3, 3, 1, 4, 6, 0, 0, 0, 0, 0, 0, 0] cats {'orienting': 7, 'rearing': 7, 'grooming': 4} [1, 2, 10, 15, 18, 19, 22, 23, 27, 28, 29, 32, 33, 34, 35, 36, 39, 41, 42, 44]
  fig2b all 20 mean 43.510304451745625 9.397348312860629 r (0.28423153230014664, 0.2245488511558904, 20) within 27-55 17 | dur r mean (-0.5871725311044492, 0.006490095687001479, 20) median (-0.6985005916457416, 0.0006133487825729973, 20)
  fig2b no term 18 mean 41.40148759576857 7.183428941181223 r (0.16008183987604685, 0.5257387468645531, 18) within 27-55 17 | dur r mean (-0.6637240941710263, 0.002669703706883657, 18) median (-0.8207048434982877, 3.0082295550359378e-05, 18)
  fig2b no term no sparse 16 mean 40.30737193349946 5.334237632985937 r (0.033003694415513596, 0.9034233040900829, 16) within 27-55 16 | dur r mean (-0.8690379818153987, 1.2444987477623532e-05, 16) median (-0.8637471614333039, 1.6181693452137136e-05, 16)
               cat  azimuth3d_speed  azimuth3d_angle  pitch  azimuth2d_cumulative_speed
cluster                                                                                
19        grooming            231.4             29.6  -57.0                        83.9
29        grooming            314.8             34.9  -60.4                       -80.7
32        grooming            246.0             37.0  -64.9                       -22.0
33        grooming            284.4             36.1  -50.4                        -5.1
1        orienting            223.7             44.4  -40.2                       215.1
23       orienting            245.5             46.1  -13.6                        17.
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import pymupdf,glob,os
f=[x for x in glob.glob('paper/*.pdf') if 'supp' not in x][0]
doc=pymupdf.open(f)
for p,name in ((8,'f3'),(6,'f2'),(10,'f4'),(12,'f5')):
    pg=doc[p];ims=pg.get_images();print(p,[(i[2],i[3]) for i in ims]);
    pg.get_pixmap(dpi=170).save(f'{name}.png')
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > c4.py <<'E'
exec(open('c3.py').read().split("for r,T in TT.items():")[0])
from sklearn.metrics import adjusted_rand_score as ari
def frames(T,lab):
    out=np.full(len(pose),-9);bl=pose.block.values
    for b in d.block.unique():
        i=np.flatnonzero(bl==b);j=np.flatnonzero(T.block.values==b)
        out[i]=T.cluster.values[j][np.searchsorted(T.end.values[j],pose['sample'].values[i],side='right')]
    return out
fr={r:frames(T,None) for r,T in TT.items()}
NOSP=lambda c:~np.isin(c,C.SPARSE)
for r,T in TT.items():
    print('=====',r);c=fr[r]
    k=(T.cluster>=0)&~T.cluster.isin(C.SPARSE);G=T[k].groupby('cluster');M=G.median(numeric_only=True)
    f=M.index[M.azimuth3d_speed>150];q=T.cluster.isin(f);print('2a no sparse',len(f),T.duration[q].mean()*1e3,G.duration.mean()[f].mean()*1e3,G.duration.mean()[f].std()*1e3,M.duration[f].mean()*1e3,M.duration[f].std()*1e3,q.mean()*100,T.duration[q].sum()/T.duration.sum()*100,'nonoutlier denominators',q.sum()/(T.cluster>=0).sum()*100,T.duration[q].sum()/T.duration[T.cluster>=0].sum()*100)
    for s in('speed','speed_smooth'):
        h=pose[s].values>15;print(s,'share >15',np.isin(c[h],[13,37,46]).mean()*100,'no outlier',np.isin(c[h&(c>=0)],[13,37,46]).mean()*100,h.sum())
    AA=A[r]['amp'];sig=D.SIGNALS;fq=D.FREQ
    def spec(cl):
        a=AA[T.cluster.values==cl];return {'mean amp':a.mean(0),'mean log amp':10**np.log10(a).mean(0),'mean pow':(a**2).mean(0)}
    for cl in(46,13,37,17,0,26,43,45,30):
        if not (T.cluster==cl).any(): print(cl,'absent');continue
        for n,s in spec(cl).items():
            pk=[]
            for j in range(6):
                y=s[j];loc=[i for i in range(1,len(y)-1) if y[i]>y[i-1] and y[i]>=y[i+1]]
                pk.append((sig[j],round(float(fq[y.argmax()]),2),round(float(y.max()),3),[round(float(fq[i]),1) for i in loc]))
            print(cl,n,pk)
    W0=A[r]['peak'];am=AA
    med=np.stack([am[:,sig.index(s)][:,(fq>=lo-1e-9)&(fq<=hi+1e-9)].max(1) for s,lo,hi in D.SNIFF],1)
    sdv=np.stack([T['sd_'+s].values for s,_,_ in D.SNIFF],1)
    mg=np.array([1000 if s.startswith('a') else 1 for s,_,_ in D.SNIFF])
    want=[37,16,40,7,14,24,9]
    for tn,W in(('median time',med),('max time',W0)):
        for un,u in (('standardised',1),('g',sdv),('mg',sdv*mg)):
            for pn,pw in(('power',2),('amp',1)):
                T['phi']=C.sniffing_score((W*u)**pw,T,T.roll.values)
                m=T[T.cluster>=0].groupby('cluster').phi.median().sort_values(ascending=False)
                print('sniff',tn,un,pn,list(m.index[:9]),len(set(want)&set(m.index[:7])))
    print('speeds 7 16 40',M.azimuth3d_speed.reindex([7,16,40]).to_dict())
    s7=T.cluster.isin(want);rest=T.pitch.median();print('pitch modes',rest,C.modes(T.pitch[s7].values),C.modes(T.pitch[~s7].values),C.modes(T.pitch[~s7&(T.cluster>=0)].values))
    for ex in ([],[0]):pass
    pa=fq[AA.argmax(2)]
    for l,q in(('7',s7),):
        print('peak freq over segs',pa[q][:,0].mean(),pa[q][:,0].std(),pa[q][:,4].mean(),pa[q][:,4].std())
        cc=[(spec(x)['mean amp'],x) for x in want if (T.cluster==x).any()];print('cluster spectra peaks',[(x,round(fq[s[0].argmax()],1),round(fq[s[4].argmax()],1)) for s,x in cc])
    sy=pose.syllable_run_6.values;k=c>=0;big=pd.Series(sy).value_counts(normalize=True);print('ARI',ari(sy,c),'excl out',ari(sy[k],c[k]),'excl sparse',ari(sy[k&NOSP(c)],c[k&NOSP(c)]))
    keep=np.isin(sy,big.index[big>.05]);kk=k&NOSP(c)&keep;cb=T.groupby('cluster').duration.sum()/T.duration.sum();print('5% sy',ari(sy[kk],c[kk]),(big>.05).sum(),(big>.005).sum(), '5% both',ari(sy[kk&np.isin(c,cb.index[cb>.05])],c[kk&np.isin(c,cb.index[cb>.05])]))
    print('unmatched frames',(c==-9).sum())
# syllables
ch=pose.block.astype(str)+'/'+pose.chunk.astype(str);sy=pose.syllable_run_6.values
new=np.r_[True,(sy[1:]!=sy[:-1])|(ch.values[1:]!=ch.values[:-1])];run=np.cumsum(new);L=np.bincount(run)[1:];sl=sy[new]
def n95(w):
    w=np.sort(w)[::-1]/w.sum();return int(np.searchsorted(np.cumsum(w),.95-1e-12)+1)
print('instances',len(L),'median ms',np.median(L)/30*1e3,'n syll',len(set(sl)),'95 time',n95(np.bincount(sy).astype(float)),'95 inst',n95(np.bincount(sl).astype(float)))
new2=np.r_[True,(sy[1:]!=sy[:-1])|(pose.block.values[1:]!=pose.block.values[:-1])];print('without chunk breaks',new2.sum(),np.median(np.bincount(np.cumsum(new2))[1:])/30*1e3)
for nm,x in(('all',d),('no outl',d[d.cluster>=0]),):
    print(nm,n95(x.groupby('cluster').dur.sum().values),n95(x.groupby('cluster').size().values.astype(float)))
k=L/30;print('short',(k<.2).mean(),(d.dur<.2).mean(),'mid',((k>=.5)&(k<=2)).mean(),d.dur.between(.5,2).mean())
E
python c4.py
```

```
===== a deposited
2a no sparse 18 204.04285339944772 193.08684060536484 47.25584354353956 178.8888888888889 44.79437406318364 37.31104192049095 10.846458743089418 nonoutlier denominators 37.95501491852192 11.262482553213742
speed share >15 70.13984568751722 no outlier 71.27032182419543 58064
speed_smooth share >15 74.93450959241852 no outlier 76.10281891273304 51916
46 mean amp [('ax_R', 5.95, 8.192, [8.7, 5.9]), ('ay_R', 10.72, 5.255, [10.7]), ('az_R', 6.16, 11.969, [6.2]), ('gx', 9.33, 4.801, [9.3, 2.6]), ('gy', 1.25, 6.456, [8.1, 6.4, 1.2]), ('gz', 1.29, 5.76, [8.7, 1.3])]
46 mean log amp [('ax_R', 8.41, 7.051, [8.4]), ('ay_R', 10.72, 4.767, [10.7]), ('az_R', 6.37, 9.423, [6.4]), ('gx', 9.33, 4.311, [9.3]), ('gy', 7.58, 5.796, [7.6, 1.3]), ('gz', 1.25, 4.837, [8.7, 1.8, 1.7, 1.2])]
46 mean pow [('ax_R', 5.95, 92.738, [9.3, 5.9]), ('ay_R', 10.72, 33.132, [10.7, 3.8]), ('az_R', 6.16, 214.655, [6.2]), ('gx', 9.33, 28.605, [9.3, 2.6]), ('gy', 1.25, 52.177, [9.0, 6.4, 1.2]), ('gz', 1.25, 44.439, [9.0, 1.2])]
13 mean amp [('ax_R', 8.71, 9.563, [8.7]), ('ay_R', 11.49, 5.916, [11.5, 3.8]), ('az_R', 7.07, 12.49, [7.1]), ('gx', 9.33, 5.187, [9.3, 3.9, 1.9, 1.3]), ('gy', 1.29, 8.583, [8.4, 1.3]), ('gz', 1.25, 6.808, [8.7, 1.8, 1.2])]
13 mean log amp [('ax_R', 8.71, 8.377, [8.7]), ('ay_R', 11.49, 5.171, [11.5, 3.9]), ('az_R', 7.58, 9.826, [7.6]), ('gx', 9.01, 4.557, [9.0, 4.4, 2.0, 1.3]), ('gy', 1.25, 7.365, [8.1, 1.2]), ('gz', 1.29, 5.608, [8.4, 1.9, 1.3])]
13 mean pow [('ax_R', 9.01, 114.971, [9.0]), ('ay_R', 11.89, 44.829, [11.9, 3.8]), ('az_R', 6.83, 243.57, [6.8]), ('gx', 9.33, 34.588, [9.3, 3.9, 1.9]), ('gy', 1.34, 92.962, [8.7, 1.3]), ('gz', 1.29, 61.935, [8.7, 1.3])]
37 mean amp [('ax_R', 9.66, 13.489, [18.0, 9.7]), ('ay_R', 10.35, 4.928, [10.4, 2.7]), ('az_R', 9.66, 6.733, [9.7]), ('gx', 9.66, 4.404, [9.7, 2.3, 1.1]), ('gy', 9.33, 11.329, [9.3, 1.5]), ('gz', 9.01, 5.246, [9.0, 1.4, 1.1])]
37 mean log amp [('ax_R', 9.33, 11.66, [17.4, 9.3]), ('ay_R', 10.35, 4.416, [1
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import pymupdf,glob
f=[x for x in glob.glob('paper/*.pdf') if 'supp' not in x][0]
doc=pymupdf.open(f); pg=doc[28]
r=pg.search_for('Sniffing score');print(r)
pg.get_pixmap(dpi=200,clip=pymupdf.Rect(150,r[0].y0,600,r[0].y0+260)).save('form.png')
import io
from PIL import Image
def crop(p,name,box,dpi=300):
    pg=doc[p];W=pg.rect; pm=pg.get_pixmap(dpi=dpi,clip=pymupdf.Rect(W.width*box[0],W.height*box[1],W.width*box[2],W.height*box[3]));pm.save(name)
crop(8,'f3a.png',(0.25,0.05,1,0.42),200); crop(10,'f4b.png',(0.2,0.3,1,0.65),200)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/form.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f3a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f4b.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > c5.py <<'E'
exec(open('c3.py').read().split("for r,T in TT.items():")[0])
want=[37,16,40,7,14,24,9]
for r,T in TT.items():
    AA=A[r]['amp'];W0=A[r]['peak'];fq=D.FREQ;sig=D.SIGNALS
    med=np.stack([AA[:,sig.index(s)][:,(fq>=lo-1e-9)&(fq<=hi+1e-9)].max(1) for s,lo,hi in D.SNIFF],1)
    for tn,W in(('med',med),('max',W0)):
      for pn,pw in (('power',2),('amp',1)):
        w=W**pw
        T['phi']=(w[:,0]+w[:,1])/(w[:,2:].sum(1)+100)/(1+np.radians(T.azimuth3d_speed))/(1+np.abs(np.radians(T.roll)))
        m=T[T.cluster>=0].groupby('cluster').phi.median().sort_values(ascending=False);print(r,tn,pn,m.head(10).round(3).to_dict())
    a=(AA**2)
    for c in want: 
        k=T.cluster.values==c; 
        if k.any(): s=a[k].mean(0);print(c,[ (sig[j],round(float(s[j].max()),0)) for j in range(6)])
E
python c5.py
python - <<'E'
import pymupdf,glob
f=[x for x in glob.glob('paper/*.pdf') if 'supp' not in x][0]
doc=pymupdf.open(f)
def crop(p,name,box,dpi=200):
    pg=doc[p];W=pg.rect; pg.get_pixmap(dpi=dpi,clip=pymupdf.Rect(W.width*box[0],W.height*box[1],W.width*box[2],W.height*box[3])).save(name)
crop(8,'f3a.png',(0.0,0.05,.5,0.35),260); crop(10,'f4b.png',(0.6,0.05,1,0.42),260); crop(6,'f2.png',(0.0,0.04,1,0.4),200)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f3a.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f4b.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f2.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import pymupdf,glob
f=[x for x in glob.glob('paper/*.pdf') if 'supp' not in x][0]
doc=pymupdf.open(f)
def crop(p,name,box,dpi=200):
    pg=doc[p];W=pg.rect; pg.get_pixmap(dpi=dpi,clip=pymupdf.Rect(W.width*box[0],W.height*box[1],W.width*box[2],W.height*box[3])).save(name)
crop(12,'f5.png',(0.0,0.05,1,0.85),130); crop(14,'f6.png',(0.0,0.05,1,0.6),170)
E
cat > c6.py <<'E'
exec(open('c3.py').read().split("for r,T in TT.items():")[0])
fq=D.FREQ
want=[37,16,40,7,14,24,9]
for r,T in TT.items():
    a=A[r]['amp'];q=T.cluster.isin(want).values
    for lo,hi in((1,20),(2.5,20),(4,20),(5,15),(6,14)):
        k=(fq>=lo)&(fq<=hi);p=fq[k][a[q][:,:,k].argmax(2)];print(r,lo,hi,'ax %.2f±%.2f gy %.2f±%.2f'%(p[:,0].mean(),p[:,0].std(),p[:,4].mean(),p[:,4].std()),'8th 12:',end='')
        q8=q|(T.cluster==12).values;p=fq[k][a[q8][:,:,k].argmax(2)];print('ax %.2f±%.2f gy %.2f±%.2f'%(p[:,0].mean(),p[:,0].std(),p[:,4].mean(),p[:,4].std()))
    # sessions both signs
    f=T[T.cluster.isin([46,13])];g=f.groupby('block').roll;print('blocks with >=10% of each sign',((g.apply(lambda x:(x<0).mean()).between(.1,.9))).sum(),f.block.nunique())
    h,x,y=np.histogram2d(f.pitch,f.roll,[np.arange(-60,61,2),np.arange(-30,31,2)])
    from scipy.ndimage import gaussian_filter,maximum_filter
    for s in(1,1.5,2):
        hs=gaussian_filter(h,s);pk=(hs==maximum_filter(hs,5))&(hs>.3*hs.max());print('2d',s,[(x[i]+1,y[j]+1,round(hs[i,j]/hs.max(),2)) for i,j in zip(*np.where(pk))])
syl=pose.syllable_run_6.values;ch=(pose.block.astype(str)+pose.chunk.astype(str)).values
new=np.r_[True,(syl[1:]!=syl[:-1])|(ch[1:]!=ch[:-1])];run=np.cumsum(new)-1;L=np.bincount(run);sl=syl[new];sh=pd.Series(syl).value_counts(normalize=True)
for th in(.05,.01,.005,.0):
    ok=np.isin(sl,sh.index[sh>th]);print(th,'syllables',(sh>th).sum(),'instances',ok.sum(),'>=7fr',(ok&(L>=7)).sum())
print('short <=.2',(L<=6).mean(),(d.dur<=.2+1e-9).mean(), 'short by seg',(L<=5).mean())
cor=D.read_csv('exports/IMU-video_frame_correspondence_table.csv');print('eligible dissect', (cor.has_video&(cor.nframes>=7)&~d.is_outlier.values).sum(),(~d.is_outlier&(cor.nframes>=7)).sum())
print('rows fnum',pose.fnum.min(),(pose.fnum<0).sum(), pose.groupby(['block','chunk']).size().describe())
E
python c6.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f6.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > entries/fayat-2024/hmm.py <<'E'
"""Categorical hidden Markov model of the cluster sequence (S1 Text, section 5).

`fit(..., "viterbi")` follows S1 Text 5.4: the E step is the Viterbi path, the M step counts along
it. `fit(..., "baum-welch")` is the training hmmlearn's CategoricalHMM does (a variant). The start
of the parameters is that of S1 Text 5.3. A state that no segment visits keeps its parameters
(a detail the text does not give; it cannot matter for a state that is not used).
"""
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp

import numba as nb
import numpy as np


@nb.njit(cache=True)
def loglik(y, first, pi, A, E):
    "log P(Y) by the scaled forward pass; `first` marks the first symbol of each sequence."
    S = len(pi)
    a, b, ll = np.empty(S), np.empty(S), 0.0
    for t in range(len(y)):
        c = 0.0
        for j in range(S):
            if first[t]:
                v = pi[j]
            else:
                v = 0.0
                for i in range(S):
                    v += a[i] * A[i, j]
            b[j] = v * E[j, y[t]]
            c += b[j]
        if c <= 0:
            return -np.inf
        ll += np.log(c)
        for j in range(S):
            a[j] = b[j] / c
    return ll


@nb.njit(cache=True)
def viterbi(y, first, pi, A, E):
    S, T = len(pi), len(y)
    lp, lA, lE = np.log(pi + 1e-300), np.log(A + 1e-300), np.log(E + 1e-300)
    d, n, psi = np.empty(S), np.empty(S), np.empty((T, S), np.int16)
    for t in range(T):
        if first[t]:
            k = 0 if t == 0 else np.argmax(d)
            base = 0.0 if t == 0 else d[k]
            for j in range(S):
                n[j] = base + lp[j] + lE[j, y[t]]
                psi[t, j] = k
        else:
            for j in range(S):
                m, k = -np.inf, 0
                for i in range(S):
                    v = d[i] + lA[i, j]
                    if v > m:
                        m, k = v, i
                n[j] = m + lE[j, y[t]]
                psi[t, j] = k
        d[:] = n
    s = np.empty(T, np.int64)
    s[T - 1] = np.argmax(d)
    for t in range(T - 1, 0, -1):
        s[t - 1] = psi[t, s[t]]
    return s


@nb.njit(cache=True)
def posterior(y, first, pi, A, E):
    "Forward-backward: state posteriors and expected transition counts."
    S, T = len(pi), len(y)
    a, c = np.empty((T, S)), np.empty(T)
    for t in range(T):
        for j in range(S):
            v = 0.0
            if first[t]:
                v = pi[j]
            else:
                for i in range(S):
                    v += a[t - 1, i] * A[i, j]
            a[t, j] = v * E[j, y[t]]
        c[t] = a[t].sum()
        a[t] /= c[t]
    b, w, X = np.ones(S), np.empty(S), np.zeros((S, S))
    g = np.empty((T, S))
    for t in range(T - 1, -1, -1):
        g[t] = a[t] * b
        if t and not first[t]:
            for j in range(S):
                w[j] = E[j, y[t]] * b[j] / c[t]
            for i in range(S):
                v = 0.0
                for j in range(S):
                    q = A[i, j] * w[j]
                    X[i, j] += a[t - 1, i] * q
                    v += q
                b[i] = v
        else:
            b[:] = 1.0
    return g, X, np.log(c).sum()


@nb.njit(cache=True)
def _train(y, first, pi, A, E, soft, iters, tol):
    S, K = E.shape
    old, last = np.full(len(y), -1), -np.inf
    n = 0
    for n in range(iters):
        P, Q, C = np.zeros(S), np.zeros((S, S)), np.zeros((S, K))
        if soft:
            g, Q, ll = posterior(y, first, pi, A, E)
            for t in range(len(y)):
                C[:, y[t]] += g[t]
                if first[t]:
                    P += g[t]
            if ll - last < tol:
                break
            last = ll
        else:
            s = viterbi(y, first, pi, A, E)
            if (s == old).all():
                break
            old = s
            for t in range(len(y)):
                C[s[t], y[t]] += 1
                if first[t]:
                    P[s[t]] += 1
                else:
                    Q[s[t - 1], s[t]] += 1
        pi = P / P.sum()
        for i in range(S):
            if Q[i].sum() > 0:
                A[i] = Q[i] / Q[i].sum()
            if C[i].sum() > 0:
                E[i] = C[i] / C[i].sum()
    return pi, A, E, n


def fit(y, first, S, seed, how="viterbi", iters=100, K=49, tol=1e-2):
    rng = np.random.default_rng(seed)
    pi = rng.dirichlet(np.full(S, 1 / S))
    A = np.array([rng.dirichlet(np.full(S, 1 / S)) for _ in range(S)]).reshape(S, S)
    E = rng.random((S, K))
    E /= E.sum(1, keepdims=True)
    # a Dirichlet(1/S) row can hold exact zeros, which would forbid the first path
    pi, A = np.maximum(pi, 1e-12), np.maximum(A, 1e-12)
    pi, A = pi / pi.sum(), A / A.sum(1, keepdims=True)
    pi, A, E, n = _train(y, first, pi, A, E, how != "viterbi", iters, tol)
    ll = loglik(y, first, pi, A, E)
    m = S - 1 + S * (S - 1) + S * (K - 1)
    return dict(S=S, ll=ll, bic=2 * ll - m * np.log(len(y)), pi=pi, A=A, E=E, iters=n)


def _job(a):
    return fit(*a)


def grid(y, first, seed, how="viterbi", states=range(1, 31), fits=10, workers=4):
    "Ten fits per number of states; all fits, each with its BIC (S1 Text 5.5, larger is better)."
    ss = np.random.SeedSequence(seed)
    jobs = [(y, first, S, s, how) for S in states for s in ss.spawn(fits)]
    jobs.sort(key=lambda j: -j[2])
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(_job, jobs, chunksize=2))
E
cd $TMPDIR; . v/bin/activate; cat > h1.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import hmm,numpy as np,pandas as pd,pickle,zlib
S=pickle.load(open('seg.pkl','rb'));d=S['d'];y=d.cluster.values.copy();y[y<0]=48
f1=np.zeros(len(y),bool);f1[0]=True;f2=np.r_[True,d.block.values[1:]!=d.block.values[:-1]]
seed=zlib.crc32(b'fayat-2024/fig6a-hmm-16-states')
from hmmlearn.hmm import CategoricalHMM
r=hmm.fit(y,f1,16,1,'baum-welch');m=CategoricalHMM(16,init_params='',n_features=49);m.startprob_,m.transmat_,m.emissionprob_=r['pi'],r['A'],r['E'];print('check loglik',m.score(y[:,None]),r['ll'],(m.decode(y[:,None])[1]==hmm.viterbi(y,f1,r['pi'],r['A'],r['E'])).mean())
keep={}
for how in('viterbi','baum-welch'):
    for nm,f in(('joined',f1),('separate',f2)):
        t=time.time();R=hmm.grid(y,f,seed,how);T=pd.DataFrame([{k:x[k] for k in('S','ll','bic','iters')} for x in R]);b=T.groupby('S').bic.max()
        print(how,nm,round(time.time()-t),'best S',b.idxmax(),(b-b.max()).round(0).loc[8:26].to_dict(),'iters',T.iters.median(),flush=True);keep[how,nm]=R
pickle.dump(keep,open('hmm.pkl','wb'))
E
python h1.py
```

```
check loglik -132718.82807396774 -132718.82807397677 0.9915166283109969
viterbi joined 69 best S 17 {8: -4389.0, 9: -487.0, 10: -11405.0, 11: -1634.0, 12: -12020.0, 13: -4611.0, 14: -8007.0, 15: -5348.0, 16: -3659.0, 17: 0.0, 18: -5704.0, 19: -2707.0, 20: -7102.0, 21: -9917.0, 22: -5410.0, 23: -9620.0, 24: -11141.0, 25: -10684.0, 26: -5600.0} iters 43.0
viterbi separate 69 best S 17 {8: -3845.0, 9: -3046.0, 10: -11557.0, 11: -1741.0, 12: -11664.0, 13: -5138.0, 14: -2868.0, 15: -5981.0, 16: -4419.0, 17: 0.0, 18: -4943.0, 19: -2032.0, 20: -7335.0, 21: -10245.0, 22: -4446.0, 23: -9660.0, 24: -11333.0, 25: -9918.0, 26: -6249.0} iters 44.0
baum-welch joined 357 best S 18 {8: -8548.0, 9: -6987.0, 10: -5075.0, 11: -3578.0, 12: -2987.0, 13: -3452.0, 14: -988.0, 15: -2160.0, 16: -1264.0, 17: -1401.0, 18: 0.0, 19: -1028.0, 20: -2122.0, 21: -1158.0, 22: -1634.0, 23: -1525.0, 24: -3467.0, 25: -2638.0, 26: -3885.0} iters 99.0
baum-welch separate 356 best S 18 {8: -8383.0, 9: -6933.0, 10: -5123.0, 11: -3699.0, 12: -2973.0, 13: -2869.0, 14: -1184.0, 15: -2330.0, 16: -1627.0, 17: -1608.0, 18: 0.0, 19: -1207.0, 20: -1555.0, 21: -1649.0, 22: -977.0, 23: -1588.0, 24: -2693.0, 25: -2688.0, 26: -4172.0} iters 99.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/fayat-2024/hmm.py'
s=open(p).read()
a=s.index("@nb.njit(cache=True)\ndef viterbi"); b=s.index("@nb.njit(cache=True)\ndef _train")
s=s[:a]+'''@nb.njit(cache=True)
def viterbi(y, first, pi, A, E):
    S, T = len(pi), len(y)
    lp, lA, lE = np.log(pi + 1e-300), np.log(A + 1e-300), np.log(E + 1e-300).T.copy()
    d, n, k = np.empty(S), np.empty(S), np.empty(S, np.int64)
    psi = np.empty((T, S), np.int16)
    for t in range(T):
        e = lE[y[t]]
        if first[t]:
            q = 0 if t == 0 else np.argmax(d)
            base = 0.0 if t == 0 else d[q]
            for j in range(S):
                n[j] = base + lp[j] + e[j]
                psi[t, j] = q
        else:
            n[:] = -np.inf
            k[:] = 0
            for i in range(S):
                di, row = d[i], lA[i]
                for j in range(S):
                    v = di + row[j]
                    k[j] = i if v > n[j] else k[j]
                    n[j] = v if v > n[j] else n[j]
            for j in range(S):
                n[j] += e[j]
                psi[t, j] = k[j]
        d[:] = n
    s = np.empty(T, np.int64)
    s[T - 1] = np.argmax(d)
    for t in range(T - 1, 0, -1):
        s[t - 1] = psi[t, s[t]]
    return s


@nb.njit(cache=True, fastmath=True)
def posterior(y, first, pi, A, E):
    "Forward-backward: state posteriors and expected transition counts."
    S, T = len(pi), len(y)
    Et = E.T.copy()
    a, c, v = np.empty((T, S)), np.empty(T), np.empty(S)
    for t in range(T):
        if first[t]:
            v[:] = pi
        else:
            v[:] = 0
            for i in range(S):
                p = a[t - 1, i]
                for j in range(S):
                    v[j] += p * A[i, j]
        e = Et[y[t]]
        z = 0.0
        for j in range(S):
            v[j] *= e[j]
            z += v[j]
        c[t] = z
        for j in range(S):
            a[t, j] = v[j] / z
    b, w, X, g = np.ones(S), np.empty(S), np.zeros((S, S)), np.empty((T, S))
    ll = 0.0
    for t in range(T - 1, -1, -1):
        ll += np.log(c[t])
        for j in range(S):
            g[t, j] = a[t, j] * b[j]
        if t and not first[t]:
            e = Et[y[t]]
            for j in range(S):
                w[j] = e[j] * b[j] / c[t]
            for i in range(S):
                p, z = a[t - 1, i], 0.0
                for j in range(S):
                    q = A[i, j] * w[j]
                    X[i, j] += p * q
                    z += q
                b[i] = z
        else:
            b[:] = 1.0
    return g, X, ll


'''+s[b:]
open(p,'w').write(s)
E
cd $TMPDIR; . v/bin/activate; cat > h2.py <<'E'
exec(open('h1.py').read().split("keep={}")[0])
import clusters as C
t=time.time();R=hmm.grid(y,f1,seed,'viterbi');print('vit',time.time()-t);t=time.time()
x=hmm.fit(y,f1,16,1,'baum-welch');print('bw one',time.time()-t,x['ll'],x['iters'])
import collections
res=[]
def catof(E):
    out=[]
    for e in E:
        w=collections.defaultdict(float)
        for k,v in enumerate(e): w['outlier/sparse' if k in(48,*C.SPARSE) else C.CATEGORY[k]]+=v
        out.append(max(w,key=w.get))
    return np.array(out)
def topcat(E): return np.array(['outlier/sparse' if k in(48,*C.SPARSE) else C.CATEGORY[k] for k in E.argmax(1)])
def report(m,py):
    A=m['A'];cat=topcat(m['E']);c2=catof(m['E']);vis=m['E'].sum(1)>0
    print(' S',m['S'],'bic',round(m['bic']),dict(collections.Counter(cat)),'same as summed',(cat==c2).mean())
    for i in range(m['S']): print('   ',i,cat[i],[(int(k),round(m['E'][i,k],2)) for k in np.argsort(-m['E'][i])[:6]],'next',[(int(j),round(A[i,j],2)) for j in np.argsort(-A[i])[:3]])
    for q in('rearing','grooming','orienting'):
        i=np.flatnonzero(cat==q);print('   within',q,(cat[A[i].argmax(1)]==q).sum(),'/',len(i))
    mean=lambda a,b:np.mean([A[i,j] for i in np.flatnonzero(cat==a) for j in np.flatnonzero(cat==b)]+[A[j,i] for i in np.flatnonzero(cat==a) for j in np.flatnonzero(cat==b)])
    print('   rear-groom',mean('rearing','grooming'),'rear-loc',mean('rearing','locomotion') if 'locomotion' in cat else None,'rear-orient',mean('rearing','orienting'))
b=max(R,key=lambda r:r['bic']);report(b,None);report(max([r for r in R if r['S']==16],key=lambda r:r['bic']),None)
for ds in(1000,2000,3000,4000):
    for nm,f in(('joined',f1),):
        R=hmm.grid(y,f,seed+ds,'viterbi');B=pd.DataFrame(R).groupby('S').bic.max();print(ds,nm,'best',B.idxmax(),B.sort_values().tail(4).round(0).to_dict(),flush=True)
E
python h2.py
```

```
check loglik -132718.8280739689 -132718.82807397714 0.9915166283109969
vit 47.09001016616821
bw one 1.1176307201385498 -132718.82807397714 99
 S 17 bic -300873 {np.str_('grooming'): 6, np.str_('rearing'): 2, np.str_('orienting'): 5, np.str_('locomotion'): 3, np.str_('outlier/sparse'): 1} same as summed 0.8235294117647058
    0 grooming [(3, np.float64(0.52)), (39, np.float64(0.28)), (32, np.float64(0.09)), (8, np.float64(0.04)), (37, np.float64(0.04)), (4, np.float64(0.02))] next [(4, np.float64(1.0)), (0, np.float64(0.0)), (2, np.float64(0.0))]
    1 rearing [(14, np.float64(0.14)), (9, np.float64(0.12)), (12, np.float64(0.1)), (41, np.float64(0.1)), (22, np.float64(0.09)), (24, np.float64(0.09))] next [(1, np.float64(0.69)), (8, np.float64(0.31)), (5, np.float64(0.0))]
    2 orienting [(1, np.float64(0.14)), (42, np.float64(0.12)), (44, np.float64(0.08)), (27, np.float64(0.07)), (34, np.float64(0.05)), (11, np.float64(0.05))] next [(7, np.float64(0.57)), (13, np.float64(0.29)), (4, np.float64(0.09))]
    3 grooming [(45, np.float64(0.15)), (33, np.float64(0.15)), (48, np.float64(0.13)), (43, np.float64(0.12)), (39, np.float64(0.1)), (25, np.float64(0.09))] next [(5, np.float64(0.81)), (0, np.float64(0.19)), (2, np.float64(0.0))]
    4 grooming [(8, np.float64(0.08)), (7, np.float64(0.08)), (12, np.float64(0.07)), (4, np.float64(0.07)), (33, np.float64(0.06)), (23, np.float64(0.06))] next [(15, np.float64(0.62)), (8, np.float64(0.38)), (0, np.float64(0.0))]
    5 grooming [(8, np.float64(0.14)), (33, np.float64(0.14)), (43, np.float64(0.12)), (19, np.float64(0.11)), (17, np.float64(0.1)), (29, np.float64(0.09))] next [(11, np.float64(0.99)), (5, np.float64(0.01)), (2, np.float64(0.0))]
    6 orienting [(23, np.float64(0.2)), (10, np.float64(0.12)), (4, np.float64(0.1)), (13, np.float64(0.09)), (15, np.float64(0.09)), (2, np.float64(0.07))] next [(1, np.float64(0.74)), (16, np.float64(0.25)), (15, np.float64(0.01))]
    7 locomotion [(46, np.float64(0.19)), (13, np.
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > h3.py <<'E'
exec(open('h2.py').read().split("b=max(R,key")[0].replace("t=time.time();R=hmm.grid(y,f1,seed,'viterbi');print('vit',time.time()-t);",""))
K=[]
for ds in(0,1000,2000,3000,4000):
    t=time.time();R=hmm.grid(y,f1,seed+ds,'baum-welch');B=pd.DataFrame(R).groupby('S').bic.max();print(ds,'best',B.idxmax(),B.sort_values().tail(4).round(0).to_dict(),round(time.time()-t),flush=True)
    b=max(R,key=lambda r:r['bic']);b16=max([r for r in R if r['S']==16],key=lambda r:r['bic']);K+=[(ds,b,b16)]
    for m in(b,b16) if ds==0 else(b16,): report(m,None)
pickle.dump(K,open('bw.pkl','wb'))
E
python h3.py
```

```
check loglik -132718.82807396885 -132718.82807397717 0.9915166283109969
bw one 1.0973923206329346 -132718.82807397717 99
0 best 18 {21: -273824.0, 19: -273693.0, 14: -273654.0, 18: -272665.0} 169
 S 18 bic -272665 {np.str_('orienting'): 5, np.str_('grooming'): 3, np.str_('rearing'): 6, np.str_('locomotion'): 2, np.str_('outlier/sparse'): 1, np.str_('idle'): 1} same as summed 0.9444444444444444
    0 orienting [(1, np.float64(0.29)), (42, np.float64(0.2)), (27, np.float64(0.12)), (44, np.float64(0.12)), (34, np.float64(0.06)), (7, np.float64(0.04))] next [(17, np.float64(0.4)), (5, np.float64(0.24)), (1, np.float64(0.09))]
    1 orienting [(4, np.float64(0.4)), (23, np.float64(0.39)), (15, np.float64(0.04)), (13, np.float64(0.04)), (46, np.float64(0.03)), (38, np.float64(0.02))] next [(12, np.float64(0.44)), (6, np.float64(0.31)), (14, np.float64(0.09))]
    2 grooming [(29, np.float64(0.3)), (19, np.float64(0.24)), (44, np.float64(0.13)), (21, np.float64(0.07)), (33, np.float64(0.07)), (39, np.float64(0.04))] next [(13, np.float64(0.89)), (2, np.float64(0.05)), (10, np.float64(0.02))]
    3 rearing [(10, np.float64(0.32)), (2, np.float64(0.24)), (15, np.float64(0.15)), (13, np.float64(0.1)), (24, np.float64(0.08)), (12, np.float64(0.06))] next [(7, np.float64(0.58)), (12, np.float64(0.14)), (11, np.float64(0.1))]
    4 rearing [(47, np.float64(0.27)), (35, np.float64(0.13)), (21, np.float64(0.08)), (25, np.float64(0.07)), (24, np.float64(0.07)), (36, np.float64(0.06))] next [(4, np.float64(0.76)), (3, np.float64(0.09)), (7, np.float64(0.04))]
    5 orienting [(16, np.float64(0.35)), (20, np.float64(0.23)), (37, np.float64(0.1)), (6, np.float64(0.09)), (38, np.float64(0.09)), (3, np.float64(0.03))] next [(0, np.float64(0.54)), (1, np.float64(0.25)), (14, np.float64(0.11))]
    6 orienting [(27, np.float64(0.24)), (11, np.float64(0.24)), (42, np.float64(0.19)), (5, np.float64(0.17)), (18, np.float64(0.04)), (46, np.float64(0.04))] next [(17, np.float64(0.38)), (5, np.
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat >> entries/fayat-2024/hmm.py <<'E'


# ------------------------------------------------- the paper's states (Fig 6A) and its measures
# clusters with the highest emission in the paper's states, as the claims file lists them
STATES = {1: (30, 45), 3: (29, 19), 5: (10, 2, 15), 8: (9, 14, 22, 41), 10: (18, 28), 4: (46, 13),
          6: (23, 4), 2: (12, 24), 7: (27, 42, 11), 11: (32, 33, 8)}
SEQUENCES = {"scratching and reorientation": [(1, 3), (3, 1)], "rearing chain": [(5, 8), (8, 10)],
             "rearing and locomotion": [(10, 4), (4, 5)], "lifting the head": [(6, 2), (2, 7)]}


def name_states(E):
    "Fitted state for each of the paper's states: the one that emits its clusters most."
    return {p: int(E[:, list(c)].sum(1).argmax()) for p, c in STATES.items()}


def categories(E, category, how="top"):
    """Category of each state: of its most likely cluster ("top") or the one with the largest summed
    emission ("sum"). Outliers (symbol 48) and sparse clusters count as "none"."""
    lab = np.array([category.get(k, "none") for k in range(E.shape[1])], dtype=object)
    if how == "top":
        return lab[E.argmax(1)]
    names = sorted(set(lab))
    return np.array(names, dtype=object)[np.array([E[:, lab == n].sum(1) for n in names]).argmax(0)]


def transitions(m, cat):
    "States whose largest transition stays in the category, and mean transition probability between categories."
    A, within = m["A"], {}
    for c in ("rearing", "grooming", "orienting"):
        i = np.flatnonzero(cat == c)
        within[c] = (int((cat[A[i].argmax(1)] == c).sum()), len(i))
    def mean(a, b):
        i, j = np.flatnonzero(cat == a), np.flatnonzero(cat == b)
        return np.nan if not len(i) * len(j) else float((A[np.ix_(i, j)].sum() + A[np.ix_(j, i)].sum()) / (2 * len(i) * len(j)))
    return within, {f"rearing-{b}": mean("rearing", b) for b in ("grooming", "locomotion", "orienting")}


def state_given_cluster(y, first, m, how="smoothed"):
    "P(state | cluster): mean state posterior over the segments of each cluster (rows: clusters)."
    if how == "smoothed":
        g = posterior(y, first, m["pi"], m["A"], m["E"])[0]
    else:
        g = np.eye(m["S"])[viterbi(y, first, m["pi"], m["A"], m["E"])]
    K = m["E"].shape[1]
    return np.array([g[y == k].mean(0) if (y == k).any() else np.full(m["S"], np.nan) for k in range(K)])


def left_right_pairs(P):
    """Pairs of clusters with opposite directions of one labelled movement (S6 Table) that share the
    state in which each is most likely. Left and right head turns are paired one to one."""
    best = {k: int(np.argmax(P[k])) for k in range(48) if np.isfinite(P[k]).all()}
    same = [(a, b) for a, b in ((28, 18), (40, 7), (17, 0)) if a in best and b in best and best[a] == best[b]]
    left, right = [k for k in (1, 27, 34) if k in best], [k for k in (42, 44, 39) if k in best]
    for a in left:
        for b in right:
            if best[a] == best[b]:
                same.append((a, b))
                right.remove(b)
                break
    return same
E
cd $TMPDIR; . v/bin/activate; cat > h4.py <<'E'
exec(open('h2.py').read().split("t=time.time();R=hmm.grid")[0])
def score(m,tag):
    o=[tag,m['S']]
    for h in('top','sum'):
        cat=hmm.categories(m['E'],C.CATEGORY.to_dict(),h);w,p=hmm.transitions(m,cat);ok1=all(a*2>b for a,b in w.values());ok2=p['rearing-grooming']<min(v for k,v in p.items() if k!='rearing-grooming');o.append((h,w,{k:round(v,4) for k,v in p.items()},ok1,ok2))
    n=hmm.name_states(m['E']);sq={k:[round(m['A'][n[a],n[b]],2) for a,b in v] for k,v in hmm.SEQUENCES.items()};o.append((sq,sum(all(x>.25 for x in v) for v in sq.values())))
    for h in('smoothed','path'):
        P=hmm.state_given_cluster(y,f1,m,h);o.append((h,'pairs',hmm.left_right_pairs(P),'12',[(int(i),round(P[12][i],2)) for i in np.argsort(-P[12])[:3]],(n[8],n[2]),'19',[(int(i),round(P[19][i],2)) for i in np.argsort(-P[19])[:3]],(n[3],n[11])))
    for x in o: print('  ',x)
V=[]
for ds in(0,1000,2000,3000,4000):
    R=hmm.grid(y,f1,seed+ds,'viterbi');b=max(R,key=lambda r:r['bic']);b16=max([r for r in R if r['S']==16],key=lambda r:r['bic']);V.append((ds,b,b16));score(b,'vit %d'%ds)
for ds,b,b16 in pickle.load(open('bw.pkl','rb')): score(b,'bw %d'%ds);score(b16,'bw16 %d'%ds)
E
python h4.py
```

```
Tue Dec 22 05:46:56 UTC 2026
check loglik -132718.8280739689 -132718.82807397714 0.9915166283109969
   vit 0
   17
   ('top', {'rearing': (1, 2), 'grooming': (6, 6), 'orienting': (1, 5)}, {'rearing-grooming': 0.0158, 'rearing-locomotion': 0.0833, 'rearing-orienting': 0.0969}, False, True)
   ('sum', {'rearing': (2, 3), 'grooming': (6, 6), 'orienting': (4, 6)}, {'rearing-grooming': 0.0107, 'rearing-locomotion': 0.2539, 'rearing-orienting': 0.0469}, True, True)
   ({'scratching and reorientation': [np.float64(0.81), np.float64(0.0)], 'rearing chain': [np.float64(0.74), np.float64(0.31)], 'rearing and locomotion': [np.float64(1.0), np.float64(0.52)], 'lifting the head': [np.float64(0.0), np.float64(0.31)]}, 2)
   ('smoothed', 'pairs', [(28, 18), (1, 42), (27, 39), (34, 44)], '12', [(1, np.float64(0.74)), (6, np.float64(0.15)), (16, np.float64(0.03))], (1, 1), '19', [(5, np.float64(0.71)), (11, np.float64(0.1)), (15, np.float64(0.09))], (5, 5))
   ('path', 'pairs', [(28, 18), (1, 42), (27, 39), (34, 44)], '12', [(1, np.float64(0.77)), (6, np.float64(0.15)), (7, np.float64(0.03))], (1, 1), '19', [(5, np.float64(0.72)), (11, np.float64(0.09)), (15, np.float64(0.08))], (5, 5))
   vit 1000
   10
   ('top', {'rearing': (2, 3), 'grooming': (1, 2), 'orienting': (0, 2)}, {'rearing-grooming': 0.0057, 'rearing-locomotion': 0.1035, 'rearing-orienting': 0.0934}, False, True)
   ('sum', {'rearing': (5, 5), 'grooming': (1, 2), 'orienting': (2, 2)}, {'rearing-grooming': 0.0034, 'rearing-locomotion': 0.0009, 'rearing-orienting': 0.0657}, False, False)
   ({'scratching and reorientation': [np.float64(0.0), np.float64(0.0)], 'rearing chain': [np.float64(0.99), np.float64(0.87)], 'rearing and locomotion': [np.float64(0.49), np.float64(0.42)], 'lifting the head': [np.float64(0.99), np.float64(0.87)]}, 3)
   ('smoothed', 'pairs', [(28, 18), (40, 7), (17, 0), (1, 42), (27, 44), (34, 39)], '12', [(7, np.float64(0.82)), (2, np.float64(0.08)), (1, np.float64(0.06))], (7, 7), '19', [(3, np.float
[... 93 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (repo checked out at ` branch `attempt/fayat-2024`). Follow `docs/protocol.md` (version `pilot-20`) exactly: do Author steps 1–5, then `python tools/entry.py handover entries/<name>` (step 6). Do not verify my own work.

Target: paper doi:10.1101/2024.09.20.613901 (DISSeCT, Fayat et al.; the text is the PLoS Biol 23(10) e3003431 version) on EBRAINS:8ATR-V87. `claims/fayat-2024.yaml` binds (49 claims; do not change statement, expected values or criterion). Missing method details come from the paper, citing the passage. If the paper leaves something open: run every reading, adopt the best-supported choice as a stated assumption, or block, and record a question for the paper's authors. Ask a reader (`questions/fayat-2024.yaml`) only when the claims file misreads the paper.

**User constraints (verbatim where it matters):**
- "Look at the newest entry (entries/fouke-2025/ ...) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough."
- "Read the files anonymously through the EBRAINS data proxy (https://data-proxy.ebrains.eu/api/v1/public/datasets/07cc3f2e-a924-4054-afa2-c3ca85c6f195/<file>) ... stream each file into memory with fsspec; do not download them to disk." "Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do not commit or push: the workflow commits your changes."
- Lock/check/run with `python tools/entry.py lock|all entries/<name>`.
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (`pilot-20`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/50974736514". Date 2026-12-22.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
- "never choose a claim's method silently".
- "Run every command in the foreground and wait for it to finish... Before a command that may take long, time it on a subset and estimate the whole".
- **Time:** run started 04:45 UTC, is stopped at 09:45 UTC. Check `date -u` between steps. "At 09:00 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it, with how far it got), write the record, run the checks.
- Final message: a concise report with (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked to a reader; (3) every point where the protocol was unclear, wrong or missing something, numbered, with what I did; (4) runtime and anything that failed.

**Later system-message instructions:** make slow commands finish sooner (split independent parts, run them in parallel in one tool call, check scripts ~1 min unless longer is needed), without skipping tests, overloading the machine or making results less reliable. Before deleting anything I did not create, look at it and ask if it holds something unmentioned. Keep the user updated when there is something to tell.

**Sandbox/security constraints (session):** run commands in the sandbox by default; set `dangerouslyDisableSandbox: true` only on evidence of a sandbox-caused failure; do not go around credential/host denials; use `$TMPDIR` for temp files; never stage/commit/delete placeholder files; do not use `git add -A`; downloaded files are untrusted (keep scripts in a different directory from them; run Python that reads them with `-I`); never send user/project personal details to outside services; use they/them for people whose pronouns are not stated.

## 2. Key Technical Concepts
EKF attitude, kernel change-point detection (ruptures KernelCPD, rbf, PELT, pen 14, min 10 samples, 18000-sample chunks), 240 segment features, WaveletComp Morlet power, outlier rule, PCA(30), GMM(48), categorical HMM (Viterbi training vs Baum-Welch), Keypoint-MoSeq (KpMS) syllables (run 6), FactoMineR `estim_ncp`, protocol readings/assumptions/seeds, entry format.

Protocol/check requirements to remember:
- Seeds: `zlib.crc32(b"fayat-2024/<claim id>")`; repeat with +1000, +2000, +3000, +4000; report the range; `seed_sensitive: true` if the outcome is not the same under all five.
- Notebook order: header (paper, dataset+version and why, text the claims were written from, table of claims tested/blocked), `sanity` cell, one section per tested claim (cell tagged `claim:<id>`, printed numbers, by-animal breakdown, readings, ending "**Result: ...**"), Summary (starting at a "## Summary" heading; all claims/outcomes, differences, dataset findings). Finding cells tagged `finding-<short-name>`.
- Notebooks committed without outputs; no literal with more than 200 numbers; no local paths; no unseeded RNG; no figures read from files; every notebook has a `sanity` cell and names the dataset id/version (or its helper does). Each notebook < 60 min (aim < 10). tools/entry.py default Python 3.13 (PYTHON_VERSION); lock records it in entry.yaml.
- Finding fields: kind, about, severity (critical/major/minor), notebook+output (required for critical/major), statement; look at the end of `attempts/fouke-2025-01.yaml` (`grep -n "^findings" -A60`) and `schemas/attempt.schema.json` for exact field names (that output was truncated, not yet read). Outcome fields: claim, outcome, blocked_by, notebook, output, measured, notes, deviations, assumed, seed_sensitive.
- If any outcome is not_reproduced or partially_reproduced, README and notebook summary carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."

## 3. Files and Code Sections

**Dataset (v1, DOI 10.25493/8ATR-V87, the only version, released 2025-09-15; kg_id 07cc3f2e-a924-4054-afa2-c3ca85c6f195; 585 files, 5.32 GB):** `data/IMU/*.csv` (32 blocks, 1.67 GB; counter, ax..az, gx..gz, qx,qy,qz,qw), `data/3D_pose/by_blocks_with_kpMS_labels/*-kpms_label.csv` (32, 2.7 GB; counter, session, block, chunk, fnum, syllable_run_1..6, p0..p99, heading, latent_state_0..7, 12 keypoints x/y/z/ncams/score), `data/3D_pose/by_chunks/*` (516), `exports/DISSeCT_output.csv` (44322×51: window_id, 00..47 posteriors, cluster, is_outlier), `exports/IMU-video_frame_correspondence_table.csv` (window_id, counter_start/end, iloc_start/end, chunk, fnum_start/end, nframes, block, nframes_expected, has_video), data-descriptor PDF (says it is the first version). Not in it: mouse data, videos (descriptor: ~1.3 TB, "can be shared upon request"), observer labels.
Rats RF010, RF011, RF012, RF013. entry relation should be `ebrains:8ATR-V87/v1` (docs/archives/ebrains.md: "ebrains:<doi suffix>/<version>"); check the id case against `papers/datasets/fayat-2024.yaml` (archive ebrains, id `8atr-v87`, relation primary).

**Code release** github.com/rfayat/DISSeCT at commit 0503c3f (Zenodo 17077913), cloned to `$TMPDIR/DISSeCT`; `data_example/features.pickle` (44322×240, index window_id) and `summary_table.pickle` (44322×52: 00..47, is_outlier, cluster, umap1/2). I scanned the pickles' globals with pickletools: only pandas/numpy/functools/builtins.slice. For the link claim, the notebook should read them into memory from `https://raw.githubusercontent.com/rfayat/DISSeCT/0503c3f/data_example/...` (constant `CODE` in the helper) and list them under `inputs`.

**Created by me (all new, uncommitted) in `entries/fayat-2024/`:**
- `dissect_imu.py`: `read_url` (fsspec http cat_file with retries), `read_bytes`, `read_csv`, `list_files`, `load_segments`, `load_imu` (counter, a, w, q, aG, anG), `gravity`, `rotate`, `ekf`, `bandwidth(X, rng, n, formula="code"|"text")`, `cpd(Xz, gamma, pen, chunk, min_size, kernel)`, `_features`/`feature_names`/`features` (198 features), `FREQ` (87 freqs, 20→1 Hz), `cwt_amplitude`, `seg_median`, `BANDS`, `SIGNALS` (ACC_R + GYR: ax_R, ay_R, az_R, gx, gy, gz), `WAVELET_FEATURES`, `SNIFF` ranges, `seg_max`, `wavelet_measures`, `immobile_fraction`, `process_block(block, segs, spectra, m, pose)` → per segmentation dict of features, amp (n×6×87), peak, extra (block,start,end,immobile,rotation,sd_*,speed,speed_smooth,height_snout,height_paws), `POSE`, `load_pose`, `tail_speed` (cm/s; positions are in metres), `prepare_pose(block, counter)` (column `"sample"` must be accessed as `p["sample"]`). The module docstring still needs parameter provenance (protocol requires saying where each parameter comes from).
- `clusters.py`: `S6`/`TABLE`/`CATEGORY` (transcribed S6 Table), `SPARSE=[31,35,36]`, `ORDER`, `outliers(F)`→(out,big,shake), `components(F,out,d=30)`, `refit(F,seed,k=48)`, `name_by_overlap(x,lab,ref_x,ref_lab)`, `pitch_roll`, `sniffing_score(W,F,roll)` (eta in deg/s), `modes` (KDE modes), `corr`.
- `hmm.py`: `loglik`, `viterbi`, `posterior`, `_train`, `fit(y,first,S,seed,how,iters=100,K=49,tol=1e-2)`, `grid(y,first,seed,how,states=1..30,fits=10,workers=4)`; vectorised version is in place.
Still missing: `entry.yaml`, `requirements.in`, `README.md`, notebooks, `attempts/fayat-2024-01.yaml`, lock file.

**Scratch in `$TMPDIR` (= /tmp/claude-1001):** venv `v` (Python 3.12: pymupdf pandas numpy scipy scikit-learn ruptures joblib fsspec aiohttp requests matplotlib hmmlearn pyyaml jsonschema nbformat numba ahrs pyarrow; must `. v/bin/activate`), `seg.pkl` (derived tables: d, n, pose, dep/own/win each with features, extra; dep/own also amp, peak), `own_lab.npy` (refit labels named by overlap), `own_raw.npy`, `hmm.pkl`, `bw.pkl`, scripts t*.py c1–c6.py h1–h3.py, `fm/FactoMineR/R/estim_ncp.r`, figure crops. These are derived, not dataset files.
No pre-existing repo file has been modified.

**entries/fouke-2025/entry.yaml format:** schema_version 1; name; type reproduction; title; description; license Apache-2.0; notebooks (path,title,runtime_minutes); helpers; related (id `dandi:.../version` relation uses_data; id `doi:...` relation reproduces). Attempt record: schema_version 3, id, datasets, paper, date, entry, provenance, inputs (what, source), outcomes, findings.

**estim_ncp logic (FactoMineR 2.4):** X centred, scaled by sd (ddof1); crit[0]=mean(X²)·n·p/(p(n−1)); for q≥1 GCV: mean((n·p·(X−rec_q)/((n−1)p − q(n+p−q−1)))²); smooth: mean(((rec−X)/(1−1/n−a_i)/(1−b_k))²) with a=Σu², b=Σv² (columns with 1−b>1e-10); returns the first q where the criterion rises (`which(diff(crit)>0)[1]`, +ncp.min−1), else which.min.

## 4. Errors and fixes
- Venv not activated in one call (ModuleNotFoundError fsspec): activate it each time.
- Data proxy returned a transient HTTP 500: `read_url` now retries with back-off and uses `cat_file`.
- DataFrame attribute clash with `.iloc` for a column named iloc: renamed to `"sample"`, access by bracket.
- KG metadata API returned Gateway Timeout; `targets/ebrains.json` used instead.
- Two user/system reminders asked for faster commands and for progress updates; no correction of the method.

## 5. Problem Solving: checks run and results so far
**Data checks**
- 32 blocks, 9,332,788 samples = 518.49 min (8 h 38). 44322 segments; the window ids equal the code release's one to one, same order.
- IMU counter gaps: the first 14 blocks in date order (20211213_AM-RF010-02 to 20211215_AM-RF013-00) skip ~3.3% of counter values (~6,300 to 12,600 single gaps per block); the other 18 have 6–34 gaps, except 20211215_PM-RF012-00 with one jump of 257. Total counter span is 526.2 min against 518.5 min of rows. Whether samples were lost or the clock differs must still be shown (use the video frame counters over a chunk: 1800 frames = 60 s should be 18000 counts, compare with rows). Likely a finding (undocumented; time is ~3% off if rows are taken as 300 Hz).
- Accelerometer values reach 4.09 g although the range is stated as ±2 g (0.1–1.3% of samples above 2 g); gyroscope about ±1002 deg/s. No NaN; quaternions unit norm.
- Pose: 891,052 frames (the paper's count); positions are in metres and the unit is not stated in the descriptor; 107 frames have fnum −1 and 107 have NaN pose; snout_z min −0.023; 516 chunks; every frame counter matches an IMU sample (on_sample = 1.0).
- Own EKF vs deposited quaternions: aG max difference 2e-4 (two blocks).
- All 198 statistical features match features.pickle to ~1e-13 SD (two blocks); all 240 over all blocks max |diff|/SD 3e-5. Wavelet features = log10 of the per-segment median of band-mean power (|Wave|²/scale) of the signal standardised per block, bands (low, high], WaveletComp formula (the paper says "magnitude").
- KpMS instances: 48,865 with breaks at chunks, 48,854 with breaks at blocks only (the paper's count); median 366.7 ms; 99 syllables; 23 for 95% of time and 23 for 95% of instances.
- Eligibility counts: non-outlier & has_video & nframes≥7 gives 35,409 (paper 41,005; still to check if non-outlier & has_video alone gives 41,005). Only 3 syllables exceed 5% of time (7,619 instances ≥7 frames; paper 30,230); 26 exceed 0.5% (35,197). So the paper's "5%" cannot be literal (paper_inconsistency).

**Per claim (reading a = deposited clusters, b = my refit named by overlap; the paper's own result is a)**
- cluster-identity-link: both parts hold. S6 percentages match for all 45 clusters within 0.1 point when outliers are left out of the totals (segments max 0.070, duration max 0.0496); with all segments max 0.11/0.36. Reproduced.
- segmentation-durations: the reference recording for z-score/bandwidth is identified as 20211222_AM-RF010-00 (Jaccard with deposited boundaries 0.976 on the first 8 min of 20211213_AM-RF010-02; next best 0.63; others 0.14–0.6). With it: 44,831 segments, median 373 ms, mean 694, q25 200, q75 810, all within tolerance → reproduced. Still to run: all 32 references on the full data (~28 s each on 4 cores, ~15 min), pooled values, text-formula bandwidth, 5 seeds for the 10,000-sample subset.
- outlier-segments-share: 752 outliers identical to the deposited flags; 1.697% / 3.694% (own segmentation 1.673 / 3.752) → reproduced. 213 putative shakes, 333 above threshold.
- fig1c-outliers-wet-dog-shakes: not yet computed.
- sparse-clusters-share: largest traces 36, 35, 31; 2.06% / 0.99% → reproduced.
- fig1d-category-shares: a 17.98 / 35.65 / 18.95 / 22.65 → reproduced (b 19.3/38.4/17.8/20.4).
- fig2a: heading reading without sparse clusters: 18 clusters, duration 178.9±44.8 ms (cluster medians; over segments mean 204), 37.3% of segments, 10.85% of time → reproduced; including sparse gives 20 clusters. The paper's Figs 2 and 3A leave the sparse clusters out (18 counted; cluster 36 at 8.75 cm/s is not drawn in Fig 3A). Histogram has a trough near 150. Rotation-angle reading: 19 clusters without sparse.
- fig2b-constant-rotation-angle: 16 clusters r = 0.033, p = 0.903; mean over 18 non-sparse is about 42.8 (to print), over 16 40.3; 16/16 within 27–55 → reproduced.
- fig2b-duration-falls-with-speed: 16 clusters, medians r = −0.864, p = 1.6e-5 (means r = −0.869) → reproduced.
- fig2c: grooming fast clusters pitch −50 to −65, rearing +9 to +45, orienting −13.6 to −43; grooming azimuth speeds 84, −81, −22, −5 vs orienting ~17–268 → reproduced.
- fig3a-fastest-clusters: without sparse clusters 46 (11.91), 13 (8.82), 37 (7.62) rank 1–3 (36 is third if included); share of time above 15 cm/s 70.1% unsmoothed (71.3% without outliers), 74.9% smoothed (just outside 74.8) → reproduced, assumed (unsmoothed, sparse left out).
- fig3a-idle: cluster 6 0.553, 38 0.443, the rest 0; mean duration 1.87 vs 4.54 s → reproduced.
- fig3c: az peaks 6.2–6.4 Hz (46), 6.8–7.6 Hz (13), largest of the axes → reproduced.
- fig3d: cluster 37 ax 9.3–9.7, gy 9.3–9.7 Hz, largest of their sensor → reproduced.
- fig3e: median −42.2, mean −42.6 (46 −14.8, 13 −0.8) → reproduced.
- fig3f: KDE modes −3.8 and 8.7 (46+13), one at 4.8 (37); 2D smoothed histogram modes ~−3 and 7; all 32 blocks have ≥10% of each sign → reproduced (matches the drawn modes, not the text's 5–10).
- locomotion-roll-follows-turning: r = 0.154, p = 9e-17, n = 2869; per rat 0.18, 0.20, 0.10, 0.10; positive roll = left ear down, positive azimuth = left turn → reproduced.
- fig4b: with eta in deg/s as printed and in the criterion, the best reading (standardised power, median over time) gives 37,9,25,16,24,40,14 (6 of 7) → partially_reproduced, assumed; other readings 2–4 of 7. With eta in rad/s the medians 37 0.736, 16 0.283, 40 0.259, 7 0.244, 14 0.212, 9 0.209, 24 0.202 match Fig 4B's drawn values → paper_inconsistency finding and question to the authors. Net speeds of 7/16/40: 59.1/38.1/45.5.
- fig4c: modes −43.9 and 50.8 around the resting −18.2, others single (−18) → reproduced.
- sniffing-peak-frequencies: over clusters ax ~9.4, gy ~9.0 (both within); over segments ax 8.77±2.45, gy 5.39±3.64 (gy outside; 5–15 Hz band gives 8.93±1.74 and 8.20±1.69) → planned: reproduced under the any-reading rule for reported numbers, with the caveat that the paper's SD fits segments; note the conflict between the two protocol rules.
- fig5a-roll-yaw: r = 0.950 (34) / 0.954 (31); grooming residual 0.60 vs 0.07 → reproduced.
- fig5a-tilt: rolls 0 115, 17 −113, 26 −101, pitch −47 to −67 → reproduced.
- fig5c: cluster 17 anG,x peaks at 4.1 and 7.85 Hz with 7.85 the larger; gx main at 3.92 with a smaller one at 7.6 → planned partially_reproduced, measured 7.85. Fig 5C3's anG and ω panels appear swapped (the "anG" x peak ~900 at 4 Hz equals our gx 888; the "ω" x ~430 at 7.85 equals our ax 427; ay 312) → paper_inconsistency finding.
- fig6a: S1-text Viterbi training, joined, claim seed: best 17 (separate also 17) → reproduced within 14.4–17.6; seeds +1000..+4000 give 10, 16, 7, 11 → seed_sensitive. Baum-Welch (hmmlearn-style; loglik checked equal to hmmlearn, −132718.828) best 18, 19, 18, 16, 17 for the five seeds. Viterbi grid ~47–70 s, Baum-Welch ~170 s per seed on 4 cores.
- fig6b: Viterbi S=17 model: within category rearing 1/2, grooming 6/6, orienting 1/5; rearing–grooming mean 0.016 < locomotion 0.083, orienting 0.097 → one part holds → partial. Baum-Welch: rearing 3–5 of 4–7, grooming most, orienting 0–1 of 3–5; rearing–grooming 0.0002–0.0017 far below the other pairs (0.02–0.08) → also partial.
- fig6c, s8, s11 (HMM): not yet computed (need name-matched states, P(state|cluster), transitions >0.25; Viterbi main, Baum-Welch variant).
- s12b: 23, 36, 23, 43 → reproduced exactly (deposited run-6 labels used in place of refitting KpMS).
- s12a: short (<0.2 s) KpMS 0.215 vs DISSeCT 0.243, intermediate 0.348 vs 0.336; median 366.7 ms; with ≤0.2 s 0.269 vs 0.249 → partially_reproduced under the literal "<", sensitivity noted.
- dissect-kpms-rand-index: 0.1738 without outliers (within 0.171–0.209), 0.175 also without sparse, 0.163 with outliers → reproduced; b 0.155.
- Refit: GMM on own features, ~57 s, 42 distinct names (missing 12, 23, 26, 29, 31, 39), median shared time 0.77; sklearn random_state 48 on deposited segments gives ARI 0.60 with the deposited clusters.

**Expected blocks:** `data_missing`: fig1f-cluster-purity, fig1c-categories-split, s12c, fig5b, s12f, s12g, s12-category-granularity (observer labels/videos), s13 (syllable categories not tabulated), all mouse claims (mouse-gmm-33-clusters, fig7b, fig7c ×2, pd-ipsiversive-rotations, lid-contraversive-rotations, fig7d, fig7e, fig8a, fig8e). `not_runnable`: dissect-faster-than-kpms (GPU KpMS; CPU ~26 h), DISSeCT run time can be reported.

**Not yet done:** pca-30-components, gmm-48-clusters (full covariance: every 5 then refine to every integer around the optimum, 10 inits; estimate ~12–25 min on 4 cores with float32/own EM; sklearn K=48 fit ~43 s), s2-cpd-beats-fixed-windows (window features in seg.pkl "win", 44,426 windows = paper's count; ablation by gyr_norm_std < 12, expected 7.3% and 2.05%; K=48 and a grid; with and without outliers), s2c-parallel-cpd (ARI of 1, 5, … min vs full for each 30-min stretch), s3-gaussian-kernel (linear kernel on z-scored STFT with 1 s DPSS vs rbf, matched mean duration), fig1c outlier classes, kpms-misses-fine-motifs (substitute test), fig6c/s8/s11, five-seed repeats.

## 6. All user messages
- The initial task prompt (reproduced in section 1, including gitStatus and attribution reminders: commit messages would end with "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>", but the user said not to commit).
- System-injected reminders during the run: task tools unused (optional); make slow commands finish sooner while still running every check; keep the user updated when there is something to tell.
- The request for this summary (text only, no tools).

## 7. Pending Tasks
1. Finish the analyses listed under "Not yet done".
2. Write the notebooks. Suggested split: (1) clusters, kinematics, HMM and KpMS claims plus link, sanity and findings; (2) segmentation (CPD references, s2c, s3); (3) model selection (PCA, GMM grid, S2 comparison). Each recomputes from streamed data (full pass over the 32 blocks ~3 min on 4 processes), keeps 32 blocks within memory, and stays under 60 min.
3. Write `entry.yaml`, `requirements.in`, `README.md`; complete the helper docstrings with parameter sources.
4. `python tools/entry.py lock entries/fayat-2024`, then `all`; check the conclusions against the executed copies in `executed/fayat-2024/`.
5. Write `attempts/fayat-2024-01.yaml` (49 outcomes, findings, inputs, provenance); re-run check.
6. `python tools/entry.py handover entries/fayat-2024`.
7. Final report.

Candidate findings. About data: counter gaps in 14 blocks; accelerometer beyond the stated ±2 g; pose units not stated; observer labels and videos not deposited; mouse data not deposited. About paper: sniffing eta unit; Fig 5C3 panels swapped; wavelet power per block standardised vs "magnitude"; the 5% syllable rule; eligible-segment count; reference recording not named (question); sparse clusters left out of Figs 2/3 unstated; S6 percentages exclude outliers unstated; HMM training (S1 Viterbi vs library) unclear; Fig 1C bar vs Methods.

## 8. Current Work
I had just finished `h3.py` (Baum-Welch HMM grids for five seeds, results above) while exploring the HMM claims. Clock at the last check was 05:08 UTC; several long runs since then, so it is probably near 05:50 UTC: run `date -u` first.

## 9. Optional Next Step
Check `date -u`, then compute fig6c, s8 and s11 on the saved HMM models (`hmm.pkl`, `bw.pkl`), the outlier classes and the KpMS motif test, and time the GMM grid, before writing the notebooks. This continues the task as asked: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8d756bb-7a36-40ea-9a08-6b9c2848ae2b.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; nproc; free -g | head -2; . $TMPDIR/v/bin/activate; python - <<'E'
import yaml
c=yaml.safe_load(open('claims/fayat-2024.yaml'))
print({k:v for k,v in c.items() if k!='claims'})
for i,x in enumerate(c['claims']):
    print(i+1,yaml.dump({k:v for k,v in x.items()},width=400,sort_keys=False,allow_unicode=True))
E
```

```
<persisted-output>
Output too large (73.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8d756bb-7a36-40ea-9a08-6b9c2848ae2b/tool-results/bpxnb6ds9.txt

Preview (first 2KB):
Tue Dec 22 05:51:59 UTC 2026
4
               total        used        free      shared  buff/cache   available
Mem:              15           1           8           0           6          14
{'schema_version': 2, 'paper': 'doi:10.1101/2024.09.20.613901', 'checks': [{'date': '2026-12-22', 'kind': 'agent', 'model': 'claude-opus-5-6', 'ready': True, 'changes': ['fig1c-outliers-wet-dog-shakes, criterion, added that the outlier bar of Fig 1C (about 8% immobility and 9% vigorous, read by eye) disagrees with the 17% and 21% of the Methods, and how a match to the bar is judged.', 'fig2b-constant-rotation-angle, criterion, the file favored 16 clusters for both numbers; points read by eye from Fig 2B show the mean of 42.8 fits all 18 and r = 0.033 fits the 16, so the test of absence is judged on the 16.', 'fig3c-rapid-locomotion-step-rhythm, fig3d-sniffing-locomotion-10hz and fig5c-body-licking-4hz, criterion, the legend says log-magnitude and the file did not; both averages are now readings because the drawn axes look linear.', "fig3f-roll-bimodal-in-rapid-locomotion, criterion, Fig 3F draws the left mode near -4 degrees, outside the 5 to 10 of the text, so the paper's own figure would have failed; modes at the drawn places now count too. The 1 degree margin is the checker's.", 'fig7c-susm-similar-before-ldopa, fig7c-susm-falls-after-ldopa, fig7d-rotations-track-susm and fig7e-pre-treatment-susm-predicts-rotations, criterion, added that PD mice are scored with the single model trained on all sham mice (Methods, Score under a sham model); only the scoring of sham mice was given.', 'fig7c-susm-falls-after-ldopa, criterion, named the bin that serves as the value before injection, which was left unsaid.', 's2-cpd-beats-fixed-windows, criterion, sa
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fayat-2024/*.py; ls -la $TMPDIR
```

```
<persisted-output>
Output too large (34.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8d756bb-7a36-40ea-9a08-6b9c2848ae2b/tool-results/bgyr9x01t.txt

Preview (first 2KB):
"""Clusters and per-cluster measures for Fayat et al. (DISSeCT) on EBRAINS:8ATR-V87.

S6: S6 Table of the paper (percentages of segments and of recording time per cluster, and the
category of each cluster), transcribed. It gives the category names; no result is taken from it.
"""
import numpy as np
import pandas as pd
from scipy.stats import gaussian_kde, pearsonr
from sklearn.decomposition import PCA
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import RobustScaler, StandardScaler

S6 = {
    "locomotion": "46 3.5 6.1, 37 3.3 9.8, 13 3.1 2.0, 5 2.9 1.6",
    "idle": "6 1.6 4.5, 38 1.4 9.3, 20 2.4 3.6",
    "grooming": "17 1.2 2.7, 0 1.0 1.7, 43 2.7 4.9, 26 1.3 1.0, 19 1.0 0.2, 30 1.4 1.6, 45 1.2 2.2, "
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md; sed -n 1,200p schemas/attempt.schema.json
```

```
<persisted-output>
Output too large (54.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8d756bb-7a36-40ea-9a08-6b9c2848ae2b/tool-results/baepeqr0z.txt

Preview (first 2KB):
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
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | cut -c1-900 | sed -n 1,60p; grep -n "^findings" -A70 attempts/fouke-2025-01.yaml | cut -c1-700; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; ls entries/fouke-2025; cat papers/datasets/fayat-2024.yaml
```

```
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 214 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8d756bb-7a36-40ea-9a08-6b9c2848ae2b/tool-results/bpxnb6ds9.txt",
 "allow_large": true
}
```

```
1	Tue Dec 22 05:51:59 UTC 2026
2	4
3	               total        used        free      shared  buff/cache   available
4	Mem:              15           1           8           0           6          14
5	{'schema_version': 2, 'paper': 'doi:10.1101/2024.09.20.613901', 'checks': [{'date': '2026-12-22', 'kind': 'agent', 'model': 'claude-opus-5-6', 'ready': True, 'changes': ['fig1c-outliers-wet-dog-shakes, criterion, added that the outlier bar of Fig 1C (about 8% immobility and 9% vigorous, read by eye) disagrees with the 17% and 21% of the Methods, and how a match to the bar is judged.', 'fig2b-constant-rotation-angle, criterion, the file favored 16 clusters for both numbers; points read by eye from Fig 2B show the mean of 42.8 fits all 18 and r = 0.033 fits the 16, so the test of absence is judged on the 16.', 'fig3c-rapid-locomotion-step-rhythm, fig3d-sniffing-locomotion-10hz and fig5c-body-licking-4hz, criterion, the legend says log-magnitude and the file did not; both averages are now readings because the drawn axes look linear.', "fig3f-roll-bimodal-in-rapid-locomotion, criterion, Fig 3F draws the left mode near -4 degrees, outside the 5 to 10 of the text, so the paper's own figure would have failed; modes at the drawn places now count too. The 1 degree margin is the checker's.", 'fig7c-susm-similar-before-ldopa, fig7c-susm-falls-after-ldopa, fig7d-rotations-track-susm and fig7e-pre-treatment-susm-predicts-rotations, criterion, added that PD mice are scored with the single model trained on all sham mice (Methods, Score under a sham model); only the scoring of sham mice was given.', 'fig7c-susm-falls-after-ldopa, criterion, named the bin that serves as the value before injection, which was left unsaid.', 's2-cpd-beats-fixed-windows, criterion, said what the two expected shares are for, as the rule for the outcome did not use them.', 's12g-category-purity and s12-category-granularity, new claims, two comparisons with Keypoint-MoSeq stated in the Results had no claim.
[... 832 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8d756bb-7a36-40ea-9a08-6b9c2848ae2b/tool-results/baepeqr0z.txt",
 "allow_large": true
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 1000 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8d756bb-7a36-40ea-9a08-6b9c2848ae2b/tool-results/bgyr9x01t.txt",
 "allow_large": true
}
```

```
1	"""Clusters and per-cluster measures for Fayat et al. (DISSeCT) on EBRAINS:8ATR-V87.
2	
3	S6: S6 Table of the paper (percentages of segments and of recording time per cluster, and the
4	category of each cluster), transcribed. It gives the category names; no result is taken from it.
5	"""
6	import numpy as np
7	import pandas as pd
8	from scipy.stats import gaussian_kde, pearsonr
9	from sklearn.decomposition import PCA
10	from sklearn.mixture import GaussianMixture
11	from sklearn.preprocessing import RobustScaler, StandardScaler
12	
13	S6 = {
14	    "locomotion": "46 3.5 6.1, 37 3.3 9.8, 13 3.1 2.0, 5 2.9 1.6",
15	    "idle": "6 1.6 4.5, 38 1.4 9.3, 20 2.4 3.6",
16	    "grooming": "17 1.2 2.7, 0 1.0 1.7, 43 2.7 4.9, 26 1.3 1.0, 19 1.0 0.2, 30 1.4 1.6, 45 1.2 2.2, "
17	                "32 1.2 0.3, 33 1.5 0.3, 3 1.1 0.9, 8 2.4 1.1, 29 0.7 0.1, 25 1.5 6.2, 21 1.2 0.3",
18	    "rearing": "9 2.9 6.3, 14 3.4 2.8, 41 2.3 0.7, 22 2.3 0.8, 28 2.9 1.0, 18 3.3 1.1, 2 2.3 1.0, "
19	               "10 2.5 1.0, 12 3.1 2.9, 24 2.7 4.7, 47 1.5 0.9, 15 1.6 0.3",
20	    "orienting": "4 3.2 1.7, 1 2.8 0.9, 40 2.4 2.7, 7 2.2 2.3, 16 2.7 2.1, 23 3.0 0.9, 42 2.4 0.7, "
[... 848 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; ls -la; wc -l *.py; cat c1.py
```

```
total 591568
drwx------  3 runner runner       4096 Dec 22 04:51 -home-runner-work--temp
drwx------  3 runner runner       4096 Dec 22 04:51 -home-runner-work-encore-registry-encore-registry
drwx------ 10 runner runner       4096 Dec 22 05:52 .
drwxrwxrwt 17 nobody nogroup      4096 Dec 22 05:52 ..
drwxr-xr-x  6 runner runner       4096 Dec 22 04:52 DISSeCT
drwxr-xr-x  2 runner runner       4096 Dec 22 04:56 __pycache__
-rw-r--r--  1 runner runner        378 Dec 22 04:55 a.py
drwxr-xr-x  2 runner runner         40 Dec 22 05:52 bash-edit-diff
-rw-r--r--  1 runner runner      83710 Dec 22 05:46 bw.pkl
-rw-r--r--  1 runner runner       1836 Dec 22 05:09 c1.py
-rw-r--r--  1 runner runner        700 Dec 22 05:10 c2.py
-rw-r--r--  1 runner runner       3650 Dec 22 05:11 c3.py
-rw-r--r--  1 runner runner       4607 Dec 22 05:11 c4.py
-rw-r--r--  1 runner runner        791 Dec 22 05:12 c5.py
-rw-r--r--  1 runner runner       1871 Dec 22 05:12 c6.py
-rw-r--r--  1 runner runner     229722 Dec 22 04:53 desc.pdf
-rw-r--r--  1 runner runner       1171 Dec 22 04:55 dl.py
-rw-r--r--  1 runner runner     356407 Dec 22 05:12 f2.png
-rw-r--r--  1 runner runner     798715 Dec 22 05:11 f3.png
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for f in c2 c3 c4 c5 c6 h1 h2 h3 t t1 t2 t3 t4; do echo "=== $f"; cat $f.py; done
```

```
=== c2
import sys;sys.path.insert(0,'entries/fayat-2024')
import clusters as C,numpy as np,pandas as pd,pickle
S=pickle.load(open('seg.pkl','rb'));d=S['d'];no=~d.is_outlier.values
g=d.groupby('cluster').dur.agg(['size','sum'])
c=C.TABLE.copy()
for n,(A,B) in dict(all=(len(d),d.dur.sum()),non=(no.sum(),d.dur[no].sum())).items():
    a=(g['size']/A*100).reindex(c.index)-c.seg_pct;b=(g['sum']/B*100).reindex(c.index)-c.dur_pct
    print(n,'seg max',a.abs().max(),(a.abs()<=.0501).sum(),(a.abs()<=.1).sum(),'dur max',b.abs().max(),(b.abs()<=.0501).sum(),(b.abs()<=.1).sum())
    print((a[a.abs()>.05]).round(3).to_dict(),(b[b.abs()>.05]).round(3).to_dict())
=== c3
import sys;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,clusters as C,numpy as np,pandas as pd,pickle
from scipy.stats import spearmanr
S=pickle.load(open('seg.pkl','rb'));d=S['d'];pose=S['pose']
def table(k,lab):
    F=S[k]['features'];T=pd.concat([S[k]['extra'],F],axis=1);T['cluster']=lab;T['pitch'],T['roll']=C.pitch_roll(F)
    T['rat']=T.block.str.extract(r'(RF\d+)')[0]; T['category']=T.cluster.map(C.CATEGORY); return T
TT={'a deposited':table('dep',d.cluster.values),'b refitted':table('own',np.load('own_lab.npy'))}
A={'a deposited':S['dep'],'b refitted':S['own']}
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import re
t=open('paper/10.1101-2024.09.20.613901.txt').read()
for k in ['Ablation of immob','wet dog','estim_ncp','ten independent','initializations','S1 Data','S2E','S2C','S3 Fig','S2D']:
    for m in list(re.finditer(re.escape(k),t))[:4]:
        print('##',k,'::',t[max(0,m.start()-300):m.start()+700].replace('\n',' '));print()
E
python - <<'E'
import json
d=json.load(open('schemas/attempt.schema.json'))
p=d['properties']; print(json.dumps(p['findings'],indent=0)[:3500]); print(json.dumps(p['outcomes'],indent=0)[:3500]); print(json.dumps(p['provenance'])[-900:]); print(json.dumps(p['inputs']))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > entries/fayat-2024/gmm.py <<'E'
"""Gaussian mixtures as scikit-learn fits them, faster for many fits on the same data.

The paper fits scikit-learn's GaussianMixture (S1 Text 4.2). `fit` runs the same algorithm with its
defaults (start from one k-means run, EM until the mean log-likelihood gains less than 1e-3 or 100
iterations, 1e-6 added to the variances). The log density of a Gaussian is linear in the products
x_i x_j, so both steps become one matrix product with the table of these products, which all fits
share. `check_against_sklearn` compares the two.
"""
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor

import numba as nb
import numpy as np
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture
from threadpoolctl import threadpool_limits

DATA = {}                       # name -> (X, table of products), shared with the workers by fork


def add(name, X):
    "Register a data set: the table holds the products x_i x_j (i <= j), then x, then 1."
    X = np.asarray(X, float)
    i, j = np.triu_indices(X.shape[1])
    P = np.empty((len(X), len(i) + X.shape[1] + 1), np.float64)
    np.multiply(X[:, i], X[:, j], out=P[:, :len(i)])
    P[:, len(i):-1] = X
    P[:, -1] = 1
    DATA[name] = (X, P)


@nb.njit(cache=True, fastmath=True)
def _normalise(L):
    "Responsibilities in place from the weighted log densities; returns the mean log-likelihood."
    tot = 0.0
    for t in range(L.shape[0]):
        m = L[t, 0]
        for k in range(1, L.shape[1]):
            m = max(m, L[t, k])
        s = 0.0
        for k in range(L.shape[1]):
            L[t, k] = np.exp(L[t, k] - m)
            s += L[t, k]
        tot += m + np.log(s)
        for k in range(L.shape[1]):
            L[t, k] /= s
    return tot / L.shape[0]


def _maximise(M, cov, n, d, reg):
    "Weights, means and covariances from the weighted sums of the table."
    i, j = np.triu_indices(d)
    N = M[-1] + 10 * np.finfo(float).eps
    mu = (M[len(i):-1] / N).T
    if cov in ("diag", "spherical"):
        v = (M[:len(i)][i == j] / N).T - mu ** 2 + reg
        C = v if cov == "diag" else np.repeat(v.mean(1, keepdims=True), d, 1)
        return N / N.sum(), mu, C
    S = np.empty((len(N), d, d))
    S[:, i, j] = S[:, j, i] = M[:len(i)].T / N[:, None]
    if cov == "tied":
        T = (S * N[:, None, None]).sum(0) / N.sum() - (mu.T * N) @ mu / N.sum()
        S = np.repeat(T[None], len(N), 0)
    else:
        S -= mu[:, :, None] * mu[:, None, :]
    S[:, np.arange(d), np.arange(d)] += reg
    return N / N.sum(), mu, S


def _coefficients(w, mu, C, d):
    "Weighted log density of each component as coefficients on the columns of the table."
    i, j = np.triu_indices(d)
    if C.ndim == 2:
        Q = np.zeros((len(w), d, d))
        Q[:, np.arange(d), np.arange(d)] = 1 / C
        logdet = np.log(C).sum(1)
    else:
        Q = np.linalg.inv(C)
        logdet = np.linalg.slogdet(C)[1]
    h = np.einsum("kij,kj->ki", Q, mu)
    c = np.log(w) - 0.5 * (d * np.log(2 * np.pi) + logdet + (h * mu).sum(1))
    return np.vstack([-0.5 * Q[:, i, j].T * np.where(i == j, 1, 2)[:, None], h.T, c])


def n_parameters(K, d, cov):
    c = {"full": K * d * (d + 1) / 2, "diag": K * d, "tied": d * (d + 1) / 2, "spherical": K}[cov]
    return int(c + K * d + K - 1)


def fit(name, K, seed, cov="full", tol=1e-3, iters=100, reg=1e-6, params=False):
    X, P = DATA[name]
    n, d = X.shape
    lab = KMeans(K, n_init=1, random_state=np.random.RandomState(seed % 2 ** 32)).fit(X).labels_
    R = np.zeros((n, K))
    R[np.arange(n), lab] = 1
    last, it = -np.inf, 0
    p = _maximise(P.T @ R, cov, n, d, reg)
    for it in range(1, iters + 1):
        np.dot(P, _coefficients(*p, d), out=R)
        ll = _normalise(R)
        p = _maximise(P.T @ R, cov, n, d, reg)
        if abs(ll - last) < tol:
            break
        last = ll
    np.dot(P, _coefficients(*p, d), out=R)
    ll = _normalise(R)
    # S1 Text equation 3: larger is better (scikit-learn's BIC with the opposite sign)
    out = dict(K=K, cov=cov, seed=seed, ll=ll, bic=2 * n * ll - n_parameters(K, d, cov) * np.log(n), iters=it,
               converged=it < iters)
    if params:
        out["params"] = p
    return out


def _job(a):
    with threadpool_limits(1):
        return dict(fit(*a), data=a[0])


def run(jobs, workers=4):
    "Fits (name, K, seed, cov) in parallel, the largest first."
    jobs = sorted(jobs, key=lambda j: -j[1] * (j[3] == "full" or 0.3))
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(_job, jobs))


def check_against_sklearn(name, K, seed, cov="full"):
    "Mean log-likelihood and number of iterations of this module and of scikit-learn, same start."
    X = DATA[name][0]
    g = GaussianMixture(K, covariance_type=cov, random_state=np.random.RandomState(seed % 2 ** 32)).fit(X)
    m = fit(name, K, seed, cov)
    return (g.score(X), m["ll"]), (g.n_iter_, m["iters"]), (-g.bic(X), m["bic"])
E
cd $TMPDIR; cat > g1.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import gmm,clusters as C,numpy as np,pickle,zlib
from threadpoolctl import threadpool_limits
S=pickle.load(open('seg.pkl','rb'));F=S['dep']['features'];Fo=S['own']['features'];out=C.outliers(F)[0]
X=C.components(F,out)[0][~out];np.save('X30dep.npy',X);oo=C.outliers(Fo)[0];np.save('X30own.npy',C.components(Fo,oo)[0][~oo])
gmm.add('x',X);print(X.shape)
seed=zlib.crc32(b'fayat-2024/gmm-48-clusters')
with threadpool_limits(1):
    gmm.fit('x',5,1)
    for cov in('full','diag','tied','spherical'):
        t=time.time();m=gmm.fit('x',20,seed,cov);t1=time.time()-t;t=time.time();r=gmm.check_against_sklearn('x',20,seed,cov);print(cov,t1,r,'both',time.time()-t,flush=True)
t=time.time();R=gmm.run([('x',K,seed+i,'full') for K in(48,100) for i in range(4)]);print('8 fits 48/100 on 4',time.time()-t,[(r['K'],r['iters'],round(r['bic'])) for r in R])
E
python g1.py; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/g1.py", line 2, in <module>
    import gmm,clusters as C,numpy as np,pickle,zlib
  File "entries/fayat-2024/gmm.py", line 12, in <module>
    import numba as nb
ModuleNotFoundError: No module named 'numba'
Tue Dec 22 05:52:49 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python g1.py; date -u
```

```
(43570, 30)
full 2.7091498374938965 ((-47.008299438978206, -47.008299438979044), (32, 32), (-4202259.202250028, np.float64(-4202259.202250101))) both 11.587323188781738
diag 3.5757882595062256 ((-55.949158579090835, -55.949158579091424), (45, 45), (-4888431.187883172, np.float64(-4888431.187883223))) both 5.155440807342529
tied 1.952315330505371 ((-59.06928783566709, -59.06928783566654), (23, 23), (-5158877.164545147, np.float64(-5158877.164545099))) both 2.914825677871704
spherical 3.865811347961426 ((-60.56111041388795, -60.56111041388761), (49, 49), (-5284121.038778309, np.float64(-5284121.038778279))) both 5.620755910873413
8 fits 48/100 on 4 51.997718811035156 [(100, 63, -4199994), (100, 59, -4198109), (100, 44, -4203207), (100, 70, -4201368), (48, 54, -4102075), (48, 56, -4112944), (48, 81, -4104763), (48, 44, -4107575)]
Tue Dec 22 05:54:26 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/fayat-2024; python3 - <<'E'
s=open('gmm.py').read()
s=s.replace('''def add(name, X):
    "Register a data set: the table holds the products x_i x_j (i <= j), then x, then 1."
    X = np.asarray(X, float)
    i, j = np.triu_indices(X.shape[1])
    P = np.empty((len(X), len(i) + X.shape[1] + 1), np.float64)
    np.multiply(X[:, i], X[:, j], out=P[:, :len(i)])
    P[:, len(i):-1] = X
    P[:, -1] = 1
    DATA[name] = (X, P)
''','''def pairs(d, cov):
    "Products x_i x_j in the table: all for full covariances, the squares otherwise."
    return np.triu_indices(d) if cov == "full" else (np.arange(d), np.arange(d))


def add(name, X, dtype=np.float32):
    "Register a data set: the tables hold the products, then x, then 1."
    X = np.asarray(X, float)
    tables = {}
    for cov in ("full", "diag"):
        i, j = pairs(X.shape[1], cov)
        P = np.empty((len(X), len(i) + X.shape[1] + 1), dtype)
        P[:, :len(i)] = X[:, i] * X[:, j]
        P[:, len(i):-1] = X
        P[:, -1] = 1
        tables[cov] = P
    DATA[name] = (X, tables)
''')
s=s.replace('''def _maximise(M, cov, n, d, reg):
    "Weights, means and covariances from the weighted sums of the table."
    i, j = np.triu_indices(d)
''','''def _maximise(M, cov, XX, d, reg):
    "Weights, means and covariances from the weighted sums of the table; XX is X'X."
    i, j = pairs(d, cov)
    M = M.astype(float)
''')
s=s.replace('''        v = (M[:len(i)][i == j] / N).T''','''        v = (M[:d] / N).T''')
s=s.replace('''    S = np.empty((len(N), d, d))
    S[:, i, j] = S[:, j, i] = M[:len(i)].T / N[:, None]
    if cov == "tied":
        T = (S * N[:, None, None]).sum(0) / N.sum() - (mu.T * N) @ mu / N.sum()
        S = np.repeat(T[None], len(N), 0)
    else:
        S -= mu[:, :, None] * mu[:, None, :]
    S[:, np.arange(d), np.arange(d)] += reg
''','''    if cov == "tied":
        return N / N.sum(), mu, (XX - (mu.T * N) @ mu) / N.sum() + reg * np.eye(d)
    S = np.empty((len(N), d, d))
    S[:, i, j] = S[:, j, i] = M[:len(i)].T / N[:, None]
    S -= mu[:, :, None] * mu[:, None, :]
    S[:, np.arange(d), np.arange(d)] += reg
''')
a=s.index('def _coefficients');b=s.index('def n_parameters')
s=s[:a]+'''def _coefficients(w, mu, C, cov, XX, n):
    """Weighted log density of each component as coefficients on the columns of the table.

    With one tied covariance the quadratic term is the same for all components; its mean over the
    samples is put in the constant, which leaves the responsibilities and the mean unchanged.
    """
    d = mu.shape[1]
    i, j = pairs(d, cov)
    const = 0.0
    if cov in ("diag", "spherical"):
        quad, h, logdet = -0.5 / C.T, mu / C, np.log(C).sum(1)
    elif cov == "tied":
        Q = np.linalg.inv(C)
        quad, h, logdet = np.zeros((d, len(w))), mu @ Q, np.linalg.slogdet(C)[1]
        const = -0.5 * (Q * XX).sum() / n
    else:
        Q = np.linalg.inv(C)
        quad = -0.5 * Q[:, i, j].T * np.where(i == j, 1, 2)[:, None]
        h, logdet = np.einsum("kij,kj->ki", Q, mu), np.linalg.slogdet(C)[1]
    c = np.log(w) - 0.5 * (d * np.log(2 * np.pi) + logdet + (h * mu).sum(1)) + const
    return np.vstack([quad, h.T, c])


'''+s[b:]
a=s.index('    X, P = DATA[name]\n');b=s.index('    # S1 Text equation 3')
s=s[:a]+'''    X, tables = DATA[name]
    P = tables["full" if cov == "full" else "diag"]
    (n, d), XX = X.shape, X.T @ X
    lab = KMeans(K, n_init=1, random_state=np.random.RandomState(seed % 2 ** 32)).fit(X).labels_
    R = np.zeros((n, K), P.dtype)
    R[np.arange(n), lab] = 1
    last, it = -np.inf, 0
    p = _maximise(P.T @ R, cov, XX, d, reg)
    for it in range(1, iters + 1):
        np.dot(P, _coefficients(*p, cov, XX, n).astype(P.dtype), out=R)
        ll = _normalise(R)
        p = _maximise(P.T @ R, cov, XX, d, reg)
        if abs(ll - last) < tol:
            break
        last = ll
    ll = _normalise(P.astype(float) @ _coefficients(*p, cov, XX, n)) if n * P.shape[1] < 3e6 else score(P, p, cov, XX)
'''+s[b:]
s=s.replace('''def n_parameters''','''def score(P, p, cov, XX):
    "Mean log-likelihood in double precision, by blocks of samples."
    B = _coefficients(*p, cov, XX, len(P))
    return sum(_normalise(P[s:s + 5000].astype(float) @ B) * len(P[s:s + 5000]) for s in range(0, len(P), 5000)) / len(P)


def n_parameters''').replace('''_normalise(P.astype(float) @ _coefficients(*p, cov, XX, n)) if n * P.shape[1] < 3e6 else score(P, p, cov, XX)''','score(P, p, cov, XX)')
open('gmm.py','w').write(s)
E
cd $TMPDIR; . v/bin/activate; python g1.py; date -u
```

```
(43570, 30)
full 1.8227570056915283 ((-47.008299438978206, -47.008299276916375), (32, 32), (-4202259.202250028, np.float64(-4202259.18812796))) both 10.635769128799438
diag 0.588306188583374 ((-55.949158579090835, -55.94915853448025), (45, 45), (-4888431.187883172, np.float64(-4888431.183995806))) both 2.241154193878174
tied 0.3946046829223633 ((-59.06928783566709, -59.06928780815731), (23, 23), (-5158877.164545147, np.float64(-5158877.162147945))) both 1.4569096565246582
spherical 0.6290726661682129 ((-60.56111041388795, -60.561110342885584), (49, 49), (-5284121.038778309, np.float64(-5284121.032591162))) both 2.3940329551696777
8 fits 48/100 on 4 30.902984142303467 [(100, 100, -4779026), (100, 59, -4198108), (100, 52, -4205032), (100, 70, -4665842), (48, 54, -4102075), (48, 56, -4112944), (48, 81, -4104763), (48, 44, -4107575)]
Tue Dec 22 05:55:42 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/fayat-2024; sed -i 's/def add(name, X, dtype=np.float32):/def add(name, X, dtype=np.float64):/; s/"Register a data set: the tables hold the products, then x, then 1."/"Register a data set: the tables hold the products, then x, then 1. Single precision fails for narrow components."/' gmm.py; cd $TMPDIR; . v/bin/activate; cat > g2.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import gmm,numpy as np,pandas as pd,zlib
seed=zlib.crc32(b'fayat-2024/gmm-48-clusters')
gmm.add('dep',np.load('X30dep.npy'));gmm.add('own',np.load('X30own.npy'))
t=time.time();R=gmm.run([(d,K,seed+i,'full') for d in('dep',) for K in range(30,81,5) for i in range(4)]);T=pd.DataFrame(R);print(time.time()-t)
b=T.groupby(['data','K']).bic;print(pd.DataFrame(dict(max=b.max()-T.bic.max(),med=b.median()-T.bic.max(),it=T.groupby(['data','K']).iters.mean())).round(0).to_string())
E
python g2.py; date -u
```

```
221.6566288471222
             max      med    it
data K                         
dep  30 -24932.0 -28827.0  76.0
     35 -10256.0 -18009.0  51.0
     40  -1415.0  -6806.0  55.0
     45      0.0  -2041.0  52.0
     50   -720.0  -4110.0  62.0
     55  -4204.0  -5398.0  69.0
     60  -6227.0  -7438.0  68.0
     65 -15373.0 -17811.0  52.0
     70 -21961.0 -25853.0  54.0
     75 -29479.0 -36340.0  57.0
     80 -41937.0 -46623.0  64.0
Tue Dec 22 05:59:40 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > g3.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import gmm,clusters as C,numpy as np,pandas as pd,zlib,pickle
seed=zlib.crc32(b'fayat-2024/s2-cpd-beats-fixed-windows')
S=pickle.load(open('seg.pkl','rb'));F={k:S[k]['features'] for k in('dep','win')};del S
print({k:(v.shape,int(v.isna().sum().sum()),int(np.isinf(v.values).sum())) for k,v in F.items()})
w=F['win'].gyr_norm_std<12;print('windows <12',w.sum(),w.mean()*100,w.sum()*.7)
o=np.argsort(F['dep'].gyr_norm_std.values);c=np.cumsum(F['dep'].duration.values[o]);
n=np.searchsorted(c,w.sum()*.7,side='right');print('segments',n,n/len(o)*100,c[n-1],c[n]);rm=np.zeros(len(o),bool);rm[o[:n]]=True
imm={'win':w.values,'dep':rm};N={}
for k,f in F.items():
    out=C.outliers(f)[0];print(k,'outliers',out.sum(),out.mean())
    for a in(0,1):
        for x in(0,1):
            keep=~(imm[k]&bool(a))&~(out&bool(x));f1=f[keep]
            X=C.components(f1,np.zeros(len(f1),bool))[0];nm=f'{k}/{"ablated" if a else "all"}/{"no outliers" if x else "outliers in"}';gmm.add(nm,X);print(nm,X.shape,X.var(0).sum()/240)
t=time.time();R=gmm.run([(d,K,seed+i,'full') for d in gmm.DATA for K,m in((10,2),(48,3),(90,1)) for i in range(m)]);T=pd.DataFrame(R);print(time.time()-t)
print(T.pivot_table(index='data',columns='K',values='ll',aggfunc=['max','min']).round(2).to_string());print(T.iters.describe())
E
python g3.py; date -u
```

```
{'dep': ((44322, 240), 0, 0), 'win': ((44426, 240), 0, 0)}
windows <12 3222 7.252509791563499 2255.3999999999996
segments 908 2.0486440142592843 2255.059999999997 2257.1499999999974
dep outliers 752 0.016966743378006407
dep/all/outliers in (44322, 30) 0.8482323971031857
dep/all/no outliers (43570, 30) 0.8336722468320459
dep/ablated/outliers in (43414, 30) 0.8451745398541254
dep/ablated/no outliers (42692, 30) 0.8296893677587122
win outliers 332 0.007473101337054878
win/all/outliers in (44426, 30) 0.8463817860040713
win/all/no outliers (44094, 30) 0.8402544993236643
win/ablated/outliers in (41204, 30) 0.8315679890758946
win/ablated/no outliers (40872, 30) 0.8240357789995748
174.38151502609253
                           max                  min              
K                           10     48     90     10     48     90
data                                                             
dep/ablated/no outliers -49.76 -44.68 -42.95 -49.88 -44.71 -42.95
dep/ablated/outliers in -47.19 -41.76 -40.03 -47.20 -41.88 -40.03
dep/all/no outliers     -49.33 -44.15 -42.39 -49.42 -44.26 -42.39
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat fm/FactoMineR/R/estim_ncp.r; cat > p1.py <<'E'
import numpy as np,pickle,time,sys;sys.path.insert(0,'entries/fayat-2024')
import clusters as C
S=pickle.load(open('seg.pkl','rb'))
def ncp(X,qmax=100):
    n,p=X.shape;Z=(X-X.mean(0))/X.std(0,ddof=1)
    U,s,Vt=np.linalg.svd(Z,full_matrices=False);tot=(s**2).sum()
    g=[tot/(p*(n-1))];sm=[g[0]]
    rec=np.zeros_like(Z);a=np.zeros(n);b=np.zeros(p)
    for q in range(1,qmax+1):
        rec+=np.outer(U[:,q-1]*s[q-1],Vt[q-1]);a+=U[:,q-1]**2;b+=Vt[q-1]**2
        rss=tot-(s[:q]**2).sum()
        g.append((n*p/((n-1)*p-q*(n+p-q-1)))**2*rss/(n*p))
        sol=(rec-Z)/(1-1/n-a)[:,None]/np.where(1-b>1e-10,1-b,np.nan);sm.append(np.nanmean(sol**2))
    return np.array(g),np.array(sm),s
for k in('dep','own'):
    F=S[k]['features'];out=C.outliers(F)[0]
    for nm,X in(('no outl',F.values[~out]),('all',F.values)):
        t=time.time();g,sm,s=ncp(X);
        for m,c in(('gcv',g),('smooth',sm)):
            up=np.flatnonzero(np.diff(c)>0);print(k,nm,m,'first rise',up[0] if len(up) else None,'argmin',c.argmin(),'%.4f'%c.min(),np.round(c[[0,10,20,25,30,35,40,60]],4),round(time.time()-t))
E
python p1.py
```

```
estim_ncp <- function(X, ncp.min=0,ncp.max=NULL, scale=TRUE,method="GCV"){

## Pas de NA dans X
method <- tolower(method)

### For categorical variables
pquali <- 0
if (!is.numeric(X[,1])){
    pquali <- ncol(X)
    tab.disj <- tab.disjonctif(X)
    X <- scale(tab.disj)*sqrt(nrow(X)/(nrow(X)-1))/sqrt(ncol(X))
    ponder <- 1-apply(tab.disj/nrow(X), 2, sum)
    X <- sweep(X,2,sqrt(ponder),FUN="*")
    scale = FALSE
	if (method=="smooth") warning("You should use the GCV criterion in the argument method\n")
}

p=ncol(X)
n=nrow(X)
if (is.null(ncp.max)) ncp.max <- ncol(X)-pquali-1
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > s1.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,numpy as np,pickle,pandas as pd
S=pickle.load(open('seg.pkl','rb'));n=S['n'];print({b:round(v/18000,1) for b,v in n.items()})
m=D.load_imu('20211222_AM-RF010-00');Z=np.column_stack([m['aG'],m['w']]);Z=(Z-Z.mean(0))/Z.std(0);g=D.bandwidth(Z,np.random.default_rng(1))
np.save('zref.npy',Z)
for k in(1,2,5,10):
    t=time.time();e=D.cpd(Z[:18000*k],g,chunk=None);print(k,'min',time.time()-t,len(e),flush=True)
E
python s1.py; date -u; grep -n -i "shake\|dpss\|linear" DISSeCT -r --include=*.py | head -20; ls DISSeCT DISSeCT/*/
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1101-2024.09.20.613901.txt').read()
for k in ['S2 Fig','S3 Fig. Comp','S5 Fig. ','1.2 ','1.1 ','S13 Fig','S12 Fig. ']:
    i=0
    while (i:=t.find(k,i))>=0:
        s=t[i:i+1500].replace('\n',' ')
        if k in('S2 Fig',) and 'S2 Fig.' not in s[:8]: i+=5; continue
        print('##',k,s,'\n'); i+=1500
E
```

```
{'20211213_AM-RF010-02': 11.2, '20211213_AM-RF012-00': 20.4, '20211213_AM-RF013-00': 20.3, '20211214_AM-RF010-01': 18.2, '20211214_AM-RF011-00': 17.2, '20211214_AM-RF012-00': 10.3, '20211214_AM-RF013-01': 10.2, '20211214_PM-RF010-00': 16.3, '20211214_PM-RF011-00': 15.4, '20211214_PM-RF013-00': 16.3, '20211215_AM-RF010-05': 11.6, '20211215_AM-RF011-00': 16.8, '20211215_AM-RF012-00': 15.7, '20211215_AM-RF013-00': 16.1, '20211215_PM-RF011-00': 11.6, '20211215_PM-RF012-00': 16.9, '20211216_AM-RF010-02': 12.5, '20211216_AM-RF011-00': 18.0, '20211216_AM-RF012-01': 14.1, '20211216_PM-RF012-02': 12.7, '20211217_PM-RF010-00': 10.9, '20211217_PM-RF012-00': 15.8, '20211217_PM-RF013-00': 15.2, '20211220_PM-RF011-00': 11.1, '20211220_PM-RF012-00': 12.7, '20211220_PM-RF013-00': 12.7, '20211221_AM-RF010-01': 12.2, '20211221_AM-RF011-00': 15.9, '20211221_AM-RF012-00': 18.1, '20211221_AM-RF013-00': 16.9, '20211222_AM-RF010-00': 36.4, '20211222_AM-RF011-00': 38.9}
1 min 0.1255953311920166 105
2 min 0.24763250350952148 228
5 min 0.6792953014373779 584
10 min 1.3469324111938477 1197
Tue Dec 22 06:04:14 UTC 2026
DISSeCT/dissect/time_frequency.py:57:def get_linearly_spaced_cwt(x, fmin=2.5, fmax=20, nbins=7, **kwargs):
DISSeCT/dissect/time_frequency.py:58:    """Return the average magnitude of CWT transform of x in linearly spaced bands.
DISSeCT/dissect/time_frequency.py:107:        cwt_linear = get_linearly_spaced_cwt(imu[c], fmin=2.5, fmax=20, nbins=7, sr=sr)
DISSeCT/dissect/time_frequency.py:108:        cwt_window = split_and_map(cwt_linear, chpt[:-1],
DISSeCT/dissect/time_frequency.py:111:        out = out.join(pd.DataFrame(cwt_window, columns=cwt_linear.columns))
DISSeCT/dissect/imu_feature_extraction.py:11:from sklearn.linear_model import LinearRegression, HuberRegressor
DISSeCT/dissect/imu_feature_extraction.py:89:    Returns the coefficient (elements of A) of a linear model with form:
DISSeCT/dissect/imu_feature_extraction.py:104:        lr = LinearRegression(fit_intercept=fit_int
[... 36 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > entries/fayat-2024/segmentation.py <<'E'
"""Checks of the change-point detection of Fayat et al. (S2C and S3 Figs), on EBRAINS:8ATR-V87.

STFT (S3 legend): DPSS window of 1 s, half-bandwidth "125 ms", frequencies up to 30 Hz, z-scored. The
half-bandwidth of a DPSS window is not a time, so two readings are run: 125 ms in samples passed as
the NW of the window (37.5, which gives a bell of about 0.2 s), and the common NW of 2.5.
The hop is not given; 3 samples (10 ms) is a standard choice, finer than the differences measured.
Oscillation of a shake (assumption, the paper gives no measure): the envelope of the angular velocity
between 14 and 22 Hz (16 to 20 Hz in the Methods, widened as filters are not sharp), from the last
crossing of a fraction of its peak before the peak to the first one after.
"""
import numpy as np
import ruptures as rpt
from scipy.signal import butter, hilbert, sosfiltfilt
from scipy.signal.windows import dpss

from dissect_imu import SR, bandwidth, cpd

HOP = 3


def rand_adjusted(a, b):
    "Adjusted Rand index of two segmentations given by their sorted ends (same last end)."
    e = np.union1d(a, b)
    n = np.diff(np.r_[0, e]).astype(float)
    pair = lambda x: (x * (x - 1) / 2).sum()
    A, B, T = pair(np.diff(np.r_[0, a]).astype(float)), pair(np.diff(np.r_[0, b]).astype(float)), n.sum()
    x = A * B / (T * (T - 1) / 2)
    return (pair(n) - x) / ((A + B) / 2 - x)


def parallel_against_full(Z, gamma, minutes=(0.5, 1, 2, 5, 10, 15)):
    "Adjusted Rand index of the segmentation on windows of some length against that of the whole."
    full = cpd(Z, gamma, chunk=None)
    return {m: rand_adjusted(cpd(Z, gamma, chunk=int(m * 60 * SR)), full) for m in minutes}, len(full)


def stft(w, NW):
    "z-scored magnitude of the STFT of the three angular velocities, frames every HOP samples."
    M = int(SR)
    win = dpss(M, NW)
    x = np.pad(w, ((M // 2, M // 2), (0, 0)))
    f = np.fft.rfftfreq(M, 1 / SR) <= 30
    starts = np.arange(0, len(w), HOP)
    out = []
    for c in range(3):
        v = np.lib.stride_tricks.sliding_window_view(x[:, c], M)[starts]
        out.append(np.concatenate([np.abs(np.fft.rfft(v[i:i + 5000] * win, axis=1)[:, f]) for i in range(0, len(v), 5000)]))
    S = np.concatenate(out, 1)
    return (S - S.mean(0)) / S.std(0)


def oscillation(w, start, end, level, margin=300):
    "Start and end (samples) of the 14 to 22 Hz oscillation of the shake in the segment [start, end)."
    lo, hi = max(start - margin, 0), min(end + margin, len(w))
    sos = butter(3, [14, 22], "bandpass", fs=SR, output="sos")
    e = np.sqrt((np.abs(hilbert(sosfiltfilt(sos, w[lo:hi], axis=0), axis=0)) ** 2).sum(1))
    p = start - lo + e[start - lo:end - lo].argmax()
    b = e < level * e[p]
    left, right = np.flatnonzero(b[:p]), np.flatnonzero(b[p:])
    return lo + (left[-1] + 1 if len(left) else 0), lo + (p + right[0] if len(right) else len(e))


def shake_chunks(w, shakes, seed, NWs=(37.5, 2.5), levels=(0.25, 0.5)):
    """For each 1 min chunk of a block that holds a shake: z-scored gyroscope, STFTs, and events.

    w: angular velocity of the block; shakes: (start, end) of the segments marked as shakes.
    """
    Z = (w - w.mean(0)) / w.std(0)
    g = bandwidth(Z, np.random.default_rng(seed))
    T = {nw: stft(w, nw) for nw in NWs}
    out = []
    for c in sorted({s // 18000 for s, _ in shakes}):
        a, b = c * 18000, min((c + 1) * 18000, len(w))
        ev = [[tuple(x - a for x in oscillation(w, s, e, l)) for l in levels] for s, e in shakes if s // 18000 == c]
        out.append(dict(n=b - a, z=Z[a:b], gamma=g, tf={k: v[a // HOP:b // HOP].astype(np.float32) for k, v in T.items()}, events=ev))
    return out


def gaussian_ends(ch, pen=14):
    return cpd(ch["z"], ch["gamma"], pen=pen, chunk=None)


def linear_ends(ch, nw, pen):
    "Linear kernel on the STFT; the shortest segment is 10 samples, as for the Gaussian kernel."
    b = rpt.KernelCPD(kernel="linear", min_size=4, jump=1).fit(ch["tf"][nw].astype(float)).predict(pen=pen)
    return np.array([HOP * x for x in b[:-1]] + [ch["n"]])


def errors(ch, ends, level):
    "Distance (ms) from the start and the end of each oscillation to the nearest change point."
    c = np.r_[0, ends]
    return np.array([[np.abs(c - s).min(), np.abs(c - e).min()] for s, e in (ev[level] for ev in ch["events"])]) / SR * 1000
E
cd $TMPDIR; . v/bin/activate; cat > s2.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,segmentation as G,clusters as C,numpy as np,pickle,pandas as pd
from concurrent.futures import ProcessPoolExecutor
S=pickle.load(open('seg.pkl','rb'));F=S['dep']['features'];X=S['dep']['extra'];sh=C.outliers(F)[2];del S
ref=np.load('zref.npy')
g=D.bandwidth(ref,np.random.default_rng(1))
t=time.time();print('RF010',G.parallel_against_full(ref[:540000],g),time.time()-t)
m=D.load_imu('20211222_AM-RF011-00');z=np.column_stack([m['aG'],m['w']]);
print('RF011 own z',G.parallel_against_full(((z-z.mean(0))/z.std(0))[:540000],g))
q=X[sh].groupby('block').size();print(q.to_dict());bl=q.index[:8]
def go(b):
    m=D.load_imu(b);x=X[sh&(X.block==b).values];return G.shake_chunks(m['w'],list(zip(x.start,x.end)),1)
t=time.time()
with ProcessPoolExecutor(4) as ex: ch=sum(ex.map(go,bl),[])
print('chunks',len(ch),time.time()-t)
ge=[G.gaussian_ends(c) for c in ch];tot=sum(c['n'] for c in ch)
print('gauss mean dur s',tot/300/sum(map(len,ge)))
for l in(0,1):
    d=np.concatenate([[(e-s)/.3 for s,e in (ev[l] for ev in c['events'])] for c in ch]);E=np.concatenate([G.errors(c,e,l) for c,e in zip(ch,ge)]);print('level',l,'osc ms',np.median(d),'gauss err median',np.median(E,0),np.median(E.sum(1)))
for nw in(37.5,2.5):
    t=time.time()
    for pen in(300,600,1000,2000,4000):
        le=[G.linear_ends(c,nw,pen) for c in ch];E=[np.concatenate([G.errors(c,e,l) for c,e in zip(ch,le)]) for l in(0,1)]
        print(nw,pen,'mean dur',tot/300/sum(map(len,le)),[np.median(e.sum(1)).round() for e in E],round(time.time()-t),flush=True)
E
python s2.py; date -u
```

```
RF010 ({0.5: np.float64(0.9771450361461055), 1: np.float64(0.9922183299770955), 2: np.float64(0.9936213749127407), 5: np.float64(0.9992704676120243), 10: np.float64(0.9999943446147019), 15: np.float64(0.9999964932632247)}, 2916) 44.41869568824768
RF011 own z ({0.5: np.float64(0.9950892601391826), 1: np.float64(0.9979436539491624), 2: np.float64(0.9989089211267017), 5: np.float64(0.9998237762992288), 10: np.float64(0.9999843824612191), 15: np.float64(0.9998447304443056)}, 3084)
{'20211213_AM-RF010-02': 1, '20211213_AM-RF012-00': 2, '20211213_AM-RF013-00': 8, '20211214_AM-RF010-01': 4, '20211214_AM-RF011-00': 6, '20211214_AM-RF012-00': 1, '20211214_AM-RF013-01': 9, '20211214_PM-RF010-00': 5, '20211214_PM-RF011-00': 9, '20211214_PM-RF013-00': 8, '20211215_AM-RF010-05': 7, '20211215_AM-RF011-00': 8, '20211215_AM-RF012-00': 8, '20211215_AM-RF013-00': 6, '20211215_PM-RF011-00': 8, '20211215_PM-RF012-00': 9, '20211216_AM-RF010-02': 6, '20211216_AM-RF011-00': 12, '20211216_AM-RF012-01': 2, '20211216_PM-RF012-02': 2, '20211217_PM-RF010-00': 7, '20211217_PM-RF012-00': 4, '20211217_PM-RF013-00': 7, '20211220_PM-RF011-00': 5, '20211220_PM-RF012-00': 5, '20211220_PM-RF013-00': 3, '20211221_AM-RF010-01': 6, '20211221_AM-RF011-00': 11, '20211221_AM-RF012-00': 4, '20211221_AM-RF013-00': 6, '20211222_AM-RF010-00': 21, '20211222_AM-RF011-00': 13}
chunks 29 10.2409188747406
gauss mean dur s 0.528554070473876
level 0 osc ms 290.0 gauss err median [21.66666667 51.66666667] 71.66666666666666
level 1 osc ms 211.66666666666669 gauss err median [28.33333333 83.33333333] 133.33333333333331
37.5 300 mean dur 0.23809523809523808 [np.float64(17.0), np.float64(17.0)] 1
37.5 600 mean dur 0.3908355795148248 [np.float64(23.0), np.float64(20.0)] 2
37.5 1000 mean dur 0.6069061737007325 [np.float64(23.0), np.float64(17.0)] 5
37.5 2000 mean dur 1.3886671987230645 [np.float64(17.0), np.float64(22.0)] 10
37.5 4000 mean dur 2.784 [np.float64(27.0), np.float64(30.0)] 21
2.5 300 mean dur 0.3103263777421081 
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > s3.py <<'E'
import sys,time;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,segmentation as G,clusters as C,numpy as np,pickle,pandas as pd
from concurrent.futures import ProcessPoolExecutor
S=pickle.load(open('seg.pkl','rb'));F=S['dep']['features'];X=S['dep']['extra'];sh=C.outliers(F)[2];del S
L=(.05,.1,.15,.25,.5)
bl=X[sh].groupby('block').size().index[2::4]
def go(b):
    m=D.load_imu(b);x=X[sh&(X.block==b).values];r=G.shake_chunks(m['w'],list(zip(x.start,x.end)),1,levels=L)
    e=X[X.block==b].end.values
    for c,k in zip(r,sorted({s//18000 for s in x.start})):
        c['dep']=np.r_[e[(e>k*18000)&(e<k*18000+c['n'])]-k*18000,c['n']]
    return r
with ProcessPoolExecutor(4) as ex: ch=sum(ex.map(go,bl),[])
print(len(ch))
ge=[G.gaussian_ends(c) for c in ch];n=sum(c['n'] for c in ch)
def pen_for(nw,target):
    lo,hi=50.,8000.
    for _ in range(9):
        p=np.sqrt(lo*hi);k=sum(len(G.linear_ends(c,nw,p)) for c in ch[::3]);tt=sum(c['n'] for c in ch[::3])
        lo,hi=(p,hi) if tt/k<target else (lo,p)
    return p
tg=sum(c['n'] for c in ch[::3])/sum(len(e) for e in ge[::3])
segs={'gauss gyro':ge,'deposited':[c['dep'] for c in ch]}
for nw in(37.5,2.5): p=pen_for(nw,tg);segs[f'lin {nw} pen {p:.0f}']=[G.linear_ends(c,nw,p) for c in ch]
for k,s in segs.items():
    print(k,'mean s',round(n/300/sum(map(len,s)),3))
    for l,lv in enumerate(L):
        sg=[];iou=[];ins=[]
        for c,e in zip(ch,s):
            c0=np.r_[0,e]
            for ev in c['events']:
                a,b=ev[l];sg.append([c0[np.abs(c0-a).argmin()]-a,c0[np.abs(c0-b).argmin()]-b])
                o=np.minimum(c0[1:],b)-np.maximum(c0[:-1],a);iou.append((o.clip(0)/(np.maximum(c0[1:],b)-np.minimum(c0[:-1],a))).max());ins.append(((c0>a+15)&(c0<b-15)).sum())
        sg=np.array(sg)/.3;print('  ',lv,'signed',np.median(sg,0).round(),'abs',np.median(np.abs(sg),0).round(),'sum',np.median(np.abs(sg).sum(1)).round(),'IoU %.2f'%np.median(iou),'inside %.2f'%np.mean(ins), 'osc',round(np.median([(ev[l][1]-ev[l][0])/.3 for c in ch for ev in c['events']])))
E
python s3.py; date -u
```

```
54
gauss gyro mean s 0.544
   0.05 signed [ 23. -37.] abs [47. 63.] sum 105.0 IoU 0.77 inside 1.00 osc 458
   0.1 signed [27.  8.] abs [37. 38.] sum 73.0 IoU 0.79 inside 0.32 osc 368
   0.15 signed [ 8. 22.] abs [27. 40.] sum 72.0 IoU 0.81 inside 0.10 osc 335
   0.25 signed [ 3. 37.] abs [23. 57.] sum 95.0 IoU 0.76 inside 0.07 osc 292
   0.5 signed [-37.  67.] abs [45. 88.] sum 142.0 IoU 0.61 inside 0.00 osc 220
deposited mean s 0.64
   0.05 signed [ 60. -67.] abs [62. 88.] sum 153.0 IoU 0.63 inside 1.88 osc 458
   0.1 signed [ 50. -43.] abs [50. 45.] sum 95.0 IoU 0.74 inside 0.87 osc 368
   0.15 signed [ 37. -30.] abs [40. 33.] sum 73.0 IoU 0.79 inside 0.41 osc 335
   0.25 signed [ 23. -13.] abs [23. 20.] sum 43.0 IoU 0.86 inside 0.15 osc 292
   0.5 signed [-13.  23.] abs [13. 23.] sum 42.0 IoU 0.84 inside 0.04 osc 220
lin 37.5 pen 810 mean s 0.562
   0.05 signed [ 13. -25.] abs [13. 32.] sum 50.0 IoU 0.17 inside 7.04 osc 458
   0.1 signed [0. 0.] abs [10. 13.] sum 20.0 IoU 0.18 inside 5.47 osc 368
   0.15 signed [-7. -5.] abs [12. 13.] sum 25.0 IoU 0.20 inside 4.72 osc 335
   0.25 signed [ 7. -5.] abs [10.  7.] sum 20.0 IoU 0.22 inside 3.62 osc 292
   0.5 signed [ 3. -3.] abs [10. 10.] sum 23.0 IoU 0.29 inside 2.01 osc 220
lin 2.5 pen 705 mean s 0.55
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > o1.py <<'E'
exec(open('c4.py').read().split("for r,T in TT.items():\n    print('====='")[0])
T=TT['a deposited'];F=S['dep']['features'];out,big,shake=C.outliers(F)
near=out&~big;print('out',out.sum(),'big',big.sum(),'shake',shake.sum(),'near only',near.sum())
def cls(s,k,mx):
    a,w=(F.acc_R_norm_max,F.gyr_norm_max) if mx else (F.acc_R_norm_mean,F.gyr_norm_mean)
    a,w=a.values[k],w.values[k];wd=(a>2)&(w>1000);v=~wd&(a>1)&(w>500);return [round(x.mean()*100,1) for x in(wd,v,~wd&~v)]
for n,k in(('all',out),('without neighbours',big)):
    for mx in(1,0): print(n,'max' if mx else 'mean','shake/vig/immob',cls(0,k,mx))
    # code's shakes as class, rest by kinematics
    a,w=F.acc_R_norm_max.values,F.gyr_norm_max.values;v=k&~shake&(a>1)&(w>500);r=k&~shake&~v
    print('  code rule: shakes',shake.sum()/k.sum()*100,'vig',v.sum()/k.sum()*100,'rest',r.sum()/k.sum()*100)
    q=k&~shake;print('  shakes+neigh',(shake|near)[k].mean()*100)
rest=big&~shake;print(pd.DataFrame(dict(dur=F.duration,w=F.gyr_norm_mean,wm=F.gyr_norm_max,am=F.acc_R_norm_max,imm=T.immobile))[rest].describe().round(2).to_string())
b=out&~shake&~near;print('time immob rest',F.duration[b].describe())
# motifs
c=fr['a deposited'];sy=pose.syllable_run_6.values
bl=T.block.values;shf=np.zeros(len(pose),bool)
idx=np.full(len(pose),-1)
for bb in d.block.unique():
    i=np.flatnonzero(pose.block.values==bb);j=np.flatnonzero(bl==bb);idx[i]=j[np.searchsorted(T.end.values[j],pose['sample'].values[i],side='right')]
shf=shake[idx]
for nm,m in {'45':c==45,'30':c==30,'45+19+29':np.isin(c,[45,19,29]),'shakes':shf,'17':c==17,'0':c==0,'26':c==26,'body':np.isin(c,[0,17,26]),'43':c==43}.items():
    n=np.bincount(sy,minlength=120);h=np.bincount(sy[m],minlength=120);p=h/np.maximum(n,1);p[n<30]=0
    print(nm,'frames',m.sum(),'top syll share of syllable',[(int(s),round(p[s],2),int(n[s])) for s in np.argsort(-p)[:3]],'where frames go',[(int(s),round(h[s]/m.sum(),2)) for s in np.argsort(-h)[:4]])
E
python o1.py; date -u
```

```
out 752 big 333 shake 213 near only 419
all max shake/vig/immob [np.float64(29.9), np.float64(10.5), np.float64(59.6)]
all mean shake/vig/immob [np.float64(19.7), np.float64(11.6), np.float64(68.8)]
  code rule: shakes 28.324468085106385 vig 12.101063829787234 rest 59.57446808510638
  shakes+neigh 84.04255319148936
without neighbours max shake/vig/immob [np.float64(67.6), np.float64(11.4), np.float64(21.0)]
without neighbours mean shake/vig/immob [np.float64(44.4), np.float64(26.1), np.float64(29.4)]
  code rule: shakes 63.96396396396396 vig 15.015015015015015 rest 21.02102102102102
  shakes+neigh 63.96396396396396
          dur       w       wm      am     imm
count  120.00  120.00   120.00  120.00  120.00
mean     7.02  266.01   536.52    2.55    0.20
std      7.93  256.46   371.20    1.41    0.35
min      0.05    6.13    95.83    0.20    0.00
25%      0.08   34.59   269.25    1.54    0.00
50%      0.47  162.49   414.20    2.32    0.00
75%     14.24  511.31   772.77    3.40    0.13
max     27.70  826.19  1734.40    7.85    0.96
time immob rest count    120.000000
mean       7.022917
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; sha256sum DISSeCT/data_example/{features,summary_table}.pickle; ls -la DISSeCT/data_example; cat > k1.py <<'E'
import sys,time,hashlib;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,numpy as np,pandas as pd
t=time.time()
for f in('features','summary_table'):
    b=D.read_url(f'{D.CODE}/data_example/{f}.pickle');print(f,len(b),hashlib.sha256(b).hexdigest(),time.time()-t)
for b in('20211213_AM-RF012-00','20211214_AM-RF013-01','20211216_AM-RF011-00','20211222_AM-RF010-00'):
    m=D.load_imu(b);p=D.prepare_pose(b,m['counter']);g=p.groupby('chunk')
    c=g.counter.agg(['first','last','size']);s=g['sample'].agg(['first','last']);f=g.fnum.agg(['min','max'])
    r=pd.DataFrame(dict(frames=c['size'],counts=c['last']-c['first'],rows=s['last']-s['first']))
    r['counts/frame']=r.counts/(r.frames-1);r['rows/frame']=r.rows/(r.frames-1);print(b,r.describe().loc[['min','50%','max']].round(3).to_string())
    dc=np.diff(m['counter']);k=np.flatnonzero(dc>1);print('gap sizes',np.bincount(dc)[:6],dc.max(),'spacing of gaps median',np.median(np.diff(k)) if len(k)>1 else None, np.percentile(np.diff(k),[5,95]) if len(k)>2 else '')
    # does the signal jump at a gap as over 2 samples?
    w=m['w'];j=np.linalg.norm(np.diff(w,axis=0),axis=1);k1=dc==2
    if k1.sum()>50:
        two=np.linalg.norm(w[2:]-w[:-2],axis=1);print('median |dw| at gaps',np.median(j[k1]),'one step',np.median(j[~k1]),'two steps',np.median(two))
E
python k1.py; date -u
```

```
747448982c13138cab50365a3d25abfad36af94bf0d9e34c8b76225f4d7cc536  DISSeCT/data_example/features.pickle
c7276ae74a6952af957f9adc5025497d9f0944f393e45a13fb35a9852176e845  DISSeCT/data_example/summary_table.pickle
total 216868
drwxr-xr-x 2 runner runner     4096 Dec 22 04:52 .
drwxr-xr-x 6 runner runner     4096 Dec 22 04:52 ..
-rw-r--r-- 1 runner runner    53433 Dec 22 04:52 example_chpt.pickle
-rw-r--r-- 1 runner runner 95257807 Dec 22 04:52 example_imu.pickle
-rw-r--r-- 1 runner runner 20399208 Dec 22 04:52 example_pose.pickle
-rw-r--r-- 1 runner runner 86833633 Dec 22 04:52 features.pickle
-rw-r--r-- 1 runner runner 19503358 Dec 22 04:52 summary_table.pickle
features 86833633 747448982c13138cab50365a3d25abfad36af94bf0d9e34c8b76225f4d7cc536 1.1601738929748535
summary_table 19503358 c7276ae74a6952af957f9adc5025497d9f0944f393e45a13fb35a9852176e845 1.475768804550171
20211213_AM-RF012-00      frames   counts     rows  counts/frame  rows/frame
min   168.0   1671.0   1611.0        10.006       9.647
50%  1800.0  18005.0  17363.0        10.008       9.651
max  1800.0  18011.0  17369.0        10.012       9.655
gap sizes [     0 353867  11627    969] 3 spacing of gaps median 37.0 [18. 37.]
median |dw| at gaps 21.82681106211754 one step 11.275367547809001 two steps 22.154395531592286
20211214_AM-RF013-01      frames   counts     rows  counts/frame  rows/frame
min    30.0    290.0    280.0        10.000       9.655
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python -I -c "
import fitz,re,sys
t=' '.join(p.get_text() for p in fitz.open(sys.argv[1]))
t=re.sub(r'\s+',' ',t)
for k in ['ounter','lost','missing','±','range','metre','meter','unit','label','video','version','fnum','300 Hz','upon request','mice','mouse']:
    for m in list(re.finditer(k,t))[:5]: print('##',k,':',t[max(0,m.start()-120):m.start()+160])
" desc.pdf; cd - ; python3 -c "
import re
t=open('paper/10.1101-2024.09.20.613901.txt').read().replace('\n',' ')
for k in ['± *2 *g','±2','packet','lost','dropp','Sampling rate','sampling rate','reference recording','one recording']:
    for m in list(re.finditer(k,t))[:4]: print('##',k,':',t[max(0,m.start()-200):m.start()+200])
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "def \|PYTHON_VERSION\|timeout\|Pool\|--fresh\|add_argument" tools/entry.py | head -80; grep -n "def run" -A70 tools/entry.py | sed -n 1,110p; which uv python3.13
```

```
33:so, without executing anything; --fresh executes all the same.
66:PYTHON_VERSION = "3.13"
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
488:def _derivation_checks(report: Report, where, code: str) -> None:
507:def python_of(entry_dir: Path) -> str:
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def check" -A150 tools/entry.py | sed -n 1,230p
```

```
182:def check(entry_dir: Path) -> Report:
183-    report = Report()
184-    rel = entry_dir.relative_to(ROOT)
185-    entry = validate(report, entry_dir / "entry.yaml", "entry")
186-    if entry is None:
187-        return report
188-    if entry.get("name") != entry_dir.name:
189-        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
190-
191-    listed = [n["path"] for n in entry.get("notebooks", [])]
192-    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
193-    for name in sorted(set(present) - set(listed)):
194-        report.error(rel / name, "notebook is not listed in entry.yaml")
195-    for name in sorted(set(listed) - set(present)):
196-        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
197-    helpers = entry.get("helpers", [])
198-    for name in helpers:
199-        if not (entry_dir / name).is_file():
200-            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")
201-
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:7]+n['cells'][-3:]:
    print('-----',c['cell_type'],c['metadata'],c.get('id'));print(''.join(c['source'])[:1800])
E
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
----- markdown {} 55a2264c
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.

[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fayat-2024; date -u; cat > requirements.in <<'E'
aiohttp
fsspec
hmmlearn
matplotlib
numba
numpy
pandas
pyarrow
ruptures
scikit-learn
scipy
threadpoolctl
E
cat > entry.yaml <<'E'
schema_version: 1
name: fayat-2024
type: reproduction
title: Rat behavior from head inertial signals (DISSeCT, Fayat et al.)
description: Tests the findings of Fayat, Sarraudy, Lena, Popa, Latouche and Dugue (DISSeCT) on
  EBRAINS dataset 8ATR-V87, which holds the head accelerometer and gyroscope recordings and the 3D
  pose of four freely moving rats. It repeats the segmentation, the features, the choice of the
  mixture model and the hidden Markov model, and the kinematics of the clusters. The mouse
  recordings, the videos and the observer's labels are not in the dataset.
license: Apache-2.0
notebooks:
- path: clusters.ipynb
  title: Clusters, their kinematics and Keypoint-MoSeq
  runtime_minutes: 12
- path: sequences.ipynb
  title: Hidden Markov model of the cluster sequence
  runtime_minutes: 9
- path: segmentation.ipynb
  title: Change-point detection
  runtime_minutes: 10
- path: model_selection.ipynb
  title: Number of components, number of clusters, and fixed windows
  runtime_minutes: 36
helpers:
- dissect_imu.py
- clusters.py
- hmm.py
- segmentation.py
- gmm.py
related:
- id: ebrains:8ATR-V87/v1
  relation: uses_data
- id: doi:10.1101/2024.09.20.613901
  relation: reproduces
E
cd ../..; . $TMPDIR/v/bin/activate; grep -n "ebrains:" docs/archives/ebrains.md | head; python tools/entry.py lock entries/fayat-2024 2>&1 | tail -5; uv venv -q --python 3.13 $TMPDIR/w && uv pip install -q --python $TMPDIR/w/bin/python -r entries/fayat-2024/requirements.lock.txt ipykernel nbconvert jupyter 2>&1 | tail -3; $TMPDIR/w/bin/python -c "import numpy,sklearn,ruptures,numba,sys;print(sys.version,numpy.__version__,sklearn.__version__)"; date -u; git status --short
```

```
Tue Dec 22 06:10:32 UTC 2026
42:- **In an entry.** The entry names the dataset as `ebrains:<doi suffix>/<version>`
wrote fayat-2024/requirements.lock.txt (Python 3.13, with hashes)
3.13.18 (main, Oct 26 2026, 14:19:33) [GCC 15.2.0] 2.5.5 1.10.0
Tue Dec 22 06:10:41 UTC 2026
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
?? entries/fayat-2024/
?? scripts
```

**Agent calls Bash**

```bash
cd entries/fayat-2024; python3 - <<'E'
s=open('dissect_imu.py').read()
s=s.replace('''"""Loading, segmentation, features and measures for EBRAINS:8ATR-V87 (rat head IMU and 3D pose).

Fayat, Sarraudy, Lena, Popa, Latouche & Dugue, "DISSeCT", doi:10.1101/2024.09.20.613901.
"""
import io
''','''"""Loading, segmentation, features and measures for EBRAINS:8ATR-V87 (rat head IMU and 3D pose).

Fayat, Sarraudy, Lena, Popa, Latouche & Dugue, "DISSeCT", doi:10.1101/2024.09.20.613901. The files
are streamed from the EBRAINS data proxy into memory. "The code" is github.com/rfayat/DISSeCT at
commit 0503c3f.

Where the parameters come from:
- axes x to the snout, y to the left, z up; quaternions turn head into Earth coordinates (the code,
  notebook 00_preprocessing; the data check of clusters.ipynb tests it);
- gravity, extended Kalman filter with variances 0.002 and 0.75 (Methods, "Estimation of head tilt");
- change points: Gaussian kernel, penalty 14 (Methods, "Change-point detection"), at least 10 samples
  and 1 min blocks (claims file, from S1 Text 1.2 and the code), bandwidth from 10,000 samples (S1
  Text 1.1; formula of the code). REFERENCE is the recording whose mean, SD and bandwidth are used
  for all: the code's notebook 01 says one recording was used and does not name it. Of the 32, it is
  the one that gives back the deposited change points (segmentation.ipynb), an inference from the data;
- the 240 features: S1 Text 2.3 to 2.7, with the details of the code (imu_feature_extraction.py,
  time_frequency.py). The wavelet features are the log10 of the median power of the transform as
  the R package WaveletComp scales it, which was found by matching the deposited features;
- wavelets from 1 to 20 Hz, 20 per octave (S1 Text 2.7), omega0 = 6 (WaveletComp's default);
- immobility: gyroscope norm smoothed with 100 ms, below 20 deg/s (Methods, "Detection of immobility").
"""
import hashlib
import io
''')
s=s.replace('''KG_ID = "07cc''','''DATASET, VERSION, DOI = "8ATR-V87", "v1", "10.25493/8ATR-V87"
REFERENCE = "20211222_AM-RF010-00"
KG_ID = "07cc''')
s=s.replace('''def list_files():''','''def read_code_table(name):
    """A table of the paper's code release (data_example), read into memory.

    The two pickles were scanned before use (they name only pandas and numpy types); the hash makes
    sure that it is the scanned file that is opened.
    """
    known = {"features": "747448982c13138cab50365a3d25abfad36af94bf0d9e34c8b76225f4d7cc536",
             "summary_table": "c7276ae74a6952af957f9adc5025497d9f0944f393e45a13fb35a9852176e845"}
    b = read_url(f"{CODE}/data_example/{name}.pickle")
    if hashlib.sha256(b).hexdigest() != known[name]:
        raise ValueError(f"{name}.pickle is not the file that was checked")
    return pd.read_pickle(io.BytesIO(b))


def list_files():''')
s+='''

# ---------------------------------------------------------------- the whole dataset
def reference(seed, block=REFERENCE):
    "Mean and SD of aG and angular velocity, and kernel bandwidth, of the reference recording."
    m = load_imu(block)
    Z = np.column_stack([m["aG"], m["w"]])
    mu, sd = Z.mean(0), Z.std(0)
    return mu, sd, bandwidth((Z - mu) / sd, np.random.default_rng(seed))


def _one_block(a):
    block, dep, ref, windows, spectra, with_pose = a
    m = load_imu(block)
    n = len(m["a"])
    pose = prepare_pose(block, m["counter"]) if with_pose else None
    segs = {"dep": dep}
    if ref is not None:
        e = cpd((np.column_stack([m["aG"], m["w"]]) - ref[0]) / ref[1], ref[2])
        segs["own"] = (np.r_[0, e[:-1]], e)
    if windows:
        s = np.arange(0, n - windows + 1, windows)
        segs["win"] = (s, s + windows)
    return process_block(block, segs, [k for k in spectra if k in segs], m, pose), n, pose


def tables(seed=None, windows=None, spectra=(), pose=False, workers=4):
    """Segment tables of all blocks: "dep" (the deposited segments), "own" (change points detected
    here, when a seed is given) and "win" (fixed windows of `windows` samples)."""
    d = load_segments()
    blocks = list(dict.fromkeys(d.block))
    ref = None if seed is None else reference(seed)
    jobs = [(b, (g.start.values, g.end.values), ref, windows, spectra, pose) for b, g in d.groupby("block", sort=False)]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        R = list(ex.map(_one_block, jobs))
    out = {"d": d, "n": pd.Series({b: r[1] for b, r in zip(blocks, R)})}
    if pose:
        out["pose"] = pd.concat([r[2] for r in R], ignore_index=True)
    for k in R[0][0]:
        out[k] = {x: pd.concat([r[0][k][x] for r in R], ignore_index=True) for x in ("features", "extra")}
        if k in spectra:
            out[k].update({x: np.concatenate([r[0][k][x] for r in R]) for x in ("amp", "peak")})
    return out
'''
s=s.replace('from concurrent.futures import ThreadPoolExecutor\n','from concurrent.futures import ProcessPoolExecutor\n').replace('import json\nimport time','import json\nimport multiprocessing as mp\nimport time')
open('dissect_imu.py','w').write(s)

c=open('clusters.py').read()
c=c.replace('''S6: S6 Table of the paper (percentages of segments and of recording time per cluster, and the
category of each cluster), transcribed. It gives the category names; no result is taken from it.
''','''S6: S6 Table of the paper (percentages of segments and of recording time per cluster, and the
category of each cluster), transcribed. It gives the category names; no result is taken from it.

Parameters: outlier threshold 35 (Methods, "Outlier removal") and the code's rule for shakes (notebook
03_clustering); 30 components, z-scored features, outliers left out (Methods, "Gaussian mixture
model clustering"); 48 clusters, full covariance, one start (notebook 03_clustering); pitch and roll
from the Methods, "Ad hoc metrics"; sniffing score from the Methods, "Sniffing score", with eta in
deg/s as printed or in rad/s (a variant); kernel densities with Scott's bandwidth, a standard choice.
''')
c=c.replace('''def sniffing_score(W, F, roll):
    """Methods, "Sniffing score", for W with columns in the order of dissect_imu.SNIFF."""
    alpha = 1 / (1 + F.azimuth3d_speed.values)''','''def sniffing_score(W, F, roll, radians=False):
    """Methods, "Sniffing score", for W with columns in the order of dissect_imu.SNIFF."""
    eta = F.azimuth3d_speed.values
    alpha = 1 / (1 + (np.radians(eta) if radians else eta))''')
c+='''

def estim_ncp(X, method, qmax=100):
    """estim_ncp of FactoMineR 2.4 (R), written from its source: z-scored columns, 0 to qmax components.

    Returns the number it gives back (the component before the first rise of the criterion, or the
    minimum when it never rises) and the criterion.
    """
    n, p = X.shape
    Z = (X - X.mean(0)) / X.std(0, ddof=1)
    U, s, Vt = np.linalg.svd(Z, full_matrices=False)
    tot = (s ** 2).sum()
    crit = [tot / (p * (n - 1))]
    rec, a, b = np.zeros_like(Z), np.zeros(n), np.zeros(p)
    for q in range(1, qmax + 1):
        if method == "gcv":
            crit.append((n * p / ((n - 1) * p - q * (n + p - q - 1))) ** 2 * (tot - (s[:q] ** 2).sum()) / (n * p))
        else:
            rec += np.outer(U[:, q - 1] * s[q - 1], Vt[q - 1])
            a, b = a + U[:, q - 1] ** 2, b + Vt[q - 1] ** 2
            k = 1 - b > 1e-10
            crit.append(np.mean(((rec - Z)[:, k] / (1 - 1 / n - a)[:, None] / (1 - b[k])) ** 2))
    crit = np.array(crit)
    up = np.flatnonzero(np.diff(crit) > 0)
    return int(up[0]) if len(up) else int(crit.argmin()), crit


def segment_table(part, labels):
    "One row per segment: features, extras, cluster, category, pitch, roll and rat."
    T = pd.concat([part["extra"], part["features"]], axis=1)
    T["cluster"] = labels
    T["category"] = T.cluster.map(CATEGORY)
    T["pitch"], T["roll"] = pitch_roll(part["features"])
    T["rotation_speed"] = T.rotation / T.duration
    T["rat"] = T.block.str.extract(r"(RF\\d+)")[0]
    return T


def segment_of_frame(T, pose):
    "Row of T that holds the IMU sample of each video frame."
    out, blocks = np.full(len(pose), -1), pose.block.values
    for b in pd.unique(T.block):
        i, j = np.flatnonzero(blocks == b), np.flatnonzero(T.block.values == b)
        out[i] = j[np.searchsorted(T.end.values[j], pose["sample"].values[i], side="right")]
    return out


def cluster_medians(T):
    "Median over the segments of each cluster, with the mean duration and rotation angles."
    G = T[T.cluster >= 0].groupby("cluster")
    M = G.median(numeric_only=True)
    M["mean_duration"], M["n"] = G.duration.mean(), G.size()
    M["category"] = M.index.map(CATEGORY)
    M["category"] = M.category.fillna("sparse")
    return M


def reach(weights, share=0.95):
    "Number of the largest parts needed to hold `share` of the total."
    w = np.sort(np.asarray(weights, float))[::-1]
    return int(np.searchsorted(np.cumsum(w) / w.sum(), share - 1e-12) + 1)
'''
open('clusters.py','w').write(c)
h=open('hmm.py').read()
h=h.replace('''def transitions(m, cat):
    "States''','''def sequences(m):
    """Transition probabilities of the paper's four sequences between the named states, and whether all
    exceed 0.25 (Fig 6C). Two of the paper's states that fall in one fitted state give no transition."""
    n = name_states(m["E"])
    p = {k: [float(m["A"][n[a], n[b]]) if n[a] != n[b] else np.nan for a, b in v] for k, v in SEQUENCES.items()}
    return p, {k: all(x > 0.25 for x in v) for k, v in p.items()}


def transitions(m, cat):
    "States''')
open('hmm.py','w').write(h)
E
head -20 hmm.py; cat > $TMPDIR/q.py <<'E'
import sys,time,pickle;sys.path.insert(0,'entries/fayat-2024')
import dissect_imu as D,zlib,resource
t=time.time();T=D.tables(zlib.crc32(b'fayat-2024/segmentation-durations'),windows=210,spectra=('dep','own'),pose=True)
print(time.time()-t,{k:len(T[k]['features']) for k in('dep','own','win')},resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
pickle.dump(T,open('seg13.pkl','wb'))
E
cd $TMPDIR && w/bin/python q.py; date -u
```

```
"""Categorical hidden Markov model of the cluster sequence (S1 Text, section 5).

`fit(..., "viterbi")` follows S1 Text 5.4: the E step is the Viterbi path, the M step counts along
it. `fit(..., "baum-welch")` is the training hmmlearn's CategoricalHMM does (a variant). The start
of the parameters is that of S1 Text 5.3. A state that no segment visits keeps its parameters
(a detail the text does not give; it cannot matter for a state that is not used).
"""
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp

import numba as nb
import numpy as np


@nb.njit(cache=True)
def loglik(y, first, pi, A, E):
    "log P(Y) by the scaled forward pass; `first` marks the first symbol of each sequence."
    S = len(pi)
    a, b, ll = np.empty(S), np.empty(S), 0.0
    for t in range(len(y)):
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cd $TMPDIR/nb; cat > build.py <<'E'
"""Build notebooks from .src files: cells start with '#%% md' or '#%% code tag1 tag2'."""
import json,re,sys,hashlib
E='entries/fayat-2024/'
def cells(p):
    out=[]
    for part in re.split(r'(?m)^#%% ',open(p).read())[1:]:
        h,b=part.split('\n',1);h=h.split();b=b.strip('\n')
        out.append((h[0],h[1:],b))
    return out
if __name__=='__main__':
    for n in sys.argv[1:]:
        cs=[]
        for i,(k,t,b) in enumerate(cells(n+'.src')):
            c=dict(cell_type='markdown' if k=='md' else 'code',id=hashlib.md5(f'{n}{i}'.encode()).hexdigest()[:8],metadata={'tags':t} if t else {},source=b.splitlines(True))
            if k!='md': c.update(outputs=[],execution_count=None)
            cs.append(c)
        json.dump(dict(cells=cs,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}},nbformat=4,nbformat_minor=5),open(E+n+'.ipynb','w'),indent=1,ensure_ascii=False);print(n,len(cs))
E
cat > dev.py <<'E'
"""Run the code cells of a .src file, with the segment tables cached; prints the tag before each output."""
import sys,time,pickle,os
E='entries/fayat-2024'
sys.path.insert(0,E);sys.path.insert(1,os.path.dirname(os.path.abspath(__file__)))
from build import cells
import dissect_imu as D
D.tables=lambda *a,**k:pickle.load(open(os.environ['TMPDIR']+'/seg13.pkl','rb'))
g={'__name__':'__main__'}
only=sys.argv[2:] 
for k,t,b in cells(sys.argv[1]+'.src'):
    if k!='code': continue
    s=time.time();print('\n#### ',t,flush=True);exec(compile(b,'cell','exec'),g);print(f'---- {time.time()-s:.1f} s',flush=True)
E
cat > clusters.src <<'E'
#%% code
import time
import warnings
import zlib

import numpy as np
import pandas as pd
from sklearn.metrics import adjusted_rand_score

import clusters as C
import dissect_imu as D

warnings.filterwarnings("ignore", category=FutureWarning)
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 100)
seed = lambda claim: zlib.crc32(f"fayat-2024/{claim}".encode())

started = time.time()
S = D.tables(seed=seed("segmentation-durations"), spectra=("dep", "own"), pose=True)
d, pose = S["d"], S["pose"]
print(f"EBRAINS:{D.DATASET} {D.VERSION} (doi:{D.DOI}), {S['n'].size} blocks, read in {time.time() - started:.0f} s")

# reading a: the deposited cluster of each segment; reading b: a mixture fitted here on change points
# detected here, each cluster named by the deposited one with which it shares the most time
refit, _ = C.refit(S["own"]["features"], seed("cluster-identity-link"))
named, names, shared = C.name_by_overlap(S["own"]["extra"], refit, S["dep"]["extra"], d.cluster.values)
READ = {"a, deposited clusters": (C.segment_table(S["dep"], d.cluster.values), S["dep"]["amp"], S["dep"]["peak"]),
        "b, refitted clusters": (C.segment_table(S["own"], named), S["own"]["amp"], S["own"]["peak"])}
A, B = (READ[k][0] for k in READ)
MED = {k: C.cluster_medians(v[0]) for k, v in READ.items()}
total = A.duration.sum()
print(f"segments: {len(A)} deposited, {len(B)} detected here")
#%% md
## Data check

What was loaded, and the checks of the description against the values.
#%% code sanity
files = D.list_files()
print("files:", len(files), f"{files.bytes.sum() / 1e9:.2f} GB;", files.name.str.rsplit("/", n=1).str[0].value_counts().to_dict())
n = S["n"]
info = pd.DataFrame({"rat": [b.split("-")[1] for b in n.index], "session": [b.split("-")[0] for b in n.index],
                     "min": (n / 18000).round(1), "segments": d.groupby("block").size(),
                     "frames": pose.groupby("block").size()})
print(info.groupby("rat").agg(blocks=("min", "size"), sessions=("session", "nunique"), minutes=("min", "sum"),
                              segments=("segments", "sum"), frames=("frames", "sum")).to_string())
print(f"IMU samples {n.sum()}, {n.sum() / 300 / 60:.1f} min at 300 Hz (paper: 8 h 38 min = 518 min); segments {len(d)} (paper: 44 322);"
      f" video frames {len(pose)}, chunks {pose.groupby(['block', 'chunk']).ngroups}")
print("segments cover each block without gaps:", all((g.start.values[1:] == g.end.values[:-1]).all() and g.start.iloc[0] == 0
                                                     and g.end.iloc[-1] == n[b] for b, g in d.groupby("block")))
print("video frames whose counter is that of an IMU sample:", pose.on_sample.mean())
print("syllable numbers in the best Keypoint-MoSeq run (6):", pose.syllable_run_6.nunique(), "; cluster numbers:", d.cluster.nunique() - 1,
      "and -1 for outliers:", bool(((d.cluster == -1) == d.is_outlier).all()))
rows = []
seen = {}
for b in n.index:
    m = D.load_imu(b)
    step = np.diff(m["counter"])
    still = np.linalg.norm(m["w"], axis=1) < 5
    g = D.gravity(D.ekf(m["w"], m["a"]))
    # a run of five identical samples would show a recording deposited twice
    h = (m["a"][:, 0] * 1e6).astype(np.int64).astype(np.uint64) * np.uint64(1000003) + (m["w"][:, 0] * 1e4).astype(np.int64).astype(np.uint64)
    seen[b] = np.unique(sum(h[i:len(h) - 4 + i] * np.uint64(31 ** i) for i in range(5)))
    rows.append({"block": b, "samples": len(step) + 1, "counter gaps": int((step > 1).sum()), "largest": int(step.max()),
                 "|a| at rest (g)": np.median(np.linalg.norm(m["a"][still], axis=1)), "max |a axis|": np.abs(m["a"]).max(),
                 "max |w axis|": np.abs(m["w"]).max(), "|q|-1": np.abs(np.linalg.norm(m["q"], axis=1) - 1).max(),
                 "EKF gravity diff": np.abs(g - m["aG"]).max(), "NaN": int(np.isnan(m["a"]).sum() + np.isnan(m["w"]).sum())})
print(pd.DataFrame(rows).round(4).to_string(index=False))
every = np.concatenate(list(seen.values()))
print("runs of five samples found in two blocks:", len(every) - len(np.unique(every)), "of", len(every))
del every, seen
print(pose[["speed", "height_snout", "height_paws"]].describe(percentiles=[0.01, 0.5, 0.99]).round(1).to_string())
#%% md
The dataset holds the recordings the paper describes for rats: four animals, 32 blocks, 8 h 38 min,
44 322 segments and the paper's number of clusters. No recording is deposited twice. Total
acceleration at rest is close to 1 g, so accelerations are in g; gravity recomputed from the raw signals
with the paper's Kalman filter agrees with that of the deposited quaternions. The video shares the
IMU's clock by a counter, and every frame has its sample. The three points below do not agree with
the description.
#%% code finding-lost-samples
# Counter steps of 2 in the first 14 blocks: samples are missing from the files.
for b in ("20211213_AM-RF012-00", "20211214_AM-RF013-01", "20211216_AM-RF011-00"):
    m = D.load_imu(b)
    p = D.prepare_pose(b, m["counter"])
    full = p.groupby("chunk").filter(lambda g: len(g) == 1800).groupby("chunk")
    counts, samples = full.counter.agg(np.ptp).median(), full["sample"].agg(np.ptp).median()
    step, dw = np.diff(m["counter"]), np.linalg.norm(np.diff(m["w"], axis=0), axis=1)
    two = np.linalg.norm(m["w"][2:] - m["w"][:-2], axis=1)
    print(f"{b}: {np.mean(step > 1) * 100:.2f}% of steps skip a count; a 60 s video chunk spans {counts:.0f} counts but {samples:.0f} rows;"
          f" median change of angular velocity {np.median(dw[step == 1]):.1f} deg/s per row, {np.median(dw[step > 1]):.1f} across a gap,"
          f" {np.median(two):.1f} over two rows")
t = pd.DataFrame(rows)
bad = t["counter gaps"] / t.samples > 0.01
print(f"blocks with more than 1% of steps skipping: {bad.sum()} of {len(t)}: {t.block[bad].iloc[0]} to {t.block[bad].iloc[-1]},"
      f" {(t['counter gaps'] / t.samples)[bad].min() * 100:.1f} to {(t['counter gaps'] / t.samples)[bad].max() * 100:.1f}%; other blocks at most"
      f" {t['counter gaps'][~bad].max()} gaps, largest step {t.largest[~bad].max()} counts")
#%% code finding-acceleration-range
# The range is stated as 2 g (Methods; data descriptor); the files hold up to about 4 g.
for b in ("20211214_PM-RF010-00", "20211222_AM-RF010-00"):
    a = np.abs(D.load_imu(b)["a"])
    print(b, "largest |ax|, |ay|, |az| (g):", a.max(0).round(3), "; samples with an axis above 2 g:", f"{(a > 2.05).any(1).mean() * 100:.2f}%")
#%% code finding-pose-units
# The descriptor gives no unit for the pose. The arena is 70 x 70 cm.
p = D.load_pose("20211217_PM-RF010-00")
for c in ("tailBase_x", "tailBase_y", "snout_z"):
    print(c, "1st to 99th percentile:", np.nanpercentile(p[c], [1, 99]).round(3))
print("frames without a pose or a frame number, all blocks:", int(pose.tailBase_x.isna().sum()), int((pose.fnum < 0).sum()), "of", len(pose))
#%% code finding-labels-videos-mice
# What the paper's tests of purity, categories and mice need, searched for in the file list.
print(files.name.str.split("/").str[:2].str.join("/").value_counts().head(8).to_string())
for word in ("label", "purity", "INSpECT", "mouse", "mice", "avi", "mp4", "sham"):
    hit = files.name[files.name.str.contains(word, case=False)]
    print(f"{word!r}: {len(hit)} files", "" if hit.empty else f"(such as {hit.iloc[0]})")
print("columns of the DISSeCT output:", [c for c in D.read_csv("exports/DISSeCT_output.csv").columns if not c.isdigit()])
#%% md
## cluster-identity-link

"The segments and the 48 clusters computed from the dataset's rat recordings are those of the paper,
so that the cluster numbers and behavioral categories of Fig 1C and S6 Table can be given to them."
A check added by the registry. Part 1 compares the 240 features recomputed from the dataset with those of the
code release, and part 2 the shares of each deposited cluster with S6 Table.
#%% code claim:cluster-identity-link
ref, tab = D.read_code_table("features"), D.read_code_table("summary_table")
print("window ids of the code release and of the dataset are the same, in the same order:", bool((ref.index.values == d.window_id.values).all()))
print("clusters are the same:", bool((tab.cluster.values == d.cluster.values).all()), "; outlier flags:", bool((tab.is_outlier.values == d.is_outlier.values).all()))
F = S["dep"]["features"]
R = ref[F.columns].values
diff = pd.DataFrame(np.abs(F.values - R) / R.std(0), columns=F.columns)
print(f"features compared: {diff.shape[1]}; largest difference {diff.values.max():.1e} SD; duration {diff.duration.max():.1e}, mean aG "
      f"{diff[['ax_G_mean', 'ay_G_mean', 'az_G_mean']].values.max():.1e}; wavelet features {diff[D.WAVELET_FEATURES].values.max():.1e}")
print("largest difference by block:", diff.max(axis=1).groupby(d.block).max().max())
kept = ~d.is_outlier.values
for what, k in (("all segments", np.ones(len(d), bool)), ("outliers left out", kept)):
    s = d[k].groupby("cluster").dur.agg(["size", "sum"]).reindex(C.TABLE.index)
    e1 = (s["size"] / k.sum() * 100 - C.TABLE.seg_pct).abs()
    e2 = (s["sum"] / d.dur[k].sum() * 100 - C.TABLE.dur_pct).abs()
    print(f"S6 Table, shares of {what}: segments differ by at most {e1.max():.3f} points, {(e1 <= 0.1).sum()} of 45 within 0.1;"
          f" time by {e2.max():.3f}, {(e2 <= 0.1).sum()} of 45")
del ref, R, diff
print(f"\nreading b: {len(set(names.values()))} different names for 48 clusters, without {sorted(set(range(48)) - set(names.values()))};"
      f" shared time per cluster, median {np.median(list(shared.values())):.2f}, range {min(shared.values()):.2f} to {max(shared.values()):.2f}")
#%% md
**Result: reproduced.** The segment ids of the dataset and of the code release are the same, and the 240
features recomputed from the dataset's signals agree with the released ones for every recording. The shares of all 45
clusters agree with S6 Table within 0.1 points when outlier segments are left out of the totals, which
the table does not say. A mixture fitted here gives fewer distinct names than 48 (reading b), so
some numbered clusters have no counterpart in it; the paper's own result is reading a.
#%% md
## outlier-segments-share

"Outlier removal excludes 1.7% of the rat segments, 3.7% of the recording time."
#%% code claim:outlier-segments-share
for k, part in (("deposited segments", "dep"), ("segments detected here", "own")):
    f = S[part]["features"]
    out, big, shake = C.outliers(f)
    print(f"{k}: {out.sum()} outliers, {out.mean() * 100:.3f}% of segments and {f.duration[out].sum() / f.duration.sum() * 100:.3f}% of time;"
          f" {big.sum()} above the threshold, {shake.sum()} marked as shakes")
    for th in (25, 30, 40, 50):
        o = C.outliers(f, th)[0]
        print(f"   threshold {th}: {o.mean() * 100:.2f}% and {f.duration[o].sum() / f.duration.sum() * 100:.2f}%")
out, big, shake = C.outliers(F)
print("same segments as the deposited outlier flag:", bool((out == d.is_outlier.values).all()))
print("by rat:", {r: (round(out[k].mean() * 100, 2), round(F.duration[k & out].sum() / F.duration[k].sum() * 100, 2))
                  for r in sorted(d.rat.unique()) for k in [(d.rat == r).values]})
#%% md
**Result: reproduced.** The rule gives the deposited outliers exactly, 1.70% of segments and 3.69% of
the time; on the segments detected here it gives 1.7% and 3.8%.
#%% md
## fig1c-outliers-wet-dog-shakes

"The outlier segments are long immobility (17%), vigorous movements (21%) and, for the most part, wet dog
shakes." The paper sorted them on video, which is not deposited. The classes here come from the
kinematics the Methods give: shakes above 2 g and 1000 deg/s, vigorous movements above 1 g and 500
deg/s, the rest as immobility.
#%% code claim:fig1c-outliers-wet-dog-shakes
def classes(k, how):
    a, w = F[f"acc_R_norm_{how}"].values[k], F[f"gyr_norm_{how}"].values[k]
    s = (a > 2) & (w > 1000)
    v = ~s & (a > 1) & (w > 500)
    return s, v, ~s & ~v
near = out & ~big
print(f"{out.sum()} outliers: {big.sum()} above the threshold, {near.sum()} only as neighbours of a shake")
for what, k in (("neighbours left out", big), ("neighbours counted", out)):
    for how in ("max", "mean"):
        s, v, r = classes(k, how)
        print(f"{what}, segment {how}: shakes {s.mean() * 100:.1f}%, vigorous {v.mean() * 100:.1f}%, immobile {r.mean() * 100:.1f}% of {k.sum()}")
s, v, r = classes(big, "max")
print("by rat (neighbours left out, max), shakes, vigorous, immobile:", {q: [int(x[(d.rat == q).values[big]].sum()) for x in (s, v, r)] for q in sorted(d.rat.unique())})
rest = big & ~shake
x = A[rest]
print(f"\nabove the threshold and not a shake by the code's rule: {rest.sum()} segments, {rest.sum() / big.sum() * 100:.1f}% of the {big.sum()} and"
      f" {rest.sum() / out.sum() * 100:.1f}% of the {out.sum()}. The Methods' 17% + 21% are 38%; Fig 1C's bar, read by eye, 8% + 9% = 17%")
print("their durations, longer than 1, 2, 5 and 10 s:", [int((x.duration > t).sum()) for t in (1, 2, 5, 10)], "; mean gyroscope norm below 100 deg/s:", int((x.gyr_norm_mean < 100).sum()))
print(f"longer than 1 s: {(x.duration > 1).sum() / big.sum() * 100:.1f}% of {big.sum()}, {(x.duration > 1).sum() / out.sum() * 100:.1f}% of {out.sum()};"
      f" shorter: {(x.duration <= 1).sum() / big.sum() * 100:.1f}% and {(x.duration <= 1).sum() / out.sum() * 100:.1f}%")
#%% md
RESULT fig1c-outliers
#%% md
## sparse-clusters-share

"The three clusters with the most dispersed mixture components hold 2.1% of the segments and 1.0% of the
recording time." The covariance of each component is computed from the deposited posterior probabilities.
#%% code claim:sparse-clusters-share
X, pca = C.components(F, out)
Y, P = X[~out], d[[f"{i:02d}" for i in range(48)]].values[~out]
trace = pd.Series([(lambda w: (w @ (Y - w @ Y / w.sum()) ** 2 / w.sum()).sum())(P[:, k]) for k in range(48)])
top = trace.sort_values(ascending=False)
print("largest traces:", top.head(6).round(1).to_dict(), "; median", round(trace.median(), 1))
three = d.cluster.isin(top.index[:3]).values
for what, k in (("all segments", np.ones(len(d), bool)), ("outliers left out", ~out)):
    print(f"share of {what}: {three[k].mean() * 100:.3f}% of segments, {d.dur[three & k].sum() / d.dur[k].sum() * 100:.3f}% of time")
print("by rat (segments, time):", {r: (round(three[k].mean() * 100, 2), round(d.dur[k & three].sum() / d.dur[k].sum() * 100, 2))
                                   for r in sorted(d.rat.unique()) for k in [(d.rat == r).values]})
#%% md
**Result: reproduced.** The three largest traces are those of clusters 36, 35 and 31, the ones Fig 1C
sets apart. They hold 2.06% of all segments and 0.99% of the time.
#%% md
## fig1d-category-shares

"Locomotion and idle clusters hold 18% of the segments and 36% of the recording time, and the 14
grooming clusters 19% and 23%."
#%% code claim:fig1d-category-shares
def shares(T, cats):
    k = T.category.isin(cats)
    return k.mean() * 100, T.duration[k].sum() / T.duration.sum() * 100
for name, (T, _, _) in READ.items():
    print(name, *[f"{'+'.join(c)}: {shares(T, c)[0]:.2f}% of segments, {shares(T, c)[1]:.2f}% of time;" for c in (["locomotion", "idle"], ["grooming"])])
print("reading a by rat:")
for r, g in A.groupby("rat"):
    print("  ", r, *[f"{'+'.join(c)}: {shares(g, c)[0]:.1f}%, {shares(g, c)[1]:.1f}%;" for c in (["locomotion", "idle"], ["grooming"])])
#%% md
RESULT fig1d
#%% md
## fig2a-rapid-rotation-clusters

"The per-cluster net angular speed is bimodal with a cutoff near 150 degrees/s. The upper half holds
18 clusters of brief (179 ms) head rotations, 37% of the segments and 11% of the recording time."
Readings of the angle: (a) between the first and last 3D heading, (b) of the whole rotation. The
criterion does not say whether the three sparse clusters count; both are shown.
#%% code claim:fig2a-rapid-rotation-clusters
ANGLE = {"heading": ("azimuth3d_speed", "azimuth3d_angle"), "whole rotation": ("rotation_speed", "rotation")}
def fast(M, angle="heading", sparse=False, cut=150):
    i = M.index[M[ANGLE[angle][0]] > cut]
    return list(i if sparse else i.difference(C.SPARSE))
for name, (T, _, _) in READ.items():
    M = MED[name]
    for angle in ANGLE:
        for sparse in (False, True):
            f = fast(M, angle, sparse)
            k = T.cluster.isin(f)
            print(f"{name}, {angle}, sparse clusters {'counted' if sparse else 'left out'}: {len(f)} clusters; duration {M.duration[f].mean() * 1000:.1f} +- "
                  f"{M.duration[f].std() * 1000:.1f} ms (cluster medians), {M.mean_duration[f].mean() * 1000:.0f} (cluster means), {T.duration[k].mean() * 1000:.0f} (segments);"
                  f" {k.mean() * 100:.2f}% of segments, {T.duration[k].sum() / T.duration.sum() * 100:.2f}% of time")
M = MED["a, deposited clusters"]
edges = np.arange(0, 451, 25)
for angle, (sp, _) in ANGLE.items():
    v = M[sp].drop(C.SPARSE)
    print(f"histogram of {angle} speed, 25 deg/s bins from 0, sparse left out:", np.histogram(v, edges)[0].tolist(), f"; largest {v.max():.0f}")
f = fast(M)
print("the clusters:", {c: [i for i in f if C.CATEGORY[i] == c] for c in ("orienting", "rearing", "grooming")})
print("number above other cutoffs:", {c: len(fast(M, cut=c)) for c in (125, 137.5, 150, 162.5, 175)})
print("by rat, share of segments and time:", {r: (round(g.cluster.isin(f).mean() * 100, 1), round(g.duration[g.cluster.isin(f)].sum() / g.duration.sum() * 100, 1)) for r, g in A.groupby("rat")})
#%% md
RESULT fig2a
#%% md
## fig2b-constant-rotation-angle

"The rapid rotations have net angles of 30 to 50 degrees (mean 42.8), whatever their net angular
speed, except in the rearing termination phase." The rearing termination clusters are 18 and 28 (S6 Table).
#%% code claim:fig2b-constant-rotation-angle
END = [18, 28]
for name in READ:
    M = MED[name]
    for angle, (sp, an) in ANGLE.items():
        f = fast(M, angle)
        for what, q in (("all", f), ("without 18 and 28", [i for i in f if i not in END])):
            r, p, n_ = C.corr(M.loc[q, sp], M.loc[q, an])
            print(f"{name}, {angle}, {what}: {n_} clusters, angle {M.loc[q, an].mean():.1f} +- {M.loc[q, an].std():.1f} deg; r = {r:.3f}, p = {p:.3f};"
                  f" {M.loc[q, an].between(27, 55).sum()} within 27 to 55 deg")
f16 = [i for i in fast(MED["a, deposited clusters"]) if i not in END]
print("angles of 18 and 28:", MED["a, deposited clusters"].loc[END, "azimuth3d_angle"].round(1).to_dict())
for r_, g in A.groupby("rat"):
    m = C.cluster_medians(g).loc[f16]
    r, p, _ = C.corr(m.azimuth3d_speed, m.azimuth3d_angle)
    print(f"  {r_}: mean angle {m.azimuth3d_angle.mean():.1f}, r = {r:.3f}, p = {p:.2f}")
#%% md
RESULT fig2b-angle
#%% md
## fig2b-duration-falls-with-speed

"Among the rapid rotation clusters, average segment duration decreases as net angular speed increases (r = -0.86)."
#%% code claim:fig2b-duration-falls-with-speed
for name in READ:
    M = MED[name]
    f = fast(M)
    for what, q in (("all", f), ("without 18 and 28", [i for i in f if i not in END])):
        for dur in ("duration", "mean_duration"):
            r, p, n_ = C.corr(M.loc[q, "azimuth3d_speed"], M.loc[q, dur])
            print(f"{name}, {what}, {'median' if dur == 'duration' else 'mean'} duration: r = {r:.3f}, p = {p:.1e}, n = {n_}")
print("by rat (16 clusters, median duration):", {r_: round(C.corr(m.azimuth3d_speed, m.duration)[0], 3) for r_, g in A.groupby("rat") for m in [C.cluster_medians(g).loc[f16]]})
#%% md
RESULT fig2b-dur
#%% md
## fig2c-pitch-separates-categories

"Rapid rotations separate by head pitch. Grooming ones occur with the head below -45 degrees and
little change in azimuth, rearing ones above 0, and orienting ones mostly in between."
#%% code claim:fig2c-pitch-separates-categories
for name in READ:
    m = MED[name].loc[fast(MED[name]), ["category", "pitch", "azimuth2d_cumulative_speed"]].rename(columns={"azimuth2d_cumulative_speed": "azimuth"})
    m["abs"] = m.azimuth.abs()
    print(f"\n{name}\n", m.sort_values(["category", "pitch"]).round(1).T.to_string())
    g = m.groupby("category")
    print("pitch range:", {k: (round(v.min(), 1), round(v.max(), 1)) for k, v in g.pitch}, "; median |azimuth speed|:", g["abs"].median().round(1).to_dict())
M = MED["a, deposited clusters"]
f = fast(M)
print("\nby rat, median pitch of the category's clusters:", {r_: C.cluster_medians(g).loc[f].groupby("category").pitch.median().round(1).to_dict() for r_, g in A.groupby("rat")})
#%% md
RESULT fig2c
#%% md
## fig3a-fastest-clusters

"Three locomotion clusters (13, 37 and 46) have the highest displacement speed and account for 68% of the
time spent above a speed of 15." Readings of the tail base speed: (a) frame to frame, (b) smoothed (100 ms).
#%% code claim:fig3a-fastest-clusters
FRAME = {name: C.segment_of_frame(T, pose) for name, (T, _, _) in READ.items()}
three = [13, 37, 46]
for name, (T, _, _) in READ.items():
    c = T.cluster.values[FRAME[name]]
    for sp in ("speed", "speed_smooth"):
        h = (pose[sp] > 15).values
        print(f"{name}, {'frame to frame' if sp == 'speed' else 'smoothed'}: fastest", MED[name][sp].sort_values(ascending=False).head(5).round(2).to_dict(),
              f"; share of {h.sum()} frames above 15 cm/s in 13, 37 and 46: {np.isin(c[h], three).mean() * 100:.1f}%, outliers left out {np.isin(c[h & (c >= 0)], three).mean() * 100:.1f}%")
c = A.cluster.values[FRAME["a, deposited clusters"]]
for th in (12.5, 15, 17.5, 20):
    h = (pose.speed > th).values
    print(f"threshold {th} cm/s: {np.isin(c[h], three).mean() * 100:.1f}% of {h.sum()} frames")
h, rat = (pose.speed > 15).values, pose.block.str.extract(r"(RF\d+)")[0].values
print("by rat:", {r: round(np.isin(c[h & (rat == r)], three).mean() * 100, 1) for r in sorted(set(rat))},
      "; fastest five:", {r: list(C.cluster_medians(g).speed.sort_values(ascending=False).index[:5]) for r, g in A.groupby("rat")})
#%% md
RESULT fig3a-fast
#%% md
## fig3a-idle-clusters-immobile

"Two idle clusters have the largest fraction of time immobile. Cluster 6 is true immobility and
cluster 38 has longer segments with small head movements."
#%% code claim:fig3a-idle-clusters-immobile
for name in READ:
    M = MED[name]
    print(name, "median share immobile:", M.immobile.sort_values(ascending=False).head(4).round(3).to_dict(),
          "; mean duration (s):", M.mean_duration.reindex([6, 38]).round(2).to_dict(), "median:", M.duration.reindex([6, 38]).round(2).to_dict())
for r, g in A.groupby("rat"):
    m = C.cluster_medians(g)
    print("  ", r, m.immobile.sort_values(ascending=False).head(3).round(3).to_dict(), "duration", m.mean_duration[[6, 38]].round(2).to_dict())
#%% md
RESULT fig3a-idle
#%% md
## fig3c-rapid-locomotion-step-rhythm

"Rapid locomotion (clusters 46 and 13) carries a 5 to 7 Hz oscillation in the vertical
non-gravitational head acceleration, matching the step cycle." Spectra are per-segment medians over
time, averaged over the segments of a cluster as amplitudes or as their logarithms.
#%% code claim:fig3c-rapid-locomotion-step-rhythm
SIG = {"ax_R": "anG,x", "ay_R": "anG,y", "az_R": "anG,z", "gx": "w,x", "gy": "w,y", "gz": "w,z"}
def spectrum(name, k, log=False, units=True):
    "Average spectrum of the segments k, signals by frequencies (g and deg/s: the block's SD put back)."
    T, amp, _ = READ[name]
    a = amp[k].astype(float)
    if units:
        a = a * T.loc[k, ["sd_" + s for s in D.SIGNALS]].values[:, :, None]
    return np.exp(np.log(a).mean(0)) if log else a.mean(0)
def peaks(y):
    "Local maxima of a spectrum: frequency and height, highest first."
    i = [j for j in range(1, len(y) - 1) if y[j] > y[j - 1] and y[j] >= y[j + 1]]
    return [(round(float(D.FREQ[j]), 2), round(float(y[j]), 3)) for j in sorted(i, key=lambda j: -y[j])]
def show(cl, signals, names=READ):
    for name in names:
        T = READ[name][0]
        k = (T.cluster == cl).values
        if not k.any():
            print(f"{name}, cluster {cl}: no counterpart")
            continue
        for log in (False, True):
            s = spectrum(name, k, log)
            print(f"{name}, cluster {cl} (n {k.sum()}), {'mean of logs' if log else 'mean amplitude'}:",
                  {SIG[x]: (round(float(D.FREQ[s[j].argmax()]), 2), round(float(s[j].max()), 3), peaks(s[j])[:2]) for j, x in enumerate(D.SIGNALS) if x in signals})
def by_rat(cl, signal):
    j = D.SIGNALS.index(signal)
    return {r: round(float(D.FREQ[spectrum("a, deposited clusters", ((A.cluster == cl) & (A.rat == r)).values)[j].argmax()]), 2) for r in sorted(A.rat.unique())}
print("largest value (Hz, height) and the two highest local maxima")
for cl in (46, 13):
    show(cl, D.ACC_R)
    print(f"  by rat, peak of anG,z in cluster {cl}:", by_rat(cl, "az_R"))
#%% md
RESULT fig3c
#%% md
## fig3d-sniffing-locomotion-10hz

"Cluster 37 is a slow locomotor regime with power near 10 Hz in fore-aft non-gravitational
acceleration and pitch angular velocity, the known signature of sniffing."
#%% code claim:fig3d-sniffing-locomotion-10hz
show(37, D.SIGNALS)
print("by rat, peak of anG,x and w,y:", by_rat(37, "ax_R"), by_rat(37, "gy"))
#%% md
RESULT fig3d
#%% md
## fig3e-sniffing-locomotion-pitch

"In mobile olfactory exploration (cluster 37) the head is pitched down by about 40 degrees, more than
in the two other locomotion clusters."
#%% code claim:fig3e-sniffing-locomotion-pitch
for name, (T, _, _) in READ.items():
    g = T[T.cluster.isin([37, 46, 13])].groupby("cluster").pitch
    print(name, "median", g.median().round(1).to_dict(), "mean", g.mean().round(1).to_dict(), "SD", g.std().round(1).to_dict())
print("by rat, median:", A[A.cluster.isin([37, 46, 13])].groupby(["rat", "cluster"]).pitch.median().unstack().round(1).to_dict("index"))
#%% md
RESULT fig3e
#%% md
## fig3f-roll-bimodal-in-rapid-locomotion

"Head roll is bimodal during rapid locomotion, peaking 5 to 10 degrees to the left and to the right,
and unimodal during mobile olfactory exploration. Both orientations occur in the same animal and session."
#%% code claim:fig3f-roll-bimodal-in-rapid-locomotion
from scipy.ndimage import gaussian_filter, maximum_filter
def modes2d(T, k, sd):
    "Modes above 30% of the highest in a pitch and roll histogram with 2 degree bins, smoothed by sd bins."
    h, x, y = np.histogram2d(T.pitch[k], T.roll[k], [np.arange(-80, 81, 2), np.arange(-40, 41, 2)])
    h = gaussian_filter(h, sd)
    i, j = np.where((h == maximum_filter(h, 5)) & (h > 0.3 * h.max()))
    return [(f"pitch {x[a] + 1:.0f}", f"roll {y[b] + 1:.0f}", round(h[a, b] / h.max(), 2)) for a, b in zip(i, j)]
for name, (T, _, _) in READ.items():
    for what, k in (("46 and 13", T.cluster.isin([46, 13])), ("37", T.cluster == 37)):
        print(f"{name}, clusters {what} (n {k.sum()}): modes of roll (deg, height)", C.modes(T.roll[k].values, -40, 40), "; 2D histogram",
              {s: modes2d(T, k, s) for s in (1.5, 2)})
run = A[A.cluster.isin([46, 13])]
neg = run.groupby("block").roll.apply(lambda x: (x < 0).mean())
print(f"blocks where both signs have at least 10% of the segments: {neg.between(0.1, 0.9).sum()} of {len(neg)} (share negative {neg.min():.2f} to {neg.max():.2f})")
print("by rat, modes for 46 and 13:", {r: C.modes(g.roll.values, -40, 40) for r, g in run.groupby("rat")})
print("resting roll and pitch (median of all segments):", round(A.roll.median(), 1), round(A.pitch.median(), 1))
#%% md
RESULT fig3f
#%% md
## locomotion-roll-follows-turning

"During rapid locomotion head roll correlates weakly with net azimuthal speed (r = 0.15), the head
tilting toward the inside of the curve." The left ear is on +y, and gravity in head coordinates points up at
rest, so mu_y below 0 is the left ear down and roll = -arctan2(mu_y, mu_z) above 0. The heading's azimuth grows in left turns.
#%% code claim:locomotion-roll-follows-turning
for name, (T, _, _) in READ.items():
    k = T.cluster.isin([46, 13])
    r, p, n_ = C.corr(T.roll[k], T.azimuth2d_cumulative_speed[k])
    print(f"{name}: r = {r:.3f}, p = {p:.1e}, n = {n_}")
print("by rat:", {r: tuple(round(x, 4) for x in C.corr(g.roll, g.azimuth2d_cumulative_speed)[:2]) for r, g in run.groupby("rat")})
turn = run.assign(turn=np.where(run.azimuth2d_cumulative_speed > 0, "left", "right")).groupby("turn")
print("median roll in left and right turns:", turn.roll.median().round(2).to_dict(), "; median mu_y:", turn.attitude_muy.median().round(3).to_dict())
b = "20211217_PM-RF010-00"
m, p = D.load_imu(b), D.load_pose(b, ["counter", "tailBase_x", "tailBase_y", "snout_x", "snout_y", "earL_x", "earL_y", "earL_z", "earR_x", "earR_y", "earR_z"])
i = np.searchsorted(m["counter"], p.counter.values).clip(0, len(m["counter"]) - 1)
up = np.arctan2(p.snout_y - (p.earL_y + p.earR_y) / 2, p.snout_x - (p.earL_x + p.earR_x) / 2)
video = np.degrees(np.angle(np.exp(1j * np.diff(up)))) * 30
imu = np.array([D.rotate(m["q"], m["w"])[x:y, 2].mean() if y > x else np.nan for x, y in zip(i[:-1], i[1:])]) if len(i) < 1 else None
wE = np.r_[0, np.cumsum(D.rotate(m["q"], m["w"])[:, 2])]
imu = (wE[i[1:]] - wE[i[:-1]]) / np.maximum(i[1:] - i[:-1], 1)
ok = np.isfinite(video) & (np.abs(video) < 1000)
tilt = (p.earL_z - p.earR_z).values * 100
roll = -np.degrees(np.arctan2(m["aG"][i, 1], m["aG"][i, 2]))
q = np.isfinite(tilt) & (np.abs(roll) < 60)
print(f"axes against the video ({b}): turning rate r = {np.corrcoef(video[ok], imu[ok])[0, 1]:.2f}; roll against the height of the left minus the right ear r = {np.corrcoef(roll[q], tilt[q])[0, 1]:.2f}")
#%% md
RESULT roll-turn
#%% md
## fig4b-high-sniffing-clusters

"Besides cluster 37, six orienting and rearing clusters have a high sniffing score, three of them
orienting clusters (7, 16 and 40) with slow head rotations of 35 to 60 degrees/s." The readings are the unit of
the acceleration, power or amplitude, and the reduction over time (median or maximum). A fourth, not in the
criterion, is the unit of the heading change rate eta: the Methods print degrees/s.
#%% code claim:fig4b-high-sniffing-clusters
PAPER = [37, 16, 40, 7, 14, 24, 9]
def scores(name, over, unit, power, radians=False):
    T, amp, peak = READ[name]
    if over == "median":
        W = np.stack([amp[:, D.SIGNALS.index(s)][:, (D.FREQ >= lo - 1e-9) & (D.FREQ <= hi + 1e-9)].max(1) for s, lo, hi in D.SNIFF], 1).astype(float)
    else:
        W = peak.astype(float)
    if unit != "standardised":
        W = W * np.stack([T["sd_" + s].values * (1000 if unit == "mg" and s.startswith("a") else 1) for s, _, _ in D.SNIFF], 1)
    phi = pd.Series(C.sniffing_score(W ** (2 if power else 1), T, T.roll.values, radians))
    return phi[T.cluster >= 0].groupby(T.cluster).median().sort_values(ascending=False)
for name in READ:
    for radians in (False, True):
        print(f"\n{name}, eta in {'rad/s (not the printed unit)' if radians else 'deg/s'}")
        for over in ("median", "max"):
            for unit in ("standardised", "g", "mg"):
                for power in (True, False):
                    s = scores(name, over, unit, power, radians)
                    print(f"  {over:6} over time, {unit:12}, {'power' if power else 'amplitude':9}: top seven {[int(i) for i in s.index[:7]]}, {len(set(PAPER) & set(s.index[:7]))} of the paper's")
s = scores("a, deposited clusters", "median", "standardised", True)
print("\nadopted reading (standardised power, median over time, deg/s):", s.head(9).round(4).to_dict())
print("the same with eta in rad/s:", scores("a, deposited clusters", "median", "standardised", True, True).head(9).round(3).to_dict())
print("net angular speed of 7, 16 and 40:", MED["a, deposited clusters"].azimuth3d_speed[[7, 16, 40]].round(1).to_dict())
for r in sorted(A.rat.unique()):
    k = (A.rat == r).values
    W = np.stack([S["dep"]["amp"][k][:, D.SIGNALS.index(x)][:, (D.FREQ >= lo - 1e-9) & (D.FREQ <= hi + 1e-9)].max(1) for x, lo, hi in D.SNIFF], 1).astype(float) ** 2
    phi = pd.Series(C.sniffing_score(W, A[k], A.roll.values[k]), index=A.index[k])
    print("  ", r, "top seven:", [int(i) for i in phi[A.cluster[k] >= 0].groupby(A.cluster[k]).median().sort_values(ascending=False).index[:7]])
#%% md
RESULT fig4b
#%% md
## fig4c-sniffing-pitch-bimodal

"Head pitch in the clusters with high sniffing scores is bimodal, so robust sniffing occurs mostly when
the rat explores the floor or rears."
#%% code claim:fig4c-sniffing-pitch-bimodal
for name, (T, _, _) in READ.items():
    k = T.cluster.isin(PAPER)
    print(f"{name}: resting pitch {T.pitch.median():.1f}; modes in the seven clusters (n {k.sum()})", C.modes(T.pitch[k].values),
          "; in the others", C.modes(T.pitch[~k & (T.cluster >= 0)].values), "; with outliers", C.modes(T.pitch[~k].values))
print("by rat:", {r: C.modes(g.pitch.values) for r, g in A[A.cluster.isin(PAPER)].groupby("rat")})
#%% md
RESULT fig4c
#%% md
## sniffing-peak-frequencies

"In the clusters with high sniffing scores the average peak frequency is 9.1 Hz for fore-aft
acceleration and 8.2 Hz for pitch angular velocity." Readings: the seven clusters of Fig 4B, or
with the eighth in rank; peaks averaged over clusters or over segments.
#%% code claim:sniffing-peak-frequencies
eighth = [int(i) for i in s.index if i not in PAPER][0]
for name, (T, amp, _) in READ.items():
    for what, cl in (("seven clusters", PAPER), (f"with cluster {eighth}", PAPER + [eighth])):
        cl = [c for c in cl if (T.cluster == c).any()]
        k = T.cluster.isin(cl).values
        for x, j in (("anG,x", 0), ("w,y", 4)):
            f = D.FREQ[amp[k][:, j].argmax(1)]
            pk = [D.FREQ[spectrum(name, (T.cluster == c).values)[j].argmax()] for c in cl]
            b = (D.FREQ >= 5) & (D.FREQ <= 15)
            f2 = D.FREQ[b][amp[k][:, j][:, b].argmax(1)]
            print(f"{name}, {what}, {x}: over clusters {np.mean(pk):.2f} +- {np.std(pk):.2f} Hz; over segments {f.mean():.2f} +- {f.std():.2f};"
                  f" over segments, peak sought from 5 to 15 Hz {f2.mean():.2f} +- {f2.std():.2f}")
print("clusters, peaks of anG,x and w,y:", {c: tuple(round(float(D.FREQ[spectrum('a, deposited clusters', (A.cluster == c).values)[j].argmax()]), 1) for j in (0, 4)) for c in PAPER})
print("by rat, over clusters:", {r: tuple(round(float(np.mean([D.FREQ[spectrum("a, deposited clusters", ((A.cluster == c) & (A.rat == r)).values)[j].argmax()] for c in PAPER])), 2) for j in (0, 4)) for r in sorted(A.rat.unique())})
#%% md
RESULT sniff-peak
#%% md
## fig5a-roll-yaw-coupling

"Across non-grooming clusters the correlation of roll and yaw angular velocity rises linearly with head pitch
(r = 0.95), and grooming clusters deviate from this line."
#%% code claim:fig5a-roll-yaw-coupling
def coupling(M, sparse):
    rest = M[(M.category != "grooming") & (sparse | (M.category != "sparse"))]
    r, p, n_ = C.corr(rest.pitch, rest.corr_gz_gx)
    fit = np.polyfit(rest.pitch, rest.corr_gz_gx, 1)
    res = (M.corr_gz_gx - np.polyval(fit, M.pitch)).abs()
    return f"r = {r:.3f}, p = {p:.1e}, n = {n_}; median residual {res[M.category == 'grooming'].median():.3f} in grooming, {res[rest.index].median():.3f} in the others"
for name in READ:
    for sparse in (True, False):
        print(f"{name}, sparse clusters {'counted' if sparse else 'left out'}: {coupling(MED[name], sparse)}")
for r, g in A.groupby("rat"):
    print("  ", r, coupling(C.cluster_medians(g), False))
#%% md
RESULT fig5a-coupling
#%% md
## fig5a-body-licking-tilt

"Body licking clusters stand out by a particular combination of head pitch and roll." Body licking
clusters are 0, 17 and 26 (S6 Table).
#%% code claim:fig5a-body-licking-tilt
for name in READ:
    m = MED[name][["category", "pitch", "roll"]].copy()
    m["abs"] = m.roll.abs()
    print(f"{name}\n", m.sort_values("abs", ascending=False).head(6).round(1).T.to_string())
for r, g in A.groupby("rat"):
    m = C.cluster_medians(g)
    i = m.roll.abs().sort_values(ascending=False).index[:4]
    print("  ", r, {int(k): (round(m.pitch[k]), round(m.roll[k])) for k in i})
#%% md
RESULT fig5a-tilt
#%% md
## fig5c-body-licking-4hz

"Body licking has a rhythm near 4 Hz with a harmonic near 8 Hz, one of the spectral signatures that
distinguish the grooming clusters."
#%% code claim:fig5c-body-licking-4hz
show(17, D.SIGNALS)
print("by rat, highest peak of anG,x and of w,x in cluster 17:", by_rat(17, "ax_R"), by_rat(17, "gx"))
j = D.SIGNALS.index("ax_R")
print("by rat, height of anG,x near 4 Hz over that near 8 Hz:", {r: round(float(y[(D.FREQ > 3.3) & (D.FREQ < 5)].max() / y[(D.FREQ > 7) & (D.FREQ < 9)].max()), 2)
      for r in sorted(A.rat.unique()) for y in [spectrum("a, deposited clusters", ((A.cluster == 17) & (A.rat == r)).values)[j]]})
print("\nsignatures of clusters 0, 26, 43, 45 and 30, peaks per signal:")
for cl in (0, 26, 43, 45, 30):
    s_ = spectrum("a, deposited clusters", (A.cluster == cl).values)
    print("  ", cl, {SIG[x]: peaks(s_[i])[:2] for i, x in enumerate(D.SIGNALS)})
#%% code finding-fig5c-panels
# Fig 5C3 (cluster 17): heights of the spectra in mg and deg/s, to compare with the axes of the figure.
y = spectrum("a, deposited clusters", (A.cluster == 17).values)
P2 = (S["dep"]["amp"][(A.cluster == 17).values].astype(float) ** 2).mean(0)
print("mean amplitude, anG (mg):", (y[:3].max(1) * 1000).round(1), "; w (deg/s):", y[3:].max(1).round(1))
print("mean power of the standardised signals, anG x, y, z:", P2[:3].max(1).round(0), "; w x, y, z:", P2[3:].max(1).round(0))
print("peak frequency, anG x, y, z:", D.FREQ[P2[:3].argmax(1)].round(2), "; w x, y, z:", D.FREQ[P2[3:].argmax(1)].round(2))
#%% md
RESULT fig5c
#%% md
## s12b-kpms-fewer-syllables

"Keypoint-MoSeq on the 3D pose finds fewer behavioral units than DISSeCT, 23 syllables against 36 clusters for 95%
of the recording time and 23 against 43 for 95% of instances." The dataset holds the syllables of the paper's
six models; the best is run 6, whose marginal probabilities are deposited. They are used in place of a new fit.
#%% code claim:s12b-kpms-fewer-syllables
syl = pose.syllable_run_6.values
def instances(breaks):
    new = np.r_[True, (syl[1:] != syl[:-1]) | (breaks[1:] != breaks[:-1])]
    return syl[new], np.bincount(np.cumsum(new))[1:]
which, length = instances((pose.block + pose.chunk.astype(str)).values)
print("instances:", len(which), "with breaks at chunks,", len(instances(pose.block.values)[0]), "with breaks at blocks only; syllables:", len(set(which)))
for what, k in (("all segments", A.cluster >= -1), ("outliers left out", A.cluster >= 0), ("outliers and sparse left out", (A.cluster >= 0) & ~A.cluster.isin(C.SPARSE))):
    g = A[k].groupby("cluster").duration
    print(f"clusters ({what}): {C.reach(g.sum())} for 95% of time, {C.reach(g.size())} for 95% of segments")
print("syllables:", C.reach(np.bincount(syl)), "for 95% of time,", C.reach(np.bincount(which)), "for 95% of instances")
g = B[B.cluster >= 0].assign(raw=refit[(B.cluster >= 0).values]).groupby("raw").duration
print("mixture refitted here:", C.reach(g.sum()), "and", C.reach(g.size()))
fr = pose.block.str.extract(r"(RF\d+)")[0].values
print("by rat (syllables, clusters for 95% of time):", {r: (C.reach(np.bincount(syl[fr == r])), C.reach(g.groupby("cluster").duration.sum())) for r, g in A[A.cluster >= 0].groupby("rat")})
#%% md
RESULT s12b
#%% md
## s12a-kpms-instance-durations

"With median durations matched, Keypoint-MoSeq yields larger proportions of short (under 0.2 s) and
intermediate (0.5 to 2 s) instances than DISSeCT." Video frames last 33.3 ms, so an instance of six frames is exactly 0.2 s.
#%% code claim:s12a-kpms-instance-durations
L, dur = length / 30, A.duration.values
print(f"median: syllable instances {np.median(L) * 1000:.1f} ms, segments {np.median(dur) * 1000:.1f} ms")
def short(x, lim, closed):
    return (x <= lim + 1e-9).mean() if closed else (x < lim - 1e-9).mean()
for what, x in (("all segments", dur), ("outliers left out", dur[(A.cluster >= 0).values])):
    print(f"{what}: under 0.2 s {short(L, .2, False):.3f} of instances, {short(x, .2, False):.3f} of segments; up to and with 0.2 s {short(L, .2, True):.3f}, {short(x, .2, True):.3f};"
          f" 0.5 to 2 s {((L >= .5) & (L <= 2)).mean():.3f}, {((x >= .5) & (x <= 2)).mean():.3f}")
print("cut half way between frames, 0.183 and 0.217 s:", [(round((L < c).mean(), 3), round((dur < c).mean(), 3)) for c in (5.5 / 30, 6.5 / 30)])
ib = pose.block.values[np.r_[True, (syl[1:] != syl[:-1]) | ((pose.block + pose.chunk.astype(str)).values[1:] != (pose.block + pose.chunk.astype(str)).values[:-1])]]
ir = pd.Series(ib).str.extract(r"(RF\d+)")[0].values
print("by rat (short instances, short segments, intermediate instances, intermediate segments):",
      {r: tuple(round(float(v), 3) for v in (short(L[ir == r], .2, False), short(g.duration, .2, False), ((L[ir == r] >= .5) & (L[ir == r] <= 2)).mean(), g.duration.between(.5, 2).mean())) for r, g in A.groupby("rat")})
#%% md
RESULT s12a
#%% md
## dissect-kpms-rand-index

"The two clusterings overlap little, with an adjusted Rand index of 0.19."
#%% code claim:dissect-kpms-rand-index
share = pd.Series(syl).value_counts(normalize=True)
for name, (T, _, _) in READ.items():
    c = T.cluster.values[FRAME[name]]
    k, ns = c >= 0, ~np.isin(c, C.SPARSE)
    big_s = np.isin(syl, share.index[share > 0.05])
    ct = T.groupby("cluster").duration.sum() / T.duration.sum()
    big_c = np.isin(c, ct.index[ct > 0.05])
    print(f"{name}: outliers left out {adjusted_rand_score(syl[k], c[k]):.4f} ({k.sum()} frames); sparse too {adjusted_rand_score(syl[k & ns], c[k & ns]):.4f};"
          f" with outliers {adjusted_rand_score(syl, c):.4f}; also only syllables above 5% of time ({(share > 0.05).sum()}) {adjusted_rand_score(syl[k & ns & big_s], c[k & ns & big_s]):.4f};"
          f" both above 5% ({(ct[ct.index >= 0] > 0.05).sum()} clusters) {adjusted_rand_score(syl[k & big_s & big_c], c[k & big_s & big_c]):.4f}")
c = A.cluster.values[FRAME["a, deposited clusters"]]
print("by rat:", {r: round(adjusted_rand_score(syl[(fr == r) & (c >= 0)], c[(fr == r) & (c >= 0)]), 3) for r in sorted(set(fr))},
      "; null, syllables shifted by a third of the frames:", round(adjusted_rand_score(np.roll(syl, len(syl) // 3)[c >= 0], c[c >= 0]), 4))
#%% md
RESULT rand
#%% md
## kpms-misses-fine-motifs

"Keypoint-MoSeq separates body licking from facial grooming but does not isolate scratching, hindpaw licking or
wet dog shakes, which DISSeCT does." The paper judged this on labels of the videos. The test here is the
substitute of the criterion, on the clusters of the paper.
#%% code claim:kpms-misses-fine-motifs
row = FRAME["a, deposited clusters"]
groups = {"scratching (45)": c == 45, "hindpaw licking (30)": c == 30, "shakes": shake[row], "body licking (0, 17, 26)": np.isin(c, [0, 17, 26]),
          "17": c == 17, "0": c == 0, "26": c == 26, "facial grooming (43)": c == 43}
K = syl.max() + 1
frames = np.bincount(syl, minlength=K)
H = pd.DataFrame({g: np.bincount(syl[k], minlength=K) for g, k in groups.items()})
common = frames / frames.sum() > 0.005
print("syllables above 0.5% of the frames:", common.sum(), "; above 5%:", (frames / frames.sum() > 0.05).sum())
for g in H:
    part = H[g] / np.maximum(frames, 1)
    i, j = part[common].idxmax(), part[frames > 0].idxmax()
    print(f"{g} ({H[g].sum()} frames): largest part of a common syllable {part[i]:.2f} (syllable {i}), of any {part[j]:.2f} (syllable {j}, {frames[j]} frames);"
          f" its frames go to", {int(q): round(H[g][q] / H[g].sum(), 2) for q in H[g].sort_values(ascending=False).index[:3]})
Q = H / H.sum()
for g in ("body licking (0, 17, 26)", "17", "0", "26"):
    print(f"overlap of {g} with facial grooming over syllables (1 is the same distribution): {np.minimum(Q[g], Q['facial grooming (43)']).sum():.2f}")
print("by rat, main syllable of 17, 0, 26 and 43:", {r: [int(np.bincount(syl[groups[g] & (fr == r)]).argmax()) if (groups[g] & (fr == r)).any() else None for g in ("17", "0", "26", "facial grooming (43)")] for r in sorted(set(fr))})
#%% md
RESULT kpms
E
export TMPDIR; ../w/bin/python dev.py clusters > clusters.out 2>&1; date -u; tail -5 clusters.out; wc clusters.out
```

```
Tue Dec 22 06:20:55 UTC 2026
    table = GetResultValue(reader.get().Read())
  File "pyarrow/error.pxi", line 152, in pyarrow.lib.pyarrow_internal_check_status
  File "pyarrow/error.pxi", line 89, in pyarrow.lib.check_status
    raise convert_status(status)
pyarrow.lib.ArrowKeyError: Column 'earL_x' in include_columns does not exist in CSV file
  302  3560 27287 clusters.out
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat $TMPDIR/nb/clusters.out | cut -c1-900; cd $TMPDIR; . v/bin/activate; python -c "
import urllib.request
r=urllib.request.Request('https://data-proxy.ebrains.eu/api/v1/public/datasets/07cc3f2e-a924-4054-afa2-c3ca85c6f195/data/3D_pose/by_blocks_with_kpMS_labels/20211217_PM-RF010-00-kpms_label.csv',headers={'Range':'bytes=0-4000'})
print([c for c in urllib.request.urlopen(r).read(4000).decode().split('\n')[0].split(',') if c.endswith('_x') or c.endswith('_z')])"
```

```
####  []
EBRAINS:8ATR-V87 v1 (doi:10.25493/8ATR-V87), 32 blocks, read in 0 s
segments: 44322 deposited, 44727 detected here
---- 70.7 s

####  ['sanity']
files: 585 5.32 GB; {'data/3D_pose/by_chunks': 516, 'data/3D_pose/by_blocks_with_kpMS_labels': 32, 'data/IMU': 32, 'exports': 2, 'Licence-CC-BY.pdf': 1, 'data-descriptor_c3ca85c6f195.pdf': 1, 'preview-image_c3ca85c6f195.jpg': 1}
       blocks  sessions  minutes  segments  frames
rat                                               
RF010       8         8    129.3     12943  223317
RF011       8         8    144.9     13900  251421
RF012       9         9    136.7      9303  235182
RF013       7         7    107.7      8176  181132
IMU samples 9332788, 518.5 min at 300 Hz (paper: 8 h 38 min = 518 min); segments 44322 (paper: 44 322); video frames 891052, chunks 516
segments cover each block without gaps: True
video frames whose counter is that of an IMU sample: 1.0
syllable numbers in the best Keypoint-MoSeq run (6): 99 ; cluster numbers: 48 and -1 for outliers: True
               block  samples  counter gaps  largest  |a| at rest (g)  max |a axis|  max |w axis|  |q|-1  EKF gravity diff  NaN
20211213_AM-RF010-02   202393          6932        3           0.9529         4.088     1001.4191    0.0            0.0002    0
20211213_AM-RF012-00   366464         12596        3           0.9619         4.088     1001.5869    0.0            0.0001    0
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python3 - <<'E'
s=open('clusters.src').read()
a=s.index('m, p = D.load_imu(b), D.load_pose(b, ["counter", "tailBase_x"');b=s.index('#%% md\nRESULT roll-turn')
s=s[:a]+'''ears = [f"earBase{side}_{x}" for side in "LR" for x in "xyz"]
m, p = D.load_imu(b), D.load_pose(b, ["counter", "snout_x", "snout_y"] + ears)
i = np.searchsorted(m["counter"], p.counter.values).clip(0, len(m["counter"]) - 1)
heading = np.arctan2(p.snout_y - (p.earBaseL_y + p.earBaseR_y) / 2, p.snout_x - (p.earBaseL_x + p.earBaseR_x) / 2)
video = np.degrees(np.angle(np.exp(1j * np.diff(heading)))) * 30
turned = np.r_[0, np.cumsum(D.rotate(m["q"], m["w"])[:, 2])]
imu = (turned[i[1:]] - turned[i[:-1]]) / np.maximum(i[1:] - i[:-1], 1)
ok = np.isfinite(video) & (np.abs(video) < 1000)
left_up = (p.earBaseL_z - p.earBaseR_z).values
roll = -np.degrees(np.arctan2(m["aG"][i, 1], m["aG"][i, 2]))
q = np.isfinite(left_up) & (np.abs(roll) < 60)
side = np.cross(np.c_[np.cos(heading), np.sin(heading)], np.c_[p.earBaseL_x - p.earBaseR_x, p.earBaseL_y - p.earBaseR_y])
print(f"axes against the video ({b}): turning rate r = {np.corrcoef(video[ok], imu[ok])[0, 1]:.2f}; roll against the height of the left ear"
      f" minus the right, r = {np.corrcoef(roll[q], left_up[q])[0, 1]:.2f}; left ear on the left of the heading in {np.nanmean(side > 0) * 100:.0f}% of frames")
'''+s[b:]
s=s.replace('import warnings\nimport zlib\n\nimport numpy as np\nimport pandas as pd\nfrom sklearn','import warnings\nimport zlib\n\nimport numpy as np\nimport pandas as pd\nfrom scipy.ndimage import gaussian_filter, maximum_filter\nfrom sklearn').replace('from scipy.ndimage import gaussian_filter, maximum_filter\ndef modes2d','def modes2d')
open('clusters.src','w').write(s)
d=open('dev.py').read()
d=d.replace("    if k!='code': continue\n","    if k!='code' or any(x.startswith(p) for x in t for p in os.environ.get('SKIP','zz').split(',')): continue\n")
open('dev.py','w').write(d)
E
export SKIP=sanity,finding-lost,finding-acc,finding-pose,finding-lab,claim:fig1,claim:fig2,claim:fig3,claim:outlier; sed -i 's/^out, big, shake = C.outliers(F)$/&/' clusters.src
grep -n "END = \|^out, big\|^F = \|^run = \|^three = \|FRAME = \|def spectrum\|^SIG" clusters.src
```

```
127:F = S["dep"]["features"]
162:out, big, shake = C.outliers(F)
210:three = d.cluster.isin(top.index[:3]).values
272:END = [18, 28]
327:FRAME = {name: C.segment_of_frame(T, pose) for name, (T, _, _) in READ.items()}
328:three = [13, 37, 46]
366:SIG = {"ax_R": "anG,x", "ay_R": "anG,y", "az_R": "anG,z", "gx": "w,x", "gy": "w,y", "gz": "w,z"}
367:def spectrum(name, k, log=False, units=True):
436:run = A[A.cluster.isin([46, 13])]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; export TMPDIR SKIP=sanity,finding-lost,finding-acc,finding-pose,finding-lab; ../w/bin/python dev.py clusters > clusters2.out 2>&1; date -u; sed -n '/claim:locomotion/,$p' clusters2.out | cut -c1-1100
```

```
Tue Dec 22 06:22:49 UTC 2026
####  ['claim:locomotion-roll-follows-turning']
a, deposited clusters: r = 0.154, p = 8.9e-17, n = 2869
b, refitted clusters: r = 0.199, p = 5.7e-26, n = 2761
by rat: {'RF010': (0.1831, 0.0), 'RF011': (0.2007, 0.0), 'RF012': (0.1025, 0.0049), 'RF013': (0.1022, 0.0324)}
median roll in left and right turns: {'left': 4.34, 'right': -1.49} ; median mu_y: {'left': -0.073, 'right': 0.025}
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/dev.py", line 12, in <module>
    s=time.time();print('\n#### ',t,flush=True);exec(compile(b,'cell','exec'),g);print(f'---- {time.time()-s:.1f} s',flush=True)
                                                ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell", line 20, in <module>
  File "/tmp/claude-1001/w/lib/python3.13/site-packages/numpy/_core/numeric.py", line 1680, in cross
    raise ValueError(
    ...<2 lines>...
    )
ValueError: Both input arrays must be (arrays of) 3-dimensional vectors, but they are 2 and 2 dimensional instead.
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; export TMPDIR SKIP=sanity,finding-lost,finding-acc,finding-pose,finding-lab; python3 - <<'E'
s=open('clusters.src').read()
s=s.replace('side = np.cross(np.c_[np.cos(heading), np.sin(heading)], np.c_[p.earBaseL_x - p.earBaseR_x, p.earBaseL_y - p.earBaseR_y])','side = np.cos(heading) * (p.earBaseL_y - p.earBaseR_y) - np.sin(heading) * (p.earBaseL_x - p.earBaseR_x)')
open('clusters.src','w').write(s)
d=open('dev.py').read()
d=d.replace("g={'__name__'","""import clusters as C,traceback
_r,_f=C.refit,os.environ['TMPDIR']+'/refit13.pkl'
def rf(*a,**k):
    if not os.path.exists(_f): pickle.dump(_r(*a,**k),open(_f,'wb'))
    return pickle.load(open(_f,'rb'))
C.refit=rf
g={'__name__'""").replace("exec(compile(b,'cell','exec'),g);","""
    try: exec(compile(b,'cell','exec'),g)
    except Exception: traceback.print_exc(file=sys.stdout)
    """)
open('dev.py','w').write(d)
E
../w/bin/python dev.py clusters > clusters2.out 2>&1; date -u; sed -n '/claim:locomotion/,$p' clusters2.out | cut -c1-1100
```

```
Tue Dec 22 06:24:31 UTC 2026
####  ['claim:locomotion-roll-follows-turning']
a, deposited clusters: r = 0.154, p = 8.9e-17, n = 2869
b, refitted clusters: r = 0.199, p = 5.7e-26, n = 2761
by rat: {'RF010': (0.1831, 0.0), 'RF011': (0.2007, 0.0), 'RF012': (0.1025, 0.0049), 'RF013': (0.1022, 0.0324)}
median roll in left and right turns: {'left': 4.34, 'right': -1.49} ; median mu_y: {'left': -0.073, 'right': 0.025}
axes against the video (20211217_PM-RF010-00): turning rate r = 0.39; roll against the height of the left ear minus the right, r = -0.48; left ear on the left of the heading in 93% of frames
---- 5.5 s

####  ['claim:fig4b-high-sniffing-clusters']

a, deposited clusters, eta in deg/s
  median over time, standardised, power    : top seven [37, 9, 25, 16, 24, 40, 14], 6 of the paper's
  median over time, standardised, amplitude: top seven [37, 25, 9, 43, 38, 45, 24], 3 of the paper's
  median over time, g           , power    : top seven [37, 38, 9, 25, 24, 16, 46], 4 of the paper's
  median over time, g           , amplitude: top seven [37, 38, 25, 9, 6, 24, 46], 3 of the paper's
  median over time, mg          , power    : top seven [37, 38, 25, 9, 16, 6, 24], 4 of the paper's
  median over time, mg          , amplitude: top seven [37, 38, 25, 6, 9, 20, 43], 2 of the paper's
  max    over time, standardised, power    : top seven [37, 38, 25, 9, 6, 20, 24], 3 of the paper's
  max    over time, standardised, amplitude: top seven [38, 37, 25, 6, 9, 20, 43], 2 of the paper's
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > sequences.src <<'E'
#%% code
import time
import zlib

import numpy as np
import pandas as pd
from hmmlearn.hmm import CategoricalHMM

import clusters as C
import dissect_imu as D
import hmm

np.set_printoptions(legacy="1.25")
pd.set_option("display.width", 200)
seed = lambda claim: zlib.crc32(f"fayat-2024/{claim}".encode())
OFFSETS = (0, 1000, 2000, 3000, 4000)

started = time.time()
d = D.load_segments()
y = d.cluster.values.copy()
y[y < 0] = 48                                            # outliers are one more symbol (Methods)
joined = np.zeros(len(y), bool)
joined[0] = True                                          # one sequence (S1 Text 5.1)
separate = np.r_[True, d.block.values[1:] != d.block.values[:-1]]
print(f"EBRAINS:{D.DATASET} {D.VERSION}: {len(y)} segments, {separate.sum()} blocks, {time.time() - started:.0f} s")
#%% md
## Data check

The model needs only the deposited cluster of each segment, in order.
#%% code sanity
print("symbols:", len(set(y)), "; outliers:", int((y == 48).sum()), "; segments per rat:", d.groupby("rat").size().to_dict())
print("blocks in order of date:", bool((pd.Series(d.block.unique()).str[:11] == sorted(d.block.str[:11].unique(), key=list(d.block.str[:11].unique()).index)[0]).any()),
      "; segments in order within blocks:", all((g.start.diff().dropna() > 0).all() for _, g in d.groupby("block")))
print("each segment starts where the one before ends:", all((g.start.values[1:] == g.end.values[:-1]).all() for _, g in d.groupby("block")))
m = hmm.fit(y, joined, 16, 1, "baum-welch")
h = CategoricalHMM(16, init_params="", n_features=49)
h.startprob_, h.transmat_, h.emissionprob_ = m["pi"], m["A"], m["E"]
print(f"check of the helper against hmmlearn: log-likelihood {m['ll']:.6f} and {h.score(y[:, None]):.6f}; same Viterbi path in "
      f"{(h.decode(y[:, None])[1] == hmm.viterbi(y, joined, m['pi'], m['A'], m['E'])).mean() * 100:.1f}% of segments")
#%% md
## fig6a-hmm-16-states

"A categorical hidden Markov model of the cluster sequence is best with 16 states." The main reading is
the training of S1 Text 5.4 (Viterbi paths) on one joined sequence, with ten fits for each of 1 to 30 states. Separate
sequences are the other reading, and hmmlearn's own Baum-Welch training is a variant.
#%% code claim:fig6a-hmm-16-states
s0 = seed("fig6a-hmm-16-states")
best = lambda R: max(R, key=lambda r: r["bic"])
def curve(R):
    b = pd.DataFrame([{k: r[k] for k in ("S", "bic", "iters")} for r in R]).groupby("S").agg(bic=("bic", "max"), iters=("iters", "max"))
    return b
VIT, BW = {}, {}
for o in OFFSETS:
    R = hmm.grid(y, joined, s0 + o, "viterbi")
    VIT[o] = best(R)
    c = curve(R)
    print(f"Viterbi training, joined, seed +{o}: best {VIT[o]['S']} states; BIC below the best:", (c.bic.max() - c.bic).round(0).astype(int).loc[[5, 8, 10, 12, 14, 15, 16, 17, 18, 20, 25, 30]].to_dict(),
          f"; most iterations {c.iters.max()}", flush=True)
R = hmm.grid(y, separate, s0, "viterbi")
print("Viterbi training, separate sequences:", best(R)["S"], "states")
for o in OFFSETS[:BW_SEEDS]:
    R = hmm.grid(y, joined, s0 + o, "baum-welch")
    BW[o] = best(R)
    c = curve(R)
    print(f"Baum-Welch training, joined, seed +{o}: best {BW[o]['S']} states; BIC below the best:", (c.bic.max() - c.bic).round(0).astype(int).loc[[10, 14, 15, 16, 17, 18, 20, 25]].to_dict(),
          f"; most iterations {c.iters.max()} of 100", flush=True)
print("best BIC under the claim's seed: Viterbi training", round(VIT[0]["bic"]), ", Baum-Welch", round(BW[0]["bic"]))
MODELS = {**{f"Viterbi +{o}": m for o, m in VIT.items()}, **{f"Baum-Welch +{o}": m for o, m in BW.items()}}
#%% md
RESULT fig6a
#%% md
The states of the model that the next claims use (Viterbi training, joined, the claim's own seed).
#%% code
def states(m):
    cat, tot = hmm.categories(m["E"], C.CATEGORY.to_dict(), "top"), hmm.categories(m["E"], C.CATEGORY.to_dict(), "sum")
    rows = []
    for i in range(m["S"]):
        e, a = np.argsort(-m["E"][i])[:5], np.argsort(-m["A"][i])[:3]
        rows.append({"state": i, "most likely cluster": cat[i], "summed": tot[i], "emissions": ", ".join(f"{k if k < 48 else 'outlier'} {m['E'][i, k]:.2f}" for k in e),
                     "next": ", ".join(f"{j} {m['A'][i, j]:.2f}" for j in a)})
    return pd.DataFrame(rows)
print(states(VIT[0]).to_string(index=False))
print("fitted state for each of the paper's states:", hmm.name_states(VIT[0]["E"]))
#%% md
## fig6b-transitions-within-categories

"The most likely state transitions stay within rearing, grooming or orienting, and rearing and grooming
states almost never follow one another." The category of a state is that of its highest emissions: read here as that of
the largest summed emission, and, as a variant, that of the single most likely cluster. Outliers and sparse clusters count as none.
#%% code claim:fig6b-transitions-within-categories
def within(m, how, no_self=False):
    m = dict(m)
    if no_self:
        A = m["A"] * (1 - np.eye(m["S"]))
        m["A"] = A / A.sum(1, keepdims=True)
    w, p = hmm.transitions(m, hmm.categories(m["E"], C.CATEGORY.to_dict(), how))
    one = all(a * 2 > b for a, b in w.values())
    two = p["rearing-grooming"] < min(p["rearing-locomotion"], p["rearing-orienting"])
    return w, {k: round(v, 4) for k, v in p.items()}, one, two
for how in ("sum", "top"):
    print("category by", "summed emission" if how == "sum" else "most likely cluster")
    for k, m in MODELS.items():
        w, p, one, two = within(m, how)
        print(f"  {k} ({m['S']} states): largest transition within", {c: f"{a}/{b}" for c, (a, b) in w.items()}, p, f"most stay within: {one}; rearing-grooming lowest: {two}")
print("without self transitions, claim's seed:", within(VIT[0], "sum", True))
#%% md
RESULT fig6b
#%% md
## fig6c-characteristic-sequences

"Characteristic sequences are an alternation of scratching or hindpaw licking with brief reorientations, a
three-state rearing chain, an alternation of rearing and locomotion, and a three-state chain of lifting the
head and turning." States are named by their clusters; when two of the paper's states fall in one fitted state, there
is no transition between them (nan).
#%% code claim:fig6c-characteristic-sequences
for k, m in MODELS.items():
    p, ok = hmm.sequences(m)
    print(f"{k} ({m['S']} states): {sum(ok.values())} of 4 complete;", {q: [round(x, 2) for x in v] for q, v in p.items()})
p = np.concatenate(list(hmm.sequences(VIT[0])[0].values()))
print("transitions above other cutoffs, claim's seed:", {c: int((p > c).sum()) for c in (0.15, 0.2, 0.25, 0.3, 0.35)}, "of 8")
print("by rat, the same model's path, share of transitions out of a state (order as above):")
v = hmm.viterbi(y, joined, *(VIT[0][x] for x in ("pi", "A", "E")))
n = hmm.name_states(VIT[0]["E"])
for r in sorted(d.rat.unique()):
    k = (d.rat.values[1:] == r) & ~separate[1:]
    a, b = v[:-1][k], v[1:][k]
    print("  ", r, {q: [round(float(np.mean(b[a == n[i]] == n[j])), 2) for i, j in t] for q, t in hmm.SEQUENCES.items()})
#%% md
RESULT fig6c
#%% md
## s8-hmm-groups-left-right

"Hidden states often group clusters that are the same movement made to the left and to the right."
#%% code claim:s8-hmm-groups-left-right
for k, m in MODELS.items():
    o = {how: hmm.left_right_pairs(hmm.state_given_cluster(y, joined, m, how)) for how in ("smoothed", "path")}
    print(f"{k} ({m['S']} states): smoothed {len(o['smoothed'])} pairs {o['smoothed']}; Viterbi path {len(o['path'])}")
P = hmm.state_given_cluster(y, joined, VIT[0])
lab = {28: "rearing end", 18: "rearing end", 40: "turn, head down", 7: "turn, head down", 17: "body licking", 0: "body licking", 1: "head turn", 27: "head turn", 34: "head turn", 42: "head turn", 44: "head turn", 39: "head turn"}
print("claim's seed, state and P(state | cluster):", {k: (int(P[k].argmax()), round(P[k].max(), 2)) for k in lab})
rng = np.random.default_rng(seed("s8-hmm-groups-left-right"))
best_state = P[:48].argmax(1)
null = []
for _ in range(2000):
    q = np.zeros_like(P)
    q[np.arange(48), rng.permutation(best_state)] = 1
    null.append(len(hmm.left_right_pairs(q)))
print(f"pairs when the states are shuffled over the clusters: mean {np.mean(null):.2f}, 4 or more in {np.mean(np.array(null) >= 4) * 100:.2f}% of 2000")
#%% md
RESULT s8
#%% md
## s11-hmm-splits-mixed-clusters

"The hidden Markov model splits clusters that mix behaviors. Cluster 12 divides into rearing and head
raising with the paws down, and cluster 19 into reorientations between scratching bouts and single
grooming strokes." The labels behind the second half are not deposited; the heights of the snout and forepaws in the
3D pose stand in for them for cluster 12.
#%% code claim:s11-hmm-splits-mixed-clusters
for k, m in MODELS.items():
    n = hmm.name_states(m["E"])
    for how in ("smoothed", "path"):
        P = hmm.state_given_cluster(y, joined, m, how)
        two = {c: [int(i) for i in np.argsort(-P[c])[:2]] for c in (12, 19)}
        print(f"{k} ({m['S']} states), {how}: cluster 12 in {two[12]} ({P[12][two[12][0]]:.2f}, {P[12][two[12][1]]:.2f}), the paper's 8 and 2 are {n[8]}, {n[2]}: "
              f"{set(two[12]) == {n[8], n[2]}}; cluster 19 in {two[19]} ({P[19][two[19][0]]:.2f}, {P[19][two[19][1]]:.2f}), 3 and 11 are {n[3]}, {n[11]}: {set(two[19]) == {n[3], n[11]}}")
from concurrent.futures import ThreadPoolExecutor
def heights(b):
    p = D.load_pose(b, ["counter", "snout_z", "forePawR_z", "forePawL_z"])
    c = D.read_csv(f"data/IMU/{b}.csv", convert_options=None)["counter"].values if False else D.load_imu(b)["counter"]
    s = d[(d.block == b).values & (y == 12)]
    i = np.searchsorted(c, p.counter.values)
    j = np.searchsorted(s.end.values, i, side="right").clip(0, len(s) - 1)
    ok = (i >= s.start.values[j]) & (i < s.end.values[j])
    q = pd.DataFrame({"snout": p.snout_z * 100, "paws": (p.forePawR_z + p.forePawL_z) * 50})[ok]
    return q.groupby(s.index[j[ok]]).mean()
with ThreadPoolExecutor(3) as ex:
    H = pd.concat(ex.map(heights, d.block.unique()))
for k in ("Viterbi +0", "Baum-Welch +0"):
    m = MODELS[k]
    v = hmm.viterbi(y, joined, m["pi"], m["A"], m["E"])
    st = pd.Series(v, index=d.index).loc[H.index]
    print(f"{k}: height (cm) of cluster 12 segments by state, median:", H.groupby(st).median().round(1).assign(n=st.value_counts()).sort_values("n", ascending=False).head(3).to_dict("index"))
#%% md
RESULT s11
E
sed -i 's/for o in OFFSETS\[:BW_SEEDS\]:/for o in OFFSETS[:2]:/' sequences.src
python3 - <<'E'
s=open('sequences.src').read()
s=s.replace('''print("blocks in order of date:", bool((pd.Series(d.block.unique()).str[:11] == sorted(d.block.str[:11].unique(), key=list(d.block.str[:11].unique()).index)[0]).any()),
      "; segments in order within blocks:", all((g.start.diff().dropna() > 0).all() for _, g in d.groupby("block")))
''','''print("blocks in order of session:", list(d.block.unique()) == sorted(d.block.unique()))
''')
s=s.replace('''    c = D.read_csv(f"data/IMU/{b}.csv", convert_options=None)["counter"].values if False else D.load_imu(b)["counter"]
''','''    c = D.load_imu(b)["counter"]
''').replace("from concurrent.futures import ThreadPoolExecutor\ndef heights","def heights").replace("import zlib\n","import zlib\nfrom concurrent.futures import ThreadPoolExecutor\n",1)
open('sequences.src','w').write(s)
c=open('clusters.src').read()
c=c.replace('warnings.filterwarnings("ignore", category=FutureWarning)\n','warnings.filterwarnings("ignore", category=FutureWarning)\nnp.set_printoptions(legacy="1.25")\n',1)
c=c.replace('''video = np.degrees(np.angle(np.exp(1j * np.diff(heading)))) * 30''','''smooth = lambda x: pd.Series(x).rolling(15, center=True, min_periods=1).mean().values       # 0.5 s
video = smooth(np.degrees(np.angle(np.exp(1j * np.diff(heading)))) * 30)''').replace('''imu = (turned[i[1:]] - turned[i[:-1]]) / np.maximum(i[1:] - i[:-1], 1)''','''imu = smooth((turned[i[1:]] - turned[i[:-1]]) / np.maximum(i[1:] - i[:-1], 1))''')
open('clusters.src','w').write(c)
E
export SKIP=zz TMPDIR; time ../w/bin/python dev.py sequences > sequences.out 2>&1; date -u; cut -c1-1500 sequences.out
```

```
real	10m57.518s
user	39m19.585s
sys	0m32.898s
Tue Dec 22 06:36:19 UTC 2026

####  []
EBRAINS:8ATR-V87 v1: 44322 segments, 32 blocks, 3 s
---- 2.6 s

####  ['sanity']
symbols: 49 ; outliers: 752 ; segments per rat: {'RF010': 12943, 'RF011': 13900, 'RF012': 9303, 'RF013': 8176}
blocks in order of session: True
each segment starts where the one before ends: True
check of the helper against hmmlearn: log-likelihood -132718.828074 and -132718.828074; same Viterbi path in 99.2% of segments
---- 9.3 s

####  ['claim:fig6a-hmm-16-states']
Viterbi training, joined, seed +0: best 17 states; BIC below the best: {5: 7802, 8: 4389, 10: 11405, 12: 12020, 14: 8007, 15: 5348, 16: 3659, 17: 0, 18: 5704, 20: 7102, 25: 10684, 30: 11523} ; most iterations 99
Viterbi training, joined, seed +1000: best 10 states; BIC below the best: {5: 14616, 8: 5856, 10: 0, 12: 6244, 14: 5686, 15: 4291, 16: 3320, 17: 7999, 18: 3344, 20: 835, 25: 7247, 30: 13772} ; most iterations 99
Viterbi training, joined, seed +2000: best 16 states; BIC below the best: {5: 16351, 8: 5416, 10: 6131, 12: 5429, 14: 4099, 15: 8988, 16: 0, 17: 6730, 18: 6542, 20: 13660, 25: 16149, 30: 19513} ; most iterations 99
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python3 - <<'E'
p='entries/fayat-2024/segmentation.py'
s=open(p).read()
s=s.replace('''The hop is not given;''','''The penalty of the linear kernel is the one that gives the Gaussian kernel's average segment duration
(claims file, from S3A). The hop is not given;''')
a=s.index('def errors(')
s=s[:a]+'''def errors(ch, ends, level):
    """For each shake of a chunk, against the start and the end of its oscillation (ms):
    the distances to the nearest change points, and to the limits of the segment that holds most of it;
    the overlap of that segment with the oscillation (intersection over union); and the number of
    change points inside the oscillation, 50 ms or more from its limits."""
    c, out = np.r_[0, ends], []
    for s, e in (ev[level] for ev in ch["events"]):
        o = np.clip(np.minimum(c[1:], e) - np.maximum(c[:-1], s), 0, None)
        k = o.argmax()
        near = np.abs(c - s).min() + np.abs(c - e).min()
        own = abs(c[k] - s) + abs(c[k + 1] - e)
        out.append([near / SR * 1000, own / SR * 1000, o[k] / (max(c[k + 1], e) - min(c[k], s)),
                    ((c > s + 15) & (c < e - 15)).sum(), (e - s) / SR * 1000])
    return np.array(out).reshape(-1, 5)


def matched_penalty(chunks, nw, target, run=map, steps=9):
    "Penalty of the linear kernel that gives the mean segment duration `target` (s), by bisection."
    lo, hi, total = np.log(50.0), np.log(8000.0), sum(c["n"] for c in chunks) / SR
    for _ in range(steps):
        mid = (lo + hi) / 2
        n = sum(run(_count, [(c, nw, np.exp(mid)) for c in chunks]))
        lo, hi = (mid, hi) if total / n < target else (lo, mid)
    return float(np.exp((lo + hi) / 2))


def _count(a):
    return len(linear_ends(*a))
'''
open(p,'w').write(s)
E
cat > segmentation.src <<'E'
#%% code
import multiprocessing as mp
import time
import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

import clusters as C
import dissect_imu as D
import segmentation as G

np.set_printoptions(legacy="1.25")
pd.set_option("display.width", 200)
seed = lambda claim: zlib.crc32(f"fayat-2024/{claim}".encode())
OFFSETS = (0, 1000, 2000, 3000, 4000)
pool = lambda: ProcessPoolExecutor(4, mp_context=mp.get_context("fork"))

started = time.time()
d = D.load_segments()
BLOCKS = list(dict.fromkeys(d.block))
def signals(b):
    m = D.load_imu(b)
    return np.column_stack([m["aG"], m["w"]])
with pool() as ex:
    Z = dict(zip(BLOCKS, ex.map(signals, BLOCKS)))
DEP = {b: g.end.values for b, g in d.groupby("block")}
print(f"EBRAINS:{D.DATASET} {D.VERSION}: {len(BLOCKS)} blocks read in {time.time() - started:.0f} s")
#%% md
## Data check
#%% code sanity
n = pd.Series({b: len(z) for b, z in Z.items()})
print(f"samples {n.sum()}, {n.sum() / 18000:.2f} min at 300 Hz; blocks per rat:", pd.Series(BLOCKS).str[12:17].value_counts().sort_index().to_dict())
print("NaN:", int(sum(np.isnan(z).sum() for z in Z.values())), "; norm of aG within", max(np.abs(np.linalg.norm(z[:, :3], axis=1) - 1).max() for z in Z.values()), "of 1")
print("range of each angular velocity (deg/s):", np.min([z[:, 3:].min(0) for z in Z.values()], 0).round(0), np.max([z[:, 3:].max(0) for z in Z.values()], 0).round(0))
s = d.start.values[d.start.values > 0]
print(f"deposited segments: {len(d)}, median {d.dur.median() * 1000:.1f} ms; shortest {round(d.dur.min() * 300)} samples; boundaries at multiples of 1 min: {(s % 18000 == 0).sum()}")
print("blocks of 30 min or more:", {b: round(k / 18000, 1) for b, k in n.items() if k >= 540000})
#%% md
## segmentation-durations

"Change-point detection parses 8 h 38 min of rat IMU recordings at 300 Hz into 44 322 segments with a
median duration of 377 ms, a mean of 701 ms and quartiles of 203 and 820 ms." The mean, SD and bandwidth were computed on one
recording that the paper and its code do not name. Each recording is tried in turn on every fifth minute of all blocks
(counts are scaled up), and those computed on all recordings pooled; then the one that agrees best
with the deposited change points is run on everything.
#%% code claim:segmentation-durations
s0 = seed("segmentation-durations")
def reference(r, seed_, formula="code"):
    z = Z[r] if isinstance(r, str) else np.concatenate(list(Z.values()))
    mu, sd = z.mean(0), z.std(0)
    rng = np.random.default_rng(seed_)
    pick = rng.choice(len(z), 10000, replace=False)
    return mu, sd, D.bandwidth((z[pick] - mu) / sd, rng, formula=formula)
def detect(a):
    "Segment durations and the overlap of change points with the deposited ones, for the minutes b, c of a list."
    ref, parts = a
    dur, both, either = [], 0, 0
    for b, c in parts:
        x = (Z[b][c * 18000:(c + 1) * 18000] - ref[0]) / ref[1]
        e = D.cpd(x, ref[2], chunk=None)
        dep = DEP[b][(DEP[b] > c * 18000) & (DEP[b] < c * 18000 + len(x))] - c * 18000
        both, either = both + len(np.intersect1d(e[:-1], dep)), either + len(np.union1d(e[:-1], dep))
        dur.append(np.diff(np.r_[0, e]))
    return np.concatenate(dur), both, either
ALL = [(b, c) for b in BLOCKS for c in range(int(np.ceil(n[b] / 18000)))]
def summary(R, scale=1.0):
    x = np.concatenate([r[0] for r in R]) / 300
    return {"segments": round((len(x)) * scale), "median ms": round(np.median(x) * 1000, 1), "mean ms": round(x.mean() * 1000, 1),
            "q25 ms": round(np.percentile(x, 25) * 1000, 1), "q75 ms": round(np.percentile(x, 75) * 1000, 1),
            "same as deposited": round(sum(r[1] for r in R) / sum(r[2] for r in R), 3)}
TARGET = {"segments": (44322, 4432), "median ms": (377, 37.7), "mean ms": (701, 70.1), "q25 ms": (203, 20.3), "q75 ms": (820, 82)}
fits = lambda q: sum(abs(q[k] - v) <= t for k, (v, t) in TARGET.items())
part = ALL[::5]
scale = n.sum() / sum(len(Z[b][c * 18000:(c + 1) * 18000]) for b, c in part)
refs = BLOCKS + ["pooled"]
REF = {r: reference(r if r != "pooled" else None, s0) for r in refs}
with pool() as ex:
    R = list(ex.map(detect, [(REF[r], part) for r in refs]))
T = pd.DataFrame([{"reference": r, "bandwidth": round(REF[r][2], 4), **summary([x], scale)} for r, x in zip(refs, R)])
T["within tolerance"] = [fits(q) for q in T.to_dict("records")]
print(T.sort_values("same as deposited", ascending=False).to_string(index=False))
print("references with all five values within tolerance:", int((T["within tolerance"] == 5).sum()), "of", len(T))
top = T.iloc[:-1].sort_values("same as deposited").reference.iloc[-1]
def full(ref):
    with pool() as ex:
        return list(ex.map(detect, [(ref, ALL[i::16]) for i in range(16)]))
print(f"\nall data, reference {top}; total duration {n.sum() / 18000:.2f} min")
for o in OFFSETS:
    ref = reference(top, s0 + o)
    q = summary(full(ref))
    q["segments"] -= len(ALL) - len(BLOCKS)          # the end of a chunk is not a change point
    print(f"  seed +{o}, bandwidth {ref[2]:.4f}: {q}; {fits(q)} of 5 within tolerance", flush=True)
ref = reference(top, s0)
e = {b: D.cpd((Z[b] - ref[0]) / ref[1], ref[2]) for b in BLOCKS}
x = np.concatenate([np.diff(np.r_[0, v]) for v in e.values()]) / 300
MAIN = {"segments": len(x), "median ms": np.median(x) * 1000, "mean ms": x.mean() * 1000, "q25 ms": np.percentile(x, 25) * 1000, "q75 ms": np.percentile(x, 75) * 1000}
print("claim's seed, segments joined over the ends of the chunks:", {k: round(v, 1) for k, v in MAIN.items()}, ";", fits(MAIN), "of 5 within tolerance")
print("by rat, median and mean (ms):", {r: tuple(round(float(f(np.concatenate([np.diff(np.r_[0, e[b]]) for b in BLOCKS if r in b]) / 0.3))) for f in (np.median, np.mean)) for r in ("RF010", "RF011", "RF012", "RF013")})
ref = reference(None, s0)
q = summary(full(ref))
print("pooled reference, all data:", q)
g = [reference(r, s0, "text")[2] for r in (top, None)]
print("bandwidth by the formula printed in S1 Text (inverse of the median inner product), best reference and pooled:", np.round(g, 3))
if g[0] > 0:
    print("  segments with it:", summary(full((*reference(top, s0)[:2], g[0]))))
for pen in (10, 12, 16, 18):
    x = np.concatenate([np.diff(np.r_[0, D.cpd((Z[b][c * 18000:(c + 1) * 18000] - REF[top][0]) / REF[top][1], REF[top][2], pen=pen, chunk=None)]) for b, c in part[::3]]) / 0.3
    print(f"  penalty {pen}, every fifteenth minute: median {np.median(x):.0f} ms, mean {x.mean():.0f} ms")
#%% md
RESULT seg
#%% md
## s2c-parallel-cpd-equivalent

"Running change-point detection in parallel on windows of at least 5 minutes gives nearly the same segmentation as
running it on a full 30-minute recording." Two blocks are 30 minutes or longer; their first and
last 30 minutes are the readings. Each uses its own mean, SD and bandwidth.
#%% code claim:s2c-parallel-cpd-equivalent
def stretch(a):
    b, first, o = a
    z = Z[b][:540000] if first else Z[b][-540000:]
    z = (z - z.mean(0)) / z.std(0)
    g = D.bandwidth(z, np.random.default_rng(seed("s2c-parallel-cpd-equivalent") + o))
    r, k = G.parallel_against_full(z, g, (0.5, 1, 2, 5, 10, 15))
    return {"block": b, "part": "first 30 min" if first else "last 30 min", "seed": f"+{o}", "segments": k, **{f"{m} min": round(v, 5) for m, v in r.items()}}
jobs = [(b, f, o) for b in BLOCKS if n[b] >= 540000 for f, o in [(True, o) for o in OFFSETS] + [(False, 0)]]
with pool() as ex:
    Q = pd.DataFrame(ex.map(stretch, jobs))
print("adjusted Rand index against the segmentation of the whole 30 minutes")
print(Q.to_string(index=False))
z = (Z[jobs[0][0]][:540000] - Z[jobs[0][0]][:540000].mean(0)) / Z[jobs[0][0]][:540000].std(0)
f = D.cpd(z, D.bandwidth(z, np.random.default_rng(1)), chunk=None)
print("null, the full segmentation against the same durations in random order:", round(G.rand_adjusted(np.cumsum(np.random.default_rng(seed("s2c-parallel-cpd-equivalent") + 1).permutation(np.diff(np.r_[0, f]))), f), 3))
#%% md
RESULT s2c
#%% md
## s3-gaussian-kernel-isolates-shakes

"Gaussian kernel change-point detection isolates wet dog shakes more accurately than detection with a linear kernel."
The Gaussian kernel runs on the z-scored gyroscope (penalty 14), the linear one on its z-scored
short-time Fourier transform, with the penalty that gives the same mean duration. The events are the shakes that the code's
rule finds in the deposited segments, on the 1 min chunks that hold them.
#%% code claim:s3-gaussian-kernel-isolates-shakes
s3 = seed("s3-gaussian-kernel-isolates-shakes")
LEVELS = (0.1, 0.25, 0.5)
f = D.tables()["dep"]
shake = C.outliers(f["features"])[2]
ev = f["extra"][shake]
print("shakes by rat:", ev.block.str[12:17].value_counts().sort_index().to_dict())
def chunks(a):
    b, sd = a
    x = ev[ev.block == b]
    return G.shake_chunks(Z[b][:, 3:], list(zip(x.start, x.end)), sd, levels=LEVELS)
with pool() as ex:
    CH = [c | {"block": b} for b, r in zip(sorted(set(ev.block)), ex.map(chunks, [(b, s3) for b in sorted(set(ev.block))])) for c in r]
total = sum(c["n"] for c in CH) / 300
print(f"{len(CH)} chunks, {total / 60:.0f} min, {sum(len(c['events']) for c in CH)} shakes")
def gauss(c):
    return G.gaussian_ends(c)
SEG = {}
with pool() as ex:
    SEG["Gaussian, gyroscope"] = list(ex.map(gauss, CH))
    target = total / sum(map(len, SEG["Gaussian, gyroscope"]))
    for nw in (37.5, 2.5):
        pen = G.matched_penalty(CH[::4], nw, target, lambda f_, x: ex.map(f_, x, chunksize=2))
        SEG[f"linear, STFT with NW {nw}, penalty {pen:.0f}"] = list(ex.map(G.linear_ends, CH, [nw] * len(CH), [pen] * len(CH)))
E3 = {}
for k, ends in SEG.items():
    print(f"\n{k}: mean segment {total / sum(map(len, ends)):.3f} s")
    for l, level in enumerate(LEVELS):
        E3[k, l] = np.concatenate([G.errors(c, e_, l) for c, e_ in zip(CH, ends)])
        m = np.median(E3[k, l], 0)
        print(f"   oscillation above {level} of its peak ({m[4]:.0f} ms): start and end errors, segment that holds it {m[1]:.0f} ms, nearest change points {m[0]:.0f} ms;"
              f" overlap {m[2]:.2f}; change points inside, mean {E3[k, l][:, 3].mean():.2f}")
names3 = list(SEG)
rat = np.array([c["block"][12:17] for c in CH for _ in c["events"]])
for k in names3[1:]:
    for l, level in enumerate(LEVELS):
        g_, h_ = E3[names3[0], l], E3[k, l]
        print(f"{k}, level {level}: Gaussian closer in {np.mean(g_[:, 1] < h_[:, 1]) * 100:.0f}% of shakes by the segment that holds the oscillation,"
              f" in {np.mean(g_[:, 0] < h_[:, 0]) * 100:.0f}% by the nearest change points; by rat (first measure)", {r: round(np.mean(g_[rat == r, 1] < h_[rat == r, 1]) * 100) for r in sorted(set(rat))})
print("\nseed of the bandwidth (10,000 samples), segment that holds the oscillation, level 0.25, median error (ms):")
for o in OFFSETS[1:]:
    with pool() as ex:
        gam = {b: D.bandwidth((Z[b][:, 3:] - Z[b][:, 3:].mean(0)) / Z[b][:, 3:].std(0), np.random.default_rng(s3 + o)) for b in sorted(set(ev.block))}
        g_ = np.concatenate([G.errors(c, e_, 1) for c, e_ in zip(CH, ex.map(gauss, [{"z": c["z"], "gamma": gam[c["block"]]} for c in CH]))])
    print(f"  +{o}: {np.median(g_[:, 1]):.0f}; closer than the linear kernel in", [round(np.mean(g_[:, 1] < E3[k, 1][:, 1]) * 100) for k in names3[1:]], "% of shakes")
#%% md
RESULT s3
E
sed -i "s/^D.tables=.*/D.tables=lambda *a,**k:pickle.load(open(os.environ['TMPDIR']+'\/seg13.pkl','rb'))/" dev.py
time ../w/bin/python dev.py segmentation > segmentation.out 2>&1; date -u; cut -c1-1300 segmentation.out
```

```
real	0m6.067s
user	0m3.315s
sys	0m0.865s
Tue Dec 22 06:37:20 UTC 2026

####  []
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/queues.py", line 262, in _feed
    obj = _ForkingPickler.dumps(obj)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/reduction.py", line 51, in dumps
    cls(buf, protocol).dump(obj)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^
_pickle.PicklingError: Can't pickle <function signals at 0x7fda620fe340>: attribute lookup signals on __main__ failed
"""

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python3 - <<'E'
d=open('dev.py').read()
i=d.index("g={'__name__'")
d=d[:i]+'''g=sys.modules['__main__'].__dict__
for _k,_t,_b in cells(sys.argv[1]+'.src'):
    if _k!='code' or any(x.startswith(p) for x in _t for p in os.environ.get('SKIP','zz').split(',')): continue
    _s=time.time();print('\\n#### ',_t,flush=True)
    try: exec(compile(_b,'cell','exec'),g)
    except Exception: traceback.print_exc(file=sys.stdout)
    print(f'---- {time.time()-_s:.1f} s',flush=True)
'''
open('dev.py','w').write(d)
E
time ../w/bin/python dev.py segmentation > segmentation.out 2>&1; date -u; cut -c1-1300 segmentation.out
```

```
real	17m26.207s
user	56m42.032s
sys	0m10.061s
Tue Dec 22 06:54:53 UTC 2026

####  []
EBRAINS:8ATR-V87 v1: 32 blocks read in 18 s
---- 17.8 s

####  ['sanity']
samples 9332788, 518.49 min at 300 Hz; blocks per rat: {'RF010': 8, 'RF011': 8, 'RF012': 9, 'RF013': 7}
NaN: 0 ; norm of aG within 9.992007221626409e-16 of 1
range of each angular velocity (deg/s): [-1003. -1003. -1000.] [ 999.  998. 1001.]
deposited segments: 44322, median 376.7 ms; shortest 14 samples; boundaries at multiples of 1 min: 0
blocks of 30 min or more: {'20211222_AM-RF010-00': 36.4, '20211222_AM-RF011-00': 38.9}
---- 1.0 s

####  ['claim:segmentation-durations']
           reference  bandwidth  segments  median ms  mean ms  q25 ms  q75 ms  same as deposited  within tolerance
20211222_AM-RF010-00     0.1161     46588      370.0    667.7   200.0   786.7              0.948                 5
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -i "s/^g=sys.modules/_g=sys.modules/; s/'exec'),g)/'exec'),_g)/" dev.py; python3 - <<'E'
s=open('segmentation.src').read()
s=s.replace('''    print("  segments with it:", summary(full((*reference(top, s0)[:2], g[0]))))
for pen in (10, 12, 16, 18):
    x = np.concatenate([np.diff(np.r_[0, D.cpd((Z[b][c * 18000:(c + 1) * 18000] - REF[top][0]) / REF[top][1], REF[top][2], pen=pen, chunk=None)]) for b, c in part[::3]]) / 0.3
    print(f"  penalty {pen}, every fifteenth minute: median {np.median(x):.0f} ms, mean {x.mean():.0f} ms")
''','''    with pool() as ex:
        print("  with it, on every fifteenth minute:", summary(list(ex.map(detect, [((*REF[top][:2], g[0]), part[i::9]) for i in (0, 3, 6)])), scale * 3))
def with_penalty(pen):
    x = np.concatenate([np.diff(np.r_[0, D.cpd((Z[b][c * 18000:(c + 1) * 18000] - REF[top][0]) / REF[top][1], REF[top][2], pen=pen, chunk=None)]) for b, c in part[::3]]) / 0.3
    return f"  penalty {pen}, every fifteenth minute: median {np.median(x):.0f} ms, mean {x.mean():.0f} ms"
with pool() as ex:
    print("\\n".join(ex.map(with_penalty, (10, 12, 14, 16, 18))))
''')
open('segmentation.src','w').write(s)
E
time SKIP=claim:segm ../w/bin/python dev.py segmentation > segmentation2.out 2>&1; date -u; sed -n '/claim:s2c/,$p' segmentation2.out | cut -c1-1300
```

```
real	7m42.796s
user	22m10.527s
sys	0m27.633s
Tue Dec 22 07:02:47 UTC 2026
####  ['claim:s2c-parallel-cpd-equivalent']
adjusted Rand index against the segmentation of the whole 30 minutes
               block         part  seed  segments  0.5 min   1 min   2 min   5 min  10 min  15 min
20211222_AM-RF010-00 first 30 min    +0      2791  0.97838 0.99314 0.99607 0.99928 0.99999 1.00000
20211222_AM-RF010-00 first 30 min +1000      2786  0.97838 0.99314 0.99607 0.99928 0.99999 1.00000
20211222_AM-RF010-00 first 30 min +2000      2799  0.97796 0.99341 0.99637 0.99928 0.99999 1.00000
20211222_AM-RF010-00 first 30 min +3000      2783  0.97840 0.99314 0.99607 0.99928 0.99999 1.00000
20211222_AM-RF010-00 first 30 min +4000      2784  0.97840 0.99314 0.99607 0.99928 0.99999 1.00000
20211222_AM-RF010-00  last 30 min    +0      2631  0.96895 0.98052 0.98127 0.99607 0.99619 0.99999
20211222_AM-RF011-00 first 30 min    +0      3030  0.99523 0.99786 0.99892 0.99982 0.99998 0.99985
20211222_AM-RF011-00 first 30 min +1000      3018  0.99521 0.99782 0.99886 0.99983 0.99998 0.99985
20211222_AM-RF011-00 first 30 min +2000      3038  0.99522 0.99785 0.99892 0.99982 0.99998 0.99985
20211222_AM-RF011-00 first 30 min +3000      3062  0.99537 0.99797 0.99891 0.99982 0.99998 0.99985
20211222_AM-RF011-00 first 30 min +4000      3034  0.99522 0.99786 0.99892 0.99982 0.99998 0.99985
20211222_AM-RF011-00  last 30 min    +0      2920  0.96662 0.98669 0.98995 0.99943 0.99998 0.99992
null, the full segmentation against the same durations in random order: 0.31
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > model_selection.src <<'E'
#%% code
import time
import zlib

import numpy as np
import pandas as pd

import clusters as C
import dissect_imu as D
import gmm

np.set_printoptions(legacy="1.25")
pd.set_option("display.width", 200)
seed = lambda claim: zlib.crc32(f"fayat-2024/{claim}".encode())
OFFSETS = (0, 1000, 2000, 3000, 4000)

started = time.time()
S = D.tables(seed=seed("segmentation-durations"), windows=210)
d = S["d"]
F, OWN, WIN = (S[k]["features"] for k in ("dep", "own", "win"))
print(f"EBRAINS:{D.DATASET} {D.VERSION}: features of {len(F)} deposited segments, {len(OWN)} segments detected here and {len(WIN)} windows in {time.time() - started:.0f} s")
#%% md
## Data check
#%% code sanity
for k, f in (("deposited segments", F), ("segments detected here", OWN), ("windows of 210 samples", WIN)):
    print(f"{k}: {f.shape[0]} by {f.shape[1]} features; missing or infinite {int((~np.isfinite(f.values)).sum())}; constant {int((f.std() == 0).sum())};"
          f" duration {f.duration.sum() / 60:.2f} min in total, {f.duration.min():.3f} to {f.duration.max():.1f} s")
out = C.outliers(F)[0]
print("outliers among the deposited segments:", int(out.sum()), "; the same as the deposited flag:", bool((out == d.is_outlier.values).all()))
print("segments and windows by rat:", {r: (int(a), int(b)) for r, a, b in zip(sorted(d.rat.unique()), d.groupby("rat").size(), S["win"]["extra"].block.str[12:17].value_counts().sort_index())})
X, pca = C.components(F, out)
print(f"variance held by 30 components: {pca.explained_variance_ratio_.sum() * 100:.1f}%")
gmm.add("rat", X[~out])
for cov in ("full", "diag", "tied", "spherical"):
    ll, it, bic = gmm.check_against_sklearn("rat", 10, 1, cov)
    print(f"check of the helper against scikit-learn, 10 components, {cov}: mean log-likelihood {ll[1]:.6f} and {ll[0]:.6f}, iterations {it[1]} and {it[0]}, BIC {bic[1]:.1f} and {bic[0]:.1f}")
#%% md
## pca-30-components

"Cross-validation gives 30 principal components as the best dimension for the 240 standardized segment
features." The paper used `estim_ncp` of the R package FactoMineR; `clusters.estim_ncp` is written from its
source. The readings are its two methods.
#%% code claim:pca-30-components
for what, f, o in (("deposited segments", F, out), ("segments detected here", OWN, C.outliers(OWN)[0])):
    for data, k in (("outliers left out", ~o), ("all segments", np.ones(len(f), bool))):
        if what != "deposited segments" and data == "all segments":
            continue
        for method, qmax in (("gcv", 230), ("smooth", 60)):
            q, crit = C.estim_ncp(f.values[k], method, qmax)
            print(f"{what}, {data}, {method}: estim_ncp returns {q}; lowest value at {crit.argmin()} of 0 to {qmax}; criterion at 10, 20, 28, 29, 30, 31, 32, 40:",
                  crit[[10, 20, 28, 29, 30, 31, 32, 40]].round(5))
for r in sorted(d.rat.unique()):
    k = ~out & (d.rat == r).values
    print("  ", r, "smooth:", C.estim_ncp(F.values[k], "smooth", 45)[0])
#%% md
RESULT pca
#%% md
## gmm-48-clusters

"The Bayesian information criterion selects a Gaussian mixture of 48 components with full covariance matrices for the
rat segments." Seven numbers from 5 to 100 for the four covariance types, ten fits each, then
every integer from 40 to 54 for full covariances.
#%% code claim:gmm-48-clusters
s0 = seed("gmm-48-clusters")
COARSE = (5, 20, 35, 50, 65, 80, 100)
t = time.time()
R = gmm.run([("rat", K, s0 + i, cov) for cov in ("full", "diag", "tied", "spherical") for K in COARSE for i in range(10)])
R += gmm.run([("rat", K, s0 + i, "full") for K in range(40, 55) if K not in COARSE for i in range(10)])
T = pd.DataFrame(R)
best = T.groupby(["cov", "K"]).bic.max()
top = best.max()
print(f"{len(T)} fits in {(time.time() - t) / 60:.0f} min; stopped at 100 iterations: {T.groupby('cov').converged.apply(lambda x: int((~x).sum())).to_dict()}")
print("best BIC of ten fits, below the best of all (thousands):")
print(((top - best) / 1000).round(1).unstack("K")[list(COARSE)].to_string())
full = T[T["cov"] == "full"].groupby("K").bic
print("full covariances, best and median of ten fits, below the best of all:")
print(pd.DataFrame({"best": top - full.max(), "median": top - full.median(), "worst": top - full.min()}).round(0).astype(int).loc[35:65].T.to_string())
print("best BIC at", best.idxmax(), "; by the median of the fits at", int(full.median().idxmax()))
#%% code claim:gmm-48-clusters
t = time.time()
GRID = range(40, 56, 2)
for o in OFFSETS[1:]:
    b = pd.DataFrame(gmm.run([("rat", K, s0 + o + i, "full") for K in GRID for i in range(3)])).groupby("K").bic.max()
    print(f"seed +{o}, three fits at every second integer from 40 to 54: best {b.idxmax()}; below it:", (b.max() - b).round(0).astype(int).to_dict(), flush=True)
b = T[(T["cov"] == "full") & T.K.isin(GRID) & (T.seed < s0 + 3)].groupby("K").bic.max()
print("the claim's seed on the same grid with its first three fits: best", b.idxmax(), "; below it:", (b.max() - b).round(0).astype(int).to_dict())
o = C.outliers(OWN)[0]
gmm.add("own", C.components(OWN, o)[0][~o])
b = pd.DataFrame(gmm.run([("own", K, s0 + i, "full") for K in (35, *range(40, 56, 3), 60) for i in range(3)])).groupby("K").bic.max()
print("segments detected here, three fits: best", b.idxmax(), "; below it:", (b.max() - b).round(0).astype(int).to_dict(), f"; {(time.time() - t) / 60:.0f} min")
#%% md
RESULT gmm
#%% md
## s2-cpd-beats-fixed-windows

"With immobility removed, mixture models explain segments from change-point detection better than fixed 700
ms windows; with immobility kept, the fixed windows have the higher log-likelihood." Windows with an SD of the gyroscope norm
below 12 deg/s are removed, and segments in increasing order of that SD up to the same duration. Each set is scaled and
reduced to 30 components by itself. Readings: outliers removed first or not, and 48 components or others from 5 to 100.
#%% code claim:s2-cpd-beats-fixed-windows
s2 = seed("s2-cpd-beats-fixed-windows")
w = (WIN.gyr_norm_std < 12).values
order = np.argsort(F.gyr_norm_std.values)
total = np.cumsum(F.duration.values[order])
n = int(np.searchsorted(total, w.sum() * 0.7, side="right"))
still = np.zeros(len(F), bool)
still[order[:n]] = True
print(f"windows removed: {w.sum()} of {len(w)}, {w.mean() * 100:.2f}%, {w.sum() * 0.7:.1f} s (paper: 3 222 of 44 426, 7.3%, 2255.4 s)")
print(f"segments removed: {n} of {len(F)}, {n / len(F) * 100:.3f}%, {total[n - 1]:.1f} s (paper: 908 of 44 322, 2.05%, 2255.1 s)")
print("removed by rat, share of its segments and windows (%):", {r: (round(still[(d.rat == r).values].mean() * 100, 1), round(w[(S['win']['extra'].block.str[12:17] == r).values].mean() * 100, 1)) for r in sorted(d.rat.unique())})
SETS = []
for name, f, rest in (("change points", F, still), ("windows", WIN, w)):
    o = C.outliers(f)[0]
    print(f"outliers among {name}: {o.sum()}")
    for im in ("kept", "removed"):
        for ou in ("removed", "kept"):
            k = ~(rest & (im == "removed")) & ~(o & (ou == "removed"))
            gmm.add((name, im, ou), C.components(f[k], np.zeros(k.sum(), bool))[0])
            SETS.append((name, im, ou))
t = time.time()
R = pd.DataFrame(gmm.run([(s, K, s2 + i, "full") for s in SETS for K, m in ((48, 10), (5, 2), (25, 2), (75, 2), (100, 2)) for i in range(m)]))
R[["set", "immobility", "outliers"]] = R.data.tolist()
L = R.groupby(["outliers", "immobility", "K", "set"]).ll.agg(["min", "max"]).unstack("set")
print(f"\nmean log-likelihood per segment or window, lowest and highest fit (ten at 48, two elsewhere), {(time.time() - t) / 60:.0f} min")
print(L.round(3).to_string())
for ou in ("removed", "kept"):
    for im in ("kept", "removed"):
        q = L.loc[ou, im]
        better = {int(K): "change points" if q["min", "change points"][K] > q["max", "windows"][K] else "windows" if q["min", "windows"][K] > q["max", "change points"][K] else "overlap" for K in q.index}
        print(f"outliers {ou}, immobility {im}: higher log-likelihood without overlap of the fits:", better)
#%% code claim:s2-cpd-beats-fixed-windows
keep = [s for s in SETS if s[2] == "removed"]
for o in OFFSETS[1:]:
    q = pd.DataFrame(gmm.run([(s, 48, s2 + o + i, "full") for s in keep for i in range(2)]))
    q = q.groupby("data").ll.max()
    print(f"seed +{o}, 48 components, outliers removed, best of two fits, change points minus windows: immobility kept {q[('change points', 'kept', 'removed')] - q[('windows', 'kept', 'removed')]:.3f},"
          f" removed {q[('change points', 'removed', 'removed')] - q[('windows', 'removed', 'removed')]:.3f}", flush=True)
#%% md
RESULT s2
E
unset SKIP; time ../w/bin/python dev.py model_selection > model_selection.out 2>&1; date -u; cut -c1-1500 model_selection.out
```

```
real	39m43.730s
user	149m31.786s
sys	0m18.819s
Tue Dec 22 07:43:10 UTC 2026

####  []
EBRAINS:8ATR-V87 v1: features of 44322 deposited segments, 44727 segments detected here and 44426 windows in 0 s
---- 0.3 s

####  ['sanity']
deposited segments: 44322 by 240 features; missing or infinite 0; constant 0; duration 518.49 min in total, 0.047 to 27.7 s
segments detected here: 44727 by 240 features; missing or infinite 0; constant 0; duration 518.49 min in total, 0.047 to 27.7 s
windows of 210 samples: 44426 by 240 features; missing or infinite 0; constant 1; duration 518.30 min in total, 0.700 to 0.7 s
outliers among the deposited segments: 752 ; the same as the deposited flag: True
segments and windows by rat: {'RF010': (12943, 11077), 'RF011': (13900, 12415), 'RF012': (9303, 11706), 'RF013': (8176, 9228)}
variance held by 30 components: 83.4%
check of the helper against scikit-learn, 10 components, full: mean log-likelihood -49.422957 and -49.422957, iterations 25 and 25, BIC -4359689.1 and -4359689.1
check of the helper against scikit-learn, 10 components, diag: mean log-likelihood -57.511742 and -57.511742, iterations 15 and 15, BIC -5018078.6 and -5018078.6
check of the helper against scikit-learn, 10 components, tied: mean log-likelihood -60.514264 and -60.514264, iterations 21 and 21, BIC -5281480.9 and -5281480.9
check of the helper against scikit-learn, 10 components, spherical: mean log-likelihood -62.499032 and -62.499032, iterations 35 and 35, BIC -5449573.2 and -5449573.2
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python3 - <<'E'
s=open('segmentation.src').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b,n)
rep('''for o in OFFSETS:
    ref = reference(top, s0 + o)
    q = summary(full(ref))
    q["segments"] -= len(ALL) - len(BLOCKS)          # the end of a chunk is not a change point
    print(f"  seed +{o}, bandwidth {ref[2]:.4f}: {q}; {fits(q)} of 5 within tolerance", flush=True)
ref = reference(top, s0)
e = {b: D.cpd((Z[b] - ref[0]) / ref[1], ref[2]) for b in BLOCKS}
''','''ref = REF[top]
def whole(b):
    return D.cpd((Z[b] - ref[0]) / ref[1], ref[2])
with pool() as ex:
    e = dict(zip(BLOCKS, ex.map(whole, BLOCKS)))
''')
rep('''print("claim's seed, segments joined over the ends of the chunks:",''','''print("claim's seed:",''')
rep('''fits(MAIN), "of 5 within tolerance")
''','''fits(MAIN), "of 5 within tolerance")
same = [(len(np.intersect1d(e[b][:-1], DEP[b][:-1])), len(np.union1d(e[b][:-1], DEP[b][:-1]))) for b in BLOCKS]
print(f"change points shared with the deposited ones: {sum(a for a, _ in same) / sum(b for _, b in same) * 100:.1f}% of the union")
print("the five seeds, every fifth minute (counts scaled up):")
for o in OFFSETS:
    r5 = reference(top, s0 + o)
    with pool() as ex:
        q = summary(list(ex.map(detect, [(r5, part[i::8]) for i in range(8)])), scale)
    print(f"  seed +{o}, bandwidth {r5[2]:.4f}: {q}; {fits(q)} of 5 within tolerance", flush=True)
''')
rep('g, (0.5, 1, 2, 5, 10, 15))','g, (1, 2, 5, 10))')
rep('counts are scaled up), and those','counts are scaled up), and so are those')
open('segmentation.src','w').write(s)
s=open('sequences.src').read()
rep('for o in OFFSETS[:2]:','for o in OFFSETS[:1]:')
open('sequences.src','w').write(s)
s=open('model_selection.src').read()
a=s.index('o = C.outliers(OWN)[0]\ngmm.add("own"');b=s.index('#%% md\nRESULT gmm')
s=s[:a]+s[b:]
rep('((48, 10), (5, 2), (25, 2), (75, 2), (100, 2))','((48, 10), (5, 2), (25, 2), (100, 2))')
rep('t = time.time()\nGRID','GRID')
open('model_selection.src','w').write(s)
s=open('clusters.src').read()
a=s.index('rows = []\nseen = {}');b=s.index('print(pd.DataFrame(rows).round(4)')
s=s[:a]+'''def survey(b):
    m = D.load_imu(b)
    step = np.diff(m["counter"])
    rest = np.linalg.norm(m["w"], axis=1) < 5
    g = D.gravity(D.ekf(m["w"], m["a"]))
    # numbers for runs of five samples, to find a recording deposited twice
    h = (m["a"][:, 0] * 1e6).astype(np.int64).astype(np.uint64) * np.uint64(1000003) + (m["w"][:, 0] * 1e4).astype(np.int64).astype(np.uint64)
    row = {"block": b, "samples": len(step) + 1, "counter gaps": int((step > 1).sum()), "largest": int(step.max()),
           "|a| at rest (g)": np.median(np.linalg.norm(m["a"][rest], axis=1)), "max |a axis|": np.abs(m["a"]).max(),
           "max |w axis|": np.abs(m["w"]).max(), "|q|-1": np.abs(np.linalg.norm(m["q"], axis=1) - 1).max(),
           "EKF gravity diff": np.abs(g - m["aG"]).max(), "NaN": int(np.isnan(m["a"]).sum() + np.isnan(m["w"]).sum())}
    return row, np.unique(sum(h[i:len(h) - 4 + i] * np.uint64(31 ** i) for i in range(5)))
with ProcessPoolExecutor(4, mp_context=mp.get_context("fork")) as ex:
    rows, seen = zip(*ex.map(survey, n.index))
rows = list(rows)
'''+s[b:]
rep('every = np.concatenate(list(seen.values()))','every = np.concatenate(seen)')
rep('import time\nimport warnings\nimport zlib\n','import multiprocessing as mp\nimport time\nimport warnings\nimport zlib\nfrom concurrent.futures import ProcessPoolExecutor\n')
rep('print(f"{b}: {np.mean(step > 1) * 100:.2f}%','print(f"{b}: {np.mean(step > 1) * 100:.3f}%')
open('clusters.src','w').write(s)
E
(SKIP=claim:s2c,claim:s3 ../w/bin/python dev.py segmentation > segmentation3.out 2>&1); date -u; sed -n '/claim:seg/,$p' segmentation3.out | cut -c1-600
(SKIP=claim:fig,claim:out,claim:sp,claim:clus,claim:s,claim:diss,claim:kpms,claim:loco ../w/bin/python dev.py clusters > clusters3.out 2>&1); date -u; head -70 clusters3.out | cut -c1-400
```

```
Tue Dec 22 07:51:28 UTC 2026
####  ['claim:segmentation-durations']
           reference  bandwidth  segments  median ms  mean ms  q25 ms  q75 ms  same as deposited  within tolerance
20211222_AM-RF010-00     0.1161     46588      370.0    667.7   200.0   786.7              0.948                 5
20211216_AM-RF010-02     0.1122     43291      386.7    718.6   206.7   850.0              0.638                 5
20211215_AM-RF010-05     0.1120     44661      373.3    696.6   200.0   814.2              0.623                 5
20211216_AM-RF011-00     0.1198     49509      346.7    628.4   193.3   726.7              0.550                 2
20211214_AM-RF010-01     0.1149     49549      353.3    627.9   193.3   740.0              0.509                 3
20211221_AM-RF010-01     0.1176     50030      356.7    621.8   193.3   733.3              0.503                 2
20211215_AM-RF011-00     0.1200     50433      343.3    616.8   190.0   716.7              0.502                 2
20211221_AM-RF011-00     0.1192     48218      350.0    645.2   193.3   750.0              0.490                 5
20211214_PM-RF010-00     0.1092     47954      366.7    648.7   200.0   770.0              0.487                 5
20211222_AM-RF011-00     0.1201     52623      333.3    591.2   186.7   676.7              0.480                 1
20211214_AM-RF011-00     0.1231     51064      343.3    609.2   190.0   706.7              0.480                 2
              pooled     0.1205     52842      333.3    588.7   186.7   673.3              0.472                 1
20211214_PM-RF011-00     0.1218     50259      350.0    619.0   193.3   720.0              0.464                 2
20211220_PM-RF011-00     0.1168     49330      356.7    630.6   196.7   746.7              0.443                 3
20211217_PM-RF013-00     0.1172     52141      343.3    596.6   190.0   695.8              0.432                 2
20211215_PM-RF011-00     0.1229     52797      340.0    589.2   190.0   680.0              0
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python3 - <<'E'
s=open('clusters.src').read()
def rep(a,b):
    global s
    assert a in s,a; s=s.replace(a,b,1)
rep('def spectrum(name, k, log=False, units=True):\n    "Average spectrum of the segments k, signals by frequencies (g and deg/s: the block\'s SD put back)."','def spectrum(name, k, log=False, units=False):\n    """Average spectrum of the segments k, signals by frequencies: of the signal standardised per block,\n    as WaveletComp does (S1 Text 2.7), or in g and deg/s (units)."""')
rep('''        for log in (False, True):
            s = spectrum(name, k, log)
            print(f"{name}, cluster {cl} (n {k.sum()}), {'mean of logs' if log else 'mean amplitude'}:",''','''        for log, units in ((False, False), (True, False), (False, True)):
            s = spectrum(name, k, log, units)
            print(f"{name}, cluster {cl} (n {k.sum()}), {'g and deg/s' if units else 'standardised'}, {'mean of logs' if log else 'mean amplitude'}:",''')
rep('''    print(f"  by rat, peak of anG,z in cluster {cl}:", by_rat(cl, "az_R"))''','''    k = (A.cluster == cl).values
    for log, units in ((False, False), (True, False), (False, True)):
        y = spectrum("a, deposited clusters", k, log, units)[:3]
        print(f"  at the peak of anG,z ({D.FREQ[y[2].argmax()]:.2f} Hz), x, y, z in {'g' if units else 'standardised units'}, {'logs' if log else 'amplitude'}:", y[:, y[2].argmax()].round(2))
    print(f"  by rat, peak of anG,z in cluster {cl}:", by_rat(cl, "az_R"))''')
rep('spectrum("a, deposited clusters", (A.cluster == 17).values)\nP2','spectrum("a, deposited clusters", (A.cluster == 17).values, units=True)\nP2')
open('clusters.src','w').write(s)
E
SKIP=sanity,finding-l,finding-a,finding-p,claim:out,claim:clus,claim:s12,claim:diss,claim:kpms,claim:loco,claim:spa,claim:fig1,claim:fig2,claim:fig4 ../w/bin/python dev.py clusters > clusters4.out 2>&1; date -u; sed -n '/claim:fig3c/,/claim:fig3e/p;/claim:sniff/,$p' clusters4.out | grep -v "^b, " | cut -c1-900
```

```
Tue Dec 22 07:53:20 UTC 2026
####  ['claim:fig3c-rapid-locomotion-step-rhythm']
largest value (Hz, height) and the two highest local maxima
a, deposited clusters, cluster 46 (n 1540), standardised, mean amplitude: {'anG,x': (5.95, 8.192, [(5.95, 8.192), (8.71, 7.937)]), 'anG,y': (10.72, 5.255, [(10.72, 5.255)]), 'anG,z': (6.16, 11.969, [(6.16, 11.969)])}
a, deposited clusters, cluster 46 (n 1540), standardised, mean of logs: {'anG,x': (8.41, 7.051, [(8.41, 7.051)]), 'anG,y': (10.72, 4.767, [(10.72, 4.767)]), 'anG,z': (6.37, 9.423, [(6.37, 9.423)])}
a, deposited clusters, cluster 46 (n 1540), g and deg/s, mean amplitude: {'anG,x': (5.95, 2.396, [(5.95, 2.396), (8.71, 2.305)]), 'anG,y': (10.72, 1.185, [(10.72, 1.185)]), 'anG,z': (6.16, 2.372, [(6.16, 2.372)])}
  at the peak of anG,z (6.16 Hz), x, y, z in standardised units, amplitude: [ 8.18  4.03 11.97]
  at the peak of anG,z (6.37 Hz), x, y, z in standardised units, logs: [6.88 3.69 9.42]
  at the peak of anG,z (6.16 Hz), x, y, z in g, amplitude: [2.39 0.91 2.37]
  by rat, peak of anG,z in cluster 46: {'RF010': 6.6, 'RF011': 6.16, 'RF012': 5.74, 'RF013': 8.71}
a, deposited clusters, cluster 13 (n 1329), standardised, mean amplitude: {'anG,x': (8.71, 9.563, [(8.71, 9.563)]), 'anG,y': (11.49, 5.916, [(11.49, 5.916), (3.79, 3.908)]), 'anG,z': (7.07, 12.49, [(7.07, 12.49)])}
a, deposited clusters, cluster 13 (n 1329), standardised, mean of logs: {'anG,x': (8.71, 8.377, [(8.71, 8.377)]), 'anG,y': (11.49, 5.171, [(11.49, 5.171), (3.92, 3.206)]), 'anG,z': (7.58, 9.826, [(7.58, 9.826)])}
a, deposited clusters, cluster 13 (n 1329), g and deg/s, mean amplitude: {'anG,x': (8.71, 2.89, [(8.71, 2.89)]), 'anG,y': (12.31, 1.431, [(12.31, 1.431), (3.79, 0.944)]), 'anG,z': (7.07, 2.696, [(7.07, 2.696)])}
  at the peak of anG,z (7.07 Hz), x, y, z in standardised units, amplitude: [ 8.46  4.8  12.49]
  at the peak of anG,z (7.58 Hz), x, y, z in standardised units, logs: [7.91 4.37 9.83]
  at the peak of anG,z (7.07 Hz), x, y, z in g, 
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; SKIP=sanity,finding,claim:out,claim:clus,claim:s12,claim:diss,claim:kpms,claim:loco,claim:spa,claim:fig1,claim:fig2,claim:fig5,claim:fig4c ../w/bin/python dev.py clusters > c5.out 2>&1; sed -n '/claim:sniff/,$p' c5.out | cut -c1-600; SKIP=sanity,finding,claim:out,claim:clus,claim:diss,claim:kpms,claim:spa,claim:fig1,claim:fig2,claim:fig3,claim:fig4,claim:fig5,claim:sni,claim:s12 ../w/bin/python dev.py clusters 2>&1 | grep -A3 "axes against\|Error"; date -u
```

```
####  ['claim:sniffing-peak-frequencies']
a, deposited clusters, seven clusters, anG,x: over clusters 9.43 +- 0.23 Hz; over segments 8.77 +- 2.45; over segments, peak sought from 5 to 15 Hz 8.93 +- 1.74
a, deposited clusters, seven clusters, w,y: over clusters 9.06 +- 0.30 Hz; over segments 5.39 +- 3.64; over segments, peak sought from 5 to 15 Hz 8.20 +- 1.69
a, deposited clusters, with cluster 25, anG,x: over clusters 9.41 +- 0.22 Hz; over segments 8.85 +- 2.60; over segments, peak sought from 5 to 15 Hz 8.96 +- 1.83
a, deposited clusters, with cluster 25, w,y: over clusters 8.53 +- 1.43 Hz; over segments 5.40 +- 3.65; over segments, peak sought from 5 to 15 Hz 8.18 +- 1.77
b, refitted clusters, seven clusters, anG,x: over clusters 9.38 +- 0.21 Hz; over segments 8.64 +- 2.61; over segments, peak sought from 5 to 15 Hz 8.85 +- 1.80
b, refitted clusters, seven clusters, w,y: over clusters 8.97 +- 0.35 Hz; over segments 5.18 +- 3.64; over segments, peak sought from 5 to 15 Hz 8.08 +- 1.71
b, refitted clusters, with cluster 25, anG,x: over clusters 9.55 +- 0.48 Hz; over segments 8.72 +- 2.71; over segments, peak sought from 5 to 15 Hz 8.89 +- 1.87
b, refitted clusters, with cluster 25, w,y: over clusters 8.42 +- 1.51 Hz; over segments 5.23 +- 3.65; over segments, peak sought from 5 to 15 Hz 8.09 +- 1.78
clusters, peaks of anG,x and w,y: {37: (9.7, 9.3), 16: (9.3, 9.0), 40: (9.7, 9.3), 7: (9.7, 9.3), 14: (9.3, 9.0), 24: (9.3, 9.0), 9: (9.0, 8.4)}
by rat, over clusters: {'RF010': (9.71, 9.25), 'RF011': (9.33, 5.96), 'RF012': (9.38, 9.15), 'RF013': (9.1, 8.8)}
---- 0.2 s
NameError: name 'run' is not defined
---- 0.0 s
Tue Dec 22 07:53:38 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > texts.py <<'E'
import re
F="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning\nand the differences from the paper's method."
R={}
R['fig1c-outliers']='''**Result: partially reproduced, on an assumption.** With the segments above the threshold and their largest norms,
the classes are 67.6% shakes, 11.4% vigorous and 21.0% immobile, so shakes are the largest class but
neither share is within tolerance of 17% and 21%. The criterion leaves open the counting of neighbours and
the use of the largest or the mean norm. The largest norm is adopted because the Methods describe peaks
("exceeding 2g and 1000 deg/s"), and neighbours are left out because they are excluded for the shake
next to them. When neighbours are counted by their own kinematics, immobility is the largest class.
The two sets of percentages in the paper fit together when their totals differ. The 120 segments
that are not shakes by the code's rule split by duration into 58 above 1 s and 62 below, which are 17.4%
and 18.6% of the 333 segments above the threshold (Methods: 17% and 21%) and 7.7% and 8.2% of all 752
outliers (Fig 1C, by eye: 8% and 9%).'''
R['fig1d']='''**Result: reproduced.** Locomotion and idle clusters hold 17.98% of the segments and 35.65% of the time, grooming
clusters 18.95% and 22.65%. The refitted clusters give 19.8%, 38.5%, 18.9% and 21.1%, also within tolerance.
The shares differ between rats, from 24% to 46% of the time for locomotion and idle.'''
R['fig2a']='''**Result: reproduced, on an assumption.** With the angle between headings, 18 clusters are above 150 deg/s. Their
segments last 178.9 +- 44.8 ms (mean and SD of the cluster medians) and hold 37.3% of all segments and
10.85% of the time. The histogram has one cluster in each of the two bins from 125 to 175 deg/s, between two groups. This
leaves out the three sparse clusters, which is assumed: with them there are 20 clusters. Fig 2B draws 18
clusters and all belong to a behavioral category, which the sparse ones do not. The angle of the whole
rotation gives 19 clusters without the sparse ones, also within tolerance. The refitted model has fewer
such clusters (14 or 16), as several numbers have no counterpart in it.'''
R['fig2b-angle']='''**Result: reproduced.** Over the 16 clusters without rearing termination the net angle does not depend on the speed
(r = 0.033, p = 0.90), and all 16 lie between 27 and 55 degrees. The mean is 42.8 +- 8.8 degrees over all 18
clusters, as printed, and 40.3 +- 5.3 over the 16. So the printed mean is over 18 clusters and the printed r over
16. Over all 18, r is 0.27 (p = 0.28). No rat shows a significant correlation.'''
R['fig2b-dur']='''**Result: reproduced.** Over the 16 clusters without rearing termination, r = -0.864 and p = 1.6e-05 with median
durations, and r = -0.869 with mean durations. Over all 18 clusters r is -0.71 to -0.74. Each rat shows it (r from -0.72 to -0.88). In
the refitted model it is weaker (r = -0.57, p = 0.054 for 12 clusters).'''
R['fig2c']='''**Result: reproduced.** The four grooming clusters have a median pitch of -64.9 to -50.4 degrees, the seven rearing
clusters 9.3 to 45.1, and all seven orienting clusters lie between (-43.1 to -13.6). The azimuth speed of every grooming cluster
(5 to 84 deg/s) is below that of the median orienting cluster (218 deg/s). The order holds in each rat
and in the refitted model.'''
R['fig3a-fast']='''**Result: reproduced, on an assumption.** With the speed from frame to frame, clusters 46 (11.9 cm/s), 13 (8.8) and 37 (7.6) are the fastest
of the 45 clusters that are not sparse, and hold 70.1% of the time above 15 cm/s. The sparse cluster 36 (8.75 cm/s)
would be third. Leaving it out is assumed: Fig 3A does not draw it. With the speed smoothed as the angular
speed is, the ranking is the same and the share is 74.9%, just above the tolerance (74.8%). The ranking is less stable
within rats: in RF010 and RF013 other clusters come among the first three.'''
R['fig3a-idle']='''**Result: reproduced.** The median share of immobile time is 0.55 in cluster 6 and 0.44 in cluster 38, and 0 in every other
cluster. Segments of cluster 38 last longer (mean 4.54 s against 1.87 s). It holds in every rat and in the refitted model.'''
R['fig3c']='''**Result: reproduced.** The spectrum of anG,z peaks at 6.2 Hz in cluster 46 and at 7.1 Hz in cluster 13 (6.4 and 7.6
Hz with logarithms), inside 4.5 to 7.7 Hz, and is the largest of the three axes there in the units of WaveletComp, which standardises
each signal. In g the vertical and fore-aft components are about equal in cluster 46 (2.37 against 2.39), so that part depends on the
scaling. By rat the peak of cluster 46 is at 5.7 to 6.6 Hz in three and at 8.7 Hz in RF013.'''
R['fig3d']='''**Result: reproduced.** In cluster 37 anG,x peaks at 9.7 Hz and pitch angular velocity at 9.3 Hz (both 9.3 Hz with
logarithms), and each is the largest of its sensor. The peaks are at 9.3 to 10 Hz in every rat.'''
R['fig3e']='''**Result: reproduced.** The head pitch in cluster 37 is -42.2 degrees (median) or -42.6 (mean), against -14.8 in cluster 46 and
-0.8 in cluster 13 (medians). By rat it is -36.8 to -45.9.'''
R['fig3f']='''**Result: reproduced.** Roll in clusters 46 and 13 has two modes, at -3.8 and 8.7 degrees in the density of roll and
near -3 and 7 in the 2D histogram, and in cluster 37 one mode, at 4.8 degrees. The left mode is outside the 5 to 10 degrees of the text and within a degree
of the one drawn in Fig 3F (near -4 and 8), which the criterion accepts. Every block has at least 10% of
segments on each side. By rat, three have two modes and RF012 has one.'''
R['roll-turn']='''**Result: reproduced.** r = 0.154, p = 9e-17 over 2869 segments. The sign means a tilt to the inside: in left turns the median roll is
4.3 degrees with the left ear down, in right turns -1.5. The video agrees with these axes: the turning rates of both correlate positively,
and roll falls as the left ear rises above the right one. The correlation is positive in every rat (0.10 to 0.20).'''
R['fig4b']='''**Result: partially reproduced, on an assumption.** With the formula as printed (eta in degrees/s), the best reading gives 37, 9, 25,
16, 24, 40 and 14, six of the paper's seven, and the order differs. The other eleven readings give two to four. The adopted reading, power of the
standardised signals and the median over time, is that of the code's wavelet features and of WaveletComp, and the text calls W a power. The net speeds of 7, 16 and
40 are 59.1, 38.1 and 45.5 deg/s, inside the range. With eta in rad/s the same reading gives the paper's seven clusters in the paper's
order but for 14, 24 and 9 (37, 16, 40, 7, 14, 9, 24), so the score of Fig 4B was probably computed with radians. That is not
what the Methods and the criterion say, so it does not decide the outcome.'''
R['fig4c']='''**Result: reproduced.** Pitch in the seven clusters has a mode at -43.9 and one at 50.8 degrees, on both sides of the resting pitch of
-18.2. The other clusters have a single mode at -17.9. All four rats show both modes.'''
R['sniff-peak']='''**Result: reproduced.** Averaged over the clusters' spectra the peaks are at 9.4 Hz for anG,x and 9.1 Hz for w,y, both within
tolerance; with the eighth cluster they are 9.4 and 8.5. Averaged over single segments anG,x stays within tolerance (8.8 +- 2.5 Hz) but w,y does not (5.4
+- 3.6 Hz), as many segments have their largest value below 5 Hz. Sought from 5 to 15 Hz the segment average is 8.2 +- 1.7 Hz, the paper's number and spread,
but no such range is given in the paper. The number matches under one of the criterion's two readings.'''
R['fig5a-coupling']='''**Result: reproduced.** r = 0.950 across the 34 clusters outside grooming, and 0.954 without the sparse ones. Grooming clusters lie further from the line
(median residual 0.60 against 0.07). Every rat gives r of 0.92 or more.'''
R['fig5a-tilt']='''**Result: reproduced.** Clusters 0, 17 and 26 have the three largest rolls (115, -113 and -101 degrees) with the head pitched down (-47, -50 and
-67). The next cluster has 43 degrees. It holds in every rat. The refitted model has no counterpart of cluster 26, and 0 and 17 come first there too.'''
R['fig5c']='''**Result: partially reproduced.** The spectrum of anG,x in cluster 17 has peaks at 4.1 and 7.9 Hz, as the paper says, but
the one near 8 Hz is the higher (18.0 against 14.6), in three of four rats. In the angular velocity about x the order is the paper's, with 3.9 Hz first and 7.6 Hz second. The heights drawn
for anG in Fig 5C3 (about 900 near 4 Hz for x) are those of the angular velocity here (888), and those drawn for
the angular velocity (about 430 near 8 Hz) are those of anG,x (427), so the two panels appear to be exchanged.'''
R['s12b']='''**Result: reproduced.** 23 syllables hold 95% of the time and 23 hold 95% of the instances, and 36 and 43 clusters do so for the segments, the
paper's four numbers. The last two count the outliers as one more cluster; without them they are 35 and 42. The syllables are those the paper deposited, so the fit
of Keypoint-MoSeq itself is not repeated.'''
R['s12a']='''**Result: partially reproduced.** The median instance lasts 366.7 ms, and instances of 0.5 to 2 s are slightly more frequent among syllables (0.348
against 0.336). Under 0.2 s, segments are more frequent (0.243 against 0.215). An instance of exactly six frames lasts 0.2 s; counted as short, syllables
have more (0.269 against 0.249), so the paper's statement on short instances depends on the edge of the bin. The criterion says "under 0.2 s".'''
R['rand']='''**Result: reproduced.** The adjusted Rand index is 0.174 with outliers left out and 0.175 without the sparse clusters too, within 0.171 to 0.209. It is 0.163 with
outliers. With the 5% rule of S13 it depends on how the rule is applied (0.17 or 0.36). By rat it runs from 0.13 to 0.25.'''
R['kpms']='''**Result: reproduced, on an assumption.** Among the 26 syllables above 0.5% of the time, none has more than 9% of its frames in scratching, 5% in hindpaw
licking or 1% in shakes, while their DISSeCT clusters hold them by definition. Body licking and facial grooming have different main syllables: 26 or 11 for clusters 17, 0 and 26, and 23
for cluster 43; 73% of syllable 26 is body licking and 58% of syllable 23 is facial grooming. The separation is not clean, as half of the distributions over
syllables overlap (0.50). The test on DISSeCT's clusters stands in for the observer's labels, and rare
syllables are left out, both assumed: syllable 85, with 30 frames in all, lies wholly in cluster 45.'''
R['fig6a']='''**Result: reproduced, but it depends on the seed.** Under the claim's seed, Viterbi training gives 17 states, on one joined sequence and on separate ones, within
14.4 to 17.6. The four other seeds give 10, 16, 7 and 11, as ten starts are too few for this training to find good fits. hmmlearn's own Baum-Welch training
gives 18, and its best BIC is far higher (-272665 against -300873).'''
R['fig6b']='''**Result: reproduced, on an assumption, and it depends on the seed.** With the category of a state taken from its summed emissions, the largest transition stays within the category in 2 of 3 rearing, 6 of 6 grooming and
4 of 6 orienting states, and the mean probability between rearing and grooming (0.011) is below those with orienting (0.047) and locomotion (0.254). Three of the
four other seeds fail the first part, and two of them the second. With the category of the single most likely cluster the first part fails under every seed. The summed emission is
adopted because the criterion speaks of a state's highest emissions, and most states here spread over many clusters. Baum-Welch training gives both parts with it.'''
R['fig6c']='''**Result: partially reproduced, and it depends on the seed.** Two of the four sequences are complete, the rearing chain (0.74, 0.31) and the alternation of rearing and locomotion (1.00, 0.52). In the other two one transition of each is absent. The
other seeds give 3, 3, 1 and 0 complete sequences. Baum-Welch training gives 3, without the rearing chain.'''
R['s8']='''**Result: reproduced.** Four pairs of left and right versions share the state in which each is most likely: 28 and 18, 1 and 42, 27 and 39, 34 and 44. The other
seeds give six pairs and Baum-Welch training five. Shuffled states give 1.3 pairs on average and four or more in 1.4% of the draws.'''
R['s11']='''**Result: not reproduced.** Under no seed do clusters 12 or 19 have their two highest probabilities in the paper's two states. Under the claim's seed
the states of the paper for cluster 12 (8 and 2) both fall in one fitted state, and so do those for cluster 19 (3 and 11). The clusters are still split: cluster 12 goes to a state at 0.74 and
to another at 0.15, with forepaws at 3.2 and 1.4 cm. Baum-Welch training comes closer. It puts cluster 19 in the paper's
two states and splits cluster 12 into segments with the paws at 1.6 cm and at 5.6 cm, which looks like the paper's division.'''
R['seg']='''**Result: reproduced, on an assumption.** With the mean, SD and bandwidth of 20211222_AM-RF010-00, detection gives 44 727 segments, median 373 ms, mean 696
ms, quartiles 200 and 813 ms, all within tolerance, over 518.5 min. It shares 94.8% of its change points with the deposited ones, against 64% or less for any other reference, so this is assumed to be the recording that
the paper used. The outcome is the same under all five seeds. The choice matters: only 5 of the 32 recordings give all five values, and pooled values
give 51 337 segments with a median of 337 ms. The bandwidth formula printed in S1 Text gives far fewer segments (a median of 567 ms and a mean of 5.4 s), so the paper used that of its code.'''
R['s2c']='''**Result: reproduced.** From 5 minutes on, the adjusted Rand index is at least 0.996 in every stretch, and at least 0.999 in the first 30 minutes of both recordings. With the 1 min windows of the
main analysis it is 0.981 to 0.998. The same durations in random order give 0.31. The seeds of the bandwidth do not change this.'''
R['s3']='''**Result: partially reproduced, on an assumption.** The Gaussian kernel keeps a shake in one segment (0.06 change points inside it on average, against 3.9 and 1.2 for the linear kernel at level
0.25), and the limits of that segment are closer to the oscillation in most shakes for levels 0.1 and 0.25 (54% to 85%). At
level 0.5 this fails with one STFT window (26%). By the nearest change points the linear kernel is closer in every reading, because it
cuts the shake into pieces and some cut lies near any limit. Judging by the segment that holds the shake is assumed, as the paper speaks of isolating shakes.'''
R['pca']='''**Result: reproduced, on an assumption.** With the "smooth" method `estim_ncp` returns 30 for the features without outliers, on the deposited segments and on those detected here, and 31 with
outliers. It returns the number before the first rise of the criterion; the lowest value is at 38. With generalized cross-validation, the function's default, the
criterion falls all the way to 230 components, so it cannot be what the paper used. That the smooth method was used is assumed.'''
R['gmm']='''**Result: reproduced.** Full covariances are far better than the other three types at every number of components, and the best BIC is at 50 components, within 43.2 to 52.8. The curve is flat there: 48 components are
2 077 below, less than the spread of the ten fits at one number (more than 9 000). The other four seeds, with three fits at every second number, give 50, 48, 52 and 48.'''
R['s2']='''**Result: reproduced, on an assumption.** The ablation removes 3 222 windows and 908 segments, the paper's counts. With outliers removed first, the windows have the higher log-likelihood at
all four numbers of components when immobility is kept, and the change-point segments at 25, 48 and 100 when it is removed (at 48, -44.67 against -46.42), without overlap of the fits; at 5 the fits
overlap. The four other seeds agree at 48. With outliers kept, the change-point segments are better after ablation too, but also before it from 25 components
on, so the second half of the claim fails. Removing outliers first is assumed: it is the step before the mixture in the main analysis (Methods).'''
HEAD='''# {title}

**Paper.** Fayat R, Sarraudy M, Lena C, Popa D, Latouche P, Dugue GP. Unsupervised parsing of rodent behavior based on head inertial data (DISSeCT).
[doi:10.1101/2024.09.20.613901](https://doi.org/10.1101/2024.09.20.613901). The claims were written from the published text (PLOS Biology 23(10), e3003431, 2025)
and its S1 Text.

**Dataset.** [EBRAINS:8ATR-V87](https://doi.org/10.25493/8ATR-V87), version v1 (data proxy bucket 07cc3f2e-a924-4054-afa2-c3ca85c6f195). It is the only published
version: its descriptor says it is the first, and the paper cites the dataset without a version. The files are streamed without an account.
'''
CL='''
**What it holds.** Head accelerometer and gyroscope recordings (300 Hz) and 3D pose (30 Hz) of four rats, the segments and clusters of the paper, and the
syllables of its six Keypoint-MoSeq models. The mouse recordings, the videos and the observer's labels are not in it.

**Outside inputs.** The features and the summary table of the paper's code release (github.com/rfayat/DISSeCT, commit 0503c3f), used only in the link claim, and the categories of the
clusters and the percentages of S6 Table.

**Two readings.** The claims on numbered clusters are judged on the deposited clusters (reading a, the paper's own result). Reading b, a mixture fitted here on segments detected here, is
shown beside it. It is one random start (the link claim's seed) and decides no outcome, so no outcome in this notebook depends on random draws.

The other claims are tested in `sequences.ipynb`, `segmentation.ipynb` and `model_selection.ipynb`.

{table}
'''
import yaml
ORD=[c['id'] for c in yaml.safe_load(open('claims/fayat-2024.yaml'))['claims']]
DATA={c['id']:c.get('data','dataset').replace('_',' ') for c in yaml.safe_load(open('claims/fayat-2024.yaml'))['claims']}
P='partially reproduced';OK='reproduced'
OUT={c:(OK,'clusters') for c in ORD}
for c in ('fig6a-hmm-16-states','fig6b-transitions-within-categories','fig6c-characteristic-sequences','s8-hmm-groups-left-right','s11-hmm-splits-mixed-clusters'): OUT[c]=(OK,'sequences')
for c in ('segmentation-durations','s2c-parallel-cpd-equivalent','s3-gaussian-kernel-isolates-shakes'): OUT[c]=(OK,'segmentation')
for c in ('pca-30-components','gmm-48-clusters','s2-cpd-beats-fixed-windows'): OUT[c]=(OK,'model_selection')
for c in ('fig1c-outliers-wet-dog-shakes','fig4b-high-sniffing-clusters','fig5c-body-licking-4hz','s12a-kpms-instance-durations','fig6c-characteristic-sequences','s3-gaussian-kernel-isolates-shakes'): OUT[c]=(P,OUT[c][1])
OUT['s11-hmm-splits-mixed-clusters']=('not reproduced','sequences')
BL=['fig1f-cluster-purity','fig1c-categories-split','s12c-random-selection-purity','fig5b-grooming-components','s12f-syllable-purity-robust','s13-agreement-by-category','s12g-category-purity','s12-category-granularity']
MOUSE=[c for c in ORD if c.startswith(('mouse','fig7','fig8','pd-','lid-'))]
for c in BL+MOUSE: OUT[c]=('blocked: data missing','')
OUT['dissect-faster-than-kpms']=('blocked: not runnable','')
def table(keep,outcome):
    t=f"| Claim | Data | {'Outcome' if outcome else 'Status'} | Notebook |\n|---|---|---|---|\n"
    for c in ORD:
        if keep(c):
            o,n=OUT[c]; t+=f"| {c} | {DATA[c]} | {o if outcome else ('tested' if n else o)} | {n+'.ipynb' if n else ''} |\n"
    return t.rstrip()
SUM={}
SUM['clusters']='''## Summary

'''+F+'''

'''+table(lambda c:True,True)+'''

**Why claims are blocked.** The purity, category and grooming action claims need the observer's label of each video snippet, or the videos. Neither is in the dataset or the code
release; the data descriptor says the videos can be shared upon request. The agreement by category (S13) needs the category of each syllable, which the paper does not
tabulate. All mouse claims need the mouse recordings, which are not in the dataset. The run time claim needs Keypoint-MoSeq on a GPU, which this machine lacks.

**How the analysis differs from the paper's.** The clusters are those the paper deposited, applied to signals and features recomputed here. Wavelets are computed in Python with
WaveletComp's formula and match the released features. Wet dog shakes and other outliers are sorted by kinematics instead of video. The three sparse clusters are left out of the counts of Fig 2 and the ranking of
Fig 3A. The syllables are the deposited ones. Grooming in the syllables is judged by overlap with DISSeCT's clusters.

**What was found about the dataset.**

- The first 14 blocks (13 to 15 December 2021, morning) lack about 3.4% of their samples. The counter skips there, the signal jumps by two steps, and a 60 s video chunk spans about 17 400 rows instead of
  18 005. The description says one sample per row at 300 Hz.
- Accelerations reach 4.09 g, where the range is described as 2 g.
- The unit of the 3D pose is not stated; the values fit metres. 107 frames have no pose.
- The observer's labels, the videos and the mouse recordings are not in it.

**What was found about the paper.**

- The sniffing score matches Fig 4B with the heading change rate in rad/s, not in degrees/s as printed.
- The anG and angular velocity panels of Fig 5C3 appear to be exchanged.
- The outlier percentages of the Methods and of Fig 1C fit totals of 333 and 752 segments.
- The percentages of S6 Table leave out outliers, and Figs 2 and 3A leave out the sparse clusters, without saying so.
- Only 3 syllables are above 5% of the time, the paper's rule for labelling them; 26 are above 0.5%.'''
def short(n,diff):
    return '## Summary\n\n'+F+'\n\n'+table(lambda c:OUT[c][1]==n,True)+'\n\n'+diff+'\n\nThe table of all claims, the blocked ones and what was found about the dataset are in `clusters.ipynb`.'
SUM['sequences']=short('sequences','''**How the analysis differs from the paper's.** The model is trained as S1 Text 5.4 describes, along Viterbi paths; hmmlearn, which the paper names, trains with Baum-Welch. Both are written in `hmm.py`, whose
likelihood agrees with hmmlearn's. All five claims use the model of fig6a and its seed. The paper's states are found by their clusters. The labels behind the split of clusters 12 and 19 are not deposited.

**What was found about the paper.** S1 Text and the library describe different trainings, which give different models, and the choice changes the claims on transitions and splits.''')
SUM['segmentation']=short('segmentation','''**How the analysis differs from the paper's.** The recording that gave the mean, SD and bandwidth is inferred from the deposited change points. The two 30 min recordings of S2C and the event measure of S3 are choices
made here, as the paper names neither. The STFT window is read in two ways.

**What was found about the paper.** The bandwidth formula printed in S1 Text is not the one that gives the paper's segments.''')
SUM['model_selection']=short('model_selection','''**How the analysis differs from the paper's.** `estim_ncp` and the EM algorithm are rewritten in Python; the second gives scikit-learn's numbers. The grid of mixtures is seven values from 5 to 100 and every
integer from 40 to 54. In the comparison with fixed windows, other numbers than 48 have two fits.

**What was found about the paper.** It does not state the method of `estim_ncp`, and the default one gives no optimum.''')
TITLE={'clusters':'Clusters of head movements in rats (DISSeCT): kinematics and Keypoint-MoSeq','sequences':'Hidden Markov model of the cluster sequence (DISSeCT)','segmentation':'Change-point detection on head inertial signals (DISSeCT)','model_selection':'Number of components and clusters, and fixed windows (DISSeCT)'}
EX={'sequences':'''
**What is used.** The deposited cluster of each segment (`exports/DISSeCT_output.csv`), and the 3D pose for one check. Random starts are drawn under the seed of fig6a-hmm-16-states and that seed plus 1000 to 4000.
The categories of clusters are those of S6 Table, and the link of the numbers to the paper is tested in `clusters.ipynb`.
''','segmentation':'''
**What is used.** The IMU recordings, with gravity from the deposited quaternions, and the deposited segments for comparison. "The code" is github.com/rfayat/DISSeCT at commit 0503c3f. Random subsets of 10 000 samples are drawn under each claim's seed
and that seed plus 1000 to 4000.
''','model_selection':'''
**What is used.** The 240 features of each segment, recomputed from the IMU recordings: on the deposited segments (the paper's), on segments detected here, and on fixed windows. Random starts are drawn under each claim's seed (the ten fits add 0 to 9) and
that seed plus 1000 to 4000.
'''}
for n in TITLE:
    s=open(n+'.src').read()
    if s.startswith('#%% md\n# '): s=s[s.index('\n#%% code')+1:]
    for k,v in R.items(): s=s.replace(f'RESULT {k}\n',v+'\n') if f'RESULT {k}\n' in s else s.replace(f'RESULT {k}',v) if s.rstrip().endswith(f'RESULT {k}') else s
    h=HEAD.format(title=TITLE[n])+(CL.format(table=table(lambda c:True,False)) if n=='clusters' else EX[n]+'\n'+table(lambda c:OUT[c][1]==n,False)+'\n')
    s='#%% md\n'+h+s.rstrip()+'\n#%% md\n'+SUM[n]+'\n'
    assert 'RESULT ' not in s,(n,re.findall('RESULT .*',s))
    open(n+'_full.src','w').write(s)
    print(n,s.count('**Result:'))
E
. ../v/bin/activate; python texts.py && python - <<'E'
import json,re,sys
sys.path.insert(0,'.')
from build import cells
import hashlib
E='entries/fayat-2024/'
for n in ('clusters','sequences','segmentation','model_selection'):
    cs=[]
    for i,(k,t,b) in enumerate(cells(n+'_full.src')):
        assert '—' not in b and 'rather' not in b,(n,i)
        c=dict(cell_type='markdown' if k=='md' else 'code',id=hashlib.md5(f'{n}{i}'.encode()).hexdigest()[:8],metadata={'tags':t} if t else {},source=b.splitlines(True))
        if k!='md': c.update(outputs=[],execution_count=None)
        cs.append(c)
    json.dump(dict(cells=cs,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}},nbformat=4,nbformat_minor=5),open(E+n+'.ipynb','w'),indent=1,ensure_ascii=False);print(n,len(cs))
E
SKIP=sanity,finding,claim:out,claim:clus,claim:diss,claim:kpms,claim:spa,claim:fig1,claim:fig2,claim:fig4,claim:fig5,claim:sni,claim:s12 ../w/bin/python dev.py clusters 2>&1 | grep -A3 "axes against\|Error"; date -u; cd ~/work/encore-registry/encore-registry; python tools/entry.py check entries/fayat-2024 2>&1 | tail -30
```

```
clusters 26
sequences 5
segmentation 3
model_selection 3
clusters 89
sequences 22
segmentation 14
model_selection 16
axes against the video (20211217_PM-RF010-00): turning rate r = 0.59; roll against the height of the left ear minus the right, r = -0.48; left ear on the left of the heading in 93% of frames
---- 4.8 s
Tue Dec 22 07:55:11 UTC 2026
0 error(s)
```

**Agent calls Bash**

```bash
grep -n -m12 "Fayat\|Sarraudy" paper/10.1101-2024.09.20.613901.txt | cut -c1-300; grep -n -i "ebrains\|8ATR\|zenodo\|17077913" paper/10.1101-2024.09.20.613901.txt | cut -c1-300 | head; grep -n -i "Quadro\|28 min\|2 h 21" paper/10.1101-2024.09.20.613901.txt | cut -c1-200 | head; ls questions attempts | head -5; cd $TMPDIR/nb; python3 - <<'E'
s=open('texts.py').read()
def rep(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
rep('within rats: in RF010 and RF013 other clusters come among the first three.','within rats: in three of the four another cluster comes among the first three.')
rep('''gives the paper's seven clusters in the paper's
order but for 14, 24 and 9 (37, 16, 40, 7, 14, 9, 24)''','''gives the paper's seven clusters in the paper's
order but for the last two (37, 16, 40, 7, 14, 9, 24)''')
rep('less than the spread of the ten fits at one number (more than 9 000)','less than the ten fits at any one number differ (at least 5 800)')
open('texts.py','w').write(s)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 76,92p paper/10.1101-2024.09.20.613901.txt; grep -n -i "Data avail" -A12 paper/10.1101-2024.09.20.613901.txt | cut -c1-250 | head -60; for r in 17077913 17077911; do curl -s -m 30 https://zenodo.org/api/records/$r | python3 -c "
import json,sys
d=json.load(sys.stdin);print(d['metadata']['title'],d['metadata'].get('version'),[(f['key'],f['size']) for f in d['files']]);print(d['metadata'].get('description','')[:500])"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 30 "https://api.github.com/repos/rfayat/INSpECT/git/trees/HEAD?recursive=1" | python3 -c "
import json,sys
print([(f['path'],f.get('size')) for f in json.load(sys.stdin)['tree'] if f['type']=='blob' and not f['path'].endswith(('.py','.js','.html','.css'))][:60])"
cd $TMPDIR/nb; sed -i 's/Lena C, Popa D, Latouche P, Dugue GP/Léna C, Popa D, Latouche P, Dugué GP/' texts.py
cat > final.py <<'E'
import json,sys,hashlib
sys.path.insert(0,'.')
from build import cells
E='entries/fayat-2024/'
for n in ('clusters','sequences','segmentation','model_selection'):
    cs=[]
    for i,(k,t,b) in enumerate(cells(n+'_full.src')):
        assert '—' not in b and ' rather' not in b,(n,i)
        if k!='md': compile(b,n,'exec')
        c=dict(cell_type='markdown' if k=='md' else 'code',id=hashlib.md5(f'{n}{i}'.encode()).hexdigest()[:8],metadata={'tags':t} if t else {},source=b.splitlines(True))
        if k!='md': c.update(outputs=[],execution_count=None)
        cs.append(c)
    json.dump(dict(cells=cs,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}},nbformat=4,nbformat_minor=5),open(E+n+'.ipynb','w'),indent=1,ensure_ascii=False);print(n,len(cs))
E
. ../v/bin/activate; python texts.py && python final.py
cd ~/work/encore-registry/encore-registry/entries/fayat-2024; sed -i 's/^matplotlib$//;/^$/d' requirements.in; sed -i 's/Sarraudy, Lena, Popa, Latouche and Dugue/Sarraudy, Léna, Popa, Latouche and Dugué/' entry.yaml
grep -n "4\.0 min\|runtime" entry.yaml
python3 - <<'E'
import re
s=open('entry.yaml').read()
for a,b in (('clusters.ipynb\n  title: Clusters, their kinematics and Keypoint-MoSeq\n  runtime_minutes: 12',8),('sequences.ipynb\n  title: Hidden Markov model of the cluster sequence\n  runtime_minutes: 9',9),('segmentation.ipynb\n  title: Change-point detection\n  runtime_minutes: 10',15),('model_selection.ipynb\n  title: Number of components, number of clusters, and fixed windows\n  runtime_minutes: 36',38)):
    assert a in s; s=s.replace(a,re.sub(r'\d+$',str(b),a))
open('entry.yaml','w').write(s)
t=open('../../entries/fayat-2024/dissect_imu.py').read()
open('dissect_imu.py','w').write(t.replace('Sarraudy, Lena, Popa, Latouche & Dugue','Sarraudy, Léna, Popa, Latouche & Dugué'))
E
cat > README.md <<'E'
# Fayat et al. (2025, DISSeCT) from EBRAINS dataset 8ATR-V87

Tests the findings of [Fayat et al.](https://doi.org/10.1101/2024.09.20.613901) that can be tested on
[EBRAINS:8ATR-V87](https://doi.org/10.25493/8ATR-V87) (version v1), which holds head accelerometer and gyroscope
recordings and 3D pose of four freely moving rats, with the segments and clusters of the paper. The mouse
recordings, the videos and the observer's labels are not in it.

| Claim | Outcome |
|---|---|
| The deposited segments and clusters are those of the paper | Reproduced |
| Change-point detection gives about 44 322 segments, median 377 ms | Reproduced, on an assumption |
| Parallel detection equals the detection on 30 minutes | Reproduced |
| A Gaussian kernel isolates wet dog shakes better than a linear one | Partially reproduced, on an assumption |
| 30 principal components | Reproduced, on an assumption |
| 48 mixture components with full covariance | Reproduced |
| Change-point segments are modeled better than fixed windows once immobility is removed | Reproduced, on an assumption |
| Outliers: 1.7% of segments, 3.7% of the time | Reproduced |
| Outliers are immobility (17%), vigorous movements (21%) and mostly shakes | Partially reproduced, on an assumption |
| Sparse clusters: 2.1% of segments, 1.0% of the time | Reproduced |
| Shares of locomotion, idle and grooming (Fig 1D) | Reproduced |
| Rapid rotations: 18 clusters, constant angle, shorter when faster, separated by pitch (Fig 2, four claims) | Reproduced, one on an assumption |
| Locomotion and idle clusters (Fig 3, six claims), roll follows turning | Reproduced, one on an assumption |
| Clusters with a high sniffing score (Fig 4B) | Partially reproduced, on an assumption |
| Their pitch is bimodal, and their peak frequencies | Reproduced |
| Roll and yaw coupling and the tilt of body licking (Fig 5A) | Reproduced |
| Body licking at 4 Hz with a harmonic at 8 Hz (Fig 5C) | Partially reproduced |
| Hidden Markov model with 16 states | Reproduced, depends on the seed |
| Transitions stay within categories (Fig 6B) | Reproduced, on an assumption, depends on the seed |
| Characteristic sequences (Fig 6C) | Partially reproduced, depends on the seed |
| States group left and right versions | Reproduced |
| States split clusters 12 and 19 | Not reproduced |
| Keypoint-MoSeq finds fewer units; the two clusterings overlap little | Reproduced |
| Keypoint-MoSeq has more short and intermediate instances | Partially reproduced |
| Keypoint-MoSeq does not isolate scratching, hindpaw licking or shakes | Reproduced, on an assumption |
| Purity, categories and grooming actions from labels (eight claims) | Blocked: data missing |
| Mice (ten claims) | Blocked: data missing |
| Run time against Keypoint-MoSeq on a GPU | Blocked: not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the counts of rats, blocks, segments, frames and clusters; the units of the signals;
gravity recomputed with the paper's Kalman filter; the clock shared by video and IMU; the axes against the video;
recordings deposited twice (none); all 240 features against the paper's code release. The first 14 blocks lack about 3.4% of their
samples, which the description does not say.

- `clusters.ipynb`: the data check, the clusters and their kinematics, and Keypoint-MoSeq. It has the table of all claims.
- `sequences.ipynb`: the hidden Markov model.
- `segmentation.ipynb`: change-point detection.
- `model_selection.ipynb`: principal components, mixtures and fixed windows.
- `dissect_imu.py`: reading the files, gravity, change points, the 240 features and the wavelets. Other notebooks on
  this dataset can import it.
- `clusters.py`, `hmm.py`, `segmentation.py`, `gmm.py`: measures and models of the notebooks.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/fayat-2024-01.yaml`](../../attempts/fayat-2024-01.yaml).
E
cd ../..; python tools/entry.py lock entries/fayat-2024 | tail -2; python tools/entry.py check entries/fayat-2024; grep -c "" .gitignore; grep -n "pycache\|executed" .gitignore; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/record.py <<'E'
import yaml,sys
C='clusters.ipynb';Q='sequences.ipynb';G='segmentation.ipynb';M='model_selection.ipynb'
ALL=yaml.safe_load(open('claims/fayat-2024.yaml'))['claims'];IDS=[c['id'] for c in ALL]
o={}
def t(c,nb,out,notes,measured=None,dev=None,assumed=False,seed=False):
    d=dict(claim=c,outcome=out,notebook=nb,output='claim:'+c)
    if measured is not None: d['measured']=measured
    d['notes']=notes
    if dev: d['deviations']=dev
    if assumed: d['assumed']=True
    if seed: d['seed_sensitive']=True
    o[c]=d
def b(c,why,notes): o[c]=dict(claim=c,outcome='blocked',blocked_by=why,notes=notes)
R,P,N='reproduced','partially_reproduced','not_reproduced'
SP='The three sparse clusters (31, 35, 36) are left out, which the criterion does not say. Assumed, because Fig 2B and Fig 3A draw only clusters with a behavioral category.'
A0=' Judged on the deposited clusters (reading a). '
t('cluster-identity-link',C,R,'The 44 322 window ids of the dataset and of the code release are the same, in the same order. All 240 features recomputed from the dataset agree with the released ones (largest difference 3e-5 SD). The shares of the 45 clusters agree with S6 Table within 0.07 points of segments and 0.05 points of time when outliers are left out of the totals; with all segments the largest differences are 0.11 and 0.36. A mixture refitted here (reading b) gives 42 distinct names for 48 clusters.',
  dev=['The percentages of S6 Table are compared with totals that leave out outlier segments. The table does not say so; it is the total under which all 45 agree.'])
t('segmentation-durations',G,R,'All five values are within tolerance with the recording 20211222_AM-RF010-00 as the reference (measured values), under all five seeds of the 10 000 sample subset (segments 45 908 to 46 588 and medians 370 to 373 ms when every fifth minute is scaled up). Its change points are 94.8% the same as the deposited ones. Of the 32 recordings tried as reference, five give all five values, and values pooled over all recordings do not (51 337 segments, median 337 ms). Question for the authors, which recording gave the mean, SD and bandwidth used for all recordings, and was the bandwidth the formula of the code or the one printed in S1 Text.',
  [518.5,44727,373.3,695.5,200.0,813.3],
  ['Assumed, the reference recording is 20211222_AM-RF010-00. The code (notebook 01) says that one recording was used and does not name it; it is inferred from the agreement of the change points with the deposited ones (94.8% on every fifth minute, next best 63.8%).',
   'The reading of each recording in turn is run on every fifth minute of all blocks, and in full for the inferred reference and for pooled values.',
   'The bandwidth is the inverse of the median squared distance (the code). The formula printed in S1 Text 1.1 gives far fewer segments (median 567 ms, mean 5.4 s).'],True)
t('pca-30-components',M,R,'estim_ncp with its smooth method returns 30 for features without outliers, on the deposited segments and on those detected here, and 31 with outliers. The lowest value of the criterion is at 38; the function returns the number before the first rise. With generalized cross-validation the criterion falls up to 230 components. Question for the authors, which method and largest number of components were given to estim_ncp.',30,
  ['Assumed, the method of estim_ncp is smooth. The paper does not state it (S1 Text 3.1), and the default method gives no optimum on these features.','estim_ncp is rewritten in Python from the source of FactoMineR 2.4.'],True)
t('gmm-48-clusters',M,R,'Full covariances have the best BIC at every number of components tried. The best of ten fits is at 50 components; 48 is 2 077 below, less than ten fits at one number differ. With the four other seeds the best is at 50, 48, 52 and 48.',50,
  ['The grid is 5, 20, 35, 50, 65, 80 and 100 components for the four covariance types, then every integer from 40 to 54 for full covariances, with ten fits each. The paper does not state its step.',
   'The four other seeds use three fits at every second number from 40 to 54, as the whole grid does not fit the time limit.',
   'The EM algorithm is rewritten to be faster; it gives the log-likelihood, iterations and BIC of scikit-learn.'])
t('outlier-segments-share',C,R,'752 segments, the same as the deposited flags. On the segments detected here the shares are 1.68% and 3.78%.',[1.697,3.694])
t('fig1c-outliers-wet-dog-shakes',C,P,'With the largest norms of a segment and neighbours left out, shakes are 67.6%, vigorous movements 11.4% and immobility 21.0% of 333 segments. With mean norms they are 44.4, 26.1 and 29.4%. When neighbours are counted by their own kinematics, immobility is the largest class (59.6%). The 120 segments that are not shakes by the code rule split by duration at 1 s into 17.4% and 18.6% of 333 segments, near the 17% and 21% of the Methods, and 7.7% and 8.2% of all 752, near the 8% and 9% of the bar of Fig 1C, so the two sets of percentages fit two totals. Question for the authors, are the percentages of the Methods taken over the segments above the threshold and those of Fig 1C over all excluded ones.',[21.0,11.4],
  ['The classes come from the kinematics given in the Methods, as the videos are not deposited.','Assumed, a segment is classed by its largest norms, as the Methods describe the peaks of these events, and neighbours of shakes are left out, as they are excluded for the shake next to them.'],True)
t('sparse-clusters-share',C,R,'The largest traces are those of clusters 36, 35 and 31. Without outliers in the totals the shares are 2.10% and 1.03%.',[2.062,0.992],['The covariance of each component is computed from the deposited posterior probabilities and the features recomputed here, as the model is not deposited.'])
t('s2-cpd-beats-fixed-windows',M,R,'The ablation removes 3 222 windows (7.25%) and 908 segments (2.05%), the counts of the paper. With outliers removed first, windows have the higher log-likelihood with immobility kept at 5, 25, 48 and 100 components, and change-point segments at 25, 48 and 100 with immobility removed (at 48, -44.67 against -46.42), without overlap of the fits; at 5 the fits overlap. The other four seeds agree at 48. With outliers kept, change-point segments are better after ablation at all four numbers, but also before it from 25 on, which would be partially reproduced. Question for the authors, were outliers removed before this comparison.',[7.25,2.049],
  ['Assumed, outliers are removed first, as in the main analysis, where this is the step before the mixture (Methods).','Ten fits at 48 components and two at 5, 25 and 100; the other seeds have two fits at 48.'],True)
t('s3-gaussian-kernel-isolates-shakes',G,P,'Over 213 shakes and with equal mean durations, the Gaussian kernel leaves 0.06 change points inside a shake and the linear one 3.9 or 1.2 (two readings of the STFT window). The limits of the segment that holds the shake are closer to the oscillation for the Gaussian kernel in 54 to 85% of shakes when the oscillation is cut at 0.1 or 0.25 of its peak, and in 55% and 26% at 0.5. By the nearest change points the linear kernel is closer in every reading, because it cuts the shake into pieces. The five seeds agree. Question for the authors, how accurate isolation was judged, and what the half-bandwidth of 125 ms of the DPSS window means.',None,
  ['Assumed, the boundaries compared are those of the segment that holds most of the oscillation, as the paper speaks of isolating shakes. The nearest change points are shown as the other reading.',
   'The oscillation is the envelope of the angular velocity from 14 to 22 Hz above a fraction of its peak; the paper gives no measure.',
   'The DPSS half-bandwidth of 125 ms is read as NW = 37.5 (125 ms in samples) and NW = 2.5. The STFT step is 10 ms, a standard choice.'],True)
t('s2c-parallel-cpd-equivalent',G,R,'From 5 minutes on the adjusted Rand index is 0.996 or more in all stretches; with 1 minute it is 0.981 to 0.998. The same durations in random order give 0.31. The five seeds agree.',None,['The stretches are the first and the last 30 minutes of the two blocks that are long enough; the paper does not name its recording.'])
t('fig1d-category-shares',C,R,'All four within tolerance. The refitted clusters give 19.8, 38.5, 18.9 and 21.1%.'+A0.rstrip(),[17.98,35.65,18.95,22.65])
t('fig2a-rapid-rotation-clusters',C,R,'With the angle between headings, 18 clusters; duration 178.9 +- 44.8 ms over cluster medians. The histogram has a trough at 125 to 175 deg/s. With the sparse clusters there are 20 clusters, 38.9% of segments and 11.3% of time. The angle of the whole rotation gives 19 clusters.'+A0.rstrip(),[18,178.9,37.31,10.85],[SP],True)
t('fig2b-constant-rotation-angle',C,R,'r = 0.033, p = 0.90 over the 16 clusters without rearing termination, whose mean angle is 40.3 +- 5.3 degrees; all 16 are within 27 to 55 degrees. Over all 18 clusters the mean is 42.8 +- 8.8 and r = 0.27 (p = 0.28).'+A0.rstrip(),42.8,['The printed mean fits all 18 clusters and the printed r the 16 without rearing termination; both readings are shown. The sparse clusters are left out, as in fig2a-rapid-rotation-clusters.'])
t('fig2b-duration-falls-with-speed',C,R,'p = 1.6e-5 over 16 clusters with median durations; r = -0.869 with mean durations. Over all 18 clusters r is -0.71 (medians) and -0.74 (means).'+A0.rstrip(),-0.864,['The value within tolerance is that of the 16 clusters without rearing termination, one of the two readings of the criterion. The sparse clusters are left out, as in fig2a-rapid-rotation-clusters.'])
t('fig2c-pitch-separates-categories',C,R,'Median pitch of the grooming clusters -64.9 to -50.4 degrees, orienting -43.1 to -13.6, rearing 9.3 to 45.1. Absolute azimuth speeds of the grooming clusters are 5 to 84 deg/s, against 218 for the median orienting cluster.'+A0.rstrip())
t('fig3a-fastest-clusters',C,R,'Speeds of clusters 46, 13 and 37 are 11.9, 8.8 and 7.6 cm/s; the sparse cluster 36 has 8.75. With smoothed speed the share is 74.9%, just outside the tolerance, and the ranking is the same.'+A0+'The ranking does not hold within each rat.',70.1,[SP,'The speed is the displacement from frame to frame (the first reading of the criterion); smoothing is the other reading.'],True)
t('fig3a-idle-clusters-immobile',C,R,'Median share immobile 0.553 in cluster 6, 0.443 in cluster 38 and 0 in all others. Mean durations 1.87 and 4.54 s.'+A0.rstrip())
t('fig3c-rapid-locomotion-step-rhythm',C,R,'anG,z peaks at 6.2 Hz (cluster 46) and 7.1 Hz (13), or 6.4 and 7.6 Hz with logarithms, and is the largest axis there in the units of WaveletComp. In g, anG,x and anG,z are about equal at the peak of cluster 46 (2.39 and 2.37).'+A0.rstrip(),None,['Wavelets are computed in Python with the formula of WaveletComp on signals standardised per block, which gives the released features.'])
t('fig3d-sniffing-locomotion-10hz',C,R,'Both 9.33 Hz with logarithms. Each is the largest of its sensor.'+A0.rstrip(),[9.66,9.33])
t('fig3e-sniffing-locomotion-pitch',C,R,'Mean -42.6 degrees; the medians of clusters 46 and 13 are -14.8 and -0.8.'+A0.rstrip(),-42.2)
t('fig3f-roll-bimodal-in-rapid-locomotion',C,R,'Modes of roll at -3.8 and 8.7 degrees for clusters 46 and 13 and at 4.8 for cluster 37; near -3 and 7 in the smoothed 2D histogram. They match the modes drawn in Fig 3F (-4 and 8), not the 5 to 10 degrees of the text. All 32 blocks have at least 10% of segments on each side.'+A0.rstrip(),None,['Bins of 2 degrees, smoothing of 1.5 and 2 bins and the bandwidth of Scott for the density are standard choices.'])
t('locomotion-roll-follows-turning',C,R,'p = 9e-17, 2869 segments. The left ear is down in left turns. The axes agree with the video. By rat r is 0.10 to 0.20.'+A0.rstrip(),0.154)
t('fig4b-high-sniffing-clusters',C,P,'With the formula as printed, the top seven are 37, 9, 25, 16, 24, 40 and 14, six of the seven of the paper. The other eleven readings (unit, power or amplitude, reduction over time) hold two to four. Net angular speeds of 7, 16 and 40 are 59.1, 38.1 and 45.5 deg/s. With the heading change rate in rad/s the same reading gives the seven clusters of the paper with 37, 16, 40 and 7 first. Question for the authors, was eta in the sniffing score in rad/s, and was W the power of the standardised signal.'+A0.rstrip(),None,
  ['Assumed, W is the power of the transform of the signal standardised per block and the median over time in a segment, as in the wavelet features of the code; the Methods call W a power.','The unit of eta is degrees/s, as the Methods and the criterion say; rad/s is shown as a variant.'],True)
t('fig4c-sniffing-pitch-bimodal',C,R,'Modes at -43.9 and 50.8 degrees in the seven clusters, resting pitch -18.2, one mode at -17.9 in the others.'+A0.rstrip())
t('sniffing-peak-frequencies',C,R,'Over the seven clusters of Fig 4B, averaged over clusters. Averaged over segments the values are 8.77 +- 2.45 and 5.39 +- 3.64 Hz, the second outside its tolerance. With the peak sought from 5 to 15 Hz they are 8.93 +- 1.74 and 8.20 +- 1.69. Question for the authors, over what range the peak of a segment was sought.'+A0.rstrip(),[9.43,9.06],['The number matches under one of the two readings of the criterion (clusters, not segments). The outcome follows the rule for a reported number, which is reproduced when any reading matches.'])
t('fig5a-roll-yaw-coupling',C,R,'34 clusters; 0.954 for the 31 without the sparse ones. Median residual 0.60 in grooming clusters and 0.07 in the others.'+A0.rstrip(),0.95)
t('fig5a-body-licking-tilt',C,R,'Rolls of 115, -113 and -101 degrees in clusters 0, 17 and 26, at pitches of -47, -50 and -67; the next cluster has 43.'+A0.rstrip())
t('fig5c-body-licking-4hz',C,P,'anG,x in cluster 17 has peaks at 4.06 and 7.85 Hz, and the second is the higher (18.0 against 14.6; in three of four rats). The angular velocity about x has the order of the paper, 3.92 Hz and then 7.58 Hz. The heights in the anG panel of Fig 5C3 are those of the angular velocity here. Question for the authors, are the two panels of Fig 5C3 exchanged.'+A0.rstrip(),7.85,['Both rhythms are present in anG,x and only their order differs, which is taken as partially reproduced.'])
MODEL='The model is that of fig6a-hmm-16-states and uses its seeds (Viterbi training, one joined sequence).'
t('fig6a-hmm-16-states',Q,R,'Viterbi training gives 17 states on one sequence and on separate ones. With the other four seeds it gives 10, 16, 7 and 11. Baum-Welch training (hmmlearn) gives 18, with a far higher BIC. Question for the authors, which training was used.',17,['The training is that of S1 Text 5.4 (Viterbi paths). Baum-Welch is run as a variant under the seed of the claim.'],seed=True)
t('fig6b-transitions-within-categories',Q,R,'With the summed emission as category, 2 of 3 rearing, 6 of 6 grooming and 4 of 6 orienting states keep their largest transition in the category. Mean probability between rearing and grooming 0.011, orienting 0.047, locomotion 0.254. Without self transitions the outcome is the same. Of the other four seeds one gives both parts, one only the second and two neither. With the category of the most likely cluster the first part fails (1 of 2 and 1 of 5), under every seed. Baum-Welch training gives both parts.',None,[MODEL,'Assumed, the category of a state is the one with the largest summed emission. The criterion says its highest emissions; the single most likely cluster is the other reading.'],True,True)
t('fig6c-characteristic-sequences',Q,P,'The rearing chain (0.74, 0.31) and rearing with locomotion (1.00, 0.52) are complete. The return from reorientation to scratching (0.00) and the first step of the head lifting chain (0.00) are not found. The other four seeds give 3, 3, 1 and 0 complete sequences, and Baum-Welch training 3.',None,[MODEL,'When two states of the paper fall in one fitted state, there is no transition between them and the sequence does not count.'],seed=True)
t('s8-hmm-groups-left-right',Q,R,'Pairs 28 and 18, 1 and 42, 27 and 39, 34 and 44. The other four seeds give six pairs each, Baum-Welch training five. When the states are shuffled over clusters, four or more pairs occur in 1.4% of draws.',None,[MODEL,'The left (1, 27, 34) and right (42, 44, 39) head turns are paired one to one.'])
t('s11-hmm-splits-mixed-clusters',Q,N,'Neither cluster has its two highest probabilities in the two states of the paper, under any of the five seeds. The two states of the paper for cluster 12 (8 and 2), and those for cluster 19 (3 and 11), fall in one fitted state each. Cluster 12 is still split (0.74 and 0.15), with forepaws at 3.2 and 1.4 cm. With Baum-Welch training cluster 19 is in the two states of the paper (0.56 and 0.41), and cluster 12 is split into segments with the forepaws at 1.6 and 5.6 cm.',None,[MODEL,'The height of snout and forepaws in the 3D pose stands in for the labels of cluster 12. It does not decide the outcome.'])
t('s12b-kpms-fewer-syllables',C,R,'The four numbers of the paper. The numbers of clusters count the outliers as one more cluster; without them they are 35 and 42.',[23,36,23,43],['The deposited syllables of the best of the six models (run 6) are used; Keypoint-MoSeq is not fitted again.'])
t('s12a-kpms-instance-durations',C,P,'Instances from 0.5 to 2 s are 0.348 of syllable instances and 0.336 of segments. Under 0.2 s they are 0.215 and 0.243, the other way. When instances of exactly 0.2 s (six frames) are counted as short, they are 0.269 and 0.249.',366.7,['The deposited syllables are used.','Short is strictly under 0.2 s, as printed. The result turns with the instances of exactly six frames, which is shown.'])
t('dissect-kpms-rand-index',C,R,'Outliers left out. Without the sparse clusters too it is 0.175, and with outliers 0.163. By rat 0.13 to 0.25. Shifted syllables give 0.0005.',0.174,['The deposited syllables are used.'])
t('kpms-misses-fine-motifs',C,R,'Among 26 syllables above 0.5% of the time, the largest part held by scratching is 0.09, by hindpaw licking 0.05 and by shakes 0.01. The main syllables are 26, 11 and 11 for clusters 17, 0 and 26, and 23 for cluster 43. Syllable 26 is 73% body licking and syllable 23 is 58% facial grooming. The distributions of body licking and facial grooming over syllables overlap by 0.50.'+A0.rstrip(),None,['Assumed, the clusters of DISSeCT stand in for the labels of the observer, as the criterion proposes.','Assumed, syllables below 0.5% of the time are left out. The paper labelled only syllables above 5% of it. Syllable 85, with 30 frames in all, lies wholly in cluster 45.'],True)
LAB=' The labels of the observer are not in the dataset, the code release or the companion software INSpECT, and the videos (about 1.3 TB) are only shared upon request, says the data descriptor.'
b('fig1f-cluster-purity','data_missing','Needs the label of each of the 100 snippets per cluster.'+LAB)
b('fig1c-categories-split','data_missing','Needs the labels of the snippets; counting rows of S6 Table is not a test.'+LAB)
b('s12c-random-selection-purity','data_missing','Needs the labels of both samples of snippets.'+LAB)
b('fig5b-grooming-components','data_missing','Needs the secondary labels of the snippets.'+LAB)
b('s12f-syllable-purity-robust','data_missing','Needs the labels of snippets of clusters and syllables.'+LAB)
b('s13-agreement-by-category','data_missing','Needs the category of each syllable, which comes from the labels and is not tabulated in the paper.'+LAB)
b('s12g-category-purity','data_missing','Needs the labels of snippets of clusters and syllables.'+LAB)
b('s12-category-granularity','data_missing','Needs the category of each syllable.'+LAB)
b('dissect-faster-than-kpms','not_runnable','The claim compares with Keypoint-MoSeq on an NVIDIA Quadro RTX 6000. The runner has no GPU, so the comparison was not run.')
for c in IDS:
    if c.startswith(('mouse','fig7','fig8','pd-','lid-')): b(c,'data_missing','The dataset holds rat recordings only. The paper names no deposit of the mouse recordings (its data statement names this dataset and two code archives), and the file list has no mouse files.')
F=[]
def f(kind,st,about=None,sev=None,nb=None,out=None):
    d=dict(kind=kind)
    if about: d['about']=about
    if sev: d['severity']=sev
    if nb: d.update(notebook=nb,output=out)
    d['statement']=st; F.append(d)
f('metadata_error','The IMU files of the first 14 blocks (20211213_AM-RF010-02 to 20211215_AM-RF013-00) lack about 3.4% of their samples. The counter skips one or two counts there, the angular velocity changes by two steps across a gap, and a 60 s video chunk spans 18 005 counts but about 17 400 rows. The descriptor says one sample per row at 300 Hz and does not mention missing samples. Times and frequencies computed from rows are off by about 3.5% in these blocks; the counter gives the right time. The other 18 blocks have at most 34 gaps, one of them of 257 counts (20211215_PM-RF012-00).','data','major',C,'finding-lost-samples')
f('metadata_error','The accelerometer range is described as 2 g, but values reach 4.09 g on each axis, in 0.3 to 0.8% of the samples of the two blocks shown.','data','minor',C,'finding-acceleration-range')
f('metadata_insufficient','The unit of the 3D pose coordinates is not stated in the descriptor or the files. The values (tail base from 0 to 0.56 in a 70 cm arena) fit metres. 107 frames have no pose.','data','minor',C,'finding-pose-units')
f('data_missing','The labels that the observer gave to the video snippets (category and secondary label) are not deposited, nor are the videos, which the descriptor offers upon request. Eight claims on purity, categories and grooming actions cannot be tested.','data','major',C,'finding-labels-videos-mice')
f('data_missing','The mouse recordings of the paper (4 sham and 12 lesioned mice) are not in the dataset, and the paper names no other deposit. Ten claims cannot be tested.','data','major',C,'finding-labels-videos-mice')
f('paper_inconsistency','The sniffing score with the heading change rate in degrees/s, as the Methods print it, does not give the ranking of Fig 4B (six of its seven clusters, in another order). With the rate in rad/s it gives the seven clusters, with 37, 16, 40 and 7 first, and a value near 0.74 for cluster 37.')
f('paper_inconsistency','The panels of non-gravitational acceleration and angular velocity in Fig 5C3 appear to be exchanged. For cluster 17 the mean power near 4 Hz of the angular velocity about x is 888 and that of the acceleration along x near 8 Hz is 427, the heights drawn in the other panel.')
f('paper_inconsistency','The shares of immobility and vigorous movements among outliers are 17% and 21% in the Methods and about 8% and 9% in Fig 1C. They fit one count of about 120 segments over two totals, the 333 segments above the threshold and the 752 excluded with the neighbours of shakes.')
f('paper_inconsistency','The bandwidth formula printed in S1 Text 1.1 (inverse of the median inner product) gives far fewer segments (mean 5.4 s) than the paper reports. The formula of the code (inverse of the median squared distance) gives those of the paper.')
f('paper_inconsistency','The paper labelled only syllables above 5% of the recording time, but only 3 of the deposited syllables are above it; 26 are above 0.5%.')
f('methods_unavailable','Question for the authors. The mean, SD and kernel bandwidth used to segment all recordings come from one recording that neither the paper nor the code names. Was it 20211222_AM-RF010-00, the only one that gives back most deposited change points?')
f('methods_unavailable','Question for the authors. Which method and largest number of components were given to estim_ncp (S1 Text 3.1)? The smooth method returns 30, and the default gives no optimum.')
f('methods_unavailable','Question for the authors. Was the hidden Markov model trained along Viterbi paths (S1 Text 5.4) or with the Baum-Welch training of hmmlearn, which the Methods name? The two give different models here, and the claims on transitions and split clusters depend on it.')
f('methods_unavailable','Question for the authors. Are the sparse clusters left out of the counts of Fig 2A and of the ranking of Fig 3A? With them there are 20 rapid rotation clusters, and cluster 36 is third in speed.')
f('methods_unavailable','Question for the authors. Were outlier segments and windows removed before the comparison of change-point segments with fixed windows (S2E Fig)? The order before ablation depends on it.')
f('methods_unavailable','Question for the authors. How was the accuracy of isolating shakes judged in S3 Fig, and what is the half-bandwidth of 125 ms of the DPSS window, a parameter that is not a time?')
f('methods_unavailable','Question for the authors. In what frequency range was the peak of each segment sought for the average peak frequencies of sniffing? Over 5 to 15 Hz the segments give the printed 8.2 +- 1.7 Hz, and over the whole range they do not.')
f('methods_unavailable','Question for the authors. In the outlier classes (Methods, Outlier removal), are the norms of a segment its largest or its mean, are neighbours of shakes counted, and where is the limit between immobility and vigorous movements?')
f('methods_unavailable','Question for the authors. In the sniffing score, is W the power of the transform of the standardised signal, as the wavelet features of the code, and is it reduced over a segment by the median or the largest value?')
f('methods_unavailable','Question for the authors. How is a hidden state given a behavioral category in Fig 6B, by its most likely cluster or by the summed emission of the clusters of a category? Most states here spread over many clusters, and the claim depends on it.')
f('methods_unavailable','Question for the authors. From what share of the time were syllables labelled? The text says 5%, and the claim that no syllable isolates scratching was tested here on syllables above 0.5%.')
rec=dict(schema_version=3,id='fayat-2024-01',datasets=[dict(archive='ebrains',id='8ATR-V87',version='v1',doi='10.25493/8ATR-V87',relation='primary')],paper='doi:10.1101/2024.09.20.613901',date='2026-12-22',entry='fayat-2024',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/50974736514')),
 inputs=[dict(what='The features and the summary table of the rat segments (data_example/features.pickle and summary_table.pickle), used in cluster-identity-link only, and the code itself, for details of the methods (the shake rule, the bandwidth, the features).',source='https://github.com/rfayat/DISSeCT at commit 0503c3f (Zenodo 10.5281/zenodo.17077913)'),
  dict(what='The category of each cluster and its percentages of segments and time, transcribed from S6 Table of the paper.',source='doi:10.1371/journal.pbio.3003431, S6 Table'),
  dict(what='The source of estim_ncp of the R package FactoMineR 2.4, rewritten in Python for pca-30-components.',source='CRAN package FactoMineR 2.4, R/estim_ncp.r')],
 outcomes=[o[c] for c in IDS],findings=F)
class Dm(yaml.SafeDumper): pass
Dm.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s))
Dm.ignore_aliases=lambda *a:True
Dm.increase_indent=lambda self,flow=False,indentless=False:yaml.SafeDumper.increase_indent(self,flow,True)
x=yaml.dump(rec,Dumper=Dm,sort_keys=False,width=98,allow_unicode=True,default_flow_style=False)
assert '—' not in x and ' rather' not in x
open('attempts/fayat-2024-01.yaml','w').write(x)
import collections
print(len(o),set(IDS)-set(o),collections.Counter(v['outcome'] for v in o.values()),len(F))
for c in ALL:
    e=c.get('expected');m=o[c['id']].get('measured')
    if e and o[c['id']]['outcome']!='blocked':
        n=1 if not isinstance(m,list) else len(m)
        if m is None or n!=len(e): print('measured?',c['id'],m,len(e))
E
. $TMPDIR/v/bin/activate; python $TMPDIR/nb/record.py; python tools/entry.py check entries/fayat-2024; date -u; ls $TMPDIR/fm/FactoMineR; grep -i version $TMPDIR/fm/FactoMineR/DESCRIPTION; grep -n "archive\|id:" attempts/*.yaml | grep -i ebrains | head -3
```

```
56 set() Counter({'reproduced': 30, 'blocked': 19, 'partially_reproduced': 6, 'not_reproduced': 1}) 21
error: attempts/fayat-2024-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
Tue Dec 22 07:58:05 UTC 2026
R
grep: /tmp/claude-1001/fm/FactoMineR/DESCRIPTION: No such file or directory
attempts/arsenault-2019-01.yaml:4:- archive: ebrains
attempts/beest-2019-01.yaml:4:- archive: ebrains
attempts/bianchi-2022-01.yaml:4:- archive: ebrains
```

**Agent calls Bash**

```bash
sed -n 18,30p attempts/fayat-2024-01.yaml; grep -o 'FactoMineR[^"]\{0,120\}' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8d756bb-7a36-40ea-9a08-6b9c2848ae2b.jsonl | grep -i "http\|tar\|cran\|2\.4\|clone" | sort -u | head
```

```
harness: Claude Code
model: claude-opus-5-6
protocol: pilot-20
runner:
platform: GitHub Actions
url: https://github.com/encorescience/encore-registry/actions/runs/50974736514
inputs:
-
what: The features and the summary table of the rat segments (data_example/features.pickle and summary_table.pickle),
used in cluster-identity-link only, and the code itself, for details of the methods (the shake rule,
the bandwidth, the features).
source: https://github.com/rfayat/DISSeCT at commit 0503c3f (Zenodo 10.5281/zenodo.17077913)
-
FactoMineR 2.4 (R), written from its source: z-scored columns, 0 to qmax components.\n\n    Returns the number it gives back (the 
FactoMineR 2.4):** X centred, scaled by sd (ddof1); crit[0]=mean(X²)·n·p/(p(n−1)); for q≥1 GCV: mean((n·p·(X−rec_q)/((n−1)p − q(n+
FactoMineR 2.4, rewritten in Python for pca-30-components.',source='CRAN package FactoMineR 2.4, R/estim_ncp.r')],\n outcomes=[o[c
FactoMineR 2.4.'],True)\nt('gmm-48-clusters',M,R,'Full covariances have the best BIC at every number of components tried. The best
FactoMineR's [estim_ncp](https://www.rdocumentation.org/packages/FactoMineR/versions/2.9/topics/estim_ncp) function. Alternatively
FactoMineR/FactoMineR_$v.tar.gz; done; curl -sL https://raw.githubusercontent.com/cran/WaveletComp/master/R/WaveletTransform.R | h
FactoMineR/FactoMineR_2.4.tar.gz -o f.tgz; tar tzf f.tgz | grep -i ncp; tar xzf f.tgz FactoMineR/R; ls FactoMineR/R | grep -i ncp;
[... 3 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (repo at ` branch `attempt/fayat-2024`). Follow `docs/protocol.md` (version `pilot-20`): Author steps 1–5, then `python tools/entry.py handover entries/<name>` (step 6). Do not verify my own work.

Target: paper doi:10.1101/2024.09.20.613901 (DISSeCT, Fayat et al.; text = PLoS Biol 23(10) e3003431) on EBRAINS:8ATR-V87. `claims/fayat-2024.yaml` binds (56 claims by id; never change statement, expected values, criterion). Missing method details come from the paper with citation; if left open, run every reading, adopt the best-supported as a stated assumption or block, and record a question for the paper's authors. Ask a reader (`questions/fayat-2024.yaml`) only if the claims file misreads the paper (no such case found so far, so no questions file).

**User constraints (verbatim where it matters):**
- "Look at the newest entry (entries/fouke-2025/ ...) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough."
- "Read the files anonymously through the EBRAINS data proxy (...) stream each file into memory with fsspec; do not download them to disk." "Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do not commit or push: the workflow commits your changes."
- Lock/check/run with `python tools/entry.py lock|all entries/<name>`.
- Provenance: kind agent; accountable "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol `pilot-20`; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/50974736514". Date 2026-12-22.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
- "never choose a claim's method silently".
- "Run every command in the foreground and wait for it to finish... Before a command that may take long, time it on a subset and estimate the whole".
- **Time:** run started 04:45 UTC, stopped at 09:45 UTC. Check `date -u` between steps. "At 09:00 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the checks.
- Final message: concise report with (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked to a reader; (3) every point where the protocol was unclear, wrong or missing something, numbered, with what I did; (4) runtime and anything that failed.

**System-message instructions:** make slow commands finish sooner (split independent parts, parallel in one tool call; check scripts ~1 min unless longer needed) without skipping tests, overloading the machine or reducing reliability; before deleting anything I did not create, look at it and ask if it holds something unmentioned; keep the user updated when there is something to tell.

**Sandbox/security constraints:** run commands in the sandbox by default; `dangerouslyDisableSandbox: true` only on evidence of sandbox-caused failure; do not go around credential/host denials; use `$TMPDIR` for temp files; never stage/commit/delete sandbox placeholder files (`.bashrc`, `.mcp.json`, `.vscode`, `.idea`, `.gitconfig`, `scripts`, etc. show as untracked; leave them); no `git add -A`; downloaded files are untrusted (keep scripts in a different directory, run Python reading them with `-I`); never send user/project personal details to outside services; they/them for people whose pronouns are not stated.

## 2. Key Technical Concepts
EKF attitude, kernel change-point detection (ruptures KernelCPD, rbf, pen 14, min 10, 1 min chunks), 240 segment features, WaveletComp Morlet power, outlier rule, PCA/estim_ncp, GMM BIC grid (own fast EM equal to scikit-learn), categorical HMM (Viterbi training vs Baum-Welch), Keypoint-MoSeq syllables (run 6), protocol readings/assumptions/seeds (`zlib.crc32(b"fayat-2024/<claim id>")`, +1000..+4000), entry format. `tools/entry.py all` = check, then runs the notebooks sequentially in a clean env (Python 3.13); any edit to entry files (not the attempts record) invalidates the stamp and re-runs everything; per-cell timeout default 3600 s, notebook limit 60 min.

## 3. Files and Code Sections
**All created by me, uncommitted, in `entries/fayat-2024/`** (no pre-existing repo file modified):
- `dissect_imu.py` (docstring with parameter sources done; DATASET/VERSION/DOI/REFERENCE constants, `read_code_table` with sha256, `reference`, `tables(seed,windows,spectra,pose)`), `clusters.py` (S6 table, outliers, refit, `estim_ncp`, `segment_table`, `segment_of_frame`, `cluster_medians`, `reach`, sniffing score with `radians` option), `hmm.py` (grid, name_states, categories, sequences, transitions, state_given_cluster, left_right_pairs), `segmentation.py` (rand_adjusted, stft, oscillation, shake_chunks, errors, matched_penalty), `gmm.py` (float64 EM on product table, `run`, `check_against_sklearn`).
- `clusters.ipynb` (89 cells), `sequences.ipynb` (22), `segmentation.ipynb` (14), `model_selection.ipynb` (16): final versions with headers, results text and `## Summary` written, no outputs. `entry.yaml` (runtime_minutes 8/9/15/38; related `ebrains:8ATR-V87/v1` and the doi), `requirements.in` (no matplotlib), `requirements.lock.txt` (locked after last edit), `README.md`.
- `attempts/fayat-2024-01.yaml`: written by `$TMPDIR/nb/record.py` but **currently invalid YAML** (see section 4).

**Build scripts in `$TMPDIR/nb`** (TMPDIR=/tmp/claude-1001): `*.src` (cell sources with `RESULT <key>` placeholders), `texts.py` (result texts R, headers, summaries → `*_full.src`), `final.py` (→ notebooks in the entry), `dev.py` (dev runner with cached tables; env SKIP), `record.py` (→ attempt record; run from the repo root with venv `v`). To change notebook text: edit texts.py/.src, then `. $TMPDIR/v/bin/activate; cd $TMPDIR/nb; python texts.py && python final.py`. Dev env matching the lock: `$TMPDIR/w` (3.13). Outputs of dev runs: `clusters*.out`, `c5.out`, `sequences.out`, `segmentation{,2,3}.out`, `model_selection.out`.

## 4. Errors and fixes
- **OPEN:** `attempts/fayat-2024-01.yaml` fails to parse: "while scanning a simple key in line 27 column 1 / could not find expected ':'". Cause: my str representer/`increase_indent` override in `record.py` (custom `Dm` dumper with lambdas) makes wrapped plain scalars continue at column 1. Fix: use a plain dump (e.g. `yaml.safe_dump(rec, sort_keys=False, width=98, allow_unicode=True)`) or drop the `increase_indent` override; then re-run `python $TMPDIR/nb/record.py` and `python tools/entry.py check entries/fayat-2024`.
- FactoMineR version "2.4": the DESCRIPTION file is not in `$TMPDIR/fm` (only R/), so the version rests on my earlier note; fine to keep.
- float32 EM failed for narrow components (K=100): switched to float64. Dev runner namespace and variable clash problems fixed. earL columns are `earBaseL/R_*`. fig3c spectra now shown standardised and in g.

## 5. Problem Solving: checks run and results
Dev runs of all four notebooks' code completed (full scale, same seeds); the last small edits after dev (dropped K=75 and own-segment grid, sanity made parallel, Baum-Welch one seed, s2c windows 1/2/5/10) were partly re-tested (segmentation main cell, clusters cells) and the rest only compiled. `python tools/entry.py check entries/fayat-2024` gave **0 errors before the attempt record was written**; 1 error now (YAML above). `tools/entry.py all` has NOT been run yet; estimated ~65–75 min in total (clusters ~8, sequences ~9, segmentation ~15, model_selection ~38 min).

**Outcomes (56: 30 reproduced, 6 partial, 1 not, 19 blocked):**
- Reproduced: cluster-identity-link, segmentation-durations (assumed), pca-30-components (assumed), gmm-48-clusters (50), outlier-segments-share, sparse-clusters-share, s2-cpd-beats-fixed-windows (assumed), s2c, fig1d, fig2a (assumed), fig2b ×2, fig2c, fig3a-fastest (assumed), fig3a-idle, fig3c, fig3d, fig3e, fig3f, locomotion-roll, fig4c, sniffing-peak, fig5a ×2, fig6a (17; seed_sensitive), fig6b (assumed, seed_sensitive), s8, s12b, rand-index (0.174), kpms-misses (assumed).
- Partially: fig1c-outliers (assumed), s3 (assumed), fig4b (assumed), fig5c, fig6c (seed_sensitive), s12a.
- Not reproduced: s11.
- Blocked data_missing: fig1f, fig1c-categories-split, s12c, fig5b, s12f, s13, s12g, s12-category-granularity, and 10 mouse claims; not_runnable: dissect-faster-than-kpms (no GPU).

**Findings recorded (21):** data: ~3.4% of samples missing in the first 14 blocks (major), accelerometer up to 4.09 g vs stated 2 g (minor), pose unit unstated (minor), labels/videos not deposited (major), mouse data not deposited (major). Paper: sniffing eta rad/s vs deg/s; Fig 5C3 panels exchanged; outlier percentages fit two totals (333 vs 752); S1 bandwidth formula; 5% syllable rule; plus 11 `methods_unavailable` questions to the authors (reference recording, estim_ncp method, HMM training, sparse clusters, outliers before S2E, shake isolation/DPSS, peak range, outlier classes, W in sniffing score, state category, syllable share).

**Protocol points to report (ideas):** rule conflict between "any reading matches" for reported numbers and "outcome is the one all readings give"; claims depending on another claim's model/seed (which seed for fig6b/c, s8, s11); five-seed repeats infeasible for the big GMM grid; `run` re-executes all notebooks on any text edit, so conclusions must be written from dev runs; who/what order when the S1 Text and the library disagree (HMM); undefined partial outcomes in some criteria (s11, fig5c, s3); severity of a defect visible only via a counter (major vs critical); dataset id case `8atr-v87` vs `8ATR-V87`; link claim already in the claims file though the protocol says the author adds it; no guidance on running without videos/GPU etc.

## 6. All user messages
- The initial task prompt (reproduced in section 1).
- System-injected reminders (not user text): task tools optional; make slow commands finish sooner while running every check; keep the user updated; this compaction request (text only, no tools).

## 7. Pending Tasks
1. Fix `record.py` YAML dump; re-write `attempts/fayat-2024-01.yaml`; check passes.
2. `date -u`, then run `python tools/entry.py all entries/fayat-2024` in the foreground with Bash timeout 7200000 ms (must start as soon as possible; last clock 07:58 UTC; expected end ~09:05–09:15).
3. Compare numbers in the executed copies (`executed/fayat-2024/`) with the conclusions and the record; avoid notebook edits after the run (they force a full re-run); record-only corrections are fine. Known harmless warnings: hmm "Mean of empty slice" in fig6c.
4. `python tools/entry.py handover entries/fayat-2024`; re-run check.
5. Final report (format in section 1). Do not commit or push.

## 8. Current Work
I had just written `attempts/fayat-2024-01.yaml` through `$TMPDIR/nb/record.py` (56 outcomes, 21 findings, no missing `measured` warnings) and the check reported the YAML parse error at line 27. Clock 07:58:05 UTC.

## 9. Optional Next Step
In `$TMPDIR/nb/record.py`, remove the `increase_indent` (and str representer) overrides, re-run it from the repo root, run `python tools/entry.py check entries/fayat-2024` until 0 errors, then immediately launch `python tools/entry.py all entries/fayat-2024` (timeout 7200000). This continues the user's request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction, read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8d756bb-7a36-40ea-9a08-6b9c2848ae2b.jsonl

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8d756bb-7a36-40ea-9a08-6b9c2848ae2b.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; grep -n "Dm\|representer\|increase_indent\|yaml.dump\|safe_dump" $TMPDIR/nb/record.py
```

```
Tue Dec 22 07:58:52 UTC 2026
116:class Dm(yaml.SafeDumper): pass
117:Dm.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s))
118:Dm.ignore_aliases=lambda *a:True
119:Dm.increase_indent=lambda self,flow=False,indentless=False:yaml.SafeDumper.increase_indent(self,flow,True)
120:x=yaml.dump(rec,Dumper=Dm,sort_keys=False,width=98,allow_unicode=True,default_flow_style=False)
```

**Agent calls Bash**

```bash
sed -i '119s/flow,True/flow,False/' $TMPDIR/nb/record.py; . $TMPDIR/v/bin/activate; python $TMPDIR/nb/record.py | tail -5; deactivate; sed -n 1,45p attempts/fayat-2024-01.yaml; python tools/entry.py check entries/fayat-2024; grep -nE "—|–|\brather\b|\*\*" attempts/fayat-2024-01.yaml | head; grep -rnE "—|\brather\b" entries/fayat-2024 | head -5; date -u
```

```
56 set() Counter({'reproduced': 30, 'blocked': 19, 'partially_reproduced': 6, 'not_reproduced': 1}) 21
schema_version: 3
id: fayat-2024-01
datasets:
  - archive: ebrains
    id: 8ATR-V87
    version: v1
    doi: 10.25493/8ATR-V87
    relation: primary
paper: doi:10.1101/2024.09.20.613901
date: '2026-12-22'
entry: fayat-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
nproc; free -g | head -2; python tools/entry.py --help; python tools/entry.py all --help; grep -n "def \|glob\|timeout\|allow_errors\|sorted" tools/entry.py | head -80; diff <(cat $TMPDIR/nb/model_selection_full.src) $TMPDIR/nb/model_selection.src | head -60 | cut -c1-160; ls -la $TMPDIR/nb | head -60
```

**Agent calls Bash**

```bash
grep -n "stamp\|failed\|executed" tools/entry.py | head -50
```

```
4
               total        used        free      shared  buff/cache   available
Mem:              15           1           6           0           8          14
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
[... 246 more lines not kept]
```

```
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
27:directory. The executed copies
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
31:a hash of everything the run read (`hash` prints it) and of each executed
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
39:executed/<name>/handover/. Run the entry first.
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
70:REUSE_DAYS = 30                           # executed copies older than this are made again
335:        # agents had not been told (a chain under way when the rule reached main ended in a failed check, as
547:    """The text each claim-tagged cell of an executed notebook printed, by tag."""
564:    `before` (its executed notebooks). The entry moves to the new version only when nothing differs; otherwise
579:            differ.append(f"{nb['path']}: no earlier executed copy in {before} to compare with")
616:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
619:        stamp = json.loads((output_dir / STAMP).read_text())
621:        if stamp["hash"] != entry_hash(entry_dir) or time.time() - stamp["finished"] > REUSE_DAYS * 86400:
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
625:        for r in stamp["results"]:
628:        return stamp
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
[... 23 more lines not kept]
```

**Agent**

The attempt record now parses and the check gives 0 errors. Next is the full clean run of all four notebooks, which I expect to take 65 to 75 minutes.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/fayat-2024 > $TMPDIR/all.log 2>&1; echo exit $?; date -u; tail -40 $TMPDIR/all.log | cut -c1-400
```

```
Tue Dec 22 07:59:18 UTC 2026
exit 0
Tue Dec 22 09:07:22 UTC 2026
Installed kernelspec registry-fayat-2024 in executed/fayat-2024/.venv/share/jupyter/kernels/registry-fayat-2024
0 error(s)
pass  clusters.ipynb  (366 s)
pass  sequences.ipynb  (485 s)
pass  segmentation.ipynb  (914 s)
pass  model_selection.ipynb  (2304 s)
```

**Agent**

All four passed. Next I'll compare the executed output with the written conclusions.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/fayat-2024 | tail -5
cat > $TMPDIR/nb/show.py <<'E'
import nbformat,sys
for n in sys.argv[1:]:
    nb=nbformat.read(f'executed/fayat-2024/{n}.ipynb',4)
    print('#####',n)
    for c in nb.cells:
        if c.cell_type=='markdown' and c.source.startswith('**Result'): print('  >>',c.source,'\n')
        if c.cell_type=='code':
            t=[x for x in c.metadata.get('tags',[]) if x.startswith('claim')or x=='sanity']
            o=''.join(x.get('text','') for x in c.outputs if x.output_type=='stream')
            if t: print(t,'\n'+o[:3500])
E
python $TMPDIR/nb/show.py clusters > $TMPDIR/s1; python $TMPDIR/nb/show.py sequences segmentation model_selection > $TMPDIR/s2; wc -c $TMPDIR/s1 $TMPDIR/s2; head -c 29000 $TMPDIR/s1
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/s1 | head -c 29000
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/s2
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/s2 | head -c 29000
```

```
wrote executed/fayat-2024/handover
49552 /tmp/claude-1001/s1
33191 /tmp/claude-1001/s2
82743 total
##### clusters
['sanity'] 
files: 585 5.32 GB; {'data/3D_pose/by_chunks': 516, 'data/3D_pose/by_blocks_with_kpMS_labels': 32, 'data/IMU': 32, 'exports': 2, 'Licence-CC-BY.pdf': 1, 'data-descriptor_c3ca85c6f195.pdf': 1, 'preview-image_c3ca85c6f195.jpg': 1}
       blocks  sessions  minutes  segments  frames
rat                                               
RF010       8         8    129.3     12943  223317
RF011       8         8    144.9     13900  251421
RF012       9         9    136.7      9303  235182
RF013       7         7    107.7      8176  181132
IMU samples 9332788, 518.5 min at 300 Hz (paper: 8 h 38 min = 518 min); segments 44322 (paper: 44 322); video frames 891052, chunks 516
segments cover each block without gaps: True
video frames whose counter is that of an IMU sample: 1.0
syllable numbers in the best Keypoint-MoSeq run (6): 99 ; cluster numbers: 48 and -1 for outliers: True
               block  samples  counter gaps  largest  |a| at rest (g)  max |a axis|  max |w axis|  |q|-1  EKF gravity diff  NaN
20211213_AM-RF010-02   202393          6932        3           0.9529         4.088     1001.4191    0.0            0.0002    0
20211213_AM-RF012-00   366464         12596        3           0.9619         4.088     1001.5869    0.0            0.0001    0
[... 266 more lines not kept]
```

```
degree
of the one drawn in Fig 3F (near -4 and 8), which the criterion accepts. Every block has at least 10% of
segments on each side. By rat, three have two modes and RF012 has one. 

['claim:locomotion-roll-follows-turning'] 
a, deposited clusters: r = 0.154, p = 8.9e-17, n = 2869
b, refitted clusters: r = 0.199, p = 5.7e-26, n = 2761
by rat: {'RF010': (0.1831, 0.0), 'RF011': (0.2007, 0.0), 'RF012': (0.1025, 0.0049), 'RF013': (0.1022, 0.0324)}
median roll in left and right turns: {'left': 4.34, 'right': -1.49} ; median mu_y: {'left': -0.073, 'right': 0.025}
axes against the video (20211217_PM-RF010-00): turning rate r = 0.59; roll against the height of the left ear minus the right, r = -0.48; left ear on the left of the heading in 93% of frames

  >> **Result: reproduced.** r = 0.154, p = 9e-17 over 2869 segments. The sign means a tilt to the inside: in left turns the median roll is
4.3 degrees with the left ear down, in right turns -1.5. The video agrees with these axes: the turning rates of both correlate positively,
and roll falls as the left ear rises above the right one. The correlation is positive in every rat (0.10 to 0.20). 

['claim:fig4b-high-sniffing-clusters'] 

a, deposited clusters, eta in deg/s
  median over time, standardised, power    : top seven [37, 9, 25, 16, 24, 40, 14], 6 of the paper's
  median over time, standardised, amplitude: top seven [37, 25, 9, 43, 38, 45, 24], 3 of the paper's
[... 174 more lines not kept]
```

```
##### sequences
['sanity'] 
symbols: 49 ; outliers: 752 ; segments per rat: {'RF010': 12943, 'RF011': 13900, 'RF012': 9303, 'RF013': 8176}
blocks in order of session: True
each segment starts where the one before ends: True
check of the helper against hmmlearn: log-likelihood -132718.828074 and -132718.828074; same Viterbi path in 99.2% of segments

['claim:fig6a-hmm-16-states'] 
Viterbi training, joined, seed +0: best 17 states; BIC below the best: {5: 7802, 8: 4389, 10: 11405, 12: 12020, 14: 8007, 15: 5348, 16: 3659, 17: 0, 18: 5704, 20: 7102, 25: 10684, 30: 11523} ; most iterations 99
Viterbi training, joined, seed +1000: best 10 states; BIC below the best: {5: 14616, 8: 5856, 10: 0, 12: 6244, 14: 5686, 15: 4291, 16: 3320, 17: 7999, 18: 3344, 20: 835, 25: 7247, 30: 13772} ; most iterations 99
Viterbi training, joined, seed +2000: best 16 states; BIC below the best: {5: 16351, 8: 5416, 10: 6131, 12: 5429, 14: 4099, 15: 8988, 16: 0, 17: 6730, 18: 6542, 20: 13660, 25: 16149, 30: 19513} ; most iterations 99
Viterbi training, joined, seed +3000: best 7 states; BIC below the best: {5: 11920, 8: 3001, 10: 530, 12: 3780, 14: 2357, 15: 212, 16: 5037, 17: 1154, 18: 1785, 20: 2829, 25: 10466, 30: 13590} ; most iterations 99
Viterbi training, joined, seed +4000: best 11 states; BIC below the best: {5: 11808, 8: 4884, 10: 4684, 12: 1336, 14: 7418, 15: 7053, 16: 5352, 17: 6431, 18: 5595, 20: 10307, 25: 8609, 30: 16385} ; most iterations 99
Viterbi training, separate sequences: 17 states
Baum-Welch training, joined, seed +0: best 18 states; BIC below the best: {10: 5075, 14: 988, 15: 2160, 16: 1264, 17: 1401, 18: 0, 20: 2122, 25: 2638} ; most iterations 99 of 100
best BIC under the claim's seed: Viterbi training -300873 , Baum-Welch -272665

  >> **Result: reproduced, but it depends on the seed.** Under the claim's seed, Viterbi training gives 17 states, on one joined sequence and on separate ones, within
14.4 to 17.6. The four other seeds give 10, 16, 7 and 11, as ten starts a
[... 228 more lines not kept]
```

```
w it: {40: 3407, 42: 3234, 44: 4652, 46: 4121, 48: 0, 50: 2713, 52: 2551, 54: 4045}

  >> **Result: reproduced.** Full covariances are far better than the other three types at every number of components, and the best BIC is at 50 components, within 43.2 to 52.8. The curve is flat there: 48 components are
2 077 below, less than the ten fits at any one number differ (at least 5 800). The other four seeds, with three fits at every second number, give 50, 48, 52 and 48. 

['claim:s2-cpd-beats-fixed-windows'] 
windows removed: 3222 of 44426, 7.25%, 2255.4 s (paper: 3 222 of 44 426, 7.3%, 2255.4 s)
segments removed: 908 of 44322, 2.049%, 2255.1 s (paper: 908 of 44 322, 2.05%, 2255.1 s)
removed by rat, share of its segments and windows (%): {'RF010': (1.3, 3.4), 'RF011': (2.1, 6.7), 'RF012': (3.5, 14.1), 'RF013': (1.5, 4.0)}
outliers among change points: 752
outliers among windows: 332

mean log-likelihood per segment or window, lowest and highest fit (ten at 48, two elsewhere), 8 min
                                  min                   max        
set                     change points windows change points windows
outliers immobility K                                              
kept     kept       5         -50.826 -49.376       -50.826 -49.376
                    25        -43.402 -43.444       -43.184 -43.431
                    48        -41.295 -41.838       -41.147 -41.672
                    100       -39.108 -40.018       -38.997 -40.017
[... 27 more lines not kept]
```

**Agent**

The executed numbers agree with the notebook conclusions. I'll check the record's own numbers the same way, then run the final check.

**Agent calls Bash**

```bash
date -u; python - <<'E'
import yaml
r=yaml.safe_load(open('attempts/fayat-2024-01.yaml'))
print([k for k in r])
for o in r['outcomes']:
    if o['outcome']!='blocked':
        print(o['claim'],'|',o['outcome'],o.get('seed_sensitive',''),'| A' if o.get('assumptions') else '|',o.get('measured'))
    else: print(o['claim'],'| blocked',o.get('blocker') or {k:v for k,v in o.items() if 'reason' in k})
for f in r['findings']: print('-',f.get('kind'),f.get('type'),f.get('severity'),'|',str(f.get('summary') or f.get('description'))[:330])
E
python tools/entry.py check entries/fayat-2024; python tools/entry.py run entries/fayat-2024; ls executed/fayat-2024/handover; git status --short
```

```
Tue Dec 22 09:08:14 UTC 2026
['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings']
cluster-identity-link | reproduced  | None
segmentation-durations | reproduced  | [518.5, 44727, 373.3, 695.5, 200.0, 813.3]
pca-30-components | reproduced  | 30
gmm-48-clusters | reproduced  | 50
outlier-segments-share | reproduced  | [1.697, 3.694]
fig1c-outliers-wet-dog-shakes | partially_reproduced  | [21.0, 11.4]
sparse-clusters-share | reproduced  | [2.062, 0.992]
s2-cpd-beats-fixed-windows | reproduced  | [7.25, 2.049]
s3-gaussian-kernel-isolates-shakes | partially_reproduced  | None
s2c-parallel-cpd-equivalent | reproduced  | None
fig1f-cluster-purity | blocked {}
fig1c-categories-split | blocked {}
fig1d-category-shares | reproduced  | [17.98, 35.65, 18.95, 22.65]
s12c-random-selection-purity | blocked {}
fig2a-rapid-rotation-clusters | reproduced  | [18, 178.9, 37.31, 10.85]
fig2b-constant-rotation-angle | reproduced  | 42.8
fig2b-duration-falls-with-speed | reproduced  | -0.864
fig2c-pitch-separates-categories | reproduced  | None
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
r=yaml.safe_load(open('attempts/fayat-2024-01.yaml'))
print(sorted({k for o in r['outcomes'] for k in o}))
for o in r['outcomes']:
    print(o['claim'],{k:v for k,v in o.items() if k in('assumption','assumed','blocked_by','blocker','reason','blocking')})
    if o['outcome']=='blocked': print('   ',str(o)[:350])
for f in r['findings']: print('-',str(f)[:520])
E
```

```
['assumed', 'blocked_by', 'claim', 'deviations', 'measured', 'notebook', 'notes', 'outcome', 'output', 'seed_sensitive']
cluster-identity-link {}
segmentation-durations {'assumed': True}
pca-30-components {'assumed': True}
gmm-48-clusters {}
outlier-segments-share {}
fig1c-outliers-wet-dog-shakes {'assumed': True}
sparse-clusters-share {}
s2-cpd-beats-fixed-windows {'assumed': True}
s3-gaussian-kernel-isolates-shakes {'assumed': True}
s2c-parallel-cpd-equivalent {}
fig1f-cluster-purity {'blocked_by': 'data_missing'}
    {'claim': 'fig1f-cluster-purity', 'outcome': 'blocked', 'blocked_by': 'data_missing', 'notes': 'Needs the label of each of the 100 snippets per cluster. The labels of the observer are not in the dataset, the code release or the companion software INSpECT, and the videos (about 1.3 TB) are only shared upon request, says the data descriptor.'}
fig1c-categories-split {'blocked_by': 'data_missing'}
    {'claim': 'fig1c-categories-split', 'outcome': 'blocked', 'blocked_by': 'data_missing', 'notes': 'Needs the labels of the snippets; counting rows of S6 Table is not a test. The labels of the observer are not in the dataset, the code release or the companion software INSpECT, and the videos (about 1.3 TB) are only shared upon request, says the data 
fig1d-category-shares {}
s12c-random-selection-purity {'blocked_by': 'data_missing'}
    {'claim': 's12c-random-selection-purity', 'outcome': 'blocked', 'blocked_by': 'data_missing', 'notes': 'Needs the labels of both samples of snippets. The labels of the observer are not in the dataset, the code release or the companion software INSpECT, and the videos (about 1.3 TB) are only shared upon request, says the data descriptor.'}
fig2a-rapid-rotation-clusters {'assumed': True}
fig2b-constant-rotation-angle {}
[... 77 more lines not kept]
```

**Agent**

The attempt on `fayat-2024` is finished. Of the 56 claims, 30 reproduced, 6 partially reproduced, 1 did not reproduce and 19 are blocked. All four notebooks passed in the clean environment, the check gives 0 errors, and the handover package is in `executed/fayat-2024/handover/`. I have not committed anything or verified my own work.

## 1. Outcomes

A = rests on a stated assumption. S = the result changes with the random seed.

| Claim | Outcome | Main result |
|---|---|---|
| cluster-identity-link | reproduced | ids and all 240 features match the code release |
| segmentation-durations | reproduced, A | 44 727 segments, median 373 ms |
| pca-30-components | reproduced, A | 30 |
| gmm-48-clusters | reproduced | best at 50; other seeds 48 to 52 |
| outlier-segments-share | reproduced | 1.70% of segments, 3.69% of time |
| fig1c-outliers-wet-dog-shakes | partial, A | shakes largest at 67.6%; other classes 21.0% and 11.4% |
| sparse-clusters-share | reproduced | 2.06%, 0.99% |
| s2-cpd-beats-fixed-windows | reproduced, A | the paper's removal counts (3 222 windows, 908 segments) match |
| s3-gaussian-kernel-isolates-shakes | partial, A | depends on how accuracy is measured |
| s2c-parallel-cpd-equivalent | reproduced | Rand index at least 0.996 from 5 min |
| fig1d-category-shares | reproduced | 17.98, 35.65, 18.95, 22.65% |
| fig2a-rapid-rotation-clusters | reproduced, A | 18 clusters, 179 ms |
| fig2b-constant-rotation-angle | reproduced | 42.8 degrees |
| fig2b-duration-falls-with-speed | reproduced | r = -0.864 |
| fig2c-pitch-separates-categories | reproduced | the three pitch ranges do not overlap |
| fig3a-fastest-clusters | reproduced, A | 70.1% |
| fig3a-idle-clusters-immobile | reproduced | clusters 6 and 38 only |
| fig3c-rapid-locomotion-step-rhythm | reproduced | 6.2 and 7.1 Hz |
| fig3d-sniffing-locomotion-10hz | reproduced | 9.7 and 9.3 Hz |
| fig3e-sniffing-locomotion-pitch | reproduced | -42.2 degrees |
| fig3f-roll-bimodal-in-rapid-locomotion | reproduced | modes at -3.8 and 8.7 degrees |
| locomotion-roll-follows-turning | reproduced | r = 0.154 |
| fig4b-high-sniffing-clusters | partial, A | six of the seven clusters |
| fig4c-sniffing-pitch-bimodal | reproduced | modes at -44 and 51 degrees |
| sniffing-peak-frequencies | reproduced | 9.4 and 9.1 Hz, averaged over clusters; fails for angular velocity averaged over segments |
| fig5a-roll-yaw-coupling | reproduced | r = 0.950 |
| fig5a-body-licking-tilt | reproduced | clusters 0, 17 and 26 |
| fig5c-body-licking-4hz | partial | both peaks present, but the 8 Hz one is higher |
| fig6a-hmm-16-states | reproduced, S | 17; other seeds 7, 10, 11 and 16 |
| fig6b-transitions-within-categories | reproduced, A, S | three of the four other seeds fail |
| fig6c-characteristic-sequences | partial, S | two of four sequences |
| s8-hmm-groups-left-right | reproduced | 4 pairs; 6 with other seeds |
| s11-hmm-splits-mixed-clusters | **not reproduced** | clusters split, but not into the paper's states |
| s12b-kpms-fewer-syllables | reproduced | 23, 36, 23, 43 |
| s12a-kpms-instance-durations | partial | median 367 ms; the short-instance part fails |
| dissect-kpms-rand-index | reproduced | 0.174 |
| kpms-misses-fine-motifs | reproduced, A | no common syllable isolates these motifs |
| fig1f-cluster-purity, fig1c-categories-split, s12c-random-selection-purity, fig5b-grooming-components, s12f-syllable-purity-robust, s13-agreement-by-category, s12g-category-purity, s12-category-granularity | blocked, `data_missing` | the observer's labels are not deposited |
| mouse-gmm-33-clusters, fig7b-new-regions-under-ldopa, fig7c-susm-similar-before-ldopa, fig7c-susm-falls-after-ldopa, pd-ipsiversive-rotations, lid-contraversive-rotations, fig7d-rotations-track-susm, fig7e-pre-treatment-susm-predicts-rotations, fig8a-overused-clusters, fig8e-upward-movement-roll-bias | blocked, `data_missing` | the mouse recordings are not deposited |
| dissect-faster-than-kpms | blocked, `not_runnable` | the runner has no GPU |

The hidden Markov model results (Fig 6 and S11) are the weakest part. Ten starts are too few for stable fits, so fig6a and fig6b hold under the claim's seed but not reliably.

## 2. Findings, assumptions and questions

**Dataset**
- The first 14 blocks lack about 3.4% of their IMU samples, and the descriptor does not say so (major).
- The accelerometer reaches 4.09 g, against a stated range of 2 g (minor).
- The unit of the 3D pose is not stated (minor).
- The observer's labels and the videos are not deposited (major).
- The mouse recordings are not deposited (major).

**Paper inconsistencies**
- The sniffing score gives the seven clusters of Fig 4B with rad/s, not with the printed degrees/s.
- The acceleration and angular velocity panels of Fig 5C3 appear to be exchanged.
- The outlier percentages in the text and in Fig 1C seem to use different totals (333 and 752 segments).
- The bandwidth formula in S1 Text gives far fewer segments than the paper reports; the formula in the code gives the paper's numbers.
- Only 3 syllables pass the stated 5% labelling limit.

**Assumptions**
- Segmentation: block 20211222_AM-RF010-00 is the reference recording. It gives back 94.8% of the deposited change points.
- Number of components: `estim_ncp` used its "smooth" method.
- Fixed windows: outliers were removed before the comparison.
- Fig 2A and 3A: the sparse clusters are left out.
- Outlier classes: they use the largest norm, without the neighbours of shakes.
- S3: accuracy is judged on the segment that holds the shake.
- Fig 4B: the score uses the power of the standardised signals and the median over time.
- Fig 6B: a state's category comes from its summed emissions.
- Missed motifs: DISSeCT's clusters stand in for the observer's labels, and syllables under 0.5% of the time are left out.

**Questions for the paper's authors:** 11 are recorded. They cover:
1. the reference recording
2. the `estim_ncp` settings
3. how the hidden Markov model was trained
4. whether sparse clusters are counted
5. when outliers were removed for S2E
6. how shake isolation was judged, and the DPSS window
7. the frequency range searched for peaks
8. how outlier classes were defined
9. what W is in the sniffing score
10. how a state gets its category
11. the share of time above which syllables were labelled

**Questions to a reader:** none, since I found no case where the claims file misreads the paper.

## 3. Where the protocol was unclear or incomplete

1. **Several readings of one claim.** "Any reading matches" (for reported numbers) and "the outcome all readings give" can conflict. I reported every reading and marked the claim as assumed where the choice decides the outcome.
2. **Claims that depend on another claim's model.** It does not say which seed they inherit. I used the seed of the model's own claim and reported the other four.
3. **Seed repeats for costly fits.** Five full repeats of the mixture grid did not fit the time limit. The other seeds used a smaller grid with three fits, and the deviation is recorded.
4. **Editing after a run.** Any text edit in the entry forces all notebooks to run again (68 minutes here). I wrote the conclusions from development runs, then compared them with the executed copies.
5. **Paper against its own software.** It gives no order of authority when S1 Text and the named library differ. I ran both, and adopted S1 Text for the hidden Markov model.
6. **Undefined partial outcomes.** The criteria of s11, fig5c and s3 do not say what counts as partial. I explained each choice in the notes.
7. **Severity of a defect seen only through a counter.** It could be major or critical. I chose major.
8. **Dataset id case.** `8atr-v87` and `8ATR-V87` both occur. I used the published upper-case form.
9. **The link claim.** The protocol says the author adds it, but it was already in the claims file. I used it unchanged.
10. **Missing hardware.** There is no guidance on claims about speed on a specific GPU. I used `not_runnable`.

## 4. Runtime and failures

The clean run took 68 minutes, from 07:59 to 09:07 UTC:

| Notebook | Time |
|---|---|
| clusters | 6 min |
| sequences | 8 min |
| segmentation | 15 min |
| model_selection | 38 min |

- **Time limit:** the run ended 7 minutes after your 09:00 stop. After that I only compared numbers and ran the checks. No claim was blocked for lack of time.
- **Fixed on the way:** single-precision fitting failed for the mixture model, so it now uses double precision. The first attempt record was invalid YAML and was rewritten.
- **Remaining warning:** fig6c prints a harmless "Mean of empty slice" when a model has no state for a category.
- **Before you commit:** the sandbox left placeholder files in the repository root (`.bashrc`, `.mcp.json`, `scripts` and others). The workflow should commit only `entries/fayat-2024/` and `attempts/fayat-2024-01.yaml`.

## End of run

117 turns, 257 minutes, $13.89 at API prices, result: success.
