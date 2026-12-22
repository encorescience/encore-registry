# meyer-2011 · author · run 50989368383

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper docs claims entries attempts
```

**Agent calls Bash**

```bash
cat claims/meyer-2011.yaml; cat docs/archives/crcns.md; wc paper/*
```

```
<persisted-output>
Output too large (76.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cb9fce9-a148-4469-b95a-b5540803df75/tool-results/b80q971v8.txt

Preview (first 2KB):
Tue Dec 22 06:31:48 UTC 2026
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

Result: not kept, because it reads the paper's text.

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
 "file_path": "claims/meyer-2011.yaml",
 "allow_large": true
}
```

```
1	# Claims for Meyer, Qi, Stanford & Constantinidis (2011), J Neurosci 31(17):6266-6276, "Stimulus
2	# Selectivity in Dorsal and Ventral Prefrontal Cortex after Training in Working Memory Tasks", on
3	# CRCNS data set pfc-3 (doi:10.6080/K0ZW1HVD).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
5	# protocol as stated in docs/protocol.md (Reader).
6	#
7	# Text read: the version of record, as supplied under paper/ (PyMuPDF text of the journal PDF), in
8	# full. The article cites no supplement and links no analysis code, so none was read. The extracted
9	# text loses the signs <, >, =, +, - and chi; they were read from the rendered PDF pages 3 to 9, as
10	# were Figures 2 to 11. Quotes avoid the lost signs. The checker does not find the p < 10^-5 of
11	# Figure 10A, whose exponent sign is lost in the text; it was confirmed on PDF page 8. The data set's own description
12	# (paper/pfc-3.data-description.txt) was read only to learn which experiments it is meant to hold.
13	#
14	# Data the paper used. Four male rhesus monkeys, naive to any task. Single neurons in dorsal
15	# prefrontal cortex (both banks of the principal sulcus, its extension back to the arcuate sulcus,
16	# and the superior convexity) and ventral prefrontal cortex (inferior convexity, more than 2 mm
17	# from the center of the principal sulcus). Two stimulus sets: spatial (a white 2 degree square at
18	# one of nine places on a 3 x 3 grid, 10 degree spacing) and feature (eight white shapes at one
19	# place, the best place of the neuron or the fovea). Trial: fixation (1 s), first stimulus (0.5 s),
20	# first delay (1.5 s), second stimulus (0.5 s), second delay (1.5 s), then choice targets in the
[... 1333 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/crcns.md; wc paper/*; ls . docs entries/fouke-2025 tools; which uv; nproc; free -g
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/pfc-3.data-description.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/meyer-2011.yaml; ls papers questions schemas; ls papers/author-notes 2>/dev/null; cat docs/archives.md | head -80; for p in pfc-3/ ; do curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=$p" | sed 's/<Contents>/\n/g' | cut -c1-300 | head -60; done; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-3/live/checksums.md5 | head
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.6798-10.2011.txt",
 "allow_large": true
}
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; head -c 14000 attempts/fouke-2025-01.yaml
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
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/design.md | head -c 15000; ls executed 2>/dev/null; python -c "import yaml, sys; print(sys.version)"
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
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && uv pip install -q -p v numpy scipy pandas openpyxl fsspec aiohttp requests statsmodels matplotlib && cat > x.py <<'E'
import pandas as pd,io,requests
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-3/live/'
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',200)
print(requests.get(B+'filelist.txt').text)
for f in ['SummaryDatabase.xlsx','FeatureSpatialClass.xlsx']:
    d=pd.read_excel(io.BytesIO(requests.get(B+f).content),sheet_name=None,header=None)
    for k,v in d.items():
        print('=====',f,k,v.shape); print(v.head(8 if 'Summ' in f else 60)); 
        if 'Summ' in f:
            for c in v.columns:
                n=v[c].astype(str).nunique()
                print(c,n, v[c].astype(str).value_counts().head(20).to_dict() if n<60 else '')
E
v/bin/python x.py; pwd
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > t.py <<'E'
import tarfile,io,requests,time,collections,scipy.io as sio,sys
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-3/live/data.tar.gz'
t=time.time();r=requests.get(B,stream=True)
tf=tarfile.open(fileobj=r.raw,mode='r|gz')
names=[];ex=[]
for m in tf:
    names.append((m.name,m.size))
    if m.name.endswith('.mat') and len(ex)<3 : 
        ex.append(m.name); d=sio.loadmat(io.BytesIO(tf.extractfile(m).read()),squeeze_me=True,struct_as_record=False)
        print(m.name,m.size,{k:type(v) for k,v in d.items()})
        for k,v in d.items():
            if k[0]=='_':continue
            print(k,getattr(v,'_fieldnames',None))
            for f in getattr(v,'_fieldnames',[]):
                w=getattr(v,f); print('  ',f,type(w),getattr(w,'shape',None))
                if f=='class':
                    for c in w[:3]:
                        print('    c',c._fieldnames, {g:type(getattr(c,g)) for g in c._fieldnames})
                        n=c.ntr
                        print(len(n) if hasattr(n,'__len__') else 1); n0=n[0] if hasattr(n,'__len__') else n
                        print({g:getattr(n0,g) for g in n0._fieldnames})
print(time.time()-t,len(names)); print(names[:5],names[-5:])
import json;json.dump(names,open('names.json','w'))
print(collections.Counter(n.split('/')[-1][:3] for n,_ in names))
E
time v/bin/python t.py | cut -c1-3000
```

```
# CRCNS.org 'pfc-3' dataset files
# To use this for fetching files, comment out files that are
# not needed by putting a '#' as the first character on the line (default mode)
# or put a '+' as the first character to specifiy files to be fetched (+ mode).
# mode='default' (change to '+' for + mode).
 data.tar.gz	223928197 (213.5 MB)
 docs/crcns_pfc-3_data_description.doc	37376 (36.5 KB)
 docs/crcns_pfc-3_data_description.pdf	54013 (52.7 KB)
 FeatureSpatialClass.xlsx	7538 (7.3 KB)
 SummaryDatabase.xlsx	142098 (138.7 KB)
 checksums.md5	351

===== SummaryDatabase.xlsx Pre_SpatialSet (1177, 5)
          0       1        2         3       4
0  Filename  Neuron     Task  Training    Area
1  SCR001_1       1  SPATIAL       PRE  dorsal
2  SCR001_1       2  SPATIAL       PRE  dorsal
3  SCR001_1       3  SPATIAL       PRE  dorsal
4  SCR003_1       8  SPATIAL       PRE  dorsal
5  SCR003_1       9  SPATIAL       PRE  dorsal
[... 130 more lines not kept]
```

```
data/ELV085_2_1808.mat 84416 {'__header__': <class 'bytes'>, '__version__': <class 'str'>, '__globals__': <class 'list'>, 'MatData': <class 'scipy.io.matlab._mio5_params.mat_struct'>}
MatData ['class']
   class <class 'numpy.ndarray'> (8,)
    c ['ntr'] {'ntr': <class 'numpy.ndarray'>}
16
{'Cue_onT': 1.0628, 'Sample_onT': 3.097025, 'Reward_onT': 5.13125, 'trialnum': 6, 'TS': array([], dtype=uint8), 'IsMatch': 1, 'fix': 0, 'cuerate': 0, 'cuedelay': 0, 'samplerate': 0, 'sampledelay': 0}
    c ['ntr'] {'ntr': <class 'numpy.ndarray'>}
16
{'Cue_onT': 1.056025, 'Sample_onT': 3.0902249999999998, 'Reward_onT': 5.1244499999999995, 'trialnum': 11, 'TS': array([], dtype=uint8), 'IsMatch': 0, 'fix': 0, 'cuerate': 0, 'cuedelay': 0, 'samplerate': 0, 'sampledelay': 0}
    c ['ntr'] {'ntr': <class 'numpy.ndarray'>}
16
{'Cue_onT': 1.055525, 'Sample_onT': 3.08975, 'Reward_onT': 5.123975, 'trialnum': 8, 'TS': array([2.129475, 5.317775]), 'IsMatch': 0, 'fix': 0, 'cuerate': 0, 'cuedelay': 0.6666666666666666, 'samplerate': 0, 'sampledelay': 0}
data/ELV287_1_5639.mat 32451 {'__header__': <class 'bytes'>, '__version__': <class 'str'>, '__globals__': <class 'list'>, 'MatData': <class 'scipy.io.matlab._mio5_params.mat_struct'>}
MatData ['class']
   class <class 'numpy.ndarray'> (9,)
    c ['ntr'] {'ntr': <class 'numpy.ndarray'>}
12
{'Cue_onT': 1.1353499999999999, 'Sample_onT': 3.169625, 'Target_onT': 5.203825, 'Reward_onT': 6.187625, 'trialnum': 15, 'Trial_Dir': 1, 'TS': array([4.950000e-03, 6.700000e-03, 3.927500e-02, 6.282500e-02,
       6.795000e-02, 9.717500e-02, 1.059500e-01, 1.147275e+00,
       2.063975e+00, 3.841850e+00, 4.419850e+00, 4.740075e+00,
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > load.py <<'E'
import tarfile,io,requests,time,scipy.io as sio,numpy as np,pandas as pd,collections
from multiprocessing import Pool
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-3/live/data.tar.gz'
def parse(a):
    name,b=a
    try: d=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
    except Exception as e: return name,[],[repr(e)],{}
    rows=[];keys=collections.Counter();info={}
    info['top']=[k for k in d if k[0]!='_']; M=d['MatData']; info['mf']=tuple(M._fieldnames)
    cl=np.atleast_1d(M.__dict__['class']); info['ncl']=len(cl); extra=collections.Counter()
    for ci,c in enumerate(cl):
        for f in c._fieldnames: extra[f]+=1
        if not hasattr(c,'ntr'): continue
        for ti,n in enumerate(np.atleast_1d(c.ntr)):
            if not hasattr(n,'_fieldnames'): continue
            r=dict(cl=ci+1,ti=ti)
            for f in n._fieldnames:
                keys[f]+=1
                v=getattr(n,f)
                if f=='TS': ts=np.atleast_1d(np.asarray(v,float)).ravel(); continue
                r[f]=float(v) if np.size(v)==1 and not isinstance(v,str) and not hasattr(v,'_fieldnames') else (np.nan if np.size(v)==0 else str(type(v))+str(v)[:50])
            r['nsp']=len(ts); r['tmin']=ts.min() if len(ts) else np.nan; r['tmax']=ts.max() if len(ts) else np.nan
            r['unsorted']=bool((np.diff(ts)<0).any())
            c0=r.get('Cue_onT',np.nan); s0=r.get('Sample_onT',np.nan)
            cnt=lambda a,b: int(((ts>=a)&(ts<b)).sum())
            try:
                r['nfix']=cnt(c0-1,c0); r['ncue']=cnt(c0,c0+.5); r['ndel']=cnt(c0+.5,c0+2); r['nsam']=cnt(s0,s0+.5); r['nsd']=cnt(s0+.5,s0+2)
            except TypeError: pass
            r['h']=hash(ts.round(6).tobytes())
            rows.append(r)
    info['extra']=dict(extra)
    return name,rows,dict(keys),info
def gen():
    r=requests.get(B,stream=True)
    for m in (tf:=tarfile.open(fileobj=r.raw,mode='r|gz')):
        if m.isfile(): yield m.name.split('/')[-1],tf.extractfile(m).read()
if __name__=='__main__':
    t=time.time(); dfs=[];inf=[]
    import os; os.environ['PYTHONHASHSEED']='0'
    with Pool(4) as p:
        for name,rows,keys,info in p.imap(parse,gen(),chunksize=20):
            inf.append(dict(file=name,keys=tuple(sorted(keys)) if keys else None,err=None if info else keys,**{k:str(v) for k,v in info.items()}))
            if rows:
                d=pd.DataFrame(rows); d['file']=name; dfs.append(d)
    T=pd.concat(dfs,ignore_index=True);I=pd.DataFrame(inf)
    T.to_pickle('T.pkl');I.to_pickle('I.pkl'); print(time.time()-t,T.shape)
    import resource;print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
PYTHONHASHSEED=0 v/bin/python load.py; cat > e.py <<'E'
import pandas as pd
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',200,'display.max_colwidth',400)
T=pd.read_pickle('T.pkl');I=pd.read_pickle('I.pkl')
print(I['keys'].value_counts(dropna=False)); print(I.err.dropna()); print(I.top.value_counts(),I.mf.value_counts(),I.ncl.value_counts(),I.extra.value_counts().head(20))
print(T.dtypes); print(T.describe().T)
E
v/bin/python e.py
```

```
Exit code 1
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ~~~~^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 48, in mapstar
    return list(map(*args))
  File "/tmp/claude-1001/load.py", line 9, in parse
    info['top']=[k for k in d if k[0]!='_']; M=d['MatData']; info['mf']=tuple(M._fieldnames)
                                                                              ^^^^^^^^^^^^^
AttributeError: 'numpy.ndarray' object has no attribute '_fieldnames'
"""

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/load.py", line 41, in <module>
    for name,rows,keys,info in p.imap(parse,gen(),chunksize=20):
[... 23 more lines not kept]
```

**Agent**

The archive streams in about 5 seconds, so the full dataset can be parsed in memory. A few files have an irregular structure, so I'm making the parser tolerate and report them.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'E'
s=open('load.py').read()
s=s.replace("M=d['MatData']; info","M=d.get('MatData')\n    if not hasattr(M,'_fieldnames'): return name,[],{},dict(info,bad=str(type(M))+str(np.shape(M))+str(M)[:200])\n    info")
s=s.replace("cl=np.atleast_1d(M.__dict__['class'])","cl=np.atleast_1d(M.__dict__.get('class',[]))").replace("for ci,c in enumerate(cl):\n","for ci,c in enumerate(cl):\n        if not hasattr(c,'_fieldnames'): extra['notstruct']+=1; continue\n")
open('load.py','w').write(s)
s=open('e.py').read(); s+="\nif 'bad' in I: print(I[I.bad.notna()][['file','bad']])\n"; open('e.py','w').write(s)
E
PYTHONHASHSEED=0 v/bin/python load.py; v/bin/python e.py
```

```
38.03097677230835 (975470, 29)
0.774944
keys
(Cue_onT, IsMatch, Reward_onT, Sample_onT, TS, cuedelay, cuerate, fix, sampledelay, samplerate, trialnum)                                                            3181
(Cue_onT, IsMatch, Reward_onT, Sample_onT, TS, Target_onT, Trial_Dir, cuedelay, cuerate, fix, sampledelay, samplerate, trialnum)                                     3017
(Cue_onT, IsMatch, Reward_onT, Sample_onT, TS, Target_onT, cuedelay, cuerate, fix, sampledelay, samplerate, trialnum)                                                1643
None                                                                                                                                                                  110
(Cue_onT, IsMatch, Sample_onT, TS, Target_onT, cuedelay, cuerate, fix, sampledelay, samplerate, trialnum)                                                              62
(Cue_onT, IsMatch, Reward_onT, Sample_onT, TS, Trial_Dir, cuedelay, cuerate, fix, sampledelay, samplerate, trialnum)                                                   27
(Cue_onT, IsMatch, Reward_onT, Sample_onT, TS, cue100rate, cuedelay, cuedelay100, cuerate, fix, sample100rate, sampledelay, sampledelay100, samplerate, trialnum)       1
Name: count, dtype: int64
Series([], Name: err, dtype: object)
top
['MatData']    7962
['err_log']      79
Name: count, dtype: int64 mf
('class',)    7931
Name: count, dtype: int64 ncl
8     4142
9     3302
[... 180 more lines not kept]
```

**Agent**

The load takes 38 s for all 975,470 trials. Next I'm surveying coverage by stage, the summary sheets, and possible duplicates.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > s.py <<'E'
import pandas as pd,io,requests,numpy as np,re
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',300,'display.max_colwidth',200)
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-3/live/'
raw=requests.get(B+'SummaryDatabase.xlsx').content; open('sum.bin','wb').write(raw)
d=pd.read_excel(io.BytesIO(raw),sheet_name=None)
print(pd.read_excel(io.BytesIO(raw),sheet_name='Notes',header=None))
S=[]
for k,v in d.items():
    if 'Set' in k: v=v.copy();v['sheet']=k;S.append(v)
S=pd.concat(S,ignore_index=True);S['Task']=S.Task.str.strip();S['Area']=S.Area.str.strip()
S['key']=S.Filename.str.strip().str.upper()+'_'+S.Neuron.astype(str)
S['mon']=S.key.str[:3];S['ses']=S.key.str[3:6].astype(int)
S.to_pickle('S.pkl')
T=pd.read_pickle('T.pkl')
g=T.groupby('file');F=g.agg(ncl=('cl','nunique'),mcl=('cl','max'),n=('cl','size'),targ=('Target_onT',lambda x:x.notna().mean()),match=('IsMatch','mean'),sp=('nsp','sum'),uns=('unsorted','sum'),cue=('Cue_onT','median'),soa=('Sample_onT','median'))
F['soa']-=F.cue
F['key']=F.index.str[:-4].str.upper();F['mon']=F.key.str[:3];F['ses']=F.key.str[3:6].astype(int);F['set']=F.key.str.split('_').str[1];F['neu']=F.key.str.split('_').str[2]
F.to_pickle('F.pkl')
print('dup keys files',F.key.duplicated().sum(),'dup keys sheets',S.key.duplicated().sum());print(S[S.key.duplicated(keep=False)].sort_values('key').head(40))
F['insum']=F.key.map(S.drop_duplicates('key').set_index('key').sheet).fillna('none')
print('sheet rows without file',(~S.key.isin(F.key)).groupby(S.sheet).sum())
print(S[~S.key.isin(F.key)].head(40))
print(S.groupby(['sheet','mon','Area']).agg(n=('key','size'),neu=('Neuron','nunique'),smin=('ses','min'),smax=('ses','max')))
F['passive']=F.targ<.5
print(F.groupby(['mon','insum','set','passive']).agg(files=('key','size'),neu=('neu','nunique'),smin=('ses','min'),smax=('ses','max'),ncl=('ncl',lambda x:dict(x.value_counts()))))
S['stage']=S.sheet.str.split('_').str[0]; S['kind']=S.sheet.str.split('_').str[1].str[:4]
u=S.groupby(['stage','mon','Neuron']).agg(a=('Area','nunique'),area=('Area','first'),k=('kind',lambda x:'+'.join(sorted(set(x)))),ns=('ses','nunique')).reset_index()
print('area conflicts',(u.a>1).sum(),'sessions>1',(u.ns>1).sum()); print(u.groupby(['stage','area','k']).size().unstack()); print(u.groupby(['stage','area']).size()); print(u.groupby(['stage','mon','area']).size().unstack())
x=u.groupby(['mon','Neuron']).stage.nunique();print('neuron in >1 stage',(x>1).sum())
E
v/bin/python s.py
```

```
0    1    2    3    4
0                                    2011-03-31 00:00:00  NaN  NaN  NaN  NaN
1                                                    NaN  NaN  NaN  NaN  NaN
2   Task Variants (SPATIALTIME, FEATURE9_LARGE) excluded  NaN  NaN  NaN  NaN
3                                           Pre Training  ELV  ADR  BEN  SCR
4                    Post Training (after CONJ training)  ELV  ADR  NaN  NaN
5                                                    NaN  NaN  NaN  NaN  NaN
6                                    2011-04-14 00:00:00  NaN  NaN  NaN  NaN
7                                    Duplicates Removed   NaN  NaN  NaN  NaN
8                      Incomplete FEATURE task corrected  NaN  NaN  NaN  NaN
9                                                    NaN  NaN  NaN  NaN  NaN
10                                   2011-04-26 00:00:00  NaN  NaN  NaN  NaN
11                      BEN feature9 sets corrected (9a)  NaN  NaN  NaN  NaN
12                                                   NaN  NaN  NaN  NaN  NaN
13                                   2011-04-30 00:00:00  NaN  NaN  NaN  NaN
14                  Added ADR sets from SPATIAL training  NaN  NaN  NaN  NaN
dup keys files 0 dup keys sheets 37
      Filename  Neuron       Task Training     Area             sheet            key  mon  ses
2171  ADR053_1    6187    SPATIAL     POST  ventral   Post_SpatialSet  ADR053_1_6187  ADR   53
1776  ADR053_1    6187    SPATIAL     POST   dorsal   Post_SpatialSet  ADR053_1_6187  ADR   53
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > dup.py <<'E'
import pandas as pd,numpy as np
T=pd.read_pickle('T.pkl')
T['key']=T.file.str[:-4].str.upper()
# file level duplicates: hash of all trial hashes, excluding near-silent
b=T[T.nsp>=3]
g=b.groupby('h').key.nunique(); m=b[b.h.isin(g[g>1].index)]
pairs={}
for h,k in m.groupby('h').key.unique().items():
    k=sorted(k)
    for i in range(len(k)):
        for j in range(i+1,len(k)): pairs[k[i],k[j]]=pairs.get((k[i],k[j]),0)+1
P=pd.DataFrame([(a,b,n) for (a,b),n in pairs.items()],columns=['a','b','n']); nt=b.groupby('key').size()
P['na']=P.a.map(nt);P['nb']=P.b.map(nt);print(len(P));print(P.sort_values('n',ascending=False).head(80).to_string())
print((P.n>5).sum())
print('unsorted trials',T.unsorted.sum(),T[T.unsorted].key.nunique())
# trial dup within file by trialnum
q=T.duplicated(['key','trialnum'],keep=False);print('same trialnum within file',q.sum(),T[q].key.nunique())
# rates check
for a,bb in [('fix','nfix'),('cuerate','ncue'),('cuedelay','ndel')]:
    r=T[bb]/{'nfix':1,'ncue':.5,'ndel':1.5}[bb]; d=(r-T[a]).abs(); print(a,(d<1e-6).mean(),(d<.05*r+.7).mean(),np.corrcoef(r[d.notna()],T[a][d.notna()])[0,1],d.max())
print(T[(T.Cue_onT>3)|(T.Cue_onT<.9)].groupby('key').agg(n=('cl','size'),c=('Cue_onT','median')).describe())
s=(T.Sample_onT-T.Cue_onT);print(s.describe(percentiles=[.001,.01,.05,.5,.95,.99,.999]))
print((s.round(1)).value_counts().head(20))
E
v/bin/python dup.py
```

```
196
                 a              b    n   na   nb
55   BEN068_2_4534  BEN068_2_4543  241  241  241
19   ELV159_1_2421  ELV159_1_2425  180  180  180
48   ELV162_1_2432  ELV162_1_2436  180  180  180
108  ELV167_1_2461  ELV167_1_2465  180  180  180
135  ELV167_1_2458  ELV167_1_2462  180  180  180
112  ELV165_1_2450  ELV165_1_2454  180  180  180
143  ELV163_1_2443  ELV163_1_2447  180  180  180
134  ELV159_1_2422  ELV159_1_2426  180  180  180
122  ELV162_1_2435  ELV162_1_2439  180  180  180
53   ELV163_1_2442  ELV163_1_2446  179  179  179
150  ELV157_1_2411  ELV157_1_2415  178  178  178
127  ELV165_1_2448  ELV165_1_2452  177  180  177
66   ELV157_1_2413  ELV157_1_2417  175  175  175
72   ELV167_1_2460  ELV167_1_2464  175  175  175
110  ELV159_1_2423  ELV159_1_2427  173  180  173
13   ELV157_1_2412  ELV157_1_2416  173  173  173
144  ELV165_1_2447  ELV165_1_2451  166  166  166
36   ELV157_1_2414  ELV157_1_2418  162  162  162
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > s2.py <<'E'
import pandas as pd,io,numpy as np
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',300)
S=pd.read_pickle('S.pkl');F=pd.read_pickle('F.pkl');T=pd.read_pickle('T.pkl')
R=pd.read_excel('sum.bin',sheet_name='TaskResponses')
c=set(R.CUE.dropna().astype(int));d=set(R.DELAY.dropna().astype(int));print('CUE',len(R.CUE.dropna()),len(c),'DELAY',len(R.DELAY.dropna()),len(d),'both',len(c&d))
S['stage']=S.sheet.str.split('_').str[0]
u=S.groupby(['stage','mon','Neuron']).agg(a=('Area','nunique'),area=('Area','first')).reset_index()
u['c']=u.Neuron.isin(c);u['d']=u.Neuron.isin(d)
print(u.groupby(['stage','area'])[['c','d']].agg(['sum','mean','size']));print(u.groupby(['stage','mon','area'])[['c','d']].agg(['sum','mean','size']))
al=set(u.Neuron);print('listed not in sheets',len(c-al),sorted(c-al)[:50],len(d-al))
F['insum']=F.key.isin(S.key);F['neu']=F.neu.where(F.neu.str.isdigit()); 
b=F[F.mon.isin(['BEN','ADR'])].copy(); b['match']=b.match.round(2)
sn=F.groupby(['mon','ses','set']).agg(n=('key','size'),insum=('insum','sum'),match=('match','mean'),targ=('targ','mean'),ntr=('n','median'),nmin=('neu','min'),nmax=('neu','max'),cue=('cue','median'),soa=('soa','median'),ncl=('mcl','max')).reset_index()
sn.to_pickle('sn.pkl')
print(sn[sn.mon.isin(['BEN','ADR'])].to_string())
E
v/bin/python s2.py
```

```
CUE 1012 1012 DELAY 878 878 both 523
                   c                   d               
                 sum      mean size  sum      mean size
stage   area                                           
Post    dorsal   286  0.451104  634  249  0.392744  634
        ventral   85  0.215736  394  127  0.322335  394
Pre     dorsal   287  0.374185  767  170  0.221643  767
        ventral   55  0.095156  578   80  0.138408  578
SPtrain dorsal     7  0.145833   48   10  0.208333   48
        ventral   13  0.520000   25   10  0.400000   25
                       c                   d               
                     sum      mean size  sum      mean size
stage   mon area                                           
Post    ADR dorsal    64  0.477612  134   54  0.402985  134
            ventral   24  0.347826   69   17  0.246377   69
        ELV dorsal   222  0.444000  500  195  0.390000  500
            ventral   61  0.187692  325  110  0.338462  325
Pre     ADR dorsal    18  0.276923   65   16  0.246154   65
            ventral   12  0.250000   48    7  0.145833   48
        BEN dorsal    55  0.261905  210   41  0.195238  210
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > s3.py <<'E'
import pandas as pd,numpy as np
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',200)
S=pd.read_pickle('S.pkl');F=pd.read_pickle('F.pkl');T=pd.read_pickle('T.pkl')
R=pd.read_excel('sum.bin',sheet_name='TaskResponses');c=set(R.CUE.dropna().astype(int));dl=set(R.DELAY.dropna().astype(int))
S['stage']=S.sheet.str.split('_').str[0]
a=S.groupby(['stage','mon','ses','Neuron']).Area.agg(lambda x:'+'.join(sorted(set(x)))).reset_index();a['c']=a.Neuron.isin(c);a['d']=a.Neuron.isin(dl)
print(a.groupby(['stage','Area'])[['c','d']].agg(['sum','size']));print(a[a.Area.str.contains(r'\+')].to_string())
T['key']=T.file.str[:-4].str.upper();T['soa']=T.Sample_onT-T.Cue_onT;T['mon']=T.key.str[:3];T['ses']=T.key.str[3:6].astype(int)
st=S.drop_duplicates('key').set_index('key').stage;T['stage']=T.key.map(st).fillna('none')
T['rs']=T.Reward_onT-T.Sample_onT
sp=T[~((T.key.str[7]=='2')|(T.key.str[7]=='3'))]
print(T[T.key.str[7]=='1'].groupby(['stage','mon']).rs.describe(percentiles=[.01,.5,.99]))
bad=(T.soa-2.03).abs()>.1
print('odd soa by stage',bad.groupby(T.stage).agg(['sum','size']),T.Sample_onT.isna().groupby(T.stage).sum())
b=T[bad&(T.stage!='none')].groupby('key').agg(n=('soa','size'),m=('soa','median'));b['N']=T.groupby('key').size();print(b.describe(),b[b.n>5].head(40))
print('cue<1',(T.Cue_onT<.999).groupby(T.stage).sum(),T[(T.Cue_onT<.999)&(T.stage!='none')].key.nunique(),T[(T.Cue_onT<.999)].Cue_onT.describe())
q=T[T.Cue_onT>5];print('cue>5',q.groupby('stage').size(),(q.nfix+q.ncue+q.ndel).mean(),q[['key','Cue_onT','tmin','tmax','nsp']].head(10))
# trials counts per class in sheet files
g=T[(T.stage!='none')].groupby(['key','cl']).size();print('trials per class',g.describe(percentiles=[.01,.05,.5,.95]))
k=T[T.stage!='none'].groupby('key').agg(n=('cl','size'),mx=('trialnum','max'),mon=('mon','first'),stage=('stage','first'));k['set']=k.index.str[7];k['r']=k.n/k.mx
ss=k.assign(ses=k.index.str[:6]).drop_duplicates(['ses','set']);print(ss.groupby(['stage','mon','set']).r.describe())
j=T[(T.key.str[7]=='3')&(T.stage=='none')];j=j[j.ncl8] if 'ncl8' in j else j
print(pd.crosstab(j[j.Trial_Dir.notna()].cl,j[j.Trial_Dir.notna()].Trial_Dir)); s1=T[(T.key.str[7]=='1')&T.Trial_Dir.notna()];print(pd.crosstab(s1.cl,s1.Trial_Dir)); print(pd.crosstab(j.cl,j.IsMatch))
E
v/bin/python s3.py
```

```
c         d     
                        sum size  sum size
stage   Area                              
Post    dorsal          283  616  247  616
        dorsal+ventral    3   18    2   18
        ventral          85  394  127  394
Pre     dorsal          287  767  170  767
        ventral          55  578   80  578
SPtrain dorsal            7   48   10   48
        ventral          13   25   10   25
    stage  mon  ses  Neuron            Area      c      d
159  Post  ADR   53    6187  dorsal+ventral  False  False
160  Post  ADR   53    6188  dorsal+ventral  False  False
161  Post  ADR   53    6189  dorsal+ventral  False  False
162  Post  ADR   53    6190  dorsal+ventral  False  False
163  Post  ADR   53    6191  dorsal+ventral  False  False
164  Post  ADR   53    6192  dorsal+ventral   True  False
165  Post  ADR   53    6193  dorsal+ventral  False   True
166  Post  ADR   53    6194  dorsal+ventral  False   True
281  Post  ELV  109    2105  dorsal+ventral  False  False
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > agree.py <<'E'
import pandas as pd,numpy as np
from scipy import stats
S=pd.read_pickle('S.pkl');T=pd.read_pickle('T.pkl')
R=pd.read_excel('sum.bin',sheet_name='TaskResponses');C=set(R.CUE.dropna().astype(int));D=set(R.DELAY.dropna().astype(int))
S['stage']=S.sheet.str.split('_').str[0];S['kind']=np.where(S.Task.str.startswith('SPATIAL'),'sp','fe')
T['key']=T.file.str[:-4].str.upper();T=T[(T.Cue_onT>=.999)]
G={k:v for k,v in T[T.key.isin(S.key)].groupby('key')}
rows=[]
for r in S.drop_duplicates('key').itertuples():
    g=G.get(r.key)
    if g is None: continue
    g=g[g.cl<=(9 if r.kind=='sp' else 8)];cl=g.cl.values;f=g.nfix.values.astype(float)
    o=dict(key=r.key,stage=r.stage,mon=r.mon,n=r.Neuron,kind=r.kind,area=r.Area)
    for e,x in (('c',g.ncue.values/.5),('d',g.ndel.values/1.5)):
        d=x-f
        with np.errstate(all='ignore'):
            tp=lambda v:(v.mean()>0) and (stats.ttest_1samp(v,0).pvalue) if len(v)>1 and v.std()>0 else 1.
            ps=[(tp(d[cl==k]) or 1.) if d[cl==k].size and d[cl==k].mean()>0 else 1. for k in np.unique(cl)]
            m=[x[cl==k].mean() for k in np.unique(cl)];b=np.unique(cl)[int(np.argmax(m))]
            o[e+'any']=min(ps);o[e+'pool']=tp(d) or 1.;o[e+'best']=(tp(d[cl==b]) or 1.)
            gs=[x[cl==k] for k in np.unique(cl)];o[e+'an']=stats.f_oneway(*gs).pvalue if x.std()>0 else 1.
            o[e+'si']=(max(m)-min(m))/(max(m)+min(m)) if max(m)>0 else np.nan
    rows.append(o)
Q=pd.DataFrame(rows);Q.to_pickle('Q.pkl')
A=Q.groupby(['stage','mon','n']).agg({**{e+k:'min' for e in 'cd' for k in('any','pool','best')},'area':'first'}).reset_index()
A['C']=A.n.isin(C);A['D']=A.n.isin(D)
for e,L in (('c','C'),('d','D')):
    for k in ('any','pool','best'):
        for th in (.05,.01,.005,.001):
            s=A[e+k]<th;t=A[A.stage=='Pre'];u=s[t.index]
            print(e,k,th,'agree all %.3f'%(s==A[L]).mean(),'pre D/V n',(u&(t.area=='dorsal')).sum(),(u&(t.area=='ventral')).sum(),'hit %.2f fa %.2f'%(s[A[L]].mean(),s[~A[L]].mean()))
E
time v/bin/python agree.py
```

```
c any 0.05 agree all 0.842 pre D/V n 371 144 hit 0.92 fa 0.19
c any 0.01 agree all 0.867 pre D/V n 231 41 hit 0.65 fa 0.04
c any 0.005 agree all 0.849 pre D/V n 205 21 hit 0.56 fa 0.03
c any 0.001 agree all 0.810 pre D/V n 145 10 hit 0.38 fa 0.01
c pool 0.05 agree all 0.818 pre D/V n 320 103 hit 0.78 fa 0.17
c pool 0.01 agree all 0.839 pre D/V n 266 71 hit 0.70 fa 0.10
c pool 0.005 agree all 0.845 pre D/V n 247 61 hit 0.67 fa 0.08
c pool 0.001 agree all 0.847 pre D/V n 215 44 hit 0.61 fa 0.05
c best 0.05 agree all 0.857 pre D/V n 318 99 hit 0.82 fa 0.13
c best 0.01 agree all 0.842 pre D/V n 201 29 hit 0.55 fa 0.03
c best 0.005 agree all 0.825 pre D/V n 175 14 hit 0.46 fa 0.02
c best 0.001 agree all 0.790 pre D/V n 132 7 hit 0.31 fa 0.01
d any 0.05 agree all 0.734 pre D/V n 351 261 hit 0.92 fa 0.33
d any 0.01 agree all 0.827 pre D/V n 199 111 hit 0.67 fa 0.12
d any 0.005 agree all 0.825 pre D/V n 163 69 hit 0.55 fa 0.08
d any 0.001 agree all 0.804 pre D/V n 86 26 hit 0.33 fa 0.02
d pool 0.05 agree all 0.783 pre D/V n 256 183 hit 0.78 fa 0.22
d pool 0.01 agree all 0.819 pre D/V n 189 127 hit 0.69 fa 0.13
d pool 0.005 agree all 0.826 pre D/V n 171 116 hit 0.65 fa 0.11
d pool 0.001 agree all 0.828 pre D/V n 143 89 hit 0.57 fa 0.08
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > s4.py <<'E'
import pandas as pd,numpy as np
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',200)
S=pd.read_pickle('S.pkl');F=pd.read_pickle('F.pkl');T=pd.read_pickle('T.pkl');T['key']=T.file.str[:-4].str.upper()
R=pd.read_excel('sum.bin',sheet_name='TaskResponses');C=set(R.CUE.dropna().astype(int));D=set(R.DELAY.dropna().astype(int))
S['stage']=S.sheet.str.split('_').str[0]
F['num']=pd.to_numeric(F.neu,errors='coerce');inS=set(S.Neuron)
x=F[F.num.isin(C-inS)].groupby('num').agg(mon=('mon','first'),smin=('ses','min'),smax=('ses','max'),sets=('set',lambda v:''.join(sorted(set(v)))),targ=('targ','max'))
print('CUE-listed unsheeted',len(C-inS),'with file',len(x));print(x.groupby('mon').agg(n=('smin','size'),a=('smin','min'),b=('smax','max')),x.groupby(['mon',x.targ>.5,'sets']).size())
bn=F[(F.mon=='BEN')&~F.neu.isin(S.Neuron.astype(str))];print('BEN unsheeted neurons',bn.num.nunique(),'in CUE',bn[bn.num.isin(C)].num.nunique())
print('listed numbers without any file',len((C|D)-set(F.num.dropna().astype(int))),sorted((C|D)-set(F.num.dropna().astype(int)))[:40])
# number ranges by monkey & stage
print(S.groupby(['stage','mon']).Neuron.agg(['min','max']))
# duplicates, any identical trials (>=5 spikes), share of trials
b=T[T.nsp>=3];m=b[b.h.isin((lambda g:g[g>1].index)(b.groupby('h').key.nunique()))]
pr={}
for h,k in m.groupby('h').key.unique().items():
    k=sorted(k)
    for i in range(len(k)):
        for j in range(i+1,len(k)):pr[k[i],k[j]]=pr.get((k[i],k[j]),0)+1
nt=b.groupby('key').size();P=pd.DataFrame([(a,c,n,n/min(nt[a],nt[c])) for (a,c),n in pr.items()],columns=['a','b','n','fr'])
P['ina']=P.a.isin(S.key);P['inb']=P.b.isin(S.key);print(P.fr.describe());print(P.groupby(['ina','inb']).size());print(P[P.ina&P.inb].to_string())
P['sa']=P.a.str[:6];P['sb']=P.b.str[:6];print('cross session',P[P.sa!=P.sb]);print('pairs in same neuron',(P.a.str.split('_').str[2]==P.b.str.split('_').str[2]).sum());print(P[P.fr<.9])
# odd files
z=T[T.key.isin(S.key)&(T.Cue_onT<.999)];print(z.groupby('key').agg(n=('cl','size'),c=('Cue_onT','median'),rs=('Sample_onT','median'),t=('tmin','min'),nf=('nfix','sum'),nc=('ncue','sum')),S[S.key.isin(z.key)])
z=T[T.key.isin(S.key)&T.Sample_onT.isna()];print(z.groupby('key').size())
# multi files per neuron
S['kind']=np.where(S.Task.str.startswith('SP'),'sp','fe');w=S.drop_duplicates('key').groupby(['stage','Neuron','kind']).Task.agg(list);w=w[w.str.len()>1];print(w.astype(str).groupby(level=[0,2]).value_counts())
# pre files with target
print(F[F.key.isin(S[S.stage=='Pre'].key)&(F.targ>.5)].groupby(['mon','ses','set']).agg(n=('n','size'),r=('targ','mean')))
print(F.key[F.index!=F.index.str.replace('elv','ELV')].size, [f for f in F.index if not __import__('re').fullmatch(r'[A-Za-z]{3}\d{3}_\d_\d+\.mat',f)][:10])
E
v/bin/python s4.py
```

```
CUE-listed unsheeted 279 with file 219
       n   a    b
mon              
ADR    2  21   42
BEN   12  40   65
ELV  200  14  297
SCR    5  23   42 mon  targ   sets
ADR  False  12        1
     True   123       1
BEN  False  12       12
ELV  False  12        7
            123       5
     True   1        10
            12       23
            123     147
            1234      7
            3         1
SCR  False  12        5
dtype: int64
BEN unsheeted neurons 104 in CUE 12
[... 77 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/fbc0bacbf8b6cf36eb8694d58b6157ec/dataviz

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
cd $TMPDIR && cat > s5.py <<'E'
import pandas as pd,numpy as np
S=pd.read_pickle('S.pkl');F=pd.read_pickle('F.pkl');T=pd.read_pickle('T.pkl');T['key']=T.file.str[:-4].str.upper()
R=pd.read_excel('sum.bin',sheet_name='TaskResponses');fn=set(pd.to_numeric(F.neu,errors='coerce').dropna().astype(int))
for c in R: 
    v=[int(x) for x in R[c].dropna() if int(x) not in fn];print(c,'no file',len(v),min(v),max(v))
cc=S.groupby(['mon','ses']).agg(ar=('Area',lambda x:'+'.join(sorted(set(x)))),n=('Neuron','nunique'));print(cc.ar.value_counts(),cc.n.describe())
cj=T[T.key.str[7].isin(['3','4'])&T.Target_onT.notna()];m=cj.groupby('key').agg(m=('IsMatch','mean'),k=('cl','nunique'),mx=('cl','max'));q=m[(m.m<.35)&(m.mx==8)];print('conj files',len(q),q.index.str[:3].value_counts().to_dict())
z=cj[cj.key.isin(q.index)];print(z.groupby('cl').IsMatch.mean())
n=q.index.str[:6]+q.index.str[9:].to_series(index=q.index).values;s=S.assign(k=S.mon+S.ses.astype(str).str.zfill(3)+S.Neuron.astype(str)).drop_duplicates('k').set_index('k').Area;print('conj area',pd.Series(n).map(s).value_counts(dropna=False))
g=T[T.key.isin(S.key)];print('IsMatch class consistency');print(g.IsMatch.isna().sum())
E
v/bin/python s5.py; date -u; sed -n 1,60p $OLDPWD/entries/fouke-2025/omr.py 2>/dev/null | head -5
```

```
CUE no file 60 7010 7354
DELAY no file 70 7010 7354
ar
dorsal            198
ventral           127
dorsal+ventral      3
Name: count, dtype: int64 count    328.000000
mean       7.457317
std        4.330887
min        1.000000
25%        4.000000
50%        7.000000
75%       10.000000
max       21.000000
Name: n, dtype: float64
conj files 265 {'ADR': 227, 'ELV': 38}
cl
1    0.498655
2    0.000000
3    0.497977
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'])
for c in n['cells'][:9]+n['cells'][-2:]: print('---',c['cell_type'],c.get('id'),c['metadata']);print(''.join(c['source'])[:1800])
E
python tools/entry.py -h; grep -n "def check\|problems.append\|errors.append\|err(" tools/entry.py | head -90; cat schemas/attempt.schema.json | head -c 9000; cat questions/README.md | head -20
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
--- markdown 55a2264c {}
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

[... 550 more lines not kept]
```

**Agent**

Structure is clear, so I'm writing the helper module: loader, per-neuron measures, and a grid that runs every reading the claims file names.

**Agent calls Bash**

```bash
mkdir -p entries/meyer-2011 && cd entries/meyer-2011 && cat > pfc3.py <<'E'
"""Loading and measures for the prefrontal recordings of CRCNS pfc-3.

Meyer, Qi, Stanford & Constantinidis (2011), J Neurosci 31:6266-6276,
doi:10.1523/jneurosci.6798-10.2011. Data set crcns:pfc-3/unversioned, doi:10.6080/K0ZW1HVD.

`data.tar.gz` holds one MATLAB file per neuron and stimulus set, with spike times per trial.
`SummaryDatabase.xlsx` gives the area (dorsal, ventral) and training stage of the neurons it lists,
and in its sheet TaskResponses two lists of neuron numbers, CUE and DELAY. Both are streamed and
nothing is written to disk.

Where each parameter comes from
- Windows: 1 s of fixation before the first stimulus, 0.5 s stimulus, 1.5 s delay (paper, Methods,
  "Stimulus presentation in pretraining phase" and "Data analysis").
- Responsive: paired t test against fixation, p < 0.05, increases (Methods, "Data analysis";
  Results, "Visual responses", paragraph 1). Readings resp-any, resp-pooled, resp-best: claims file.
- Selective: one-way ANOVA over nine locations or eight shapes, p < 0.05; SI = (Max - Min)/(Max +
  Min) of the mean rates per stimulus (Methods, "Data analysis").
- stable-cut: ANOVA of the fixation rate over successive blocks, p < 0.05, then the longest run of
  blocks without an effect (claims file, opening comment). The size of a block is not in the paper.
  ASSUMPTION: a block is as many successive correct trials as the set has stimuli, about one
  presentation of each; blocks of twice that size are the variant "cut2".
- A neuron recorded with two sets of one kind: the first set is used (standard choice; about 90
  neurons of 2446). Extra shapes of the sets FEATURE10 and FEATURE20 are left out ("eight shapes").
"""
import io
import itertools
import tarfile
import urllib.request
from multiprocessing import Pool

import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import special, stats

BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-3/live/"
ALPHA = 0.05
SHAPES = {1: "circle", 2: "diamond", 3: "H", 4: "number sign", 5: "plus", 6: "square",
          7: "triangle", 8: "inverted Y"}  # data description, "Feature task"
EPOCHS = {"c": 0.5, "d": 1.5, "e": 1.5}  # first stimulus, first delay, second delay (s)


# ---------------------------------------------------------------- loading

def fetch(name):
    return urllib.request.urlopen(BASE + name).read()


def load_summary():
    """The neurons listed in SummaryDatabase.xlsx, one row per listed file, and the two lists."""
    book = pd.read_excel(io.BytesIO(fetch("SummaryDatabase.xlsx")), sheet_name=None)
    rows = pd.concat([v.assign(sheet=k) for k, v in book.items() if "Set" in k], ignore_index=True)
    rows["task"] = rows.Task.str.strip()
    rows["area"] = rows.Area.str.strip()
    rows["key"] = rows.Filename.str.strip().str.upper() + "_" + rows.Neuron.astype(str)
    rows["monkey"] = rows.key.str[:3]
    rows["session"] = rows.key.str[:6]
    rows["neuron"] = rows.session + "_" + rows.Neuron.astype(str)
    rows["stage"] = rows.sheet.str.split("_").str[0].map({"Pre": "pre", "SPtrain": "spatial", "Post": "all"})
    rows["kind"] = np.where(rows.task.str.startswith("SPATIAL"), "sp", "fe")
    # The digit after FEATURE is the location of the set; sets 10 and 20 are at the fovea (9).
    loc = rows.task.str.extract(r"FEATURE(\d+)")[0].astype(float)
    rows["loc"] = loc.where(loc < 10, 9).where(loc.notna())
    lists = {c: set(book["TaskResponses"][c].dropna().astype(int)) for c in ("CUE", "DELAY")}
    return rows, lists


def _parse(item):
    """One MATLAB file: per trial, times and spike counts in the epochs."""
    name, blob = item
    mat = sio.loadmat(io.BytesIO(blob), squeeze_me=True, struct_as_record=False)
    out = dict(file=name, key=name[:-4].upper(), rows=None)
    data = mat.get("MatData")
    if not hasattr(data, "_fieldnames"):
        return out
    rows = []
    for c, block in enumerate(np.atleast_1d(data.__dict__["class"]), 1):
        for tr in np.atleast_1d(block.ntr):
            if not hasattr(tr, "_fieldnames"):
                continue
            ts = np.atleast_1d(np.asarray(tr.TS, float)).ravel()
            get = lambda f: float(getattr(tr, f)) if np.size(getattr(tr, f, [])) == 1 else np.nan
            cue, sample = get("Cue_onT"), get("Sample_onT")
            n = lambda a, b: int(np.count_nonzero((ts >= a) & (ts < b)))
            rows.append((c, get("trialnum"), cue, sample, get("Target_onT"), get("Reward_onT"), get("IsMatch"),
                         get("fix"), get("cuerate"), get("cuedelay"), len(ts), float((np.diff(ts) < 0).any()),
                         n(cue - 1, cue), n(cue, cue + 0.5), n(cue + 0.5, cue + 2.0), n(sample + 0.5, sample + 2.0),
                         hash(ts.tobytes()) & 0xFFFFFFFFFFFF if len(ts) >= 3 else np.nan))
    if rows:
        out["rows"] = np.array(rows, float)
    return out


COLUMNS = ["cl", "trialnum", "cue", "sample", "target", "reward", "match", "fix_file", "cue_file", "delay_file",
           "spikes", "unsorted", "n_f", "n_c", "n_d", "n_e", "hash"]


def _members():
    with urllib.request.urlopen(BASE + "data.tar.gz") as r, tarfile.open(fileobj=r, mode="r|gz") as tar:
        for m in tar:
            if m.isfile():
                yield m.name.split("/")[-1], tar.extractfile(m).read()


def load_trials(processes=4):
    """All trials of all files (about 40 s), and the names of files without trials."""
    keys, arrays, empty = [], [], []
    with Pool(processes, initializer=_quiet) as pool:
        for o in pool.imap(_parse, _members(), chunksize=20):
            if o["rows"] is None:
                empty.append(o["file"])
            else:
                keys.append(o["key"])
                arrays.append(o["rows"])
    t = pd.DataFrame(np.vstack(arrays), columns=COLUMNS)
    t.insert(0, "key", pd.Categorical.from_codes(np.repeat(np.arange(len(keys)), [len(a) for a in arrays]), keys))
    return t, empty


def _quiet():
    np.seterr(all="ignore")


# ---------------------------------------------------------------- statistics

def _t_up(d):
    """Two-sided paired t test on differences, returned as p when the mean is above 0, else 1."""
    n = len(d)
    if n < 2 or d.mean() <= 0:
        return 1.0
    s = d.std(ddof=1)
    return float(2 * special.stdtr(n - 1, -d.mean() / (s / np.sqrt(n)))) if s > 0 else 1.0


def _anova(x, g):
    """One-way ANOVA p value of x over groups g; 1 when it cannot be computed."""
    _, g = np.unique(g, return_inverse=True)
    n = np.bincount(g)
    k, tot = len(n), len(x)
    if k < 2 or tot <= k:
        return 1.0
    m = np.bincount(g, x) / n
    sw = ((x - m[g]) ** 2).sum()
    sb = (n * (m - x.mean()) ** 2).sum()
    if sw <= 0:
        return 1.0
    return float(special.fdtrc(k - 1, tot - k, (sb / (k - 1)) / (sw / (tot - k))))


def stable_trials(fix, size):
    """Indices kept: all when the fixation rate does not differ over blocks, else the longest stable run."""
    n = max(len(fix) // size, 1)
    block = np.minimum(np.arange(len(fix)) // size, n - 1)
    if n < 2 or _anova(fix, block) >= ALPHA:
        return np.arange(len(fix))
    for length in range(n - 1, 0, -1):
        best = None
        for a in range(n - length + 1):
            idx = np.flatnonzero((block >= a) & (block < a + length))
            p = _anova(fix[idx], block[idx])
            if p >= ALPHA and (best is None or p > best[0]):
                best = (p, idx)
        if best:
            return best[1]
    return np.arange(len(fix))


def _measure(args):
    """All measures of one file for one treatment of unstable trials."""
    key, kind, stab, a = args
    cl, f, soa, cue = a[:, 0], a[:, 2], a[:, 6], a[:, 7]
    keep = (cue >= 0.999) & (soa > 1.9)  # a full fixation period and a full first delay
    a = a[keep][np.argsort(a[keep, 1], kind="stable")]
    out = dict(key=key, stab=stab, n_file=len(keep), n_window=int(keep.sum()))
    if len(a) < 10:
        return out
    if stab != "all":
        a = a[stable_trials(a[:, 2], len(np.unique(a[:, 0])) * (2 if stab == "cut2" else 1))]
    out["n_stable"] = len(a)
    a = a[a[:, 0] <= (9 if kind == "sp" else 8)]
    cl, f = a[:, 0].astype(int), a[:, 2]
    classes = np.unique(cl)
    out.update(n=len(a), classes=len(classes), fix=f.mean())
    for e, col in (("c", 3), ("d", 4), ("e", 5)):
        x = a[:, col] / EPOCHS[e]
        d = x - f
        means = np.array([x[cl == k].mean() for k in classes])
        out[e + "_any"] = min(_t_up(d[cl == k]) for k in classes)
        out[e + "_pooled"] = _t_up(d)
        out[e + "_best"] = _t_up(d[cl == classes[means.argmax()]])
        if e == "e":
            continue
        out[e + "_p"] = _anova(x, cl)
        out[e + "_si"] = (means.max() - means.min()) / (means.max() + means.min()) if means.max() > 0 else np.nan
        out[e + "_all"] = means.mean()
        out[e + "_m"] = dict(zip(classes.tolist(), means))
    best = max(out["c_m"], key=out["c_m"].get)
    worst = min(out["c_m"], key=out["c_m"].get)
    out.update(best=best, worst=worst, c_hi=out["c_m"][best], c_lo=out["c_m"][worst], d_hi=out["d_m"][best],
               f_hi=f[cl == best].mean())
    return out


def measure_files(trials, listed, stabs=("cut", "all", "cut2"), processes=4):
    """Measures of every listed file, for each treatment of unstable trials."""
    listed = listed.drop_duplicates("key").set_index("key")
    t = trials[trials.key.isin(listed.index)].copy()
    t["soa"] = t["sample"] - t.cue
    cols = ["cl", "trialnum", "n_f", "n_c", "n_d", "n_e", "soa", "cue"]
    jobs = [(k, listed.kind[k], s, g[cols].to_numpy()) for k, g in t.groupby("key", observed=True) for s in stabs]
    with Pool(processes, initializer=_quiet) as pool:
        m = pd.DataFrame(pool.map(_measure, jobs, chunksize=50))
    return m.join(listed[["neuron", "Neuron", "monkey", "session", "stage", "kind", "loc", "task"]], on="key")


def neuron_table(files, listed, stab):
    """One row per listed neuron, the first set of each kind side by side (columns sp_..., fe_...)."""
    areas = listed.groupby("neuron").area.agg(lambda x: "+".join(sorted(set(x))))
    base = listed.drop_duplicates("neuron").set_index("neuron")[["Neuron", "monkey", "session", "stage"]]
    base["area"] = areas
    f = files[(files.stab == stab) & files.classes.notna()].sort_values("key")
    for kind in ("sp", "fe"):
        g = f[f.kind == kind].drop_duplicates("neuron").set_index("neuron")
        base = base.join(g.drop(columns=["stab", "Neuron", "monkey", "session", "stage", "kind"]).add_prefix(kind + "_"))
        base[kind] = base[kind + "_c_p"].notna()
    return base


def chi2(k1, n1, k2, n2, yates=False):
    """Chi-square test p value of a 2 x 2 table of k of n in two groups."""
    t = np.array([[k1, n1 - k1], [k2, n2 - k2]], float)
    if (t.sum(0) == 0).any() or (t.sum(1) == 0).any():
        return np.nan
    return float(stats.chi2_contingency(t, correction=yates)[1])


def ttest(a, b, welch=False):
    return float(stats.ttest_ind(a, b, equal_var=not welch)[1]) if min(len(a), len(b)) > 1 else np.nan


def anova2(y, a, b, kind):
    """Two-way ANOVA with interaction, sums of squares of type 2 or 3: p of a, of b, of a x b."""
    a, b = np.where(a, 1.0, -1.0), np.where(b, 1.0, -1.0)
    cols = {"a": a, "b": b, "ab": a * b}
    rss = lambda names: float(np.sum((y - (X := np.column_stack([np.ones(len(y))] + [cols[n] for n in names]))
                                      @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2))
    full, df = rss(["a", "b", "ab"]), len(y) - 4
    pairs = {"a": (["b"], ["a", "b"]), "b": (["a"], ["a", "b"])} if kind == 2 else \
        {"a": (["b", "ab"], ["a", "b", "ab"]), "b": (["a", "ab"], ["a", "b", "ab"])}
    pairs["ab"] = (["a", "b"], ["a", "b", "ab"])
    return [float(special.fdtrc(1, df, (rss(s) - rss(l)) / (full / df))) for s, l in pairs.values()]


# ---------------------------------------------------------------- selections and readings

AXES = dict(resp=["any", "pooled", "best"], stab=["cut", "all"], count=["all", "both"], base=["either", "set"],
            pre=["same", "four"], test=["student", "welch"], corr=[False, True], delay=["first", "either"],
            avg=["all", "best"])
MAIN = {k: v[0] for k, v in AXES.items()} | {"area": "drop"}


class Data:
    """Selections under a reading `c`, a dict over AXES.

    `area` says what is done with neurons listed under both areas: drop, dorsal or ventral.
    `resp` may also be "list": the neurons in the data set's own CUE and DELAY lists.
    """

    def __init__(self, files, listed, lists):
        self.tables = {s: neuron_table(files, listed, s) for s in ("cut", "all", "cut2")}
        self.lists, self.cache = lists, {}

    def table(self, c):
        k = (c["stab"], c["resp"], c["count"], c["delay"], c["area"])
        if k not in self.cache:
            t = self.tables[c["stab"]].copy()
            t = t[(t.sp & t.fe) if c["count"] == "both" else (t.sp | t.fe)]
            both = t.area == "dorsal+ventral"
            t = t[~both] if c["area"] == "drop" else t.assign(area=t.area.where(~both, c["area"]))
            for e in "cd":
                for s in ("sp", "fe"):
                    if c["resp"] == "list":
                        t[f"{s}_{e}_resp"] = t.Neuron.isin(self.lists["CUE" if e == "c" else "DELAY"]) & t[s]
                    else:
                        r = t[f"{s}_{e}_{c['resp']}"] < ALPHA
                        if e == "d" and c["delay"] == "either":
                            r |= t[f"{s}_e_{c['resp']}"] < ALPHA
                        t[f"{s}_{e}_resp"] = r
                t[e + "_resp"] = t[f"sp_{e}_resp"] | t[f"fe_{e}_resp"]
            self.cache[k] = t
        return self.cache[k]

    def group(self, c, stage, area=None, monkeys=None):
        """Neurons of a stage and area. Before training, pre-same keeps EL and AD unless told otherwise."""
        t = self.table(c)
        t = t[t.stage == stage]
        if area:
            t = t[t.area == area]
        return t[t.monkey.isin(monkeys)] if monkeys else t

    def base(self, t, c, e, s):
        """Neurons a selectivity share or mean SI is taken over: responsive, and recorded with set s."""
        return t[t[s] & (t[e + "_resp"] if c["base"] == "either" else t[f"{s}_{e}_resp"])]


def pct(k, n):
    return 100 * k / n if n else np.nan


def ok(value, expected, tol):
    return bool(abs(value - expected) <= tol + 1e-9)


def run_grid(axes, fn, **fixed):
    """fn(c) under every combination of the named axes; the first combination is the main reading."""
    rows = []
    for combo in itertools.product(*axes.values()):
        c = MAIN | fixed | dict(zip(axes, combo))
        c["main"] = all(v == ax[0] for v, ax in zip(combo, axes.values()))
        rows.append(dict(zip(axes, combo)) | fn(c))
    return pd.DataFrame(rows)


NAMES = {2: "reproduced", 1: "partially reproduced", 0: "not reproduced"}


def report(axes, fn, listed=True, show=4):
    """Print the main reading, the best-matching readings and the variants; return the grid.

    fn returns `status` (2, 1, 0: what the criterion says for that combination) and the values.
    The variants (the data set's own list of responsive neurons, and neurons with two areas counted
    as dorsal or as ventral) are shown and do not decide.
    """
    fmt = lambda d: d.to_string(index=False, float_format=lambda v: f"{v:.3g}")
    g = run_grid(axes, fn)
    n = g.status.value_counts()
    print(f"{len(g)} combinations of readings: " + ", ".join(f"{NAMES[s]} in {n.get(s, 0)}" for s in (2, 1, 0)))
    print("\nMain reading:\n" + fmt(g.iloc[:1]))
    top = g[g.status == g.status.max()]
    if len(g) > 1:
        print(f"\nBest status ({NAMES[g.status.max()]}), first {min(show, len(top))} of {len(top)}:\n" + fmt(top.head(show)))
        num = g.drop(columns=list(axes)).select_dtypes("number").drop(columns="status")
        print("\nRange over all combinations:\n" + num.agg(["min", "max"]).to_string(float_format=lambda v: f"{v:.3g}"))
    if listed:
        v = run_grid({k: (["list"] if k == "resp" else a) for k, a in axes.items()}, fn)
        print(f"\nVariant, the data set's own CUE and DELAY lists as the responsive neurons "
              f"(best status {NAMES[v.status.max()]}, {(v.status == v.status.max()).sum()} of {len(v)}):\n"
              + fmt(v.sort_values("status", ascending=False, kind="stable").head(1)))
    for area in ("dorsal", "ventral"):
        v = run_grid(axes, fn, area=area)
        print(f"Variant, neurons listed under both areas counted as {area}: best status {NAMES[v.status.max()]} "
              f"({(v.status == v.status.max()).sum()} combinations), main reading {NAMES[v.status.iloc[0]]}")
    print(f"\nOutcome by the criterion: {NAMES[g.status.max()]}")
    return g
E
cat > requirements.in <<'E'
matplotlib
numpy
openpyxl
pandas
scipy
E
cat > entry.yaml <<'E'
schema_version: 1
name: meyer-2011
type: reproduction
title: Stimulus selectivity in dorsal and ventral prefrontal cortex before and after training (Meyer et al. 2011)
description: Tests the findings of Meyer, Qi, Stanford and Constantinidis (2011) on CRCNS pfc-3, single
  neurons of four monkeys in dorsal and ventral prefrontal cortex. It compares responsiveness and
  selectivity for location and shape between areas before training, and before and after training in
  three working memory tasks. The recordings after spatial training of one of two monkeys, and the
  position of neurons within dorsal cortex, are not in the data set.
license: Apache-2.0
notebooks:
- path: reproduce_meyer_2011.ipynb
  title: Reproducing Meyer et al. (2011) from CRCNS pfc-3
  runtime_minutes: 4
helpers:
- pfc3.py
related:
- id: crcns:pfc-3/unversioned
  relation: uses_data
- id: doi:10.1523/jneurosci.6798-10.2011
  relation: reproduces
E
cat > $TMPDIR/dev.py <<'E'
import sys,time,pickle;sys.path.insert(0,'entries/meyer-2011')
import pfc3
t0=time.time();L,li=pfc3.load_summary();T,em=pfc3.load_trials();print(time.time()-t0,T.shape,len(em))
F=pfc3.measure_files(T,L);print(time.time()-t0,F.shape)
import os;pickle.dump((L,li,T,em,F),open(os.environ['TMPDIR']+'/dev.pkl','wb'))
print(F.groupby('stab')[['n_file','n_window','n_stable','n']].sum(),F.classes.value_counts(dropna=False))
D=pfc3.Data(F,L,li)
for r in('any','pooled','best','list'):
  for s in ('cut','all','cut2'):
    t=D.table(pfc3.MAIN|dict(resp=r,stab=s));print(r,s,t.groupby(['stage','area'])[['c_resp','d_resp']].agg(['sum','mean']).round(3).values.tolist())
print(t.groupby(['stage','area']).size())
E
cd ../..; $TMPDIR/v/bin/python $TMPDIR/dev.py; grep -A30 "Categorical" /tmp/claude-1001/bundled-skills/*/*/dataviz/references/palette.md | grep '#' | head -12; date -u
```

```
25.450243949890137 (975470, 18) 110
33.67973470687866 (13653, 39)
      n_file  n_window  n_stable         n
