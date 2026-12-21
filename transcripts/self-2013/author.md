# self-2013 · author · run 50694787779

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls paper claims entries attempts
```

```
<persisted-output>
Output too large (74.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fec9b835-5e4b-4854-97e6-50b55a36f0a8/tool-results/b30oyl2pu.txt

Preview (first 2KB):
Sun Dec 20 23:33:21 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fec9b835-5e4b-4854-97e6-50b55a36f0a8/tool-results/b30oyl2pu.txt"
}
```

```
1	Sun Dec 20 23:33:21 UTC 2026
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
[... 1044 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; cat claims/self-2013.yaml; cat docs/archives/ebrains.md; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls papers/datasets | grep self; cat papers/datasets/self-2013.yaml; ls questions | head -3
```

```
<persisted-output>
Output too large (44.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fec9b835-5e4b-4854-97e6-50b55a36f0a8/tool-results/bb5vfd5fm.txt

Preview (first 2KB):
10.1016-j.cub.2013.09.013.pdf
10.1016-j.cub.2013.09.013.supp.pdf
10.1016-j.cub.2013.09.013.txt
# Claims for Self, van Kerkoerle, Super & Roelfsema (2013), Current Biology 23, 2121-2129, tested
# on EBRAINS 6C7V-HKW ("Laminar recordings from V1 of monkeys performing a figure-ground
# segregation task").
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-20,
# protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record (PDF supplied by a person, extracted to
# paper/10.1016-j.cub.2013.09.013.txt), with its Experimental Procedures and its supplement
# (Figures S1 to S5, Supplemental Data on orientation tuning and eye position, Supplemental
# Experimental Procedures). The paper links no analysis code, so every method below comes from
# the Experimental Procedures, the figure legends and the Supplemental Experimental Procedures.
# The PDF could not be rendered in this run; the CSD formula is garbled in the extracted text
# (read below as CSD(x) = -sigma (phi(x-h) - 2 phi(x) + phi(x+h)) / h^2, h = 200 um,
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fec9b835-5e4b-4854-97e6-50b55a36f0a8/tool-results/bb5vfd5fm.txt"
}
```

```
1	10.1016-j.cub.2013.09.013.pdf
2	10.1016-j.cub.2013.09.013.supp.pdf
3	10.1016-j.cub.2013.09.013.txt
4	# Claims for Self, van Kerkoerle, Super & Roelfsema (2013), Current Biology 23, 2121-2129, tested
5	# on EBRAINS 6C7V-HKW ("Laminar recordings from V1 of monkeys performing a figure-ground
6	# segregation task").
7	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-20,
8	# protocol pilot-20 as stated in docs/protocol.md.
9	#
10	# Text read: the version of record (PDF supplied by a person, extracted to
11	# paper/10.1016-j.cub.2013.09.013.txt), with its Experimental Procedures and its supplement
12	# (Figures S1 to S5, Supplemental Data on orientation tuning and eye position, Supplemental
13	# Experimental Procedures). The paper links no analysis code, so every method below comes from
14	# the Experimental Procedures, the figure legends and the Supplemental Experimental Procedures.
15	# The PDF could not be rendered in this run; the CSD formula is garbled in the extracted text
16	# (read below as CSD(x) = -sigma (phi(x-h) - 2 phi(x) + phi(x+h)) / h^2, h = 200 um,
17	# sigma = 0.4 S/m).
18	#
19	# Data the paper used. Two adult macaque monkeys (S and E), laminar recordings in V1 with a
20	# 24-contact U probe (100 um spacing). MUA (500 Hz to 5 kHz band, rectified, low-pass 200 Hz)
[... 725 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;t=json.load(open('targets/ebrains.json'))
L=t if isinstance(t,list) else t.get('targets',t)
for x in (L if isinstance(L,list) else L.values()):
  if '6c7v' in json.dumps(x).lower(): print(json.dumps(x,indent=1)[:6000])
"
```

```
{
 "id": "6c7v-hkw",
 "kg_id": "73d0b7e2-7e7c-4082-b057-609f8b2ca333",
 "name": "Laminar recordings from V1 of monkeys performing a figure-ground segregation task",
 "url": "https://search.kg.ebrains.eu/instances/73d0b7e2-7e7c-4082-b057-609f8b2ca333",
 "doi": "10.25493/6C7V-HKW",
 "published_version": "v1",
 "latest": true,
 "versions": [
  "10.25493/6C7V-HKW"
 ],
 "released": "2019-10-18",
 "license": "Creative Commons Attribution Non Commercial 4.0 International",
 "description": "This dataset contains electrophysiological data (multi-unit activity and current-source density) from the different layers of V1 of two macaque monkey during a figure-ground segregation task. We studied the influence of feedback projections on perceptual organisation using a texture-segregation task in which a monkey was trained to detect a small square figure on a textured background. We recorded simultaneously from every layer of V1 using a multi-contact electrode, this allowed us to study the responses in the input layer (layer 4) versus layers which are targeted by feedback (e.g. layer 1 and layer 5). We found that the visual input arrives after 45ms from stimulus onset in layer 4 and layer 6 before being passed around the cortical micro-circuit. After around 70ms the edges of the figure were detected in the superficial layers, possibly through horizontal connections within V1. Later still, at around 100ms, the center of the figure was labeled with enhanced neural activity in the superficial and deep layers. Current-source density analysis revealed that this late-modulation of activity was due to currents flowing in layer 1 and layer 5. This result suggests that feedback connections target layer 1 and layer 5 and produce enhanced sustained activity across the superficial and deep layers.",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p22717-hbp-d000011_MonkeyLaminarRec_pub/DataDescriptor.pdf",
 "asset_count": 2,
 "size_gb": 0.0525,
 "data_standards": [
  "MATLAB"
[... 47 more lines not kept]
```

**Agent**

The dataset is a single 52 MB MATLAB file plus a data descriptor. Loading it now to see what it holds.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "
import fsspec, io, scipy.io, h5py, json
base='https://data-proxy.ebrains.eu/api/v1/public/datasets/73d0b7e2-7e7c-4082-b057-609f8b2ca333'
import urllib.request
print(urllib.request.urlopen(base+'?limit=500').read()[:3000])
with fsspec.open(base+'/laminar_recording_monkey_V1.mat','rb') as f: b=f.read()
print(len(b), b[:120])
open('/dev/null','wb')
import pickle
globals()['b']=b
try:
  m=scipy.io.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
  for k,v in m.items(): print(k,type(v),getattr(v,'shape',None))
except Exception as e: print('err',e)
" 2>&1 | tail -30; python3 -c "import fsspec,scipy,h5py,pypdf" ; pip list 2>/dev/null | grep -i -E "pdf|fsspec|aiohttp|statsmodels"
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import fsspec, io, scipy.io, h5py, json
ModuleNotFoundError: No module named 'fsspec'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fsspec,scipy,h5py,pypdf
ModuleNotFoundError: No module named 'fsspec'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q fsspec aiohttp requests scipy h5py numpy pandas statsmodels pypdf matplotlib jupyter nbformat 2>&1 | tail -3; python -c "import fsspec; print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python -c "
import fsspec, io, scipy.io, h5py, urllib.request
base='https://data-proxy.ebrains.eu/api/v1/public/datasets/73d0b7e2-7e7c-4082-b057-609f8b2ca333'
print(urllib.request.urlopen(base+'?limit=500').read()[:2000])
with fsspec.open(base+'/laminar_recording_monkey_V1.mat','rb') as f: b=f.read()
print(len(b), b[:120])
try:
  m=scipy.io.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
  for k,v in m.items(): print(k,type(v),getattr(v,'shape',None))
except Exception as e:
  print('err',e)
  h=h5py.File(io.BytesIO(b),'r'); h.visititems(lambda n,o: print(n,o))
" 2>&1 | tail -40
```

```
b'{"objects":[{"hash":"5d327a9bca85ae42603985cb246de119","last_modified":"2025-01-22T16:02:20","bytes":180394,"name":"DataDescriptor.pdf","content_type":"application/pdf"},{"hash":"14d9caa6df963daaa8f8607eb2133e5e","last_modified":"2025-01-22T16:02:21","bytes":52345980,"name":"laminar_recording_monkey_V1.mat","content_type":"application/octet-stream"}],"container":"p22717-hbp-d000011_MonkeyLaminarRec_pub","prefix":null,"delimiter":null,"marker":null,"limit":500}'
52345980 b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Tue Mar 01 16:14:13 2016                                        \x00\x00\x00\x00'
__header__ <class 'bytes'> None
__version__ <class 'str'> None
__globals__ <class 'list'> None
CSD <class 'numpy.ndarray'> (5548, 763)
LUT <class 'numpy.ndarray'> (5548, 5)
MUA <class 'numpy.ndarray'> (5548, 763)
px <class 'numpy.ndarray'> (763,)
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python -c "
import fsspec, io, pypdf
base='https://data-proxy.ebrains.eu/api/v1/public/datasets/73d0b7e2-7e7c-4082-b057-609f8b2ca333'
with fsspec.open(base+'/DataDescriptor.pdf','rb') as f: b=f.read()
r=pypdf.PdfReader(io.BytesIO(b))
for p in r.pages: print(p.extract_text())
"
```

```
TITLE: 
Laminar recordings from V1 of monkeys performing a figure-ground segregation task. 
 
SUMMARY: 
Visual perception is the result of both feedforward neural processing starting in the retina then 
proceeding through a hierarchy of visual areas as well as feedback processing starting in ‘higher’ visual 
areas and proceeding back towards the primary visual cortex (V1).  We studied the influence of these 
feedback projections using a texture-segregation task in which a monkey was trained to detect a small 
square figure on a textured background.  We recorded simultaneously from every layer of V1 using a 
multi-contact electrode (Plexon ‘U-probe’), this allowed us to study the responses in the input layer 
(layer 4) versus layers which are targeted by feedback (e.g. layer 1 and layer 5). We found that the visual 
input arrives after 45ms from stimulus onset in layer 4 and layer 6 before being passed around the 
cortical micro-circuit.  After around 70ms the edges of the figure were detected in the superficial layers, 
possibly through horizontal connections within V1.  Later still, at around 100ms, the center of the figure 
was labeled with enhanced neural activity in the superficial and deep layers.  Current-source density 
analysis (CSD) revealed that this late-modulation of activity was due to currents flowing in layer 1 and 
layer 5. This result suggests that feedback connections target layer 1 and layer 5 and produce enhanced 
sustained activity across the superficial and deep layers. We think that this may be a canonical cortical 
circuit for visual processes which involve feedback and it may play an important role in amplifying weak 
visual information and resolving ambiguities in the visual image. The data-set contains the average 
[... 110 more lines not kept]
```

**Agent**

Already a finding: the descriptor says LUT is 3344x4, the file has 5548x5. Exploring the LUT.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && mkdir -p $TMPDIR/c && python -c "
import fsspec, io, scipy.io, numpy as np, pandas as pd
base='https://data-proxy.ebrains.eu/api/v1/public/datasets/73d0b7e2-7e7c-4082-b057-609f8b2ca333'
with fsspec.open(base+'/laminar_recording_monkey_V1.mat','rb') as f: b=f.read()
m=scipy.io.loadmat(io.BytesIO(b))
np.savez('$TMPDIR/c/d.npz',CSD=m['CSD'],MUA=m['MUA'],LUT=m['LUT'],px=m['px'])
L=pd.DataFrame(m['LUT'],columns=list('abcde'))
for c in L: print(c, L[c].nunique(), sorted(L[c].unique())[:40])
print(L.groupby(['b','e','c']).size())
print(m['px'].ravel()[:5], m['px'].ravel()[-3:], np.diff(m['px'].ravel())[:3])
print(L.groupby('e').a.unique())
"
```

```
a 45 [np.int16(1), np.int16(2), np.int16(3), np.int16(4), np.int16(5), np.int16(6), np.int16(7), np.int16(8), np.int16(9), np.int16(10), np.int16(11), np.int16(12), np.int16(13), np.int16(14), np.int16(15), np.int16(16), np.int16(17), np.int16(18), np.int16(20), np.int16(21), np.int16(22), np.int16(23), np.int16(24), np.int16(25), np.int16(26), np.int16(27), np.int16(28), np.int16(29), np.int16(30), np.int16(31), np.int16(32), np.int16(33), np.int16(34), np.int16(35), np.int16(36), np.int16(37), np.int16(38), np.int16(39), np.int16(40), np.int16(41)]
b 2 [np.int16(1), np.int16(2)]
c 2 [np.int16(1), np.int16(2)]
d 4 [np.int16(1), np.int16(2), np.int16(3), np.int16(4)]
e 19 [np.int16(-7), np.int16(-6), np.int16(-5), np.int16(-4), np.int16(-3), np.int16(-2), np.int16(-1), np.int16(0), np.int16(1), np.int16(2), np.int16(3), np.int16(4), np.int16(5), np.int16(6), np.int16(7), np.int16(8), np.int16(9), np.int16(10), np.int16(11)]
b  e    c
1  -7   1    120
        2     68
   -6   1    120
        2     68
   -5   1    120
            ... 
2   9   2     48
    10  1     56
        2     48
    11  1     56
        2     48
Length: 76, dtype: int64
[-0.3        -0.29868928 -0.29737856 -0.29606784 -0.29475712] [0.6961472  0.69745792 0.69876864] [0.00131072 0.00131072 0.00131072]
e
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cd $TMPDIR/c && python -c "
import numpy as np, pandas as pd
d=np.load('d.npz'); L=pd.DataFrame(d['LUT'],columns=['pen','monkey','pos','cond','depth'])
M=d['MUA']; C=d['CSD']
L['munan']=np.isnan(M).any(1); L['csdnan']=np.isnan(C).any(1); L['muall']=np.isnan(M).all(1); L['csall']=np.isnan(C).all(1)
print(L.groupby(['pos','monkey']).pen.nunique())
print(L.groupby(['pos','monkey']).size())
g=L.groupby(['pos','pen']).agg(monkey=('monkey','first'),n=('depth','size'),dmin=('depth','min'),dmax=('depth','max'),nd=('depth','nunique'),mn=('muall','sum'),cn=('csall','sum'),pm=('munan','sum'))
pd.set_option('display.max_rows',200); print(g)
print('pens both', len(set(L[L.pos==1].pen)&set(L[L.pos==2].pen)), 'pens', L.groupby('pos').pen.nunique().to_dict())
print(L.cond.value_counts())
print(L.groupby(['pos','pen']).pen.size().describe())
print(np.nanmin(M),np.nanmax(M),np.nanmin(C),np.nanmax(C))
"
```

```
pos  monkey
1    1         30
     2         14
2    1         17
     2         12
Name: pen, dtype: int64
pos  monkey
1    1         2280
     2         1064
2    1         1292
     2          912
dtype: int64
         monkey   n  dmin  dmax  nd  mn  cn  pm
pos pen                                        
1   1         1  76    -7    11  19   0   0   0
    2         1  76    -7    11  19   0   0   0
    3         1  76    -7    11  19   0   0   0
    4         1  76    -7    11  19   0   0   0
    5         1  76    -7    11  19   0   0   0
    6         1  76    -7    11  19   0   0   0
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cd $TMPDIR/c && python -c "
import numpy as np, pandas as pd
d=np.load('d.npz'); L=pd.DataFrame(d['LUT'],columns=['pen','monkey','pos','cond','depth'])
M=d['MUA']; C=d['CSD']; t=d['px'].ravel()*1000
print('zero rows MUA',(np.abs(M).max(1)==0).sum(),'CSD',(np.abs(C).max(1)==0).sum())
bl=(t>=-150)&(t<0); pk=(t>=50)&(t<=90)
c4=L.cond==4
print('baseline mean MUA catch', np.round(np.percentile(M[c4][:,bl].mean(1),[0,5,50,95,100]),4))
print('peak MUA catch', np.round(np.percentile(M[c4][:,pk].max(1),[0,5,50,95,100]),4))
print('baseline all conds',np.round(np.percentile(M[:,bl].mean(1),[0,50,100]),4))
# constant rows?
print('row std MUA min', M.std(1).min(), 'CSD', C.std(1).min())
# duplicates
from collections import defaultdict
h=defaultdict(list)
for i,r in enumerate(M): h[r.tobytes()].append(i)
dup=[v for v in h.values() if len(v)>1]; print('dup MUA rows',len(dup)); 
for v in dup[:10]: print(L.iloc[v].values.tolist())
h=defaultdict(list)
for i,r in enumerate(C): h[r.tobytes()].append(i)
dup=[v for v in h.values() if len(v)>1]; print('dup CSD rows',len(dup))
for v in dup[:10]: print(L.iloc[v].values.tolist())
"
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fec9b835-5e4b-4854-97e6-50b55a36f0a8/tool-results/bcr62qws1.txt

Preview (first 2KB):
zero rows MUA 1896 CSD 520
baseline mean MUA catch [-0.0742 -0.0192  0.      0.0153  0.056 ]
peak MUA catch [0.     0.     1.1355 1.4533 1.9923]
baseline all conds [-0.0982  0.      0.0665]
row std MUA min 0.0 CSD 0.0
dup MUA rows 1
[[1, 1, 1, 1, -7], [1, 1, 1, 1, 10], [1, 1, 1, 1, 11], [1, 1, 1, 2, -7], [1, 1, 1, 2, 10], [1, 1, 1, 2, 11], [1, 1, 1, 3, -7], [1, 1, 1, 3, 10], [1, 1, 1, 3, 11], [1, 1, 1, 4, -7], [1, 1, 1, 4, 10], [1, 1, 1, 4, 11], [1, 1, 2, 1, -7], [1, 1, 2, 1, -1], [1, 1, 2, 1, 0], [1, 1, 2, 1, 1], [1, 1, 2, 1, 10], [1, 1, 2, 1, 11], [1, 1, 2, 2, -7], [1, 1, 2, 2, -1], [1, 1, 2, 2, 0], [1, 1, 2, 2, 1], [1, 1, 2, 2, 10], [1, 1, 2, 2, 11], [1, 1, 2, 3, -7], [1, 1, 2, 3, -1], [1, 1, 2, 3, 0], [1, 1, 2, 3, 1], [1, 1, 2, 3, 10], [1, 1, 2, 3, 11], [1, 1, 2, 4, -7], [1, 1, 2, 4, -1], [1, 1, 2, 4, 0], [1, 1, 2, 4, 1], [1, 1, 2, 4, 10], [1, 1, 2, 4, 11], [2, 1, 1, 1, -7], [2, 1, 1, 1, -6], [2, 1, 1, 1, 1], [2, 1, 1, 1, 2], [2, 1, 1, 1, 8], [2, 1, 1, 1, 9], [2, 1, 1, 1, 10], [2, 1, 1, 1, 11], [2, 1, 1, 2, -7], [2, 1, 1, 2, -6], [2, 1, 1, 2, 1], [2, 1, 1, 2, 2], [2, 1, 1, 2, 8], [2, 1, 1, 2, 9], [2, 1, 1, 2, 10], [2, 1, 1, 2, 11], [2, 1, 1, 3, -7], [2, 1, 1, 3, -6], [2, 1, 1, 3, 1], [2, 1, 1, 3, 2], [2, 1, 1, 3, 8], [2, 1, 1, 3, 9], [2, 1, 1, 3, 10], [2, 1, 1, 3, 11], [2, 1, 1, 4, -7], [2, 1, 1, 4, -6], [2, 1, 1, 4, 1], [2, 1, 1, 4, 2], [2, 1, 1, 4, 8], [2, 1, 1, 4, 9], [2, 1, 1, 4, 10], [2, 1, 1, 4, 11], [2, 1, 2, 1, -7], [2, 1, 2, 1, -6], [2, 1, 2, 1, 1], [2, 1, 2, 1, 2], [2, 1, 2, 1, 8], [2, 1, 2, 1, 9], [2, 1, 2, 1, 10], [2, 1, 2, 1, 11], [2, 1, 2, 2, -7], [2, 1, 2, 2, -6], [2, 1, 2, 2, 1], [2, 1, 2, 2, 2], [2, 1, 2, 2, 8], [2, 1, 2, 2, 9], [2, 1, 2, 2, 10], [2, 1, 2, 2, 11], [2, 1, 2, 3, -7], [2, 1, 2, 3, -6], [2, 1, 2, 3, 1],
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cd $TMPDIR/c && python -c "
import numpy as np, pandas as pd
from collections import defaultdict
d=np.load('d.npz'); L=pd.DataFrame(d['LUT'],columns=['pen','monkey','pos','cond','depth'])
M=d['MUA']; C=d['CSD']; t=d['px'].ravel()*1000
L['mz']=np.abs(M).max(1)==0; L['cz']=np.abs(C).max(1)==0
print(L.groupby(['pos','monkey','cond']).apply(lambda g: pd.Series({'nonzeroMUA':(~g.mz).sum(),'nonzeroCSD':(~g.cz).sum()})))
# consistency: zero across all conds per site?
s=L.groupby(['pos','pen','depth']).mz.agg(['sum'])
print(s['sum'].value_counts())
s=L.groupby(['pos','pen','depth']).cz.agg(['sum']); print('csd',s['sum'].value_counts())
print(L[L.cz].groupby(['pos','depth']).size().unstack(0))
for X,n in ((M,'MUA'),(C,'CSD')):
  h=defaultdict(list)
  for i,r in enumerate(X):
    if np.abs(r).max()>0: h[r.tobytes()].append(i)
  dup=[v for v in h.values() if len(v)>1]; print('dup nonzero',n,len(dup))
  for v in dup[:20]: print(L.iloc[v][['pen','monkey','pos','cond','depth']].values.tolist())
"
```

```
nonzeroMUA  nonzeroCSD
pos monkey cond                        
1   1      1            383         511
           2            383         511
           3            383         511
           4            383         511
    2      1            220         248
           2            220         248
           3            220         248
           4            220         248
2   1      1            154         286
           2            154         286
           3            154         286
           4            154         286
    2      1            156         212
           2            156         212
           3            156         212
           4            156         212
sum
0    913
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/dev/bin/activate && cd $TMPDIR/c && python -c "
import numpy as np, pandas as pd
d=np.load('d.npz'); L=pd.DataFrame(d['LUT'],columns=['pen','monkey','pos','cond','depth'])
M=d['MUA']; C=d['CSD']; t=d['px'].ravel()*1000
L['inc']=np.abs(M).max(1)>0
s=L[L.cond==4].groupby(['pos','monkey','pen']).inc.sum()
print(s.unstack(0).to_string())
"
```

```
Sun Dec 20 23:35:00 UTC 2026
pos            1     2
monkey pen            
1      1    16.0  13.0
       2    11.0  11.0
       3    17.0   8.0
       4    14.0   3.0
       5     7.0   5.0
       6    11.0   3.0
       7     8.0   8.0
       8    16.0  16.0
       9    11.0  11.0
       10    6.0   6.0
       11   14.0  13.0
       12   16.0  14.0
       13    NaN   4.0
       14   15.0  15.0
       15   12.0   NaN
       16   17.0  16.0
       17    0.0   0.0
[... 29 more lines not kept]
```

**Agent**

Penetration counts match the paper exactly once penetration 17 (no included sites) is set aside. Now reading the paper's methods.

**Agent calls Bash**

```bash
wc -l paper/*.txt; grep -n -i -E "latency analysis|cluster|MUA statistics|mixed|gaussian|smooth|SPSS|Figure 6|Figure 2|stratif|normaliz" paper/10.1016-j.cub.2013.09.013.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2013.09.013.txt",
 "offset": 1460,
 "limit": 200
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2013.09.013.txt",
 "offset": 100,
 "limit": 240
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2013.09.013.txt",
 "offset": 490,
 "limit": 230
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2013.09.013.txt",
 "offset": 800,
 "limit": 240
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2013.09.013.txt",
 "offset": 1240,
 "limit": 160
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; . $TMPDIR/dev/bin/activate && cd $TMPDIR/c && python -c "
import numpy as np, pandas as pd
d=np.load('d.npz'); L=pd.DataFrame(d['LUT'],columns=['pen','monkey','pos','cond','depth'])
M=d['MUA']; t=d['px'].ravel()*1000
inc=np.abs(M).max(1)>0
c4=(L.cond==4).values&inc
X=M[c4]
for a,b in [(-150,0),(-300,0),(-150,-0.0001),(-100,0)]:
  w=(t>=a)&(t<b); print('baseline',a,b,np.round(np.percentile(X[:,w].mean(1),[0,25,50,75,100]),5))
for a,b in [(50,90),(40,100),(30,120),(0,300),(-300,700)]:
  w=(t>=a)&(t<=b); print('max',a,b,np.round(np.percentile(X[:,w].max(1),[0,25,50,75,100]),4))
# smoothed max
from scipy.ndimage import uniform_filter1d
for k in [5,8,10,15,20]:
  S=uniform_filter1d(X,k,axis=1); w=(t>=50)&(t<=90); print('smooth',k,np.round(np.percentile(S[:,w].max(1),[0,25,50,75,100]),4))
# max across conds of the site
print(t[(t>=-150)&(t<0)].size, t[:3])
"
```

```
Sun Dec 20 23:35:29 UTC 2026
baseline -150 0 [-0.07415 -0.00701 -0.00119  0.00495  0.05599]
baseline -300 0 [-0.0354   0.00201  0.00973  0.01733  0.08403]
baseline -150 -0.0001 [-0.07415 -0.00701 -0.00119  0.00495  0.05599]
baseline -100 0 [-0.11696 -0.01036 -0.00293  0.00489  0.06843]
max 50 90 [0.742  1.1378 1.1922 1.2659 1.9923]
max 40 100 [0.742  1.1414 1.1995 1.2809 2.0251]
max 30 120 [0.742  1.1436 1.1997 1.2814 2.4213]
max 0 300 [0.742  1.1436 1.1997 1.2814 2.4213]
max -300 700 [0.742  1.144  1.2002 1.2851 2.9876]
smooth 5 [0.7084 1.0633 1.0894 1.1365 1.8039]
smooth 8 [0.6709 1.0387 1.0561 1.089  1.7638]
smooth 10 [0.6383 1.0204 1.0335 1.0572 1.7015]
smooth 15 [0.5699 0.968  0.9851 1.0091 1.6751]
smooth 20 [0.5519 0.9028 0.9353 0.9754 1.6209]
114 [-300.      -298.68928 -297.37856]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cd $TMPDIR/c && python -c "
import numpy as np, pandas as pd
d=np.load('d.npz'); L=pd.DataFrame(d['LUT'],columns=['pen','monkey','pos','cond','depth'])
C=d['CSD'].copy(); t=d['px'].ravel()*1000
C[np.abs(C).max(1)==0]=np.nan
sel=(L.pos==1)&(L.cond==4)
sub=L[sel]; X=C[sel.values]
pens=sorted(sub.pen.unique())
A=np.full((len(pens),19,len(t)),np.nan)
w=(t>=50)&(t<=90)
for i,p in enumerate(pens):
  m=(sub.pen==p).values
  for dd,row in zip(sub.depth[m],X[m]): A[i,dd+7]=row
  A[i]/=np.nanmax(np.abs(A[i][:,w]))
avg=np.nanmean(A,0)
np.set_printoptions(linewidth=250,precision=2,suppress=True)
ts=[30,35,40,45,50,55,60,70,80,90]
idx=[np.argmin(abs(t-x)) for x in ts]
print('depth', ts)
for dd in range(18,-1,-1): print(dd-7, avg[dd,idx])
"
```

```
depth [30, 35, 40, 45, 50, 55, 60, 70, 80, 90]
11 [ 0.02  0.03  0.03  0.02 -0.02 -0.09 -0.14  0.15  0.08 -0.02]
10 [ 0.02  0.02  0.02  0.02 -0.01 -0.03  0.    0.21  0.18  0.11]
9 [-0.02 -0.02 -0.02 -0.02 -0.04 -0.03  0.03  0.14  0.18  0.15]
8 [ 0.    0.   -0.   -0.01 -0.05 -0.05  0.08  0.12  0.14  0.11]
7 [-0.03 -0.03 -0.04 -0.04 -0.06  0.02  0.17  0.1   0.06  0.05]
6 [-0.02 -0.02 -0.03 -0.03 -0.02  0.09  0.17 -0.   -0.05 -0.02]
5 [-0.01 -0.01 -0.01 -0.03  0.    0.08  0.14 -0.1  -0.17 -0.1 ]
4 [-0.01  0.    0.02 -0.    0.08  0.13  0.15 -0.12 -0.23 -0.17]
3 [-0.    0.01  0.04  0.02  0.16  0.22  0.2  -0.07 -0.21 -0.21]
2 [ 0.01  0.    0.05  0.04  0.2   0.29  0.27  0.03 -0.13 -0.19]
1 [ 0.02  0.    0.03  0.06  0.19  0.33  0.34  0.13 -0.05 -0.13]
0 [ 0.01  0.01 -0.01  0.04  0.08  0.24  0.39  0.33  0.12 -0.06]
-1 [ 0.01  0.01 -0.03 -0.01 -0.05  0.07  0.37  0.6   0.4   0.13]
-2 [ 0.01  0.01 -0.03 -0.04 -0.11 -0.08  0.17  0.57  0.55  0.37]
-3 [-0.   -0.   -0.03 -0.04 -0.12 -0.18 -0.16  0.11  0.33  0.35]
-4 [ 0.    0.   -0.01 -0.   -0.06 -0.18 -0.36 -0.38 -0.1   0.16]
-5 [ 0.01  0.01  0.01  0.02 -0.01 -0.12 -0.33 -0.54 -0.34 -0.01]
-6 [ 0.    0.    0.01  0.02  0.01 -0.05 -0.19 -0.38 -0.27 -0.06]
-7 [ 0.    0.    0.02  0.02  0.03 -0.   -0.08 -0.19 -0.16 -0.04]
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2013.09.013.txt",
 "offset": 1399,
 "limit": 62
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -150; python3 -c "
import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:8]: print(c['cell_type'],c.get('metadata'),''.join(c['source'])[:600]); print('---')
"; cat entries/fouke-2025/README.md | head -60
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
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,400p attempts/fouke-2025-01.yaml | grep -v "^    " | head -80; ls schemas; grep -n -A3 "findings:" attempts/fouke-2025-01.yaml | head; grep -n -B2 -A12 "^findings" attempts/fouke-2025-01.yaml | head -60
```

```
outcome: not_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1h-zf-higher-angular-acceleration
  notes: With angular acceleration as the Methods define it, DC are higher than ZF for all nine
  deviations:
  - Follows the Methods' definition (degrees per second squared) on heading resampled to 30 Hz;
  - Heading is taken from the cumulative sum of `f0_vtheta`, as the code does; in DC files it does
- claim: figs1e-dc-respond-less-monocular
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:figs1e-dc-respond-less-monocular
  notes: Species effect F = 23.3, p = 2.5e-06. DC turn less toward the stimulus than ZF for
  deviations:
  - Codes 9 and 11 are assigned as the figure code has them; the stimulus software's conversion
- claim: fig1c-continuous-vs-bouts
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1c-continuous-vs-bouts
  notes: The median-to-mean ratio of instantaneous speed is 0.306 in ZF (25 fish, 0.244 to 0.580)
  deviations:
[... 105 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/self-2013/laminar.py",
 "content": "\"\"\"Loading and measures for EBRAINS 6C7V-HKW, the laminar V1 recordings of Self et al. (2013).\n\nThe dataset is one MATLAB file, ``laminar_recording_monkey_V1.mat``, streamed from the EBRAINS\ndata proxy into memory (docs/archives/ebrains.md). It holds trial averages only: ``MUA`` and\n``CSD`` (one row per penetration, block, condition and aligned depth, 763 samples from -300 to\n700 ms), a look-up table ``LUT`` and the sample times ``px`` in seconds.\n\nLUT columns, as read from the values (the data descriptor documents four columns, the file has\nfive; see the notebook's data check):\n\n1. penetration, 2. monkey (1 = S, 2 = E), 3. block, read here as 1 = figure center, 2 = figure\nedge (the descriptor does not list this column), 4. condition (1 figure, 2 and 3 the two\nground positions, 4 the catch or \"uniform\" texture), 5. depth relative to the layer 4c/5\nreversal in steps of 0.1 mm (negative is deeper).\n\nWhere each parameter comes from:\n\n- Compartments (deep -0.7 to -0.1 mm, 4c 0 to 0.2, 4ab 0.3 to 0.5, superficial 0.6 to 1.1):\n  Experimental Procedures, as the claims file's opening comment gives them.\n- MUA normalization (subtract the mean from -150 to 0 ms, divide by the maximum from 50 to 90\n  ms of the catch-trial response of the same site and block): Experimental Procedures, as the\n  claims file gives it. The deposited MUA is already close to normalized with an unstated rule;\n  ``normalize=False`` keeps the deposited values, a variant.\n- Ground response as the mean of the two ground conditions: claims file opening comment (the\n  Figure 3 trial counts imply the two ground locations are pooled); an equal-weight mean is an\n  assumption, since trial counts per condition are not in the dataset.\n- CSD normalization per penetration and block by the maximum absolute CSD across depths from\n  50 to 90 ms in the catch condition: Experimental Procedures.\n- CSD sign: the deposited CSD is positive where the paper's alignment procedure places the\n  layer 4c sink (Supplemental Experimental Procedures, \"Aligning penetrations based on CSD\n  analysis\": \"a clear reversal from current sources in the deep layers to a current sink in\n  layer 4c\"), so positive values are read as sinks. This is an assumption, stated in the record.\n- Mixed model: one fixed factor, penetration as random intercept, REML (Supplemental\n  Experimental Procedures, MUA Statistics). Denominator degrees of freedom by Satterthwaite's\n  approximation, the default of SPSS MIXED which the paper used; an inference from the paper's\n  fractional degrees of freedom, as the claims file says. Post hoc tests: pairwise comparisons\n  of estimated marginal means, Bonferroni-corrected over all pairs, as SPSS does (MUA\n  Statistics, \"Bonferroni correction for multiple comparisons\").\n- Latency function: two Gaussians plus a cumulative Gaussian fit by nonlinear least squares,\n  latency where the fitted curve reaches 33% of the maximum of the earliest Gaussian\n  (Supplemental Experimental Procedures, Latency Analysis). The reading \"33% of the curve's\n  first maximum\" is from the Figure 6A legend. Fit window 0 to 300 ms and the rule for an\n  unmeasurable latency come from the claims file (fig2c criterion). Starting values and bounds\n  are not given by the paper; the grid of starts below is a standard choice made here, and the\n  best of them by squared error is kept.\n- Cluster statistic for the CSD: t maps over 0 to 300 ms and 19 depths, threshold p < 0.05,\n  clusters of one sign, cluster statistic the sum of absolute t, size threshold 10 samples\n  (Supplemental Experimental Procedures, CSD cluster statistics). The paper's null resamples\n  trials, which the dataset does not hold; ``cluster_test`` uses random sign flips of whole\n  penetration maps (Maris and Oostenveld 2007, the paper's reference S17), a variant.\n\"\"\"\n\nimport io\nimport zlib\n\nimport fsspec\nimport numpy as np\nimport pandas as pd\nimport scipy.io\nfrom scipy import optimize, stats\nfrom scipy.ndimage import label as nd_label\nfrom scipy.special import erf\n\nKG_ID = \"73d0b7e2-7e7c-4082-b057-609f8b2ca333\"\nDOI = \"10.25493/6C7V-HKW\"\nVERSION = \"v1\"\nFILE = \"laminar_recording_monkey_V1.mat\"\nURL = f\"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/{FILE}\"\nPAPER_KEY = \"self-2013\"\n\nCOMPARTMENTS = [\"deep\", \"4c\", \"4ab\", \"super\"]\nMONKEYS = {1: \"S\", 2: \"E\"}\nBLOCKS = {1: \"center\", 2: \"edge\"}\nDEPTHS = np.arange(-7, 12)  # aligned depth in steps of 0.1 mm\n\n\ndef compartment(depth):\n    \"\"\"Compartment of an aligned depth in 0.1 mm steps (Experimental Procedures).\"\"\"\n    depth = np.asarray(depth)\n    out = np.full(depth.shape, None, dtype=object)\n    out[(depth >= -7) & (depth <= -1)] = \"deep\"\n    out[(depth >= 0) & (depth <= 2)] = \"4c\"\n    out[(depth >= 3) & (depth <= 5)] = \"4ab\"\n    out[(depth >= 6) & (depth <= 11)] = \"super\"\n    return out\n\n\ndef seed(claim, offset=0):\n    \"\"\"Seed of a claim's generator (docs/protocol.md, Write the entry).\"\"\"\n    return zlib.crc32(f\"{PAPER_KEY}/{claim}\".encode()) + offset\n\n\ndef load():\n    \"\"\"Stream the MATLAB file into memory; return (lut DataFrame, MUA, CSD, t in ms).\"\"\"\n    with fsspec.open(URL, \"rb\") as f:\n        raw = f.read()\n    m = scipy.io.loadmat(io.BytesIO(raw))\n    lut = pd.DataFrame(m[\"LUT\"].astype(int), columns=[\"pen\", \"monkey\", \"block\", \"cond\", \"depth\"])\n    t = m[\"px\"].ravel() * 1000.0\n    return lut, m[\"MUA\"].astype(float), m[\"CSD\"].astype(float), t, len(raw)\n\n\ndef site_table(lut, mua, t, normalize=True):\n    \"\"\"One row per included MUA site (penetration, block, depth) with its four traces.\n\n    A site is included when its MUA rows are not all zero (excluded sites are stored as zeros;\n    see the notebook). Returns a DataFrame and an array (n_sites, 4 conditions, n_time).\n    \"\"\"\n    included = np.abs(mua).max(1) > 0\n    lut = lut.assign(row=np.arange(len(lut)), inc=included)\n    rows, traces = [], []\n    base = (t >= -150) & (t < 0)\n    peak = (t >= 50) & (t <= 90)\n    for (pen, block, depth), g in lut.groupby([\"pen\", \"block\", \"depth\"]):\n        if not g.inc.all():\n            continue\n        g = g.sort_values(\"cond\")\n        x = mua[g.row.values].copy()\n        if normalize:\n            x = x - x[:, base].mean(1, keepdims=True)\n            x = x / x[3, peak].max()\n        rows.append({\"pen\": pen, \"monkey\": MONKEYS[g.monkey.iloc[0]], \"block\": BLOCKS[block],\n                     \"depth\": depth, \"comp\": compartment(depth)})\n        traces.append(x)\n    sites = pd.DataFrame(rows)\n    return sites, np.array(traces)\n\n\ndef renormalize_with(traces_raw, ref_catch, t):\n    \"\"\"Normalize deposited traces (n, 4, T) by another block's catch trace (n, T).\"\"\"\n    base = (t >= -150) & (t < 0)\n    peak = (t >= 50) & (t <= 90)\n    x = traces_raw - traces_raw[:, :, base].mean(2, keepdims=True)\n    r = ref_catch - ref_catch[:, base].mean(1, keepdims=True)\n    return x / r[:, peak].max(1)[:, None, None]\n\n\ndef window_mean(x, t, a, b):\n    w = (t >= a) & (t <= b)\n    return x[..., w].mean(-1)\n\n\ndef csd_maps(lut, csd, t, block, pens=None):\n    \"\"\"Normalized CSD per penetration: dict cond -> array (n_pen, 19 depths, T), NaN where absent.\n\n    Normalized by the maximum absolute CSD across depths from 50 to 90 ms of the catch\n    condition of the same block (Experimental Procedures).\n    \"\"\"\n    b = {\"center\": 1, \"edge\": 2}[block]\n    sub = lut[lut.block == b].assign(row=np.flatnonzero(lut.block.values == b))\n    if pens is None:\n        pens = sorted(sub.pen.unique())\n    out = {c: np.full((len(pens), len(DEPTHS), len(t)), np.nan) for c in (1, 2, 3, 4)}\n    w = (t >= 50) & (t <= 90)\n    for i, p in enumerate(pens):\n        g = sub[sub.pen == p]\n        for _, r in g.iterrows():\n            x = csd[r.row]\n            if np.abs(x).max() > 0:\n                out[r.cond][i, r.depth + 7] = x\n        scale = np.nanmax(np.abs(out[4][i][:, w]))\n        for c in out:\n            out[c][i] /= scale\n    return pens, out\n\n\n# ---------------------------------------------------------------- mixed model\n\n\nclass MixedModel:\n    \"\"\"Linear mixed model with a random intercept per group, fit by REML.\n\n    y = X b + u_group + e. Tests of linear contrasts use Satterthwaite's degrees of freedom\n    (the SPSS MIXED default), computed from the REML information of the two variance\n    parameters on the log scale.\n    \"\"\"\n\n    def __init__(self, y, X, groups):\n        ok = np.isfinite(y)\n        self.y = np.asarray(y, float)[ok]\n        self.X = np.asarray(X, float)[ok]\n        g = np.asarray(groups)[ok]\n        self.idx = [np.flatnonzero(g == k) for k in pd.unique(g)]\n        self.n_groups = len(self.idx)\n        self.n = len(self.y)\n        res = None\n        for s in ([0.0, 0.0], [-3.0, 0.0], [0.0, -3.0]):\n            v = np.log(max(np.var(self.y), 1e-12))\n            r = optimize.minimize(self._negll, np.array(s) + v, method=\"Nelder-Mead\",\n                                  options={\"xatol\": 1e-8, \"fatol\": 1e-10, \"maxiter\": 4000})\n            if res is None or r.fun < res.fun:\n                res = r\n        self.theta = res.x\n        self.s2u, self.s2e = np.exp(self.theta)\n        self.cov_b, self.b = self._gls(self.theta)\n        self.A = self._theta_cov()\n\n    def _parts(self, theta):\n        s2u, s2e = np.exp(theta)\n        p = self.X.shape[1]\n        XtViX = np.zeros((p, p))\n        XtViy = np.zeros(p)\n        ytViy = 0.0\n        logdet = 0.0\n        for ix in self.idx:\n            Xg, yg = self.X[ix], self.y[ix]\n            n = len(ix)\n            c = s2u / (s2e + n * s2u)\n            sx, sy = Xg.sum(0), yg.sum()\n            XtViX += (Xg.T @ Xg - c * np.outer(sx, sx)) / s2e\n            XtViy += (Xg.T @ yg - c * sx * sy) / s2e\n            ytViy += (yg @ yg - c * sy * sy) / s2e\n            logdet += (n - 1) * np.log(s2e) + np.log(s2e + n * s2u)\n        return XtViX, XtViy, ytViy, logdet\n\n    def _negll(self, theta):\n        if np.any(np.abs(theta) > 60):\n            return 1e12\n        XtViX, XtViy, ytViy, logdet = self._parts(theta)\n        try:\n            b = np.linalg.solve(XtViX, XtViy)\n        except np.linalg.LinAlgError:\n            return 1e12\n        sign, ld = np.linalg.slogdet(XtViX)\n        return 0.5 * (logdet + ld + ytViy - XtViy @ b)\n\n    def _gls(self, theta):\n        XtViX, XtViy, _, _ = self._parts(theta)\n        C = np.linalg.inv(XtViX)\n        return C, C @ XtViy\n\n    def _theta_cov(self):\n        h = 1e-4\n        th = self.theta\n        H = np.zeros((2, 2))\n        for i in range(2):\n            for j in range(2):\n                e_i, e_j = np.eye(2)[i] * h, np.eye(2)[j] * h\n                H[i, j] = (self._negll(th + e_i + e_j) - self._negll(th + e_i - e_j)\n                           - self._negll(th - e_i + e_j) + self._negll(th - e_i - e_j)) / (4 * h * h)\n        try:\n            return np.linalg.pinv(H)\n        except np.linalg.LinAlgError:\n            return np.zeros((2, 2))\n\n    def _df(self, l):\n        \"\"\"Satterthwaite df for the variance of one contrast l.\"\"\"\n        h = 1e-5\n        v = l @ self.cov_b @ l\n        g = np.zeros(2)\n        for i in range(2):\n            e = np.eye(2)[i] * h\n            g[i] = (l @ self._gls(self.theta + e)[0] @ l - l @ self._gls(self.theta - e)[0] @ l) / (2 * h)\n        denom = g @ self.A @ g\n        if denom <= 0:\n            return float(self.n - self.X.shape[1])\n        return float(2 * v * v / denom)\n\n    def contrast(self, l):\n        \"\"\"Estimate, SE, t, df and two-sided p of one contrast.\"\"\"\n        l = np.asarray(l, float)\n        est = l @ self.b\n        se = np.sqrt(l @ self.cov_b @ l)\n        df = self._df(l)\n        tval = est / se\n        return {\"est\": est, \"se\": se, \"t\": tval, \"df\": df, \"p\": 2 * stats.t.sf(abs(tval), df)}\n\n    def ftest(self, L):\n        \"\"\"F test of L b = 0 with Satterthwaite denominator df (as lmerTest computes it).\"\"\"\n        L = np.atleast_2d(np.asarray(L, float))\n        q = L.shape[0]\n        Lb = L @ self.b\n        V = L @ self.cov_b @ L.T\n        F = Lb @ np.linalg.solve(V, Lb) / q\n        w, P = np.linalg.eigh(V)\n        nus = np.array([self._df(P[:, m] @ L) for m in range(q)])\n        if q == 1:\n            ddf = nus[0]\n        else:\n            E = np.sum(nus / (nus - 2) * (nus > 2))\n            ddf = 2 * E / (E - q) if E > q else np.nan\n        return {\"F\": F, \"df1\": q, \"df2\": ddf, \"p\": stats.f.sf(F, q, ddf)}\n\n\ndef comp_model(df, value=\"value\", comps=COMPARTMENTS, group=\"pen\"):\n    \"\"\"Mixed model with compartment as the fixed effect (cell-means coding).\"\"\"\n    d = df[df.comp.isin(comps) & np.isfinite(df[value])]\n    X = np.column_stack([(d.comp == c).values for c in comps]).astype(float)\n    m = MixedModel(d[value].values, X, d[group].values)\n    m.levels = list(comps)\n    m.data = d\n    return m\n\n\ndef omnibus(m):\n    k = len(m.levels)\n    L = np.zeros((k - 1, k))\n    for i in range(k - 1):\n        L[i, i], L[i, k - 1] = 1, -1\n    return m.ftest(L)\n\n\ndef mean_test(m):\n    \"\"\"Type III intercept: the mean of the estimated marginal means against zero.\"\"\"\n    k = len(m.levels)\n    return m.ftest(np.full((1, k), 1.0 / k))\n\n\ndef posthoc(m):\n    \"\"\"All pairwise comparisons of estimated marginal means, Bonferroni over all pairs.\"\"\"\n    k = len(m.levels)\n    npairs = k * (k - 1) // 2\n    rows = []\n    for i in range(k):\n        for j in range(i + 1, k):\n            l = np.zeros(k)\n            l[i], l[j] = 1, -1\n            c = m.contrast(l)\n            rows.append({\"a\": m.levels[i], \"b\": m.levels[j], \"diff\": c[\"est\"], \"se\": c[\"se\"],\n                         \"df\": c[\"df\"], \"p\": c[\"p\"], \"p_bonf\": min(1.0, c[\"p\"] * npairs)})\n    return pd.DataFrame(rows)\n\n\ndef pair(ph, a, b):\n    \"\"\"Row of a post hoc table for a minus b (sign flipped when stored as b minus a).\"\"\"\n    r = ph[(ph.a == a) & (ph.b == b)]\n    if len(r):\n        return r.iloc[0].to_dict()\n    r = ph[(ph.a == b) & (ph.b == a)].iloc[0].to_dict()\n    r[\"diff\"] = -r[\"diff\"]\n    r[\"a\"], r[\"b\"] = a, b\n    return r\n\n\ndef emms(m):\n    return pd.Series(m.b, index=m.levels)\n\n\n# ---------------------------------------------------------------- latency\n\n\ndef latency_function(t, G1, m1, s1, G2, m2, s2, G3, m3, s3):\n    \"\"\"Two Gaussians and a cumulative Gaussian (Supplemental Experimental Procedures).\"\"\"\n    g1 = G1 * np.exp(-0.5 * ((t - m1) / s1) ** 2) / (np.sqrt(2 * np.pi) * s1)\n    g2 = G2 * np.exp(-0.5 * ((t - m2) / s2) ** 2) / (np.sqrt(2 * np.pi) * s2)\n    c = 0.5 * G3 * (1 + erf((t - m3) / np.sqrt(2 * s3 ** 2)))\n    return g1 + g2 + c\n\n\ndef fit_latency(t, y, window=(0, 300)):\n    \"\"\"Fit the latency function; return latencies under both readings and the fit quality.\n\n    ``lat_gauss``: the first time from the window start at which the fitted curve reaches 33% of\n    the peak of the earliest of the two Gaussians (Supplemental Latency Analysis); unmeasurable\n    (NaN) when that Gaussian is not positive or the curve starts above the threshold.\n    ``lat_firstmax``: 33% of the fitted curve's first local maximum (Figure 6A legend).\n    \"\"\"\n    w = (t >= window[0]) & (t <= window[1])\n    tt, yy = t[w], y[w]\n    a, b = window\n    amp = max(np.max(np.abs(yy)), 1e-6)\n    A = amp * 200  # amplitude scale of a Gaussian with sigma near 30 ms and peak near amp\n    lo = [-A, a, 2, -A, a, 2, -3 * amp, a, 2]\n    hi = [A, b, 100, A, b, 100, 3 * amp, b, 150]\n    best = None\n    for m1 in (45, 60, 75, 100):\n        for dm in (30, 80):\n            for m3 in (m1, m1 + 60):\n                for G3 in (0.3 * amp, 0.8 * amp):\n                    p0 = [amp * 25, m1, 10, amp * 25, min(m1 + dm, b - 1), 30, G3,\n                          min(m3, b - 1), 15]\n                    p0 = np.clip(p0, np.array(lo) + 1e-9, np.array(hi) - 1e-9)\n                    try:\n                        r = optimize.least_squares(\n                            lambda p: latency_function(tt, *p) - yy, p0, bounds=(lo, hi),\n                            max_nfev=2000)\n                    except Exception:\n                        continue\n                    if best is None or r.cost < best.cost:\n                        best = r\n    out = {\"lat_gauss\": np.nan, \"lat_firstmax\": np.nan, \"r2_adj\": np.nan, \"ok\": False}\n    if best is None:\n        return out\n    p = best.x\n    fit = latency_function(tt, *p)\n    ss_res = np.sum((yy - fit) ** 2)\n    ss_tot = np.sum((yy - yy.mean()) ** 2)\n    n, k = len(yy), 9\n    out[\"r2_adj\"] = 1 - (ss_res / (n - k - 1)) / (ss_tot / (n - 1)) if ss_tot > 0 else np.nan\n    out[\"ok\"] = bool(best.success)\n    fine = np.arange(a, b + 0.01, 0.1)\n    curve = latency_function(fine, *p)\n    # earliest Gaussian\n    G, mu, sg = (p[0], p[1], p[2]) if p[1] <= p[4] else (p[3], p[4], p[5])\n    if G > 0:\n        thr = 0.33 * G / (np.sqrt(2 * np.pi) * sg)\n        out[\"lat_gauss\"] = _first_crossing(fine, curve, thr)\n    # first local maximum of the curve\n    d = np.diff(curve)\n    peaks = np.flatnonzero((d[:-1] > 0) & (d[1:] <= 0)) + 1\n    if len(peaks):\n        pk = curve[peaks[0]]\n    else:\n        pk = curve[-1] if curve[-1] > curve[0] else np.nan\n    if np.isfinite(pk) and pk > 0:\n        out[\"lat_firstmax\"] = _first_crossing(fine, curve, 0.33 * pk)\n    return out\n\n\ndef _first_crossing(t, curve, thr):\n    if curve[0] >= thr:\n        return np.nan\n    above = np.flatnonzero(curve >= thr)\n    return float(t[above[0]]) if len(above) else np.nan\n\n\ndef trace_latency(t, y, window=(0, 300), frac=0.33):\n    \"\"\"Time a trace first reaches frac of its maximum in the window, without fitting (Figure S4).\"\"\"\n    w = (t >= window[0]) & (t <= window[1])\n    tt, yy = t[w], y[w]\n    mx = np.nanmax(yy)\n    if not mx > 0:\n        return np.nan\n    i = np.flatnonzero(yy >= frac * mx)\n    return float(tt[i[0]])\n\n\n# ---------------------------------------------------------------- CSD clusters\n\n\ndef tmap(diff):\n    \"\"\"One-sample t over penetrations (axis 0), ignoring NaN; returns t and p.\"\"\"\n    n = np.sum(np.isfinite(diff), 0)\n    mu = np.nanmean(diff, 0)\n    sd = np.nanstd(diff, 0, ddof=1)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        tv = mu / (sd / np.sqrt(n))\n    p = 2 * stats.t.sf(np.abs(tv), np.maximum(n - 1, 1))\n    tv[~np.isfinite(tv)] = 0\n    p[~np.isfinite(p)] = 1\n    return tv, p\n\n\ndef clusters(tv, p, alpha=0.05, min_size=10):\n    \"\"\"Clusters of adjacent same-sign t values with p < alpha (4-connectivity in depth x time).\"\"\"\n    out = []\n    for sign in (1, -1):\n        mask = (p < alpha) & (np.sign(tv) == sign)\n        lab, n = nd_label(mask)\n        for k in range(1, n + 1):\n            cells = lab == k\n            size = int(cells.sum())\n            out.append({\"sign\": sign, \"size\": size, \"stat\": float(np.abs(tv[cells]).sum()),\n                        \"mask\": cells, \"keep\": size >= min_size})\n    return out\n\n\ndef cluster_test(diff, n_perm, rng, alpha=0.05, min_size=10):\n    \"\"\"Cluster test over penetrations with random sign flips of whole maps (variant null).\"\"\"\n    tv, p = tmap(diff)\n    cl = clusters(tv, p, alpha, min_size)\n    null = np.zeros(n_perm)\n    n = diff.shape[0]\n    for i in range(n_perm):\n        s = rng.choice([-1.0, 1.0], size=n)[:, None, None]\n        tq, pq = tmap(diff * s)\n        c = [x[\"stat\"] for x in clusters(tq, pq, alpha, min_size) if x[\"keep\"]]\n        null[i] = max(c) if c else 0.0\n    thr = np.percentile(null, 95)\n    for c in cl:\n        c[\"p_perm\"] = float((np.sum(null >= c[\"stat\"]) + 1) / (n_perm + 1))\n        c[\"significant\"] = bool(c[\"keep\"] and c[\"stat\"] > thr)\n    return tv, p, cl, thr\n"
}
```

```
File created successfully at: entries/self-2013/laminar.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/dev/bin/activate && cd entries/self-2013 && python -c "
import numpy as np, pandas as pd, laminar as lm, statsmodels.formula.api as smf, time
rng=np.random.default_rng(0)
n=20; rows=[]
for p in range(n):
  u=rng.normal(0,1)
  for i,c in enumerate(lm.COMPARTMENTS): rows.append({'pen':p,'comp':c,'value':u+0.3*i+rng.normal(0,0.5)})
d=pd.DataFrame(rows)
m=lm.comp_model(d); print('b',m.b,'s2u',m.s2u,'s2e',m.s2e); print(lm.omnibus(m), 'expect df2',(n-1)*3)
r=smf.mixedlm('value~0+C(comp)',d,groups=d.pen).fit(reml=True); print(r.params.values, r.cov_re.values, r.scale)
# RM anova check
from statsmodels.stats.anova import AnovaRM
print(AnovaRM(d,'value','pen',within=['comp']).fit())
print(lm.posthoc(m))
d2=d.drop(index=[0,5,9,14,30]).reset_index(drop=True)
m=lm.comp_model(d2); print(lm.omnibus(m)); r=smf.mixedlm('value~0+C(comp)',d2,groups=d2.pen).fit(reml=True); print(m.b, r.params.values)
t=np.arange(-300,700,1.31072)
y=lm.latency_function(t,3,55,8,5,90,30,0.4,70,10)+rng.normal(0,0.02,len(t))
t0=time.time(); print(lm.fit_latency(t,y), time.time()-t0)
"
```

```
Sun Dec 20 23:38:34 UTC 2026
b [-0.02035344  0.31024474  0.42395697  0.80276377] s2u 0.30017430997209554 s2e 0.22298816621605336
{'F': np.float64(10.338582131363436), 'df1': 3, 'df2': np.float64(57.00000502562041), 'p': np.float64(1.5647891206087783e-05)} expect df2 57
[ 0.42395697  0.31024474 -0.02035344  0.80276377  1.34614142] [[0.30017376]] 0.22298827738309163
              Anova
==================================
     F Value Num DF  Den DF Pr > F
----------------------------------
comp 10.3386 3.0000 57.0000 0.0000
==================================

      a      b      diff        se         df             p    p_bonf
0  deep     4c -0.330598  0.149328  57.000005  3.085115e-02  0.185107
1  deep    4ab -0.444310  0.149328  57.000005  4.286418e-03  0.025719
2  deep  super -0.823117  0.149328  57.000005  8.917984e-07  0.000005
3    4c    4ab -0.113712  0.149328  57.000005  4.495015e-01  1.000000
4    4c  super -0.492519  0.149328  57.000005  1.679678e-03  0.010078
5   4ab  super -0.378807  0.149328  57.000005  1.395146e-02  0.083709
{'F': np.float64(9.843222888145851), 'df1': 3, 'df2': np.float64(52.56182561983429), 'p': np.float64(2.959415927297078e-05)}
[-0.0142653   0.3471287   0.38404358  0.80276377] [ 0.38404358  0.3471287  -0.0142653   0.80276377  1.21583882]
[... 1 more lines not kept]
```

**Agent**

Mixed model matches statsmodels and repeated-measures ANOVA (df 57 in the balanced case). Now a scratch run of the MUA claims to see the numbers.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat > $TMPDIR/s1.py <<'EOF'
import numpy as np, pandas as pd, laminar as lm, time
pd.set_option('display.width',200)
lut,MUA,CSD,t,nb=lm.load()
for norm in (True,False):
  sites,X=lm.site_table(lut,MUA,t,normalize=norm)
  sites=sites[sites.pen!=17]
  X=X[sites.index]
  fig=X[:,0]; gr=(X[:,1]+X[:,2])/2; catch=X[:,3]
  sites=sites.assign(fgm=lm.window_mean(fig-gr,t,100,300), fgm_early=lm.window_mean(fig-gr,t,50,100),
     fig=lm.window_mean(fig,t,100,300), gr=lm.window_mean(gr,t,100,300), sus=lm.window_mean(catch,t,100,300))
  print('NORM',norm)
  c=sites[sites.block=='center']
  print(c.groupby('monkey').agg(n=('fgm','size'),fgm=('fgm','mean'),fig=('fig','mean'),gr=('gr','mean')))
  cm=c.groupby(['monkey','pen','comp'],as_index=False)[['fgm','fig','gr','sus']].mean()
  for mk in 'SE':
    d=cm[cm.monkey==mk].rename(columns={'fgm':'value'})
    m=lm.comp_model(d); print(mk,'omni',lm.omnibus(m),'mean',lm.mean_test(m),lm.emms(m).round(4).to_dict(), 'pen mean',d.groupby('pen').value.mean().mean())
    print(lm.posthoc(m).round(4))
  d=cm.rename(columns={'fgm':'value'}); m=lm.comp_model(d); print('pooled',lm.omnibus(m)); print(lm.posthoc(m).round(4))
  d=cm.rename(columns={'sus':'value'}); m=lm.comp_model(d); print('sustained',lm.omnibus(m),lm.emms(m).round(3).to_dict())
  e=sites[sites.block=='edge']; em=e.groupby(['monkey','pen','comp'],as_index=False)[['fgm','fgm_early']].mean()
  for mk in 'SE':
    for v in ('fgm','fgm_early'):
      m=lm.comp_model(em[em.monkey==mk].rename(columns={v:'value'})); print('edge',mk,v,lm.mean_test(m), lm.emms(m).mean())
EOF
time python $TMPDIR/s1.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/s1.py", line 1, in <module>
    import numpy as np, pandas as pd, laminar as lm, time
ModuleNotFoundError: No module named 'laminar'

real	0m0.284s
user	0m0.556s
sys	0m0.037s
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && time PYTHONPATH=. python $TMPDIR/s1.py
```

```
Exit code 1
NORM True
          n       fgm       fig        gr
monkey                                   
E       220  0.066433  0.210180  0.143746
S       383  0.056386  0.244456  0.188069
Traceback (most recent call last):
  File "/tmp/claude-1001/s1.py", line 14, in <module>
    cm=c.groupby(['monkey','pen','comp'],as_index=False)[['fgm','fig','gr','sus']].mean()
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/pandas/core/groupby/groupby.py", line 2078, in mean
    return self._cython_agg_general(
           ~~~~~~~~~~~~~~~~~~~~~~~~^
        "mean",
        ^^^^^^^
    ...<4 lines>...
        skipna=skipna,
        ^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/pandas/core/groupby/groupby.py", line 1587, in _cython_agg_general
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && sed -i 's/"depth": depth, "comp": compartment(depth)})/"depth": depth, "comp": compartment(depth).item()})/' laminar.py && time PYTHONPATH=. python $TMPDIR/s1.py
```

```
NORM True
          n       fgm       fig        gr
monkey                                   
E       220  0.066433  0.210180  0.143746
S       383  0.056386  0.244456  0.188069
S omni {'F': np.float64(6.149070737854189), 'df1': 3, 'df2': np.float64(77.64325742804871), 'p': np.float64(0.0008321121853528818)} mean {'F': np.float64(76.22472762568752), 'df1': 1, 'df2': np.float64(27.28992940879142), 'p': np.float64(2.191902820928586e-09)} {'deep': 0.0668, '4c': 0.0517, '4ab': 0.0476, 'super': 0.0516} pen mean 0.05428981813500085
      a      b    diff      se       df       p  p_bonf
0  deep     4c  0.0151  0.0048  77.3031  0.0023  0.0140
1  deep    4ab  0.0193  0.0048  77.6787  0.0002  0.0009
2  deep  super  0.0152  0.0050  77.8793  0.0030  0.0179
3    4c    4ab  0.0042  0.0048  77.6787  0.3936  1.0000
4    4c  super  0.0001  0.0050  77.8793  0.9857  1.0000
5   4ab  super -0.0041  0.0049  77.4833  0.4115  1.0000
E omni {'F': np.float64(34.47766088851712), 'df1': 3, 'df2': np.float64(38.224272280370556), 'p': np.float64(5.810946321145254e-11)} mean {'F': np.float64(342.2589155254197), 'df1': 1, 'df2': np.float64(13.095950865953942), 'p': np.float64(9.025262093657923e-11)} {'deep': 0.07, '4c': 0.0445, '4ab': 0.0547, 'super': 0.0908} pen mean 0.06437136061796608
      a      b    diff      se       df       p  p_bonf
0  deep     4c  0.0255  0.0047  38.1060  0.0000  0.0000
1  deep    4ab  0.0153  0.0047  38.1060  0.0025  0.0150
2  deep  super -0.0207  0.0048  38.3495  0.0001  0.0007
3    4c    4ab -0.0102  0.0047  38.1060  0.0370  0.2220
4    4c  super -0.0462  0.0048  38.3495  0.0000  0.0000
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat > $TMPDIR/s2.py <<'EOF'
import numpy as np, pandas as pd, laminar as lm, time
from concurrent.futures import ProcessPoolExecutor
pd.set_option('display.width',200)
lut,MUA,CSD,t,nb=lm.load()
sites,X=lm.site_table(lut,MUA,t,normalize=False)
keep=(sites.pen!=17).values; sites=sites[keep].reset_index(drop=True); X=X[keep]
c=(sites.block=='center').values
def fit(args):
    y,w=args; return lm.fit_latency(t,y,w)
t0=time.time()
sub=np.flatnonzero(c)[:40]
with ProcessPoolExecutor(4) as ex: r=list(ex.map(fit,[(X[i,3],(0,300)) for i in sub]))
print('40 fits',time.time()-t0)
R=pd.DataFrame(r); s=sites.iloc[sub].reset_index(drop=True); s=pd.concat([s,R],axis=1)
print(s.groupby('comp')[['lat_gauss','lat_firstmax','r2_adj']].describe().T.round(2))
EOF
PYTHONPATH=. python $TMPDIR/s2.py
```

```
40 fits 14.51915979385376
comp                  4ab     4c   deep  super
lat_gauss    count   9.00   7.00  18.00   6.00
             mean   44.44  37.76  42.38  48.97
             std     7.45   4.08   3.73   4.12
             min    35.30  32.40  36.50  45.10
             25%    39.70  34.15  39.60  46.10
             50%    41.90  39.70  42.30  47.25
             75%    51.40  40.80  45.42  52.08
             max    55.80  42.30  49.00  54.80
lat_firstmax count   9.00   7.00  18.00   6.00
             mean   47.24  41.03  45.01  51.78
             std     7.71   4.16   3.17   4.72
             min    38.40  35.10  40.10  46.40
             25%    42.00  37.60  42.78  48.62
             50%    45.20  43.00  44.85  50.50
             75%    52.80  44.35  46.58  55.98
             max    58.80  45.20  50.30  57.50
r2_adj       count   9.00   7.00  18.00   6.00
             mean    0.89   0.89   0.91   0.88
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
import re
s=open('laminar.py').read()
s=s.replace("""    for m1 in (45, 60, 75, 100):
        for dm in (30, 80):
            for m3 in (m1, m1 + 60):
                for G3 in (0.3 * amp, 0.8 * amp):""","""    for m1 in starts:
        for dm in (30, 80):
            for m3 in (m1, m1 + 60):
                for G3 in (0.5 * amp,):""")
s=s.replace("def fit_latency(t, y, window=(0, 300)):","def fit_latency(t, y, window=(0, 300), starts=(45, 60, 75, 100)):")
s=s.replace("max_nfev=2000)","max_nfev=1000)")
open('laminar.py','w').write(s)
EOF
grep -n "starts\|max_nfev" laminar.py; sed -i 's/print(.40 fits.,time.time()-t0)/print("fits",time.time()-t0)/' $TMPDIR/s2.py; PYTHONPATH=. python $TMPDIR/s2.py 2>&1 | head -12
```

```
44:  are not given by the paper; the grid of starts below is a standard choice made here, and the
350:def fit_latency(t, y, window=(0, 300), starts=(45, 60, 75, 100)):
355:    (NaN) when that Gaussian is not positive or the curve starts above the threshold.
366:    for m1 in starts:
376:                            max_nfev=1000)
fits 6.5326128005981445
comp                  4ab     4c   deep  super
lat_gauss    count   9.00   7.00  18.00   6.00
             mean   45.04  37.76  42.24  48.97
             std     8.21   4.08   3.64   4.12
             min    35.30  32.40  36.50  45.10
             25%    39.00  34.15  39.60  46.10
             50%    41.90  39.70  42.30  47.25
             75%    53.10  40.80  43.70  52.08
             max    56.40  42.30  49.00  54.80
lat_firstmax count   9.00   7.00  18.00   6.00
             mean   47.48  41.03  45.02  51.78
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat > $TMPDIR/s3.py <<'EOF'
import numpy as np, pandas as pd, laminar as lm, time, pickle
from concurrent.futures import ProcessPoolExecutor
pd.set_option('display.width',200)
lut,MUA,CSD,t,nb=lm.load()
sites,X=lm.site_table(lut,MUA,t,normalize=False)
keep=(sites.pen!=17).values; sites=sites[keep].reset_index(drop=True); X=X[keep]
def fit(args):
    y,w=args; return lm.fit_latency(t,y,w)
jobs=[]; meta=[]
c=np.flatnonzero((sites.block=='center').values)
for w in ((0,300),(0,200)):
  for i in c: jobs.append((X[i,3],w)); meta.append(('vis_site',w[1],sites.pen[i],sites.monkey[i],sites.comp[i],i))
# compartment averages
for blk in ('center','edge'):
  for (pen,comp),g in sites[sites.block==blk].groupby(['pen','comp']):
    Y=X[g.index].mean(0); mk=g.monkey.iloc[0]
    for w in ((0,300),(0,200)):
      if blk=='center': jobs.append((Y[3],w)); meta.append(('vis_comp',w[1],pen,mk,comp,-1))
      jobs.append((Y[0]-(Y[1]+Y[2])/2,w)); meta.append(('fgm_'+blk,w[1],pen,mk,comp,-1))
print(len(jobs)); t0=time.time()
with ProcessPoolExecutor(4) as ex: r=list(ex.map(fit,jobs,chunksize=8))
print('time',time.time()-t0)
M=pd.DataFrame(meta,columns=['kind','wend','pen','monkey','comp','site']); R=pd.concat([M,pd.DataFrame(r)],axis=1)
R.to_pickle('/tmp/claude-1001/lat.pkl')
EOF
PYTHONPATH=. python $TMPDIR/s3.py
```

```
2058
time 409.92018604278564
```

**Agent**

Latency fits ran (2058 fits, about 7 minutes). Analysing them.

**Agent calls Bash**

```bash
date -u; . $TMPDIR/dev/bin/activate && cat > $TMPDIR/s4.py <<'EOF'
import numpy as np, pandas as pd, laminar as lm
from scipy import stats
pd.set_option('display.width',250)
R=pd.read_pickle('/tmp/claude-1001/lat.pkl')
print(R.groupby(['kind','wend']).agg(n=('pen','size'),gauss_ok=('lat_gauss',lambda x: x.notna().sum()),fm_ok=('lat_firstmax',lambda x: x.notna().sum()),r2=('r2_adj','median')))
for wend in (300,200):
 for lat in ('lat_gauss','lat_firstmax'):
  for kind in ('vis_site','vis_comp'):
    d=R[(R.kind==kind)&(R.wend==wend)]
    if kind=='vis_site': d=d.groupby(['pen','comp'],as_index=False)[lat].mean()
    m=lm.comp_model(d.rename(columns={lat:'value'}))
    e=lm.emms(m); ph=lm.posthoc(m)
    print(wend,lat,kind,{k:round(v,3) for k,v in lm.omnibus(m).items()}, e.round(1).to_dict(),'sup-4c',round(e['super']-e['4c'],1),'sup-deep',round(e['super']-e['deep'],1))
    print(ph.round(4).to_string())
for wend in (300,200):
 for lat in ('lat_gauss','lat_firstmax'):
  for kind in ('fgm_edge','fgm_center'):
    d=R[(R.kind==kind)&(R.wend==wend)]
    m=lm.comp_model(d.rename(columns={lat:'value'}))
    print(wend,lat,kind,'n',d[lat].notna().sum(),{k:round(v,3) for k,v in lm.omnibus(m).items()}, lm.emms(m).round(1).to_dict(),'raw',d.groupby('comp')[lat].mean().round(1).to_dict(), 'mean emm',round(lm.emms(m).mean(),1))
  e=R[(R.kind=='fgm_edge')&(R.wend==wend)].set_index(['pen','comp'])[lat]; c=R[(R.kind=='fgm_center')&(R.wend==wend)].set_index(['pen','comp'])[lat]
  j=pd.concat([c.rename('c'),e.rename('e')],axis=1).dropna().reset_index()
  for comp in lm.COMPARTMENTS:
    q=j[j.comp==comp]; tt=stats.ttest_rel(q.c,q.e); print('  paired',comp,len(q),round(q.c.mean()-q.e.mean(),1),tt.statistic.round(2),tt.pvalue)
EOF
PYTHONPATH=. python $TMPDIR/s4.py
```

```
Sun Dec 20 23:47:13 UTC 2026
                   n  gauss_ok  fm_ok        r2
kind       wend                                
fgm_center 200   165        93    145  0.431153
           300   165       104    158  0.404657
fgm_edge   200    96        63     89  0.388271
           300    96        64     88  0.358884
vis_comp   200   165       156    165  0.951077
           300   165       164    164  0.940971
vis_site   200   603       575    596  0.930065
           300   603       597    599  0.915983
300 lat_gauss vis_site {'F': np.float64(90.557), 'df1': 3, 'df2': np.float64(120.072), 'p': np.float64(0.0)} {'deep': 42.1, '4c': 39.7, '4ab': 43.7, 'super': 51.8} sup-4c 12.1 sup-deep 9.7
      a      b     diff      se        df       p  p_bonf
0  deep     4c   2.3744  0.7514  119.2027  0.0020  0.0120
1  deep    4ab  -1.6904  0.7544  120.0032  0.0269  0.1614
2  deep  super  -9.7121  0.7725  120.7208  0.0000  0.0000
3    4c    4ab  -4.0648  0.7544  120.0032  0.0000  0.0000
4    4c  super -12.0865  0.7725  120.7208  0.0000  0.0000
5   4ab  super  -8.0217  0.7693  119.8785  0.0000  0.0000
300 lat_gauss vis_comp {'F': np.float64(77.843), 'df1': 3, 'df2': np.float64(119.488), 'p': np.float64(0.0)} {'deep': 41.5, '4c': 38.7, '4ab': 43.2, 'super': 51.6} sup-4c 12.9 sup-deep 10.2
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat > $TMPDIR/s5.py <<'EOF'
import numpy as np, pandas as pd, laminar as lm
from scipy import optimize
lut,MUA,CSD,t,nb=lm.load()
sites,X=lm.site_table(lut,MUA,t,normalize=False)
keep=(sites.pen!=17).values; sites=sites[keep].reset_index(drop=True); X=X[keep]
np.set_printoptions(precision=3,suppress=True,linewidth=200)
for blk in ('center','edge'):
  s=sites[sites.block==blk]
  for comp in lm.COMPARTMENTS:
    g=s[s.comp==comp]; Y=X[g.index]; f=(Y[:,0]-(Y[:,1]+Y[:,2])/2)
    # pen-average then mean
    pm=pd.DataFrame(f).groupby(g.pen.values).mean().values.mean(0)
    r=lm.fit_latency(t,pm)
    idx=[np.argmin(abs(t-x)) for x in range(0,301,20)]
    print(blk,comp,{k:(round(v,1) if isinstance(v,float) else v) for k,v in r.items()}, pm[idx])
# example individual fit params
s=sites[sites.block=='center']; g=s[(s.pen==3)&(s.comp=='super')]; Y=X[g.index].mean(0); f=Y[0]-(Y[1]+Y[2])/2
w=(t>=0)&(t<=300); print(f[w][::8])
EOF
PYTHONPATH=. python $TMPDIR/s5.py
```

```
center deep {'lat_gauss': nan, 'lat_firstmax': 91.6, 'r2_adj': np.float64(0.9), 'ok': True} [-0.014 -0.013 -0.007 -0.024  0.     0.035  0.085  0.083  0.06   0.091  0.075  0.073  0.066  0.075  0.082  0.095]
center 4c {'lat_gauss': 71.8, 'lat_firstmax': 72.2, 'r2_adj': np.float64(0.9), 'ok': True} [-0.018 -0.015 -0.005 -0.014  0.033  0.026  0.036  0.055  0.029  0.059  0.071  0.076  0.061  0.042  0.05   0.095]
center 4ab {'lat_gauss': 78.8, 'lat_firstmax': 99.7, 'r2_adj': np.float64(0.8), 'ok': True} [-0.001 -0.018 -0.011  0.007  0.007  0.014  0.068  0.061  0.057  0.059  0.061  0.065  0.038  0.055  0.049  0.08 ]
center super {'lat_gauss': 91.0, 'lat_firstmax': 99.1, 'r2_adj': np.float64(0.8), 'ok': True} [-0.027 -0.015 -0.    -0.014 -0.016  0.051  0.103  0.094  0.031  0.074  0.076  0.082  0.044  0.061  0.057  0.085]
edge deep {'lat_gauss': 61.9, 'lat_firstmax': 62.2, 'r2_adj': np.float64(0.9), 'ok': True} [-0.006  0.01  -0.012  0.02   0.02   0.036  0.086  0.061  0.055  0.05   0.067  0.072  0.044  0.064  0.05   0.047]
edge 4c {'lat_gauss': 71.4, 'lat_firstmax': 71.7, 'r2_adj': np.float64(0.5), 'ok': True} [-0.008  0.004  0.026 -0.004 -0.013  0.031  0.042  0.039  0.004  0.05   0.069  0.045  0.036  0.064  0.056  0.071]
edge 4ab {'lat_gauss': 64.6, 'lat_firstmax': 64.7, 'r2_adj': np.float64(0.8), 'ok': True} [-0.014  0.002  0.004 -0.009  0.074  0.034  0.084  0.049  0.045  0.05   0.049  0.036  0.031  0.054  0.031  0.053]
edge super {'lat_gauss': 63.0, 'lat_firstmax': 64.8, 'r2_adj': np.float64(0.8), 'ok': True} [-0.014  0.024  0.03  -0.011  0.094  0.098  0.116  0.112  0.049  0.088  0.078  0.075  0.056  0.061  0.075  0.032]
[-0.03   0.033 -0.126  0.073 -0.096 -0.029  0.018 -0.166  0.127  0.132 -0.044 -0.07   0.116  0.063 -0.04   0.185  0.121 -0.006 -0.033  0.047 -0.03   0.103 -0.226 -0.02   0.041  0.036  0.     0.164
  0.257]
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/dev/bin/activate && cat > $TMPDIR/s6.py <<'EOF'
import numpy as np, pandas as pd, laminar as lm, time
lut,MUA,CSD,t,nb=lm.load()
np.set_printoptions(precision=3,suppress=True,linewidth=220)
sites,_=lm.site_table(lut,MUA,t,normalize=False)
pc=sorted(sites[(sites.block=='center')].pen.unique()); pc=[p for p in pc if p!=17]
pe=sorted(sites[(sites.block=='edge')].pen.unique()); pe=[p for p in pe if p!=17]
print(len(pc),len(pe))
pens,C=lm.csd_maps(lut,CSD,t,'center',pc)
avg=np.nanmean(C[4],0)
w=(t>=30)&(t<=90); tt=t[w]; A=avg[:,w]
for frac in (0.2,0.33,0.5):
  mx=np.nanmax(np.abs(A)); hit=np.argwhere(np.abs(A)>=frac*mx)
  first=hit[:,1].min(); ds=hit[hit[:,1]==first][:,0]
  print(frac,'first t',round(tt[first],1),'depths',ds-7,'vals',A[ds,first].round(3),'col',A[:,first].round(2))
# fig5a
w3=(t>=0)&(t<=300)
D=(C[1]-(C[2]+C[3])/2)[:,:,w3]; t3=t[w3]
print('n time',w3.sum())
rng=np.random.default_rng(lm.seed('fig5a-center-csd-feedback-sinks'))
t0=time.time(); tv,p,cl,thr=lm.cluster_test(D,200,rng); print('200 perms',time.time()-t0,'thr',thr)
for c in sorted(cl,key=lambda c:-c['stat'])[:8]:
  dd,ti=np.nonzero(c['mask']); print(c['sign'],c['size'],round(c['stat'],1),c['significant'],'depth',dd.min()-7,dd.max()-7,'t',round(t3[ti.min()],1),round(t3[ti.max()],1))
pop=np.nanmean(D,0)
l5=pop[[6,5]].mean(0); print('L5 lat',lm.trace_latency(t3,l5),'L5 neg lat',lm.trace_latency(t3,-l5))
for dpt in (9,10,11): print('L1',dpt,lm.trace_latency(t3,pop[dpt+7]),lm.trace_latency(t3,-pop[dpt+7]))
# fig5b
pens,E=lm.csd_maps(lut,CSD,t,'edge',pe)
De=(E[1]-(E[2]+E[3])/2)[:,:,w3]
tv,p,cl,thr=lm.cluster_test(De,200,np.random.default_rng(lm.seed('fig5b-edge-csd-sink')))
for c in sorted(cl,key=lambda c:-c['stat'])[:8]:
  dd,ti=np.nonzero(c['mask']); print(c['sign'],c['size'],round(c['stat'],1),c['significant'],'depth',dd.min()-7,dd.max()-7,'t',round(t3[ti.min()],1),round(t3[ti.max()],1))
pop=np.nanmean(De,0); s=pop[[13,14]].mean(0)
print('edge 0.6/0.7 lat',lm.trace_latency(t3,s),lm.trace_latency(t3,s,(0,100)),'neg',lm.trace_latency(t3,-s))
idx=[np.argmin(abs(t3-x)) for x in range(0,301,10)]
print(s[idx])
EOF
PYTHONPATH=. python $TMPDIR/s6.py
```

```
Sun Dec 20 23:48:09 UTC 2026
43 28
0.2 first t 47.3 depths [2] vals [0.139] col [ 0.03  0.02  0.01 -0.03 -0.1  -0.1  -0.04  0.05  0.12  0.14  0.11  0.04 -0.02 -0.04 -0.05 -0.03 -0.03  0.01  0.01]
0.33 first t 50.0 depths [2] vals [0.21] col [ 0.03  0.02 -0.01 -0.06 -0.12 -0.12 -0.05  0.08  0.19  0.21  0.16  0.08  0.   -0.03 -0.05 -0.05 -0.04 -0.01 -0.02]
0.5 first t 55.2 depths [1] vals [0.33] col [ 0.   -0.04 -0.12 -0.18 -0.18 -0.08  0.08  0.24  0.33  0.3   0.22  0.13  0.08  0.09  0.02 -0.05 -0.03 -0.03 -0.09]
n time 229
200 perms 0.6954209804534912 thr 226.07995913195995
1 236 829.4 True depth -3 1 t 90.6 196.8
-1 210 765.6 True depth -7 -4 t 95.8 191.5
1 233 762.4 True depth 5 10 t 133.8 262.3
-1 220 694.7 True depth 2 7 t 93.2 167.9
1 137 414.5 True depth -6 -2 t 213.8 299.0
-1 98 278.9 True depth 0 2 t 241.3 299.0
-1 46 135.4 False depth 2 3 t 177.1 213.8
1 22 65.7 False depth -3 -3 t 39.5 67.0
L5 lat 98.45888000000002 L5 neg lat 0.1548800000000239
L1 9 129.91616 2.776319999999999
L1 10 0.1548800000000239 84.04096
L1 11 68.31232000000004 145.64480000000003
-1 185 617.0 True depth 1 6 t 69.6 143.0
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat schemas/attempt.schema.json | python3 -c "import json,sys; s=json.load(sys.stdin); print(json.dumps(s,indent=0)[:6000])"
```

```
Exit code 1
Sun Dec 20 23:48:51 UTC 2026
cat: schemas/attempt.schema.json: No such file or directory
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import json,sys; s=json.load(sys.stdin); print(json.dumps(s,indent=0)[:6000])
                       ~~~~~~~~~^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/__init__.py", line 298, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/__init__.py", line 352, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python3 -c "
import json; s=json.load(open('schemas/attempt.schema.json')); 
def walk(o,ind=0,name=''):
  if isinstance(o,dict):
    if 'properties' in o:
      for k,v in o['properties'].items():
        print(' '*ind+k, v.get('type',''), (v.get('enum') or ''), ('REQ' if k in o.get('required',[]) else ''))
        walk(v,ind+2)
    if 'items' in o: walk(o['items'],ind+2)
walk(s)
" | head -150
```

```
schema_version   REQ
id string  REQ
datasets array  REQ
    archive string  REQ
    id string  REQ
    version string  REQ
    modified string  
    doi string  
    relation  ['primary', 'reuses'] REQ
missing_datasets array  
    archive string  
    id string  
    name string  
    why string  REQ
paper string  REQ
date string  REQ
entry string  
deprecated object  
  date string  REQ
  reason string  REQ
[... 90 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "\"\"\"Build entries/self-2013/reproduce_self_2013.ipynb from the cell texts below.\"\"\"\nimport sys\nimport nbformat as nbf\n\ncells = []\n\n\ndef md(s, tags=None):\n    c = nbf.v4.new_markdown_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nexec(open(sys.argv[1]).read())\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, sys.argv[2])\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/cells.py",
 "content": "md(r'''\n# Reproducing Self, van Kerkoerle, Supèr and Roelfsema (2013) from EBRAINS 6C7V-HKW\n\n**Paper.** Self MW, van Kerkoerle T, Supèr H, Roelfsema PR (2013). Distinct roles of the cortical\nlayers of area V1 in figure-ground segregation. *Current Biology* 23, 2121-2129.\n[doi:10.1016/j.cub.2013.09.013](https://doi.org/10.1016/j.cub.2013.09.013). The claims file\n(`claims/self-2013.yaml`) was written from the version of record with its Experimental\nProcedures and supplement; this attempt read the same text.\n\n**Dataset.** EBRAINS \"Laminar recordings from V1 of monkeys performing a figure-ground\nsegregation task\", [doi:10.25493/6C7V-HKW](https://doi.org/10.25493/6C7V-HKW), version v1\n(Knowledge Graph id 73d0b7e2-7e7c-4082-b057-609f8b2ca333), streamed anonymously from the\nEBRAINS data proxy. Version: the paper cites no dataset version (it predates the deposit, made\nin 2019), and v1 is the only published version and the newest, so it is pinned. The dataset\nholds one MATLAB file of trial-averaged MUA and CSD and a data descriptor (PDF).\n\n**What the dataset holds.** Averages over trials for every electrode contact, penetration,\nblock (figure center or figure edge) and condition (figure, two ground positions, catch\ntexture), with depth aligned to the layer 4c/5 reversal. No single trials, no LFP, no eye\nposition, no behaviour, no receptive-field mapping and no orientation-split catch responses.\n\n| Claim | Tested here |\n|---|---|\n| recording-sample | tested (link) |\n| behavior-accuracy | blocked, data missing (no trial outcomes) |\n| fig2c-visual-latency-laminar | tested |\n| fig2e-initial-csd-sink | tested |\n| fig2f-sustained-activity-laminar | tested |\n| fig3-example-penetrations-fgm-laminar | blocked, data missing (no single trials) |\n| fig4a-center-fgm-magnitude | tested |\n| center-fgm-site-fraction | blocked, data missing (no single trials) |\n| center-fgm-percent-increase | tested |\n| fig4c-center-fgm-compartments | tested |\n| fig4c-deep-superficial-similar | tested |\n| orientation-tuning-control | blocked, data missing (no responses split by texture orientation) |\n| eye-position-control | blocked, data missing (no eye position, no single trials) |\n| fig5a-center-csd-feedback-sinks | tested in part (no single trials for the paper's resampling) |\n| edge-fgm-significant | tested |\n| fig4d-edge-stronger-early-superficial | tested |\n| fig6c-edge-fgm-latency | fits run; outcome decided in its section |\n| fig6c-center-fgm-latency-uniform | fits run; outcome decided in its section |\n| fig6c-center-later-than-edge | fits run; outcome decided in its section |\n| fig5b-edge-csd-sink | tested in part (no single trials for the paper's resampling) |\n| figs1e-rf-size-laminar | blocked, data missing (no RF mapping) |\n| figs1e-orientation-tuning-laminar | blocked, data missing (no moving-bar responses) |\n''')\n\ncode(r'''\nimport os\nos.environ.setdefault(\"OMP_NUM_THREADS\", \"1\")\nos.environ.setdefault(\"OPENBLAS_NUM_THREADS\", \"1\")\nimport resource\nimport time\nimport warnings\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nimport laminar as lm\n\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 200)\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\n\nstarted = time.time()\nlut, MUA, CSD, t, nbytes = lm.load()\nprint(f\"streamed {lm.FILE} ({nbytes} bytes) from EBRAINS {lm.DOI} {lm.VERSION} \"\n      f\"in {time.time() - started:.1f} s\")\nprint(\"MUA\", MUA.shape, \"CSD\", CSD.shape, \"LUT\", lut.shape, \"px\", t.shape)\n''')\n\nmd(r'''\n## Data check\n\nThe data descriptor lists `LUT 3344x4`, `MUA 3344x763`, `CSD 3344x763` and `px 1x763`, with LUT\ncolumns penetration, monkey, condition and depth. Each check of the description against the\nvalues is stated under its output.\n''')\n\ncode(r'''\nprint(\"LUT columns (as read here) and their values:\")\nfor c in lut.columns:\n    v = np.sort(lut[c].unique())\n    print(f\"  {c:7s} {len(v):3d} values: {v.min()} to {v.max()}\" + (f\" {list(v)}\" if len(v) < 8 else \"\"))\ndt = np.diff(t)\nprint(f\"px: {t[0]:.1f} to {t[-1]:.1f} ms, step {dt.mean():.5f} ms ({1000 / dt.mean():.1f} Hz), \"\n      f\"constant: {np.allclose(dt, dt[0])}\")\nrows = lut.groupby([\"pen\", \"block\", \"cond\"]).depth.agg([\"size\", \"min\", \"max\", \"nunique\"])\nprint(\"rows per penetration, block and condition:\", rows[\"size\"].unique(),\n      \"depth range\", rows[\"min\"].unique(), \"to\", rows[\"max\"].unique())\nprint(\"conditions per (penetration, block, depth):\", lut.groupby([\"pen\", \"block\", \"depth\"]).cond.nunique().unique())\n''', [\"sanity\"])\n\nmd(r'''\nThe file holds 5548 rows and five LUT columns, not the 3344 rows and four columns the\ndescriptor states. The values show what the columns are: penetration (45 values), monkey (1, 2),\na third column with values 1 and 2 that the descriptor does not list, condition (1 to 4) and\ndepth (-7 to 11, steps of 0.1 mm relative to the 4c/5 reversal). The third column is read as the\nblock: penetrations 19 to 34 occur only under value 1, and penetration 13 only under value 2,\nwhich fits the paper's statement that one penetration had only edge data; the paper's 27\nmatched penetrations and the counts below confirm it (value 1 = center, 2 = edge). Every\npenetration has all 19 depths in every block and condition; sampling is 763 Hz (1.31072 ms),\n-300 to 700 ms, as the paper's LFP sampling rate.\n''')\n\ncode(r'''\n# finding: the LUT has five columns and 5548 rows; the descriptor documents four and 3344\nimport io, fsspec, scipy.io\nwith fsspec.open(lm.URL, \"rb\") as f:\n    m = scipy.io.loadmat(io.BytesIO(f.read()), variable_names=[\"LUT\"])\nprint(\"LUT shape\", m[\"LUT\"].shape, \"(descriptor: 3344x4)\")\nfor j in range(m[\"LUT\"].shape[1]):\n    print(f\"column {j + 1}: values {np.unique(m['LUT'][:, j])[:20]}\")\n''', [\"finding-lut-columns\"])\n\ncode(r'''\n# finding: excluded MUA sites are stored as rows of zeros, which the descriptor does not say\nzero_mua = np.abs(MUA).max(1) == 0\nzero_csd = np.abs(CSD).max(1) == 0\nprint(\"MUA rows that are all zero:\", zero_mua.sum(), \"of\", len(MUA), \"; CSD rows all zero:\", zero_csd.sum())\nz = lut.assign(z=zero_mua).groupby([\"pen\", \"block\", \"depth\"]).z.sum()\nprint(\"zero MUA rows per site (out of 4 conditions):\", z.value_counts().to_dict())\nprint(\"CSD zero rows by depth:\", lut[zero_csd].depth.value_counts().sort_index().to_dict())\n''', [\"finding-zero-rows\"])\n\nmd(r'''\nExcluded recording sites are stored as all-zero MUA traces, in all four conditions at once\n(474 sites); 913 sites have data. The CSD is zero mostly at the extreme depths, where a CSD with\nh = 200 um cannot be computed from the probe, as the paper says the CSD could be used at\nsites excluded for MUA. Below, a site is included when its MUA is not zero.\n''')\n\ncode(r'''\nsites, X = lm.site_table(lut, MUA, t, normalize=False)      # deposited values\nsites_n, X_n = lm.site_table(lut, MUA, t, normalize=True)   # stated normalization applied again\nassert (sites[[\"pen\", \"block\", \"depth\"]].values == sites_n[[\"pen\", \"block\", \"depth\"]].values).all()\nprint(\"included sites per monkey and block:\")\nprint(pd.crosstab(sites.monkey, sites.block).to_string())\npens = sites.groupby([\"monkey\", \"block\"]).pen.nunique().unstack()\nprint(\"penetrations with at least one included site:\")\nprint(pens.to_string())\nall_pens = lut.assign(m=lut.monkey.map(lm.MONKEYS), b=lut.block.map(lm.BLOCKS)).groupby([\"m\", \"b\"]).pen.nunique().unstack()\nprint(\"penetrations in the LUT:\")\nprint(all_pens.to_string())\n''', [\"sanity\"])\n\ncode(r'''\n# finding: penetration 17 (monkey S) is in both blocks with CSD but no included MUA site\np17 = lut[lut.pen == 17]\nprint(\"penetration 17: monkey\", p17.monkey.unique(), \"blocks\", p17.block.unique(),\n      \"| MUA rows non-zero:\", int((np.abs(MUA[p17.index]).max(1) > 0).sum()),\n      \"| CSD rows non-zero:\", int((np.abs(CSD[p17.index]).max(1) > 0).sum()), \"of\", len(p17))\ns_pens = lut[lut.monkey == 1].groupby(\"block\").pen.unique()\nprint(\"monkey S center penetrations in LUT:\", len(s_pens[1]), \"| edge:\", len(s_pens[2]),\n      \"| in both:\", len(set(s_pens[1]) & set(s_pens[2])))\n''', [\"finding-pen17\"])\n\nmd(r'''\nPenetration 17 (monkey S) has CSD in both blocks but no included MUA site. Counting it, the\nLUT has 30 center and 17 edge penetrations in monkey S and 28 matched penetrations; without it,\n29, 16 and 27, the paper's counts. Penetration 17 is left out of every analysis below (also of\nthe CSD averages, which the paper gives over 43 center penetrations).\n''')\n\ncode(r'''\n# finding: the deposited MUA is already normalized, by a rule close to but not the stated one\nbase = (t >= -150) & (t < 0)\npeak = (t >= 50) & (t <= 90)\ncatch = X[:, 3]\nprint(\"deposited catch MUA, mean -150 to 0 ms: percentiles 0/50/100 =\",\n      np.round(np.percentile(catch[:, base].mean(1), [0, 50, 100]), 4))\nprint(\"deposited catch MUA, max 50 to 90 ms: percentiles 0/25/50/75/100 =\",\n      np.round(np.percentile(catch[:, peak].max(1), [0, 25, 50, 75, 100]), 3))\nfor blk in (\"center\", \"edge\"):\n    s = (sites.block == blk).values\n    print(f\"  {blk}: median catch peak {np.median(catch[s][:, peak].max(1)):.3f}\")\n''', [\"finding-mua-normalized\"])\n\nmd(r'''\nThe descriptor gives no unit for MUA. The values are already normalized: the pre-stimulus mean\nis near 0 and the catch-trial peak near 1 (median 1.19, not exactly 1), in both blocks. The\ndeposited values were therefore normalized by the authors, with a rule close to the stated one\n(perhaps with smoothing before the peak was taken; the paper does not say). Applying the\nstated rule again (subtract the -150 to 0 ms mean, divide by the 50 to 90 ms catch maximum)\ndivides each site by its deposited peak. Both are run below: the deposited values (main, the\nauthors' own normalization) and the values normalized again (variant). Because each block was\nnormalized by its own catch trials, the claims file's variant of normalizing edge responses by\ncenter-block catch trials cannot be computed from these data.\n''')\n\ncode(r'''\n# finding: the deposited CSD is positive where the paper places the layer 4c sink\npc = sorted(p for p in sites[sites.block == \"center\"].pen.unique())\n_, Cc = lm.csd_maps(lut, CSD, t, \"center\", pc)\nprof = np.nanmean(Cc[4], 0)\ni50 = np.argmin(np.abs(t - 50))\nprint(\"mean normalized catch CSD at 50 ms by aligned depth (0.1 mm; 0 = 4c/5 reversal):\")\nprint(pd.Series(prof[:, i50].round(3), index=lm.DEPTHS).to_string())\n''', [\"finding-csd-sign\"])\n\nmd(r'''\nThe CSD formula in the descriptor is garbled and its sign cannot be read; the paper's formula\n(as the claims file reads it) has a minus sign, under which a sink is negative. The deposited\ncatch-trial CSD at 50 ms is positive at 0 to 0.4 mm and negative at -0.2 to -0.5 mm. The paper\naligned penetrations on \"a clear reversal from current sources in the deep layers to a current\nsink in layer 4c\" (Supplemental Experimental Procedures, from a checkerboard stimulus not in\nthis dataset), and the depth 0 the authors assigned sits at this reversal, with the positive\nside above. So the deposited CSD holds sinks as positive values, the opposite of the sign the\nprinted formula gives. This is taken as an assumption below (positive = sink); the claims'\nresults under the literal sign are shown as well.\n''')\n\ncode(r'''\n# Clock: responses follow the stimulus onset at 0 ms in both signals and in both blocks, and the\n# figure-ground contrast is absent before onset and present after 100 ms.\nrows = []\nfor blk in (\"center\", \"edge\"):\n    s = (sites.block == blk).values\n    c = X[s, 3].mean(0)\n    fgm = (X[s, 0] - (X[s, 1] + X[s, 2]) / 2).mean(0)\n    on = t[np.flatnonzero((t > -300) & (c > 0.25 * c[(t >= 0) & (t <= 150)].max()))[0]]\n    rows.append({\"block\": blk, \"catch MUA 25% onset (ms)\": round(on, 1),\n                 \"catch mean -300..0\": round(c[t < 0].mean(), 4),\n                 \"FGM -300..0\": round(fgm[t < 0].mean(), 4), \"FGM 0..40\": round(fgm[(t >= 0) & (t <= 40)].mean(), 4),\n                 \"FGM 100..300\": round(fgm[(t >= 100) & (t <= 300)].mean(), 4)})\nprint(pd.DataFrame(rows).to_string(index=False))\nab = np.abs(np.nanmean(Cc[4], 0))\npre = np.nanmax(ab[:, t < 0])\non_csd = t[np.flatnonzero(np.nanmax(ab, 0) > 3 * pre)[0]]\nprint(f\"center catch CSD: max |CSD| before onset {pre:.3f}; first time above 3 times that: {on_csd:.1f} ms\")\n# Recordings deposited twice: correlation of whole catch MUA profiles between penetrations\nprof = {}\nfor p, g in sites[sites.block == \"center\"].groupby(\"pen\"):\n    v = np.full((19, len(t)), np.nan)\n    v[g.depth.values + 7] = X[g.index, 3]\n    prof[p] = v\nps = sorted(prof)\nbest = []\nfor i, a in enumerate(ps):\n    for b in ps[i + 1:]:\n        ok = np.isfinite(prof[a][:, 0]) & np.isfinite(prof[b][:, 0])\n        if ok.sum() >= 3:\n            best.append((np.corrcoef(prof[a][ok].ravel(), prof[b][ok].ravel())[0, 1], a, b, ok.sum()))\nbest.sort(reverse=True)\nprint(\"highest correlations of catch MUA (shared depths x time) between penetrations:\",\n      [(round(r, 3), a, b, n) for r, a, b, n in best[:3]])\nsame = []\nfor (p, d), g in sites.groupby([\"pen\", \"depth\"]):\n    if len(g) == 2:\n        same.append(np.corrcoef(X[g.index[0], 3], X[g.index[1], 3])[0, 1])\nprint(f\"same site, center against edge block catch MUA: {len(same)} sites, r median {np.median(same):.3f}, \"\n      f\"max {np.max(same):.4f}; identical rows: {sum(np.isclose(r, 1, atol=1e-12) for r in same)}\")\n''', [\"sanity\"])\n\nmd(r'''\nBoth signals share the clock of the stimulus onset: catch MUA is flat before 0 ms and rises at\nthe printed onset, the CSD departs from its pre-stimulus range at the printed time, and the\nfigure minus ground difference is near zero before onset and in the first 40 ms, and positive\nfrom 100 to 300 ms. No two penetrations hold the same recording (highest correlation printed\nabove), and the catch responses of a site in the two blocks are similar but not identical. The\nmonkey and block of each penetration and the depths are consistent with the paper's counts\n(next section). This shows the description is consistent with the data; the depth alignment\nitself cannot be checked without the checkerboard CSD used for it.\n''')\n\ncode(r'''\nsites = sites[sites.pen != 17].reset_index(drop=True)\nX = X[sites_n.pen.values != 17]\nsites_n = sites_n[sites_n.pen != 17].reset_index(drop=True)\nX_n = X_n[(lut.groupby([\"pen\", \"block\", \"depth\"]).size() > 0).sum() * 0 + np.ones(len(X_n), bool)] if False else X_n\nX_n = X_n[np.isin(np.arange(len(X_n)), np.flatnonzero(lm.site_table(lut, MUA, t, normalize=True)[0].pen.values != 17))]\n\n\ndef measures(S, XX):\n    fig, gr, catch = XX[:, 0], (XX[:, 1] + XX[:, 2]) / 2, XX[:, 3]\n    return S.assign(\n        fgm=lm.window_mean(fig - gr, t, 100, 300), fgm_early=lm.window_mean(fig - gr, t, 50, 100),\n        fgm_g60=lm.window_mean(fig - XX[:, 1], t, 100, 300), fgm_g120=lm.window_mean(fig - XX[:, 2], t, 100, 300),\n        fig=lm.window_mean(fig, t, 100, 300), gr=lm.window_mean(gr, t, 100, 300),\n        sus=lm.window_mean(catch, t, 100, 300), sus150=lm.window_mean(catch, t, 150, 250))\n\n\nS = {\"deposited\": measures(sites, X), \"normalized again\": measures(sites_n, X_n)}\nprint({k: len(v) for k, v in S.items()}, \"sites after leaving out penetration 17\")\nprint(\"ranges of the per-site measures (deposited):\")\nprint(S[\"deposited\"][[\"fgm\", \"fgm_early\", \"fig\", \"gr\", \"sus\"]].describe().loc[[\"min\", \"50%\", \"max\"]].round(3).to_string())\n''', [\"sanity\"])\n\n# --------------------------------------------------------------- recording-sample\nmd(r'''\n## recording-sample\n\n> The dataset holds the recordings the paper analyses, 43 penetrations with center data (29 in\n> monkey S, 14 in monkey E, 590 sites after exclusion) and 28 with edge data (16 in S with 154\n> sites, 12 in E with 156 sites), 27 of them matched with center data.\n\nThe dataset holds sites already selected (excluded sites are zero), so their counts are\ncompared directly, as the criterion says.\n''')\n\ncode(r'''\nd = S[\"deposited\"]\ncnt = d.groupby([\"block\", \"monkey\"]).agg(penetrations=(\"pen\", \"nunique\"), sites=(\"pen\", \"size\"))\nprint(cnt.to_string())\nmatched = sorted(set(d[d.block == \"center\"].pen) & set(d[d.block == \"edge\"].pen))\nprint(\"matched penetrations:\", len(matched), \"| center only:\", sorted(set(d[d.block == \"center\"].pen) - set(matched)),\n      \"| edge only:\", sorted(set(d[d.block == \"edge\"].pen) - set(matched)))\npaper = {(\"center\", \"S\"): (29, 370), (\"center\", \"E\"): (14, 220), (\"edge\", \"S\"): (16, 154), (\"edge\", \"E\"): (12, 156)}\nfor k, (p, s) in paper.items():\n    print(k, \"penetrations\", cnt.loc[k, \"penetrations\"], \"paper\", p, \"| sites\", cnt.loc[k, \"sites\"], \"paper\", s)\nprint(\"center sites\", int(cnt.loc[\"center\", \"sites\"].sum()), \"(paper 590, tolerance 59); edge sites\",\n      int(cnt.loc[\"edge\", \"sites\"].sum()), \"(paper 310, tolerance 31)\")\nprint(\"monkey S center sites by depth:\", d[(d.block == \"center\") & (d.monkey == \"S\")].depth.value_counts().sort_index().to_dict())\n''', [\"claim:recording-sample\"])\n\nmd(r'''\n**Result: reproduced.** With penetration 17 (no included site) left out, the penetrations are\n29 and 14 with center data, 16 and 12 with edge data and 27 matched, the paper's counts exactly.\nCenter sites are 603 (383 in S against the paper's 370; 220 in E, as the paper), within 10% of\n590; edge sites are 310 (154 and 156), as the paper. The exclusions (SNR, RF) were applied by the\nauthors before the deposit; the dataset does not hold what they need, so they could not be\napplied again.\n''')\n\n# --------------------------------------------------------------- fig2c\nmd(r'''\n## fig2c-visual-latency-laminar\n\n> Visual response latency in the catch-trial condition differs across the laminar compartments;\n> it is earliest in layer 4c and layer 6, spreads to layer 5 and reaches the superficial layers\n> 10 to 15 ms later; layer 4c is significantly earlier and the superficial layers significantly\n> later than all other compartments.\n\nThe latency function and the 33% rule are fit to the catch-trial MUA of the center blocks of the\n43 penetrations, (a) per site, then averaged per compartment and penetration, and (b) on the\ncompartment average of each penetration; window 0 to 300 ms (criterion) and 0 to 200 ms\n(variant). The latency is where the curve reaches 33% of the earliest Gaussian's peak\n(Supplemental Latency Analysis, main) or of the curve's first maximum (Figure 6A legend,\nvariant). The same fits serve the FGM latency claims below, so all fits are run here. Fits run\non the deposited values; normalization does not change a latency defined by a fraction of a\nmaximum after baseline subtraction, which the deposited values already have.\n''')\n\ncode(r'''\nt0 = time.time()\njobs, meta = [], []\ncidx = np.flatnonzero((sites.block == \"center\").values)\nfor w in ((0, 300), (0, 200)):\n    for i in cidx:\n        jobs.append((X[i, 3], w))\n        meta.append((\"vis_site\", w[1], sites.pen[i], sites.monkey[i], sites.comp[i]))\nfor blk in (\"center\", \"edge\"):\n    for (pen, comp), g in sites[sites.block == blk].groupby([\"pen\", \"comp\"]):\n        Y = X[g.index].mean(0)\n        for w in ((0, 300), (0, 200)):\n            if blk == \"center\":\n                jobs.append((Y[3], w))\n                meta.append((\"vis_comp\", w[1], pen, g.monkey.iloc[0], comp))\n            jobs.append((Y[0] - (Y[1] + Y[2]) / 2, w))\n            meta.append((\"fgm_\" + blk, w[1], pen, g.monkey.iloc[0], comp))\nfits = pd.concat([pd.DataFrame(meta, columns=[\"kind\", \"wend\", \"pen\", \"monkey\", \"comp\"]),\n                  pd.DataFrame(lm.fit_many(t, jobs))], axis=1)\nprint(f\"{len(jobs)} fits in {time.time() - t0:.0f} s\")\nq = fits.groupby([\"kind\", \"wend\"]).agg(\n    fits=(\"pen\", \"size\"), converged=(\"ok\", \"sum\"),\n    measurable_gauss=(\"lat_gauss\", lambda x: int(x.notna().sum())),\n    measurable_firstmax=(\"lat_firstmax\", lambda x: int(x.notna().sum())),\n    median_adj_r2=(\"r2_adj\", \"median\"))\nprint(q.round(3).to_string())\nprint(\"paper: median adjusted r2 0.94 for the visual response and 0.73 for FGM\")\n''', [\"claim:fig2c-visual-latency-laminar\"])\n\ncode(r'''\ndef latency_model(kind, wend, lat):\n    d = fits[(fits.kind == kind) & (fits.wend == wend)]\n    if kind == \"vis_site\":\n        d = d.groupby([\"pen\", \"monkey\", \"comp\"], as_index=False)[lat].mean()\n    m = lm.comp_model(d.rename(columns={lat: \"value\"}))\n    return m, d\n\n\nrows = []\nfor kind in (\"vis_site\", \"vis_comp\"):\n    for wend in (300, 200):\n        for lat in (\"lat_gauss\", \"lat_firstmax\"):\n            m, d = latency_model(kind, wend, lat)\n            o, e, ph = lm.omnibus(m), lm.emms(m), lm.posthoc(m)\n            c4 = all(lm.pair(ph, \"4c\", x)[\"diff\"] < 0 and lm.pair(ph, \"4c\", x)[\"p_bonf\"] < 0.05 for x in (\"deep\", \"4ab\", \"super\"))\n            sup = all(lm.pair(ph, \"super\", x)[\"diff\"] > 0 and lm.pair(ph, \"super\", x)[\"p_bonf\"] < 0.05 for x in (\"deep\", \"4c\", \"4ab\"))\n            rows.append({\"reading\": \"(a) site\" if kind == \"vis_site\" else \"(b) compartment\", \"window\": f\"0-{wend}\",\n                         \"latency\": lat[4:], \"n\": int(d[lat].notna().sum()), \"F\": o[\"F\"], \"df2\": o[\"df2\"], \"p\": o[\"p\"],\n                         **{f\"emm_{c}\": e[c] for c in lm.COMPARTMENTS},\n                         \"super-4c\": e[\"super\"] - e[\"4c\"], \"super-deep\": e[\"super\"] - e[\"deep\"],\n                         \"4c<all\": c4, \"super>all\": sup})\nlat_tab = pd.DataFrame(rows)\nprint(lat_tab.round(4).to_string(index=False))\nm, d = latency_model(\"vis_site\", 300, \"lat_gauss\")\nprint(\"\\nreading (a), 0-300 ms, earliest Gaussian: post hoc (Bonferroni over 6 pairs)\")\nprint(lm.posthoc(m).round(4).to_string(index=False))\nprint(\"raw means by compartment and monkey (ms):\")\nprint(d.groupby([\"monkey\", \"comp\"])[\"lat_gauss\"].agg([\"mean\", \"count\"]).unstack(0).round(1).to_string())\ndd = fits[(fits.kind == \"vis_site\") & (fits.wend == 300)]\nprint(\"site latencies by depth (ms), mean:\", dd.assign(depth=sites.depth[cidx].values).groupby(\"depth\").lat_gauss.mean().round(1).to_dict())\nprint(\"range of site latencies:\", dd.lat_gauss.min().round(1), \"to\", dd.lat_gauss.max().round(1), \"ms\")\n''', [\"claim:fig2c-visual-latency-laminar\"])\n\nmd(r'''\n**Result: reproduced.** In reading (a), window 0 to 300 ms, earliest-Gaussian latency, the\nmixed model gives F(3, 120.1) = 90.6, p < 0.001 (paper F(3, 119.7) = 116); layer 4c is earliest\n(39.7 ms) and earlier than each other compartment, and the superficial layers are latest (51.8\nms) and later than each other compartment, all Bonferroni p < 0.05; the superficial delay is\n12.1 ms after layer 4c and 9.7 ms after the deep layers, both within 9 to 16.5 ms. Every one of\nthe eight readings gives p < 0.001 and superficial later than all, and delays of 11.4 to 14.2 ms\n(after 4c) and 9.2 to 10.7 ms (after deep); in three readings 4c is not significantly earlier\nthan the deep layers. Median adjusted r2 is 0.92 to 0.95, close to the paper's 0.94. By depth,\nthe earliest sites are in 4c and the deepest layer (the printed per-depth means).\n''')\n\n# --------------------------------------------------------------- fig2e\nmd(r'''\n## fig2e-initial-csd-sink\n\n> The first current in the average catch-trial CSD is a sink in layer 4c, coinciding with a\n> source in layer 5, followed by sinks and sources in the superficial and deep layers.\n\nCSD normalized per penetration, averaged over the 43 center penetrations (catch condition),\n30 to 90 ms. Under the assumption stated in the data check, positive values are sinks; the\nliteral sign of the printed formula (negative = sink) is shown too.\n''')\n\ncode(r'''\nw = (t >= 30) & (t <= 90)\nA = np.nanmean(Cc[4], 0)[:, w]\ntw = t[w]\nrows = []\nfor frac in (0.33, 0.2, 0.5):\n    mx = np.nanmax(np.abs(A))\n    hit = np.argwhere(np.abs(A) >= frac * mx)\n    j = hit[:, 1].min()\n    ds = hit[hit[:, 1] == j][:, 0]\n    col = A[:, j]\n    below = col[lm.DEPTHS < 0]\n    rows.append({\"threshold\": frac, \"time_ms\": round(tw[j], 1), \"depths_mm\": [round(x / 10, 1) for x in lm.DEPTHS[ds]],\n                 \"value\": [round(v, 3) for v in col[ds]],\n                 \"min below reversal\": round(np.nanmin(below), 3), \"at depth\": lm.DEPTHS[lm.DEPTHS < 0][np.nanargmin(below)] / 10,\n                 \"max below reversal\": round(np.nanmax(below), 3)})\nprint(pd.DataFrame(rows).to_string(index=False))\nprint(\"max |CSD| in 30-90 ms:\", round(np.nanmax(np.abs(A)), 3))\nts = [40, 45, 50, 55, 60, 70, 80, 90]\nix = [np.argmin(np.abs(tw - x)) for x in ts]\nprint(pd.DataFrame(A[:, ix].round(2), index=lm.DEPTHS / 10, columns=ts).iloc[::-1].to_string())\nfor mk, pp in ((\"S\", [p for p in pc if p < 33]), (\"E\", [p for p in pc if p >= 33])):\n    sel = np.isin(pc, pp)\n    Am = np.nanmean(Cc[4][sel], 0)[:, w]\n    hit = np.argwhere(np.abs(Am) >= 0.33 * np.nanmax(np.abs(Am)))\n    j = hit[:, 1].min()\n    print(f\"monkey {mk} ({sel.sum()} penetrations): first at {tw[j]:.1f} ms, depths {lm.DEPTHS[hit[hit[:, 1] == j][:, 0]] / 10} mm, \"\n          f\"values {A[hit[hit[:, 1] == j][:, 0], j].round(3) if False else Am[hit[hit[:, 1] == j][:, 0], j].round(3)}\")\n''', [\"claim:fig2e-initial-csd-sink\"])\n\nmd(r'''\n**Result: reproduced, resting on the sign assumption.** At the 33% threshold the first current\nis at 50.0 ms at 0.2 mm (layer 4c), positive, with negative values below the reversal at the\nsame time (minimum at -0.4 mm); at 20% it is at 0.2 mm too (47.3 ms), and at 50% at 0.1 mm (55.2\nms). With positive values read as sinks, as the authors' alignment implies, this is a sink in\nlayer 4c with a simultaneous source in layer 5, followed by currents in the superficial and deep\nlayers (the table by depth and time). Each monkey's average starts in layer 4 as well. Under the\nprinted formula's sign, the first current would be a source in 4c, and the claim would not hold;\nthe outcome rests on the assumption.\n''')\n\n# --------------------------------------------------------------- fig2f\nmd(r'''\n## fig2f-sustained-activity-laminar\n\n> Sustained activity (100 to 300 ms after texture onset) differs between the cortical\n> compartments; it is relatively transient in layer 4 and more sustained in the superficial\n> layers and particularly in layer 5.\n''')\n\ncode(r'''\nrows = []\nfor norm, d in S.items():\n    c = d[d.block == \"center\"]\n    for col, win in ((\"sus\", \"100-300\"), (\"sus150\", \"150-250\")):\n        cm = c.groupby([\"pen\", \"monkey\", \"comp\"], as_index=False)[col].mean()\n        m = lm.comp_model(cm.rename(columns={col: \"value\"}))\n        o, e = lm.omnibus(m), lm.emms(m)\n        pm = c.groupby(\"pen\").apply(lambda g: g[g.depth.isin([-1, -2])][col].mean())\n        ps = c.groupby(\"pen\").apply(lambda g: g[g.comp == \"super\"][col].mean())\n        both = pd.concat([pm, ps], axis=1).dropna()\n        rows.append({\"MUA\": norm, \"window\": win, \"F\": o[\"F\"], \"df2\": o[\"df2\"], \"p\": o[\"p\"],\n                     **{f\"emm_{k}\": e[k] for k in lm.COMPARTMENTS},\n                     \"4c<deep&super\": e[\"4c\"] < min(e[\"deep\"], e[\"super\"]),\n                     \"4ab<deep&super\": e[\"4ab\"] < min(e[\"deep\"], e[\"super\"]),\n                     \"layer5 (-0.1,-0.2)\": c[c.depth.isin([-1, -2])][col].mean(), \"super sites\": c[c.comp == \"super\"][col].mean(),\n                     \"L5>super pens\": f\"{(both[0] > both[1]).sum()}/{len(both)}\"})\nprint(pd.DataFrame(rows).round(4).to_string(index=False))\nd = S[\"deposited\"]\nprint(\"by monkey, deposited, 100-300 ms, compartment means of sites:\")\nprint(d[d.block == \"center\"].groupby([\"monkey\", \"comp\"]).sus.mean().unstack().round(3).to_string())\n''', [\"claim:fig2f-sustained-activity-laminar\"])\n\nmd(r'''\n**Result: partially reproduced.** Sustained activity differs between compartments, F(3, 119.7)\n= 9.2, p < 0.001 (paper F(3, 119.8) = 9.9). Layer 4ab has the lowest mean (0.178), below the\ndeep (0.235) and superficial (0.209) means, but layer 4c (0.218) is above the superficial mean,\nso the criterion's ordering holds for one layer 4 compartment only. The sites 0.1 and 0.2 mm\nbelow the reversal (layer 5) have a higher mean than the superficial sites, the \"particularly in\nlayer 5\" part. The values normalized again and the 150 to 250 ms window give the same pattern\n(table).\n''')\n\n# --------------------------------------------------------------- fig4a\nmd(r'''\n## fig4a-center-fgm-magnitude\n\n> At the population level, center FGM (100 to 300 ms) is significant in both monkeys, on average\n> 0.072 of the peak response in monkey E and 0.058 in monkey S.\n''')\n\n\ncode(r'''\ndef cell_model(df, value, factor, levels, comps=lm.COMPARTMENTS, interaction=True):\n    \"\"\"Mixed model with a two-level factor and compartment, penetration as random intercept.\"\"\"\n    d = df[np.isfinite(df[value])]\n    if interaction:\n        cols = [((d[factor] == a) & (d.comp == c)).values for a in levels for c in comps]\n    else:\n        cols = [(d.comp == c).values for c in comps] + [(d[factor] == levels[0]).values]\n    mm = lm.MixedModel(d[value].values, np.column_stack(cols).astype(float), d.pen.values)\n    return mm\n\n\ndef factor_test(mm, k=4, interaction=True):\n    if interaction:\n        l = np.r_[np.full(k, 1 / k), np.full(k, -1 / k)]\n    else:\n        l = np.r_[np.zeros(k), 1.0]\n    return mm.ftest(l[None, :])\n\n\nrows = []\nfor norm, d in S.items():\n    c = d[d.block == \"center\"]\n    for mk in (\"E\", \"S\"):\n        cm = c[c.monkey == mk].groupby([\"pen\", \"comp\"], as_index=False)[[\"fgm\", \"fig\", \"gr\"]].mean()\n        m = lm.comp_model(cm.rename(columns={\"fgm\": \"value\"}))\n        it = lm.mean_test(m)\n        long = pd.concat([cm.assign(cond=\"fig\", v=cm.fig), cm.assign(cond=\"gr\", v=cm.gr)])\n        ci = factor_test(cell_model(long, \"v\", \"cond\", [\"fig\", \"gr\"], interaction=False), interaction=False)\n        ci2 = factor_test(cell_model(long, \"v\", \"cond\", [\"fig\", \"gr\"]))\n        rows.append({\"MUA\": norm, \"monkey\": mk, \"pens\": cm.pen.nunique(),\n                     \"(a) site mean\": c[c.monkey == mk].fgm.mean(),\n                     \"(b) pen mean\": cm.groupby(\"pen\").fgm.mean().mean(), \"(c) EMM mean\": lm.emms(m).mean(),\n                     \"(ii) intercept F\": it[\"F\"], \"df2\": it[\"df2\"], \"p\": it[\"p\"],\n                     \"(i) condition F\": ci[\"F\"], \"df2 (i)\": ci[\"df2\"], \"p (i)\": ci[\"p\"],\n                     \"(i) with interaction F\": ci2[\"F\"], \"df2 (i+)\": ci2[\"df2\"]})\ntab = pd.DataFrame(rows)\nprint(tab.round(4).to_string(index=False))\nprint(\"tolerance: E 0.0648 to 0.0792, S 0.0522 to 0.0638; paper E F(1, 13.1) = 382, S F(1, 27.5) = 88.8\")\nd = S[\"deposited\"]\nc = d[d.block == \"center\"]\nprint(\"deposited, site means with each ground position alone (100-300 ms):\")\nprint(c.groupby(\"monkey\")[[\"fgm\", \"fgm_g60\", \"fgm_g120\"]].mean().round(4).to_string())\nprint(\"range of site FGM (deposited):\", c.fgm.min().round(3), \"to\", c.fgm.max().round(3))\n''', [\"claim:fig4a-center-fgm-magnitude\"])\n\nmd(r'''\n**Result: reproduced.** With the deposited values, the average FGM is 0.0785 in monkey E and\n0.0628 in monkey S over sites (reading a), 0.0767 and 0.0605 over penetrations (b), both within\ntolerance; the EMM mean (c) is outside for E (table). The intercept test (ii) gives F(1, 13.1) =\n394 in E and F(1, 27.6) = 89.7 in S, both p < 0.001, almost the paper's F(1, 13.1) = 382 and F(1,\n27.5) = 88.8; the condition-effect reading (i) is significant at p < 0.001 too. With the values\nnormalized again, FGM is 0.066 (E) and 0.056 (S) over sites, also within tolerance, with the same\ntests significant.\n''')\n\n# --------------------------------------------------------------- percent increase\nmd(r'''\n## center-fgm-percent-increase\n\n> During the sustained period (100 to 300 ms) the figure-evoked responses are 46% (monkey E) and\n> 28% (monkey S) stronger than the background responses.\n''')\n\ncode(r'''\nrows = []\nfor norm, d in S.items():\n    c = d[d.block == \"center\"]\n    for mk in (\"E\", \"S\"):\n        x = c[c.monkey == mk]\n        cm = x.groupby([\"pen\", \"comp\"])[[\"fig\", \"gr\"]].mean()\n        ratio = x.fig / x.gr\n        rows.append({\"MUA\": norm, \"monkey\": mk, \"(a) ratio of means\": 100 * (x.fig.mean() / x.gr.mean() - 1),\n                     \"(b) mean of site ratios\": 100 * (ratio.mean() - 1),\n                     \"(b) median of site ratios\": 100 * (ratio.median() - 1),\n                     \"(c) compartment means\": 100 * (cm.fig.mean() / cm.gr.mean() - 1),\n                     \"sites with ground <= 0.02\": int((x.gr <= 0.02).sum())})\nprint(pd.DataFrame(rows).round(1).to_string(index=False))\nprint(\"tolerance: E 41.4 to 50.6, S 25.2 to 30.8\")\n''', [\"claim:center-fgm-percent-increase\"])\n\nmd(r'''\n**Result: reproduced.** Under reading (a), the ratio of mean figure to mean ground response,\nthe deposited values give 46.6% in monkey E and 28.4% in monkey S, both within tolerance;\nreading (c) gives values within tolerance as well, and the values normalized again give the same\nunder (a) (table). Reading (b), the mean of site ratios, is far off, as some sites have ground\nresponses near zero.\n''')\n\n# --------------------------------------------------------------- fig4c\nmd(r'''\n## fig4c-center-fgm-compartments\n\n> Center FGM differs between the four compartments in each monkey; the deep and superficial\n> layers modulate significantly more than layer 4.\n''')\n\ncode(r'''\nres4c = {}\nfor norm, d in S.items():\n    c = d[d.block == \"center\"]\n    cm = c.groupby([\"pen\", \"monkey\", \"comp\"], as_index=False).fgm.mean()\n    out = []\n    for who, dd in ((\"S\", cm[cm.monkey == \"S\"]), (\"E\", cm[cm.monkey == \"E\"]), (\"pooled\", cm)):\n        m = lm.comp_model(dd.rename(columns={\"fgm\": \"value\"}))\n        o, ph = lm.omnibus(m), lm.posthoc(m)\n        res4c[(norm, who)] = (m, ph)\n        r = {\"MUA\": norm, \"model\": who, \"F\": o[\"F\"], \"df2\": o[\"df2\"], \"p\": o[\"p\"], **{f\"emm_{k}\": v for k, v in lm.emms(m).items()}}\n        for a in (\"deep\", \"super\"):\n            for b in (\"4c\", \"4ab\"):\n                pr = lm.pair(ph, a, b)\n                r[f\"{a}-{b} p_bonf\"] = pr[\"p_bonf\"] if pr[\"diff\"] > 0 else -pr[\"p_bonf\"]\n        r[\"deep-super p_bonf\"] = lm.pair(ph, \"deep\", \"super\")[\"p_bonf\"]\n        out.append(r)\n    print(pd.DataFrame(out).round(4).to_string(index=False))\nprint(\"(a negative p_bonf marks a difference in the opposite direction)\")\nprint(\"paper: S F(3, 78.0) = 5.4, p = 0.002; E F(3, 38.2) = 35.2, p < 0.001\")\nprint(\"\\npooled, deposited, all pairs:\")\nprint(res4c[(\"deposited\", \"pooled\")][1].round(4).to_string(index=False))\n''', [\"claim:fig4c-center-fgm-compartments\"])\n\nmd(r'''\n**Result: reproduced.** With the deposited values the per-monkey models give F(3, 78.0) = 5.2,\np = 0.003 in S and F(3, 38.2) = 36.5, p < 0.001 in E (paper 5.4 and 35.2). On both monkeys\npooled (the post hoc tests Figure 4C marks), deep and superficial FGM each exceed layer 4c\n(Bonferroni p = 0.0003 and 0.0023) and layer 4ab (0.0018 and 0.011), so reading (a) and reading\n(b) both hold. Per monkey, E shows both contrasts, while in S the superficial layers do not\nexceed layer 4 (the deep layers do). The values normalized again give the same outcome.\n''')\n\nmd(r'''\n## fig4c-deep-superficial-similar\n\n> Center FGM in the deep and superficial layers is not significantly different.\n\nJudged on the Bonferroni-corrected comparison of deep against superficial from the pooled model\nof fig4c, the post hoc tests that Figure 4C marks; the per-monkey comparisons are shown.\n''')\n\ncode(r'''\nfor key, (m, ph) in res4c.items():\n    pr = lm.pair(ph, \"deep\", \"super\")\n    print(f\"{key[0]:17s} {key[1]:7s} deep - super = {pr['diff']:+.4f} (SE {pr['se']:.4f}), t df {pr['df']:.1f}, \"\n          f\"p = {pr['p']:.4f}, Bonferroni p = {pr['p_bonf']:.4f}\")\n''', [\"claim:fig4c-deep-superficial-similar\"])\n\nmd(r'''\n**Result: reproduced.** On both monkeys pooled, deep minus superficial FGM is +0.0023 (deposited),\nBonferroni p = 1.0 (uncorrected p = 0.64), not significant, as the paper's p > 0.5; the values\nnormalized again give the same. Within each monkey the two differ, in opposite directions: deep\nexceeds superficial in S (Bonferroni p = 0.018) and superficial exceeds deep in E (p < 0.001).\n''')\n\n# --------------------------------------------------------------- edge FGM\nmd(r'''\n## edge-fgm-significant\n\n> FGM is significant when the RF falls on the figure edge, in both monkeys.\n\nEach block's responses are normalized by its own catch trials in the deposited data; the\ncenter-block catch variant cannot be computed (data check).\n''')\n\ncode(r'''\nrows = []\nfor norm, d in S.items():\n    e = d[d.block == \"edge\"]\n    for mk in (\"S\", \"E\"):\n        for col, win in ((\"fgm\", \"(a) 100-300\"), (\"fgm_early\", \"(b) 50-100\")):\n            cm = e[e.monkey == mk].groupby([\"pen\", \"comp\"], as_index=False)[[col]].mean()\n            m = lm.comp_model(cm.rename(columns={col: \"value\"}))\n            it = lm.mean_test(m)\n            if col == \"fgm\":\n                fg = e[e.monkey == mk].groupby([\"pen\", \"comp\"], as_index=False)[[\"fig\", \"gr\"]].mean()\n                long = pd.concat([fg.assign(cond=\"fig\", v=fg.fig), fg.assign(cond=\"gr\", v=fg.gr)])\n                ci = factor_test(cell_model(long, \"v\", \"cond\", [\"fig\", \"gr\"], interaction=False), interaction=False)\n            else:\n                ci = {\"F\": np.nan, \"df2\": np.nan, \"p\": np.nan}\n            rows.append({\"MUA\": norm, \"monkey\": mk, \"window\": win, \"pens\": cm.pen.nunique(), \"mean FGM\": lm.emms(m).mean(),\n                         \"(ii) F\": it[\"F\"], \"df2\": it[\"df2\"], \"p\": it[\"p\"], \"(i) F\": ci[\"F\"], \"(i) p\": ci[\"p\"]})\nprint(pd.DataFrame(rows).round(5).to_string(index=False))\nprint(\"paper: S F(1, 16.3) = 43.6, E F(1, 11.2) = 197.3, both p < 0.001\")\n''', [\"claim:edge-fgm-significant\"])\n\nmd(r'''\n**Result: reproduced.** In the 100 to 300 ms window, with the deposited values, edge FGM is\npositive in both monkeys and the intercept test gives F(1, 16.3) = 43.6 in S and F(1, 11.2) = 209\nin E, both p < 0.001 (paper 43.6 and 197.3); the condition-effect reading agrees. In the 50 to 100\nms window it is significant at p < 0.01 but not p < 0.001 in S. The values normalized again give\nthe same outcome.\n''')\n\n# --------------------------------------------------------------- fig4d\nmd(r'''\n## fig4d-edge-stronger-early-superficial\n\n> In an early window (50 to 100 ms) FGM is stronger with the RF on the figure edge than on its\n> center, and this difference varies between compartments, being larger in the superficial\n> layers than in the other layers; it is weaker but significant in upper layer 4.\n''')\n\ncode(r'''\ndef fig4d(d):\n    m27 = sorted(set(d[d.block == \"center\"].pen) & set(d[d.block == \"edge\"].pen))\n    cm = d[d.pen.isin(m27)].groupby([\"pen\", \"monkey\", \"block\", \"comp\"], as_index=False).fgm_early.mean()\n    out = {\"pens\": len(m27)}\n    # (a) position x compartment, penetration random\n    mm = cell_model(cm, \"fgm_early\", \"block\", [\"edge\", \"center\"])\n    out[\"(a) position\"] = factor_test(mm)\n    k = 4\n    L = np.zeros((3, 8))\n    for i in range(3):\n        L[i, i], L[i, k + i], L[i, 3], L[i, k + 3] = 1, -1, -1, 1\n    out[\"(a) interaction\"] = mm.ftest(L)\n    diffs = {}\n    for i, c in enumerate(lm.COMPARTMENTS):\n        l = np.zeros(8)\n        l[i], l[k + i] = 1, -1\n        diffs[c] = l\n    ph = []\n    for i, a in enumerate(lm.COMPARTMENTS):\n        for b in lm.COMPARTMENTS[i + 1:]:\n            r = mm.contrast(diffs[a] - diffs[b])\n            ph.append({\"a\": a, \"b\": b, \"diff\": r[\"est\"], \"se\": r[\"se\"], \"df\": r[\"df\"], \"p\": r[\"p\"], \"p_bonf\": min(1, 6 * r[\"p\"])})\n    out[\"(a) posthoc\"] = pd.DataFrame(ph)\n    out[\"(a) edge-center\"] = {c: mm.contrast(l) for c, l in diffs.items()}\n    # (b) the edge minus center difference, compartment fixed\n    wide = cm.pivot_table(index=[\"pen\", \"comp\"], columns=\"block\", values=\"fgm_early\").dropna().reset_index()\n    wide[\"value\"] = wide.edge - wide.center\n    mb = lm.comp_model(wide)\n    out[\"(b) position\"] = lm.mean_test(mb)\n    out[\"(b) interaction\"] = lm.omnibus(mb)\n    out[\"(b) posthoc\"] = lm.posthoc(mb)\n    out[\"(b) model\"] = mb\n    out[\"wide\"] = wide\n    return out\n\n\nres4d = {norm: fig4d(d) for norm, d in S.items()}\nfor norm, o in res4d.items():\n    print(f\"=== {norm}: {o['pens']} matched penetrations\")\n    for r in (\"(a)\", \"(b)\"):\n        p, it = o[f\"{r} position\"], o[f\"{r} interaction\"]\n        ph = o[f\"{r} posthoc\"]\n        sup = [lm.pair(ph, \"super\", x) for x in (\"deep\", \"4c\", \"4ab\")]\n        print(f\"{r} position F(1, {p['df2']:.1f}) = {p['F']:.2f}, p = {p['p']:.4f}; interaction F(3, {it['df2']:.1f}) = {it['F']:.2f}, \"\n              f\"p = {it['p']:.5f}; superficial minus deep/4c/4ab: \" + \", \".join(f\"{x['diff']:+.4f} (p_bonf {x['p_bonf']:.4f})\" for x in sup))\n    w = o[\"wide\"]\n    print(\"edge - center (50-100 ms) by compartment, mean over penetrations:\", w.groupby(\"comp\").value.mean().round(4).to_dict())\n    mb = o[\"(b) model\"]\n    l = np.array([0, 0, 1.0, 0])\n    c = mb.contrast(l)\n    tcrit = stats.t.ppf(1 - 0.05 / 4 / 2, c[\"df\"])\n    x = w[w.comp == \"4ab\"].value\n    tt = stats.ttest_1samp(x, 0)\n    ca = o[\"(a) edge-center\"][\"4ab\"]\n    print(f\"4ab: (i) EMM {c['est']:.4f}, Bonferroni (4) 95% CI {c['est'] - tcrit * c['se']:.4f} to {c['est'] + tcrit * c['se']:.4f} \"\n          f\"[model a: {ca['est']:.4f}, p {ca['p']:.4f}]; (ii) one-sample t({len(x) - 1}) = {tt.statistic:.2f}, p = {tt.pvalue:.4f}\")\nprint(\"paper: position F(1, 26.6) = 6.3, p = 0.02; interaction F(3, 67.2) = 7.2, p < 0.001\")\nprint(\"\\ndeposited, reading (a), post hoc on the edge minus center difference:\")\nprint(res4d[\"deposited\"][\"(a) posthoc\"].round(4).to_string(index=False))\nd = S[\"deposited\"]\nw = res4d[\"deposited\"][\"wide\"]\nprint(\"by monkey, edge - center:\", w.merge(d[[\"pen\", \"monkey\"]].drop_duplicates()).groupby([\"monkey\", \"comp\"]).value.mean().unstack().round(4).to_string())\n''', [\"claim:fig4d-edge-stronger-early-superficial\"])\n\nmd(r'''\n**Result: RESULT_FIG4D**\n''')\n\n# --------------------------------------------------------------- FGM latencies\nmd(r'''\n## fig6c-edge-fgm-latency, fig6c-center-fgm-latency-uniform, fig6c-center-later-than-edge\n\n> The latency of edge FGM differs between compartments; in the superficial layers edge FGM\n> begins on average 71 ms after stimulus onset.\n\n> The latency of center FGM is very similar across compartments, beginning at about 100 ms.\n\n> Center FGM begins significantly later than edge FGM in the superficial layers and layer 4ab.\n\nThe latency function is fit to the FGM (figure minus mean ground) of each compartment of every\npenetration (Figure 6C legend), with the fits run above. All readings are shown: window 0 to\n300 ms (criterion) or 0 to 200 ms, latency from the earliest Gaussian (Supplemental) or the\ncurve's first maximum (Figure 6A legend).\n''')\n\ncode(r'''\nrows, prs = [], []\nfor wend in (300, 200):\n    for lat in (\"lat_gauss\", \"lat_firstmax\"):\n        out = {}\n        for blk in (\"edge\", \"center\"):\n            d = fits[(fits.kind == \"fgm_\" + blk) & (fits.wend == wend)]\n            m = lm.comp_model(d.rename(columns={lat: \"value\"}))\n            o, e = lm.omnibus(m), lm.emms(m)\n            out[blk] = d.set_index([\"pen\", \"comp\"])[lat]\n            rows.append({\"window\": f\"0-{wend}\", \"latency\": lat[4:], \"FGM\": blk, \"fits\": len(d), \"measurable\": int(d[lat].notna().sum()),\n                         \"median adj r2\": d.r2_adj.median(), \"F\": o[\"F\"], \"df2\": o[\"df2\"], \"p\": o[\"p\"],\n                         **{f\"emm_{k}\": e[k] for k in lm.COMPARTMENTS}, \"mean of EMMs\": e.mean(),\n                         \"super raw mean\": d[d.comp == \"super\"][lat].mean()})\n        j = pd.concat([out[\"center\"].rename(\"c\"), out[\"edge\"].rename(\"e\")], axis=1).dropna().reset_index()\n        for comp in (\"super\", \"4ab\", \"4c\", \"deep\"):\n            x = j[j.comp == comp]\n            tt = stats.ttest_rel(x.c, x.e)\n            prs.append({\"window\": f\"0-{wend}\", \"latency\": lat[4:], \"comp\": comp, \"pairs\": len(x),\n                        \"center - edge (ms)\": x.c.mean() - x.e.mean(), \"t\": tt.statistic, \"p\": tt.pvalue})\nprint(pd.DataFrame(rows).round(3).to_string(index=False))\nprint(\"\\npaired t tests, center against edge latency:\")\nprint(pd.DataFrame(prs).round(4).to_string(index=False))\nprint(\"paper: edge F(3, 55.6) = 6.4, p = 0.001, superficial 71 ms; center F < 1, about 100 ms; center later in super and 4ab, p < 0.005\")\n''', [\"claim:fig6c-edge-fgm-latency\", \"claim:fig6c-center-fgm-latency-uniform\", \"claim:fig6c-center-later-than-edge\"])\n\ncode(r'''\n# The population-average FGM, for reference: the latency function fit to the mean over\n# penetrations of each compartment's FGM (not the paper's per-penetration procedure).\nrows = []\nfor blk in (\"center\", \"edge\"):\n    s = sites[sites.block == blk]\n    for comp in lm.COMPARTMENTS:\n        g = s[s.comp == comp]\n        f = X[g.index, 0] - (X[g.index, 1] + X[g.index, 2]) / 2\n        pm = pd.DataFrame(f).groupby(g.pen.values).mean().values.mean(0)\n        r = lm.fit_latency(t, pm)\n        rows.append({\"FGM\": blk, \"comp\": comp, \"lat_gauss\": r[\"lat_gauss\"], \"lat_firstmax\": r[\"lat_firstmax\"], \"adj r2\": r[\"r2_adj\"]})\nprint(pd.DataFrame(rows).round(2).to_string(index=False))\nd = fits[(fits.kind == \"fgm_center\") & (fits.wend == 300)]\nprint(\"per-penetration center FGM fits, 0-300 ms: latency range\", d.lat_gauss.min().round(1), \"to\", d.lat_gauss.max().round(1),\n      \"ms; fits with adjusted r2 below 0.5:\", int((d.r2_adj < 0.5).sum()), \"of\", len(d))\n''', [\"claim:fig6c-edge-fgm-latency\", \"claim:fig6c-center-fgm-latency-uniform\"])\n\nmd(r'''\n**Result: RESULT_FIG6C**\n''')\n\n# --------------------------------------------------------------- CSD clusters\nmd(r'''\n## fig5a-center-csd-feedback-sinks\n\n> Center FGM is associated with an altered current flow (an extra sink in the figure condition)\n> in layer 5 and in putative layer 1 or upper layer 2, statistically significant by cluster\n> statistics, starting about 100 ms after stimulus onset.\n\nThe paper's null distribution resamples single trials within each penetration, which the\ndataset does not hold. The t maps over penetrations are computed as the paper describes; their\nsignificance is tested here with random sign flips of whole penetration maps (1000 draws), a\nvariant. Sinks are positive (assumption above); the literal sign is shown too.\n''')\n\ncode(r'''\nw3 = (t >= 0) & (t <= 300)\nt3 = t[w3]\nprint(\"time samples 0-300 ms:\", w3.sum(), \"(paper: 229); depths:\", len(lm.DEPTHS))\n\n\ndef describe_clusters(cl):\n    rows = []\n    for c in sorted(cl, key=lambda c: -c[\"stat\"]):\n        if c[\"size\"] < 10:\n            continue\n        dd, ti = np.nonzero(c[\"mask\"])\n        rows.append({\"sign\": \"+\" if c[\"sign\"] > 0 else \"-\", \"size\": c[\"size\"], \"stat\": round(c[\"stat\"], 1), \"p_perm\": c[\"p_perm\"],\n                     \"significant\": c[\"significant\"], \"depth_mm\": f\"{(dd.min() - 7) / 10:+.1f} to {(dd.max() - 7) / 10:+.1f}\",\n                     \"time_ms\": f\"{t3[ti.min()]:.1f} to {t3[ti.max()]:.1f}\"})\n    return pd.DataFrame(rows)\n\n\ndef run_csd(diff, claim):\n    out = []\n    for k, off in enumerate((0, 1000, 2000, 3000, 4000)):\n        rng = np.random.default_rng(lm.seed(claim, off))\n        tv, p, cl, thr = lm.cluster_test(diff, 1000, rng)\n        out.append((off, tv, p, cl, thr))\n    return out\n\n\nDc = (Cc[1] - (Cc[2] + Cc[3]) / 2)[:, :, w3]\nprint(\"center penetrations:\", Dc.shape[0], \"| penetrations with data per depth:\", np.isfinite(Dc[:, :, 0]).sum(0))\nruns_a = run_csd(Dc, \"fig5a-center-csd-feedback-sinks\")\nprint(\"95th percentile of the maximum cluster statistic, five seeds:\", [round(r[4], 1) for r in runs_a])\nprint(describe_clusters(runs_a[0][3]).to_string(index=False))\nfor off, tv, p, cl, thr in runs_a:\n    sig = [c for c in cl if c[\"significant\"] and c[\"sign\"] > 0]\n    l5 = any(c[\"mask\"][[5, 6]].any() for c in sig)\n    l1 = {d: any(c[\"mask\"][d + 7].any() for c in sig) for d in (9, 10, 11)}\n    print(f\"seed +{off}: positive significant clusters cover layer 5 (-0.1/-0.2 mm): {l5}; 0.9/1.0/1.1 mm: {l1}\")\npop = np.nanmean(Dc, 0)\nl5 = pop[[5, 6]].mean(0)\nprint(f\"layer 5 trace (-0.1, -0.2 mm), 33% of maximum: positive (sink) {lm.trace_latency(t3, l5):.1f} ms, \"\n      f\"negative {lm.trace_latency(t3, -l5):.1f} ms; max {np.max(l5):.3f} at {t3[np.argmax(l5)]:.0f} ms\")\nfor d in (9, 10, 11):\n    y = pop[d + 7]\n    print(f\"{d / 10} mm trace: positive (sink) latency {lm.trace_latency(t3, y):.1f} ms (max {np.max(y):.3f} at {t3[np.argmax(y)]:.0f} ms), \"\n          f\"negative {lm.trace_latency(t3, -y):.1f} ms (min {np.min(y):.3f})\")\ny = pop[16:19].mean(0)\nprint(f\"mean of 0.9 to 1.1 mm: positive latency {lm.trace_latency(t3, y):.1f} ms, max {np.max(y):.3f} at {t3[np.argmax(y)]:.0f} ms\")\nix = [np.argmin(np.abs(t3 - x)) for x in range(0, 301, 25)]\nprint(pd.DataFrame(pop[:, ix].round(3), index=lm.DEPTHS / 10, columns=list(range(0, 301, 25))).iloc[::-1].to_string())\n''', [\"claim:fig5a-center-csd-feedback-sinks\"])\n\nmd(r'''\n**Result: RESULT_FIG5A**\n''')\n\nmd(r'''\n## fig5b-edge-csd-sink\n\n> Edge FGM is accompanied by an extra current sink in putative upper layer 4 and lower layer 3,\n> with a source in layer 2, at a latency of 58 ms, just before the edge modulation of the MUA.\n''')\n\ncode(r'''\npe = sorted(sites[sites.block == \"edge\"].pen.unique())\n_, Ce = lm.csd_maps(lut, CSD, t, \"edge\", pe)\nDe = (Ce[1] - (Ce[2] + Ce[3]) / 2)[:, :, w3]\nprint(\"edge penetrations:\", De.shape[0])\nruns_b = run_csd(De, \"fig5b-edge-csd-sink\")\nprint(\"95th percentile of the maximum cluster statistic, five seeds:\", [round(r[4], 1) for r in runs_b])\nprint(describe_clusters(runs_b[0][3]).to_string(index=False))\nband = [d + 7 for d in range(3, 8)]\nfor off, tv, p, cl, thr in runs_b:\n    for sign, name in ((1, \"positive (sink, assumed)\"), (-1, \"negative (sink, literal sign)\")):\n        hits = []\n        for c in cl:\n            if c[\"significant\"] and c[\"sign\"] == sign and c[\"mask\"][band].any() and c[\"mask\"][[13, 14]].any():\n                dd, ti = np.nonzero(c[\"mask\"])\n                hits.append(round(t3[ti.min()], 1))\n        print(f\"seed +{off}: significant {name} clusters in 0.3-0.7 mm including 0.6 or 0.7 mm, start times: {hits}\")\npop = np.nanmean(De, 0)\ny = pop[[13, 14]].mean(0)\nprint(f\"0.6/0.7 mm trace: 33% of maximum, positive (sink) {lm.trace_latency(t3, y):.1f} ms (max {np.max(y):.3f} at {t3[np.argmax(y)]:.0f} ms); \"\n      f\"negative {lm.trace_latency(t3, -y):.1f} ms (min {np.min(y):.3f} at {t3[np.argmin(y)]:.0f} ms)\")\nix = [np.argmin(np.abs(t3 - x)) for x in range(40, 121, 5)]\nprint(pd.DataFrame(pop[:, ix].round(3), index=lm.DEPTHS / 10, columns=list(range(40, 121, 5))).iloc[::-1].to_string())\ntv0 = runs_b[0][1]\nprint(\"t values at 0.6 and 0.7 mm, 50-70 ms:\", tv0[[13, 14]][:, (t3 >= 50) & (t3 <= 70)].round(2))\nemua = sites[(sites.block == \"edge\") & (sites.comp == \"super\")]\nf = (X[emua.index, 0] - (X[emua.index, 1] + X[emua.index, 2]) / 2)\nfm = pd.DataFrame(f).groupby(emua.pen.values).mean().values.mean(0)\nprint(f\"superficial edge MUA FGM (population mean), 33% of maximum in 0-300 ms: {lm.trace_latency(t, fm):.1f} ms\")\n''', [\"claim:fig5b-edge-csd-sink\"])\n\nmd(r'''\n**Result: RESULT_FIG5B**\n''')\n\n# --------------------------------------------------------------- blocked\nmd(r'''\n## Blocked claims\n\n- **behavior-accuracy**: the dataset holds no trial outcomes or behaviour.\n- **fig3-example-penetrations-fgm-laminar**: the two-way ANOVA is on single trials (155 and 828\n  trials); the dataset holds only averages, and no trial counts to find the example\n  penetrations.\n- **center-fgm-site-fraction**: the per-site two-sample t test needs single trials.\n- **orientation-tuning-control**: the OTI needs catch responses to the 45 and 135 degree\n  textures separately, and the ANOVA needs responses split by preferred and non-preferred\n  orientation; the dataset has one catch condition per site.\n- **eye-position-control**: no eye position and no single trials.\n- **figs1e-rf-size-laminar** and **figs1e-orientation-tuning-laminar**: no moving-bar responses\n  or RF measurements.\n''')\n\n# --------------------------------------------------------------- summary\nmd(r'''\n## Summary\n\nSUMMARY_TABLE\n''')\n\ncode(r'''\nprint(f\"notebook ran in {time.time() - started:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n''')\n"
}
```

```
File created successfully at: /tmp/claude-1001/cells.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001 && python3 - <<'EOF'
s=open('cells.py').read()
old=s[s.index('sites = sites[sites.pen != 17].reset_index(drop=True)'):s.index('\n\n\ndef measures')]
s=s.replace(old,'''keep = (sites.pen != 17).values
sites, X = sites[keep].reset_index(drop=True), X[keep]
keep_n = (sites_n.pen != 17).values
sites_n, X_n = sites_n[keep_n].reset_index(drop=True), X_n[keep_n]''')
s=s.replace('''f"values {A[hit[hit[:, 1] == j][:, 0], j].round(3) if False else Am[hit[hit[:, 1] == j][:, 0], j].round(3)}")''','''f"values {Am[hit[hit[:, 1] == j][:, 0], j].round(3)}")''')
open('cells.py','w').write(s)
EOF
grep -n "keep_n\|values {Am" cells.py
cat >> entries/self-2013/laminar.py <<'EOF'


def _fit_job(args):
    t, y, window = args
    return fit_latency(t, y, window)


def fit_many(t, jobs, workers=4):
    """Run fit_latency on (trace, window) jobs in parallel processes; results in job order."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_fit_job, [(t, y, w) for y, w in jobs], chunksize=8))
EOF
```

```
272:keep_n = (sites_n.pen != 17).values
273:sites_n, X_n = sites_n[keep_n].reset_index(drop=True), X_n[keep_n]
460:          f"values {Am[hit[hit[:, 1] == j][:, 0], j].round(3)}")
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/self-2013 && . $TMPDIR/dev/bin/activate && python $TMPDIR/build_nb.py $TMPDIR/cells.py reproduce_self_2013.ipynb && date -u && time jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 reproduce_self_2013.ipynb --output $TMPDIR/run1.ipynb 2>&1 | tail -20
```

```
Sun Dec 20 23:52:24 UTC 2026
[NbConvertApp] Converting notebook reproduce_self_2013.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 109538 bytes to /tmp/claude-1001/run1.ipynb

real	7m42.935s
user	27m38.380s
sys	0m1.018s
```

**Agent**

The notebook ran end to end in 7.7 minutes. Reading the outputs.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "
import json
nb=json.load(open('run1.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']!='code': continue
  print('=== cell',i,c['metadata'].get('tags'))
  for o in c.get('outputs',[]):
    if 'text' in o: print(''.join(o['text'])[:6000])
    elif 'data' in o and 'text/plain' in o['data']: print(''.join(o['data']['text/plain'])[:3000])
    elif o.get('ename'): print('ERROR',o['ename'],o['evalue'])
" > out1.txt; wc -l out1.txt; head -c 20000 out1.txt
```

```
437 out1.txt
=== cell 1 None
streamed laminar_recording_monkey_V1.mat (52345980 bytes) from EBRAINS 10.25493/6C7V-HKW v1 in 3.9 s
MUA (5548, 763) CSD (5548, 763) LUT (5548, 5) px (763,)

=== cell 3 ['sanity']
LUT columns (as read here) and their values:
  pen      45 values: 1 to 46
  monkey    2 values: 1 to 2 [np.int64(1), np.int64(2)]
  block     2 values: 1 to 2 [np.int64(1), np.int64(2)]
  cond      4 values: 1 to 4 [np.int64(1), np.int64(2), np.int64(3), np.int64(4)]
  depth    19 values: -7 to 11
px: -300.0 to 698.8 ms, step 1.31072 ms (762.9 Hz), constant: True
rows per penetration, block and condition: [19] depth range [-7] to [11]
conditions per (penetration, block, depth): [4]

=== cell 5 ['finding-lut-columns']
LUT shape (5548, 5) (descriptor: 3344x4)
column 1: values [ 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 20 21]
column 2: values [1 2]
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n '/=== cell 50/,$p' out1.txt | tail -n +20
```

```
0-300 firstmax    4c     19              2.2368  0.1530 0.8801
 0-300 firstmax  deep     23             -2.5217 -0.3821 0.7061
 0-200    gauss super      8              7.3250  1.1427 0.2908
 0-200    gauss   4ab     11             -6.9455 -0.6645 0.5214
 0-200    gauss    4c     10             -2.0700 -0.2632 0.7983
 0-200    gauss  deep      9            -12.5444 -2.6354 0.0299
 0-200 firstmax super     17              4.1118  0.5883 0.5646
 0-200 firstmax   4ab     19             16.2474  1.3954 0.1799
 0-200 firstmax    4c     17              7.6118  0.6455 0.5277
 0-200 firstmax  deep     21             -9.0429 -1.5023 0.1487
paper: edge F(3, 55.6) = 6.4, p = 0.001, superficial 71 ms; center F < 1, about 100 ms; center later in super and 4ab, p < 0.005

=== cell 51 ['claim:fig6c-edge-fgm-latency', 'claim:fig6c-center-fgm-latency-uniform']
   FGM  comp  lat_gauss  lat_firstmax  adj r2
center  deep        NaN          91.6    0.95
center    4c       71.8          72.2    0.85
center   4ab       78.8          99.7    0.85
center super       91.0          99.1    0.83
  edge  deep       61.9          62.2    0.87
  edge    4c       71.4          71.7    0.50
[... 112 more lines not kept]
```

**Agent**

Results are in. Updating the conclusion texts to match the printed numbers, then writing the entry files.

**Agent calls Bash**

```bash
cd /tmp/claude-1001 && python3 - <<'EOF'
s=open('cells.py').read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b)
rep("""than all, and delays of 11.4 to 14.2 ms
(after 4c) and 9.2 to 10.7 ms (after deep); in three readings 4c is not significantly earlier
than the deep layers.""","""than all, and delays of 11.4 to 14.2 ms
(after 4c) and 9.2 to 10.7 ms (after deep); in two of them (both with the 0 to 200 ms window)
4c is not significantly earlier than every other compartment.""")
rep("""tolerance; the EMM mean (c) is outside for E (table).""","""tolerance; so is the mean of the estimated marginal means (c), 0.0774 and 0.0606.""")
rep("""in E, both p < 0.001 (paper 43.6 and 197.3); the condition-effect reading agrees. In the 50 to 100
ms window it is significant at p < 0.01 but not p < 0.001 in S.""","""in E, both p < 0.001 (paper 43.6 and 197.3); the condition-effect reading (i) gives p = 0.010 in
S and p < 0.001 in E. In the 50 to 100 ms window the intercept test is significant at p < 0.01
but not p < 0.001 in S (p = 0.0038).""")
rep("**Result: RESULT_FIG4D**",r"""**Result: reproduced.** On the 27 matched penetrations, reading (b) gives a position effect
F(1, 26.6) = 6.75, p = 0.015, edge greater (paper F(1, 26.6) = 6.3, p = 0.02), and an interaction
F(3, 66.8) = 7.94, p < 0.001 (paper F(3, 67.2) = 7.2); the superficial edge minus center
difference (0.056) exceeds that of the deep layers, 4c and 4ab at Bonferroni p = 0.0005, 0.0002 and
0.012. Reading (a) gives the same outcome (position p < 0.001, interaction p = 0.0001, post hoc p
= 0.0006, 0.0002 and 0.034). The values normalized again give the same outcome under reading (b);
under (a) the superficial against 4ab contrast is p = 0.054. The layer 4ab part ("weaker but
significant") does not hold under the criterion's tests: the 4ab difference is 0.017, its
Bonferroni-corrected 95% interval -0.009 to 0.043 includes zero, and the one-sample t test gives
p = 0.11 (the uncorrected contrast in model a gives p = 0.016).""")
rep("**Result: RESULT_FIG6C**",r"""**Result: blocked for all three claims (methods underspecified).** The fits on the FGM of each
compartment of each penetration have a median adjusted r2 of 0.36 to 0.43 under every reading,
against the paper's 0.73 for its FGM fits, while the fits of the visual response match the
paper's 0.94 (0.92 to 0.95). Most per-penetration FGM traces are too noisy for the function
(108 of 165 center fits have adjusted r2 below 0.5; latencies range from 4.6 to 131.1 ms), and
the earliest Gaussian often captures noise before the modulation. The paper's procedure
evidently differs in something it does not state (starting values, bounds, any smoothing or
selection of fits), so the outcome is not decided from these fits. What the readings give: the
edge FGM latency does not differ between compartments (p = 0.07 to 0.97; paper p = 0.001), its
superficial mean is 71.4 ms in the criterion's reading (paper 71 ms; 60.2 to 69.5 ms in the
others); center FGM latencies differ between compartments in one reading (p = 0.037) and not in
the other three, with means of 64 to 70 ms (paper about 100 ms); center is not later than edge
at p < 0.005 in the superficial or 4ab compartment in any reading (smallest p = 0.019). Fit to
the population-average FGM, center latencies are 72 to 100 ms and edge latencies 62 to 72 ms
(not the paper's per-penetration procedure).""")
rep("**Result: RESULT_FIG5A**",r"""**Result: partially reproduced, resting on the sign assumption.** With positive values read as
sinks, the t maps hold significant figure-minus-ground sink clusters at -0.3 to +0.1 mm from 90.6
ms (layer 5) and at +0.5 to +1.0 mm from 133.8 ms, covering 0.9 and 1.0 mm (not 1.1 mm), under all
five seeds of the sign-flip test. The layer 5 trace reaches 33% of its maximum at 98.5 ms, within
100 +/- 10 ms. The layer 1 latency is not within 102.3 +/- 10.2 ms at any of the three depths
(0.9 mm 129.9 ms; 1.0 mm 0.2 ms and 1.1 mm 68.3 ms, where small traces cross the threshold early on
noise). The paper's trial resampling cannot be run, so significance rests on a variant test.
Under the printed formula's sign, the significant sink clusters (negative values) lie at -0.7 to
-0.4 mm and +0.2 to +0.7 mm, not in layer 5 or at 0.9 to 1.1 mm.""")
rep("**Result: RESULT_FIG5B**",r"""**Result: partially reproduced.** With positive values read as sinks, the edge minus ground
CSD at 0.6 and 0.7 mm has an early sink from about 55 to 70 ms (t up to 3.0), with negative values
(a source) at 0.8 to 1.1 mm at the same time; the 0.6/0.7 mm trace reaches 33% of its maximum at
59.1 ms, within 58 +/- 5.8 ms and before the superficial edge MUA modulation (65.7 ms). This early
sink is not a significant cluster under the variant test; the only significant sink cluster in
0.3 to 0.7 mm starts at 145.6 ms (all five seeds). Under the printed formula's sign, a
significant sink cluster lies at 0.1 to 0.6 mm from 69.6 ms, with a latency of 73.6 ms, outside
tolerance. Both signs give a partial result, so the outcome does not rest on the sign
assumption.""")
rep("SUMMARY_TABLE",r"""| Claim | Outcome |
|---|---|
| recording-sample | reproduced |
| behavior-accuracy | blocked (data missing) |
| fig2c-visual-latency-laminar | reproduced |
| fig2e-initial-csd-sink | reproduced (assumption: deposited CSD sinks are positive) |
| fig2f-sustained-activity-laminar | partially reproduced |
| fig3-example-penetrations-fgm-laminar | blocked (data missing) |
| fig4a-center-fgm-magnitude | reproduced |
| center-fgm-site-fraction | blocked (data missing) |
| center-fgm-percent-increase | reproduced |
| fig4c-center-fgm-compartments | reproduced |
| fig4c-deep-superficial-similar | reproduced |
| orientation-tuning-control | blocked (data missing) |
| eye-position-control | blocked (data missing) |
| fig5a-center-csd-feedback-sinks | partially reproduced (assumption: deposited CSD sinks are positive) |
| edge-fgm-significant | reproduced |
| fig4d-edge-stronger-early-superficial | reproduced |
| fig6c-edge-fgm-latency | blocked (methods underspecified) |
| fig6c-center-fgm-latency-uniform | blocked (methods underspecified) |
| fig6c-center-later-than-edge | blocked (methods underspecified) |
| fig5b-edge-csd-sink | partially reproduced |
| figs1e-rf-size-laminar | blocked (data missing) |
| figs1e-orientation-tuning-laminar | blocked (data missing) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

**How the analysis differs from the paper's.** The dataset holds trial averages, so every test
on single trials is blocked, and the CSD cluster test uses sign flips of whole penetrations in
place of the paper's trial resampling. The deposited MUA is used as normalized by the authors;
the stated normalization applied again is shown as a variant and gives the same outcomes. The
ground response is the mean of the two ground positions. Mixed models are fit by REML with
Satterthwaite degrees of freedom, which reproduce the paper's fractional degrees of freedom.
Latency fits use a grid of starting values chosen here.

**What was found about the dataset.** The file's LUT has five columns and 5548 rows, not the
four columns and 3344 rows the descriptor states; the undocumented third column is the block
(center or edge). Excluded sites are stored as rows of zeros. The MUA is already normalized, which
the descriptor does not say. The CSD sign convention is not documented and its formula is
garbled; the values hold sinks as positive numbers, opposite to the sign of the paper's printed
formula. One penetration (17) has no included MUA site; leaving it out gives the paper's
penetration counts exactly. The dataset holds no single trials, behaviour, eye position, RF
mapping or orientation-split responses, so seven of the paper's claims cannot be tested.""")
open('cells.py','w').write(s)
EOF
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 tools/entry.py --help 2>&1 | head -20; grep -n "def cmd_\|runtime_minutes\|related\|PYTHON\|python_version" tools/entry.py | head -40; cat schemas/entry.schema.json | head -80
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
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/self-2013 && cat > entry.yaml <<'EOF'
schema_version: 1
name: self-2013
type: reproduction
title: Laminar figure-ground modulation in macaque V1 (Self et al. 2013)
description: Tests the findings of Self, van Kerkoerle, Supèr and Roelfsema (2013) on EBRAINS
  6C7V-HKW, which holds the trial-averaged MUA and CSD of every contact of 44 penetrations in V1 of
  two monkeys, in the figure-center and figure-edge blocks of a texture figure-ground task. It
  tests the laminar profile of the visual response latency, the sustained response, the center
  and edge figure-ground modulation and the CSD currents behind them. Claims that need single
  trials, behaviour, eye position or receptive-field mapping are blocked, as the dataset holds
  none of these.
license: Apache-2.0
notebooks:
- path: reproduce_self_2013.ipynb
  title: Reproducing Self et al. (2013) from EBRAINS 6C7V-HKW
  runtime_minutes: 8
helpers:
- laminar.py
related:
- id: ebrains:6c7v-hkw/v1
  relation: uses_data
- id: doi:10.1016/j.cub.2013.09.013
  relation: reproduces
EOF
printf "fsspec\naiohttp\nrequests\nmatplotlib\nnumpy\npandas\nscipy\n" > requirements.in
. $TMPDIR/dev/bin/activate && python $TMPDIR/build_nb.py $TMPDIR/cells.py reproduce_self_2013.ipynb && grep -n "matplotlib\|plt\." reproduce_self_2013.ipynb | head
```

```
68:    "import matplotlib.pyplot as plt\n",
```

**Agent calls Bash**

```bash
cd  && grep -rh "id: ebrains" entries/*/entry.yaml | head -5; grep -rh -A6 "archive: ebrains" attempts/*.yaml | head -20
```

```
- id: ebrains:12X0-NBY/v1
- id: ebrains:VAV5-BXU/v1
- id: ebrains:QFZK-FXS/v2
- id: ebrains:R6ZZ-400/v1
- id: ebrains:SKKX-4W3/v1
- archive: ebrains
  id: 12X0-NBY
  version: v1
  doi: 10.25493/12X0-NBY
  relation: primary
paper: doi:10.1038/s41467-019-11527-9
date: '2026-12-15'
--
- archive: ebrains
  id: VAV5-BXU
  version: v1
  doi: 10.25493/VAV5-BXU
  relation: primary
paper: doi:10.1016/j.bpj.2022.01.002
date: 2026-12-17
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/self-2013 && sed -i 's#ebrains:6c7v-hkw/v1#ebrains:6C7V-HKW/v1#' entry.yaml && sed -i '/^import matplotlib.pyplot as plt$/d' $TMPDIR/cells.py && printf "fsspec\naiohttp\nrequests\nnumpy\npandas\nscipy\n" > requirements.in && . $TMPDIR/dev/bin/activate && python $TMPDIR/build_nb.py $TMPDIR/cells.py reproduce_self_2013.ipynb && cd ../.. && date -u && python tools/entry.py lock entries/self-2013 2>&1 | tail -5 && python tools/entry.py check entries/self-2013 2>&1 | tail -20
```

```
Mon Dec 21 00:01:23 UTC 2026
wrote self-2013/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
ls attempts | grep -i self; ls questions | grep -i self; grep -n "questions" docs/protocol.md | head -3; head -30 questions/adams-2017.yaml
```

```
186:### 6. Answer questions
197:`questions/<paper>.yaml`.
349:     do not change the claim. Add a question to `questions/<paper>.yaml`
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
    classification probabilities" and the Fig 9 legend labels the groups PD and non-PD, which reads
    as true status; Group A's text groups by predicted class, but there every participant was
    classified correctly, so the two coincide. Should reading (b) be dropped for Group B, where
    predicted and true classes differ?
  passage: Results and discussion, Group B Participants, paragraph 2, "A one-way ANOVA showed a
    significant difference between the classification probabilities at the p < 0.01 level [Welch's
    F(1, 18.465) = 57.80, p < 0.001]"; Fig 9 legend.
[... 13 more lines not kept]
```

**Agent**

Entry locks and checks cleanly. Writing the attempt record now.

**Agent calls Write**

```json
{
 "file_path": "attempts/self-2013-01.yaml",
 "content": "schema_version: 3\nid: self-2013-01\ndatasets:\n- archive: ebrains\n  id: 6C7V-HKW\n  version: v1\n  doi: 10.25493/6C7V-HKW\n  relation: primary\npaper: doi:10.1016/j.cub.2013.09.013\ndate: 2026-12-20\nentry: self-2013\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50694787779\noutcomes:\n- claim: recording-sample\n  outcome: reproduced\n  notebook: reproduce_self_2013.ipynb\n  output: claim:recording-sample\n  measured:\n  - 43\n  - 603\n  - 310\n  notes: With penetration 17 left out (it is in both blocks with CSD but no included MUA site), the\n    dataset has 29 (S) and 14 (E) penetrations with center data, 16 and 12 with edge data and 27\n    matched, the paper's counts exactly. Center sites number 603 (383 in S against the paper's\n    370, 220 in E as the paper), within 10% of 590; edge sites 310 (154 and 156), as the paper.\n    Sites are matched by count only; the dataset has no identifiers from the paper. Counting\n    penetration 17 gives 30, 17 and 28 penetrations.\n  deviations:\n  - The exclusions by SNR and RF were made by the authors before the deposit (excluded sites are\n    zero); the dataset does not hold what they need, so they could not be applied again.\n- claim: behavior-accuracy\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The dataset holds trial-averaged MUA and CSD only, with no trial outcomes or behaviour.\n- claim: fig2c-visual-latency-laminar\n  outcome: reproduced\n  notebook: reproduce_self_2013.ipynb\n  output: claim:fig2c-visual-latency-laminar\n  measured: 12.09\n  notes: Reading (a), per-site fits over 0 to 300 ms with the earliest-Gaussian latency, gives a\n    mixed model F(3, 120.1) = 90.6, p < 0.001 (paper F(3, 119.7) = 116); compartment means are\n    deep 42.1, 4c 39.7, 4ab 43.7 and superficial 51.8 ms; 4c is earlier and superficial later than\n    each other compartment, all Bonferroni p < 0.05 (4c against deep p = 0.012). The superficial\n    delay is 12.1 ms after 4c (reading i, measured) and 9.7 ms after the deep layers (ii), both\n    within 9 to 16.5 ms. All eight readings (site or compartment fits, 0 to 300 or 0 to 200 ms,\n    earliest Gaussian or first maximum) give p < 0.001, superficial later than all, and delays of\n    11.4 to 14.2 ms (after 4c) and 9.2 to 10.7 ms (after deep); in two readings, both with the 0 to\n    200 ms window, 4c is not significantly earlier than every other compartment. Median adjusted\n    r2 0.92 to 0.95 (paper 0.94). By depth the earliest site means are at 0.1 to 0.2 mm (4c, 38.7\n    to 39.4 ms) and at -0.6 mm (39.7 ms). Fits that converge with no positive earliest Gaussian\n    are left out (6 of 603 site fits in the main reading).\n  deviations:\n  - The paper gives no starting values or bounds for the fit; a grid of 16 starting points and\n    bounds (means within the window, widths 2 to 100 ms) were chosen here, and the best fit by\n    squared error kept. Fits use the deposited, already normalized MUA, on which a latency at a\n    fraction of the maximum does not depend on scaling.\n  - Denominator degrees of freedom by Satterthwaite's approximation (the SPSS MIXED default, an\n    inference from the paper's fractional degrees of freedom); post hoc tests Bonferroni-corrected\n    over all six pairs of compartments.\n- claim: fig2e-initial-csd-sink\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_self_2013.ipynb\n  output: claim:fig2e-initial-csd-sink\n  notes: In the average normalized catch-trial CSD of the 43 center penetrations, the first value\n    reaching 33% of the maximum absolute CSD in 30 to 90 ms is at 50.0 ms at 0.2 mm (layer 4c),\n    positive (0.21), with negative values below the reversal at the same time (minimum -0.118 at\n    -0.3 mm). The 20% threshold gives 47.3 ms at 0.2 mm and the 50% threshold 55.2 ms at 0.1 mm.\n    Each monkey's average also starts in layer 4c (51.3 ms, 0.1 and 0.2 mm). Read with positive\n    values as sinks, this is a sink in layer 4c with a simultaneous source in layer 5, followed by\n    currents in the superficial and deep layers. Under the sign of the printed formula (negative =\n    sink) the first current would be a source in 4c and the claim would not hold; the outcome rests\n    on the sign assumption.\n  deviations:\n  - Assumed that the deposited CSD holds sinks as positive values. The descriptor's formula is\n    garbled and states no sign convention. The paper aligned depth on \"a clear reversal from\n    current sources in the deep layers to a current sink in layer 4c\" (Supplemental Experimental\n    Procedures, Aligning penetrations based on CSD analysis), from a checkerboard response not in\n    the dataset, and the deposited depth 0 sits at the reversal with positive values above it. The\n    texture catch CSD tested here is a different stimulus, so the test is not wholly circular, but\n    the sign is inferred from the paper's description of the same physiology.\n  - Penetration 17 (no included MUA site) is left out, giving the paper's 43 penetrations.\n- claim: fig2f-sustained-activity-laminar\n  outcome: partially_reproduced\n  notebook: reproduce_self_2013.ipynb\n  output: claim:fig2f-sustained-activity-laminar\n  notes: Mean catch-trial MUA from 100 to 300 ms differs between compartments, F(3, 119.7) = 9.17,\n    p < 0.001 (paper F(3, 119.8) = 9.9). Compartment means are deep 0.235, 4c 0.218, 4ab 0.178 and\n    superficial 0.209. Layer 4ab is below the deep and superficial means, but layer 4c is above the\n    superficial mean, so the ordering holds for one layer 4 compartment only. Layer 5 (sites at\n    -0.1 and -0.2 mm) has a mean of 0.245 against 0.198 for superficial sites (higher in 29 of 36\n    penetrations with both), the \"particularly in layer 5\" part. With the stated normalization\n    applied again, F(3, 119.7) = 9.07 and the same ordering. In the 150 to 250 ms window of Figure\n    2F the deposited values put both layer 4 compartments below (4c 0.187 against superficial\n    0.191), the values normalized again do not. By monkey, 4c is below the superficial mean in E\n    (0.169 against 0.205) and above it in S (0.240 against 0.194).\n- claim: fig3-example-penetrations-fgm-laminar\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The two-way ANOVA is on single trials (155 and 828 trials) and the example penetrations\n    are identified by their trial counts; the dataset holds only averages and no trial counts.\n- claim: fig4a-center-fgm-magnitude\n  outcome: reproduced\n  notebook: reproduce_self_2013.ipynb\n  output: claim:fig4a-center-fgm-magnitude\n  measured:\n  - 0.0785\n  - 0.0628\n  notes: With the deposited MUA, the average center FGM over sites (reading a, measured) is 0.0785\n    in E and 0.0628 in S; over penetrations (b) 0.0767 and 0.0605; the mean of the estimated\n    marginal means (c) 0.0774 and 0.0606, all within tolerance. The intercept test (ii) gives F(1,\n    13.1) = 394 in E and F(1, 27.6) = 89.7 in S, both p < 0.001 (paper F(1, 13.1) = 382 and F(1,\n    27.5) = 88.8); the condition-effect reading (i) gives F(1, 92.0) = 93.3 and F(1, 187.2) = 71.4,\n    both p < 0.001. With the stated normalization applied again, FGM is 0.0664 (E) and 0.0564 (S)\n    over sites, also within tolerance, with the same tests at p < 0.001. Each ground position\n    alone gives 0.075 and 0.082 (E), 0.061 and 0.065 (S).\n  deviations:\n  - The deposited MUA is already normalized by the authors, by a rule close to the stated one\n    (catch peaks have median 1.19, not 1); it is used as deposited, and the stated rule applied\n    again is shown as a variant; both give the same outcome.\n  - The ground response is the equal-weight mean of the two ground positions; the trial counts\n    that would weight them are not in the dataset.\n- claim: center-fgm-site-fraction\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The per-site two-sample t test of figure against ground trials needs single trials,\n    which the dataset does not hold.\n- claim: center-fgm-percent-increase\n  outcome: reproduced\n  notebook: reproduce_self_2013.ipynb\n  output: claim:center-fgm-percent-increase\n  measured:\n  - 46.6\n  - 28.4\n  notes: Under reading (a), the ratio of mean figure to mean ground response over sites minus 1,\n    the deposited values give 46.6% (E) and 28.4% (S), both within tolerance; reading (c), on\n    compartment means per penetration, gives 48.7% and 27.2%, also within. The values normalized\n    again give 46.2% and 30.0% under (a). Reading (b), the mean of site ratios, gives 55.5% and 36.0%\n    (outside), as sites with ground responses near zero inflate it.\n- claim: fig4c-center-fgm-compartments\n  outcome: reproduced\n  notebook: reproduce_self_2013.ipynb\n  output: claim:fig4c-center-fgm-compartments\n  notes: Per monkey, the mixed model gives F(3, 78.0) = 5.15, p = 0.0027 in S and F(3, 38.2) = 36.5,\n    p < 0.001 in E (paper 5.4 and 35.2, same degrees of freedom). On both monkeys pooled, deep and\n    superficial FGM exceed layer 4c at Bonferroni p = 0.0003 and 0.0023 and layer 4ab at 0.0018 and\n    0.011, so readings (a) and (b) hold under (i). Per monkey (ii), E shows all four contrasts (p <=\n    0.025); in S the deep layers exceed 4c and 4ab (p = 0.015 and 0.007) but the superficial layers\n    do not (estimated means 0.0565 against 0.0568 and 0.0552). The values normalized again give the\n    same outcome (S p = 0.0008, E p < 0.001, pooled contrasts p <= 0.004).\n- claim: fig4c-deep-superficial-similar\n  outcome: reproduced\n  notebook: reproduce_self_2013.ipynb\n  output: claim:fig4c-deep-superficial-similar\n  notes: In the pooled model whose post hoc tests Figure 4C marks, deep minus superficial FGM is\n    +0.0023 (SE 0.0048), uncorrected p = 0.64, Bonferroni p = 1.0, not significant, as the paper's\n    p > 0.5. Within each monkey the two differ in opposite directions; deep exceeds superficial in\n    S by 0.0172 (Bonferroni p = 0.018), superficial exceeds deep in E by 0.0271 (p = 0.0001). The\n    values normalized again give the same.\n  deviations:\n  - The paper's test is read as the post hoc comparison in the model on both monkeys pooled\n    (Figure 4C legend); the per-monkey comparisons, which are significant, are shown.\n- claim: orientation-tuning-control\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The OTI needs catch responses to the 45 and 135 degree textures separately, and the\n    ANOVA needs responses split by preferred and non-preferred texture orientation; the dataset\n    has one catch condition and one figure condition per site.\n- claim: eye-position-control\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No eye position and no single trials are in the dataset.\n- claim: fig5a-center-csd-feedback-sinks\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_self_2013.ipynb\n  output: claim:fig5a-center-csd-feedback-sinks\n  measured:\n  - 98.5\n  - 129.9\n  notes: With positive values read as sinks, the t maps of the normalized figure minus ground CSD\n    over the 43 penetrations (229 samples by 19 depths) hold significant sink clusters at -0.3 to\n    +0.1 mm from 90.6 ms (layer 5) and at +0.5 to +1.0 mm from 133.8 ms, covering 0.9 and 1.0 mm but\n    not 1.1 mm. The layer 5 trace (mean of -0.1 and -0.2 mm) reaches 33% of its maximum at 98.5 ms,\n    within 100 +/- 10 ms. The layer 1 latency is outside 102.3 +/- 10.2 ms at each depth read as\n    layer 1 (0.9 mm 129.9 ms, measured; 1.0 mm 0.2 ms and 1.1 mm 68.3 ms, where small traces cross\n    the threshold on noise; their mean 69.6 ms). Significance comes from a sign-flip test over\n    penetrations, not the paper's trial resampling. Under all five seeds the same clusters are\n    significant (95th percentile of the maximum cluster statistic 213.5 to 236.4). Under the\n    printed formula's sign the sink clusters lie at -0.7 to -0.4 mm and +0.2 to +0.7 mm, not in\n    layer 5 or at 0.9 to 1.1 mm, so the partial outcome rests on the sign assumption.\n  deviations:\n  - The paper's null resamples single trials within each penetration (Supplemental Experimental\n    Procedures, CSD cluster statistics); the dataset holds only averages, so the t maps are tested\n    by random sign flips of whole penetration maps (1000 draws, the method of the paper's reference\n    S17), a variant.\n  - Sign of the deposited CSD assumed as in fig2e-initial-csd-sink.\n- claim: edge-fgm-significant\n  outcome: reproduced\n  notebook: reproduce_self_2013.ipynb\n  output: claim:edge-fgm-significant\n  notes: Reading (a), 100 to 300 ms, with the intercept test (ii) gives F(1, 16.3) = 43.6 in S and\n    F(1, 11.2) = 209 in E, both p < 0.001 with FGM positive (0.041 and 0.075); paper F(1, 16.3) =\n    43.6 and F(1, 11.2) = 197.3. The condition-effect reading (i) gives p = 0.010 in S and p < 0.001\n    in E. In the 50 to 100 ms window (b) the intercept test gives p = 0.0038 (S) and p < 0.001 (E).\n    The values normalized again give F(1, 15.9) = 41.9 and F(1, 11.3) = 161, both p < 0.001.\n  deviations:\n  - Each block's MUA was normalized by its own catch trials before the deposit, so the variant\n    normalizing edge responses by center-block catch trials cannot be computed.\n- claim: fig4d-edge-stronger-early-superficial\n  outcome: reproduced\n  notebook: reproduce_self_2013.ipynb\n  output: claim:fig4d-edge-stronger-early-superficial\n  notes: On the 27 matched penetrations, reading (b), the model on the edge minus center\n    difference, gives a position effect F(1, 26.6) = 6.75, p = 0.015, edge greater (paper F(1,\n    26.6) = 6.3, p = 0.02) and an interaction F(3, 66.8) = 7.94, p = 0.0001 (paper F(3, 67.2) =\n    7.2); the superficial difference (0.056 over penetrations) exceeds the deep, 4c and 4ab ones at\n    Bonferroni p = 0.0005, 0.0002 and 0.012. Reading (a), position by compartment, gives position\n    p < 0.001, interaction p = 0.0001 and post hoc p = 0.0006, 0.0002 and 0.034. With the values\n    normalized again, (b) holds (post hoc p <= 0.022) and (a) misses on superficial against 4ab (p\n    = 0.054). The layer 4ab part does not hold under the criterion's tests; the 4ab difference\n    0.017 has a Bonferroni-corrected 95% interval of -0.009 to 0.043 (i) and a one-sample t(22) =\n    1.67, p = 0.11 (ii).\n- claim: fig6c-edge-fgm-latency\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_self_2013.ipynb\n  output: claim:fig6c-edge-fgm-latency\n  notes: The latency function fit to the FGM of each compartment of each penetration gives a\n    median adjusted r2 of 0.36 to 0.39 for edge FGM and 0.40 to 0.43 for center FGM under every\n    reading, against the paper's 0.73 for its FGM fits, while the visual-response fits match the\n    paper's 0.94. The procedure the paper used evidently differs in what it does not state, so the\n    outcome is not decided from these fits (treated as the protocol treats a chance level far from\n    the paper's). What the readings give. Edge FGM latency does not differ between compartments\n    (p = 0.70 in the criterion's reading, 0.07 to 0.97 in all; paper F(3, 55.6) = 6.4, p = 0.001);\n    the superficial mean is 71.4 ms in the criterion's reading (estimated marginal mean; paper 71\n    ms) and 60.2 to 69.5 ms in the others; 63 to 64 of 96 fits give a measurable earliest-Gaussian\n    latency. Fit to the population-average edge FGM, latencies are 62 to 72 ms by compartment.\n  deviations:\n  - Starting values, bounds and any smoothing of the FGM traces are not given by the paper; the\n    grid of fig2c-visual-latency-laminar is used.\n- claim: fig6c-center-fgm-latency-uniform\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_self_2013.ipynb\n  output: claim:fig6c-center-fgm-latency-uniform\n  notes: Blocked for the reason given under fig6c-edge-fgm-latency (median adjusted r2 0.40 to 0.43\n    for center FGM fits against the paper's 0.73; 108 of 165 fits below 0.5; latencies from 4.6 to\n    131.1 ms). What the readings give. The mixed model across compartments gives p = 0.037 in the\n    criterion's reading (F(3, 79.7) = 2.96) and p = 0.16 to 0.53 in the other three; the mean of the\n    compartment estimates is 64.3 to 70.4 ms, against about 100 ms. Fit to the population-average\n    center FGM, latencies are 72 to 100 ms (first-maximum reading 72.2 to 99.7 ms).\n- claim: fig6c-center-later-than-edge\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_self_2013.ipynb\n  output: claim:fig6c-center-later-than-edge\n  notes: Depends on the two blocked FGM latency claims. What the readings give. Center is not later\n    than edge at p < 0.005 in the superficial or 4ab compartment in any reading; the superficial\n    differences are +4.1 to +24.8 ms (smallest p = 0.019, first-maximum reading over 0 to 300 ms,\n    18 pairs) and the 4ab differences -6.9 to +16.2 ms (p >= 0.18).\n- claim: fig5b-edge-csd-sink\n  outcome: partially_reproduced\n  notebook: reproduce_self_2013.ipynb\n  output: claim:fig5b-edge-csd-sink\n  measured: 59.1\n  notes: With positive values read as sinks, the edge minus ground CSD at 0.6 and 0.7 mm has an\n    early sink from about 55 to 70 ms (t up to 3.04), with a source at 0.8 to 1.1 mm at the same time\n    (the layer 2 source); the 0.6/0.7 mm trace reaches 33% of its maximum at 59.1 ms, within 58 +/-\n    5.8 ms and before the superficial edge MUA modulation (65.7 ms by the same rule). The early sink\n    is not a significant cluster under the sign-flip variant; the only significant sink cluster in\n    0.3 to 0.7 mm that includes 0.6 or 0.7 mm starts at 145.6 ms, under all five seeds. Under the\n    printed formula's sign, a significant sink cluster lies at 0.1 to 0.6 mm from 69.6 ms, latency\n    73.6 ms, outside tolerance. Both signs give a partial result, so the outcome does not rest on\n    the sign assumption.\n  deviations:\n  - Cluster significance by the sign-flip variant of fig5a-center-csd-feedback-sinks; the paper's\n    trial resampling cannot be run.\n- claim: figs1e-rf-size-laminar\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The dataset holds no moving-bar responses or RF measurements.\n- claim: figs1e-orientation-tuning-laminar\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The dataset holds no moving-bar responses.\nfindings:\n- kind: data_missing\n  about: data\n  severity: major\n  statement: The dataset holds only trial-averaged MUA and CSD per contact, penetration, block and\n    condition. It has no single trials, no LFP, no trial outcomes, no eye position, no\n    receptive-field or moving-bar data and no catch responses split by texture orientation, so\n    seven of the paper's claims (behaviour, the example-penetration ANOVA, the per-site t tests, the\n    orientation and eye-position controls, RF size and orientation tuning) cannot be tested, and\n    the CSD cluster statistics cannot be run as the paper ran them.\n  versions:\n  - v1\n- kind: metadata_error\n  about: data\n  severity: major\n  statement: The data descriptor states that LUT is 3344x4 and MUA and CSD 3344x763, with columns\n    penetration, monkey, condition and depth. The file holds 5548 rows and five LUT columns; the\n    third column (values 1 and 2), undocumented, is the block (figure center or figure edge), so\n    condition and depth are columns 4 and 5. A user following the descriptor would read the block\n    as the condition and the condition as the depth, and would not find the edge data.\n  notebook: reproduce_self_2013.ipynb\n  output: finding-lut-columns\n  versions:\n  - v1\n- kind: metadata_insufficient\n  about: data\n  severity: major\n  statement: The CSD has no stated unit or sign convention, and the descriptor's CSD formula is\n    garbled so that its sign cannot be read. The deposited CSD is positive where the paper places\n    the early layer 4c sink, the opposite of the sign the paper's formula (with its minus sign)\n    gives a sink; a user applying the paper's formula would read sinks as sources.\n  notebook: reproduce_self_2013.ipynb\n  output: finding-csd-sign\n  versions:\n  - v1\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  statement: The MUA has no stated unit; it is already normalized (pre-stimulus mean near 0,\n    catch-trial peak near 1), which the descriptor does not say, and the catch peaks from 50 to 90\n    ms have a median of 1.19, not 1, so the rule used differs from the stated one in a detail not\n    given (perhaps smoothing).\n  notebook: reproduce_self_2013.ipynb\n  output: finding-mua-normalized\n  versions:\n  - v1\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  statement: Recording sites excluded from the MUA analysis are stored as rows of zeros (474 sites,\n    in all four conditions), and CSD that could not be computed likewise (520 rows); the descriptor\n    does not say so.\n  notebook: reproduce_self_2013.ipynb\n  output: finding-zero-rows\n  versions:\n  - v1\n- kind: other\n  about: data\n  severity: minor\n  statement: Penetration 17 (monkey S) is in both blocks with CSD but no included MUA site. Counting\n    it gives 30 center, 17 edge and 28 matched penetrations against the paper's 29, 16 and 27; left\n    out, the counts match. Monkey S has 383 center sites against the paper's 370.\n  notebook: reproduce_self_2013.ipynb\n  output: finding-pen17\n  versions:\n  - v1\n- kind: methods_unavailable\n  statement: The paper does not give the starting values, bounds or any smoothing used to fit the\n    latency function to FGM time courses. Fits to the deposited per-penetration compartment FGM\n    reach a median adjusted r2 of 0.36 to 0.43, against the paper's 0.73, and give latencies that\n    do not reproduce Figure 6C. Question for the authors. How were the FGM latency fits started and\n    constrained, were the FGM traces smoothed before fitting, and were poor fits excluded?\n- kind: methods_unavailable\n  statement: The sign convention of the deposited CSD is not stated, and the paper's CSD formula\n    carries a minus sign under which a sink is negative, while the deposited values are positive\n    where the paper places the layer 4c sink. This attempt assumed positive values are sinks.\n    Question for the authors. Was the deposited CSD computed without the minus sign, or multiplied\n    by -1, so that sinks are positive, as in the figures?\n- kind: methods_unavailable\n  statement: The depth of \"layer 1\" for the CSD latency of Figure S4A (102.3 ms) is not given. At\n    0.9, 1.0 and 1.1 mm above the reversal the figure minus ground CSD traces reach 33% of their\n    maximum at 129.9, 0.2 and 68.3 ms. Question for the authors. Which depths were averaged for the\n    layer 1 trace, and over what window was its maximum taken?\n"
}
```

```
File created successfully at: attempts/self-2013-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/README.md | sed -n 30,80p
```

```
- `reproduce_fouke_2025.ipynb`: the analysis. It takes about five minutes, most of it streaming the
  files.
- `omr.py`: loading the files, the stimulus names, and the trial measures of the paper's code, with
  the angular acceleration of the Methods. Other notebooks on this dandiset can import it.
```

**Agent calls Bash**

```bash
grep -n ": " attempts/self-2013-01.yaml | grep -v -E "^[0-9]+:\s*(- )?[a-z_]+: " ; grep -n "—\|rather" attempts/self-2013-01.yaml $TMPDIR/cells.py entries/self-2013/laminar.py | head
```

```
(Bash completed with no output)
```

**Agent**

Now the entry README, then the full lock/check/run.

**Agent calls Write**

```json
{
 "file_path": "entries/self-2013/README.md",
 "content": "# Self, van Kerkoerle, Supèr & Roelfsema (2013) from EBRAINS 6C7V-HKW\n\nTests the findings of [Self et al. (2013)](https://doi.org/10.1016/j.cub.2013.09.013) that can be\ntested on [EBRAINS 6C7V-HKW](https://doi.org/10.25493/6C7V-HKW), version v1, which holds the\ntrial-averaged MUA and CSD of every contact of the paper's laminar V1 penetrations in two monkeys,\nin the figure-center and figure-edge blocks.\n\n| Claim | Outcome |\n|---|---|\n| The dataset holds the paper's penetrations and sites | Reproduced |\n| Visual latency is earliest in layer 4c, the superficial layers 10 to 15 ms later | Reproduced |\n| The first catch-trial current is a layer 4c sink with a layer 5 source | Reproduced (rests on an assumption about the CSD sign) |\n| Sustained activity differs between compartments, transient in layer 4 | Partially reproduced |\n| Center FGM is 0.072 (E) and 0.058 (S) of the peak, significant in both | Reproduced |\n| Figure responses are 46% (E) and 28% (S) stronger than ground | Reproduced |\n| Center FGM is stronger in the deep and superficial layers than in layer 4 | Reproduced |\n| Center FGM in deep and superficial layers does not differ | Reproduced |\n| Center FGM comes with extra sinks in layer 5 and layer 1/2 from about 100 ms | Partially reproduced (rests on an assumption about the CSD sign) |\n| Edge FGM is significant in both monkeys | Reproduced |\n| Early edge FGM exceeds center FGM, most in the superficial layers | Reproduced |\n| Edge FGM comes with an early sink in upper layer 4/lower layer 3 at 58 ms | Partially reproduced |\n| FGM latencies (Figure 6C, three claims) | Blocked: methods underspecified |\n| Behaviour, example-penetration ANOVA, per-site t tests, orientation and eye controls, RF size and tuning (seven claims) | Blocked: data missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe dataset holds averages only, so every test on single trials is blocked, and the CSD cluster\nstatistics use sign flips of whole penetrations in place of the paper's trial resampling. The\ndeposited MUA is already normalized by the authors; their values reproduce the paper's mixed-model\nstatistics closely, and the stated normalization applied again gives the same outcomes. The\nattempt record, with the reasons and the differences from the paper's method, is\n[`attempts/self-2013-01.yaml`](../../attempts/self-2013-01.yaml).\n\nChecks of the data against its description made in the notebook: the shapes and columns of the\nlook-up table, the sampling times, the counts of monkeys, penetrations, blocks, conditions and\ndepths, the excluded sites, the units and normalization of MUA, the sign of the CSD, that MUA and\nCSD responses and the figure-ground contrast follow the stimulus onset, and that no recording is\ndeposited twice.\n\n- `reproduce_self_2013.ipynb`: the analysis. It takes about eight minutes, most of it the latency\n  fits.\n- `laminar.py`: loading the file from the EBRAINS data proxy, the compartments and normalization,\n  a REML mixed model with Satterthwaite degrees of freedom and Bonferroni post hoc tests, the\n  latency function, and the CSD cluster statistic. Other notebooks on this dataset can import it.\n"
}
```

```
File created successfully at: entries/self-2013/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py lock entries/self-2013 2>&1 | tail -2; time python tools/entry.py all entries/self-2013 2>&1 | tail -30
```

```
Mon Dec 21 00:03:01 UTC 2026
wrote self-2013/requirements.lock.txt (Python 3.13, with hashes)
error: attempts/self-2013-01.yaml: finding 1: it is major; name the notebook and the tagged cell whose output shows it (`notebook`, `output`)
1 error(s)

real	0m6.190s
user	0m6.029s
sys	0m0.163s
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001 && python3 - <<'EOF'
s=open('cells.py').read()
anchor="""''', ["finding-lut-columns"])
"""
add=anchor+"""
code(r'''
# finding: the file holds trial averages only; no single trials, LFP, eye position, behaviour or RF data
with fsspec.open(lm.URL, "rb") as f:
    print("variables in the file:", scipy.io.whosmat(io.BytesIO(f.read())))
print("rows per (penetration, block, condition, depth):", lut.groupby(["pen", "block", "cond", "depth"]).size().unique(),
      "| conditions:", sorted(lut.cond.unique()), "(1 figure, 2 and 3 ground, 4 catch; no texture orientation)")
''', ["finding-averages-only"])
"""
assert anchor in s
s=s.replace(anchor,add,1)
open('cells.py','w').write(s)
EOF
cd  && python3 - <<'EOF'
p='attempts/self-2013-01.yaml'
s=open(p).read()
s=s.replace("""    the CSD cluster statistics cannot be run as the paper ran them.
  versions:""","""    the CSD cluster statistics cannot be run as the paper ran them.
  notebook: reproduce_self_2013.ipynb
  output: finding-averages-only
  versions:""")
open(p,'w').write(s)
EOF
cd entries/self-2013 && . $TMPDIR/dev/bin/activate && python $TMPDIR/build_nb.py $TMPDIR/cells.py reproduce_self_2013.ipynb && deactivate && cd ../.. && python tools/entry.py check entries/self-2013 2>&1 | tail
```

```
0 error(s)
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py all entries/self-2013 2>&1 | tail -30
```

```
Mon Dec 21 00:03:22 UTC 2026
Installed kernelspec registry-self-2013 in executed/self-2013/.venv/share/jupyter/kernels/registry-self-2013
0 error(s)
pass  reproduce_self_2013.ipynb  (470 s)

real	7m59.589s
user	27m59.369s
sys	0m2.243s
```

**Agent**

The clean run passed (470 s). Checking the executed copy against the numbers the conclusions cite.

**Agent calls Bash**

```bash
ls executed/self-2013/; python3 -c "
import json
nb=json.load(open('executed/self-2013/reproduce_self_2013.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']!='code': continue
  print('=== cell',i,c['metadata'].get('tags'))
  for o in c.get('outputs',[]):
    if 'text' in o: print(''.join(o['text'])[:6000])
    elif o.get('ename'): print('ERROR',o['ename'],o['evalue'])
" > $TMPDIR/out2.txt; diff <(grep -v "fits in\|ran in\|streamed\|=== cell" $TMPDIR/out1.txt) <(grep -v "fits in\|ran in\|streamed\|=== cell" $TMPDIR/out2.txt) | head -30
```

```
reproduce_self_2013.ipynb
result.json
19a20,22
> variables in the file: [('CSD', (5548, 763), 'double'), ('LUT', (5548, 5), 'double'), ('MUA', (5548, 763), 'double'), ('px', (1, 763), 'double')]
> rows per (penetration, block, condition, depth): [1] | conditions: [np.int64(1), np.int64(2), np.int64(3), np.int64(4)] (1 figure, 2 and 3 ground, 4 catch; no texture orientation)
>
```

**Agent**

Outputs are identical to the development run. Three conclusion sentences need correcting (a depth, a window comparison, a penetration list); fixing and re-running.

**Agent calls Bash**

```bash
cd /tmp/claude-1001 && python3 - <<'EOF'
s=open('cells.py').read()
def rep(a,b):
    global s
    assert a in s, a[:50]; s=s.replace(a,b)
rep("same time (minimum at -0.4 mm)","same time (minimum at -0.3 mm)")
rep("""layer 5) have a higher mean than the superficial sites, the "particularly in
layer 5" part. The values normalized again and the 150 to 250 ms window give the same pattern
(table).""","""layer 5) have a higher mean than the superficial sites (0.245 against 0.198), the "particularly
in layer 5" part. The values normalized again give the same pattern. In the 150 to 250 ms window
of Figure 2F, the deposited values put both layer 4 compartments below the deep and superficial
means (4c 0.187 against superficial 0.191), the values normalized again do not (table).""")
rep("penetrations 19 to 34 occur only under value 1","penetrations 15 and 20 to 34 occur only under value 1")
open('cells.py','w').write(s)
EOF
cd entries/self-2013 && . $TMPDIR/dev/bin/activate && python $TMPDIR/build_nb.py $TMPDIR/cells.py reproduce_self_2013.ipynb && deactivate && cd ../.. && date -u && python tools/entry.py all entries/self-2013 2>&1 | tail -4
```

```
Mon Dec 21 00:11:39 UTC 2026
Installed kernelspec registry-self-2013 in executed/self-2013/.venv/share/jupyter/kernels/registry-self-2013
0 error(s)
pass  reproduce_self_2013.ipynb  (467 s)
```

**Agent calls Bash**

```bash
python tools/entry.py handover entries/self-2013 2>&1 | tail -5; ls executed/self-2013/handover/; git status --short; date -u
```

```
wrote executed/self-2013/handover
laminar.py
reproduce_self_2013.ipynb
self-2013.yaml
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
?? attempts/self-2013-01.yaml
?? entries/self-2013/
?? scripts
Mon Dec 21 00:19:58 UTC 2026
```

**Agent**

I've finished steps 1 to 6 for self-2013. The clean run of the notebook passes in 467 s with peak memory 0.42 GB, and `check` reports 0 errors. The handover package is in `executed/self-2013/handover/`. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| recording-sample | reproduced |
| behavior-accuracy | blocked (data_missing) |
| fig2c-visual-latency-laminar | reproduced |
| fig2e-initial-csd-sink | reproduced, rests on an assumption (CSD sign) |
| fig2f-sustained-activity-laminar | partially_reproduced |
| fig3-example-penetrations-fgm-laminar | blocked (data_missing) |
| fig4a-center-fgm-magnitude | reproduced |
| center-fgm-site-fraction | blocked (data_missing) |
| center-fgm-percent-increase | reproduced |
| fig4c-center-fgm-compartments | reproduced |
| fig4c-deep-superficial-similar | reproduced |
| orientation-tuning-control | blocked (data_missing) |
| eye-position-control | blocked (data_missing) |
| fig5a-center-csd-feedback-sinks | partially_reproduced, rests on an assumption (CSD sign) |
| edge-fgm-significant | reproduced |
| fig4d-edge-stronger-early-superficial | reproduced |
| fig6c-edge-fgm-latency | blocked (methods_underspecified) |
| fig6c-center-fgm-latency-uniform | blocked (methods_underspecified) |
| fig6c-center-later-than-edge | blocked (methods_underspecified) |
| fig5b-edge-csd-sink | partially_reproduced |
| figs1e-rf-size-laminar | blocked (data_missing) |
| figs1e-orientation-tuning-laminar | blocked (data_missing) |

**2. The dataset, assumptions and questions**

- **What it is:** one MATLAB file of trial-averaged MUA and CSD plus a descriptor PDF. I pinned v1, the only published version; the paper cites none. The descriptor says the lookup table is 3344×4; the file is 5548×5. The undocumented third column is the block (figure center or edge).
- **Undocumented storage:** excluded sites are stored as rows of zeros. The MUA is already normalized: catch-trial peaks have a median of 1.19, not 1.
- **CSD sign:** no unit or sign convention is given, and the descriptor's formula is garbled. The values are positive where the paper places the layer 4c sink, which is the opposite of the paper's printed formula.
- **Counts:** penetration 17 has CSD but no included MUA site. Leaving it out gives the paper's penetration counts exactly (29/14 center, 16/12 edge, 27 matched). Monkey S has 383 center sites against the paper's 370.
- **What is missing:** single trials, LFP, behaviour, eye position, RF mapping and orientation-split responses. This blocks seven claims.
- **The deposited values are what the paper analysed:** the mixed models reproduce its statistics almost exactly. For example, edge FGM in monkey S gives F(1, 16.3) = 43.6, identical to the paper, and center FGM gives F(1, 27.6) = 89.7 against the paper's F(1, 27.5) = 88.8. I used the deposited MUA as the main reading; applying the paper's normalization again gives the same outcomes.
- **Assumption:** deposited CSD sinks are positive. The basis is the paper's alignment text ("current sources in the deep layers to a current sink in layer 4c"). This affects fig2e and fig5a; fig5b comes out partial under either sign.
- **Questions for the paper's authors** (`methods_unavailable` findings):
  - How were the FGM latency fits started and constrained, and were the traces smoothed? My fits reach a median adjusted r² of 0.36 to 0.43 against the paper's 0.73.
  - What sign convention does the deposited CSD use?
  - Which depths make up the "layer 1" trace in Figure S4A?
- **Questions to a reader:** none.

**3. Where the protocol was unclear**

1. It has no rule for a paper-stated measure of fit quality that the attempt cannot match. I applied the chance-level rule by analogy and blocked the three Figure 6C claims as `methods_underspecified`, with every reading's result in the notes.
2. It does not say what to do when the deposited data are already processed with one of the paper's methods (normalization). I used the deposited values as the main reading, ran the stated rule again as a variant, and recorded it as a deviation.
3. The "trust the data" rule does not cover a sign convention that can only be inferred from the paper's physiology. I recorded it as an assumption (`assumed: true`), a major data finding and a question for the authors.
4. The rule that a `major` finding must cite a tagged cell also applies to `data_missing` findings. That forced me to add a cell listing the file's variables.

**4. Runtime and failures**

The work took about 50 minutes; the notebook runs in under 8 minutes, most of it the 2058 latency fits on 4 processes. The first `all` failed one check, a major finding without a cell, which I fixed. Several untracked dotfiles (`.bashrc` and others) and a `scripts/` folder at the repository root were not created by me, and I left them alone.

## End of run

61 turns, 47 minutes, $5.50 at API prices, result: success.
