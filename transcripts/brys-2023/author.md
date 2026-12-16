# brys-2023 · author · run 49884081536

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (74KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e1aa7db8-84b2-4885-95df-8a3804cc1d3e/tool-results/btuc4yd5r.txt

Preview (first 2KB):
Wed Dec 16 19:30:53 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e1aa7db8-84b2-4885-95df-8a3804cc1d3e/tool-results/btuc4yd5r.txt"
}
```

```
1	Wed Dec 16 19:30:53 UTC 2026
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
[... 1003 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025 docs docs/archives; cat claims/brys-2023.yaml; ls papers/datasets/ | grep brys; cat papers/datasets/brys-2023.yaml
```

```
<persisted-output>
Output too large (50.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e1aa7db8-84b2-4885-95df-8a3804cc1d3e/tool-results/bxmwnyqql.txt

Preview (first 2KB):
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
pipeline.md
protocol.md
[... 47 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e1aa7db8-84b2-4885-95df-8a3804cc1d3e/tool-results/bxmwnyqql.txt"
}
```

```
1	docs:
2	agents
3	archives
4	archives.md
5	author-responses.md
6	badges.md
7	conversion-tracker.md
8	design.md
9	encore.md
10	fixing-conversions.md
11	outside-runs.md
12	paper-first.md
13	pilot-notes
14	pilot-notes.md
15	pipeline.md
16	protocol.md
17	queue.md
18	replicates.md
19	
20	docs/archives:
[... 806 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/ebrains.md; sed -n 1,80p docs/archives.md | head -100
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
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -150
```

```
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
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 193 more lines not kept]
```

**Agent**

Read the protocol and claims file (33 claims). Now surveying the dataset on EBRAINS.

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
ts=d if isinstance(d,list) else d.get('targets',d)
for t in ts:
  if 'mv16' in json.dumps(t).lower(): print(json.dumps(t,indent=1)[:6000])
"
```

```
{
 "id": "mv16-7tc",
 "kg_id": "84180d1d-b639-4074-9bd2-768b69550656",
 "name": "Local field potentials and single unit activity during psychedelic treatment in awake rats",
 "url": "https://search.kg.ebrains.eu/instances/84180d1d-b639-4074-9bd2-768b69550656",
 "doi": "10.25493/MV16-7TC",
 "published_version": "v1",
 "latest": true,
 "versions": [
  "10.25493/MV16-7TC"
 ],
 "released": "2023-06-27",
 "license": "Creative Commons Attribution Non Commercial Share Alike 4.0 International",
 "description": "We have performed large-scale multi-structure recordings in freely behaving rats treated with 5-HT2AR psychedelics (LSD, DOI), NMDAR psychedelics (ketamine, PCP) or amphetamine. Local field potential (LFP) and single unit data was recorded from 9 rats with chronically implanted microwire electrodes in a total of 50 anatomical locations. The electrode positions were verified with CT in 5 of the animals. The dataset includes 18 LSD, 9 DOI, 27 ketamine, 7 PCP and 10 amphetamine recording sessions. In each recording session, a baseline of at least 30 minutes was recorded before drug injection. The electrophysiology data consists of raw LFP timeseries and spike-sorted unit activity (spike times) from 354 units. The data is split into a 30 minutes long baseline period and a 30 minutes long drug period (starting 30 minutes after drug injection).",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/permalinks/b7baf022-7a5c-484a-85d6-58f226775ea8",
 "asset_count": 10331,
 "size_gb": 117.0908,
 "data_standards": [
  "CSV",
  "MATLAB",
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
import requests, json
base="https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656"
objs=[]; marker=None
while True:
    p={'limit':10000}
    if marker: p['marker']=marker
    r=requests.get(base,params=p,timeout=120); r.raise_for_status(); j=r.json()
    o=j['objects']; 
    if not o: break
    objs+=o; marker=o[-1]['name']
    if len(o)<p['limit']: break
print(len(objs))
json.dump(objs,open('files.json','w'))
import collections
tops=collections.Counter(); sz=collections.Counter()
for x in objs:
    k='/'.join(x['name'].split('/')[:2]); tops[k]+=1; sz[k]+=x['bytes']
for k in sorted(tops)[:80]: print(k,tops[k],round(sz[k]/1e9,2))
print(len(tops))
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev 2>&1 | tail -1; source dev/bin/activate && uv pip install -q requests fsspec aiohttp scipy numpy pandas h5py statsmodels matplotlib 2>&1 | tail -2; python -c "import requests,fsspec,scipy;print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import requests, json
base="https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656"
objs=[]; marker=None
while True:
    p={'limit':10000}
    if marker: p['marker']=marker
    r=requests.get(base,params=p,timeout=120); r.raise_for_status(); j=r.json()
    o=j['objects']
    if not o: break
    objs+=o; marker=o[-1]['name']
    if len(o)<p['limit']: break
print(len(objs), [k for k in j if k!='objects'])
json.dump(objs,open('files.json','w'))
import collections
tops=collections.Counter(); sz=collections.Counter()
for x in objs:
    k='/'.join(x['name'].split('/')[:2]); tops[k]+=1; sz[k]+=x['bytes']
for k in sorted(tops)[:100]: print(k,tops[k],round(sz[k]/1e9,2))
print(len(tops))
EOF
```

```
1000 ['container', 'prefix', 'delimiter', 'marker', 'limit']
LFPs/lfp-00001.mat 1 0.01
LFPs/lfp-00002.mat 1 0.01
LFPs/lfp-00003.mat 1 0.01
LFPs/lfp-00004.mat 1 0.01
LFPs/lfp-00005.mat 1 0.01
LFPs/lfp-00006.mat 1 0.01
LFPs/lfp-00007.mat 1 0.01
LFPs/lfp-00008.mat 1 0.01
LFPs/lfp-00009.mat 1 0.01
LFPs/lfp-00010.mat 1 0.01
LFPs/lfp-00011.mat 1 0.01
LFPs/lfp-00012.mat 1 0.01
LFPs/lfp-00013.mat 1 0.01
LFPs/lfp-00014.mat 1 0.01
LFPs/lfp-00015.mat 1 0.01
LFPs/lfp-00016.mat 1 0.01
LFPs/lfp-00017.mat 1 0.01
LFPs/lfp-00018.mat 1 0.01
LFPs/lfp-00019.mat 1 0.01
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import requests, json, collections
base="https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656"
objs=[]; marker=None
while True:
    p={'limit':1000}
    if marker: p['marker']=marker
    r=requests.get(base,params=p,timeout=120); r.raise_for_status(); o=r.json()['objects']
    if not o: break
    objs+=o; marker=o[-1]['name']
print(len(objs))
json.dump(objs,open('files.json','w'))
tops=collections.Counter(); sz=collections.Counter()
for x in objs:
    parts=x['name'].split('/'); k=parts[0] if len(parts)>1 else x['name']
    tops[k]+=1; sz[k]+=x['bytes']
for k in sorted(tops): print(k,tops[k],round(sz[k]/1e9,3))
for x in objs:
    if not x['name'].startswith(('LFPs/','Spikes/')) : print(x['name'],x['bytes'])
EOF
```

```
10331
LFPs 10186 115.8
License-CC-BY-NC-SA.pdf 1 0.0
Tables 7 0.0
Timeaxes 134 1.219
data-descriptor_768b69550656.pdf 1 0.0
neurons.mat 1 0.07
preview.png 1 0.0
License-CC-BY-NC-SA.pdf 143466
Tables/animals.csv 494
Tables/channels.csv 134856
Tables/lfps.csv 220160
Tables/neurons.csv 4608
Tables/sessions.csv 2013
Tables/taxis.csv 838
Tables/wires.csv 37787
Timeaxes/taxis-001.mat 8757812
Timeaxes/taxis-002.mat 8360785
Timeaxes/taxis-003.mat 10263227
Timeaxes/taxis-004.mat 9431983
[... 134 more lines not kept]
```

**Agent**

No video, accelerometer or behaviour files: the Fig. 1 claims will likely be blocked. Reading the tables and data descriptor.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && uv pip install -q pypdf && python - <<'EOF'
import fsspec, io, pandas as pd, pypdf
base="https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656/"
for t in ['animals','sessions','taxis','neurons','lfps','channels','wires']:
    with fsspec.open(base+f"Tables/{t}.csv") as f: df=pd.read_csv(f)
    print('=====',t,df.shape); print(df.head(8).to_string()); print(df.dtypes.to_dict())
    df.to_pickle(f'{t}.pkl')
with fsspec.open(base+"data-descriptor_768b69550656.pdf") as f: b=f.read()
r=pypdf.PdfReader(io.BytesIO(b)); txt="\n".join(p.extract_text() for p in r.pages)
open('descriptor.txt','w').write(txt); print(txt)
EOF
```

```
===== animals (9, 6)
   animal_id name            species          strain     sex  age_in_days
0         13   EA  Rattus norvegicus  Sprague Dawley    male          180
1         14   EJ  Rattus norvegicus  Sprague Dawley  female          180
2         15   EM  Rattus norvegicus  Sprague Dawley  female          180
3         16   ES  Rattus norvegicus  Sprague Dawley  female          180
4         17   ER  Rattus norvegicus  Sprague Dawley  female          180
5         19   FA  Rattus norvegicus  Sprague Dawley  female          180
6         21   FB  Rattus norvegicus  Sprague Dawley  female          180
7         22   FC  Rattus norvegicus  Sprague Dawley  female          180
{'animal_id': dtype('int64'), 'name': <StringDtype(storage='python', na_value=nan)>, 'species': <StringDtype(storage='python', na_value=nan)>, 'strain': <StringDtype(storage='python', na_value=nan)>, 'sex': <StringDtype(storage='python', na_value=nan)>, 'age_in_days': dtype('int64')}
===== sessions (76, 5)
   session_id    treatment     system  day  animal_id
0           1     ketamine  Neuralynx    0         13
1           2     ketamine  Neuralynx    2         13
2           3     ketamine  Neuralynx    6         13
3           4     ketamine  Neuralynx    9         13
4           5          LSD  Neuralynx   15         13
5           8  amphetamine  Neuralynx   27         13
6           9  amphetamine  Neuralynx   31         13
[... 416 more lines not kept]
```

**Agent**

Key facts so far: 76 sessions (paper: 71), 354 units (paper: 365), 116 GB of LFP in 10,186 files, cell types given in the table, no behaviour data. Timing a single LFP read next.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import fsspec, io, time, scipy.io as sio, h5py, numpy as np
base="https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656/"
for fn in ["LFPs/lfp-00001.mat","Timeaxes/taxis-001.mat","LFPs/lfp-09000.mat"]:
    t=time.time()
    with fsspec.open(base+fn) as f: b=f.read()
    t1=time.time()
    print(fn,len(b)/1e6,'MB',round(t1-t,2),'s', b[:120])
    try:
        m=sio.loadmat(io.BytesIO(b)); 
        for k,v in m.items():
            if not k.startswith('__'): print(' ',k,type(v),getattr(v,'shape',None),getattr(v,'dtype',None), np.ravel(v)[:5] if hasattr(v,'dtype') and v.dtype!=object else '')
    except Exception as e:
        print('loadmat err',e)
        h=h5py.File(io.BytesIO(b)); h.visit(print)
    print(' parse',round(time.time()-t1,2))
EOF
```

```
LFPs/lfp-00001.mat 10.907311 MB 2.99 s b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Sat May 27 23:26:56 2023                                        \x00\x00\x00\x00'
  lfp <class 'numpy.ndarray'> (1830601, 1) float64 [270.45502854 248.20703533 223.57859841 196.0203846  168.00439315]
 parse 0.06
Timeaxes/taxis-001.mat 8.757812 MB 2.01 s b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Fri Jun  9 13:52:50 2023                                        \x00\x00\x00\x00'
  fs <class 'numpy.ndarray'> (1, 1) uint16 [1017]
  lfp_taxis <class 'numpy.ndarray'> (1830601, 1) float64 [-2100.         -2099.99901672 -2099.99803343 -2099.99705015
 -2099.99606686]
 parse 0.07
LFPs/lfp-09000.mat 13.238404 MB 1.92 s b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Sat May 27 03:19:04 2023                                        \x00\x00\x00\x00'
  lfp <class 'numpy.ndarray'> (3600001, 1) float32 [57.550682 66.14701  60.02517  45.831676 42.18208 ]
 parse 0.06
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import fsspec, io, time, scipy.io as sio, numpy as np
from concurrent.futures import ThreadPoolExecutor
base="https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656/"
def get(i):
    with fsspec.open(base+f"LFPs/lfp-{i:05d}.mat") as f: return len(f.read())
for nt in [8,16]:
    t=time.time()
    with ThreadPoolExecutor(nt) as ex: s=sum(ex.map(get,range(100+nt*3,100+nt*3+nt*2)))
    dt=time.time()-t; print(nt,s/1e6,'MB',round(dt,1),'s',round(s/1e6/dt,1),'MB/s')
EOF
```

```
8 172.624393 MB 4.8 s 35.6 MB/s
16 406.213079 MB 4.9 s 83.2 MB/s
Shell cwd was reset to
```

**Agent**

Parallel streaming gives ~80 MB/s, so the full 116 GB of LFP would take ~25 min just to fetch; LFP claims will need a channel subset. Reading the paper's Methods now.

**Agent calls Bash**

```bash
wc -c paper/*.txt; grep -n -i "^#\|^Methods\|Statistics and reproducibility\|Spike train analysis\|IRASA\|Instantaneous phase\|Granger\|Data availability" paper/10.1038-s42003-023-05093-6.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 27,60p paper/10.1038-s42003-023-05093-6.txt | grep -v "^$" | cut -c1-3000; sed -n 175,216p paper/10.1038-s42003-023-05093-6.txt; sed -n 263,270p paper/10.1038-s42003-023-05093-6.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np, fsspec, io, scipy.io as sio, h5py
d={t:pd.read_pickle(f'{t}.pkl') for t in ['animals','sessions','taxis','neurons','lfps','channels','wires']}
print(d['animals'].to_string())
s=d['sessions'].merge(d['animals'][['animal_id','name']],on='animal_id')
print(s.groupby(['treatment']).size()); print(pd.crosstab(s.name,s.treatment)); print(s.system.value_counts())
print(d['wires'].location.value_counts()); print(d['wires'].location_paxinos.nunique())
print(d['lfps'].state.value_counts())
# lfps per session
L=d['lfps'].merge(d['channels'],on='channel_id').merge(d['wires'],on='wire_id').merge(d['sessions'],on='session_id')
print(pd.crosstab(L.session_id,L.state).head(80).to_string())
EOF
```

```
animal_id name            species          strain     sex  age_in_days
0         13   EA  Rattus norvegicus  Sprague Dawley    male          180
1         14   EJ  Rattus norvegicus  Sprague Dawley  female          180
2         15   EM  Rattus norvegicus  Sprague Dawley  female          180
3         16   ES  Rattus norvegicus  Sprague Dawley  female          180
4         17   ER  Rattus norvegicus  Sprague Dawley  female          180
5         19   FA  Rattus norvegicus  Sprague Dawley  female          180
6         21   FB  Rattus norvegicus  Sprague Dawley  female          180
7         22   FC  Rattus norvegicus  Sprague Dawley  female          180
8         23   FD  Rattus norvegicus  Sprague Dawley  female          180
treatment
DOI             9
LSD            18
PCP             7
amphetamine    15
ketamine       27
dtype: int64
treatment  DOI  LSD  PCP  amphetamine  ketamine
name                                           
EA           0    4    0            7         8
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "table s5\|Table S 5\|Supplementary Table 5" paper/10.1038-s42003-023-05093-6.txt | head; grep -n -i "amphetamine" paper/10.1038-s42003-023-05093-6.txt | sed -n 1,5p | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 600,1000p paper/10.1038-s42003-023-05093-6.txt | tr '\n' ' ' | sed 's/Table S/\nTable S/g' | cut -c1-3500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import pandas as pd, re
txt=open('paper/10.1038-s42003-023-05093-6.txt').read()
i=txt.index('Table S5: List of experiments'); seg=txt[i:i+3000]
rows=re.findall(r'\b(E[AJMRS]|F[ABCD])\s+(\d+)\s+(ket|LSD|amphet|PCP|DOI)\s+([\d.]+)',seg)
print(len(rows))
t5=pd.DataFrame(rows,columns=['name','day','tr','dose']); t5.day=t5.day.astype(int)
t5['treatment']=t5.tr.map({'ket':'ketamine','amphet':'amphetamine'}).fillna(t5.tr)
s=pd.read_pickle('sessions.pkl').merge(pd.read_pickle('animals.pkl')[['animal_id','name']],on='animal_id')
m=s.merge(t5,on=['name','day'],how='outer',indicator=True,suffixes=('','_p'))
print(m[m._merge!='both'].to_string())
print(m[(m._merge=='both')&(m.treatment!=m.treatment_p)].to_string())
EOF
```

Result: not kept, because it reads the paper's text.

**Agent**

The dataset's 76 sessions are the paper's 71 (Table S5) plus 5 extra amphetamine sessions from animal EA (days 34 to 38). Now the spike file.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import fsspec, io, scipy.io as sio, numpy as np, pandas as pd, time
base="https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656/"
t=time.time()
with fsspec.open(base+"neurons.mat") as f: b=f.read()
print(time.time()-t)
open('neurons.mat','wb').write(b)  # temp dev cache only
m=sio.loadmat(io.BytesIO(b))
for k,v in m.items():
    if not k.startswith('__'): print(k,v.shape,v.dtype)
st=m['spiketimes']; print(st[0,0].shape, st[0,0][:3].ravel(), st[0,1][:3].ravel())
pre=[x.ravel() for x in st[:,0]]; post=[x.ravel() for x in st[:,1]]
print('pre range',min(p.min() for p in pre if p.size),max(p.max() for p in pre if p.size))
print('post range',min(p.min() for p in post if p.size),max(p.max() for p in post if p.size))
print('empty pre',sum(p.size==0 for p in pre),'empty post',sum(p.size==0 for p in post))
print('unsorted',sum((np.diff(p)<0).any() for p in pre+post))
print(m['waveforms'].shape, m['waveforms_taxis'].ravel()[:5], m['waveforms_taxis'].shape)
print(np.array_equal(m['neuron_id'].ravel(), pd.read_pickle('neurons.pkl').neuron_id.values))
EOF
```

```
4.073782444000244
neuron_id (354, 1) uint16
spiketimes (354, 2) object
waveforms (354, 1) object
waveforms_taxis (354, 1) object
(173, 1) [-2097.451039 -2096.928246 -2094.721198] [ 4.287467  7.327365 34.264074]
pre range -2099.999047 -300.000246
post range 0.000154 3600.0
empty pre 2 empty post 6
unsorted 0
(354, 1) [array([[-215.0141295 ],
        [-184.29782529],
        [-153.58152107],
        [-122.86521686],
        [ -92.14891264],
        [ -61.43260843],
        [ -30.71630421],
        [   0.        ],
        [  30.71630421],
        [  61.43260843],
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import scipy.io as sio, numpy as np
m=sio.loadmat('neurons.mat')
w=m['waveforms']; print(w[0,0].shape, w[0,0].dtype); print(np.ravel(w[0,0])[:40])
print(set(x.shape for x in w[:,0]))
print(set(np.round(np.diff(x.ravel()).mean(),2) for x in m['waveforms_taxis'][:,0]))
EOF
```

```
(32, 1) float64
[ 10749.89073658   8680.54770563   5769.0194393    2150.02714229
  -2502.95384819  -8972.35691616 -17178.77608437 -21603.98687517
 -20531.88709997 -18141.15637398 -15588.95464163 -12970.97741999
  -9840.61124702  -6135.39787755  -2064.09475007   2377.83896456
   7255.71250992  12311.12645464  16811.67158159  20066.66725073
  22330.8236247   24094.36213965  25525.86498281  26684.18976461
  27623.23383364  28336.61319757  28804.49385083  28988.33929516
  28794.23168474  28047.83215419  26525.98988363  24046.86719783]
{(85, 1), (91, 1), (32, 1)}
{np.float64(0.0), np.float64(30.72)}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import scipy.io as sio, numpy as np, pandas as pd
m=sio.loadmat('neurons.mat')
for i in range(354):
    t=m['waveforms_taxis'][i,0].ravel(); w=m['waveforms'][i,0].ravel()
    if np.diff(t).mean()==0 or len(t)!=32:
        print(i,len(t),t[:4],t[-2:], np.round(w[::10],1)); 
        if i>200: break
EOF
```

```
280 85 [-0.00096667 -0.00093333 -0.0009     -0.00086667] [0.0018     0.00183333] [ -27.7   -1.4  136.3 -271.8   64.8   17.4   -9.8   -9.5    2.3]
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "entries/brys-2023/brys.py",
 "content": "\"\"\"Loading and measures for EBRAINS dataset MV16-7TC (Brys et al. 2023, Commun Biol 6, 737).\n\nFiles are streamed from the EBRAINS data proxy into memory with fsspec; nothing is written\nto disk. Where a parameter comes from is said beside it:\n\n- \"criterion\": the claim's criterion in claims/brys-2023.yaml (which cites the paper);\n- \"paper\": a passage of the paper taken by the author (protocol, Author, step 1.6);\n- \"assumption\": a choice the paper leaves open, stated as such;\n- \"standard\": a standard choice for a detail that cannot change a result.\n\"\"\"\n\nimport io\nfrom concurrent.futures import ThreadPoolExecutor\nfrom fractions import Fraction\n\nimport fsspec\nimport numpy as np\nimport pandas as pd\nimport scipy.io as sio\nfrom scipy import optimize, signal, stats\n\nKG_ID = \"84180d1d-b639-4074-9bd2-768b69550656\"  # MV16-7TC v1, the only published version\nBASE = f\"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/\"\n\n# Analysis windows in seconds from injection (paper, Methods, Pharmacological treatments:\n# \"averaged over -35 to -5 min for baseline ... and 30 to 60 minutes for on-drug\").\nBASE_WIN = (-35 * 60, -5 * 60)\nDRUG_WIN = (30 * 60, 60 * 60)\nBIN_S = 10.0  # paper, Spike train analysis: \"spike times were binned in 10-second bins\"\n\nCLASS = {\"LSD\": \"5-HT2A\", \"DOI\": \"5-HT2A\", \"ketamine\": \"NMDA\", \"PCP\": \"NMDA\",\n         \"amphetamine\": \"amphetamine\"}\nSHORT = {\"Olfactory cortex\": \"OC\", \"Orbitofrontal cortex\": \"OFC\", \"Prefrontal cortex\": \"mPFC\",\n         \"Temporal association area\": \"TAA\", \"Sensorimotor cortex\": \"SMC\",\n         \"Ventral striatum\": \"vStr\", \"Dorsal striatum\": \"dStr\", \"Integrative thalamus\": \"iTh\",\n         \"Associative thalamus\": \"aTh\", \"Sensory thalamus\": \"sTh\"}\n# Olfactory bulb layers within the olfactory cortex group (paper, Table S1).\nOB_LABELS = {\"EPl\", \"Gl\", \"GrO\", \"Mi\"}\n\n# Paper, Table S5 (List of experiments): animal, day, treatment, dose in mg/kg. Used only to\n# mark the dataset's sessions that the paper lists and to compare them with the dataset.\nTABLE_S5 = \"\"\"EA 0 ket 50|EA 2 ket 25|EA 6 ket 50|EA 9 ket 50|EA 13 LSD 0.3|EA 15 LSD 0.3|EA 27 amphet 4|\nEA 31 amphet 4|EA 49 ket 50|EA 76 LSD 0.3|EA 87 ket 50|EA 99 ket 50|EA 106 ket 50|EA 112 LSD 0.3|\nEJ 0 ket 50|EJ 7 LSD 0.3|EJ 10 LSD 0.3|EJ 14 ket 50|EJ 17 PCP 5|EJ 23 PCP 5|EJ 28 ket 50|\nEJ 30 LSD 0.3|EJ 36 PCP 5|EJ 73 amphet 4|EJ 77 DOI 2|EJ 79 DOI 2|EM 0 amphet 4|ES 0 LSD 0.3|\nES 5 ket 50|ES 6 PCP 5|ES 7 DOI 2|ES 11 amphet 4|ES 12 LSD 0.3|ES 18 DOI 2|ER 0 DOI 2|\nER 3 ket 50|ER 5 PCP 5|ER 6 LSD 0.3|ER 7 amphet 4|ER 11 DOI 2|ER 13 DOI 2|ER 14 PCP 5|\nFA 0 ket 50|FA 3 LSD 0.3|FA 7 amphet 4|FA 53 ket 25|FA 63 ket 25|FA 74 ket 25|FA 133 ket 25|\nFA 143 ket 25|FB 0 LSD 0.3|FB 3 ket 25|FB 5 LSD 0.3|FB 7 ket 25|FB 9 amphet 4|FB 13 ket 25|\nFB 15 ket 25|FB 19 LSD 0.3|FB 23 DOI 2|FB 30 PCP 5|FC 0 LSD 0.3|FC 3 ket 25|FC 5 LSD 0.3|\nFC 7 ket 25|FC 9 amphet 4|FC 13 ket 25|FD 0 DOI 2|FD 7 LSD 0.3|FD 12 ket 25|FD 14 LSD 0.3|\nFD 17 amphet 4\"\"\"\n\n\ndef table_s5():\n    rows = [r.split() for r in TABLE_S5.replace(\"\\n\", \"\").split(\"|\")]\n    t = pd.DataFrame(rows, columns=[\"name\", \"day\", \"treatment\", \"dose\"])\n    t[\"day\"] = t[\"day\"].astype(int)\n    t[\"treatment\"] = t[\"treatment\"].replace({\"ket\": \"ketamine\", \"amphet\": \"amphetamine\"})\n    t[\"dose\"] = t[\"dose\"].astype(float)\n    return t\n\n\ndef read_bytes(path):\n    with fsspec.open(BASE + path, \"rb\") as f:\n        return f.read()\n\n\ndef read_table(name):\n    return pd.read_csv(io.BytesIO(read_bytes(f\"Tables/{name}.csv\")))\n\n\ndef tables():\n    \"\"\"All seven tables, and the sessions joined with animals and Table S5.\"\"\"\n    t = {k: read_table(k) for k in\n         [\"animals\", \"sessions\", \"taxis\", \"neurons\", \"lfps\", \"channels\", \"wires\"]}\n    s = t[\"sessions\"].merge(t[\"animals\"][[\"animal_id\", \"name\"]], on=\"animal_id\")\n    s5 = table_s5()\n    s = s.merge(s5[[\"name\", \"day\", \"dose\", \"treatment\"]].rename(columns={\"treatment\": \"t5\"}),\n                on=[\"name\", \"day\"], how=\"left\")\n    s[\"in_paper\"] = s[\"t5\"].notna()\n    s[\"drug_class\"] = s[\"treatment\"].map(CLASS)\n    t[\"sessions_x\"] = s\n    return t\n\n\ndef lfp_index(t):\n    \"\"\"One row per LFP file, with its wire, structure, session and time axis.\"\"\"\n    L = (t[\"lfps\"].merge(t[\"channels\"], on=\"channel_id\")\n         .merge(t[\"wires\"], on=\"wire_id\").merge(t[\"sessions_x\"], on=\"session_id\"))\n    L[\"struct\"] = L[\"location\"].map(SHORT)\n    L[\"ob\"] = L[\"location_paxinos\"].isin(OB_LABELS)\n    L[\"period\"] = np.where(L[\"state\"] == \"baseline\", \"baseline\", \"drug\")\n    return L\n\n\ndef load_neurons(t):\n    \"\"\"Units with their spikes, waveform, session, structure and cell type.\"\"\"\n    m = sio.loadmat(io.BytesIO(read_bytes(\"neurons.mat\")))\n    n = t[\"neurons\"].merge(t[\"channels\"], on=\"channel_id\").merge(t[\"wires\"], on=\"wire_id\")\n    n = n.merge(t[\"sessions_x\"], on=[\"session_id\", \"animal_id\"])\n    ids = m[\"neuron_id\"].ravel().astype(int)\n    order = {v: i for i, v in enumerate(ids)}\n    idx = n[\"neuron_id\"].map(order).values\n    n[\"pre\"] = [m[\"spiketimes\"][i, 0].ravel() for i in idx]\n    n[\"post\"] = [m[\"spiketimes\"][i, 1].ravel() for i in idx]\n    n[\"wave\"] = [m[\"waveforms\"][i, 0].ravel() for i in idx]\n    n[\"wave_t\"] = [m[\"waveforms_taxis\"][i, 0].ravel() for i in idx]\n    n[\"struct\"] = n[\"location\"].map(SHORT)\n    return n\n\n\n# ---------------------------------------------------------------- firing rates\n\ndef bin_counts(spikes, win, width=BIN_S):\n    edges = np.arange(win[0], win[1] + width / 2, width)\n    return np.histogram(spikes, edges)[0]\n\n\ndef rate_measures(n):\n    \"\"\"Per unit: rank-sum modulation (paper, Statistics: ranksum on 10-s counts, alpha 0.01)\n    and mean standardized drug-window rate (paper, Spike train analysis: subtract the mean\n    baseline rate, divide by its SD).\"\"\"\n    out = []\n    for pre, post in zip(n[\"pre\"], n[\"post\"]):\n        b = bin_counts(pre, BASE_WIN) / BIN_S\n        d = bin_counts(post, DRUG_WIN) / BIN_S\n        p = stats.ranksums(d, b).pvalue if (b.any() or d.any()) else 1.0\n        sd = b.std(ddof=1)\n        z = (d.mean() - b.mean()) / sd if sd > 0 else np.nan\n        mod = 0 if p >= 0.01 else (1 if np.median(d) > np.median(b) else -1)\n        if p < 0.01 and np.median(d) == np.median(b):\n            mod = 1 if d.mean() > b.mean() else -1\n        out.append((b.mean(), d.mean(), p, mod, z))\n    return pd.DataFrame(out, columns=[\"base_rate\", \"drug_rate\", \"p\", \"mod\", \"z\"], index=n.index)\n\n\ndef mixed_test(df, value, fixed=None, groups=\"animal_id\", vc=(\"session_id\",)):\n    \"\"\"Nested ANOVA read as a linear mixed model (claims file, open detail 2): random\n    intercepts for animal and for session within animal. With fixed=None it tests whether\n    the mean of `value` differs from zero; otherwise the coefficient of the 0/1 column.\"\"\"\n    import statsmodels.formula.api as smf\n    d = df.dropna(subset=[value]).copy()\n    formula = f\"{value} ~ 1\" if fixed is None else f\"{value} ~ {fixed}\"\n    vcf = {v: f\"0 + C({v})\" for v in vc}\n    try:\n        r = smf.mixedlm(formula, d, groups=d[groups], vc_formula=vcf).fit(reml=True)\n        name = \"Intercept\" if fixed is None else fixed\n        return float(r.params[name]), float(r.pvalues[name])\n    except Exception as e:  # reported, never a silent default\n        return np.nan, f\"fit failed: {type(e).__name__}\"\n\n\ndef bhattacharyya(a, b):\n    \"\"\"Closed-form Bhattacharyya distance of two bivariate normals with the sample means and\n    covariances of the point sets a and b (criterion of fig2i-bhattacharyya-distances).\"\"\"\n    m1, m2 = a.mean(0), b.mean(0)\n    s1, s2 = np.cov(a.T), np.cov(b.T)\n    s = (s1 + s2) / 2\n    dm = m1 - m2\n    return float(dm @ np.linalg.solve(s, dm) / 8\n                 + 0.5 * np.log(np.linalg.det(s) / np.sqrt(np.linalg.det(s1) * np.linalg.det(s2))))\n\n\n# ---------------------------------------------------------------- waveform features\n\ndef _fwhm(t, w, i):\n    \"\"\"Full width at half the height of the extremum w[i] (w already signed so w[i] > 0).\"\"\"\n    h = w[i] / 2\n    lo = i\n    while lo > 0 and w[lo] > h:\n        lo -= 1\n    hi = i\n    while hi < len(w) - 1 and w[hi] > h:\n        hi += 1\n    def cross(a, b):\n        if w[a] == w[b]:\n            return t[a]\n        return t[a] + (h - w[a]) * (t[b] - t[a]) / (w[b] - w[a])\n    return cross(hi - 1, hi) - cross(lo, lo + 1) if hi > lo + 1 else np.nan\n\n\ndef waveform_features(wave, wave_t):\n    \"\"\"Valley width, peak width (both FWHM) and peak-to-valley time in microseconds (paper,\n    Spike sorting). The time axis is in microseconds for Neuralynx units and in seconds for\n    OpenEphys units (see the finding cell); values below 1 are taken as seconds. The valley is\n    the minimum and the peak the maximum after it.\"\"\"\n    t = np.asarray(wave_t, float)\n    if np.nanmax(np.abs(t)) < 1:\n        t = t * 1e6\n    w = np.asarray(wave, float)\n    iv = int(np.argmin(w))\n    if iv >= len(w) - 1:\n        return np.nan, np.nan, np.nan\n    ip = iv + int(np.argmax(w[iv:]))\n    vw = _fwhm(t, -(w - np.median(w[:3])), iv)\n    pw = _fwhm(t, w - w[iv:ip + 1].min() * 0 - np.median(w[:3]), ip) if w[ip] > np.median(w[:3]) else np.nan\n    return vw, pw, t[ip] - t[iv]\n\n\ndef fuzzy_cmeans(x, k=2, m=2.0, seed=0, iters=300):\n    \"\"\"Fuzzy k-means (Bezdek), fuzzifier m = 2 (standard). Returns memberships (n, k).\"\"\"\n    rng = np.random.default_rng(seed)\n    u = rng.dirichlet(np.ones(k), size=len(x))\n    for _ in range(iters):\n        um = u ** m\n        c = um.T @ x / um.sum(0)[:, None]\n        d = np.linalg.norm(x[:, None, :] - c[None], axis=2) + 1e-12\n        new = 1 / ((d[:, :, None] / d[:, None, :]) ** (2 / (m - 1))).sum(2)\n        if np.abs(new - u).max() < 1e-8:\n            u = new\n            break\n        u = new\n    return u, c\n\n\n# ---------------------------------------------------------------- LFP reading\n\ndef read_lfp(lfp_id):\n    m = sio.loadmat(io.BytesIO(read_bytes(f\"LFPs/lfp-{lfp_id:05d}.mat\")))\n    return m[\"lfp\"].ravel().astype(np.float32)\n\n\ndef read_taxis(taxis_id):\n    m = sio.loadmat(io.BytesIO(read_bytes(f\"Timeaxes/taxis-{taxis_id:03d}.mat\")))\n    return m[\"lfp_taxis\"].ravel(), float(m[\"fs\"].ravel()[0])\n\n\ndef read_many(ids, fn=read_lfp, threads=16):\n    with ThreadPoolExecutor(threads) as ex:\n        return list(ex.map(fn, ids))\n\n\n# ---------------------------------------------------------------- IRASA and the peak model\n\n# IRASA resampling factors: 1.1 to 1.9 in steps of 0.05 (claims file, open detail 3,\n# \"standard set of the IRASA paper\"; Wen and Liu 2016).\nH_SET = np.round(np.arange(1.1, 1.9001, 0.05), 2)\nWIN_S = 8.0  # paper, LFP power spectral densities: \"50%-overlapping 8-s windows\"\nFIT_BAND = (60.0, 250.0)  # claims file, open detail 5 (standard choice)\n\n\ndef _resample(x, h):\n    fr = Fraction(float(h)).limit_denominator(20)\n    return signal.resample_poly(x, fr.numerator, fr.denominator, axis=-1)\n\n\ndef irasa_windows(x, fs, band=(20.0, 260.0), h_set=H_SET, step_frac=0.5):\n    \"\"\"IRASA in 8-s windows with 50% overlap on one signal x (fs Hz).\n\n    Each factor h resamples the whole signal up by h and down by 1/h once; the window that\n    starts at sample s in x is taken from sample round(s*h) (or round(s/h)) of the resampled\n    signal, with the original window length, as in Wen and Liu (2016). Returns frequencies in\n    `band`, the mixed power S(f) and the fractal power S_fractal(f), each (windows, freqs).\"\"\"\n    n = int(round(WIN_S * fs))\n    step = int(n * step_frac)\n    starts = np.arange(0, len(x) - n + 1, step)\n    f = np.fft.rfftfreq(n, 1 / fs)\n    sel = (f >= band[0]) & (f <= band[1])\n    win = signal.windows.hann(n).astype(np.float32)\n    norm = 1.0 / (fs * (win ** 2).sum())\n\n    def spec(y, st):\n        idx = st[:, None] + np.arange(n)[None]\n        seg = y[idx]\n        seg = seg - seg.mean(1, keepdims=True)\n        return (np.abs(np.fft.rfft(seg * win, axis=1)[:, sel]) ** 2) * norm\n\n    mixed = spec(x, starts)\n    frac = np.empty((len(h_set),) + mixed.shape, np.float32)\n    for k, h in enumerate(h_set):\n        up = _resample(x, h)\n        dn = _resample(x, 1 / h)\n        su = np.minimum(np.round(starts * h).astype(int), len(up) - n)\n        sd = np.round(starts / h).astype(int)\n        ok = sd + n <= len(dn)\n        pd_ = np.full_like(mixed, np.nan)\n        pd_[ok] = spec(dn, sd[ok])\n        frac[k] = np.sqrt(spec(up, su) * pd_)\n    fractal = np.nanmedian(frac, axis=0)\n    return f[sel], mixed, fractal, starts / fs\n\n\ndef peak_model(f, a1, a2, a3, a4, a5):\n    \"\"\"Gaussian peak a1*exp(-((f-a2)/a3)^2) (paper, Figure S7 legend) plus a linear background\n    a4*f + a5 (claims file, open detail 3). f in Hz; a4 per 100 Hz so its bound of -1 to 1\n    applies on a scale comparable with a5 (assumption, see the record).\"\"\"\n    return a1 * np.exp(-((f - a2) / a3) ** 2) + a4 * (f - FIT_BAND[0]) / 100.0 + a5\n\n\n# Detection limits, paper, Methods, LFP power spectral densities (\"typical conditions\").\nLIMITS = dict(r2=0.2, a1=(2, 100), a2=(90, 170), a3=(1, 20), a4=(-1, 1), a5=(-10, 10))\n\n\ndef fit_peak(f, s_db):\n    \"\"\"Least-squares fit of the peak model to one dB-fractal spectrum over FIT_BAND. The\n    start puts the peak at the largest value within 90 to 170 Hz. Returns a1..a5, R2.\"\"\"\n    sel = (f >= FIT_BAND[0]) & (f <= FIT_BAND[1])\n    ff, yy = f[sel], s_db[sel]\n    if not np.all(np.isfinite(yy)):\n        return (np.nan,) * 6\n    hb = (ff >= 90) & (ff <= 170)\n    i0 = np.argmax(np.where(hb, yy, -np.inf))\n    p0 = [max(yy[i0] - np.median(yy), 0.5), ff[i0], 8.0, 0.0, float(np.median(yy))]\n    lo = [0, FIT_BAND[0], 0.5, -50, -50]\n    hi = [200, FIT_BAND[1], 60, 50, 50]\n    p0 = np.clip(p0, np.array(lo) + 1e-6, np.array(hi) - 1e-6)\n    try:\n        p, _ = optimize.curve_fit(peak_model, ff, yy, p0=p0, bounds=(lo, hi), maxfev=4000)\n    except (RuntimeError, ValueError):\n        return (np.nan,) * 6\n    res = yy - peak_model(ff, *p)\n    r2 = 1 - (res ** 2).sum() / ((yy - yy.mean()) ** 2).sum()\n    return (*p, r2)\n\n\ndef detected(row):\n    L = LIMITS\n    return bool(row[\"r2\"] > L[\"r2\"] and L[\"a1\"][0] < row[\"a1\"] < L[\"a1\"][1]\n                and L[\"a2\"][0] < row[\"a2\"] < L[\"a2\"][1] and L[\"a3\"][0] < row[\"a3\"] < L[\"a3\"][1]\n                and L[\"a4\"][0] < row[\"a4\"] < L[\"a4\"][1] and L[\"a5\"][0] < row[\"a5\"] < L[\"a5\"][1])\n\n\n# ---------------------------------------------------------------- band-limited phase\n\ndef fir_band(fs, lo, hi, order=64):\n    \"\"\"64-order FIR (fir1-like, Hamming window), used forwards and backwards (paper,\n    Instantaneous phase and amplitude).\"\"\"\n    return signal.firwin(order + 1, [lo, hi], pass_zero=False, fs=fs)\n\n\ndef analytic(x, fs, lo, hi):\n    b = fir_band(fs, lo, hi)\n    return signal.hilbert(signal.filtfilt(b, [1.0], x))\n\n\ndef circ_vmpar(phases):\n    \"\"\"Von Mises mean and kappa as CircStat circ_vmpar (circ_kappa of the resultant length).\"\"\"\n    z = np.exp(1j * np.asarray(phases)).mean()\n    r, mu = np.abs(z), np.angle(z)\n    return mu, circ_kappa(r, len(phases))\n\n\ndef circ_kappa(r, n):\n    if r < 0.53:\n        k = 2 * r + r ** 3 + 5 * r ** 5 / 6\n    elif r < 0.85:\n        k = -0.4 + 1.39 * r + 0.43 / (1 - r)\n    else:\n        k = 1 / (r ** 3 - 4 * r ** 2 + 3 * r)\n    if n < 15 and n > 1:\n        k = max(k - 2 / (n * k), 0) if k < 2 else (n - 1) ** 3 * k / (n ** 3 + n)\n    return k\n\n\ndef rayleigh_p(phases):\n    \"\"\"Rayleigh test p-value as CircStat circ_rtest.\"\"\"\n    n = len(phases)\n    if n == 0:\n        return np.nan\n    r = np.abs(np.exp(1j * np.asarray(phases)).sum()) / n\n    R = n * r\n    z = R ** 2 / n\n    return float(np.exp(np.sqrt(1 + 4 * n + 4 * (n ** 2 - R ** 2)) - (1 + 2 * n)))\n"
}
```

```
File created successfully at: entries/brys-2023/brys.py (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/brys-2023/brys.py",
 "old_string": "    vw = _fwhm(t, -(w - np.median(w[:3])), iv)\n    pw = _fwhm(t, w - w[iv:ip + 1].min() * 0 - np.median(w[:3]), ip) if w[ip] > np.median(w[:3]) else np.nan\n    return vw, pw, t[ip] - t[iv]",
 "new_string": "    # Half heights are measured from zero (standard choice; the paper gives no baseline).\n    vw = _fwhm(t, -w, iv)\n    pw = _fwhm(t, w, ip) if w[ip] > 0 else np.nan\n    return vw, pw, t[ip] - t[iv]"
}
```

```
The file entries/brys-2023/brys.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && source dev/bin/activate && cd entries/brys-2023 && python - <<'EOF'
import time, numpy as np, pandas as pd, brys, resource
t0=time.time()
t=brys.tables(); n=brys.load_neurons(t); print('load',time.time()-t0, len(n))
r=brys.rate_measures(n); n=n.join(r)
print(n.groupby(['drug_class','in_paper']).size())
n.drop(columns=['pre','post','wave','wave_t']).to_pickle('/tmp/claude/n.pkl') if False else None
for inp in [True, None]:
    nn=n if inp is None else n[n.in_paper]
    g=nn.groupby('drug_class')['mod'].agg(inh=lambda m:(m==-1).mean()*100, exc=lambda m:(m==1).mean()*100, N='size')
    print(g.round(1))
print(pd.crosstab([n.drug_class],[n.struct]))
print(pd.crosstab([n.struct],[n.cell_type]))
print(n.z.describe())
f=np.array([brys.waveform_features(w,tt) for w,tt in zip(n.wave,n.wave_t)])
print(pd.DataFrame(f,columns=['vw','pw','pv']).groupby(n.cell_type.values).median())
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
```

```
Wed Dec 16 19:41:36 UTC 2026
load 11.290836095809937 354
drug_class   in_paper
5-HT2A       True        139
NMDA         True        152
amphetamine  False        21
             True         42
dtype: int64
              inh   exc    N
drug_class                  
5-HT2A       57.6   9.4  139
NMDA         22.4  50.0  152
amphetamine  19.0  61.9   42
              inh   exc    N
drug_class                  
5-HT2A       57.6   9.4  139
NMDA         22.4  50.0  152
amphetamine  17.5  60.3   63
struct       OC  OFC  SMC  TAA  aTh  dStr  iTh  mPFC  sTh  vStr
drug_class                                                     
[... 29 more lines not kept]
```

**Agent**

Spike measures run in 11 s. First look: 5-HT2A 58% inhibited / 9% excited, NMDA 22% / 50%, amphetamine 19% / 62% (paper: 65/8, 40/40, 32/46). Now benchmarking IRASA on one bipolar LFP.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd entries/brys-2023 && python - <<'EOF'
import time, numpy as np, pandas as pd, brys, resource
t=brys.tables(); L=brys.lfp_index(t)
L.drop(columns=[]).to_pickle('/tmp/claude/L.pkl') if False else None
# a ketamine session, vStr
s=L[(L.session_id==78)&(L.struct=='vStr')]
print(s.groupby(['hemisphere','period']).size())
ss=s[(s.hemisphere==s.hemisphere.iloc[0])]
for per in ['baseline','drug']:
    q=ss[ss.period==per].sort_values('wire_id').iloc[:2]
    t0=time.time(); x=brys.read_many(q.lfp_id.tolist()); tx,fs=brys.read_taxis(int(q.taxis_id.iloc[0])); t1=time.time()
    print(per,'read',round(t1-t0,1),fs,tx[0],tx[-1],len(x[0]))
    bp=x[0]-x[1]
    f,mix,frac,st=brys.irasa_windows(bp,fs); t2=time.time(); print('irasa',round(t2-t1,1),mix.shape)
    db=10*np.log10(mix/frac)
    fits=[brys.fit_peak(f,d) for d in db]; t3=time.time(); print('fit',round(t3-t2,1))
    df=pd.DataFrame(fits,columns=['a1','a2','a3','a4','a5','r2']); df['det']=df.apply(brys.detected,axis=1)
    print(df.det.mean(), df[df.det].a2.median(), df[df.det].a1.median()); print(df.describe().round(2))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
```

```
Exit code 1
hemisphere  period  
left        baseline    2
            drug        2
right       baseline    1
            drug        1
dtype: int64
baseline read 4.0 2000.0 -2100.0 -300.0 3600001
Traceback (most recent call last):
  File "<stdin>", line 12, in <module>
IndexError: list index out of range
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd entries/brys-2023 && python - <<'EOF'
import time, numpy as np, pandas as pd, brys, resource
t=brys.tables(); L=brys.lfp_index(t)
ss=L[(L.session_id==78)&(L.struct=='vStr')&(L.hemisphere=='left')]
for per in ['baseline','drug']:
    q=ss[ss.period==per].sort_values('wire_id').iloc[:2]
    t0=time.time(); x=brys.read_many(q.lfp_id.tolist()); tx,fs=brys.read_taxis(int(q.taxis_id.iloc[0])); t1=time.time()
    print(per,'read',round(t1-t0,1),fs,tx[0],tx[-1],len(x[0]))
    bp=x[0]-x[1]
    f,mix,frac,st=brys.irasa_windows(bp,fs); t2=time.time(); print('irasa',round(t2-t1,1),mix.shape)
    db=10*np.log10(mix/frac)
    fits=[brys.fit_peak(f,d) for d in db]; t3=time.time(); print('fit',round(t3-t2,1))
    df=pd.DataFrame(fits,columns=['a1','a2','a3','a4','a5','r2']); df['det']=df.apply(brys.detected,axis=1)
    print(df.det.mean(), df[df.det].a2.median(), df[df.det].a1.median()); print(df.describe().round(2))
    m=db.mean(0); print(np.round(m[(f>100)&(f<200)][::40],2))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
```

```
baseline read 3.5 2000.0 -2100.0 -300.0 3600001
irasa 3.6 (449, 1921)
fit 4.8
0.0 nan nan
           a1      a2      a3      a4      a5      r2
count  449.00  449.00  449.00  449.00  449.00  449.00
mean     3.71  130.74    3.94    0.15   -0.78    0.01
std      2.17   25.12    6.47    0.47    0.80    0.01
min      0.00   60.00    0.50   -2.02   -5.42    0.00
25%      2.03  110.07    0.65   -0.12   -1.03    0.00
50%      3.21  131.48    1.89    0.13   -0.75    0.01
75%      4.92  149.45    4.41    0.40   -0.48    0.01
max     11.39  202.20   57.27    2.10    4.99    0.18
[-0.19 -1.29 -0.17 -0.42 -0.56 -0.52 -0.4  -0.77 -0.73 -0.77  0.33 -0.51
 -0.93 -0.49 -0.75  0.1  -0.84 -0.35 -0.44 -0.67]
drug read 3.9 2000.0 1800.0 3600.0 3600001
irasa 3.6 (449, 1921)
fit 1.7
0.0 nan nan
           a1      a2      a3      a4      a5      r2
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd entries/brys-2023 && python - <<'EOF'
import numpy as np, pandas as pd, brys
t=brys.tables(); L=brys.lfp_index(t)
L.to_pickle('/tmp/claude/L.pkl') if False else None
g=L[L.period=='drug'].groupby(['session_id','struct','hemisphere']).size()
print(g.describe()); print(g.value_counts().sort_index())
print('files',len(L), 'GB est', len(L)*11.4/1000)
for cap in [3,4,5,6,8]:
    c=np.minimum(g,cap); c=c[c>=2]; print(cap,'files',2*c.sum(),'pairs',(c*(c-1)//2).sum(),'groups',len(c))
print(L.groupby('system').size())
EOF
```

```
count    764.000000
mean       6.666230
std        4.597265
min        1.000000
25%        3.000000
50%        6.000000
75%        9.000000
max       20.000000
dtype: float64
1     106
2      79
3      39
4      80
5      33
6      65
7      70
8      59
9      51
10     21
11     51
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> brys.py <<'EOF'


# ---------------------------------------------------------------- per-structure HFO detection

MAX_WIRES = 4  # wires per structure and hemisphere (assumption, for run time; see the record)
H_FAST = np.round(np.arange(1.1, 1.9001, 0.1), 2)  # 9 factors (deviation, for run time)
DS_FS = 1000.0  # OpenEphys LFPs (2000 Hz) are decimated by 2 (standard)


def _prep(x, fs):
    if fs > 1500:
        return signal.decimate(x, 2, ftype="fir", zero_phase=True).astype(np.float32), fs / 2
    return x, fs


def _window_ffts(y, starts, n, win, sel):
    idx = starts[:, None] + np.arange(n)[None]
    seg = y[idx]
    seg = seg - seg.mean(1, keepdims=True)
    return np.fft.rfft(seg * win, axis=1)[:, sel].astype(np.complex64)


def group_spectra(xs, fs, band=(20.0, 260.0), h_set=H_FAST, step_frac=1.0):
    """dB-fractal spectra of every bipolar pair of the monopolar signals xs, averaged over
    pairs, per 8-s window (paper, LFP power spectral densities). Resampling is linear, so each
    pair's resampled window is the difference of its electrodes' resampled windows; the IRASA
    geometric mean and median over h are then taken per pair, as for a bipolar series.
    step_frac 1.0 takes non-overlapping windows (deviation, for run time)."""
    n = int(round(WIN_S * fs))
    starts = np.arange(0, min(len(x) for x in xs) - n + 1, int(n * step_frac))
    f = np.fft.rfftfreq(n, 1 / fs)
    sel = (f >= band[0]) & (f <= band[1])
    win = signal.windows.hann(n).astype(np.float32)
    norm = 1.0 / (fs * (win ** 2).sum())
    k = len(xs)
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    mix = [_window_ffts(x, starts, n, win, sel) for x in xs]
    frac = np.empty((len(pairs), len(h_set), len(starts), sel.sum()), np.float32)
    for hi, h in enumerate(h_set):
        ups, dns = [], []
        for x in xs:
            up = _resample(x, h)
            dn = _resample(x, 1 / h)
            su = np.minimum(np.round(starts * h).astype(int), len(up) - n)
            sd = np.minimum(np.round(starts / h).astype(int), len(dn) - n)
            ups.append(_window_ffts(up, su, n, win, sel))
            dns.append(_window_ffts(dn, sd, n, win, sel))
        for pi, (i, j) in enumerate(pairs):
            pu = np.abs(ups[i] - ups[j]) ** 2
            pdn = np.abs(dns[i] - dns[j]) ** 2
            frac[pi, hi] = np.sqrt(pu * pdn)
    fr = np.median(frac, axis=1)
    db = np.stack([10 * np.log10((np.abs(mix[i] - mix[j]) ** 2) / fr[pi])
                   for pi, (i, j) in enumerate(pairs)])
    return f[sel], db  # db: (pairs, windows, freqs)


def fit_windows(f, db_mean):
    rows = [fit_peak(f, d) for d in db_mean]
    df = pd.DataFrame(rows, columns=["a1", "a2", "a3", "a4", "a5", "r2"])
    df["det"] = [detected(r) for _, r in df.iterrows()]
    return df


def process_group(rows, taxis_id):
    """One session, structure and hemisphere, one period: read up to MAX_WIRES wires (lowest
    wire ids, a standard choice), return the window fits, the mean spectrum over windows and
    the pair-averaged spectra per window (for pooling hemispheres)."""
    rows = rows.sort_values("wire_id").iloc[:MAX_WIRES]
    xs = read_many(rows["lfp_id"].tolist(), threads=8)
    tx, fs = read_taxis(int(taxis_id))
    out = [_prep(x, fs) for x in xs]
    xs, fs2 = [o[0] for o in out], out[0][1]
    f, db = group_spectra(xs, fs2)
    m = db.mean(0)
    return dict(f=f, fits=fit_windows(f, m), mean_spec=m.mean(0), win_spec=m.astype(np.float32),
                t0=float(tx[0]), fs=fs, n_wires=len(xs), n_pairs=db.shape[0])
EOF
cd $TMPDIR && source dev/bin/activate && cd entries/brys-2023 && python - <<'EOF'
import time, numpy as np, pandas as pd, brys, resource
t=brys.tables(); L=brys.lfp_index(t)
for sess,st in [(78,'OC'),(78,'mPFC'),(76,'vStr')]:
  g=L[(L.session_id==sess)&(L.struct==st)]
  hemi=g.groupby('hemisphere').size().idxmax(); g=g[g.hemisphere==hemi]
  for per in ['baseline','drug']:
    q=g[g.period==per]; t0=time.time()
    r=brys.process_group(q,q.taxis_id.iloc[0]); 
    d=r['fits']; print(sess,st,per,r['n_wires'],r['fs'],'t',round(time.time()-t0,1),'det',d.det.mean().round(3),'r2 med',d.r2.median().round(3),'a2',d[d.det].a2.median(),'a1',d[d.det].a1.median())
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
```

```
78 OC baseline 4 2000.0 t 8.5 det 0.089 r2 med 0.114 a2 131.95925789479202 a1 6.077110996807342
78 OC drug 4 2000.0 t 8.9 det 0.009 r2 med 0.034 a2 146.58053936664462 a1 8.164691524296437
78 mPFC baseline 4 2000.0 t 8.5 det 0.124 r2 med 0.11 a2 133.47730414718166 a1 5.994655401541131
78 mPFC drug 4 2000.0 t 9.6 det 0.138 r2 med 0.033 a2 145.7791059937177 a1 9.630257440189862
76 vStr baseline 2 2000.0 t 6.7 det 0.0 r2 med 0.009 a2 nan a1 nan
76 vStr drug 2 2000.0 t 6.7 det 0.0 r2 med 0.047 a2 nan a1 nan
0.721256 GB
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd entries/brys-2023 && python - <<'EOF'
import time, numpy as np, pandas as pd, brys
t=brys.tables(); L=brys.lfp_index(t)
g=L[(L.session_id==78)&(L.struct=='mPFC')]
hemi=g.groupby('hemisphere').size().idxmax(); g=g[(g.hemisphere==hemi)&(g.period=='drug')]
r=brys.process_group(g,g.taxis_id.iloc[0]); f=r['f']; m=r['mean_spec']
for a in range(60,255,10): print(a, round(float(m[(f>=a)&(f<a+10)].mean()),2), end=' | ')
print()
d=r['fits']; print(d.describe().round(2))
w=r['win_spec']; i=int(np.argmax(d.a1.values))
sel=(f>=60)&(f<=250)
print(d.iloc[i]); print(np.round(w[i][sel][::40],1))
print('std of window spectrum in 200-250', w[:, (f>200)&(f<250)].std(1).mean())
EOF
```

```
60 -0.52 | 70 -0.41 | 80 -0.73 | 90 -0.79 | 100 -0.72 | 110 -0.74 | 120 -0.45 | 130 -0.08 | 140 1.13 | 150 0.41 | 160 -0.34 | 170 -0.61 | 180 -0.7 | 190 -0.43 | 200 -0.32 | 210 -0.7 | 220 -0.63 | 230 -0.57 | 240 -0.24 | 250 0.23 | 
           a1      a2      a3      a4      a5      r2
count  225.00  225.00  225.00  225.00  225.00  225.00
mean     4.25  132.19    9.00    0.29   -1.05    0.11
std      3.21   28.04   12.08    0.99    1.83    0.14
min      0.48   60.00    0.50   -3.21   -8.50    0.00
25%      1.87  107.03    0.97   -0.24   -1.71    0.01
50%      3.03  144.01    3.47    0.37   -1.03    0.03
75%      5.48  149.05   14.06    0.78   -0.27    0.15
max     17.31  214.39   60.00    6.04    5.66    0.47
a1       17.3076
a2     159.93049
a3      0.991732
a4      0.623296
a5     -1.195342
r2      0.144789
det        False
Name: 203, dtype: object
[-3.2  2.4 -5.7 -0.3 11.   2.7 -6.9  2.1  4.5 -0.8 -2.2 -1.4 -3.5  4.8
 -0.2 -0.2  1.4 -5.3  4.2 -1.  17.9 -1.1 -8.7  1.1  3.1 -0.1 -0.7 -1.4
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in "https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/external/irasa/amri_sig_fractal.m" "https://api.github.com/search/code?q=amri_sig_fractal" "https://raw.githubusercontent.com/neurodsp-tools/neurodsp/main/neurodsp/aperiodic/irasa.py" "https://raw.githubusercontent.com/raphaelvallat/yasa/master/yasa/spectral.py"; do echo "== $u"; curl -sL -m 20 "$u" | head -c 300; echo; done
```

```
== https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/external/irasa/amri_sig_fractal.m
404: Not Found
== https://api.github.com/search/code?q=amri_sig_fractal
{
  "message": "Requires authentication",
  "documentation_url": "https://docs.github.com/rest",
  "status": "401"
}
== https://raw.githubusercontent.com/neurodsp-tools/neurodsp/main/neurodsp/aperiodic/irasa.py
"""The IRASA algorithm for separating periodic and aperiodic activity."""

import fractions

import numpy as np

from scipy import signal
from scipy.optimize import curve_fit

from neurodsp.spectral import compute_spectrum, trim_spectrum
from neurodsp.utils.decorators import multidim
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 20 "https://api.github.com/repos/fieldtrip/fieldtrip/contents/external" | grep -o '"name": "[^"]*"' | head -80 | tr '\n' ' '; echo; curl -sL -m 20 https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/ft_freqanalysis.m | grep -n -i "irasa\|fractal" | head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 20 https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/specest/ft_specest_irasa.m > irasa.m; grep -n -i "auto\|0.9\|nsub\|windowlength\|heuristic\|overlap\|hset\|1.1" irasa.m | head -40; git ls-remote https://github.com/fieldtrip/fieldtrip HEAD
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 100,140p irasa.m; sed -n 280,345p irasa.m
```

```
end
elseif ~strcmp(weightopt, 'mean')
  ft_warning('no dpss tapers are specified, so the value %s of weightopt does not have an effect', weightopt);
end

% the original implementation uses a windowed (pwelch like) estimation technique,
% where - per epoch - the data are chunked into 10 sub-windows, with a length of
% 'nextpow2' times of (0.9*nsmp) samples. 

verbose = istrue(verbose); % if the calling function has 'yes'/'no'/etc

% check output option
if ~strcmp(output, {'fractal','original'})
  ft_error('The current version ft_specest_irasa outputs ''fractal'' or ''original'' power only. For more information about the update, see https://www.fieldtriptoolbox.org/example/irasa/');
end

% this does not work on data that is not single or double precision
if ~isa(dat, 'double')
  ft_info('Casting data to double precision')
  dat = cast(dat, 'double');
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "def group_spectra" -A 45 entries/brys-2023/brys.py | head -5
```

```
Wed Dec 16 19:46:47 UTC 2026
388:def group_spectra(xs, fs, band=(20.0, 260.0), h_set=H_FAST, step_frac=1.0):
389-    """dB-fractal spectra of every bipolar pair of the monopolar signals xs, averaged over
390-    pairs, per 8-s window (paper, LFP power spectral densities). Resampling is linear, so each
391-    pair's resampled window is the difference of its electrodes' resampled windows; the IRASA
392-    geometric mean and median over h are then taken per pair, as for a bipolar series.
```

**Agent calls Read**

```json
{
 "file_path": "entries/brys-2023/brys.py",
 "offset": 370
}
```

```
370	MAX_WIRES = 4  # wires per structure and hemisphere (assumption, for run time; see the record)
371	H_FAST = np.round(np.arange(1.1, 1.9001, 0.1), 2)  # 9 factors (deviation, for run time)
372	DS_FS = 1000.0  # OpenEphys LFPs (2000 Hz) are decimated by 2 (standard)
373	
374	
375	def _prep(x, fs):
376	    if fs > 1500:
377	        return signal.decimate(x, 2, ftype="fir", zero_phase=True).astype(np.float32), fs / 2
378	    return x, fs
379	
380	
381	def _window_ffts(y, starts, n, win, sel):
382	    idx = starts[:, None] + np.arange(n)[None]
383	    seg = y[idx]
384	    seg = seg - seg.mean(1, keepdims=True)
385	    return np.fft.rfft(seg * win, axis=1)[:, sel].astype(np.complex64)
386	
387	
388	def group_spectra(xs, fs, band=(20.0, 260.0), h_set=H_FAST, step_frac=1.0):
389	    """dB-fractal spectra of every bipolar pair of the monopolar signals xs, averaged over
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/brys-2023 && python3 - <<'EOF'
src=open('brys.py').read()
a=src.index('def group_spectra'); b=src.index('def fit_windows')
new='''N_SUB = 10  # sub-windows per window, as the original IRASA code (see SUB_NOTE)
WIN_STRIDE_S = 16.0  # an 8-s window every 16 s (deviation, for run time)
SUB_NOTE = ("FieldTrip specest/ft_specest_irasa.m at commit ca6a597: 'the original "
            "implementation uses a windowed (pwelch like) estimation technique, where - per "
            "epoch - the data are chunked into 10 sub-windows, with a length of nextpow2 times "
            "of (0.9*nsmp) samples' (windownsample = 2^floor(log2(nsmp*0.9))).")


def group_spectra(xs, fs, band=(20.0, 260.0), h_set=H_FAST, stride_s=WIN_STRIDE_S):
    """dB-fractal spectra of every bipolar pair of the monopolar signals xs, per 8-s window
    (paper, LFP power spectral densities, IRASA of its ref. 66). Within each 8-s window the
    power is averaged over N_SUB sub-windows of 2^floor(log2(0.9 n)) samples, as the original
    IRASA code (SUB_NOTE; assumption). Resampling is linear, so each pair's resampled
    sub-window is the difference of its electrodes' resampled sub-windows; the geometric mean
    of up- and down-sampled power and the median over h are taken per pair, as for a bipolar
    series. Returns frequencies and dB = 10 log10(S / S_fractal), (pairs, windows, freqs)."""
    n = int(round(WIN_S * fs))
    nsub = int(2 ** np.floor(np.log2(0.9 * n)))
    sub_off = np.arange(N_SUB) * ((n - nsub) // (N_SUB - 1))
    starts = np.arange(0, min(len(x) for x in xs) - n + 1, int(round(stride_s * fs)))
    S = (starts[:, None] + sub_off[None]).ravel()
    W = len(starts)
    f = np.fft.rfftfreq(nsub, 1 / fs)
    sel = (f >= band[0]) & (f <= band[1])
    win = signal.windows.hann(nsub).astype(np.float32)
    k = len(xs)
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]

    def ffts(y, st):
        return _window_ffts(y, st, nsub, win, sel)

    def pairpow(F, i, j):
        return (np.abs(F[i] - F[j]) ** 2).reshape(W, N_SUB, -1)

    mixF = [ffts(x, S) for x in xs]
    mix = np.stack([pairpow(mixF, i, j).mean(1) for i, j in pairs])
    frac = np.empty((len(pairs), len(h_set), W, sel.sum()), np.float32)
    for hi, h in enumerate(h_set):
        U, D = [], []
        for x in xs:
            up = _resample(x, h)
            dn = _resample(x, 1 / h)
            U.append(ffts(up, np.minimum(np.round(S * h).astype(int), len(up) - nsub)))
            D.append(ffts(dn, np.minimum(np.round(S / h).astype(int), len(dn) - nsub)))
        for pi, (i, j) in enumerate(pairs):
            frac[pi, hi] = np.sqrt(pairpow(U, i, j) * pairpow(D, i, j)).mean(1)
    fr = np.median(frac, axis=1)
    return f[sel], (10 * np.log10(mix / fr)).astype(np.float32), starts / fs


'''
src=src[:a]+new+src[b:]
src=src.replace("    f, db = group_spectra(xs, fs2)\n","    f, db, wstart = group_spectra(xs, fs2)\n")
src=src.replace("t0=float(tx[0]), fs=fs,","t0=float(tx[0]), wstart=wstart + float(tx[0]), fs=fs,")
# drop the unused single-signal irasa
a=src.index('def irasa_windows'); b=src.index('def peak_model')
src=src[:a]+src[b:]
open('brys.py','w').write(src)
EOF
cd $TMPDIR && source dev/bin/activate && cd entries/brys-2023 && python - <<'EOF'
import time, numpy as np, pandas as pd, brys, resource
t=brys.tables(); L=brys.lfp_index(t)
for sess,st in [(78,'OC'),(78,'mPFC'),(1,'vStr'),(8,'vStr')]:
  g=L[(L.session_id==sess)&(L.struct==st)]
  hemi=g.groupby('hemisphere').size().idxmax(); g=g[g.hemisphere==hemi]
  for per in ['baseline','drug']:
    q=g[g.period==per]; t0=time.time()
    r=brys.process_group(q,q.taxis_id.iloc[0]); 
    d=r['fits']; print(sess,st,per,q.treatment.iloc[0],r['n_wires'],r['fs'],'t',round(time.time()-t0,1),'det',d.det.mean().round(3),'r2 med',d.r2.median().round(3),'a2',d[d.det].a2.median(),'a1',d[d.det].a1.median(), len(d))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
```

```
78 OC baseline ketamine 4 2000.0 t 9.2 det 0.487 r2 med 0.297 a2 132.17546755686314 a1 4.322116942830758 113
78 OC drug ketamine 4 2000.0 t 9.1 det 0.027 r2 med 0.078 a2 147.18743336738845 a1 6.03098960322323 113
78 mPFC baseline ketamine 4 2000.0 t 8.6 det 0.54 r2 med 0.275 a2 132.87921862799982 a1 4.350546524876849 113
78 mPFC drug ketamine 4 2000.0 t 10.0 det 0.204 r2 med 0.074 a2 146.970557213235 a1 9.529386343767664 113
1 vStr baseline ketamine 4 1017.0 t 9.1 det 0.0 r2 med 0.135 a2 nan a1 nan 113
1 vStr drug ketamine 4 1017.0 t 8.6 det 0.956 r2 med 0.684 a2 134.21416738719654 a1 10.171266667990173 113
8 vStr baseline amphetamine 4 1017.0 t 9.1 det 0.0 r2 med 0.259 a2 nan a1 nan 113
8 vStr drug amphetamine 4 1017.0 t 10.1 det 0.0 r2 med 0.042 a2 nan a1 nan 113
0.720608 GB
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd entries/brys-2023 && python - <<'EOF'
import time, numpy as np, pandas as pd, brys, cProfile, pstats
t=brys.tables(); L=brys.lfp_index(t)
g=L[(L.session_id==78)&(L.struct=='mPFC')]
hemi=g.groupby('hemisphere').size().idxmax(); g=g[g.hemisphere==hemi]
for per in ['baseline','drug']:
    q=g[g.period==per]
    pr=cProfile.Profile(); pr.enable()
    r=brys.process_group(q,q.taxis_id.iloc[0])
    pr.disable()
    if per=='baseline': pstats.Stats(pr).sort_stats('cumtime').print_stats(12)
    f=r['f']; m=r['mean_spec']
    print(per, ' '.join(f"{a}:{m[(f>=a)&(f<a+2)].mean():.1f}" for a in range(60,250,2)))
EOF
```

```
741005 function calls (738752 primitive calls) in 9.200 seconds

   Ordered by: cumulative time
   List reduced from 1119 to 12 due to restriction <12>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     1030    0.055    0.000   14.722    0.014 /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/asyncio/base_events.py:1981(_run_once)
      2/1    0.008    0.004    9.194    9.194 entries/brys-2023/brys.py:409(process_group)
     1030    0.003    0.000    5.617    0.005 /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/selectors.py:435(select)
        4    0.000    0.000    4.984    1.246 /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/threading.py:1059(join)
        4    0.000    0.000    4.984    1.246 {method 'join' of '_thread._ThreadHandle' objects}
     1586    0.001    0.000    4.662    0.003 /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/asyncio/events.py:87(_run)
     1586    0.002    0.000    4.660    0.003 {method 'run' of '_contextvars.Context' objects}
        5    0.000    0.000    4.648    0.930 /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py:618(result_iterator)
        4    0.000    0.000    4.648    1.162 /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py:315(_result_or_cancel)
        4    0.000    0.000    4.648    1.162 /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py:430(result)
      5/2    0.000    0.000    3.515    1.757 entries/brys-2023/brys.py:64(read_bytes)
     15/4    0.000    0.000    3.514    0.879 /tmp/claude-1001/dev/lib/python3.13/site-packages/fsspec/asyn.py:66(sync)


[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> brys.py <<'EOF'


def hfo_task(args):
    """One session, structure and period: fits per hemisphere and with both hemispheres
    pooled (claims file, open detail 4, readings a and b). Pooling averages the pair-averaged
    spectra of the two hemispheres (within-hemisphere pairs only, an assumption)."""
    key, rows = args
    out = {}
    specs = {}
    for hemi, g in rows.groupby("hemisphere"):
        if len(g) < 2:
            continue
        r = process_group(g, g["taxis_id"].iloc[0])
        specs[hemi] = r
        fits = r["fits"].assign(t=r["wstart"][:len(r["fits"])])
        out[hemi] = dict(fits=fits, mean_spec=r["mean_spec"], n_wires=r["n_wires"],
                         n_pairs=r["n_pairs"], fs=r["fs"], f=r["f"])
    if len(specs) == 2:
        a, b = specs.values()
        w = min(len(a["win_spec"]), len(b["win_spec"]))
        m = (a["win_spec"][:w] + b["win_spec"][:w]) / 2
        fits = fit_windows(a["f"], m).assign(t=a["wstart"][:w])
        out["both"] = dict(fits=fits, mean_spec=m.mean(0), f=a["f"])
    elif len(specs) == 1:
        out["both"] = dict(list(out.values())[0])
    return key, out


def hfo_pass(L, sessions=None, workers=4):
    """Run hfo_task over every session, structure and period (or the given sessions)."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    tasks = []
    for (sid, st, per), g in L.groupby(["session_id", "struct", "period"]):
        if sessions is not None and sid not in sessions:
            continue
        if g.groupby("hemisphere").size().max() >= 2:
            tasks.append(((sid, st, per), g))
    res = {}
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        for key, out in ex.map(hfo_task, tasks):
            res[key] = out
    return res


def hfo_table(res, sx):
    """One row per session, structure, hemisphere (or 'both') and period: detection rate,
    mean a1 over detected windows and over all windows, median and mean a2 of detections."""
    rows = []
    for (sid, st, per), out in res.items():
        for hemi, r in out.items():
            d = r["fits"]
            det = d[d["det"]]
            rows.append(dict(session_id=sid, struct=st, period=per, hemisphere=hemi,
                             n_win=len(d), rate=d["det"].mean(),
                             a1_det=det["a1"].mean() if len(det) else np.nan,
                             a1_all=d["a1"].mean(), a2_med=det["a2"].median() if len(det) else np.nan,
                             a2_mean=det["a2"].mean() if len(det) else np.nan, n_det=len(det)))
    t = pd.DataFrame(rows).merge(sx[["session_id", "animal_id", "name", "treatment", "drug_class",
                                     "in_paper", "system"]], on="session_id")
    return t
EOF
date -u
```

```
Wed Dec 16 19:50:29 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd entries/brys-2023 && python - <<'EOF'
import time, numpy as np, pandas as pd, brys, resource, pickle
if __name__=='__main__':
    t=brys.tables(); L=brys.lfp_index(t)
    t0=time.time(); res=brys.hfo_pass(L,sessions={1,84}); dt=time.time()-t0
    print('time',round(dt,1),'tasks',len(res))
    pickle.dump(res,open('/tmp/claude/res_dev.pkl','wb')) if False else None
    import os; pickle.dump(res,open(os.environ['TMPDIR']+'/res_dev.pkl','wb'))
    h=brys.hfo_table(res,t['sessions_x'])
    print(h[h.hemisphere!='both'].pivot_table(index=['session_id','struct'],columns='period',values=['rate','a2_med','a1_det']).round(2))
    print(h[h.hemisphere=='both'].pivot_table(index=['session_id','struct'],columns='period',values=['rate']).round(2))
    print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6, resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    from multiprocessing.spawn import spawn_main; spawn_main(tracker_fd=14, pipe_handle=20)
                                                  ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/spawn.py", line 122, in spawn_main
    exitcode = _main(fd, parent_sentinel)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/spawn.py", line 131, in _main
    prepare(preparation_data)
    ~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/spawn.py", line 246, in prepare
    _fixup_main_from_path(data['init_main_from_path'])
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/spawn.py", line 297, in _fixup_main_from_path
    main_content = runpy.run_path(main_path,
                                  run_name="__mp_main__")
  File "<frozen runpy>", line 293, in run_path
  File "<frozen runpy>", line 261, in _get_code_from_file
FileNotFoundError: [Errno 2] No such file or directory: 'entries/brys-2023/<stdin>'
Traceback (most recent call last):
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cat > dev_hfo.py <<'EOF'
import sys, os, time, numpy as np, pandas as pd, resource, pickle
sys.path.insert(0,'entries/brys-2023')
import brys
if __name__=='__main__':
    t=brys.tables(); L=brys.lfp_index(t)
    t0=time.time(); res=brys.hfo_pass(L,sessions={1,84}); dt=time.time()-t0
    print('time',round(dt,1),'tasks',len(res))
    pickle.dump(res,open(os.environ['TMPDIR']+'/res_dev.pkl','wb'))
    h=brys.hfo_table(res,t['sessions_x'])
    print(h[h.hemisphere!='both'].pivot_table(index=['session_id','struct','hemisphere'],columns='period',values=['rate','a2_med','a1_det']).round(2))
    print(h[h.hemisphere=='both'].pivot_table(index=['session_id','struct'],columns='period',values=['rate']).round(2))
    print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6, resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
EOF
python dev_hfo.py
```

```
time 139.0 tasks 26
                               a1_det          a2_med             rate      
period                       baseline   drug baseline    drug baseline  drug
session_id struct hemisphere                                                
1          TAA    left           5.61    NaN    92.87     NaN     0.04  0.00
                  right           NaN   4.74      NaN   99.12     0.00  0.04
           iTh    left            NaN    NaN      NaN     NaN     0.00  0.00
                  right           NaN    NaN      NaN     NaN     0.00  0.00
           mPFC   left            NaN    NaN      NaN     NaN     0.00  0.00
                  right           NaN    NaN      NaN     NaN     0.00  0.00
           sTh    left           5.53    NaN    92.77     NaN     0.04  0.00
           vStr   left            NaN  10.04      NaN  134.21     0.00  0.96
                  right           NaN   4.25      NaN  140.90     0.00  0.03
84         OC     left            NaN    NaN      NaN     NaN     0.00  0.00
                  right          6.34    NaN   142.99     NaN     0.01  0.00
           OFC    left           5.93    NaN   116.74     NaN     0.01  0.00
                  right          3.64   6.91   138.71   90.69     0.05  0.01
           SMC    left            NaN   4.86      NaN  116.98     0.00  0.01
                  right          3.81   2.59    91.80  142.03     0.01  0.01
           aTh    left           2.59    NaN   164.09     NaN     0.01  0.00
[... 24 more lines not kept]
```

**Agent**

The two-session test took 139 s, which projects to ~88 min for all 76 sessions: too slow. Profiling the compute.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cat > prof.py <<'EOF'
import sys, time, numpy as np
sys.path.insert(0,'entries/brys-2023')
import brys
t=brys.tables(); L=brys.lfp_index(t)
for sess in [84, 1]:
    g=L[(L.session_id==sess)&(L.period=='drug')]
    g=g[g.struct==g.groupby('struct').size().idxmax()]
    g=g[g.hemisphere==g.hemisphere.iloc[0]].sort_values('wire_id').iloc[:4]
    xs=brys.read_many(g.lfp_id.tolist()); tx,fs=brys.read_taxis(int(g.taxis_id.iloc[0]))
    t0=time.process_time(); out=[brys._prep(x,fs) for x in xs]; t1=time.process_time(); print(sess,'prep',round(t1-t0,2))
    xs2=[o[0] for o in out]; fs2=out[0][1]
    t0=time.process_time()
    for h in brys.H_FAST: a=brys._resample(xs2[0],h); b=brys._resample(xs2[0],1/h)
    print('resample one electrode',round(time.process_time()-t0,2))
    t0=time.process_time(); f,db,ws=brys.group_spectra(xs2,fs2); t1=time.process_time(); print('group_spectra',round(t1-t0,2), db.shape)
    t0=time.process_time(); fits=brys.fit_windows(f,db.mean(0)); print('fits',round(time.process_time()-t0,2))
EOF
python prof.py
```

```
84 prep 0.16
resample one electrode 0.4
group_spectra 4.7 (6, 113, 983)
fits 0.79
1 prep 0.0
resample one electrode 0.4
group_spectra 4.51 (6, 113, 967)
fits 0.92
Shell cwd was reset to
```

**Agent**

Compute is ~6 CPU-s per group-period, but the test used only ~2 cores: workers were waiting on streaming. Switching to float32 FFTs and 8 workers so reads overlap compute.

**Agent calls Bash**

```bash
cd entries/brys-2023 && python3 - <<'EOF'
src=open('brys.py').read()
src=src.replace("""    seg = y[idx]
    seg = seg - seg.mean(1, keepdims=True)
    return np.fft.rfft(seg * win, axis=1)[:, sel].astype(np.complex64)""","""    seg = y[idx].astype(np.float32)
    seg = seg - seg.mean(1, keepdims=True)
    return sp_fft.rfft(seg * win, axis=1)[:, sel]""")
src=src.replace("from scipy import optimize, signal, stats","from scipy import fft as sp_fft\nfrom scipy import optimize, signal, stats")
src=src.replace("def hfo_pass(L, sessions=None, workers=4):","def hfo_pass(L, sessions=None, workers=8):")
open('brys.py','w').write(src)
EOF
cd $TMPDIR && source dev/bin/activate && python prof.py 2>&1 | grep -v "^$" && python dev_hfo.py | head -1
```

```
84 prep 0.16
resample one electrode 0.4
group_spectra 3.63 (6, 113, 983)
fits 0.77
1 prep 0.0
resample one electrode 0.4
group_spectra 3.61 (6, 113, 967)
fits 0.92
time 97.6 tasks 26
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/brys-2023 && sed -i 's/^WIN_STRIDE_S = 16.0  # an 8-s window every 16 s (deviation, for run time)/WIN_STRIDE_S = 24.0  # an 8-s window every 24 s (deviation, for run time)/' brys.py && grep -n "WIN_STRIDE_S =" brys.py; cd $TMPDIR && source dev/bin/activate && uv pip install -q nbformat nbclient ipykernel 2>&1|tail -1; date -u
```

```
354:WIN_STRIDE_S = 24.0  # an 8-s window every 24 s (deviation, for run time)
Wed Dec 16 19:56:45 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/brys-2023 && python3 - <<'EOF'
src=open('brys.py').read()
src=src.replace('''def mixed_test(df, value, fixed=None, groups="animal_id", vc=("session_id",)):''','''def mixed_fit(df, formula, term, groups="animal_id", vc=("session_id",)):
    """Linear mixed model with random intercepts for animal and for session within animal (the
    claims file's reading of the nested ANOVA, open detail 2). Returns (coefficient, p) of
    `term`, or (nan, message) when the fit fails, which is reported."""
    import warnings
    import statsmodels.formula.api as smf
    vcf = {v: f"0 + C({v})" for v in vc}
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            r = smf.mixedlm(formula, df, groups=df[groups], vc_formula=vcf).fit(reml=True)
        return float(r.params[term]), float(r.pvalues[term])
    except Exception as e:
        return np.nan, f"fit failed: {type(e).__name__}"


def mixed_test(df, value, fixed=None, groups="animal_id", vc=("session_id",)):''')
src=src.replace('''    out = [_prep(x, fs) for x in xs]''','''    len_ok = all(len(x) == len(tx) for x in xs)
    out = [_prep(x, fs) for x in xs]''')
src=src.replace("n_wires=len(xs), n_pairs=db.shape[0])","n_wires=len(xs), n_pairs=db.shape[0], len_ok=len_ok)")
src=src.replace('''                         n_pairs=r["n_pairs"], fs=r["fs"], f=r["f"])''','''                         n_pairs=r["n_pairs"], fs=r["fs"], f=r["f"], len_ok=r["len_ok"])''')
open('brys.py','w').write(src)
EOF
grep -n "len_ok" brys.py | head
```

```
433:    len_ok = all(len(x) == len(tx) for x in xs)
439:                t0=float(tx[0]), wstart=wstart + float(tx[0]), fs=fs, n_wires=len(xs), n_pairs=db.shape[0], len_ok=len_ok)
456:                         n_pairs=r["n_pairs"], fs=r["fs"], f=r["f"], len_ok=r["len_ok"])
```

**Agent calls Bash**

```bash
cat > $TMPDIR/py2nb.py <<'EOF'
"""Convert a '# %%' script to an ipynb. '# %% md' starts markdown; '# %% tags=a,b' sets tags."""
import sys, nbformat
src = open(sys.argv[1]).read().split("\n# %%")
nb = nbformat.v4.new_notebook()
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
for i, chunk in enumerate(src):
    if i == 0 and not chunk.strip():
        continue
    head, _, body = chunk.partition("\n")
    head = head.strip().lstrip("# %%").strip()
    tags = []
    if "tags=" in head:
        tags = head.split("tags=")[1].split()[0].split(",")
    if head.startswith("md"):
        lines = [l[2:] if l.startswith("# ") else l.lstrip("#") for l in body.strip("\n").split("\n")]
        c = nbformat.v4.new_markdown_cell("\n".join(lines))
    else:
        c = nbformat.v4.new_code_cell(body.strip("\n"))
    if tags:
        c.metadata["tags"] = tags
    nb.cells.append(c)
nbformat.write(nb, sys.argv[2])
EOF
echo ok
```

```
ok
```

**Agent**

Writing notebook 1's source (data checks, findings, spike claims, HFO claims).

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb1.py",
 "content": "# %% md\n# # Brys et al. (2023) on EBRAINS MV16-7TC: firing rates and high-frequency oscillations\n#\n# Paper: Brys, Barrientos, Ward, Wallander, Petersson and Halje (2023), \"5-HT2AR and NMDAR\n# psychedelics induce similar hyper-synchronous states in the rat cognitive-limbic cortex-basal\n# ganglia system\", Communications Biology 6, 737, doi:10.1038/s42003-023-05093-6.\n#\n# Dataset: EBRAINS \"Local field potentials and single unit activity during psychedelic treatment\n# in awake rats\", doi:10.25493/MV16-7TC, version v1 (Knowledge Graph id\n# 84180d1d-b639-4074-9bd2-768b69550656). Version v1 is pinned because it is the version the\n# paper cites (Data availability, \"identifier 10.25493/MV16-7TC\") and the only published\n# version: the DOI's record lists no other, and the data descriptor says \"This is the first\n# version of this dataset\". Files are streamed from the EBRAINS data proxy into memory.\n#\n# Claims file: `claims/brys-2023.yaml`, written from the version of record (Europe PMC\n# PMC10372079) and its Supplementary Information.\n#\n# This notebook tests the firing-rate claims (Figure 2) and the HFO detection claims (Figure 3,\n# Figure 5d). The notebook `reproduce_brys_2023_coupling.ipynb` tests the claims on spike\n# entrainment, HFO phase and amplitude coupling and Granger causality (Figures 4 and 5).\n#\n# | Claim | Here |\n# |---|---|\n# | fig1c-nmda-hyperlocomotion-ataxia | blocked, data_missing (no video, tracking or scores) |\n# | fig1c-5ht2a-head-twitch | blocked, data_missing (no accelerometer or video) |\n# | fig1c-amphetamine-hyperlocomotion-stereotypy | blocked, data_missing |\n# | fig1-no-shared-psychedelic-behavior | blocked, data_missing |\n# | fig2-fraction-modulated-units | tested |\n# | fig2g-5ht2a-inhibition-each-structure | tested |\n# | fig2g-nmda-in-excited-pc-inhibited | tested |\n# | fig2-thalamus-psychedelic-vs-amphetamine | tested |\n# | fig2i-bhattacharyya-distances | tested |\n# | fig3-hfo-increase-psychedelics-not-amphetamine | tested |\n# | fig3-amphetamine-gamma | tested |\n# | figs8-no-difference-between-psychedelics | tested |\n# | fig3g-identical-prevalence-pattern | tested |\n# | intro-hfo-structures | tested |\n# | hfo-frequency-5ht2a-lower | tested |\n# | fig5d-frequency-comodulation | tested |\n# | Figure 4 and 5 coupling claims (14) | second notebook |\n\n# %%\nimport io\nimport time\nimport zlib\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nimport brys\n\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\nT0 = time.time()\nt = brys.tables()\nsx = t[\"sessions_x\"]\nL = brys.lfp_index(t)\nn = brys.load_neurons(t)\nn = n.join(brys.rate_measures(n))\nprint(f\"loaded tables and {len(n)} units in {time.time() - T0:.0f} s\")\n\n# %% md\n# ## Data check\n\n# %% tags=sanity\nprint(\"animals:\", len(t[\"animals\"]), \"| sessions:\", len(sx), \"| units:\", len(n), \"| LFP files:\", len(L))\nprint(\"\\nsessions per animal and treatment (all in the dataset):\")\nprint(pd.crosstab(sx[\"name\"], sx[\"treatment\"], margins=True))\nprint(\"\\nsessions the paper lists in Table S5:\", int(sx[\"in_paper\"].sum()),\n      \"| treatment agrees with Table S5 for all of them:\",\n      bool((sx.loc[sx.in_paper, \"treatment\"] == sx.loc[sx.in_paper, \"t5\"]).all()))\nprint(\"\\nrecording system:\", sx[\"system\"].value_counts().to_dict())\nprint(\"\\nunits per drug class and structure:\")\nprint(pd.crosstab(n[\"drug_class\"], n[\"struct\"], margins=True))\nprint(\"\\nunits per structure and cell type (dataset labels):\")\nprint(pd.crosstab(n[\"struct\"], n[\"cell_type\"], margins=True))\npre = np.concatenate([p for p in n[\"pre\"]]); post = np.concatenate([p for p in n[\"post\"]])\nprint(f\"\\nspike times (s from injection): pre {pre.min():.1f} to {pre.max():.1f}, post {post.min():.1f} to {post.max():.1f}\")\nprint(\"units without spikes, pre:\", int((n[\"pre\"].map(len) == 0).sum()), \"post:\", int((n[\"post\"].map(len) == 0).sum()))\nprint(\"spike trains not sorted:\", int(sum((np.diff(p) < 0).any() for p in list(n[\"pre\"]) + list(n[\"post\"]))))\nprint(f\"baseline rate, Hz: median {n.base_rate.median():.2f}, range {n.base_rate.min():.3f} to {n.base_rate.max():.1f}\")\nprint(f\"standardized drug rate z: median {n.z.median():.2f}, range {n.z.min():.2f} to {n.z.max():.1f}, undefined (no baseline variance) {int(n.z.isna().sum())}\")\n# time axes of every LFP file\ntax = {}\nfor tid, (tx, fs) in zip(t[\"taxis\"][\"taxis_id\"], brys.read_many(t[\"taxis\"][\"taxis_id\"].tolist(), brys.read_taxis)):\n    tax[tid] = dict(start=tx[0], end=tx[-1], n=len(tx), fs=fs, dt=np.median(np.diff(tx)))\ntax = pd.DataFrame(tax).T.join(t[\"taxis\"].set_index(\"taxis_id\")).merge(sx[[\"session_id\", \"system\"]], on=\"session_id\")\ntax[\"period\"] = np.where(tax[\"start\"] < 0, \"baseline\", \"drug\")\nprint(\"\\nLFP time axes (s from injection) by system and period:\")\nprint(tax.groupby([\"system\", \"period\"]).agg(start_min=(\"start\", \"min\"), start_max=(\"start\", \"max\"),\n      end_min=(\"end\", \"min\"), end_max=(\"end\", \"max\"), fs=(\"fs\", \"unique\"), n_files=(\"n\", \"size\")))\nprint(\"1/median sample interval equals fs within 0.1%:\", bool((np.abs(1 / tax.dt / tax.fs - 1) < 1e-3).all()))\n# identical spike trains (a recording deposited twice)\nkeys = {}\nfor nid, p, q in zip(n.neuron_id, n.pre, n.post):\n    keys.setdefault((len(p), len(q), round(float(p[:5].sum()), 6) if len(p) else 0), []).append(nid)\nprint(\"pairs of units with identical spike counts and first spike times:\", [v for v in keys.values() if len(v) > 1])\n\n# %% md\n# The tables, the time axes and the spike times agree with the data descriptor: LFP time\n# axes are in seconds from injection, baseline files cover -35 to -5 min and drug files 30 to\n# 60 min, sampling at 1017 Hz (Neuralynx) or 2000 Hz (OpenEphys). Spike times cover -35 to\n# -5 min and 0 to 60 min on the same injection clock. That spikes and LFPs share a clock is\n# tested in the second notebook, where spike entrainment to HFOs is compared with\n# time-shifted spikes. The cells below show what differs from the paper.\n\n# %% tags=finding-extra-sessions\nextra = sx[~sx[\"in_paper\"]]\nprint(\"sessions in the dataset but not in the paper's Table S5:\")\nprint(extra[[\"session_id\", \"name\", \"day\", \"treatment\", \"system\"]].to_string(index=False))\nprint(\"amphetamine sessions in the dataset:\", int((sx.treatment == \"amphetamine\").sum()),\n      \"| in Table S5:\", int((brys.table_s5().treatment == \"amphetamine\").sum()))\nprint(\"units in those sessions:\", int(n.session_id.isin(extra.session_id).sum()),\n      \"| LFP files:\", int(L.session_id.isin(extra.session_id).sum()))\n\n# %% tags=finding-unit-count\nprint(\"units in the dataset:\", len(n), \"| the paper reports 365 (Results, Firing rate modulations, paragraph 1)\")\nprint(\"units in the paper's 71 sessions:\", int(n.in_paper.sum()))\nprint(\"recording sites (wires) with units:\", n.wire_id.nunique(), \"| the paper reports 169\")\n\n# %% tags=finding-dose\nprint(\"columns of sessions.csv:\", list(t[\"sessions\"].columns))\nprint(\"ketamine doses in Table S5 (mg/kg):\", brys.table_s5().query(\"treatment == 'ketamine'\").dose.value_counts().to_dict())\n\n# %% tags=finding-waveform-units\nwt = n.wave_t.map(lambda a: float(np.median(np.diff(a))))\namp = n.wave.map(lambda a: float(np.ptp(a)))\nprint(pd.DataFrame({\"system\": n.system, \"sample interval\": wt, \"samples\": n.wave.map(len), \"peak-to-peak\": amp})\n      .groupby(\"system\").agg([\"min\", \"max\"]))\n\n# %% tags=finding-no-behaviour\nimport json, urllib.request\nnames, marker = [], \"\"\nwhile True:\n    url = f\"https://data-proxy.ebrains.eu/api/v1/public/datasets/{brys.KG_ID}?limit=1000\" + (f\"&marker={marker}\" if marker else \"\")\n    objs = json.load(urllib.request.urlopen(url))[\"objects\"]\n    if not objs:\n        break\n    names += [o[\"name\"] for o in objs]\n    marker = objs[-1][\"name\"]\nprint(\"files:\", len(names))\nprint(\"top-level entries:\", sorted({x.split(\"/\")[0] for x in names}))\nprint(\"files whose name mentions video, track, behav, score, acc or twitch:\",\n      [x for x in names if any(k in x.lower() for k in [\"video\", \"track\", \"behav\", \"score\", \"acc\", \"twitch\"])])\n\n# %% md\n# ## Firing rates (Figure 2)\n#\n# Units of each session are counted separately (paper, Spike sorting). Modulation is the\n# Wilcoxon rank sum of 10-s spike counts, drug window (30 to 60 min) against baseline (-35 to\n# -5 min), at alpha 0.01; the standardized rate is the drug-window mean of (bin rate minus\n# baseline mean) over the baseline SD (paper, Spike train analysis and Statistics). The main\n# reading uses the paper's 71 sessions; the 5 amphetamine sessions the paper does not list\n# are added as a variant.\n\n# %% tags=claim:fig2-fraction-modulated-units\ndef fractions(d, by):\n    g = d.groupby(by)[\"mod\"]\n    return pd.DataFrame({\"n\": g.size(), \"inhibited %\": g.apply(lambda m: 100 * (m == -1).mean()),\n                         \"excited %\": g.apply(lambda m: 100 * (m == 1).mean())}).round(1)\n\nmain = n[n.in_paper]\nprint(\"paper's sessions, by class:\\n\", fractions(main, \"drug_class\"))\nprint(\"\\nall dataset sessions, by class:\\n\", fractions(n, \"drug_class\"))\nprint(\"\\nper drug (Figure S3):\\n\", fractions(main, \"treatment\"))\nprint(\"\\nper animal, paper's sessions:\\n\", fractions(main, [\"drug_class\", \"name\"]).unstack(0))\nprint(\"\\nalpha as a choice, paper's sessions:\")\nfor a in [0.001, 0.01, 0.05]:\n    m = np.where(main.p < a, np.sign(main.drug_rate - main.base_rate), 0)\n    print(a, pd.DataFrame({\"inh\": m == -1, \"exc\": m == 1, \"c\": main.drug_class}).groupby(\"c\").mean().mul(100).round(1).to_dict(\"index\"))\nexp = {\"5-HT2A\": (65, 8), \"NMDA\": (40, 40), \"amphetamine\": (32, 46)}\nfr = fractions(main, \"drug_class\")\nfor c, (ei, ee) in exp.items():\n    mi, me = fr.loc[c, \"inhibited %\"], fr.loc[c, \"excited %\"]\n    print(f\"{c}: inhibited {mi} (expected {ei} +/- {ei/10:g}, within: {abs(mi-ei) <= ei/10}); excited {me} (expected {ee} +/- {ee/10:g}, within: {abs(me-ee) <= ee/10})\")\nprint(\"ordering: 5-HT2A inhibited far above excited:\", fr.loc[\"5-HT2A\", \"inhibited %\"] > 3 * fr.loc[\"5-HT2A\", \"excited %\"],\n      \"| NMDA balanced within 10 points:\", abs(fr.loc[\"NMDA\", \"inhibited %\"] - fr.loc[\"NMDA\", \"excited %\"]) <= 10,\n      \"| amphetamine excited above inhibited:\", fr.loc[\"amphetamine\", \"excited %\"] > fr.loc[\"amphetamine\", \"inhibited %\"])\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig2g-5ht2a-inhibition-each-structure\nSEVEN = [\"OC\", \"OFC\", \"mPFC\", \"TAA\", \"SMC\", \"vStr\", \"iTh\"]\ndef pop_summary(d):\n    rows = []\n    for key, g in d:\n        nd, nu = int((g[\"mod\"] == -1).sum()), int((g[\"mod\"] == 1).sum())\n        coef, p = brys.mixed_test(g, \"z\") if len(g) >= 3 and g.session_id.nunique() > 1 else (g.z.mean(), \"too few\")\n        rows.append(dict(pop=key, n=len(g), mean_z=round(g.z.mean(), 3), median_z=round(g.z.median(), 3),\n                         down=nd, up=nu, mixed_p=p if isinstance(p, str) else round(p, 4),\n                         binom_down_p=round(stats.binomtest(nd, len(g), 0.005, alternative=\"greater\").pvalue, 4),\n                         binom_up_p=round(stats.binomtest(nu, len(g), 0.005, alternative=\"greater\").pvalue, 4)))\n    r = pd.DataFrame(rows)\n    r[\"inhibition\"] = (r.mean_z < 0) & (r.down > r.up)\n    return r\n\nh2a = main[(main.drug_class == \"5-HT2A\") & main.struct.isin(SEVEN)]\nra = pop_summary(h2a.groupby(\"struct\"))\nprint(\"(a) structures, all cells pooled, 5-HT2A:\\n\", ra.to_string(index=False))\nrb = pop_summary(h2a.groupby([\"struct\", \"cell_type\"]))\nprint(\"\\n(b) cell-type populations, 5-HT2A:\\n\", rb.to_string(index=False))\nprint(f\"\\n(a) structures with inhibition: {int(ra.inhibition.sum())} of {len(ra)}\")\nprint(f\"(b) populations with inhibition: {int(rb.inhibition.sum())} of {len(rb)}\")\nprint(\"per animal, mean z and down/up, 5-HT2A, pooled structures:\")\nprint(h2a.groupby(\"name\").agg(n=(\"z\", \"size\"), mean_z=(\"z\", \"mean\"), down=(\"mod\", lambda m: (m == -1).sum()), up=(\"mod\", lambda m: (m == 1).sum())).round(2).T)\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig2g-nmda-in-excited-pc-inhibited\nSIX = [\"OC\", \"OFC\", \"mPFC\", \"TAA\", \"SMC\", \"vStr\"]\nGROUP = {\"OC\": \"olfactory\", \"OFC\": \"neocortex\", \"mPFC\": \"neocortex\", \"TAA\": \"neocortex\", \"SMC\": \"neocortex\",\n         \"vStr\": \"striatum\", \"dStr\": \"striatum\"}\nfeat = pd.DataFrame([brys.waveform_features(w, tt) for w, tt in zip(n.wave, n.wave_t)],\n                    index=n.index, columns=[\"valley_w\", \"peak_w\", \"pv_time\"])\nprint(\"waveform features (us) by dataset cell type, median:\\n\", feat.groupby(n.cell_type).median().round(0))\nSEED_K = zlib.crc32(b\"brys-2023/fig2g-nmda-in-excited-pc-inhibited\")\n\ndef fuzzy_labels(seed, standardize, per_group):\n    lab = pd.Series(\"X\", index=n.index)\n    cand = n.struct.isin(GROUP) & feat.notna().all(1)\n    groups = n[cand].struct.map(GROUP) if per_group else pd.Series(\"all\", index=n[cand].index)\n    for gname, idx in groups.groupby(groups).groups.items():\n        x = feat.loc[idx].values\n        if standardize:\n            x = (x - x.mean(0)) / x.std(0)\n        u, c = brys.fuzzy_cmeans(x, 2, seed=seed)\n        cpv = [feat.loc[idx].values[u.argmax(1) == k, 2].mean() for k in range(2)]\n        k_in = int(np.argmin(cpv))  # the cluster with the shorter peak-to-valley time is IN\n        lab.loc[idx] = np.where(u.max(1) > 0.75, np.where(u.argmax(1) == k_in, \"IN\", \"PC\"), \"X\")\n    return lab, int((~cand & n.struct.isin(GROUP)).sum())\n\ndef nmda_pattern(labels):\n    d = main.assign(cls=labels.loc[main.index])\n    d = d[(d.drug_class == \"NMDA\") & d.struct.isin(SIX)]\n    m = d.groupby([\"struct\", \"cls\"]).z.agg([\"mean\", \"size\"]).unstack(\"cls\")\n    ins = m[\"mean\"][\"IN\"].dropna() if \"IN\" in m[\"mean\"] else pd.Series(dtype=float)\n    pcs = m[\"mean\"][\"PC\"].dropna() if \"PC\" in m[\"mean\"] else pd.Series(dtype=float)\n    ok = (ins > 0).sum() > len(ins) / 2 and (pcs < 0).sum() > len(pcs) / 2\n    return m, ins, pcs, ok\n\nreadings = {\"dataset labels\": n.cell_type}\nfor std_ in [False, True]:\n    for pg in [True, False]:\n        lab, dropped = fuzzy_labels(SEED_K, std_, pg)\n        readings[f\"fuzzy k-means, {'standardized' if std_ else 'raw'}, {'per group' if pg else 'all units'}\"] = lab\nprint(\"units without measurable features (left out of the clustering):\", dropped)\nfor name, lab in readings.items():\n    m, ins, pcs, ok = nmda_pattern(lab)\n    agree = (lab[n.struct.isin(GROUP)] == n.cell_type[n.struct.isin(GROUP)]).mean()\n    print(f\"\\n{name}: agreement with dataset labels {agree:.2f}\")\n    print(m.round(2).to_string())\n    print(f\"IN mean > 0 in {(ins > 0).sum()} of {len(ins)} structures; PC mean < 0 in {(pcs < 0).sum()} of {len(pcs)}; criterion met: {ok}\")\nprint(\"\\nseeds of the fuzzy k-means (claim seed + 0, 1000, ..., 4000), criterion met:\")\nfor name in list(readings)[1:]:\n    std_, pg = \"standardized\" in name, \"per group\" in name\n    print(name, [nmda_pattern(fuzzy_labels(SEED_K + s, std_, pg)[0])[3] for s in [0, 1000, 2000, 3000, 4000]])\nprint(\"\\nopposite pattern (IN inhibited, PC excited, Figure 2i legend) with dataset labels:\")\nm, ins, pcs, ok = nmda_pattern(n.cell_type)\nprint(f\"IN < 0 in {(ins < 0).sum()} of {len(ins)}, PC > 0 in {(pcs > 0).sum()} of {len(pcs)}\")\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig2-thalamus-psychedelic-vs-amphetamine\ndef thal(d):\n    d = d[d.struct.isin(SEVEN)].assign(amph=lambda x: (x.drug_class == \"amphetamine\").astype(int))\n    rows = []\n    for s, g in d.groupby(\"struct\"):\n        g = g.dropna(subset=[\"z\"])\n        coef, p = brys.mixed_fit(g, \"z ~ amph\", \"amph\")\n        pr = stats.ranksums(g.z[g.amph == 0], g.z[g.amph == 1]).pvalue if g.amph.sum() and (1 - g.amph).sum() else np.nan\n        rows.append(dict(struct=s, n_psy=int((g.amph == 0).sum()), n_amph=int(g.amph.sum()),\n                         psy_mean=round(g.z[g.amph == 0].mean(), 3), amph_mean=round(g.z[g.amph == 1].mean(), 3),\n                         p_mixed=p if isinstance(p, str) else round(p, 4), p_ranksum=round(pr, 4)))\n    return pd.DataFrame(rows)\n\nprint(\"paper's sessions:\\n\", thal(main).to_string(index=False))\nprint(\"\\nall dataset sessions:\\n\", thal(n).to_string(index=False))\nit = main[main.struct == \"iTh\"]\nprint(\"\\niTh by drug class and animal (mean z, n):\")\nprint(it.groupby([\"drug_class\", \"name\"]).z.agg([\"mean\", \"size\"]).round(2).T)\nprint(\"iTh medians: psychedelic\", round(it.z[it.drug_class != \"amphetamine\"].median(), 3), \"amphetamine\", round(it.z[it.drug_class == \"amphetamine\"].median(), 3))\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig2i-bhattacharyya-distances\ndef bhat_table(labels, d=main):\n    d = d.assign(cls=labels.loc[d.index])\n    d = d[d.struct.isin(SIX) & d.cls.isin([\"PC\", \"IN\"])]\n    m = d.groupby([\"drug_class\", \"struct\", \"cls\"]).z.mean().unstack(\"cls\").dropna()\n    pts = {c: m.loc[c][[\"PC\", \"IN\"]].values for c in [\"5-HT2A\", \"NMDA\", \"amphetamine\"] if c in m.index.get_level_values(0)}\n    out = {}\n    for a, b in [(\"5-HT2A\", \"NMDA\"), (\"NMDA\", \"amphetamine\"), (\"5-HT2A\", \"amphetamine\")]:\n        out[f\"{a}-{b}\"] = round(brys.bhattacharyya(pts[a], pts[b]), 3) if len(pts[a]) > 2 and len(pts[b]) > 2 else np.nan\n    return m, out\n\nfor name, lab in readings.items():\n    m, out = bhat_table(lab)\n    if name == \"dataset labels\":\n        print(\"points (PC mean z, IN mean z) per class and structure, dataset labels:\\n\", m.round(2).to_string())\n    print(f\"{name}: {out}  points per class {m.groupby(level=0).size().to_dict()}\")\nm, out = bhat_table(n.cell_type, n)\nprint(\"dataset labels, all dataset sessions:\", out)\nprint(\"expected: 5-HT2A-NMDA 6.6 +/- 0.66, NMDA-amphetamine 0.43 +/- 0.043, 5-HT2A-amphetamine 0.98 +/- 0.098\")\n\n# %% md\n# **Result: ...**\n\n# %% md\n# ## High-frequency oscillations (Figure 3)\n#\n# For each session, structure and hemisphere, bipolar series are formed from all pairs of up to\n# four wires (the four lowest wire ids; the paper uses all wires). Spectra are computed by\n# IRASA in 8-s windows, normalized to the fractal component in dB, averaged over pairs, and\n# fitted by the peak model; a window is a detection when the fit meets the Methods' limits.\n# Reading (a) takes each hemisphere apart, reading (b) averages the two hemispheres' spectra.\n# The pass streams about 4,900 LFP files (about 55 GB) and runs in parallel.\n\n# %%\nt1 = time.time()\nres = brys.hfo_pass(L)\nprint(f\"HFO pass: {len(res)} session, structure and period tasks in {(time.time() - t1) / 60:.1f} min\")\nH = brys.hfo_table(res, sx)\nH[\"drug\"] = (H.period == \"drug\").astype(int)\nHa = H[H.hemisphere.isin([\"left\", \"right\"])].copy()\nHb = H[H.hemisphere == \"both\"].copy()\nlens = [r.get(\"len_ok\", True) for out in res.values() for k, r in out.items() if k != \"both\"]\nprint(\"groups whose LFP lengths equal their time axis:\", sum(lens), \"of\", len(lens))\nwires = pd.Series([r[\"n_wires\"] for out in res.values() for k, r in out.items() if k != \"both\"])\nprint(\"wires per group:\", wires.value_counts().sort_index().to_dict())\nprint(\"windows per group and period:\", Ha.n_win.value_counts().to_dict())\nfit_fail = sum(int(r[\"fits\"].a1.isna().sum()) for out in res.values() for r in out.values())\nprint(\"window fits that failed:\", fit_fail, \"of\", sum(len(r[\"fits\"]) for out in res.values() for r in out.values()))\n\n# %% tags=sanity\nprint(\"detection rate by class and period, reading (a), paper's sessions:\")\nprint(Ha[Ha.in_paper].groupby([\"drug_class\", \"period\"]).rate.describe().round(3))\nprint(\"\\nfitted parameters of detections, ranges:\")\nW = pd.concat([r[\"fits\"].assign(session_id=s, struct=st, period=p, hemisphere=hm)\n               for (s, st, p), out in res.items() for hm, r in out.items()], ignore_index=True)\nW = W.merge(sx[[\"session_id\", \"animal_id\", \"drug_class\", \"treatment\", \"in_paper\"]], on=\"session_id\")\nprint(W[W.det][[\"a1\", \"a2\", \"a3\", \"a4\", \"a5\", \"r2\"]].describe().round(2))\n\n# %% tags=claim:fig3-hfo-increase-psychedelics-not-amphetamine\ndef state_test(d, value, hemi=True):\n    d = d.dropna(subset=[value])\n    f = f\"{value} ~ drug + C(struct)\" + (\" + C(hemisphere)\" if hemi else \"\")\n    coef, p = brys.mixed_fit(d, f, \"drug\")\n    return dict(n=len(d), base=round(d[d.drug == 0][value].mean(), 3), drug_=round(d[d.drug == 1][value].mean(), 3),\n                coef=round(coef, 3) if np.isfinite(coef) else coef, p=p if isinstance(p, str) else float(f\"{p:.3g}\"))\n\nfor label, D, hemi in [(\"(a) per hemisphere\", Ha, True), (\"(b) hemispheres pooled\", Hb, False)]:\n    for sel, name in [(D.in_paper, \"paper's sessions\"), (D.session_id > 0, \"all sessions\")]:\n        print(f\"\\n{label}, {name}\")\n        rows = []\n        for c in [\"5-HT2A\", \"NMDA\", \"amphetamine\"]:\n            d = D[sel & (D.drug_class == c)]\n            for v in [\"rate\", \"a1_det\", \"a1_all\"]:\n                rows.append(dict(cls=c, measure=v, **state_test(d, v, hemi)))\n        print(pd.DataFrame(rows).to_string(index=False))\nprint(\"\\nper drug, reading (a), paper's sessions, detection rate:\")\nprint(pd.DataFrame([dict(drug=dr, **state_test(Ha[Ha.in_paper & (Ha.treatment == dr)], \"rate\")) for dr in [\"LSD\", \"DOI\", \"ketamine\", \"PCP\", \"amphetamine\"]]).to_string(index=False))\nprint(\"\\nmean detection rate per animal, reading (a), paper's sessions:\")\nprint(Ha[Ha.in_paper].pivot_table(index=\"name\", columns=[\"drug_class\", \"period\"], values=\"rate\").round(3))\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig3-amphetamine-gamma\nfgrid = np.arange(20, 260.01, 0.5)\ndef session_spectra(sel_class, period):\n    out = []\n    for (s, st, p), o in res.items():\n        if p != period or \"both\" not in o:\n            continue\n        out.append((s, st, np.interp(fgrid, o[\"both\"][\"f\"], o[\"both\"][\"mean_spec\"])))\n    df = pd.DataFrame(out, columns=[\"session_id\", \"struct\", \"spec\"]).merge(sx[[\"session_id\", \"drug_class\", \"in_paper\"]], on=\"session_id\")\n    df = df[df.in_paper & df.drug_class.isin(sel_class)]\n    return np.stack(df.groupby(\"session_id\").spec.apply(lambda s: np.mean(np.stack(s), 0)).values)\n\ndef boot_ci(X, rng, nb=2000):\n    idx = rng.integers(0, len(X), size=(nb, len(X)))\n    m = X[idx].mean(1)\n    return np.percentile(m, 2.5, 0), np.percentile(m, 97.5, 0)\n\nSEED_G = zlib.crc32(b\"brys-2023/fig3-amphetamine-gamma\")\nam = session_spectra([\"amphetamine\"], \"drug\")\nbases = {\"baseline of all sessions\": session_spectra([\"5-HT2A\", \"NMDA\", \"amphetamine\"], \"baseline\"),\n         \"baseline of amphetamine sessions\": session_spectra([\"amphetamine\"], \"baseline\")}\ng = (fgrid >= 30) & (fgrid <= 80)\nfor bname, B in bases.items():\n    fr_ = []\n    for k in [0, 1000, 2000, 3000, 4000]:\n        rng = np.random.default_rng(SEED_G + k)\n        alo, ahi = boot_ci(am, rng)\n        blo, bhi = boot_ci(B, np.random.default_rng(SEED_G + 1 + k))\n        fr_.append(float((alo[g] > bhi[g]).mean()))\n    print(f\"amphetamine drug (n={len(am)}) against {bname} (n={len(B)}): fraction of 30-80 Hz with intervals apart, seeds: {np.round(fr_, 3)}\")\nprint(\"mean dB fractal 30-80 Hz: amphetamine\", round(am[:, g].mean(), 3), \"| baseline all\", round(bases[\"baseline of all sessions\"][:, g].mean(), 3),\n      \"| baseline amph\", round(bases[\"baseline of amphetamine sessions\"][:, g].mean(), 3))\nfor lo in range(30, 80, 10):\n    s = (fgrid >= lo) & (fgrid < lo + 10)\n    print(f\"{lo}-{lo+10} Hz: amph {am[:, s].mean():.2f}, base(all) {bases['baseline of all sessions'][:, s].mean():.2f}\")\nprint(\"HFO detection rate of amphetamine against baseline: see fig3-hfo-increase above\")\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:figs8-no-difference-between-psychedelics\ndrugs = [\"LSD\", \"DOI\", \"ketamine\", \"PCP\"]\ndef pair_tests(D, hemi):\n    rows = []\n    base = D[D.period == \"baseline\"].set_index([\"session_id\", \"struct\", \"hemisphere\"]).rate\n    dd = D[(D.period == \"drug\") & D.in_paper].copy()\n    dd[\"base\"] = base.reindex(pd.MultiIndex.from_frame(dd[[\"session_id\", \"struct\", \"hemisphere\"]])).values\n    dd[\"pct\"] = np.where(dd.base > 0, 100 * (dd.rate - dd.base) / dd.base, np.nan)\n    for i, a in enumerate(drugs):\n        for b in drugs[i + 1:]:\n            d = dd[dd.treatment.isin([a, b])].assign(isb=lambda x: (x.treatment == b).astype(int))\n            f = \" + C(struct)\" + (\" + C(hemisphere)\" if hemi else \"\")\n            ca, pa = brys.mixed_fit(d, \"rate ~ isb\" + f, \"isb\")\n            dp = d.dropna(subset=[\"pct\"])\n            cb, pb = brys.mixed_fit(dp, \"pct ~ isb\" + f, \"isb\")\n            rows.append(dict(pair=f\"{a}-{b}\", rate_a=round(d[d.isb == 0].rate.mean(), 3), rate_b=round(d[d.isb == 1].rate.mean(), 3),\n                             p_rate=pa if isinstance(pa, str) else round(pa, 4), n_pct=len(dp), dropped_base0=len(d) - len(dp),\n                             pct_diff=round(cb, 1) if np.isfinite(cb) else cb, p_pct=pb if isinstance(pb, str) else round(pb, 4)))\n    return pd.DataFrame(rows)\n\nprint(\"(a) per hemisphere:\\n\", pair_tests(Ha, True).to_string(index=False))\nprint(\"\\n(b) hemispheres pooled:\\n\", pair_tests(Hb, False).to_string(index=False))\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig3g-identical-prevalence-pattern\ndef classes(D, ge33=True, lt5=False):\n    D = D[D.in_paper]\n    per = D.groupby([\"session_id\", \"struct\", \"period\", \"drug_class\"]).rate.mean().reset_index()\n    per[\"cond\"] = np.where(per.period == \"baseline\", \"baseline\", per.drug_class)\n    out = {}\n    for (st, cond), g in per.groupby([\"struct\", \"cond\"]):\n        r = g.rate.values\n        f90, f50, f5 = (r > 0.9).mean(), (r > 0.5).mean(), (r > 0.05).mean()\n        ok = (lambda x: x >= 0.33) if ge33 else (lambda x: x > 0.33)\n        ab = (f5 < 0.05) if lt5 else (f5 <= 0.05)\n        out[(st, cond)] = \"persistent\" if ok(f90) else \"prevalent\" if ok(f50) else \"absent\" if ab else \"occasional\"\n    return pd.Series(out).unstack()[[\"baseline\", \"5-HT2A\", \"NMDA\", \"amphetamine\"]]\n\ncls_tables = {}\nfor rname, D in [(\"(a) per hemisphere, mean of hemispheres\", Ha), (\"(b) hemispheres pooled\", Hb)]:\n    for ge33, lt5 in [(True, False), (False, True)]:\n        c = classes(D, ge33, lt5)\n        cls_tables[(rname, ge33)] = c\n        both = c.dropna(subset=[\"5-HT2A\", \"NMDA\"])\n        diff_ = (both[\"5-HT2A\"] != both[\"NMDA\"]).sum()\n        ab = c.dropna(subset=[\"baseline\", \"amphetamine\"])\n        diff_am = (ab[\"amphetamine\"] != ab[\"baseline\"]).sum()\n        print(f\"\\n{rname}, {'>= 33% and <= 5%' if ge33 else '> 33% and < 5%'}:\")\n        print(c.to_string())\n        print(f\"5-HT2A and NMDA differ in {diff_} of {len(both)} structures; amphetamine differs from baseline in {diff_am} of {len(ab)}\")\nprint(\"\\nsessions per structure and condition, (a):\")\nprint(Ha[Ha.in_paper].assign(cond=lambda x: np.where(x.period == \"baseline\", \"baseline\", x.drug_class)).groupby([\"struct\", \"cond\"]).session_id.nunique().unstack())\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:intro-hfo-structures\nFOUR = [\"vStr\", \"mPFC\", \"OFC\", \"OC\"]\nfor k, c in cls_tables.items():\n    hi = lambda s: s in (\"persistent\", \"prevalent\")\n    ok_psy = all(hi(c.loc[s, \"5-HT2A\"]) and hi(c.loc[s, \"NMDA\"]) for s in FOUR)\n    ok_ctl = not any(hi(c.loc[s, \"baseline\"]) or hi(c.loc[s, \"amphetamine\"]) for s in FOUR if s in c.index)\n    print(k, \"| four structures prevalent or persistent under both classes:\", ok_psy, \"| none at baseline or amphetamine:\", ok_ctl,\n          \"| dStr:\", c.loc[\"dStr\"].to_dict() if \"dStr\" in c.index else \"n/a\")\nprint(\"\\nmedian detection rate per session in the four structures, (a):\")\nprint(Ha[Ha.in_paper & Ha.struct.isin(FOUR + [\"dStr\"])].assign(cond=lambda x: np.where(x.period == \"baseline\", \"baseline\", x.drug_class))\n      .groupby([\"struct\", \"cond\"]).rate.median().unstack().round(3))\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:hfo-frequency-5ht2a-lower\ndef freq_tests(Wd, value):\n    out = {}\n    d = Wd[Wd.period == \"drug\"].assign(nmda=lambda x: (x.drug_class == \"NMDA\").astype(int))\n    d = d[d.drug_class.isin([\"5-HT2A\", \"NMDA\"])]\n    out[\"5-HT2A vs NMDA\"] = brys.mixed_fit(d, f\"{value} ~ nmda + C(struct) + C(hemisphere)\", \"nmda\")\n    e = Wd[Wd.drug_class == \"5-HT2A\"].assign(drug=lambda x: (x.period == \"drug\").astype(int))\n    out[\"5-HT2A vs its baseline\"] = brys.mixed_fit(e, f\"{value} ~ drug + C(struct) + C(hemisphere)\", \"drug\")\n    return out\n\nWa = W[W.det & W.in_paper & W.hemisphere.isin([\"left\", \"right\"])]\nGa = Ha[Ha.in_paper].dropna(subset=[\"a2_med\"])\nfor rname, Wd, v in [(\"(a) each detected window\", Wa, \"a2\"), (\"(b) median per session, structure and hemisphere\", Ga, \"a2_med\")]:\n    m5 = Wd[(Wd.period == \"drug\") & (Wd.drug_class == \"5-HT2A\")][v]\n    mn = Wd[(Wd.period == \"drug\") & (Wd.drug_class == \"NMDA\")][v]\n    mb = Wd[Wd.period == \"baseline\"][v]\n    mb5 = Wd[(Wd.period == \"baseline\") & (Wd.drug_class == \"5-HT2A\")][v]\n    print(f\"\\n{rname}: 5-HT2A {m5.mean():.1f} +/- {m5.std():.1f} (n={len(m5)}), NMDA {mn.mean():.1f} +/- {mn.std():.1f} (n={len(mn)}), \"\n          f\"baseline all {mb.mean():.1f} +/- {mb.std():.1f} (n={len(mb)}), baseline of 5-HT2A sessions {mb5.mean():.1f} (n={len(mb5)})\")\n    for k, (c, p) in freq_tests(Wd, v).items():\n        print(f\"  {k}: coefficient {c:.2f} Hz, p = {p if isinstance(p, str) else f'{p:.3g}'}\")\nprint(\"\\nper drug, reading (b), drug window:\", Ga[Ga.period == \"drug\"].groupby(\"treatment\").a2_med.agg([\"mean\", \"std\", \"size\"]).round(1).to_dict(\"index\"))\nprint(\"per animal, reading (b), drug window:\\n\", Ga[Ga.period == \"drug\"].pivot_table(index=\"name\", columns=\"drug_class\", values=\"a2_med\").round(1))\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig5d-frequency-comodulation\nSEED_D = zlib.crc32(b\"brys-2023/fig5d-frequency-comodulation\")\nWp = W[W.det & W.in_paper & W.hemisphere.isin([\"left\", \"right\"]) & (W.period == \"drug\") & W.drug_class.isin([\"5-HT2A\", \"NMDA\"])]\nWp = Wp.assign(grp=Wp.struct + \"-\" + Wp.hemisphere, tw=Wp.t.round(1))\nsim = []\nfor (s, tw), g in Wp.groupby([\"session_id\", \"tw\"]):\n    if g.struct.nunique() < 2:\n        continue\n    v = g[[\"struct\", \"a2\"]].values\n    for i in range(len(v)):\n        for j in range(i + 1, len(v)):\n            if v[i][0] != v[j][0]:\n                a, b = sorted([(v[i][0], v[i][1]), (v[j][0], v[j][1])])\n                sim.append((a[0], b[0], s, abs(a[1] - b[1])))\nsim = pd.DataFrame(sim, columns=[\"A\", \"B\", \"session_id\", \"d\"])\nprint(\"simultaneous pairs:\", len(sim), \"| structure pairs:\", sim.groupby([\"A\", \"B\"]).ngroups, \"| sessions:\", sim.session_id.nunique())\nby_struct = {st: g for st, g in Wp.groupby(\"struct\")}\ndef null_median(seed):\n    rng = np.random.default_rng(seed)\n    out = []\n    for (A, B), g in sim.groupby([\"A\", \"B\"]):\n        a, b = by_struct[A], by_struct[B]\n        ia = rng.integers(0, len(a), 3 * len(g)); ib = rng.integers(0, len(b), 3 * len(g))\n        keep = a.session_id.values[ia] != b.session_id.values[ib]\n        out.append(np.abs(a.a2.values[ia][keep] - b.a2.values[ib][keep])[:len(g)])\n    return float(np.median(np.concatenate(out)))\nnulls = [null_median(SEED_D + k) for k in [0, 1000, 2000, 3000, 4000]]\nms = float(sim.d.median())\nprint(f\"median |difference| of simultaneous frequencies: {ms:.2f} Hz; across sessions (null), seeds: {np.round(nulls, 2)}\")\nprint(f\"ratio to the null under the claim's seed: {ms / nulls[0]:.3f} (criterion: below 0.5)\")\nprint(\"per structure pair (n, median |d|):\\n\", sim.groupby([\"A\", \"B\"]).d.agg([\"size\", \"median\"]).round(2).T)\nprint(\"spread of HFO frequency across sessions (SD of session medians):\", round(Ga[(Ga.period == \"drug\") & Ga.drug_class.isin([\"5-HT2A\", \"NMDA\"])].groupby(\"session_id\").a2_med.median().std(), 1), \"Hz\")\n\n# %% md\n# **Result: ...**\n\n# %% md\n# ## Summary\n#\n# Filled in after the run.\n\n# %%\nprint(f\"notebook run time: {(time.time() - T0) / 60:.1f} min\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb1.py (file state is current in your context — no need to Read it back)
```

**Agent**

Testing notebook 1 on 6 sessions (one or two per drug) before the full run.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && sed 's/res = brys.hfo_pass(L)$/res = brys.hfo_pass(L, sessions={1, 5, 8, 31, 38, 78, 84, 93})/' nb1.py > nb1_dev.py && python py2nb.py nb1_dev.py entries/brys-2023/dev1.ipynb && cd entries/brys-2023 && time python -c "
import nbformat, nbclient
nb=nbformat.read('dev1.ipynb',4)
c=nbclient.NotebookClient(nb,timeout=3000,kernel_name='python3',allow_errors=True,resources={'metadata':{'path':'.'}})
c.execute()
nbformat.write(nb,'$TMPDIR/dev1_out.ipynb')
" 2>&1 | tail -3; rm -f dev1.ipynb
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.

real	11m18.939s
user	18m0.704s
sys	0m49.375s
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('dev1_out.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    out=''
    for o in c.outputs:
        if o.output_type=='stream': out+=o.text
        elif o.output_type=='error': out+='ERROR '+o.ename+': '+o.evalue+'\n'
        elif 'data' in o and 'text/plain' in o.data: out+=o.data['text/plain']+'\n'
    print('=====',tags, c.source[:60].replace('\n',' '))
    print(out[:3500])
EOF
```

```
<persisted-output>
Output too large (32.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e1aa7db8-84b2-4885-95df-8a3804cc1d3e/tool-results/b27ysm66p.txt

Preview (first 2KB):
===== [] import io import time import zlib  import numpy as np import
loaded tables and 354 units in 12 s

===== ['sanity'] print("animals:", len(t["animals"]), "| sessions:", len(sx),
animals: 9 | sessions: 76 | units: 354 | LFP files: 10186

sessions per animal and treatment (all in the dataset):
treatment  DOI  LSD  PCP  amphetamine  ketamine  All
name                                                
EA           0    4    0            7         8   19
EJ           2    3    3            1         3   12
EM           0    0    0            1         0    1
ER           3    1    2            1         1    8
ES           2    2    1            1         1    7
FA           0    1    0            1         6    8
FB           1    3    1            1         4   10
[... 34 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e1aa7db8-84b2-4885-95df-8a3804cc1d3e/tool-results/b27ysm66p.txt",
 "offset": 45
}
```

```
45	vStr       18   26   43   87
46	All        75  100  179  354
47	
48	spike times (s from injection): pre -2100.0 to -300.0, post 0.0 to 3600.0
49	units without spikes, pre: 2 post: 6
50	spike trains not sorted: 0
51	baseline rate, Hz: median 1.14, range 0.000 to 84.5
52	standardized drug rate z: median -0.16, range -3.40 to 122.3, undefined (no baseline variance) 2
53	
54	LFP time axes (s from injection) by system and period:
55	                    start_min    start_max      end_min  end_max        fs  n_files
56	system    period                                                                   
57	Neuralynx baseline    -2100.0 -1739.999017  -300.000000   -300.0  [1017.0]       42
58	          drug         1800.0  1800.000000  2506.100295   3600.0  [1017.0]       42
59	OpenEphys baseline    -2100.0 -2100.000000  -560.470000   -300.0  [2000.0]       25
60	          drug         1800.0  2670.000500  3441.204500   3600.0  [2000.0]       25
61	1/median sample interval equals fs within 0.1%: True
62	pairs of units with identical spike counts and first spike times: []
63	
64	===== ['finding-extra-sessions'] extra = sx[~sx["in_paper"]] print("sessions in the dataset b
[... 479 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import nbformat, datetime as dt
nb=nbformat.read('dev1_out.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    e=c.metadata.get('execution',{})
    if 'iopub.execute_input' in e:
        a=dt.datetime.fromisoformat(e['iopub.execute_input'].replace('Z','')); b=dt.datetime.fromisoformat(e['shell.execute_reply'].replace('Z',''))
        print(round((b-a).total_seconds()), c.metadata.get('tags',[]), c.source[:40].replace('\n',' '))
EOF
```

```
12 [] import io import time import zlib  impor
18 ['sanity'] print("animals:", len(t["animals"]), "| 
0 ['finding-extra-sessions'] extra = sx[~sx["in_paper"]] print("sessi
0 ['finding-unit-count'] print("units in the dataset:", len(n), "
0 ['finding-dose'] print("columns of sessions.csv:", list(t
0 ['finding-waveform-units'] wt = n.wave_t.map(lambda a: float(np.med
340 ['finding-no-behaviour'] import json, urllib.request names, marke
0 ['claim:fig2-fraction-modulated-units'] def fractions(d, by):     g = d.groupby(
1 ['claim:fig2g-5ht2a-inhibition-each-structure'] SEVEN = ["OC", "OFC", "mPFC", "TAA", "SM
0 ['claim:fig2g-nmda-in-excited-pc-inhibited'] SIX = ["OC", "OFC", "mPFC", "TAA", "SMC"
0 ['claim:fig2-thalamus-psychedelic-vs-amphetamine'] def thal(d):     d = d[d.struct.isin(SEV
0 ['claim:fig2i-bhattacharyya-distances'] def bhat_table(labels, d=main):     d = 
300 [] t1 = time.time() res = brys.hfo_pass(L, 
0 ['sanity'] print("detection rate by class and perio
1 ['claim:fig3-hfo-increase-psychedelics-not-amphetamine'] def state_test(d, value, hemi=True):    
0 ['claim:fig3-amphetamine-gamma'] fgrid = np.arange(20, 260.01, 0.5) def s
1 ['claim:figs8-no-difference-between-psychedelics'] drugs = ["LSD", "DOI", "ketamine", "PCP"
0 ['claim:fig3g-identical-prevalence-pattern'] def classes(D, ge33=True, lt5=False):   
0 ['claim:intro-hfo-structures'] FOUR = ["vStr", "mPFC", "OFC", "OC"] for
0 ['claim:hfo-frequency-5ht2a-lower'] def freq_tests(Wd, value):     out = {} 
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/brys-2023 && sed -i 's/^N_SUB = 10  # sub-windows per window, as the original IRASA code (see SUB_NOTE)/N_SUB = 5  # sub-windows per window; the original IRASA code uses 10 (SUB_NOTE; deviation, for run time)/' brys.py && grep -n "^N_SUB" brys.py && cd $TMPDIR && source dev/bin/activate && python prof.py && curl -s -m 30 "https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656?delimiter=/&limit=1000" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u
```

```
Wed Dec 16 20:12:06 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR; for f in one_bi_ga.m armorf.m pwcausal.m; do echo "=== $f"; curl -sL -m 20 https://raw.githubusercontent.com/fieldtrip/fieldtrip/ca6a597b6c6039c3032ac7ed72e754727d73ce35/external/bsmart/$f | grep -v "^\s*%" | grep -v "^\s*$" | head -80; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat >> entries/brys-2023/brys.py <<'EOF'


# ---------------------------------------------------------------- coupling (Figures 4 and 5)

HFO_STRUCTS = ["OC", "OFC", "mPFC", "vStr", "dStr"]  # prevalent HFO structures (Figure 5i legend)
GC_ORDER = 5  # paper, Granger causality: "model order of 5"
GC_WIN_S = 0.5  # paper, Granger causality: "500 ms window length"
AMP_FS = 100.0  # amplitude series for cross-correlations, decimated to 100 Hz (standard)
XC_MAX_LAG_S = 0.05  # cross-correlogram peak searched within +/- 50 ms (standard)
SHIFT_S = 0.5  # spike times shifted by 0.5 s for the clock check (standard)


def select_channels(rows, cap=MAX_WIRES):
    """Up to `cap` wires per structure, hemisphere and olfactory-bulb flag (lowest wire ids, a
    standard choice), so that bulb wires are kept for Figure 5g."""
    return (rows.sort_values("wire_id").groupby(["struct", "hemisphere", "ob"], group_keys=False)
            .head(cap))


def gc_spectra(x, y, fs, order=GC_ORDER, win_s=GC_WIN_S, freqs=None):
    """Bivariate Geweke spectral Granger causality, x->y and y->x. The series are cut into
    non-overlapping 500-ms trials, each demeaned, and one AR model of the given order is fitted
    by least squares over all trials (BSMART one_bi_ga fits Morf's lattice, armorf, over the
    trials; least squares is used here, a deviation)."""
    nl = int(round(win_s * fs))
    nt = min(len(x), len(y)) // nl
    X = np.stack([x[:nt * nl].reshape(nt, nl), y[:nt * nl].reshape(nt, nl)], 1).astype(np.float64)
    X = X - X.mean(2, keepdims=True)
    X = X / X.reshape(2, -1).std(1)[None, :, None] if False else X / X.std(axis=(0, 2))[None, :, None]
    p = order
    Y = X[:, :, p:].transpose(0, 2, 1).reshape(-1, 2)
    R = np.concatenate([X[:, :, p - k:nl - k].transpose(0, 2, 1).reshape(-1, 2) for k in range(1, p + 1)], 1)
    B, *_ = np.linalg.lstsq(R, Y, rcond=None)
    E = Y - R @ B
    Z = E.T @ E / len(E)
    A = B.T.reshape(2, p, 2).transpose(1, 0, 2)  # A[k] maps lag k+1 to the present
    if freqs is None:
        freqs = np.arange(1, fs / 2, 1.0)
    out = np.empty((2, len(freqs)))
    for fi, f in enumerate(freqs):
        Af = np.eye(2, dtype=complex) - sum(A[k] * np.exp(-2j * np.pi * f * (k + 1) / fs) for k in range(p))
        H = np.linalg.inv(Af)
        S = H @ Z @ H.conj().T
        # causality 1->0 (y->x) and 0->1 (x->y), Geweke (1982)
        s00, s11 = S[0, 0].real, S[1, 1].real
        out[1, fi] = np.log(s00 / (s00 - (Z[1, 1] - Z[0, 1] ** 2 / Z[0, 0]) * abs(H[0, 1]) ** 2))
        out[0, fi] = np.log(s11 / (s11 - (Z[0, 0] - Z[0, 1] ** 2 / Z[1, 1]) * abs(H[1, 0]) ** 2))
    return freqs, out  # out[0]: x->y, out[1]: y->x


def highest_peak(f, g):
    """Highest local maximum (Matlab findpeaks default: a sample larger than both neighbours)."""
    i = np.where((g[1:-1] > g[:-2]) & (g[1:-1] > g[2:]))[0] + 1
    if len(i) == 0:
        return np.nan, np.nan
    k = i[np.argmax(g[i])]
    return f[k], g[k]


def _acf_fwhm(r, fs, win_s=60.0, max_lag_s=0.3):
    """Mean autocorrelation (coefficient, mean removed) over 60-s windows; full width at half
    maximum of the peak at lag 0, in ms."""
    n = int(win_s * fs)
    m = int(max_lag_s * fs)
    acs = []
    for s in range(0, len(r) - n + 1, n):
        x = r[s:s + n] - r[s:s + n].mean()
        F = np.fft.rfft(x, 2 * n)
        ac = np.fft.irfft(np.abs(F) ** 2)[:m + 1]
        acs.append(ac / ac[0])
    ac = np.mean(acs, 0)
    below = np.where(ac < 0.5)[0]
    if len(below) == 0:
        return np.nan
    k = below[0]
    lag = (k - 1 + (ac[k - 1] - 0.5) / (ac[k - 1] - ac[k])) / fs
    return 2 * lag * 1000


def _xcorr_peaks(A, fs, win_s=60.0, max_lag_s=XC_MAX_LAG_S):
    """Peak over lags within +/- max_lag of the amplitude cross-correlation of every channel
    pair. Each 60-s window is z-scored per channel and the correlations are averaged over
    windows (paper, Instantaneous phase and amplitude)."""
    n = int(win_s * fs)
    m = int(round(max_lag_s * fs))
    nw = A.shape[1] // n
    acc = np.zeros((2 * m + 1, A.shape[0], A.shape[0]))
    for w in range(nw):
        Z = A[:, w * n:(w + 1) * n]
        Z = (Z - Z.mean(1, keepdims=True)) / (Z.std(1, keepdims=True) + 1e-12)
        for li, lag in enumerate(range(-m, m + 1)):
            if lag >= 0:
                acc[li] += Z[:, :n - lag] @ Z[:, lag:].T / (n - lag)
            else:
                acc[li] += Z[:, -lag:] @ Z[:, :n + lag].T / (n + lag)
    return (acc / max(nw, 1)).max(0)


def spike_stats(ph):
    """Rayleigh p, von Mises mean and kappa of spike phases."""
    if len(ph) < 2:
        return dict(n=len(ph), p=np.nan, mu=np.nan, kappa=np.nan)
    mu, k = circ_vmpar(ph)
    return dict(n=len(ph), p=rayleigh_p(ph), mu=mu, kappa=k)


def coupling_session(args):
    """All coupling measures of one session (a 5-HT2A or NMDA session of the paper).

    1. The session's HFO frequency f0: the median fitted a2 of detected windows in the drug
       period, over the prevalent HFO structures (paper, Instantaneous phase and amplitude: "the
       median HFO frequency of each recording (as determined by the a2 parameter)"; computed
       here from those structures only, a deviation). The same f0 is used for the baseline.
    2. Monopolar analytic signals in f0 +/- 5 Hz (64-order FIR, filtfilt, Hilbert) and in 110
       to 190 Hz (Figure 4d, 4f legends), per channel and period.
    3. Phase difference per channel pair (circular mean, resultant length, kappa); amplitude
       autocorrelation FWHM and cross-correlation peaks (drug period); spike phases per unit;
       Granger spectra between the first bipolar series of each structure and hemisphere.
    """
    sid, rows, units = args
    sel = select_channels(rows)
    res = dict(session_id=sid)
    data = {}
    for per in ["drug", "baseline"]:
        g = sel[sel.period == per].sort_values(["struct", "hemisphere", "wire_id"])
        xs = read_many(g["lfp_id"].tolist(), threads=8)
        tx, fs = read_taxis(int(g["taxis_id"].iloc[0]))
        out = [_prep(x, fs) for x in xs]
        X = np.stack([o[0][:min(len(oo[0]) for oo in out)] for o in out])
        fs2 = out[0][1]
        t0 = float(tx[0])
        data[per] = (g.reset_index(drop=True), X, fs2, t0)
    # 1. HFO frequency
    g, X, fs2, t0 = data["drug"]
    a2s = []
    for (st, hm), gg in g.groupby(["struct", "hemisphere"]):
        if st not in HFO_STRUCTS or len(gg) < 2:
            continue
        f, db, _ = group_spectra([X[i] for i in gg.index[:MAX_WIRES]], fs2)
        fits = fit_windows(f, db.mean(0))
        a2s += list(fits.loc[fits.det, "a2"])
    f0 = float(np.median(a2s)) if a2s else np.nan
    res["f0"], res["n_det_f0"] = f0, len(a2s)
    res["channels"] = data["drug"][0][["lfp_id", "wire_id", "struct", "hemisphere", "ob", "location_paxinos"]]
    for per in ["drug", "baseline"]:
        g, X, fs2, t0 = data[per]
        r = {}
        bands = {"wide": (110.0, 190.0)}
        if np.isfinite(f0):
            bands["f0"] = (f0 - 5, f0 + 5)
        for bname, (lo, hi) in bands.items():
            Zc = np.stack([analytic(x, fs2, lo, hi) for x in X]).astype(np.complex64)
            amp = np.abs(Zc)
            r[bname] = dict(med_amp=np.median(amp, 1))
            U = (Zc / (amp + 1e-12))[:, ::2]
            G = U @ U.conj().T / U.shape[1]
            r[bname]["G"] = G
            # spike phases, per unit, readings (i) circular mean over electrodes, (ii) phase of
            # the mean analytic signal, (iii) all electrode phases pooled; own wire excluded
            us = []
            for _, u in units.iterrows():
                others = np.where((g["struct"].values == u["struct"]) & (g["wire_id"].values != u["wire_id"]))[0]
                spk = u["post"] if per == "drug" else u["pre"]
                for shift in [0.0, SHIFT_S]:
                    idx = np.round((spk + shift - t0) * fs2).astype(int)
                    idx = idx[(idx >= 0) & (idx < Zc.shape[1])]
                    row = dict(neuron_id=u["neuron_id"], shift=shift, n_other=len(others))
                    if len(others) and len(idx) > 1:
                        z = Zc[others][:, idx]
                        ph = np.angle(z)
                        row["i"] = spike_stats(np.angle(np.exp(1j * ph).mean(0)))
                        row["ii"] = spike_stats(np.angle(z.mean(0)))
                        row["iii"] = spike_stats(ph.ravel())
                    us.append(row)
            r[bname]["units"] = us
            if bname == "f0" and per == "drug":
                # amplitude autocorrelation FWHM per channel and cross-correlation peaks
                q = int(round(fs2 / AMP_FS))
                A = signal.decimate(amp, q, axis=1, ftype="fir", zero_phase=True) if q > 1 else amp
                r[bname]["acf_fwhm"] = np.array([_acf_fwhm(a, fs2) for a in amp])
                r[bname]["xc_peak"] = _xcorr_peaks(A, fs2 / q)
            del Zc, amp, U
        # Granger: first two wires of each structure and hemisphere give one bipolar series
        bip, labels = [], []
        for (st, hm), gg in g.groupby(["struct", "hemisphere"]):
            if len(gg) >= 2:
                bip.append(X[gg.index[0]] - X[gg.index[1]])
                labels.append((st, hm))
        gc = []
        for i in range(len(bip)):
            for j in range(i + 1, len(bip)):
                if labels[i][0] == labels[j][0]:
                    continue
                fq, out = gc_spectra(bip[i], bip[j], fs2)
                gc.append(dict(src=labels[i], dst=labels[j], spec=out[0].astype(np.float32)))
                gc.append(dict(src=labels[j], dst=labels[i], spec=out[1].astype(np.float32)))
        r["gc"], r["gc_f"] = gc, (fq if gc else None)
        res[per] = r
    return res


def coupling_pass(L, units, sessions, workers=4):
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    tasks = [(s, L[L.session_id == s], units[units.session_id == s][["neuron_id", "wire_id", "struct", "pre", "post"]])
             for s in sessions]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        return list(ex.map(coupling_session, tasks))
EOF
cd entries/brys-2023 && python3 -c "import ast;ast.parse(open('brys.py').read())" && sed -i 's/    X = X \/ X.reshape(2, -1).std(1)\[None, :, None\] if False else X \/ X.std(axis=(0, 2))\[None, :, None\]/    X = X \/ X.std(axis=(0, 2))[None, :, None]/' brys.py && grep -n "X = X / X.std" brys.py
```

```
529:    X = X / X.std(axis=(0, 2))[None, :, None]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='brys.py'; s=open(p).read()
s=s.replace('''def analytic(x, fs, lo, hi):
    b = fir_band(fs, lo, hi)
    return signal.hilbert(signal.filtfilt(b, [1.0], x))''','''def analytic(x, fs, lo, hi):
    b = fir_band(fs, lo, hi)
    y = signal.filtfilt(b, [1.0], x)
    return signal.hilbert(y, N=sp_fft.next_fast_len(len(y)))[:len(y)]''')
s=s.replace('''        for bname, (lo, hi) in bands.items():
            Zc = np.stack([analytic(x, fs2, lo, hi) for x in X]).astype(np.complex64)''','''        for bname, (lo, hi) in bands.items():
            if bname == "wide":  # only the structures of the units are needed in this band
                keep = g["struct"].isin(set(units["struct"])).values
            else:
                keep = np.ones(len(g), bool)
            Zc = np.zeros((len(g), X.shape[1]), np.complex64)
            for i in np.where(keep)[0]:
                Zc[i] = analytic(X[i], fs2, lo, hi)''')
s=s.replace('''            r[bname] = dict(med_amp=np.median(amp, 1))
            U = (Zc / (amp + 1e-12))[:, ::2]
            G = U @ U.conj().T / U.shape[1]
            r[bname]["G"] = G''','''            r[bname] = dict(med_amp=np.median(amp, 1))
            if bname == "f0":
                U = (Zc / (amp + 1e-12))[:, ::2]
                r[bname]["G"] = U @ U.conj().T / U.shape[1]
                del U''')
s=s.replace("            del Zc, amp, U\n","            del Zc, amp\n")
s=s.replace('''        for (st, hm), gg in g.groupby(["struct", "hemisphere"]):
            if len(gg) >= 2:
                bip.append''','''        for (st, hm), gg in g.groupby(["struct", "hemisphere"]):
            if len(gg) >= 2 and st in HFO_STRUCTS:  # structures of Figure 5i (deviation, run time)
                bip.append''')
open(p,'w').write(s)
EOF
python3 -c "import ast;ast.parse(open('brys.py').read())"; cat > $TMPDIR/dev_c.py <<'EOF'
import sys, os, time, pickle, resource
sys.path.insert(0,'entries/brys-2023')
import brys
if __name__=='__main__':
    t=brys.tables(); L=brys.lfp_index(t); n=brys.load_neurons(t)
    sess=[int(x) for x in sys.argv[1].split(',')]
    t0=time.time(); r=brys.coupling_pass(L,n,sess,workers=min(4,len(sess))); print('time',time.time()-t0)
    pickle.dump(r,open(os.environ['TMPDIR']+'/coup_dev.pkl','wb'))
    for x in r: print(x['session_id'],x['f0'],x['n_det_f0'],len(x['channels']), {k:len(x['drug'][k]['units']) for k in ['wide','f0'] if k in x['drug']}, len(x['drug']['gc']))
    print(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
EOF
cd $TMPDIR && source dev/bin/activate && python dev_c.py 78
```

```
time 69.7149817943573
78 146.8452524485172 165 30 {'wide': 0, 'f0': 0} 50
3.1823
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/brys-2023 && python3 - <<'EOF'
p='brys.py'; s=open(p).read()
a=s.index('    sid, rows, units = args\n'); b=s.index('    for per in ["drug", "baseline"]:\n        g, X, fs2, t0 = data[per]\n')
new='''    sid, rows, units = args
    sel = select_channels(rows)
    res = dict(session_id=sid)

    def load(per):
        g = sel[sel.period == per].sort_values(["struct", "hemisphere", "wire_id"]).reset_index(drop=True)
        tx, fs = read_taxis(int(g["taxis_id"].iloc[0]))
        X = None
        for i, x in enumerate(read_many(g["lfp_id"].tolist(), threads=8)):
            x, fs2 = _prep(x, fs)
            if X is None:
                X = np.zeros((len(g), len(x)), np.float32)
            m = min(len(x), X.shape[1])
            X[i, :m] = x[:m]
        return g, X, fs2, float(tx[0])

    # 1. HFO frequency
    g, X, fs2, t0 = load("drug")
    a2s = []
    for (st, hm), gg in g.groupby(["struct", "hemisphere"]):
        if st not in HFO_STRUCTS or len(gg) < 2:
            continue
        f, db, _ = group_spectra([X[i] for i in gg.index[:MAX_WIRES]], fs2)
        fits = fit_windows(f, db.mean(0))
        a2s += list(fits.loc[fits.det, "a2"])
    f0 = float(np.median(a2s)) if a2s else np.nan
    res["f0"], res["n_det_f0"] = f0, len(a2s)
    res["channels"] = g[["lfp_id", "wire_id", "struct", "hemisphere", "ob", "location_paxinos"]]
    for per in ["drug", "baseline"]:
        if per == "baseline":
            del X
            g, X, fs2, t0 = load("baseline")
            res["channels_baseline"] = g[["wire_id"]]
'''
s=s[:a]+new+s[b+len('    for per in ["drug", "baseline"]:\n        g, X, fs2, t0 = data[per]\n'):]
s=s.replace('''            amp = np.abs(Zc)
            r[bname] = dict(med_amp=np.median(amp, 1))
            if bname == "f0":
                U = (Zc / (amp + 1e-12))[:, ::2]
                r[bname]["G"] = U @ U.conj().T / U.shape[1]
                del U''','''            amp = np.abs(Zc)
            r[bname] = dict(med_amp=np.median(amp, 1))
            if bname == "f0":
                U = Zc[:, ::2] / (amp[:, ::2] + 1e-12)
                r[bname]["G"] = U @ U.conj().T / U.shape[1]
                del U''')
s=s.replace("def coupling_pass(L, units, sessions, workers=4):","def coupling_pass(L, units, sessions, workers=3):")
open(p,'w').write(s)
EOF
python3 -c "import ast;ast.parse(open('brys.py').read())" && grep -n "data\[" brys.py; cd $TMPDIR && source dev/bin/activate && python dev_c.py 78,1,93
```

```
time 100.67183256149292
78 146.8452524485172 165 30 {'wide': 0, 'f0': 0} 50
1 136.71128882146456 12 18 {'wide': 8, 'f0': 8} 8
93 140.44105983778485 100 29 {'wide': 0, 'f0': 0} 50
1.99728
Shell cwd was reset to
```

**Agent**

Three sessions in parallel took 100 s at ~2 GB per worker, so 4 workers fit in memory and the 61 sessions should take ~26 min. Checking the dev outputs for sanity.

**Agent calls Bash**

```bash
cd entries/brys-2023 && sed -i 's/def coupling_pass(L, units, sessions, workers=3):/def coupling_pass(L, units, sessions, workers=4):/' brys.py && cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import pickle, os, numpy as np, sys
sys.path.insert(0,'entries/brys-2023'); import brys
r=pickle.load(open(os.environ['TMPDIR']+'/coup_dev.pkl','rb'))
for x in r:
    d=x['drug']['f0']; b=x['baseline']['f0']
    G=d['G']; iu=np.triu_indices(len(G),1)
    rr=np.abs(G[iu]); k=np.array([brys.circ_kappa(v,1e6) for v in rr]); ph=np.angle(G[iu])
    Gb=b['G']; kb=np.array([brys.circ_kappa(v,1e6) for v in np.abs(Gb[iu])])
    print(x['session_id'],'f0',round(x['f0'],1),'medamp',np.round(np.median(d['med_amp']),1),'kappa>1 drug',(k>1).mean().round(2),'base',(kb>1).mean().round(2),'|ph|<pi/4',(np.abs(ph[k>1])<np.pi/4).mean().round(2))
    print('  acf fwhm',np.round(d['acf_fwhm'],0)[:10]); xc=d['xc_peak']; print('  xc', np.round(xc[iu][:10],2))
    for u in x['drug']['wide']['units'][:4]: print('  unit',u.get('neuron_id'),u.get('shift'),{k:(round(v['p'],5),round(v['kappa'],3),round(v['mu'],2)) for k,v in u.items() if k in ('i','ii','iii')})
    gc=x['drug']['gc']; f=x['drug']['gc_f']
    if gc:
        pk=[brys.highest_peak(f,g['spec']) for g in gc]; print('  gc peaks drug',np.round(pk[:6],2))
        gcb=x['baseline']['gc']; pkb=[brys.highest_peak(f,g['spec']) for g in gcb]; print('  gc peaks base',np.round(pkb[:6],2))
EOF
```

```
78 f0 146.8 medamp 4.8 kappa>1 drug 0.34 base 0.18 |ph|<pi/4 0.67
  acf fwhm [69. 68. 67. 76. 66. 66. 70. 71. 70. 70.]
  xc [0.98 0.16 0.21 0.15 0.15 0.39 0.38 0.1  0.1  0.17]
  gc peaks drug [[1.70e+02 3.00e-02]
 [3.22e+02 0.00e+00]
 [3.43e+02 0.00e+00]
 [1.54e+02 0.00e+00]
 [1.34e+02 2.00e-02]
 [1.49e+02 4.00e-02]]
  gc peaks base [[230.   0.]
 [296.   0.]
 [348.   0.]
 [218.   0.]
 [395.   0.]
 [345.   0.]]
1 f0 136.7 medamp 13.5 kappa>1 drug 0.52 base 0.16 |ph|<pi/4 0.46
  acf fwhm [71. 69. 76. 78. 75. 79. 75. 75. 73. 73.]
  xc [0.99 0.91 0.86 0.97 0.8  0.93 0.93 0.97 0.96 0.78]
  unit 382 0.0 {'i': (0.01002, np.float32(0.042), np.float32(0.48)), 'ii': (0.00395, np.float32(0.046), np.float32(0.47)), 'iii': (0.00813, np.float32(0.022), np.float32(-0.03))}
  unit 382 0.5 {'i': (0.00932, np.float32(0.043), np.float32(-0.43)), 'ii': (0.04284, np.float32(0.035), np.float32(0.28)), 'iii': (0.00219, np.float32(0.024), np.float32(-0.19))}
[... 30 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb2.py",
 "content": "# %% md\n# # Brys et al. (2023) on EBRAINS MV16-7TC: spike entrainment and HFO coupling\n#\n# Paper: Brys et al. (2023), Communications Biology 6, 737, doi:10.1038/s42003-023-05093-6.\n# Dataset: EBRAINS doi:10.25493/MV16-7TC, version v1 (Knowledge Graph id\n# 84180d1d-b639-4074-9bd2-768b69550656), the version the paper cites and the only published\n# one (see the first notebook, `reproduce_brys_2023.ipynb`, for the pin and the data checks).\n# Claims file: `claims/brys-2023.yaml`, from the version of record.\n#\n# This notebook tests the claims of Figures 4 and 5 on the 61 sessions with a 5-HT2A agonist\n# or an NMDA antagonist that the paper lists (Table S5). For each session it streams up to four\n# wires per structure and hemisphere (olfactory bulb wires as a group of their own), both\n# periods, and computes:\n#\n# - the session's HFO frequency, the median fitted peak frequency a2 of detected windows in the\n#   drug period over the prevalent HFO structures (OC, OFC, mPFC, vStr, dStr), by the IRASA\n#   and peak-model detector of the first notebook;\n# - analytic signals of the monopolar LFPs in that frequency plus or minus 5 Hz (64-order FIR,\n#   forwards and backwards, Hilbert) and in 110 to 190 Hz;\n# - phase differences of all channel pairs, amplitude autocorrelations and cross-correlations,\n#   spike phases of each unit from the other wires of its structure, and Granger spectra\n#   between bipolar series of different structures.\n#\n# | Claim | Here |\n# |---|---|\n# | fig4-entrained-fraction | tested |\n# | fig4g-preferred-phase | tested |\n# | fig4g-kappa-increase | tested |\n# | fig4g-kappa-no-class-difference | tested |\n# | table-s3-vstr-taa-pc-kappa | tested |\n# | fig5b-spindle-length | tested |\n# | fig5c-amplitude-correlation-within-between | tested |\n# | fig5c-strong-between-structure-pairs | tested |\n# | fig5f-near-zero-phase | tested |\n# | fig5f-phase-inversion | tested |\n# | fig5g-ob-phase-lags-small | tested |\n# | fig5i-granger-peak-shift | tested |\n# | fig5-granger-hfo-increase | tested |\n# | fig5k-vstr-to-mpfc-strongest | tested |\n# | summary-hfo-network | decided from the claims it depends on |\n\n# %%\nimport time\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nimport brys\n\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\nT0 = time.time()\nt = brys.tables()\nsx = t[\"sessions_x\"]\nL = brys.lfp_index(t)\nn = brys.load_neurons(t)\nPSY = sx[sx.in_paper & sx.drug_class.isin([\"5-HT2A\", \"NMDA\"])].session_id.tolist()\nprint(\"sessions:\", len(PSY))\nR = brys.coupling_pass(L, n, PSY)\nprint(f\"coupling pass: {len(R)} sessions in {(time.time() - T0) / 60:.1f} min\")\n\n# %% tags=sanity\nS = pd.DataFrame([dict(session_id=r[\"session_id\"], f0=r[\"f0\"], n_det=r[\"n_det_f0\"], n_ch=len(r[\"channels\"]),\n                       n_ch_base=len(r[\"channels_baseline\"])) for r in R]).merge(sx[[\"session_id\", \"name\", \"treatment\", \"drug_class\", \"system\"]])\nprint(\"HFO frequency per session (Hz):\", S.f0.describe().round(1).to_dict())\nprint(\"sessions without an HFO detection in the drug period (no f0):\", S[S.f0.isna()].session_id.tolist())\nprint(\"channels per session: drug\", S.n_ch.describe()[[\"min\", \"50%\", \"max\"]].to_dict(), \"| baseline\", S.n_ch_base.describe()[[\"min\", \"50%\", \"max\"]].to_dict())\nprint(\"sessions by class:\", S.drug_class.value_counts().to_dict())\namps = np.concatenate([r[\"drug\"][\"f0\"][\"med_amp\"] for r in R if \"f0\" in r[\"drug\"]])\nprint(f\"median HFO-band amplitude per channel, drug (uV): median {np.median(amps):.1f}, range {amps.min():.2f} to {amps.max():.1f}\")\n\n# %% md\n# ## Spike entrainment (Figure 4)\n#\n# Each unit's spike phases come from the other wires of its structure (own wire excluded).\n# Readings of the claims file: band (a) 110 to 190 Hz, (b) f0 plus or minus 5 Hz; phase per\n# spike (i) circular mean of the wires' phases, (ii) phase of their mean analytic signal,\n# (iii) all wires' phases pooled. Entrained means a Rayleigh p below 0.001. The same\n# measures with every spike shifted by 0.5 s are the clock check: entrainment that is real\n# should vanish when spikes and LFP are misaligned by many HFO cycles.\n\n# %%\nU = []\nfor r in R:\n    for per in [\"drug\", \"baseline\"]:\n        for band, key in [(\"a\", \"wide\"), (\"b\", \"f0\")]:\n            if key not in r[per]:\n                continue\n            for u in r[per][key][\"units\"]:\n                for rd in [\"i\", \"ii\", \"iii\"]:\n                    if rd in u:\n                        U.append(dict(neuron_id=u[\"neuron_id\"], period=per, band=band, reading=rd, shift=u[\"shift\"],\n                                      n_other=u[\"n_other\"], **u[rd]))\nU = pd.DataFrame(U).merge(n[[\"neuron_id\", \"session_id\", \"animal_id\", \"name\", \"struct\", \"cell_type\", \"drug_class\"]], on=\"neuron_id\")\nunits_psy = n[n.session_id.isin(PSY)]\nprint(\"units in these sessions:\", len(units_psy), \"| with another wire of their structure among the streamed wires:\",\n      U[U.n_other > 0].neuron_id.nunique())\n\n# %% tags=claim:fig4-entrained-fraction\nU0 = U[U[\"shift\"] == 0]\ntab = U0.assign(ent=U0.p < 0.001).pivot_table(index=[\"band\", \"reading\"], columns=\"period\", values=\"ent\", aggfunc=\"mean\").mul(100).round(1)\ntab[\"n units\"] = U0.groupby([\"band\", \"reading\"]).neuron_id.nunique()\nprint(\"percent of units entrained (Rayleigh p < 0.001):\\n\", tab)\nsh = U[U[\"shift\"] > 0].assign(ent=lambda x: x.p < 0.001).pivot_table(index=[\"band\", \"reading\"], columns=\"period\", values=\"ent\", aggfunc=\"mean\").mul(100).round(1)\nprint(\"\\nclock check, spikes shifted by 0.5 s:\\n\", sh)\nprint(\"\\nexpected: psychedelic 37 +/- 3.7, baseline 28 +/- 2.8\")\nfor (b, rd), row in tab.iterrows():\n    print(b, rd, \"both within tolerance:\", abs(row[\"drug\"] - 37) <= 3.7 and abs(row[\"baseline\"] - 28) <= 2.8)\nprint(\"\\nper class and per animal, band (a), reading (ii):\")\nprint(U0[(U0.band == \"a\") & (U0.reading == \"ii\")].assign(ent=lambda x: x.p < 0.001).pivot_table(index=[\"drug_class\", \"name\"], columns=\"period\", values=\"ent\", aggfunc=[\"mean\", \"size\"]).round(2))\nprint(\"\\nalpha as a choice, band (a), reading (ii), percent entrained:\")\nfor a in [0.0001, 0.001, 0.01, 0.05]:\n    d = U0[(U0.band == \"a\") & (U0.reading == \"ii\")]\n    print(a, d.assign(e=d.p < a).groupby(\"period\").e.mean().mul(100).round(1).to_dict())\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig4g-preferred-phase\ndef circ_mean(a):\n    return float(np.angle(np.exp(1j * np.asarray(a)).mean()))\n\nrows = []\nfor (b, rd, per), d in U0.groupby([\"band\", \"reading\", \"period\"]):\n    for sel_name, dd in [(\"kappa > 0.1\", d[d.kappa > 0.1]), (\"kappa > 0.1 and entrained\", d[(d.kappa > 0.1) & (d.p < 0.001)])]:\n        for ct in [\"PC\", \"IN\", \"X\"]:\n            x = dd[dd.cell_type == ct]\n            pref = np.angle(np.exp(1j * (x.mu.values - np.pi)))  # zero at the trough (Hilbert phase pi)\n            rows.append(dict(band=b, reading=rd, period=per, set=sel_name, cls=ct, n=len(x),\n                             mean_rel_trough=round(circ_mean(pref), 2) if len(x) else np.nan,\n                             rayleigh_p=float(f\"{brys.rayleigh_p(pref):.3g}\") if len(x) > 1 else np.nan))\nP = pd.DataFrame(rows)\nP[\"ok\"] = (P.rayleigh_p < 0.05) & P.mean_rel_trough.between(-2.5, -1.5)\nprint(P[P.period == \"drug\"].to_string(index=False))\nprint(\"\\nreadings where all three classes meet the criterion, drug window:\")\nprint(P[P.period == \"drug\"].groupby([\"band\", \"reading\", \"set\"]).ok.sum().to_string())\nprint(\"\\nbaseline (variant):\\n\", P[P.period == \"baseline\"].groupby([\"band\", \"reading\", \"set\"]).ok.sum().to_string())\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig4g-kappa-increase\ndef kappa_sets(d):\n    dd = d.pivot_table(index=[\"neuron_id\", \"session_id\", \"animal_id\", \"drug_class\", \"struct\", \"cell_type\"], columns=\"period\", values=[\"kappa\", \"p\"]).dropna()\n    dd.columns = [f\"{a}_{b}\" for a, b in dd.columns]\n    dd = dd.reset_index()\n    return {\"(a) all units\": dd, \"(b) kappa > 0.1\": dd[(dd.kappa_drug > 0.1) | (dd.kappa_baseline > 0.1)],\n            \"(c) entrained\": dd[(dd.p_drug < 0.001) | (dd.p_baseline < 0.001)]}\n\nKS = {}\nfor (b, rd), d in U0.groupby([\"band\", \"reading\"]):\n    for sname, dd in kappa_sets(d).items():\n        KS[(b, rd, sname)] = dd\n        long = pd.concat([dd.assign(kappa=dd.kappa_baseline, drug=0), dd.assign(kappa=dd.kappa_drug, drug=1)])\n        coef, p = brys.mixed_fit(long, \"kappa ~ drug\", \"drug\", vc=(\"session_id\", \"neuron_id\"))\n        inc = 100 * (dd.kappa_drug.mean() / dd.kappa_baseline.mean() - 1)\n        print(f\"band {b}, reading {rd}, {sname}: n={len(dd)}, mean kappa baseline {dd.kappa_baseline.mean():.4f}, drug {dd.kappa_drug.mean():.4f}, \"\n              f\"increase {inc:.1f}%, mixed p = {p if isinstance(p, str) else f'{p:.3g}'}, signed-rank p = {stats.wilcoxon(dd.kappa_drug, dd.kappa_baseline).pvalue:.3g}\")\nprint(\"expected: 17 +/- 1.7 percent, p < 0.05\")\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig4g-kappa-no-class-difference\nfor k, dd in KS.items():\n    d = dd.assign(nmda=(dd.drug_class == \"NMDA\").astype(int))\n    coef, p = brys.mixed_fit(d, \"kappa_drug ~ nmda\", \"nmda\")\n    print(k, f\"n={len(d)}: 5-HT2A {d[d.nmda == 0].kappa_drug.mean():.4f}, NMDA {d[d.nmda == 1].kappa_drug.mean():.4f}, \"\n          f\"difference {coef:.4f}, p = {p if isinstance(p, str) else f'{p:.3g}'}\")\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:table-s3-vstr-taa-pc-kappa\nfor (b, rd), d in U0[U0.period == \"drug\"].groupby([\"band\", \"reading\"]):\n    m = d.groupby([\"struct\", \"cell_type\"]).kappa.agg([\"mean\", \"sem\", \"size\"])\n    top = m[\"mean\"].idxmax()\n    top3 = m[m[\"size\"] >= 3][\"mean\"].idxmax()\n    v, ta = m.loc[(\"vStr\", \"PC\")] if (\"vStr\", \"PC\") in m.index else None, m.loc[(\"TAA\", \"PC\")] if (\"TAA\", \"PC\") in m.index else None\n    print(f\"band {b}, reading {rd}: vStr PC {v['mean']:.3f} (n={int(v['size'])}), TAA PC {ta['mean']:.3f} (n={int(ta['size'])}); \"\n          f\"highest population {top} {m.loc[top, 'mean']:.3f}; highest with n >= 3 {top3}\")\n    if (b, rd) == (\"a\", \"ii\"):\n        print(m.round(3).to_string())\nprint(\"expected: vStr PC 0.27 +/- 0.06, TAA PC 0.24 +/- 0.04\")\n\n# %% md\n# **Result: ...**\n\n# %% md\n# ## Amplitude co-modulation (Figure 5b, 5c)\n\n# %%\nCH = []\nPR = []\nfor r in R:\n    if \"f0\" not in r[\"drug\"]:\n        continue\n    ch = r[\"channels\"].reset_index(drop=True)\n    d = r[\"drug\"][\"f0\"]\n    ch = ch.assign(session_id=r[\"session_id\"], amp=d[\"med_amp\"], fwhm=d[\"acf_fwhm\"])\n    CH.append(ch)\n    base_w = list(r[\"channels_baseline\"].wire_id)\n    Gb = r[\"baseline\"][\"f0\"][\"G\"] if \"f0\" in r[\"baseline\"] else None\n    iu = np.triu_indices(len(ch), 1)\n    for i, j in zip(*iu):\n        g = d[\"G\"][i, j]\n        row = dict(session_id=r[\"session_id\"], wi=ch.wire_id[i], wj=ch.wire_id[j], si=ch.struct[i], sj=ch.struct[j],\n                   obi=ch.ob[i], obj=ch.ob[j], ampi=ch.amp[i], ampj=ch.amp[j], xc=d[\"xc_peak\"][i, j],\n                   phase=np.angle(g), r=np.abs(g), f0=r[\"f0\"])\n        if Gb is not None and ch.wire_id[i] in base_w and ch.wire_id[j] in base_w:\n            gb = Gb[base_w.index(ch.wire_id[i]), base_w.index(ch.wire_id[j])]\n            row.update(r_base=np.abs(gb), phase_base=np.angle(gb))\n        PR.append(row)\nCH = pd.concat(CH, ignore_index=True).merge(sx[[\"session_id\", \"drug_class\", \"name\"]])\nPR = pd.DataFrame(PR).merge(sx[[\"session_id\", \"drug_class\", \"name\", \"animal_id\"]])\nPR[\"kappa\"] = [brys.circ_kappa(v, 10 ** 6) for v in PR.r]\nPR[\"kappa_base\"] = [brys.circ_kappa(v, 10 ** 6) if np.isfinite(v) else np.nan for v in PR.r_base]\nprint(\"channels:\", len(CH), \"| channel pairs:\", len(PR), \"| pairs with a baseline:\", int(PR.r_base.notna().sum()))\n\n# %% tags=claim:fig5b-spindle-length\nfor thr in [15, 5]:\n    c = CH[(CH.amp > thr)]\n    print(f\"channels with median amplitude above {thr} uV: {len(c)} in {c.session_id.nunique()} sessions; \"\n          f\"FWHM mean {c.fwhm.mean():.1f} +/- {c.fwhm.std():.1f} ms, median {c.fwhm.median():.1f} ms, range {c.fwhm.min():.0f} to {c.fwhm.max():.0f}\")\nprint(\"expected: 50 +/- 18 ms (15 uV channels)\")\nprint(\"per class, 15 uV channels:\", CH[CH.amp > 15].groupby(\"drug_class\").fwhm.agg([\"mean\", \"std\", \"size\"]).round(1).to_dict(\"index\"))\nprint(\"per animal, 15 uV channels:\", CH[CH.amp > 15].groupby(\"name\").fwhm.agg([\"mean\", \"size\"]).round(1).to_dict(\"index\"))\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig5c-amplitude-correlation-within-between\ndef amp_pairs(thr):\n    return PR[(PR.ampi > thr) & (PR.ampj > thr)].assign(within=lambda x: x.si == x.sj,\n                                                         combo=lambda x: [tuple(sorted(p)) for p in zip(x.si, x.sj)])\nfor thr in [15, 5]:\n    d = amp_pairs(thr)\n    w, b = d[d.within].xc, d[~d.within].xc\n    p = stats.ranksums(w, b).pvalue if len(w) and len(b) else np.nan\n    print(f\"(i) pairs, both channels above {thr} uV: n={len(d)} (within {len(w)}, between {len(b)}); median within {w.median():.3f} \"\n          f\"(SD {w.std():.2f}), between {b.median():.3f} (SD {b.std():.2f}); rank sum p = {p:.3g}\")\n    c = d.groupby([\"combo\", \"within\"]).xc.mean().reset_index()\n    cw, cb = c[c.within].xc, c[~c.within].xc\n    p2 = stats.ranksums(cw, cb).pvalue if len(cw) and len(cb) else np.nan\n    print(f\"(ii) structure combinations, above {thr} uV: within {len(cw)} combinations, median {cw.median():.3f}; between {len(cb)}, median {cb.median():.3f}; rank sum p = {p2:.3g}\")\nprint(\"expected: within 0.82 +/- 0.10, between 0.40 +/- 0.15, p < 0.001\")\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig5c-strong-between-structure-pairs\nNAMED = [(\"OC\", \"vStr\"), (\"OC\", \"OFC\"), (\"OFC\", \"vStr\"), (\"mPFC\", \"vStr\")]\nfor thr in [15, 5]:\n    d = amp_pairs(thr)\n    m = d[~d.within].groupby(\"combo\").xc.agg([\"mean\", \"size\"]).sort_values(\"mean\", ascending=False)\n    print(f\"\\nbetween-structure combinations, channels above {thr} uV (mean peak cross-correlation):\\n\", m.round(3).to_string())\n    print(\"named pairs above 0.7:\", {p: (round(m.loc[p, \"mean\"], 3) if p in m.index else \"not recorded\") for p in NAMED},\n          \"| count above 0.7 of the four:\", sum(p in m.index and m.loc[p, \"mean\"] > 0.7 for p in NAMED))\n    print(\"other combinations above 0.7:\", [p for p in m.index[m[\"mean\"] > 0.7] if p not in NAMED])\n\n# %% md\n# **Result: ...**\n\n# %% md\n# ## Phase synchrony (Figure 5f, 5g)\n\n# %% tags=claim:fig5f-near-zero-phase\nfor rdg, sel in [(\"(a) both channels above 5 uV\", (PR.ampi > 5) & (PR.ampj > 5)), (\"(b) pair mean above 5 uV\", (PR.ampi + PR.ampj) / 2 > 5)]:\n    d = PR[sel]\n    k1 = d.kappa > 1\n    near = (np.abs(d.phase[k1]) < np.pi / 4).mean()\n    db = d.dropna(subset=[\"kappa_base\"])\n    inc = 100 * (db.kappa.median() / db.kappa_base.median() - 1)\n    p = stats.wilcoxon(db.kappa, db.kappa_base).pvalue\n    print(f\"{rdg}: pairs {len(d)}; kappa > 1: drug {100 * k1.mean():.1f}%, baseline {100 * (db.kappa_base > 1).mean():.1f}%; \"\n          f\"median kappa drug {db.kappa.median():.3f}, baseline {db.kappa_base.median():.3f}, increase {inc:.1f}% (signed rank p = {p:.3g}, n={len(db)}); \"\n          f\"|phase| < pi/4 among kappa > 1: {100 * near:.1f}%\")\n    print(\"   per class, kappa > 1 drug %:\", d.groupby(\"drug_class\").kappa.apply(lambda k: round(100 * (k > 1).mean(), 1)).to_dict(),\n          \"| per animal:\", d.groupby(\"name\").kappa.apply(lambda k: round(100 * (k > 1).mean(), 1)).to_dict())\nprint(\"expected: 86 +/- 8.6, 71 +/- 7.1, 47 +/- 4.7, 95 +/- 9.5\")\nprint(\"kappa > 1 as a threshold: share of pairs with kappa above 0.5, 1, 2:\", [round(100 * (PR.kappa > k).mean(), 1) for k in [0.5, 1, 2]])\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig5f-phase-inversion\ndef sname(s, ob):\n    return \"OB\" if ob else s\nPR[\"gi\"] = [sname(s, o) for s, o in zip(PR.si, PR.obi)]\nPR[\"gj\"] = [sname(s, o) for s, o in zip(PR.sj, PR.obj)]\nfor rdg, sel in [(\"(a) both above 5 uV\", (PR.ampi > 5) & (PR.ampj > 5)), (\"(b) pair mean above 5 uV\", (PR.ampi + PR.ampj) / 2 > 5), (\"all pairs\", PR.r >= 0)]:\n    d = PR[sel]\n    inv = (np.abs(d.phase) > 3 * np.pi / 4) & (d.kappa > 1)\n    intra = d.si == d.sj\n    print(f\"{rdg}: inverted pairs {int(inv.sum())}; (a) of intrastructural pairs {100 * inv[intra].mean():.2f}% (n={int(intra.sum())}), \"\n          f\"of intrastructural pairs with kappa > 1 {100 * inv[intra & (d.kappa > 1)].mean():.2f}%; (b) of all pairs with kappa > 1 {100 * inv[d.kappa > 1].mean():.2f}% (n={int((d.kappa > 1).sum())})\")\n    st = d[inv & intra]\n    found = sorted(set(st.gi[st.gi == st.gj]) | set(st.si))\n    print(\"   structures with inverted intrastructural pairs (OB when both wires are bulb wires):\", found,\n          \"| of the five named:\", [s for s in [\"OB\", \"OC\", \"OFC\", \"mPFC\", \"vStr\"] if s in set(st.gi) | set(st.gj) | set(st.si)])\nprint(\"expected: about 2 +/- 0.5 percent\")\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig5g-ob-phase-lags-small\nOBT = [\"OC\", \"vStr\", \"dStr\", \"OFC\", \"mPFC\"]\nrows = []\nfor _, p in PR.iterrows():\n    if p.obi and not p.obj and p.sj in OBT:\n        rows.append(dict(struct=p.sj, phase=-p.phase, r=p.r, f0=p.f0, session_id=p.session_id))\n    elif p.obj and not p.obi and p.si in OBT:\n        rows.append(dict(struct=p.si, phase=p.phase, r=p.r, f0=p.f0, session_id=p.session_id))\nOBP = pd.DataFrame(rows)\nprint(\"pairs of a bulb wire and a wire in OC, vStr, dStr, OFC or mPFC:\", len(OBP), \"in\", OBP.session_id.nunique() if len(OBP) else 0, \"sessions\")\nfor rdg, d in [(\"all pairs\", OBP), (\"pairs with r >= 0.5\", OBP[OBP.r >= 0.5] if len(OBP) else OBP)]:\n    if not len(d):\n        print(rdg, \": none\")\n        continue\n    m = d.groupby(\"struct\").agg(n=(\"phase\", \"size\"), median_phase=(\"phase\", \"median\"),\n                                delay_ms=(\"phase\", lambda x: np.nan))\n    m[\"delay_ms\"] = d.assign(dl=1000 * d.phase / (2 * np.pi * d.f0)).groupby(\"struct\").dl.median()\n    m[\"wilcoxon_p\"] = d.groupby(\"struct\").phase.apply(lambda x: stats.wilcoxon(x).pvalue if len(x) > 1 else np.nan)\n    m[\"in_range\"] = m.median_phase.abs().between(0.0009, 0.495)\n    print(f\"\\n{rdg} (phase positive when the structure leads):\\n\", m.round(4).to_string())\n    print(\"all medians in 0.0009 to 0.495 rad:\", bool(m.in_range.all()), \"| all delays under 1 ms:\", bool((m.delay_ms.abs() < 1).all()))\n\n# %% md\n# **Result: ...**\n\n# %% md\n# ## Granger causality (Figure 5i to 5k)\n#\n# Bipolar series are the first two wires of each structure and hemisphere in OC, OFC, mPFC,\n# vStr and dStr; spectra between series of different structures, both directions.\n\n# %%\nGC = []\nfor r in R:\n    for per in [\"drug\", \"baseline\"]:\n        f = r[per][\"gc_f\"]\n        for g in r[per][\"gc\"]:\n            fpk, vpk = brys.highest_peak(f, g[\"spec\"])\n            row = dict(session_id=r[\"session_id\"], period=per, src=g[\"src\"][0], dst=g[\"dst\"][0], src_h=g[\"src\"][1], dst_h=g[\"dst\"][1],\n                       peak_f=fpk, peak_v=vpk, gamma_mean=g[\"spec\"][(f >= 25) & (f <= 75)].mean(), f0=r[\"f0\"])\n            if np.isfinite(r[\"f0\"]):\n                hb = (f >= r[\"f0\"] - 10) & (f <= r[\"f0\"] + 10)\n                row.update(hfo_mean=g[\"spec\"][hb].mean(), hfo_peak=g[\"spec\"][hb].max())\n            GC.append(row)\nGC = pd.DataFrame(GC).merge(sx[[\"session_id\", \"drug_class\", \"name\"]])\nGC[\"band\"] = np.where(GC.peak_f.between(25, 75), \"gamma\", np.where((GC.peak_f - GC.f0).abs() <= 10, \"HFO\", \"other\"))\nprint(\"directed bipolar pairs:\", GC.groupby(\"period\").size().to_dict())\nprint(\"peak value range:\", GC.peak_v.describe().round(3).to_dict())\n\n# %% tags=claim:fig5i-granger-peak-shift\nfor thr in [0.2, 0.05, 0.0]:\n    d = GC[GC.peak_v > thr]\n    print(f\"pairs with peak above {thr}: band of the highest peak by period:\\n\", d.groupby([\"period\", \"band\"]).size().unstack(fill_value=0))\nprint(\"\\nmedian peak frequency by period:\", GC.groupby(\"period\").peak_f.median().to_dict())\nhist = GC.assign(fb=(GC.peak_f // 10) * 10).groupby([\"period\", \"fb\"]).size().unstack(0, fill_value=0)\nprint(\"histogram of peak frequency (10-Hz bins, all pairs):\\n\", hist[hist.sum(1) > 0].T.to_string())\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig5-granger-hfo-increase\nfor pairs_name, d0 in [(\"(i) all pairs\", GC), (\"(ii) peak above 0.2\", GC[GC.peak_v > 0.2])]:\n    for meas in [\"hfo_mean\", \"hfo_peak\"]:\n        b, dr = d0[d0.period == \"baseline\"][meas].dropna(), d0[d0.period == \"drug\"][meas].dropna()\n        if len(b) and len(dr):\n            print(f\"{pairs_name}, {meas}: baseline mean {b.mean():.4f} (n={len(b)}), drug {dr.mean():.4f} (n={len(dr)}), \"\n                  f\"increase {100 * (dr.mean() / b.mean() - 1):.1f}%, rank sum p = {stats.ranksums(dr, b).pvalue:.3g}\")\n        else:\n            print(f\"{pairs_name}, {meas}: too few pairs (baseline {len(b)}, drug {len(dr)})\")\n    b, dr = d0[d0.period == \"baseline\"].gamma_mean, d0[d0.period == \"drug\"].gamma_mean\n    if len(b) and len(dr):\n        print(f\"{pairs_name}, gamma 25-75 Hz mean: baseline {b.mean():.4f}, drug {dr.mean():.4f}, change {100 * (dr.mean() / b.mean() - 1):.1f}%, rank sum p = {stats.ranksums(dr, b).pvalue:.3g}\")\nprint(\"expected: HFO band +97 +/- 9.7 percent, p < 0.001; gamma not significant\")\n\n# %% md\n# **Result: ...**\n\n# %% tags=claim:fig5k-vstr-to-mpfc-strongest\nk = GC[GC.period == \"drug\"].groupby([\"src\", \"dst\"]).hfo_peak.agg([\"median\", \"size\"]).sort_values(\"median\", ascending=False)\nprint(k.round(4).to_string())\nrank = list(k.index).index((\"vStr\", \"mPFC\")) + 1 if (\"vStr\", \"mPFC\") in k.index else None\nprint(\"rank of vStr to mPFC:\", rank, \"of\", len(k))\n\n# %% md\n# **Result: ...**\n\n# %% md\n# ## Summary\n#\n# Filled in after the run.\n\n# %%\nprint(f\"notebook run time: {(time.time() - T0) / 60:.1f} min\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb2.py (file state is current in your context — no need to Read it back)
```

**Agent**

Testing notebook 2 on 4 sessions.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && sed 's/^R = brys.coupling_pass(L, n, PSY)$/R = brys.coupling_pass(L, n, [1, 5, 11, 78])/' nb2.py > nb2_dev.py && grep -c "coupling_pass(L, n, \[1" nb2_dev.py && python py2nb.py nb2_dev.py entries/brys-2023/dev2.ipynb && cd entries/brys-2023 && python -c "
import nbformat, nbclient
nb=nbformat.read('dev2.ipynb',4)
c=nbclient.NotebookClient(nb,timeout=3000,kernel_name='python3',allow_errors=True,resources={'metadata':{'path':'.'}})
c.execute()
nbformat.write(nb,'$TMPDIR/dev2_out.ipynb')
" 2>&1 | grep -v Kernel | tail -3; rm -f dev2.ipynb; cd $TMPDIR && python - <<'EOF'
import nbformat
nb=nbformat.read('dev2_out.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    out=''
    for o in c.outputs:
        if o.output_type=='stream': out+=o.text
        elif o.output_type=='error': out+='ERROR '+o.ename+': '+o.evalue+'\n'
        elif 'data' in o and 'text/plain' in o.data: out+=o.data['text/plain']+'\n'
    print('=====',c.metadata.get('tags',[]), c.source[:50].replace('\n',' '))
    print(out[:2500])
EOF
```

```
1
===== [] import time  import numpy as np import pandas as p
sessions: 61
coupling pass: 4 sessions in 1.7 min

===== ['sanity'] S = pd.DataFrame([dict(session_id=r["session_id"],
HFO frequency per session (Hz): {'count': 2.0, 'mean': 141.8, 'std': 7.2, 'min': 136.7, '25%': 139.2, '50%': 141.8, '75%': 144.3, 'max': 146.8}
sessions without an HFO detection in the drug period (no f0): [5, 11]
channels per session: drug {'min': 18.0, '50%': 20.0, 'max': 30.0} | baseline {'min': 18.0, '50%': 20.0, 'max': 30.0}
sessions by class: {'NMDA': 2, '5-HT2A': 2}
median HFO-band amplitude per channel, drug (uV): median 10.7, range 1.60 to 32.2

===== [] U = [] for r in R:     for per in ["drug", "baseli
units in these sessions: 291 | with another wire of their structure among the streamed wires: 17

===== ['claim:fig4-entrained-fraction'] U0 = U[U["shift"] == 0] tab = U0.assign(ent=U0.p <
percent of units entrained (Rayleigh p < 0.001):
 period        baseline  drug  n units
band reading                         
a    i             0.0   5.9       17
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'entries/brys-2023'); import brys, numpy as np, pandas as pd
import statsmodels.formula.api as smf
rng=np.random.default_rng(0)
dd=pd.DataFrame(dict(neuron_id=np.arange(40),session_id=rng.integers(0,8,40),animal_id=rng.integers(0,3,40),kappa_drug=rng.random(40).astype(np.float32),kappa_baseline=rng.random(40).astype(np.float32)))
long=pd.concat([dd.assign(kappa=dd.kappa_baseline,drug=0),dd.assign(kappa=dd.kappa_drug,drug=1)])
try:
    r=smf.mixedlm("kappa ~ drug", long, groups=long["animal_id"], vc_formula={"session_id":"0 + C(session_id)","neuron_id":"0 + C(neuron_id)"}).fit()
    print(r.pvalues)
except Exception as e: import traceback; traceback.print_exc()
EOF
```

```
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/statsmodels/regression/mixed_linear_model.py", line 2384, in fit
    rslt = super().fit(
        start_params=packed,
    ...<2 lines>...
        **fit_kwargs,
    )
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/statsmodels/base/model.py", line 610, in fit
    xopt, retvals, optim_settings = optimizer._fit(
                                    ~~~~~~~~~~~~~~^
        f,
        ^^
    ...<10 lines>...
        full_output=full_output,
        ^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/statsmodels/base/optimizer.py", line 264, in _fit
    xopt, retvals = func(
[... 43 more lines not kept]
```

**Agent**

Duplicate row indices from the concatenation break statsmodels; resetting the index in the helper fixes it. Applying all fixes.

**Agent calls Bash**

```bash
cd entries/brys-2023 && python3 - <<'EOF'
p='brys.py'; s=open(p).read()
s=s.replace('''    vcf = {v: f"0 + C({v})" for v in vc}
    try:
        with warnings.catch_warnings():''','''    vcf = {v: f"0 + C({v})" for v in vc}
    df = df.reset_index(drop=True)
    try:
        with warnings.catch_warnings():''')
s=s.replace('''    d = df.dropna(subset=[value]).copy()''','''    d = df.dropna(subset=[value]).reset_index(drop=True)''')
s=s.replace('SHIFT_S = 0.5  # spike times shifted by 0.5 s for the clock check (standard)','SHIFT_S = 0.5033  # spikes shifted for the clock check; not a multiple of the 20-ms mains period (75.5 cycles at 150 Hz) (standard)')
open(p,'w').write(s)
p='/tmp/claude-1001/nb2.py'; s=open(p).read()
s=s.replace('''    v, ta = m.loc[("vStr", "PC")] if ("vStr", "PC") in m.index else None, m.loc[("TAA", "PC")] if ("TAA", "PC") in m.index else None
    print(f"band {b}, reading {rd}: vStr PC {v['mean']:.3f} (n={int(v['size'])}), TAA PC {ta['mean']:.3f} (n={int(ta['size'])}); "
          f"highest population {top} {m.loc[top, 'mean']:.3f}; highest with n >= 3 {top3}")''','''    md, sz = m["mean"].to_dict(), m["size"].to_dict()
    vs, ta = ("vStr", "PC"), ("TAA", "PC")
    print(f"band {b}, reading {rd}: vStr PC {md.get(vs, np.nan):.3f} (n={sz.get(vs, 0)}), TAA PC {md.get(ta, np.nan):.3f} (n={sz.get(ta, 0)}); "
          f"highest population {top} {md[top]:.3f}; highest with n >= 3 {top3}; "
          f"both within tolerance: {abs(md.get(vs, np.nan) - 0.27) <= 0.06 and abs(md.get(ta, np.nan) - 0.24) <= 0.04}")''')
s=s.replace('''    top3 = m[m["size"] >= 3]["mean"].idxmax()''','''    top3 = m[m["size"] >= 3]["mean"].idxmax() if (m["size"] >= 3).any() else None''')
s=s.replace('''    print("named pairs above 0.7:", {p: (round(m.loc[p, "mean"], 3) if p in m.index else "not recorded") for p in NAMED},
          "| count above 0.7 of the four:", sum(p in m.index and m.loc[p, "mean"] > 0.7 for p in NAMED))''','''    md = m["mean"].to_dict()
    print("named pairs:", {p: (round(md[p], 3) if p in md else "not recorded") for p in NAMED},
          "| count above 0.7 of the four:", sum(md.get(p, 0) > 0.7 for p in NAMED))''')
s=s.replace('''    print("other combinations above 0.7:", [p for p in m.index[m["mean"] > 0.7] if p not in NAMED])''','''    print("other combinations above 0.7:", [p for p, v in md.items() if v > 0.7 and p not in NAMED])''')
s=s.replace("print(\"\\nclock check, spikes shifted by 0.5 s:\\n\", sh)","print(f\"\\nclock check, spikes shifted by {brys.SHIFT_S} s:\\n\", sh)")
s=s.replace("print(\"histogram of peak frequency (10-Hz bins, all pairs):\\n\", hist[hist.sum(1) > 0].T.to_string())","print(\"histogram of peak frequency (10-Hz bins, all pairs):\\n\", hist[hist.sum(axis=1) > 0].T.to_string())")
open(p,'w').write(s)
p='/tmp/claude-1001/nb1.py'; s=open(p).read()
a=s.index('# %% tags=finding-no-behaviour'); b=s.index('# %% md\n# ## Firing rates')
s=s[:a]+'''# %% tags=finding-no-behaviour
import json
url = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{brys.KG_ID}?delimiter=/&limit=1000"
top = json.loads(brys.fsspec.open(url, "rb").open().read())["objects"]
print("top-level entries:", [o.get("subdir") or o.get("name") for o in top])
print("files listed under Tables/:", sorted(t.keys())[:7])
print("file types under LFPs/ and Timeaxes/: lfp-XXXXX.mat (", len(L), "files ) and taxis-XXX.mat (", len(t["taxis"]), "files )")

'''+s[b:]
s=s.replace('cand = n.struct.isin(GROUP) & feat.notna().all(1)','cand = n.struct.isin(GROUP) & feat.notna().all(axis=1)')
open(p,'w').write(s)
EOF
grep -n "SHIFT_S =" brys.py; date -u
```

```
512:SHIFT_S = 0.5033  # spikes shifted for the clock check; not a multiple of the 20-ms mains period (75.5 cycles at 150 Hz) (standard)
Wed Dec 16 20:23:07 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/print("files listed under Tables\/:", sorted(t.keys())\[:7\])/print("tables:", sorted(k for k in t if k != "sessions_x"))/' nb1.py && grep -n '"tables:"' nb1.py && source dev/bin/activate && sed 's/^R = brys.coupling_pass(L, n, PSY)$/R = brys.coupling_pass(L, n, [1, 5, 11, 78])/' nb2.py > nb2_dev.py && python py2nb.py nb2_dev.py entries/brys-2023/dev2.ipynb && cd entries/brys-2023 && python -c "
import nbformat, nbclient
nb=nbformat.read('dev2.ipynb',4)
c=nbclient.NotebookClient(nb,timeout=3000,kernel_name='python3',allow_errors=True,resources={'metadata':{'path':'.'}})
c.execute()
nbformat.write(nb,'$TMPDIR/dev2_out.ipynb')
" 2>&1 | grep -v Kernel | tail -3; rm -f dev2.ipynb; cd $TMPDIR && python - <<'EOF'
import nbformat
nb=nbformat.read('dev2_out.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    out=''
    for o in c.outputs:
        if o.output_type=='stream' and o.name=='stdout': out+=o.text
        elif o.output_type=='error': out+='ERROR '+o.ename+': '+o.evalue+'\n'
    if any(x in str(tags) for x in ['fig4-entrained','kappa-increase','table-s3','strong-between']) or 'ERROR' in out:
        print('=====',tags); print(out[:1800])
EOF
```

```
137:print("tables:", sorted(k for k in t if k != "sessions_x"))
===== ['claim:fig4-entrained-fraction']
percent of units entrained (Rayleigh p < 0.001):
 period        baseline  drug  n units
band reading                         
a    i             0.0   5.9       17
     ii            0.0   0.0       17
     iii          11.8  11.8       17
b    i             0.0  25.0        4
     ii            0.0   0.0        4
     iii          25.0  25.0        4

clock check, spikes shifted by 0.5033 s:
 period        baseline  drug
band reading                
a    i             0.0   5.9
     ii            0.0   5.9
     iii           0.0  11.8
b    i             0.0  25.0
     ii            0.0  25.0
[... 101 more lines not kept]
```

**Agent**

Both notebooks work on subsets. Assembling the entry (entry.yaml, requirements, notebooks) and checking how `tools/entry.py` runs them.

**Agent calls Bash**

```bash
python3 tools/entry.py --help 2>&1 | head -30; grep -n "timeout\|def cmd_run\|def run\|nbclient\|nbconvert\|jupyter" tools/entry.py | head -30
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
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 633,700p tools/entry.py; grep -n "max-minutes" -A2 tools/entry.py | head
```

```
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
                ["uv", "pip", "install", "--quiet", "--python", str(python),
                 "-r", str(entry_dir / "requirements.lock.txt"), *HARNESS],
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def entry_hash" -A30 tools/entry.py
```

```
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
618-    try:
619-        stamp = json.loads((output_dir / STAMP).read_text())
620-        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/brys-2023 && cat > entry.yaml <<'EOF'
schema_version: 1
name: brys-2023
type: reproduction
title: Firing rates, high-frequency oscillations and their coupling under psychedelics in rats (Brys et al. 2023)
description: Tests the findings of Brys, Barrientos, Ward, Wallander, Petersson and Halje (2023) on EBRAINS
  dataset MV16-7TC, which holds the LFPs and spike times of 9 rats recorded before and after LSD, DOI,
  ketamine, PCP or amphetamine. It compares firing-rate modulation by drug class, the detection, frequency
  and prevalence of HFOs around 150 Hz, spike entrainment to HFOs, and the phase, amplitude and Granger
  coupling of HFOs between structures. The behaviour of Figure 1 is not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_brys_2023.ipynb
  title: Firing rates and HFO detection (Figures 2 and 3)
  runtime_minutes: 35
- path: reproduce_brys_2023_coupling.ipynb
  title: Spike entrainment and HFO coupling (Figures 4 and 5)
  runtime_minutes: 30
helpers:
- brys.py
related:
- id: ebrains:mv16-7tc/v1
  relation: uses_data
- id: doi:10.1038/s42003-023-05093-6
  relation: reproduces
EOF
printf "fsspec\naiohttp\nrequests\nnumpy\npandas\nscipy\nstatsmodels\n" > requirements.in
cd $TMPDIR && source dev/bin/activate && python py2nb.py nb1.py entries/brys-2023/reproduce_brys_2023.ipynb && python py2nb.py nb2.py entries/brys-2023/reproduce_brys_2023_coupling.ipynb && cd  && printf "# Brys et al. (2023) from EBRAINS MV16-7TC\n\nDraft.\n" > entries/brys-2023/README.md && python3 tools/entry.py lock entries/brys-2023 2>&1 | tail -5 && python3 tools/entry.py check entries/brys-2023 2>&1 | tail -20
```

```
Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
```

**Agent calls Bash**

```bash
ls pyproject.toml requirements*.txt tools/requirements* 2>/dev/null; head -20 tools/entry.py | grep -i "uv\|requires\|script" ; grep -rn "pip install\|uv run" README.md docs/protocol.md 2>/dev/null | head -5
```

```
README.md:58:  pip install "encore-science @ git+https://github.com/encorescience/encore-protocol@$(cat protocol.lock)"
README.md:137:pip install uv pyyaml jsonschema nbformat
```

**Agent calls Bash**

```bash
grep -rn "entry.py" .github/workflows/*.yml | head -5; grep -rn "pyyaml\|jsonschema" .github/workflows/*.yml | head -5
```

```
.github/workflows/check.yml:52:        run: python tools/entry.py check entries/*/
.github/workflows/check.yml:162:          echo "hash=$(python tools/entry.py hash "entries/${{ matrix.entry }}")" >> "$GITHUB_OUTPUT"
.github/workflows/check.yml:174:        run: python tools/entry.py run "entries/${{ matrix.entry }}" --max-minutes 120 --timeout 7200
.github/workflows/attempt-sequence.yml:54:          pip install -q pyyaml
.github/workflows/attempt-sequence.yml:107:          pip install --no-cache-dir pyyaml
.github/workflows/attempt-sequence.yml:142:          pip install --no-cache-dir pyyaml
.github/workflows/check.yml:45:        run: pip install --no-cache-dir uv pyyaml jsonschema nbformat pytest
.github/workflows/check.yml:100:        run: pip install --no-cache-dir uv pyyaml jsonschema nbformat
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q tv && uv pip install -q --python tv/bin/python pyyaml jsonschema nbformat 2>&1 | tail -1; cd  && $TMPDIR/tv/bin/python tools/entry.py lock entries/brys-2023 2>&1 | tail -5 && $TMPDIR/tv/bin/python tools/entry.py check entries/brys-2023 2>&1 | tail -20
```

```
wrote brys-2023/requirements.lock.txt (Python 3.13, with hashes)
error: entries/brys-2023/reproduce_brys_2023.ipynb: neither the notebook nor a helper names dataset mv16-7tc
error: entries/brys-2023/reproduce_brys_2023_coupling.ipynb: neither the notebook nor a helper names dataset mv16-7tc
2 error(s)
```

**Agent calls Bash**

```bash
grep -n "names dataset" -B15 tools/entry.py | grep -n "def \|lower\|in text\|ident\|version" | head -20
```

```
1:229-        for d, v in versions.items():
3:231-                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
8:236-        nb = nbformat.read(path, as_version=4)
```

**Agent calls Bash**

```bash
sed -n 236,262p tools/entry.py
```

```
nb = nbformat.read(path, as_version=4)
        if any(c.cell_type == "code" and (c.get("outputs") or c.get("execution_count")) for c in nb.cells):
            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
        code = code_of(path)
        for dandiset in dandisets:
            if dandiset not in code and dandiset not in helper_code:
                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
            version = versions[dandiset]
            if version and version not in code and version not in helper_code:
                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
                                         f"of dataset {dandiset}, which entry.yaml pins")
        _derivation_checks(report, rel / name, code)
    for name in helpers:
        if (entry_dir / name).is_file():
            _derivation_checks(report, rel / name, (entry_dir / name).read_text())

    # Claims and attempts that go with this entry.
    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's|^KG_ID = "84180d1d-b639-4074-9bd2-768b69550656"  # MV16-7TC v1, the only published version|DATASET = "ebrains:mv16-7tc"  # doi:10.25493/MV16-7TC\nVERSION = "v1"  # the only published version, and the one the paper cites\nKG_ID = "84180d1d-b639-4074-9bd2-768b69550656"  # Knowledge Graph id of version v1|' entries/brys-2023/brys.py && sed -n 22,26p entries/brys-2023/brys.py && $TMPDIR/tv/bin/python tools/entry.py check entries/brys-2023 2>&1 | tail -5; date -u
```

```
DATASET = "ebrains:mv16-7tc"  # doi:10.25493/MV16-7TC
VERSION = "v1"  # the only published version, and the one the paper cites
KG_ID = "84180d1d-b639-4074-9bd2-768b69550656"  # Knowledge Graph id of version v1
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/"
0 error(s)
Wed Dec 16 20:26:17 UTC 2026
```

**Agent**

Entry checks pass. Starting the first full run of both notebooks (~65 min).

**Agent calls Bash**

```bash
time $TMPDIR/tv/bin/python tools/entry.py run entries/brys-2023 2>&1 | tail -30; date -u
```

```
[32m    626[39m     [38;5;28;01melse[39;00m:
[32m    627[39m         [38;5;28;01myield[39;00m _result_or_cancel(fs.pop(), end_time - time.monotonic())

[36mFile [39m[32m/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py:318[39m, in [36m_result_or_cancel[39m[34m(***failed resolving arguments***)[39m
[32m    316[39m [38;5;28;01mtry[39;00m:
[32m    317[39m     [38;5;28;01mtry[39;00m:
[32m--> [39m[32m318[39m         [38;5;28;01mreturn[39;00m [30;43mfut[39;49m[30;43m.[39;49m[30;43mresult[39;49m[30;43m([39;49m[30;43mtimeout[39;49m[30;43m)[39;49m
[32m    319[39m     [38;5;28;01mfinally[39;00m:
[32m    320[39m         fut.cancel()

[36mFile [39m[32m/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py:453[39m, in [36mFuture.result[39m[34m(self, timeout)[39m
[32m    451[39m     [38;5;28;01mraise[39;00m CancelledError()
[32m    452[39m [38;5;28;01melif[39;00m [38;5;28mself[39m._state == FINISHED:
[32m--> [39m[32m453[39m     [38;5;28;01mreturn[39;00m [30;43mself[39;49m[30;43m.[39;49m[30;43m__get_result[39;49m[30;43m([39;49m[30;43m)[39;49m
[32m    455[39m [38;5;28mself[39m._condition.wait(timeout)
[32m    457[39m [38;5;28;01mif[39;00m [38;5;28mself[39m._state [38;5;129;01min[39;00m [CANCELLED, CANCELLED_AND_NOTIFIED]:

[36mFile [39m[32m/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py:402[39m, in [36mFuture.__get_result[39m[34m(self)[39m
[32m    400[39m [38;5;28;01mif[39;00m [38;5;28mself[39m._exception [38;5;129;01mis[39;00m [38;5;129;01mnot[39;00m [38;5;28;01mNone[39;00m:
[32m    401[39m     [38;5;28;01mtry[39;00m:
[... 15 more lines not kept]
```

**Agent**

Notebook 1 passed (30.5 min). Notebook 2 failed: `LFPs/lfp-02184.mat` was not found. Checking whether that file is missing from the dataset or the request failed transiently.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import json, pandas as pd
names={o['name'] for o in json.load(open('files.json'))}
l=pd.read_pickle('lfps.pkl')
want={f"LFPs/lfp-{i:05d}.mat" for i in l.lfp_id}
miss=sorted(want-names); extra=sorted(n for n in names if n.startswith('LFPs/') and n not in want)
print('listed LFP files',sum(n.startswith('LFPs/') for n in names),'table rows',len(l),'missing',len(miss),miss[:20],'extra',extra[:10])
tx={f"Timeaxes/taxis-{i:03d}.mat" for i in pd.read_pickle('taxis.pkl').taxis_id}; print('taxis missing',sorted(tx-names))
print(l[l.lfp_id==2184])
EOF
curl -sI -m 30 -o /dev/null -w "%{http_code}\n" "https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656/LFPs/lfp-02184.mat"; curl -s -m 60 -L -o /dev/null -w "%{http_code} %{size_download}\n" "https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656/LFPs/lfp-02184.mat"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
for i in 1 2 3; do curl -s -m 60 -L -o /dev/null -w "%{http_code} %{size_download}\n" "https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656/LFPs/lfp-02184.mat"; sleep 3; done; curl -s -m 60 "https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656/LFPs/lfp-02184.mat" | head -c 300; echo; curl -s -m 30 "https://data-proxy.ebrains.eu/api/v1/public/datasets/84180d1d-b639-4074-9bd2-768b69550656?prefix=LFPs/lfp-0218&limit=20" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/brys-2023 && python3 - <<'EOF'
p='brys.py'; s=open(p).read()
s=s.replace('''def read_bytes(path):
    with fsspec.open(BASE + path, "rb") as f:
        return f.read()''','''def read_bytes(path, attempts=5):
    """Read one file into memory. The data proxy sometimes answers a valid file with an
    error (HTTP 500 on LFPs/lfp-02184.mat once, served on the next request), so a failed
    read is retried up to `attempts` times, waiting 2, 4, 8 ... s; the last error is raised."""
    import time
    for k in range(attempts):
        try:
            with fsspec.open(BASE + path, "rb") as f:
                return f.read()
        except (FileNotFoundError, OSError) as e:
            if k == attempts - 1:
                raise
            time.sleep(2 ** (k + 1))''')
open(p,'w').write(s)
EOF
ls executed/brys-2023/; cd entries/brys-2023 && time ../../executed/brys-2023/.venv/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --ExecutePreprocessor.kernel_name=registry-brys-2023 --output-dir $TMPDIR --output nb2_full.ipynb reproduce_brys_2023_coupling.ipynb 2>&1 | tail -3; date -u
```

```
reproduce_brys_2023.ipynb
result.json

[31mIndexError[39m: single positional indexer is out-of-bounds


real	12m11.380s
user	35m42.212s
sys	3m26.177s
Wed Dec 16 21:14:12 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && ls nb2_full.ipynb 2>/dev/null; cd entries/brys-2023 && ../../executed/brys-2023/.venv/bin/python -m jupyter nbconvert --to notebook --execute --help >/dev/null 2>&1; echo; grep -n "iloc\[0\]" brys.py
```

```
466:        r = process_group(g, g["taxis_id"].iloc[0])
640:        tx, fs = read_taxis(int(g["taxis_id"].iloc[0]))
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > full_c.py <<'EOF'
import sys, os, time, pickle
sys.path.insert(0,'entries/brys-2023')
import brys
if __name__=='__main__':
    t=brys.tables(); sx=t['sessions_x']; L=brys.lfp_index(t); n=brys.load_neurons(t)
    PSY = sx[sx.in_paper & sx.drug_class.isin(["5-HT2A", "NMDA"])].session_id.tolist()
    t0=time.time(); R=brys.coupling_pass(L,n,PSY); print('time',(time.time()-t0)/60)
    pickle.dump(R,open(os.environ['TMPDIR']+'/R_full.pkl','wb'))
EOF
executed/brys-2023/.venv/bin/python full_c.py 2>&1 | tail -3; date -u
```

```
File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
IndexError: single positional indexer is out-of-bounds
Wed Dec 16 21:26:33 UTC 2026
Shell cwd was reset to
```

**Agent**

The error is inside the pass. Finding the session that triggers it from the metadata alone.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'entries/brys-2023'); import brys, pandas as pd
t=brys.tables(); sx=t['sessions_x']; L=brys.lfp_index(t); n=brys.load_neurons(t)
PSY = sx[sx.in_paper & sx.drug_class.isin(["5-HT2A", "NMDA"])].session_id.tolist()
for s in PSY:
    sel=brys.select_channels(L[L.session_id==s]); c=sel.period.value_counts().to_dict()
    tx=sel.groupby('period').taxis_id.nunique().to_dict()
    if len(c)<2 or min(c.values())==0 or max(tx.values())>1: print(s,c,tx)
print(L.ob.isna().sum(), L.struct.isna().sum(), L.hemisphere.isna().sum())
EOF
```

```
73 {} {}
86 {} {}
90 {} {}
100 {} {}
0 0 0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/    PSY = sx\[sx.in_paper & sx.drug_class.isin(\["5-HT2A", "NMDA"\])\].session_id.tolist()/    PSY = sx[sx.in_paper \& sx.drug_class.isin(["5-HT2A", "NMDA"]) \& sx.session_id.isin(L.session_id)].session_id.tolist(); print(len(PSY))/' full_c.py && grep -n "PSY =" full_c.py && executed/brys-2023/.venv/bin/python full_c.py 2>&1 | tail -3; date -u
```

```
6:    PSY = sx[sx.in_paper & sx.drug_class.isin(["5-HT2A", "NMDA"]) & sx.session_id.isin(L.session_id)].session_id.tolist(); print(len(PSY))
57
time 16.86555876334508
Wed Dec 16 21:44:05 UTC 2026
Shell cwd was reset to
```

**Agent**

Coupling pass done for 57 sessions (17 min). Running notebook 2's analysis cells against the saved results, and pulling notebook 1's outputs.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
p='nb2.py'; s=open(p).read()
s=s.replace('PSY = sx[sx.in_paper & sx.drug_class.isin(["5-HT2A", "NMDA"])].session_id.tolist()\nprint("sessions:", len(PSY))',
 'PSY = sx[sx.in_paper & sx.drug_class.isin(["5-HT2A", "NMDA"])].session_id.tolist()\nprint("5-HT2A and NMDA sessions of the paper:", len(PSY), "| without LFP files:", sorted(set(PSY) - set(L.session_id)))\nPSY = [s for s in PSY if s in set(L.session_id)]')
s=s.replace("# This notebook tests the claims of Figures 4 and 5 on the 61 sessions with a 5-HT2A agonist\n# or an NMDA antagonist that the paper lists (Table S5).","# This notebook tests the claims of Figures 4 and 5 on the sessions with a 5-HT2A agonist or an\n# NMDA antagonist that the paper lists (Table S5) and that have LFP files (57 of 61).")
open(p,'w').write(s)
EOF
grep -n "PSY" nb2.py | head; sed 's/^R = brys.coupling_pass(L, n, PSY)$/import pickle, os; R = pickle.load(open(os.environ["TMPDIR"] + "\/R_full.pkl", "rb"))/' nb2.py > nb2_ana.py && grep -n "R_full" nb2_ana.py && source dev/bin/activate && python py2nb.py nb2_ana.py entries/brys-2023/ana2.ipynb && cd entries/brys-2023 && ../../executed/brys-2023/.venv/bin/python -m jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=3600 --ExecutePreprocessor.kernel_name=registry-brys-2023 --output-dir $TMPDIR --output ana2_out.ipynb ana2.ipynb 2>&1 | tail -1; rm -f ana2.ipynb; cat > $TMPDIR/show.py <<'EOF'
import nbformat, sys
nb=nbformat.read(sys.argv[1],4)
for c in nb.cells:
    if c.cell_type!='code': continue
    out=''
    for o in c.outputs:
        if o.output_type=='stream' and o.name=='stdout': out+=o.text
        elif o.output_type=='error': out+='ERROR '+o.ename+': '+o.evalue+'\n'
        elif 'data' in o and 'text/plain' in o.data: out+=o.data['text/plain']+'\n'
    print('=====',c.metadata.get('tags',[]), c.source[:40].replace('\n',' '))
    print(out)
EOF
cd $TMPDIR && source dev/bin/activate && python show.py ana2_out.ipynb > ana2.txt; python show.py executed/brys-2023/reproduce_brys_2023.ipynb > nb1.txt; wc -l ana2.txt nb1.txt
```

```
58:PSY = sx[sx.in_paper & sx.drug_class.isin(["5-HT2A", "NMDA"])].session_id.tolist()
59:print("5-HT2A and NMDA sessions of the paper:", len(PSY), "| without LFP files:", sorted(set(PSY) - set(L.session_id)))
60:PSY = [s for s in PSY if s in set(L.session_id)]
61:R = brys.coupling_pass(L, n, PSY)
97:units_psy = n[n.session_id.isin(PSY)]
61:import pickle, os; R = pickle.load(open(os.environ["TMPDIR"] + "/R_full.pkl", "rb"))
[NbConvertApp] Writing 66392 bytes to /tmp/claude-1001/ana2_out.ipynb
  424 ana2.txt
  574 nb1.txt
  998 total
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb1.txt",
 "offset": 95
}
```

```
95	
96	===== ['claim:fig2-fraction-modulated-units'] def fractions(d, by):     g = d.groupby(
97	paper's sessions, by class:
98	                n  inhibited %  excited %
99	drug_class                              
100	5-HT2A       139         57.6        9.4
101	NMDA         152         22.4       50.0
102	amphetamine   42         19.0       61.9
103	
104	all dataset sessions, by class:
105	                n  inhibited %  excited %
106	drug_class                              
107	5-HT2A       139         57.6        9.4
108	NMDA         152         22.4       50.0
109	amphetamine   63         17.5       60.3
110	
111	per drug (Figure S3):
112	                n  inhibited %  excited %
113	treatment                               
114	DOI           22         45.5       22.7
[... 461 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ana2.txt"
}
```

```
1	===== [] import time  import numpy as np import p
2	5-HT2A and NMDA sessions of the paper: 61 | without LFP files: [73, 86, 90, 100]
3	coupling pass: 57 sessions in 0.2 min
4	
5	===== ['sanity'] S = pd.DataFrame([dict(session_id=r["ses
6	HFO frequency per session (Hz): {'count': 53.0, 'mean': 138.9, 'std': 16.0, 'min': 93.1, '25%': 126.8, '50%': 140.9, '75%': 149.2, 'max': 169.0}
7	sessions without an HFO detection in the drug period (no f0): [2, 5, 11, 35]
8	channels per session: drug {'min': 14.0, '50%': 20.0, 'max': 30.0} | baseline {'min': 14.0, '50%': 20.0, 'max': 30.0}
9	sessions by class: {'NMDA': 31, '5-HT2A': 26}
10	median HFO-band amplitude per channel, drug (uV): median 8.0, range 0.14 to 196.2
11	
12	===== [] U = [] for r in R:     for per in ["drug
13	units in these sessions: 285 | with another wire of their structure among the streamed wires: 283
14	
15	===== ['claim:fig4-entrained-fraction'] U0 = U[U["shift"] == 0] tab = U0.assign(
16	percent of units entrained (Rayleigh p < 0.001):
17	 period        baseline  drug  n units
18	band reading                         
19	a    i             1.8   6.4      283
20	     ii            2.5   6.7      283
[... 405 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'entries/brys-2023'); import brys
t=brys.tables(); sx=t['sessions_x']; L=brys.lfp_index(t); n=brys.load_neurons(t)
m=sx[~sx.session_id.isin(L.session_id)]
print(m[['session_id','name','day','treatment','system','in_paper']]); print(n[n.session_id.isin(m.session_id)].groupby('session_id').size())
EOF
```

```
Wed Dec 16 21:46:29 UTC 2026
    session_id name  day    treatment     system  in_paper
7           10   EA   34  amphetamine  Neuralynx     False
9           12   EA   35  amphetamine  Neuralynx     False
10          13   EA   36  amphetamine  Neuralynx     False
11          14   EA   37  amphetamine  Neuralynx     False
12          15   EA   38  amphetamine  Neuralynx     False
51          73   FA  143     ketamine  OpenEphys      True
62          86   FB   13     ketamine  OpenEphys      True
66          90   FA   74     ketamine  OpenEphys      True
74         100   FD   14          LSD  OpenEphys      True
session_id
10     5
12     4
13     6
14     2
15     4
100    6
dtype: int64
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > concl.py <<'PYEOF'
import re
R1 = [
"**Result: not reproduced.** In the paper's 71 sessions, 5-HT2A agonists inhibited 57.6% and excited 9.4% of 139 units, NMDA antagonists 22.4% and 50.0% of 152, and amphetamine 19.0% and 61.9% of 42. All six fractions are outside their tolerances, and the NMDA response is not balanced (27.6 points apart), so the ordering the criterion needs for a partial outcome fails. The 5-HT2A pattern (inhibition far above excitation) and the amphetamine pattern (excitation above inhibition) hold.",
"**Result: partially reproduced.** Under reading (a), 4 of the 7 structures have a negative mean standardized rate and more down- than up-modulated cells; SMC, iTh and vStr do not (iTh and vStr have more down- than up-modulated cells and negative medians, but positive means). Under reading (b), 11 of 16 cell-type populations show inhibition, more than half, which the criterion counts as partial.",
"**Result: reproduced, resting on an assumption.** With the dataset's cell-type labels, which the data descriptor says come from the authors' fuzzy k-means, INs of NMDA sessions have a positive mean standardized rate in 5 of 5 structures and PCs a negative one in 5 of 6. Re-clustering the waveforms gives the same with standardized features (IN 5 of 5 and PC 6 of 6 per group; IN 6 of 6 and PC 5 of 6 over all units) and not with raw features (PC negative in 3 of 6), under all five seeds. The opposite pattern of the Figure 2i legend is not seen (IN negative in 0 of 5 structures).",
"**Result: not reproduced.** In integrative thalamus the mean standardized rate is 0.311 in the psychedelic state (32 units; median -0.249) and 0.941 on amphetamine (3 units), against -0.3 and 1.6, and the difference is not significant (mixed model p = 0.638, rank sum p = 0.059); ventral striatum differs by rank sum (p = 0.0025). With the five amphetamine sessions the paper does not list, thalamus differs (p = 0.030 and 0.020), but mPFC and vStr also differ by rank sum.",
"**Result: not reproduced, resting on an assumption.** With the dataset's labels, amphetamine has both a PC and an IN mean in only 2 structures, so its distances cannot be computed; the 5-HT2A to NMDA distance is 2.136, against 6.6. With the re-clustered labels the 5-HT2A to NMDA distance is 1.644 to 2.397, and the paper's order holds only with raw features over all units (2.231, 0.705, 1.306). With all dataset sessions and the dataset's labels, the distances are 2.136, 1.237 and 2.523.",
"**Result: reproduced, resting on an assumption.** Per hemisphere, the detection rate rises from 0.058 to 0.189 with 5-HT2A agonists (p = 4.7e-17) and from 0.055 to 0.195 with NMDA antagonists (p = 2.8e-15); the amplitude a1 rises over detected windows (p = 3.9e-4 and 1.8e-5) and over all windows (p = 8.2e-6 and 0.014). Amphetamine's rate does not rise (0.048 to 0.027, p = 0.21). With hemispheres pooled the same holds except the 5-HT2A amplitude over detected windows (p = 0.057). Per drug, PCP's rate does not rise significantly (p = 0.11).",
"**Result: not reproduced.** The bootstrapped interval of the amphetamine spectrum lies above that of the baseline over none of 30 to 80 Hz under all five seeds (0 to 2% of the band against the amphetamine sessions' own baselines); the mean dB fractal over 30 to 80 Hz is 1.175 on amphetamine and 1.031 at baseline. Amphetamine does not raise the HFO detection rate (p = 0.21, above).",
"**Result: not reproduced.** By the paper's model with a Hemisphere factor, DOI's drug-window detection rate is higher than LSD's (0.247 against 0.160, p = 0.046); no other pair differs on drug-window rates. On percent change from baseline, LSD and PCP, DOI and PCP, and ketamine and PCP differ (p = 0.0006, 0.0058 and 0.035), with many groups left out for a zero baseline. With hemispheres pooled, no pair differs on drug-window rates (smallest p = 0.10).",
"**Result: partially reproduced, resting on an assumption.** Per hemisphere, the 5-HT2A and NMDA classes agree in 9 of 10 structures under both bounds (TAA is absent under 5-HT2A and occasional under NMDA), which the criterion counts as partial; amphetamine differs from baseline in 5 of 10 structures, more than the 2 the criterion allows. With hemispheres pooled, 5-HT2A and NMDA differ in 5 of 10 structures.",
"**Result: not reproduced.** Per hemisphere, only ventral striatum is prevalent under both classes; mPFC, OFC and OC are occasional, with median session detection rates of 0.033 to 0.327. None of the four is prevalent or persistent at baseline or on amphetamine. With hemispheres pooled, vStr is prevalent or persistent under both classes and OC and OFC only under NMDA; mPFC is occasional under both. dStr is occasional per hemisphere and prevalent under NMDA with hemispheres pooled.",
"**Result: reproduced.** Over detected windows, the HFO frequency is 130.0 +/- 14.4 Hz with 5-HT2A agonists, 146.7 +/- 9.2 Hz with NMDA antagonists and 143.2 +/- 16.2 Hz at baseline, all within tolerance; 5-HT2A is lower than NMDA (by 14.4 Hz, p = 2.2e-5) and lower than its own baseline (by 10.9 Hz, p printed as 0). Medians per session, structure and hemisphere give 131.4, 143.8 and 136.5 Hz, with p = 5.8e-5 and 5.4e-7.",
"**Result: reproduced.** Over 9019 pairs of simultaneous detections in two structures (51 sessions), the median absolute frequency difference is 0.89 Hz, against 14.75 to 15.49 Hz for the same structure pairs drawn from different sessions under the five seeds (ratio 0.060 under the claim's seed). The session median HFO frequencies have an SD of 14.7 Hz.",
]
R2 = [
"**Result: not reproduced.** At most 11.6% of units are entrained in the drug window and 7.1% at baseline (band a, all wire phases pooled), against 37% and 28%; the other readings give 3.4 to 6.7% and 0 to 4.1%. Shifting the spikes by 0.5033 s lowers the drug-window fraction from 6.7% to 0.7% (band a, reading ii), so the entrainment that is found depends on the alignment of spikes and LFPs, which is consistent with a shared clock.",
"**Result: not reproduced.** In no reading do all three classes, or two of them, have preferred phases that are concentrated (Rayleigh p < 0.05) with a circular mean 1.5 to 2.5 rad before the trough in the drug window; the circular means lie between -1.95 and 0.71 rad of the trough.",
"**Result: partially reproduced.** Mean kappa rises from baseline to the drug window in every reading, by 85.7% to 357.2%, all significant (mixed model p from 1.4e-9 to 0.024), far above the 17% reported.",
"**Result: reproduced.** In no reading does drug-window kappa differ between 5-HT2A and NMDA sessions (p from 0.0705 to 0.883); the difference (NMDA minus 5-HT2A) ranges from -0.049 to 0.155.",
"**Result: not reproduced.** Mean kappa of vStr PCs is 0.089 to 0.200 and of TAA PCs 0.120 to 0.175 across readings, against 0.27 +/- 0.06 and 0.24 +/- 0.04; vStr PCs are not the most entrained population in any reading (the highest are dStr X, mPFC PC or mPFC IN).",
"**Result: not reproduced.** The 219 channels with median HFO amplitude above 15 uV (42 sessions) have an amplitude autocorrelation FWHM of 72.3 +/- 17.4 ms (median 71.7 ms), above the 50 +/- 18 ms reported; 5-HT2A and NMDA channels give 73.0 and 71.8 ms.",
"**Result: not reproduced.** Amplitude co-modulation is stronger within structures than between them in every reading, but the medians do not match: with channels above 15 uV, 0.690 within and 0.617 between (p = 0.0067, 704 pairs); above 5 uV, 0.454 and 0.419 (p = 8.4e-8, 6532 pairs), against 0.82 and 0.40.",
"**Result: not reproduced.** With channels above 15 uV, only mPFC with vStr exceeds 0.7 (0.726) of the four named pairs; OC with vStr is 0.680, OC with OFC 0.616 and OFC with vStr 0.603. Combinations of SMC, dStr, TAA and aTh also exceed 0.7, several on few pairs. With channels above 5 uV no combination exceeds 0.7.",
"**Result: partially reproduced.** With both channels above 5 uV (6532 pairs), 86.6% of the pairs with kappa above 1 have an absolute phase difference below pi/4 and the median kappa rises by 45.0% from baseline (signed rank p printed as 0), both within tolerance; but only 53.8% of pairs have kappa above 1 in the drug window and 34.7% at baseline, against 86% and 71%. With the pair-mean reading: 41.2% and 25.1%, an increase of 56.9%, and 85.0% near zero phase.",
"**Result: not reproduced.** Inverted pairs are 1.17% of intrastructural pairs with both channels above 5 uV (1.12% with the pair-mean reading), below the tolerance of 1.5 to 2.5%, and 5.78% of all pairs with kappa above 1; intrastructural inversions occur in OC, vStr, TAA and iTh, two of the five named structures. Without the amplitude selection the intrastructural fraction is 1.83%.",
"**Result: reproduced, resting on an assumption.** Over all 260 pairs of a bulb wire with a wire in OC, OFC, dStr or vStr (5 sessions; no mPFC wire was streamed with a bulb wire), the median phase difference per structure is 0.131 to 0.474 rad, inside 0.0009 to 0.495 rad, and the delays are 0.14 to 0.63 ms. All four structures lead the bulb (Wilcoxon p 0.0002 or below). Keeping only pairs with r >= 0.5, OC (0.642) and vStr (0.558) fall outside the range, and the delays stay under 1 ms.",
"**Result: not reproduced.** Among pairs with a peak above 0.2, the highest Granger peak is in the gamma band for 44 pairs and in the HFO band for 5 at baseline, but in the drug window gamma still has more (30) than HFO (24). Without the threshold, the drug window has more HFO peaks (163) than gamma (121), and so does the baseline (120 against 107).",
"**Result: partially reproduced.** Over all directed pairs, mean HFO-band Granger causality rises by 77.5% (band average) or 86.3% (peak), p = 1.9e-4 and 1.7e-4, below the 87.3 to 106.7% tolerance, while the gamma band does not change significantly (-27.1%, p = 0.495). For pairs with a peak above 0.2 the rise is 163.3% and 176.6%, and gamma falls significantly (p = 3.5e-5).",
"**Result: partially reproduced.** In the drug window vStr to mPFC has the second highest median HFO-band Granger peak (0.0037 over 104 pairs), after OC to vStr (0.0052 over 33 pairs); mPFC to vStr is third (0.0031).",
]
def fill(path, results):
    s = open(path).read()
    parts = s.split("# **Result: ...**")
    assert len(parts) == len(results) + 1, (len(parts), len(results))
    out = parts[0]
    for r, p in zip(results, parts[1:]):
        out += "# " + r + p
    open(path, "w").write(out)
fill("nb1.py", R1); fill("nb2.py", R2)
PYEOF
python3 concl.py && grep -c "Result: ...\*\*" nb1.py nb2.py; grep -c "^# \*\*Result" nb1.py nb2.py
```

```
nb1.py:0
nb2.py:0
nb1.py:12
nb2.py:14
Shell cwd was reset to
```

**Agent**

Adding the finding cell for sessions without LFPs and the two summaries.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'PYEOF'
s=open('nb1.py').read()
s=s.replace('''# %% tags=finding-dose''','''# %% tags=finding-sessions-without-lfp
no_lfp = sx[~sx.session_id.isin(L.session_id)]
print("sessions with no LFP file:")
print(no_lfp[["session_id", "name", "day", "treatment", "system", "in_paper"]].to_string(index=False))
print("of them in the paper's Table S5:", int(no_lfp.in_paper.sum()), "| units in them:",
      n[n.session_id.isin(no_lfp.session_id)].groupby("session_id").size().to_dict())

# %% tags=finding-dose''')
s=s.replace('''# %% md
# ## Summary
#
# Filled in after the run.''','''# %% md
# ## Summary
#
# | Claim | Outcome |
# |---|---|
# | fig1c-nmda-hyperlocomotion-ataxia | blocked, data_missing |
# | fig1c-5ht2a-head-twitch | blocked, data_missing |
# | fig1c-amphetamine-hyperlocomotion-stereotypy | blocked, data_missing |
# | fig1-no-shared-psychedelic-behavior | blocked, data_missing |
# | fig2-fraction-modulated-units | not reproduced |
# | fig2g-5ht2a-inhibition-each-structure | partially reproduced |
# | fig2g-nmda-in-excited-pc-inhibited | reproduced (assumption: the dataset's cell-type labels) |
# | fig2-thalamus-psychedelic-vs-amphetamine | not reproduced |
# | fig2i-bhattacharyya-distances | not reproduced (assumption: the dataset's cell-type labels) |
# | fig3-hfo-increase-psychedelics-not-amphetamine | reproduced (assumption: each hemisphere apart) |
# | fig3-amphetamine-gamma | not reproduced |
# | figs8-no-difference-between-psychedelics | not reproduced |
# | fig3g-identical-prevalence-pattern | partially reproduced (assumption: each hemisphere apart) |
# | intro-hfo-structures | not reproduced |
# | hfo-frequency-5ht2a-lower | reproduced |
# | fig5d-frequency-comodulation | reproduced |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# How the analysis differs from the paper's:
#
# - The paper's code is not public. The HFO detector follows the Methods, with the parts the
#   flattened text drops (the dB fractal measure, the background terms a4 and a5, the IRASA
#   settings, the fit range) taken from the claims file's readings.
# - Up to four wires per structure and hemisphere (6 bipolar pairs) in place of all wires; IRASA
#   with 9 resampling factors (1.1 to 1.9 in steps of 0.1) and 5 sub-windows per 8-s window in
#   place of 17 factors and 10 sub-windows; one 8-s window every 24 s in place of 50% overlap;
#   OpenEphys LFPs decimated to 1000 Hz. These keep the HFO pass near 30 minutes.
# - The nested ANOVA is read as a linear mixed model with random intercepts for animal and
#   session; per-unit standardized rates are averaged over the drug window before testing.
# - The main readings use the paper's 71 sessions; the five amphetamine sessions the paper does
#   not list are a variant.
#
# What was found about the dataset (cells tagged `finding-...`): no behaviour data; 9 sessions
# without LFP files, 4 of them in the paper; 5 amphetamine sessions the paper does not list; 354
# units where the paper reports 365; no dose column; waveform time axes in microseconds or
# seconds by system, undocumented.''')
open('nb1.py','w').write(s)
s=open('nb2.py').read()
s=s.replace('''# %% md
# ## Summary
#
# Filled in after the run.''','''# %% md
# ## Summary
#
# | Claim | Outcome |
# |---|---|
# | fig4-entrained-fraction | not reproduced |
# | fig4g-preferred-phase | not reproduced |
# | fig4g-kappa-increase | partially reproduced |
# | fig4g-kappa-no-class-difference | reproduced |
# | table-s3-vstr-taa-pc-kappa | not reproduced |
# | fig5b-spindle-length | not reproduced |
# | fig5c-amplitude-correlation-within-between | not reproduced |
# | fig5c-strong-between-structure-pairs | not reproduced |
# | fig5f-near-zero-phase | partially reproduced |
# | fig5f-phase-inversion | not reproduced |
# | fig5g-ob-phase-lags-small | reproduced (assumption: all pairs, as Figure 5g plots) |
# | fig5i-granger-peak-shift | not reproduced |
# | fig5-granger-hfo-increase | partially reproduced |
# | fig5k-vstr-to-mpfc-strongest | partially reproduced |
# | summary-hfo-network | not reproduced (from the claims it depends on) |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# How the analysis differs from the paper's:
#
# - 57 of the 61 sessions: four have no LFP files in the dataset.
# - Up to four wires per structure and hemisphere, so fewer channel pairs than the paper's (for
#   example 6532 pairs above 5 uV against 6237 in the paper, from a different selection).
# - The session's HFO frequency is the median a2 over the prevalent HFO structures only.
# - Granger causality by a least-squares bivariate AR(5) model over 500-ms trials and Geweke's
#   spectral measure, in place of BSMART one_bi_ga (Morf's method); only between bipolar series
#   of OC, OFC, mPFC, vStr and dStr; OpenEphys LFPs decimated to 1000 Hz.
# - Amplitude cross-correlation peaks are taken within +/- 50 ms on amplitudes decimated to
#   100 Hz.
#
# The spikes and LFPs share a clock as far as the shifted-spike control can show. Dataset
# findings are in the first notebook.''')
open('nb2.py','w').write(s)
PYEOF
source dev/bin/activate && python py2nb.py nb1.py entries/brys-2023/reproduce_brys_2023.ipynb && python py2nb.py nb2.py entries/brys-2023/reproduce_brys_2023_coupling.ipynb && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent**

Writing the README (it is part of the run hash, so it must be final before the last run).

**Agent calls Bash**

```bash
cd entries/brys-2023 && sed -i 's/  runtime_minutes: 35/  runtime_minutes: 31/; s/  runtime_minutes: 30/  runtime_minutes: 18/' entry.yaml && cat > README.md <<'EOF'
# Brys et al. (2023) from EBRAINS MV16-7TC

Tests the findings of [Brys et al. (2023)](https://doi.org/10.1038/s42003-023-05093-6) on
[EBRAINS MV16-7TC](https://doi.org/10.25493/MV16-7TC), version v1, which holds the LFPs and spike
times of 9 rats recorded 35 to 5 min before and 30 to 60 min after LSD, DOI, ketamine, PCP or
amphetamine. The files are streamed from the EBRAINS data proxy.

| Claim | Outcome |
|---|---|
| Behaviour (Figure 1, four claims) | Blocked: data missing |
| Fractions of inhibited and excited units per drug class | Not reproduced |
| 5-HT2A agonists inhibit units in each structure | Partially reproduced |
| NMDA antagonists excite INs and inhibit PCs in most structures | Reproduced (assumption) |
| Only integrative thalamus differs between psychedelics and amphetamine | Not reproduced |
| Bhattacharyya distances between drug classes | Not reproduced (assumption) |
| 5-HT2A and NMDA drugs increase HFOs, amphetamine does not | Reproduced (assumption) |
| Amphetamine increases gamma | Not reproduced |
| No difference in HFO detection between the four psychedelics | Not reproduced |
| Identical HFO prevalence pattern for 5-HT2A and NMDA | Partially reproduced (assumption) |
| HFOs in vStr, mPFC, OFC and OC | Not reproduced |
| HFO frequency lower with 5-HT2A agonists (127 against 143 Hz) | Reproduced |
| HFO frequency similar across structures at the same time | Reproduced |
| 37% of units entrained to HFOs | Not reproduced |
| Preferred phase about 2 rad before the trough | Not reproduced |
| Entrainment strength rises 17% | Partially reproduced |
| Entrainment strength similar for 5-HT2A and NMDA | Reproduced |
| vStr and TAA principal cells most entrained | Not reproduced |
| HFO spindles of about 50 ms | Not reproduced |
| Amplitude correlation within against between structures | Not reproduced |
| Strong amplitude correlation among OC, vStr, OFC and mPFC | Not reproduced |
| Near-zero phase lag between electrodes | Partially reproduced |
| About 2% of intrastructural pairs phase-inverted | Not reproduced |
| Small phase lags relative to the olfactory bulb | Reproduced (assumption) |
| Granger peak moves from gamma to the HFO band | Not reproduced |
| HFO-band Granger causality rises 97% | Partially reproduced |
| Granger causality strongest from vStr to mPFC | Partially reproduced |
| HFO network of OB, OC, vStr, OFC and mPFC | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's analysis code is not public, and the text available to the attempt lacks the
equations of the HFO detector, so the detector follows the claims file's readings. To keep the run
time near 30 minutes per notebook, the LFP analyses use up to four wires per structure and
hemisphere and a reduced IRASA. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/brys-2023-01.yaml`](../../attempts/brys-2023-01.yaml).

Checks made on the data: counts of animals, sessions, units and LFP files against the paper and
the data descriptor; treatments against the paper's Table S5; the time axes, sampling rates and
lengths of the LFP files; the ranges of spike times; duplicate spike trains (none); and the clock
shared by spikes and LFPs, by spike entrainment with shifted spikes. The dataset holds no behaviour
data, has no LFP files for 9 sessions (4 of them in the paper), holds 5 amphetamine sessions the
paper does not list, and 354 units where the paper reports 365.

- `reproduce_brys_2023.ipynb`: data checks, firing rates (Figure 2) and HFO detection (Figure 3,
  Figure 5d). About 31 minutes, most of it the HFO pass over about 4,900 LFP files.
- `reproduce_brys_2023_coupling.ipynb`: spike entrainment and HFO phase, amplitude and Granger
  coupling (Figures 4 and 5). About 18 minutes.
- `brys.py`: loading, firing-rate measures, the HFO detector and the coupling measures. Other
  notebooks on this dataset can import it.
EOF
cd ../.. && $TMPDIR/tv/bin/python tools/entry.py check entries/brys-2023 2>&1 | tail -3; date -u
```

```
0 error(s)
Wed Dec 16 21:48:11 UTC 2026
```

**Agent**

Checks pass. Starting the final `all` run (check, then both notebooks from a clean environment, ~50 min). I'll write the attempt record after it.

**Agent calls Bash**

```bash
time $TMPDIR/tv/bin/python tools/entry.py all entries/brys-2023 2>&1 | tail -8; date -u
```

```
Installed kernelspec registry-brys-2023 in executed/brys-2023/.venv/share/jupyter/kernels/registry-brys-2023
0 error(s)
pass  reproduce_brys_2023.ipynb  (1823 s)
pass  reproduce_brys_2023_coupling.ipynb  (1035 s)

real	47m51.628s
user	160m45.804s
sys	8m44.772s
Wed Dec 16 22:36:10 UTC 2026
```

**Agent**

Both notebooks pass (30.4 and 17.3 min). Confirming the executed numbers match the conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python show.py executed/brys-2023/reproduce_brys_2023.ipynb > nb1_final.txt; python show.py executed/brys-2023/reproduce_brys_2023_coupling.ipynb > nb2_final.txt; diff <(grep -v "run time\|min$\|in [0-9.]* min\|loaded tables" nb1.txt) <(grep -v "run time\|min$\|in [0-9.]* min\|loaded tables" nb1_final.txt) | head -40; echo ====; diff <(grep -v "run time\|coupling pass" ana2.txt) <(grep -v "run time\|coupling pass" nb2_final.txt) | head -20; grep -n "ERROR" nb1_final.txt nb2_final.txt | head
```

```
78a79,92
> ===== ['finding-sessions-without-lfp'] no_lfp = sx[~sx.session_id.isin(L.sessio
> sessions with no LFP file:
>  session_id name  day   treatment    system  in_paper
>          10   EA   34 amphetamine Neuralynx     False
>          12   EA   35 amphetamine Neuralynx     False
>          13   EA   36 amphetamine Neuralynx     False
>          14   EA   37 amphetamine Neuralynx     False
>          15   EA   38 amphetamine Neuralynx     False
>          73   FA  143    ketamine OpenEphys      True
>          86   FB   13    ketamine OpenEphys      True
>          90   FA   74    ketamine OpenEphys      True
>         100   FD   14         LSD OpenEphys      True
> of them in the paper's Table S5: 4 | units in them: {10: 5, 12: 4, 13: 6, 14: 2, 15: 4, 100: 6}
> 
====
Shell cwd was reset to
```

**Agent**

Final outputs are identical to those the conclusions were written from. Now the attempt record; checking the schema first.

**Agent calls Bash**

```bash
ls schemas; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
print(json.dumps(s,indent=0)[:200] if s else 'no')
"; sed -n 150,330p attempts/fouke-2025-01.yaml | grep -n "^[a-z_]*:\|^- \|^  [a-z_]*:" | head -60
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
{
"$schema": "https://json-schema.org/draft/2020-12/schema",
"title": "One attempt at reproducing the claims of a target",
"description": "Draft. To be revised after the pilot. An attempt is recorded 
1:  outcome: not_reproduced
2:  notebook: reproduce_fouke_2025.ipynb
3:  output: claim:fig1h-zf-higher-angular-acceleration
4:  notes: With angular acceleration as the Methods define it, DC are higher than ZF for all nine
20:  deviations:
25:- claim: figs1e-dc-respond-less-monocular
26:  outcome: reproduced
27:  notebook: reproduce_fouke_2025.ipynb
28:  output: claim:figs1e-dc-respond-less-monocular
29:  notes: Species effect F = 23.3, p = 2.5e-06. DC turn less toward the stimulus than ZF for
36:  deviations:
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(s.get('required'))
p=s['properties']
for k in p: print(k, json.dumps(p[k])[:300])
d=s.get('$defs',{})
for k in ['finding','outcome','provenance','dataset']:
    if k in d: print('DEF',k,json.dumps(d[k])[:1500])
EOF
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
schema_version {"const": 3}
id {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}
datasets {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "a
missing_datasets {"description": "Datasets the paper's claims rest on that this attempt could not use; claims that need one are blocked with dataset_missing.", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["why"], "properties": {"archive": {"type": "string"}, "id": {"type":
paper {"type": "string", "pattern": "^doi:10\\.[0-9]{4,9}/.+$"}
date {"type": "string", "format": "date"}
entry {"description": "The entry this attempt produced (its name), if any.", "type": "string"}
deprecated {"description": "Set when the attempt no longer stands, for example because its claims were written without the paper's full text. The record is kept as it was; its outcomes are shown but not counted.", "type": "object", "additionalProperties": false, "required": ["date", "reason"], "properties": {"
provenance {"type": "object", "additionalProperties": false, "required": ["kind", "accountable"], "properties": {"kind": {"enum": ["agent", "person"]}, "accountable": {"description": "The person or organisation responsible for this attempt.", "type": "object", "additionalProperties": false, "required": ["name"
outcomes {"description": "One per claim attempted.", "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": false, "required": ["claim", "outcome"], "properties": {"claim": {"description": "Claim id from the target's claims file.", "type": "string"}, "outcome": {"enum": ["reprodu
verifications {"type": "array", "items": {"type": "object", "additio
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
p=s['properties']
print(json.dumps(p['outcomes']['items']['properties'])[:2500]); print()
print(json.dumps(p['findings']['items'])[:2500]); print()
print(json.dumps(p['provenance'])[:1500]); print(json.dumps(p['datasets']['items'])[:800])
EOF
```

```
{"claim": {"description": "Claim id from the target's claims file.", "type": "string"}, "outcome": {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"], "description": "Describes the result, not the method: whether the effect the claim states was found. Differences in method from the paper go in `deviations`."}, "blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}, "notes": {"description": "What differs, or what was missing, stated factually.", "type": "string"}, "notebook": {"description": "Path of the notebook within the entry.", "type": "string"}, "output": {"description": "Which output shows the result, e.g. a cell tag.", "type": "string"}, "measured": {"description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.", "oneOf": [{"type": "number"}, {"type": "array", "minItems": 1, "items": {"type": "number"}}]}, "deviations": {"description": "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.", "type": "array", "items": {"type": "string", "minLength": 1}}, "assumed": {"description": "True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).", "type": "boolean"}, "seed_sensitive": {"type": "boolean", "description": "True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Author, step 3)."}, "proposed": {"description": "A change of outcome found after the last verification round, held until a further round agrees with it.", "type": "object", "additionalProperties": false, "required": ["outcome", "reason"], "properties": {"outcome": {"enum": ["reproduced", "partially_r
[... 5 more lines not kept]
```

**Agent**

Writing the attempt record (as a Python dict dumped to YAML, so colons in text are quoted safely).

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'PYEOF'
import yaml
NB1 = "reproduce_brys_2023.ipynb"; NB2 = "reproduce_brys_2023_coupling.ipynb"
HFO_DEV = ("HFO detection by the claims file's readings of the dropped equations (open details 3 to 5): "
           "dB fractal as 10 log10(S/S_fractal), the Gaussian peak of the Figure S7 legend plus a linear background, "
           "the Methods' detection limits, fit range 60 to 250 Hz.")
RUN_DEV = ("For run time, up to four wires per structure and hemisphere (the lowest wire ids, 6 bipolar pairs) in place of all wires; "
           "IRASA with 9 resampling factors (1.1 to 1.9 in steps of 0.1) and 5 sub-windows per 8-s window in place of 17 factors "
           "and 10 sub-windows; one 8-s window every 24 s in place of 50% overlap; OpenEphys LFPs decimated from 2000 to 1000 Hz.")
IRASA_ASSUME = ("Assumption: within each 8-s window, power is averaged over sub-windows of 2^floor(log2(0.9 n)) samples, as the original "
                "IRASA code does (FieldTrip ft_specest_irasa.m, commit ca6a597, says so); a single 8-s periodogram was too noisy to "
                "reach the paper's R2 > 0.2 even on clear HFOs. The paper's '0.12 Hz resolution' fits a full 8-s window, so the "
                "paper may have done otherwise.")
MIXED = ("The nested ANOVA (Matlab anovan) is read as a linear mixed model with random intercepts for animal and for session "
         "within animal (claims file, open detail 2).")
SESS = "The paper's 71 sessions (Table S5); the 5 amphetamine sessions it does not list are a variant."
SPK = ("Per-unit standardized rates are averaged over the drug window before the mixed model, so the Time factor of the Methods' "
       "model is not used.")
COUP = ("57 of the 61 5-HT2A and NMDA sessions, as 4 have no LFP files; up to four wires per structure, hemisphere and bulb flag; "
        "the session HFO frequency is the median a2 of detected drug-window windows over OC, OFC, mPFC, vStr and dStr only, and is "
        "used for both periods.")
CLS = ("Cell classes are the dataset's labels, which the data descriptor says come from the authors' fuzzy k-means; re-clustering "
       "the waveforms is shown as a variant (see fig2g-nmda-in-excited-pc-inhibited).")

o = []
for c, why in [("fig1c-nmda-hyperlocomotion-ataxia", "The dataset holds no video, tracking or behaviour scores (cell finding-no-behaviour); the files are LFPs, spike times and tables only."),
               ("fig1c-5ht2a-head-twitch", "The dataset holds no accelerometer signals, video or head-twitch counts (cell finding-no-behaviour)."),
               ("fig1c-amphetamine-hyperlocomotion-stereotypy", "The dataset holds no video, tracking or behaviour scores (cell finding-no-behaviour)."),
               ("fig1-no-shared-psychedelic-behavior", "The dataset holds no behaviour data (cell finding-no-behaviour); the claim also depends on two blocked claims.")]:
    o.append(dict(claim=c, outcome="blocked", blocked_by="data_missing", notes=why + " The paper names no other public archive for them."))

o.append(dict(claim="fig2-fraction-modulated-units", outcome="not_reproduced", notebook=NB1, output="claim:fig2-fraction-modulated-units",
    measured=[57.6, 9.4, 22.4, 50.0, 19.0, 61.9],
    notes=("5-HT2A inhibited 57.6% and excited 9.4% of 139 units, NMDA 22.4% and 50.0% of 152, amphetamine 19.0% and 61.9% of 42. "
           "All six are outside tolerance and the NMDA response is not balanced (27.6 points apart), so the partial condition fails; "
           "the 5-HT2A and amphetamine orderings hold. At alpha 0.001 or 0.05 the NMDA fractions stay unbalanced (23.7 and 44.7; 32.9 and 47.4). "
           "With the 5 extra amphetamine sessions, amphetamine gives 17.5% and 60.3% of 63. Per drug, DOI inhibits 45.5% and excites 22.7%."),
    deviations=[SESS, "354 units in the dataset (333 in the paper's sessions) against 365 in the paper.",
                "A unit whose drug and baseline medians are equal but whose rank sum is significant is classed by its mean (a standard choice)."]))
o.append(dict(claim="fig2g-5ht2a-inhibition-each-structure", outcome="partially_reproduced", notebook=NB1, output="claim:fig2g-5ht2a-inhibition-each-structure",
    notes=("Reading (a), structures pooled over cells: 4 of 7 have a negative mean standardized rate and more down- than up-modulated cells; "
           "SMC (mean 0.048, 2 down and 1 up), iTh (mean 0.583, median -0.227, 4 down and 2 up) and vStr (mean 0.124, median -0.371, 22 down and 2 up) do not, "
           "iTh and vStr through a few strongly excited units. Reading (b), cell-type populations: 11 of 16 show inhibition, more than half, the criterion's partial outcome. "
           "Binomial tests find more down-modulated cells than chance in every structure (p <= 0.0002); mixed-model p for the mean rate is 0.007 in OC and OFC and 0.08 to 0.92 elsewhere."),
    deviations=[SESS, SPK, MIXED, "Populations of every size are counted under reading (b), including single cells; the criterion gives no minimum.",
                "Binomial chance level 0.005 per direction (half the 0.01 alpha), a choice; the paper gives none."]))
o.append(dict(claim="fig2g-nmda-in-excited-pc-inhibited", outcome="reproduced", assumed=True, notebook=NB1, output="claim:fig2g-nmda-in-excited-pc-inhibited",
    notes=("Dataset labels: IN mean standardized rate positive in 5 of 5 structures with INs, PC mean negative in 5 of 6. Re-clustered waveforms: standardized "
           "features per group give 5 of 5 and 6 of 6, over all units 6 of 6 and 5 of 6 (criterion met); raw features give PC negative in 3 of 6 in both groupings "
           "(not met). The fuzzy k-means outcome is the same under all five seeds of each reading, and the re-clustered labels agree with the dataset's for 59 to 66% of units. "
           "The Figure 2i legend's opposite pattern (IN inhibited, PC excited) is not seen: IN negative in 0 of 5. Question for the authors (finding): were the waveform features "
           "standardized, and were units clustered per region group (Figure S4)?"),
    deviations=[SESS, "Assumption: the dataset's cell-type labels are used as the classes, since the data descriptor says they are the authors' fuzzy k-means output; the criterion's "
                "four re-clustering readings are run as variants and split two against two, so the outcome rests on this choice.",
                "Waveform half widths are measured from zero; Neuralynx waveforms are 32 samples (1 ms), so some peaks are cut at the end of the window. Nine units without measurable features are left out of the re-clustering.",
                "Fuzzy k-means with fuzzifier 2 (a standard choice), seeded from the claim."]))
o.append(dict(claim="fig2-thalamus-psychedelic-vs-amphetamine", outcome="not_reproduced", notebook=NB1, output="claim:fig2-thalamus-psychedelic-vs-amphetamine",
    measured=[0.311, 0.941],
    notes=("Integrative thalamus: mean standardized rate 0.311 in the psychedelic state (32 units, median -0.249) and 0.941 on amphetamine (3 units, median 0.914). "
           "Mixed model p = 0.638, rank sum p = 0.059; vStr differs by rank sum (p = 0.0025, means 0.691 and 1.406). With all dataset sessions (6 amphetamine thalamus units), "
           "thalamus differs (p = 0.030 and 0.020, amphetamine mean 23.2 from one strongly excited unit) but mPFC and vStr also differ by rank sum (p = 0.029 and 0.0001)."),
    deviations=[SESS, SPK, MIXED, "Only 3 amphetamine units in integrative thalamus in the paper's sessions, all from animal EA."]))
o.append(dict(claim="fig2i-bhattacharyya-distances", outcome="not_reproduced", assumed=True, notebook=NB1, output="claim:fig2i-bhattacharyya-distances",
    notes=("With the dataset's labels, 5-HT2A and NMDA each have 5 structures with both a PC and an IN mean, amphetamine 2 (mPFC, vStr), so the distances with "
           "amphetamine cannot be computed; 5-HT2A to NMDA is 2.136 against 6.6. With re-clustered labels, 5-HT2A to NMDA is 1.644 to 2.397, NMDA to amphetamine "
           "0.705 to 1.394, 5-HT2A to amphetamine 1.161 to 1.306; the paper's order holds only with raw features over all units (2.231, 0.705, 1.306). "
           "With all dataset sessions and the dataset's labels: 2.136, 1.237, 2.523. No reading puts any value within tolerance."),
    deviations=[SESS, CLS, "Assumption: the class labels of fig2g-nmda-in-excited-pc-inhibited (the dataset's). A structure enters a class's cluster only when it has at least one PC and one IN in that class's sessions."]))

o.append(dict(claim="fig3-hfo-increase-psychedelics-not-amphetamine", outcome="reproduced", assumed=True, notebook=NB1, output="claim:fig3-hfo-increase-psychedelics-not-amphetamine",
    notes=("Per hemisphere: detection rate 0.058 to 0.189 with 5-HT2A (p = 4.7e-17), 0.055 to 0.195 with NMDA (p = 2.8e-15); amplitude over detected windows "
           "p = 3.9e-4 and 1.8e-5, over all windows p = 8.2e-6 and 0.014; amphetamine rate 0.048 to 0.027 (p = 0.21). Hemispheres pooled: the same except 5-HT2A amplitude "
           "over detected windows (6.44 to 6.96 dB, p = 0.057). Per drug, PCP's rate does not rise (0.076 to 0.132, p = 0.11). Question for the authors (finding): was a structure taken per hemisphere?"),
    deviations=[SESS, HFO_DEV, RUN_DEV, IRASA_ASSUME, MIXED,
                "Assumption: each hemisphere is taken apart (reading a), as the Methods' model has a Hemisphere factor; with hemispheres pooled one of the four amplitude and rate tests is not significant.",
                "Hemispheres are pooled by averaging the two hemispheres' pair-averaged spectra (within-hemisphere pairs only)."]))
o.append(dict(claim="fig3-amphetamine-gamma", outcome="not_reproduced", notebook=NB1, output="claim:fig3-amphetamine-gamma",
    notes=("The amphetamine spectrum's bootstrapped 95% interval lies above the baseline's over 0% of 30 to 80 Hz under all five seeds (claim seed and +1000 to +4000), "
           "and over 0 to 2% against the amphetamine sessions' own baselines; mean dB fractal over 30 to 80 Hz 1.175 on amphetamine (10 sessions) and 1.031 at baseline (67 sessions). "
           "Amphetamine's HFO detection rate does not rise (p = 0.21). The bands of 40 to 50 and 70 to 80 Hz are 0.35 and 0.18 dB higher on amphetamine."),
    deviations=[SESS, HFO_DEV, RUN_DEV, IRASA_ASSUME, "Spectra are averaged over a session's structures (hemispheres pooled), then the sessions are resampled; baseline is all sessions' baselines, the amphetamine sessions' baselines a variant."]))
o.append(dict(claim="figs8-no-difference-between-psychedelics", outcome="not_reproduced", notebook=NB1, output="claim:figs8-no-difference-between-psychedelics",
    notes=("Paper's model with Hemisphere and Structure: drug-window detection rate is higher with DOI than LSD (0.247 against 0.160, p = 0.046); the other five pairs do not differ "
           "(p 0.13 to 0.59). Percent change from baseline: LSD-PCP, DOI-PCP and ketamine-PCP differ (p = 0.0006, 0.0058, 0.035), with 80 to 256 groups per pair left out for a zero baseline. "
           "With hemispheres pooled, no pair differs on drug-window rates (smallest p = 0.10); on percent change DOI-ketamine and DOI-PCP do (p = 0.030 and 0.036)."),
    deviations=[SESS, HFO_DEV, RUN_DEV, IRASA_ASSUME, MIXED, "Percent change is undefined where the baseline rate is 0; those groups are left out."]))
o.append(dict(claim="fig3g-identical-prevalence-pattern", outcome="partially_reproduced", assumed=True, notebook=NB1, output="claim:fig3g-identical-prevalence-pattern",
    notes=("Per hemisphere (session rate the mean of its hemispheres): 5-HT2A and NMDA classes agree in 9 of 10 structures under both bounds (TAA absent under 5-HT2A, occasional under NMDA), "
           "the criterion's partial outcome; amphetamine differs from baseline in 5 of 10 (baseline occasional where amphetamine is absent in OFC, SMC, aTh, dStr and mPFC). "
           "vStr is prevalent under both classes and occasional at baseline and on amphetamine; every other structure is occasional or absent. Hemispheres pooled: 5-HT2A and NMDA differ in 5 of 10, "
           "with NMDA prevalent or persistent in OC, OFC, SMC, dStr and vStr."),
    deviations=[SESS, HFO_DEV, RUN_DEV, IRASA_ASSUME, "Assumption: each hemisphere apart, as for fig3-hfo-increase-psychedelics-not-amphetamine; the pooled reading gives not reproduced.",
                "Baseline condition is the baseline of all the paper's sessions."]))
o.append(dict(claim="intro-hfo-structures", outcome="not_reproduced", notebook=NB1, output="claim:intro-hfo-structures",
    notes=("Per hemisphere, only vStr is prevalent under both classes; mPFC, OFC and OC are occasional (median session detection rates 0.247, 0.173, 0.327 under 5-HT2A and 0.107, 0.107, 0.033 under NMDA for OC, OFC, mPFC). "
           "None of the four is prevalent or persistent at baseline or on amphetamine. Pooled hemispheres: vStr prevalent or persistent under both, OC and OFC only under NMDA, mPFC occasional. "
           "dStr is occasional per hemisphere and prevalent under NMDA pooled."),
    deviations=[SESS, HFO_DEV, RUN_DEV, IRASA_ASSUME]))
o.append(dict(claim="hfo-frequency-5ht2a-lower", outcome="reproduced", notebook=NB1, output="claim:hfo-frequency-5ht2a-lower",
    measured=[130.0, 146.7, 143.2],
    notes=("Reading (a), detected windows: 5-HT2A 130.0 +/- 14.4 Hz (n = 3520), NMDA 146.7 +/- 9.2 (4388), baseline 143.2 +/- 16.2 (2707); 5-HT2A lower than NMDA by 14.4 Hz (p = 2.2e-5) "
           "and than its own baseline by 10.9 Hz (p printed as 0). Reading (b), group medians: 131.4, 143.8, 136.5 Hz, p = 5.8e-5 and 5.4e-7. Both readings reproduce. "
           "Per drug: LSD 127.3, DOI 137.1, ketamine 141.6, PCP 152.5 Hz."),
    deviations=[SESS, HFO_DEV, RUN_DEV, IRASA_ASSUME, MIXED, "Baseline is all the paper's sessions' baseline windows; the test against baseline uses the 5-HT2A sessions' own baselines (145.0 Hz in reading a)."]))
o.append(dict(claim="fig5d-frequency-comodulation", outcome="reproduced", notebook=NB1, output="claim:fig5d-frequency-comodulation",
    notes=("9019 pairs of simultaneous detections in two structures (42 structure pairs, 51 sessions): median absolute frequency difference 0.89 Hz, against 14.96 Hz for the same structure "
           "pairs drawn from different sessions under the claim's seed (ratio 0.060) and 14.75 to 15.49 Hz under the five seeds; the outcome is the same under all five. "
           "Session median frequencies have an SD of 14.7 Hz."),
    deviations=[SESS, HFO_DEV, RUN_DEV, IRASA_ASSUME, "Detections per structure and hemisphere; pairs within one structure (across hemispheres) are left out."]))

o.append(dict(claim="fig4-entrained-fraction", outcome="not_reproduced", notebook=NB2, output="claim:fig4-entrained-fraction",
    measured=[6.4, 1.8],
    notes=("Of 283 units with another streamed wire in their structure, entrained (Rayleigh p < 0.001) in the drug window and at baseline: band 110-190 Hz, readings (i) 6.4 and 1.8%, "
           "(ii) 6.7 and 2.5%, (iii) 11.6 and 7.1%; band f0 +/- 5 Hz (248 units), 3.9 and 0.0%, 3.4 and 1.2%, 9.1 and 4.1%; against 37 and 28%. Spikes shifted by 0.5033 s give 0.7% "
           "(band a, reading ii) in the drug window, so the coupling found depends on alignment. At alpha 0.05, 16.9 and 12.1%. Measured gives reading (a)(i), the first listed."),
    deviations=[COUP, "The other wires of the unit's structure in either hemisphere, among the streamed wires (at most four per structure and hemisphere)."]))
o.append(dict(claim="fig4g-preferred-phase", outcome="not_reproduced", notebook=NB2, output="claim:fig4g-preferred-phase",
    notes=("In no reading (two bands, three phase readings, kappa above 0.1 with or without entrainment) do two or three of PC, IN and X have a Rayleigh p below 0.05 and a circular "
           "mean 1.5 to 2.5 rad before the trough in the drug window. With kappa above 0.1, band a, reading ii: PC n = 41, mean -0.17 rad from the trough, p = 0.012; IN n = 6, -0.66, p = 0.14; "
           "X n = 31, -0.50, p = 0.048. Means over all drug-window rows lie between -1.95 and 0.71 rad. At baseline one class meets the criterion in four readings."),
    deviations=[COUP, "Zero at the trough is taken as the Hilbert phase pi (phase 0 at the peak); 'before the trough' is a negative phase relative to it."]))
o.append(dict(claim="fig4g-kappa-increase", outcome="partially_reproduced", notebook=NB2, output="claim:fig4g-kappa-increase",
    measured=89.8,
    notes=("Mean kappa rises in every reading: band a, reading i, all 265 units 0.0571 to 0.1083 (89.8%, mixed p = 5.2e-9); over all readings and neuron sets 85.7 to 357.2%, "
           "mixed p 1.4e-9 to 0.024. The rise is significant and far above 17%. Measured gives the first listed reading."),
    deviations=[COUP, MIXED + " Neuron is a further random intercept; samples are one kappa per unit and period.",
                "Sets (b) and (c) take units with kappa above 0.1, or entrained, in either period."]))
o.append(dict(claim="fig4g-kappa-no-class-difference", outcome="reproduced", notebook=NB2, output="claim:fig4g-kappa-no-class-difference",
    notes=("No reading finds a difference in drug-window kappa between 5-HT2A and NMDA sessions (p 0.0705 to 0.883; NMDA minus 5-HT2A -0.049 to 0.155). With the first listed "
           "reading (band a, reading i, all units): 0.0913 and 0.1231, p = 0.22."),
    deviations=[COUP, MIXED]))
o.append(dict(claim="table-s3-vstr-taa-pc-kappa", outcome="not_reproduced", notebook=NB2, output="claim:table-s3-vstr-taa-pc-kappa",
    measured=[0.181, 0.147],
    notes=("Band a, reading i: vStr PC 0.181 (21 units), TAA PC 0.147 (22); across readings vStr PC 0.089 to 0.200 and TAA PC 0.120 to 0.175, against 0.27 +/- 0.06 and 0.24 +/- 0.04. "
           "The highest population is dStr X (4 units), mPFC PC or mPFC IN depending on the reading, never vStr PC."),
    deviations=[COUP, CLS]))
o.append(dict(claim="fig5b-spindle-length", outcome="not_reproduced", notebook=NB2, output="claim:fig5b-spindle-length",
    measured=72.3,
    notes=("219 channels with median amplitude above 15 uV in 42 sessions: FWHM 72.3 +/- 17.4 ms (median 71.7, range 29 to 124), above 50 +/- 18 ms; 5-HT2A 73.0 and NMDA 71.8 ms; "
           "per animal 57.4 to 82.3 ms. Channels above 5 uV: 66.6 +/- 25.7 ms."),
    deviations=[COUP, "Autocorrelation as the correlation coefficient with the mean removed (claims file), in non-overlapping 60-s windows, averaged; FWHM by linear interpolation of the half-height crossing."]))
o.append(dict(claim="fig5c-amplitude-correlation-within-between", outcome="not_reproduced", notebook=NB2, output="claim:fig5c-amplitude-correlation-within-between",
    measured=[0.690, 0.617],
    notes=("Channels above 15 uV, pairs: within 0.690, between 0.617 (704 pairs, rank sum p = 0.0067); structure combinations: 0.668 and 0.551 (p = 0.040). Channels above 5 uV, pairs: "
           "0.454 and 0.419 (6532 pairs, p = 8.4e-8); combinations 0.484 and 0.425 (p = 0.064). Within is above between in every reading, but no reading puts both medians in tolerance."),
    deviations=[COUP, "Amplitudes decimated to 100 Hz and the cross-correlogram peak taken within +/- 50 ms (standard choices; the paper gives no lag range).",
                "Pairs of channels in the same session only, both above the amplitude threshold."]))
o.append(dict(claim="fig5c-strong-between-structure-pairs", outcome="not_reproduced", notebook=NB2, output="claim:fig5c-strong-between-structure-pairs",
    notes=("Channels above 15 uV: mPFC-vStr 0.726 (41 pairs) is the only named pair above 0.7; OC-vStr 0.680, OC-OFC 0.616, OFC-vStr 0.603. Also above 0.7: SMC-TAA (1 pair), TAA-dStr (2), "
           "SMC-dStr (16), dStr-mPFC (21), SMC-mPFC (24), aTh-dStr (5). Channels above 5 uV: no combination above 0.7 (named pairs 0.425 to 0.492)."),
    deviations=[COUP, "As fig5c-amplitude-correlation-within-between."]))
o.append(dict(claim="fig5f-near-zero-phase", outcome="partially_reproduced", notebook=NB2, output="claim:fig5f-near-zero-phase",
    measured=[53.8, 34.7, 45.0, 86.6],
    notes=("Reading (a), both channels above 5 uV, 6532 pairs: kappa above 1 in 53.8% (drug) and 34.7% (baseline), median kappa 0.747 to 1.083 (+45.0%, signed rank p printed as 0), "
           "86.6% of kappa > 1 pairs within pi/4. The last two are within tolerance, the first two are not, so the effect holds in part; the criterion names no partial outcome, and "
           "partially reproduced is used as the protocol defines it. Reading (b): 41.2%, 25.1%, +56.9%, 85.0%. Per animal, kappa > 1 in 12.4 to 88.9% of pairs."),
    deviations=[COUP, "Phase differences over every second sample of the analytic signals (standard); kappa from the resultant length by circ_kappa without small-sample correction."]))
o.append(dict(claim="fig5f-phase-inversion", outcome="not_reproduced", notebook=NB2, output="claim:fig5f-phase-inversion",
    measured=1.17,
    notes=("Reading (a): 1.17% of 855 intrastructural pairs with both channels above 5 uV are inverted (1.12% of 1156 with the pair-mean selection); reading (b): 5.78% of 3513 pairs with kappa above 1. "
           "Intrastructural inversions are in OC, vStr, TAA and iTh, two of the five named structures (no bulb pair inverted). Without the amplitude selection, 1.83% of intrastructural pairs, "
           "and 2.10% of intrastructural pairs with kappa above 1."),
    deviations=[COUP]))
o.append(dict(claim="fig5g-ob-phase-lags-small", outcome="reproduced", assumed=True, notebook=NB2, output="claim:fig5g-ob-phase-lags-small",
    measured=[0.131, 0.474],
    notes=("260 pairs of a bulb wire with a wire in OC (80), OFC (80), dStr (40) or vStr (60), from 5 sessions; no mPFC wire was streamed in a session with bulb wires. Medians 0.474, 0.131, 0.301, "
           "0.467 rad, all positive (the structure leads), delays 0.14 to 0.63 ms, Wilcoxon p 0.0002 or below. Only pairs with r >= 0.5: OC 0.642 and vStr 0.558 fall outside 0.0009 to 0.495, "
           "delays under 1 ms (partial). Measured gives the smallest and largest medians of all pairs."),
    deviations=[COUP, "Assumption: all pairs, as Figure 5g plots (n = 1686); the Methods' exclusion of pairs with r < 0.5 from averages gives a partial outcome.",
                "Bulb wires are those labelled EPl, Gl, GrO or Mi; at most four per hemisphere were streamed, so fewer bulb pairs than the paper's 1686."]))
o.append(dict(claim="fig5i-granger-peak-shift", outcome="not_reproduced", notebook=NB2, output="claim:fig5i-granger-peak-shift",
    notes=("Pairs with a peak above 0.2: baseline 44 gamma, 5 HFO, 7 other; drug 30 gamma, 24 HFO, 14 other, so gamma still leads in the psychedelic state. Above 0.05: baseline 56 and 20, "
           "drug 55 and 43. Without a threshold: baseline 107 gamma and 120 HFO, drug 121 and 163. The shift toward the HFO band is present, short of the criterion."),
    deviations=[COUP, "Granger causality by a bivariate AR(5) fitted by least squares over non-overlapping, demeaned 500-ms trials and Geweke's spectral measure, in place of BSMART one_bi_ga, which fits "
                "Morf's lattice (armorf); one_bi_ga itself could not be found, so its windowing is assumed as in the claims file.",
                "One bipolar series per structure and hemisphere (its first two wires), in OC, OFC, mPFC, vStr and dStr only.",
                "Spectra at 1-Hz steps up to the Nyquist frequency; Neuralynx LFPs are hardware filtered above 300 Hz, and many highest peaks lie above 300 Hz."]))
o.append(dict(claim="fig5-granger-hfo-increase", outcome="partially_reproduced", notebook=NB2, output="claim:fig5-granger-hfo-increase",
    measured=77.5,
    notes=("Reading (i) all pairs: HFO-band mean +77.5% (band average, p = 1.9e-4) and +86.3% (peak, p = 1.7e-4), 1002 directed pairs per period, gamma -27.1% (p = 0.495, not significant). "
           "Reading (ii) peak above 0.2: +163.3% and +176.6% (p = 1.2e-4 and 2.3e-5), gamma -48.3% (p = 3.5e-5). The HFO rise is significant and out of tolerance with gamma unchanged under reading (i). "
           "Measured gives reading (a)(i)."),
    deviations=[COUP, "Granger method as fig5i-granger-peak-shift."]))
o.append(dict(claim="fig5k-vstr-to-mpfc-strongest", outcome="partially_reproduced", notebook=NB2, output="claim:fig5k-vstr-to-mpfc-strongest",
    notes=("Drug window, median HFO-band Granger peak per directed structure pair: OC to vStr 0.0052 (33 pairs), vStr to mPFC 0.0037 (104), mPFC to vStr 0.0031 (104). vStr to mPFC is second of 20."),
    deviations=[COUP, "Granger method as fig5i-granger-peak-shift."]))
o.append(dict(claim="summary-hfo-network", outcome="not_reproduced", notebook=NB2, output="claim:fig5f-near-zero-phase",
    notes=("Decided by the criterion from the claims it depends on: fig5f-near-zero-phase is partially reproduced, fig5g-ob-phase-lags-small reproduced, fig5-granger-hfo-increase and "
           "fig5k-vstr-to-mpfc-strongest partially reproduced. The partial outcome needs fig5f-near-zero-phase reproduced, so the outcome is not reproduced. Phase locking, small lags to the bulb and "
           "a significant HFO-band Granger rise are each found.")))

F = [
 dict(kind="data_missing", about="data", severity="major", notebook=NB1, output="finding-no-behaviour",
      statement="The dataset holds no behaviour data: no video, tracking, behaviour scores or head accelerometer signals, which the paper's Figure 1 and Figure S2 rest on. Its files are LFPs, time axes, spike times with waveforms, and seven tables."),
 dict(kind="data_missing", about="data", severity="major", notebook=NB1, output="finding-sessions-without-lfp",
      statement="Nine sessions in sessions.csv have no LFP file: sessions 73, 86 and 90 (ketamine) and 100 (LSD), which the paper lists in Table S5, and the five amphetamine sessions of animal EA that the paper does not list. Six of them have units. The data descriptor does not say that LFPs are missing."),
 dict(kind="metadata_error", about="data", severity="minor", notebook=NB1, output="finding-extra-sessions",
      statement="The dataset holds 15 amphetamine sessions where the paper and the data descriptor's summary report 10; the five extra are sessions 10, 12, 13, 14 and 15 of animal EA (days 34 to 38), which Table S5 does not list and which carry 21 units. The descriptor's Methods say 15, its summary 10, and nothing marks which sessions the paper used."),
 dict(kind="data_missing", about="data", severity="minor", notebook=NB1, output="finding-unit-count",
      statement="The dataset holds 354 units on 167 wires, 333 of them in the paper's 71 sessions, where the paper reports 365 units from 169 recording sites."),
 dict(kind="metadata_insufficient", about="data", severity="minor", notebook=NB1, output="finding-dose",
      statement="sessions.csv has no dose; ketamine was given at 25 or 50 mg/kg (Table S5 of the paper), which only the paper records."),
 dict(kind="metadata_insufficient", about="data", severity="minor", notebook=NB1, output="finding-waveform-units",
      statement="In neurons.mat the waveform time axes are in microseconds for Neuralynx units and in seconds for OpenEphys units, and the waveform amplitudes are on different scales (peak to peak 1734 to 50592 against 39 to 464); the data descriptor gives neither unit."),
 dict(kind="methods_unavailable",
      statement=("Question for the authors: how were HFOs detected exactly? The text available drops the equations of the dB fractal measure and of the peak model; the background terms a4 and a5, "
                 "the IRASA settings (resampling factors, sub-windows, the 0.12 Hz resolution), the frequency range of the fit, and whether a structure's spectra were averaged per hemisphere are not stated, "
                 "and the code is not public. This attempt used 10 log10(S/S_fractal), a linear background, sub-windows as in the original IRASA code, 60 to 250 Hz, and each hemisphere apart; "
                 "with hemispheres pooled the prevalence classes of 5-HT2A and NMDA differ in 5 of 10 structures in place of 1.")),
 dict(kind="methods_unavailable",
      statement=("Question for the authors: were the waveform features standardized before the fuzzy k-means, and were units clustered per region group (Figure S4)? Re-clustering the dataset's waveforms "
                 "with standardized features reproduces the NMDA pattern of Figure 2g, with raw features it does not; this attempt used the dataset's labels.")),
 dict(kind="methods_unavailable",
      statement=("Question for the authors: how was one spike phase obtained from several electrodes of a structure, in which band, and over which state were preferred phases and Table S3 computed? "
                 "Under every reading tried, 3 to 12% of units are entrained in the drug window, against 37%, and kappa rises by 86 to 357%, against 17%.")),
 dict(kind="methods_unavailable",
      statement=("Question for the authors: how was one_bi_ga applied to the 30-min recordings (500-ms windows as trials or sliding windows, which bipolar pairs, which frequencies)? This attempt "
                 "treated non-overlapping 500-ms segments as trials of one AR(5) model; the HFO-band rise is 78 to 86% over all pairs, against 97%.")),
 dict(kind="paper_inconsistency",
      statement=("The Figure 2i legend says NMDA antagonists and amphetamine cause IN inhibition and PC excitation; the Results say three times that INs were excited and PCs inhibited. "
                 "The dataset shows the Results' pattern for NMDA (IN mean rate positive in 5 of 5 structures, PC negative in 5 of 6).")),
]

rec = dict(schema_version=3, id="brys-2023-01",
    datasets=[dict(archive="ebrains", id="mv16-7tc", version="v1", doi="10.25493/MV16-7TC", relation="primary")],
    paper="doi:10.1038/s42003-023-05093-6", date="2026-12-16", entry="brys-2023",
    provenance=dict(kind="agent", accountable=dict(name="CatalystNeuro"),
                    agent=dict(harness="Claude Code", model="claude-opus-5-5", protocol="pilot-20"),
                    runner=dict(platform="GitHub Actions", url="https://github.com/encorescience/encore-registry/actions/runs/49884081536")),
    inputs=[dict(what="The comment of FieldTrip's IRASA function on the sub-windows of the original IRASA implementation, read for that method detail only; no data.",
                 source="https://github.com/fieldtrip/fieldtrip at commit ca6a597b6c6039c3032ac7ed72e754727d73ce35 (specest/ft_specest_irasa.m)")],
    outcomes=o, findings=F)
class D(yaml.SafeDumper): pass
D.add_representer(str, lambda d, s: d.represent_scalar("tag:yaml.org,2002:str", s))
open("attempts/brys-2023-01.yaml", "w").write(
    yaml.dump(rec, Dumper=D, sort_keys=False, width=100, allow_unicode=False))
print(len(o), "outcomes")
PYEOF
$TMPDIR/tv/bin/python $TMPDIR/rec.py && python3 -c "
import yaml;d=yaml.safe_load(open('attempts/brys-2023-01.yaml'));c=yaml.safe_load(open('claims/brys-2023.yaml'))
ids=[x['id'] for x in c['claims']];oi=[x['claim'] for x in d['outcomes']];print(set(ids)^set(oi), len(ids), len(oi))
" && $TMPDIR/tv/bin/python tools/entry.py check entries/brys-2023 2>&1 | tail -5; date -u
```

```
31 outcomes
set() 31 31
0 error(s)
Wed Dec 16 22:38:51 UTC 2026
```

**Agent**

Record written and the entry check passes. Running the handover (step 6).

**Agent calls Bash**

```bash
$TMPDIR/tv/bin/python tools/entry.py handover entries/brys-2023 2>&1 | tail -5; ls executed/brys-2023/handover/; $TMPDIR/tv/bin/python tools/entry.py run entries/brys-2023 2>&1 | tail -3; git status --short | head -20
```

```
wrote executed/brys-2023/handover
brys-2023.yaml
brys.py
reproduce_brys_2023.ipynb
reproduce_brys_2023_coupling.ipynb
pass  reproduce_brys_2023.ipynb  (1823 s, reused)
pass  reproduce_brys_2023_coupling.ipynb  (1035 s, reused)
reused the executed copies of 2026-12-16 22:36 UTC: nothing the run reads has changed since (hash a8625f639fda). Nothing was executed and no environment was built; --fresh runs it again.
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
?? attempts/brys-2023-01.yaml
?? entries/brys-2023/
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/brys-2023/; ls scripts | head; git check-ignore -v entries/brys-2023/__pycache__ 2>/dev/null; date -u
```

```
total 280
drwxr-xr-x   4 runner runner   4096 Dec 16 21:48 .
drwxr-xr-x 465 runner runner  20480 Dec 16 19:41 ..
drwxr-xr-x   3 runner runner   4096 Dec 16 19:42 .claude
-rw-r--r--   1 runner runner   4032 Dec 16 21:48 README.md
drwxr-xr-x   2 runner runner   4096 Dec 16 21:02 __pycache__
-rw-r--r--   1 runner runner  33344 Dec 16 21:02 brys.py
-rw-r--r--   1 runner runner   1100 Dec 16 21:48 entry.yaml
-rw-r--r--   1 runner runner  49822 Dec 16 21:47 reproduce_brys_2023.ipynb
-rw-r--r--   1 runner runner  36361 Dec 16 21:47 reproduce_brys_2023_coupling.ipynb
-rw-r--r--   1 runner runner     55 Dec 16 20:25 requirements.in
-rw-r--r--   1 runner runner 108870 Dec 16 20:25 requirements.lock.txt
scripts
.gitignore:1:__pycache__/	entries/brys-2023/__pycache__
Wed Dec 16 22:39:28 UTC 2026
```

**Agent calls Bash**

```bash
find entries/brys-2023/.claude scripts -type f | head; git check-ignore -v entries/brys-2023/.claude/x scripts/x 2>/dev/null
```

```
Exit code 1
```

**Agent**

I've completed steps 1 to 6 for brys-2023 and nothing is committed. The final `all` run passed: notebook 1 took 30.4 min, notebook 2 took 17.3 min. The handover package was built in `executed/brys-2023/handover/`. Of the 31 claims, 6 reproduced, 6 partially reproduced, 15 did not reproduce and 4 were blocked.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1c-nmda-hyperlocomotion-ataxia | blocked, data_missing |
| fig1c-5ht2a-head-twitch | blocked, data_missing |
| fig1c-amphetamine-hyperlocomotion-stereotypy | blocked, data_missing |
| fig1-no-shared-psychedelic-behavior | blocked, data_missing |
| fig2-fraction-modulated-units | not reproduced (57.6/9.4, 22.4/50.0, 19.0/61.9%) |
| fig2g-5ht2a-inhibition-each-structure | partially reproduced |
| fig2g-nmda-in-excited-pc-inhibited | reproduced (assumed) |
| fig2-thalamus-psychedelic-vs-amphetamine | not reproduced |
| fig2i-bhattacharyya-distances | not reproduced (assumed) |
| fig3-hfo-increase-psychedelics-not-amphetamine | reproduced (assumed) |
| fig3-amphetamine-gamma | not reproduced |
| figs8-no-difference-between-psychedelics | not reproduced (DOI vs LSD, p = 0.046) |
| fig3g-identical-prevalence-pattern | partially reproduced (assumed) |
| intro-hfo-structures | not reproduced |
| hfo-frequency-5ht2a-lower | reproduced (130.0 / 146.7 / 143.2 Hz) |
| fig5d-frequency-comodulation | reproduced |
| fig4-entrained-fraction | not reproduced (at most 11.6% vs 37%) |
| fig4g-preferred-phase | not reproduced |
| fig4g-kappa-increase | partially reproduced (86 to 357% vs 17%) |
| fig4g-kappa-no-class-difference | reproduced |
| table-s3-vstr-taa-pc-kappa | not reproduced |
| fig5b-spindle-length | not reproduced (72.3 ms vs 50 ± 18) |
| fig5c-amplitude-correlation-within-between | not reproduced |
| fig5c-strong-between-structure-pairs | not reproduced |
| fig5f-near-zero-phase | partially reproduced |
| fig5f-phase-inversion | not reproduced |
| fig5g-ob-phase-lags-small | reproduced (assumed) |
| fig5i-granger-peak-shift | not reproduced |
| fig5-granger-hfo-increase | partially reproduced (+77.5%, gamma unchanged) |
| fig5k-vstr-to-mpfc-strongest | partially reproduced (ranked 2nd) |
| summary-hfo-network | not reproduced (decided from the claims it depends on) |

### 2. Dataset, assumptions, questions
**Version:** v1, the only published version and the one the paper cites.

**Data findings:**
- **No behaviour data (major):** no video, tracking, behaviour scores or accelerometer signals.
- **9 sessions without LFP files (major):** 4 of them are in the paper (73, 86, 90 ketamine; 100 LSD).
- **5 extra amphetamine sessions (minor):** animal EA has sessions the paper does not list. The data descriptor's summary says 10 amphetamine sessions; its Methods say 15.
- **Unit count (minor):** 354 units where the paper reports 365.
- **No dose column (minor):** ketamine was given at 25 or 50 mg/kg, which only the paper records.
- **Waveform units undocumented (minor):** waveform time axes are in µs for Neuralynx units and in seconds for OpenEphys units, and amplitudes are on different scales.
- **Clock check passed:** spike entrainment drops when spikes are shifted by 0.5033 s, consistent with spikes and LFPs sharing a clock.

**Assumptions:**
- **HFO detector:** each hemisphere is taken apart, and IRASA averages sub-windows within each 8-s window as the original code does. I read that from a comment in FieldTrip's `ft_specest_irasa.m`, commit ca6a597.
- **Cell classes:** I used the dataset's labels, which the data descriptor says are the authors' fuzzy k-means output. Re-clustering the waveforms gives a split: it supports the claim with standardized features and not with raw ones.
- **fig5g:** all bulb pairs are used, as Figure 5g plots them.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- The HFO detector: the missing equations, IRASA settings, fit range and whether structures are taken per hemisphere.
- Whether waveform features were standardized before clustering.
- How one spike phase was taken from several electrodes, and in which band.
- How `one_bi_ga` was windowed over the 30-min recordings.

**Paper inconsistency:** the Figure 2i legend says NMDA causes IN inhibition and PC excitation; the Results say the opposite three times. The data show the Results' pattern.

**Questions to a reader:** none.

### 3. Where the protocol was unclear, wrong or missing something
1. **Two full runs needed.** The run stamp hashes every file in the entry, README included. Conclusions can only be written from a full run, so any edit forces a second one. I wrote the conclusions from a first full run, ran notebook 2's pass separately in the entry's environment, then did one final `all`.
2. **Scale against time limits.** The LFP is 116 GB, beyond "aim for 10 minutes". The protocol does not say whether to test on a subset of channels or block as `too_large`. I tested on up to 4 wires per structure and hemisphere with a reduced IRASA, and recorded these as deviations.
3. **Criterion with no partial outcome.** fig5f-near-zero-phase matches 2 of its 4 values but its criterion only defines "reproduced". I recorded it as partially reproduced, as the protocol defines that term.
4. **Absence claim whose criterion lists readings.** The protocol says absence is judged on the paper's test alone, but the figs8 criterion names two readings. I judged on the paper's model (with its Hemisphere factor) and reported every reading.
5. **EBRAINS listing is undocumented beyond 500 files.** `docs/archives/ebrains.md` shows `limit=500`, but the proxy returns at most 1000 per page and needs `marker` pagination for 10,331 files.
6. **Transient server errors.** The proxy returned HTTP 500 once for a valid file, which a retry served. The docs say nothing about retries. I added bounded retries in the helper; a read that still fails raises an error.
7. **Labels already in the dataset.** The protocol does not say whether derived labels shipped with a dataset count as the paper's method output. I treated them as an assumption and ran re-clustering as variants.
8. **Clock-check shift.** A 0.5 s shift is a whole number of 50 Hz mains cycles, so it cannot rule out mains-locked artefacts. I used 0.5033 s; the protocol could warn about this.
9. **Claims decided from other claims.** summary-hfo-network has no notebook cell of its own; its `output` points to a cell of a claim it depends on. The protocol does not say what to give here.
10. **Tool dependencies.** `tools/entry.py` needs pyyaml, which the system Python here lacks; I used a separate environment.

### 4. Runtime and failures
- **Final run:** 47.9 min (30.4 + 17.3).
- **Failures, both fixed:** the first full run of notebook 2 failed on the transient HTTP 500. A dev run then failed on the 4 sessions without LFPs, which notebook 1's HFO pass had skipped silently.
- **Losses:** about 30 min of reruns.
- **Not part of this work:** untracked dotfiles in the repo root (`.bashrc`, `.idea`, `scripts/` and others) were already there; I left them alone.

## End of run

99 turns, 189 minutes, $10.39 at API prices, result: success.