stab                                      
all   580401    579990  579990.0  563967.0
cut   580401    579990  527781.0  514783.0
cut2  580401    579990  510727.0  498183.0 classes
8.0    6890
9.0    6751
NaN       9
7.0       3
Name: count, dtype: int64
any cut [[321.0, 0.521, 325.0, 0.528], [120.0, 0.305, 217.0, 0.551], [357.0, 0.467, 359.0, 0.47], [133.0, 0.23, 252.0, 0.436], [9.0, 0.188, 13.0, 0.271], [13.0, 0.52, 8.0, 0.32]]
any all [[335.0, 0.544, 332.0, 0.539], [124.0, 0.315, 215.0, 0.546], [369.0, 0.483, 348.0, 0.455], [141.0, 0.244, 260.0, 0.45], [10.0, 0.208, 14.0, 0.292], [11.0, 0.44, 10.0, 0.4]]
any cut2 [[327.0, 0.531, 319.0, 0.518], [122.0, 0.31, 220.0, 0.558], [359.0, 0.47, 345.0, 0.452], [120.0, 0.208, 258.0, 0.446], [11.0, 0.229, 13.0, 0.271], [11.0, 0.44, 7.0, 0.28]]
pooled cut [[293.0, 0.476, 267.0, 0.433], [112.0, 0.284, 169.0, 0.429], [315.0, 0.412, 257.0, 0.336], [95.0, 0.164, 180.0, 0.311], [8.0, 0.167, 9.0, 0.188], [7.0, 0.28, 2.0, 0.08]]
pooled all [[296.0, 0.481, 267.0, 0.433], [111.0, 0.282, 167.0, 0.424], [319.0, 0.418, 252.0, 0.33], [101.0, 0.175, 180.0, 0.311], [10.0, 0.208, 9.0, 0.188], [5.0, 0.2, 3.0, 0.12]]
pooled cut2 [[295.0, 0.479, 264.0, 0.429], [110.0, 0.279, 176.0, 0.447], [311.0, 0.407, 252.0, 0.33], [97.0, 0.168, 178.0, 0.308], [10.0, 0.208, 8.0, 0.167], [3.0, 0.12, 1.0, 0.04]]
best cut [[272.0, 0.442, 250.0, 0.406], [91.0, 0.231, 132.0, 0.335], [307.0, 0.402, 253.0, 0.331], [88.0, 0.152, 143.0, 0.247], [6.0, 0.125, 1.0, 0.021], [7.0, 0.28, 5.0, 0.2]]
best all [[283.0, 0.459, 265.0, 0.43], [94.0, 0.239, 135.0, 0.343], [315.0, 0.412, 249.0, 0.326], [95.0, 0.164, 143.0, 0.247], [7.0, 0.146, 3.0, 0.062], [6.0, 0.24, 6.0, 0.24]]
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cells.py <<'E'
C=[]  # (claim ids, code)
SETUP='''
R = dict(resp=pfc3.AXES["resp"], stab=pfc3.AXES["stab"])  # responsiveness test, unstable trials
N = R | dict(count=pfc3.AXES["count"])                    # and the neurons counted
B = R | dict(base=pfc3.AXES["base"])                      # and the base of percentages and mean SI
PRE = dict(pre=pfc3.AXES["pre"])                          # pretraining group: same monkeys or all four
TEST = dict(test=pfc3.AXES["test"])                       # Student or Welch
CORR = dict(corr=pfc3.AXES["corr"])                       # continuity correction of the chi-square test
DELAY = dict(delay=pfc3.AXES["delay"])                    # first delay, or either delay
AREAS = ("dorsal", "ventral")
SETS = {"sp": "location", "fe": "shape"}
SAME = ["ELV", "ADR"]                                     # monkeys EL and AD, trained in all tasks
ok, pct, chi2, ttest, report = pfc3.ok, pfc3.pct, pfc3.chi2, pfc3.ttest, pfc3.report
results = {}


def grp(c, stage, area=None):
    """Neurons of a stage; before training the monkeys are those of the reading pre-same or pre-four."""
    return D.group(c, stage, area, SAME if stage == "pre" and c.get("use_pre") and c["pre"] == "same" else None)


def resp(c, stage, area, e):
    t = grp(c, stage, area)
    return int(t[e + "_resp"].sum()), len(t)


def sel(c, stage, area, e, s):
    t = D.base(grp(c, stage, area), c, e, s)
    return int((t[f"{s}_{e}_p"] < 0.05).sum()), len(t)


def si(c, stage, area, e, s):
    return D.base(grp(c, stage, area), c, e, s)[f"{s}_{e}_si"].dropna().to_numpy()


def split(what, e, stages=("pre",), s=None):
    """The main reading by monkey: 'resp' share responsive, 'sel' share selective, 'si' mean index."""
    rows = []
    for stage in stages:
        for (area, monkey), t in D.group(pfc3.MAIN, stage).groupby(["area", "monkey"]):
            if what == "resp":
                rows.append((stage, area, monkey, "responsive", len(t), int(t[e + "_resp"].sum()), pct(t[e + "_resp"].sum(), len(t))))
                continue
            for k in ([s] if s else ["sp", "fe"]):
                b = D.base(t, pfc3.MAIN, e, k)
                if what == "sel":
                    rows.append((stage, area, monkey, SETS[k], len(b), int((b[f"{k}_{e}_p"] < .05).sum()), pct((b[f"{k}_{e}_p"] < .05).sum(), len(b))))
                else:
                    rows.append((stage, area, monkey, SETS[k], len(b), "", b[f"{k}_{e}_si"].mean()))
    print("\\nBy monkey, main reading:")
    print(pd.DataFrame(rows, columns=["stage", "area", "monkey", "of", "n", "count", {"si": "mean SI"}.get(what, "%")]).round(2).to_string(index=False))
'''
def add(ids,code): C.append((ids.split(),code.strip('\n')))
def inc(cid,e,exp,delay=''):
    add(cid,f'''
def fn(c):
    (kd, nd), (kv, nv) = resp(c, "pre", "dorsal", "{e}"), resp(c, "pre", "ventral", "{e}")
    p, d, v = chi2(kd, nd, kv, nv, c["corr"]), pct(kd, nd), pct(kv, nv)
    test = p < 0.05 and d > v
    return dict(status=2 if test and ok(d, {exp[0]}, {exp[1]}) and ok(v, {exp[2]}, {exp[3]}) else int(test),
                dorsal=d, ventral=v, n_dorsal=kd, of_dorsal=nd, n_ventral=kv, of_ventral=nv, p=p)

results["{cid}"] = report(N | CORR{delay}, fn)
split("resp", "{e}")
''')
def selinc(cid,e,s,stage,exp,delay='',base='B',partial='test'):
    add(cid,f'''
def fn(c):
    (kd, nd), (kv, nv) = sel(c, "{stage}", "dorsal", "{e}", "{s}"), sel(c, "{stage}", "ventral", "{e}", "{s}")
    p, d, v = chi2(kd, nd, kv, nv, c["corr"]), pct(kd, nd), pct(kv, nv)
    test = p < 0.05 and d > v
    return dict(status=2 if test and ok(d, {exp[0]}, {exp[1]}) and ok(v, {exp[2]}, {exp[3]}) else int(test),
                dorsal=d, ventral=v, n_dorsal=kd, of_dorsal=nd, n_ventral=kv, of_ventral=nv, p=p)

results["{cid}"] = report(B | CORR{delay}, fn)
split("sel", "{e}", ("{stage}",), "{s}")
''')
def simean(cid,e,s,stage,cond,sign='>',delay='',partial='int(test)'):
    add(cid,f'''
def fn(c):
    d, v = si(c, "{stage}", "dorsal", "{e}", "{s}"), si(c, "{stage}", "ventral", "{e}", "{s}")
    p, md, mv = ttest(d, v, c["test"] == "welch"), d.mean(), v.mean()
    test = p < 0.05 and md {sign} mv
    return dict(status=2 if test and {cond} else {partial}, dorsal=md, ventral=mv, n_dorsal=len(d), n_ventral=len(v), p=p)

results["{cid}"] = report(B | TEST{delay}, fn)
split("si", "{e}", ("{stage}",), "{s}")
''')
inc('fig3a-visual-incidence-pre','c',(37,3.7,9,.9))
selinc('spatial-incidence-pre','c','sp','pre',(70,7,25,2.5))
simean('fig5a-spatial-si-pre','c','sp','pre','ok(mv, 0.55, 0.055)')
add('shape-incidence-no-difference-pre','''
def fn(c):
    (kd, nd), (kv, nv) = sel(c, "pre", "dorsal", "c", "fe"), sel(c, "pre", "ventral", "c", "fe")
    p = chi2(kd, nd, kv, nv, c["corr"])
    return dict(status=2 if p >= 0.05 else 0, dorsal=pct(kd, nd), ventral=pct(kv, nv), n_dorsal=kd, of_dorsal=nd,
                n_ventral=kv, of_ventral=nv, p=p)

results["shape-incidence-no-difference-pre"] = report(dict(resp=["any"]), fn)  # the main reading alone decides
print("\\nEvery other reading (shown, not deciding), with stable-cut on blocks of twice the size as cut2:")
print(pfc3.run_grid(N | dict(stab=["cut", "all", "cut2"], base=["either", "set"]) | CORR, fn)
      .groupby(["resp", "stab", "base"])[["dorsal", "ventral", "p"]].agg(["min", "max"]).round(3).to_string())
split("sel", "c", ("pre",), "fe")
''')
simean('fig5a-shape-si-pre','c','fe','pre','ok(mv, 0.49, 0.049)','<')
add('shape-si-pre-spatially-selective shape-si-pre-fovea','''
shape_files = {s: files[(files.kind == "fe") & (files.stab == s) & (files.stage == "pre")].dropna(subset=["c_si"])
               .sort_values("key") for s in ("cut", "all")}
RELATIVE = dict(relative=["dorsal", "ventral", "mean"])  # what the percentage difference is divided by


def shape_si(c, selective):
    """Shape SI of responsive neurons, dorsal and ventral. Spatially selective ones with the feature set
    at a location above 50% of the neuron's maximum, or the others with the set at the fovea."""
    t = D.group(c, "pre")
    t = t[t.sp & t.fe & (t.c_resp if c["base"] == "either" else t.fe_c_resp)]
    t = t[(t.sp_c_p < 0.05) == selective]
    f = shape_files[c["stab"]]
    f = f[f.neuron.isin(t.index)].copy()
    if selective:
        rate = t.sp_c_m.to_dict()
        f = f[[rate[n].get(int(loc), -1) > 0.5 * max(rate[n].values()) for n, loc in zip(f.neuron, f["loc"])]]
    else:
        f = f[f["loc"] == 9]
    f = f.drop_duplicates("neuron").set_index("neuron")
    f["area"] = t.area
    return f


def compare(c, selective):
    f = shape_si(c, selective)
    d, v = f[f.area == "dorsal"].c_si, f[f.area == "ventral"].c_si
    over = {"dorsal": d.mean(), "ventral": v.mean(), "mean": (d.mean() + v.mean()) / 2}[c.get("relative", "dorsal")]
    return dict(dorsal=d.mean(), ventral=v.mean(), n_dorsal=len(d), n_ventral=len(v),
                diff_pct=100 * (v.mean() - d.mean()) / over, p=ttest(d, v, c["test"] == "welch"))


def fn(c):
    r = compare(c, True)
    test = r["p"] < 0.05 and r["ventral"] > r["dorsal"]
    return dict(status=2 if test and ok(r["diff_pct"], 25, 2.5) else int(test)) | r

results["shape-si-pre-spatially-selective"] = report(B | TEST | RELATIVE, fn)
print("\\nBy monkey, main reading:")
print(shape_si(pfc3.MAIN, True).groupby(["area", "monkey"]).c_si.agg(["size", "mean"]).round(3).to_string())
''')
add('shape-si-pre-fovea','''
def fn(c):
    r, other = compare(c, False), compare(c, True)["diff_pct"]
    test = r["p"] < 0.05 and r["ventral"] > r["dorsal"]
    return dict(status=2 if test and ok(r["diff_pct"], 31, 3.1) and r["diff_pct"] > other else int(test)) | r | dict(diff_selective=other)

results["shape-si-pre-fovea"] = report(B | TEST | RELATIVE, fn)
print("\\nBy monkey, main reading:")
print(shape_si(pfc3.MAIN, False).groupby(["area", "monkey"]).c_si.agg(["size", "mean"]).round(3).to_string())
''')
add('fig4-example-neuron','''
ORDERS = {"columns": ["plus", "number sign", "H", "inverted Y", "square", "triangle", "diamond", "circle"],
          "rows": ["plus", "square", "number sign", "triangle", "H", "diamond", "inverted Y", "circle"]}
found = []
for stab in ("cut", "all"):
    t = D.group(pfc3.MAIN | dict(stab=stab), "pre", "dorsal")
    f = files[(files.kind == "fe") & (files.stab == stab) & (files["loc"] == 1) & (files.c_p < 0.05)]
    t = t[(t.sp_c_p < 0.05) & (t.sp_best == 1)]
    f = f[f.neuron.isin(t.index)]
    for r in f.itertuples():
        order = [pfc3.SHAPES[k] for k in sorted(r.c_m, key=r.c_m.get, reverse=True)]
        rho = {k: stats.spearmanr([o.index(s) for s in o], [order.index(s) for s in o])[0] for k, o in ORDERS.items()}
        found.append(dict(stab=stab, neuron=r.neuron, spatial_p=t.sp_c_p[r.neuron], shape_p=r.c_p, best_shape=order[0], worst_shape=order[-1],
                          rho_columns=rho["columns"], rho_rows=rho["rows"], exact=order in ORDERS.values(), order=", ".join(order)))
found = pd.DataFrame(found)
print("Dorsal neurons before training, selective for location (best: right) and shape (set shown at the right):")
print(found.groupby("stab").agg(neurons=("neuron", "size"), exact_order=("exact", "sum"),
                                plus_first_circle_last=("order", lambda o: sum(x.startswith("plus") and x.endswith("circle") for x in o))).to_string())
top = found.assign(rho=found[["rho_columns", "rho_rows"]].max(axis=1)).sort_values("rho", ascending=False).head(6)
print("\\nClosest orders:\\n" + top.round(4).to_string(index=False))
''')
add('integrative-neurons-all-monkeys','''
def fn(c):
    t = D.group(c, "pre")
    t = t[t.c_resp]
    both = t[t.sp & t.fe & (t.sp_c_p < 0.05) & (t.fe_c_p < 0.05)].monkey.value_counts()
    ds, vs = int((t[t.area == "dorsal"].fe_c_p < 0.05).sum()), int((t[t.area == "ventral"].sp_c_p < 0.05).sum())
    n = {m: int(both.get(m, 0)) for m in ("ADR", "BEN", "ELV", "SCR")}
    return dict(status=2 if min(n.values()) and ds and vs else int(bool(ds and vs))) | n | dict(dorsal_shape=ds, ventral_location=vs)

results["integrative-neurons-all-monkeys"] = report(N, fn)
''')
inc('fig3a-delay-incidence-pre','d',(22,2.2,14,1.4),' | DELAY')
selinc('delay-spatial-incidence-pre','d','sp','pre',(43,4.3,4,.5),' | DELAY')
simean('delay-spatial-si-pre','d','sp','pre','ok(md, 0.43, 0.043) and ok(mv, 0.30, 0.03)','>',' | DELAY')
add('delay-shape-incidence-pre','''
def fn(c):
    (kd, nd), (kv, nv) = sel(c, "pre", "dorsal", "d", "fe"), sel(c, "pre", "ventral", "d", "fe")
    d, v = pct(kd, nd), pct(kv, nv)
    return dict(status=2 if ok(d, 27, 2.7) and ok(v, 9, 0.9) else int(c["main"] and d > v), dorsal=d, ventral=v,
                n_dorsal=kd, of_dorsal=nd, n_ventral=kv, of_ventral=nv, p=chi2(kd, nd, kv, nv))

results["delay-shape-incidence-pre"] = report(B | DELAY, fn)
split("sel", "d", ("pre",), "fe")
''')
add('fig3c-visual-incidence-post','''
def fn(c):
    (kd, nd), (kv, nv) = resp(c, "all", "dorsal", "c"), resp(c, "all", "ventral", "c")
    d, v = pct(kd, nd), pct(kv, nv)
    return dict(status=2 if ok(d, 47, 4.7) and ok(v, 22, 2.2) else int(c["main"] and d > v), dorsal=d, ventral=v,
                n_dorsal=kd, of_dorsal=nd, n_ventral=kv, of_ventral=nv)

results["fig3c-visual-incidence-post"] = report(N, fn)
split("resp", "c", ("all",))
''')
RATE='''
def change(c, col, stage="all", lower=None):
    """Mean of a rate over responsive neurons before and after training, per area and set."""
    out = {}
    for area in AREAS:
        for s in SETS:
            a, b = (grp(c | dict(use_pre=True), g, area) for g in ("pre", stage))
            a, b = (D.base(x, c, "c", s) for x in (a, b))
            f = (lambda t: t[f"{s}_{col}"] - t[f"{s}_{lower}"]) if lower else (lambda t: t[f"{s}_{col}"])
            out[area, s] = f(a), f(b)
    return out


def rate_table(c, col):
    print("\\nMain reading, mean rate (spikes/s) before and after:")
    print(pd.DataFrame([(a, SETS[s], len(x), len(y), x.mean(), y.mean(), y.mean() - x.mean(), ttest(x, y))
                        for (a, s), (x, y) in change(c, col).items()],
                       columns=["area", "set", "n_before", "n_after", "before", "after", "change", "p"]).round(3).to_string(index=False))
    rows = [(stage, area, m, SETS[s], len(b), b[f"{s}_{col}"].mean()) for stage in ("pre", "all")
            for (area, m), t in D.group(c, stage).groupby(["area", "monkey"]) for s in SETS for b in [D.base(t, c, "c", s)]]
    print("\\nBy monkey:\\n" + pd.DataFrame(rows, columns=["stage", "area", "monkey", "set", "n", "rate"]).round(2)
          .pivot_table(index=["area", "monkey", "set"], columns="stage", values=["n", "rate"]).to_string())
'''
add('fig8-stimulus-rate-post',RATE+'''

def fn(c):
    m = {k: y.mean() - x.mean() for k, (x, y) in change(c, "c_all" if c["avg"] == "all" else "c_hi").items()}
    ventral = m["ventral", "sp"] > 0 and m["ventral", "fe"] > 0
    full = min(m.values()) > 0 and all(m["ventral", s] > m["dorsal", s] for s in SETS)
    return dict(status=2 if full else int(ventral)) | {f"{a}_{SETS[s]}": v for (a, s), v in m.items()}

AVG = dict(avg=pfc3.AXES["avg"])
results["fig8-stimulus-rate-post"] = report(AVG | PRE | B, fn)
rate_table(pfc3.MAIN, "c_all")
''')
add('fig8-baseline-erodes-contrast','''
def fn(c):
    n, out = 0, {}
    parts = {k: change(c, k) for k in ("fix", "c_hi", "c_lo")}
    for key in parts["fix"]:
        f, hi, lo = ([x.mean() for x in parts[k][key]] for k in ("fix", "c_hi", "c_lo"))
        base = f if c["baseline"] == "fixation" else lo
        diff = [(h - l) / (h + l) if c["contrast"] == "ratio" else h - l for h, l in zip(hi, lo)]
        n += base[1] > base[0] and diff[1] < diff[0]
        out |= {f"{key[0][0]}_{SETS[key[1]]}_base": base[1] - base[0], f"{key[0][0]}_{SETS[key[1]]}_diff": diff[1] - diff[0]}
    return dict(status=2 if n == 4 else int(n >= 2), pairs=n) | out

READ = dict(baseline=["fixation", "worst stimulus"], contrast=["ratio", "difference"])
g = results["fig8-baseline-erodes-contrast"] = report(READ | PRE | B, fn)
print("\\nPairs (of 4) where the baseline is higher and the difference smaller after training:")
print(g.groupby(["baseline", "contrast"]).pairs.agg(["min", "max"]).to_string())
rows = [(a, SETS[s], *(z.mean() for k in ("fix", "c_hi", "c_lo") for z in change(pfc3.MAIN, k)[a, s])) for a in AREAS for s in SETS]
print("\\nMain reading, mean rates (spikes/s):\\n" + pd.DataFrame(rows, columns=["area", "set", "fix_pre", "fix_post", "best_pre", "best_post", "worst_pre", "worst_post"]).round(2).to_string(index=False))
rows = [(st, a, m, SETS[s], len(b), b[f"{s}_fix"].mean(), b[f"{s}_c_hi"].mean(), b[f"{s}_c_lo"].mean()) for st in ("pre", "all")
        for (a, m), t in D.group(pfc3.MAIN, st).groupby(["area", "monkey"]) for s in SETS for b in [D.base(t, pfc3.MAIN, "c", s)]]
print("\\nBy monkey, main reading:\\n" + pd.DataFrame(rows, columns=["stage", "area", "monkey", "set", "n", "fixation", "best", "worst"]).round(2).to_string(index=False))
''')
add('fig9-selective-proportions-decline','''
def shares(c, area, stage, e="c"):
    """Counts selective for location, shape and both, of the responsive neurons they are taken over."""
    t = grp(c | dict(use_pre=True), stage, area)
    out = {SETS[s]: sel(c | dict(use_pre=True), stage, area, e, s) for s in SETS}
    t = t[t[e + "_resp"]]
    t = t[t.sp & t.fe] if c.get("both_base", "both sets") == "both sets" else t
    out["both"] = int(((t[f"sp_{e}_p"] < 0.05) & (t[f"fe_{e}_p"] < 0.05)).sum()), len(t)
    return out

BOTH = dict(both_base=["both sets", "all responsive"])  # base of the share selective for both

def fn(c):
    out, n = {}, 0
    for area in AREAS:
        a, b = shares(c, area, "pre"), shares(c, area, "all")
        for k in a:
            x, y = pct(*a[k]), pct(*b[k])
            n += y < x
            out |= {f"{area[0]}_{k}_pre": x, f"{area[0]}_{k}_post": y}
    return dict(status=2 if n == 6 else int(n >= 3), lower=n) | out

results["fig9-selective-proportions-decline"] = report(B | BOTH, fn)
print("\\nMain reading, counts and chi-square p (not deciding):")
for area in AREAS:
    a, b = shares(pfc3.MAIN, area, "pre"), shares(pfc3.MAIN, area, "all")
    for k in a:
        print(f"{area:8s}{k:9s} {a[k][0]:3d}/{a[k][1]:3d} = {pct(*a[k]):4.1f}%  ->  {b[k][0]:3d}/{b[k][1]:3d} = {pct(*b[k]):4.1f}%   p = {chi2(*a[k], *b[k]):.3g}")
split("sel", "c", ("pre", "all"))
''')
selinc('spatial-incidence-post','c','sp','all',(58,5.8,24,2.4))
add('fig9a-both-selective-dorsal-decrease','''
def fn(c):
    a, b = shares(c, "dorsal", "pre")["both"], shares(c, "dorsal", "all")["both"]
    p = chi2(*a, *b, c["corr"])
    return dict(status=2 if p < 0.05 and pct(*b) < pct(*a) else 0, before=pct(*a), after=pct(*b), n_before=a[0], of_before=a[1],
                n_after=b[0], of_after=b[1], p=p)

results["fig9a-both-selective-dorsal-decrease"] = report(R | BOTH | CORR, fn)
rows = []
for stage in ("pre", "all"):
    t = D.group(pfc3.MAIN, stage, "dorsal", SAME)
    t = t[t.c_resp & t.sp & t.fe]
    for m, x in t.groupby("monkey"):
        k = int(((x.sp_c_p < 0.05) & (x.fe_c_p < 0.05)).sum())
        rows.append((stage, m, k, len(x), pct(k, len(x))))
print("\\nBy monkey, main reading:\\n" + pd.DataFrame(rows, columns=["stage", "monkey", "both", "n", "%"]).round(1).to_string(index=False))
''')
add('fig5c-si-decrease-post','''
def fn(c):
    out, good, all_lower = {}, 0, True
    for s in SETS:
        x = {(st, a): si(c | dict(use_pre=True), st, a, "c", s) for st in ("pre", "all") for a in AREAS}
        y = np.concatenate(list(x.values()))
        stage = np.concatenate([np.full(len(v), k[0] == "all") for k, v in x.items()])
        area = np.concatenate([np.full(len(v), k[1] == "dorsal") for k, v in x.items()])
        p = pfc3.anova2(y, stage, area, c["ss"])
        lower = [x["all", a].mean() < x["pre", a].mean() for a in AREAS]
        good += p[0] < 0.05 and y[stage].mean() < y[~stage].mean()
        all_lower &= all(lower)
        out |= {f"{SETS[s]}_p": p[0], f"{SETS[s]}_p_inter": p[2]} | {f"{a[0]}_{SETS[s]}_{st}": x[st, a].mean() for a in AREAS for st in ("pre", "all")}
    return dict(status=2 if good == 2 and all_lower else int(good >= 1), sets=good) | out

results["fig5c-si-decrease-post"] = report(dict(pre=["four", "same"]) | B | dict(ss=[2, 3]), fn)
split("si", "c", ("pre", "all"))
''')
simean('fig5c-spatial-si-region-post','c','sp','all','True','>','','0')
add('fig5c-shape-si-no-difference-post','''
def fn(c):
    d, v = si(c, "all", "dorsal", "c", "fe"), si(c, "all", "ventral", "c", "fe")
    p = ttest(d, v, c["test"] == "welch")
    return dict(status=2 if p >= 0.05 else 0, dorsal=d.mean(), ventral=v.mean(), n_dorsal=len(d), n_ventral=len(v), p=p)

results["fig5c-shape-si-no-difference-post"] = report(dict(resp=["any"]), fn)  # the main reading alone decides
print("\\nEvery other reading (shown, not deciding):")
print(pfc3.run_grid(B | dict(stab=["cut", "all", "cut2"]) | TEST, fn).groupby(["resp", "stab", "base"])[["dorsal", "ventral", "p"]].agg(["min", "max"]).round(3).to_string())
for pre in ("four", "same"):
    m = [si(pfc3.MAIN | dict(use_pre=True, pre=pre), st, a, "c", "fe").mean() for a in AREAS for st in ("pre", "all")]
    print(f"pre-{pre}: change of mean shape SI after training, dorsal {m[1] - m[0]:+.3f}, ventral {m[3] - m[2]:+.3f}")
split("si", "c", ("all",), "fe")
''')
add('delay-incidence-post','''
def fn(c):
    c = c | dict(use_pre=True)
    k = {(a, s): resp(c, s, a, "d") for a in AREAS for s in ("pre", "all")}
    v = {x: pct(*y) for x, y in k.items()}
    p = {a: chi2(*k[a, "pre"], *k[a, "all"], c["corr"]) for a in AREAS}
    up = [p[a] < 0.05 and v[a, "all"] > v[a, "pre"] for a in AREAS]
    match = all(ok(v[x], e, e / 10) for x, e in {("dorsal", "pre"): 23, ("dorsal", "all"): 41, ("ventral", "pre"): 13, ("ventral", "all"): 32}.items())
    return dict(status=2 if all(up) and match else int(any(up)), d_pre=v["dorsal", "pre"], d_post=v["dorsal", "all"], v_pre=v["ventral", "pre"],
                v_post=v["ventral", "all"], p_dorsal=p["dorsal"], p_ventral=p["ventral"])

results["delay-incidence-post"] = report(N | CORR | DELAY, fn)
split("resp", "d", ("pre", "all"))
''')
add('fig8-delay-rate-post','''
def fn(c):
    m = {k: y.mean() - x.mean() for k, (x, y) in change(c, "d_all" if c["avg"] == "all" else "d_hi").items()}
    up = min(m.values()) > 0
    return dict(status=2 if up and all(m["ventral", s] > m["dorsal", s] for s in SETS) else int(up)) | {f"{a}_{SETS[s]}": v for (a, s), v in m.items()}

results["fig8-delay-rate-post"] = report(AVG | PRE | B, fn)
rate_table(pfc3.MAIN, "d_all")
''')
add('delay-spatial-selectivity-post','''
def fn(c):
    (kd, nd), (kv, nv) = sel(c, "all", "dorsal", "d", "sp"), sel(c, "all", "ventral", "d", "sp")
    d, v = si(c, "all", "dorsal", "d", "sp"), si(c, "all", "ventral", "d", "sp")
    p = ttest(d, v, c["test"] == "welch")
    x = [pct(kd, nd), pct(kv, nv), d.mean(), v.mean()]
    test = p < 0.05 and x[2] > x[3]
    match = all(ok(a, e, e / 10) for a, e in zip(x, (44, 11, 0.45, 0.32)))
    return dict(status=2 if test and match else int(test and x[0] > x[1]), dorsal=x[0], ventral=x[1], si_dorsal=x[2], si_ventral=x[3],
                n_dorsal=nd, n_ventral=nv, p_si=p, p_share=chi2(kd, nd, kv, nv))

results["delay-spatial-selectivity-post"] = report(B | TEST | DELAY, fn)
split("sel", "d", ("all",), "sp")
split("si", "d", ("all",), "sp")
''')
add('delay-shape-incidence-post','''
def fn(c):
    (kd, nd), (kv, nv) = sel(c, "all", "dorsal", "d", "fe"), sel(c, "all", "ventral", "d", "fe")
    d, v, p = pct(kd, nd), pct(kv, nv), chi2(kd, nd, kv, nv)
    return dict(status=2 if ok(d, 17, 1.7) and ok(v, 10, 1) else int(c["main"] and p >= 0.05), dorsal=d, ventral=v,
                n_dorsal=kd, of_dorsal=nd, n_ventral=kv, of_ventral=nv, p=p)

results["delay-shape-incidence-post"] = report(B | DELAY, fn)
split("sel", "d", ("all",), "fe")
''')
add('delay-both-selective-pre-post','''
def fn(c):
    k = {}
    for stage in ("pre", "all"):
        t = grp(c | dict(use_pre=True), stage)
        t = t[t.d_resp]
        t = t[t.sp & t.fe] if c.get("both_base", "both sets") == "both sets" else t
        k[stage] = int(((t.sp_d_p < 0.05) & (t.fe_d_p < 0.05)).sum()), len(t)
    p, a, b = chi2(*k["pre"], *k["all"]), pct(*k["pre"]), pct(*k["all"])
    return dict(status=0 if p < 0.05 else 1 + (ok(a, 7, 0.7) and ok(b, 7, 0.7)), before=a, after=b, n_before=k["pre"][0],
                of_before=k["pre"][1], n_after=k["all"][0], of_after=k["all"][1], p=p)

results["delay-both-selective-pre-post"] = report(dict(resp=["any"]), fn)  # the main reading alone decides
print("\\nEvery other reading (shown, not deciding):")
print(pfc3.run_grid(dict(resp=["any", "pooled", "best"], stab=["cut", "all", "cut2"]) | PRE | BOTH | DELAY, fn)
      .groupby(["resp", "stab", "pre"])[["before", "after", "p"]].agg(["min", "max"]).round(3).to_string())
rows = []
for stage in ("pre", "all"):
    t = D.group(pfc3.MAIN, stage)
    t = t[t.d_resp & t.sp & t.fe]
    for (a, m), x in t.groupby(["area", "monkey"]):
        k = int(((x.sp_d_p < 0.05) & (x.fe_d_p < 0.05)).sum())
        rows.append((stage, a, m, k, len(x), pct(k, len(x))))
print("\\nBy area and monkey, main reading:\\n" + pd.DataFrame(rows, columns=["stage", "area", "monkey", "both", "n", "%"]).round(1).to_string(index=False))
''')
add('recruitment-ventral-delay','''
def fn(c):
    c = c | dict(use_pre=True)
    v = {(e, a, s): pct(*resp(c, s, a, e)) for e in "cd" for a in AREAS for s in ("pre", "all")}
    rise = {(e, a): v[e, a, "all"] > v[e, a, "pre"] for e in "cd" for a in AREAS}
    x = {(e, a): v[e, a, "all"] - v[e, a, "pre"] if c["measure"] == "points" else v[e, a, "all"] / v[e, a, "pre"] for e in "cd" for a in AREAS}
    full = all(rise.values()) and all(x[e, "ventral"] > x[e, "dorsal"] for e in "cd") and all(x["d", a] > x["c", a] for a in AREAS)
    return dict(status=2 if full else int(all(rise.values())), stim_dorsal=x["c", "dorsal"], stim_ventral=x["c", "ventral"],
                delay_dorsal=x["d", "dorsal"], delay_ventral=x["d", "ventral"])

g = results["recruitment-ventral-delay"] = report(dict(measure=["points", "ratio"]) | PRE | N | DELAY, fn)
print("\\nBy measure:\\n" + g.groupby(["measure", "pre"]).status.value_counts().unstack(fill_value=0).rename(columns=pfc3.NAMES).to_string())
split("resp", "c", ("pre", "all"))
split("resp", "d", ("pre", "all"))
''')
E
cat > $TMPDIR/rundev.py <<'E'
import sys,os,pickle,time,warnings,io,contextlib,traceback;sys.path.insert(0,'entries/meyer-2011');sys.path.insert(0,os.environ['TMPDIR'])
import numpy as np,pandas as pd;from scipy import stats;import pfc3;warnings.filterwarnings('ignore')
pd.set_option('display.width',250,'display.max_columns',60,'display.max_rows',300)
from cells import C,SETUP
listed,lists,trials,empty,files=pickle.load(open(os.environ['TMPDIR']+'/dev.pkl','rb'))
D=pfc3.Data(files,listed,lists);exec(SETUP)
for ids,code in C:
    t=time.time();print('\n########',ids)
    try: exec(code)
    except Exception: traceback.print_exc(file=sys.stdout)
    print('[%.1fs]'%(time.time()-t))
