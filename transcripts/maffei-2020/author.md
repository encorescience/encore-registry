# maffei-2020 · author · run 52105609201

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries claims attempts docs docs/archives tools | head -150
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/zenodo.md claims/maffei-2020.yaml
```

```
<persisted-output>
Output too large (51.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7930767d-0373-4773-ac3d-68fe75640c38/tool-results/byyt1ia30.txt

Preview (first 2KB):
Sun Dec 27 12:18:33 UTC 2026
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
[... 19 more lines not kept]
```

```
<persisted-output>
Output too large (107.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7930767d-0373-4773-ac3d-68fe75640c38/tool-results/bfn00u0a7.txt

Preview (first 2KB):
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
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
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/maffei-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Maffei et al. (2020), PLoS ONE, "Sensitivity of occipito-temporal cortex, premotor
2	# and Broca's areas to visible speech gestures in a familiar language",
3	# doi:10.1371/journal.pone.0234695, on Zenodo record 4575702.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the version of record as served by Europe PMC (PMC7304574, open access JATS XML
8	# flattened to text), in paper/10.1371-journal.pone.0234695.txt, with its Methods, Results, figure
9	# legends and Table 1. The supporting information is four example video clips (AVI), one per
10	# condition; no result rests on them. No PDF was supplied, so no figure image was read; what the
11	# figures show is taken from the legends and the Results. The paper links no code. Software named:
12	# SPM12 in MATLAB R2013 (fMRI), Caret5 (display), Presentation (stimuli).
13	#
14	# Dataset: the Data Availability statement cites doi:10.5281/zenodo.3881470 ("fMRI dataset related to
15	# the study ...", published 2020-06-06). Record 4575702 is a separate Zenodo record (its own concept
16	# record, 4575701) with the same title, listed as a supplement to this paper. Both descriptions say
17	# the dataset "includes SPM analyses for the contrasts of interest described in the paper". Only the
18	# titles and descriptions were read. Whether behaviour, stimuli or first-level data are there is the
19	# author's to find; those claims are included as findings of the paper.
20	#
[... 1224 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/zenodo.md; ls . paper entries claims attempts docs tools targets* | head -200; wc README.md docs/design.md paper/*; grep -rl "4575702" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
L=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))
for x in L:
    if '4575702' in json.dumps(x)[:3000]: print(json.dumps(x,indent=1)[:15000]); break
E
cat papers/datasets/maffei-2020.yaml papers/match/zenodo-4575702.yaml; ls papers/author-notes 2>/dev/null; ls questions | head -5; curl -s https://zenodo.org/api/records/4575702 | head -c 9000; echo; curl -s https://zenodo.org/api/records/3881470 | head -c 6000
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0234695.txt",
 "allow_large": true
}
```

**Agent calls Bash**

```bash
cat README.md | sed -n 30,158p; cat docs/design.md
```

**Agent calls Bash**

```bash
ls -la entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat attempts/fouke-2025-01.yaml | head -c 14000; python3 -c "
import json,glob
for f in glob.glob('entries/fouke-2025/*.ipynb'):
  n=json.load(open(f)); print(f,n['metadata'])
  for c in n['cells'][:6]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:1800]);print('---')
"
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

```
If you are an author of a paper listed here and think an attempt is wrong,
please [open an issue](https://github.com/encorescience/encore-registry/issues).

## Contents

- [`protocol.lock`](protocol.lock): the version of [encore-protocol](https://github.com/encorescience/encore-protocol) the registry runs. Its [`docs/protocol.md`](https://github.com/encorescience/encore-protocol/blob/main/docs/protocol.md) says what an author and a verifier do in an attempt, and its [`docs/design.md`](https://github.com/encorescience/encore-protocol/blob/main/docs/design.md) gives the design, phasing and open decisions.
- [`docs/pilot-notes.md`](docs/pilot-notes.md): what the pilot taught, by protocol version, and [`docs/pilot-notes/`](docs/pilot-notes): one file of notes per attempt.
- [`targets/dandisets.json`](targets/dandisets.json): the queue of targets,
  dandisets that name a paper, generated by
  [`tools/build_targets.py`](tools/build_targets.py) from the public DANDI API.
  [`targets/description_papers.yaml`](targets/description_papers.yaml) adds the
  papers that a dandiset's description, but not its metadata, names as the
  source of its data.
- [`targets/pilot.yaml`](targets/pilot.yaml): the eight targets for the pilot.
- [`claims/`](claims): for each target attempted, the findings of the paper
  that were tested.
- [`attempts/`](attempts): one record per attempt, with an outcome for each
  claim, whether or not it worked.
- [`entries/`](entries): the notebooks.
- The schemas for the files above are in encore-protocol's [`schemas/`](https://github.com/encorescience/encore-protocol/tree/main/schemas).
[... 409 more lines not kept]
```

```
total 140
drwxr-xr-x   2 runner runner  4096 Dec 27 12:05 .
drwxr-xr-x 623 runner runner 20480 Dec 27 12:05 ..
-rw-r--r--   1 runner runner  2144 Dec 27 12:05 README.md
-rw-r--r--   1 runner runner   907 Dec 27 12:05 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 27 12:05 omr.py
-rw-r--r--   1 runner runner 79403 Dec 27 12:05 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 27 12:05 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 27 12:05 requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
[... 402 more lines not kept]
```

**Agent**

Now the zips.

**Agent calls Bash**

```bash
date -u; python3 -V; python3 -c "import numpy,scipy,nibabel" ; uv --version; mkdir -p $TMPDIR/w; cd $TMPDIR/w; [ -d v ] || uv venv -q v; uv pip install -q -p v/bin/python numpy scipy fsspec aiohttp requests nibabel matplotlib pandas nilearn 2>&1 | tail -3
cat > ls.py <<'E'
import fsspec,zipfile,hashlib,io
for k in ['Lang','TimeRev','LangxTimeRev']:
    b=fsspec.open(f'https://zenodo.org/api/records/4575702/files/{k}.zip/content',block_size=2**20).open().read()
    print(k,len(b),hashlib.md5(b).hexdigest())
    z=zipfile.ZipFile(io.BytesIO(b))
    for i in z.infolist(): print('  ',i.filename,i.file_size,i.date_time)
E
v/bin/python -I ls.py
```

```
Sun Dec 27 12:18:54 UTC 2026
Python 3.13.18
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,nibabel
ModuleNotFoundError: No module named 'numpy'
uv 0.14.0 (x86_64-unknown-linux-gnu)
Lang 28442415 63b7b2a9f43078d33901e41d633b60cc
   Lang/ 0 (2020, 6, 6, 10, 40, 22)
   Lang/beta_0001.nii 2371932 (2015, 3, 30, 12, 51, 32)
   Lang/beta_0002.nii 2371932 (2015, 3, 30, 12, 51, 32)
   Lang/beta_0003.nii 2371932 (2015, 3, 30, 12, 51, 32)
   Lang/beta_0004.nii 2371932 (2015, 3, 30, 12, 51, 32)
   Lang/beta_0005.nii 2371932 (2015, 3, 30, 12, 51, 32)
   Lang/beta_0006.nii 2371932 (2015, 3, 30, 12, 51, 32)
   Lang/beta_0007.nii 2371932 (2015, 3, 30, 12, 51, 32)
   Lang/beta_0008.nii 2371932 (2015, 3, 30, 12, 51, 32)
   Lang/beta_0009.nii 2371932 (2015, 3, 30, 12, 51, 32)
   Lang/beta_0010.nii 2371932 (2015, 3, 30, 12, 51, 32)
   Lang/beta_0011.nii 2371932 (2015, 3, 30, 12, 51, 32)
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > spm.py <<'E'
import fsspec,zipfile,io,sys,numpy as np,scipy.io as sio
np.set_printoptions(linewidth=200,precision=4,suppress=True)
k=sys.argv[1]
b=fsspec.open(f'https://zenodo.org/api/records/4575702/files/{k}.zip/content',block_size=2**20).open().read()
z=zipfile.ZipFile(io.BytesIO(b))
S=sio.loadmat(io.BytesIO(z.read(f'{k}/SPM.mat')),struct_as_record=False,squeeze_me=True)['SPM']
def show(o,p='SPM',d=0):
    if isinstance(o,sio.matlab.mat_struct):
        for f in o._fieldnames: show(getattr(o,f),p+'.'+f,d+1)
    elif isinstance(o,np.ndarray) and o.dtype==object:
        print(p,'cell/struct',o.shape)
        for i,x in list(enumerate(o.ravel()))[:3]: show(x,f'{p}[{i}]',d+1)
    elif isinstance(o,np.ndarray): print(p,o.shape,o.dtype,o.ravel()[:16])
    else: print(p,type(o).__name__,str(o)[:200])
show(S)
print([str(v.fname) for v in S.xY.VY][:14])
print(S.xX.name)
for c in S.xCon: print(c.name,c.STAT,c.eidf,c.c.shape); print(c.c[:14])
E
v/bin/python -I spm.py Lang > lang.txt & v/bin/python -I spm.py TimeRev > tr.txt & v/bin/python -I spm.py LangxTimeRev >lx.txt; wait
cat lang.txt | cut -c1-260; diff lang.txt tr.txt | cut -c1-240 | head -120; echo =======; diff tr.txt lx.txt | cut -c1-240|head -80
```

**Agent calls Bash**

```bash
cd  cat docs/archives.md | head -80; sed -n 1,60p tools/entry.py; grep -n "def \|error(" tools/entry.py | head -120; ls schemas; grep -ln "spm12\|SPM12" entries/*/*.py | head; python3 -c "
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in n['cells'][6:10]+n['cells'][-3:]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:1500]);print('---')"
```

```
<persisted-output>
Output too large (61.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7930767d-0373-4773-ac3d-68fe75640c38/tool-results/bb11h24fs.txt

Preview (first 2KB):
Traceback (most recent call last):
  File "/tmp/claude-1001/w/spm.py", line 4, in <module>
    b=fsspec.open(f'https://zenodo.org/api/records/4575702/files/{k}.zip/content',block_size=2**20).open().read()
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/fsspec/implementations/http.py", line 643, in read
    self._fetch_all()
    ~~~~~~~~~~~~~~~^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/fsspec/asyn.py", line 217, in wrapper
    return sync(self.loop, func, *args, **kwargs)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/fsspec/asyn.py", line 106, in sync
    raise return_result
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/fsspec/asyn.py", line 59, in _runner
    result[0] = await coro
                ^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/fsspec/implementations/http.py", line 661, in async_fetch_all
    r.raise_for_status()
    ~~~~~~~~~~~~~~~~~~^^
[... 24 more lines not kept]
```

```
# Archives

The registry tests papers against data in public archives. It began with one,
the DANDI Archive. The protocol is written for any archive. What is particular
to an archive (how its datasets are named, versioned and read) is on its own
page, `docs/archives/<key>.md` ([dandi.md](archives/dandi.md) for DANDI), and
an agent is pointed to its archive's page. Older records cite a section of
this file (`docs/archives.md, "Dryad"`): that section is now
[archives/dryad.md](archives/dryad.md).

A dataset is keyed as `<archive>:<id>` and shown as `<LABEL>:<id>`, for example
`DANDI:000003`. Its files in this repository (`claims/`, `questions/`,
`transcripts/`, the `attempt/` branch, the paper store) are under its folder
name: the identifier alone for DANDI, which the registry began with, and
`<archive>-<id>` for any other archive. Each archive is an adapter, a module in `tools/archives/` ("Adding an archive",
below), and `tools/datasets.py` turns one form of a dataset's name into another.
The workflows take a dataset in any of these forms.

## Local and remote (`encore check`)

[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > zz.py <<'E'
import fsspec,zipfile,io,time,hashlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np,scipy.io as sio
K=['Lang','TimeRev','LangxTimeRev']
def raw(k):
    for a in range(6):
        try:
            with fsspec.open(f'https://zenodo.org/api/records/4575702/files/{k}.zip/content',block_size=2**20) as f: return zipfile.ZipFile(io.BytesIO(f.read()))
        except Exception as e: err=e; time.sleep(3*(a+1))
    raise err
def allz():
    with ThreadPoolExecutor(3) as p: return dict(zip(K,p.map(raw,K)))
def spm(z,k): return sio.loadmat(io.BytesIO(z.read(f'{k}/SPM.mat')),struct_as_record=False,squeeze_me=True)['SPM']
E
cat > spm.py <<'E'
import sys,os,contextlib; sys.path.insert(0,sys.argv[1])
from zz import *
np.set_printoptions(linewidth=220,precision=4,suppress=True)
def show(o,p,d=0):
    if '.private' in p: return
    if isinstance(o,sio.matlab.mat_struct):
        for f in o._fieldnames: show(getattr(o,f),p+'.'+f,d+1)
    elif isinstance(o,np.ndarray) and o.dtype==object:
        print(p,'cell/struct',o.shape)
        for i,x in list(enumerate(o.ravel()))[:2]: show(x,f'{p}[{i}]',d+1)
    elif isinstance(o,np.ndarray): print(p,o.shape,o.dtype,o.ravel()[:14])
    else: print(p,type(o).__name__,str(o)[:200])
t=time.time(); Z=allz(); print('load',time.time()-t,file=sys.stderr)
for k in K:
    with open(f'{sys.argv[1]}/{k}.txt','w') as f, contextlib.redirect_stdout(f):
        S=spm(Z[k],k); show(S,'SPM')
        print([(str(v.fname),str(v.descrip)) for v in S.xY.VY][::17]); print(list(S.xX.name))
        for c in np.atleast_1d(S.xCon): print(c.name,c.STAT,c.eidf,np.shape(c.c)); print(np.array(c.c)[:14])
E
v/bin/python -I spm.py $PWD
wc -c *.txt; grep -v 'factorial_design\|xCon\[1\]' Lang.txt | cut -c1-300 | head -230
```

**Agent calls Bash**

```bash
cd  for f in murris-2021/epi.py okuno-2025/flyfc.py uhlmann-2020/uhlmann.py; do grep -n "^def \|resel\|spm_P\|cluster" entries/$f | head -40; echo ==; done; cat schemas/attempt.schema.json | head -c 9000
```

```
load 106.11520552635193
 13134 Lang.txt
 13314 LangxTimeRev.txt
 13225 TimeRev.txt
 51783 lang.txt
 51886 lx.txt
     0 tr.txt
143342 total
SPM.xY.P (0,) uint8 []
SPM.xY.VY cell/struct (240,)
SPM.xY.VY[0].fname (0,) uint8 []
SPM.xY.VY[0].dim (3,) uint8 [79 95 79]
SPM.xY.VY[0].dt (2,) uint8 [16  0]
SPM.xY.VY[0].pinfo (3,) uint16 [  1   0 352]
SPM.xY.VY[0].mat (4, 4) int16 [  -2    0    0   80    0    2    0 -114    0    0    2  -72    0    0]
SPM.xY.VY[0].n (2,) uint8 [1 1]
SPM.xY.VY[0].descrip str Contrast 1: Lang_Corr_bin1
SPM.xY.VY[1].fname (0,) uint8 []
SPM.xY.VY[1].dim (3,) uint8 [79 95 79]
SPM.xY.VY[1].dt (2,) uint8 [16  0]
[... 207 more lines not kept]
```

```
49:def high_pass(n):
55:def run_tsnr(name):
106:def to_sitk(a, affine):
115:def sample(maps, affine, transform, grid, k):
128:def _method(metric, mask, shrink, smooth, share=None, seed=SEED):
141:def _linear(fixed, moving, transform, mask, metric="mutual information", shrink=(2, 1), smooth=(1.5, 0.7), step=0.5, share=0.3,
151:def _bspline(fixed, moving, first, mask, mesh):
162:def _near(brain, affine):
166:def _affine(center, matrix=np.eye(3), shift=(0, 0, 0)):
174:def register_reference(ref, monkey, seed=SEED):
197:def run_values(run, ref, chain, regions, seed=SEED):
223:def reference(monkey):
228:def transform_job(job):
234:def _build(kind, p, fixed):
241:def one_run(job):
252:def regions_of(monkey, files):
263:def all_runs(names, files, seeds=(0, 1000, 2000, 3000, 4000), workers=4):
==
97:def list_assets():
115:def open_nwb(s3):
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/maffei-2020; cat > entries/maffei-2020/visspeech.py <<'E'
"""Zenodo record 4575702 (version 4575702): three SPM12 group analyses of Maffei et al. (2020).

Loading, SPM's random field inference for an F-map, clusters, regions of interest, and t-contrasts per
time bin. Where each setting comes from:

- design, F-contrast, non-sphericity, smoothness, search volume: the deposited SPM.mat, as the claims
  file asks ("those of the deposited SPM analysis are used if it holds them").
- cluster-forming p < 0.001 and cluster-level FWE p < 0.05: criteria (Methods, fMRI analysis).
- region centres, 8 mm radius, p-FWE < 0.05/12: criteria (Methods, Regions of interest).
- 8 mm search around a coordinate of Table 1: criteria.
- 18-neighbour clusters and maxima, the three highest maxima per cluster more than 8 mm apart, the
  formulas of `ec_density`, `p_rf` and `p_peak`: SPM12's own (spm_clusters, spm_max, spm_list,
  spm_ECdensity, spm_P_RF, spm_P), written again here. SPM12 is the paper's software (Methods, fMRI
  data preprocessing).
- FDR: Benjamini-Hochberg over 12 bins (criteria).
"""

import gzip
import hashlib
import io
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor

import fsspec
import nibabel as nib
import numpy as np
import scipy.io as sio
from scipy import ndimage, stats
from scipy.special import gammaln

RECORD = "4575702"
URL = "https://zenodo.org/api/records/" + RECORD + "/files/{}.zip/content"
MD5 = {"Lang": "63b7b2a9f43078d33901e41d633b60cc", "TimeRev": "cfabda6a112ac567ae6e3dfcac50456d",
       "LangxTimeRev": "80a3bfdce7fd41238a173adfb272e631"}
NAMES = {"Lang": "language", "TimeRev": "rendering mode", "LangxTimeRev": "interaction"}
N_BINS, N_SUBJECTS = 12, 20
ALPHA_ROI = 0.05 / 12
NEIGHBOURS = ndimage.generate_binary_structure(3, 2)   # 18 neighbours, as spm_clusters and spm_max

ROIS = {"PMvi 1": (-48, 12, 9), "PMvi 2": (-51, 9, 9), "PMvs/PMd 1": (-39, 3, 54), "PMvs/PMd 2": (-48, 3, 42),
        "right BA6/BA44": (48, 18, 18), "MT+/V5 left": (-42, -66, 2), "MT+/V5 right": (42, -62, 6),
        "pITS left": (-50, -82, 0), "pITS right": (48, -78, -4), "FFA left": (-34, -62, -15),
        "FFA right": (34, -62, -15), "TVSA": (-57, -34, 14)}


# ---------------------------------------------------------------- loading

def read_zip(name, tries=8):
    """The bytes of one zip, read into memory and checked against the record's MD5."""
    for attempt in range(tries):
        try:
            with fsspec.open(URL.format(name), block_size=2**20) as f:
                data = f.read()
            if hashlib.md5(data).hexdigest() == MD5[name]:
                return data
            problem = ValueError(f"{name}.zip: MD5 differs from the record")
        except Exception as e:   # Zenodo returns 504 now and then
            problem = e
        time.sleep(5 * (attempt + 1))
    raise problem


def _nifti(z, path):
    img = nib.Nifti1Image.from_bytes(z.read(path))
    return np.asarray(img.dataobj, dtype=float), img.affine


def load_one(name):
    """One analysis: the maps, and what SPM.mat says of the design and the smoothness."""
    z = zipfile.ZipFile(io.BytesIO(read_zip(name)))
    spm = sio.loadmat(io.BytesIO(z.read(f"{name}/SPM.mat")), struct_as_record=False, squeeze_me=True)["SPM"]
    out = {"name": name, "files": [i.filename.split("/")[-1] for i in z.infolist() if not i.is_dir()]}
    out["mask"], out["affine"] = _nifti(z, f"{name}/mask.nii")
    out["mask"] = out["mask"] > 0
    out["beta"] = np.stack([_nifti(z, f"{name}/beta_{i:04d}.nii")[0] for i in range(1, 33)]).astype("f4")
    out["resms"] = _nifti(z, f"{name}/ResMS.nii")[0]
    out["F"] = {i: _nifti(z, f"{name}/spmF_{i:04d}.nii")[0] for i in (1, 2, 3)}
    out["contrasts"] = {i + 1: {"name": str(c.name), "c": np.asarray(c.c, float), "label": str(c.Vspm.descrip)}
                        for i, c in enumerate(np.atleast_1d(spm.xCon))}
    out["X"] = np.asarray(spm.xX.X, float)
    out["Bcov"] = np.asarray(spm.xX.Bcov, float)
    out["erdf"] = float(spm.xX.erdf)
    out["factors"] = np.asarray(spm.xX.I)
    out["column_names"] = [str(n) for n in spm.xX.name]
    out["inputs"] = [str(v.descrip) for v in spm.xY.VY]
    out["input_files"] = [str(v.fname) if np.size(v.fname) else "" for v in spm.xY.VY]
    out["h"] = np.asarray(spm.xVi.h, float)
    out["n_vi"] = len(np.atleast_1d(spm.xVi.Vi))
    V = spm.xVi.V
    out["V"] = np.asarray(V.toarray() if hasattr(V, "toarray") else V, float)
    out["fwhm"] = np.asarray(spm.xVol.FWHM, float)       # voxels
    out["resels"] = np.asarray(spm.xVol.R, float)
    out["n_voxels"] = int(spm.xVol.S)
    out["spm"] = str(spm.SPMid)
    out["design"] = str(spm.xsDes.Design)
    return out


def load_all():
    with ThreadPoolExecutor(3) as pool:
        return dict(zip(MD5, pool.map(load_one, MD5)))


# ---------------------------------------------------------------- coordinates

def voxel(m, xyz):
    return tuple(np.rint(np.linalg.solve(m["affine"], [*xyz, 1])[:3]).astype(int))


def mni(m, ijk):
    return tuple(int(v) for v in (m["affine"] @ [*ijk, 1])[:3])


def coordinates(m):
    grid = np.indices(m["mask"].shape).reshape(3, -1)
    return (m["affine"][:3, :3] @ grid + m["affine"][:3, 3:]).T.reshape(*m["mask"].shape, 3)


def sphere(m, xyz, radius=8.0):
    return (np.linalg.norm(coordinates(m) - np.array(xyz), axis=-1) <= radius) & m["mask"]


# ---------------------------------------------------------------- random field theory (SPM12)

def ec_density(F, df):
    """Euler characteristic densities of an F field for 0 to 3 dimensions (spm_ECdensity)."""
    k, v = df
    x = k * F / v
    a, b = 4 * np.log(2) / (2 * np.pi), gammaln(v / 2) + gammaln(k / 2)
    tail = (1 + x) ** (-(v + k - 2) / 2)
    return np.array([
        stats.f.sf(F, k, v),
        a**0.5 * np.exp(gammaln((v + k - 1) / 2) - b) * 2**0.5 * x ** ((k - 1) / 2) * tail,
        a * np.exp(gammaln((v + k - 2) / 2) - b) * x ** ((k - 2) / 2) * tail * ((v - 1) * x - (k - 1)),
        a**1.5 * np.exp(gammaln((v + k - 3) / 2) - b) * 2**-0.5 * x ** ((k - 3) / 2) * tail
        * ((v - 1) * (v - 2) * x**2 - (2 * v * k - v - k - 1) * x + (k - 1) * (k - 2))])


def p_rf(k_resels, F, df, resels):
    """FWE p of a cluster of at least k_resels above F, or of a peak F when k_resels is 0 (spm_P_RF)."""
    G = np.sqrt(np.pi) / np.exp(gammaln(np.arange(1, 5) / 2))
    ec = np.maximum(ec_density(F, df), np.finfo(float).eps) * G
    maxima = resels / G * ec
    p = 1.0
    if k_resels > 0:
        size = ec[0] * resels[3] / maxima[3]              # expected resels per cluster
        p = np.exp(-(np.exp(gammaln(2.5)) / size) ** (2 / 3) * k_resels ** (2 / 3))
    return float(-np.expm1(-(maxima.sum() + np.finfo(float).eps) * p))


def p_peak(F, df, resels, n_voxels):
    """Peak-level FWE p: the smaller of the random field and Bonferroni values (spm_P)."""
    return float(min(p_rf(0, F, df, resels), n_voxels * stats.f.sf(F, *df), 1))


def sphere_resels(m, radius=8.0):
    """Resels of a sphere (spm_resels, 'S'), with the analysis's FWHM."""
    r = radius / (np.prod(m["fwhm"]) ** (1 / 3) * 2.0)
    return np.array([1, 4 * r, 2 * np.pi * r**2, 4 / 3 * np.pi * r**3])


# ---------------------------------------------------------------- clusters and regions

def df_of(m):
    return N_BINS - 1, m["erdf"]


def threshold(m, p=0.001):
    return stats.f.isf(p, *df_of(m))


def local_maxima(m, F):
    """Voxels not lower than any of their 18 neighbours."""
    filled = np.where(m["mask"], np.nan_to_num(F), -np.inf)
    return m["mask"] & (filled >= ndimage.maximum_filter(filled, footprint=NEIGHBOURS, mode="constant", cval=-np.inf))


def spaced(peaks, distance=8.0, number=3):
    """SPM's standard listing: the highest maxima more than `distance` mm from those already listed."""
    kept = []
    for xyz, f in peaks:
        if len(kept) < number and all(np.linalg.norm(np.subtract(xyz, q)) > distance for q, _ in kept):
            kept.append((xyz, f))
    return kept


def clusters(m, F=None, p_form=0.001):
    """Clusters above the cluster-forming threshold, largest first, each with its FWE p and maxima."""
    F = m["F"][2] if F is None else F
    u = threshold(m, p_form)
    labels, n = ndimage.label(m["mask"] & (np.nan_to_num(F) > u), NEIGHBOURS)
    peaks = local_maxima(m, F)
    out = []
    for i in range(1, n + 1):
        where = labels == i
        k = int(where.sum())
        ijk = np.argwhere(where & peaks)
        maxima = sorted(((mni(m, v), float(F[tuple(v)])) for v in ijk), key=lambda t: -t[1])
        out.append({"k": k, "p": p_rf(k / np.prod(m["fwhm"]), u, df_of(m), m["resels"]),
                    "maxima": maxima, "where": where})
    return sorted(out, key=lambda c: -c["k"])


def near(maxima, xyz, radius=8.0):
    """The maximum nearest to a coordinate of Table 1 and within `radius` mm, or None."""
    found = [(float(np.linalg.norm(np.subtract(q, xyz))), q, f) for q, f in maxima]
    found = [t for t in found if t[0] <= radius]
    return min(found) if found else None


def roi_test(m, xyz, F=None):
    """Small-volume correction in an 8 mm sphere, at the peak and at the cluster level."""
    F = m["F"][2] if F is None else F
    inside = sphere(m, xyz)
    u, resels = threshold(m), sphere_resels(m)
    values = np.where(inside, np.nan_to_num(F), -np.inf)
    top = np.unravel_index(values.argmax(), values.shape)
    whole, _ = ndimage.label(m["mask"] & (np.nan_to_num(F) > u), NEIGHBOURS)
    parts, n = ndimage.label(inside & (np.nan_to_num(F) > u), NEIGHBOURS)
    k_in = max([int((parts == i).sum()) for i in range(1, n + 1)], default=0)
    k_whole = int((whole == whole[top]).sum()) if whole[top] else 0
    return {"voxels": int(inside.sum()), "F": float(F[top]), "peak": mni(m, top),
            "p_uncorrected": float(stats.f.sf(F[top], *df_of(m))),
            "p_peak": p_peak(float(F[top]), df_of(m), resels, int(inside.sum())),
            "k_inside": k_in, "k_whole": k_whole,
            "p_cluster": p_rf(k_in / np.prod(m["fwhm"]), u, df_of(m), resels) if k_in else 1.0}


# ---------------------------------------------------------------- time bins

def bin_contrasts():
    """One row per bin: the group mean of the contrast in that bin (bin effect plus mean subject effect)."""
    return np.hstack([np.eye(N_BINS), np.full((N_BINS, N_SUBJECTS), 1 / N_SUBJECTS)])


def bh(p):
    """Benjamini-Hochberg adjusted p-values."""
    p = np.asarray(p, float)
    order = np.argsort(p)
    q = np.minimum.accumulate((p[order] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    out = np.empty_like(q)
    out[order] = np.minimum(q, 1)
    return out


def bins_at(m, xyz):
    """Mean, standard error, t, p and FDR-adjusted p of the contrast in each bin at one voxel."""
    v, C = voxel(m, xyz), bin_contrasts()
    mean = C @ m["beta"][(slice(None), *v)].astype(float)
    se = np.sqrt(m["resms"][v] * np.einsum("ij,jk,ik->i", C, m["Bcov"], C))
    t = mean / se
    p = 2 * stats.t.sf(np.abs(t), m["erdf"])
    return {"mean": mean, "se": se, "t": t, "p": p, "q": bh(p)}
E
sed -i '/^import gzip$/d' entries/maffei-2020/visspeech.py
cd $TMPDIR/w; E=entries/maffei-2020
cat > cache.py <<'X'
import sys,pickle,time; sys.path.insert(0,sys.argv[1])
import visspeech as v
t=time.time(); D=v.load_all(); print(time.time()-t); pickle.dump(D,open(sys.argv[2],'wb'))
X
cat > a1.py <<'X'
import sys,pickle; sys.path.insert(0,sys.argv[1])
import visspeech as v, numpy as np
D=pickle.load(open(sys.argv[2],'rb')); np.set_printoptions(linewidth=200,precision=3,suppress=True)
for n,m in D.items():
    M=m['mask']; print('\n##',n,m['spm'],m['design'],M.sum(),m['n_voxels'],'fwhm mm',m['fwhm']*2,m['resels'],'erdf',m['erdf'],'nVi',m['n_vi'],'h',m['h'])
    print(m['input_files'][:2],m['inputs'][0],m['inputs'][-1],[(i,c['name'],c['label'],c['c'].shape) for i,c in m['contrasts'].items()])
    print('F maps max diff',[float(np.nanmax(abs(m['F'][i]-m['F'][2])[M])) for i in (1,3)],'median ResMS',np.median(m['resms'][M]))
    c=m['contrasts'][2]['c']; b=m['beta'][:,M].astype(float); cb=c.T@b
    F=(cb*np.linalg.solve(c.T@m['Bcov']@c,cb)).sum(0)/11/m['resms'][M]
    print('F recomputed max reldiff',np.max(abs(F-m['F'][2][M])/m['F'][2][M]),'thr',v.threshold(m))
    for c in v.clusters(m)[:9]: print(c['k'],'%.2g'%c['p'],[(p,round(f,2)) for p,f in v.spaced(c['maxima'])], len(c['maxima']))
    for r,x in v.ROIS.items():
        q=v.roi_test(m,x); print(f"{r:16s} vox {q['voxels']} F {q['F']:.2f} {q['peak']} punc {q['p_uncorrected']:.2g} ppk {q['p_peak']:.3g} kin {q['k_inside']} kw {q['k_whole']} pcl {q['p_cluster']:.3g}", '*' if min(q['p_peak'],q['p_cluster'])<v.ALPHA_ROI else '')
X
time v/bin/python -I cache.py $E $PWD/d.pkl && time v/bin/python -I a1.py $E $PWD/d.pkl
```

```
58.31712770462036

real	1m0.398s
user	0m3.545s
sys	0m0.655s

## Lang SPM12: spm_spm (v6015) Flexible factorial 172934 172934 fwhm mm [11.444 11.495 10.488] [  1.     43.515 416.103 926.533] erdf 208.99999999999883 nVi 12 h [1.144 1.209 0.996 1.14  1.1   0.712 0.792 0.862 0.929 0.883 1.132 1.112]
['', ''] Contrast 1: Lang_Corr_bin1 Contrast 12: Lang_Corr_bin12 [(1, 'CondXbin', 'SPM{F_[11.0,209.0]} - contrast 1: CondXbin', (32, 11)), (2, 'contrast of interest', 'SPM{F_[11.0,209.0]} - contrast 2: condxbin 1', (32, 11)), (3, 'ALL', 'SPM{F_[11.0,209.0]} - contrast 3: ALL', (32, 12))]
F maps max diff [0.0, 0.0] median ResMS 0.0014510047922771411
F recomputed max reldiff 1.1579928357386511e-07 thr 2.997494346180008
353 4.9e-05 [((38, -72, -4), 5.33), ((38, -74, -12), 4.95), ((40, -80, 10), 3.7)] 7
265 0.00046 [((-34, -66, -14), 6.44), ((-34, -80, -14), 3.5)] 2
169 0.0071 [((0, -64, 44), 4.06), ((-8, -60, 44), 3.67), ((-4, -52, 42), 3.44)] 3
84 0.13 [((-44, 6, 50), 4.54)] 1
45 0.52 [((-12, -94, 22), 3.7)] 1
37 0.66 [((52, -4, -14), 4.06)] 2
34 0.72 [((-38, -74, 36), 3.53)] 1
34 0.72 [((-54, -2, -12), 3.77)] 2
32 0.75 [((22, -18, -20), 3.63), ((22, -10, -16), 3.5)] 2
PMvi 1           vox 256 F 1.32 (-42, 10, 12) punc 0.21 ppk 0.801 kin 0 kw 0 pcl 1 
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=entries/maffei-2020
cat > a2.py <<'X'
import sys,pickle; sys.path.insert(0,sys.argv[1])
import visspeech as v, numpy as np
from scipy import stats
D=pickle.load(open(sys.argv[2],'rb')); np.set_printoptions(linewidth=200,precision=3,suppress=True)
def pr(n,l,x):
    r=v.bins_at(D[n],x); f=D[n]['F'][2][v.voxel(D[n],x)]
    print(f'{n} {l} {x} F {f:.2f} p {stats.f.sf(f,11,209):.2g}'); 
    for k in ('mean','t','p','q'): print('  ',k,r[k])
    print('   sum of bins (min-norm check)', r['mean'].sum())
for l,x in dict(FGaL=(-34,-66,-14),FGaR=(38,-74,-12),OTS=(38,-72,-4),IOGL=(-34,-80,-14),IOGR=(40,-80,10),PreCu=(0,-64,44),PMvs=(-44,6,50)).items(): pr('Lang',l,x)
for l,x in dict(IPSR=(30,-68,42),FGb=(-30,-60,-4),IPSL=(-24,-66,60),IFG=(-40,38,10),LG=(-18,-62,0),PMvi=(-56,10,6)).items(): pr('TimeRev',l,x)
for l,x in dict(IFG=(-40,38,10),LG=(-18,-62,0),PMvi=(-56,10,6)).items(): pr('LangxTimeRev',l,x); pr('Lang',l,x)
S=[np.median(m['resms'][m['mask']]) for m in D.values()]; print(S)
m=D['Lang']; print('X col sums',m['X'].sum(0)[:14], m['factors'][:14].tolist())
print('V offdiag',[np.abs(m['V']-np.diag(np.diag(m['V']))).max() for m in D.values()])
A,B=[D[n]['F'][2] for n in ('Lang','TimeRev')]
X
v/bin/python -I a2.py $E $PWD/d.pkl
grep -n "factorial_design\|swd" Lang.txt | cut -c1-200 | head; grep -c . Lang.txt; strings -n 6 /dev/null; v/bin/python -I - <<X
import pickle;D=pickle.load(open('$PWD/d.pkl','rb'))
for m in D.values(): print(m['files'][32:],m['column_names'][11:14])
X
```

```
Lang FGaL (-34, -66, -14) F 6.44 p 3.6e-09
   mean [ 0.037  0.039  0.03   0.011 -0.007 -0.03  -0.019 -0.025  0.01  -0.008 -0.007 -0.011]
   t [ 3.683  3.775  3.203  1.114 -0.732 -3.763 -2.246 -2.859  1.102 -0.852 -0.682 -1.12 ]
   p [0.    0.    0.002 0.266 0.465 0.    0.026 0.005 0.272 0.395 0.496 0.264]
   q [0.001 0.001 0.005 0.362 0.496 0.001 0.052 0.011 0.362 0.474 0.496 0.362]
   sum of bins (min-norm check) 0.021210396313108504
Lang FGaR (38, -74, -12) F 4.95 p 8.1e-07
   mean [ 0.029  0.026  0.024  0.034  0.017 -0.01  -0.016 -0.021  0.012 -0.008  0.001 -0.022]
   t [ 2.965  2.514  2.612  3.397  1.745 -1.312 -1.963 -2.475  1.313 -0.941  0.134 -2.271]
   p [0.003 0.013 0.01  0.001 0.082 0.191 0.051 0.014 0.191 0.348 0.893 0.024]
   q [0.02  0.034 0.034 0.01  0.124 0.229 0.087 0.034 0.229 0.379 0.893 0.048]
   sum of bins (min-norm check) 0.06449918477155737
Lang OTS (38, -72, -4) F 5.33 p 2e-07
   mean [ 0.008  0.019  0.024  0.023  0.016 -0.004 -0.01  -0.013  0.002 -0.002 -0.007 -0.015]
   t [ 1.169  2.836  4.022  3.557  2.456 -0.695 -1.868 -2.274  0.259 -0.418 -1.064 -2.351]
   p [0.244 0.005 0.    0.    0.015 0.488 0.063 0.024 0.796 0.676 0.289 0.02 ]
   q [0.365 0.02  0.001 0.003 0.045 0.585 0.108 0.048 0.796 0.738 0.385 0.047]
   sum of bins (min-norm check) 0.04011490174452774
Lang IOGL (-34, -80, -14) F 3.50 p 0.00017
   mean [ 0.035  0.023  0.018  0.012 -0.017 -0.028 -0.022 -0.012  0.015 -0.003 -0.018 -0.021]
[... 103 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/ed0ed90ece757f5bfafd51450c357da3/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=entries/maffei-2020
cat > a3.py <<'X'
import sys,pickle; sys.path.insert(0,sys.argv[1])
import visspeech as v, numpy as np
from scipy import stats
D=pickle.load(open(sys.argv[2],'rb')); np.set_printoptions(linewidth=200,precision=3,suppress=True)
def approx(m,xyz):
    r=v.bins_at(m,xyz); q=v.voxel(m,xyz); V=np.diag(m['V'])[:12]; s=m['beta'][(slice(12,32),*q)].astype(float)
    res=m['resms'][q]; vs=max(0,s.var(ddof=1)-res/np.sum(1/V)); se=np.sqrt((vs+res*V)/20); t=r['mean']/se; p=2*stats.t.sf(abs(t),19)
    return vs/res,t,p,v.bh(p)
P=dict(Lang=[(-34,-66,-14),(38,-72,-4),(-34,-80,-14),(40,-80,10),(0,-64,44),(-44,6,50)],TimeRev=[(30,-68,42),(-30,-60,-4),(-24,-66,60)],LangxTimeRev=[(-40,38,10),(-18,-62,0),(-56,10,6)])
for n,l in P.items():
    print(n,'V',np.diag(D[n]['V'])[:12], 'repeat', np.allclose(np.diag(D[n]['V'])[:12],np.diag(D[n]['V'])[12:24]))
    for x in l:
        a=approx(D[n],x); print(x,'vs/res %.2f'%a[0]); print('  t',a[1]);print('  p',a[2]);print('  q',a[3])
L,T,I=[D[n] for n in v.MD5]
def cond(xyz):
    l,t,i=[v.bins_at(m,xyz)['mean'] for m in (L,T,I)]
    return dict(IF=(l+t+i)/4,IB=(l-t-i)/4,AF=(-l+t-i)/4,AB=(-l-t+i)/4)
for x in [(-18,-62,0),(-56,10,6),(-40,38,10)]:
    print(x); [print('  ',k,w*1e3) for k,w in cond(x).items()]
X
v/bin/python -I a3.py $E $PWD/d.pkl
```

```
Lang V [1.143 1.208 0.995 1.139 1.099 0.712 0.791 0.861 0.928 0.882 1.131 1.111] repeat True
(-34, -66, -14) vs/res 0.42
  t [ 3.153  3.255  2.689  0.954 -0.623 -2.989 -1.818 -2.348  0.916 -0.703 -0.583 -0.955]
  p [0.005 0.004 0.015 0.352 0.541 0.008 0.085 0.03  0.371 0.491 0.567 0.352]
  q [0.03  0.03  0.044 0.495 0.567 0.03  0.17  0.072 0.495 0.567 0.567 0.495]
(38, -72, -4) vs/res 0.45
  t [ 0.992  2.424  3.344  3.016  2.072 -0.545 -1.494 -1.846  0.213 -0.341 -0.901 -1.986]
  p [0.334 0.025 0.003 0.007 0.052 0.592 0.152 0.08  0.833 0.737 0.379 0.062]
  q [0.5   0.102 0.041 0.043 0.148 0.71  0.26  0.161 0.833 0.804 0.505 0.148]
(-34, -80, -14) vs/res 0.31
  t [ 2.573  1.669  1.399  0.867 -1.259 -2.428 -1.86  -0.973  1.211 -0.276 -1.316 -1.585]
  p [0.019 0.111 0.178 0.397 0.223 0.025 0.078 0.343 0.241 0.786 0.204 0.129]
  q [0.152 0.311 0.321 0.433 0.321 0.152 0.311 0.411 0.321 0.786 0.321 0.311]
(40, -80, 10) vs/res 0.50
  t [ 2.048  1.951  2.923  1.016  0.643 -1.384  0.125 -0.691  0.234 -0.597 -0.8   -2.546]
  p [0.055 0.066 0.009 0.323 0.528 0.182 0.902 0.498 0.817 0.558 0.434 0.02 ]
  q [0.198 0.198 0.105 0.645 0.669 0.438 0.902 0.669 0.892 0.669 0.669 0.118]
(0, -64, 44) vs/res 0.82
  t [-0.746 -0.301 -2.406 -3.441 -0.962  0.394  1.671  1.405  0.616 -0.497 -0.623  0.627]
  p [0.465 0.767 0.026 0.003 0.348 0.698 0.111 0.176 0.545 0.625 0.541 0.538]
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))['properties']
print(json.dumps(s['outcomes']['items']['properties'],indent=0)[2200:6000]); print(json.dumps(s['findings'],indent=0)[:5000]); print(json.dumps(s.get('inputs')))
E
sed -n 480,505p tools/entry.py; ls entries | xargs -I{} sh -c 'grep -l "zenodo:" entries/{}/entry.yaml' | head -2 | xargs cat; f=$(grep -l "archive: zenodo" attempts/*.yaml | tail -1); echo $f; sed -n 1,25p $f
```

```
nt",
"methods_underspecified",
"data_unreadable",
"dataset_missing",
"too_large",
"not_runnable",
"other"
]
},
"reason": {
"type": "string",
"minLength": 1
}
}
}
}
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
B=$(ls -d /tmp/claude-1001/bundled-skills/*/*/dataviz | head -1); grep -n -i "categorical" -A14 $B/references/palette.md | head -50; date -u
cd $TMPDIR/w; E=entries/maffei-2020
cat > a4.py <<'X'
import sys,pickle; sys.path.insert(0,sys.argv[1])
import visspeech as v, numpy as np
D=pickle.load(open(sys.argv[2],'rb')); np.set_printoptions(linewidth=200,precision=2,suppress=True)
print(D['Lang']['factors'].max(0))
# extra: interaction max inside the PMvi rendering cluster; fga/fgb
cl={n:v.clusters(m) for n,m in D.items()}
c=[c for c in cl['TimeRev'] if c['k']==111][0]; F=D['LangxTimeRev']['F'][2]; w=c['where']; print('int F max in PMvi cluster',F[w].max(), 'median',np.median(F[w]))
for n,x in [('Lang',(-34,-66,-14))]:
    a=[c for c in cl['Lang'] if c['k']==265][0]['where']; b=[c for c in cl['TimeRev'] if c['k']==137][0]['where']
    X=v.coordinates(D['Lang']); d=np.linalg.norm(X[a][:,None]-X[b][None],axis=-1); print('overlap',(a&b).sum(),'min dist',d.min())
X
v/bin/python -I a4.py $E $PWD/d.pkl
```

```
21:  --series-1:       #257de0;   /* categorical slot 1 */
22-  /* ...only the roles this chart uses */
23-}
24-@media (prefers-color-scheme: dark) {
25-  :root:where(:not([data-theme="light"])) .viz-root {
26-    color-scheme: dark;
27-    --surface-1:      #191919;
28-    --text-primary:   #efefef;
29-    --text-secondary: #9c9c9c;
30-    --series-1:       #338ced;
31-  }
32-}
33-:root[data-theme="dark"] .viz-root {
34-  color-scheme: dark;
35-  --surface-1:      #191919;
--
47:## Categorical palette
48-
49-Both modes are selected. The dark column is the same eight hues stepped for the
50-dark surface, not a separate palette:
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/maffei-2020; python3 - <<'E'
p='visspeech.py'; s=open(p).read()
s=s.replace('''def _nifti(z, path):''','''def open_zip(name, tries=8):
    """A zip opened in place: only the parts that are read are fetched."""
    for attempt in range(tries):
        try:
            return zipfile.ZipFile(fsspec.open(URL.format(name), block_size=2**20).open())
        except Exception as e:
            problem = e
            time.sleep(5 * (attempt + 1))
    raise problem


def record(number, tries=8):
    """A record's metadata from Zenodo's API."""
    for attempt in range(tries):
        try:
            with fsspec.open(f"https://zenodo.org/api/records/{number}") as f:
                return json.loads(f.read())
        except Exception as e:
            problem = e
            time.sleep(5 * (attempt + 1))
    raise problem


def _nifti(z, path):''')
s=s.replace("import hashlib\nimport io\n","import hashlib\nimport io\nimport json\n")
s=s.replace('''    out["fwhm"] =''','''    Cy = np.asarray(spm.xVi.Cy, float)
    R = np.eye(len(Cy)) - out["X"] @ np.linalg.pinv(out["X"])
    blocks = (R @ Cy @ R).reshape(N_SUBJECTS, N_BINS, N_SUBJECTS, N_BINS)
    within = np.mean([blocks[i, :, i, :] for i in range(N_SUBJECTS)], axis=0)
    out["residual_correlation"] = within / np.sqrt(np.outer(np.diag(within), np.diag(within)))
    out["fwhm"] =''',1)
s=s.replace('''def bins_at(m, xyz):''','''def across_participants(m, xyz):
    """An approximation of a one-sample t(19) per bin, which needs per-participant values not deposited.

    The variance between participants in a bin is taken as the variance of the participant effects (their
    estimation error removed) plus the group model's residual variance in that bin.
    """
    v = voxel(m, xyz)
    V, res = np.diag(m["V"])[:N_BINS], m["resms"][v]
    people = m["beta"][(slice(N_BINS, N_BINS + N_SUBJECTS), *v)].astype(float)
    between = max(0.0, people.var(ddof=1) - res / np.sum(1 / V))
    mean = bins_at(m, xyz)["mean"]
    t = mean / np.sqrt((between + res * V) / N_SUBJECTS)
    p = 2 * stats.t.sf(np.abs(t), N_SUBJECTS - 1)
    return {"mean": mean, "t": t, "p": p, "q": bh(p)}


def simple_effects(maps, xyz):
    """Group means per bin rebuilt from the three contrasts (+1/-1 weights on IF, IB, AF, AB in each).

    The mean of the four conditions is not deposited, so conditions are given relative to it.
    """
    lang, mode, inter = (bins_at(maps[n], xyz)["mean"] for n in MD5)
    return {"IF": (lang + mode + inter) / 4, "IB": (lang - mode - inter) / 4,
            "AF": (-lang + mode - inter) / 4, "AB": (-lang - mode + inter) / 4}


def bins_at(m, xyz):''')
open(p,'w').write(s)
E
printf 'aiohttp\nfsspec\nmatplotlib\nnibabel\nnumpy\npandas\nrequests\nscipy\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: maffei-2020
type: reproduction
title: Brain sensitivity to visible speech in a familiar language (Maffei et al. 2020)
description: Tests the fMRI findings of Maffei and colleagues (2020) on Zenodo record 4575702, which holds
  the group SPM analyses of three contrasts (language, rendering mode and their interaction) over 12
  time bins in 20 participants who watched silent speech clips. It repeats the cluster and region of
  interest inference of the paper's Table 1 and tests the contrasts in each time bin. The behavioural
  data, the clips, the all-stimuli contrast and the participants' images are not in the record.
license: Apache-2.0
notebooks:
- path: reproduce_maffei_2020.ipynb
  title: Reproducing Maffei et al. (2020) from Zenodo record 4575702
  runtime_minutes: 3
helpers:
- visspeech.py
related:
- id: zenodo:4575702/4575702
  relation: uses_data
- id: doi:10.1371/journal.pone.0234695
  relation: reproduces
E
cat > $TMPDIR/w/build.py <<'E'
import nbformat as nbf, sys
C=[]
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s,tag=None): C.append(nbf.v4.new_code_cell(s.strip(),metadata={'tags':[tag]} if tag else {}))
exec(open(sys.argv[1]).read())
nb=nbf.v4.new_notebook(cells=C,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
for i,c in enumerate(nb.cells): c['id']=f'cell-{i:03d}'
nbf.write(nb,sys.argv[2])
E
cat > $TMPDIR/w/cells.py <<'E'
md('''
# Reproducing Maffei et al. (2020) from Zenodo record 4575702

**Paper.** Maffei V, Indovina I, Mazzarella E, Giusti MA, Macaluso E, Lacquaniti F, Viviani P (2020). Sensitivity of
occipito-temporal cortex, premotor and Broca's areas to visible speech gestures in a familiar language. *PLoS ONE*.
[doi:10.1371/journal.pone.0234695](https://doi.org/10.1371/journal.pone.0234695). The claims file was written from the
version of record as Europe PMC serves it (PMC7304574), without figure images.

**Dataset.** [Zenodo record 4575702](https://zenodo.org/records/4575702), doi:10.5281/zenodo.4575702. A record id pins a
version, and this deposit has one version. The paper cites another record, 3881470; its three files have the same MD5
(shown below), so the choice between them changes nothing. Files read, whole and in memory, each checked against the
record's MD5:

| File | MD5 |
|---|---|
| Lang.zip | 63b7b2a9f43078d33901e41d633b60cc |
| TimeRev.zip | cfabda6a112ac567ae6e3dfcac50456d |
| LangxTimeRev.zip | 80a3bfdce7fd41238a173adfb272e631 |

**What it holds.** Three group-level SPM12 analyses (one-way ANOVA over 12 time bins, 20 participants): language, rendering
mode, and their interaction. Each has the parameter estimates, residual variance, F-maps and SPM.mat. There are no
participant images, no analysis of all stimuli against rest, no behaviour and no clips.

No random numbers are drawn anywhere in this notebook, and nothing from outside the record is used.

| Claims | Status |
|---|---|
| table1-language-left-fga, -right-ots, -precuneus, -pmvs-pmd; table1-rendering-left-ips, -left-fgb, -right-ips, -pmvi; table1-interaction-ifg-triang, -lingual | tested |
| fig3-fga-fgb-separate, minimum-effect-size | tested |
| roi-language-ffa-pits, roi-language-absent, roi-rendering-absent, roi-interaction-pmvi, roi-interaction-absent | tested |
| fig4-fga-early-italian-late-arabic, fig4-iog-ots-like-fga, fig4c-precuneus-opposite, fig5a-pmvs-pmd-late-italian, fig4ef-early-forward, fig4d-left-ips-trend, fig5b-pmvi-italian-forward | tested, with the pooled t-test only |
| fig4g-ifg-triang-shifted, fig4h-lingual-deactivation | tested in part: levels against rest are not in the record |
| fig4g-ifg-triang-no-preference, fig2-visual-speech-network, error-trials-weaken-effects | blocked, data missing |
| motion-energy-similar and the ten behavioural claims (fig1a to fig1d, language-task-more-sensitive, task-sensitivities-uncorrelated) | blocked, data missing |

**Two choices the paper leaves open, stated here once.**

1. *Post-hoc t-tests per bin.* The criteria allow (a) a t-test across participants, t(19), or (b) a t-contrast in the group
ANOVA with its pooled error. (a) needs participant images, which are not in the record, so outcomes rest on (b), an
assumption. An approximation of (a) from the model's variance components is shown beside it and decides nothing.
2. *Bin numbers.* Bin 1 is taken as the first FIR bin: the Methods call "the first bin" "one TR at stimulus onset"
(fMRI analysis, paragraph 3). The other reading, one bin later, is shown each time.
''')
code('''
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import visspeech as vs

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
np.set_printoptions(linewidth=200, precision=3, suppress=True)
started = time.time()
maps = vs.load_all()
lang, mode, inter = (maps[n] for n in vs.MD5)
print(f"loaded {len(maps)} analyses of Zenodo record {vs.RECORD} in {time.time() - started:.0f} s")
''')
md('## Data check')
code('''
for name, m in maps.items():
    M, C = m["mask"], m["contrasts"][2]["c"]
    print(f"\\n{name} ({vs.NAMES[name]}): {m['spm']}, {m['design']}")
    print("  inputs:", len(m["inputs"]), "images,", m["inputs"][0], "...", m["inputs"][11],
          "| levels of the factors (replication, bin, participant, unused):", m["factors"].max(0))
    print("  grid", M.shape, "voxel size (mm)", np.abs(np.diag(m["affine"])[:3]), "| voxels in mask", int(M.sum()),
          "SPM.mat says", m["n_voxels"], "| smoothness FWHM (mm)", (m["fwhm"] * 2).round(1))
    print("  F-contrasts:", {i: c["name"] + ", " + c["label"].split(" - ")[0] for i, c in m["contrasts"].items()})
    print("  contrast 2 is bins 2-12 minus bin 1:", bool(np.array_equal(C[:12], np.vstack([-np.ones(11), np.eye(11)]))),
          "| largest difference between the three F-maps:", max(np.abs(m["F"][i] - m["F"][2])[M].max() for i in (1, 3)))
    cb = C.T @ m["beta"][:, M].astype(float)
    F = (cb * np.linalg.solve(C.T @ m["Bcov"] @ C, cb)).sum(0) / 11 / m["resms"][M]
    print(f"  F recomputed from betas, ResMS and design: largest relative difference {np.abs(F / m['F'][2][M] - 1).max():.1e}")
    print(f"  F range {m['F'][2][M].min():.3f} to {m['F'][2][M].max():.2f}; median ResMS {np.median(m['resms'][M]):.5f}; "
          f"error df {m['erdf']:.0f}; F at p = 0.001: {vs.threshold(m):.3f}")
''','sanity')
md('''
The degrees of freedom (11, 209), the design (12 bins, 20 participants), the F-contrast and the 2 mm grid agree with the
Methods. The deposited F-maps follow from the deposited estimates. The three F-contrasts in each analysis span the same space and
give the same map. The estimated smoothness, about 11 to 12 mm, is above the 8 mm kernel, as expected of data with
their own smoothness.
''')
code('''
for name, m in maps.items():
    V, r = m["V"], m["residual_correlation"]
    print(name, "variance per bin:", np.diag(V)[:12].round(2), "| largest covariance modelled between images:", np.abs(V - np.diag(np.diag(V))).max())
    print("   residual correlation between bins 1, 2, 3 and 6 apart:",
          [round(float(np.diag(r, d).mean()), 2) for d in (1, 2, 3, 6)], "(-0.09 expected if independent)")
print("\\nDirection of the contrasts, at one Table 1 peak each (mean contrast per bin):")
for m, xyz in ((lang, (-44, 6, 50)), (mode, (30, -68, 42)), (inter, (-40, 38, 10))):
    print(f"   {m['name']:13s} {xyz}", vs.bins_at(m, xyz)["mean"].round(3))
''','sanity')
md('''
**Settings of the non-sphericity correction** (open in the claims file, which asks for the deposited ones). SPM.mat models an
unequal variance for each bin and no covariance between bins. The printed residual correlations show whether that holds.
These settings are used throughout.

**Direction.** The files do not say which condition is positive. Taking the names in the paper's order (Italian minus Arabic,
Forward minus Backward, [IF-IB] minus [AF-AB]) gives the directions the paper reports at these three peaks, so the
order is consistent with the data, not shown by them. The sizes of the residual variances are alike in the three analyses
(first cell), as expected if all three use weights of the same size on the four conditions. The rebuilt
condition values below assume that.
''')
md('''
### Findings about the record

Each cell shows one problem.
''')
code('''
import visspeech as vs
for name in vs.MD5:
    with vs.open_zip(name) as z:
        files = [i.filename.split("/")[1] for i in z.infolist() if not i.is_dir()]
    print(f"{name}.zip: {len(files)} files:", sum(f.startswith("beta") for f in files), "beta maps,",
          [f for f in files if not f.startswith("beta")])
print("Paper: four ANOVAs. Missing here: the mean of all conditions, [IF+IB+AF+AB]/4 (Fig 2).")
''','finding-no-all-stimuli-analysis')
code('''
import visspeech as vs
print("Files in the record:", [f["key"] for f in vs.record(vs.RECORD)["files"]])
print("Responses, clips or a README among them: none; the zips hold group SPM results only (cell above).")
''','finding-no-behaviour')
code('''
for name, m in maps.items():
    print(name, "| input images listed:", len(m["inputs"]), "| with a file name:", sum(bool(f) for f in m["input_files"]),
          "| description of the first:", m["inputs"][0])
    print("    NIfTI files deposited that are participant images: 0 of", len(m["files"]), "files")
''','finding-no-participant-images')
code('''
for name, m in maps.items():
    print(name, "| contrast names:", [c["name"] for c in m["contrasts"].values()], "| inputs:", m["inputs"][0])
import visspeech as vs
print("Record description:", vs.record(vs.RECORD)["metadata"]["description"])
''','finding-direction-undocumented')
code('''
import visspeech as vs
a, b = ({f["key"]: f["checksum"] for f in vs.record(n)["files"]} for n in ("4575702", "3881470"))
print("same files and MD5:", a == b)
for n in ("4575702", "3881470"):
    r = vs.record(n)
    print(n, "| concept", r["conceptrecid"], "| related:", [(i["relation"], i["identifier"]) for i in r["metadata"]["related_identifiers"]])
''','finding-duplicate-record')
md('''
## Table 1: whole-brain clusters

Clusters are formed at p < 0.001 (18 neighbours) and tested by cluster-level FWE over the whole brain, with SPM12's
formulas and the deposited smoothness. Peaks are SPM's standard listing: up to three maxima per cluster, more than 8 mm
apart.
''')
code('''
found = {n: vs.clusters(m) for n, m in maps.items()}
for n, cl in found.items():
    print(f"\\n{n}: {len(cl)} clusters above p < 0.001, {sum(c['p'] < 0.05 for c in cl)} with FWE p < 0.05. The first six:")
    for c in cl[:6]:
        print(f"  k = {c['k']:4d}  p-FWE = {c['p']:.2g}  ", "; ".join(f"{q} F = {f:.2f}" for q, f in vs.spaced(c["maxima"])))
print("\\nNumber of significant clusters when the cluster-forming threshold changes:")
print(pd.DataFrame({p: {n: sum(c["p"] < 0.05 for c in vs.clusters(m, p_form=p)) for n, m in maps.items()}
                    for p in (0.005, 0.001, 0.0005, 0.0001)}).to_string())

measured_f = []   # every Table 1 F, for minimum-effect-size

def table_claim(m, k_paper, peaks):
    """The significant cluster at the first coordinate, against the values the claim expects (10%)."""
    first = peaks[0][0]
    hits = [c for c in found[m["name"]] if vs.near(c["maxima"], first)]
    c = min(hits, key=lambda c: vs.near(c["maxima"], first)[0])
    print(f"cluster-level p-FWE = {c['p']:.2g}, significant: {c['p'] < 0.05}")
    print(f"k = {c['k']} (paper {k_paper}), within 10%: {abs(c['k'] - k_paper) <= 0.1 * k_paper}")
    for xyz, f_paper in peaks:
        d, q, f = vs.near(vs.spaced(c["maxima"]), xyz)
        measured_f.append((m["name"], xyz, f))
        print(f"peak {xyz}: found {q}, {d:.1f} mm away, F = {f:.3f} (paper {f_paper}), within 10%: {abs(f - f_paper) <= 0.1 * f_paper}")
    return c
''')
T=[('table1-language-left-fga','lang','Italian and Arabic clips evoke different time courses in the left posterior fusiform gyrus (FGa), in a cluster that extends to the inferior occipital gyrus.','fga',265,'[((-34, -66, -14), 6.44), ((-34, -80, -14), 3.50)]'),
('table1-language-right-ots','lang','Italian and Arabic clips evoke different time courses in a right cluster that covers the occipito-temporal sulcus (OTS), the posterior fusiform gyrus (FGa) and the inferior occipital gyrus.','ots',353,'[((38, -72, -4), 5.33), ((38, -74, -12), 4.95), ((40, -80, 10), 3.70)]'),
('table1-language-precuneus','lang','Italian and Arabic clips evoke different time courses in the precuneus.','precuneus',169,'[((0, -64, 44), 4.06), ((-8, -60, 44), 3.67), ((-4, -52, 42), 3.44)]'),
('table1-rendering-left-ips','mode','Forward and Backward clips evoke different time courses in the left intraparietal sulcus (IPS).','left_ips',376,'[((-24, -66, 60), 6.16), ((-28, -64, 38), 3.99), ((-18, -60, 46), 3.42)]'),
('table1-rendering-left-fgb','mode','Forward and Backward clips evoke different time courses in the left posterior-middle fusiform gyrus (FGb).','fgb',137,'[((-30, -60, -4), 4.98)]'),
('table1-rendering-right-ips','mode','Forward and Backward clips evoke different time courses in the right intraparietal sulcus (IPS).','right_ips',224,'[((30, -68, 42), 4.35), ((32, -70, 34), 4.08), ((30, -58, 44), 3.26)]'),
('table1-interaction-ifg-triang','inter','Language and rendering mode interact in the pars triangularis of the left inferior frontal gyrus (IFG-triang).','ifg',193,'[((-40, 38, 10), 6.12), ((-48, 34, 4), 3.73)]'),
('table1-interaction-lingual','inter','Language and rendering mode interact in the left lingual gyrus (LG).','lingual',464,'[((-18, -62, 0), 5.46), ((-26, -66, 8), 3.91), ((-22, -52, -6), 3.29)]')]
R={'table1-language-left-fga':'k = 265, p-FWE = 0.00046, F = 6.44 and 3.50','table1-language-right-ots':'k = 353, p-FWE = 4.9e-05, F = 5.33, 4.95 and 3.70','table1-language-precuneus':'k = 169, p-FWE = 0.0071, F = 4.06, 3.67 and 3.44','table1-rendering-left-ips':'k = 376, p-FWE = 5.6e-05, F = 6.16, 3.99 and 3.42','table1-rendering-left-fgb':'k = 137, p-FWE = 0.027, F = 4.98','table1-rendering-right-ips':'k = 224, p-FWE = 0.0022, F = 4.35, 4.08 and 3.26','table1-interaction-ifg-triang':'k = 193, p-FWE = 0.0045, F = 6.12 and 3.73','table1-interaction-lingual':'k = 464, p-FWE = 6.3e-06, F = 5.46, 3.91 and 3.29'}
for i,m,s,var,k,p in T:
    md(f'### {i}\n\n> {s}')
    code(f'{var} = table_claim({m}, {k}, {p})',f'claim:{i}')
    md(f'**Result: reproduced.** The cluster is significant ({R[i]}), and every peak is at the coordinates of Table 1.')
md('''
### fig3-fga-fgb-separate

> Language and rendering mode modulate distinct parts of the left ventral occipito-temporal cortex; the clusters FGa and
> FGb share no voxel.
''')
code('''
a, b = fga["where"], fgb["where"]
xyz = vs.coordinates(lang)
gap = np.linalg.norm(xyz[a][:, None] - xyz[b][None], axis=-1)
print(f"FGa {a.sum()} voxels, FGb {b.sum()} voxels, in common: {(a & b).sum()}")
print(f"smallest distance between voxel centres: {gap.min():.2f} mm (voxels are 2 mm); FGb voxels within 4 mm of FGa: {(gap.min(0) <= 4).sum()}")
for p in (0.005, 0.001, 0.0005):
    A = [c for c in vs.clusters(lang, p_form=p) if vs.near(c["maxima"], (-34, -66, -14))][0]["where"]
    B = [c for c in vs.clusters(mode, p_form=p) if vs.near(c["maxima"], (-30, -60, -4))][0]["where"]
    print(f"cluster-forming p < {p}: {A.sum()} and {B.sum()} voxels, {(A & B).sum()} in common")
''','claim:fig3-fga-fgb-separate')
md('@@fga_fgb@@')
code('''
fig, axes = plt.subplots(1, 4, figsize=(12, 3.6), facecolor="white")
colors = {"Lang": "#257de0", "TimeRev": "#f47230", "LangxTimeRev": "#00b894"}
for ax, z in zip(axes, (-14, -4, 10, 46)):
    s = vs.voxel(lang, (0, 0, z))[2]
    extent = [81, -79, -115, 77]
    ax.imshow(np.where(lang["mask"][:, :, s].T, 0.88, 1.0), cmap="gray", vmin=0, vmax=1, origin="lower", extent=extent)
    for n, m in maps.items():
        shown = np.any([c["where"] for c in found[n] if c["p"] < 0.05], axis=0)[:, :, s].T
        rgba = np.zeros((*shown.shape, 4))
        rgba[shown] = plt.matplotlib.colors.to_rgba(colors[n])
        ax.imshow(rgba, origin="lower", extent=extent)
    ax.set(xlim=(-80, 80), ylim=(-115, 78), title=f"z = {z} mm", xlabel="x (mm), left is left")
axes[0].set_ylabel("y (mm)")
fig.legend(handles=[plt.matplotlib.patches.Patch(color=c, label=vs.NAMES[n]) for n, c in colors.items()],
           loc="lower center", ncol=3, frameon=False)
fig.suptitle("Clusters with whole-brain p-FWE < 0.05, on the analysis mask")
fig.tight_layout(rect=(0, 0.08, 1, 1))
plt.show()
print("Significant voxels in the four slices shown / in the brain:", {n: (
    int(sum(c["where"][:, :, [vs.voxel(lang, (0, 0, z))[2] for z in (-14, -4, 10, 46)]].sum() for c in found[n] if c["p"] < 0.05)),
    sum(c["k"] for c in found[n] if c["p"] < 0.05)) for n in maps})
''')
md('''
## Regions of interest

Each of the 12 spheres (8 mm) is tested with FWE small-volume correction at p < 0.05/12 = 0.0042, at the peak level
(reading a) and the cluster level (reading b). As in SPM, the cluster level counts the voxels inside the sphere. A third column
gives the cluster level with the whole cluster's extent, since Table 1 prints whole-cluster extents for its ROI rows.
''')
code('''
rows = []
for n, m in maps.items():
    for r, xyz in vs.ROIS.items():
        t = vs.roi_test(m, xyz)
        whole = vs.p_rf(t["k_whole"] / np.prod(m["fwhm"]), vs.threshold(m), vs.df_of(m), vs.sphere_resels(m)) if t["k_whole"] else 1.0
        rows.append({"map": n, "region": r, "voxels": t["voxels"], "F": t["F"], "at": t["peak"], "p_unc": t["p_uncorrected"],
                     "p_peak": t["p_peak"], "k_inside": t["k_inside"], "p_cluster": t["p_cluster"], "k_whole": t["k_whole"], "p_whole": whole})
roi = pd.DataFrame(rows).set_index(["map", "region"])

def roi_table(name, regions):
    t = roi.loc[name].loc[regions]
    show = t.copy()
    show["F"] = show["F"].round(2)
    for c in ("p_unc", "p_peak", "p_cluster", "p_whole"):
        show[c] = [f"{v:.2g}" + ("*" if c != "p_unc" and v < vs.ALPHA_ROI else "") for v in t[c]]
    print(show.to_string())
    print(f"* below {vs.ALPHA_ROI:.4f}. Significant at the peak level: {list(t.index[t.p_peak < vs.ALPHA_ROI])}; "
          f"cluster level: {list(t.index[t.p_cluster < vs.ALPHA_ROI])}; whole extent: {list(t.index[t.p_whole < vs.ALPHA_ROI])}")
print("Voxels per sphere:", roi.loc["Lang"].voxels.to_dict())
print("A sphere of this radius holds about 257 voxels; the pITS spheres lie mostly outside the analysis mask.")
''')
POST="[r for r in vs.ROIS if r.split()[0] in ('MT+/V5', 'FFA', 'pITS', 'TVSA', 'PMvs/PMd')]"
def roi_claim(i,s,body,res):
    md(f'### {i}\n\n> {s}'); code(body,f'claim:{i}'); md(res)
roi_claim('table1-language-pmvs-pmd','The left superior ventral and dorsal premotor cortex (PMvs/PMd) responds differently to Italian and Arabic clips, independently of rendering mode.','''
roi_table("Lang", ["PMvs/PMd 1", "PMvs/PMd 2"])
pmvs = [c for c in found["Lang"] if vs.near(c["maxima"], (-44, 6, 50))][0]
d, q, f = vs.near(pmvs["maxima"], (-44, 6, 50))
measured_f.append(("Lang", (-44, 6, 50), f))
print(f"peak {q}, {d:.1f} mm from Table 1's; F = {f:.3f} (paper 4.54); whole cluster k = {pmvs['k']} (paper 84); whole-brain p-FWE = {pmvs['p']:.2g}")
''','@@pmvs@@')
roi_claim('table1-rendering-pmvi','The left inferior ventral premotor cortex (PMvi, pars opercularis of the inferior frontal gyrus) shows a main effect of rendering mode.','''
roi_table("TimeRev", ["PMvi 1", "PMvi 2"])
pmvi = [c for c in found["TimeRev"] if vs.near(c["maxima"], (-56, 10, 6))][0]
d, q, f = vs.near(pmvi["maxima"], (-56, 10, 6))
measured_f.append(("TimeRev", (-56, 10, 6), f))
print(f"peak {q}, {d:.1f} mm from Table 1's; F = {f:.3f} (paper 4.09); whole cluster k = {pmvi['k']} (paper 111); whole-brain p-FWE = {pmvi['p']:.2g}")
print("maxima of the whole cluster:", [(q, round(f, 2)) for q, f in pmvi["maxima"]])
''','@@pmvi@@')
roi_claim('roi-language-ffa-pits','The left fusiform face area (FFA) and the right posterior inferior temporal sulcus (pITS) show a main effect of language.','''
roi_table("Lang", ["FFA left", "pITS right"])
print("Whole-brain clusters that reach into the spheres:",
      {r: [(c["k"], round(c["p"], 5)) for c in found["Lang"] if (c["where"] & vs.sphere(lang, vs.ROIS[r])).any()] for r in ("FFA left", "pITS right")})
''','@@ffa@@')
roi_claim('roi-language-absent','The inferior ventral premotor cortex (PMvi), the motion area MT+/V5 and the temporal visual speech area (TVSA) show no main effect of language.','roi_table("Lang", ["PMvi 1", "PMvi 2", "MT+/V5 left", "MT+/V5 right", "TVSA"])','@@labs@@')
roi_claim('roi-rendering-absent','None of the posterior regions (MT+/V5, FFA, pITS, TVSA) nor PMvs/PMd shows a main effect of rendering mode.',f'''
roi_table("TimeRev", {POST})
print("Largest F in the left FFA sphere belongs to the FGb cluster:", bool(fgb["where"][vs.voxel(mode, roi.loc[("TimeRev", "FFA left"), "at"])]))
''','@@rabs@@')
roi_claim('roi-interaction-pmvi','Language and rendering mode interact in the left PMvi (IFG pars opercularis).','''
print("(a) small-volume test")
roi_table("LangxTimeRev", ["PMvi 1", "PMvi 2"])
f = inter["F"][2][vs.voxel(inter, (-56, 10, 6))]
print(f"(b) interaction at the rendering-mode peak (-56, 10, 6): F = {f:.2f}, p = {stats.f.sf(f, *vs.df_of(inter)):.2g}")
inside = inter["F"][2][pmvi["where"]]
print(f"in the whole PMvi cluster of rendering mode ({pmvi['k']} voxels): interaction F at most {inside.max():.2f} "
      f"(uncorrected p = {stats.f.sf(inside.max(), *vs.df_of(inter)):.2g}), median {np.median(inside):.2f}")
''','@@ipmvi@@')
roi_claim('roi-interaction-absent','None of the posterior regions (MT+/V5, FFA, pITS, TVSA) nor PMvs/PMd shows an interaction between language and rendering mode.',f'roi_table("LangxTimeRev", {POST})','@@iabs@@')
md('''
### minimum-effect-size

> The smallest effect in Table 1 (F(11,209) = 3.26) has a partial eta-squared of 0.15, a large effect.
''')
code('''
low = min(measured_f, key=lambda t: t[2])
print(f"{len(measured_f)} peaks of Table 1 read from the maps; lowest F = {low[2]:.3f} at {low[1]} ({low[0]})")
print(f"partial eta-squared = {low[2] * 11 / (low[2] * 11 + 209):.4f} (paper 0.15, tolerance 0.015)")
''','claim:minimum-effect-size')
md('@@eta@@')
md('''
## Time courses

Each table gives the group mean of a contrast in each FIR bin, the pooled t (209 degrees of freedom, reading b of the t-test),
its p and its FDR-adjusted p over 12 bins. The last rows approximate reading (a), a t(19) across participants, from the
variance of the participant effects and the residual variance. The approximation decides no outcome. The pooled error leaves out the
differences between participants, so reading (b) is the more liberal of the two.
''')
code('''
def course(m, xyz, label):
    b, a = vs.bins_at(m, xyz), vs.across_participants(m, xyz)
    print(f"\\n{label} {xyz}, {vs.NAMES[m['name']]}")
    print(pd.DataFrame({"mean x1000": (b["mean"] * 1000).round(1), "t": b["t"].round(2), "p": b["p"].round(4), "q": b["q"].round(4),
                        "approx t(19)": a["t"].round(2), "approx p": a["p"].round(4), "approx q": a["q"].round(4)}, index=range(1, 13)).T.to_string())
    return b, a

def phase(r, bins, sign, key="q"):
    """For bins as the paper numbers them: direction and significance, under both numberings."""
    for reading, shift in (("(a) bin 1 = first FIR bin ", 0), ("(b) bin 1 = second FIR bin", 1)):
        i = np.array([x - 1 + shift for x in bins if x - 1 + shift < 12])
        right = np.sign(r["mean"][i]) == sign
        print(f"   {reading}: bins {bins}, expected sign {'+' if sign > 0 else '-'}: right sign {right.sum()}/{len(i)}, "
              f"phase mean x1000 {r['mean'][i].mean() * 1000:.1f}, significant with that sign {int((right & (r[key][i] < 0.05)).sum())}/{len(i)}")
''')
def tc(i,s,body,res): roi_claim(i,s,body,res)
tc('fig4-fga-early-italian-late-arabic','The posterior fusiform gyrus (FGa) is more active for Italian clips in early bins (1 to 3) and more active for Arabic clips in later bins (6 to 8), independently of rendering mode.','''
for xyz, label in (((-34, -66, -14), "left FGa (main test)"), ((38, -74, -12), "right FGa (shown)")):
    b, a = course(lang, xyz, label)
    for name, r in (("pooled t", b), ("approx t(19)", a)):
        print(" ", name)
        phase(r, [1, 2, 3], +1)
        phase(r, [6, 7, 8], -1)
e = vs.simple_effects(maps, (-34, -66, -14))
print("\\nleft FGa, Italian minus Arabic x1000, Forward: ", ((e["IF"] - e["AF"]) * 1000).round(1))
print("left FGa, Italian minus Arabic x1000, Backward:", ((e["IB"] - e["AB"]) * 1000).round(1))
i = vs.bins_at(inter, (-34, -66, -14))
print("interaction with rendering mode there: smallest q", i["q"].min().round(3))
''','@@fga@@')
tc('fig4-iog-ots-like-fga','The inferior occipital gyrus and the occipito-temporal sulcus follow a time course similar to that of FGa, with more activity for Italian clips early and for Arabic clips late.','''
ref = vs.bins_at(lang, (-34, -66, -14))["mean"]
for xyz, label in (((38, -72, -4), "right OTS"), ((-34, -80, -14), "left IOG"), ((40, -80, 10), "right IOG")):
    b, a = course(lang, xyz, label)
    for name, r in (("pooled t", b), ("approx t(19)", a)):
        print(" ", name)
        phase(r, [1, 2, 3], +1)
        phase(r, [6, 7, 8], -1)
    print("  correlation of its 12 means with those of left FGa:", np.corrcoef(b["mean"], ref)[0, 1].round(2))
''','@@ots@@')
tc('fig4c-precuneus-opposite','The precuneus shows the opposite trend to FGa, with lower activity for Italian clips in bins 3 and 4 and lower activity for Arabic clips in bins 7 and 8.','''
b, a = course(lang, (0, -64, 44), "precuneus")
for name, r in (("pooled t", b), ("approx t(19)", a)):
    print(" ", name)
    phase(r, [3, 4], -1)
    phase(r, [7, 8], +1)
print("  pooled t, uncorrected p < 0.05")
phase(b, [7, 8], +1, "p")
''','@@pre@@')
tc('fig5a-pmvs-pmd-late-italian','Left PMvs/PMd is more active for Italian than for Arabic clips, independently of rendering mode, only in late bins (6 to 9).','''
b, a = course(lang, (-44, 6, 50), "left PMvs/PMd")
for name, r in (("pooled t", b), ("approx t(19)", a)):
    print(" ", name)
    phase(r, [6, 7, 8, 9], +1)
    phase(r, [1, 2, 3, 4, 5], +1)
    phase(r, [10, 11, 12], +1)
i = vs.bins_at(inter, (-44, 6, 50))
print("interaction with rendering mode there: smallest q", i["q"].min().round(3))
''','@@pmd@@')
tc('fig4ef-early-forward','The right IPS and the left FGb respond more to Forward than to Backward clips in the first two bins.','''
for xyz, label in (((30, -68, 42), "right IPS"), ((-30, -60, -4), "left FGb")):
    b, a = course(mode, xyz, label)
    for name, r in (("pooled t", b), ("approx t(19)", a)):
        print(" ", name)
        phase(r, [1, 2], +1)
''','@@ef@@')
tc('fig4d-left-ips-trend','The left IPS shows a similar trend, with more activity for Forward than Backward clips in bins 2 and 3, at an uncorrected threshold only.','''
b, a = course(mode, (-24, -66, 60), "left IPS")
for name, r in (("pooled t", b), ("approx t(19)", a)):
    for key, what in (("p", "uncorrected"), ("q", "FDR")):
        print(" ", name, what)
        phase(r, [2, 3], +1, key)
''','@@ips@@')
tc('fig4g-ifg-triang-shifted','IFG-triang separates Forward from Backward clips early for Arabic (bins 3 and 4, with strong de-activation by Arabic Backward clips) and late for Italian (bins 8 to 10, with negative responses to Italian Backward clips).','''
xyz = (-40, 38, 10)
b, a = course(inter, xyz, "left IFG-triang")
m_ = vs.bins_at(mode, xyz)
arabic, italian = (m_["mean"] - b["mean"]) / 2, (m_["mean"] + b["mean"]) / 2
print("\\nArabic Forward minus Backward x1000: ", (arabic * 1000).round(1))
print("Italian Forward minus Backward x1000:", (italian * 1000).round(1))
print("\\n(ii) the interaction in the bin, with the within-language difference in the stated direction")
for name, r in (("pooled t", b), ("approx t(19)", a)):
    for what, diff, bins, sign in (("Arabic", arabic, [3, 4], -1), ("Italian", italian, [8, 9, 10], +1)):
        for reading, shift in (("(a)", 0), ("(b)", 1)):
            i = np.array(bins) - 1 + shift
            ok = (diff[i] > 0) & (np.sign(r["mean"][i]) == sign) & (r["q"][i] < 0.05)
            print(f"   {name}, bin numbering {reading}, {what} bins {bins}: {int(ok.sum())}/{len(i)}")
print("\\n(i) Forward against Backward within a language. Its error needs the correlation r between the two contrasts, not in the record.")
for r_ in (-1, -0.5, 0, 0.5, 1):
    for what, diff, sgn in (("Arabic", arabic, -1), ("Italian", italian, +1)):
        se = np.sqrt(np.maximum(m_["se"]**2 + b["se"]**2 + 2 * sgn * r_ * m_["se"] * b["se"], 1e-12)) / 2
        q = vs.bh(2 * stats.t.sf(np.abs(diff / se), inter["erdf"]))
        print(f"   r = {r_:+.1f} {what}: bins with Forward above Backward at q < 0.05:", [int(x) + 1 for x in np.flatnonzero((diff > 0) & (q < 0.05))])
''','@@ifg@@')
tc('fig4h-lingual-deactivation','The lingual gyrus is de-activated in all four conditions, most by Arabic Backward and Italian Forward clips (bins 3 and 4), while Italian Backward and Arabic Forward clips evoke similar time courses, as do Arabic Backward and Italian Forward clips.','''
xyz = (-18, -62, 0)
b, a = course(inter, xyz, "left LG")
e = pd.DataFrame(vs.simple_effects(maps, xyz), index=range(1, 13)) * 1000
print("\\nConditions relative to their mean, x1000 (the mean itself is not in the record):")
print(e.T.round(1).to_string())
for name, r in (("pooled t", b), ("approx t(19)", a)):
    print(" ", name)
    phase(r, [3, 4], -1)
for reading, bins in (("(a)", [3, 4]), ("(b)", [4, 5])):
    print(f"numbering {reading}: AB and IF are the two lowest in each bin:", [set(e.loc[x].nsmallest(2).index) == {"AB", "IF"} for x in bins])
print("correlation of time courses, relative to the mean of conditions: IB with AF", e["IB"].corr(e["AF"]).round(2), "; AB with IF", e["AB"].corr(e["IF"]).round(2))
''','@@lg@@')
tc('fig5b-pmvi-italian-forward','The left PMvi has a single peak of higher response to Italian Forward clips than to the other three conditions, in late bins (8 and 9).','''
xyz = (-56, 10, 6)
b, a = course(inter, xyz, "left PMvi")
f_, _ = course(mode, xyz, "left PMvi")
e = pd.DataFrame(vs.simple_effects(maps, xyz), index=range(1, 13)) * 1000
print("\\nConditions relative to their mean, x1000:")
print(e.T.round(1).to_string())
print("Italian Forward is the highest in bins:", [int(x) for x in e.index[e.idxmax(axis=1) == "IF"]])
print("Bins with an interaction at uncorrected p < 0.05:", [int(x) + 1 for x in np.flatnonzero(b["p"] < 0.05)], "; smallest q", b["q"].min().round(3))
for name, r in (("pooled t", b), ("approx t(19)", a)):
    print(" ", name)
    phase(r, [8, 9], +1)
print("  Forward against Backward over languages, pooled t")
phase(f_, [8, 9], +1)
''','@@b5@@')
code('''
panels = [(lang, (-34, -66, -14), "left FGa"), (lang, (38, -72, -4), "right OTS"), (lang, (0, -64, 44), "precuneus"), (lang, (-44, 6, 50), "left PMvs/PMd"),
          (mode, (-24, -66, 60), "left IPS"), (mode, (30, -68, 42), "right IPS"), (mode, (-30, -60, -4), "left FGb"), (mode, (-56, 10, 6), "left PMvi"),
          (inter, (-40, 38, 10), "left IFG-triang"), (inter, (-18, -62, 0), "left LG"), (inter, (-56, 10, 6), "left PMvi")]
fig, axes = plt.subplots(3, 4, figsize=(12, 7.5), sharex=True, sharey=True, facecolor="white")
low, high = 0, 0
for ax, (m, xyz, label) in zip(axes.flat, panels):
    r, x = vs.bins_at(m, xyz), np.arange(1, 13)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.errorbar(x, r["mean"] * 1000, r["se"] * 1000, color=colors[m["name"]], lw=2)
    ok = r["q"] < 0.05
    ax.plot(x[ok], r["mean"][ok] * 1000, "o", ms=8, color=colors[m["name"]], mec="white")
    ax.plot(x[~ok], r["mean"][~ok] * 1000, "o", ms=6, color="white", mec=colors[m["name"]])
    ax.set_title(f"{label}: {vs.NAMES[m['name']]}", fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    low, high = min(low, (r["mean"] - r["se"]).min() * 1000), max(high, (r["mean"] + r["se"]).max() * 1000)
axes.flat[-1].axis("off")
axes.flat[-1].text(0, 0.5, "filled: FDR q < 0.05\\nopen: not significant\\nbars: pooled standard error", fontsize=10)
for ax in axes[:, 0]:
    ax.set_ylabel("contrast (x1000)")
for ax in [*axes[2, :3], axes[1, 3]]:
    ax.set_xlabel("FIR bin (2.47 s)")
fig.suptitle("Contrasts per time bin at the peaks of Table 1")
fig.tight_layout()
plt.show()
print(f"range of means with error bars: {low:.0f} to {high:.0f} (x1000), all inside the axes {axes[0, 0].get_ylim()}")
''')
md('''
## Blocked claims: what the record allows

IFG-triang without a preference for Italian Forward rests on two tests. The first (Italian Forward in bin 8 against Arabic Forward in bin 3)
compares levels across bins and needs the mean of all conditions. The second compares two differences whose means are in the record,
without the participants' values its t-test needs.
''')
code('''
for reading, shift in (("(a)", 0), ("(b)", 1)):
    print(f"numbering {reading}: IF-IB in bin 8 = {italian[7 + shift] * 1000:.1f}, AF-AB in bin 3 = {arabic[2 + shift] * 1000:.1f} (x1000), difference {(italian[7 + shift] - arabic[2 + shift]) * 1000:.1f}")
''')
md('@@summary@@')
E
cat > $TMPDIR/w/dev.py <<'E'
import sys,json,pickle,io; sys.path.insert(0,sys.argv[1])
import matplotlib; matplotlib.use('Agg')
import visspeech as vs, matplotlib.pyplot as plt
D=pickle.load(open(sys.argv[2],'rb')); vs.load_all=lambda:D
n=[0]
def show(): n[0]+=1; plt.savefig(f'{sys.argv[3]}/fig{n[0]}.png',dpi=70)
plt.show=show; g={}
for c in json.load(open(sys.argv[1]+'/reproduce_maffei_2020.ipynb'))['cells']:
    if c['cell_type']=='code':
        s=''.join(c['source'])
        if 'open_zip' in s or 'vs.record' in s: continue
        print('\n=====',c['metadata'].get('tags')); exec(s,g)
E
cd $TMPDIR/w; python3 build.py cells.py $E/reproduce_maffei_2020.ipynb 2>&1; E=entries/maffei-2020
python3 build.py cells.py $E/reproduce_maffei_2020.ipynb; sed -i 's/^import visspeech as v$/import visspeech as v/' cache.py; v/bin/python -I cache.py $E $PWD/d.pkl && v/bin/python -I dev.py $E $PWD/d.pkl $PWD > out.txt 2>err.txt; tail -5 err.txt; wc out.txt; head -c 28000 out.txt
```

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/__init__.py", line 204, in write
    fp.write(s)
    ^^^^^^^^
AttributeError: 'str' object has no attribute 'write'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/tmp/claude-1001/w/build.py", line 8, in <module>
    nbf.write(nb,sys.argv[2])
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/__init__.py", line 208, in write
    with Path(fp).open("w", encoding="utf8") as f:
         ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/pathlib/_local.py", line 537, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
OSError: [Errno 30] Read-only file system: '/reproduce_maffei_2020.ipynb'
147.45529747009277
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; sed -n '/claim:fig4c/,$p' out.txt | grep -v "^approx\|^t  \|(b) bin 1.*4, 5\]XX" | cut -c1-200; cat err.txt | tail -3
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig1.png"
}
```

```
Sun Dec 27 12:33:52 UTC 2026
===== ['claim:fig4c-precuneus-opposite']

precuneus (0, -64, 44), language
                   1       2        3        4        5       6        7        8        9       10       11       12
mean x1000   -14.5000 -6.0000 -45.1000 -67.0000 -18.5000  6.8000  29.5000  25.3000  11.3000 -9.0000 -12.1000  12.1000
p              0.3288  0.6969   0.0013   0.0000   0.2045  0.5638   0.0179   0.0508   0.3982  0.4904   0.4139   0.4090
q              0.5519  0.6969   0.0080   0.0001   0.4907  0.6150   0.0715   0.1523   0.5519  0.5885   0.5519   0.5519
  pooled t
   (a) bin 1 = first FIR bin : bins [3, 4], expected sign -: right sign 2/2, phase mean x1000 -56.0, significant with that sign 2/2
   (b) bin 1 = second FIR bin: bins [3, 4], expected sign -: right sign 2/2, phase mean x1000 -42.8, significant with that sign 1/2
   (a) bin 1 = first FIR bin : bins [7, 8], expected sign +: right sign 2/2, phase mean x1000 27.4, significant with that sign 0/2
   (b) bin 1 = second FIR bin: bins [7, 8], expected sign +: right sign 2/2, phase mean x1000 18.3, significant with that sign 0/2
  approx t(19)
   (a) bin 1 = first FIR bin : bins [3, 4], expected sign -: right sign 2/2, phase mean x1000 -56.0, significant with that sign 1/2
   (b) bin 1 = second FIR bin: bins [3, 4], expected sign -: right sign 2/2, phase mean x1000 -42.8, significant with that sign 1/2
   (a) bin 1 = first FIR bin : bins [7, 8], expected sign +: right sign 2/2, phase mean x1000 27.4, significant with that sign 0/2
   (b) bin 1 = second FIR bin: bins [7, 8], expected sign +: right sign 2/2, phase mean x1000 18.3, significant with that sign 0/2
  pooled t, uncorrected p < 0.05
   (a) bin 1 = first FIR bin : bins [7, 8], expected sign +: right sign 2/2, phase mean x1000 27.4, significant with that sign 1/2
[... 167 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=entries/maffei-2020
cat > texts.py <<'E'
A="This rests on the pooled t-test, an assumption."
TX={
'fga_fgb':'''**Result: reproduced.** Both clusters exist (265 and 137 voxels) and no voxel is common. They are close to each other: the
smallest distance between voxel centres is 2.83 mm, about one voxel diagonal, so "sharply separated" holds for the thresholded clusters
only. With a looser cluster-forming threshold (p < 0.005) they share 2 voxels.''',
'pmvs':'''**Result: reproduced.** The effect is significant at both levels of correction in the sphere at (-39 3 54) (p = 0.00048 at the peak,
0.0011 for the cluster), with F = 4.54 at (-44 6 50). The extent matches Table 1 (84) as the whole cluster; 60 of its voxels
are inside that sphere. The whole cluster is not significant over the whole brain (p-FWE = 0.13), as the paper's use of ROIs implies.''',
'pmvi':'''**Result: reproduced.** The effect is significant at both levels in the sphere at (-51 9 9) (p = 0.0020 at the peak, 0.0021 for the
cluster), with F = 4.09 at (-56 10 6). The extent matches Table 1 (111) as the whole cluster; 49 of its voxels are in that sphere. The
cluster's highest maximum, F = 4.30 at (-62 4 10), is not the one Table 1 lists.''',
'ffa':'''**Result: reproduced.** This rests on an assumption: the correction is taken at the peak level. There both spheres are significant
(p = 8.8e-07 and 0.0028, threshold 0.0042). At the cluster level, counting voxels inside the sphere, only the left FFA is
(p = 0.0003; right pITS 0.0088), which would make the claim partially reproduced. The paper supports each reading in part. It defines "p-corr" as cluster-level and
uses the word for ROI results; its ROI method names only "FWE-SVC". The peak level was adopted because a sphere of 8 mm radius cuts
clusters short (20 of 353 voxels in the right pITS). With the whole extent, both are significant. The paper calls these effects
"already reported in the whole brain analysis", and both spheres do meet a cluster that is significant over the whole brain.''',
'labs':'''**Result: reproduced.** No sphere is significant at either level, and none holds a voxel above p < 0.001. The largest F is 2.77, in left MT+/V5
(corrected p = 0.11).''',
'rabs':'''**Result: not reproduced.** One sphere is significant under each reading: the left FFA at the peak level (F = 3.97, p = 0.0028) and
the TVSA at the cluster level (37 voxels, p = 0.0037), against the threshold of 0.0042. Each is under one reading only, and the
TVSA is close to the threshold. The left FFA effect is the edge of the FGb cluster that the paper reports 10 mm further up, so it is not a separate site.
The other seven spheres are not significant under either of these two readings.''',
'ipmvi':'''**Result: not reproduced.** The interaction is not significant in either sphere (largest F = 1.94, corrected p = 0.53; no voxel above
p < 0.001), nor at the rendering-mode peak (F = 0.87, p = 0.57). Anywhere in the PMvi cluster it reaches at most F = 2.14. Table 1 of the
paper has no interaction row for PMvi either.''',
'iabs':'''**Result: reproduced.** No sphere is significant at either level, and none holds a voxel above p < 0.001. The largest F is 2.29, in left
pITS (corrected p = 0.25).''',
'eta':'''**Result: reproduced.** The lowest F of the 22 peaks is 3.256, at (30 -58 44) as in the paper, and gives a partial eta-squared of 0.146.''',
'fga':'''**Result: partially reproduced.** At the left FGa, Italian exceeds Arabic in bins 1 to 3 (each q below 0.005) and Arabic exceeds Italian in
bins 6 to 8, significantly in bins 6 and 8 but not 7 (q = 0.0515). With the other bin numbering each phase also has the stated mean direction and a
significant bin, but not all. '''+A+''' The approximate t(19) also gives a partial match (bins 1, 2, 3 and 6). The interaction with rendering
mode is not significant in any bin (smallest q = 0.156). The late difference is mostly in Backward clips (-17 to -25 against -1 to -5 for Forward, x1000).''',
'ots':'''**Result: reproduced.** At all three peaks the mean difference is positive over bins 1 to 3 and negative over bins 6 to 8. At the OTS, bins 2 and
3 are significant early, and bin 8 late, narrowly (q = 0.048). The other bin numbering gives the same. '''+A+''' With the approximate
t(19) no late bin at the OTS is significant (smallest q = 0.16), and the criterion would not be met. The late phase is weak in the right IOG.''',
'pre':'''**Result: not reproduced.** The early phase is found: Italian is below Arabic in bins 3 and 4 (q = 0.008 and 0.0001). In bins 7 and 8 Italian
is above Arabic, as stated, but neither bin survives FDR correction (q = 0.071 and 0.15; uncorrected p = 0.018 and 0.051), and the criterion asks
for one. The other bin numbering and the approximate t(19) give the same outcome. '''+A,
'pmd':'''**Result: reproduced.** Italian exceeds Arabic significantly in each of bins 6 to 9 (q = 0.0033, below 0.0001, 0.0024 and 0.033), in none of bins 1 to 5
(bin 5 is close, q = 0.060), and in none of bins 10 to 12. This rests on two assumptions, the pooled t-test and bin 1 as the first FIR bin. With the
other numbering, or with the approximate t(19) (bin 7 only), it would be partially reproduced.''',
'ef':'''**Result: partially reproduced.** The right IPS responds more to Forward clips in bins 1 and 2 (q below 0.001). The left FGb does so in bin 1 (q = 0.0048),
but bin 2 does not survive FDR correction (q = 0.063, uncorrected p = 0.026). With the other numbering the right IPS holds and the left FGb has no significant bin, also
partial. '''+A+''' The approximate t(19) gives the right IPS alone, also partial.''',
'ips':'''**Result: reproduced.** Forward exceeds Backward at uncorrected p < 0.05 in bins 2 and 3 (p = 0.013 and 0.035). Bin 2 also survives FDR correction
(q = 0.022), so "uncorrected only" holds for bin 3 (q = 0.052). This rests on two assumptions, the pooled t-test and bin 1 as the first FIR bin. With the other numbering
one of the two bins is significant (partial), and with the approximate t(19) neither is.''',
'ifg':'''**Result: partially reproduced.** Under reading (ii), the interaction is significant in every bin named, with Forward above Backward for Arabic in bins 3
and 4 (q = 0.017 and 0.0097) and for Italian in bins 8 to 10 (q = 0.0074, 0.0049 and 0.0060). Reading (i) cannot be computed exactly, as the correlation between the two contrasts is not in the
record; it finds the same bins if they are uncorrelated. The negative responses to Backward clips cannot be tested without the mean of all conditions, so the full
criterion cannot be met here. With the other bin numbering, 1 of 2 and 2 of 3 bins are significant. '''+A,
'lg':'''**Result: partially reproduced.** Arabic Backward and Italian Forward are the two lowest conditions in bins 3 and 4, and the interaction is
significant and negative in both (q below 0.0001 and 0.011), under either numbering. The general de-activation cannot be tested without the mean of all conditions,
so the full criterion cannot be met here. The similarity of time courses is seen only relative to that mean: r = 0.61 for Arabic Backward with Italian Forward, and 0.13 for Italian Backward with
Arabic Forward. '''+A+''' With the approximate t(19) one of the two bins is significant, also partial.''',
'b5':'''**Result: not reproduced.** Italian Forward is the highest condition in bins 8 and 9, as stated, but the interaction is not significant there (q = 0.96 and
0.26) or in any bin (smallest q = 0.114). Uncorrected, it reaches p < 0.05 in bins 9 and 10. Italian Forward is also the highest in bins 1 to 5, 7 and 10, so
there is no single late peak relative to the other conditions. The other bin numbering and the approximate t(19) give the same outcome. Forward exceeds Backward over languages in bin 8 (q = 0.015)
but not in bin 9 (q = 0.12), and also in bins 2 to 7 and 10. '''+A,
'summary':'''## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's
method.

| Claim | Outcome |
|---|---|
| table1-language-left-fga, -right-ots, -precuneus, -pmvs-pmd | reproduced |
| table1-rendering-left-ips, -left-fgb, -right-ips, -pmvi | reproduced |
| table1-interaction-ifg-triang, -lingual | reproduced |
| fig3-fga-fgb-separate, minimum-effect-size | reproduced |
| roi-language-absent, roi-interaction-absent | reproduced |
| roi-language-ffa-pits | reproduced, assumption (peak-level correction) |
| roi-rendering-absent | not reproduced |
| roi-interaction-pmvi | not reproduced |
| fig4-iog-ots-like-fga | reproduced, assumption (pooled t-test) |
| fig5a-pmvs-pmd-late-italian, fig4d-left-ips-trend | reproduced, assumption (pooled t-test, bin numbering) |
| fig4-fga-early-italian-late-arabic, fig4ef-early-forward | partially reproduced, assumption (pooled t-test) |
| fig4g-ifg-triang-shifted, fig4h-lingual-deactivation | partially reproduced, assumption (pooled t-test); levels against rest untested |
| fig4c-precuneus-opposite, fig5b-pmvi-italian-forward | not reproduced, assumption (pooled t-test) |
| fig2-visual-speech-network, fig4g-ifg-triang-no-preference, error-trials-weaken-effects | blocked, data missing |
| motion-energy-similar and the ten behavioural claims | blocked, data missing |

How the analysis differs from the paper's. The record starts at the group level, so the participants' images, the first-level model and
the preprocessing are not checked. The inference of SPM12 is written again in Python; it finds all 22 peaks of Table 1 at their
coordinates, and the cluster sizes to the voxel. The post-hoc t-tests use the pooled error of the group model, because a test across participants needs
images that are not in the record. An approximate version of that test finds fewer significant bins.

What was found about the dataset. It supports Table 1 of the paper in full. It lacks the analysis of all stimuli against rest, the participants' images, the behaviour and the
clips. It does not state the direction of its contrasts. It duplicates record 3881470, which the paper cites, and neither record names the other.

Questions for the paper's authors. Were the post-hoc t-tests per bin made across participants or in the group model, and is bin 1 the first FIR bin? Was
the small-volume correction applied at the peak or at the cluster level? Where was the interaction in PMvi tested?''',
}
E
python3 - <<'E'
s=open('cells.py').read()
s="exec(open('texts.py').read())\nimport re\n_md=md\ndef md(t):\n    t=re.sub(r'@@(\\w+)@@',lambda m:TX[m.group(1)],t)\n    if not t.strip().startswith('**Result'): t=t.replace('**','')\n    _md(t)\n"+s
s=s.replace('for ax in axes[:, 0]:\n    ax.set_ylabel("contrast (x1000)")','for ax in axes[:, 0]:\n    ax.set_ylabel("contrast (x1000)")\naxes[0, 0].set_xticks([1, 3, 6, 9, 12])')
open('cells.py','w').write(s)
E
grep -o "10 mm further up" texts.py; python3 -c "
import math;print(math.dist((-34,-62,-15),(-30,-60,-4)), math.dist((-32,-60,-8),(-30,-60,-4)))"
sed -i 's/that the paper reports 10 mm further up, so it is not a separate site/that the paper reports (peak at -30 -60 -4), so it is not a separate site/' texts.py
python3 build.py cells.py $E/reproduce_maffei_2020.ipynb
cd  && python tools/entry.py lock entries/maffei-2020 | tail -3 && (time python tools/entry.py run entries/maffei-2020) 2>&1 | tail -15; git status --short
```

```
10 mm further up
11.874342087037917 4.47213595499958
wrote maffei-2020/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-maffei-2020 in executed/maffei-2020/.venv/share/jupyter/kernels/registry-maffei-2020
pass  reproduce_maffei_2020.ipynb  (318 s)

real	5m23.055s
user	0m20.382s
sys	0m3.363s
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
?? entries/maffei-2020/
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=entries/maffei-2020
python3 - <<'E'
s=open('cells.py').read()
old='''    print("    NIfTI files deposited that are participant images: 0 of", len(m["files"]), "files")'''
assert old in s
s=s.replace(old,'''    group = ("beta_", "ess_", "spmF_", "mask", "ResMS", "RPV", "SPM.mat")
    print("    files deposited:", len(m["files"]), "| not a group-level SPM result:", [f for f in m["files"] if not f.startswith(group)])''')
open('cells.py','w').write(s)
import sys
p='entries/maffei-2020/visspeech.py'
h=open(p).read()
h=h.replace('def record(number, tries=8):','@functools.lru_cache\ndef record(number, tries=8):').replace('import hashlib\n','import functools\nimport hashlib\n',1)
open(p,'w').write(h)
E
sed -i 's/runtime_minutes: 3/runtime_minutes: 5/' $E/entry.yaml
python3 build.py cells.py $E/reproduce_maffei_2020.ipynb
cat > rec.py <<'E'
import yaml
class D(yaml.SafeDumper): pass
def P(s): return ' '.join(s.split())
NB='reproduce_maffei_2020.ipynb'
O=[]
def out(c,o,notes,dev=(),measured=None,assumed=False,blocked=None):
    d={'claim':c,'outcome':o}
    if blocked: d['blocked_by']=blocked
    else: d['notebook']=NB; d['output']='claim:'+c
    if measured is not None: d['measured']=measured
    if assumed: d['assumed']=True
    d['notes']=P(notes)
    if dev: d['deviations']=[P(x) for x in dev]
    O.append(d)
beh="The record holds three group-level fMRI analyses only. No responses are in it, nor in record 3881470, which the paper cites and whose three files are the same (same MD5). The paper names no other deposit."
out('motion-energy-similar','blocked','The clips are not in the record, nor in record 3881470 (same files). The paper offers four example clips as supporting information, one per condition, which is not enough for a test on 40 clips per language.',blocked='data_missing')
for c in ['fig1a-rendering-above-chance','fig1b-dprime-languages-similar','fig1b-dprime-above-zero','fig1c-bias-forward-italian','fig1c-no-bias-arabic','fig1bc-experiments-similar','fig1a-language-above-chance','fig1d-dprime-rendering-similar','fig1d-dprime-above-zero','fig1d-bias-follows-rendering','language-task-more-sensitive','task-sensitivities-uncorrelated']:
    out(c,'blocked',beh,blocked='data_missing')
out('fig2-visual-speech-network','blocked','The group analysis of the mean of all conditions, one of the four ANOVAs of the Methods, is not in the record (or in record 3881470, same files), and it cannot be rebuilt from the other three contrasts.',blocked='data_missing')
imp='SPM12 inference written again in Python and applied to the deposited F-map; the first level and the preprocessing are not checked.'
nsp='Non-sphericity as in the deposited SPM.mat, which models an unequal variance per time bin and no covariance between bins. The residuals of neighbouring bins correlate at 0.19 to 0.25 (-0.09 expected if independent).'
def t1(c,k,p,fs,extra=''):
    out(c,'reproduced',f"k = {k}, whole-brain cluster p-FWE = {p}; F = {', '.join('%.3f'%f for f in fs)} at the coordinates of Table 1, each 0 mm away. {extra}",[imp,nsp],[round(fs[0],2),k]+[round(f,2) for f in fs[1:]])
t1('table1-language-left-fga',265,'0.00046',[6.435,3.497])
t1('table1-language-right-ots',353,'4.9e-05',[5.327,4.947,3.704])
t1('table1-language-precuneus',169,'0.0071',[4.057,3.672,3.439])
tdev=['A t-test across participants, t(19), needs participant images that are not in the record. Assumed instead, the t-contrast for each bin in the group ANOVA with its pooled error, 209 degrees of freedom (reading b of the criterion). The paper does not say which it used ("post-hoc t-tests on each time bin", Methods, fMRI analysis, last paragraph). An approximate t(19) from the variance components of the group model is shown and decides nothing.',
'Bin 1 is the first FIR bin, since the Methods call the first bin "one TR at stimulus onset" (fMRI analysis, paragraph 3). The other numbering is shown.']
Q=' Open question for the authors, whether the t-tests were made across participants or in the group model.'
out('fig4-fga-early-italian-late-arabic','partially_reproduced','Left FGa, Italian above Arabic in bins 1 to 3 (q = 0.0012, 0.0012, 0.0047), below in bins 6 to 8 (q = 0.0012, 0.0515, 0.0112), so bin 7 narrowly fails. With bin 1 as the second FIR bin, 2 of 3 early and 1 of 3 late bins are significant. Approximate t(19), bins 1, 2, 3 and 6. All give a partial match. Right FGa, bins 1 to 3 and bin 8. Interaction with rendering mode at the left FGa, smallest q = 0.156; the late difference is mostly in Backward clips.'+Q,tdev,assumed=True)
out('fig4-iog-ots-like-fga','reproduced','Mean Italian minus Arabic (x1000) over bins 1 to 3 and 6 to 8, OTS 16.9 and -8.8, left IOG 25.4 and -20.5, right IOG 25.9 and -6.5. OTS significant in bins 2 and 3 (q = 0.020, 0.0010) and bin 8 (q = 0.048). The other numbering gives the same outcome. With the approximate t(19) no late OTS bin is significant (smallest q = 0.16) and the claim would not be reproduced. Correlation of the 12 means with left FGa, 0.73, 0.93 and 0.82.'+Q,tdev,assumed=True)
out('fig4c-precuneus-opposite','not_reproduced','Italian below Arabic in bins 3 and 4 (q = 0.0080, 0.0001). In bins 7 and 8 Italian is above, the stated direction, but not significantly after FDR (q = 0.071, 0.152; uncorrected p = 0.018, 0.051). The criterion asks for a significant bin in each phase. The other numbering and the approximate t(19) also have no significant late bin.'+Q,tdev,assumed=True)
svc='Correction at the peak level (a) and at the cluster level (b, voxels inside the sphere, as SPM counts them), with SPM\'s analytic resels for a sphere. The cluster level with the whole cluster\'s extent is shown as a variant.'
out('table1-language-pmvs-pmd','reproduced','Sphere (-39 3 54), F = 4.54 at (-44 6 50), p-FWE = 0.00048 at the peak and 0.0011 for the cluster, threshold 0.0042. Sphere (-48 3 42), 0.0023 at the peak and 0.016 for the cluster. Whole cluster k = 84, of which 60 voxels are in the first sphere; whole-brain p-FWE = 0.13.',[imp,nsp,svc,'Table 1\'s k matches the whole cluster, not the voxels inside the sphere.'],[4.54,84])
out('fig5a-pmvs-pmd-late-italian','reproduced','Italian above Arabic in bins 6 to 9 (q = 0.0033, below 0.0001, 0.0024, 0.033) and in none of bins 1 to 5 (bin 5, q = 0.060) or 10 to 12. With bin 1 as the second FIR bin, 3 of 4 late bins and one early bin are significant, a partial match. With the approximate t(19) only bin 7 is, also partial. Interaction there, smallest q = 0.365. Open questions for the authors, the form of the t-tests and the numbering of the bins.',tdev,assumed=True)
out('roi-language-ffa-pits','reproduced','Threshold 0.0042. Left FFA, F = 6.44, p-FWE = 8.8e-07 at the peak and 0.0003 for the cluster. Right pITS, F = 3.93, 0.0028 at the peak and 0.0088 for the cluster (20 voxels inside the sphere), so the cluster level would give partially reproduced. With the whole extent (353 voxels) both are significant. Both spheres meet a cluster that is significant over the whole brain. Open question for the authors, at which level the small-volume correction was applied. "p-corr" is defined as cluster-level in the Methods and used for ROI results, while the ROI method says only "FWE-SVC".',[imp,nsp,svc,'Assumed, correction at the peak level, because an 8 mm sphere cuts clusters short, which makes the cluster level depend on the sphere. The cluster level gives a partial match.'],assumed=True)
out('roi-language-absent','reproduced','No voxel above p < 0.001 in any of the five spheres. Largest F and peak p-FWE, PMvi 1.32 (0.80) and 1.30 (0.81), MT+/V5 2.77 (0.11) and 2.28 (0.32), TVSA 1.92 (0.56).',[imp,nsp,svc])
t1('table1-rendering-left-ips',376,'5.6e-05',[6.164,3.988,3.417])
t1('table1-rendering-left-fgb',137,'0.027',[4.977])
t1('table1-rendering-right-ips',224,'0.0022',[4.352,4.075,3.256])
out('fig4ef-early-forward','partially_reproduced','Right IPS, Forward above Backward in bins 1 and 2 (q = 0.0001 and below 0.0001). Left FGb, bin 1 (q = 0.0048) but not bin 2 (q = 0.063, uncorrected p = 0.026). With the other numbering, and with the approximate t(19), the right IPS holds in both bins and the left FGb in none, also partial.'+Q,tdev,assumed=True)
out('fig4d-left-ips-trend','reproduced','Forward above Backward in bins 2 and 3, uncorrected p = 0.013 and 0.035. After FDR, q = 0.022 and 0.052, so "uncorrected only" holds for bin 3 alone. With the other numbering one of the two bins has p < 0.05 (partial); with the approximate t(19) neither has. Open questions for the authors, the form of the t-tests and the numbering of the bins.',tdev,assumed=True)
out('fig3-fga-fgb-separate','reproduced','265 and 137 voxels, none in common. The clusters nearly touch, with 2.83 mm between the closest voxel centres and 5 FGb voxels within 4 mm of FGa. With a cluster-forming p < 0.005 they share 2 voxels.',[imp,nsp],0)
out('table1-rendering-pmvi','reproduced','Sphere (-51 9 9), F = 4.09 at (-56 10 6), p-FWE = 0.0020 at the peak and 0.0021 for the cluster, threshold 0.0042. Sphere (-48 12 9), 0.0025 at the peak and 0.0086 for the cluster. Whole cluster k = 111, of which 49 voxels are in the first sphere named; its highest maximum is F = 4.30 at (-62 4 10), which Table 1 does not list. Whole-brain p-FWE = 0.062.',[imp,nsp,svc,'Table 1\'s k matches the whole cluster, not the voxels inside the sphere.'],[4.09,111])
out('roi-rendering-absent','not_reproduced','Threshold 0.0042. One sphere is significant under each reading, the left FFA at the peak level (F = 3.97 at (-32 -60 -8), p-FWE = 0.0028; cluster 0.024) and the TVSA at the cluster level (37 voxels, p-FWE = 0.0037; peak 0.0096, F = 3.58). The left FFA peak belongs to the FGb cluster the paper reports. Others, largest F and peak p-FWE, PMvs/PMd 3.20 (0.030) and 3.61 (0.0086), MT+/V5 3.08 (0.043) and 3.66 (0.0075), pITS 1.26 (0.81) and 1.77 (0.62), right FFA 2.17 (0.37). Open question for the authors, the level of the correction.',[imp,nsp,svc])
t1('table1-interaction-ifg-triang',193,'0.0045',[6.119,3.729])
t1('table1-interaction-lingual',464,'6.3e-06',[5.457,3.907,3.294])
rel='The mean of all conditions is not in the record, so conditions are compared with each other only. They are rebuilt from the three contrasts, assuming weights of +1 and -1 in each.'
out('fig4g-ifg-triang-shifted','partially_reproduced','Reading (ii), interaction significant with Forward above Backward for Arabic in bins 3 and 4 (q = 0.017, 0.0097) and for Italian in bins 8 to 10 (q = 0.0074, 0.0049, 0.0060). With the other numbering 1 of 2 and 2 of 3 bins. Approximate t(19), 1 of 2 and 3 of 3. Reading (i) needs the correlation between the two contrasts; if they are uncorrelated it gives the same bins. The negative responses to Backward clips are untested (mean of all conditions missing), so the full criterion cannot be met.'+Q,tdev+[rel],assumed=True)
out('fig4g-ifg-triang-no-preference','blocked','The first test (Italian Forward in bin 8 against Arabic Forward in bin 3) needs the mean of all conditions, and both tests need the participants\' values; neither is in the record. The two Forward minus Backward differences of the second test are alike in the group means, 23.0 and 22.2 (x1000), without a test.',blocked='data_missing')
out('fig4h-lingual-deactivation','partially_reproduced','Arabic Backward and Italian Forward are the two lowest conditions in bins 3 and 4, and the interaction is negative and significant (q below 0.0001 and 0.011). The same holds with the other numbering. Approximate t(19), one of two bins. The general de-activation is untested (mean of all conditions missing), so the full criterion cannot be met. Time courses relative to the mean of conditions correlate at 0.61 (AB with IF) and 0.13 (IB with AF).'+Q,tdev+[rel,'The correlations of time courses are of values relative to the mean of conditions, not of the responses themselves.'],assumed=True)
out('roi-interaction-pmvi','not_reproduced','(a) Largest F = 1.94 and 1.75 in the two spheres, peak p-FWE = 0.53 and 0.64, no voxel above p < 0.001. (b) F = 0.87, p = 0.57 at (-56 10 6). In the whole 111-voxel cluster of rendering mode the interaction F is at most 2.14. Table 1 of the paper has no interaction row for PMvi. Open question for the authors, where and how this interaction was tested.',[imp,nsp,svc])
out('fig5b-pmvi-italian-forward','not_reproduced','Italian Forward is the highest condition in bins 8 and 9, but the interaction is not significant there (q = 0.96, 0.26) or in any bin (smallest q = 0.114). Uncorrected p < 0.05 in bins 9 and 10. Italian Forward is the highest also in bins 1 to 5, 7 and 10. The other numbering and the approximate t(19) give the same outcome. Forward against Backward over languages, q = 0.015 in bin 8 and 0.12 in bin 9.'+Q,tdev+[rel,'The paired t-tests of Italian Forward against each other condition are not reported, as they need participants\' values.'],assumed=True)
out('roi-interaction-absent','reproduced','No voxel above p < 0.001 in any of the nine spheres. Largest F and peak p-FWE, PMvs/PMd 1.90 (0.55) and 1.32 (0.79), MT+/V5 1.98 (0.50) and 2.24 (0.33), FFA 1.50 (0.75) and 1.81 (0.61), pITS 2.29 (0.25) and 1.31 (0.80), TVSA 1.70 (0.67).',[imp,nsp,svc])
out('minimum-effect-size','reproduced','The lowest F of the 22 peaks of Table 1 is 3.256, at (30 -58 44) in the rendering-mode map, and gives 0.1463.',[imp],0.146)
out('error-trials-weaken-effects','blocked','The supplementary analysis with all trials is not in the record. The input names ("Lang_Corr_bin1") and the folder in SPM.mat indicate correct trials only.',blocked='data_missing')
F=[]
def fd(kind,st,about,sev=None,tag=None,**k):
    d={'kind':kind,'about':about}
    if sev: d['severity']=sev
    d['statement']=P(st)
    if tag: d['notebook']=NB; d['output']=tag
    d.update(k); F.append(d)
fd('data_missing','The group analysis of all stimuli against rest, [IF+IB+AF+AB]/4 per time bin, is not in the record. It is one of the four ANOVAs of the paper and the source of Fig 2. Without it no response level against rest can be read, so the time courses of Figs 4 and 5 can be rebuilt only as differences between conditions.','data','major','finding-no-all-stimuli-analysis')
fd('data_missing','The participants\' contrast images (240 per analysis) are not in the record, and their file names are blank in each SPM.mat. The group models cannot be fitted again, and tests across participants, such as those with t(19) that the paper reports for the inferior frontal gyrus, cannot be repeated.','data','major','finding-no-participant-images')
fd('data_missing','The behavioural responses of the three experiments and the 160 clips are not in the record, so the paper\'s behavioural findings (Fig 1) and the motion energy check cannot be tested.','data','major','finding-no-behaviour')
fd('metadata_insufficient','No file says which condition is positive in each contrast, or gives the first-level weights. There is no README, and the description says only that the record includes SPM analyses. The directions of the paper follow if the contrasts are Italian minus Arabic, Forward minus Backward, and [IF-IB] minus [AF-AB].','data','minor','finding-direction-undocumented')
fd('other','The record holds the same three files (same MD5) as record 3881470, the one the paper cites, under a separate concept DOI, and neither record names the other.','data','minor','finding-duplicate-record')
fd('methods_unavailable','Question for the authors. Were the post-hoc t-tests per time bin made across the 20 participants or as contrasts in the group ANOVA, and is bin 1 the first FIR bin (T = 0 in Figs 4 and 5)? The Methods say only "post-hoc t-tests on each time bin". This attempt assumed contrasts in the group ANOVA and bin 1 as the first FIR bin. Three outcomes would change with an approximate test across participants (fig4-iog-ots-like-fga, fig5a-pmvs-pmd-late-italian, fig4d-left-ips-trend).','paper')
fd('methods_unavailable','Question for the authors. Was the small-volume correction in the ROIs applied at the peak or at the cluster level? The Methods define "p-corr" as cluster-level and the Results use it for ROIs, but the ROI section says only "FWE-SVC". This attempt assumed the peak level for roi-language-ffa-pits; the cluster level would make it a partial match.','paper')
fd('paper_inconsistency','The text reports a significant interaction of language and rendering mode in PMvi and cites Table 1, which has no such row. In the deposited interaction map F is 0.87 (p = 0.57) at the PMvi peak of Table 1 and at most 1.94 in the PMvi spheres. Question for the authors, where and how was this interaction tested?','paper')
fd('other','The text says that no posterior ROI shows a main effect of rendering mode. In the deposited map the left FFA sphere passes the paper\'s ROI threshold at the peak level (p-FWE = 0.0028 against 0.0042), through the edge of the FGb cluster, and the TVSA sphere passes it at the cluster level (0.0037).','paper')
R={'schema_version':3,'id':'maffei-2020-01','datasets':[{'archive':'zenodo','id':'4575702','version':'4575702','doi':'10.5281/zenodo.4575702','relation':'primary'}],
'paper':'doi:10.1371/journal.pone.0234695','date':'2026-12-27','entry':'maffei-2020',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/52105609201'}},
'outcomes':O,'findings':F}
s=yaml.safe_dump(R,sort_keys=False,width=100,allow_unicode=True).replace("date: '2026-12-27'","date: 2026-12-27")
D.ignore_aliases=lambda *a:True
s=yaml.dump(R,Dumper=D,sort_keys=False,width=100,allow_unicode=True).replace("date: '2026-12-27'","date: 2026-12-27")
root=''
open(root+'attempts/maffei-2020-01.yaml','w').write(s)
import collections; c=collections.Counter(o['outcome'] for o in O); print(len(O),c)
cl=yaml.safe_load(open(root+'claims/maffei-2020.yaml'))['claims']; print(len(cl),set(x['id'] for x in cl)^set(o['claim'] for o in O))
E
python3 rec.py
grep -n "ten behavioural" texts.py cells.py | cut -c1-120
cat > $E/README.md <<'X'
# Maffei et al. (2020) from Zenodo record 4575702

Tests the findings of [Maffei et al. (2020)](https://doi.org/10.1371/journal.pone.0234695) on
[Zenodo record 4575702](https://zenodo.org/records/4575702), which holds the paper's group-level SPM12
analyses for three contrasts: language (Italian or Arabic), rendering mode (Forward or Backward) and their
interaction, over 12 time bins in 20 participants. The record has no behaviour, clips, participants' images or
analysis of all stimuli against rest.

| Claim | Outcome |
|---|---|
| Table 1, whole-brain clusters (eight claims) | Reproduced |
| Table 1, regions of interest (PMvs/PMd for language, PMvi for rendering mode) | Reproduced |
| FGa and FGb clusters share no voxel | Reproduced |
| Smallest effect size of Table 1 | Reproduced |
| No language effect in PMvi, MT+/V5, TVSA; no interaction in posterior regions or PMvs/PMd | Reproduced |
| Language effect in left FFA and right pITS | Reproduced, with an assumption |
| No rendering-mode effect in posterior regions or PMvs/PMd | Not reproduced |
| Interaction in PMvi | Not reproduced |
| Time courses of OTS and IOG, PMvs/PMd, left IPS | Reproduced, with an assumption |
| Time courses of FGa, right IPS and FGb, IFG-triang, lingual gyrus | Partially reproduced, with an assumption |
| Time courses of the precuneus and PMvi | Not reproduced, with an assumption |
| All stimuli against rest, IFG-triang peaks, error trials | Blocked: data missing |
| Behaviour (twelve claims) and motion energy of the clips | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Every peak and cluster size of Table 1 comes out of the record as printed. The tests per time bin rest on the
pooled error of the group model, since a test across participants needs images that are not in the record.

Checks made: the design, degrees of freedom, contrasts and grid against the Methods; the deposited F-maps
against the deposited estimates; the covariance the model assumes against its residuals; and the direction of the
contrasts against the paper's figures as the text describes them.

- `reproduce_maffei_2020.ipynb`: the analysis. It takes about five minutes, nearly all of it reading from Zenodo.
- `visspeech.py`: loading, SPM's random field inference for F-maps, clusters, regions of interest and tests per
  time bin.

The attempt record is [`attempts/maffei-2020-01.yaml`](../../attempts/maffei-2020-01.yaml).
X
```

```
42 Counter({'reproduced': 18, 'blocked': 16, 'partially_reproduced': 4, 'not_reproduced': 4})
42 set()
texts.py:82:| motion-energy-similar and the ten behavioural claims | blocked, data missing |
cells.py:41:| motion-energy-similar and the ten behavioural claims (fig1a to fig1d, language-task-more-sensitive, task-s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=entries/maffei-2020
sed -i 's/the ten behavioural/the twelve behavioural/' texts.py cells.py; python3 build.py cells.py $E/reproduce_maffei_2020.ipynb
cd  grep -nP "—|\brather\b" -r entries/maffei-2020/*.{py,md,yaml,ipynb} attempts/maffei-2020-01.yaml
(time python tools/entry.py all entries/maffei-2020) 2>&1 | tail -12; date -u
python3 - <<'X'
import json
n=json.load(open('executed/maffei-2020/reproduce_maffei_2020.ipynb')); 
for c in n['cells']:
    if c['cell_type']!='code': continue
    t=c['metadata'].get('tags',[]); s=''.join(''.join(o.get('text',[])) for o in c['outputs'])
    if any(x.startswith('finding') for x in t): print(t,'\n',s)
    if any(o['output_type']=='error' or o.get('name')=='stderr' for o in c['outputs']): print('ERR',t)
open('/tmp/claude-1001/w/new.txt','w').write('\n'.join(''.join(''.join(o.get('text',[])) for o in c['outputs']) for c in n['cells'] if c['cell_type']=='code'))
X
grep -c . $TMPDIR/w/new.txt; grep -v '^$\|=====\|loaded' $TMPDIR/w/out.txt | sort > $TMPDIR/w/o1; grep -v '^$\|loaded' $TMPDIR/w/new.txt | sort > $TMPDIR/w/o2; diff $TMPDIR/w/o1 $TMPDIR/w/o2 | cut -c1-200 | head -40
```

```
Installed kernelspec registry-maffei-2020 in executed/maffei-2020/.venv/share/jupyter/kernels/registry-maffei-2020
0 error(s)
pass  reproduce_maffei_2020.ipynb  (228 s)

real	4m3.188s
user	0m29.088s
sys	0m3.633s
Sun Dec 27 12:45:18 UTC 2026
['finding-no-all-stimuli-analysis'] 
 Lang.zip: 42 files: 32 beta maps, ['ess_0001.nii', 'ess_0002.nii', 'ess_0003.nii', 'mask.nii', 'ResMS.nii', 'RPV.nii', 'SPM.mat', 'spmF_0001.nii', 'spmF_0002.nii', 'spmF_0003.nii']
TimeRev.zip: 42 files: 32 beta maps, ['ess_0001.nii', 'ess_0002.nii', 'ess_0003.nii', 'mask.nii', 'ResMS.nii', 'RPV.nii', 'SPM.mat', 'spmF_0001.nii', 'spmF_0002.nii', 'spmF_0003.nii']
LangxTimeRev.zip: 42 files: 32 beta maps, ['ess_0001.nii', 'ess_0002.nii', 'ess_0003.nii', 'mask.nii', 'ResMS.nii', 'RPV.nii', 'SPM.mat', 'spmF_0001.nii', 'spmF_0002.nii', 'spmF_0003.nii']
Paper: four ANOVAs. Missing here: the mean of all conditions, [IF+IB+AF+AB]/4 (Fig 2).

['finding-no-behaviour'] 
 Files in the record: ['TimeRev.zip', 'Lang.zip', 'LangxTimeRev.zip']
Responses, clips or a README among them: none; the zips hold group SPM results only (cell above).

['finding-no-participant-images'] 
 Lang | input images listed: 240 | with a file name: 0 | description of the first: Contrast 1: Lang_Corr_bin1
[... 49 more lines not kept]
```

**Agent**

The clean run passes in 228 s with no check errors, and its numbers match my development run. Last step is the handover package.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/maffei-2020; ls -R executed/maffei-2020/handover; python3 -c "
import json;t=json.dumps(json.load(open('executed/maffei-2020/handover/reproduce_maffei_2020.ipynb')));print('Result:' in t,'## Summary' in t)"; git status --short entries attempts claims questions executed; date -u
```

```
wrote executed/maffei-2020/handover
executed/maffei-2020/handover:
maffei-2020.yaml
reproduce_maffei_2020.ipynb
visspeech.py
False False
?? attempts/maffei-2020-01.yaml
?? entries/maffei-2020/
Sun Dec 27 12:45:53 UTC 2026
```

**Agent**

The attempt on maffei-2020 is finished: of 42 claims, 18 are reproduced, 4 partially reproduced, 4 not reproduced and 16 blocked for missing data. The checks report 0 errors, the notebook runs from a clean environment, and the handover package is built. I have not verified my own work or committed anything.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `table1-language-left-fga`, `-right-ots`, `-precuneus`, `-pmvs-pmd` | reproduced |
| `table1-rendering-left-ips`, `-left-fgb`, `-right-ips`, `-pmvi` | reproduced |
| `table1-interaction-ifg-triang`, `-lingual` | reproduced |
| `fig3-fga-fgb-separate`, `minimum-effect-size`, `roi-language-absent`, `roi-interaction-absent` | reproduced |
| `roi-language-ffa-pits`, `fig4-iog-ots-like-fga`, `fig5a-pmvs-pmd-late-italian`, `fig4d-left-ips-trend` | reproduced, on an assumption |
| `fig4-fga-early-italian-late-arabic`, `fig4ef-early-forward`, `fig4g-ifg-triang-shifted`, `fig4h-lingual-deactivation` | partially reproduced, on an assumption |
| `roi-rendering-absent`, `roi-interaction-pmvi` | not reproduced |
| `fig4c-precuneus-opposite`, `fig5b-pmvi-italian-forward` | not reproduced, on an assumption |
| `fig2-visual-speech-network`, `fig4g-ifg-triang-no-preference`, `error-trials-weaken-effects`, `motion-energy-similar` | blocked, data missing |
| All 12 behavioural claims (`fig1a-*` to `fig1d-*`, `language-task-more-sensitive`, `task-sensitivities-uncorrelated`) | blocked, data missing |

## 2. The dataset, assumptions and questions

**What the record supports.** It holds three group-level SPM12 analyses: language, rendering mode and their interaction. All 22 peaks of Table 1 come out at their printed coordinates and F values, and all ten cluster sizes match to the voxel.

**Findings about the data**
- Major: the analysis of all stimuli against rest is missing.
- Major: the participants' images are missing.
- Major: the behavioural responses and the clips are missing.
- Minor: the direction of the contrasts is not documented.
- Minor: the record holds the same files as 3881470, the one the paper cites, and neither record names the other.

**Findings about the paper**
- The text reports a PMvi interaction and cites Table 1, which has no such row. In the deposited map F is 0.87 (p = 0.57) at that peak.
- The paper says no posterior region shows a rendering-mode effect. The left FFA passes the threshold at the peak level and the TVSA at the cluster level.

**Assumptions**
- *Tests per time bin* use the pooled error of the group model, because a test across participants needs the missing images. An approximate version of that test would lower three outcomes: `fig4-iog-ots-like-fga`, `fig5a-pmvs-pmd-late-italian` and `fig4d-left-ips-trend`.
- *Bin 1 is the first FIR bin*, from the Methods ("one TR at stimulus onset"). The other numbering would make `fig5a` and `fig4d` partial.
- *Small-volume correction is at the peak level.* This decides only `roi-language-ffa-pits`; the cluster level would make it partial. The paper's wording partly favours the cluster level, so the verifier should look at this one.

**Questions for the paper's authors**
- Were the post-hoc t-tests made across participants or in the group model, and which bin is bin 1?
- At which level was the small-volume correction applied?
- Where and how was the PMvi interaction tested?

I asked no questions of a reader.

## 3. Points where the protocol was unclear

1. It does not say what to do when one of two allowed readings cannot be run because data are missing. I ran the other, marked the outcome as assumed, and showed an approximation of the missing one.
2. It does not say how to judge a claim when part of its criterion cannot be tested. For `fig4g-ifg-triang-shifted` and `fig4h-lingual-deactivation` I used the partial outcome, whose own conditions were met, and noted the untested part.
3. For a claim of absence, it says the rule for several readings does not apply, but these criteria list two correction levels. For `roi-rendering-absent`, a different region is significant under each level, so the outcome is the same either way.
4. It asks each finding cell to load only what it needs and be easy to copy. Two finding cells reuse data already in memory, to avoid another slow download.
5. It does not say whether reduced arrays may be kept on disk during development. I kept a temporary file of the extracted arrays outside the repository; the notebook itself reads everything from Zenodo.

## 4. Runtime and failures

- The final notebook run took 228 s and an earlier one 318 s, nearly all of it reading from Zenodo.
- Zenodo returned one 504 error during development, so the loader now retries.
- The work ran from about 12:18 to 12:46 UTC, and no claim was blocked for time.

The record is `attempts/maffei-2020-01.yaml`, the entry is `entries/maffei-2020/`, and the handover package is in `executed/maffei-2020/handover/`.

## End of run

30 turns, 28 minutes, $3.85 at API prices, result: success.
