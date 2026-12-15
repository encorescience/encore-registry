# duvelle-2021 · author · run 49527978213

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper docs docs/archives
```

```
<persisted-output>
Output too large (73.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34285619-1b50-4d9b-bfe4-145a91de8d18/tool-results/bh9wnsm8a.txt

Preview (first 2KB):
Tue Dec 15 11:33:01 UTC 2026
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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34285619-1b50-4d9b-bfe4-145a91de8d18/tool-results/bh9wnsm8a.txt"
}
```

```
1	Tue Dec 15 11:33:01 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1009 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper docs docs/archives* entries/fouke-2025; cat claims/duvelle-2021.yaml; cat papers/datasets/duvelle-2021.yaml; ls questions | grep duv; ls entries | grep -i duv
```

```
<persisted-output>
Output too large (57.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34285619-1b50-4d9b-bfe4-145a91de8d18/tool-results/btgzrh7ms.txt

Preview (first 2KB):
docs/archives.md

docs:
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
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/ebrains.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls entries/fouke-2025; cat attempts/fouke-2025-01.yaml | head -150
```

```
# EBRAINS

- **Datasets.** A dataset version in the EBRAINS Knowledge Graph. The registry
  names it by its DOI's suffix: `10.25493/Q0FG-1X8` is `EBRAINS:Q0FG-1X8`, in
  folders `ebrains-q0fg-1x8` (EBRAINS DOIs ignore case). The version's
  Knowledge Graph id, a UUID, is `kg_id` in the registry's list,
  `targets/ebrains.json`; its record is at
  `https://search.kg.ebrains.eu/instances/<kg_id>`, and its public metadata,
  with no account, at
  `https://search.kg.ebrains.eu/api/groups/public/documents/<kg_id>`. Only
  datasets whose files the data proxy lists without an account can be read;
  most EBRAINS datasets need a login.
- **The target list.** `tools/build_ebrains_targets.py` builds
  `targets/ebrains.json`. The Knowledge Graph's search needs an account, but
  every EBRAINS DOI (prefix `10.25493`) is in DataCite, which is public. The
  builder reads them all and keeps the datasets that name a paper (a DOI
  outside `10.25493` that the DOI's record relates as `IsDocumentedBy`, or
  among the publications of the Knowledge Graph record), whose files the data
  proxy lists anonymously, one version per dataset (the newest it serves).
  Of these candidates, the registry chooses which become targets in
[... 208 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/duvelle-2021.yaml"
}
```

```
1	# Claims for Duvelle, Grieves, Liu, Jedidi-Ayoub, Holeniewska, Harris, Nyberg, Donnarumma, Lefort,
2	# Jeffery, Summerfield, Pezzulo & Spiers (2021), "Hippocampal place cells encode global location but
3	# not connectivity in a complex space", Current Biology 31, 1221-1233, on EBRAINS dataset
4	# 10.25493/7NJQ-ANH ("Hippocampal place cell recordings in a Four-Room navigation task", v1).
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
6	# protocol as stated in docs/protocol.md (pilot-20).
7	#
8	# Text read: the version of record (open access), as served by Europe PMC (PMC7988036, JATS),
9	# in paper/10.1016-j.cub.2021.01.005.txt: Summary, Results with Tables 1 to 3, Discussion, STAR
10	# Methods. Supplement read: Document S1 (Figures S1 to S7, Tables S1 to S4, mmc1.pdf) and Document
11	# S2 (article plus supplement, mmc4.pdf), both extracted into the same text file. Equations lost in
12	# the JATS text (bridge index, decoder, confusion matrix) were read from the mmc4 text. Figure panels
13	# were read from rendered PDF pages: Figure 1 and 2 (mmc4 pages 3 and 6), Figure 4 (page 11), and
14	# Figures S3, S5 and S6 (mmc1 pages 6, 9 and 10). Videos S1 and S2 were not read.
15	#
16	# Code: the paper's MATLAB code is deposited inside the same EBRAINS dataset (Data and code
17	# availability; Key Resources Table). It was not read: the reader may not open the dataset's files,
18	# and the code is among them. No other repository is linked. Every method below is from the STAR
19	# Methods, the legends and the tables; the author may read the deposited code and should say where it
20	# settles a detail named open here.
[... 1012 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/6ba32f59-e7a0-4cc3-a465-86e1fdf2ffc9?limit=500" -o list.json; python -c "
import json;d=json.load(open('list.json'));print(d.keys());o=d['objects'];print(len(o))
for x in o: print(x.get('name'),x.get('bytes'))
" | head -100; grep -n -i 7njq -A30 targets/ebrains.json | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "
import json;d=json.load(open('list.json'));o=d['objects']
for x in o[100:]: print(x.get('name'),x.get('bytes'))
"
```

```
Code/analyseQUAD_dependencies/quadtest2.m 115417
Code/analyseQUAD_dependencies/quadtest_temp.m 52699
Code/analyseQUAD_dependencies/rgb.m 9286
Code/analyseQUAD_dependencies/runANOVAN.m 5672
Code/analyseQUAD_dependencies/runRMANOVA.m 6043
Code/analyseQUAD_dependencies/shiftSTRAIN.m 5299
Code/analyseQUAD_dependencies/single_session_index.m 7035
Code/analyseQUAD_dependencies/stable_cell_index.m 3938
Code/analyseQUAD_dependencies/templateNV.m 2008
Code/analyseQUAD_dependencies/testreprep.m 8851
Code/analyseQUAD_dependencies/vectorDATAGROUP.m 1730
Code/analyseQUAD_dependencies/vidELEFIG.asv 13246
Code/analyseQUAD_dependencies/vidELEFIG.m 13422
Code/readme_code.txt 2041
Data 0
Data/Four_Room_bdata_big.mat 364034606
Data/Four_Room_sdata_big.mat 1046649134
Data/Raw histology 0
Data/Raw histology/r35_L_big.TIF 14101672
Data/Raw histology/r35_R_big.TIF 14101672
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://data-proxy.ebrains.eu/api/v1/public/datasets/6ba32f59-e7a0-4cc3-a465-86e1fdf2ffc9; curl -sL "$B/Data/readme_data.txt" -o readme_data.txt; curl -sL "$B/Code/readme_code.txt"; wc -l readme_data.txt; python - <<'E'
import fsspec
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/6ba32f59-e7a0-4cc3-a465-86e1fdf2ffc9/"
for f in ["Data/Four_Room_bdata_big.mat","Data/Four_Room_sdata_big.mat"]:
    with fsspec.open(B+f,"rb") as fh:
        print(f, fh.read(200)[:140])
E
```

```
Exit code 1
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% ################################################################# %% DESCRIPTION
% See analyseQUAD.m
% Script to control figure functions and overall data analysis for:
% Duvelle, Grieves et al. (2020/2021) 
% Hippocampal place cells encode global location but not changes in environmental connectivity in a 4-room navigation task
% Hippocampal place cells encode global location but not connectivity in a complex space
%
% This script acts as a controller, collecting data, preparing indices and then
% running selected figure functions which may also do their own analyses on the 
% main data file.
%
% At the top of the function a list of subfunctions can be seen, each one creates
% a figure and may also run intermediate analyses required for that figure.
% These functions will be run when their value is set to true, i.e.:
% config.fig_task_protocol = 1;
% will produce part of figure 1. These functions have brief descriptions of their
% purpose.
%
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q dv && . dv/bin/activate && uv pip install -q fsspec aiohttp requests h5py scipy numpy pandas statsmodels matplotlib nbformat nbclient ipykernel pingouin 2>&1 | tail -2; python - <<'E'
import fsspec
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/6ba32f59-e7a0-4cc3-a465-86e1fdf2ffc9/"
for f in ["Data/Four_Room_bdata_big.mat","Data/Four_Room_sdata_big.mat","Data/epoly.mat"]:
    with fsspec.open(B+f,"rb") as fh:
        print(f, fh.read(200)[:140])
E
```

```
Data/Four_Room_bdata_big.mat b'MATLAB 7.3 MAT-file, Platform: PCWIN64, Created on: Mon May  4 17:05:52 2020 HDF5 schema 1.00 .                     \x00\x00\x00\x00\x00\x00\x00\x00\x00\x02IM\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
Data/Four_Room_sdata_big.mat b'MATLAB 7.3 MAT-file, Platform: PCWIN64, Created on: Mon May  4 17:06:36 2020 HDF5 schema 1.00 .                     \x00\x00\x00\x00\x00\x00\x00\x00\x00\x02IM\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
Data/epoly.mat b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Fri Mar 13 09:14:39 2020                                        \x00\x00\x00\x00\x00\x00\x00\x00\x00\x01IM\x0f\x00\x00\x00\xb7\x00\x00\x00x\x9c\xe3c'
Shell cwd was reset to
```

**Agent**

HDF5 files, good. Reading the data readme.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/readme_data.txt"
}
```

```
1	%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
2	%% ################################################################# %% Overall introduction
3	%
4	% Reference file for .mat data files provided for dataset comprising Duvelle, Grieves et al. (2020)
5	% Hippocampal place cells encode global location but not changes in environmental connectivity in a 4-room navigation task
6	% https://www.biorxiv.org/content/10.1101/2020.10.20.346130v1
7	% Hippocampal place cells encode global location but not connectivity in a complex space (2021)
8	% Roddy Grieves ([removed: an e-mail address])
9	% updated 29/12/2020
10	% 
11	% Each day rats are placed in the maze and a recording is made which can be around 3 hours long in total
12	% These recordings include different sessions (which are called 'parts' in matlab code etc)
13	% The first 2 sessions are always with all 4 doors open, the 3rd and 4th sessions have some sort of door
14	% change (either one door closed both ways or all doors closed one-way).
15	% The last session is a repeat of the first two, with all doors open
16	% Note, sequence type "Closed-Door" is sometimes named "phase 6" here and
17	% sequence type "One-Way" is sometimes named "phase 7" here.
18	% Sessions named O1, O2, C1, C2, O3 in the manuscript are sometimes named Sa, Sb, Sc, Sd, Se here.
19	%
20	% The data are split between two large Matlab tables, the behaviour data (trial time, door push success
[... 586 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; time python - <<'E'
import fsspec,h5py
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/6ba32f59-e7a0-4cc3-a465-86e1fdf2ffc9/"
fh=fsspec.open(B+"Data/Four_Room_bdata_big.mat","rb",block_size=8*2**20).open()
f=h5py.File(fh,"r")
def show(n,o):
    if isinstance(o,h5py.Dataset): print(n,o.shape,o.dtype,dict(o.attrs))
    else: print(n,"GROUP",dict(o.attrs))
for k in f.keys():
    o=f[k]; show(k,o)
    if isinstance(o,h5py.Group):
        for k2 in list(o.keys())[:20]: show(k+"/"+k2,o[k2])
E
```

```
Exit code 1
#refs# GROUP {}
Traceback (most recent call last):
  File "<stdin>", line 11, in <module>
  File "<frozen _collections_abc>", line 854, in __len__
  File "h5py/_objects.pyx", line 54, in h5py._objects.with_phil.wrapper
  File "h5py/_objects.pyx", line 55, in h5py._objects.with_phil.wrapper
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/h5py/_hl/group.py", line 591, in __len__
    return self.id.get_num_objs()
           ~~~~~~~~~~~~~~~~~~~~^^
  File "h5py/_objects.pyx", line 54, in h5py._objects.with_phil.wrapper
  File "h5py/_objects.pyx", line 55, in h5py._objects.with_phil.wrapper
  File "h5py/h5g.pyx", line 341, in h5py.h5g.GroupID.get_num_objs
  File "h5py/h5fd.pyx", line 159, in h5py.h5fd.H5FD_fileobj_read
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/fsspec/spec.py", line 2207, in readinto
    data = self.read(out.nbytes)
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/fsspec/implementations/http.py", line 649, in read
    return super().read(length)
           ~~~~~~~~~~~~^^^^^^^^
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/fsspec/spec.py", line 2189, in read
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; B=https://data-proxy.ebrains.eu/api/v1/public/datasets/6ba32f59-e7a0-4cc3-a465-86e1fdf2ffc9; time curl -s -o /dev/null -w "%{http_code} %{redirect_url}\n" "$B/Data/epoly.mat"; time curl -s -r 0-99 -o /dev/null -w "%{http_code} %{redirect_url} %{size_download}\n" -L "$B/Data/Four_Room_bdata_big.mat"
```

```
Tue Dec 15 12:11:57 UTC 2026
500 

real	0m0.590s
user	0m0.009s
sys	0m0.005s
500  49

real	0m0.588s
user	0m0.010s
sys	0m0.005s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://data-proxy.ebrains.eu/api/v1/public/datasets/6ba32f59-e7a0-4cc3-a465-86e1fdf2ffc9; curl -s "$B/Data/epoly.mat" | head -c 300; echo; curl -s "$B?limit=2" | head -c 300; echo; curl -s -o /dev/null -w "%{http_code}\n" "https://data-proxy.ebrains.eu/api/v1/buckets/p25b4e-hbp-d000035_FourRoomPC_pub/Data/epoly.mat"; sleep 60; curl -s -o /dev/null -w "%{http_code} %{redirect_url}\n" "$B/Data/epoly.mat"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; time timeout 600 python - <<'E'
import fsspec,h5py
U="https://rgw.cscs.ch/ebrains:hbp-d000035-fourroompc-pub/Data/Four_Room_bdata_big.mat"
fh=fsspec.open(U,"rb",block_size=4*2**20).open()
f=h5py.File(fh,"r")
def show(n,o):
    if isinstance(o,h5py.Dataset): print(n,o.shape,o.dtype,{k:v for k,v in o.attrs.items()})
    else: print(n,"GROUP",dict(o.attrs))
for k in f.keys():
    o=f[k]; show(k,o)
    if isinstance(o,h5py.Group) and k!='#refs#':
        for k2 in list(o.keys())[:20]: show(k+"/"+k2,o[k2])
print(len(f['#refs#']))
E
```

```
Exit code 124

real	10m0.008s
user	0m9.109s
sys	0m2.904s
```

**Agent calls Bash**

```bash
cd $TMPDIR; time curl -s -o /dev/null -w "%{size_download} %{speed_download}\n" "https://rgw.cscs.ch/ebrains:hbp-d000035-fourroompc-pub/Data/Four_Room_bdata_big.mat"
```

Result: the fetched text is not kept.

**Agent**

Range reads through HTTP are far too slow for these HDF5 files (many small objects); a whole-file read into memory takes ~20 s per 364 MB. Switching to reading each file fully into memory.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; uv pip install -q mat-io 2>&1|tail -1; time timeout 900 python - <<'E'
import fsspec,h5py,io,resource
U="https://rgw.cscs.ch/ebrains:hbp-d000035-fourroompc-pub/Data/Four_Room_bdata_big.mat"
with fsspec.open(U,"rb") as fh: buf=io.BytesIO(fh.read())
f=h5py.File(buf,"r")
for k in f.keys():
    o=f[k]; print(k,type(o).__name__, getattr(o,'shape',None), dict(o.attrs) if k!='#refs#' else len(o))
print(list(f['#subsystem#'].keys()))
import matio
try:
    buf.seek(0)
    d=matio.load_from_mat(buf)
    print(type(d), d.keys())
    for k,v in d.items(): print(k,type(v)); 
    t=d['bdata_big'] if 'bdata_big' in d else list(d.values())[-1]
    print(t.shape if hasattr(t,'shape') else t); print(list(t.columns))
except Exception as e: import traceback;traceback.print_exc()
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
E
```

```
Traceback (most recent call last):
  File "<stdin>", line 11, in <module>
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/matio/matio.py", line 27, in load_from_mat
    subsystem_offset, ver, byte_order = read_mat_header(file_path)
                                        ~~~~~~~~~~~~~~~^^^^^^^^^^^
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/matio/utils/matheaders.py", line 85, in read_mat_header
    with open(file_path, "rb") as f:
         ~~~~^^^^^^^^^^^^^^^^^
TypeError: expected str, bytes or os.PathLike object, not BytesIO
#refs# Group None 50526
#subsystem# Group None {}
bdata_big Dataset (1, 6) {'MATLAB_class': np.bytes_(b'table'), 'MATLAB_object_decode': np.int32(3)}
['MCOS']
0.850204 GB

real	0m21.354s
user	0m1.985s
sys	0m0.479s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; P=$(python -c "import matio,os;print(os.path.dirname(matio.__file__))"); ls -R $P | head -40; sed -n 1,80p $P/matio.py; pip show mat-io 2>/dev/null | head -3; uv pip show mat-io | head -3
```

```
/tmp/claude-1001/dv/lib/python3.13/site-packages/matio:
__init__.py
__pycache__
matio.py
subsystem
utils
v4
v5
v7

/tmp/claude-1001/dv/lib/python3.13/site-packages/matio/__pycache__:
__init__.cpython-313.pyc
matio.cpython-313.pyc

/tmp/claude-1001/dv/lib/python3.13/site-packages/matio/subsystem:
__init__.py
__pycache__
subsys.py

/tmp/claude-1001/dv/lib/python3.13/site-packages/matio/subsystem/__pycache__:
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; P=$(python -c "import matio,os;print(os.path.dirname(matio.__file__))"); grep -n "open\|def loadmat7\|h5py.File" $P/v7/*.py | head -20; grep -n "open(" $P/utils/matheaders.py
```

```
/tmp/claude-1001/dv/lib/python3.13/site-packages/matio/v7/matreader7.py:35:def loadmat7(
/tmp/claude-1001/dv/lib/python3.13/site-packages/matio/v7/matreader7.py:44:    with h5py.File(file_path, "r") as f:
/tmp/claude-1001/dv/lib/python3.13/site-packages/matio/v7/matreader7.py:55:    with h5py.File(file_path, "r") as f:
/tmp/claude-1001/dv/lib/python3.13/site-packages/matio/v7/matreader7.py:141:            file_stream : h5py.File object
/tmp/claude-1001/dv/lib/python3.13/site-packages/matio/v7/matwriter7.py:46:    with h5py.File(file_path, "w", userblock_size=MAT_HDF_USER_BLOCK_BYTES) as f:
/tmp/claude-1001/dv/lib/python3.13/site-packages/matio/v7/matwriter7.py:58:    with open(file_path, "r+b") as f:
85:    with open(file_path, "rb") as f:
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; time timeout 900 python - <<'E'
import fsspec,io,resource,pickle
from matio.v7 import loadmat7
U="https://rgw.cscs.ch/ebrains:hbp-d000035-fourroompc-pub/Data/Four_Room_bdata_big.mat"
with fsspec.open(U,"rb") as fh: buf=io.BytesIO(fh.read())
import time;t=time.time()
d=loadmat7(buf,"<",None,False,False)
print(time.time()-t)
t=d['bdata_big']; print(type(t)); 
print(t.shape); 
import pandas as pd
pd.set_option('display.width',250)
for c in t.columns:
    v=t[c].iloc[0]; 
    print(c, type(v).__name__, getattr(v,'shape',''), getattr(v,'dtype',''), repr(v)[:150].replace('\n',' '))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
pickle.dump(t,open('bdata.pkl','wb'))
E
```

```
15.165400743484497
<class 'pandas.DataFrame'>
(150, 141)
rat ndarray (1,) <U3 array(['r35'], dtype='<U3')
date float64 () float64 np.float64(31122019.0)
partn float64 () float64 np.float64(1.0)
part ndarray (1,) <U3 array(['S8a'], dtype='<U3')
part2 ndarray (1,) <U2 array(['S8'], dtype='<U2')
duration float64 () float64 np.float64(1460.64)
directory ndarray (1,) <U49 array(['Y:\\Spiers lab\\Eleonore\\FourRoomExp\\r35\\2019-12-31'],       dtype='<U49')
positions ndarray (73032, 3) float32 array([[  95.50327 , -152.2634  ,   29.7     ],        [  95.42911 , -152.3271  ,   29.72    ],        [  95.324394, -152.43819 ,   29.74    ],       
speed ndarray (73032, 1) float32 array([[ 5.0854707],        [ 7.787638 ],        [10.87887  ],        ...,        [29.40081  ],        [31.140972 ],        [32.184444 ]], shape=(7303
HD ndarray (73032, 1) float32 array([[206.60545],        [220.66162],        [226.68889],        ...,        [308.3723 ],        [310.1802 ],        [310.89746]], shape=(73032, 1),
dwellmap ndarray (81, 71) float32 array([[0., 0., 0., ..., 0., 0., 0.],        [0., 0., 0., ..., 0., 0., 0.],        [0., 0., 0., ..., 0., 0., 0.],        ...,        [0., 0., 0., ...,
HDdwellmap ndarray (64, 1) float32 array([[26.27    ],        [26.09    ],        [25.636667],        [24.663334],        [23.423334],        [22.466667],        [22.376667],        [22
epoly ndarray (40, 2) float32 array([[  52.734474,  -97.522194],        [ 130.73447 ,  -97.522194],        [ 130.73447 ,  -19.52219 ],        [  52.734474,  -19.52219 ],        [  
phase float64 () float64 np.float64(6.0)
sequence str   'a'
closed_doors ndarray (1, 1) object array([[array([], dtype='<U1')]], dtype=object)
doormat ndarray (3, 4) bool array([[False, False, False, False],        [False, False, False, False],        [False, False, False, False]])
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; . dv/bin/activate; time timeout 1500 python - <<'E'
import fsspec,io,resource,pickle,time
from matio.v7 import loadmat7
U="https://rgw.cscs.ch/ebrains:hbp-d000035-fourroompc-pub/Data/Four_Room_sdata_big.mat"
t0=time.time()
with fsspec.open(U,"rb") as fh: buf=io.BytesIO(fh.read())
print("dl",time.time()-t0)
d=loadmat7(buf,"<",None,False,False)
print("parse",time.time()-t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
del buf
t=d['sdata_big']; print(t.shape)
for c in t.columns:
    v=t[c].iloc[0]
    print(c, type(v).__name__, getattr(v,'shape',''), getattr(v,'dtype',''), repr(v)[:120].replace('\n',' '))
pickle.dump(t,open('sdata.pkl','wb'),protocol=5)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
E
ls -la $TMPDIR/*.pkl
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34285619-1b50-4d9b-bfe4-145a91de8d18/tool-results/bkgd1l2q2.txt

Preview (first 2KB):
Tue Dec 15 12:24:51 UTC 2026
dl 46.28203272819519
parse 128.2531931400299 3.929444 GB
(2785, 325)
rat ndarray (1,) <U3 array(['r35'], dtype='<U3')
date float64 () float64 np.float64(31122019.0)
partn float64 () float64 np.float64(1.0)
part ndarray (1,) <U3 array(['S8a'], dtype='<U3')
uci ndarray (1,) <U16 array(['r35.31122019.1.1'], dtype='<U16')
tet float64 () float64 np.float64(1.0)
clu uint8 () uint8 np.uint8(1)
spike_index ndarray (221, 1) uint32 array([[ 1746],        [ 1746],        [ 3143],        [ 5000],        [ 6828],        [ 6828],        [ 6828],        [
part_spike_index ndarray (221, 1) uint32 array([[  261],        [  261],        [ 1658],        [ 3515],        [ 5343],        [ 5343],        [ 5343],        [
spike_times ndarray (221, 1) float64 array([[  34.90279007],        [  34.90872955],        [  62.8379364 ],        [  99.97827148],        [ 136.53894043], 
isod float64 () float64 np.float64(17.550914132288696)
lratio float64 () float64 np.float64(0.008869527806546432)
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-170 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34285619-1b50-4d9b-bfe4-145a91de8d18/tool-results/bkgd1l2q2.txt | grep -v "^waveform_\(mean\|stdv\)" | grep -v NOT_USED | sed -n 20,400p | grep -v "^\(grid\|hd_\|theta\|isi\|burst\|rpv\|speed_\|over_\|intrinsic\|t500\|t25\)"
```

```
waveform_rms_1 float64 () float64 np.float64(17.06682719867257)
waveform_rms_2 float64 () float64 np.float64(16.750212077677457)
waveform_rms_3 float64 () float64 np.float64(32.45470305027504)
waveform_rms_4 float64 () float64 np.float64(22.459483221058143)
waveform_snr_1 float64 () float64 np.float64(0.7344463467597961)
waveform_snr_2 float64 () float64 np.float64(0.6721446514129639)
waveform_snr_3 float64 () float64 np.float64(1.2908276319503784)
waveform_snr_4 float64 () float64 np.float64(0.7162382006645203)
waveform_max_1 float64 () float64 np.float64(24.073812147071457)
waveform_max_2 float64 () float64 np.float64(18.15478294683258)
waveform_max_3 float64 () float64 np.float64(64.90384615384616)
waveform_max_4 float64 () float64 np.float64(24.688290223276994)
waveform_min_1 float64 () float64 np.float64(-10.218871191615973)
waveform_min_2 float64 () float64 np.float64(-7.032575650452489)
waveform_min_3 float64 () float64 np.float64(-35.72539592760181)
waveform_min_4 float64 () float64 np.float64(-16.118349876339078)
waveform_maxt_1 float64 () float64 np.float64(11.0)
waveform_maxt_2 float64 () float64 np.float64(12.0)
waveform_maxt_3 float64 () float64 np.float64(11.0)
waveform_maxt_4 float64 () float64 np.float64(10.0)
[... 244 more lines not kept]
```

**Agent**

Both files parse (bdata 150 rows = 30 sequences x 5 sessions; sdata 2785 rows with deposited rate maps, correlation matrices, cell types and fields). Now surveying counts.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'E'
import pickle,numpy as np,pandas as pd
b=pickle.load(open('bdata.pkl','rb'))
s=pickle.load(open('sdata.pkl','rb'))
s['uci_']=[u[0] for u in s.uci]; s['rat_']=[r[0] for r in s.rat]; b['rat_']=[r[0] for r in b.rat]
print(b.groupby(['phase','rat_']).size()/5)
print(b.groupby('phase').size()/5, b.partn.value_counts().to_dict())
print(s.groupby(['phase','partn']).size())
c=s[s.partn==1]
print(pd.crosstab(c.phase,c.cell_type_itgr))
print(pd.crosstab(c.phase,[x[0] for x in c.cell_type_name]))
print(c.uci_.nunique(), len(c))
print(pd.crosstab(c.rat_,c.phase))
# check cell_type consistent across parts
print(s.groupby('uci_').cell_type_itgr.nunique().max())
# epoly in bdata
print(b.epoly.iloc[0])
print(b.part.apply(lambda x:x[0]).head(10).tolist(), b.sequence.unique())
E
```

```
phase  rat_
6.0    r35     6.0
       r37     3.0
       r38     4.0
       r39     3.0
       r44     3.0
7.0    r35     3.0
       r37     2.0
       r38     2.0
       r39     2.0
       r44     2.0
dtype: float64
phase
6.0    19.0
7.0    11.0
dtype: float64 {1.0: 30, 2.0: 30, 3.0: 30, 4.0: 30, 5.0: 30}
phase  partn
6.0    1.0      325
       2.0      325
       3.0      325
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'E'
import pickle,numpy as np,pandas as pd
b=pickle.load(open('bdata.pkl','rb'))
r=b.iloc[2]
print(r.part, r.doormat.astype(int), [r[f'door_states_{i}'] for i in range(1,13)], r.closed_doors)
print([ (r[f'door_pushes_{i}']) for i in range(1,13)])
ev=[x[0][0] if len(x[0]) else '' for x in r.event_flag_values]; print(''.join(ev))
cbi=r.correct_bell_index
for row in cbi[:4]: print([ (np.asarray(v).ravel().tolist() if hasattr(v,'__len__') or isinstance(v,np.ndarray) else v) for v in row])
print(r.positions[:2], r.positions[-1], r.duration, r.positions[-1,2]-r.positions[0,2])
pm=r.positions_map; d=r.aligned_all_dwellmap
print(pm.min(0),pm.max(0), d.shape, np.nonzero(d.sum(0))[0][[0,-1]], np.nonzero(d.sum(1))[0][[0,-1]])
# check orientation: histogram positions_map
H,_,_=np.histogram2d(pm[:,1],pm[:,0],bins=[np.arange(0.5,86),np.arange(0.5,86)])
print(np.corrcoef(H.ravel(),d.ravel())[0,1], np.corrcoef(H.T.ravel(),d.ravel())[0,1])
for p in range(3,5):
  r=b.iloc[p+5]; print(r.part, r.phase, r.doormat.astype(int).tolist(), r.CTRL_closed_push_prop, r.CTRL_open_push_prop, r.closed_push_prop)
r=b[b.phase==7].iloc[2]; print(r.part, r.doormat.astype(int).tolist(), [r[f'door_states_{i}'] for i in range(1,13)])
print(sorted(set(''.join(x[0][0] if len(x[0]) else '' for x in b.event_flag_values.iloc[0]))))
E
```

```
['S8c'] [[0 0 1 0]
 [0 0 1 0]
 [0 0 1 0]] [np.float64(0.0), np.float64(0.0), np.float64(1.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(1.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(1.0), np.float64(0.0)] [[array(['DC-CD'], dtype='<U5')]]
[np.float64(10.0), np.float64(13.0), np.float64(18.0), np.float64(8.0), np.float64(13.0), np.float64(14.0), np.float64(2.0), np.float64(6.0), np.float64(23.0), np.float64(27.0), np.float64(20.0), np.float64(14.0)]
71355543542113554228c71343aa5428677b134c354gg355428713d435554287b71a55555421342bd213248c6713a4g2228
[[3618.206], [3746.437], [4.0], [3.0], <matio.utils.matclass.MatlabCanonicalEmpty object at 0x7e9f9a389550>, [1.0], [0.0], [34.81401953124987], [-159.62592187500013], [9.33162996081617], [30.32846533255477], ['DA'], [3636.894], [18.687999999999647], [3.0], ['DA'], [1.0]]
[[3746.437], [3841.6], [3.0], [1.0], <matio.utils.matclass.MatlabCanonicalEmpty object at 0x7e9f9a35d9c0>, [1.0], [1.0], [12.242931640625102], [-335.7370488281249], [16.011744197673224], [25.408718108540846], ['CD'], [3750.106], [3.669000000000324], [2.0], ['CB'], [0.0]]
[[3841.6], [3935.144], [1.0], [2.0], <matio.utils.matclass.MatlabCanonicalEmpty object at 0x7e9f9a35da70>, [2.0], [1.0], [8.819921875000091], [-430.9000488281249], [15.60331791885134], [16.492594504522017], ['AB'], [3849.419], [7.81899999999996], [1.0], ['AB'], [1.0]]
[[3935.144], [4136.262], [2.0], [3.0], <matio.utils.matclass.MatlabCanonicalEmpty object at 0x7e9f9a1a0190>, [3.0], [1.0], [7.015912109375222], [-524.4440488281248], [8.02905942719513], [24.366957163938434], ['BC'], [3941.144], [6.0], [1.0], ['BC'], [1.0]]
[[  74.7071  -147.05103 3410.7    ]
 [  74.78898 -146.52391 3410.72   ]] [  78.08122 -159.2348  5004.98   ] 1594.3 1594.28
[5.4048357 5.56045  ] [87.2441  83.04875] (85, 85) [ 0 84] [ 1 84]
0.633947395910259 0.48214133107179685
['S11d'] 6.0 [[0, 1, 0, 0], [0, 1, 0, 0], [0, 1, 0, 0]] 0.1170631329249588 0.2809515190199011 0.11706313292
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; wc -c *.txt; grep -n "^Response to bell\|^Correct door\|^Rate map corr\|^Individual remapping\|^Firing rate remapping\|^Place field\|^Bayesian\|^Behavior discrimination\|^Foraging versus\|^Unit classification\|^Cluster quality\|^Event flags\|^Quantification" 10.1016-j.cub.2021.01.005.txt | head -40
```

```
238466 10.1016-j.cub.2021.01.005.txt
563:Place field over- or under-representation, Closed-Door O2
575:Place field over- or under-representation, Closed-Door C1
611:Place field over- or under-representation, One-Way O2
623:Place field over- or under-representation, One-Way C1
723:Place field size ( STAR methods , “Place field firing rate and area”) also did not significantly change across sessions and fields next to locked doors did not change in size more than those next to unchanged doors ( Figures 3 I, 3J, 3L, and 3M). Similarly, there was no difference in local firing rate ( Figures 3 K and 3N). We also investigated whether place fields moved in response to a locked door by tracking absolute centroid shift across sessions. Fields shifted more between O1 versus O2 than between O2 and C1, indicating that connectivity changes do not specifically induce field displacement (see STAR methods , “Field distance to doorway” and Figure S5 ).
1071:Cluster quality ( Table S2 ) was estimated by calculating isolation distance 69 , 70 , L r a t i o and peak waveform amplitude, taken as the highest amplitude reached by the four mean cluster waveforms in the session with the highest firing rate. For cluster C , containing n C spikes, isolation distance is defined as the squared Mahalanobis distance of the n C th closest non- C spike to the center of C . The squared Mahalanobis distance was calculated as:
1314:Place fields moved the most between sessions O1 and O2 indicating no specific field movement due 
1371:Place fields 
1450:Cluster quality measures for detailed methods regarding these metrics. Values are mean ± standard 
2389:Place field size (STAR methods, ‘‘Place field firing rate and
2544:Place field over- or under-representation,
2554:Place field over- or under-representation,
2579:Place field over- or under-representation,
2589:Place field over- or under-representation,
3308:Event flags
3321:Behavior discrimination
3333:Response to bell sounds
3341:Correct door pushes 
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2021.01.005.txt",
 "offset": 3300,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'E'
import pickle,numpy as np
b=pickle.load(open('bdata.pkl','rb'))
for i in [0,5,40,100]:
    r=b.iloc[i]; p=r.positions[:,:2]; m=r.positions_map
    A=np.c_[p,np.ones(len(p))]; cx=np.linalg.lstsq(A,m[:,0],rcond=None)[0]; cy=np.linalg.lstsq(A,m[:,1],rcond=None)[0]
    e=r.epoly; print(r.rat, r.part, np.round(cx,3), np.round(cy,3), e[:20].min(0), e[:20].max(0))
    # door push positions
    ev=np.array([x[0][0] if len(x[0]) else '' for x in r.event_flag_values]); et=r.event_flag_times.ravel()
    t=r.positions[:,2]
    for k in '1357':
        ts=et[ev==k]
        if len(ts): idx=np.searchsorted(t,ts).clip(0,len(t)-1); print(k, np.round(np.median(m[idx],0),1), end='; ')
    print()
E
```

```
['r35'] ['S8a'] [  0.5     0.    -22.367] [ 0.     0.5   91.761] [  52.734474 -175.52219 ] [208.73447 -19.52219]
1 [52.5 62.9]; 3 [65.2 29.5]; 5 [34.6 22.8]; 7 [21.7 55.2]; 
['r35'] ['S11a'] [  0.5     0.    -21.825] [-0.     0.5   91.469] [  51.649616 -174.93712 ] [207.64961 -18.93711]
1 [58.  64.1]; 3 [63.3 33.3]; 5 [35.  20.8]; 7 [22.5 43.7]; 
['r35'] ['S19a'] [  0.5     0.    -21.435] [ 0.     0.5   90.845] [  50.87064 -173.68979] [206.87064  -17.689796]
1 [66.7 65.1]; 3 [64.2 27.3]; 5 [25.  27.9]; 7 [28.2 64.2]; 
['r39'] ['S12a'] [  0.5    -0.    -20.176] [ 0.     0.5   89.977] [  48.35194 -171.95389] [204.35194  -15.953891]
1 [48.8 62.6]; 3 [62.8 33.6]; 5 [33.7 21.4]; 7 [22.1 49.4];
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'E'
import pickle,numpy as np
b=pickle.load(open('bdata.pkl','rb'))
for i in [0,40]:
    r=b.iloc[i]; m=r.positions_map; ci=r.comp_index.ravel()
    print([ (k,np.round(m[ci==k].mean(0),1)) for k in range(5)])
    ev=np.array([x[0][0] if len(x[0]) else '' for x in r.event_flag_values]); et=r.event_flag_times.ravel(); t=r.positions[:,2]
    for k in '12345678':
        ts=et[ev==k]; idx=np.searchsorted(t,ts).clip(0,len(t)-1)
        print(k, len(ts), np.round(np.median(m[idx],0),1), np.bincount(ci[idx],minlength=5))
E
```

```
<stdin>:5: RuntimeWarning: Mean of empty slice
/tmp/claude-1001/dv/lib/python3.13/site-packages/numpy/_core/_methods.py:134: RuntimeWarning: invalid value encountered in divide
  ret = um.true_divide(
/tmp/claude-1001/dv/lib/python3.13/site-packages/numpy/_core/fromnumeric.py:3862: RuntimeWarning: Mean of empty slice
  return _methods._mean(a, axis=axis, dtype=dtype,
[(0, array([nan, nan], dtype=float32)), (1, array([25. , 62.8], dtype=float32)), (2, array([63.2, 61.1], dtype=float32)), (3, array([59.6, 24.6], dtype=float32)), (4, array([22.9, 23.9], dtype=float32))]
1 11 [52.5 62.9] [0 2 9 0 0]
2 1 [31.  63.1] [0 1 0 0 0]
3 11 [65.2 29.5] [ 0  0  0 11  0]
4 4 [59.1 55.9] [0 0 3 1 0]
5 16 [34.6 22.8] [ 0  0  0  4 12]
6 1 [57.1 24.1] [0 0 0 1 0]
7 11 [21.7 55.2] [ 0 10  0  0  1]
8 0 [nan nan] [0 0 0 0 0]
[(0, array([nan, nan], dtype=float32)), (1, array([22.7, 62. ], dtype=float32)), (2, array([64.5, 63.9], dtype=float32)), (3, array([64.1, 24.3], dtype=float32)), (4, array([22.2, 23.6], dtype=float32))]
1 5 [66.7 65.1] [0 0 4 1 0]
2 4 [24.8 68.3] [0 4 0 0 0]
3 7 [64.2 27.3] [0 0 0 7 0]
4 4 [67.8 66.7] [0 0 4 0 0]
5 9 [25.  27.9] [0 0 0 0 9]
[... 4 more lines not kept]
```

**Agent**

Geometry checks out (boxes A top-left, clockwise; door push flags trail the crossing slightly). Writing the helper module now.

**Agent calls Write**

```json
{
 "file_path": "entries/duvelle-2021/fourroom.py",
 "content": "\"\"\"Loading and shared measures for the Four-Room dataset (EBRAINS 10.25493/7NJQ-ANH, v1).\n\nThe dataset holds two MATLAB 7.3 tables: ``Four_Room_bdata_big.mat`` (one row per\nsequence and session, behaviour) and ``Four_Room_sdata_big.mat`` (one row per unit\nand session, spikes, rate maps, fields, correlation matrices). Both are read whole\ninto memory through the EBRAINS data proxy and parsed with ``mat-io`` (``matio``),\nwhich decodes MATLAB table objects. Nothing is written to disk.\n\nWhere parameters come from:\n\n- Session codes: ``partn`` 1 to 5 are O1, O2, C1, C2, O3; ``phase`` 6 is Closed-Door\n  and 7 One-Way (Data/readme_data.txt in the dataset).\n- Map geometry: the aligned maps are 85 x 85 bins of 2 cm (Firing rate maps and\n  spatial information, STAR Methods). The bin coordinates of doors, box centres and\n  dummy doors are derived in the notebook from the dataset's ``positions_map`` and\n  ``epoly`` columns (outer frame 156 cm, boxes 60 cm); dummy doors at the middle of\n  each box's two outer walls is an assumption (the paper gives no coordinates).\n- 25 cm radius regions around doors (Firing rate maps and spatial information;\n  Place field overrepresentation), i.e. 12.5 bins.\n- Pearson correlations kept only when one map peaks above 1 Hz (Rate map\n  correlations).\n- Fuhs metric on mean-subtracted maps (Firing rate remapping).\n- Statistics: repeated-measures ANOVA with the sequence as subject (statsmodels\n  AnovaRM) stands for MATLAB anovan with a random term; Tukey HSD over the\n  group x session cells stands for the Tukey-Kramer post hoc on estimated marginal\n  means (Quantification and statistical analysis). Both are approximations, stated\n  as deviations in the record.\n\"\"\"\nimport io\nimport time\n\nimport numpy as np\nimport pandas as pd\nimport requests\nimport fsspec\nfrom scipy import stats\n\nKG_ID = \"6ba32f59-e7a0-4cc3-a465-86e1fdf2ffc9\"\nPROXY = f\"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}\"\nSESS = [\"O1\", \"O2\", \"C1\", \"C2\", \"O3\"]\nSEQ = {6: \"Closed-Door\", 7: \"One-Way\"}\nBIN_CM = 2.0\nR25 = 25.0 / BIN_CM\n\n\ndef resolve(path, tries=8):\n    \"\"\"Ask the data proxy for the object URL of a file (it answers with a redirect).\n\n    The proxy sometimes answers 500 (\"Error accessing KG\"); it is asked again.\"\"\"\n    for k in range(tries):\n        r = requests.get(f\"{PROXY}/{path}\", allow_redirects=False, timeout=60)\n        if r.status_code in (301, 302, 303, 307, 308):\n            return r.headers[\"Location\"]\n        time.sleep(15 * (k + 1))\n    raise RuntimeError(f\"data proxy did not resolve {path}: {r.status_code} {r.text[:200]}\")\n\n\ndef read_bytes(path):\n    \"\"\"Read a whole file from the archive into memory.\"\"\"\n    with fsspec.open(resolve(path), \"rb\") as fh:\n        return io.BytesIO(fh.read())\n\n\ndef load_table(path, name, drop=()):\n    \"\"\"Load one MATLAB table from a v7.3 file in the dataset as a DataFrame.\"\"\"\n    from matio.v7 import loadmat7\n\n    buf = read_bytes(path)\n    t = loadmat7(buf, \"<\", None, False, False)[name]\n    del buf\n    t = t.drop(columns=[c for c in t.columns if any(c.startswith(d) for d in drop)])\n    for c in (\"rat\", \"uci\", \"part\", \"part2\", \"cell_type_name\"):\n        if c in t.columns:\n            t[c] = [str(np.asarray(v).ravel()[0]) for v in t[c]]\n    t[\"seq\"] = t[\"phase\"].map(SEQ)\n    t[\"sess\"] = t[\"partn\"].astype(int).map(lambda p: SESS[p - 1])\n    return t\n\n\ndef flags(row):\n    \"\"\"Event flags of one bdata row as (values, times).\"\"\"\n    v = np.array([str(np.asarray(x[0]).ravel()[0]) if np.asarray(x[0]).size else \"\" for x in row.event_flag_values])\n    return v, np.asarray(row.event_flag_times, float).ravel()\n\n\ndef cell(x):\n    \"\"\"Unwrap a MATLAB cell entry (array or empty object) into a python scalar or None.\"\"\"\n    a = np.asarray(x) if not hasattr(x, \"classname\") else np.array([])\n    if a.dtype == object or a.size == 0:\n        return None\n    v = a.ravel()[0]\n    return v.item() if hasattr(v, \"item\") else v\n\n\ndef corr_maps(m1, m2, min_peak=1.0):\n    \"\"\"Pearson r over bins finite in both maps; NaN unless one map peaks above min_peak Hz.\"\"\"\n    if m1 is None or m2 is None:\n        return np.nan\n    a, b = np.asarray(m1, float).ravel(), np.asarray(m2, float).ravel()\n    ok = np.isfinite(a) & np.isfinite(b)\n    if ok.sum() < 3 or max(np.nanmax(a) if np.isfinite(a).any() else 0, np.nanmax(b) if np.isfinite(b).any() else 0) <= min_peak:\n        return np.nan\n    a, b = a[ok], b[ok]\n    if a.std() == 0 or b.std() == 0:\n        return np.nan\n    return float(np.corrcoef(a, b)[0, 1])\n\n\ndef fuhs(m1, m2):\n    \"\"\"Fuhs et al. difference metric on mean-subtracted maps (0 identical, 1 different).\"\"\"\n    a, b = np.asarray(m1, float).ravel(), np.asarray(m2, float).ravel()\n    ok = np.isfinite(a) & np.isfinite(b)\n    a, b = a[ok] - a[ok].mean(), b[ok] - b[ok].mean()\n    d = np.abs(a).sum() + np.abs(b).sum()\n    return float(np.abs(a - b).sum() / d) if d > 0 else np.nan\n\n\ndef rm_anova(df, dv, subject, within):\n    \"\"\"Repeated-measures ANOVA (statsmodels AnovaRM) on complete subjects; returns the table.\"\"\"\n    from statsmodels.stats.anova import AnovaRM\n\n    d = df.dropna(subset=[dv])\n    n_cells = np.prod([d[w].nunique() for w in within])\n    keep = d.groupby(subject)[dv].count()\n    d = d[d[subject].isin(keep[keep == n_cells].index)]\n    return AnovaRM(d, dv, subject, within=within, aggregate_func=\"mean\").fit().anova_table\n\n\ndef tukey_pairs(df, dv, factor, by):\n    \"\"\"Tukey HSD over all factor x by cells; returns the adjusted p of the factor contrast within each level of by.\"\"\"\n    from statsmodels.stats.multicomp import pairwise_tukeyhsd\n\n    d = df.dropna(subset=[dv])\n    lab = d[factor].astype(str) + \"|\" + d[by].astype(str)\n    res = pairwise_tukeyhsd(d[dv].values, lab.values)\n    tab = pd.DataFrame(res._results_table.data[1:], columns=res._results_table.data[0])\n    out = {}\n    for lev in d[by].unique():\n        sel = tab[tab.group1.str.endswith(\"|\" + str(lev)) & tab.group2.str.endswith(\"|\" + str(lev))]\n        if len(sel):\n            out[lev] = (float(sel[\"meandiff\"].iloc[0]), float(sel[\"p-adj\"].iloc[0]), sel.group1.iloc[0], sel.group2.iloc[0])\n    return out\n\n\ndef holm(p):\n    \"\"\"Holm-Bonferroni adjusted p-values.\"\"\"\n    from statsmodels.stats.multitest import multipletests\n\n    p = np.asarray(p, float)\n    out = np.full(p.shape, np.nan)\n    ok = np.isfinite(p)\n    if ok.any():\n        out[ok] = multipletests(p[ok], method=\"holm\")[1]\n    return out\n\n\ndef chi2_equal(counts):\n    \"\"\"Chi-square test of equal proportions over the given counts.\"\"\"\n    c = np.asarray(counts, float)\n    return stats.chisquare(c)\n\n\ndef dist_to(xy, pts):\n    \"\"\"Distance in bins from each point of xy (N x 2) to each point of pts (M x 2).\"\"\"\n    xy, pts = np.atleast_2d(xy), np.atleast_2d(pts)\n    return np.sqrt(((xy[:, None, :] - pts[None, :, :]) ** 2).sum(-1))\n\n\ndef detect_fields(rmap, connectivity=8, thresh=0.2, min_bins=9, min_peak=1.0):\n    \"\"\"Place fields per the STAR Methods (Place fields): regions of the map above 20% of its\n    maximum, larger than 9 contiguous bins, with a peak above 1 Hz. Connectivity is the\n    reading under test (8 is the MATLAB regionprops default, 4 the alternative).\n    Returns a list of (area, mean rate, weighted centroid x, y).\"\"\"\n    from scipy import ndimage\n\n    m = np.asarray(rmap, float)\n    if not np.isfinite(m).any() or np.nanmax(m) <= 0:\n        return []\n    mask = np.nan_to_num(m) > thresh * np.nanmax(m)\n    st = np.ones((3, 3)) if connectivity == 8 else ndimage.generate_binary_structure(2, 1)\n    lab, n = ndimage.label(mask, structure=st)\n    out = []\n    yy, xx = np.indices(m.shape)\n    for k in range(1, n + 1):\n        sel = lab == k\n        v = np.nan_to_num(m[sel])\n        if sel.sum() > min_bins and v.max() > min_peak:\n            w = v / v.sum()\n            out.append((int(sel.sum()), float(v.mean()), float((xx[sel] * w).sum()) + 1, float((yy[sel] * w).sum()) + 1))\n    return out\n"
}
```

```
File created successfully at: entries/duvelle-2021/fourroom.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/c00_load.py <<'E'
import zlib, resource, time
import numpy as np, pandas as pd
from scipy import stats
import fourroom as fr
pd.set_option("display.width", 200); pd.set_option("display.max_columns", 40)
t0 = time.time()
b = fr.load_table("Data/Four_Room_bdata_big.mat", "bdata_big")
s = fr.load_table("Data/Four_Room_sdata_big.mat", "sdata_big",
                  drop=("waveform_mean", "waveform_stdv", "doorway_fuhs", "doorway_frate", "compartment_fuhs",
                        "compartment_frate", "session_frate", "ratemap", "aligned_rotated", "aligned_goal_dwell",
                        "compartment_corr_proximity", "doorway_corr_proximity", "spike_index"))
print(f"loaded in {time.time()-t0:.0f} s, peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.1f} GB")
E
cat > $TMPDIR/nb/dev_load.py <<'E'
import zlib, resource, time, pickle, sys
sys.path.insert(0, "entries/duvelle-2021")
import numpy as np, pandas as pd
from scipy import stats
import fourroom as fr
pd.set_option("display.width", 200); pd.set_option("display.max_columns", 40)
b = pickle.load(open("/tmp/claude-1001/bdata.pkl","rb")); s = pickle.load(open("/tmp/claude-1001/sdata.pkl","rb"))
for t in (b, s):
    for c in ("rat", "uci", "part", "part2", "cell_type_name"):
        if c in t.columns: t[c] = [str(np.asarray(v).ravel()[0]) for v in t[c]]
    t["seq"] = t["phase"].map(fr.SEQ); t["sess"] = t["partn"].astype(int).map(lambda p: fr.SESS[p-1])
E
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/c01_sanity.py <<'E'
#TAG sanity
b["seqid"] = b.rat + "." + b.date.astype(int).astype(str)
s["seqid"] = s.rat + "." + s.date.astype(int).astype(str)
print("bdata rows", len(b), "| sequences", b.seqid.nunique(), "| sessions per sequence", b.groupby("seqid").size().unique())
print("sequences per rat and type (Table S1 of the paper):")
print(pd.crosstab(b[b.partn == 1].rat, b[b.partn == 1].seq, margins=True))
print("sdata rows", len(s), "| units", s.uci.nunique(), "| rows per unit", s.groupby("uci").size().unique())
u = s[s.partn == 1]
print(pd.crosstab(u.seq, u.cell_type_name, margins=True))
print("units per rat and type:"); print(pd.crosstab(u.rat, u.seq))
print("cell type constant across sessions of a unit:", (s.groupby("uci").cell_type_itgr.nunique() == 1).all())
# clocks: position time stamps, session durations, spike times inside the session
dur = b.duration.values
pt = np.array([[r.positions[0, 2], r.positions[-1, 2]] for r in b.itertuples()])
print("duration (s) range", dur.min(), dur.max(), "| position span minus duration, max abs", np.abs(pt[:, 1] - pt[:, 0] - dur).max())
dt = np.concatenate([np.diff(r.positions[:, 2]) for r in b.itertuples()])
print("position sample interval (s): median", np.median(dt), "range", dt.min(), dt.max())
bidx = b.set_index(["seqid", "partn"])
out = 0; tot = 0
for r in s.itertuples():
    st = np.asarray(r.spike_times, float).ravel()
    if st.size == 0: continue
    p = bidx.loc[(r.seqid, r.partn)].positions[:, 2]
    tot += st.size; out += ((st < p[0] - 0.02) | (st > p[-1] + 0.02)).sum()
print(f"spikes outside their session's position time span: {out} of {tot}")
sp = np.concatenate([r.speed.ravel() for r in b.itertuples()])
print("speed (cm/s) median", np.median(sp), "99th pct", np.percentile(sp, 99), "max", sp.max())
pm = np.concatenate([r.positions_map for r in b.itertuples()])
print("positions_map (bins) range", pm.min(0), pm.max(0), "| map shape", s.aligned_forage_ratemap.iloc[0].shape)
# map frame: x_bin = x/2 + cx, y_bin = y/2 + cy per sequence; outer frame from epoly
fit = []
for r in b[b.partn == 1].itertuples():
    p, m, e = r.positions[:, :2], r.positions_map, r.epoly
    cx = np.median(m[:, 0] - p[:, 0] / 2); cy = np.median(m[:, 1] - p[:, 1] / 2)
    fit.append([np.abs(m[:, 0] - p[:, 0] / 2 - cx).max(), e[:20, 0].min() / 2 + cx, e[:20, 0].max() / 2 + cx, e[:20, 1].min() / 2 + cy, e[:20, 1].max() / 2 + cy, (e[:20,0].max()-e[:20,0].min())])
fit = np.array(fit)
print("map frame per sequence: max residual of the 2 cm scaling (bins)", fit[:, 0].max().round(4),
      "| outer frame in bins x", fit[:, 1].min().round(2), fit[:, 2].max().round(2), "y", fit[:, 3].min().round(2), fit[:, 4].max().round(2), "| outer width cm", np.unique(fit[:, 5].round(1)))
E
cat > $TMPDIR/nb/run.sh <<'E'
. /tmp/claude-1001/dv/bin/activate; cd /tmp/claude-1001/nb; cat dev_load.py "$@" | sed 's/^#TAG.*//' > _run.py; python _run.py
E
bash $TMPDIR/nb/run.sh c01_sanity.py 2>&1 | grep -v Warn
```

```
bdata rows 150 | sequences 30 | sessions per sequence [5]
sequences per rat and type (Table S1 of the paper):
seq  Closed-Door  One-Way  All
rat                           
r35            6        3    9
r37            3        2    5
r38            4        2    6
r39            3        2    5
r44            3        2    5
All           19       11   30
sdata rows 2785 | units 557 | rows per unit [5]
cell_type_name  interneuron  place_cell  pyramidal_cell  All
seq                                                         
Closed-Door              15         261              49  325
One-Way                  13         161              58  232
All                      28         422             107  557
units per rat and type:
seq  Closed-Door  One-Way
rat                      
r35           98       57
[... 11 more lines not kept]
```

**Agent**

Sanity checks pass (all counts match the paper exactly: 19/11 sequences, 325/232 units, 261/161 place cells). Now the behaviour claims.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/c10_beh.py <<'E'
#TAG md
# Door pushes per door side, from the deposited counts (door_pushes_1..8: AB BC CD DA BA CB DC AD),
# checked against the event flags (1..8 = AB BA BC CB CD DC DA AD) and the deposited CTRL_*_push_prop.
SIDES = ["AB", "BC", "CD", "DA", "BA", "CB", "DC", "AD"]
FLAG_SIDE = {"1": "AB", "2": "BA", "3": "BC", "4": "CB", "5": "CD", "6": "DC", "7": "DA", "8": "AD"}
rows = []
for r in b.itertuples():
    c1 = b[(b.seqid == r.seqid) & (b.partn == 3)].iloc[0]
    locked = np.array([c1[f"door_states_{i}"] for i in range(1, 9)]) > 0      # sides locked in C1 (= C2)
    cnt = np.array([getattr(r, f"door_pushes_{i}") for i in range(1, 9)], float)
    v, t = fr.flags(r)
    cnt_flags = np.array([(v == k).sum() for k in "1357" "2468"], float)[[0, 1, 2, 3, 4, 5, 6, 7]]
    cnt_flags = np.array([(v == {s_: k for k, s_ in FLAG_SIDE.items()}[sd]).sum() for sd in SIDES], float)
    rate = cnt / r.duration * 60
    rows.append(dict(seqid=r.seqid, rat=r.rat, seq=r.seq, sess=r.sess, partn=r.partn,
                     closed=rate[locked].mean(), open=rate[~locked].mean(),
                     ctrl_closed=r.CTRL_closed_push_prop * 60, ctrl_open=r.CTRL_open_push_prop * 60,
                     flags_match=bool((cnt == cnt_flags).all()), n_locked=int(locked.sum())))
push = pd.DataFrame(rows)
print("push counts equal to event-flag counts in", push.flags_match.sum(), "of", len(push), "rows")
print("max |closed - CTRL_closed_push_prop*60|", np.abs(push.closed - push.ctrl_closed).max().round(4),
      "| max |open - CTRL_open_push_prop*60|", np.abs(push.open - push.ctrl_open).max().round(4))
print("locked sides per sequence:", push[push.partn == 1].groupby("seq").n_locked.value_counts().to_dict())
pl = push.melt(id_vars=["seqid", "rat", "seq", "sess", "partn"], value_vars=["closed", "open"], var_name="group", value_name="rate")
E
cat > $TMPDIR/nb/c11_fig1d.py <<'E'
#TAG claim:fig1d-closed-door-pushes
def push_test(seq):
    d = pl[pl.seq == seq]
    print(f"{seq}: mean pushes per door side per minute")
    print(d.pivot_table(index="group", columns="sess", values="rate")[fr.SESS].round(3))
    a = fr.rm_anova(d, "rate", "seqid", ["group", "sess"])
    print(a.round(4))
    tk = fr.tukey_pairs(d, "rate", "group", "sess")
    res = {}
    for ss in fr.SESS:
        md, p, g1, g2 = tk[ss]
        x = d[(d.sess == ss)].pivot_table(index="seqid", columns="group", values="rate")
        tp = stats.ttest_rel(x.closed, x.open).pvalue
        res[ss] = (p, x.closed.mean() - x.open.mean())
        print(f"  {ss}: closed - open = {x.closed.mean() - x.open.mean():+.3f}/min, Tukey p = {p:.4g}, paired t p = {tp:.4g}")
    # per rat
    print("  closed - open per rat, C1:", d[d.sess == "C1"].pivot_table(index="rat", columns="group", values="rate").eval("closed - open").round(3).to_dict())
    return a, res
a1d, r1d = push_test("Closed-Door")
ok = (a1d.loc["group:sess", "Pr > F"] < 0.05 and all(r1d[s_][0] < 0.05 and r1d[s_][1] < 0 for s_ in ["C1", "C2", "O3"])
      and all(r1d[s_][0] >= 0.05 for s_ in ["O1", "O2"]))
print("criterion (interaction p<0.05, lower in C1 C2 O3, none in O1 O2):", ok)
E
cat > $TMPDIR/nb/c12_fig1e.py <<'E'
#TAG claim:fig1e-one-way-pushes
a1e, r1e = push_test("One-Way")
ok = (a1e.loc["group:sess", "Pr > F"] < 0.05 and all(r1e[s_][0] < 0.05 and r1e[s_][1] < 0 for s_ in ["C1", "C2", "O3"])
      and all(r1e[s_][0] >= 0.05 for s_ in ["O1", "O2"]))
print("criterion:", ok, "| C1 and C2 only:", all(r1e[s_][0] < 0.05 and r1e[s_][1] < 0 for s_ in ["C1", "C2"]))
E
cat > $TMPDIR/nb/c13_fig1de.py <<'E'
#TAG claim:fig1de-one-way-learned-better
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
d = push.copy()
print(d.pivot_table(index="seq", columns="sess", values="closed")[fr.SESS].round(3))
m = smf.ols("closed ~ C(seq) * C(sess)", d).fit()
print(anova_lm(m, typ=2).round(4))
tk = fr.tukey_pairs(d, "closed", "seq", "sess")
for ss in fr.SESS:
    print(f"  {ss}: {tk[ss][3]} - {tk[ss][2]} = {tk[ss][0]:+.3f}, Tukey p = {tk[ss][1]:.4g}, Welch p = {stats.ttest_ind(d[(d.sess==ss)&(d.seq=='Closed-Door')].closed, d[(d.sess==ss)&(d.seq=='One-Way')].closed, equal_var=False).pvalue:.4g}")
E
bash $TMPDIR/nb/run.sh c01_sanity.py c10_beh.py c11_fig1d.py c12_fig1e.py c13_fig1de.py 2>&1 | grep -v Warn | sed -n '/push counts/,$p'
```

```
push counts equal to event-flag counts in 150 of 150 rows
max |closed - CTRL_closed_push_prop*60| 55.9132 | max |open - CTRL_open_push_prop*60| 61.4623
locked sides per sequence: {('Closed-Door', 2): 19, ('One-Way', 4): 11}
Closed-Door: mean pushes per door side per minute
sess       O1     O2     C1     C2     O3
group                                    
closed  0.345  0.369  0.229  0.129  0.206
open    0.330  0.323  0.385  0.371  0.287
            F Value  Num DF  Den DF  Pr > F
group       40.6263     1.0    18.0     0.0
sess         7.6232     4.0    72.0     0.0
group:sess  27.8982     4.0    72.0     0.0
  O1: closed - open = +0.015/min, Tukey p = 1, paired t p = 0.4932
  O2: closed - open = +0.046/min, Tukey p = 0.9673, paired t p = 0.1257
  C1: closed - open = -0.156/min, Tukey p = 0.002, paired t p = 8.618e-07
  C2: closed - open = -0.242/min, Tukey p = 0, paired t p = 7.624e-09
  O3: closed - open = -0.081/min, Tukey p = 0.4954, paired t p = 0.004569
  closed - open per rat, C1: {'r35': -0.123, 'r37': -0.131, 'r38': -0.096, 'r39': -0.177, 'r44': -0.305}
criterion (interaction p<0.05, lower in C1 C2 O3, none in O1 O2): False
One-Way: mean pushes per door side per minute
[... 29 more lines not kept]
```

**Agent**

Interaction F values match the paper exactly (F(4,72)=27.9, F(4,40)=21.4). Adding a model-based Tukey-Kramer (using the subject-adjusted error, closer to anovan's post hoc) as the main post hoc.

**Agent calls Bash**

```bash
cd entries/duvelle-2021 && python - <<'E'
p='fourroom.py'; s=open(p).read()
s=s.replace('''def holm(p):''','''def tukey_model(df, dv, subject, factor, by):
    """Tukey-Kramer contrasts of factor within each level of by, on the cell means of an
    OLS model dv ~ subject + factor * by (subject as a blocking term, as anovan's random
    term removes between-subject variance). The p-value is from the studentized range over
    all factor x by cells with the model's residual degrees of freedom.
    Returns {level: (difference second - first level, p)}."""
    import statsmodels.formula.api as smf

    d = df.dropna(subset=[dv]).copy()
    f = f"{dv} ~ C({factor}) * C({by})" + (f" + C({subject})" if subject else "")
    m = smf.ols(f, d).fit()
    mse, dfr = m.mse_resid, m.df_resid
    k = d[factor].nunique() * d[by].nunique()
    levs = sorted(d[factor].unique())
    out = {}
    for lev in d[by].unique():
        g = [d[(d[by] == lev) & (d[factor] == fl)][dv] for fl in levs]
        diff = g[1].mean() - g[0].mean()
        se = np.sqrt(mse / 2 * (1 / len(g[0]) + 1 / len(g[1])))
        q = abs(diff) / se
        out[lev] = (float(diff), float(stats.studentized_range.sf(q, k, dfr)))
    return out


def holm(p):''')
open(p,'w').write(s)
E
cd $TMPDIR/nb; python - <<'E'
import re
s=open('c11_fig1d.py').read()
s=s.replace('''    tk = fr.tukey_pairs(d, "rate", "group", "sess")
    res = {}
    for ss in fr.SESS:
        md, p, g1, g2 = tk[ss]''','''    tk = fr.tukey_pairs(d, "rate", "group", "sess")
    tm = fr.tukey_model(d, "rate", "seqid", "group", "sess")
    res = {}
    for ss in fr.SESS:
        md, p0, g1, g2 = tk[ss]
        p = tm[ss][1]''')
s=s.replace('Tukey p = {p:.4g}, paired','Tukey-Kramer (sequence-blocked model) p = {p:.4g}, Tukey HSD on cells p = {p0:.4g}, paired')
open('c11_fig1d.py','w').write(s)
s=open('c10_beh.py').read()
s=s.replace('ctrl_closed=r.CTRL_closed_push_prop * 60, ctrl_open=r.CTRL_open_push_prop * 60','ctrl_closed=r.CTRL_closed_push_prop, ctrl_open=r.CTRL_open_push_prop')
s=s.replace('''print("max |closed - CTRL_closed_push_prop*60|''','''print("max |closed - CTRL_closed_push_prop|''').replace('"| max |open - CTRL_open_push_prop*60|"','"| max |open - CTRL_open_push_prop|"')
s=s.replace('''    cnt_flags = np.array([(v == k).sum() for k in "1357" "2468"], float)[[0, 1, 2, 3, 4, 5, 6, 7]]\n''','')
open('c10_beh.py','w').write(s)
s=open('c13_fig1de.py').read()
s=s.replace('tk = fr.tukey_pairs(d, "closed", "seq", "sess")','tk = fr.tukey_pairs(d, "closed", "seq", "sess")\ntm = fr.tukey_model(d, "closed", None, "seq", "sess")')
s=s.replace('Tukey p = {tk[ss][1]:.4g}','Tukey HSD p = {tk[ss][1]:.4g}, Tukey-Kramer (model) p = {tm[ss][1]:.4g}')
open('c13_fig1de.py','w').write(s)
E
bash $TMPDIR/nb/run.sh c01_sanity.py c10_beh.py c11_fig1d.py c12_fig1e.py c13_fig1de.py 2>&1 | grep -v Warn | sed -n '/push counts/,$p' | grep -v "^ *[A-Z].*Value\|^group\|^sess "
```

```
push counts equal to event-flag counts in 150 of 150 rows
max |closed - CTRL_closed_push_prop| 0.0 | max |open - CTRL_open_push_prop| 0.0
locked sides per sequence: {('Closed-Door', 2): 19, ('One-Way', 4): 11}
Closed-Door: mean pushes per door side per minute
closed  0.345  0.369  0.229  0.129  0.206
open    0.330  0.323  0.385  0.371  0.287
  O1: closed - open = +0.015/min, Tukey-Kramer (sequence-blocked model) p = 1, Tukey HSD on cells p = 1, paired t p = 0.4932
  O2: closed - open = +0.046/min, Tukey-Kramer (sequence-blocked model) p = 0.8561, Tukey HSD on cells p = 0.9673, paired t p = 0.1257
  C1: closed - open = -0.156/min, Tukey-Kramer (sequence-blocked model) p = 1.217e-05, Tukey HSD on cells p = 0.002, paired t p = 8.618e-07
  C2: closed - open = -0.242/min, Tukey-Kramer (sequence-blocked model) p = 1.455e-12, Tukey HSD on cells p = 0, paired t p = 7.624e-09
  O3: closed - open = -0.081/min, Tukey-Kramer (sequence-blocked model) p = 0.1557, Tukey HSD on cells p = 0.4954, paired t p = 0.004569
  closed - open per rat, C1: {'r35': -0.123, 'r37': -0.131, 'r38': -0.096, 'r39': -0.177, 'r44': -0.305}
criterion (interaction p<0.05, lower in C1 C2 O3, none in O1 O2): False
One-Way: mean pushes per door side per minute
closed  0.460  0.403  0.119  0.087  0.153
open    0.273  0.288  0.579  0.539  0.429
  O1: closed - open = +0.188/min, Tukey-Kramer (sequence-blocked model) p = 0.2167, Tukey HSD on cells p = 0.2711, paired t p = 0.1166
  O2: closed - open = +0.115/min, Tukey-Kramer (sequence-blocked model) p = 0.8348, Tukey HSD on cells p = 0.8687, paired t p = 0.3669
  C1: closed - open = -0.461/min, Tukey-Kramer (sequence-blocked model) p = 2.155e-07, Tukey HSD on cells p = 0, paired t p = 8.267e-05
  C2: closed - open = -0.452/min, Tukey-Kramer (sequence-blocked model) p = 3.745e-07, Tukey HSD on cells p = 0, paired t p = 1.795e-06
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/c14_fig1fg.py <<'E'
#TAG claim:fig1fg-first-quarter
# Deposited per-quarter push rates: control_over_time4 (closed/control sides) and correct_over_time4 (open sides).
q = []
for r in b.itertuples():
    for k in range(4):
        q.append(dict(seqid=r.seqid, seq=r.seq, sess=r.sess, quarter=f"Q{k+1}", group="closed", rate=float(np.ravel(r.control_over_time4)[k])))
        q.append(dict(seqid=r.seqid, seq=r.seq, sess=r.sess, quarter=f"Q{k+1}", group="open", rate=float(np.ravel(r.correct_over_time4)[k])))
q = pd.DataFrame(q)
# check: the mean of the four quarters against the whole-session rates of the claim above
chk = q.groupby(["seqid", "sess", "group"]).rate.mean().unstack()
chk = chk.join(push.set_index(["seqid", "sess"])[["closed", "open"]], rsuffix="_session")
print("quarter mean / session rate, closed: median", (chk.closed / chk.closed_session).median().round(3), "| open:", (chk.open / chk.open_session).median().round(3))
fg = {}
for seq in SEQ_ORDER if False else ["Closed-Door", "One-Way"]:
    for ss in fr.SESS:
        d = q[(q.seq == seq) & (q.sess == ss)]
        a = fr.rm_anova(d, "rate", "seqid", ["group", "quarter"])
        tm = fr.tukey_model(d, "rate", "seqid", "group", "quarter")
        fg[(seq, ss)] = (a.loc["group", "F Value"], a.loc["group", "Pr > F"], tm["Q1"])
        print(f"{seq:11s} {ss}: group F({a.loc['group','Num DF']:.0f},{a.loc['group','Den DF']:.0f}) = {a.loc['group','F Value']:.1f}, p = {a.loc['group','Pr > F']:.3g}; "
              f"Q1 closed - open = {tm['Q1'][0]:+.3f}, Tukey-Kramer p = {tm['Q1'][1]:.3g}")
cs = [(sq, ss) for sq in ["Closed-Door", "One-Way"] for ss in ["C1", "C2"]]
hold = [fg[c][2][1] < 0.05 and fg[c][2][0] < 0 for c in cs]
opens = [fg[(sq, ss)][1] >= 0.05 for sq in ["Closed-Door", "One-Way"] for ss in ["O1", "O2"]]
print("C sessions with closed lower in Q1 (significant):", sum(hold), "of 4 | O1/O2 group effect not significant:", sum(opens), "of 4")
E
sed -i 's/for seq in SEQ_ORDER if False else \["Closed-Door", "One-Way"\]:/for seq in ["Closed-Door", "One-Way"]:/' $TMPDIR/nb/c14_fig1fg.py
cat > $TMPDIR/nb/c15_fig1i.py <<'E'
#TAG claim:fig1i-time-per-box
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
tb = []
for r in b.itertuples():
    tot = sum(getattr(r, f"comp_time_{k}") for k in range(1, 5))
    for k, bx in enumerate("ABCD", 1):
        tb.append(dict(seqid=r.seqid, seq=r.seq, sess=r.sess, box=bx, prop=getattr(r, f"comp_time_{k}") / tot, dur=r.duration))
tb = pd.DataFrame(tb)
print(f"session duration: mean {b.duration.mean()/60:.2f} min, sd {b.duration.std()/60:.2f}, range {b.duration.min()/60:.1f} to {b.duration.max()/60:.1f} min")
print("mean duration per session (min):", (b.groupby("sess").duration.mean()[fr.SESS] / 60).round(2).to_dict())
print("proportion of time per box and session:"); print(tb.pivot_table(index="box", columns="sess", values="prop")[fr.SESS].round(3))
m = smf.ols("prop ~ C(box) * C(sess)", tb).fit(); aa = anova_lm(m, typ=2)
print("(a) two-way ANOVA, box x session:"); print(aa.round(4))
pb = {}
for bx in "ABCD":
    d = tb[tb.box == bx]
    pb[bx] = stats.f_oneway(*[d[d.sess == ss].prop for ss in fr.SESS])
pdur = stats.f_oneway(*[b[b.sess == ss].duration for ss in fr.SESS])
print("(b) one-way ANOVA on session:", {k: (round(v.statistic, 2), round(v.pvalue, 3)) for k, v in pb.items()}, "| duration F = %.2f p = %.3f" % (pdur.statistic, pdur.pvalue))
ok_a = (aa["PR(>F)"].dropna() >= 0.05).all(); ok_b = all(v.pvalue >= 0.05 for v in pb.values()) and pdur.pvalue >= 0.05
print("all terms p >= 0.05: (a)", ok_a, "(b)", ok_b, "| mean duration within 23 +- 2.3 min:", abs(b.duration.mean() / 60 - 23) <= 2.3)
E
cat > $TMPDIR/nb/c16_fig1j.py <<'E'
#TAG claim:fig1j-speed-after-bell
# Bell flags are a, b, c, d (bell in box A..D); speed is distance over time per position sample.
def bells(r):
    v, t = fr.flags(r)
    return t[np.isin(np.char.lower(v.astype(str)), list("abcd"))]
sp = []
for r in b.itertuples():
    p = r.positions; d = np.r_[np.nan, np.hypot(np.diff(p[:, 0]), np.diff(p[:, 1])) / np.diff(p[:, 2])]
    for tb_ in bells(r):
        pre = d[(p[:, 2] >= tb_ - 1) & (p[:, 2] < tb_)]; post = d[(p[:, 2] > tb_) & (p[:, 2] <= tb_ + 1)]
        if len(pre) and len(post):
            sp.append(dict(seqid=r.seqid, seq=r.seq, sess=r.sess, before=np.nanmean(pre), after=np.nanmean(post)))
sp = pd.DataFrame(sp)
print("bells with speed:", len(sp), "| per session:", sp.groupby("sess").size()[fr.SESS].to_dict())
spm = sp.groupby(["seqid", "sess"])[["before", "after"]].mean().reset_index().melt(id_vars=["seqid", "sess"], var_name="period", value_name="speed")
print(spm.pivot_table(index="period", columns="sess", values="speed")[fr.SESS].round(2))
a = fr.rm_anova(spm, "speed", "seqid", ["period", "sess"]); print(a.round(4))
tm = fr.tukey_model(spm, "speed", "seqid", "period", "sess")
for ss in fr.SESS:
    print(f"  {ss}: before - after = {tm[ss][0]:+.2f} cm/s, Tukey-Kramer p = {tm[ss][1]:.3g}")
dep = pd.DataFrame([dict(sess=r.sess, before=r.bell_speeds_min1_to_plus1_1, after=r.bell_speeds_min1_to_plus1_2) for r in b.itertuples()])
print("deposited bell_speeds_min1_to_plus1, mean before/after:", dep[["before", "after"]].mean().round(2).to_dict())
print("criterion: period p < 0.05, after faster, every session significant:",
      a.loc["period", "Pr > F"] < 0.05 and all(tm[ss][1] < 0.05 and tm[ss][0] < 0 for ss in fr.SESS))
E
bash $TMPDIR/nb/run.sh c01_sanity.py c10_beh.py c14_fig1fg.py c15_fig1i.py c16_fig1j.py 2>&1 | grep -v Warn | sed -n '/quarter mean/,$p'
```

```
quarter mean / session rate, closed: median 1.0 | open: 1.0
Closed-Door O1: group F(1,18) = 0.5, p = 0.493; Q1 closed - open = +0.004, Tukey-Kramer p = 1
Closed-Door O2: group F(1,18) = 2.6, p = 0.126; Q1 closed - open = -0.049, Tukey-Kramer p = 0.983
Closed-Door C1: group F(1,18) = 53.5, p = 8.62e-07; Q1 closed - open = +0.117, Tukey-Kramer p = 0.144
Closed-Door C2: group F(1,18) = 102.1, p = 7.62e-09; Q1 closed - open = +0.299, Tukey-Kramer p = 1.48e-11
Closed-Door O3: group F(1,18) = 10.5, p = 0.00457; Q1 closed - open = +0.101, Tukey-Kramer p = 0.177
One-Way     O1: group F(1,10) = 3.0, p = 0.117; Q1 closed - open = -0.236, Tukey-Kramer p = 0.349
One-Way     O2: group F(1,10) = 0.9, p = 0.367; Q1 closed - open = -0.127, Tukey-Kramer p = 0.964
One-Way     C1: group F(1,10) = 40.4, p = 8.27e-05; Q1 closed - open = +0.634, Tukey-Kramer p = 5.98e-10
One-Way     C2: group F(1,10) = 97.4, p = 1.79e-06; Q1 closed - open = +0.522, Tukey-Kramer p = 4.91e-10
One-Way     O3: group F(1,10) = 13.5, p = 0.00426; Q1 closed - open = +0.367, Tukey-Kramer p = 0.00195
C sessions with closed lower in Q1 (significant): 0 of 4 | O1/O2 group effect not significant: 4 of 4
session duration: mean 22.78 min, sd 6.68, range 11.8 to 50.6 min
mean duration per session (min): {'O1': 23.24, 'O2': 21.13, 'C1': 24.09, 'C2': 22.91, 'O3': 22.52}
proportion of time per box and session:
sess     O1     O2     C1     C2     O3
box                                    
A     0.240  0.240  0.247  0.235  0.244
B     0.249  0.249  0.246  0.239  0.245
C     0.257  0.254  0.263  0.272  0.249
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -i 's/Q1 closed - open = {tm\[.Q1.\]\[0\]:+.3f}/Q1 open - closed = {tm["Q1"][0]:+.3f}/; s/hold = \[fg\[c\]\[2\]\[1\] < 0.05 and fg\[c\]\[2\]\[0\] < 0 for c in cs\]/hold = [fg[c][2][1] < 0.05 and fg[c][2][0] > 0 for c in cs]/' c14_fig1fg.py; grep -n "Q1 open\|hold =" c14_fig1fg.py
cat >> c15_fig1i.py <<'E'
# variant: time per box in seconds in place of the proportion
tb["secs"] = tb.prop * tb.dur
print("variant, seconds per box, two-way ANOVA:"); print(anova_lm(smf.ols("secs ~ C(box) * C(sess)", tb).fit(), typ=2).round(4))
E
cat > c17_fig1k.py <<'E'
#TAG claim:fig1k-door-push-after-bell
# Time from each bell to the next door push flag (1..8), against the next of N uniform random times in the
# session (N = number of door pushes), 1000 shuffles (the claim's standard choice), averaged per bell.
def bell_push(seed, nshuf=1000):
    rng = np.random.default_rng(seed)
    out = []
    for r in b.itertuples():
        v, t = fr.flags(r)
        pt = np.sort(t[np.isin(v, list("12345678"))]); bt = bells(r)
        t0, t1 = r.positions[0, 2], r.positions[-1, 2]
        if len(pt) == 0 or len(bt) == 0: continue
        rnd = np.sort(rng.uniform(t0, t1, (nshuf, len(pt))), axis=1)
        for x in bt:
            j = np.searchsorted(pt, x, side="right")
            if j >= len(pt): continue
            nx = np.array([row[np.searchsorted(row, x, side="right")] - x if np.searchsorted(row, x, side="right") < len(row) else np.nan for row in rnd])
            out.append(dict(seqid=r.seqid, sess=r.sess, actual=pt[j] - x, shuffle=np.nanmean(nx)))
    return pd.DataFrame(out)
seed1k = zlib.crc32(b"duvelle-2021/fig1k-door-push-after-bell")
bp = bell_push(seed1k)
print("bells with a later push:", len(bp))
bpm = bp.groupby(["seqid", "sess"])[["actual", "shuffle"]].mean().reset_index().melt(id_vars=["seqid", "sess"], var_name="kind", value_name="t")
print(bpm.pivot_table(index="kind", columns="sess", values="t")[fr.SESS].round(2))
a = fr.rm_anova(bpm, "t", "seqid", ["kind", "sess"]); print(a.round(4))
tm = fr.tukey_model(bpm, "t", "seqid", "kind", "sess")
for ss in fr.SESS: print(f"  {ss}: shuffle - actual = {tm[ss][0]:+.2f} s, Tukey-Kramer p = {tm[ss][1]:.3g}")
print("criterion:", a.loc["kind", "Pr > F"] < 0.05 and all(tm[ss][1] < 0.05 and tm[ss][0] > 0 for ss in fr.SESS))
for k in range(1, 5):
    x = bell_push(seed1k + 1000 * k, nshuf=200)
    xm = x.groupby(["seqid", "sess"])[["actual", "shuffle"]].mean().reset_index().melt(id_vars=["seqid", "sess"], var_name="kind", value_name="t")
    tmk = fr.tukey_model(xm, "t", "seqid", "kind", "sess")
    print(f"seed +{1000*k} (200 shuffles): mean shuffle {x.shuffle.mean():.2f} s, largest session p {max(v[1] for v in tmk.values()):.3g}")
E
cat > c18_fig1lm.py <<'E'
#TAG md
# Per-trial table correct_bell_index: col 3 start box, 4 goal box, 5 error text, 6 first foraging box,
# 7 first foraging correct, 15 shortest path (doors), 17 first push optimal.
tr = []
for r in b.itertuples():
    for row in r.correct_bell_index:
        tr.append(dict(seqid=r.seqid, seq=r.seq, sess=r.sess, start=fr.cell(row[2]), goal=fr.cell(row[3]), err=fr.cell(row[4]),
                       forage_ok=fr.cell(row[6]), dist=fr.cell(row[14]), push_ok=fr.cell(row[16])))
tr = pd.DataFrame(tr)
print("trials", len(tr), "| with error text", tr.err.notna().sum(), "| start == goal", (tr.start == tr.goal).sum(),
      "| distance counts", tr.dist.value_counts(dropna=False).to_dict())
print("error texts:", tr.err.dropna().value_counts().head(8).to_dict())
def chance_test(col, chance, conds):
    res = []
    for ss, dd in conds:
        d = tr[(tr.sess == ss) & (tr.dist == dd) & tr[col].notna()]
        pr = d.groupby("seqid")[col].mean()
        t = stats.ttest_1samp(pr, chance) if len(pr) > 1 else None
        res.append(dict(sess=ss, dist=dd, n_trials=len(d), n_seq=len(pr), mean=pr.mean(), t=t.statistic if t else np.nan, p=t.pvalue if t else np.nan))
    res = pd.DataFrame(res); res["p_holm"] = fr.holm(res.p)
    return res
E
cat > c19_fig1l.py <<'E'
#TAG claim:fig1l-optimal-first-door
conds = [(ss, 1) for ss in ["O1", "O2", "O3"]] + [(ss, d) for ss in ["C1", "C2"] for d in (1, 2, 3)]
rl = chance_test("push_ok", 0.5, conds); print(rl.round(4))
paper_ns = {("O1", 1), ("C1", 3), ("C2", 2), ("C2", 3)}
rl["paper_sig"] = [(x.sess, x.dist) not in paper_ns for x in rl.itertuples()]; rl["sig"] = (rl.p_holm < 0.05) & (rl["mean"] > 0.5)
print("above 0.5:", (rl["mean"] > 0.5).sum(), "of 9 | significant:", rl.sig.sum(), "| not significant:", (~rl.sig).sum(),
      "| agreement with Figure 1L marks:", (rl.sig == rl.paper_sig).sum(), "of 9")
E
cat > c20_fig1m.py <<'E'
#TAG claim:fig1m-correct-first-foraging
conds = [(ss, d) for ss in ["O1", "O2", "O3"] for d in (1, 2)] + [(ss, d) for ss in ["C1", "C2"] for d in (1, 2, 3)]
rm_ = chance_test("forage_ok", 1 / 3, conds); rm_["sig"] = (rm_.p_holm < 0.05) & (rm_["mean"] > 1 / 3); print(rm_.round(4))
d1 = rm_[rm_.dist == 1].sig.all(); far = ~rm_[(rm_.dist > 1) & ~((rm_.sess == "O1") & (rm_.dist == 2))].sig.any()
print("distance 1 significant in every session:", d1, "| no distance 2 or 3 significant (O1 d2 excluded):", far)
E
cat > c21_figs3speed.py <<'E'
#TAG claim:figs3-goal-directed-faster
# behaviour_index: 1 goal-directed, 2 foraging (Data/readme_data.txt)
ph = []
for r in b.itertuples():
    bi = r.behaviour_index.ravel(); v = r.speed.ravel()
    ph.append(dict(seqid=r.seqid, seq=r.seq, sess=r.sess, phase="goal", speed=v[bi == 1].mean(), frac=(bi == 1).mean()))
    ph.append(dict(seqid=r.seqid, seq=r.seq, sess=r.sess, phase="forage", speed=v[bi == 2].mean(), frac=(bi == 2).mean()))
ph = pd.DataFrame(ph)
print("behaviour_index values:", np.unique(np.concatenate([r.behaviour_index.ravel() for r in b.itertuples()])))
okall = True
for seq in ["Closed-Door", "One-Way"]:
    d = ph[ph.seq == seq]
    print(seq); print(d.pivot_table(index="phase", columns="sess", values="speed")[fr.SESS].round(2))
    a = fr.rm_anova(d, "speed", "seqid", ["phase", "sess"]); print(a.round(4))
    tm = fr.tukey_model(d, "speed", "seqid", "phase", "sess")
    for ss in fr.SESS: print(f"  {ss}: goal - forage = {tm[ss][0]:+.2f} cm/s, Tukey-Kramer p = {tm[ss][1]:.3g}")
    okall &= a.loc["phase", "Pr > F"] < 0.05 and all(tm[ss][1] < 0.05 and tm[ss][0] > 0 for ss in fr.SESS)
print("criterion:", okall)
E
bash run.sh c01_sanity.py c10_beh.py c14_fig1fg.py c15_fig1i.py c16_fig1j.py c17_fig1k.py c18_fig1lm.py c19_fig1l.py c20_fig1m.py c21_figs3speed.py 2>&1 | grep -v Warn | sed -n '/C sessions with/p;/variant, sec/,$p'
```

```
21:              f"Q1 open - closed = {tm["Q1"][0]:+.3f}, Tukey-Kramer p = {tm['Q1'][1]:.3g}")
23:hold = [fg[c][2][1] < 0.05 and fg[c][2][0] > 0 for c in cs]
C sessions with closed lower in Q1 (significant): 3 of 4 | O1/O2 group effect not significant: 4 of 4
variant, seconds per box, two-way ANOVA:
                      sum_sq     df       F  PR(>F)
C(box)          5.378384e+04    3.0  1.1094  0.3446
C(sess)         1.275472e+05    4.0  1.9732  0.0971
C(box):C(sess)  5.497407e+04   12.0  0.2835  0.9918
Residual        9.372641e+06  580.0     NaN     NaN
bells with speed: 1806 | per session: {'O1': 362, 'O2': 377, 'C1': 352, 'C2': 350, 'O3': 365}
sess           O1         O2         C1     C2         O3
period                                                   
after   24.120001  22.950001  20.629999  19.75  21.450001
before  19.820000  18.690001  18.010000  16.73  15.920000
             F Value  Num DF  Den DF  Pr > F
period       42.2680     1.0    29.0  0.0000
sess          9.1863     4.0   116.0  0.0000
period:sess   2.7691     4.0   116.0  0.0305
  O1: before - after = -4.30 cm/s, Tukey-Kramer p = 0.000327
  O2: before - after = -4.25 cm/s, Tukey-Kramer p = 0.000401
[... 82 more lines not kept]
```

**Agent**

Behaviour done (several F values match the paper exactly). Now the neural claims; writing them in bulk.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/c30_neural.py <<'E'
#TAG md
# Place cells (cell_type_itgr == 2, the dataset's own classification), counted per sequence type.
# Session correlations are recomputed from the deposited foraging maps (aligned_forage_ratemap) with the
# 1 Hz rule, and compared with the deposited session_corr_mat_forage.
PAIRS = [(i, j) for i in range(5) for j in range(i + 1, 5)]
maps = {}
for r in s.itertuples():
    maps[(r.uci, int(r.partn) - 1)] = r
units = s[s.partn == 1][["uci", "seqid", "rat", "seq", "cell_type_itgr", "cell_type_name", "cell_type_info_1"]].reset_index(drop=True)
def sess_corr(uci, kind="forage"):
    m = [getattr(maps[(uci, k)], f"aligned_{kind}_ratemap") for k in range(5)]
    C = np.full((5, 5), np.nan)
    for i, j in PAIRS:
        C[i, j] = C[j, i] = fr.corr_maps(m[i], m[j])
    return C
units["C"] = [sess_corr(u) for u in units.uci]
dep = np.array([np.asarray(maps[(u, 0)].session_corr_mat_forage, float) for u in units.uci])
mine = np.array(list(units.C))
ok = np.isfinite(dep) & np.isfinite(mine)
print("recomputed vs deposited session correlations: n =", ok.sum(), "max abs diff", np.abs(dep[ok] - mine[ok]).max().round(4),
      "| NaN in deposited only", (np.isnan(dep) & np.isfinite(mine)).sum(), "| NaN in recomputed only", (np.isfinite(dep) & np.isnan(mine)).sum())
pc = units[units.cell_type_itgr == 2].reset_index(drop=True)
print("place cells:", pc.groupby("seq").size().to_dict())
E
cat > $TMPDIR/nb/c31_samples.py <<'E'
#TAG claim:sample-counts
u = units
seqs = b[b.partn == 1].groupby("seq").size()
npc = pc.groupby("seq").size(); nall = u.groupby("seq").size()
print("sequences:", seqs.to_dict(), "| place cells:", npc.to_dict(), "| units:", nall.to_dict())
print("place-cell fraction:", (npc / nall).round(3).to_dict())
tab = np.array([[npc["Closed-Door"], nall["Closed-Door"] - npc["Closed-Door"]], [npc["One-Way"], nall["One-Way"] - npc["One-Way"]]])
c2 = stats.chi2_contingency(tab, correction=False); c2y = stats.chi2_contingency(tab, correction=True)
print(f"chi-square of the two fractions: chi2(1) = {c2.statistic:.3f}, p = {c2.pvalue:.4f}; with Yates correction chi2 = {c2y.statistic:.3f}, p = {c2y.pvalue:.4f}")
print("per rat place cells / units:"); print(pd.crosstab(u.rat, [u.seq, u.cell_type_itgr == 2]))
# the classification rule against the deposited cell_type_info (width us, rate Hz, SI b/s, SI shuffle 95th pct)
info = pd.DataFrame([[maps[(x, 0)].cell_type_info_1, maps[(x, 0)].cell_type_info_2, maps[(x, 0)].cell_type_info_3, maps[(x, 0)].cell_type_info_4] for x in u.uci], columns=["width", "rate", "si", "si95"])
rates = np.array([[maps[(x, k)].frate for k in range(5)] for x in u.uci])
rule = (info.width > 300) & (info.rate > 0.1) & (info.rate < 5) & (info.si > 0.5) & (info.si > info.si95) & ((rates > 0.1).sum(1) >= 2)
print("Unit classification rule on cell_type_info agrees with cell_type_itgr == 2 for", (rule.values == (u.cell_type_itgr == 2).values).sum(), "of", len(u),
      "| rule place cells:", u[rule.values].groupby("seq").size().to_dict())
E
cat > $TMPDIR/nb/c32_fig2c.py <<'E'
#TAG claim:fig2c-session-correlations-closed-door
def o1o2_vs_o2c1(df, label):
    x = np.array([c[0, 1] for c in df.C]); y = np.array([c[1, 2] for c in df.C])
    x, y = x[np.isfinite(x)], y[np.isfinite(y)]
    f = stats.f_oneway(x, y)
    print(f"{label}: O1-O2 mean r = {x.mean():.3f} (n {len(x)}), O2-C1 mean r = {y.mean():.3f} (n {len(y)}), F(1,{len(x)+len(y)-2}) = {f.statistic:.2f}, p = {f.pvalue:.4g}")
    return x.mean(), y.mean(), f.pvalue
r2c = o1o2_vs_o2c1(pc[pc.seq == "Closed-Door"], "Closed-Door place cells")
for rat, d in pc[pc.seq == "Closed-Door"].groupby("rat"):
    o1o2_vs_o2c1(d, f"   {rat}")
print("criterion (p >= 0.05, or O2-C1 higher):", r2c[2] >= 0.05 or r2c[1] > r2c[0])
E
cat > $TMPDIR/nb/c33_fig2i.py <<'E'
#TAG claim:fig2i-session-correlations-one-way
r2i = o1o2_vs_o2c1(pc[pc.seq == "One-Way"], "One-Way place cells")
for rat, d in pc[pc.seq == "One-Way"].groupby("rat"):
    o1o2_vs_o2c1(d, f"   {rat}")
print("criterion (O2-C1 not significantly lower):", not (r2i[2] < 0.05 and r2i[1] < r2i[0]))
E
cat > $TMPDIR/nb/c34_fig2dj.py <<'E'
#TAG claim:fig2dj-correlations-decline-with-time
def lag_test(df, label):
    rows = []
    for c in df.C:
        for lag in range(4):
            v = [c[i, i + lag + 1] for i in range(4 - lag)]
            rows.append(dict(lag=lag, mean=np.nanmean(v) if np.isfinite(v).any() else np.nan, vals=v))
    d = pd.DataFrame(rows)
    a = d.dropna(subset=["mean"])
    fa = stats.f_oneway(*[a[a.lag == k]["mean"] for k in range(4)])
    pooled = {k: np.concatenate([np.array(v)[np.isfinite(v)] for v in d[d.lag == k].vals]) for k in range(4)}
    fb = stats.f_oneway(*pooled.values())
    print(f"{label}: (a) per-cell means by lag {[round(a[a.lag==k]['mean'].mean(),3) for k in range(4)]}, F(3,{len(a)-4}) = {fa.statistic:.1f}, p = {fa.pvalue:.3g}; "
          f"(b) pooled {[round(v.mean(),3) for v in pooled.values()]}, F(3,{sum(len(v) for v in pooled.values())-4}) = {fb.statistic:.1f}, p = {fb.pvalue:.3g}")
    return fa.pvalue, a[a.lag == 0]["mean"].mean() > a[a.lag == 3]["mean"].mean(), fb.pvalue, pooled[0].mean() > pooled[3].mean()
rdj = {sq: lag_test(pc[pc.seq == sq], sq) for sq in ["Closed-Door", "One-Way"]}
print("criterion (a):", all(v[0] < 0.05 and v[1] for v in rdj.values()), "| (b):", all(v[2] < 0.05 and v[3] for v in rdj.values()))
E
bash $TMPDIR/nb/run.sh c01_sanity.py c10_beh.py c30_neural.py c31_samples.py c32_fig2c.py c33_fig2i.py c34_fig2dj.py 2>&1 | grep -v Warn | sed -n '/recomputed vs/,$p'
```

```
recomputed vs deposited session correlations: n = 9394 max abs diff 0.0 | NaN in deposited only 0 | NaN in recomputed only 0
place cells: {'Closed-Door': 261, 'One-Way': 161}
sequences: {'Closed-Door': 19, 'One-Way': 11} | place cells: {'Closed-Door': 261, 'One-Way': 161} | units: {'Closed-Door': 325, 'One-Way': 232}
place-cell fraction: {'Closed-Door': 0.803, 'One-Way': 0.694}
chi-square of the two fractions: chi2(1) = 8.776, p = 0.0031; with Yates correction chi2 = 8.192, p = 0.0042
per rat place cells / units:
seq            Closed-Door       One-Way      
cell_type_itgr       False True    False True 
rat                                           
r35                     25    73      14    43
r37                      7    29       5    26
r38                      2    32       5    12
r39                     12    47      25    35
r44                     18    80      22    45
Unit classification rule on cell_type_info agrees with cell_type_itgr == 2 for 557 of 557 | rule place cells: {'Closed-Door': 261, 'One-Way': 161}
Closed-Door place cells: O1-O2 mean r = 0.657 (n 254), O2-C1 mean r = 0.707 (n 257), F(1,509) = 5.98, p = 0.01478
   r35: O1-O2 mean r = 0.625 (n 72), O2-C1 mean r = 0.699 (n 72), F(1,142) = 4.50, p = 0.03566
   r37: O1-O2 mean r = 0.743 (n 29), O2-C1 mean r = 0.785 (n 29), F(1,56) = 0.70, p = 0.407
   r38: O1-O2 mean r = 0.595 (n 31), O2-C1 mean r = 0.656 (n 31), F(1,60) = 0.92, p = 0.3415
   r39: O1-O2 mean r = 0.600 (n 46), O2-C1 mean r = 0.693 (n 47), F(1,91) = 3.16, p = 0.07873
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/c35_fig2ek.py <<'E'
#TAG claim:fig2ek-doorway-correlations
# Doorway maps (doorway_maps_forage_1..8, sides AB BC CD DA BA CB DC AD, box-specific maps cut to 25 cm of
# the door). Sides locked in C1 form the closed/control group (door_states_1..8 of the C1 row).
locked_sides = {r.seqid: np.array([getattr(r, f"door_states_{i}") for i in range(1, 9)]) > 0 for r in b[b.partn == 3].itertuples()}
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
def door_corrs(df):
    rows = []
    for x in df.itertuples():
        lk = locked_sides[x.seqid]
        for comp, (i, j) in {"O1-O2": (0, 1), "O2-C1": (1, 2), "O2-C2": (1, 3)}.items():
            r_ = np.array([fr.corr_maps(getattr(maps[(x.uci, i)], f"doorway_maps_forage_{k}"), getattr(maps[(x.uci, j)], f"doorway_maps_forage_{k}")) for k in range(1, 9)])
            for g, sel in (("closed", lk), ("open", ~lk)):
                if np.isfinite(r_[sel]).any():
                    rows.append(dict(uci=x.uci, rat=x.rat, comp=comp, group=g, r=np.nanmean(r_[sel])))
    return pd.DataFrame(rows)
rek = {}
for sq in ["Closed-Door", "One-Way"]:
    d = door_corrs(pc[pc.seq == sq])
    print(sq); print(d.pivot_table(index="group", columns="comp", values="r").round(3), "\n n:", d.groupby(["group", "comp"]).size().to_dict())
    aa = anova_lm(smf.ols("r ~ C(group) * C(comp)", d).fit(), typ=2); print(aa.round(4))
    tk = {}
    for g in ["closed", "open"]:
        x = d[(d.group == g) & (d.comp == "O1-O2")].r; y = d[(d.group == g) & (d.comp == "O2-C1")].r
        from statsmodels.stats.multicomp import pairwise_tukeyhsd
        t = pairwise_tukeyhsd(d.r, d.group + "|" + d.comp)
        tab = pd.DataFrame(t._results_table.data[1:], columns=t._results_table.data[0])
        row = tab[(tab.group1 == f"{g}|O1-O2") & (tab.group2 == f"{g}|O2-C1")]
        tk[g] = float(row["p-adj"].iloc[0])
        print(f"  {g}: O2-C1 - O1-O2 = {y.mean() - x.mean():+.3f}, Tukey p = {tk[g]:.3g}")
    rek[sq] = (aa.loc["C(group):C(comp)", "PR(>F)"], tk)
print("criterion (no O1-O2 vs O2-C1 difference in any group, interaction p >= 0.05):",
      all(v[0] >= 0.05 and all(p >= 0.05 for p in v[1].values()) for v in rek.values()))
E
cat > $TMPDIR/nb/c36_fig2n.py <<'E'
#TAG claim:fig2n-individual-remapping
# Shuffle: in each sequence with more than 10 place cells, 1000 correlations between the maps of two
# different random place cells in consecutive sessions; pooled per step; a cell remaps at a step when its
# correlation is below the 95th percentile. A step whose correlation is NaN (neither map above 1 Hz) is
# counted as remapping in reading (i) and the cell is left out in reading (ii).
def remap_patterns(seed, df):
    rng = np.random.default_rng(seed)
    thr = []
    for st in range(4):
        sh = []
        for sid, g in df.groupby("seqid"):
            if len(g) <= 10: continue
            u_ = g.uci.values
            for _ in range(1000):
                a_, b_ = rng.choice(u_, 2, replace=False)
                sh.append(fr.corr_maps(maps[(a_, st)].aligned_forage_ratemap, maps[(b_, st + 1)].aligned_forage_ratemap))
        thr.append(np.nanpercentile(sh, 95))
    r_ = np.array([[c[k, k + 1] for k in range(4)] for c in df.C])
    pat = np.where(np.isfinite(r_), r_ < np.array(thr), True).astype(int)
    return np.array(thr), r_, pat, df.seqid.groupby(df.seqid).size().gt(10).sum()
def summarize(pat, r_, label):
    code = np.array(["".join(map(str, p)) for p in pat]); fin = np.isfinite(r_).all(1)
    out = {}
    for nm, sel in (("(i) all", np.ones(len(code), bool)), ("(ii) finite", fin)):
        c = pd.Series(code[sel]).value_counts()
        conn = c.get("0100", 0) + c.get("0101", 0)
        out[nm] = (sel.sum(), c.get("0000", 0), conn, c.get("1000", 0))
        print(f"  {label} {nm}: n {sel.sum()}, 0000 = {c.get('0000',0)} ({100*c.get('0000',0)/sel.sum():.1f}%), 0100+0101 = {conn} ({100*conn/sel.sum():.1f}%), 1000 = {c.get('1000',0)}")
    return code, out
seed2n = zlib.crc32(b"duvelle-2021/fig2n-individual-remapping")
pc_codes = {}
res2n = {}
for sq in ["Closed-Door", "One-Way"]:
    d = pc[pc.seq == sq].reset_index(drop=True)
    thr, r_, pat, nseq = remap_patterns(seed2n, d)
    print(f"{sq}: sequences with >10 place cells {nseq}; 95th percentiles per step {thr.round(3)}")
    code, out = summarize(pat, r_, sq)
    pc_codes[sq] = pd.Series(code, index=d.uci)
    res2n[sq] = out
    print("  all patterns:", pd.Series(code).value_counts().to_dict())
    for k in range(1, 5):
        thr_k, r_k, pat_k, _ = remap_patterns(seed2n + 1000 * k, d)
        ck = pd.Series(["".join(map(str, p)) for p in pat_k]).value_counts()
        print(f"  seed +{1000*k}: 0000 = {ck.get('0000',0)}, 0100+0101 = {ck.get('0100',0)+ck.get('0101',0)}, 1000 = {ck.get('1000',0)}")
E
bash $TMPDIR/nb/run.sh c01_sanity.py c10_beh.py c30_neural.py c35_fig2ek.py c36_fig2n.py 2>&1 | grep -v Warn | sed -n '/^Closed-Door$/,$p'
```

```
Closed-Door
comp    O1-O2  O2-C1  O2-C2
group                      
closed  0.439  0.461  0.483
open    0.460  0.515  0.476 
 n: {('closed', 'O1-O2'): 175, ('closed', 'O2-C1'): 180, ('closed', 'O2-C2'): 177, ('open', 'O1-O2'): 237, ('open', 'O2-C1'): 239, ('open', 'O2-C2'): 236}
                    sum_sq      df       F  PR(>F)
C(group)            0.1576     1.0  1.5817  0.2088
C(comp)             0.3596     2.0  1.8046  0.1650
C(group):C(comp)    0.1836     2.0  0.9215  0.3982
Residual          123.3331  1238.0     NaN     NaN
  closed: O2-C1 - O1-O2 = +0.022, Tukey p = 0.985
  open: O2-C1 - O1-O2 = +0.054, Tukey p = 0.413
One-Way
comp    O1-O2  O2-C1  O2-C2
group                      
closed  0.493  0.483  0.407
open    0.500  0.514  0.445 
 n: {('closed', 'O1-O2'): 123, ('closed', 'O2-C1'): 131, ('closed', 'O2-C2'): 129, ('open', 'O1-O2'): 131, ('open', 'O2-C1'): 133, ('open', 'O2-C2'): 133}
                   sum_sq     df       F  PR(>F)
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/c37_geom.py <<'E'
#TAG md
# Geometry of the aligned maps, in bins (from the sanity check: x_bin = x_cm/2 + offset, outer frame 4..82
# bins = 156 cm; boxes 60 cm = 30 bins, 9-bin gaps between boxes). Box A top-left, then clockwise.
DOORS = {"AB": (43.0, 62.5), "BC": (62.5, 43.0), "CD": (43.0, 23.5), "DA": (23.5, 43.0)}
BOXC = {"A": (23.5, 62.5), "B": (62.5, 62.5), "C": (62.5, 23.5), "D": (23.5, 23.5)}
# dummy doors: middle of each box's two outer walls (assumption)
DUMMY = [(8.5, 62.5), (23.5, 77.5), (62.5, 77.5), (77.5, 62.5), (77.5, 23.5), (62.5, 8.5), (23.5, 8.5), (8.5, 23.5)]
SIDE_BOX = {"AB": "A", "BC": "B", "CD": "C", "DA": "D", "BA": "B", "CB": "C", "DC": "D", "AD": "A"}
def box_of(xy):
    x, y = np.asarray(xy, float).T
    return np.where(y >= 43, np.where(x < 43, "A", "B"), np.where(x >= 43, "C", "D"))
# check the door coordinates against the positions at door-push flags (flags trail the crossing slightly)
dd = {k: [] for k in SIDES}
for r in b.itertuples():
    v, t = fr.flags(r); pt_ = r.positions[:, 2]
    for fl, sd in FLAG_SIDE.items():
        for x in t[v == fl]:
            i = np.searchsorted(pt_, x - 1.0).clip(0, len(pt_) - 1)    # 1 s before the flag
            dd[sd].append(r.positions_map[i])
door_xy = np.array([DOORS[k] if k in DOORS else DOORS[k[::-1]] for k in SIDES])
print("median distance (bins) from position 1 s before each push flag to the door of its side:",
      {k: round(float(np.median(fr.dist_to(np.array(v), door_xy[[i]]).ravel())), 1) for i, (k, v) in enumerate(dd.items())})
print("same, to the nearest other door:", {k: round(float(np.median(np.sort(fr.dist_to(np.array(v), np.delete(door_xy[:4], i % 4, 0)), 1)[:, 0])), 1) for i, (k, v) in enumerate(dd.items())})
E
cat >> $TMPDIR/nb/c36_fig2n.py <<'E'
#TAG md
E
bash $TMPDIR/nb/run.sh c01_sanity.py c10_beh.py c37_geom.py 2>&1 | grep -v Warn | tail -3
```

```
locked sides per sequence: {('Closed-Door', 2): 19, ('One-Way', 4): 11}
median distance (bins) from position 1 s before each push flag to the door of its side: {'AB': 5.3, 'BC': 5.7, 'CD': 8.6, 'DA': 7.4, 'BA': 7.1, 'CB': 7.6, 'DC': 8.2, 'AD': 7.4}
same, to the nearest other door: {'AB': 25.1, 'BC': 25.6, 'CD': 24.9, 'DA': 25.2, 'BA': 25.3, 'CB': 25.8, 'DC': 25.8, 'AD': 26.0}
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -i '$d' c36_fig2n.py; cat > c40_fields.py <<'E'
#TAG md
# Fields: the deposited place_field_data (per row: session, centroid x y, weighted centroid x y, area in bins,
# mean rate) and fields recomputed from aligned_forage_ratemap under both connectivity readings.
F = []
for x in pc.itertuples():
    for k in range(5):
        r = maps[(x.uci, k)]
        pf = np.atleast_2d(np.asarray(r.place_field_data, float)) if np.asarray(r.place_field_data).size else np.zeros((0, 7))
        for f_ in pf:
            F.append(dict(src="deposited", uci=x.uci, seqid=x.seqid, seq=x.seq, k=k, area=f_[5], rate=f_[6], wx=f_[3], wy=f_[4], part=f_[0]))
        for conn in (8, 4):
            for (ar, rt, wx, wy) in fr.detect_fields(r.aligned_forage_ratemap, conn):
                F.append(dict(src=f"conn{conn}", uci=x.uci, seqid=x.seqid, seq=x.seq, k=k, area=ar, rate=rt, wx=wx, wy=wy, part=k + 1))
F = pd.DataFrame(F); F["sess"] = F.k.map(lambda k: fr.SESS[k])
print("session column of place_field_data equals the row's session:", (F[F.src == "deposited"].part == F[F.src == "deposited"].k + 1).all())
print("fields per source and type:"); print(F.groupby(["src", "seq"]).size().unstack())
cmp_ = F.groupby(["src", "uci", "k"]).size().unstack(0).fillna(0)
print("rows (cell x session) where the 8-connected count equals the deposited count:", (cmp_.conn8 == cmp_.deposited).mean().round(3),
      "| 4-connected:", (cmp_.conn4 == cmp_.deposited).mean().round(3))
dxy = np.array(list(DOORS.values()))
F["door_d"] = fr.dist_to(F[["wx", "wy"]].values, dxy).min(1); F["door"] = np.array(list(DOORS))[fr.dist_to(F[["wx", "wy"]].values, dxy).argmin(1)]
F["box"] = box_of(F[["wx", "wy"]].values)
def side_state(row):
    lk = locked_sides[row.seqid]; d = row.door
    sides = [d, d[::-1]]; side = d if SIDE_BOX[d] == row.box else d[::-1]
    return bool(lk[SIDES.index(side)]), bool(lk[SIDES.index(d)] or lk[SIDES.index(d[::-1])])
ss_ = np.array([side_state(r_) for r_ in F.itertuples()]); F["side_locked"] = ss_[:, 0]; F["door_locked"] = ss_[:, 1]
F["near"] = F.door_d < fr.R25
E
cat > c41_fig3bf.py <<'E'
#TAG claim:fig3bf-field-counts
r3bf = {}
for src in ["deposited", "conn8", "conn4"]:
    for sq in ["Closed-Door", "One-Way"]:
        c = F[(F.src == src) & (F.seq == sq)].groupby("sess").size()[fr.SESS]
        t = stats.chisquare(c.values)
        r3bf[(src, sq)] = (c.sum(), t.pvalue)
        print(f"{src:9s} {sq:11s}: fields per session {c.to_dict()}, total {c.sum()}, chi2({len(c)-1}) = {t.statistic:.2f}, p = {t.pvalue:.3f}")
E
cat > c42_fig4a.py <<'E'
#TAG claim:fig4a-few-fields
for src in ["deposited", "conn8", "conn4"]:
    n = F[F.src == src].groupby(["uci", "k"]).size()
    full = pd.MultiIndex.from_product([pc.uci, range(5)], names=["uci", "k"])
    n = n.reindex(full, fill_value=0).reset_index(name="n").merge(pc[["uci", "seq"]], on="uci")
    per = n.groupby(["seq", "k"]).n.apply(lambda v: (v <= 3).mean()).unstack().round(3)
    per.columns = fr.SESS
    print(f"{src}: fraction of place cells with 3 or fewer fields, per session"); print(per)
    print(f"   pooled: {(n.n <= 3).mean():.3f}; median fields per cell {n.n.median()}; max {n.n.max()}")
E
cat > c43_fig2n_door.py <<'E'
#TAG claim:fig2n-individual-remapping
# cells with a field near a locked door: deposited fields of any session with weighted centroid within 25 cm
# of a door (Closed-Door) or door side (One-Way) locked in C1
for sq in ["Closed-Door", "One-Way"]:
    nearL = F[(F.src == "deposited") & (F.seq == sq) & F.near & (F.door_locked if sq == "Closed-Door" else F.side_locked)].uci.unique()
    for kk in [None, 1]:
        sel = nearL if kk is None else F[(F.src == "deposited") & (F.seq == sq) & (F.k == 1) & F.near & (F.door_locked if sq == "Closed-Door" else F.side_locked)].uci.unique()
        code = pc_codes[sq].loc[sel]
        print(f"{sq}, fields {'in any session' if kk is None else 'in O2'}: {len(sel)} cells near a locked door (side); 0100+0101 = {code.isin(['0100','0101']).sum()}, 0000 = {(code=='0000').sum()}")
cd = res2n["Closed-Door"]["(i) all"]
print("Closed-Door counts against the expected values (13, 203, 77.8%):", cd[2], cd[1], round(100 * cd[1] / cd[0], 1))
E
bash run.sh c01_sanity.py c10_beh.py c30_neural.py c36_fig2n.py c37_geom.py c40_fields.py c41_fig3bf.py c42_fig4a.py c43_fig2n_door.py 2>&1 | grep -v Warn | sed -n '/session column/,$p'
```

```
session column of place_field_data equals the row's session: False
fields per source and type:
seq        Closed-Door  One-Way
src                            
conn4             4845     2782
conn8             4824     2769
deposited         4951     2881
rows (cell x session) where the 8-connected count equals the deposited count: 0.891 | 4-connected: 0.873
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/_run.py", line 189, in <module>
    ss_ = np.array([side_state(r_) for r_ in F.itertuples()]); F["side_locked"] = ss_[:, 0]; F["door_locked"] = ss_[:, 1]
                    ~~~~~~~~~~^^^^
  File "/tmp/claude-1001/nb/_run.py", line 186, in side_state
    lk = locked_sides[row.seqid]; d = row.door
         ^^^^^^^^^^^^
NameError: name 'locked_sides' is not defined
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python - <<'E'
s=open('c35_fig2ek.py').read(); line='locked_sides = {r.seqid: np.array([getattr(r, f"door_states_{i}") for i in range(1, 9)]) > 0 for r in b[b.partn == 3].itertuples()}\n'
s=s.replace(line,''); open('c35_fig2ek.py','w').write(s)
c=open('c30_neural.py').read(); c=c+"locked_sides = {r.seqid: np.array([getattr(r, f\"door_states_{i}\") for i in range(1, 9)]) > 0 for r in b[b.partn == 3].itertuples()}\n"; open('c30_neural.py','w').write(c)
E
cat > dbg.py <<'E'
d=F[F.src=="deposited"]; print(pd.crosstab(d.part,d.k))
x=pc.uci.iloc[0]; print([np.asarray(maps[(x,k)].place_field_data).shape for k in range(5)]); print(np.asarray(maps[(x,0)].all_fields)[:, :8])
E
sed -i 's/^F\["door_d"\]/#&/; s/^F\["box"\]/#&/; s/^def side_state/if False:\n def side_state/' c40_fields.py; head -c 0 c40_fields.py
bash run.sh c01_sanity.py c10_beh.py c30_neural.py c37_geom.py c40_fields.py dbg.py 2>&1 | grep -v Warn | tail -22
```

```
positions_map (bins) range [-4.207945  -6.8373375] [90.38134 88.13873] | map shape (85, 85)
map frame per sequence: max residual of the 2 cm scaling (bins) 0.0 | outer frame in bins x 4.0 82.0 y 4.0 82.0 | outer width cm [156.]
push counts equal to event-flag counts in 150 of 150 rows
max |closed - CTRL_closed_push_prop| 0.0 | max |open - CTRL_open_push_prop| 0.0
locked sides per sequence: {('Closed-Door', 2): 19, ('One-Way', 4): 11}
recomputed vs deposited session correlations: n = 9394 max abs diff 0.0 | NaN in deposited only 0 | NaN in recomputed only 0
place cells: {'Closed-Door': 261, 'One-Way': 161}
median distance (bins) from position 1 s before each push flag to the door of its side: {'AB': 5.3, 'BC': 5.7, 'CD': 8.6, 'DA': 7.4, 'BA': 7.1, 'CB': 7.6, 'DC': 8.2, 'AD': 7.4}
same, to the nearest other door: {'AB': 25.1, 'BC': 25.6, 'CD': 24.9, 'DA': 25.2, 'BA': 25.3, 'CB': 25.8, 'DC': 25.8, 'AD': 26.0}
session column of place_field_data equals the row's session: False
fields per source and type:
seq        Closed-Door  One-Way
src                            
conn4             4845     2782
conn8             4824     2769
deposited         4951     2881
rows (cell x session) where the 8-connected count equals the deposited count: 0.891 | 4-connected: 0.873
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/_run.py", line 147, in <module>
    ss_ = np.array([side_state(r_) for r_ in F.itertuples()]); F["side_locked"] = ss_[:, 0]; F["door_locked"] = ss_[:, 1]
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python - <<'E'
s=open('c40_fields.py').read()
s=s.replace('#F["door_d"]','F["door_d"]').replace('#F["box"]','F["box"]').replace('if False:\n def side_state','def side_state')
open('c40_fields.py','w').write(s)
E
bash run.sh c01_sanity.py c10_beh.py c30_neural.py c37_geom.py c40_fields.py dbg.py 2>&1 | grep -v Warn | sed -n '/rows (cell/,$p'
```

```
rows (cell x session) where the 8-connected count equals the deposited count: 0.891 | 4-connected: 0.873
k        0     1     2     3     4
part                              
1.0   1525     0     0     0     0
2.0      0  1506     0     0     0
3.0      0     0  1535     0     0
4.0      0     0     0  1605     0
5.0      0     0     0     0  1538
[(1, 7), (1, 7), (2, 7), (1, 7), (2, 7)]
[[  1.         75.376236   54.103962   76.10529    54.234394  202.
    1.7763407   1.       ]
 [  2.         74.366196   51.43662    74.510796   50.49951    71.
    4.33361     1.       ]
 [  3.         74.5        51.68889    75.15624    50.929165   90.
    4.3669996   1.       ]
 [  3.         83.70588    23.117647   84.08696    23.257202   17.
    4.5548854   2.       ]
 [  4.         74.94146    56.136585   74.84285    54.24418   205.
    2.9707687   1.       ]
 [  5.         75.33544    23.43038    75.94054    23.712923  158.
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > dbg.py <<'E'
x=pc.uci.iloc[0]
for k in range(3): print(k, F[(F.uci==x)&(F.k==k)][["src","area","rate","wx","wy"]].round(2).values.tolist())
# where is the occupancy in map index space?
d=b.iloc[0].aligned_all_dwellmap; cols=np.nonzero(d.sum(0)>0.5)[0]; rows=np.nonzero(d.sum(1)>0.5)[0]; print("dwell cols",cols.min(),cols.max(),"rows",rows.min(),rows.max())
m=b.iloc[0].positions_map; print("positions_map range",m.min(0),m.max(0))
E
bash run.sh c01_sanity.py c10_beh.py c30_neural.py c37_geom.py c40_fields.py dbg.py 2>&1 | grep -v Warn | tail -5
```

```
0 [['deposited', 202.0, 1.78, 76.11, 54.23], ['conn8', 202.0, 1.78, 76.11, 54.23], ['conn4', 201.0, 1.78, 76.12, 54.25]]
1 [['deposited', 71.0, 4.33, 74.51, 50.5], ['conn8', 71.0, 4.33, 74.51, 50.5], ['conn4', 71.0, 4.33, 74.51, 50.5]]
2 [['deposited', 90.0, 4.37, 75.16, 50.93], ['deposited', 17.0, 4.55, 84.09, 23.26], ['conn8', 17.0, 4.55, 84.09, 23.26], ['conn8', 90.0, 4.37, 75.16, 50.93], ['conn4', 17.0, 4.55, 84.09, 23.26], ['conn4', 90.0, 4.37, 75.16, 50.93]]
dwell cols 3 84 rows 0 81
positions_map range [ 3.4407432 -1.385473 ] [86.1723  81.02899]
Shell cwd was reset to
```

**Agent**

Recomputed fields match the deposited ones exactly under 8-connectivity. Continuing with the field-based claims.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python - <<'E'
s=open('c40_fields.py').read()
s=s.replace('print("session column of place_field_data equals the row\'s session:", (F[F.src == "deposited"].part == F[F.src == "deposited"].k + 1).all())',
 'print("session column of place_field_data against the row\'s session:"); print(pd.crosstab(F[F.src == "deposited"].part.astype(int), F[F.src == "deposited"].sess))')
s=s.replace('''print("rows (cell x session) where''','''x0 = F[(F.src == "deposited")].sort_values(["uci", "k", "area", "wx"])[["area", "wx", "wy"]].values
x8 = F[(F.src == "conn8")].sort_values(["uci", "k", "area", "wx"])[["area", "wx", "wy"]].values
print("rows (cell x session) where''')
open('c40_fields.py','w').write(s)
E
cat > c44_fig3cg.py <<'E'
#TAG claim:fig3cg-fields-near-locked-doors
# Closed-Door: fields near the locked door against the mean over the three open doors; One-Way: fields near
# locked door sides against open sides (deposited fields, weighted centroid within 25 cm). Chi-square against
# 50%, Holm over the five sessions.
r3cg = {}
for sq in ["Closed-Door", "One-Way"]:
    d = F[(F.src == "deposited") & (F.seq == sq) & F.near]
    ps, rows = [], []
    for ss in fr.SESS:
        e = d[d.sess == ss]
        if sq == "Closed-Door":
            nl = e.door_locked.sum(); no = (~e.door_locked).sum() / 3
        else:
            nl = e.side_locked.sum(); no = (~e.side_locked).sum()
        t = stats.chisquare([nl, no]); ps.append(t.pvalue); rows.append((ss, int(nl), round(no, 1), round(t.statistic, 2)))
    ph_ = fr.holm(ps); r3cg[sq] = ph_
    print(sq, [(a, b_, c, f"chi2 {d_}", f"p_holm {p:.3f}") for (a, b_, c, d_), p in zip(rows, ph_)])
print("criterion (no session significant):", all((v >= 0.05).all() for v in r3cg.values()))
E
cat > c45_fig3dh.py <<'E'
#TAG claim:fig3dh-no-door-overrepresentation
# Fields within 25 cm of any door, box centre or dummy door (dummy-door positions an assumption); expected
# from the area of each region in the median dwell map (all data) over the sequences of the type, bins with
# median under 0.01 s discarded.
yy, xx = np.mgrid[1:86, 1:86]
def region_mask(pts):
    return np.min(np.sqrt((xx[..., None] - np.array(pts)[:, 0]) ** 2 + (yy[..., None] - np.array(pts)[:, 1]) ** 2), -1) < fr.R25
REG = {"doors": list(DOORS.values()), "centres": list(BOXC.values()), "dummy": DUMMY}
r3dh = {}
for sq in ["Closed-Door", "One-Way"]:
    for ss in ["O2", "C1"]:
        dw = np.median(np.stack([r.aligned_all_dwellmap for r in b[(b.seq == sq) & (b.sess == ss)].itertuples()]), 0) >= 0.01
        area = {k: (region_mask(v) & dw).sum() for k, v in REG.items()}
        e = F[(F.src == "deposited") & (F.seq == sq) & (F.sess == ss)]
        obs = {k: int((fr.dist_to(e[["wx", "wy"]].values, np.array(v)).min(1) < fr.R25).sum()) for k, v in REG.items()}
        N = sum(obs.values()); exp_ = {k: N * area[k] / sum(area.values()) for k in REG}
        om = stats.chisquare(list(obs.values()), list(exp_.values()))
        ph = fr.holm([stats.chisquare([obs[k], N - obs[k]], [exp_[k], N - exp_[k]]).pvalue for k in REG])
        r3dh[(sq, ss)] = {k: (obs[k], exp_[k], p) for k, p in zip(REG, ph)}
        print(f"{sq} {ss}: N = {N}; observed {obs}; expected { {k: round(v,1) for k,v in exp_.items()} }; omnibus chi2(2) = {om.statistic:.2f}, p = {om.pvalue:.3g}; post hoc Holm p { {k: round(p,4) for k,p in zip(REG, ph)} }")
over = [(k, kk) for k, v in r3dh.items() for kk, (o, e_, p) in v.items() if p < 0.05 and o > e_]
print("areas with significantly more fields than expected:", over)
print("criterion:", len(over) == 0)
E
cat > c46_fig3jkmn.py <<'E'
#TAG claim:fig3jkmn-field-area-rate
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
r3j = []
for sq in ["Closed-Door", "One-Way"]:
    d = F[(F.src == "deposited") & (F.seq == sq)]
    for v in ["area", "rate"]:
        f1 = stats.f_oneway(*[d[d.sess == ss][v] for ss in fr.SESS])
        dn = d[d.near].copy(); dn["grp"] = np.where(dn.door_locked if sq == "Closed-Door" else dn.side_locked, "locked", "open")
        aa = anova_lm(smf.ols(f"{v} ~ C(grp) * C(sess)", dn).fit(), typ=2)
        pi = aa.loc["C(grp):C(sess)", "PR(>F)"]
        r3j += [f1.pvalue, pi]
        print(f"{sq} {v}: means per session {d.groupby('sess')[v].mean()[fr.SESS].round(2).to_dict()}; one-way F({4},{len(d)-5}) = {f1.statistic:.2f}, p = {f1.pvalue:.3f}; "
              f"door fields (n {len(dn)}) group x session F = {aa.loc['C(grp):C(sess)','F']:.2f}, p = {pi:.3f}")
print("criterion (all p >= 0.05):", all(p >= 0.05 for p in r3j))
E
bash run.sh c01_sanity.py c10_beh.py c30_neural.py c37_geom.py c40_fields.py c44_fig3cg.py c45_fig3dh.py c46_fig3jkmn.py 2>&1 | grep -v Warn | sed -n '/session column/,$p'
```

```
session column of place_field_data against the row's session:
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/_run.py", line 134, in <module>
    print("session column of place_field_data against the row's session:"); print(pd.crosstab(F[F.src == "deposited"].part.astype(int), F[F.src == "deposited"].sess))
                                                                                              ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/pandas/core/generic.py", line 6781, in astype
    new_data = self._mgr.astype(dtype=dtype, errors=errors)
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/pandas/core/internals/managers.py", line 632, in astype
    return self.apply("astype", dtype=dtype, errors=errors)
           ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/pandas/core/internals/managers.py", line 456, in apply
    applied = getattr(b, f)(**kwargs)
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/pandas/core/internals/blocks.py", line 623, in astype
    new_values = astype_array_safe(values, dtype, errors=errors)
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/pandas/core/dtypes/astype.py", line 245, in astype_array_safe
    new_values = astype_array(values, dtype, copy=copy)
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/pandas/core/dtypes/astype.py", line 190, in astype_array
    values = _astype_nansafe(values, dtype, copy=copy)
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/pandas/core/dtypes/astype.py", line 102, in _astype_nansafe
    return astype_float_to_int_nansafe(arr, dtype, copy)
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python - <<'E'
s=open('c40_fields.py').read()
s=s.replace('''        for f_ in pf:
            F.append''','''        nan_rows[0] += (~np.isfinite(pf).all(1)).sum(); nan_rows[1] += len(pf)
        for f_ in pf[np.isfinite(pf).all(1)]:
            F.append''')
s=s.replace('F = []\n','F = []\nnan_rows = [0, 0]\n',1)
s=s.replace('''F = pd.DataFrame(F); F["sess"]''','''print("place_field_data rows that are all NaN (cell-sessions with no field):", nan_rows[0], "of", nan_rows[1])
F = pd.DataFrame(F); F["sess"]''')
open('c40_fields.py','w').write(s)
E
bash run.sh c01_sanity.py c10_beh.py c30_neural.py c37_geom.py c40_fields.py c41_fig3bf.py c42_fig4a.py c43_fig2n_door.py c44_fig3cg.py c45_fig3dh.py c46_fig3jkmn.py 2>&1 | grep -v Warn | sed -n '/place_field_data rows/,$p'
```

```
place_field_data rows that are all NaN (cell-sessions with no field): 123 of 7832
session column of place_field_data against the row's session:
sess    C1    C2    O1    O2    O3
part                              
1        0     0  1525     0     0
2        0     0     0  1506     0
3     1535     0     0     0     0
4        0  1605     0     0     0
5        0     0     0     0  1538
fields per source and type:
seq        Closed-Door  One-Way
src                            
conn4             4845     2782
conn8             4824     2769
deposited         4898     2811
rows (cell x session) where the 8-connected count equals the deposited count: 0.946 | 4-connected: 0.928
deposited Closed-Door: fields per session {'O1': 984, 'O2': 963, 'C1': 970, 'C2': 1012, 'O3': 969}, total 4898, chi2(4) = 1.58, p = 0.812
deposited One-Way    : fields per session {'O1': 541, 'O2': 543, 'C1': 565, 'C2': 593, 'O3': 569}, total 2811, chi2(4) = 3.24, p = 0.519
conn8     Closed-Door: fields per session {'O1': 968, 'O2': 949, 'C1': 954, 'C2': 1000, 'O3': 953}, total 4824, chi2(4) = 1.82, p = 0.769
conn8     One-Way    : fields per session {'O1': 531, 'O2': 537, 'C1': 557, 'C2': 587, 'O3': 557}, total 2769, chi2(4) = 3.48, p = 0.482
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; bash run.sh c01_sanity.py c10_beh.py c30_neural.py c36_fig2n.py c37_geom.py c40_fields.py c43_fig2n_door.py c44_fig3cg.py c45_fig3dh.py c46_fig3jkmn.py 2>&1 | grep -v Warn | sed -n '/cells near a locked/,$p'; date -u
```

```
Closed-Door, fields in any session: 132 cells near a locked door (side); 0100+0101 = 7, 0000 = 95
Closed-Door, fields in O2: 55 cells near a locked door (side); 0100+0101 = 3, 0000 = 45
One-Way, fields in any session: 120 cells near a locked door (side); 0100+0101 = 3, 0000 = 77
One-Way, fields in O2: 67 cells near a locked door (side); 0100+0101 = 1, 0000 = 50
Closed-Door counts against the expected values (13, 203, 77.8%): 9 192 73.6
Closed-Door [('O1', 69, np.float64(75.0), 'chi2 0.25', 'p_holm 1.000'), ('O2', 64, np.float64(74.7), 'chi2 0.82', 'p_holm 1.000'), ('C1', 81, np.float64(80.3), 'chi2 0.0', 'p_holm 1.000'), ('C2', 85, np.float64(84.7), 'chi2 0.0', 'p_holm 1.000'), ('O3', 82, np.float64(75.7), 'chi2 0.25', 'p_holm 1.000')]
One-Way [('O1', 90, np.int64(80), 'chi2 0.59', 'p_holm 1.000'), ('O2', 85, np.int64(81), 'chi2 0.1', 'p_holm 1.000'), ('C1', 96, np.int64(88), 'chi2 0.35', 'p_holm 1.000'), ('C2', 95, np.int64(108), 'chi2 0.83', 'p_holm 1.000'), ('O3', 93, np.int64(92), 'chi2 0.01', 'p_holm 1.000')]
criterion (no session significant): True
Closed-Door O2: N = 1180; observed {'doors': 288, 'centres': 386, 'dummy': 506}; expected {'doors': np.float64(336.3), 'centres': np.float64(372.0), 'dummy': np.float64(471.7)}; omnibus chi2(2) = 9.94, p = 0.00693; post hoc Holm p {'doors': np.float64(0.0056), 'centres': np.float64(0.3805), 'dummy': np.float64(0.0834)}
Closed-Door C1: N = 1208; observed {'doors': 322, 'centres': 402, 'dummy': 484}; expected {'doors': np.float64(342.4), 'centres': np.float64(378.4), 'dummy': np.float64(487.2)}; omnibus chi2(2) = 2.71, p = 0.257; post hoc Holm p {'doors': np.float64(0.4279), 'centres': np.float64(0.4279), 'dummy': np.float64(0.8499)}
One-Way O2: N = 684; observed {'doors': 166, 'centres': 227, 'dummy': 291}; expected {'doors': np.float64(195.0), 'centres': np.float64(214.6), 'dummy': np.float64(274.4)}; omnibus chi2(2) = 6.03, p = 0.0489; post hoc Holm p {'doors': np.float64(0.0421), 'centres': np.float64(0.3893), 'du
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > c38_fig2fl.py <<'E'
#TAG claim:fig2fl-rate-remapping
from statsmodels.stats.multicomp import pairwise_tukeyhsd
def fuhs_test(df, label):
    rows = []
    for x in df.itertuples():
        m = [maps[(x.uci, k)].aligned_forage_ratemap for k in range(5)]
        for nm, (i, j) in {"O1-O2": (0, 1), "O2-C1": (1, 2), "C1-C2": (2, 3)}.items():
            rows.append(dict(comp=nm, f=fr.fuhs(m[i], m[j])))
    d = pd.DataFrame(rows).dropna()
    f1 = stats.f_oneway(*[d[d.comp == c].f for c in ["O1-O2", "O2-C1", "C1-C2"]])
    t = pairwise_tukeyhsd(d.f, d.comp); tab = pd.DataFrame(t._results_table.data[1:], columns=t._results_table.data[0])
    row = tab[((tab.group1 == "O1-O2") & (tab.group2 == "O2-C1")) | ((tab.group1 == "O2-C1") & (tab.group2 == "O1-O2"))]
    mu = d.groupby("comp").f.mean()
    print(f"{label}: n cells {len(df)}, mean Fuhs {mu[['O1-O2','O2-C1','C1-C2']].round(3).to_dict()}, F(2,{len(d)-3}) = {f1.statistic:.1f}, p = {f1.pvalue:.3g}; O1-O2 vs O2-C1 Tukey p = {float(row['p-adj'].iloc[0]):.3g}")
    return mu["O2-C1"] - mu["O1-O2"], float(row["p-adj"].iloc[0])
r2fl = {}
for sq in ["Closed-Door", "One-Way"]:
    stable = pc_codes[sq][pc_codes[sq] == "0000"].index
    r2fl[sq] = fuhs_test(pc[pc.uci.isin(stable)], f"{sq} stable (0000) cells")
dep = np.array([np.asarray(maps[(u, 0)].session_fuhs_mat_forage, float)[0, 1] for u in pc.uci])
mine = np.array([fr.fuhs(maps[(u, 0)].aligned_forage_ratemap, maps[(u, 1)].aligned_forage_ratemap) for u in pc.uci])
print("recomputed O1-O2 Fuhs vs deposited session_fuhs_mat_forage: max abs diff", np.nanmax(np.abs(dep - mine)).round(4))
cd_, ow_ = r2fl["Closed-Door"], r2fl["One-Way"]
print("criterion: O2-C1 not significantly higher in both:", not (cd_[1] < 0.05 and cd_[0] > 0) and not (ow_[1] < 0.05 and ow_[0] > 0),
      "| Closed-Door O2-C1 significantly lower:", cd_[1] < 0.05 and cd_[0] < 0)
E
cat > c39_figs3remap.py <<'E'
#TAG claim:figs3-no-task-remapping
seed3 = zlib.crc32(b"duvelle-2021/figs3-no-task-remapping")
def task_remap(seed, nsh=1000, verbose=True):
    rng = np.random.default_rng(seed); out = {}
    for sq in ["Closed-Door", "One-Way"]:
        d = pc[pc.seq == sq]
        for k, ss in enumerate(fr.SESS):
            obs = np.array([fr.corr_maps(maps[(u, k)].aligned_forage_ratemap, maps[(u, k)].aligned_goal_ratemap) for u in d.uci])
            sh = []
            for sid, g in d.groupby("seqid"):
                if len(g) < 2: continue
                for _ in range(int(np.ceil(nsh * len(g) / len(d)))):
                    a_, b_ = rng.choice(g.uci.values, 2, replace=False)
                    sh.append(fr.corr_maps(maps[(a_, k)].aligned_forage_ratemap, maps[(b_, k)].aligned_goal_ratemap))
            p95 = np.nanpercentile(sh, 95); o = obs[np.isfinite(obs)]
            out[(sq, ss)] = (np.median(o), p95, (o > p95).mean(), len(o), len(obs))
            if verbose: print(f"{sq} {ss}: median r = {np.median(o):.3f} (n {len(o)} of {len(obs)}), shuffle 95th pct = {p95:.3f}, cells above = {100*(o > p95).mean():.1f}%")
    return out
r3s = task_remap(seed3)
ok = all(v[0] > v[1] for v in r3s.values()) and all(r3s[(sq, "O2")][2] > 0.6 for sq in ["Closed-Door", "One-Way"])
print("criterion:", ok)
for k in range(1, 5):
    o = task_remap(seed3 + 1000 * k, verbose=False)
    print(f"seed +{1000*k}: O2 above-shuffle fraction CD {o[('Closed-Door','O2')][2]:.3f}, OW {o[('One-Way','O2')][2]:.3f}; all medians above: {all(v[0] > v[1] for v in o.values())}")
E
cat > c50_figs4np.py <<'E'
#TAG claim:figs4-non-place-cells
for lab, sel in [("(a) all non-place units", units.cell_type_itgr != 2), ("(b) non-place, width > 300 us", (units.cell_type_itgr != 2) & (units.cell_type_info_1 > 300))]:
    npc_ = units[sel]
    print(lab, npc_.groupby(["seq", "cell_type_name"]).size().to_dict())
    rs = {}
    for sq in ["Closed-Door", "One-Way"]:
        d = npc_[npc_.seq == sq]
        rs[sq] = (o1o2_vs_o2c1(d, f"  {sq} correlations"), lag_test(d, f"  {sq} lags"), fuhs_test(d, f"  {sq} rate remapping (all cells)"))
    ok = all(not (v[0][2] < 0.05 and v[0][1] < v[0][0]) and v[1][0] >= 0.05 and not (v[2][1] < 0.05 and v[2][0] > 0) for v in rs.values())
    print("  criterion under", lab, ":", ok)
E
cat > c51_tables2.py <<'E'
#TAG claim:tables2-cluster-quality
# waveform_params_1 = peak amplitude (uV) and _2 = width (us) on the largest channel, per session; isod, lratio, frate per session.
q = []
for x in pc.itertuples():
    rr = [maps[(x.uci, k)] for k in range(5)]
    kmax = int(np.argmax([r.frate for r in rr]))
    q.append(dict(seq=x.seq, isod=rr[kmax].isod, lratio=rr[kmax].lratio, height=rr[kmax].waveform_params_1, width=rr[kmax].waveform_params_2,
                  rate_max=rr[kmax].frate, rate_mean=np.mean([r.frate for r in rr]), width_info=x.cell_type_info_1,
                  isod_mean=np.nanmean([r.isod for r in rr])))
q = pd.DataFrame(q)
print("in the session with the highest rate (mean, sd):")
print(q.groupby("seq")[["isod", "lratio", "height", "width", "rate_max", "rate_mean", "isod_mean"]].agg(["mean", "std"]).round(3).T)
print("isolation distance non-finite:", q.isod.isna().sum(), "| width equals cell_type_info width:", (q.width == q.width_info).mean().round(3))
E
bash run.sh c01_sanity.py c10_beh.py c30_neural.py c32_fig2c.py c34_fig2dj.py c36_fig2n.py c38_fig2fl.py c39_figs3remap.py c50_figs4np.py c51_tables2.py 2>&1 | grep -v Warn | sed -n '/stable (0000)/,$p'; date -u
```

```
Closed-Door stable (0000) cells: n cells 192, mean Fuhs {'O1-O2': 0.368, 'O2-C1': 0.308, 'C1-C2': 0.306}, F(2,573) = 17.7, p = 3.64e-08; O1-O2 vs O2-C1 Tukey p = 0
One-Way stable (0000) cells: n cells 104, mean Fuhs {'O1-O2': 0.351, 'O2-C1': 0.313, 'C1-C2': 0.31}, F(2,309) = 3.9, p = 0.0211; O1-O2 vs O2-C1 Tukey p = 0.0581
recomputed O1-O2 Fuhs vs deposited session_fuhs_mat_forage: max abs diff 0.4544
criterion: O2-C1 not significantly higher in both: True | Closed-Door O2-C1 significantly lower: True
Closed-Door O1: median r = 0.585 (n 251 of 261), shuffle 95th pct = 0.435, cells above = 65.7%
Closed-Door O2: median r = 0.628 (n 258 of 261), shuffle 95th pct = 0.484, cells above = 60.9%
Closed-Door C1: median r = 0.653 (n 254 of 261), shuffle 95th pct = 0.447, cells above = 73.2%
Closed-Door C2: median r = 0.633 (n 253 of 261), shuffle 95th pct = 0.512, cells above = 63.2%
Closed-Door O3: median r = 0.589 (n 245 of 261), shuffle 95th pct = 0.460, cells above = 62.0%
One-Way O1: median r = 0.575 (n 143 of 161), shuffle 95th pct = 0.412, cells above = 65.0%
One-Way O2: median r = 0.613 (n 148 of 161), shuffle 95th pct = 0.397, cells above = 71.6%
One-Way C1: median r = 0.608 (n 154 of 161), shuffle 95th pct = 0.480, cells above = 62.3%
One-Way C2: median r = 0.606 (n 152 of 161), shuffle 95th pct = 0.448, cells above = 67.1%
One-Way O3: median r = 0.634 (n 144 of 161), shuffle 95th pct = 0.477, cells above = 59.7%
criterion: True
seed +1000: O2 above-shuffle fraction CD 0.601, OW 0.703; all medians above: True
seed +2000: O2 above-shuffle fraction CD 0.609, OW 0.703; all medians above: True
seed +3000: O2 above-shuffle fraction CD 0.640, OW 0.696; all medians above: True
seed +4000: O2 above-shuffle fraction CD 0.574, OW 0.689; all medians above: True
(a) all non-place units {('Closed-Door', 'interneuron'): 15, ('Closed-Door', 'pyramidal_cell'): 49, ('One-Way', 'interneuron'): 13, ('One-Way', 'pyramidal_cell'): 58}
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > dbg.py <<'E'
x = pc.uci.iloc[3]; m=[maps[(x,k)].aligned_forage_ratemap for k in range(5)]
dep=np.asarray(maps[(x,0)].session_fuhs_mat_forage,float); print(dep.round(3))
def f2(a,b_,sub=True):
    a,b_=np.asarray(a,float).ravel(),np.asarray(b_,float).ravel(); ok=np.isfinite(a)&np.isfinite(b_); a,b_=a[ok],b_[ok]
    if sub: a=a-a.mean(); b_=b_-b_.mean()
    return np.abs(a-b_).sum()/(np.abs(a).sum()+np.abs(b_).sum())
print([round(f2(m[0],m[k]),3) for k in range(1,5)], [round(f2(m[0],m[k],False),3) for k in range(1,5)])
def f3(a,b_):
    a,b_=np.asarray(a,float).ravel(),np.asarray(b_,float).ravel(); ok=np.isfinite(a)&np.isfinite(b_); a,b_=a[ok],b_[ok]
    a=a-np.nanmean(a); b_=b_-np.nanmean(b_)
    return np.abs(a-b_).sum()/np.abs(a).sum()+0
a=np.asarray(m[0],float); bb=np.asarray(m[1],float)
for nm,(aa,bb_) in {"nan->0":(np.nan_to_num(a),np.nan_to_num(bb))}.items(): print(nm, round(f2(aa,bb_),3))
wp=[maps[(u,k)].waveform_params_1 for u in pc.uci for k in range(5)]; print("height mean all sessions", np.mean(wp))
wm=[max(maps[(u,k)].waveform_max_1,maps[(u,k)].waveform_max_2,maps[(u,k)].waveform_max_3,maps[(u,k)].waveform_max_4) for u in pc.uci for k in range(1)]; print("max of waveform_max", np.mean(wm))
wmm=[max([maps[(u,0)].__getattribute__(f"waveform_max_{c}")-maps[(u,0)].__getattribute__(f"waveform_min_{c}") for c in range(1,5)]) for u in pc.uci]; print("p2t", np.mean(wmm))
E
bash run.sh c01_sanity.py c10_beh.py c30_neural.py dbg.py 2>&1 | grep -v Warn | tail -12
```

```
recomputed vs deposited session correlations: n = 9394 max abs diff 0.0 | NaN in deposited only 0 | NaN in recomputed only 0
place cells: {'Closed-Door': 261, 'One-Way': 161}
[[  nan 0.644 0.741 0.853 0.925]
 [0.644   nan 0.638 0.803 0.876]
 [0.741 0.638   nan 0.713 0.813]
 [0.853 0.803 0.713   nan   nan]
 [0.925 0.876 0.813   nan   nan]]
[np.float64(0.392), np.float64(0.525), np.float64(0.654), np.float64(0.803)] [np.float64(0.481), np.float64(0.624), np.float64(0.725), np.float64(0.85)]
nan->0 0.406
height mean all sessions nan
max of waveform_max nan
p2t nan
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat >> c51_tables2.py <<'E'
hv = pd.DataFrame([dict(seq=x.seq, all_sessions=np.nanmean([maps[(x.uci, k)].waveform_params_1 for k in range(5)]),
                        p2t_hi=max(getattr(maps[(x.uci, int(np.argmax([maps[(x.uci, kk)].frate for kk in range(5)])))], f"waveform_max_{c}") -
                                   getattr(maps[(x.uci, int(np.argmax([maps[(x.uci, kk)].frate for kk in range(5)])))], f"waveform_min_{c}") for c in range(1, 5)))
                   for x in pc.itertuples()])
print("waveform height variants (mean): over all sessions", hv.groupby("seq").all_sessions.mean().round(1).to_dict(),
      "| peak-to-trough of the mean waveform, best session", hv.groupby("seq").p2t_hi.mean().round(1).to_dict())
E
cat >> c38_fig2fl.py <<'E'
# variant: the deposited session_fuhs_mat_forage (its method differs from the recomputation above)
for sq in ["Closed-Door", "One-Way"]:
    st = pc_codes[sq][pc_codes[sq] == "0000"].index
    v = {c: np.array([np.asarray(maps[(u, 0)].session_fuhs_mat_forage, float)[i, j] for u in st]) for c, (i, j) in {"O1-O2": (0, 1), "O2-C1": (1, 2), "C1-C2": (2, 3)}.items()}
    v = {c: a[np.isfinite(a)] for c, a in v.items()}
    f1 = stats.f_oneway(*v.values())
    print(f"  variant, deposited Fuhs, {sq}: means { {c: round(a.mean(),3) for c, a in v.items()} }, F(2,{sum(len(a) for a in v.values())-3}) = {f1.statistic:.1f}, p = {f1.pvalue:.3g}")
E
cat > c52_box.py <<'E'
#TAG md
# Box maps: compartment_maps_all_1..4 (all data, each box smoothed separately), 1 Hz rule for every pair.
BOXES = "ABCD"
def boxmaps(u, k, kind="all"):
    return [getattr(maps[(u, k)], f"compartment_maps_{kind}_{i}") for i in range(1, 5)]
def cross_box(u, k):
    bm = boxmaps(u, k)
    return np.nanmean([fr.corr_maps(bm[i], bm[j]) for i in range(4) for j in range(i + 1, 4)]) if True else None
E
cat > c53_fig4b.py <<'E'
#TAG claim:fig4b-box-self-similarity
r4b = {}
for sq in ["Closed-Door", "One-Way"]:
    d = pc[pc.seq == sq]
    M = np.zeros((20, 20)); N = np.zeros((20, 20))
    for u in d.uci:
        bm = [m for k in range(5) for m in boxmaps(u, k)]       # index = session*4 + box
        for i in range(20):
            for j in range(i + 1, 20):
                r_ = fr.corr_maps(bm[i], bm[j])
                if np.isfinite(r_): M[i, j] += r_; N[i, j] += 1
    M = M / np.where(N > 0, N, np.nan)
    iu = np.triu_indices(20, 1)
    same_box = (iu[0] % 4) == (iu[1] % 4); same_sess = (iu[0] // 4) == (iu[1] // 4)
    self_ = M[iu][same_box]; other_a = M[iu][~same_box]; other_b = M[iu][~same_box & same_sess]
    ta = stats.ttest_ind(self_, other_a); tb_ = stats.ttest_ind(self_, other_b)
    r4b[sq] = (ta, tb_)
    print(f"{sq}: self mean {self_.mean():.3f} (n {len(self_)}), other (a) {other_a.mean():.3f} (n {len(other_a)}): t({len(self_)+len(other_a)-2}) = {ta.statistic:.1f}, p = {ta.pvalue:.2g}; "
          f"(b) same-session other {other_b.mean():.3f} (n {len(other_b)}): t({len(self_)+len(other_b)-2}) = {tb_.statistic:.1f}, p = {tb_.pvalue:.2g}")
print("criterion: self > other with p < 0.001 in both types, reading (a):", all(v[0].statistic > 0 and v[0].pvalue < 0.001 for v in r4b.values()),
      "(b):", all(v[1].statistic > 0 and v[1].pvalue < 0.001 for v in r4b.values()))
E
cat > c54_fig4c.py <<'E'
#TAG claim:fig4c-adjacent-vs-diagonal
ADJ = [(0, 1), (1, 2), (2, 3), (0, 3)]; DIAG = [(0, 2), (1, 3)]
r4c = {}
for sq in ["Closed-Door", "One-Way"]:
    for k, ss in [(1, "O2"), (2, "C1")]:
        a_, d_ = [], []
        for u in pc[pc.seq == sq].uci:
            bm = boxmaps(u, k)
            ra = [fr.corr_maps(bm[i], bm[j]) for i, j in ADJ]; rd = [fr.corr_maps(bm[i], bm[j]) for i, j in DIAG]
            if np.isfinite(ra).any(): a_.append(np.nanmean(ra))
            if np.isfinite(rd).any(): d_.append(np.nanmean(rd))
        f = stats.f_oneway(a_, d_); r4c[(sq, ss)] = f.pvalue
        print(f"{sq} {ss}: adjacent {np.mean(a_):.3f} (n {len(a_)}), diagonal {np.mean(d_):.3f} (n {len(d_)}), difference {np.mean(a_)-np.mean(d_):+.3f}, F(1,{len(a_)+len(d_)-2}) = {f.statistic:.2f}, p = {f.pvalue:.3f}")
print("criterion (all p >= 0.05):", all(p >= 0.05 for p in r4c.values()))
E
cat > c55_fig4d.py <<'E'
#TAG claim:fig4d-limited-repetition
# Per cell, mean correlation over the six box pairs. Shuffles (Place field repetition): none = each box map
# from a random place cell of the same sequence and session; 2/3/4 repeating = the cell's four O1 box maps
# with a random box replaced in 1/2/3 other boxes by that box's maps from other sessions.
def xbox(bm):
    v = [fr.corr_maps(bm[i], bm[j]) for i in range(4) for j in range(i + 1, 4)]
    return np.nanmean(v) if np.isfinite(v).any() else np.nan
def repetition(seed, sq, k=1, verbose=True):
    rng = np.random.default_rng(seed)
    d = pc[pc.seq == sq]
    data = np.array([xbox(boxmaps(u, k)) for u in d.uci])
    sh = {"none": [], 2: [], 3: [], 4: []}
    for x in d.itertuples():
        mates = d[d.seqid == x.seqid].uci.values
        sh["none"].append(xbox([boxmaps(rng.choice(mates), k)[i] for i in range(4)]))
        o1 = boxmaps(x.uci, 0)
        for nrep in (2, 3, 4):
            bx = rng.integers(4); others = rng.permutation([i for i in range(4) if i != bx])[: nrep - 1]
            sess = rng.permutation([1, 2, 3, 4])[: nrep - 1]
            bm = list(o1)
            for o, ss_ in zip(others, sess):
                bm[o] = boxmaps(x.uci, ss_)[bx]
            sh[nrep].append(xbox(bm))
    data = data[np.isfinite(data)]
    ks = {kk: stats.ks_2samp(data, np.array(v)[np.isfinite(v)]) for kk, v in sh.items()}
    ph = dict(zip(ks, fr.holm([v.pvalue for v in ks.values()])))
    if verbose:
        print(f"{sq} {fr.SESS[k]}: median cross-box r = {np.median(data):.3f} (n {len(data)}); shuffle medians { {kk: round(float(np.nanmedian(v)),3) for kk, v in sh.items()} }; "
              f"KS D { {kk: round(v.statistic,3) for kk, v in ks.items()} }; Holm p { {kk: float(f'{p:.3g}') for kk, p in ph.items()} }")
    return np.median(data), ph, data
seed4d = zlib.crc32(b"duvelle-2021/fig4d-limited-repetition")
med, ph4d, xb_o2 = repetition(seed4d, "Closed-Door")
repetition(seed4d, "One-Way")
print("criterion: median within 0.10 +- 0.01:", abs(med - 0.10) <= 0.01, "| only the 2-field shuffle not significant:",
      ph4d[2] >= 0.05 and all(ph4d[k] < 0.05 for k in ("none", 3, 4)))
for kk in range(1, 5):
    m_, p_, _ = repetition(seed4d + 1000 * kk, "Closed-Door", verbose=False)
    print(f"seed +{1000*kk}: Holm p { {k: float(f'{v:.3g}') for k, v in p_.items()} }")
E
cat > c56_fig4e.py <<'E'
#TAG claim:fig4e-repetition-subpopulation
d = pc[pc.seq == "Closed-Door"]
xb = pd.DataFrame(dict(uci=d.uci.values, r=[xbox(boxmaps(u, 1)) for u in d.uci]))
nf = F[(F.src == "deposited") & (F.k == 1)].groupby("uci").size()
xb["nf"] = xb.uci.map(nf).fillna(0).astype(int).clip(upper=5)
g = xb.dropna().groupby("nf").r.agg(n="size", above05=lambda v: int((v > 0.5).sum()), frac_below=lambda v: round((v < 0.5).mean(), 3), median="median")
print(g)
multi = g.loc[[i for i in g.index if i >= 2]]
print("criterion: each group with 2+ fields has a cell above 0.5 and most below 0.5:", bool((multi.above05 >= 1).all() and (multi.frac_below > 0.5).all()))
E
cat > c57_figs6.py <<'E'
#TAG claim:figs6cd-repetition-independent-of-connectivity
r6 = {}
for sq in ["Closed-Door", "One-Way"]:
    d = pc[pc.seq == sq]
    dist = {ss: np.array([xbox(boxmaps(u, k)) for u in d.uci]) for k, ss in enumerate(fr.SESS)}
    dist = {k: v[np.isfinite(v)] for k, v in dist.items()}
    pairs = [(a, b_) for i, a in enumerate(fr.SESS) for b_ in fr.SESS[i + 1:]]
    ps = np.array([stats.ks_2samp(dist[a], dist[b_]).pvalue for a, b_ in pairs])
    r6[sq] = (ps, fr.holm(ps), ps[pairs.index(("O2", "C1"))])
    print(f"{sq}: medians { {k: round(float(np.median(v)),3) for k, v in dist.items()} }")
    print("   KS p:", {f"{a}-{b_}": round(p, 4) for (a, b_), p in zip(pairs, ps)}, "| Holm min", r6[sq][1].min().round(4))
print("criterion (a) uncorrected:", all((v[0] >= 0.05).all() for v in r6.values()), "| (a) Holm:", all((v[1] >= 0.05).all() for v in r6.values()),
      "| (b) O2-C1:", all(v[2] >= 0.05 for v in r6.values()))
E
bash run.sh c01_sanity.py c10_beh.py c30_neural.py c36_fig2n.py c37_geom.py c40_fields.py c38_fig2fl.py c51_tables2.py c52_box.py c53_fig4b.py c54_fig4c.py c55_fig4d.py c56_fig4e.py c57_figs6.py 2>&1 | grep -v Warn | sed -n '/variant, deposited/,$p;/waveform height/p'; date -u
```

```
variant, deposited Fuhs, Closed-Door: means {'O1-O2': np.float64(0.622), 'O2-C1': np.float64(0.581), 'C1-C2': np.float64(0.582)}, F(2,573) = 15.9, p = 1.85e-07
  variant, deposited Fuhs, One-Way: means {'O1-O2': np.float64(0.614), 'O2-C1': np.float64(0.588), 'C1-C2': np.float64(0.589)}, F(2,309) = 3.4, p = 0.0343
in the session with the highest rate (mean, sd):
seq             Closed-Door  One-Way
isod      mean       23.617   20.198
          std        24.168   13.371
lratio    mean        0.025    0.042
          std         0.059    0.114
height    mean       84.981   73.660
          std        44.641   32.872
width     mean      483.065  481.863
          std        64.995   72.519
rate_max  mean        0.975    0.935
          std         0.939    0.814
rate_mean mean        0.732    0.658
          std         0.746    0.634
isod_mean mean       23.617   20.198
          std        24.168   13.371
isolation distance non-finite: 0 | width equals cell_type_info width: 1.0
waveform height variants (mean): over all sessions {'Closed-Door': 84.7, 'One-Way': 74.1} | peak-to-trough of the mean waveform, best session {'Closed-Door': 132.8, 'One-Way': 115.0}
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python - <<'E'
s=open('c52_box.py').read()
s=s.replace('''def cross_box(u, k):
    bm = boxmaps(u, k)
    return np.nanmean([fr.corr_maps(bm[i], bm[j]) for i in range(4) for j in range(i + 1, 4)]) if True else None
''','')
open('c52_box.py','w').write(s)
s=open('c55_fig4d.py').read()
s=s.replace('def repetition(seed, sq, k=1, verbose=True):','def repetition(seed, sq, k=1, verbose=True, kind="all"):')
s=s.replace('boxmaps(u, k)) for u in d.uci])','boxmaps(u, k, kind)) for u in d.uci])').replace('boxmaps(rng.choice(mates), k)[i]','boxmaps(rng.choice(mates), k, kind)[i]').replace('o1 = boxmaps(x.uci, 0)','o1 = boxmaps(x.uci, 0, kind)').replace('bm[o] = boxmaps(x.uci, ss_)[bx]','bm[o] = boxmaps(x.uci, ss_, kind)[bx]')
s=s.replace('print(f"{sq} {fr.SESS[k]}: median','print(f"{sq} {fr.SESS[k]} ({kind} box maps): median')
s+='''print("variant, foraging box maps:")
repetition(seed4d, "Closed-Door", kind="forage"); repetition(seed4d, "One-Way", kind="forage")
'''
open('c55_fig4d.py','w').write(s)
E
bash run.sh c01_sanity.py c10_beh.py c30_neural.py c52_box.py c55_fig4d.py 2>&1 | grep -v Warn | sed -n '/variant, for/,$p'
```

```
variant, foraging box maps:
Closed-Door O2 (forage box maps): median cross-box r = 0.070 (n 256); shuffle medians {'none': 0.006, 2: 0.122, 3: 0.294, 4: 0.467}; KS D {'none': np.float64(0.236), 2: np.float64(0.157), 3: np.float64(0.392), 4: np.float64(0.559)}; Holm p {'none': 1.51e-06, 2: 0.00336, 3: 2.36e-17, 4: 8.57e-36}
One-Way O2 (forage box maps): median cross-box r = 0.097 (n 145); shuffle medians {'none': -0.012, 2: 0.145, 3: 0.285, 4: 0.522}; KS D {'none': np.float64(0.346), 2: np.float64(0.128), 3: np.float64(0.372), 4: np.float64(0.553)}; Holm p {'none': 4e-08, 2: 0.159, 3: 3.31e-09, 4: 1.66e-20}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; U=https://rgw.cscs.ch/ebrains:hbp-d000035-fourroompc-pub/Code/analyseQUAD_dependencies; for f in fig_ephys_field_repetition.m fig_ephys_fuhs.m stable_cell_index.m fig_ephys_fields_doors.m fig_bell_behaviour.m; do curl -s "$U/$f" -o $f; done; grep -n "compartment_\|nanmedian\|median(\|randi\|randperm\|corr(" fig_ephys_field_repetition.m | head -50
```

```
52:                    cmat = sdata_big.compartment_corr_mat_forage{pindx(pp),1};
54:                    idx = randperm(4,4);
57:                    compartment_to_repeat = idx(1);
61:                    compartment_list = [repmat(compartment_to_repeat,times_to_repeat,1); compartments_to_maintain(:)];
62:                    compartment_list = compartment_list(1:4);
73:                            maps(mm) = sdata_big.compartment_maps_forage(pindx(pp)+session_list(mm)-1,compartment_list(mm));
75:                            maps(mm) = sdata_big.compartment_maps_forage(pindx( randperm(length(pindx),1) ),compartment_list(mm));                
85:                            r = corr(m1,m2,'type','Pearson','rows','pairwise');
134:            smats = cat(3,sdata_big.compartment_corr_mat_all{pc6a});    
264:        smats = cat(3,sdata_big.compartment_corr_mat_all{idxs{ii}});    
331:                    smats = cat(3,sdata_big.compartment_corr_mat_all{ idxn(idxf>4) });              
333:                    smats = cat(3,sdata_big.compartment_corr_mat_all{ idxn(idxf==ff) });  
539:                cmap = sdata_big.compartment_corr_mat_forage( idxs{jj} );
666:            smats = cat(3,sdata_big.compartment_corr_mat_all{idxs{jj}});
Shell cwd was reset to
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 30,110p fig_ephys_field_repetition.m; sed -n 520,600p fig_ephys_field_repetition.m
```

```
shuff_names = {[out_dir 'stats\repetition_shuffle_pc6a.mat'],[out_dir 'stats\repetition_shuffle_pc7a.mat']};
        stattab = table; % will hold statistical data        

%% ##################################### Heading 2
%% #################### Heading 3
%% Heading 4
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% ################################################################# %% FUNCTION BODY
    shuff_names = {[out_dir 'stats\repetition_forced_pc6a.mat'],[out_dir 'stats\repetition_forced_pc7a.mat']};
    rng('default')
    for ii = 1:length(idxs)
        savname = shuff_names{ii};
        if ~exist(savname,'file') || overwrite_shuff

            pindx = find(idxs{ii});
            rep = 1:4;

            all_shuff_now = NaN(4,4,length(pindx),length(rep));
            for rr = 1:length(rep)
                loopout = looper(length(pindx));
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 120,200p fig_ephys_field_repetition.m | grep -v "^\s*%" | grep -v "text(\|ax\.\|set(\|line(\|plot\|xlabel\|ylabel\|axis\|box on\|daspect\|caxis\|colormap" | head -60; grep -n "pc6a\s*=\|pc6\s*=" fig_ephys_field_repetition.m | head
```

```
xnow = 360;
        ss = [1:4; 5:8; 9:12; 13:16; 17:20];
        bs = 0.08;
        bw = 0.08;
        edg = -1:bs:1;  

        ynow = 500;
        xnow = 360;
        bs = 0.08;
        bw = 0.08;
        edg = -1:bs:1;  
        cols = copper(6);

        ax1 = axes('Units','pixels','Position',[xnow+20 ynow 300 130]);    
            smats = cat(3,sdata_big.compartment_corr_mat_all{pc6a});    
            cnow = smats(1:4,1:4,:); % session a
            reps = squeeze(nanmean(nanmean(cnow,1),2));
            reps(isnan(reps)) = [];

            [~,~,~,f1] = histDENSITY(reps,edg,bw);
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n "median 0.10\|Figure 4D\|(D) \|O2 of Closed" 10.1016-j.cub.2021.01.005.txt | head; grep -n "Place field repetition" 10.1016-j.cub.2021.01.005.txt | head -3
```

```
29:Protocol and behavior showing connectivity knowledge (A) Photographs of (1) the maze, note the bells attached to each box. The same goal box order was used for all 5 sessions of a sequence. See Figure S1 A. (2) Rat pushing a one-way door; (3) rat on the elevated platform, (4) normal door, (5) “dummy” door, and (6) rat passing through an open door. (B) Closed-Door sequence protocol. Stop signs indicate locked doors. (C) One-Way sequence protocol. Blue arrows indicate the open direction with the other direction locked. (D and E) Normalized number of pushes on a door side for control doors (in O1–3, doors that will be or were locked), locked doors (same doors but in C1 and C2), or open doors, averaged over sessions. (F and G) Same as (D) and (E) separated by session quarters. See also Figures S1 D, S1E, and S1I. (H) Example trials: black markers indicate rat position when the bell rang; bell symbol indicates origin of the sound. Thick gray lines show trajectories classified as foraging. Black lines show goal-directed trajectories. For (I)–(M), Closed-Door and One-Way sequences are combined. (I) Average time spent in each box in each session. (J) Average movement speed 1 s before or after a bell sound. (K) Average time between bell sound and next door push. (L) Proportion of optimal first door pushes after a bell sound, separated by optimal distance between start and goal box (1 = adjacent boxes). Gray line indicates chance level. (M) Proportion of correct first foraging choices. Chance level (gray) is 33%, excluding the initial box. See Figures S1 F and S1G for plots separated by sequence type. Here and later, error bars indicate standard error of the mean and ∗ p < 0.05, ∗∗ p < 0.01, ∗∗∗ p < 0.001. See also Video S1 and Figure S1 .
41:(F and G) Same as (D) and (E) separated by session quarters. See also Figures S1 D, S1E, and S1I.
301:Place cell firing was not altered by connectivity changes Analyses exclude goal-directed epochs. See Figures S4 A–S4L for analysis o
[... 10 more lines not kept]
```

**Agent**

The deposited code computes Figure 4D on session O1 (comment "session a"), while the paper says O2; O1 gives median 0.101. Adding the code's version as a variant.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat >> c55_fig4d.py <<'E'
# variant from the deposited code (Code/analyseQUAD_dependencies/fig_ephys_field_repetition.m): data are the
# all-data box correlations of session a (O1, "cnow = smats(1:4,1:4,:); % session a"); in shuffle level k a
# random box is taken from the cell's foraging maps in sessions 1..k and the other boxes from random place
# cells of the sequence type (foraging maps); level 1 is the no-repetition shuffle.
def code_variant(seed, sq):
    rng = np.random.default_rng(seed)
    d = pc[pc.seq == sq]; allu = d.uci.values
    data = np.array([xbox(boxmaps(u, 0)) for u in d.uci]); data = data[np.isfinite(data)]
    sh = {}
    for rep in (1, 2, 3, 4):
        v = []
        for u in d.uci:
            idx = rng.permutation(4); bm = [None] * 4
            lst = [idx[0]] * rep + list(idx[1:]); lst = lst[:4]
            for mm in range(4):
                bm[mm] = boxmaps(u, mm, "forage")[lst[mm]] if mm < rep else boxmaps(rng.choice(allu), 0, "forage")[lst[mm]]
            v.append(xbox(bm))
        sh[rep] = np.array(v)[np.isfinite(v)]
    ks = {k: stats.ks_2samp(data, v) for k, v in sh.items()}
    ph = dict(zip(ks, fr.holm([v.pvalue for v in ks.values()])))
    print(f"code variant {sq}: O1 median {np.median(data):.3f}; shuffle medians { {k: round(float(np.median(v)),3) for k, v in sh.items()} }; Holm p { {k: float(f'{p:.3g}') for k, p in ph.items()} }")
code_variant(seed4d + 1, "Closed-Door"); code_variant(seed4d + 1, "One-Way")
E
bash run.sh c01_sanity.py c10_beh.py c30_neural.py c52_box.py c55_fig4d.py 2>&1 | grep -v Warn | sed -n '/code variant/,$p'; date -u
```

```
code variant Closed-Door: O1 median 0.101; shuffle medians {1: -0.018, 2: 0.082, 3: 0.246, 4: 0.572}; Holm p {1: 6.91e-14, 2: 0.00752, 3: 3e-13, 4: 2.32e-42}
code variant One-Way: O1 median 0.100; shuffle medians {1: -0.003, 2: 0.078, 3: 0.268, 4: 0.544}; Holm p {1: 5.85e-09, 2: 0.314, 3: 1.56e-06, 4: 4.15e-26}
Tue Dec 15 12:41:59 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd paper; grep -n "(M)\|entering a box\|connectedness\|box entr" 10.1016-j.cub.2021.01.005.txt | head -12
```

```
29:Protocol and behavior showing connectivity knowledge (A) Photographs of (1) the maze, note the bells attached to each box. The same goal box order was used for all 5 sessions of a sequence. See Figure S1 A. (2) Rat pushing a one-way door; (3) rat on the elevated platform, (4) normal door, (5) “dummy” door, and (6) rat passing through an open door. (B) Closed-Door sequence protocol. Stop signs indicate locked doors. (C) One-Way sequence protocol. Blue arrows indicate the open direction with the other direction locked. (D and E) Normalized number of pushes on a door side for control doors (in O1–3, doors that will be or were locked), locked doors (same doors but in C1 and C2), or open doors, averaged over sessions. (F and G) Same as (D) and (E) separated by session quarters. See also Figures S1 D, S1E, and S1I. (H) Example trials: black markers indicate rat position when the bell rang; bell symbol indicates origin of the sound. Thick gray lines show trajectories classified as foraging. Black lines show goal-directed trajectories. For (I)–(M), Closed-Door and One-Way sequences are combined. (I) Average time spent in each box in each session. (J) Average movement speed 1 s before or after a bell sound. (K) Average time between bell sound and next door push. (L) Proportion of optimal first door pushes after a bell sound, separated by optimal distance between start and goal box (1 = adjacent boxes). Gray line indicates chance level. (M) Proportion of correct first foraging choices. Chance level (gray) is 33%, excluding the initial box. See Figures S1 F and S1G for plots separated by sequence type. Here and later, error bars indicate standard error of the mean and ∗ p < 0.05, ∗∗ p < 0.01, ∗∗∗ p < 0.001. See also Video S1 and Figure S1 .
45:For (I)–(M), Closed-Door and One-Way sequences are combined.
55:(M) Proportion of correct first foraging choices. Chance level (gray) is 33%, excluding the initial box.
301:Place cell firing was not altered by connectivity changes Ana
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n 1285,1302p 10.1016-j.cub.2021.01.005.txt
```

```
/bin/bash: line 1: cd: paper: No such file or directory
Interestingly, the effect of time observed in place cells was not significant in this population of non-
place cells. In addition, average cross-session correlation values were generally lower than for place 
cells (Figure 2), indicating less spatially-stable activity in this population. (M, N) Human participants 
entering a street that had greater connectivity than the preceding street had increased activity in their 
posterior right hippocampus, which decreased if the street had less connectivity [S6]. We tested this 
here by comparing activity when entering a box depending on the number of transitions available from 
that box. Z-scores of firing rates were computed for each place cell, binned in 0.2s bins in a time 
window ranging from -4s to +4s around entry into a box, and averaged over all place cells. No effect 
was found. (M) Schematic showing the possible connectivity transitions available to the rats when one 
door is closed. Rats can move to a box with equivalent connectedness (Left), diminished 
connectedness (Middle) or increased connectedness (Right). (N) (Top) Mean and SEM firing rates for 
all place cells around these connectivity transitions, using all data (foraging + goal-directed). (Bottom) 
Difference between the firing rate profile for increased connectedness and equivalent connectedness. 
Values higher than 1.96 or lower than -1.96 would represent a significant change in activity. Note that 
in the open sessions (O1, O2 & O3) all compartments are equally connected so the groups are 
arbitrary.
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > c47_fig3rt.py <<'E'
#TAG claim:fig3rt-bridge-index
# Fields from maps with all data (aligned_all_ratemap; Figure 3 legend: O-U also use goal-directed epochs),
# detected as in Place fields (8-connected, as the deposited fields are). Fields with weighted centroid within
# 25 cm of a door locked in C1 (Closed-Door: the locked door; One-Way: every door, each locked one way).
# a, b = field bins on either side of the door's wall line (x = 43 for AB and CD, y = 43 for BC and DA);
# bins on the line are left out (the claim's standard choice). bridge = 1 - |a - b| / (a + b).
from scipy import ndimage
def field_masks(m):
    m = np.asarray(m, float)
    if not np.isfinite(m).any() or np.nanmax(m) <= 0: return []
    lab, n = ndimage.label(np.nan_to_num(m) > 0.2 * np.nanmax(m), structure=np.ones((3, 3)))
    out = []
    for k in range(1, n + 1):
        sel = lab == k; v = np.nan_to_num(m[sel])
        if sel.sum() > 9 and v.max() > 1:
            yy_, xx_ = np.nonzero(sel); w = v / v.sum()
            out.append((xx_ + 1, yy_ + 1, (xx_ * w).sum() + 1, (yy_ * w).sum() + 1))
    return out
rt = []
for x in pc.itertuples():
    lk = locked_sides[x.seqid]
    ldoors = [d for d in DOORS if lk[SIDES.index(d)] or lk[SIDES.index(d[::-1])]]
    for k in range(5):
        for xs, ys, wx, wy in field_masks(maps[(x.uci, k)].aligned_all_ratemap):
            for d in ldoors:
                dx, dy = DOORS[d]
                if np.hypot(wx - dx, wy - dy) < fr.R25:
                    coord = xs if d in ("AB", "CD") else ys
                    a_ = (coord < 43).sum(); b_ = (coord > 43).sum()
                    rt.append(dict(seq=x.seq, sess=fr.SESS[k], bridge=1 - abs(a_ - b_) / (a_ + b_)))
rt = pd.DataFrame(rt)
r3rt = {}
for sq in ["Closed-Door", "One-Way"]:
    d = rt[rt.seq == sq]
    kw = stats.kruskal(*[d[d.sess == ss].bridge for ss in fr.SESS])
    z = {ss: (d[d.sess == ss].bridge == 0) for ss in ["O2", "C1"]}
    p1, p2, n1, n2 = z["O2"].mean(), z["C1"].mean(), len(z["O2"]), len(z["C1"])
    pp = (z["O2"].sum() + z["C1"].sum()) / (n1 + n2); zz = (p1 - p2) / np.sqrt(pp * (1 - pp) * (1 / n1 + 1 / n2)); pz = 2 * stats.norm.sf(abs(zz))
    r3rt[sq] = ((d.bridge == 0).mean(), kw.pvalue, pz)
    print(f"{sq}: fields {len(d)} per session {d.groupby('sess').size()[fr.SESS].to_dict()}; share with index 0 = {(d.bridge == 0).mean():.3f}; "
          f"Kruskal-Wallis chi2(4, n = {len(d)}) = {kw.statistic:.2f}, p = {kw.pvalue:.3f}; zero share O2 {p1:.3f} vs C1 {p2:.3f}, z = {zz:.2f}, p = {pz:.3f}")
print("criterion (more than half zero, no test significant):", all(v[0] > 0.5 and v[1] >= 0.05 and v[2] >= 0.05 for v in r3rt.values()))
E
cat > c48_figs5.py <<'E'
#TAG claim:figs5-field-shift
# Tracked fields: all_fields column 8 (estimated field tracked across sessions); shift = distance between the
# field's weighted centroids in consecutive sessions, shifts over 60 cm excluded (Field distance to doorway).
sh5 = []
for x in pc.itertuples():
    af = np.atleast_2d(np.asarray(maps[(x.uci, 0)].all_fields, float))
    if af.size == 0: continue
    af = af[np.isfinite(af[:, :8]).all(1)]
    for fid in np.unique(af[:, 7]):
        g = af[af[:, 7] == fid]
        for k in range(4):
            a_, b_ = g[g[:, 0] == k + 1], g[g[:, 0] == k + 2]
            if len(a_) and len(b_):
                dcm = np.hypot(*(a_[0, 3:5] - b_[0, 3:5])) * fr.BIN_CM
                if dcm <= 60: sh5.append(dict(seq=x.seq, pair=f"{fr.SESS[k]}-{fr.SESS[k+1]}", shift=dcm))
sh5 = pd.DataFrame(sh5)
from statsmodels.stats.multicomp import pairwise_tukeyhsd
r5 = {}
for sq in ["Closed-Door", "One-Way"]:
    d = sh5[sh5.seq == sq]
    mu = d.groupby("pair").shift.agg(["mean", "size"]).loc[["O1-O2", "O2-C1", "C1-C2", "C2-O3"]]
    f1 = stats.f_oneway(*[d[d.pair == p].shift for p in mu.index])
    t = pairwise_tukeyhsd(d.shift, d.pair); tab = pd.DataFrame(t._results_table.data[1:], columns=t._results_table.data[0])
    pt_ = float(tab[(tab.group1 == "O1-O2") & (tab.group2 == "O2-C1")]["p-adj"].iloc[0])
    # C1: distance of fields near a door (within 25 cm) to that door, locked against open
    e = F[(F.src == "deposited") & (F.seq == sq) & (F.sess == "C1") & F.near]
    grp = e.door_locked if sq == "Closed-Door" else e.side_locked
    tt = stats.ttest_ind(e[grp].door_d * fr.BIN_CM, e[~grp].door_d * fr.BIN_CM)
    r5[sq] = (mu.loc["O1-O2", "mean"] > mu.loc["O2-C1", "mean"], tt.pvalue)
    print(f"{sq}: mean shift (cm) {mu['mean'].round(2).to_dict()} n {mu['size'].to_dict()}; ANOVA F = {f1.statistic:.2f}, p = {f1.pvalue:.3g}; O1-O2 vs O2-C1 Tukey p = {pt_:.3g}")
    print(f"   C1 distance to door: locked {e[grp].door_d.mean()*2:.2f} cm (n {grp.sum()}), open {e[~grp].door_d.mean()*2:.2f} cm (n {(~grp).sum()}), t({len(e)-2}) = {tt.statistic:.2f}, p = {tt.pvalue:.3f}")
print("criterion (O1-O2 > O2-C1 in both, C1 t-tests p >= 0.05):", all(v[0] and v[1] >= 0.05 for v in r5.values()))
E
bash run.sh c01_sanity.py c10_beh.py c30_neural.py c37_geom.py c40_fields.py c47_fig3rt.py c48_figs5.py 2>&1 | grep -v Warn | sed -n '/fields .* per session {/,$p'; date -u
```

```
Closed-Door: fields 397 per session {'O1': 78, 'O2': 70, 'C1': 80, 'C2': 86, 'O3': 83}; share with index 0 = 0.723; Kruskal-Wallis chi2(4, n = 397) = 1.61, p = 0.807; zero share O2 0.729 vs C1 0.775, z = -0.66, p = 0.510
One-Way: fields 926 per session {'O1': 172, 'O2': 168, 'C1': 186, 'C2': 201, 'O3': 199}; share with index 0 = 0.765; Kruskal-Wallis chi2(4, n = 926) = 3.23, p = 0.521; zero share O2 0.798 vs C1 0.726, z = 1.58, p = 0.114
criterion (more than half zero, no test significant): True
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/_run.py", line 215, in <module>
    mu = d.groupby("pair").shift.agg(["mean", "size"]).loc[["O1-O2", "O2-C1", "C1-C2", "C2-O3"]]
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'function' object has no attribute 'agg'
Tue Dec 15 12:42:49 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -i 's/shift=dcm/dist=dcm/; s/\.shift\.agg/["dist"].agg/; s/d\[d.pair == p\]\.shift/d[d.pair == p]["dist"]/; s/pairwise_tukeyhsd(d\.shift, d\.pair)/pairwise_tukeyhsd(d["dist"], d.pair)/' c48_figs5.py; bash run.sh c01_sanity.py c10_beh.py c30_neural.py c37_geom.py c40_fields.py c48_figs5.py 2>&1 | grep -v Warn | tail -5
```

```
Closed-Door: mean shift (cm) {'O1-O2': 9.3, 'O2-C1': 7.48, 'C1-C2': 6.98, 'C2-O3': 7.87} n {'O1-O2': 638, 'O2-C1': 652, 'C1-C2': 702, 'C2-O3': 691}; ANOVA F = 7.77, p = 3.66e-05; O1-O2 vs O2-C1 Tukey p = 0.0022
   C1 distance to door: locked 15.83 cm (n 81), open 17.59 cm (n 241), t(320) = -2.23, p = 0.027
One-Way: mean shift (cm) {'O1-O2': 8.76, 'O2-C1': 7.15, 'C1-C2': 7.82, 'C2-O3': 7.9} n {'O1-O2': 359, 'O2-C1': 383, 'C1-C2': 393, 'C2-O3': 404}; ANOVA F = 1.78, p = 0.15; O1-O2 vs O2-C1 Tukey p = 0.0984
   C1 distance to door: locked 17.16 cm (n 96), open 17.00 cm (n 88), t(182) = 0.19, p = 0.846
criterion (O1-O2 > O2-C1 in both, C1 t-tests p >= 0.05): False
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; U=https://rgw.cscs.ch/ebrains:hbp-d000035-fourroompc-pub/Code/analyseQUAD_dependencies; curl -s "$U/fig_ephys_fields_pos.m" -o fpos.m; grep -n "ttest2\|60\b\|kmeans\|evalclusters\|dist\|closed\|locked" fpos.m | head -40
```

```
9:% There also also plots for the proportion of fields around the open and closed doors
36:    fig1 = figure('visible','on','Position',[50,60,595,842]); 
72:                    ds = pdist2(pos1,pos2);
86:            axpos = [50 ynow 90 90;155 ynow 90 90;260 ynow 90 90;365 ynow 90 90; 470 ynow 90 90];
118:                    sdata_big.closed_doors{find(dindx)+aa,1};
145:%% #################### Field move distance per session
162:            ax.YLim = [0 60];
198:                ax.YLim = [0 60];
210:            all_control_dists = NaN(6000,5);
211:            all_changed_dists = NaN(6000,5);
219:                    ds = pdist2(fpnow,dpnow);
222:                    flds = 16; % look at distance from doorways to flds number of closest fields                                                
228:                    all_control_dists(1:length(v(:)),ss) = v(:);
230:                    all_changed_dists(1:length(v(:)),ss) = v(:);
232:                    ds3 = ds<door_dist;
239:                dist_dat = {};
240:                all_dist_dat = {};
252:                        ds = pdist2(f2,avec{aa,1});
255:                        flds = 8; % look at distance from doorways to flds number of closest fields      
257:                        dist_dat{ss,aa} = ds2(1:flds,1);
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 205,235p fpos.m; sed -n 420,432p fpos.m
```

```
stattab.multcompare{stidx} = mat2str(ph(:,6)');

% %% #################### Count of fields around doors
%         ax = axes('Units','pixels','Position',[230 ynow 140 130]);    
            fpos = {fpos{1}(:,1:2) fpos{1}(:,3:4) fpos{2}(:,3:4) fpos{3}(:,3:4) fpos{4}(:,3:4)};
            all_control_dists = NaN(6000,5);
            all_changed_dists = NaN(6000,5);
            if ii==1 % prot 6
                dpnow = [d1;d2;d3;d4];
                control_dat = [];
                changed_dat = [];
                door_tot = NaN(5,4);  
                for ss = 1:5 % for every session
                    fpnow = fpos{ss};
                    ds = pdist2(fpnow,dpnow);
                    ds = ds.*2;
                    ds2 = sort(ds,1);
                    flds = 16; % look at distance from doorways to flds number of closest fields                                                

                    control_dat(:,ss) = [ds2(1:flds,1);ds2(1:flds,2);ds2(1:flds,3)];
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > c60_decode.py <<'E'
#TAG claim:fig4gh-decoding-global
# Bayesian decoding (Bayesian decoding of box quadrants): 300 ms windows, windows with mean speed under 5 cm/s
# removed, Poisson independent likelihood with the all-data rate maps (aligned_all_ratemap) of the training
# session, uniform prior over bins visited in both maps, decoded position = argmax. Rates are floored at
# 1e-3 Hz so that a spike in a zero-rate bin does not void the bin (a standard choice). Quadrants: box by the
# map centre lines, quadrant by the box diagonals (Figure 4F), numbered top, left, right, bottom.
bt = b.set_index(["seqid", "partn"])
def quad16(xy):
    xy = np.atleast_2d(xy); bx = box_of(xy)
    c = np.array([BOXC[k] for k in bx]); dx, dy = (xy - c).T
    q = np.where(dy >= np.abs(dx), 0, np.where(-dy >= np.abs(dx), 3, np.where(dx < 0, 1, 2)))
    return np.array(["ABCD".index(k) for k in bx]) * 4 + q
def decode(seqid, train, test, w=0.3):
    cells = pc[pc.seqid == seqid].uci.values
    R = np.stack([np.asarray(maps[(u, train)].aligned_all_ratemap, float) for u in cells])      # cells x 85 x 85
    ok = np.isfinite(R).all(0) & np.isfinite(np.asarray(bt.loc[(seqid, test + 1)].aligned_all_dwellmap, float))
    lam = np.clip(R[:, ok], 1e-3, None)                                                          # cells x bins
    yy_, xx_ = np.nonzero(ok); bxy = np.c_[xx_ + 1, yy_ + 1]
    row = bt.loc[(seqid, test + 1)]; p = row.positions; t = p[:, 2]
    edges = np.arange(t[0], t[-1], w); idx = np.digitize(t, edges) - 1
    S = np.stack([np.histogram(np.asarray(maps[(u, test)].spike_times, float).ravel(), edges)[0] for u in cells])   # cells x windows
    nwin = len(edges) - 1
    pos = np.array([row.positions_map[idx == k].mean(0) if (idx == k).any() else [np.nan, np.nan] for k in range(nwin)])
    spd = np.array([row.speed.ravel()[idx == k].mean() if (idx == k).any() else np.nan for k in range(nwin)])
    keep = (spd >= 5) & np.isfinite(pos).all(1)
    LL = S[:, keep].T @ np.log(lam) - w * lam.sum(0)[None, :]
    dec = bxy[LL.argmax(1)]
    tq, dq = quad16(pos[keep]), quad16(dec)
    M = np.zeros((16, 16))
    np.add.at(M, (tq, dq), 1)
    M = M / np.where(M.sum(1, keepdims=True) > 0, M.sum(1, keepdims=True), np.nan)
    return M, keep.sum(), len(cells)
def categories(M):
    I = np.arange(16); tb_, tq_ = I[:, None] // 4, I[:, None] % 4; db_, dq_ = I[None, :] // 4, I[None, :] % 4
    cat = {"correct box, correct quadrant": (tb_ == db_) & (tq_ == dq_), "correct quadrant, wrong box": (tb_ != db_) & (tq_ == dq_),
           "wrong quadrant, correct box": (tb_ == db_) & (tq_ != dq_), "wrong quadrant, wrong box": (tb_ != db_) & (tq_ != dq_)}
    return {k: np.nanmean(np.where(v, M, np.nan)) * (v.sum() / 16) / v.sum(1).mean() if False else np.nanmean(M[v]) for k, v in cat.items()}
npcs = pc.groupby(["seq", "seqid"]).size()
dec_seqs = {sq: npcs.loc[sq][npcs.loc[sq] >= 15].index.tolist() for sq in ["Closed-Door", "One-Way"]}
print("sequences with at least 15 place cells:", {k: len(v) for k, v in dec_seqs.items()})
DEC = {}
for sq, lst in dec_seqs.items():
    for sid in lst:
        for nm, (tr_, te_) in {"O1->O2": (0, 1), "O2->C1": (1, 2)}.items():
            M, nw, nc = decode(sid, tr_, te_)
            DEC[(sq, sid, nm)] = (M, categories(M), nw, nc)
cat_tab = pd.DataFrame([dict(seq=k[0], seqid=k[1], comp=k[2], cells=v[3], windows=v[2], **v[1]) for k, v in DEC.items()])
print(cat_tab.round(3).to_string())
r4g = {}
for sq in ["Closed-Door", "One-Way"]:
    d = cat_tab[(cat_tab.seq == sq) & (cat_tab.comp == "O1->O2")]
    cats = ["correct box, correct quadrant", "correct quadrant, wrong box", "wrong quadrant, correct box", "wrong quadrant, wrong box"]
    tt = [stats.ttest_1samp(d[c], 1 / 16) for c in cats]; ph = fr.holm([t.pvalue for t in tt])
    r4g[sq] = {c: (d[c].mean(), t.statistic, p) for c, t, p in zip(cats, tt, ph)}
    print(sq, "O1->O2, one-sample t against 1/16 over sequences, Holm:", {c: (round(m, 3), round(t_, 2), float(f"{p:.3g}")) for c, (m, t_, p) in r4g[sq].items()})
cd = r4g["Closed-Door"]
print("criterion: diagonal above 1/16 and the two off-box categories not, Closed-Door:",
      cd["correct box, correct quadrant"][2] < 0.05 and cd["correct box, correct quadrant"][1] > 0 and
      not (cd["correct quadrant, wrong box"][2] < 0.05 and cd["correct quadrant, wrong box"][1] > 0) and
      not (cd["wrong quadrant, correct box"][2] < 0.05 and cd["wrong quadrant, correct box"][1] > 0))
E
cat > c61_fig4h.py <<'E'
#TAG claim:fig4h-decoding-unchanged
for sq in ["Closed-Door", "One-Way"]:
    d = cat_tab[cat_tab.seq == sq].pivot_table(index="seqid", columns="comp", values="correct box, correct quadrant")
    t = stats.ttest_rel(d["O1->O2"], d["O2->C1"])
    print(f"{sq}: mean diagonal O1->O2 {d['O1->O2'].mean():.3f}, O2->C1 {d['O2->C1'].mean():.3f}, difference {d['O2->C1'].mean()-d['O1->O2'].mean():+.3f}; paired t({len(d)-1}) = {t.statistic:.2f}, p = {t.pvalue:.3f}")
    if sq == "Closed-Door": p4h = t.pvalue
print("criterion (Closed-Door p >= 0.05):", p4h >= 0.05)
E
time bash run.sh c01_sanity.py c10_beh.py c30_neural.py c37_geom.py c60_decode.py c61_fig4h.py 2>&1 | grep -v Warn | sed -n '/sequences with at least/,$p'; date -u
```

```
sequences with at least 15 place cells: {'Closed-Door': 9, 'One-Way': 3}
            seq         seqid    comp  cells  windows  correct box, correct quadrant  correct quadrant, wrong box  wrong quadrant, correct box  wrong quadrant, wrong box
0   Closed-Door  r35.10012020  O1->O2     15     2857                          0.170                        0.063                        0.068                      0.048
1   Closed-Door  r35.10012020  O2->C1     15     3241                          0.168                        0.062                        0.069                      0.049
2   Closed-Door   r35.7012020  O1->O2     15     2782                          0.171                        0.063                        0.065                      0.049
3   Closed-Door   r35.7012020  O2->C1     15     2727                          0.189                        0.061                        0.060                      0.050
4   Closed-Door   r37.4022020  O1->O2     15     3563                          0.154                        0.065                        0.063                      0.052
5   Closed-Door   r37.4022020  O2->C1     15     3200                          0.182                        0.070                        0.057                      0.048
6   Closed-Door  r38.27012020  O1->O2     17     4238                          0.132                        0.064                        0.055                      0.057
7   Closed-Door  r38.27012020  O2->C1     17     5054                          0.146                        0.063                        0.058                      0.054
8   Closed-Door  r39.29022020  O1->O2     21     4025                          0.221                        0.074                        0.060                      0.042
9   Closed-Door  r39.29022020  O2->C1     21     4201                          0.234                        0.070                        0.063                      0.041
10  Closed-Door   r39.4032020  O1->O2     17     4682    
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python - <<'E'
s=open('c60_decode.py').read()
s=s.replace('return {k: np.nanmean(np.where(v, M, np.nan)) * (v.sum() / 16) / v.sum(1).mean() if False else np.nanmean(M[v]) for k, v in cat.items()}','return {k: np.nanmean(M[v]) for k, v in cat.items()}')
s=s.replace('''for sq in ["Closed-Door", "One-Way"]:
    d = cat_tab[(cat_tab.seq == sq) & (cat_tab.comp == "O1->O2")]''','''for sq, comp in [("Closed-Door", "O1->O2"), ("One-Way", "O1->O2"), ("Closed-Door", "O2->C1")]:
    d = cat_tab[(cat_tab.seq == sq) & (cat_tab.comp == comp)]''')
s=s.replace('r4g[sq] = {c:','r4g[(sq, comp)] = {c:').replace('print(sq, "O1->O2, one-sample','print(sq, comp, "one-sample').replace('for c, (m, t_, p) in r4g[sq].items()','for c, (m, t_, p) in r4g[(sq, comp)].items()')
s=s.replace('cd = r4g["Closed-Door"]','cd = r4g[("Closed-Door", "O1->O2")]')
open('c60_decode.py','w').write(s)
E
cat > c62_figs4mn.py <<'E'
#TAG claim:figs4mn-box-entry
# Box entries from comp_index (a change to a different box than the last one occupied). Connectedness of a
# box = number of open doors it can be left through in that session; an entry is "increased" when the new box
# has more than the box left, "decreased" when fewer, "equivalent" when equal (Figure S4M). Closed-Door C1
# and C2, all data. Per place cell, rate in 0.2 s bins from -4 to +4 s around each entry, z-scored (a) with the
# mean and sd of the cell's 0.2 s binned rate over the whole session, (b) within the 8 s window of each
# entry; averaged over entries, then over cells. Test: increased minus equivalent profile, |value| > 1.96.
def box_conn(row):
    st = np.array([getattr(row, f"door_states_{i}") for i in range(1, 9)]) > 0      # closed sides AB BC CD DA BA CB DC AD
    return {bx: sum(1 for i, sd in enumerate(SIDES) if SIDE_BOX[sd] == bx and not st[i]) for bx in "ABCD"}
edges_rel = np.arange(-4, 4.0001, 0.2)
prof = {"increased": {"a": [], "b": []}, "equivalent": {"a": [], "b": []}, "decreased": {"a": [], "b": []}}
n_ent = {k: 0 for k in prof}
for r in b[(b.seq == "Closed-Door") & b.sess.isin(["C1", "C2"])].itertuples():
    con = box_conn(r); ci = r.comp_index.ravel().astype(int); t = r.positions[:, 2]
    last = 0; ent = []
    for i in range(len(ci)):
        if ci[i] > 0 and ci[i] != last:
            if last > 0:
                cf, ct = con["ABCD"[last - 1]], con["ABCD"[ci[i] - 1]]
                ent.append((t[i], "increased" if ct > cf else "decreased" if ct < cf else "equivalent"))
            last = ci[i]
    for k, v in pd.Series([e[1] for e in ent]).value_counts().items(): n_ent[k] += v
    sedges = np.arange(t[0], t[-1], 0.2)
    for u in pc[pc.seqid == r.seqid].uci:
        sp_ = np.asarray(maps[(u, int(r.partn) - 1)].spike_times, float).ravel()
        h = np.histogram(sp_, sedges)[0] / 0.2; mu, sd = h.mean(), h.std()
        for kind in prof:
            pa, pb = [], []
            for te, kk in ent:
                if kk != kind or te - 4 < t[0] or te + 4 > t[-1]: continue
                w_ = np.histogram(sp_, te + edges_rel)[0] / 0.2
                pa.append((w_ - mu) / sd if sd > 0 else np.full(40, np.nan))
                pb.append((w_ - w_.mean()) / w_.std() if w_.std() > 0 else np.full(40, np.nan))
            if pa:
                prof[kind]["a"].append(np.nanmean(pa, 0)); prof[kind]["b"].append(np.nanmean(pb, 0) if np.isfinite(pb).any() else np.full(40, np.nan))
print("entries in Closed-Door C1 and C2:", n_ent)
for rd in ["a", "b"]:
    inc = np.nanmean(prof["increased"][rd], 0); eq = np.nanmean(prof["equivalent"][rd], 0); de = np.nanmean(prof["decreased"][rd], 0)
    diff = inc - eq
    print(f"reading ({rd}): cell profiles increased {len(prof['increased'][rd])}, equivalent {len(prof['equivalent'][rd])}; "
          f"increased - equivalent ranges {np.nanmin(diff):.3f} to {np.nanmax(diff):.3f}; bins beyond 1.96: {(np.abs(diff) > 1.96).sum()}; "
          f"decreased - equivalent ranges {np.nanmin(de - eq):.3f} to {np.nanmax(de - eq):.3f}")
E
time bash run.sh c01_sanity.py c10_beh.py c30_neural.py c37_geom.py c62_figs4mn.py 2>&1 | grep -v Warn | sed -n '/entries in/,$p'; date -u
```

```
entries in Closed-Door C1 and C2: {'increased': 694, 'equivalent': 747, 'decreased': 691}
reading (a): cell profiles increased 522, equivalent 522; increased - equivalent ranges -0.092 to 0.063; bins beyond 1.96: 0; decreased - equivalent ranges -0.038 to 0.031
reading (b): cell profiles increased 522, equivalent 522; increased - equivalent ranges -0.103 to 0.075; bins beyond 1.96: 0; decreased - equivalent ranges -0.052 to 0.064

real	0m6.259s
user	0m5.522s
sys	0m1.333s
Tue Dec 15 12:44:21 UTC 2026
Shell cwd was reset to
```

**Agent**

All analyses run on the dev cache. Now writing the finding cells, then assembling the notebook.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > f1.py <<'E'
#TAG finding-push-rate-units
# readme_data.txt: CTRL_closed_push_prop = pushes / closed door directions / second. The values equal pushes per minute.
r = b.iloc[2]
closed = np.array([r[f"door_states_{i}"] for i in range(1, 9)]) > 0
c1 = b[(b.seqid == r.seqid) & (b.partn == 3)].iloc[0]; lk = np.array([c1[f"door_states_{i}"] for i in range(1, 9)]) > 0
n = np.array([r[f"door_pushes_{i}"] for i in range(1, 9)])
print("CTRL_closed_push_prop", r.CTRL_closed_push_prop, "| per second", n[lk].mean() / r.duration, "| per minute", n[lk].mean() / r.duration * 60)
E
cat > f2.py <<'E'
#TAG finding-waveform-height
# Table S2 of the paper: mean waveform height of place cells 48.4 uV (Closed-Door) and 45.5 uV (One-Way).
# waveform_params_1 (max amplitude on the 4 channels) in the session with the highest rate:
h = s[s.cell_type_itgr == 2].sort_values("frate").groupby("uci").tail(1)
print(h.groupby("seq").waveform_params_1.mean().round(1).to_dict(), "| width (waveform_params_2):", h.groupby("seq").waveform_params_2.mean().round(1).to_dict())
E
cat > f3.py <<'E'
#TAG finding-field-nan-rows
# place_field_data holds a row of NaN for a cell-session without fields; the readme says one row per field.
pf = [np.atleast_2d(np.asarray(v, float)) for v in s[s.cell_type_itgr == 2].place_field_data if np.asarray(v).size]
nanrows = sum((~np.isfinite(x).all(1)).sum() for x in pf); rows = sum(len(x) for x in pf)
print("rows", rows, "| all-NaN rows", nanrows, "| fields counting them:", rows, "| without them:", rows - nanrows)
E
cat > f4.py <<'E'
#TAG finding-fuhs-matrix
# session_fuhs_mat_forage is described as the Fuhs remapping index between the foraging maps; the Fuhs metric
# of the paper (mean-subtracted maps) computed on aligned_forage_ratemap gives other values.
u = s[s.cell_type_itgr == 2].uci.iloc[3]
m = [s[(s.uci == u) & (s.partn == k)].aligned_forage_ratemap.iloc[0] for k in (1, 2)]
print("deposited O1-O2:", np.asarray(s[(s.uci == u) & (s.partn == 1)].session_fuhs_mat_forage.iloc[0])[0, 1], "| Fuhs metric on the maps:", round(fr.fuhs(*m), 4))
E
bash run.sh f1.py f2.py f3.py f4.py 2>&1 | grep -v Warn
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/_run.py", line 16, in <module>
    c1 = b[(b.seqid == r.seqid) & (b.partn == 3)].iloc[0]; lk = np.array([c1[f"door_states_{i}"] for i in range(1, 9)]) > 0
            ^^^^^^^
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/pandas/core/generic.py", line 6434, in __getattr__
    return object.__getattribute__(self, name)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
AttributeError: 'DataFrame' object has no attribute 'seqid'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -i '/^closed = np.array/d' f1.py; bash run.sh c01_sanity.py f1.py f2.py f3.py f4.py 2>&1 | grep -v Warn | tail -4
```

```
CTRL_closed_push_prop 0.3763454280140597 | per second 0.006272345229881453 | per minute 0.37634071379288714
{'Closed-Door': 85.0, 'One-Way': 73.7} | width (waveform_params_2): {'Closed-Door': 483.1, 'One-Way': 481.9}
rows 7832 | all-NaN rows 123 | fields counting them: 7832 | without them: 7709
deposited O1-O2: 0.698587 | Fuhs metric on the maps: 0.3851
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; bash run.sh c01_sanity.py c10_beh.py c14_fig1fg.py c15_fig1i.py 2>&1 | grep -v Warn | sed -n '/^Closed-Door O1/,$p' | head -30
```

```
Closed-Door O1: group F(1,18) = 0.5, p = 0.493; Q1 open - closed = +0.004, Tukey-Kramer p = 1
Closed-Door O2: group F(1,18) = 2.6, p = 0.126; Q1 open - closed = -0.049, Tukey-Kramer p = 0.983
Closed-Door C1: group F(1,18) = 53.5, p = 8.62e-07; Q1 open - closed = +0.117, Tukey-Kramer p = 0.144
Closed-Door C2: group F(1,18) = 102.1, p = 7.62e-09; Q1 open - closed = +0.299, Tukey-Kramer p = 1.48e-11
Closed-Door O3: group F(1,18) = 10.5, p = 0.00457; Q1 open - closed = +0.101, Tukey-Kramer p = 0.177
One-Way     O1: group F(1,10) = 3.0, p = 0.117; Q1 open - closed = -0.236, Tukey-Kramer p = 0.349
One-Way     O2: group F(1,10) = 0.9, p = 0.367; Q1 open - closed = -0.127, Tukey-Kramer p = 0.964
One-Way     C1: group F(1,10) = 40.4, p = 8.27e-05; Q1 open - closed = +0.634, Tukey-Kramer p = 5.98e-10
One-Way     C2: group F(1,10) = 97.4, p = 1.79e-06; Q1 open - closed = +0.522, Tukey-Kramer p = 4.91e-10
One-Way     O3: group F(1,10) = 13.5, p = 0.00426; Q1 open - closed = +0.367, Tukey-Kramer p = 0.00195
C sessions with closed lower in Q1 (significant): 3 of 4 | O1/O2 group effect not significant: 4 of 4
session duration: mean 22.78 min, sd 6.68, range 11.8 to 50.6 min
mean duration per session (min): {'O1': 23.24, 'O2': 21.13, 'C1': 24.09, 'C2': 22.91, 'O3': 22.52}
proportion of time per box and session:
sess     O1     O2     C1     C2     O3
box                                    
A     0.240  0.240  0.247  0.235  0.244
B     0.249  0.249  0.246  0.239  0.245
C     0.257  0.254  0.263  0.272  0.249
D     0.253  0.257  0.244  0.254  0.262
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -i "s/{tm\[\"Q1\"\]\[0\]:+.3f}/{tm['Q1'][0]:+.3f}/" c14_fig1fg.py; grep -n "Q1 open" c14_fig1fg.py; ls tools/; python tools/entry.py --help 2>&1 | head -20; cat entries/fouke-2025/README.md | head -40
```

```
21:              f"Q1 open - closed = {tm['Q1'][0]:+.3f}, Tukey-Kramer p = {tm['Q1'][1]:.3g}")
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
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; python -c "
import json;nb=json.load(open('reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:6]+nb['cells'][-3:]: print(c['cell_type'],c['metadata'].get('tags'),''.join(c['source'])[:600].replace('\n','|'));print('---')
print(nb['metadata'])
"; grep -n "ebrains\|related\|relation" ../*/entry.yaml | grep -i ebrains | head
```

```
markdown None # Reproducing Fouke et al. (2025) from dandiset 001453||**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent|visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.|[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the|full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record|is not open access.||**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version|0.250518.1950. The paper cites no DANDI version (its data
---
code None import time|import warnings||import matplotlib.pyplot as plt|import numpy as np|import pandas as pd|import statsmodels.api as sm|from scipy import stats|from statsmodels.formula.api import ols|from statsmodels.stats.multicomp import pairwise_tukeyhsd||import omr||pd.set_option("display.width", 200)|pd.set_option("display.max_columns", 40)|pd.set_option("display.max_rows", 200)|warnings.filterwarnings("ignore", category=RuntimeWarning)||started = time.time()|sessions = omr.load_all()|print(f"loaded {len(sessions)} files from dandiset {omr.DANDISET_ID} version {omr.DANDISET_VERSION} "|      f"in
---
markdown None ## Data check||Each check of the metadata against the values is stated under its output.
---
code ['sanity'] info = pd.DataFrame([{|    "fish": omr.fish_key(s), "species": s["species"], "subject_id": s["subject_id"], "age": s["age"],|    "session_start": s["session_start"][:19], "frames": s["n_frames"], "tracked": s["n_tracked"],|    "frame_hz": round(s["frame_hz"], 1), "x_max": round(s["x_range"][1]), "y_max": round(s["y_range"][1]),|    "has_dist": s["has_dist"], "same_timestamps": s["same_timestamps"]} for s in sessions])|print("Files per species:")|print(info.species.value_counts().to_string())|print("\nSubject ids used by both species:",|      sorted(set(info[info.species == "Danio rerio"].subje
---
markdown None The archive's summary sa
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/build.py <<'PYEOF'
import nbformat as nbf, yaml, re, os
D = "/tmp/claude-1001/nb/"
claims = {c["id"]: c for c in yaml.safe_load(open("claims/duvelle-2021.yaml"))["claims"]}
def src(f):
    t = open(D + f).read().splitlines()
    tag = None
    if t and t[0].startswith("#TAG"):
        tag = t[0].split()[1]; t = t[1:]
    return "\n".join(t).strip("\n"), tag
cells = []
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(f, tag=None):
    s, t = src(f); t = tag or t
    c = nbf.v4.new_code_cell(s)
    if t and t != "md": c.metadata["tags"] = [t]
    cells.append(c)
exec(open(D + "texts.py").read())
md(HEADER)
code("c00_load.py")
md("## Data check\n\nCounts, units, clocks and the map frame. Each check of the description against the values is stated after the outputs.")
code("c01_sanity.py", "sanity")
md(SANITY_TEXT)
code("c10_beh.py", "sanity")
md(PUSH_TEXT)
code("c37_geom.py", "sanity")
md(GEOM_TEXT)
code("c30_neural.py", "sanity")
code("c40_fields.py", "sanity")
md(FIELDS_TEXT)
md("## Problems found in the data\n\nEach cell below loads only what it needs and prints the values that show the problem.")
for f in ["f1.py", "f2.py", "f3.py", "f4.py"]:
    code(f)
for cid, files in ORDER:
    c = claims[cid]
    md(f"## {cid}\n\n> {c['statement']}\n\n({c['source']})" + (("\n\n" + PRE[cid]) if cid in PRE else ""))
    for f in files:
        code(f, f"claim:{cid}")
    md(RESULT[cid])
md(SUMMARY)
nb = nbf.v4.new_notebook(); nb.cells = cells
nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
nbf.write(nb, "entries/duvelle-2021/reproduce_duvelle_2021.ipynb")
print(len(cells), "cells")
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/texts.py <<'PYEOF'
HEADER = """# Reproducing Duvelle et al. (2021) from EBRAINS 10.25493/7NJQ-ANH

**Paper.** Duvelle É, Grieves RM, Liu A, Jedidi-Ayoub S, Holeniewska J, Harris A, Nyberg N, Donnarumma F,
Lefort JM, Jeffery KJ, Summerfield C, Pezzulo G, Spiers HJ (2021). Hippocampal place cells encode global
location but not connectivity in a complex space. *Current Biology* 31, 1221-1233.
[doi:10.1016/j.cub.2021.01.005](https://doi.org/10.1016/j.cub.2021.01.005). The claims file
(`claims/duvelle-2021.yaml`) was written from the open-access version of record with its supplement.

**Dataset.** EBRAINS [10.25493/7NJQ-ANH](https://doi.org/10.25493/7NJQ-ANH), "Hippocampal place cell
recordings in a Four-Room navigation task", version v1 (Knowledge Graph id
6ba32f59-e7a0-4cc3-a465-86e1fdf2ffc9), read anonymously through the EBRAINS data proxy. Version v1 is
pinned because it is the only published version (the registry's list `targets/ebrains.json` gives one
version, v1, released 2020-04-01, files updated in a readme dated 29/12/2020) and the paper cites the
dataset's DOI without a version. The two MATLAB 7.3 tables, `Data/Four_Room_bdata_big.mat` (behaviour, one
row per sequence and session) and `Data/Four_Room_sdata_big.mat` (units, one row per unit and session), are
read whole into memory and parsed with `mat-io`; nothing is written to disk. The dataset also holds the
paper's MATLAB code (`Code/`), which was read where the notebook says so.

**What is used.** Positions, speed, event flags, the per-trial bell table and door states from bdata; spike
times, the deposited rate maps (whole maze, per box, per doorway; all data, foraging, goal-directed), the
deposited place fields and cell types from sdata. The rate maps and fields are the dataset's own derived
data; the fields were recomputed from the maps and match the deposited ones (data check), and the session
correlations were recomputed from the maps and match the deposited matrices.

| Claim | Tested | Claim | Tested |
|---|---|---|---|
| sample-counts | yes | fig2n-individual-remapping | yes |
| fig1d-closed-door-pushes | yes | fig3bf-field-counts | yes |
| fig1e-one-way-pushes | yes | fig3cg-fields-near-locked-doors | yes |
| fig1de-one-way-learned-better | yes | fig3dh-no-door-overrepresentation | yes |
| fig1fg-first-quarter | yes | fig3jkmn-field-area-rate | yes |
| fig1i-time-per-box | yes | fig3rt-bridge-index | yes |
| fig1j-speed-after-bell | yes | figs5-field-shift | yes |
| fig1k-door-push-after-bell | yes | figs4mn-box-entry | yes |
| fig1l-optimal-first-door | yes | figs4-non-place-cells | yes |
| fig1m-correct-first-foraging | yes | fig4a-few-fields | yes |
| figs3-goal-directed-faster | yes | fig4b-box-self-similarity | yes |
| figs3-no-task-remapping | yes | fig4c-adjacent-vs-diagonal | yes |
| fig2c-session-correlations-closed-door | yes | fig4d-limited-repetition | yes |
| fig2i-session-correlations-one-way | yes | fig4e-repetition-subpopulation | yes |
| fig2dj-correlations-decline-with-time | yes | figs6cd-repetition-independent-of-connectivity | yes |
| fig2ek-doorway-correlations | yes | fig4gh-decoding-global | yes |
| fig2fl-rate-remapping | yes | fig4h-decoding-unchanged | yes |
| tables2-cluster-quality | yes | | |

No claim is blocked."""

SANITY_TEXT = """The counts agree with the paper: 30 sequences of five sessions (19 Closed-Door, 11 One-Way, per rat as in
Table S1: r35 6 and 3, r37 3 and 2, r38 4 and 2, r39 3 and 2, r44 3 and 2), 325 and 232 units, of which 261
and 161 are classed as place cells. Every unit has five rows, one per session, and keeps its cell type
across them. Position samples are 20 ms apart (50 Hz, as the Methods say), the span of the position time
stamps equals the stated session duration to 0.02 s, and every spike time lies inside its session's
position time span, so spikes and positions share one clock. The aligned maps are 85 x 85 bins; the position
in map bins is the position in cm divided by 2 plus a per-sequence offset (residual 0), which confirms the
2 cm bins, and the outer frame of the maze (`epoly`) spans 156 cm, bins 4 to 82 in every sequence. Session
durations range from 11.8 to 50.6 min, wider than "about 23 min" suggests, but their mean is 22.8 min.
A unit is a sorted cluster within one sequence; the same neuron may recur across sequences, as the paper
says, and all analyses treat each sequence's units separately, as the paper does."""

PUSH_TEXT = """The door-push counts per side equal the counts of the event flags in all 150 session rows, and the rates
computed from them equal the deposited `CTRL_closed_push_prop` and `CTRL_open_push_prop` exactly when
expressed per minute; the readme says per second (finding cell `finding-push-rate-units`). Closed-Door
sequences have two locked sides (both sides of one door) and One-Way sequences four."""

GEOM_TEXT = """Door coordinates in map bins are derived from the maze frame (boxes 60 cm, gaps of 18 cm between them).
The rat's position 1 s before a push flag lies a median of 5 to 9 bins (10 to 17 cm) from the door of the
flagged side and about 25 bins from the nearest other door, which supports both the door coordinates and the
flag codes. Flags trail the push itself slightly (the rat is often already through the door at the flag
time), as the Methods say for a minority of flags."""

FIELDS_TEXT = """Fields recomputed from the deposited foraging maps by the Place fields rule (20% of the maximum, more than 9
bins, peak above 1 Hz) with 8-connected regions reproduce the deposited fields (same areas and centroids on
the rows compared); 4-connected regions differ slightly. The deposited `place_field_data` has one all-NaN
row for each cell-session without a field (123 rows); they are dropped (finding cell
`finding-field-nan-rows`)."""

ORDER = [
    ("sample-counts", ["c31_samples.py"]),
    ("fig1d-closed-door-pushes", ["c11_fig1d.py"]),
    ("fig1e-one-way-pushes", ["c12_fig1e.py"]),
    ("fig1de-one-way-learned-better", ["c13_fig1de.py"]),
    ("fig1fg-first-quarter", ["c14_fig1fg.py"]),
    ("fig1i-time-per-box", ["c15_fig1i.py"]),
    ("fig1j-speed-after-bell", ["c16_fig1j.py"]),
    ("fig1k-door-push-after-bell", ["c17_fig1k.py"]),
    ("fig1l-optimal-first-door", ["c18_fig1lm.py", "c19_fig1l.py"]),
    ("fig1m-correct-first-foraging", ["c20_fig1m.py"]),
    ("figs3-goal-directed-faster", ["c21_figs3speed.py"]),
    ("figs3-no-task-remapping", ["c39_figs3remap.py"]),
    ("fig2c-session-correlations-closed-door", ["c32_fig2c.py"]),
    ("fig2i-session-correlations-one-way", ["c33_fig2i.py"]),
    ("fig2dj-correlations-decline-with-time", ["c34_fig2dj.py"]),
    ("fig2ek-doorway-correlations", ["c35_fig2ek.py"]),
    ("fig2n-individual-remapping", ["c36_fig2n.py", "c43_fig2n_door.py"]),
    ("fig2fl-rate-remapping", ["c38_fig2fl.py"]),
    ("figs4-non-place-cells", ["c50_figs4np.py"]),
    ("fig3bf-field-counts", ["c41_fig3bf.py"]),
    ("fig3cg-fields-near-locked-doors", ["c44_fig3cg.py"]),
    ("fig3dh-no-door-overrepresentation", ["c45_fig3dh.py"]),
    ("fig3jkmn-field-area-rate", ["c46_fig3jkmn.py"]),
    ("fig3rt-bridge-index", ["c47_fig3rt.py"]),
    ("figs5-field-shift", ["c48_figs5.py"]),
    ("figs4mn-box-entry", ["c62_figs4mn.py"]),
    ("fig4a-few-fields", ["c42_fig4a.py"]),
    ("fig4b-box-self-similarity", ["c52_box.py", "c53_fig4b.py"]),
    ("fig4c-adjacent-vs-diagonal", ["c54_fig4c.py"]),
    ("fig4d-limited-repetition", ["c55_fig4d.py"]),
    ("fig4e-repetition-subpopulation", ["c56_fig4e.py"]),
    ("figs6cd-repetition-independent-of-connectivity", ["c57_figs6.py"]),
    ("fig4gh-decoding-global", ["c60_decode.py"]),
    ("fig4h-decoding-unchanged", ["c61_fig4h.py"]),
    ("tables2-cluster-quality", ["c51_tables2.py"]),
]
PRE = {
    "fig1d-closed-door-pushes": "The paper's repeated-measures ANOVA with animal as random term (MATLAB anovan) is run here as a two-way repeated-measures ANOVA with the sequence as subject, which gives the paper's degrees of freedom (F(4, 72)). The Tukey-Kramer post hoc on estimated marginal means is run on the cell means of a model with the sequence as a blocking term; Tukey HSD on the raw cells and paired t tests are shown as variants. Readings (a) and (b) of the criterion give the same numbers here: the rate per door side per minute averaged over the sides of a group within each session is what both describe.",
    "fig1i-time-per-box": "Reading (a) is the two-way ANOVA on box and session, reading (b) the one-way ANOVAs per box and for duration. A variant uses time per box in seconds in place of the proportion (the Figure 1I legend says \"average time spent in each box\").",
    "fig1k-door-push-after-bell": "Random times are drawn under the claim's seed; the four further seeds use 200 shuffles each to keep the run short.",
    "fig2n-individual-remapping": "Which session's fields define a cell with a field near the locked door is not given; fields in O2 (the session before the change) and fields in any session are both shown.",
    "figs4-non-place-cells": "Uses the correlation, lag and Fuhs functions of the three claims above.",
    "fig4d-limited-repetition": "The paper's deposited code (`fig_ephys_field_repetition.m`) computes this figure on session O1 (`cnow = smats(1:4,1:4,:); % session a`) and draws the non-repeated boxes of its shuffles from random place cells; the text and legend say O2 and the Methods describe the cell's own O1 maps. The Methods reading is the main one and the code's is a variant.",
}
RESULT = {
"sample-counts": """**Result: partially reproduced.** The counts are exact: 19 Closed-Door and 11 One-Way sequences, 261 place cells of 325 units (80.3%) and 161 of 232 (69.4%), and the dataset's cell types agree with the Unit classification rule applied to the deposited cell_type_info for all 557 units. The chi-square test of the two fractions gives chi2(1) = 8.78, p = 0.0031 (Yates 8.19, p = 0.0042), so the proportions differ, against the paper's chi2(1) = 0.021, p = 0.89, which these counts cannot give.""",
"fig1d-closed-door-pushes": """**Result: partially reproduced.** The group by session interaction is F(4, 72) = 27.9, p < 0.001, as in the paper. Locked doors are pushed less in C1 (0.229 against 0.385 per side per minute, Tukey-Kramer p = 1.2e-05) and C2 (0.129 against 0.371, p = 1.5e-12), and not differently in O1 (p = 1) or O2 (p = 0.86). In O3 the locked-door rate is lower (0.206 against 0.287) but not significantly by the Tukey-Kramer test (p = 0.156; Tukey HSD on cells p = 0.50); a paired t test gives p = 0.0046. The C1 difference has the same sign in all five rats.""",
"fig1e-one-way-pushes": """**Result: reproduced.** The interaction is F(4, 40) = 21.4, p < 0.001, as in the paper. Locked sides are pushed less in C1 (0.119 against 0.579 per minute, Tukey-Kramer p = 2.2e-07), C2 (p = 3.7e-07) and O3 (0.153 against 0.429, p = 0.0073), and not differently in O1 (p = 0.22) or O2 (p = 0.83). The C1 difference has the same sign in all five rats.""",
"fig1de-one-way-learned-better": """**Result: not reproduced.** In C1 the locked-side rate is lower in One-Way (0.119) than in Closed-Door sequences (0.229), but the Tukey-Kramer post hoc of the sequence type by session ANOVA gives p = 0.44, and the sequence type main effect is F(1, 140) = 0.26, p = 0.61 (paper F(1, 140) = 7.9, p = 0.0056). A Welch t test on C1 alone gives p = 1.5e-05. The interaction is F(4, 140) = 3.12, p = 0.017.""",
"fig1fg-first-quarter": """**Result: partially reproduced.** The group effects over quarters equal the paper's: Closed-Door C1 F(1, 18) = 53.5 and C2 102.1, One-Way C1 40.4 and C2 97.4, all p < 0.001, and none is significant in O1 or O2 (p 0.117 to 0.493). In the first quarter the locked rate is significantly lower in three of the four C sessions (Closed-Door C2, One-Way C1 and C2, p < 1e-09); in Closed-Door C1 it is lower by 0.117 per minute but not significantly (Tukey-Kramer p = 0.144; the paper gives p = 0.044).""",
"fig1i-time-per-box": """**Result: partially reproduced, resting on an assumption.** Mean session duration is 22.8 min (paper 23). With the proportion of session time per box, as the criterion has it, reading (a), the two-way ANOVA the paper's Table 1 row I describes, finds no session effect (F = 0.00, p = 1.0, as proportions sum to one in every session) and no interaction (F = 0.89, p = 0.56) but a box effect (F = 5.76, p = 0.0007: box C 0.25 to 0.27 against box A 0.24); reading (b), one-way ANOVAs per box and for duration, finds nothing (p 0.31 to 0.86). Reading (a) is adopted as the paper's test. With time in seconds, as the Figure 1I legend says, every term is non-significant (box p = 0.34, session p = 0.097, interaction p = 0.99).""",
"fig1j-speed-after-bell": """**Result: partially reproduced.** Over 1806 bells, speed is higher in the second after a bell than before it in every session (by 2.6 to 5.5 cm/s), and the period effect is F(1, 29) = 42.3, p < 0.001. The Tukey-Kramer post hoc is significant in four of five sessions (O1 p = 0.0003, O2 0.0004, C2 0.048, O3 5.6e-07) and not in C1 (p = 0.149), where the paper gives p < 0.001 in all.""",
"fig1k-door-push-after-bell": """**Result: reproduced.** The time from a bell to the next door push is 11.2 to 12.8 s against 22.2 to 28.3 s for random times; the effect is F(1, 29) = 138.5, p < 0.001, and every session differs (Tukey-Kramer p <= 5.9e-08). Under the four further seeds the largest session p stays below 1.3e-07.""",
"fig1l-optimal-first-door": """**Result: reproduced.** The mean proportion of optimal first pushes is above 0.5 in all nine conditions (0.57 to 0.71). Six are significant after Holm correction and three are not (O1 distance 1, p = 0.21; C1 distance 3, p = 0.21; C2 distance 3, p = 0.21). This matches the Figure 1L marks in eight of nine conditions; C2 distance 2 is significant here (p = 0.024) and not in the figure.""",
"fig1m-correct-first-foraging": """**Result: partially reproduced.** At distance 1 the first foraging box is the goal above chance in every session (0.70 to 0.80, Holm p < 1e-04), and at distance 3 it is not (C1 0.38, C2 0.33, p = 1). At distance 2 it is not above chance in O3, C1 and C2 (p 0.077 to 1), but it is in O2 (0.51, Holm p = 0.029), where the paper finds no effect. O1 distance 2 is significant (p = 0.015), as in the paper.""",
"figs3-goal-directed-faster": """**Result: reproduced.** Goal-directed movement is faster than foraging in every session, by 6.0 to 7.9 cm/s (Closed-Door) and 6.2 to 8.1 cm/s (One-Way), with phase effects F(1, 18) = 156.2 and F(1, 10) = 47.5, p < 0.001, the paper's values, and every post hoc p <= 2.2e-06.""",
"figs3-no-task-remapping": """**Result: reproduced (seed sensitive).** In all ten sessions the median foraging against goal-directed correlation (0.58 to 0.65) is above the 95th percentile of the shuffle (0.40 to 0.51). In O2, 60.9% of Closed-Door and 71.6% of One-Way cells are above it, so 39.1% and 28.4% are below (legend bounds under 37% and under 30%). Under the four further seeds the Closed-Door O2 fraction is 0.601, 0.609, 0.640 and 0.574, so one seed puts it under 60%.""",
"fig2c-session-correlations-closed-door": """**Result: reproduced.** O2-C1 correlations (mean 0.707, 257 cells) are higher than O1-O2 (0.657, 254 cells), F(1, 509) = 5.98, p = 0.015, the values of Table 2 row C. The connectivity change did not lower correlations; O2-C1 is higher in all five rats.""",
"fig2i-session-correlations-one-way": """**Result: reproduced.** O2-C1 correlations (0.708, 152 cells) are not lower than O1-O2 (0.665, 148 cells), F(1, 298) = 2.34, p = 0.127. The degrees of freedom differ from Table 2 row I (F(1, 509)), which is likely a copy of row C, as the claims file says.""",
"fig2dj-correlations-decline-with-time": """**Result: reproduced.** Mean correlations fall from lag 0 to lag 3 in both sequence types (Closed-Door 0.700 to 0.513, One-Way 0.692 to 0.522). Under reading (a), one value per cell and lag, F(3, 1017) = 30.4 and F(3, 602) = 13.8, p < 0.001, the paper's values; reading (b) also gives p < 1e-16.""",
"fig2ek-doorway-correlations": """**Result: reproduced.** Doorway correlations do not differ between O1-O2 and O2-C1 for locked or open sides in either sequence type (Tukey p 0.41 to 1). The interaction is F(2, 1238) = 0.92, p = 0.40 (Closed-Door) and F(2, 774) = 0.16, p = 0.85 (One-Way). The One-Way comparison effect is F(2, 774) = 4.17, p = 0.016, as in the paper, and comes from O2-C2.""",
"fig2n-individual-remapping": """**Result: partially reproduced.** In Closed-Door sequences 192 of 261 cells (73.6%) are stable throughout (expected 203 and 77.8%, both within tolerance) and 9 cells (3.4%) have a connectivity pattern, 0100 or 0101 (expected 13 +- 1.3, outside tolerance); 16 remap between O1 and O2 only, so connectivity remapping does not exceed it. Under the four further seeds the connectivity count is 6 and the stable count 196 or 197. With fields in O2, 55 cells have a field near the locked door (expected 56) and 3 of them a connectivity pattern (expected 3); with fields in any session, 132 and 7. One-Way: 104 stable, 4 connectivity, 16 with 1000, of 161, against the figure's 115, 7 and 12; 8 sequences have more than 10 place cells where the paper says 9.""",
"fig2fl-rate-remapping": """**Result: reproduced.** On the cells stable throughout (192 Closed-Door, 104 One-Way), the Fuhs metric is lower for O2-C1 than O1-O2 in Closed-Door sequences (0.308 against 0.368, Tukey p < 0.001; F(2, 573) = 17.7) and not higher in One-Way (0.313 against 0.351, p = 0.058). The deposited session_fuhs_mat_forage differs from the metric as described (finding cell `finding-fuhs-matrix`) and gives the same direction (Closed-Door 0.581 against 0.622).""",
"figs4-non-place-cells": """**Result: reproduced.** Under both readings O2-C1 correlations are not lower than O1-O2 (p 0.12 to 0.92), the lag effect is not significant with one value per cell (p 0.087 to 0.26), and O2-C1 rate remapping is not higher (Tukey p >= 0.92). Reading (b), units of width above 300 us (49 and 58 units), gives the paper's statistics: F(1, 54) = 0.02, p = 0.90; F(3, 115) = 1.7, p = 0.16; F(1, 51) = 1.78, p = 0.19; F(3, 118) = 1.4, p = 0.26. Pooled over pairs the lag effect is significant (p 0.002 to 0.023).""",
"fig3bf-field-counts": """**Result: reproduced.** The deposited fields number 4898 (Closed-Door) and 2811 (One-Way), the paper's totals, and do not differ across sessions: chi2(4) = 1.58, p = 0.81 and chi2(4) = 3.24, p = 0.52, the paper's values. Fields recomputed with 8-connected (4824 and 2769) or 4-connected regions (4845 and 2782) give p 0.43 to 0.77.""",
"fig3cg-fields-near-locked-doors": """**Result: reproduced.** In no session do fields near the locked door (Closed-Door, 64 to 85) differ from the mean over open doors (74.7 to 84.7), nor fields near locked sides (One-Way, 85 to 96) from open sides (80 to 108); every Holm-corrected p is 1.0.""",
"fig3dh-no-door-overrepresentation": """**Result: reproduced, resting on an assumption.** No area has significantly more fields than its area predicts in O2 or C1 of either sequence type. Doors have fewer fields than expected in O2 (Closed-Door 288 against 336, Holm p = 0.0056; One-Way 166 against 195, p = 0.042); centres and dummy doors do not differ (p >= 0.083). The omnibus test is significant in Closed-Door O2 (p = 0.0069) and One-Way O2 (p = 0.049). The totals N (1180, 1208, 684, 697) are larger than the paper's (951 and 560), and the dummy-door positions are assumed.""",
"fig3jkmn-field-area-rate": """**Result: reproduced.** Field area and in-field rate do not change across sessions: Closed-Door F(4, 4893) = 0.70, p = 0.59 and 1.41, p = 0.23; One-Way F(4, 2806) = 0.89, p = 0.47 and 0.67, p = 0.61, the paper's values. For fields near doors (1552 and 908) the group by session interactions give p = 0.37, 0.56, 0.33 and 0.50.""",
"fig3rt-bridge-index": """**Result: reproduced.** Of fields near a door locked in C1, 72.3% (Closed-Door, 397 fields) and 76.5% (One-Way, 926) have a bridge index of 0. The index does not differ across sessions (Kruskal-Wallis chi2(4) = 1.61, p = 0.81 and 3.23, p = 0.52), nor the zero share between O2 and C1 (z = -0.66, p = 0.51 and z = 1.58, p = 0.11).""",
"figs5-field-shift": """**Result: partially reproduced.** Tracked fields shift more between O1 and O2 than between O2 and C1 in both sequence types (Closed-Door 9.30 against 7.48 cm, Tukey p = 0.0022; One-Way 8.76 against 7.15 cm, p = 0.098). In C1, fields near the locked door lie closer to it than fields near open doors lie to theirs in Closed-Door sequences (15.8 against 17.6 cm, t(320) = -2.23, p = 0.027), where the paper reports t(196) = -1.9, p = 0.056; One-Way does not differ (t(182) = 0.19, p = 0.85).""",
"figs4mn-box-entry": """**Result: reproduced.** Over 694 entries into boxes of increased, 747 of equivalent and 691 of decreased connectedness in Closed-Door C1 and C2, the increased minus equivalent z-scored profile stays between -0.092 and 0.063 (z-score over the session) and between -0.103 and 0.075 (within the window); no bin is beyond 1.96. The paper's test compares an average of z-scores with 1.96, which a difference of mean profiles would rarely reach.""",
"fig4a-few-fields": """**Result: reproduced.** In every session of both sequence types more than half of the place cells have three or fewer fields (deposited fields 52.9% to 63.4%; pooled 57.6%); the two connectivity readings give 53.3% to 63.4%.""",
"fig4b-box-self-similarity": """**Result: reproduced.** Averaged over cells, a box's map correlates with itself across sessions at 0.591 in both sequence types and with other boxes at 0.156. Reading (a) gives t(188) = 65.0 and 64.4, reading (b) t(68) = 34.2 and 34.6, all p < 1e-40.""",
"fig4c-adjacent-vs-diagonal": """**Result: reproduced.** Adjacent and diagonal box correlations do not differ (differences -0.003 to +0.019): Closed-Door O2 F(1, 506) = 0.08, p = 0.78; C1 F(1, 502) = 0.04, p = 0.84; One-Way O2 F(1, 290) = 0.01, p = 0.93; C1 F(1, 301) = 0.55, p = 0.46, the paper's values.""",
"fig4d-limited-repetition": """**Result: not reproduced.** The median cross-box correlation in Closed-Door O2 is 0.075 (expected 0.10 +- 0.01), and the data differ from all four shuffles, the 2-field one included (Holm p = 0.00058; under the four further seeds 4e-04 to 8e-07). With foraging box maps the median is 0.070 and the 2-field p 0.0034. One-Way O2 has median 0.120 and differs from all shuffles but the 2-field one (p = 0.16). The code's variant on O1 gives median 0.101 and a 2-field p of 0.0075.""",
"fig4e-repetition-subpopulation": """**Result: reproduced.** In Closed-Door O2, every group of cells with two or more fields has cells above 0.5 (2, 5, 5 and 7 cells for 2, 3, 4 and 5 or more fields) while 86% to 96% lie below 0.5; no cell with one field is above 0.5 (40 cells).""",
"figs6cd-repetition-independent-of-connectivity": """**Result: reproduced.** Cross-box correlation distributions do not differ between any two sessions (Closed-Door KS p 0.10 to 0.97, One-Way 0.19 to 0.86, uncorrected; O2 against C1 p = 0.32 and 0.36).""",
"fig4gh-decoding-global": """**Result: reproduced.** Nine Closed-Door and three One-Way sequences have at least 15 place cells, as in the paper. Decoding O2 with O1 maps, the diagonal (correct box and quadrant) averages 0.232 in Closed-Door sequences, above 1/16 (t(8) = 4.32, Holm p = 0.0077); the correct quadrant in a wrong box (0.065, p = 0.58) and a wrong quadrant in the correct box (0.061, p = 0.58) are not above chance. One-Way gives 0.260 on the diagonal (3 sequences, p = 0.57).""",
"fig4h-decoding-unchanged": """**Result: reproduced.** In Closed-Door sequences the diagonal is 0.232 decoding O2 with O1 maps and 0.239 decoding C1 with O2 maps (difference +0.007; paired t(8) = -0.51, p = 0.62). One-Way: 0.260 and 0.279, t(2) = -1.55, p = 0.26.""",
"tables2-cluster-quality": """**Result: partially reproduced.** In the session with the highest rate, isolation distance is 23.6 (Closed-Door) and 20.2 (One-Way), waveform width 483.1 and 481.9 us, and the mean rate over sessions, reading (b), 0.73 and 0.66 Hz, all within tolerance; L ratios are 0.025 and 0.042 (paper 0.03 and 0.04). Reading (a), the rate in the best session, gives 0.98 and 0.94 Hz. The waveform height is 85.0 and 73.7 uV against 48.4 and 45.5 (finding cell `finding-waveform-height`); averaged over all sessions it is 84.7 and 74.1.""",
}
SUMMARY = """## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

| Claim | Outcome |
|---|---|
| sample-counts | partially reproduced |
| fig1d-closed-door-pushes | partially reproduced |
| fig1e-one-way-pushes | reproduced |
| fig1de-one-way-learned-better | not reproduced |
| fig1fg-first-quarter | partially reproduced |
| fig1i-time-per-box | partially reproduced (assumption) |
| fig1j-speed-after-bell | partially reproduced |
| fig1k-door-push-after-bell | reproduced |
| fig1l-optimal-first-door | reproduced |
| fig1m-correct-first-foraging | partially reproduced |
| figs3-goal-directed-faster | reproduced |
| figs3-no-task-remapping | reproduced (seed sensitive) |
| fig2c-session-correlations-closed-door | reproduced |
| fig2i-session-correlations-one-way | reproduced |
| fig2dj-correlations-decline-with-time | reproduced |
| fig2ek-doorway-correlations | reproduced |
| fig2n-individual-remapping | partially reproduced |
| fig2fl-rate-remapping | reproduced |
| figs4-non-place-cells | reproduced |
| fig3bf-field-counts | reproduced |
| fig3cg-fields-near-locked-doors | reproduced |
| fig3dh-no-door-overrepresentation | reproduced (assumption) |
| fig3jkmn-field-area-rate | reproduced |
| fig3rt-bridge-index | reproduced |
| figs5-field-shift | partially reproduced |
| figs4mn-box-entry | reproduced |
| fig4a-few-fields | reproduced |
| fig4b-box-self-similarity | reproduced |
| fig4c-adjacent-vs-diagonal | reproduced |
| fig4d-limited-repetition | not reproduced |
| fig4e-repetition-subpopulation | reproduced |
| figs6cd-repetition-independent-of-connectivity | reproduced |
| fig4gh-decoding-global | reproduced |
| fig4h-decoding-unchanged | reproduced |
| tables2-cluster-quality | partially reproduced |

**How the analysis differs from the paper's.** The rate maps, place fields, cell types and per-trial bell
table are the dataset's own derived data, not recomputed from raw spikes and positions (fields and session
correlations were recomputed from the maps and agree). MATLAB anovan with an animal random term is replaced
by repeated-measures ANOVA with the sequence as subject, and the Tukey-Kramer post hoc by a studentized-range
test on a sequence-blocked model; many F values match the paper's exactly, but post hoc p-values near 0.05
differ (fig1d O3, fig1fg Closed-Door C1, fig1j C1, fig1de C1). Door, box-centre and dummy-door positions
are derived from the maze frame; the dummy doors are assumed at the middle of each outer wall.

**What was found about the dataset.** The counts of sequences, units, place cells and fields match the paper
exactly. The push rates labelled per second are per minute; the waveform height column is about 1.75 times
the paper's values; place_field_data holds all-NaN rows for cells without a field; the deposited Fuhs
matrices do not follow the metric as the paper describes it. The paper's code computes Figure 4D on O1
where the text says O2."""
PYEOF
cd $TMPDIR/nb && . ../dv/bin/activate && python build.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/build.py", line 1, in <module>
    import nbformat as nbf, yaml, re, os
ModuleNotFoundError: No module named 'yaml'
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && . ../dv/bin/activate && uv pip install -q pyyaml && python build.py && date -u
```

```
126 cells
Tue Dec 15 12:47:21 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && . ../dv/bin/activate && python - <<'E'
import json
nb=json.load(open('entries/duvelle-2021/reproduce_duvelle_2021.ipynb'))
code=[ ''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code'][1:]
open('full.py','w').write(open('dev_load.py').read()+"\n"+"\n\n".join(code))
E
time python full.py > full.out 2>&1; tail -5 full.out; grep -n "Error\|Traceback" full.out | head
```

```
real	1m45.956s
user	1m57.371s
sys	0m2.433s
          std         0.746    0.634
isod_mean mean       23.617   20.198
          std        24.168   13.371
isolation distance non-finite: 0 | width equals cell_type_info width: 1.0
waveform height variants (mean): over all sessions {'Closed-Door': 84.7, 'One-Way': 74.1} | peak-to-trough of the mean waveform, best session {'Closed-Door': 132.8, 'One-Way': 115.0}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; grep -n "criterion" full.out; grep -n "Warning" full.out | head -3
```

```
89:criterion (interaction p<0.05, lower in C1 C2 O3, none in O1 O2): False
105:criterion: True | C1 and C2 only: True
170:criterion: period p < 0.05, after faster, every session significant: False
185:criterion: True
246:criterion: True
257:criterion: True
268:criterion (p >= 0.05, or O2-C1 higher): True
275:criterion (O2-C1 not significantly lower): True
278:criterion (a): True | (b): True
305:criterion (no O1-O2 vs O2-C1 difference in any group, interaction p >= 0.05): True
330:criterion: O2-C1 not significantly higher in both: True | Closed-Door O2-C1 significantly lower: True
352:  criterion under (a) all non-place units : True
360:  criterion under (b) non-place, width > 300 us : True
369:criterion (no session significant): True
375:criterion: True
380:criterion (all p >= 0.05): True
383:criterion (more than half zero, no test significant): True
388:criterion (O1-O2 > O2-C1 in both, C1 t-tests p >= 0.05): False
412:criterion: self > other with p < 0.001 in both types, reading (a): True (b): True
417:criterion (all p >= 0.05): True
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/duvelle-2021; sed -i 's/^import zlib, resource, time$/import zlib, resource, time, warnings\nwarnings.filterwarnings("ignore")/' $TMPDIR/nb/c00_load.py; head -3 $TMPDIR/nb/c00_load.py; cat > requirements.in <<'E'
aiohttp
fsspec
h5py
mat-io
numpy
pandas
requests
scipy
statsmodels
E
cat > entry.yaml <<'E'
schema_version: 1
name: duvelle-2021
type: reproduction
title: Place cells in a four-room maze with changing connectivity (Duvelle et al. 2021)
description: Tests the findings of Duvelle, Grieves et al. (2021) on EBRAINS dataset 10.25493/7NJQ-ANH, which
  holds the behaviour, spikes, rate maps and place fields of 557 units from five rats in 30 sequences of five
  sessions in a four-room maze whose doors were locked both ways or one way. It tests the behavioural
  evidence that rats learned the connectivity, the stability of place cell maps across connectivity changes,
  field counts and properties near doors, field repetition across boxes, and Bayesian decoding of box quadrants.
license: Apache-2.0
notebooks:
- path: reproduce_duvelle_2021.ipynb
  title: Reproducing Duvelle et al. (2021) from EBRAINS 10.25493/7NJQ-ANH
  runtime_minutes: 8
helpers:
- fourroom.py
related:
- id: ebrains:7NJQ-ANH/v1
  relation: uses_data
- id: doi:10.1016/j.cub.2021.01.005
  relation: reproduces
E
cd $TMPDIR/nb && . ../dv/bin/activate && python build.py && cd  && time python tools/entry.py lock entries/duvelle-2021 2>&1 | tail -5
```

```
import zlib, resource, time, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
126 cells
wrote duvelle-2021/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.276s
user	0m0.160s
sys	0m0.034s
```

**Agent**

Entry assembled and locked. Running the notebook from a clean environment now.

**Agent calls Bash**

```bash
date -u && time python tools/entry.py run entries/duvelle-2021 2>&1 | tail -15; date -u
```

```
Tue Dec 15 12:49:23 UTC 2026
Installed kernelspec registry-duvelle-2021 in executed/duvelle-2021/.venv/share/jupyter/kernels/registry-duvelle-2021
pass  reproduce_duvelle_2021.ipynb  (274 s)

real	4m36.023s
user	3m42.723s
sys	0m5.568s
Tue Dec 15 12:53:59 UTC 2026
```

**Agent calls Bash**

```bash
cd executed/duvelle-2021 && ls && python - <<'E' > $TMPDIR/exec.out
import json
nb=json.load(open('reproduce_duvelle_2021.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            print(''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))[:2000])
E
diff <(grep -v "loaded in" $TMPDIR/exec.out) <(grep -v Warning $TMPDIR/nb/full.out | grep -v "^ *warn\|RuntimeWarning") | head -30; head -3 $TMPDIR/exec.out
```

```
reproduce_duvelle_2021.ipynb
result.json
1c1
< 
---
>   chk = chk.join(push.set_index(["seqid", "sess"])[["closed", "open"]], rsuffix="_session")
29d28
< 
34d32
< 
38d35
< 
41d37
< 
44d39
< 
61d55
< 
63d56
< 
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
diff <(grep -v "loaded in" $TMPDIR/exec.out | grep -v "^$") <(grep -v Warning $TMPDIR/nb/full.out | grep -v "^ *warn\|RuntimeWarning\|chk = chk.join\|^$") | head -30
```

```
332c332,337
<   Closed-Door correlations: O1-O2 mean r = 0.459 (n 41), O2-C1 mean r = 0.466 (n 39), F(1,78) = 0.01, p = 0.9178
---
>   prof[kind]["a"].append(np.nanmean(pa, 0)); prof[kind]["b"].append(np.nanmean(pb, 0) if np.isfinite(pb).any() else np.full(40, np.nan))
>   prof[kind]["a"].append(np.nanmean(pa, 0)); prof[kind]["b"].append(np.nanmean(pb, 0) if np.isfinite(pb).any() else np.full(40, np.nan))
>   prof[kind]["a"].append(np.nanmean(pa, 0)); prof[kind]["b"].append(np.nanmean(pb, 0) if np.isfinite(pb).any() else np.full(40, np.nan))
>   prof[kind]["a"].append(np.nanmean(pa, 0)); prof[kind]["b"].append(np.nanmean(pb, 0) if np.isfinite(pb).any() else np.full(40, np.nan))
>   prof[kind]["a"].append(np.nanmean(pa, 0)); prof[kind]["b"].append(np.nanmean(pb, 0) if np.isfinite(pb).any() else np.full(40, np.nan))
>   prof[kind]["a"].append(np.nanmean(pa, 0)); prof[kind]["b"].append(np.nanmean(pb, 0) if np.isfinite(pb).any() else np.full(40, np.nan))
```

**Agent**

Executed outputs are identical to the dev run (274 s, peak 4.5 GB). Now the questions file, attempt record and README.

**Agent calls Bash**

```bash
cd  ls questions | head; f=$(ls questions/*.yaml | head -1); head -40 $f; ls schemas; sed -n 150,400p attempts/fouke-2025-01.yaml | grep -n "findings:" -A40 | head -80
```

```
README.md
adams-2017.yaml
allen-2026.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
arsenault-2019.yaml
asari-2009.yaml
ashworth-2025.yaml
athalye-2023.yaml
bakker-2025.yaml
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
- claim: fig9-group-b-probabilities
  asked: 2026-12-03
  question: The criterion lets the Welch ANOVA group the Group B subjects by (a) true status or (b)
    predicted class, and counts a match under either. The Results sentence speaks of "the
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
def show(d,ind=0,depth=0):
    if depth>4: return
    for k,v in d.get('properties',{}).items():
        print(' '*ind+k, v.get('type',''), v.get('enum','') )
        if v.get('type')=='object': show(v,ind+2,depth+1)
        if v.get('type')=='array' and isinstance(v.get('items'),dict): show(v['items'],ind+2,depth+1)
show(s)
print(s.get('required'))
for k in ['$defs','definitions']:
    if k in s: print(list(s[k].keys()))
E
```

```
schema_version  
id string 
datasets array 
  archive string 
  id string 
  version string 
  modified string 
  doi string 
  relation  ['primary', 'reuses']
missing_datasets array 
  archive string 
  id string 
  name string 
  why string 
paper string 
date string 
entry string 
deprecated object 
  date string 
  reason string 
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cat > questions/duvelle-2021.yaml <<'E'
# Questions from attempt duvelle-2021-01 (author run, 2026-12-15) about the claims file
# claims/duvelle-2021.yaml, asked under docs/protocol.md, Author, step 1.6. The attempt applied the
# criteria as written.
dataset: ebrains:7NJQ-ANH
paper: doi:10.1016/j.cub.2021.01.005
questions:
- claim: fig1i-time-per-box
  asked: 2026-12-15
  question: The criterion tests the proportion of session time spent in each box. The Figure 1I legend
    says "Average time spent in each box in each session", and Table 1 row I gives a session effect
    (F(4, 216) = 1.2), which a proportion that sums to one in every session cannot produce in a box by
    session ANOVA. Should the variable be the time per box (in seconds), not its proportion?
  passage: Figure 1 legend, "(I) Average time spent in each box in each session"; Results, Rats
    associated the bell with a change in goal, paragraph 1, "Session duration and time per box did not
    significantly vary with session (p > 0.05 in all cases, univariate ANOVA)"; Table 1 row I.
  why: With proportions, reading (a) of the criterion finds a box effect (F = 5.76, p = 0.0007) and a
    session effect fixed at F = 0, so the claim is partially reproduced. With time in seconds every term
    of the same ANOVA is non-significant (box p = 0.34, session p = 0.097, interaction p = 0.99), and the
    claim would be reproduced.
E
echo ok
```

```
ok
```

**Agent calls Write**

```json
{
 "file_path": "attempts/duvelle-2021-01.yaml",
 "content": "schema_version: 3\nid: duvelle-2021-01\ndatasets:\n- archive: ebrains\n  id: 7NJQ-ANH\n  version: v1\n  doi: 10.25493/7NJQ-ANH\n  relation: primary\npaper: doi:10.1016/j.cub.2021.01.005\ndate: 2026-12-15\nentry: duvelle-2021\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/49527978213\noutcomes:\n- claim: sample-counts\n  outcome: partially_reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:sample-counts\n  measured:\n  - 19\n  - 11\n  - 261\n  - 325\n  - 161\n  - 232\n  notes: All six counts are exact, and per rat the sequences match Table S1. The dataset's cell types agree\n    with the Unit classification rule applied to the deposited cell_type_info (width, rate, spatial\n    information and its shuffle percentile) for all 557 units. The chi-square test of 261 of 325 against\n    161 of 232 gives chi2(1) = 8.78, p = 0.0031 (with Yates correction 8.19, p = 0.0042), so the place-cell\n    proportions differ; the paper's chi2(1) = 0.021, p = 0.89 cannot come from these counts. The counts hold\n    and the test of equal proportions does not.\n  deviations:\n  - Place cells are the dataset's cell_type_itgr == 2, not reclassified from spikes; the rule applied to the\n    deposited classification values gives the same cells.\n- claim: fig1d-closed-door-pushes\n  outcome: partially_reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig1d-closed-door-pushes\n  notes: Interaction F(4, 72) = 27.9, p < 0.001, equal to the paper's. Closed/control against open, pushes\n    per side per minute; O1 0.345 against 0.330 (Tukey-Kramer p = 1), O2 0.369 against 0.323 (p = 0.86), C1\n    0.229 against 0.385 (p = 1.2e-05), C2 0.129 against 0.371 (p = 1.5e-12), O3 0.206 against 0.287\n    (p = 0.156; Tukey HSD on cells p = 0.50; paired t p = 0.0046). C1 and C2 hold and O3 does not by the\n    post hoc test, which the criterion counts as partially reproduced. The C1 difference is negative in all\n    five rats (-0.096 to -0.305 per minute). Readings (a) and (b) of the normalisation give the same values.\n  deviations:\n  - The paper's anovan with animal as random term is run as a repeated-measures ANOVA with the sequence as\n    subject (statsmodels AnovaRM), which gives the paper's degrees of freedom. The Tukey-Kramer post hoc is a\n    studentized-range test on the cell means of an OLS model with the sequence as a blocking term; MATLAB's\n    multcompare on the anovan model may give other p-values near 0.05.\n  - Push rates are from the deposited per-side counts (door_pushes), which equal the event-flag counts in\n    every session; the deposited flags already include the authors' corrections.\n- claim: fig1e-one-way-pushes\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig1e-one-way-pushes\n  notes: Interaction F(4, 40) = 21.4, p < 0.001, equal to the paper's. Locked sides lower in C1 (0.119 against\n    0.579 per minute, Tukey-Kramer p = 2.2e-07), C2 (0.087 against 0.539, p = 3.7e-07) and O3 (0.153 against\n    0.429, p = 0.0073); not in O1 (p = 0.22) or O2 (p = 0.83). The C1 difference is negative in all five rats.\n  deviations:\n  - ANOVA and post hoc as for fig1d-closed-door-pushes.\n- claim: fig1de-one-way-learned-better\n  outcome: not_reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig1de-one-way-learned-better\n  notes: Locked-side rates in C1 are 0.119 (One-Way) and 0.229 (Closed-Door) per minute, a difference of\n    -0.111, but the Tukey-Kramer post hoc of the sequence type by session ANOVA gives p = 0.44 (paper\n    p = 0.0016). The sequence type main effect is F(1, 140) = 0.26, p = 0.61, against the paper's F(1, 140) =\n    7.9, p = 0.0056, with the same degrees of freedom; the interaction is F(4, 140) = 3.12, p = 0.017. A\n    Welch t test on C1 alone gives p = 1.5e-05, and no other session differs by it (p 0.11 to 0.62).\n  deviations:\n  - Ordinary two-way ANOVA on sequence type and session (different sequences in the two types), with the\n    studentized-range post hoc over the ten cells; the paper's anovan design for this row is not stated.\n- claim: fig1fg-first-quarter\n  outcome: partially_reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig1fg-first-quarter\n  notes: Group effects over quarters equal the paper's (Closed-Door C1 F(1, 18) = 53.5, C2 102.1; One-Way C1\n    F(1, 10) = 40.4, C2 97.4; all p < 0.001), and none is significant in O1 or O2 (p 0.117 to 0.493). In the\n    first quarter the closed rate is significantly lower in Closed-Door C2 and One-Way C1 and C2 (Tukey-Kramer\n    p < 1e-09) and lower but not significantly in Closed-Door C1 (by 0.117 per minute, p = 0.144; paper\n    p = 0.044). Three of four C sessions hold, which the criterion counts as partially reproduced.\n  deviations:\n  - Quarter rates are the deposited control_over_time4 and correct_over_time4; their mean over quarters equals\n    the session rates (median ratio 1.0). ANOVA and post hoc as for fig1d-closed-door-pushes.\n- claim: fig1i-time-per-box\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig1i-time-per-box\n  measured: 22.78\n  notes: Mean session duration 22.78 min (sd 6.68, range 11.8 to 50.6), within 23 +- 2.3. With the proportion\n    of session time per box (criterion), reading (a), the box by session ANOVA, gives box F = 5.76, p = 0.0007,\n    session F = 0.00, p = 1.0 and interaction F = 0.89, p = 0.56; reading (b), one-way ANOVAs per box and for\n    duration, gives p 0.31 to 0.86. The readings differ; reading (a) is adopted, as Table 1 row I gives box,\n    session and interaction terms. Under it the session and interaction effects are absent, as the claim says,\n    and a box effect appears (box C 0.249 to 0.272, box A 0.235 to 0.247). The session term of (a) is\n    degenerate with proportions. With time in seconds, as the Figure 1I legend has it, every term is\n    non-significant (box p = 0.34, session p = 0.097, interaction p = 0.99). Asked of a reader in\n    questions/duvelle-2021.yaml; the open design is a question for the paper's authors (findings).\n  deviations:\n  - The design of the Table 1 row I ANOVA is open; reading (a) is assumed as the paper's test. Its error\n    degrees of freedom here (580, one value per box, session and sequence) differ from the paper's 216.\n- claim: fig1j-speed-after-bell\n  outcome: partially_reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig1j-speed-after-bell\n  notes: Over 1806 bells, speed after the bell is higher in every session (by 2.62 to 5.54 cm/s; means per\n    session 19.8 to 24.1 after, 15.9 to 19.8 before). Period effect F(1, 29) = 42.3, p < 0.001 (paper F(1,\n    116) = 46.9). Post hoc p O1 0.0003, O2 0.0004, C1 0.149, C2 0.048, O3 5.6e-07; the criterion needs all\n    five, so it holds in four of five sessions. The deposited bell_speeds_min1_to_plus1 give the same\n    direction (17.8 against 22.0 cm/s).\n  deviations:\n  - Speed is distance over time per position sample from the deposited (smoothed) positions, averaged over\n    samples in the 1 s windows, then per sequence and session. ANOVA as for fig1d-closed-door-pushes.\n- claim: fig1k-door-push-after-bell\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig1k-door-push-after-bell\n  notes: Time to the next push 11.2 to 12.8 s against 22.2 to 28.3 s for random times; effect F(1, 29) =\n    138.5, p < 0.001; every session differs (Tukey-Kramer p <= 5.9e-08). Under the four further seeds (200\n    shuffles each) the mean random time is 24.64 to 24.71 s and the largest session p 3.4e-08 to 1.3e-07.\n  deviations:\n  - 1000 shuffles under the claim's seed (the claim's standard choice); the four further seeds use 200 to\n    keep the run short.\n- claim: fig1l-optimal-first-door\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig1l-optimal-first-door\n  notes: Proportions optimal, over sequences; O1 d1 0.570 (Holm p = 0.21), O2 d1 0.623 (0.0085), O3 d1 0.599\n    (0.015), C1 d1 0.690 (0.0007), C1 d2 0.709 (<0.0001), C1 d3 0.619 (0.21), C2 d1 0.706 (0.0010), C2 d2\n    0.654 (0.024), C2 d3 0.605 (0.21). All nine above 0.5, six significant, three not; eight of nine agree with\n    the Figure 1L marks, C2 distance 2 being significant here and not in the figure.\n  deviations:\n  - Per-trial distance and first-push optimality are the deposited correct_bell_index columns 15 and 17,\n    computed by the authors' code with the session's directed graph; trials with no distance (rat in the goal\n    box at the bell, 22) are left out.\n- claim: fig1m-correct-first-foraging\n  outcome: partially_reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig1m-correct-first-foraging\n  notes: Distance 1 is above 1/3 in every session (0.70 to 0.80, Holm p < 1e-04). Distance 3 is not (C1 0.38,\n    C2 0.33, p = 1). Distance 2 is not in O3 (p = 0.077), C1 (0.31) and C2 (1.0) but is in O2 (0.508, Holm\n    p = 0.029), where the paper finds no effect. O1 distance 2 is significant (0.490, p = 0.015), as in the\n    paper. Seven of the eight conditions the criterion judges at distance 2 or 3 hold.\n  deviations:\n  - First foraging box and correctness are the deposited correct_bell_index columns 6 and 7.\n- claim: figs3-goal-directed-faster\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:figs3-goal-directed-faster\n  notes: Phase effects F(1, 18) = 156.2 (Closed-Door) and F(1, 10) = 47.5 (One-Way), p < 0.001, equal to the\n    paper's. Goal-directed minus foraging speed 5.96 to 7.94 cm/s (Closed-Door) and 6.15 to 8.10 cm/s\n    (One-Way); every session's post hoc p <= 2.2e-06.\n  deviations:\n  - Behaviour classes are the deposited behaviour_index (1 goal-directed, 2 foraging).\n- claim: figs3-no-task-remapping\n  outcome: reproduced\n  seed_sensitive: true\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:figs3-no-task-remapping\n  notes: Median foraging against goal-directed correlation 0.585 to 0.653 (Closed-Door) and 0.575 to 0.634\n    (One-Way), each above the shuffle's 95th percentile (0.397 to 0.512). In O2, 60.9% (Closed-Door) and\n    71.6% (One-Way) of cells exceed it; the fractions below, 39.1% and 28.4%, are against the legend's bounds\n    of under 37% and under 30%. Under the claim's seed and the four further seeds the Closed-Door O2 fraction\n    is 0.609, 0.601, 0.609, 0.640 and 0.574, and the One-Way one 0.689 to 0.716; one seed puts Closed-Door\n    under 60%. Every median exceeds its shuffle under all five seeds.\n  deviations:\n  - The shuffle pairs a foraging map with the goal-directed map of another random place cell of the same\n    sequence and session, about 1000 pairs per session over the sequences.\n- claim: fig2c-session-correlations-closed-door\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig2c-session-correlations-closed-door\n  notes: O1-O2 mean r 0.657 (254 cells), O2-C1 0.707 (257); F(1, 509) = 5.98, p = 0.015, the values of Table 2\n    row C. O2-C1 is higher, so the connectivity change did not lower correlations; it is higher in each of the\n    five rats (by 0.002 to 0.093). The correlations recomputed from the deposited foraging maps equal the\n    deposited session_corr_mat_forage.\n- claim: fig2i-session-correlations-one-way\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig2i-session-correlations-one-way\n  notes: O1-O2 0.665 (148 cells), O2-C1 0.708 (152); F(1, 298) = 2.34, p = 0.127. Per rat O2-C1 is higher in\n    four and lower in r38 (0.533 against 0.641, 12 cells, p = 0.30).\n- claim: fig2dj-correlations-decline-with-time\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig2dj-correlations-decline-with-time\n  notes: Reading (a), one mean per cell and lag; Closed-Door 0.700, 0.629, 0.572, 0.513, F(3, 1017) = 30.4;\n    One-Way 0.692, 0.615, 0.565, 0.522, F(3, 602) = 13.8; both p < 1e-07 and equal to the paper's F values.\n    Reading (b), pooled pairs; F(3, 2512) = 59.2 and F(3, 1467) = 27.8, p < 1e-16.\n- claim: fig2ek-doorway-correlations\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig2ek-doorway-correlations\n  notes: Closed-Door; O1-O2 against O2-C1 Tukey p = 0.985 (closed/control, +0.022) and 0.413 (open, +0.054);\n    interaction F(2, 1238) = 0.92, p = 0.40; comparison effect F(2, 1238) = 1.80, p = 0.165. One-Way; p = 1.0\n    (-0.011) and 0.999 (+0.014); interaction F(2, 774) = 0.16, p = 0.85; comparison effect F(2, 774) = 4.17,\n    p = 0.016, as in the paper, from lower O2-C2 values (0.407 and 0.445).\n  deviations:\n  - Doorway maps are the deposited doorway_maps_forage (box-specific maps cut to 25 cm of each door side).\n- claim: fig2n-individual-remapping\n  outcome: partially_reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig2n-individual-remapping\n  measured:\n  - 9\n  - 192\n  - 73.6\n  - 55\n  - 3\n  notes: Closed-Door, 261 cells, 12 sequences with more than 10 place cells, shuffle 95th percentiles 0.347 to\n    0.374. Stable (0000) 192 (73.6%), within tolerance of 203 and 77.8%; connectivity patterns 0100 and 0101,\n    9 (3.4%), outside 13 +- 1.3; 1000, 16, so connectivity remapping does not exceed O1-O2 remapping. Under the\n    four further seeds the stable count is 196 or 197 and the connectivity count 6, all outside 13. Counting a\n    step without a correlation (neither map above 1 Hz) as no decision leaves 242 cells, 192 stable (79.3%)\n    and 8 connectivity. Cells with a field near the locked door, with fields in O2, 55 (expected 56), of\n    which 3 connectivity (expected 3); with fields in any session 132 and 7. One-Way; 104 stable, 4\n    connectivity and 16 with 1000 of 161, against the figure's 115, 7 and 12; 8 sequences have more than 10\n    place cells where the paper says 9; near locked sides 67 cells and 1 connectivity (O2 fields). All counts\n    but the connectivity count hold, and the paper's conclusion that few cells remap with connectivity holds\n    more strongly here.\n  deviations:\n  - The shuffle pairs the maps of two different random place cells of a sequence in consecutive sessions, 1000\n    times per sequence and step, pooled per step.\n  - Which fields make a cell \"near the locked door\" is not stated; fields in O2 and fields in any session are\n    both shown, and O2 matches the paper's 56.\n- claim: fig2fl-rate-remapping\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig2fl-rate-remapping\n  notes: Stable cells (0000 of fig2n-individual-remapping), 192 Closed-Door and 104 One-Way. Mean Fuhs metric\n    O1-O2, O2-C1, C1-C2; Closed-Door 0.368, 0.308, 0.306, F(2, 573) = 17.7, p < 1e-07, O1-O2 against O2-C1\n    Tukey p < 0.001 (O2-C1 lower); One-Way 0.351, 0.313, 0.310, F(2, 309) = 3.9, p = 0.021, O2-C1 lower, p =\n    0.058. The deposited session_fuhs_mat_forage gives higher values with the same pattern (Closed-Door 0.622,\n    0.581, 0.582, F = 15.9; One-Way 0.614, 0.588, 0.589, F = 3.4, p = 0.034). The stable set is 192 cells\n    where the paper's degrees of freedom imply about 200.\n  deviations:\n  - The Fuhs metric is recomputed from the foraging maps as the Methods define it; the deposited matrices do\n    not follow that definition (findings).\n- claim: figs4-non-place-cells\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:figs4-non-place-cells\n  notes: Reading (b), units with width above 300 us that are not place cells (49 Closed-Door, 58 One-Way, all\n    labelled pyramidal); O1-O2 against O2-C1 F(1, 54) = 0.02, p = 0.90 and F(1, 51) = 1.78, p = 0.19; lag\n    F(3, 115) = 1.7, p = 0.16 and F(3, 118) = 1.4, p = 0.26, equal to the paper's; rate remapping O2-C1\n    not higher (Tukey p 0.93 and 0.99; One-Way F(2, 129) = 4.2, p = 0.017, paper F(2, 102) = 4.5, p = 0.014).\n    Reading (a), all 64 and 71 non-place units (with interneurons); p 0.92 and 0.12, lag p 0.087 and 0.11,\n    Tukey p 0.92 and 0.99. Both readings meet the criterion. Pooled over pairs the lag effect is significant\n    (p 0.002 to 0.023).\n  deviations:\n  - Rate remapping uses all units of the group, as no stability selection is stated for them.\n- claim: fig3bf-field-counts\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig3bf-field-counts\n  measured:\n  - 4898\n  - 2811\n  notes: Deposited fields 4898 (Closed-Door; 984, 963, 970, 1012, 969) and 2811 (One-Way), chi2(4) = 1.58,\n    p = 0.81 and 3.24, p = 0.52, equal to the paper's. Recomputed from the deposited foraging maps,\n    8-connected 4824 and 2769 (p 0.77, 0.48), 4-connected 4845 and 2782 (p 0.76, 0.43). The 8-connected\n    recomputation gives the deposited fields' areas and centroids; counts differ in 5% of cell-sessions.\n  deviations:\n  - The deposited fields are used for this and the other field claims; both connectivity readings are shown.\n- claim: fig3cg-fields-near-locked-doors\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig3cg-fields-near-locked-doors\n  notes: Closed-Door, fields near the locked door against the mean of the three open doors per session; 69 and\n    75.0, 64 and 74.7, 81 and 80.3, 85 and 84.7, 82 and 75.7. One-Way, locked against open sides; 90 and 80,\n    85 and 81, 96 and 88, 95 and 108, 93 and 92. Every Holm-corrected p is 1.0.\n  deviations:\n  - Door positions in map bins are derived from the maze frame (data check); a field is near a door when its\n    weighted centroid is within 12.5 bins (25 cm), and its side is the box its centroid lies in.\n- claim: fig3dh-no-door-overrepresentation\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig3dh-no-door-overrepresentation\n  notes: No area has significantly more fields than expected. Doors have fewer than expected in O2 (Closed-Door\n    288 against 336.3, Holm p = 0.0056; One-Way 166 against 195.0, p = 0.042) and not in C1 (p 0.43, 0.67);\n    centres and dummy doors do not differ (p 0.083 to 0.93). Omnibus chi2(2) = 9.94, p = 0.0069 (Closed-Door\n    O2), 2.71, p = 0.26 (C1), 6.03, p = 0.049 (One-Way O2), 1.90, p = 0.39 (C1). N is 1180, 1208, 684 and\n    697, against the paper's 951 and 560.\n  deviations:\n  - Dummy doors are assumed at the middle of each box's two outer walls; the paper gives no positions. Box\n    centres are the centres of the 60 cm boxes.\n  - The expected areas use the median of the all-data dwell maps of the sequences of the type and session.\n- claim: fig3jkmn-field-area-rate\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig3jkmn-field-area-rate\n  notes: All fields, one-way ANOVA on session; Closed-Door area F(4, 4893) = 0.70, p = 0.59, rate F = 1.41,\n    p = 0.23; One-Way area F(4, 2806) = 0.89, p = 0.47, rate F = 0.67, p = 0.61, all equal to the paper's.\n    Fields near doors (1552 Closed-Door, paper about 1547; 908 One-Way, paper about 897), group by session\n    interaction p = 0.37 (area) and 0.56 (rate) Closed-Door, 0.33 and 0.50 One-Way.\n- claim: fig3rt-bridge-index\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig3rt-bridge-index\n  notes: Fields from the all-data maps near a door locked in C1; 397 Closed-Door (paper 411) and 926 One-Way\n    (paper 922). Share with index 0, 72.3% and 76.5%. Kruskal-Wallis over sessions chi2(4) = 1.61, p = 0.81\n    (paper 1.6) and 3.23, p = 0.52 (paper 1.7, p > 0.70). Zero share O2 against C1, 0.729 and 0.775, z = -0.66,\n    p = 0.51; 0.798 and 0.726, z = 1.58, p = 0.11 (paper z = -0.39 and 1.06).\n  deviations:\n  - Fields are detected on aligned_all_ratemap with the Place fields rule (8-connected); the sides of a door\n    are the two sides of its wall line, and bins on the line are left out (the claim's standard choice).\n- claim: figs5-field-shift\n  outcome: partially_reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:figs5-field-shift\n  notes: Mean shift of tracked fields, O1-O2 against O2-C1; Closed-Door 9.30 and 7.48 cm (638 and 652 shifts,\n    Tukey p = 0.0022), One-Way 8.76 and 7.15 cm (p = 0.098); larger for O1-O2 in both, as the criterion\n    requires. In C1, fields near the locked door against fields near open doors; Closed-Door 15.8 against\n    17.6 cm, t(320) = -2.23, p = 0.027 (paper t(196) = -1.9, p = 0.056); One-Way 17.2 against 17.0 cm,\n    t(182) = 0.19, p = 0.85. The shift part holds and the Closed-Door distance part does not.\n  deviations:\n  - Fields are tracked with the deposited all_fields track column, not by rerunning the k-means tracking.\n  - The fields entering the C1 t test are those with a weighted centroid within 25 cm of a door, as in the\n    deposited code (fig_ephys_fields_pos.m, distances under 25 cm); the paper's 198 fields could not be\n    matched (322 here).\n- claim: figs4mn-box-entry\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:figs4mn-box-entry\n  notes: 694 entries with increased, 747 equivalent and 691 decreased connectedness in Closed-Door C1 and C2;\n    522 cell profiles per group. The increased minus equivalent profile ranges -0.092 to 0.063 (z-score over\n    the session) and -0.103 to 0.075 (within the window); no bin is beyond 1.96 under either reading. The\n    test compares a difference of mean z-scores with 1.96, which is weak; the decreased minus equivalent\n    profile is also within -0.052 to 0.064.\n  deviations:\n  - Box entries are from the deposited comp_index; connectedness is the number of open door sides out of a\n    box in the session, and an entry is classed by comparing the new box with the box left.\n- claim: fig4a-few-fields\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig4a-few-fields\n  notes: Reading (a), fraction of place cells with 3 or fewer deposited fields per session; Closed-Door 0.598,\n    0.575, 0.548, 0.529, 0.556; One-Way 0.621, 0.634, 0.578, 0.596, 0.578. Pooled 0.576. Recomputed fields give\n    0.533 to 0.634.\n- claim: fig4b-box-self-similarity\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig4b-box-self-similarity\n  notes: Cell-averaged 20 x 20 box matrix; self 0.591 (40 pairs) against other 0.156 (150 pairs) in both\n    sequence types; reading (a) t(188) = 65.0 and 64.4, reading (b) (same-session other pairs, 0.161 and\n    0.159) t(68) = 34.2 and 34.6, all p < 1e-40 (paper t(182) = 58.7 and 58.4).\n  deviations:\n  - Box maps are the deposited compartment_maps_all, correlated with the 1 Hz rule.\n- claim: fig4c-adjacent-vs-diagonal\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig4c-adjacent-vs-diagonal\n  notes: Adjacent against diagonal, Closed-Door O2 0.150 and 0.144, F(1, 506) = 0.08, p = 0.78; C1 0.156 and\n    0.151, F(1, 502) = 0.04, p = 0.84; One-Way O2 0.150 and 0.152, F(1, 290) = 0.01, p = 0.93; C1 0.159 and\n    0.140, F(1, 301) = 0.55, p = 0.46. Degrees of freedom and p-values equal the paper's.\n- claim: fig4d-limited-repetition\n  outcome: not_reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig4d-limited-repetition\n  measured: 0.075\n  notes: Closed-Door O2 median cross-box correlation 0.075 (255 cells), outside 0.10 +- 0.01. Shuffle medians;\n    none -0.003, 2 fields 0.146, 3 fields 0.343, 4 fields 0.563. KS against each, Holm p 1e-10, 0.00058,\n    8e-19, 5e-40; the 2-field shuffle differs too. Under the four further seeds the 2-field p is 8e-07 to\n    0.00079. With foraging box maps, median 0.070 and 2-field p 0.0034. One-Way O2 median 0.120, and only\n    the 2-field shuffle does not differ (p = 0.16). The deposited code computes the figure on O1, which gives\n    median 0.101, and builds its shuffles from random cells' maps; in that variant the 2-field p is 0.0075\n    (Closed-Door) and 0.31 (One-Way).\n  deviations:\n  - The Methods' shuffles are used as the claim gives them; the code's variant is shown (findings).\n- claim: fig4e-repetition-subpopulation\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig4e-repetition-subpopulation\n  notes: Closed-Door O2, cells by number of fields; 1 field, 40 cells, none above 0.5; 2 fields 48 cells, 2\n    above; 3 fields 55, 5; 4 fields 35, 5; 5 or more 76, 7. Fraction below 0.5 in the groups with 2 or more\n    fields 0.857 to 0.958.\n  depends_on_note: none\n- claim: figs6cd-repetition-independent-of-connectivity\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:figs6cd-repetition-independent-of-connectivity\n  notes: Session medians Closed-Door 0.075 to 0.102, One-Way 0.080 to 0.127. KS p over all ten pairs 0.10 to\n    0.97 (Closed-Door) and 0.19 to 0.86 (One-Way), uncorrected; O2 against C1 0.32 and 0.36. No pair is\n    significant under either reading, with or without Holm correction.\n- claim: fig4gh-decoding-global\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig4gh-decoding-global\n  measured:\n  - 9\n  - 3\n  notes: 9 Closed-Door and 3 One-Way sequences have at least 15 place cells (15 to 34 cells). Decoding O2 with\n    O1 maps (1794 to 4753 windows per sequence), Closed-Door category means over sequences; correct box and\n    quadrant 0.232 (t(8) = 4.32, Holm p = 0.0077), correct quadrant in a wrong box 0.065 (p = 0.58), wrong\n    quadrant in the correct box 0.061 (p = 0.58), both wrong 0.043 (below chance, p = 0.0072). One-Way\n    diagonal 0.260 (3 sequences, p = 0.57). Decoding C1 with O2 maps gives the same pattern.\n  deviations:\n  - Rates are floored at 1e-3 Hz in the likelihood and the prior covers bins with finite rates in every\n    cell's map and a finite dwell time in the test session (standard choices). Window positions are the mean\n    of the samples in the window.\n- claim: fig4h-decoding-unchanged\n  outcome: reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:fig4h-decoding-unchanged\n  notes: Closed-Door diagonal 0.232 (O1 to O2) and 0.239 (O2 to C1), difference +0.007, paired t(8) = -0.51,\n    p = 0.62 (paper t(8) = -1.60, p = 0.147). One-Way 0.260 and 0.279, t(2) = -1.55, p = 0.26.\n- claim: tables2-cluster-quality\n  outcome: partially_reproduced\n  notebook: reproduce_duvelle_2021.ipynb\n  output: claim:tables2-cluster-quality\n  measured:\n  - 23.62\n  - 20.2\n  - 483.1\n  - 481.9\n  - 85.0\n  - 73.7\n  - 0.732\n  - 0.658\n  notes: In the session with the highest rate, isolation distance 23.62 and 20.20, width 483.1 and 481.9 us,\n    within tolerance; L ratio 0.025 and 0.042 (paper 0.03 and 0.04). Firing rate reading (b), mean over\n    sessions, 0.732 and 0.658 Hz, within tolerance; reading (a), the best session, 0.975 and 0.935. Waveform\n    height (waveform_params_1) 85.0 and 73.7 uV, outside 48.4 +- 4.84 and 45.5 +- 4.55; over all sessions\n    84.7 and 74.1. Three of four measures hold.\n  deviations:\n  - Cluster measures are the deposited isod, lratio, waveform_params and frate, not recomputed from waveforms.\nfindings:\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: The readme (Data/readme_data.txt) gives closed_push_prop, open_push_prop and their CTRL_ versions\n    as pushes per door direction per second; the values are pushes per door direction per minute (they equal\n    the per-side counts divided by the session duration in minutes, in all 150 session rows).\n  notebook: reproduce_duvelle_2021.ipynb\n  output: finding-push-rate-units\n- kind: other\n  about: data\n  severity: major\n  statement: The waveform height of place cells (waveform_params_1, maximum amplitude over the four channels,\n    in the session with the highest rate) averages 85.0 uV in Closed-Door and 73.7 uV in One-Way sequences,\n    against 48.4 and 45.5 uV in the paper's Table S2, while isolation distance and waveform width from the same\n    rows match it. The amplitude column's scale or definition differs from the paper's by a factor of about\n    1.7, and the readme gives no unit.\n  notebook: reproduce_duvelle_2021.ipynb\n  output: finding-waveform-height\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  statement: place_field_data holds one all-NaN row for each cell and session without a field (123 rows among\n    the place cells); the readme describes one row per place field. Counting rows gives 7832 fields where the\n    paper reports 7709 (4898 and 2811), which the data give once the NaN rows are dropped.\n  notebook: reproduce_duvelle_2021.ipynb\n  output: finding-field-nan-rows\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  statement: session_fuhs_mat_forage is described as the Fuhs remapping index between the session foraging\n    maps, but its values differ from the Fuhs metric of the paper's Methods (mean-subtracted maps) computed on\n    aligned_forage_ratemap (for example 0.699 against 0.385), and the readme does not say how it was\n    computed. Both give the same pattern across sessions.\n  notebook: reproduce_duvelle_2021.ipynb\n  output: finding-fuhs-matrix\n- kind: code_mismatch\n  about: paper\n  statement: The text and legend of Figure 4D describe cross-box correlations in session O2, but the deposited\n    code (Code/analyseQUAD_dependencies/fig_ephys_field_repetition.m) takes them from session a (O1), and its\n    repetition shuffles draw the non-repeated boxes from random place cells, where the Methods describe the\n    cell's own O1 maps. O1 gives the reported median of 0.10 and O2 gives 0.075.\n- kind: paper_inconsistency\n  about: paper\n  statement: The paper reports chi2(1) = 0.021, p = 0.89 for 261 of 325 against 161 of 232 place cells; these\n    counts give chi2(1) = 8.78, p = 0.003.\n- kind: paper_inconsistency\n  about: paper\n  statement: The text says O2-C1 map correlations \"were not different\" from O1-O2, while Table 2 row C gives\n    F(1, 509) = 6.0, p = 0.015, which the data reproduce (O2-C1 higher); Table 2 row I repeats row C, which\n    cannot hold for the 161 One-Way cells.\n- kind: methods_unavailable\n  about: paper\n  statement: For Figure 1I and Table 1 row I, which variable entered the ANOVA (time per box in seconds or its\n    proportion) and with which design (box by session, error degrees of freedom 216)? With proportions a box\n    effect appears (p = 0.0007) and the session term is undefined; with seconds no term is significant.\n- kind: methods_unavailable\n  about: paper\n  statement: For Figure 3D and 3H, where are the dummy doors and box centres taken to be, and which fields\n    form N (951 and 560)? With dummy doors at the middle of each outer box wall this attempt counts 1180 and\n    684 fields in O2.\n- kind: methods_unavailable\n  about: paper\n  statement: For Figure S5D, which fields enter the t test of distance to locked against open doors in C1\n    (t(196), 198 fields)? Fields within 25 cm of a door number 322 in the deposited data, and give p = 0.027.\n- kind: methods_unavailable\n  about: paper\n  statement: For Figure 2O, which session's fields define a cell with a field within 25 cm of the locked door?\n    Fields in O2 give the paper's 56 cells (55 here); fields in any session give 132.\n"
}
```

```
File created successfully at: attempts/duvelle-2021-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python - <<'E'
p='attempts/duvelle-2021-01.yaml'; s=open(p).read()
s=s.replace("  depends_on_note: none\n","")
s=s.replace("397 Closed-Door (paper 411) and 926 One-Way\n    (paper 922)","397 Closed-Door (paper n = 406) and 926 One-Way\n    (paper n = 917)")
open(p,'w').write(s)
E
grep -n "paper n = 406" attempts/duvelle-2021-01.yaml; cat > entries/duvelle-2021/README.md <<'E'
# Duvelle, Grieves et al. (2021) from EBRAINS 10.25493/7NJQ-ANH

Tests the findings of [Duvelle et al. (2021)](https://doi.org/10.1016/j.cub.2021.01.005) on
[EBRAINS 10.25493/7NJQ-ANH](https://doi.org/10.25493/7NJQ-ANH), version v1, which holds the behaviour,
spikes, rate maps and place fields of 557 units from five rats in 30 sequences of five sessions in a
four-room maze whose doors were locked both ways (Closed-Door) or one way (One-Way).

| Outcome | Claims |
|---|---|
| Reproduced | 23 |
| Partially reproduced | 10 |
| Not reproduced | 2 |
| Blocked | 0 |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The two claims not reproduced are the lower locked-side push rate in One-Way C1 by the paper's post hoc
test (Table 1, D versus E) and the median cross-box correlation of 0.10 in O2 (Figure 4D); the paper's code
computes that figure on O1, which gives 0.10. The counts of sequences, units, place cells and fields match
the paper exactly, and many F values match to the printed digit. The attempt record, with the reasons and
the differences from the paper's method, is
[`attempts/duvelle-2021-01.yaml`](../../attempts/duvelle-2021-01.yaml).

Checks made on the data: counts per rat, sequence type and session; 50 Hz position sampling; session
durations against the position time stamps; every spike inside its session's position span; the 2 cm map
bins and the maze frame from the positions; door coordinates against the positions at door-push flags;
push counts against the event flags; deposited rate rates, session correlations and place fields against
recomputations from the deposited maps; the dataset's place-cell labels against the paper's classification
rule.

- `reproduce_duvelle_2021.ipynb`: the analysis. It takes about five minutes, most of it reading and parsing
  the two MATLAB tables (1.4 GB) into memory; it needs about 4.5 GB of memory.
- `fourroom.py`: loading the MATLAB tables through the EBRAINS data proxy, map correlations, the Fuhs
  metric, field detection and the ANOVA and post hoc helpers. Other notebooks on this dataset can import it.
E
sed -i 's/deposited rate rates, session correlations/deposited push rates, session correlations/' entries/duvelle-2021/README.md
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/duvelle-2021-01.yaml'))
from collections import Counter; print(Counter(o['outcome'] for o in a['outcomes']), len(a['outcomes']))
E
```

```
311:  notes: Fields from the all-data maps near a door locked in C1; 397 Closed-Door (paper n = 406) and 926 One-Way
Counter({'reproduced': 24, 'partially_reproduced': 9, 'not_reproduced': 2}) 35
```

**Agent calls Bash**

```bash
cd  sed -i 's/| Reproduced | 23 |/| Reproduced | 24 |/; s/| Partially reproduced | 10 |/| Partially reproduced | 9 |/' entries/duvelle-2021/README.md; python tools/entry.py check entries/duvelle-2021 2>&1 | tail -30
```

```
0 error(s)
```

**Agent calls Bash**

```bash
cd  sed -i 's/runtime_minutes: 8/runtime_minutes: 5/' entries/duvelle-2021/entry.yaml; date -u; python tools/entry.py all entries/duvelle-2021 2>&1 | tail -5; date -u
```

```
Tue Dec 15 12:56:45 UTC 2026
Installed kernelspec registry-duvelle-2021 in executed/duvelle-2021/.venv/share/jupyter/kernels/registry-duvelle-2021
0 error(s)
pass  reproduce_duvelle_2021.ipynb  (291 s)
Tue Dec 15 13:01:43 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'E' > $TMPDIR/exec2.out
import json
nb=json.load(open('executed/duvelle-2021/reproduce_duvelle_2021.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            print(''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))[:2000])
E
diff <(grep -v "loaded in" $TMPDIR/exec.out) <(grep -v "loaded in" $TMPDIR/exec2.out) && echo identical; python tools/entry.py handover entries/duvelle-2021 2>&1 | tail -3; ls executed/duvelle-2021/handover; git status --short
```

```
143d142
< 
561a561
> 
wrote executed/duvelle-2021/handover
duvelle-2021.yaml
fourroom.py
reproduce_duvelle_2021.ipynb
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
?? attempts/duvelle-2021-01.yaml
?? entries/duvelle-2021/
[... 2 more lines not kept]
```

**Agent**

All 35 claims were tested and none is blocked: 24 reproduced, 9 partially reproduced and 2 not reproduced. The entry check passes with 0 errors, the notebook runs from a clean environment in 291 s, and the handover is built in `executed/duvelle-2021/handover/`. Nothing is committed.

## 1. Outcome per claim

| Claim | Outcome |
|---|---|
| sample-counts | partially reproduced: counts exact, but the chi-square test gives χ²=8.78, p=0.003, against the paper's 0.021, p=0.89 |
| fig1d-closed-door-pushes | partially reproduced: interaction F(4,72)=27.9 as in the paper; O3 post hoc p=0.156 |
| fig1e-one-way-pushes | reproduced (F(4,40)=21.4, as in the paper) |
| fig1de-one-way-learned-better | not reproduced (C1 Tukey p=0.44; Welch t on C1 alone p=1.5e-05) |
| fig1fg-first-quarter | partially reproduced: 3 of 4 C sessions; group F values equal the paper's |
| fig1i-time-per-box | partially reproduced, rests on an assumption |
| fig1j-speed-after-bell | partially reproduced: 4 of 5 sessions (C1 p=0.149) |
| fig1k, fig1l | reproduced |
| fig1m-correct-first-foraging | partially reproduced (O2 at distance 2 is significant) |
| figs3-goal-directed-faster | reproduced, F values equal the paper's |
| figs3-no-task-remapping | reproduced, seed-sensitive (one of five seeds puts the O2 fraction at 57.4%, under 60%) |
| fig2c, fig2i, fig2dj, fig2ek, fig2fl, figs4-non-place-cells | reproduced; several F values equal the paper's |
| fig2n-individual-remapping | partially reproduced: 9 connectivity-remapping cells against 13±1.3; the other counts are within tolerance |
| fig3bf, fig3cg, fig3jkmn, fig3rt | reproduced (fig3bf totals 4898/2811 exact, as are several F values) |
| fig3dh-no-door-overrepresentation | reproduced, rests on an assumption |
| figs5-field-shift | partially reproduced (Closed-Door C1 distance test p=0.027) |
| figs4mn, fig4a, fig4b, fig4c, fig4e, figs6cd, fig4gh, fig4h | reproduced |
| fig4d-limited-repetition | not reproduced (O2 median 0.075 against 0.10; the 2-field shuffle also differs) |
| tables2-cluster-quality | partially reproduced (waveform height 85.0 against 48.4 µV) |

## 2. Dataset, assumptions and questions

**The dataset.** Only v1 is published, so it is pinned. The two MATLAB 7.3 files hold MATLAB table objects. I parsed them in memory with `mat-io` (its v7.3 loader accepts a buffer), reading each file whole through the address the data proxy redirects to. The dataset holds derived rate maps, fields and cell types, and also the paper's code. Counts match the paper exactly, spikes and positions share one clock, and recomputed fields and correlations match the deposited ones. Problems found:
- Push rates labelled "per second" in the readme are per minute (minor).
- The waveform height column is about 1.7 times Table S2 (major).
- `place_field_data` has 123 all-NaN rows, one per cell-session without a field (minor).
- The deposited Fuhs matrices do not follow the paper's metric (minor).

**About the paper.**
- The deposited code computes Figure 4D on O1 where the text says O2; O1 gives the reported median of 0.10.
- The chi-square in the paper's text cannot come from the reported counts.
- The text says "not different" for O2-C1 against O1-O2, while Table 2 gives p=0.015.

**Assumptions.**
- fig1i: I adopted reading (a), the two-way ANOVA that Table 1 row I describes.
- fig3dh: dummy doors are placed at the middle of each outer wall.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings): the Figure 1I ANOVA design and variable, the Figure 3D/3H test areas and N, which fields enter the Figure S5D t-test, and which session's fields define the cells near the locked door in Figure 2O.

**Question to a reader:** one, in `questions/duvelle-2021.yaml`. For fig1i the criterion uses the proportion of time per box, but the legend says time per box. With seconds, every ANOVA term is non-significant.

## 3. Where the protocol was unclear, wrong or missing something

1. Several readings with different outcomes on a claim of absence (fig1i). The rules for readings and for absence conflict. I adopted the reading the paper best supports, marked the outcome as resting on an assumption, and asked a reader.
2. "Partially reproduced" when a criterion has no partial clause. Several criteria are conjunctions where one part holds and one fails. I used the protocol's definition ("holds only in part") and gave the reason in each claim's notes.
3. Code the paper deposited inside the dataset. The protocol has no case for it: it is not an outside input and the reader could not read it. I read it only to settle open details and record mismatches, and did not list it under `inputs`.
4. Using the dataset's derived data. The protocol does not say whether deposited maps and fields may stand in for recomputing from spikes. I used them, checked them against recomputation where cheap, and recorded this as a deviation.
5. Archive access guidance. `docs/archives/ebrains.md` suggests opening files with fsspec, which assumes range reads work. On these files, range reads through the data proxy took over 38 minutes without finishing and then failed with intermittent 500 errors. Reading each file whole into memory through the redirect target works; the helper retries the proxy. The guidance could say this.

## 4. Runtime and failures

The notebook takes about 5 minutes, with peak memory 4.5 GB. The first attempt at reading the files lost about 50 minutes to the slow HTTP range reads and a proxy 500; nothing else failed. The work finished around 13:02 UTC.

Untracked dotfiles, `.idea`, `.vscode` and a `scripts/` folder are in the checkout and were not created by me. My changes are the new entry `entries/duvelle-2021/`, `attempts/duvelle-2021-01.yaml` and `questions/duvelle-2021.yaml`.

## End of run

84 turns, 89 minutes, $8.23 at API prices, result: success.