print({k:pfc3.NAMES[v.status.max()] for k,v in results.items()})
E
time $TMPDIR/v/bin/python $TMPDIR/rundev.py > $TMPDIR/out.txt; tail -c 2500 $TMPDIR/out.txt; grep -n Traceback $TMPDIR/out.txt; wc $TMPDIR/out.txt
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/rundev.py", line 11, in <module>
    print('[%.1fs]'%(time.time()-t))
                     ~~~~~~~~~~~^~
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/ops/common.py", line 140, in new_method
    return method(self, other)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/arraylike.py", line 223, in __rsub__
    return self._arith_method(other, roperator.rsub)
           ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/frame.py", line 10138, in _arith_method
    new_data = self._dispatch_frame_op(other, op, axis=axis)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/frame.py", line 10170, in _dispatch_frame_op
    bm = self._mgr.apply(array_op, right=right)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/internals/managers.py", line 454, in apply
    applied = b.apply(f, **kwargs)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/internals/blocks.py", line 354, in apply
    result = func(self.values, **kwargs)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/ops/array_ops.py", line 282, in arithmetic_op
    res_values = op(left, right)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/roperator.py", line 17, in rsub
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/    t=time.time();print/    _t0=time.time();print/;s/time.time()-t))/time.time()-_t0))/' $TMPDIR/rundev.py; python - <<'E'
import os
p=os.environ['TMPDIR']+'/cells.py';s=open(p).read()
s=s.replace('''print("\\nClosest orders:\\n" + top.round(4).to_string(index=False))
''','''print("\\nClosest orders:\\n" + top.round(4).to_string(index=False))
r = files[(files.neuron == top.neuron.iloc[0]) & (files.kind == "fe") & (files.stab == "all")].iloc[0]
print(f"\\n{r.neuron}, mean rate during the stimulus (spikes/s): " + ", ".join(f"{pfc3.SHAPES[k]} {v:.2f}" for k, v in sorted(r.c_m.items(), key=lambda x: -x[1])))
''');open(p,'w').write(s)
E
time $TMPDIR/v/bin/python $TMPDIR/rundev.py > $TMPDIR/out.txt; grep -n Traceback $TMPDIR/out.txt; grep '^\[' $TMPDIR/out.txt|tr '\n' ' '; tail -1 $TMPDIR/out.txt; wc $TMPDIR/out.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out.txt",
 "allow_large": true
}
```

```
real	0m43.754s
user	0m44.099s
sys	0m0.272s
[0.4s] [0.3s] [0.4s] [0.3s] [0.4s] [1.3s] [2.5s] [0.0s] [0.1s] [0.7s] [0.8s] [0.8s] [0.4s] [0.1s] [2.6s] [15.1s] [2.1s] [0.3s] [1.1s] [2.7s] [0.4s] [0.2s] [1.1s] [2.5s] [1.4s] [0.3s] [0.3s] [3.7s] {'fig3a-visual-incidence-pre': 'partially reproduced', 'spatial-incidence-pre': 'reproduced', 'fig5a-spatial-si-pre': 'reproduced', 'shape-incidence-no-difference-pre': 'not reproduced', 'fig5a-shape-si-pre': 'reproduced', 'shape-si-pre-spatially-selective': 'partially reproduced', 'shape-si-pre-fovea': 'partially reproduced', 'integrative-neurons-all-monkeys': 'reproduced', 'fig3a-delay-incidence-pre': 'partially reproduced', 'delay-spatial-incidence-pre': 'partially reproduced', 'delay-spatial-si-pre': 'partially reproduced', 'delay-shape-incidence-pre': 'partially reproduced', 'fig3c-visual-incidence-post': 'reproduced', 'fig8-stimulus-rate-post': 'reproduced', 'fig8-baseline-erodes-contrast': 'reproduced', 'fig9-selective-proportions-decline': 'reproduced', 'spatial-incidence-post': 'reproduced', 'fig9a-both-selective-dorsal-decrease': 'reproduced', 'fig5c-si-decrease-post': 'reproduced', 'fig5c-spatial-si-region-post': 'reproduced', 'fig5c-shape-si-no-difference-post': 'reproduced', 'delay-incidence-post': 'partially reproduced', 'fig8-delay-rate-post': 'reproduced', 'delay-spatial-selectivity-post': 'partially reproduced', 'delay-shape-incidence-post': 'reproduced', 'delay-both-selective-pre-post': 'partially reproduced', 'recruitment-ventral-delay': 'reproduced'}
 1179  8548 69719 /tmp/claude-1001/out.txt
```

```
1	
2	######## ['fig3a-visual-incidence-pre']
3	24 combinations of readings: reproduced in 0, partially reproduced in 24, not reproduced in 0
4	
5	Main reading:
6	resp stab count  corr  status  dorsal  ventral  n_dorsal  of_dorsal  n_ventral  of_ventral        p
7	 any  cut   all False       1    46.7       23       357        764        133         578 4.04e-19
8	
9	Best status (partially reproduced), first 4 of 24:
10	resp stab count  corr  status  dorsal  ventral  n_dorsal  of_dorsal  n_ventral  of_ventral        p
11	 any  cut   all False       1    46.7       23       357        764        133         578 4.04e-19
12	 any  cut   all  True       1    46.7       23       357        764        133         578 6.77e-19
13	 any  cut  both False       1    48.1     24.1       299        621        108         449 1.13e-15
14	 any  cut  both  True       1    48.1     24.1       299        621        108         449  1.9e-15
15	
16	Range over all combinations:
17	     dorsal  ventral  n_dorsal  of_dorsal  n_ventral  of_ventral        p
18	min    40.2     15.2       260        621         72         449 2.96e-23
19	max    49.3     26.1       369        764        141         578 2.91e-14
20	
[... 1160 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
import os
p='entries/meyer-2011/pfc3.py';s=open(p).read()
s=s.replace('''    out.update(n=len(a), classes=len(classes), fix=f.mean())
''','''    out.update(n=len(a), classes=len(classes), fix=f.mean(), f_p=_anova(f, cl))  # f_p: selectivity before the stimulus
''')
s=s.replace('''def _parse(item):''','''def add_feature_files(rows, trials):
    """Add the feature sets of the neurons listed after spatial training, which the sheets leave out.

    They are the files of the same session and neuron number with eight stimuli. Their location is unknown.
    """
    known = rows[rows.stage == "spatial"].drop_duplicates("neuron").set_index("neuron")
    keys = pd.Series(trials.key.cat.categories)
    k = pd.DataFrame(dict(key=keys, neuron=keys.str[:6] + "_" + keys.str.split("_").str[2], digit=keys.str[7]))
    k = k[k.neuron.isin(known.index) & (k.digit == "2")]
    extra = known.loc[k.neuron].reset_index().assign(key=k.key.to_numpy(), kind="fe", task="not listed", loc=np.nan)
    return pd.concat([rows, extra], ignore_index=True)


def _parse(item):''')
s=s.replace('''def neuron_table(''','''def pool_sessions(trials, listed):
    """All units of a session summed, for the sets listed for it: one record per session and area.

    An illustration of a multiunit record: the files do not say which electrode a unit came from.
    Only trials that every unit of the session has are used.
    """
    one = listed.drop_duplicates("key").copy()
    one["file"] = one.key.str[:8]
    one = one.drop_duplicates("file").set_index("file")
    area = listed.groupby("session").area.agg(lambda x: "+".join(sorted(set(x))))
    t = trials.assign(file=trials.key.astype(str).str[:8])
    t = t[t.file.isin(one.index)]
    units = t.groupby("file").key.nunique()
    g = t.groupby(["file", "trialnum", "cl"]).agg(units=("key", "size"), cue=("cue", "first"), sample=("sample", "first"),
                                                  **{c: (c, "sum") for c in ("n_f", "n_c", "n_d", "n_e")}).reset_index()
    g = g[g.units == g.file.map(units)]
    g["key"] = pd.Categorical(g.file)
    rows = one.assign(key=one.index, neuron=one.session, area=one.session.map(area))
    return g, rows


def neuron_table(''')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/cells.py';s=open(p).read()
s=s.replace('''rho", ascending=False).head(6)
print("\\\\nClosest orders:\\\\n" + top.round(4).to_string(index=False))
''','''rho", ascending=False).head(6)
print("\\\\nClosest orders:\\\\n" + top.round(4).to_string(index=False))
r = files[(files.neuron == top.neuron.iloc[0]) & (files.kind == "fe") & (files.stab == "all")].iloc[0]
print(f"\\\\n{r.neuron}, mean rate during the stimulus (spikes/s): " + ", ".join(f"{pfc3.SHAPES[k]} {v:.2f}" for k, v in sorted(r.c_m.items(), key=lambda x: -x[1])))
''')
assert 'r.neuron}, mean' in s
s=s.replace('''def change(c, col, stage="all", lower=None):
    """Mean of a rate over responsive neurons before and after training, per area and set."""
    out = {}
''','''seen = {}


def change(c, col, stage="all", lower=None):
    """A rate of the responsive neurons before and after training, per area and set."""
    key = (col, stage, lower, *(c[k] for k in ("resp", "stab", "count", "base", "pre", "delay", "area")))
    if key in seen:
        return seen[key]
    out = seen[key] = {}
''')
open(p,'w').write(s)
s=open(os.environ['TMPDIR']+'/dev.py').read()
s=s.replace("F=pfc3.measure","L=pfc3.add_feature_files(L,T);F=pfc3.measure",1).split("print(F.groupby")[0]
open(os.environ['TMPDIR']+'/dev.py','w').write(s)
E
python $TMPDIR/patch.py
cat > $TMPDIR/checks.py <<'E'
K=[]
def k(tag,code): K.append((tag,code.strip('\n')))
k('sanity','''
print("Files by monkey (first letters of the name), with trials:")
keys = pd.Series(trials.key.cat.categories)
print(keys.str[:3].value_counts().to_string())
print("Trials:", len(trials), "; files without trials:", len(empty))
u = listed[listed.task != "not listed"].groupby(["stage", "neuron"]).agg(monkey=("monkey", "first"), area=("area", lambda x: "+".join(sorted(set(x)))),
    sets=("kind", lambda x: "+".join(sorted(set(x))))).reset_index()
print("\\nNeurons listed in SummaryDatabase.xlsx, by stage, monkey and area:")
print(pd.crosstab([u.stage, u.monkey], u.area, margins=True).to_string())
print("\\nBy sets recorded:\\n" + pd.crosstab([u.stage, u.area], u.sets).to_string())
print("\\nPaper: 1365 neurons before training, 339 after spatial training, 1012 after all tasks.")
print("Monkeys with a neuron number used in two sessions of the sheets:", int((listed.groupby(["monkey", "Neuron"]).session.nunique() > 1).sum()))
''')
k('sanity','''
lt = trials[trials.key.isin(listed.key)].copy()
lt["stage"] = lt.key.astype(str).map(listed.drop_duplicates("key").set_index("key").stage)
lt["soa"], lt["reward_after"], lt["target_after"] = lt["sample"] - lt.cue, lt.reward - lt["sample"], lt.target - lt["sample"]
q = lambda x: x.groupby(lt.stage).describe(percentiles=[.01, .5, .99])[["count", "min", "1%", "50%", "99%", "max"]].round(3).to_string()
print("Listed files. First stimulus onset, s after the start of the trial:\\n" + q(lt.cue))
print("\\nFirst to second stimulus onset (s), 2.0 in the paper:\\n" + q(lt.soa))
print("\\nReward after the onset of the second stimulus (s):\\n" + q(lt.reward_after))
print("\\nTrials with a time for the choice targets:", lt.target.notna().groupby(lt.stage).mean().round(3).to_dict())
per = lt.groupby(["key", "cl"], observed=True).size()
print("\\nPresentations per stimulus (paper: typically 20):", per.describe(percentiles=[.05, .5, .95]).round(1).to_dict())
for a, b, w in (("fix_file", "n_f", 1), ("cue_file", "n_c", .5), ("delay_file", "n_d", 1.5)):
    d = (trials[b] / w - trials[a]).dropna()
    print(f"Rate field {a[:-5]:6s} against the rate counted from the spike times: equal in {(d.abs() < 1e-6).mean():.3f} of trials, r = {np.corrcoef(trials[a][d.index], trials[b][d.index])[0, 1]:.4f}")
print("Trials with unsorted spike times:", int(trials.unsorted.sum()))
f = files[files.stab == "all"]
print("\\nTrials of listed files:", int(f.n_file.sum()), "; with a full fixation period and first delay:", int(f.n_window.sum()),
      "; kept by stable-cut:", int(files[files.stab == "cut"].n_stable.sum()))
print("Files where stable-cut removed trials:", int((files[files.stab == "cut"].n_stable < files[files.stab == "cut"].n_window).sum()), "of", len(f))
print("Files that cannot be measured:", f[f.classes.isna()].key.tolist(), "; with a stimulus missing:", f[f.classes == 7].key.tolist())
''')
k('sanity','''
# Spikes and events share a clock if firing depends on the stimulus after its onset and not before.
f = files[(files.stab == "all") & files.classes.notna()].copy()
f["before"], f["stimulus"], f["delay"] = f.f_p < 0.05, f.c_p < 0.05, f.d_p < 0.05
print("Share of all listed files with a significant ANOVA over stimuli, by period (chance 0.05):")
print(f.groupby(["stage", "monkey", "kind"])[["before", "stimulus", "delay"]].mean().round(3).assign(files=f.groupby(["stage", "monkey", "kind"]).size()).to_string())
s = f.groupby("session").agg(files=("key", "size"), hits=("stimulus", "sum"))
s["p"] = stats.binom.sf(s.hits - 1, s.files, 0.05)
print(f"\\nSessions with more selective files during the stimulus than chance (binomial p < 0.05): {(s.p < 0.05).sum()} of {len(s)}; "
      f"the others have a median of {s[s.p >= 0.05].files.median():.0f} files")
''')
k('sanity','''
# The two lists of the sheet TaskResponses against the paper and against the named readings.
t0 = D.table(pfc3.MAIN | dict(area="dorsal"))
t0 = t0.assign(CUE=t0.Neuron.isin(lists["CUE"]), DELAY=t0.Neuron.isin(lists["DELAY"]))
print("Listed neurons per stage and area (neurons under both areas counted as dorsal):")
print(t0.groupby(["stage", "area"])[["CUE", "DELAY"]].agg(["sum", "size", "mean"]).round(3).to_string())
print("Paper: visual responses 287 and 55 (before), 61 and 19 (spatial training), 286 and 87 (all tasks); delay 22% and 14% (before), 41% and 32% (all tasks)\\n")
rows = []
for r in pfc3.AXES["resp"]:
    for s in ("cut", "all", "cut2"):
        t = D.table(pfc3.MAIN | dict(resp=r, stab=s, area="dorsal"))
        for e, name in (("c_resp", "CUE"), ("d_resp", "DELAY")):
            x = t.Neuron.isin(lists[name])
            rows.append((name, r, s, (t[e] == x).mean(), t[e][x].mean(), t[e][~x].mean()))
print("Agreement of the readings of the responsiveness test with the lists:")
print(pd.DataFrame(rows, columns=["list", "resp", "stab", "agree", "of listed, responsive", "of not listed, responsive"]).round(3).sort_values(["list", "agree"], ascending=False).to_string(index=False))
''')
k('finding-spatial-training-monkey-missing','''
numbers = set(pd.to_numeric(pd.Series(trials.key.cat.categories).str.split("_").str[2]))
print("Neurons listed after spatial training:", listed[listed.stage == "spatial"].drop_duplicates("neuron").groupby(["monkey", "area"]).size().to_dict(), "(paper: 339, from AD and BE)")
for name, x in lists.items():
    gone = sorted(x - numbers)
    print(f"{name}: {len(x)} neuron numbers listed, {len(gone)} have no file, all from {gone[0]} to {gone[-1]}")
print("CUE neurons of the stage with files:", len(lists["CUE"] & set(listed[listed.stage == "spatial"].Neuron)), "; the paper has 61 + 19 = 80")
print("Neuron numbers used by BEN files:", *[f(n for n in listed[listed.monkey == "BEN"].Neuron) for f in (min, max)])
''')
k('finding-no-position-electrode-waveform','''
print("Columns of the sheets:", [c for c in listed.columns[:6]], "; Area values:", sorted(listed.area.unique()))
print("Fields per trial read from the files:", "Cue_onT, Sample_onT, Target_onT, Reward_onT, trialnum, Trial_Dir, IsMatch, TS and mean rates")
n = listed.drop_duplicates("neuron").groupby("session").agg(units=("neuron", "size"))
print(f"Listed neurons per session: median {n.units.median():.0f}, largest {n.units.max()} (the paper: up to eight electrodes per session)")
''')
k('finding-conjunction-sets-unlabelled','''
post = trials[trials.target.notna()]
g = post.groupby("key", observed=True).agg(match=("match", "mean"), last=("cl", "max"))
conj = g[(g["match"] < 0.35) & (g["last"] == 8)].index  # a quarter of conjunction trials are matches (paper)
print("Files with eight stimuli and about 25% match trials (conjunction sets):", len(conj), "; in the sheets:", int(listed.key.isin(conj).sum()))
print("Match share by class:", post[post.key.isin(conj)].groupby("cl")["match"].mean().round(2).to_dict())
print("Tasks named in the sheets:", sorted({t.rstrip("abcdef") for t in listed.task} - {"not listed"}))
''')
k('finding-duplicate-units','''
h = trials.dropna(subset=["hash"])  # trials with at least three spikes
size = h.groupby("key", observed=True).size()
shared = h.merge(h, on="hash", suffixes=("", "_2"))
shared = shared[shared.key.astype(str) < shared.key_2.astype(str)].groupby([shared.key.astype(str), shared.key_2.astype(str)]).size()
pairs = pd.DataFrame(dict(same=shared.to_numpy()), index=shared.index).reset_index()
pairs["share"] = pairs.same / np.minimum(pairs.key.map(size).astype(float), pairs.key_2.map(size).astype(float))
twice = pairs[(pairs.share > 0.9) & (pairs.same >= 5)].sort_values("same", ascending=False)
print("Pairs of files whose spike times are identical in over 90% of trials:", len(twice), "in", twice.key.str[:6].nunique(), "sessions of", sorted(twice.key.str[:3].unique()))
print("Of these pairs, both files are in the sheets for", int((twice.key.isin(listed.key) & twice.key_2.isin(listed.key)).sum()), ", one for",
      int((twice.key.isin(listed.key) ^ twice.key_2.isin(listed.key)).sum()), ", neither for", int((~twice.key.isin(listed.key) & ~twice.key_2.isin(listed.key)).sum()))
print(twice.head(6).to_string(index=False))
''')
k('finding-neurons-in-both-areas','''
a = listed.groupby(["session", "neuron"]).area.agg(lambda x: "+".join(sorted(set(x)))).reset_index()
a = a[a.area == "dorsal+ventral"]
print(len(a), "neurons are listed once as dorsal and once as ventral:")
print(a.groupby("session").neuron.agg(["size", lambda x: ", ".join(n.split("_")[1] for n in x)]).to_string())
''')
k('finding-files-without-area','''
k = pd.DataFrame(dict(key=pd.Series(trials.key.cat.categories)))
k["neuron"] = k.key.str[:6] + "_" + k.key.str.split("_").str[2]
k["in_sheets"], k["neuron_in_sheets"] = k.key.isin(listed[listed.task != "not listed"].key), k.neuron.isin(listed.neuron)
print("Files with trials:", len(k), "; listed in the sheets:", int(k.in_sheets.sum()), "; not listed:", int((~k.in_sheets).sum()))
no = k[~k.neuron_in_sheets]
print("Files of neurons with no area anywhere:", len(no), "; neurons:", no.neuron.nunique())
num = set(no.neuron.str.split("_").str[1].astype(int)) - set(listed.Neuron)
print("Of the neurons in the CUE list, with files but no area:", len(lists["CUE"] & num))
print("Not-listed feature sets of neurons listed after spatial training:", int((listed.task == "not listed").sum()))
''')
k('finding-only-correct-trials','''
r = lt[lt.stage == "all"].assign(file=lambda x: x.key.astype(str).str[:8], unit=lambda x: x.key.astype(str))
one = r[r.unit.isin(r.drop_duplicates("file").unit)]  # one neuron per session and set
g = one.groupby("file").agg(trials=("trialnum", "size"), last=("trialnum", "max"), monkey=("unit", lambda x: x.iloc[0][:3]))
g["kind"] = g.index.map(listed.assign(file=listed.key.str[:8]).drop_duplicates("file").set_index("file").kind)
g["share"] = 100 * g.trials / g["last"]
print("After training in all tasks: trials in the file as % of the last trial number, per session")
print(g.groupby(["monkey", "kind"]).share.agg(["size", "mean", "min", "max"]).round(1).to_string())
print("The missing trial numbers carry no reason: an error and a break of fixation look the same. No field gives the outcome of a trial.")
''')
k('finding-target-times','''
g = lt.groupby("key", observed=True).agg(target=("target", lambda x: x.notna().mean()), reward=("reward_after", "median"), stage=("stage", "first")).reset_index()
g["session_set"] = g.key.astype(str).str[:8]
g["has_target"] = g.target > 0.5
print("Files by stage and presence of Target_onT, with the median reward time after the second stimulus (s):")
print(g.groupby(["stage", "has_target"]).reward.agg(["size", "median"]).round(3).to_string())
print("Before training, files with target times:", g[(g.stage == "pre") & g.has_target].groupby("session_set").size().to_dict())
''')
k('finding-trial-times','''
f = files[files.stab == "all"]
print("Listed files whose trials start without a fixation period:", lt[lt.cue < 0.999].groupby(lt.key.astype(str)).cue.agg(["size", "median"]).round(3).T.to_dict())
x = lt[lt.soa < 1.9]
print("Trials of listed files with the second stimulus less than 1.9 s after the first:", len(x), "in", x.key.nunique(), "files; median", round(x.soa.median(), 3), "s")
o = trials[~trials.key.isin(listed.key)]
print("Files not in the sheets with first-stimulus times over 5 s (times of the session, not the trial):", o[o.cue > 5].key.astype(str).unique().tolist())
print("Files without trials:", sum("log" in e for e in empty), "logs of errors and", sum("log" not in e for e in empty), "with an empty MatData, e.g.", sorted(e for e in empty if "log" not in e)[:3])
''')
BL=[]
def b(ids,code): BL.append((ids.split(),code.strip('\n')))
b('fig3b-visual-incidence-spatial-training fig6-stimulus-rate-spatial-training spatial-incidence-spatial-training fig5ab-spatial-si-spatial-training fig5ab-shape-si-spatial-training fig7-generalized-increase fig3b-delay-incidence-spatial-training fig6-delay-rate-spatial-training fig6-delay-rate-feature-spatial-training delay-spatial-incidence-spatial-training delay-shape-incidence-spatial-training shape-no-region-difference-trained','''
def ad_only(c):
    """Monkey AD before and after spatial training: the part of these claims' data that the files hold."""
    rows = {}
    for stage in ("pre", "spatial"):
        for area in AREAS:
            t = D.group(c, stage, area, ["ADR"])
            v, r = {"neurons": len(t)}, t[t.c_resp]
            for e, name in (("c", "visual"), ("d", "delay")):
                v[f"{name} responses, n"] = int(t[e + "_resp"].sum())
                v[f"{name} responses, %"] = pct(t[e + "_resp"].sum(), len(t))
                for s in SETS:
                    b = D.base(t, c, e, s)
                    v[f"{name}, {SETS[s]} selective, %"] = pct((b[f"{s}_{e}_p"] < 0.05).sum(), len(b))
                    v[f"{name}, {SETS[s]} mean SI"] = b[f"{s}_{e}_si"].mean()
            for s in SETS:
                b = r[r[s]]
                v[f"{SETS[s]}, stimulus rate, all stimuli"] = b[f"{s}_c_all"].mean()
                v[f"{SETS[s]}, stimulus rate, best"] = b[f"{s}_c_hi"].mean()
                v[f"{SETS[s]}, stimulus rate, worst"] = b[f"{s}_c_lo"].mean()
                v[f"{SETS[s]}, delay minus fixation, all stimuli"] = (b[f"{s}_d_all"] - b[f"{s}_fix"]).mean()
                v[f"{SETS[s]}, delay minus fixation, best"] = (b[f"{s}_d_hi"] - b[f"{s}_f_hi"]).mean()
            rows[stage, area] = v
    return pd.DataFrame(rows).round(2)

print("Monkey AD alone, main reading:\\n" + ad_only(pfc3.MAIN).to_string())
print("\\nMonkey AD alone, responsive neurons from the data set's CUE and DELAY lists:\\n" + ad_only(pfc3.MAIN | dict(resp="list")).to_string())
(kd, nd), (kv, nv) = sel(pfc3.MAIN, "all", "dorsal", "c", "fe"), sel(pfc3.MAIN, "all", "ventral", "c", "fe")
print(f"\\nshape-no-region-difference-trained, the one comparison the data allow (shape selective after all tasks, main reading): "
      f"dorsal {kd}/{nd} = {pct(kd, nd):.1f}%, ventral {kv}/{nv} = {pct(kv, nv):.1f}%, chi-square p = {chi2(kd, nd, kv, nv):.3g}")
''')
b('fig10a-conjunction-spatial-contrast fig10b-conjunction-shape-contrast','''
x = trials[trials.key.isin(conj)].copy()
x["neuron"] = x.key.astype(str).str[:6] + "_" + x.key.astype(str).str.split("_").str[2]
t = D.group(pfc3.MAIN, "all")
x = x[x.neuron.isin(t[t.c_resp].index) & (x.cue >= 0.999)]
x["rate"] = x.n_c / 0.5
m = x.groupby(["neuron", "cl"]).rate.mean().unstack()
place = m[[1, 2, 5, 6]].mean(axis=1), m[[3, 4, 7, 8]].mean(axis=1)  # layout of the one set described, CD1
shape = m[[1, 2, 3, 4]].mean(axis=1), m[[5, 6, 7, 8]].mean(axis=1)
print("Conjunction sets alone, contrast between the two locations and between the two shapes (visually responsive neurons):")
for name, (a, b) in (("location", place), ("shape", shape)):
    r = ((a - b).abs() / (a + b)).dropna()
    d, v = r[t.area[r.index] == "dorsal"], r[t.area[r.index] == "ventral"]
    print(f"{name:9s} dorsal {d.mean():.3f} (n = {len(d)}), ventral {v.mean():.3f} (n = {len(v)}), t test p = {ttest(d, v):.3g}")
''')
b('selective-proportions-multiunit-snr si-decrease-multiunit-snr','''
pooled_trials, pooled_rows = pfc3.pool_sessions(trials, listed[listed.monkey.isin(["ELV", "ADR"]) & (listed.stage != "spatial")])
pooled = pfc3.measure_files(pooled_trials, pooled_rows, stabs=("cut", "all"))
rows = []
for stab in ("cut", "all"):
    p = pfc3.neuron_table(pooled, pooled_rows, stab)
    for area in AREAS:
        for s in SETS:
            for stage in ("pre", "all"):
                g = p[(p.stage == stage) & (p.area == area) & p[s] & ((p.sp_c_any < 0.05) | (p.fe_c_any < 0.05))]
                rows.append((stab, area, SETS[s], stage, len(g), pct((g[f"{s}_c_p"] < 0.05).sum(), len(g)), g[f"{s}_c_si"].mean()))
print("Illustration: all units of a session pooled into one record (not one electrode), monkeys EL and AD")
print(pd.DataFrame(rows, columns=["stab", "area", "set", "stage", "responsive records", "% selective", "mean SI"]).round(2).to_string(index=False))
''')
FIG=[('fig-paper','''
# Percentages of responsive and selective neurons: the paper, the main reading, and the data set's own lists.
ITEMS = [("Visual, before", "c", "pre", None, (37, 9)), ("Visual, after all tasks", "c", "all", None, (47, 22)),
         ("Delay, before", "d", "pre", None, (22, 14)), ("Location selective, before", "c", "pre", "sp", (70, 25)),
         ("Location selective, after all tasks", "c", "all", "sp", (58, 24)), ("Location selective in delay, before", "d", "pre", "sp", (43, 4)),
         ("Location selective in delay, after all tasks", "d", "all", "sp", (44, 11)), ("Shape selective in delay, before", "d", "pre", "fe", (27, 9)),
         ("Shape selective in delay, after all tasks", "d", "all", "fe", (17, 10))]
INK, MUTED = "#1f1f1f", "#6b6b6b"
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), sharey=True)
table = []
for i, (ax, area) in enumerate(zip(axes, AREAS)):
    for y, (label, e, stage, s, paper) in enumerate(ITEMS):
        v = [pct(*(resp(c, stage, area, e) if s is None else sel(c, stage, area, e, s))) for c in (pfc3.MAIN, pfc3.MAIN | dict(resp="list"))]
        table.append((area, label, paper[i], *v))
        ax.plot([min(paper[i], *v), max(paper[i], *v)], [y, y], color="#d9d9d9", lw=2, zorder=1)
        for x, colour, marker, size in ((v[0], "#257de0", "o", 64), (v[1], "#f47230", "D", 52), (paper[i], INK, "|", 220)):
            ax.scatter(x, y, color=colour, marker=marker, s=size, zorder=3, edgecolor="white" if marker != "|" else None, linewidth=1.2 if marker != "|" else 2.2)
    ax.set(xlim=(0, 85), title=area.capitalize() + " prefrontal cortex", xlabel="% of neurons")
    ax.grid(axis="x", color="#ececec", lw=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0, colors=MUTED)
axes[0].set_yticks(range(len(ITEMS)), [i[0] for i in ITEMS], color=INK)
axes[0].invert_yaxis()
handles = [plt.Line2D([], [], color=c, marker=m, ls="", ms=ms, mew=mew, label=l) for c, m, ms, mew, l in
           ((INK, "|", 12, 2.2, "paper"), ("#257de0", "o", 8, 0, "main reading"), ("#f47230", "D", 7, 0, "data set's own lists"))]
fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False)
fig.tight_layout(rect=(0, 0.06, 1, 1))
plt.show()
table = pd.DataFrame(table, columns=["area", "quantity", "paper", "main reading", "own lists"]).round(1)
print(table.to_string(index=False))
print("Largest value plotted:", table.iloc[:, 2:].max().max(), "; axis 0 to 85, no point outside")
print("Mean absolute difference from the paper (percentage points): main reading", round((table["main reading"] - table.paper).abs().mean(), 1), "; own lists", round((table["own lists"] - table.paper).abs().mean(), 1))
''')]
E
cat > $TMPDIR/rundev2.py <<'E'
import sys,os,pickle,time,warnings,traceback;sys.path.insert(0,'entries/meyer-2011');sys.path.insert(0,os.environ['TMPDIR'])
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
import numpy as np,pandas as pd;from scipy import stats;import pfc3;warnings.filterwarnings('ignore')
pd.set_option('display.width',250,'display.max_columns',60,'display.max_rows',300)
from cells import C,SETUP
from checks import K,BL,FIG
listed,lists,trials,empty,files=pickle.load(open(os.environ['TMPDIR']+'/dev.pkl','rb'))
D=pfc3.Data(files,listed,lists);exec(SETUP)
plt.show=lambda:plt.savefig(os.environ['TMPDIR']+'/fig.png',dpi=80)
sel4=[c for c in C if 'fig4-example-neuron' in c[0]]
for ids,code in K+BL+FIG+sel4:
    _t0=time.time();print('\n########',ids)
    try: exec(code)
    except Exception: traceback.print_exc(file=sys.stdout)
    print('[%.1fs]'%(time.time()-_t0))
E
$TMPDIR/v/bin/python $TMPDIR/dev.py && $TMPDIR/v/bin/python $TMPDIR/rundev2.py > $TMPDIR/out2.txt; cat $TMPDIR/out2.txt | head -c 29000; date -u
```

```
24.208318948745728 (975470, 18) 110
32.65528583526611 (13866, 40)

######## sanity
Files by monkey (first letters of the name), with trials:
ELV    5638
ADR    1101
BEN    1041
SCR     151
Trials: 975470 ; files without trials: 110

Neurons listed in SummaryDatabase.xlsx, by stage, monkey and area:
area            dorsal  dorsal+ventral  ventral   All
stage   monkey                                       
all     ADR        126               8       69   203
        ELV        490              10      325   825
pre     ADR         65               0       48   113
        BEN        210               0      222   432
        ELV        454               0      308   762
        SCR         38               0        0    38
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch2.py <<'E'
import os
T=os.environ['TMPDIR'];p=T+'/cells.py';s=open(p).read()
s=s.replace('''        found.append(dict(stab''','''        number = {v: k for k, v in pfc3.SHAPES.items()}
        falls = {k: all(r.c_m[number[a]] >= r.c_m[number[b]] - 1e-9 for a, b in zip(o, o[1:])) for k, o in ORDERS.items()}
        found.append(dict(stab''').replace('exact=order in ORDERS.values()','exact=any(falls.values())')
s=s.replace('''print("Dorsal neurons before training, selective''','''# exact: the rates never rise along the order of the figure, so that shapes with equal rates may stand either way
print("Dorsal neurons before training, selective''')
open(p,'w').write(s)
p=T+'/checks.py';s=open(p).read()
s=s.replace('''sorted({t.rstrip("abcdef") for t in listed.task} - {"not listed"})''','''sorted({t.rstrip("abcdef") for t in listed.task if t != "not listed"})''')
s=s.replace('''print(a.groupby("session").neuron.agg(["size", lambda x: ", ".join(n.split("_")[1] for n in x)]).to_string())''','''for session, x in a.groupby("session"):
    print(session, len(x), "neurons:", ", ".join(n.split("_")[1] for n in x.neuron))''')
open(p,'w').write(s)
E
python $TMPDIR/patch2.py
cat > $TMPDIR/q.py <<'E'
import os,re
s=open(os.environ['TMPDIR']+'/rundev2.py').read().replace('K+BL+FIG+sel4','[k for k in K if "both" in k[0]]+sel4');exec(s)
E
$TMPDIR/v/bin/python $TMPDIR/q.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig.png"
}
```

```
######## finding-neurons-in-both-areas
18 neurons are listed once as dorsal and once as ventral:
ADR053 8 neurons: 6187, 6188, 6189, 6190, 6191, 6192, 6193, 6194
ELV109 6 neurons: 2105, 2106, 2107, 2108, 2109, 2111
ELV148 4 neurons: 2387, 2388, 2389, 2390
[0.0s]

######## ['fig4-example-neuron']
Dorsal neurons before training, selective for location (best: right) and shape (set shown at the right):
      neurons  exact_order  plus_first_circle_last
stab                                              
all         9            1                       2
cut        10            1                       2

Closest orders:
stab      neuron  spatial_p  shape_p best_shape worst_shape  rho_columns  rho_rows  exact                                                               order    rho
 cut ELV073_1668        0.0   0.0006       plus      circle       0.9762    0.7857   True plus, number sign, H, square, inverted Y, triangle, diamond, circle 0.9762
 all ELV073_1668        0.0   0.0006       plus      circle       0.9762    0.7857   True plus, number sign, H, square, inverted Y, triangle, diamond, circle 0.9762
 cut BEN035_4113        0.0   0.0049          H     diamond       0.7619    0.1905  False H, number sign, plus, inverted Y, circle, square, triangle, diamond 0.7619
 all BEN035_4113        0.0   0.0049          H     diamond       0.7619    0.1905  False H, number sign, plus, inverted Y, circle, square, triangle, diamond 0.7619
[... 5 more lines not kept]
```

Result: no output.

**Agent**

The figure reads well and Figure 4's example neuron is identified. Now I'm building the notebook, README, and attempt record from one source so their numbers can't drift apart.

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'E'
import os,sys,json,hashlib,yaml,re
T=os.environ['TMPDIR'];sys.path.insert(0,T)
from cells import C,SETUP
from checks import K,BL,FIG
claims={c['id']:c for c in yaml.safe_load(open('claims/meyer-2011.yaml'))['claims']}
R,P,N,X='reproduced','partially_reproduced','not_reproduced','blocked'
LIST="With the data set's own list of responsive neurons as the selection (a variant, not deciding), "
O={}
def o(i,out,txt,measured=None,dev=(),assumed=False,by=None): O[i]=dict(out=out,txt=txt,measured=measured,dev=list(dev),assumed=assumed,by=by)
A_READ="Assumption. The outcome holds under some of the readings the criterion names and not under others; the reading adopted is one that matches ({}). The paper does not say which it used."
o('fig3a-visual-incidence-pre',P,"The difference between areas holds under all 24 combinations of readings (p at most 2.9e-14, dorsal higher), but the percentages are higher than the paper's. The main reading gives 46.7% dorsal (357 of 764) and 23.0% ventral (133 of 578) against 37 and 9%. The lowest values under any reading are 40.2 and 15.2%, so the dorsal one can match and the ventral one cannot. "+LIST+"the values are 37.4% (286) and 9.5% (55), as in the paper. The paper's selection is therefore stricter than a paired t test at p < 0.05 as the Methods describe it.",[46.7,23.0])
o('spatial-incidence-pre',R,"Both percentages match under 2 of 24 combinations (the best stimulus tested, all trials, neurons responsive to the spatial set), 74.7% dorsal (148 of 198) and 24.5% ventral (12 of 49), p = 4.3e-11. Under the other 22 dorsal is higher with p at most 2.4e-06 but the values do not both match. The main reading gives 51.3 and 13.5% (p = 3.8e-12). "+LIST+"66.0 and 25.6% match.",[74.7,24.5],[A_READ.format("resp-best, stable-all, base-set")],True)
o('fig5a-spatial-si-pre',R,"The test and the ventral mean match under 2 of 24 combinations (all trials of a set pooled in the responsiveness test, all trials kept, neurons responsive to the spatial set; Student and Welch), dorsal 0.676 (n = 165) and ventral 0.602 (n = 59), p = 0.033 and 0.040. This is weak support. The difference is significant under 6 of 24 combinations, and not under the main reading (0.696 and 0.666, p = 0.26). "+LIST+"it is not significant either (0.664 and 0.617, p = 0.25). The dorsal mean in Figure 5A is about 0.64.",0.602,[A_READ.format("resp-pooled, stable-all, base-set")],True)
o('latency-no-difference-pre',X,"The paper gives no definition of latency, no test, no threshold and no values (\"data not shown\"), and links no code, so any choice of method would be arbitrary. No latency was computed. Question for the authors: how was response latency measured, and with which test were the areas compared?",by='methods_underspecified')
o('shape-incidence-no-difference-pre',N,"Under the main reading, which alone decides, 25.0% of responsive dorsal neurons (85 of 340) and 11.5% of ventral ones (15 of 130) are shape selective, chi-square p = 0.0014, a difference the paper does not find. The ventral value expected is 26%. The other readings give p from below 0.001 to 0.079, nearly all below 0.05. "+LIST+"the shares are 30.5% (83 of 272) and 20.4% (11 of 54) with p = 0.13, no significant difference, as the paper says. The disagreement therefore comes from which neurons count as responsive, and is not evidence against the paper's result on its own selection.",11.5,["The size of the blocks in stable-cut is not in the paper; with blocks of twice the size p is 0.005 to 0.014 for the same base."])
o('fig5a-shape-si-pre',R,"Ventral neurons have the higher mean index with p < 0.05 and a ventral mean within tolerance under 17 of 24 combinations, for example 0.429 dorsal and 0.513 ventral (p = 0.0021) with neurons responsive to the feature set. Under the main reading the test holds (0.466 and 0.560, p = 0.00018) but the ventral mean is above 0.49 by more than the tolerance. "+LIST+"0.412 and 0.520 (p = 0.0011) match, and Figure 5A shows a dorsal mean of about 0.41.",0.513,[A_READ.format("resp-any, stable-cut, base-set")],True)
o('shape-si-pre-spatially-selective',P,"The ventral group has only 2 to 4 neurons, so this is a weak test. Ventral is higher under every combination, significantly so under 9 of 72 (for example 0.601 with n = 3 against 0.391 with n = 103, p = 0.040), but never with a difference near 25% at the same time; there it is 35 to 73%. Under the main reading the means are 0.569 (n = 4) and 0.429 (n = 119), a difference of 32.7% of the dorsal mean, p = 0.20. "+LIST+"0.601 (n = 3) and 0.408 (n = 119), p = 0.10.",32.7,[A_READ.format("resp-any, base-set"),"The location of the feature set is taken from the set's name in SummaryDatabase.xlsx; when a neuron has two feature sets, one at a location that meets the 50% rule is used."],True)
o('shape-si-pre-fovea',P,"Ventral is significantly higher under 6 of 72 combinations (resp-any, all trials, base-either), 0.554 (n = 101) against 0.469 (n = 59), p = 0.046, a difference of 15 to 18% where the paper has 31%. It is not larger than in the spatially selective group, whose ventral mean rests on 2 to 4 neurons. The main reading gives 0.580 and 0.506, 14.6%, p = 0.094. "+LIST+"0.492 and 0.379 differ by 29.5% (p = 0.048), within tolerance of 31%, but not by more than the selective group (47.5%).",14.6,[A_READ.format("resp-any, stable-all, base-either"),"The sets FEATURE10 and FEATURE20 are counted as shown at the fovea, as the data description says."],True)
o('fig4-example-neuron',R,"One neuron meets every condition under both treatments of unstable trials, ELV073_1668. It is dorsal, recorded before training, responds best to the location right of fixation, was shown the shapes there, and is selective for both sets (shape p = 0.0006). Its rates never rise along the order of Figure 4B read by columns: plus 11.9, number sign 11.7, H 9.6, inverted Y 8.8, square 8.8, triangle 8.3, diamond 6.9, circle 6.4 spikes/s. Inverted Y and square have equal rates, so either may come first. Ten neurons meet the other conditions and none of the other nine has this order.",None,["Two shapes with equal rates are accepted in either order."])
o('integrative-neurons-all-monkeys',R,"Under all 12 combinations each monkey has at least one responsive neuron selective for both sets. The main reading gives 48 in EL, 6 in BE, 2 in AD and 1 in the fourth monkey (SCR), with 85 shape-selective dorsal and 15 spatially selective ventral neurons. The monkey SCR rests on a single neuron.")
o('fig3a-delay-incidence-pre',P,"The values are well above the paper's under every reading (32.6 to 63.9% dorsal and 24.7 to 65.0% ventral, against 22 and 14%), and the areas differ significantly with dorsal higher only under 8 of 48 combinations (the best stimulus tested, first delay), for example 33.1 and 24.7%, p = 0.00087. Under the main reading they do not differ (47.0 and 43.6%, p = 0.22). "+LIST+"the values are 22.3 and 13.8%, p = 8.9e-05, as in the paper.",[47.0,43.6],[A_READ.format("resp-best, first delay")],True)
o('delay-spatial-incidence-pre',P,"Dorsal is higher under all 48 combinations with p at most 5.2e-06, but no combination gives both percentages. The main reading gives 27.4% dorsal (91 of 332) and 5.1% ventral (11 of 215), p = 6.2e-11, against 43 and 4%. The dorsal share reaches 41.6% under some readings, within tolerance, while the ventral share is then not. "+LIST+"39.7 and 1.6%, p = 1.4e-08. The paper's bound of 1e-20 is not reached; the smallest p is 1.6e-12.",[27.4,5.1])
o('delay-spatial-si-pre',P,"The mean index is significantly higher in dorsal neurons under 21 of 48 combinations, but both means are above the paper's under every one (dorsal 0.466 to 0.533 against 0.43, ventral 0.398 to 0.505 against 0.30). The main reading gives 0.524 and 0.492, p = 0.14. "+LIST+"0.434 and 0.309 (p = 0.00013) match when all trials are kept.",[0.524,0.492],[A_READ.format("for example resp-pooled, base-either, first delay")],True)
o('delay-shape-incidence-pre',P,"Under the main reading the dorsal share is higher (16.0%, 55 of 344, against 8.8%, 21 of 240), and no combination matches both 27 and 9%. The dorsal share is at most 26.1%, within tolerance, but the ventral one is then not. "+LIST+"23.0 and 9.1%, so only the ventral value matches.",[16.0,8.8])
STB="The recordings of monkey BE after spatial training are not in the data set. It holds 73 neurons of monkey AD where the paper has 339 of AD and BE, and the claim is about the two monkeys pooled. The data set's list of responsive neurons names 60 neurons that have no file, which with the 20 listed for AD make the paper's 80. For AD alone, not a test of the claim: "
def st(i,t): o(i,X,STB+t,by='data_missing')
st('fig3b-visual-incidence-spatial-training',"visual responses in 25.0% of 48 dorsal and 56.0% of 25 ventral neurons under the main reading (43.1 and 43.8% before training), and in 7 dorsal and 13 ventral neurons in the data set's list.")
st('fig6-stimulus-rate-spatial-training',"the mean stimulus rate over all stimuli is higher after training in all four pairs of area and set (location, dorsal 1.45 to 3.36 and ventral 2.64 to 6.42 spikes/s; shape, dorsal 3.05 to 3.52 and ventral 1.32 to 8.00).")
st('spatial-incidence-spatial-training',"57.1% of responsive dorsal neurons are spatially selective before training and 25.0% (of 12) after it.")
st('fig5ab-spatial-si-spatial-training',"the mean spatial index of dorsal neurons is 0.80 before and 0.53 after.")
st('fig5ab-shape-si-spatial-training',"the mean shape index is 0.55 before and 0.47 after in dorsal, and 0.68 and 0.36 in ventral neurons.")
st('fig7-generalized-increase',"the rates for the best and for the worst stimulus are both higher after training in all four pairs of area and set (dorsal, location, best 3.70 to 4.75 and worst 0.41 to 2.19 spikes/s). The mean rate over the other outer positions was not computed.")
st('fig3b-delay-incidence-spatial-training',"delay responses in 47.7% before and 45.8% after in dorsal, and 56.3 and 52.0% in ventral neurons; in the data set's list 24.6 and 20.8%, and 14.6 and 40.0%.")
st('fig6-delay-rate-spatial-training',"delay activity above fixation after the best location is 0.64 before and 0.15 spikes/s after in dorsal, and -0.10 and 1.05 in ventral neurons.")
st('fig6-delay-rate-feature-spatial-training',"delay activity above fixation over all shapes is 0.79 before and 0.09 spikes/s after in dorsal, and 0.19 and 0.81 in ventral neurons.")
st('delay-spatial-incidence-spatial-training',"32.3% before and 9.1% after of dorsal neurons with delay activity are spatially selective, and 30.8% of ventral ones after.")
st('delay-shape-incidence-spatial-training',"9.5% of dorsal and 38.5% of ventral neurons with delay activity are shape selective after spatial training.")
o('si-decrease-multiunit-snr',X,"The recordings of monkey BE after spatial training are not in the data set, there are no spike waveforms for the signal-to-noise control, and the files do not say which electrode a unit came from, which the multiunit control needs.",by='data_missing')
o('behavioral-performance',X,"The files hold no error trials and no field for the outcome of a trial. Trial numbers have gaps, but nothing says whether a missing trial was an error or a break of fixation, so correct trials over completed trials cannot be computed. As a share of the last trial number, the trials in the files are on average 70.7% (location) and 63.3% (shape) for EL and 28.7 and 26.9% for AD, far below the paper's 92 and 84%, as expected if breaks of fixation are among the missing trials.",by='data_missing')
o('response-bias',X,"Hit and false alarm rates need the error trials and the choice made, and neither is in the files (see behavioral-performance).",by='data_missing')
o('fig3c-visual-incidence-post',R,"Both percentages match under 3 of 12 combinations (the best stimulus tested), for example 44.2% dorsal (272 of 616) and 23.1% ventral (91 of 394). The main reading gives 52.1 and 30.5%, dorsal within 10% widening of neither (tolerance 4.7) and both higher than the paper. "+LIST+"45.9% (283) and 21.6% (85) match, against the paper's 286 and 87.",[44.2,23.1],[A_READ.format("resp-best, stable-cut, count-all"),"18 neurons listed under both areas are left out; counting them as dorsal or as ventral does not change the outcome."],True)
O['fig3c-visual-incidence-post']['txt']=O['fig3c-visual-incidence-post']['txt'].replace("52.1 and 30.5%, dorsal within 10% widening of neither (tolerance 4.7) and both higher than the paper.","52.1 and 30.5%, both above the tolerance.")
o('fig8-stimulus-rate-post',R,"Under 41 of 48 combinations, the main one included, the mean rate during the stimulus rises in both areas and sets and more so in ventral neurons. In the main reading (all stimuli, monkeys EL and AD) location goes from 3.70 to 5.76 in dorsal and 2.18 to 5.87 spikes/s in ventral neurons, and shape from 6.08 to 7.16 and 2.61 to 5.50. The dorsal rise for shapes is not significant (p = 0.18); the other three are (p at most 0.001). The ventral rates rise under every combination.",None,[A_READ.format("the main reading")],True)
o('fig8-baseline-erodes-contrast',R,"With the difference read as the paper's contrast ratio, all 48 combinations give a higher baseline and a smaller contrast after training in all four pairs of area and set, whether the baseline is fixation or the worst stimulus. In the main reading fixation rises from 2.82 to 4.40 (dorsal, location) and 1.45 to 4.62 spikes/s (ventral, location). With the difference read as best minus worst in spikes/s, it shrinks in at most one of four pairs. The absolute difference between best and worst responses is therefore not eroded; the ratio falls because both rates rise.",None,[A_READ.format("the contrast ratio, which is the paper's selectivity measure")],True)
o('fig9-selective-proportions-decline',R,"All six proportions are lower after training under 6 of 24 combinations (resp-pooled), though by as little as 0.3 percentage points for ventral shape. In the main reading the three dorsal proportions fall (location 60.5 to 49.8%, shape 27.6 to 20.6%, both 21.8 to 12.8%) and the ventral ones do not change (15.8 to 16.9%, 12.9 to 13.0%, 2.7 to 2.7%), four of six lower. The dorsal decline holds in every combination shown; the ventral one is not established by the named readings. "+LIST+"all six fall under all 8 combinations, by more (ventral location 41.7 to 22.9%, shape 28.6 to 13.8%), close to Figure 9.",None,[A_READ.format("resp-pooled")],True)
O['fig9-selective-proportions-decline']['txt']=O['fig9-selective-proportions-decline']['txt'].replace("The dorsal decline holds in every combination shown; the ventral one","The ventral decline")
o('spatial-incidence-post',R,"Both percentages match under 6 of 24 combinations, for example 56.1% dorsal (133 of 237) and 22.2% ventral (18 of 81), p = 1.3e-07, with neurons responsive to the spatial set. Dorsal is higher with p at most 4.6e-05 under all 24. The main reading gives 49.8 and 16.9%. "+LIST+"54.5 and 22.9% match.",[56.1,22.2],[A_READ.format("resp-any, stable-cut, base-set")],True)
o('fig9a-both-selective-dorsal-decrease',R,"The share of responsive dorsal neurons of EL and AD selective for both sets falls from 21.8% (48 of 220) to 12.8% (37 of 290), p = 0.0066, in the main reading, and significantly under 19 of 24 combinations (largest p 0.17). By monkey, EL falls from 24.5 to 14.3% while AD goes from 1 of 28 to 5 of 66, so the decrease is EL's.",None,[A_READ.format("the main reading")],True)
o('hemisphere-control',X,"The data set does not say which hemisphere a neuron was recorded in, nor which monkey was sampled in both.",by='metadata_insufficient')
o('selective-proportions-multiunit-snr',X,"The multiunit control needs the electrode of each unit, which the files do not give, and the signal-to-noise control needs spike waveforms, which are not in the data set. As an illustration only, all units of a session were summed into one record. The share selective then falls after training for both sets in dorsal records (location 64.9 to 55.9%, shape 36.6 to 29.9%) and in ventral ones (28.6 to 18.2%, 18.8 to 12.9%) with stable-cut; with all trials kept, ventral location rises (20.0 to 23.5%).",by='metadata_insufficient')
o('fig5c-si-decrease-post',R,"Under 32 of 48 combinations, the main one included, the main effect of training has p < 0.05 for both sets and both areas have lower means after it. In the main reading (four monkeys before training, type II sums) location goes from 0.696 to 0.632 in dorsal and 0.666 to 0.541 in ventral neurons (p = 1.5e-06), and shape from 0.466 to 0.442 and 0.560 to 0.469 (p = 0.0075). The effect for location is significant under every combination (p at most 0.00084); for shape p goes up to 0.26.",None,[A_READ.format("the main reading, with the four monkeys of Figure 5A before training"),"The sums of squares are not named; type II and type III are both run."],True)
o('fig5c-spatial-si-region-post',R,"The spatial index is higher in dorsal (0.632, n = 305) than in ventral neurons (0.541, n = 118) in the main reading, p = 0.00071, and with p < 0.05 under 17 of 24 combinations. "+LIST+"0.615 and 0.456, p = 1.8e-07. It holds in both monkeys (AD 0.60 and 0.54, EL 0.64 and 0.54).",None,[A_READ.format("the main reading")],True)
o('fig5c-shape-si-no-difference-post',R,"Under the main reading the shape index does not differ between areas, 0.442 dorsal (n = 306) and 0.469 ventral (n = 114), p = 0.29. "+LIST+"p = 0.42. Among the other readings only resp-pooled with base-either gives p < 0.05 (0.008 to 0.060). The decrease from before training is larger in ventral neurons (-0.091 against -0.025 with four monkeys), as the paragraph on Figure 10 says and not the one on Figure 5C.",None,["The size of the blocks in stable-cut is not in the paper; with blocks of twice the size p = 0.78."])
CONJ="The conjunction sets are not in SummaryDatabase.xlsx, and FeatureSpatialClass.xlsx gives the locations and shapes of one example set only (CD1), so the two {} of a neuron's conjunction set cannot be found in its {} set and the two tasks cannot be compared. Within the conjunction sets alone, assuming the layout of CD1, the contrast between the two {} is {}. This does not decide the claim."
o('fig10a-conjunction-spatial-contrast',X,CONJ.format("locations","spatial","locations","0.192 in dorsal (n = 74) and 0.164 in ventral neurons (n = 32), p = 0.48"),by='metadata_insufficient')
o('fig10b-conjunction-shape-contrast',X,CONJ.format("shapes","feature","shapes","0.118 in dorsal (n = 74) and 0.088 in ventral neurons (n = 32), p = 0.22"),by='metadata_insufficient')
o('delay-incidence-post',P,"No combination gives the four percentages. A significant increase is found in at least one area under 30 of 48 combinations. In the main reading ventral neurons with delay activity rise from 45.8 to 55.1% (p = 0.011) and dorsal ones from 47.4 to 52.8% (p = 0.072), against 13 to 32 and 23 to 41% in the paper. "+LIST+"the values are 12.9 to 32.2% and 23.7 to 40.1% (p below 1e-08), as in the paper.",[47.4,52.8,45.8,55.1],[A_READ.format("the main reading")],True)
o('fig8-delay-rate-post',R,"Delay rates rise in both areas and sets under 46 of 48 combinations, but the rise is larger in ventral neurons for both sets under only 2 (the best stimulus, monkeys EL and AD, base-either, stable-cut), where location rises by 2.31 in dorsal and 3.61 spikes/s in ventral neurons and shape by 2.18 and 2.43. In the main reading the ventral rise is larger for location (3.34 against 2.24) and not for shape (2.10 against 2.29). The part of the claim about ventral cortex is weakly supported for shapes. "+LIST+"it holds under 6 of 16 combinations.",None,[A_READ.format("the best stimulus, resp-any, stable-cut, base-either, pre-same")],True)
o('delay-spatial-selectivity-post',P,"Under all 48 combinations dorsal neurons are more often selective and have the higher index (p at most 0.03), but the four values never match together. The main reading gives 38.3 and 7.0% selective and indices of 0.506 and 0.427 (p = 9.8e-05), against 44, 11, 0.45 and 0.32. "+LIST+"45.1, 12.0%, 0.473 and 0.339 match all four (p = 3.1e-08).",[38.3,7.0,0.506,0.427])
o('delay-shape-incidence-post',R,"Both percentages match under 5 of 24 combinations, for example 16.1% dorsal (51 of 316) and 9.2% ventral (16 of 174). The main reading gives 15.3 and 7.7%, and there the two differ (p = 0.0098), so that \"comparable\" does not hold under it; p is below 0.05 in four of the matching combinations printed too, except one (0.068). "+LIST+"16.5 and 10.9% match with p = 0.16.",[16.1,9.2],[A_READ.format("resp-any, stable-cut, base-set, either delay")],True)
O['delay-shape-incidence-post']['txt']=O['delay-shape-incidence-post']['txt'].replace("p is below 0.05 in four of the matching combinations printed too, except one (0.068).","among the four matching combinations printed, p is 0.022 to 0.068.")
o('delay-both-selective-pre-post',P,"The share selective for both does not change, 4.3% (14 of 328) before and 5.1% (26 of 505) after training, chi-square p = 0.56, but both values are below 7% by more than the tolerance. "+LIST+"the shares are 7.0% (9 of 129) and 7.6% (26 of 344), p = 0.83, both matching. With the four monkeys before training, some readings give an increase with p down to 0.030.",[4.3,5.1],["The size of the blocks in stable-cut is not in the paper; with blocks of twice the size p is 0.13 to 0.40 with the same monkeys and resp-any."])
SUB="The data set gives the area of a neuron as dorsal or ventral only. Nothing says whether a dorsal neuron came from the principal sulcus or the superior-lateral part, and no recording coordinates are given."
o('principal-superior-incidence-pre',X,SUB,by='metadata_insufficient')
o('principal-superior-si-pre',X,SUB,by='metadata_insufficient')
o('fig11-rate-principal-superior-post',X,SUB+" The recordings of monkey BE after spatial training, part of the pooled trained stages, are also missing.",by='metadata_insufficient')
o('superior-lateral-selectivity-unchanged',X,SUB+" The recordings of monkey BE after spatial training, part of the pooled trained stages, are also missing.",by='metadata_insufficient')
o('shape-no-region-difference-trained',X,"Two of the three comparisons need the neurons of monkey BE after spatial training, which are not in the data set (it holds 73 of 339). The third, the share of shape-selective neurons after all tasks, does not differ significantly under the main reading: 20.6% dorsal (63 of 306) and 13.0% ventral (15 of 115), p = 0.076. For AD alone after spatial training the shares are 8.3 and 14.3% and the mean indices 0.47 and 0.36.",by='data_missing')
o('recruitment-ventral-delay',R,"All parts of the criterion hold under 7 of 96 combinations, all with the four monkeys before training and the rise in percentage points, for example (resp-any, stable-cut) 5.4 dorsal and 7.5 ventral for the stimulus and 5.8 and 11.5 points for the delay. Under the main reading, with the same monkeys, the dorsal share of visual responses does not rise (-0.7 points), and none of the 48 combinations with the same monkeys meets the criterion even in part. The named readings therefore support the claim weakly. "+LIST+"it holds under all 32 combinations (rises of 3.4, 11.5, 16.4 and 19.3 points with the same monkeys).",None,[A_READ.format("pre-four, percentage points, resp-any, stable-cut")],True)
assert set(O)==set(claims),set(claims)^set(O)
for i,v in O.items():
    if v['out']!=X:
        v['dev'].append("The rule for stable-cut leaves the size of a block of trials open (Methods, \"Data were truncated so that analysis was performed on a range of trials with a stable firing rate\"). Assumed here: as many successive correct trials as the set has stimuli.") if i not in('fig4-example-neuron',) else None
        if i not in ('fig4-example-neuron','integrative-neurons-all-monkeys'): v['dev'].append("The data set lists 1345 neurons before training and 1028 after all tasks, where the paper has 1365 and 1012.")
O['integrative-neurons-all-monkeys']['dev']=O['integrative-neurons-all-monkeys']['dev']
O['fig4-example-neuron']['dev'].append("The responses are the mean rates in the 0.5 s of the first stimulus, on all trials and after truncation.")
for i in ('shape-incidence-no-difference-pre','fig5c-shape-si-no-difference-post','delay-both-selective-pre-post'):
    O[i]['dev']=[d for d in O[i]['dev'] if not d.startswith('The rule for')]
    O[i]['dev'][0]=O[i]['dev'][0].replace("is not in the paper;","is not in the paper and is assumed to be one presentation of each stimulus;")
import textwrap
W=lambda t:textwrap.fill(t,100,break_long_words=False,break_on_hyphens=False)
LAB={R:'reproduced',P:'partially reproduced',N:'not reproduced',X:'blocked'}
lab=lambda i:LAB[O[i]['out']]+(': '+O[i]['by'].replace('_',' ') if O[i]['by'] else '')
cells=[];n=[0]
def cid(s): n[0]+=1; return hashlib.md5((str(n[0])+s).encode()).hexdigest()[:8]
def md(s): cells.append(dict(cell_type='markdown',id=cid(s),metadata={},source=s.splitlines(True)))
def code(s,tags=()): cells.append(dict(cell_type='code',id=cid(s),metadata={'tags':list(tags)} if tags else {},execution_count=None,outputs=[],source=s.splitlines(True)))
md("""# Reproducing Meyer et al. (2011) from CRCNS pfc-3

**Paper.** Meyer T, Qi XL, Stanford TR, Constantinidis C (2011). Stimulus selectivity in dorsal and
ventral prefrontal cortex after training in working memory tasks. *Journal of Neuroscience*
31(17):6266-6276. [doi:10.1523/jneurosci.6798-10.2011](https://doi.org/10.1523/jneurosci.6798-10.2011).
The claims file was written from the version of record.

**Data set.** CRCNS pfc-3, [doi:10.6080/K0ZW1HVD](https://doi.org/10.6080/K0ZW1HVD), version
`unversioned`: CRCNS data sets have no versions, and the paper cites none. The files read, with the MD5
sums the data set's `checksums.md5` gives for them, are

- `data.tar.gz` 76eecfcd38decbbf3038c5a453b73dd3
- `SummaryDatabase.xlsx` a54123bddba57e4a8ffc045dfdbe4785

and the documentation (version 0.8, May 9, 2016) and `FeatureSpatialClass.xlsx`
(cf4cec6c3a4510491099e6f53a40cc85) were read for the meaning of the codes. The files are streamed from
the public bucket `crcnsarchive`, under `pfc-3/live/`.

**How the claims are judged.** The paper leaves several details of its analysis open, and the claims file
names the readings its text allows. Each section runs every combination of them, prints the main reading,
the combinations that match best and the range over all, and gives the outcome the criterion assigns.
The data set also holds the authors' own lists of neurons with visual and delay responses (sheet
TaskResponses). They are not one of the named readings, so they are shown as a variant and decide nothing.

No random numbers are drawn anywhere in this notebook.

| Claim | Status |
|---|---|
"""+"\n".join(f"| {i} | {'blocked: '+O[i]['by'].replace('_',' ') if O[i]['by'] else 'tested'} |" for i in claims))
code('''import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import pfc3

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 60)
pd.set_option("display.max_rows", 300)
warnings.filterwarnings("ignore", category=RuntimeWarning)

started = time.time()
listed, lists = pfc3.load_summary()
trials, empty = pfc3.load_trials()
listed = pfc3.add_feature_files(listed, trials)
print(f"loaded {trials.key.nunique()} files with trials from CRCNS pfc-3 in {time.time() - started:.0f} s")
files = pfc3.measure_files(trials, listed)
D = pfc3.Data(files, listed, lists)
print(f"measured {files.key.nunique()} listed files in {time.time() - started:.0f} s")''')
md("## Data check\n\nEach check of the metadata against the values is stated under its output.")
NOTE=["""The names of the monkeys are ADR (AD in the paper), BEN (BE), ELV (EL) and SCR (the fourth, not named in the
paper). The sheets list 1345 neurons before training and 1028 after all tasks, close to the paper's 1365
and 1012, and 73 after spatial training where the paper has 339 (see below). Neuron numbers are unique
within a monkey, so a number names one neuron. No neuron number appears at two stages.""",
"""The windows of the paper fit the times in the files: at least 1 s before the first stimulus, 2.03 s from
the first to the second stimulus, times in seconds. Presentations per stimulus are mostly 12, fewer than
the paper's typical 20. The rate fields agree with the spike times, except that the delay field uses the
actual end of the delay and so differs slightly from a 1.5 s window. The three files of session SCR001 have no fixation
period, so responsiveness cannot be tested for them.""",
"""Before the stimulus the share of selective files is at or below chance (0.05) in every group, and during
it the share for location is above chance in every group, most clearly in EL and AD. Spikes and events
therefore share a clock at the level of monkey and stage. For single sessions this is shown only for those
counted in the last line; the others have too few selective neurons to tell, and are consistent with it.""",
"""The lists give the paper's counts of visually responsive neurons almost exactly (286 of the paper's 287 are
in this table, as one belongs to session SCR001, and 55 of 55 before training; 286 of 286 and 85 of 87 after
all tasks) and its percentages with delay activity. They are therefore the
paper's selection, or very close to it. No named reading of the responsiveness test gives the same neurons:
the best agrees for 86% of neurons on CUE and 80% on DELAY, and every one selects more neurons."""]
si=0
FT={'finding-spatial-training-monkey-missing':"### Recordings of monkey BE after spatial training are missing",'finding-no-position-electrode-waveform':"### No position within dorsal cortex, hemisphere, electrode or waveform",'finding-conjunction-sets-unlabelled':"### The conjunction sets have no labels",'finding-duplicate-units':"### Units deposited twice under two numbers",'finding-neurons-in-both-areas':"### Neurons listed in both areas",'finding-files-without-area':"### Files without an area",'finding-only-correct-trials':"### No error trials and no trial outcome",'finding-target-times':"### Files after spatial training have the format of passive viewing",'finding-trial-times':"### Irregular files and trials"}
FN={'finding-target-times':"The data description says that Target_onT is absent in the passive tasks. The files labelled as recorded after\nspatial training have no target times and a reward at the end of the second delay, as before training,\nalthough the paper's spatial task ends with choice targets. Forty files from before training have target times but the same reward time.",
'finding-duplicate-units':"The sheets never list both files of a pair (their notes say \"Duplicates Removed\"), so the analysis below is\nnot affected. Someone who takes all files counts these units twice.",
'finding-neurons-in-both-areas':"They are left out of the comparisons below, and each section shows what changes when they count as dorsal or as ventral."}
for tag,c in K:
    if tag in FT: md(FT[tag])
    code(c,[tag] if tag!='sanity' else ['sanity'])
    if tag=='sanity': md(NOTE[si]); si+=1
    elif tag in FN: md(FN[tag])
md("## Selections shared by the claims")
code(SETUP.strip('\n'))
def quote(i):
    c=claims[i]; return f"**{i}.** {' '.join(c['statement'].split())}\n\n> {' '.join(c['quote'].split())}\n\n({' '.join(c['source'].split())})"
def res(i): md(W(f"**Result: {lab(i)}.** "+O[i]['txt']))
md("## Tested claims")
for ids,c in C:
    ids=ids if len(ids)==1 else ids[:1]
    for i in ids: md("### "+i+"\n\n"+quote(i))
    code(c,[f'claim:{i}' for i in ids])
    for i in ids: res(i)
md("### Percentages against the paper\n\nThe paper's values are those in the claims file. The first line of each row is the paper's.".replace(" The first line of each row is the paper's.",""))
code(FIG[0][1],['overview'])
md("## Claims that cannot be tested\n\nWhere the data allow a part of a claim, or something near it, it is shown here. None of it decides an outcome.")
done=set()
for ids,c in BL:
    for i in ids: md(quote(i))
    code(c,[f'claim:{i}' for i in ids])
    for i in ids: res(i);done.add(i)
rest=[i for i in claims if O[i]['out']==X and i not in done]
md("The remaining blocked claims have no part to show.")
for i in rest: md(quote(i)); res(i)
CAUT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
from collections import Counter
cnt=Counter(v['out'] for v in O.values());print(cnt)
md("## Summary\n\n"+W(CAUT)+"\n\n| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| {i} | {lab(i)}{' (assumption)' if O[i]['assumed'] else ''} |" for i in claims)+"\n\n"+W("**The pattern.** The differences between dorsal and ventral cortex in responsiveness and spatial selectivity, and the lower selectivity after training in all tasks, are in the data. The percentages depend strongly on how a responsive neuron is defined. The test as the Methods describe it selects more neurons than the paper counts, above all for the delay and in ventral cortex. With the authors' own lists of responsive neurons the percentages in the figure above differ from the paper's by 1.4 points on average, against 9.9 with the main reading.")+"\n\n"+W("**How the analysis differs from the paper's.** The responsiveness test, the truncation of unstable recordings and the base of the percentages are run in every reading the claims file names, because the paper does not fix them. The size of the trial blocks used for truncation is an assumption. Outcomes marked (assumption) hold under some readings and not others. Neurons listed under both areas are left out.")+"\n\n"+W("**What was found about the data set.** The recordings of monkey BE after spatial training are missing, which blocks every claim about that stage. There is no position within dorsal cortex, hemisphere, electrode, waveform or error trial. The conjunction sets carry no locations or shapes. 186 pairs of files hold the same spikes under two numbers, 18 neurons are listed in both areas, and 2164 files belong to neurons with no area. The files of monkey AD after spatial training have the format of passive viewing."))
nb=dict(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}},nbformat=4,nbformat_minor=5)
json.dump(nb,open('entries/meyer-2011/reproduce_meyer_2011.ipynb','w'),indent=1,ensure_ascii=False)
open('entries/meyer-2011/README.md','w').write(f"""# Meyer, Qi, Stanford & Constantinidis (2011) from CRCNS pfc-3

Tests the findings of [Meyer et al. (2011)](https://doi.org/10.1523/jneurosci.6798-10.2011) on
[CRCNS pfc-3](https://doi.org/10.6080/K0ZW1HVD), single neurons in dorsal and ventral prefrontal cortex
of four monkeys before and after training in working memory tasks.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {i} | {lab(i)[0].upper()+lab(i)[1:]} |" for i in claims)+f"""

{W(CAUT)}

"""+W("The paper leaves open how a responsive neuron is defined, how unstable recordings are cut, and what the percentages are taken over. The notebook runs every reading the claims file names. The data set also holds the authors' own lists of responsive neurons. With them most percentages match the paper; they are shown beside each claim and do not decide outcomes.")+"\n\n"+W("Checks made on the data: counts of neurons by monkey, stage and area; the timing of trials; the stored rates against the spike times; selectivity before and after stimulus onset, to show that spikes and events share a clock; duplicated units; and the authors' lists against the paper's counts.")+"""

- `reproduce_meyer_2011.ipynb`: the analysis, about three minutes, half a minute of it streaming the files.
- `pfc3.py`: loading, the measures of each neuron, and the grid of readings. Other notebooks on this data
  set can import it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/meyer-2011-01.yaml`](../../attempts/meyer-2011-01.yaml).
""")
NBN='reproduce_meyer_2011.ipynb'
tagged={t for c in cells for t in c['metadata'].get('tags',[])}
outs=[]
for i in claims:
    v=O[i];d=dict(claim=i,outcome=v['out'])
    if v['by']: d['blocked_by']=v['by']
    if f'claim:{i}' in tagged: d.update(notebook=NBN,output=f'claim:{i}')
    if v['measured'] is not None: d['measured']=v['measured']
    if v['assumed']: d['assumed']=True
    d['notes']=v['txt']
    if v['assumed']: d['notes']+=" Question for the paper's authors: which test, on which stimuli and trials, defined a responsive neuron, how were unstable recordings truncated, and over which neurons was this taken?"
    if v['dev'] and v['out']!=X: d['deviations']=v['dev']
    outs.append(d)
def f(kind,sev,tag,s,**k):
    d=dict(kind=kind,**k)
    d['statement']=s
    if sev: d['severity']=sev
    if tag: d.update(notebook=NBN,output=tag)
    return d
FI=[
f('data_missing','major','finding-spatial-training-monkey-missing',"The recordings of monkey BE after spatial training are not in the data set. The files hold 73 neurons of that stage, all from AD, where the paper has 339 from AD and BE. The sheet TaskResponses names 60 neurons with visual and 70 with delay responses, numbered 7010 to 7354, that have no file; the 60 and the 20 listed for AD add up to the paper's 80 responsive neurons. Every claim about the stage after spatial training is blocked."),
f('metadata_insufficient','major','finding-no-position-electrode-waveform',"A neuron's position is given only as dorsal or ventral. The part of dorsal cortex (principal sulcus or superior-lateral), the hemisphere and the electrode are not given, and there are no spike waveforms, so the paper's analyses by part of dorsal cortex, by hemisphere, of multiunit records and of neurons matched for signal-to-noise ratio cannot be repeated. The data description calls a session a single electrode recording session, while sessions hold up to 21 units and the paper used up to eight electrodes."),
f('metadata_insufficient','major','finding-conjunction-sets-unlabelled',"The conjunction sets (265 files with eight classes and a quarter of match trials) are not listed in SummaryDatabase.xlsx, although the data description says the modality of a set is given there. FeatureSpatialClass.xlsx gives the locations and shapes of one example, CD1. The stimuli of the other sets are unknown, so conjunction responses cannot be compared with those in the spatial and feature sets."),
f('other','major','finding-duplicate-units',"186 pairs of files in 23 sessions hold the same spike times under two neuron numbers. SummaryDatabase.xlsx never lists both files of a pair, and its notes say duplicates were removed, but the files themselves are not marked: 156 pairs have neither file in the sheets. An analysis of all files counts these units twice.",about='data'),
f('metadata_error','major','finding-neurons-in-both-areas',"18 neurons after training in all tasks (sessions ADR053, ELV109 and ELV148) are listed twice in SummaryDatabase.xlsx, once as dorsal and once as ventral. Which area is right cannot be told from the files."),
f('metadata_insufficient','major','finding-files-without-area',"3380 of the 7931 files with trials are not listed in SummaryDatabase.xlsx, although the description says it lists all neurons. 2164 of them belong to 867 neurons that are listed nowhere, so their area and training stage are unknown. 219 of the neurons in the list of visual responses are among them. The 71 feature files of the neurons listed after spatial training are also left out, so the location of the shapes is unknown for them."),
f('data_missing','major','finding-only-correct-trials',"The files hold no error trials and no field for the outcome of a trial. Trial numbers have gaps, but errors and breaks of fixation cannot be told apart, so performance and response bias cannot be computed."),
f('metadata_insufficient','major','finding-target-times',"The files of monkey AD labelled as recorded after spatial training have no Target_onT and a reward 2.03 s after the second stimulus, like the files from passive viewing, although the paper describes a task that ends with choice targets. The description says Target_onT is absent only in passive tasks. The files do not settle whether the monkey performed the task in these recordings. Conversely, 40 files from before training (ADR017, BEN049_2, BEN066_2) have target times."),
f('format_error','minor','finding-trial-times',"Irregular files. In SCR001 the first stimulus comes 0.04 s after the start of the trial, so there is no fixation period. 90 trials in 18 listed files have a first delay shorter than in the design. 15 files of SCR sessions not in the sheets have times counted from the start of the session. 31 files have an empty MatData, and 79 files are logs of errors, not neurons."),
f('metadata_insufficient','minor',None,"The sheet TaskResponses of SummaryDatabase.xlsx, with its columns CUE and DELAY, is not described. The counts show that it lists the neurons the paper counts as having visual and delay responses."),
f('other','minor',None,"The sheets list 1345 neurons before training and 1028 after training in all tasks, where the paper reports 1365 and 1012.",about='data'),
f('methods_unavailable',None,None,"The test that defines a responsive neuron cannot be repeated from the paper. The Methods give a paired t test against fixation, p < 0.05, \"for either a spatial or a shape stimulus\", and not whether each stimulus, the pooled trials or the best stimulus is tested, nor any further condition. The three readings select 15 to 26% of ventral neurons before training for visual responses, and 25% or more for the delay, against the paper's 9 and 14%. They agree with the authors' own lists for at most 86% (visual) and 80% (delay) of neurons. Question for the authors: how exactly were the neurons in the sheet TaskResponses selected?"),
f('methods_unavailable',None,None,"The Methods truncate recordings whose baseline depends on the trial sequence without giving the grouping of trials or the rule. Here successive blocks of one presentation per stimulus are compared and the longest stable run is kept. Question for the authors: how were trials grouped, and which range was kept?"),
f('methods_unavailable',None,None,"The base of the selectivity percentages and mean indices (neurons responsive to either set or to the set in question), the monkeys of the pretraining group in each comparison, and what the 31% and 25% differences between shape indices are relative to are not stated. Several outcomes depend on them. Question for the authors: which were used?"),
f('methods_unavailable',None,None,"Response latencies are compared between areas without a definition of latency, a test or values. Question for the authors: how was latency measured and compared?"),
f('paper_inconsistency',None,None,"The Results give the decrease of shape selectivity in dorsal cortex as the reason the difference between areas disappears after training (paragraph on Figure 5C), and two paragraphs later the decrease in ventral cortex. The data show the larger decrease in ventral neurons (-0.091 against -0.025 in mean index, main reading)."),
]
rec=dict(schema_version=3,id='meyer-2011-01',datasets=[dict(archive='crcns',id='pfc-3',version='unversioned',doi='10.6080/K0ZW1HVD',relation='primary')],paper='doi:10.1523/jneurosci.6798-10.2011',date='2026-12-22',entry='meyer-2011',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/50989368383')),
 outcomes=outs,findings=FI)
import datetime;rec['date']=datetime.date(2026,12,22)
open('attempts/meyer-2011-01.yaml','w').write(yaml.safe_dump(rec,sort_keys=False,width=100,allow_unicode=True))
E
python $TMPDIR/build.py && python - <<'E'
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d['properties']['findings'],indent=0)[:5000]);print(json.dumps(d['properties']['outcomes']['items']['properties']['measured']))
E
grep -n "—\|–\|rather" entries/meyer-2011/* attempts/meyer-2011-01.yaml | cut -c1-200
python tools/entry.py lock entries/meyer-2011 2>&1 | tail -5; python tools/entry.py check entries/meyer-2011
```

```
Counter({'blocked': 24, 'reproduced': 17, 'partially_reproduced': 10, 'not_reproduced': 1})
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"statement"
],
"properties": {
"kind": {
"enum": [
"metadata_error",
"data_missing",
"identifier_missing",
"metadata_insufficient",
"selection_undocumented",
"methods_unavailable",
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q2.py <<'E'
import os
s=open(os.environ['TMPDIR']+'/rundev2.py').read().replace('K+BL+FIG+sel4','[c for c in C if c[0][0] in ("fig8-stimulus-rate-post","fig9-selective-proportions-decline")]')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(s)
g=results['fig9-selective-proportions-decline'];x=g[g.status==2]
print(x.iloc[:,:6].to_string());print((x.v_shape_pre-x.v_shape_post).round(3).tolist(),(x.v_location_pre-x.v_location_post).round(3).tolist())
print(((g.d_location_post<g.d_location_pre)&(g.d_shape_post<g.d_shape_pre)&(g.d_both_post<g.d_both_pre)).sum(),len(g))
E
$TMPDIR/v/bin/python $TMPDIR/q2.py
```

```
resp stab    base       both_base  status  lower
8   pooled  cut  either       both sets       2      6
10  pooled  cut     set       both sets       2      6
14  pooled  all     set       both sets       2      6
15  pooled  all     set  all responsive       2      6
22    best  all     set       both sets       2      6
23    best  all     set  all responsive       2      6
[0.463, 0.056, 0.385, 0.385, 1.003, 1.003] [1.216, 2.439, 0.58, 0.58, 0.993, 0.993]
24 24
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch3.py <<'E'
import os
p=os.environ['TMPDIR']+'/build.py';s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r("under 6 of 24 combinations (resp-pooled), though by as little as 0.3 percentage points for ventral shape.","under 6 of 24 combinations (four with resp-pooled, two with resp-best), though by 0.06 to 1.0 percentage points for ventral shape and 0.6 to 2.4 for ventral location.")
r('The dorsal decline holds in every combination shown; the ventral one is not established by the named readings. "','The dorsal decline holds in all 24 combinations; the ventral one is not established by the named readings. "')
r('''O['fig9-selective-proportions-decline']['txt']=O['fig9-selective-proportions-decline']['txt'].replace("The dorsal decline holds in every combination shown; the ventral one","The ventral decline")\n''','')
r('A_READ.format("resp-pooled")','A_READ.format("for example resp-pooled, stable-cut, base-either")')
r("the rates for the best and for the worst stimulus are both higher after training in all four pairs of area and set (dorsal, location, best 3.70 to 4.75 and worst 0.41 to 2.19 spikes/s).","the rates for the best and for the worst stimulus are both higher after training in three of four pairs of area and set (dorsal, location, best 3.70 to 4.75 and worst 0.41 to 2.19 spikes/s); in dorsal neurons the worst shape does not rise (2.19 to 2.14).")
r("The mean rate over the other outer positions was not computed.","The mean rate over the other outer positions was not computed, and the worst location stands in for it.")
r("the share of selective files is at or below chance (0.05) in every group","the share of selective files is near or below chance (0.05; from 0.000 to 0.054) in every group")
r("so a number names one neuron. No neuron number appears at two stages.","so a number names one neuron; none is used in two sessions.")
r("before training for visual responses, and 25% or more for the delay","before training for visual responses, and 24.7% or more for the delay")
r('return f"**{i}.** {','return f"{')
for i in ("Paper.","Data set.","How the claims are judged.","The pattern.","How the analysis differs from the paper's.","What was found about the data set."): r("**"+i+"**",i)
r("for i in ids: md(quote(i))","for i in ids: md('### '+i+'\\n\\n'+quote(i))"); r("for i in rest: md(quote(i)); res(i)","for i in rest: md('### '+i+'\\n\\n'+quote(i)); res(i)")
open(p,'w').write(s)
E
python $TMPDIR/patch3.py && python $TMPDIR/build.py && rm -rf entries/meyer-2011/__pycache__ && grep -c '\*\*' entries/meyer-2011/README.md; date -u; time python tools/entry.py all entries/meyer-2011 2>&1 | tail -15; date -u
```

```
Counter({'blocked': 24, 'reproduced': 17, 'partially_reproduced': 10, 'not_reproduced': 1})
0
Tue Dec 22 06:47:00 UTC 2026
Installed kernelspec registry-meyer-2011 in executed/meyer-2011/.venv/share/jupyter/kernels/registry-meyer-2011
0 error(s)
pass  reproduce_meyer_2011.ipynb  (69 s)

real	1m21.830s
user	2m34.492s
sys	0m4.931s
Tue Dec 22 06:48:22 UTC 2026
```

**Agent**

The full run passes in 69 s. Now I'm comparing the executed notebook with the record: each claim's printed outcome, and each cell's output against the numbers I wrote from.

**Agent calls Bash**

```bash
sed -i 's/runtime_minutes: 4/runtime_minutes: 2/' entries/meyer-2011/entry.yaml; sed -i 's/about three minutes, half a minute of it/one to two minutes, about half of it/' $TMPDIR/build.py; python $TMPDIR/build.py
python - <<'E'
import json,re,yaml,os
nb=json.load(open('executed/meyer-2011/reproduce_meyer_2011.ipynb'))
a=yaml.safe_load(open('attempts/meyer-2011-01.yaml'));o={x['claim']:x for x in a['outcomes']}
dev=open(os.environ['TMPDIR']+'/out.txt').read()+open(os.environ['TMPDIR']+'/out2.txt').read()
dl=set(l.strip() for l in dev.splitlines())
errs=0
for c in nb['cells']:
    t=[x[6:] for x in c['metadata'].get('tags',[]) if x.startswith('claim:')]
    if c['cell_type']!='code':continue
    txt=''.join(''.join(p.get('text','')) for p in c['outputs']); errs+=any(p['output_type']=='error' or p.get('name')=='stderr' for p in c['outputs'])
    m=re.search(r'Outcome by the criterion: (.*)',txt)
    if len(t)==1: print(t[0],'|',m and m[1],'|',o[t[0]]['outcome'], '' if not m or m[1].replace(' ','_')==o[t[0]]['outcome'] else '<<<<')
    new=[l for l in txt.splitlines() if l.strip() and l.strip() not in dl]
    if new: print('  NEW LINES',c['metadata'].get('tags'),len(new),new[:3])
print('errors/stderr cells',errs)
c=yaml.safe_load(open('claims/meyer-2011.yaml'))['claims']
for x in c:
    y=o[x['id']]; m=y.get('measured'); n=len(x.get('expected',[]))
    if m is not None and n!=(len(m) if isinstance(m,list) else 1): print('measured mismatch',x['id'],n,m)
    if y['outcome']!='blocked' and n and m is None: print('no measured',x['id'],n)
E
(python tools/entry.py all entries/meyer-2011 && python tools/entry.py handover entries/meyer-2011) 2>&1 | tail -6; ls -R executed/meyer-2011/handover; git status --short | grep -v '^?? \.' ; date -u
```

```
Counter({'blocked': 24, 'reproduced': 17, 'partially_reproduced': 10, 'not_reproduced': 1})
  NEW LINES None 2 ['loaded 7931 files with trials from CRCNS pfc-3 in 24 s', 'measured 4622 listed files in 32 s']
  NEW LINES ['finding-conjunction-sets-unlabelled'] 1 ["Tasks named in the sheets: ['FEATURE1', 'FEATURE10', 'FEATURE2', 'FEATURE20', 'FEATURE3', 'FEATURE4', 'FEATURE5', 'FEATURE6', 'FEATURE7', 'FEATURE8', 'FEATURE9', 'SPATIAL']"]
  NEW LINES ['finding-neurons-in-both-areas'] 3 ['ADR053 8 neurons: 6187, 6188, 6189, 6190, 6191, 6192, 6193, 6194', 'ELV109 6 neurons: 2105, 2106, 2107, 2108, 2109, 2111', 'ELV148 4 neurons: 2387, 2388, 2389, 2390']
fig3a-visual-incidence-pre | partially reproduced | partially_reproduced 
spatial-incidence-pre | reproduced | reproduced 
fig5a-spatial-si-pre | reproduced | reproduced 
shape-incidence-no-difference-pre | not reproduced | not_reproduced 
fig5a-shape-si-pre | reproduced | reproduced 
shape-si-pre-spatially-selective | partially reproduced | partially_reproduced 
shape-si-pre-fovea | partially reproduced | partially_reproduced 
fig4-example-neuron | None | reproduced 
  NEW LINES ['claim:fig4-example-neuron'] 4 ['all         9            1                       2', 'cut        10            1                       2', ' cut ELV073_1668        0.0   0.0006       plus      circle       0.9762    0.7857   True plus, number sign, H, square, inverted Y, triangle, diamond, circle 0.9762']
integrative-neurons-all-monkeys | reproduced | reproduced 
fig3a-delay-incidence-pre | partially reproduced | partially_reproduced 
delay-spatial-incidence-pre | partially reproduced | partially_reproduced 
delay-spatial-si-pre | partially reproduced | partially_reproduced 
delay-shape-incidence-pre | partially reproduced | partially_reproduced 
fig3c-visual-incidence-post | reproduced | reproduced 
fig8-stimulus-rate-post | reproduced | reproduced 
[... 26 more lines not kept]
```

**Agent**

The attempt on Meyer et al. (2011) is finished. The entry passes its checks, the notebook runs from a clean environment in 70 s, and the handover package is built. Of 52 claims, 17 are reproduced, 10 partially reproduced, 1 not reproduced and 24 blocked.

## 1. Outcomes

† marks an outcome that rests on an assumption: it holds under some of the readings the claims file names and not under others.

| Claim | Outcome |
|---|---|
| fig3a-visual-incidence-pre | Partial |
| spatial-incidence-pre | Reproduced † |
| fig5a-spatial-si-pre | Reproduced † (2 of 24 readings, weak) |
| shape-incidence-no-difference-pre | **Not reproduced** |
| fig5a-shape-si-pre | Reproduced † |
| shape-si-pre-spatially-selective, shape-si-pre-fovea | Partial † |
| fig4-example-neuron | Reproduced (the neuron is ELV073_1668) |
| integrative-neurons-all-monkeys | Reproduced |
| fig3a-delay-incidence-pre, delay-spatial-si-pre | Partial † |
| delay-spatial-incidence-pre, delay-shape-incidence-pre | Partial |
| fig3c-visual-incidence-post, fig8-stimulus-rate-post, fig8-baseline-erodes-contrast | Reproduced † |
| fig9-selective-proportions-decline, spatial-incidence-post, fig9a-both-selective-dorsal-decrease | Reproduced † |
| fig5c-si-decrease-post, fig5c-spatial-si-region-post | Reproduced † |
| fig5c-shape-si-no-difference-post | Reproduced |
| delay-incidence-post | Partial † |
| fig8-delay-rate-post | Reproduced † (2 of 48, weak) |
| delay-spatial-selectivity-post, delay-both-selective-pre-post | Partial |
| delay-shape-incidence-post | Reproduced † |
| recruitment-ventral-delay | Reproduced † (7 of 96, weak) |
| fig3b-visual-incidence-spatial-training, fig6-stimulus-rate-spatial-training, spatial-incidence-spatial-training, fig5ab-spatial-si-spatial-training, fig5ab-shape-si-spatial-training, si-decrease-multiunit-snr, fig7-generalized-increase, fig3b-delay-incidence-spatial-training, fig6-delay-rate-spatial-training, fig6-delay-rate-feature-spatial-training, delay-spatial-incidence-spatial-training, delay-shape-incidence-spatial-training, shape-no-region-difference-trained | Blocked: data missing |
| behavioral-performance, response-bias | Blocked: data missing |
| hemisphere-control, selective-proportions-multiunit-snr, fig10a-conjunction-spatial-contrast, fig10b-conjunction-shape-contrast, principal-superior-incidence-pre, principal-superior-si-pre, fig11-rate-principal-superior-post, superior-lateral-selectivity-unchanged | Blocked: metadata insufficient |
| latency-no-difference-pre | Blocked: methods underspecified |

**The not-reproduced claim is not evidence against the paper.** The data set's `TaskResponses` sheet appears to hold the authors' own lists of responsive neurons. With those lists as the selection, the absence of a difference holds (p = 0.13). Under the main reading, which alone decides, p = 0.0014.

## 2. The data set, assumptions and questions

**Findings about the data**
- **Missing recordings:** monkey BE's recordings after spatial training are absent. The files hold 73 of the paper's 339 neurons for that stage. The authors' lists name 60 visually responsive neurons with no file, which with the 20 listed for AD make the paper's 80.
- **Authors' lists:** with them, the 18 percentages I compared differ from the paper's by 1.4 points on average, against 9.9 with the main reading. No named reading gives the same neurons.
- **Missing labels and signals:** there is no position within dorsal cortex, hemisphere, electrode, waveform or error trial, and the conjunction sets have no locations or shapes.
- **Duplicates and conflicts:** 186 pairs of files hold the same spikes under two numbers, and 18 neurons are listed as both dorsal and ventral. 2,164 files belong to neurons with no area.
- **AD after spatial training:** these files have the format of passive viewing, with no choice-target times.

**Assumptions**
- To cut unstable recordings, a block is as many successive correct trials as the set has stimuli.
- Each † outcome adopts one matching reading, named in its record.
- Neurons listed in both areas are left out; counting them either way changes no outcome.

**Questions for the authors**
1. How exactly were responsive neurons selected?
2. How were trials grouped and cut for stability?
3. What are the percentages and the 25% and 31% differences taken over, and which monkeys form each pretraining group?
4. How was latency measured?

I asked a reader no questions.

## 3. Protocol points

1. **Authors' lists as a selection.** The protocol doesn't cover a data set that holds the authors' own selection when the criterion names other readings. I showed it as a variant beside each claim and let it decide nothing.
2. **"Under one combination" against "the outcome they all give".** The criteria accept a match under any one reading, while the protocol asks for agreement or an assumption. I followed the criteria and marked mixed results as assumed.
3. **Many readings make a match easier.** With up to 96 combinations, a lone match is weak evidence, and no rule says so. I give the number of matching combinations in the notes.
4. **Partly missing samples.** It is unclear whether a claim about two pooled monkeys should be tested on one. I blocked these claims and show AD's values without deciding on them.
5. **Several blocking reasons.** `blocked_by` takes one value, so I gave the main one and put the others in the notes.
6. **Severity of duplicates.** One recording deposited as two is a `critical` example, but here the summary sheets never list both files of a pair. I rated it `major`.
7. **Ties in an ordering.** The Figure 4 criterion doesn't say what to do with equal rates. Two shapes tie at 8.80 spikes/s, and I accepted either order.

## 4. Runtime and failures

- The work took about 20 minutes of the five hours, and no claim was blocked for time.
- My first parser stopped on files with an empty `MatData`, and one development script had a variable clash. Both were fixed before the final runs.
- Nothing is committed. The record is `attempts/meyer-2011-01.yaml` and the entry is `entries/meyer-2011/`.

## End of run

36 turns, 19 minutes, $5.04 at API prices, result: success.
