# lahijanian-2024 · author · run 52703487887

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper docs docs/archives entries claims attempts tools; wc docs/*.md; cat docs/protocol.md
```

```
<persisted-output>
Output too large (89.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b576640f-6719-4d61-8a90-5c3aafab39e8/tool-results/bdeh15cuv.txt

Preview (first 2KB):
Wed Dec 30 07:46:21 UTC 2026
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
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/lahijanian-2024.yaml; cat docs/archives/openneuro.md; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (44.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b576640f-6719-4d61-8a90-5c3aafab39e8/tool-results/b1202q0cf.txt

Preview (first 2KB):
# Claims for Lahijanian, Aghajan & Vahabi (2024), Sci. Rep., "Auditory gamma-band entrainment
# enhances default mode network connectivity in dementia patients", doi:10.1038/s41598-024-63727-z,
# on OpenNeuro ds005048.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC11161471, open access JATS), in
# paper/10.1038-s41598-024-63727-z.txt, with Methods, legends and Discussion, and the
# supplement (MOESM1, PDF, Supplementary Tables 1 and 2). No PDF of the paper was supplied, so
# Figures 1 to 4 were read from the image files on the publisher's site. Values said below to be
# read from a figure are approximate and are never used as expected values.
#
# Code read. None. The paper links no analysis code. It names EEGLAB with DIPFIT (Methods, EEG
# recording and preprocessing; Source (dipole) localization), BrainNet Viewer, and "Makoto's
# preprocessing pipeline" (its reference 62), a public wiki page
# (eeglab.ucsd.edu/wiki/Makoto's_preprocessing_pipeline). About the first 200,000 of its 251,513
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c docs/protocol.md docs/design.md README.md claims/lahijanian-2024.yaml paper/*; head -c 48000 docs/protocol.md | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29500 claims/lahijanian-2024.yaml
```

```
# Claims for Lahijanian, Aghajan & Vahabi (2024), Sci. Rep., "Auditory gamma-band entrainment
# enhances default mode network connectivity in dementia patients", doi:10.1038/s41598-024-63727-z,
# on OpenNeuro ds005048.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC11161471, open access JATS), in
# paper/10.1038-s41598-024-63727-z.txt, with Methods, legends and Discussion, and the
# supplement (MOESM1, PDF, Supplementary Tables 1 and 2). No PDF of the paper was supplied, so
# Figures 1 to 4 were read from the image files on the publisher's site. Values said below to be
# read from a figure are approximate and are never used as expected values.
#
# Code read. None. The paper links no analysis code. It names EEGLAB with DIPFIT (Methods, EEG
# recording and preprocessing; Source (dipole) localization), BrainNet Viewer, and "Makoto's
# preprocessing pipeline" (its reference 62), a public wiki page
# (eeglab.ucsd.edu/wiki/Makoto's_preprocessing_pipeline). About the first 200,000 of its 251,513
# characters were consulted, through a page summary, for the values in O1; the page is a living
# document and may differ from the version the authors used.
#
# Seen of the dataset. Its title ("40Hz Auditory Entrainment") and the registry's own archive
[... 408 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 claims/lahijanian-2024.yaml; cat docs/archives/openneuro.md; nproc; free -g; df -h .
```

```
source: Results, Connectivity over time, paragraph 2; Figure 4a
  quote: no cumulative effect is observed across trials and over the entire duration of the task
  criterion: A claim of absence for which the paper names no test; it is read from the curves of
    Figure 4a. The closest test is this file's choice. For each participant and set, the slope of the
    mean PLV in each stimulus trial against trial number (1 to 6; M7, O4, O7), and a t-test of the 33
    slopes against zero at 0.05 (the t-test and threshold follow M8). Reproduced when no set has a
    significant positive slope; not reproduced when F2P or P2P has one; partially reproduced when
    only F2F has one. The slopes with 95% confidence intervals are given, and all ten trials of the
    long sessions are shown as a variant. The outcome rests on an assumption.
- id: fig4b-onset-latency
  statement: After stimulus onset, phase locking rises gradually and reaches its maximum after about 5
    s for F2P sites and about 4 s for P2P sites.
  source: Results, Connectivity over time, paragraph 3; Figure 4b, left
  quote: the initiation of each stimulus trial sees a gradual increase in PLV, reaching its maximum
    value after about 5 s for F2P and about 4 s for P2P sites
  expected:
  - quantity: time from stimulus onset to maximum PLV, F2P
    value: 5
    tolerance: 1
    unit: s
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 docs/protocol.md
```

```
** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
     outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -c 14000; ls papers questions | head; cat papers/datasets/lahijanian-2024.yaml; grep -n -B3 -A40 ds005048 targets/openneuro.json | head -80; which uv; uv --version; ls papers/author-notes 2>/dev/null
```

```
Exit code 2
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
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
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^## ' paper/*.txt; awk '/^## Methods/{p=1} /^## References/{p=0} p' paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('paper/10.1038-s41598-024-63727-z.txt').read()
i=s.find('When comparing the PLV at 40 Hz during the rest intervals'); j=s.find('## Discussion'); print(s[i:j][:22000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md | head -c 10500; which pdftotext && pdftotext -layout paper/*.pdf - ; cat tools/entry.py | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/design.md; python3 - <<'E'
import json,urllib.request
q='{ dataset(id:"ds005048"){snapshots{tag created}} snapshot(datasetId: "ds005048", tag: "1.0.1") { description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI} files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request('https://openneuro.org/crn/graphql',json.dumps({'query':q}).encode(),{'Content-Type':'application/json','User-Agent':'python'})
d=json.load(urllib.request.urlopen(r))['data']
print(d['dataset'],d['snapshot']['description'])
for f in d['snapshot']['files'][:22]+d['snapshot']['files'][-8:]: print(f)
E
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
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import json,urllib.request,hashlib
def listing(tag):
    q='{ snapshot(datasetId: "ds005048", tag: "%s") { files(recursive: true) { filename size annexed directory id urls } } }'%tag
    r=urllib.request.Request('https://openneuro.org/crn/graphql',json.dumps({'query':q}).encode(),{'Content-Type':'application/json','User-Agent':'python'})
    return {f['filename']:f for f in json.load(urllib.request.urlopen(r))['data']['snapshot']['files'] if not f.get('directory')}
def get(f): return urllib.request.urlopen(f['urls'][0]).read()
if __name__=='__main__':
    a=listing('1.0.1');b=listing('1.0.0')
    print(len(a),len(b)); 
    for k in sorted(set(a)|set(b)):
        if k not in a or k not in b or a[k]['id']!=b[k]['id']: print('DIFF',k,a.get(k,{}).get('size'),b.get(k,{}).get('size'))
    for k in ['CHANGES','README','dataset_description.json','participants.json','participants.tsv','task-40HzAuditoryEntrainment_events.json','sub-01/eeg/sub-01_task-40HzAuditoryEntrainment_channels.tsv','sub-01/eeg/sub-01_task-40HzAuditoryEntrainment_eeg.json','sub-35/eeg/sub-35_task-40HzAuditoryEntrainment_eeg.json','sub-01/eeg/sub-01_task-40HzAuditoryEntrainment_events.tsv','sub-35/eeg/sub-35_task-40HzAuditoryEntrainment_events.tsv']:
        print('=====',k); print(get(a[k]).decode())
    from collections import Counter
    for suf in ['channels.tsv','eeg.json','events.tsv','eeg.fdt']:
        print(suf,Counter((f['id'] if suf!='eeg.fdt' else f['size']) for k,f in a.items() if k.endswith(suf)))
E
python3 $TMPDIR/w/ls.py
```

**Agent calls Bash**

```bash
python3 -c "import numpy,scipy,mne;print(mne.__version__)"; python3 -c "import pypdf" ; which pdftotext octave matlab; uv venv $TMPDIR/v --python 3.13 && uv pip install -p $TMPDIR/v numpy scipy pandas matplotlib mne scikit-learn pypdf nibabel fsspec aiohttp requests threadpoolctl 2>&1 | tail -3; $TMPDIR/v/bin/python -c "
import pypdf,glob
for p in pypdf.PdfReader(glob.glob('paper/*.pdf')[0]).pages: print(p.extract_text())"
```

```
Wed Dec 30 07:46:44 UTC 2026
183 183
DIFF CHANGES 88 36
DIFF dataset_description.json 1730 1342
===== CHANGES
1.0.1 2025-04-10
  - "References and Links" updated
1.0.0 2024-03-21
  - files uploaded

===== README
Introduction                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         
This experiment was designed to entrain the brain oscillations through synthetic auditory stimulation conducted on a group of elderly suffering from dementia. Recently, gamma entrainment has been proposed and shown effective in improving several symptoms of Alzheimer's Diseases (AD). The aim of this study is to investigate the effect of entrainment on brain oscillations using EEG signal recording during the auditory brain stimulation. This study was approved by the Review Board of 
[... 231 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a.py <<'E'
import sys; sys.path.insert(0,'.')
import io,numpy as np,scipy.io as sio
from ls import *
a=listing('1.0.1')
T='task-40HzAuditoryEntrainment'
def show(n,o,d=0):
    if isinstance(o,np.ndarray) and o.dtype==object: print('  '*d,n,o.shape,'obj'); return
    if hasattr(o,'_fieldnames'):
        print('  '*d,n,o._fieldnames)
        if d<2:
            for k in o._fieldnames: show(k,getattr(o,k),d+1)
        return
    if isinstance(o,np.ndarray): print('  '*d,n,o.shape,o.dtype,o.ravel()[:4]); return
    print('  '*d,n,repr(o)[:3000])
for s in (1,35):
    b=get(a[f'sub-{s:02d}/eeg/sub-{s:02d}_{T}_eeg.set'])
    m=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
    print(s,[k for k in m]); 
    for k,v in m.items():
        if not k.startswith('__'): show(k,v)
E
$TMPDIR/v/bin/python a.py | cut -c1-3000 | head -c 24000
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/a.py", line 17, in <module>
    m=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/scipy/io/matlab/_mio.py", line 241, in loadmat
    MR, _ = mat_reader_factory(f, **kwargs)
            ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/scipy/io/matlab/_mio.py", line 76, in mat_reader_factory
    raise NotImplementedError('Please use HDF reader for matlab v7.3 '
                              'files, e.g. h5py')
NotImplementedError: Please use HDF reader for matlab v7.3 files, e.g. h5py
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv pip install -q -p $TMPDIR/v h5py; cat > a.py <<'E'
import sys; sys.path.insert(0,'.')
import io,numpy as np,h5py
from ls import *
a=listing('1.0.1')
T='task-40HzAuditoryEntrainment'
def s_(d):
    v=d[()]
    if d.attrs.get('MATLAB_class')==b'char': 
        return '' if d.attrs.get('MATLAB_empty') else ''.join(chr(c) for c in v.T.ravel())
    return v
def walk(g,f,d=0,mx=3):
    for k in g:
        if k=='#refs#': continue
        o=g[k]
        if isinstance(o,h5py.Group):
            print('  '*d+k,'{}'); 
            if d<mx: walk(o,f,d+1)
        elif o.dtype==object:
            r=f[o[()].ravel()[0]]
            print('  '*d+k,o.shape,'refs ->', (repr(s_(r))[:200] if isinstance(r,h5py.Dataset) else list(r)))
        else:
            v=s_(o); print('  '*d+k, repr(v)[:6000] if isinstance(v,str) else (o.shape, o.attrs.get('MATLAB_empty'), v.ravel()[:5]))
for s in (1,35):
    b=get(a[f'sub-{s:02d}/eeg/sub-{s:02d}_{T}_eeg.set'])
    f=h5py.File(io.BytesIO(b)); print('#####',s); walk(f,f)
E
$TMPDIR/v/bin/python a.py | cut -c1-6000 | head -c 28000
```

```
##### 1
BIDS {}
  eInfo (2, 2) refs -> 'duration'
  eInfoDesc {}
    duration {}
      Description 'Duration of the event (measured from onset) in seconds. Must always be either zero or positive. A "duration" value of zero implies that the delta function or event is so short as to be effectively modeled as an impulse.'
      LongName 'Event duration'
      Units 'second'
    onset {}
      Description 'Onset (in seconds) of the event measured from the beginning of the acquisition of the first volume in the corresponding task imaging data file'
      LongName 'Event onset'
      Units 'second'
    response_time {}
      Description 'Response time measued in seconds.'
      LongName 'Response time'
      Units 'second'
    sample {}
      Description 'Onset of the event according to the sampling scheme of the recorded modality'
      LongName 'Sample'
      Units ' '
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > load.py <<'E'
import sys; sys.path.insert(0,'.')
import io,numpy as np,h5py,re,pickle
from concurrent.futures import ThreadPoolExecutor
from ls import *
from a_ import s_
T='task-40HzAuditoryEntrainment'
def load(s,a):
    b=get(a[f'sub-{s:02d}/eeg/sub-{s:02d}_{T}_eeg.set']); d=get(a[f'sub-{s:02d}/eeg/sub-{s:02d}_{T}_eeg.fdt'])
    f=h5py.File(io.BytesIO(b)); r={'s':s}
    r['x']=np.frombuffer(d,'<f4').reshape(-1,19).T
    der=lambda ds:[s_(f[q]) for q in ds[()].ravel()]
    r['labels']=der(f['chanlocs/labels']); 
    for k in ['icaweights','icasphere','icawinv']: r[k]=f[k][()].T
    m=f['dipfit/model']
    if isinstance(m,h5py.Group):
        for k in m: r['m_'+k]=der(m[k]) if m[k].dtype==object else [s_(m[k])]
    r['hist']=s_(f['history']); 
    r['icl']=f['etc/ic_classification/ICLabel/classifications'][()].T if 'etc/ic_classification' in f else None
    g=f['reject/gcompreject']; r['rej']=g[()].ravel() if not g.attrs.get('MATLAB_empty') else None
    r['ct']=f['dipfit/coord_transform'][()].ravel()
    r['ev']=[float(q.ravel()[0]) for q in der(f['event/latency'])],[ (q if isinstance(q,str) else float(q.ravel()[0])) for q in der(f['event/type'])]
    r['etc']=list(f['etc']); r['ref']=s_(f['ref']); r['removed']='removedchans' in f['chaninfo']
    r['group']=s_(f['group']); r['subject']=s_(f['subject'])
    r['chanX']=[np.ravel(q)[0] for q in der(f['chanlocs/X'])]
    return r
E
sed -n '/^def s_/,/^    return v/p' a.py > a_.py
cat > surv.py <<'E'
from load import *
a=listing('1.0.1')
with ThreadPoolExecutor(4) as e: R=list(e.map(lambda s:load(s,a),range(1,36)))
pickle.dump(R,open('R.pkl','wb'))
E
$TMPDIR/v/bin/python surv.py && cat > s2.py <<'E'
import pickle,re,numpy as np
R=pickle.load(open('R.pkl','rb'))
for r in R:
    x=r['x']; h=r['hist']; n=r['icaweights'].shape[0]
    rv=np.array([np.ravel(q)[0] if np.size(q) else np.nan for q in r.get('m_rv',[])],float)
    pos=[np.shape(q) for q in r.get('m_posxyz',[])]
    bi=sum(p[-1]==2 or p[0]==2 for p in pos if len(p)==2)
    p=re.findall(r"BurstCriterion',(\w+|'off')",h); 
    print(r['s'],r['group'],r['subject'],x.shape,'std %.2f-%.2f'%(x.std(1).min(),x.std(1).max()),'mean',round(abs(x.mean(1)).max(),4),'avg',round(abs(x.mean(0)).max(),3),'rank',np.linalg.matrix_rank(np.cov(x.astype(float)),tol=1e-6*np.trace(np.cov(x))),'nIC',n,'rv',len(rv),'rv<.15:',(rv<.15).sum(),'>',np.round(np.nanmax(rv),2) if len(rv) else '','bi',bi,'ASR',p,'pca',re.findall(r"'pca',(\d+)",h),'sub' if 'pop_subcomp' in h else '-', 'rej',None if r['rej'] is None else r['rej'].sum(), 'hc',set(re.findall(r"'hicutoff',([\d.]+)",h)),'len',len(h),r['ev'][1]==[2,1]*(len(r['ev'][1])//2),len(r['ev'][0]))
print(R[0]['labels'],[r['s'] for r in R if r['labels']!=R[0]['labels']])
print({tuple(r['ev'][0]) for r in R})
E
$TMPDIR/v/bin/python s2.py; date -u
```

```
1 Normal 01 (19, 87500) std 1.44-2.71 mean 0.0601 avg 0.0 rank 17 nIC 17 rv 17 rv<.15: 13 > 0.32 bi 6 ASR ["'off'", '10'] pca ['17'] - rej 0.0 hc {'70'} len 4361 True 12
2 Mild AD 02 (19, 87500) std 0.46-1.23 mean 0.0384 avg 0.0 rank 15 nIC 15 rv 15 rv<.15: 8 > 0.47 bi 1 ASR ["'off'", '7'] pca ['15'] - rej 0.0 hc set() len 2821 True 12
3 Normal 03 (19, 87500) std 3.06-6.74 mean 0.5349 avg 0.0 rank 17 nIC 17 rv 17 rv<.15: 12 > 0.42 bi 2 ASR ["'off'", '7'] pca ['17'] - rej 0.0 hc set() len 2725 True 12
4 Mild AD 04 (19, 87500) std 4.48-22.48 mean 1.2529 avg 0.0 rank 18 nIC 18 rv 18 rv<.15: 14 > 0.19 bi 2 ASR ["'off'", '7'] pca ['18'] - rej 0.0 hc set() len 2736 True 12
5 Mild AD 05 (19, 87500) std 5.41-9.75 mean 0.3984 avg 0.0 rank 17 nIC 17 rv 17 rv<.15: 14 > 0.24 bi 2 ASR ["'off'", '7'] pca ['17'] - rej 0.0 hc set() len 3738 True 12
6 MCI 06 (19, 87500) std 6.15-14.75 mean 0.919 avg 0.0 rank 18 nIC 18 rv 18 rv<.15: 14 > 0.23 bi 1 ASR ["'off'", '10'] pca ['18'] - rej 0.0 hc set() len 2571 True 12
7 Mild AD 07 (19, 87500) std 3.01-6.28 mean 0.0522 avg 0.0 rank 18 nIC 18 rv 18 rv<.15: 5 > 0.53 bi 6 ASR ["'off'", '10'] pca ['18'] - rej 0.0 hc set() len 2476 True 12
8 Normal 08 (19, 87500) std 5.38-9.27 mean 0.9621 avg 0.0 rank 18 nIC 18 rv 18 rv<.15: 18 > 0.11 bi 0 ASR ["'off'", '10'] pca ['18'] - rej 0.0 hc set() len 2762 True 12
9 Normal 09 (19, 147500) std 4.18-10.00 mean 0.0874 avg 0.0 rank 18 nIC 18 rv 18 rv<.15: 11 > 0.37 bi 2 ASR ["'off'", '7'] pca ['18'] - rej 0.0 hc set() len 2505 True 20
10 Normal 10 (19, 147500) std 2.43-10.71 mean 1.4288 avg 0.0 rank 17 nIC 17 rv 17 rv<.15: 11 > 0.34 bi 3 ASR ["'off'", '7'] pca ['17'] - rej 0.0 hc set() len 2707 True 20
11 Mild AD 11 (19, 147500) std 2.71-7.21 mean 0.4266 avg 0.0 rank 17 nIC 17 rv 17 rv<.15: 12 > 0.34 bi 2 ASR ["'off'", '10'] pca ['17'] - rej 0.0 hc set() len 2633 True 20
12 Normal 12 (19, 147500) std 2.59-4.59 mean 0.12 avg 0.0 rank 17 nIC 17 rv 17 rv<.15: 15 > 0.19 bi 2 ASR ["'off'", '7'] pca ['17'] - rej 
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for r in fieldtrip/fieldtrip sccn/dipfit; do echo $r; curl -s -m 30 https://api.github.com/repos/$r/commits?per_page=1 | grep -m1 '"sha"'; done
curl -s -m 30 "https://api.github.com/repos/fieldtrip/fieldtrip/contents/template/atlas/aal" | grep -E '"(name|size|download_url)"'
curl -s -m 30 "https://api.github.com/repos/fieldtrip/fieldtrip/contents/template/atlas/yeo" | grep -E '"(name|size)"'
curl -s -m 30 "https://api.github.com/repos/sccn/dipfit/contents/standard_BEM" | grep -E '"(name|size)"'
curl -s -m 30 "https://api.github.com/repos/sccn/dipfit/contents/" | grep -E '"(name)"' | grep -i dens
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat entries/fouke-2025/README.md | head -60; python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:7]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:2500],'\n---')
E
sed -n 1,60p entries/fouke-2025/omr.py; grep -n "blocked_by\|enum" -A8 schemas/attempt*.json | head -150; ls schemas; ls questions | head -3
```

```
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import json,urllib.request
def j(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'python'})))
for r in ['sccn/dipfit','sccn/eeglab','sccn/Fieldtrip-lite','sccn/dipoledensity','sccn/std_dipoleDensity','sccn/mri3dplot']:
    try:
        t=j(f'https://api.github.com/repos/{r}/git/trees/HEAD?recursive=1')
        print(r,t['sha'],len(t['tree']),[x['path'] for x in t['tree'] if any(k in x['path'].lower() for k in ('dens','mri3d','fittwo','dipselect','areadk','desikan'))][:20])
    except Exception as e: print(r,e)
E
curl -s "https://api.github.com/search/repositories?q=dipoleDensity" | grep full_name
curl -s "https://api.github.com/search/repositories?q=dipole+density+eeglab" | grep full_name
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; S=$(curl -s https://api.github.com/repos/sccn/eeglab/commits?per_page=1 | grep -m1 '"sha"' | cut -d'"' -f4); echo $S; curl -s https://raw.githubusercontent.com/sccn/eeglab/$S/functions/sigprocfunc/dipoledensity.m | sed -n 1,420p; curl -s https://raw.githubusercontent.com/sccn/eeglab/$S/functions/popfunc/eeg_dipselect.m | head -110
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; F=1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80; mkdir -p dl; curl -s https://raw.githubusercontent.com/fieldtrip/fieldtrip/$F/template/atlas/aal/ROI_MNI_V4.txt; curl -s https://raw.githubusercontent.com/fieldtrip/fieldtrip/$F/template/atlas/aal/readme_aal8.txt | head -40; curl -s "https://api.github.com/repos/fieldtrip/fieldtrip/contents/template/atlas/yeo" | grep '"name"'; cat > in.py <<'E'
import urllib.request,io,gzip,time,nibabel as nib,numpy as np,h5py,scipy.io as sio
F='https://raw.githubusercontent.com/fieldtrip/fieldtrip/1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80/template/atlas/'
D='https://raw.githubusercontent.com/sccn/dipfit/11b264a49322bf1805d659d2415deb65dde39c80/standard_BEM/standard_vol.mat'
for u in [F+'aal/ROI_MNI_V4.nii',F+'yeo/Yeo2011_7Networks_MNI152_FreeSurferConformed1mm_LiberalMask_colin27.nii']:
    t=time.time(); b=urllib.request.urlopen(u).read(); print(len(b),time.time()-t)
    im=nib.Nifti1Image.from_bytes(b); d=np.asarray(im.dataobj); print(im.shape,im.affine,d.dtype,np.unique(d)[:20],len(np.unique(d)))
b=urllib.request.urlopen(D).read(); 
m=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False); v=m['vol']; print(v._fieldnames,[x._fieldnames for x in v.bnd],[x.pnt.min(0).round(1).tolist()+x.pnt.max(0).round(1).tolist() for x in v.bnd], v.cond)
E
$TMPDIR/v/bin/python in.py; $TMPDIR/v/bin/python - <<'E'
import pickle,numpy as np
R=pickle.load(open('R.pkl','rb'))
from collections import Counter
print(Counter(map(str,[r['ct'].round(2).tolist() for r in R])))
print(Counter(str(q) for r in R for q in r.get('m_areadk',[])).most_common(60)); print([r['s'] for r in R if 'm_areadk' not in r])
print([[np.shape(q) for q in r['m_posxyz']][:8] for r in R[:3]])
E
```

Result: the fetched text is not kept.

**Agent**

All the outside inputs are available and can be pinned to commits. Now the helper module.

**Agent calls Bash**

```bash
mkdir -p entries/lahijanian-2024; cat > entries/lahijanian-2024/gamma40.py <<'E'
"""Loading and measures for the 40 Hz auditory entrainment EEG of OpenNeuro ds005048.

Lahijanian, Aghajan & Vahabi (2024), Scientific Reports, doi:10.1038/s41598-024-63727-z.

Each participant has one EEGLAB recording: 19 channels at 250 Hz, already preprocessed, in a .fdt
(float32 samples) and a .set file (MATLAB 7.3: ICA weights, dipoles, history). Files are streamed
into memory from the pinned snapshot; nothing is written to disk.

Where the parameters come from. M and O numbers are those of claims/lahijanian-2024.yaml, whose
header takes the method from the paper (M) and lists the readings of what it leaves open (O).

- Cleaning. `deposited` is the recording as deposited (O1, last sentence). `rejected` subtracts the
  ICs whose dipole has a residual variance of 15% or more or lies outside the brain (O1 reading a;
  Methods, EEG recording and preprocessing, "rejecting bad dipoles (sources) for further cleaning
  the data"). It is run because the deposited signals still hold every IC. "Inside the brain" is
  inside the innermost surface of the head model the files name (standard_vol.mat). For a pair of
  symmetric dipoles the first is used, as EEGLAB's eeg_dipselect.m does.
- Normalisation to zero mean and unit variance per channel over the whole recording (M2).
- ES: M4, with the readings of O2 (spectrum) and O3 (trials), linear power and dB.
- PLV: M5 and M6, with the filter readings of O4. Filters run on the continuous recording and the
  phase is cut into windows afterwards (Methods, Phase locking value: filter, Hilbert transform,
  "Then ... segmented into 20 s windows").
- Time course: M7, 2 s windows every 0.2 s (90% overlap).
- Density: EEGLAB's dipoledensity.m, method 'alldistance', a Gaussian of 20 mm standard deviation,
  a pair of symmetric dipoles counting one half each (O10).
"""

from __future__ import annotations

import io
import json
import re
import urllib.request
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from itertools import combinations

import h5py
import nibabel as nib
import numpy as np
import pandas as pd
import scipy.io
from scipy import signal
from scipy.stats import zscore

DATASET_ID = "ds005048"
DATASET_VERSION = "1.0.1"
TASK = "task-40HzAuditoryEntrainment"
SUBJECTS = list(range(1, 36))
EXCLUDED = (6, 13)                       # Methods, Participants; Supplementary Table 1
INCLUDED = [s for s in SUBJECTS if s not in EXCLUDED]

FS = 250
STIM_S, REST_S = 40, 20                  # Methods, Entrainment session
FRONTAL = ["Fp1", "Fp2", "F3", "Fz", "F4"]      # Methods, Bipolar setup
PARIETAL = ["P3", "Pz", "P4", "O1", "O2"]
SETS = ["F2F", "F2P", "P2P"]
CLEANINGS = ["deposited", "rejected"]
RV_LIMIT = 0.15                          # O1 (a)

# O4: half width of the passband (Hz), design order (2 gives a 4th-order bandpass), direction.
FILTERS = {
    "a.i.w1": (0.5, 2, False),           # the main reading
    "a.ii.w1": (0.5, 2, True),
    "b.i.w1": (0.5, 1, False),
    "b.ii.w1": (0.5, 1, True),
    "a.i.w2": (0.25, 2, False),
}
MAIN_FILTER = "a.i.w1"
FREQS = np.arange(1, 45.01, 0.5)

BLOCK = 50                               # samples; the 0.2 s step of the 2 s windows
WIN_BLOCKS = 10                          # 2 s

FIELDTRIP = ("https://raw.githubusercontent.com/fieldtrip/fieldtrip/"
             "1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80/template/atlas/")
DIPFIT = ("https://raw.githubusercontent.com/sccn/dipfit/"
          "11b264a49322bf1805d659d2415deb65dde39c80/standard_BEM/")


# ---------------------------------------------------------------- reading

def _open(request, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=120) as r:
                return r.read()
        except OSError:
            if k == tries - 1:
                raise


def listing(version=DATASET_VERSION):
    """{path: file record} of a snapshot; each record's urls[0] is pinned to that snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET_ID, version))
    request = urllib.request.Request("https://openneuro.org/crn/graphql",
                                     json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json", "User-Agent": "python"})
    files = json.loads(_open(request))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def read(files, path):
    return _open(files[path]["urls"][0])


def read_tsv(files, path):
    return pd.read_csv(io.BytesIO(read(files, path)), sep="\t")


def eeg_path(s, suffix):
    return f"sub-{s:02d}/eeg/sub-{s:02d}_{TASK}_{suffix}"


def _value(ds):
    v = ds[()]
    if ds.attrs.get("MATLAB_empty"):
        return "" if ds.attrs.get("MATLAB_class") == b"char" else np.array([])
    if ds.attrs.get("MATLAB_class") == b"char":
        return "".join(chr(c) for c in v.T.ravel())
    return v


def load_subject(files, s):
    """The recording and the parts of its .set file the analysis uses."""
    x = np.frombuffer(read(files, eeg_path(s, "eeg.fdt")), "<f4").reshape(-1, 19).T
    f = h5py.File(io.BytesIO(read(files, eeg_path(s, "eeg.set"))), "r")
    cells = lambda ds: [_value(f[r]) for r in ds[()].ravel()]
    model = f["dipfit/model"]
    # Settings of the preprocessing, taken from the EEGLAB history. Only these are kept: the
    # history also holds the authors' local file names, which are not needed here.
    history = _value(f["history"])
    return {
        "s": s, "x": x, "fs": float(f["srate"][0, 0]),
        "labels": cells(f["chanlocs/labels"]), "group_in_set": _value(f["group"]),
        "weights": f["icaweights"][()].T @ f["icasphere"][()].T, "winv": f["icawinv"][()].T,
        "rv": np.array([v.ravel()[0] for v in cells(model["rv"])]),
        "pos": [v.T.reshape(-1, 3) if v.shape[0] != 3 else v.T for v in cells(model["posxyz"])],
        "area_dk": cells(model["areadk"]),
        "event_sample": np.array([v.ravel()[0] for v in cells(f["event/latency"])]),
        "asr_cutoff": [float(v) for v in re.findall(r"'BurstCriterion',([\d.]+)", history)],
        "lowpass": [float(v) for v in re.findall(r"'hicutoff',([\d.]+)", history)],
        "subtracted_ics": "pop_subcomp" in history,
        "events": read_tsv(files, eeg_path(s, "events.tsv")),
    }


def load_all(files, subjects=SUBJECTS, workers=8):
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(lambda s: load_subject(files, s), subjects))


def head_model():
    """Innermost surface of the BEM template the files name: vertices (mm, MNI) and triangles."""
    m = scipy.io.loadmat(io.BytesIO(_open(DIPFIT + "standard_vol.mat")), squeeze_me=True,
                         struct_as_record=False)["vol"]
    surface = min(m.bnd, key=lambda b: np.ptp(b.pnt, axis=0).prod())
    return np.asarray(surface.pnt, float), np.asarray(surface.tri, int) - 1


def inside(points, surface):
    """Whether each point is inside a closed surface, by the sum of the solid angles."""
    pnt, tri = surface
    out = []
    for p in np.atleast_2d(points):
        a, b, c = (pnt[tri[:, k]] - p for k in range(3))
        la, lb, lc = (np.linalg.norm(v, axis=1) for v in (a, b, c))
        num = np.einsum("ij,ij->i", a, np.cross(b, c))
        den = (la * lb * lc + np.einsum("ij,ij->i", a, b) * lc
               + np.einsum("ij,ij->i", b, c) * la + np.einsum("ij,ij->i", c, a) * lb)
        out.append(abs(2 * np.arctan2(num, den).sum()) > 2 * np.pi)
    return np.array(out)


def atlases():
    """AAL (values and names) and the Yeo 7-network map, each as (array, inverse affine)."""
    aal = nib.Nifti1Image.from_bytes(_open(FIELDTRIP + "aal/ROI_MNI_V4.nii"))
    names = {int(c): n for _, n, c in
             (line.split("\t") for line in _open(FIELDTRIP + "aal/ROI_MNI_V4.txt").decode().splitlines()
              if line.strip())}
    yeo = nib.Nifti1Image.from_bytes(_open(
        FIELDTRIP + "yeo/Yeo2011_7Networks_MNI152_FreeSurferConformed1mm_LiberalMask_colin27.nii"))
    return aal, names, yeo


# ---------------------------------------------------------------- cleaning and intervals

def good_ics(rec, surface):
    inner = np.array([inside(p[:1], surface)[0] for p in rec["pos"]])
    return (rec["rv"] < RV_LIMIT) & inner


def cleaned(rec, cleaning, good):
    x = rec["x"].astype(float)
    if cleaning == "rejected":
        x = rec["winv"][:, good] @ (rec["weights"][good] @ x)
    return zscore(x, axis=1)


def intervals(rec):
    """Start samples of the stimulus trials and of the full 20 s rests between them.

    Reading (b) of O5 adds the 20 s after the last trial "when recorded". The recordings end 5 s
    after the last trial, so no such interval exists and (b) is the same as (a).
    """
    e = rec["events"]
    start = (e.onset * FS).round().astype(int).to_numpy()
    stim = start[(e.value == 2) & (e.duration == STIM_S)]
    rest = start[(e.value == 1) & (e.duration == REST_S)]
    return stim, rest


# ---------------------------------------------------------------- spectra and entrainment score

ES_READINGS = [(o2, o3, scale) for o2 in "ab" for o3 in "ab" for scale in ("linear", "dB")]
MAIN_ES = ("a", "a", "linear")


def psd_intervals(x, starts, length_s, segment_s):
    """PSD of each interval (Hann taper, segments without overlap, averaged): (n, channels, freqs)."""
    n, seg = length_s * FS, segment_s * FS
    out = []
    for a in starts:
        f, p = signal.welch(x[:, a:a + n], FS, window="hann", nperseg=seg, noverlap=0,
                            detrend="constant")
        out.append(p)
    return f, np.array(out)


def es_from_psd(f, p):
    """z-score of the 40 Hz sample among the samples from 38 to 42 Hz (M4), over the last axis."""
    band = (f > 38 - 1e-6) & (f < 42 + 1e-6)
    z = zscore(p[..., band], axis=-1)
    return z[..., np.argmin(abs(f[band] - 40))]


def spectra(x, stim, rest):
    return {"a": {"stim": psd_intervals(x, stim, STIM_S, 20), "rest": psd_intervals(x, rest, REST_S, 20)},
            "b": {"stim": psd_intervals(x, stim, STIM_S, 40), "rest": psd_intervals(x, rest, REST_S, 20)}}


def entrainment(spec):
    """{(o2, o3, scale): {condition: ES per channel}}."""
    out = {}
    for o2, o3, scale in ES_READINGS:
        out[o2, o3, scale] = {}
        for cond, (f, p) in spec[o2].items():
            q = p if o3 == "a" else p.mean(0, keepdims=True)
            q = q if scale == "linear" else 10 * np.log10(q)
            out[o2, o3, scale][cond] = es_from_psd(f, q).mean(0)
    return out


# ---------------------------------------------------------------- phase locking

def sites():
    """The 45 bipolar sites (Supplementary Table 2), and per set the pairs sharing no channel."""
    chans = FRONTAL + PARIETAL
    all_sites = list(combinations(chans, 2))
    kind = ["F2F" if b in FRONTAL else "P2P" if a in PARIETAL else "F2P" for a, b in all_sites]
    pairs = {k: np.array([(i, j) for i, j in combinations(range(45), 2)
                          if kind[i] == kind[j] == k and not set(all_sites[i]) & set(all_sites[j])])
             for k in SETS}
    return all_sites, kind, pairs


def site_phase(x, labels, centre, reading):
    """Unit phase vectors of the 45 bipolar sites, over the whole recording."""
    half, order, both = FILTERS[reading]
    sos = signal.butter(order, [centre - half, centre + half], "bandpass", fs=FS, output="sos")
    ten = x[[labels.index(c) for c in FRONTAL + PARIETAL]]
    y = signal.sosfiltfilt(sos, ten, axis=1) if both else signal.sosfilt(sos, ten, axis=1)
    h = signal.hilbert(y, axis=1).astype(np.complex64)
    names = FRONTAL + PARIETAL
    i, j = np.array([(names.index(a), names.index(b)) for a, b in sites()[0]]).T
    u = h[i] - h[j]                      # filter and Hilbert transform are linear
    return u / np.abs(u)


def _set_means(coherence):
    """Mean over a set's pairs of |coherence|, for coherence (..., 45, 45)."""
    _, _, pairs = sites()
    return np.stack([np.abs(coherence[..., pairs[k][:, 0], pairs[k][:, 1]]).mean(-1) for k in SETS], -1)


def plv20(u, starts, length_s):
    """PLV in 20 s windows, averaged over the pairs of each set and an interval's windows: (n, 3)."""
    n = 20 * FS
    out = []
    for a in starts:
        w = [u[:, b:b + n] for b in range(a, a + length_s * FS, n)]
        out.append(np.mean([_set_means(v @ v.conj().T / n) for v in w], axis=0))
    return np.array(out)


def plv_course(u):
    """PLV in 2 s windows every 0.2 s, averaged over the pairs of each set: (windows, 3).

    Window k covers samples 50 k to 50 k + 499; it ends at 0.2 (k + 10) s.
    """
    n = u.shape[1] // BLOCK
    v = u[:, :n * BLOCK].reshape(45, n, BLOCK).transpose(1, 0, 2)
    blocks = (v @ v.conj().transpose(0, 2, 1)).astype(np.complex128)
    c = np.concatenate([np.zeros((1, 45, 45)), np.cumsum(blocks, 0)])
    return _set_means((c[WIN_BLOCKS:] - c[:-WIN_BLOCKS]) / (WIN_BLOCKS * BLOCK))


def course_times(n, stamp="end"):
    """Time (s) of each window of plv_course: its end (O6 a) or its centre (O6 b)."""
    return 0.2 * (np.arange(n) + WIN_BLOCKS) - (0 if stamp == "end" else 1.0)


# ---------------------------------------------------------------- everything for one participant

def analyse(args):
    rec, good, with_spectrum = args
    stim, rest = intervals(rec)
    out = {"s": rec["s"], "n_stim": len(stim), "n_rest": len(rest), "good": good,
           "es": {}, "psd": {}, "plv": {}, "course": {}, "spectrum": {}}
    for cleaning in CLEANINGS:
        x = cleaned(rec, cleaning, good)
        spec = spectra(x, stim, rest)
        out["es"][cleaning] = entrainment(spec)
        out["psd"][cleaning] = {}
        for o2 in "ab":
            for cond, (f, p) in spec[o2].items():
                keep = f <= 50
                out["psd"][cleaning][o2, cond] = (
                    f[keep], 10 * np.log10(p.mean((0, 1))[keep]), (10 * np.log10(p[..., keep])).mean((0, 1)))
        for reading in FILTERS:
            u = site_phase(x, rec["labels"], 40.0, reading)
            out["plv"][cleaning, reading] = {"stim": plv20(u, stim, STIM_S), "rest": plv20(u, rest, REST_S)}
            out["course"][cleaning, reading] = plv_course(u)
            if with_spectrum:
                rows = []
                for f0 in FREQS:
                    u = site_phase(x, rec["labels"], f0, reading)
                    rows.append([plv20(u, stim, STIM_S).mean(0), plv20(u, rest, REST_S).mean(0)])
                out["spectrum"][cleaning, reading] = np.array(rows)      # (freqs, stim/rest, sets)
    act = rec["weights"] @ rec["x"].astype(float)
    es = entrainment(spectra(act, stim, rest))
    out["ic_er"] = {k: v["stim"] - v["rest"] for k, v in es.items()}
    return out


def analyse_all(recs, good, with_spectrum=True, workers=4):
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(analyse, [(r, g, with_spectrum) for r, g in zip(recs, good)]))


# ---------------------------------------------------------------- sources

def density(points, dipoles, weights, sd=20.0):
    """Gaussian-weighted sum over dipoles at each point (dipoledensity.m, 'alldistance')."""
    out = np.zeros(len(points))
    for d, w in zip(dipoles, weights):
        out += w * np.exp(-((points - d) ** 2).sum(1) / (2 * sd ** 2))
    return out
E
cat > $TMPDIR/w/t1.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,time,resource; sys.path.insert(0,'entries/lahijanian-2024')
import gamma40 as g,numpy as np
t=time.time(); fl=g.listing(); recs=g.load_all(fl,[1,20]); print('load',time.time()-t)
t=time.time(); sf=g.head_model(); print(sf[0].min(0),sf[0].max(0), g.inside([[0,0,0],[0,-20,40],[0,0,-100],[90,0,0]],sf),time.time()-t)
good=[g.good_ics(r,sf) for r in recs]; print([(q.sum(),(r['rv']<.15).sum(),len(q)) for q,r in zip(good,recs)])
print({k:len(v) for k,v in g.sites()[2].items()})
# reconstruction check
r=recs[1]; print('recon err',np.abs(r['winv']@(r['weights']@r['x'])-r['x']).max(), r['x'].std())
t=time.time(); o=g.analyse((recs[1],good[1],False)); print('noSpec',time.time()-t)
t=time.time(); u=g.site_phase(g.cleaned(recs[1],'deposited',good[1]),r['labels'],10,'a.i.w1');print(time.time()-t); t=time.time(); g.plv20(u,*[g.intervals(r)[0],40]);print('per f',time.time()-t)
print(o['plv']['deposited','a.i.w1']['stim'].mean(0),o['plv']['deposited','a.i.w1']['rest'].mean(0)); print(o['es']['deposited'][g.MAIN_ES]['stim'].round(1))
# plv_course vs plv direct
u=g.site_phase(g.cleaned(recs[1],'deposited',good[1]),r['labels'],40,'a.i.w1'); c=g.plv_course(u); v=u[:,5000:5500]; print(c[100],g._set_means(v@v.conj().T/500))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
$TMPDIR/v/bin/python $TMPDIR/w/t1.py; date -u
```

```
load 1.2130982875823975
[ -71. -108.  -63.] [74. 77. 86.] [ True  True False False] 0.426891565322876
[(np.int64(6), np.int64(13), 17), (np.int64(7), np.int64(17), 18)]
{'F2F': 15, 'F2P': 200, 'P2P': 15}
recon err 3.262570849038582e-07 4.8129554
noSpec 2.1859819889068604
0.09359383583068848
per f 0.01849055290222168
[0.280704  0.648008  0.3898691] [0.2688004  0.5890825  0.35348794]
[ 2.1  2.  -0.2  1.7  3.4  3.9  0.6 -0.2  1.8  4.7  3.6  1.2  2.6  0.8
  1.   1.8  4.5  3.7  3.6]
[0.56636798 0.73126817 0.41966701] [0.56636804 0.7312682  0.41966704]
0.666548
Wed Dec 30 07:50:02 UTC 2026
```

**Agent**

Loading and phase locking both work, and the time course matches a direct calculation. The inside-brain test drops surprisingly many dipoles, though, so I'm checking it before relying on it.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t2.py <<'E'
import sys; sys.path.insert(0,'entries/lahijanian-2024')
import gamma40 as g,numpy as np,pickle
from scipy.spatial import cKDTree
fl=g.listing(); recs=g.load_all(fl); sf=g.head_model(); tr=cKDTree(sf[0])
rows=[]
for r in recs:
    for rv,p,a in zip(r['rv'],r['pos'],r['area_dk']):
        i=g.inside(p[:1],sf)[0]; d=tr.query(p[0])[0]; rows.append((r['s'],rv,i,d if not i else -d,len(p),*p[0],str(a)))
R=np.array([x[:8] for x in rows],float); 
print('rv<.15',(R[:,1]<.15).sum(),'of',len(R),'inside',R[:,2].sum(),'both',((R[:,1]<.15)&(R[:,2]==1)).sum())
o=R[R[:,2]==0]; print(np.percentile(o[:,3],[0,5,25,50,75,95,100])); print(o[:12].round(1))
print('ranges',R[:,5:].min(0),R[:,5:].max(0), 'mean',R[:,5:].mean(0)); print('mesh c',sf[0].mean(0))
sg=[np.sort(np.array([ (sum(q[1] for q in rows if 0)) ]))]
for s in (1,20): print([ (round(x[1],2),bool(x[2]),round(x[3],1),x[8]) for x in rows if x[0]==s])
g3=[int(((R[R[:,0]==s][:,1]<.15)&((R[R[:,0]==s][:,2]==1))).sum()) for s in range(1,36)]; print(g3)
import scipy.io,io
m=scipy.io.loadmat(io.BytesIO(g._open(g.DIPFIT+'standard_vol.mat')),squeeze_me=True,struct_as_record=False)['vol']
for k,b in enumerate(m.bnd): print(k,b.pnt.min(0),b.pnt.max(0),sum(g.inside(R[:,5:],(b.pnt.astype(float),b.tri.astype(int)-1))))
E
$TMPDIR/v/bin/python $TMPDIR/w/t2.py
```

```
rv<.15 467 of 619 inside 305.0 both 263
[ 0.36412889  1.09688495  1.84141778  2.66531311  3.97932072  6.67060027
 74.89786073]
[[ 1.000e+00  0.000e+00  0.000e+00  2.700e+00  1.000e+00  7.010e+01
  -2.470e+01  2.940e+01]
 [ 1.000e+00  2.000e-01  0.000e+00  2.700e+00  2.000e+00  9.000e+00
   6.710e+01 -2.160e+01]
 [ 1.000e+00  1.000e-01  0.000e+00  5.100e+00  2.000e+00 -6.450e+01
   1.020e+01 -6.700e+00]
 [ 1.000e+00  1.000e-01  0.000e+00  3.700e+00  1.000e+00 -4.260e+01
  -9.230e+01 -4.100e+00]
 [ 1.000e+00  0.000e+00  0.000e+00  2.300e+00  1.000e+00 -6.720e+01
  -5.700e+01  1.300e+00]
 [ 1.000e+00  1.000e-01  0.000e+00  1.500e+00  1.000e+00 -5.790e+01
  -4.640e+01  5.290e+01]
 [ 1.000e+00  3.000e-01  0.000e+00  6.500e+00  1.000e+00 -6.190e+01
   3.080e+01 -4.000e+00]
 [ 1.000e+00  2.000e-01  0.000e+00  4.200e+00  2.000e+00 -7.390e+01
  -2.770e+01  3.800e+00]
 [ 1.000e+00  1.000e-01  0.000e+00  3.900e+00  2.000e+00 -4.150e+01
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/lahijanian-2024/gamma40.py'; s=open(p).read()
def R(a,b,n=1):
    global s; assert s.count(a)>=1,a; s=s.replace(a,b)
R('''  the data"). It is run because the deposited signals still hold every IC. "Inside the brain" is
  inside the innermost surface of the head model the files name (standard_vol.mat). For a pair of
  symmetric dipoles the first is used, as EEGLAB's eeg_dipselect.m does.''','''  the data"). It is run because the deposited signals still hold every IC. "Inside the brain" is
  inside the innermost surface of the head model the files name (standard_vol.mat), or at most 1 mm
  outside it, and for a pair of symmetric dipoles the first is used; both are the defaults of
  EEGLAB's eeg_dipselect.m. That surface leaves out many shallow dipoles 1 to 4 mm outside it, so
  `rejected_rv`, a variant of this module, applies the residual variance alone.''')
R('CLEANINGS = ["deposited", "rejected"]','CLEANINGS = ["deposited", "rejected", "rejected_rv"]')
R('RV_LIMIT = 0.15                          # O1 (a)','RV_LIMIT = 0.15                          # O1 (a)\nDEPTH_MM = 1.0                           # eeg_dipselect.m, depthThreshold')
R('''def atlases():''','''def surface_distance(points, surface, chunk=64):
    """Distance (mm) of each point to the nearest of a dense set of points on the triangles."""
    pnt, tri = surface
    k = np.linspace(0, 1, 9)
    w = np.array([(a, b, 1 - a - b) for a in k for b in k if a + b <= 1 + 1e-9])
    dense = np.einsum("wk,tkd->wtd", w, pnt[tri]).reshape(-1, 3)
    return cKDTree(dense).query(np.atleast_2d(points))[0]


def atlases():''')
R("chunk=64","") ; s=s.replace("surface, ):","surface):")
R('from scipy import signal\n','from scipy import signal\nfrom scipy.spatial import cKDTree\n')
R('''def good_ics(rec, surface):
    inner = np.array([inside(p[:1], surface)[0] for p in rec["pos"]])
    return (rec["rv"] < RV_LIMIT) & inner
''','''def good_ics(rec, surface):
    """Which ICs each rejection rule keeps."""
    first = np.array([p[0] for p in rec["pos"]])
    inner = inside(first, surface) | (surface_distance(first, surface) <= DEPTH_MM)
    low = rec["rv"] < RV_LIMIT
    return {"rejected": low & inner, "rejected_rv": low, "inside": inner}
''')
R('''    if cleaning == "rejected":
        x = rec["winv"]''','''    if cleaning != "deposited":
        good = good[cleaning]
        x = rec["winv"]''')
R('''            if with_spectrum:''','''            # Every filter on the deposited data; the other cleanings with the main filter.
            if with_spectrum and (cleaning == "deposited" or reading == MAIN_FILTER):''')
open(p,'w').write(s)
E
cat > $TMPDIR/w/run.py <<'E'
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
import sys,time,pickle,resource; sys.path.insert(0,'entries/lahijanian-2024')
import gamma40 as g,numpy as np
fl=g.listing(); recs=g.load_all(fl); sf=g.head_model(); good=[g.good_ics(r,sf) for r in recs]
print([int(q['rejected'].sum()) for q in good],[int(q['rejected_rv'].sum()) for q in good])
t=time.time(); g.analyse((recs[20],good[20],True)); print('one long subject',time.time()-t,flush=True)
if len(sys.argv)>1:
    t=time.time(); o=g.analyse_all(recs,good,True); print('all',time.time()-t); pickle.dump((o,good),open(sys.argv[1],'wb'))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
E
$TMPDIR/v/bin/python $TMPDIR/w/run.py; date -u
```

```
[11, 6, 11, 10, 12, 12, 4, 17, 6, 5, 10, 14, 16, 15, 10, 15, 14, 10, 11, 12, 10, 11, 11, 7, 12, 11, 13, 11, 13, 9, 12, 13, 7, 8, 14] [13, 8, 12, 14, 14, 14, 5, 18, 11, 11, 12, 15, 16, 16, 12, 17, 17, 13, 14, 17, 13, 14, 13, 9, 16, 16, 16, 14, 15, 12, 13, 15, 8, 9, 15]
one long subject 69.7689597606659
1.072464 0.045192
Wed Dec 30 07:51:57 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/lahijanian-2024/gamma40.py'; s=open(p).read()
a=s.index('def site_phase('); b=s.index('def _set_means(')
s=s[:a]+'''def site_phase_direct(x, labels, centre, reading):
    """Unit phase vectors of the 45 bipolar sites: Butterworth filter, then Hilbert transform.

    The plain form of `site_phase`, kept to check it.
    """
    half, order, both = FILTERS[reading]
    sos = signal.butter(order, [centre - half, centre + half], "bandpass", fs=FS, output="sos")
    ten = x[[labels.index(c) for c in FRONTAL + PARIETAL]]
    y = signal.sosfiltfilt(sos, ten, axis=1) if both else signal.sosfilt(sos, ten, axis=1)
    return _bipolar_phase(signal.hilbert(y, axis=1).astype(np.complex64))


def _bipolar_phase(h):
    names = FRONTAL + PARIETAL
    i, j = np.array([(names.index(a), names.index(b)) for a, b in sites()[0]]).T
    u = h[i] - h[j]                      # filter and Hilbert transform are linear
    return u / np.abs(u)


PAD_S = 20                               # zeros after the recording, so that nothing wraps round


def transform(x, labels):
    """Fourier transform of the ten channels, computed once per recording for `site_phase`."""
    ten = x[[labels.index(c) for c in FRONTAL + PARIETAL]]
    n = fft.next_fast_len(x.shape[1] + PAD_S * FS)
    return fft.rfft(ten, n, axis=1), n, x.shape[1]


def site_phase(spectrum, centre, reading):
    """As `site_phase_direct`, with the same filter and the Hilbert transform applied to the
    recording's Fourier transform in one step. All samples are kept."""
    half, order, both = FILTERS[reading]
    sos = signal.butter(order, [centre - half, centre + half], "bandpass", fs=FS, output="sos")
    full, n, samples = spectrum
    gain = signal.sosfreqz(sos, fft.rfftfreq(n, 1 / FS), fs=FS)[1]
    if both:
        gain = np.abs(gain) ** 2
    one_sided = np.zeros((len(full), n), np.complex64)
    one_sided[:, :full.shape[1]] = 2 * full * gain          # negative frequencies stay zero
    return _bipolar_phase(fft.ifft(one_sided, axis=1, overwrite_x=True)[:, :samples])


'''+s[b:]
s=s.replace('from scipy import signal\n','from scipy import fft, signal\n')
s=s.replace('        spec = spectra(x, stim, rest)\n        out["es"]','        spec, ten = spectra(x, stim, rest), transform(x, rec["labels"])\n        out["es"]')
s=s.replace('site_phase(x, rec["labels"], 40.0, reading)','site_phase(ten, 40.0, reading)').replace('site_phase(x, rec["labels"], f0, reading)','site_phase(ten, f0, reading)')
open(p,'w').write(s)
E
cat > $TMPDIR/w/t3.py <<'E'
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
import sys,time; sys.path.insert(0,'entries/lahijanian-2024')
import gamma40 as g,numpy as np
fl=g.listing(); recs=g.load_all(fl,[21]); r=recs[0]; sf=g.head_model(); good=g.good_ics(r,sf); st,re_=g.intervals(r)
x=g.cleaned(r,'deposited',good); X=g.transform(x,r['labels'])
for f0 in (1,10,40):
    for rd in g.FILTERS:
        t=time.time(); a=g.site_phase(X,f0,rd); ta=time.time()-t; t=time.time(); b=g.site_phase_direct(x,r['labels'],f0,rd); tb=time.time()-t
        d=max(np.abs(g.plv20(a,st,40)-g.plv20(b,st,40)).max(),np.abs(g.plv20(a,re_,20)-g.plv20(b,re_,20)).max()); c=np.abs(g.plv_course(a)-g.plv_course(b)); print(f0,rd,'max diff 20s %.1e, course %.1e; inside 5..end-5s %.1e'%(d,c.max(),c[25:-25].max()),round(ta,3),round(tb,3))
t=time.time(); g.analyse((r,good,True)); print('one long',time.time()-t)
E
$TMPDIR/v/bin/python $TMPDIR/w/t3.py
```

```
1 a.i.w1 max diff 20s 2.3e-05, course 2.3e-02; inside 5..end-5s 6.2e-04 0.051 0.079
1 a.ii.w1 max diff 20s 2.5e-04, course 1.4e-01; inside 5..end-5s 4.4e-03 0.046 0.087
1 b.i.w1 max diff 20s 4.1e-05, course 1.1e-02; inside 5..end-5s 5.5e-04 0.047 0.078
1 b.ii.w1 max diff 20s 2.4e-04, course 7.2e-02; inside 5..end-5s 1.1e-02 0.047 0.088
1 a.i.w2 max diff 20s 7.4e-05, course 2.5e-02; inside 5..end-5s 8.2e-04 0.048 0.081
10 a.i.w1 max diff 20s 3.0e-06, course 1.1e-02; inside 5..end-5s 9.2e-05 0.05 0.077
10 a.ii.w1 max diff 20s 4.1e-06, course 9.2e-02; inside 5..end-5s 5.2e-05 0.051 0.089
10 b.i.w1 max diff 20s 3.2e-06, course 3.5e-03; inside 5..end-5s 3.8e-05 0.046 0.083
10 b.ii.w1 max diff 20s 1.7e-06, course 6.1e-02; inside 5..end-5s 4.5e-05 0.047 0.088
10 a.i.w2 max diff 20s 6.3e-06, course 1.5e-02; inside 5..end-5s 1.1e-04 0.05 0.079
40 a.i.w1 max diff 20s 1.4e-06, course 8.5e-03; inside 5..end-5s 1.0e-05 0.048 0.09
40 a.ii.w1 max diff 20s 4.5e-07, course 7.6e-02; inside 5..end-5s 1.0e-05 0.049 0.09
40 b.i.w1 max diff 20s 1.4e-06, course 1.4e-03; inside 5..end-5s 4.4e-05 0.051 0.083
40 b.ii.w1 max diff 20s 4.5e-07, course 2.8e-02; inside 5..end-5s 6.6e-06 0.048 0.091
40 a.i.w2 max diff 20s 1.7e-06, course 5.3e-03; inside 5..end-5s 6.3e-05 0.05 0.08
one long 49.28355669975281
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/lahijanian-2024/gamma40.py'; s=open(p).read()
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''    n = fft.next_fast_len(x.shape[1] + PAD_S * FS)
''','''    n = STEP * fft.next_fast_len(-(-(x.shape[1] + PAD_S * FS) // STEP))
''')
R('''PAD_S = 20 ''','''STEP = 5                                 # the spectrum uses every 5th sample of the phase (50 Hz)
PAD_S = 20 ''')
R('''def site_phase(spectrum, centre, reading):
    """As `site_phase_direct`, with the same filter and the Hilbert transform applied to the
    recording's Fourier transform in one step. All samples are kept."""''','''def site_phase(spectrum, centre, reading, step=1):
    """As `site_phase_direct`, with the same filter and the Hilbert transform applied to the
    recording's Fourier transform in one step.

    All samples are kept with step 1. With step 5 every 5th sample is computed (exactly, by folding
    the Fourier transform), which is enough for the mean of a phase that varies within 1 Hz."""''')
R('''    return _bipolar_phase(fft.ifft(one_sided, axis=1, overwrite_x=True)[:, :samples])''','''    if step > 1:
        one_sided = one_sided.reshape(len(full), step, n // step).mean(1)
    return _bipolar_phase(fft.ifft(one_sided, axis=1, overwrite_x=True)[:, :-(-samples // step)])''')
R('''def plv20(u, starts, length_s):''','''def plv20(u, starts, length_s, step=1):''')
R('''    n = 20 * FS
    out = []
    for a in starts:
        w = [u[:, b:b + n] for b in range(a, a + length_s * FS, n)]''','''    n = 20 * FS // step
    out = []
    for a in np.asarray(starts) // step:
        w = [u[:, b:b + n] for b in range(a, a + length_s * FS // step, n)]''')
R('site_phase(ten, f0, reading)','site_phase(ten, f0, reading, STEP)')
R('rows.append([plv20(u, stim, STIM_S).mean(0), plv20(u, rest, REST_S).mean(0)])','rows.append([plv20(u, stim, STIM_S, STEP).mean(0), plv20(u, rest, REST_S, STEP).mean(0)])')
R('''def sites():''','''@lru_cache
def sites():''')
R('from itertools import combinations\n','from functools import lru_cache\nfrom itertools import combinations\n')
open(p,'w').write(s)
E
cat > $TMPDIR/w/t4.py <<'E'
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
import sys,time; sys.path.insert(0,'entries/lahijanian-2024')
import gamma40 as g,numpy as np
fl=g.listing(); r=g.load_all(fl,[21])[0]; good=g.good_ics(r,g.head_model()); st,re_=g.intervals(r)
X=g.transform(g.cleaned(r,'deposited',good),r['labels'])
for f0 in (1,3,10,25,40,45):
    print(f0,[ '%.1e'%max(np.abs(g.plv20(g.site_phase(X,f0,rd,5),q,L,5)-g.plv20(g.site_phase(X,f0,rd),q,L)).max() for q,L in ((st,40),(re_,20))) for rd in g.FILTERS])
t=time.time(); g.analyse((r,good,True)); print('one long',time.time()-t)
E
$TMPDIR/v/bin/python $TMPDIR/w/t4.py
```

```
1 ['4.3e-04', '3.2e-04', '1.5e-03', '3.2e-04', '4.7e-04']
3 ['4.2e-04', '3.3e-04', '1.1e-03', '3.3e-04', '3.4e-04']
10 ['4.2e-04', '4.4e-04', '1.1e-03', '4.3e-04', '4.1e-04']
25 ['4.5e-04', '4.0e-04', '1.8e-03', '4.0e-04', '3.9e-04']
40 ['3.4e-04', '2.6e-04', '1.9e-03', '2.9e-04', '3.6e-04']
45 ['3.2e-04', '4.8e-04', '2.4e-03', '5.6e-04', '3.5e-04']
one long 13.944470882415771
```

**Agent**

Agreement is within 4e-4 per interval for the main filter and 2.4e-3 at worst. Now the full set, about 2 to 3 minutes on 4 cores.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python $TMPDIR/w/run.py $TMPDIR/w/O.pkl; date -u
```

```
[11, 6, 11, 10, 12, 12, 4, 17, 6, 5, 10, 14, 16, 15, 10, 15, 14, 10, 11, 12, 10, 11, 11, 7, 12, 11, 13, 11, 13, 9, 12, 13, 7, 8, 14] [13, 8, 12, 14, 14, 14, 5, 18, 11, 11, 12, 15, 16, 16, 12, 17, 17, 13, 14, 17, 13, 14, 13, 9, 16, 16, 16, 14, 15, 12, 13, 15, 8, 9, 15]
one long subject 13.75493597984314
all 205.1614327430725
1.081724 1.082512
Wed Dec 30 07:57:44 UTC 2026
```

**Agent**

The full results are cached, so I can develop each claim from the cache in seconds. First the 20 s window claims, under every reading.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e1.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/lahijanian-2024')
import gamma40 as g,numpy as np
from scipy import stats
O,good=pickle.load(open(sys.argv[1],'rb')); O=[o for o in O if o['s'] in g.INCLUDED]
CH=['Fp1','Fp2','F7','F3','Fz','F4','F8','T7','C3','Cz','C4','T8','P7','P3','Pz','P4','P8','O1','O2']; fz=4
def tt(a,b): r=stats.ttest_rel(a,b); return '%.2f(p=%.1e)'%(r.statistic,r.pvalue)
for c in g.CLEANINGS:
    print('#####',c)
    for o2 in 'ab':
        f,ps,_=O[0]['psd'][c][o2,'stim']; 
        for k,nm in ((1,'meanlin'),(2,'meandB')):
            S=np.array([o['psd'][c][o2,'stim'][k] for o in O]); fr=O[0]['psd'][c][o2,'rest'][0]; Q=np.array([o['psd'][c][o2,'rest'][k] for o in O])
            i=np.argmin(abs(f-40)); j=np.argmin(abs(fr-40)); b=(f>=38-1e-6)&(f<=42+1e-6); br=(fr>=38-1e-6)&(fr<=42+1e-6)
            print(' 1a',o2,nm,tt(S[:,i],Q[:,j]),'peak stim',f[b][S.mean(0)[b].argmax()].round(3),'rest',fr[br][Q.mean(0)[br].argmax()].round(3), 'd dB',(S[:,i]-Q[:,j]).mean().round(2))
    for rd in g.ES_READINGS:
        S=np.array([o['es'][c][rd]['stim'] for o in O]); Q=np.array([o['es'][c][rd]['rest'] for o in O]); m=S.mean(0)
        top=[CH[k] for k in np.argsort(-m)]; e=[CH.index(q) for q in ['F3','Fz','F4','P3','Pz','P4','O1','O2']]; oth=[k for k in range(19) if k not in e]
        s=S[:,fz]; q=Q[:,fz]
        reg={n:m[[CH.index(k) for k in v]].mean().round(2) for n,v in dict(F=['F3','Fz','F4'],P=['P3','Pz','P4'],O=['O1','O2'],T2=['T7','T8'],T4=['T7','T8','P7','P8']).items()}
        print(' ES',rd,'1c',tt(s,q),s.mean().round(2),q.mean().round(2),'range',s.min().round(2),s.max().round(2),'restrange',q.min().round(2),q.max().round(2),'in',((s>=q.min())&(s<=q.max())).sum(),'>2x',(s>2*s.mean()).sum(),'grp %.2f>%.2f'%(m[e].mean(),m[oth].mean()),top[:9],{k:float(v) for k,v in reg.items()})
    for fl in g.FILTERS:
        S=np.array([o['plv'][c,fl]['stim'].mean(0) for o in O]); Q=np.array([o['plv'][c,fl]['rest'].mean(0) for o in O]); D=S-Q
        print(' PLV',fl,'rest',Q.mean(0).round(3),'F2P>P2P',tt(Q[:,1],Q[:,2]),'F2P>F2F',tt(Q[:,1],Q[:,0]),'inc',dict(zip(g.SETS,[tt(S[:,k],Q[:,k]) for k in range(3)])),'d',D.mean(0).round(4))
        for rd in g.ES_READINGS:
            er=np.array([o['es'][c][rd]['stim'][fz]-o['es'][c][rd]['rest'][fz] for o in O])
            print('    r',rd,[ '%.3f(p=%.1e)'%stats.pearsonr(er,D[:,k]) for k in range(3)])
        if (c,fl) in O[0]['spectrum']:
            P=np.array([o['spectrum'][c,fl] for o in O]).mean(0); d=P[:,0]-P[:,1]; i40=78; out=np.abs(g.FREQS-40)>.6
            print('   2c',[(k,'max at',g.FREQS[d[:,n].argmax()],'d40 %.4f'%d[i40,n],'maxabs out %.4f @%s'%(np.abs(d[out,n]).max(),g.FREQS[out][np.abs(d[out,n]).argmax()])) for n,k in enumerate(g.SETS)])
            lo=g.FREQS<=30; print('   F2P above all bins',((P[:,1,1]>P[:,1,0])&(P[:,1,1]>P[:,1,2])).sum(),'peaks stim',g.FREQS[lo][P[lo,0].argmax(0)],'rest',g.FREQS[lo][P[lo,1].argmax(0)])
E
$TMPDIR/v/bin/python $TMPDIR/w/e1.py $TMPDIR/w/O.pkl > $TMPDIR/w/e1.txt; grep -v "    r (.*'dB'" $TMPDIR/w/e1.txt | sed -e 's/np.float64//g' | cut -c1-560
```

```
##### deposited
 1a a meanlin 6.91(p=7.9e-08) peak stim 40.0 rest 39.45 d dB 3.94
 1a a meandB 9.39(p=1.0e-10) peak stim 40.0 rest 40.45 d dB 5.71
 1a b meanlin 7.33(p=2.5e-08) peak stim 40.0 rest 39.45 d dB 5.32
 1a b meandB 7.70(p=8.8e-09) peak stim 40.0 rest 40.45 d dB 6.27
 ES ('a', 'a', 'linear') 1c 6.39(p=3.5e-07) 3.27 0.01 range -0.28 8.27 restrange -0.58 0.73 in 7 >2x 6 grp 2.80>1.67 ['O2', 'Fz', 'P8', 'P4', 'O1', 'Pz', 'F4', 'F3', 'Fp1'] {'F': 2.74, 'P': 2.55, 'O': 3.28, 'T2': 0.78, 'T4': 1.67}
 ES ('a', 'a', 'dB') 1c 6.46(p=2.9e-07) 1.61 0.1 range -0.37 4.06 restrange -0.54 0.74 in 9 >2x 5 grp 1.41>0.91 ['O2', 'Fz', 'O1', 'P8', 'P4', 'Pz', 'F4', 'F3', 'Fp1'] {'F': 1.38, 'P': 1.29, 'O': 1.63, 'T2': 0.45, 'T4': 0.87}
 ES ('a', 'b', 'linear') 1c 7.05(p=5.4e-08) 4.79 0.15 range -0.57 8.44 restrange -1.62 2.69 in 11 >2x 0 grp 4.34>3.01 ['O2', 'P8', 'O1', 'P4', 'Fz', 'Pz', 'F3', 'F4', 'Fp1'] {'F': 4.17, 'P': 4.02, 'O': 5.08, 'T2': 1.66, 'T4': 2.96}
 ES ('a', 'b', 'dB') 1c 6.92(p=7.8e-08) 3.4 0.16 range -0.48 6.25 restrange -2.15 2.16 in 11 >2x 0 grp 3.09>2.18 ['O2', 'P8', 'P4', 'Fz', 'O1', 'Pz', 'F3', 'Fp1', 'F4'] {'F': 2.95, 'P': 2.91, 'O': 3.56, 'T2': 1.22, 'T4': 2.13}
 ES ('b', 'a', 'linear') 1c 6.49(p=2.7e-07) 4.52 0.01 range 0.03 11.73 restrange -0.58 0.73 in 7 >2x 6 grp 3.83>2.28 ['O2', 'Fz', 'P8', 'O1', 'P4', 'Pz', 'F4', 'F3', 'Fp1'] {'F': 3.79, 'P': 3.41, 'O': 4.54, 'T2': 1.03, 'T4': 2.27}
 ES ('b', 'a', 'dB') 1c 7.15(p=4.1e-08) 1.52 0.1 range -0.25 3.53 restrange -0.54 0.74 in 10 >2x 3 grp 1.30>0.89 ['O2', 'Fz', 'P8', 'O1', 'P4', 'Pz', 'F3', 'F4', 'Cz'] {'F': 1.28, 'P': 1.18, 'O': 1.52, 'T2': 0.47, 'T4': 0.86}
 ES ('b', 'b', 'linear') 1c 7.83(p=6.1e-09) 6.79 0.15 range -0.34 11.99 restrange -1.62 2.69 in 10 >2x 0 grp 5.95>4.14 ['O2', 'P8', 'O1', 'Fz', 'P4', 'Cz', 'F4', 'Pz', 'F3'] {'F': 5.8, 'P': 5.32, 'O': 7.14, 'T2': 2.18, 'T4': 4.06}
 ES ('b', 'b', 'dB') 1c 7.95(p=4.5e-09) 3.89 0.16 range -0.19 7.39 restrange -2.15 2.16 in 10 >2x 0 grp 3.38>2.42 ['O2
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e2.py <<'E'
import sys,pickle,warnings; sys.path.insert(0,'entries/lahijanian-2024'); warnings.filterwarnings('ignore')
import gamma40 as g,numpy as np
from scipy import stats
O,good=pickle.load(open(sys.argv[1],'rb')); O=[o for o in O if o['s'] in g.INCLUDED]
fl=g.listing(); P=g.read_tsv(fl,'participants.tsv').set_index('participant_id').Group
grp=np.array([P[f"sub-{o['s']:02d}"] for o in O])
def ep(c,st,ntr,t1=60,t0=-10):
    n=len(c); t=g.course_times(n,st); nt=(n*0.2+1.8)>400 and 10 or 6; T=np.round(np.arange(t0,t1+.01,.2),1)
    out=[]
    for k in range(nt if ntr is None else ntr):
        on=5+60*k; i=np.round((on+T-t[0])/.2).astype(int); ok=(i>=0)&(i<n); r=np.full((len(T),3),np.nan); r[ok]=c[i[ok]]
        out.append(r)
    return T,np.array(out)
for c in ['deposited','rejected']:
  for f in g.FILTERS:
   for st in ('end','centre'):
    C=[o['course'][c,f] for o in O]; n=min(map(len,C)); A=np.array([q[:n] for q in C]); m=A.mean(0); t=g.course_times(n,st)
    sel=lambda a,b,M=m:M[(t>a+1e-6)&(t<=b+1e-6)].mean(0)
    s=np.array([sel(5+60*k,45+60*k) for k in range(6)]); r=np.array([sel(45+60*k,65+60*k) for k in range(5)])
    a=(s>r.mean(0)).sum(0); b=[all(s[k,j]>r[q,j] for k in range(6) for q in (k-1,k) if 0<=q<5) for j in range(3)]
    w=(t>=5)&(t<=345); hi=((m[w,1]>m[w,0])&(m[w,1]>m[w,2])).mean()
    ss=np.array([[A[p][(t>5+60*k+1e-6)&(t<=45+60*k+1e-6)].mean(0) for k in range(6)] for p in range(33)])
    sl=np.array([[np.polyfit(range(1,7),ss[p,:,j],1)[0] for j in range(3)] for p in range(33)]); tt=stats.ttest_1samp(sl,0)
    print('##',c,f,st,'4a trials>rest',a,'nbr',b,'F2P top %.3f'%hi,'slope',sl.mean(0).round(4),'p',tt.pvalue.round(3))
    for ntr in (None,6):
        E=[ep(q,st,ntr) for q in C]; T=E[0][0]; I=np.array([np.nanmean(e[1],0) for e in E]); M=np.nanmean(I,0); res=[]
        for j in (1,2):
            y=M[:,j]; pl=y[(T>=10)&(T<=40)].mean(); d=[i for i in range(1,len(T)-1) if 0<T[i]<=40 and y[i]>=y[i-1] and y[i]>=y[i+1] and y[i]>=pl]
            tb=T[(T>0)&(T<=40)][y[(T>0)&(T<=40)].argmax()]
            off=(T>40)&(T<=60); To,yo=T[off],y[off]; rr=[]
            for ini in (y[(T>=-8)&(T<=0)].mean(), y[np.argmin(abs(T))]):
                k=yo.argmin(); und=yo.min()<ini; b_=np.nonzero(yo[k:]>=ini)[0]; rr.append((bool(und),round(float(To[k]-40),1),round(float(To[k+b_[0]]-40),1) if len(b_) else None))
            res.append((g.SETS[j],'max a',round(float(T[d[0]]),1) if d else None,'b',round(float(tb),1),'off',rr))
        print('  4b',ntr,res)
        N=grp=='Normal'; Mc=grp=='MCI'
        for nm,AD in (('AD17',np.char.endswith(grp.astype(str),'AD')),('AD16',grp=='Mild AD')):
            for rng in ((-8,50),(0,40)):
                w=(T>=rng[0]-1e-6)&(T<=rng[1]+1e-6); cnt={}
                for lab,x,y in (('N-AD',N,AD),('M-AD',Mc,AD),('N-M',N,Mc)):
                    cnt[lab]=[(stats.ranksums(I[x][:,w,j],I[y][:,w,j],axis=0,nan_policy='omit').pvalue<.05).sum() for j in range(3)]
                print('    ',nm,rng,{k:[int(q) for q in v] for k,v in cnt.items()})
            w=(T>0)&(T<=40); V=np.nanmean(I[:,w],1)
            print('     means N',V[N].mean(0).round(3),'MCI',V[Mc].mean(0).round(3),nm,V[AD].mean(0).round(3),'p N-AD',[round(stats.ranksums(V[N,j],V[AD,j]).pvalue,3) for j in range(3)],'M-AD',[round(stats.ranksums(V[Mc,j],V[AD,j]).pvalue,3) for j in range(3)],'N-M',[round(stats.ranksums(V[N,j],V[Mc,j]).pvalue,3) for j in range(3)])
E
cat > $TMPDIR/w/e3.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/lahijanian-2024')
import gamma40 as g,numpy as np,nibabel as nib
from collections import Counter
O,good=pickle.load(open(sys.argv[1],'rb')); fl=g.listing(); recs=g.load_all(fl)
aal,names,yeo=g.atlases(); lab=np.asarray(aal.dataobj); ijk=np.argwhere(lab>0); xyz=nib.affines.apply_affine(aal.affine,ijk); code=lab[lab>0].astype(int)
cort=(code<7000)|((code>8000)&(code<9000)); cort&=~np.isin(code,[4101,4102,4201,4202])
Y=np.asarray(yeo.dataobj); yi=np.argwhere(Y>0); yi=yi[::7]; yx=nib.affines.apply_affine(yeo.affine,yi); yv=Y[tuple(yi.T)]
print('yeo extents',yx.min(0),yx.max(0),'aal',xyz.min(0),xyz.max(0))
six={'SPL':(6101,6102),'IPL':(6201,6202),'PCUN':(6301,6302),'SMG':(6211,6212),'SFG':(2101,2102),'STG':(8111,8112)}
allsix=np.isin(code,sum(six.values(),()))
tree=g.cKDTree(xyz)
lobe={2:'frontal',3:'insula',4:'limbic',5:'occipital',6:'parietal',7:'subcort',8:'temporal',9:'cereb'}
for ret in ('rejected','rejected_rv','all'):
  for rd in g.ES_READINGS:
    for sel in 'abc':
        D=[];W=[];ic=0
        for r,o,gd in zip(recs,O,good):
            if r['s'] not in g.INCLUDED: continue
            er=o['ic_er'][rd]; k=np.arange(len(er)) if ret=='all' else np.nonzero(gd[ret])[0]
            if sel=='a': k=[k[er[k].argmax()]]
            if sel=='c': k=[q for q in k if er[q]>=1]
            for q in k:
                w=max(er[q],0) if sel=='b' else 1; ic+=1
                for p in r['pos'][q]: D.append(p);W.append(w/len(r['pos'][q]))
        D=np.array(D);W=np.array(W); d=g.density(xyz,D,W); dy=g.density(yx,D,W)
        L=Counter()
        for q,w in zip(code[tree.query(D)[1]],W): L[lobe[q//1000]]+=w
        tot=sum(L.values())
        if rd[2]=='linear': print(ret,rd[:2],sel,'nIC',ic,'six/rest %.3f'%(d[allsix].mean()/d[cort&~allsix].mean()),'DMN/rest %.3f'%(dy[yv==7].mean()/dy[yv<7].mean()),{k:round(v/tot,2) for k,v in L.most_common()},{k:round(d[np.isin(code,v)].mean()/d[cort].mean(),2) for k,v in six.items()} if sel!='b' or 1 else '')
E
cd . ; ($TMPDIR/v/bin/python $TMPDIR/w/e2.py $TMPDIR/w/O.pkl > $TMPDIR/w/e2.txt 2>&1 & $TMPDIR/v/bin/python $TMPDIR/w/e3.py $TMPDIR/w/O.pkl > $TMPDIR/w/e3.txt 2>&1 & wait); sed 's/np.float64//g' $TMPDIR/w/e2.txt | head -90; echo; cat $TMPDIR/w/e3.txt; date -u
```

```
## deposited a.i.w1 end 4a trials>rest [5 6 6] nbr [False, True, True] F2P top 1.000 slope [-0.0007 -0.0023 -0.0016] p [0.57  0.109 0.184]
  4b None [('F2P', 'max a', 2.8, 'b', 6.2, 'off', [(True, 5.0, 6.6), (True, 5.0, 7.2)]), ('P2P', 'max a', 2.6, 'b', 15.4, 'off', [(True, 13.2, 14.6), (True, 13.2, 16.4)])]
     AD17 (-8, 50) {'N-AD': [1, 35, 5], 'M-AD': [44, 3, 56], 'N-M': [21, 55, 10]}
     AD17 (0, 40) {'N-AD': [1, 3, 5], 'M-AD': [42, 3, 48], 'N-M': [17, 26, 8]}
     means N [0.511 0.638 0.546] MCI [0.56  0.738 0.578] AD17 [0.505 0.669 0.54 ] p N-AD [(0.269), (0.393), (0.96)] M-AD [(0.141), (0.208), (0.123)] N-M [(0.193), (0.083), (0.129)]
     AD16 (-8, 50) {'N-AD': [0, 35, 6], 'M-AD': [34, 0, 53], 'N-M': [21, 55, 10]}
     AD16 (0, 40) {'N-AD': [0, 2, 6], 'M-AD': [32, 0, 48], 'N-M': [17, 26, 8]}
     means N [0.511 0.638 0.546] MCI [0.56  0.738 0.578] AD16 [0.508 0.673 0.54 ] p N-AD [(0.343), (0.37), (1.0)] M-AD [(0.185), (0.238), (0.122)] N-M [(0.193), (0.083), (0.129)]
  4b 6 [('F2P', 'max a', 5.4, 'b', 5.4, 'off', [(True, 9.8, 10.8), (True, 9.8, 12.6)]), ('P2P', 'max a', 3.2, 'b', 3.2, 'off', [(True, 13.0, 14.6), (True, 13.0, 15.2)])]
     AD17 (-8, 50) {'N-AD': [1, 24, 3], 'M-AD': [59, 7, 53], 'N-M': [24, 47, 11]}
     AD17 (0, 40) {'N-AD': [1, 4, 3], 'M-AD': [55, 1, 47], 'N-M': [24, 24, 10]}
     means N [0.512 0.644 0.548] MCI [0.562 0.737 0.578] AD17 [0.502 0.675 0.541] p N-AD [(0.269), (0.393), (1.0)] M-AD [(0.08), (0.327), (0.123)] N-M [(0.233), (0.159), (0.159)]
     AD16 (-8, 50) {'N-AD': [0, 30, 3], 'M-AD': [46, 3, 44], 'N-M': [24, 47, 11]}
     AD16 (0, 40) {'N-AD': [0, 3, 3], 'M-AD': [44, 0, 38], 'N-M': [24, 24, 10]}
     means N [0.512 0.644 0.548] MCI [0.562 0.737 0.578] AD16 [0.504 0.68  0.541] p N-AD [(0.343), (0.37), (0.958)] M-AD [(0.105), (0.376), (0.122)] N-M [(0.233), (0.159), (0.159)]
## deposited a.i.w1 centre 4a trials>rest [6 6 6] nbr [False, True, True] F2P top 1.000 slope [-0.0004 -0.002  -0.0016] p [0.71  0.181 0.183]
  4b None [
[... 112 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/9042dc7ddc1bddce8d0c7135d6144fe0/dataviz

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
cd $TMPDIR/w; cat > p.py <<'E'
import pickle,re
R=pickle.load(open('R.pkl','rb')); n=0;ex=[]
for r in R:
    t=set(re.findall(r"setname\s*[=',]+\s*'?([A-Za-z]+)",r['hist']))|set(re.findall(r"'filename','([A-Za-z]+)",r['hist']))
    t={q for q in t if q.lower() not in('s','sub','p','clean','eeg','prep')}
    if t: n+=1; ex.append((r['s'],[len(q) for q in t]))
print(n,'of 35 histories carry a non-code word as set/file name; (participant, word lengths):',ex)
E
$TMPDIR/v/bin/python p.py; cat > y.py <<'E'
import sys; sys.path.insert(0,'entries/lahijanian-2024')
import gamma40 as g,numpy as np,nibabel as nib
a,n,y=g.atlases()
for nm,p in dict(PCC=(-5,-52,28),V1=(8,-88,2),mPFC=(-4,54,10),Mot=(40,-22,56),LAng=(-46,-66,34)).items():
    v=lambda im:np.asarray(im.dataobj)[tuple(np.round(nib.affines.apply_affine(np.linalg.inv(im.affine),p)).astype(int))]
    print(nm,p,'yeo',v(y),'aal',n.get(int(v(a))))
E
$TMPDIR/v/bin/python y.py; grep -E "^##|4b" e2.txt | sed 's/np.float64//g' | awk '/^## (deposited (b.ii|a.i.w2)|rejected)/{p=1} p' | cut -c1-330
```

```
35 of 35 histories carry a non-code word as set/file name; (participant, word lengths): [(1, [6]), (2, [7]), (3, [10]), (4, [10]), (5, [10]), (6, [7]), (7, [9]), (8, [6]), (9, [6]), (10, [11]), (11, [8]), (12, [9]), (13, [4]), (14, [6]), (15, [7]), (16, [6]), (17, [9]), (18, [12]), (19, [7]), (20, [7]), (21, [9]), (22, [12]), (23, [8]), (24, [5]), (25, [6]), (26, [7]), (27, [7]), (28, [7]), (29, [8]), (30, [13]), (31, [5]), (32, [6]), (33, [6]), (34, [9]), (35, [7])]
PCC (-5, -52, 28) yeo 7.0 aal Cingulum_Post_L
V1 (8, -88, 2) yeo 1.0 aal Calcarine_R
mPFC (-4, 54, 10) yeo 7.0 aal Frontal_Sup_Medial_L
Mot (40, -22, 56) yeo 2.0 aal Precentral_R
LAng (-46, -66, 34) yeo 7.0 aal Angular_L
## deposited b.ii.w1 end 4a trials>rest [6 6 6] nbr [False, True, True] F2P top 1.000 slope [-0.0004 -0.0021 -0.0015] p [0.739 0.18  0.251]
  4b None [('F2P', 'max a', 5.2, 'b', 5.8, 'off', [(True, 4.6, 6.0), (True, 4.6, 6.4)]), ('P2P', 'max a', 3.0, 'b', 6.6, 'off', [(True, 12.6, 14.0), (True, 12.6, 15.0)])]
  4b 6 [('F2P', 'max a', 4.8, 'b', 4.8, 'off', [(True, 14.2, 15.4), (True, 14.2, None)]), ('P2P', 'max a', 3.4, 'b', 33.6, 'off', [(True, 2.0, 3.2), (True, 2.0, 3.8)])]
## deposited b.ii.w1 centre 4a trials>rest [6 6 6] nbr [True, True, True] F2P top 1.000 slope [-0.0001 -0.0019 -0.0016] p [0.942 0.241 0.234]
  4b None [('F2P', 'max a', 4.2, 'b', 4.8, 'off', [(True, 3.6, 5.2), (True, 3.6, 6.6)]), ('P2P', 'max a', 2.0, 'b', 5.6, 'off', [(True, 11.6, 13.2), (True, 11.6, 14.0)])]
  4b 6 [('F2P', 'max a', 3.8, 'b', 3.8, 'off', [(True, 13.2, 14.6), (True, 13.2, None)]), ('P2P', 'max a', 2.4, 'b', 32.6, 'off', [(True, 1.0, 2.4), (True, 1.0, 2.6)])]
## deposited a.i.w2 end 4a trials>rest [6 6 6] nbr [True, True, True] F2P top 0.994 slope [-0.0003 -0.003  -0.0004] p [0.822 0.031 0.786]
  4b None [('F2P', 'max a', 6.4, 'b', 10.2, 'off', [(True, 6.2, 7.2), (True, 6.2, 7.4)]), ('P2P', 'max a', 4.4, 'b', 7.6, 'off', [(True, 2.6, 4.6), (True, 2.6, 5.0)])]
  4b 6 [('F2P', 'max a', 5.8, 'b', 5.8,
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A14 "categorical" /tmp/claude-1001/bundled-skills/2.1.354/9042dc7ddc1bddce8d0c7135d6144fe0/dataviz/references/palette.md | grep -E "#[0-9a-fA-F]{6}" | head -10
python3 - <<'E'
p='entries/lahijanian-2024/gamma40.py'; s=open(p).read()
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''def load_subject(files, s):
    """The recording and the parts of its .set file the analysis uses."""
    x = np.frombuffer(read(files, eeg_path(s, "eeg.fdt")), "<f4").reshape(-1, 19).T
''','''def load_subject(files, s, samples=True):
    """The recording (unless samples is False) and the parts of its .set file the analysis uses."""
    x = (np.frombuffer(read(files, eeg_path(s, "eeg.fdt")), "<f4").reshape(-1, 19).T
         if samples else None)
''')
R('''def load_all(files, subjects=SUBJECTS, workers=8):
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(lambda s: load_subject(files, s), subjects))
''','''def load_all(files, subjects=SUBJECTS, samples=True, workers=8):
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(lambda s: load_subject(files, s, samples), subjects))
''')
R('''# ---------------------------------------------------------------- everything for one participant
''','''def onset(k):
    """Onset (s) of stimulus trial k (from 0); checked against every events.tsv in the notebook."""
    return 5 + (STIM_S + REST_S) * k


def session_means(course, stamp="end", trials=6):
    """Mean of a time course within each of the first trials and the rests between them (M7, O7)."""
    t = course_times(len(course), stamp) - 1e-6
    mean = lambda a, b: course[(t >= a) & (t < b)].mean(0)
    stim = [mean(onset(k), onset(k) + STIM_S) for k in range(trials)]
    rest = [mean(onset(k) + STIM_S, onset(k + 1)) for k in range(trials - 1)]
    return np.array(stim), np.array(rest)


EPOCH = np.round(np.arange(-10, 60.01, 0.2), 1)      # s from stimulus onset; the paper draws to 50


def onset_locked(course, n_trials, stamp="end", trials=None):
    """Time course around stimulus onset, averaged over trials (all, or the first `trials`).

    A trial contributes where the epoch was recorded (O7): the first has 5 s before its onset and
    the last 5 s after its end.
    """
    t0 = course_times(len(course), stamp)[0]
    out = np.full((trials or n_trials, len(EPOCH), course.shape[1]), np.nan)
    for k in range(len(out)):
        i = np.round((onset(k) + EPOCH - t0) / 0.2).astype(int)
        ok = (i >= 0) & (i < len(course))
        out[k, ok] = course[i[ok]]
    return np.nanmean(out, axis=0)


def time_to_maximum(y, reading):
    """Seconds from onset to the maximum (fig4b-onset-latency, readings a and b); nan if none."""
    stim = np.nonzero((EPOCH > 0) & (EPOCH <= STIM_S))[0]
    if reading == "b":
        return EPOCH[stim[y[stim].argmax()]]
    level = y[(EPOCH >= 10) & (EPOCH <= STIM_S)].mean()
    peaks = [i for i in stim if y[i] >= y[i - 1] and y[i] >= y[i + 1] and y[i] >= level]
    return EPOCH[peaks[0]] if peaks else np.nan


def time_to_return(y, reading):
    """(undershoot?, s from stimulus end to the lowest point, s to the return) (fig4b-offset-decay)."""
    before = (EPOCH >= -8) & (EPOCH <= 0)            # windows lying wholly in the 10 s before onset
    initial = y[before].mean() if reading == "a" else y[np.argmin(np.abs(EPOCH))]
    after = np.nonzero(EPOCH > STIM_S)[0]
    low = after[y[after].argmin()]
    back = [i for i in after if i >= low and y[i] >= initial]
    return bool(y[low] < initial), EPOCH[low] - STIM_S, EPOCH[back[0]] - STIM_S if back else np.nan


def ranksum_p(a, b):
    """Two-sided Wilcoxon rank-sum p over axis 0, as MATLAB's ranksum chooses its method: exact when
    the smaller group is under 10 and both together under 20, else normal with continuity correction."""
    exact = min(len(a), len(b)) < 10 and len(a) + len(b) < 20
    return mannwhitneyu(a, b, axis=0, method="exact" if exact else "asymptotic").pvalue


# ---------------------------------------------------------------- everything for one participant
''')
R('from scipy.stats import zscore','from scipy.stats import mannwhitneyu, zscore')
R('''def density(points''','''# AAL codes (ROI_MNI_V4.txt): the hundreds group the lobes, and the six regions the paper names.
LOBES = {2: "frontal", 3: "insula", 4: "limbic", 5: "occipital", 6: "parietal", 7: "subcortical",
         8: "temporal", 9: "cerebellum"}
NAMED = {"superior parietal": (6101, 6102), "inferior parietal": (6201, 6202),
         "precuneus": (6301, 6302), "supramarginal": (6211, 6212),
         "superior frontal": (2101, 2102), "superior temporal": (8111, 8112)}
NOT_CORTEX = (4101, 4102, 4201, 4202)    # hippocampus and amygdala; also codes 7xxx and 9xxx


def labelled_points(image, every=1):
    """Coordinates (mm) and labels of an atlas image's non-zero voxels."""
    data = np.asarray(image.dataobj)
    ijk = np.argwhere(data > 0)[::every]
    return nib.affines.apply_affine(image.affine, ijk), data[tuple(ijk.T)].astype(int)


def select_sources(recs, results, reading, rule, keep):
    """Dipoles and weights of the most responsive ICs (O9 a, b, c).

    `keep` is a rejection rule of `good_ics`, or None for all ICs. A pair of symmetric dipoles
    counts one half each. In b an IC with a negative ER has weight 0, as a density cannot be negative.
    """
    dip, weight, owner = [], [], []
    for rec, res in zip(recs, results):
        er = res["ic_er"][reading]
        ics = np.arange(len(er)) if keep is None else np.nonzero(res["good"][keep])[0]
        if rule == "a":
            ics = ics[[er[ics].argmax()]]
        elif rule == "c":
            ics = ics[er[ics] >= 1]
        for i in ics:
            w = max(er[i], 0) if rule == "b" else 1.0
            for p in rec["pos"][i]:
                dip.append(p)
                weight.append(w / len(rec["pos"][i]))
                owner.append((rec["s"], i))
    return np.array(dip), np.array(weight), owner


def density(points''')
open(p,'w').write(s)
E
sed -n 1,60p schemas/entry.schema.json | head -5; grep -n "minutes\|output" tools/entry.py | head -30
```

```
21:  --series-1:       #257de0;   /* categorical slot 1 */
27-    --surface-1:      #191919;
28-    --text-primary:   #efefef;
29-    --text-secondary: #9c9c9c;
30-    --series-1:       #338ced;
35-  --surface-1:      #191919;
54-| 1 | blue | `#257de0` | `#338ced` |
55-| 2 | orange | `#f47230` | `#e76624` |
56-| 3 | aqua | `#00b894` | `#00a888` |
57-| 4 | yellow | `#f2a600` | `#d28e05` |
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "An entry: a directory of notebooks with its metadata (entry.yaml)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
18:- notebooks are committed without outputs;
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
29:that takes longer than --max-minutes fails, even if it ran without error.
237:        if any(c.cell_type == "code" and (c.get("outputs") or c.get("execution_count")) for c in nb.cells):
238:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cat > $TMPDIR/w/cells.py <<'PY'
C=[]  # (kind, tag, source)
def code(src,tag=None): C.append(("code",tag,src.strip("\n")))
def md(key): C.append(("md",key,None))
md("header")
code('''
import os
for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"          # the parallel processes below use one core each
import hashlib
import time
from itertools import product

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import gamma40 as g

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 400,
              "display.max_colwidth", 120)
started = time.time()
files = g.listing()
recs = g.load_all(files)
people = g.read_tsv(files, "participants.tsv").set_index("participant_id")
print(f"read {len(recs)} recordings of {g.DATASET_ID} {g.DATASET_VERSION} in {time.time() - started:.0f} s")
''')
md("check")
code('''
info = pd.DataFrame([{
    "sub": r["s"], "group": people.Group[f"sub-{r['s']:02d}"], "in_paper": r["s"] in g.INCLUDED,
    "seconds": r["x"].shape[1] / r["fs"], "Hz": r["fs"], "trials": len(g.intervals(r)[0]),
    "full_rests": len(g.intervals(r)[1]), "sd_min": r["x"].std(1).min(), "sd_max": r["x"].std(1).max(),
    "ICs": len(r["rv"]), "rv_max": r["rv"].max(), "file_id": files[g.eeg_path(r["s"], "eeg.fdt")]["id"].split("--")[1][:12],
} for r in recs])
print(info.round(2).to_string(index=False))
used = info[info.in_paper]
print("\\nIncluded:", len(used), "; groups", used.group.value_counts().to_dict(), "; sessions (trials: participants)",
      used.trials.value_counts().to_dict())
print("Paper: 33 included; 10 Normal, 6 MCI, 16 Mild AD, 1 Moderate AD (Supplementary Table 1); 6 or 10 trials")
print("All 35: women", int((people.Gender == "Female").sum()), "(paper 17); ages", people.Age.min(), "to", people.Age.max(), "(paper 54 to 89)")
print("Same 19 channel labels in every file:", len({tuple(r["labels"]) for r in recs}) == 1, recs[0]["labels"])
ok = [np.array_equal(r["events"]["sample"], r["event_sample"].round()) or
      np.abs(r["events"].onset * g.FS + 1 - r["event_sample"]).max() for r in recs]
print("Largest difference between events.tsv onsets and the .set file's events, in samples:", max(0 if v is True else v for v in ok))
print("Every trial starts at 5 + 60 k s:", all(np.array_equal(g.intervals(r)[0] / g.FS, [g.onset(k) for k in range(len(g.intervals(r)[0]))]) for r in recs))
print("Recorded after the last trial (s):", sorted({float(r["x"].shape[1] / g.FS - g.intervals(r)[0][-1] / g.FS - 40) for r in recs}))
print("Largest |mean over channels| relative to SD (average reference):", max(float(np.abs(r["x"].mean(0)).max() / r["x"].std()) for r in recs))
''',"sanity")
code('''
# Deposited more than once? Files with equal checksums, and correlation at equal times between recordings.
ids = [files[g.eeg_path(s, "eeg.fdt")]["id"] for s in g.SUBJECTS]
print("distinct .fdt checksums:", len(set(ids)), "of", len(ids))
n = min(r["x"].shape[1] for r in recs)
worst = 0
for c in ("Fz", "O1", "T7"):
    z = stats.zscore(np.array([r["x"][r["labels"].index(c), :n] for r in recs], float), axis=1)
    corr = z @ z.T / n
    np.fill_diagonal(corr, 0)
    worst = max(worst, np.abs(corr).max())
print(f"largest |correlation| between two recordings (Fz, O1, T7; first {n / g.FS:.0f} s): {worst:.3f}")

# Clock of the events: 40 Hz log power at Fz, stimulus minus rest, with the labels shifted in time.
shifts = np.arange(-20, 21)
curves = []
for r in recs:
    x = g.zscore(r["x"].astype(float), axis=1)
    sos = g.signal.butter(2, [39.5, 40.5], "bandpass", fs=g.FS, output="sos")
    power = g.signal.sosfiltfilt(sos, x[r["labels"].index("Fz")]) ** 2
    level = np.log10(power[: len(power) // g.FS * g.FS].reshape(-1, g.FS).mean(1))      # per second
    row = []
    for d in shifts:
        lab = (np.arange(len(level)) - 5 - d) % 60 < 40
        inner = slice(25, len(level) - 25)
        row.append(level[inner][lab[inner]].mean() - level[inner][~lab[inner]].mean())
    curves.append(row)
curves = np.array(curves)
best = shifts[curves.argmax(1)]
print("\\nmean over 35 recordings, by shift of the labels (s):", {int(d): round(float(v), 3) for d, v in zip(shifts, curves.mean(0)) if d % 4 == 0})
print("the mean is largest at a shift of", shifts[curves.mean(0).argmax()], "s")
print("best shift per recording (s):", {r["s"]: int(b) for r, b in zip(recs, best)})
print("within 3 s of 0:", int((np.abs(best) <= 3).sum()), "of 35; not established by this check:", [r["s"] for r, b in zip(recs, best) if abs(b) > 3])
''',"sanity")
md("findings_intro")
code('''
import gamma40 as g, numpy as np
files = g.listing()
print("README:", g.read(files, "README").decode().split("ICA); ")[1].split(". These")[0].strip()[:90])
heads = g.load_all(files, samples=False)
print("ICs with residual variance of 15% or more, per participant:", {r["s"]: int((r["rv"] >= 0.15).sum()) for r in heads})
print("largest residual variance:", round(max(r["rv"].max() for r in heads), 2), "; histories with a step that subtracts ICs:", sum(r["subtracted_ics"] for r in heads))
for s in (2, 7, 31):
    r = g.load_subject(files, s)
    back = r["winv"] @ (r["weights"] @ r["x"])
    print(f"sub-{s:02d}: {len(r['rv'])} ICs, rank of the signals {np.linalg.matrix_rank(np.cov(r['x']), tol=1e-3)}, "
          f"largest error when all ICs are summed {np.abs(back - r['x']).max():.1e} (signal SD {r['x'].std():.1f})")
''',"finding-dipoles-not-rejected")
code('''
import gamma40 as g, pandas as pd
files = g.listing()
heads = g.load_all(files, samples=False)
t = pd.DataFrame({"sub": [r["s"] for r in heads], "asr_cutoff": [r["asr_cutoff"][-1] for r in heads],
                  "lowpass_70Hz": [bool(r["lowpass"]) for r in heads],
                  "group": g.read_tsv(files, "participants.tsv").Group})
print(t.groupby("asr_cutoff")["sub"].apply(list).to_string())
print("\\nParticipants by ASR cutoff and group:\\n", pd.crosstab(t.group, t.asr_cutoff))
print("\\n70 Hz low-pass in the history of:", t["sub"][t.lowpass_70Hz].tolist())
''',"finding-preprocessing-differs")
code('''
import gamma40 as g
files = g.listing()
people = g.read_tsv(files, "participants.tsv").set_index("participant_id")
for r in g.load_all(files, samples=False):
    if r["group_in_set"] != people.Group[f"sub-{r['s']:02d}"]:
        print(f"sub-{r['s']:02d}: participants.tsv '{people.Group[f'sub-' + format(r['s'], '02d')]}', .set file '{r['group_in_set']}'")
''',"finding-group-label")
code('''
import gamma40 as g
files = g.listing()
events = [g.read_tsv(files, g.eeg_path(s, "events.tsv")) for s in g.SUBJECTS]
print("first stimulus onset in every file (s):", {float(e.onset[0]) for e in events}, "(Methods: one minute of rest was recorded before the task)")
print("length of the last rest (s):", {float(e.duration.iloc[-1]) for e in events})
print("folders:", sorted({p.split("/")[0].split("-")[0] for p in files if "/" in p}), "; files named raw or sourcedata:", [p for p in files if "raw" in p or "source" in p])
''',"finding-rest-and-raw-missing")
code('''
import gamma40 as g, numpy as np
files = g.listing()
print("units in channels.tsv:", g.read_tsv(files, g.eeg_path(1, "channels.tsv")).units.unique())
for s in (1, 2, 3, 20, 35):
    print(f"sub-{s:02d}: median SD over channels {np.median(g.load_subject(files, s)['x'].std(1)):.2f}")
''',"finding-units")
code('''
import gamma40 as g
new, old = g.listing("1.0.1"), g.listing("1.0.0")
print("files in 1.0.1 and 1.0.0:", len(new), len(old), "; files that differ:", [p for p in sorted(set(new) | set(old)) if p not in new or p not in old or new[p]["id"] != old[p]["id"]])
''',"versions")
md("method")
code('''
started = time.time()
surface = g.head_model()
good = [g.good_ics(r, surface) for r in recs]
keep = [k for k, r in enumerate(recs) if r["s"] in g.INCLUDED]
recs = [recs[k] for k in keep]
res = g.analyse_all(recs, [good[k] for k in keep])
print(f"{len(res)} participants in {(time.time() - started) / 60:.1f} min")
''',"ANALYSE")
code('''
kept = pd.DataFrame({"ICs": [len(r["rv"]) for r in recs], "rv<15%": [o["good"]["rejected_rv"].sum() for o in res],
                     "rv<15% and inside": [o["good"]["rejected"].sum() for o in res]}, index=[r["s"] for r in recs])
print("ICs kept by each rejection rule:", kept.sum().to_dict(), "; per participant, range:", {c: (int(kept[c].min()), int(kept[c].max())) for c in kept})
print("dipoles left out for their place alone:", int((kept["rv<15%"] - kept["rv<15% and inside"]).sum()))

# The one-step filter and Hilbert transform against the plain one, on one participant.
r, o = recs[-1], res[-1]
x = g.cleaned(r, "deposited", o["good"])
stim, rest = g.intervals(r)
rows = []
for reading in g.FILTERS:
    plain = g.site_phase_direct(x, r["labels"], 40.0, reading)
    c1, c2 = g.plv_course(plain), o["course"]["deposited", reading]
    fifth = g.site_phase(g.transform(x, r["labels"]), 40.0, reading, g.STEP)
    rows.append({"filter": reading,
                 "20 s windows": np.abs(g.plv20(plain, stim, 40) - o["plv"]["deposited", reading]["stim"]).max(),
                 "2 s windows, trials 1 to last": np.abs(c1 - c2)[25:-25].max(),
                 "every 5th sample": np.abs(g.plv20(fifth, stim, 40, g.STEP) - o["plv"]["deposited", reading]["stim"]).max()})
print("\\nLargest difference in PLV from the plain computation:\\n", pd.DataFrame(rows).to_string(index=False, float_format="%.1e"))
''',"sanity")
code('''
LABELS = recs[0]["labels"]
FZ = LABELS.index("Fz")
GROUP = np.array([people.Group[f"sub-{r['s']:02d}"] for r in recs])
LONG = np.array([o["n_stim"] == 10 for o in res])
ES_NAMES = {k: f"O2{k[0]} O3{k[1]} {k[2]}" for k in g.ES_READINGS}
MAIN = ("deposited", g.MAIN_FILTER)
NAMED_CLEANINGS = ["deposited", "rejected"]         # readings of O1; rejected_rv is a variant of this entry

def es(cleaning, reading, condition):               # participants x channels
    return np.array([o["es"][cleaning][reading][condition] for o in res])

def plv(cleaning, filt, condition):                 # participants x sets (F2F, F2P, P2P)
    return np.array([o["plv"][cleaning, filt][condition].mean(0) for o in res])

def paired(a, b):
    t = stats.ttest_rel(a, b)
    return t.statistic, t.pvalue

def verdicts(table, main):
    """Counts of the outcome over the readings; the main one is row `main`."""
    named = table[table.cleaning.isin(NAMED_CLEANINGS)] if "cleaning" in table else table
    print("\\nmain reading:", table.outcome.loc[main], "; over the readings of the claims file:", named.outcome.value_counts().to_dict())
''')
md("fig1a-psd-peak-40hz")
code('''
rows, curves = [], {}
for cleaning, o2, average in product(g.CLEANINGS, "ab", ("power", "dB")):
    k = 1 if average == "power" else 2          # mean over channels and trials of power, or of dB
    f, fr = res[0]["psd"][cleaning][o2, "stim"][0], res[0]["psd"][cleaning][o2, "rest"][0]
    s = np.array([o["psd"][cleaning][o2, "stim"][k] for o in res])
    q = np.array([o["psd"][cleaning][o2, "rest"][k] for o in res])
    at = lambda freqs: np.argmin(np.abs(freqs - 40))
    t, p = paired(s[:, at(f)], q[:, at(fr)])
    peak = [float(fx[(fx > 37.999) & (fx < 42.001)][y.mean(0)[(fx > 37.999) & (fx < 42.001)].argmax()]) for fx, y in ((f, s), (fr, q))]
    parts = (t > 0 and p < 0.05, abs(peak[0] - 40) < 1e-6 and abs(peak[1] - 40) > 1e-6)
    rows.append({"cleaning": cleaning, "O2": o2, "average of": average, "stim dB": s[:, at(f)].mean(), "rest dB": q[:, at(fr)].mean(),
                 "t": t, "p": p, "max stim Hz": peak[0], "max rest Hz": peak[1],
                 "outcome": ["not", "partial", "reproduced"][sum(parts)]})
    curves[cleaning, o2, average] = f, s, fr, q
table = pd.DataFrame(rows)
print(table.to_string(index=False, float_format="%.4g"))
verdicts(table, 0)
f, s, fr, q = curves["deposited", "a", "power"]
d = s[:, np.argmin(np.abs(f - 40))] - q[:, np.argmin(np.abs(fr - 40))]
print(f"main: difference {d.mean():.2f} dB, 95% CI {np.round(stats.t.interval(0.95, 32, d.mean(), stats.sem(d)), 2)}; higher in the stimulus in {(d > 0).sum()} of 33; "
      f"short sessions {d[~LONG].mean():.2f} (n={(~LONG).sum()}), long {d[LONG].mean():.2f} (n={LONG.sum()})")

INK, MUTED = "#333333", "#8a8a8a"
COLORS = {"F2F": "#257de0", "F2P": "#f47230", "P2P": "#00b894"}
def tidy(ax, x=None, y=None, title=None):
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_xlabel(x or "", color=INK); ax.set_ylabel(y or "", color=INK); ax.set_title(title or "", color=INK, fontsize=10, loc="left")
fig, axes = plt.subplots(1, 2, figsize=(10, 3.2), sharey=True)
for ax, fx, y, name in ((axes[0], f, s, "Stimulus"), (axes[1], fr, q, "Rest")):
    b = (fx >= 1) & (fx <= 48)
    ax.plot(fx[b], y[:, b].T, color=MUTED, lw=0.4, alpha=0.4)
    ax.plot(fx[b], y.mean(0)[b], color="#257de0", lw=1.5)
    tidy(ax, "Frequency (Hz)", "Power (dB)", f"{name}: 33 participants (gray) and mean")
    print(f"{name}: plotted from {y[:, b].min():.1f} to {y[:, b].max():.1f} dB, no point outside the axes")
plt.show()
''',"claim:fig1a-psd-peak-40hz")
md("fig1a-psd-peak-40hz:result")
md("fig1b-topography")
code('''
EIGHT = ["F3", "Fz", "F4", "P3", "Pz", "P4", "O1", "O2"]
e = [LABELS.index(c) for c in EIGHT]
others = [k for k in range(19) if k not in e]
rows = []
for cleaning, reading in product(g.CLEANINGS, g.ES_READINGS):
    m = es(cleaning, reading, "stim").mean(0)
    order = np.argsort(-m)
    a, b = m[e].mean() > m[others].mean(), set(order[:8]) == set(e)
    rows.append({"cleaning": cleaning, "ES": ES_NAMES[reading], "eight": m[e].mean(), "other 11": m[others].mean(), "(a)": a, "(b)": b,
                 "of the eight in the top 8": len(set(order[:8]) & set(e)), "top 9": " ".join(LABELS[k] for k in order[:9]), "outcome": "reproduced" if a or b else "not"})
table = pd.DataFrame(rows)
print(table.to_string(index=False, float_format="%.2f"))
verdicts(table, 0)
m = es("deposited", g.MAIN_ES, "stim")
sem = stats.sem(m)
print("\\nmain, all channels, mean ES (SEM):", ", ".join(f"{LABELS[k]} {m.mean(0)[k]:.2f} ({sem[k]:.2f})" for k in np.argsort(-m.mean(0))))
d = m[:, e].mean(1) - m[:, others].mean(1)
print(f"eight minus other eleven, per participant: {d.mean():.2f}, t = {stats.ttest_1samp(d, 0).statistic:.2f}, p = {stats.ttest_1samp(d, 0).pvalue:.1e}, positive in {(d > 0).sum()} of 33")
''',"claim:fig1b-topography")
md("fig1b-topography:result")
md("discussion-temporal-lower")
code('''
pick = lambda names: [LABELS.index(c) for c in names]
rows = []
for cleaning, reading in product(g.CLEANINGS, g.ES_READINGS):
    m = es(cleaning, reading, "stim").mean(0)
    v = {n: m[pick(c)].mean() for n, c in {"frontal": ["F3", "Fz", "F4"], "parietal": ["P3", "Pz", "P4"], "occipital": ["O1", "O2"],
                                           "T7 T8": ["T7", "T8"], "T7 T8 P7 P8": ["T7", "T8", "P7", "P8"]}.items()}
    below = [sum(v[t] < v[k] for k in ("frontal", "parietal", "occipital")) for t in ("T7 T8", "T7 T8 P7 P8")]
    rows.append({"cleaning": cleaning, "ES": ES_NAMES[reading], **v, "(a) below": below[0], "(b) below": below[1],
                 "outcome": "reproduced" if max(below) == 3 else "partial" if max(below) else "not"})
table = pd.DataFrame(rows)
print(table.to_string(index=False, float_format="%.2f"))
verdicts(table, 0)
''',"claim:discussion-temporal-lower")
md("discussion-temporal-lower:result")
md("fig1c-es-fz-stimulus-vs-rest")
code('''
rows = []
for cleaning, reading in product(g.CLEANINGS, g.ES_READINGS):
    s, q = es(cleaning, reading, "stim")[:, FZ], es(cleaning, reading, "rest")[:, FZ]
    t, p = paired(s, q)
    rows.append({"cleaning": cleaning, "ES": ES_NAMES[reading], "stim": s.mean(), "rest": q.mean(), "t(32)": t, "p": p, "outcome": "reproduced" if t > 0 and p < 0.05 else "not"})
table = pd.DataFrame(rows)
print("paper: t(32) = 6.9475, p = 7.2e-08")
print(table.to_string(index=False, float_format="%.3g"))
verdicts(table, 0)
s, q = es("deposited", g.MAIN_ES, "stim")[:, FZ], es("deposited", g.MAIN_ES, "rest")[:, FZ]
print(f"main: difference {np.mean(s - q):.2f}, 95% CI {np.round(stats.t.interval(0.95, 32, np.mean(s - q), stats.sem(s - q)), 2)}; higher in {(s > q).sum()} of 33; "
      f"short sessions t({(~LONG).sum() - 1}) = {paired(s[~LONG], q[~LONG])[0]:.2f}, long t({LONG.sum() - 1}) = {paired(s[LONG], q[LONG])[0]:.2f}")
''',"claim:fig1c-es-fz-stimulus-vs-rest")
md("fig1c-es-fz-stimulus-vs-rest:result")
md("fig1c-es-variability")
code('''
rows = []
for cleaning, reading in product(g.CLEANINGS, g.ES_READINGS):
    s, q = es(cleaning, reading, "stim")[:, FZ], es(cleaning, reading, "rest")[:, FZ]
    n1, n2 = ((s >= q.min()) & (s <= q.max())).sum(), (s > 2 * s.mean()).sum()
    rows.append({"cleaning": cleaning, "ES": ES_NAMES[reading], "min": s.min(), "max": s.max(), "mean": s.mean(), "SD": s.std(ddof=1), "rest min": q.min(), "rest max": q.max(),
                 "within rest range": n1, "above twice the mean": n2, "outcome": ["not", "partial", "reproduced"][(n1 > 0) + (n2 > 0)]})
table = pd.DataFrame(rows)
print(table.to_string(index=False, float_format="%.2f"))
verdicts(table, 0)
''',"claim:fig1c-es-variability")
md("fig1c-es-variability:result")
md("plv")
code('''
rows = []
for cleaning, filt in product(g.CLEANINGS, g.FILTERS):
    s, q = plv(cleaning, filt, "stim"), plv(cleaning, filt, "rest")
    row = {"cleaning": cleaning, "filter": filt}
    for k, name in enumerate(g.SETS):
        row[name + " rest"], row[name + " diff"] = q[:, k].mean(), (s - q)[:, k].mean()
        row[name + " t"], row[name + " p"] = paired(s[:, k], q[:, k])
    row["F2P>P2P t"], row["F2P>P2P p"] = paired(q[:, 1], q[:, 2])
    row["F2P>F2F t"], row["F2P>F2F p"] = paired(q[:, 1], q[:, 0])
    rows.append(row)
PLV = pd.DataFrame(rows)
print("Every reading of the 40 Hz PLV, 33 participants. diff, t and p compare stimulus with rest.")
print(PLV[[c for c in PLV if ">" not in c]].to_string(index=False, float_format="%.3g"))
print("\\npaper: F2F t = 1.3039, F2P t = 4.8957, P2P t = 3.5254; at rest F2P>P2P t = 8.9443, F2P>F2F t = 5.8607")
s, q = plv(*MAIN, "stim"), plv(*MAIN, "rest")
print("\\nmain reading, by session length and with the 95% CI of the difference:")
for k, name in enumerate(g.SETS):
    d = (s - q)[:, k]
    print(f"  {name}: {d.mean():.4f} [{', '.join(f'{v:.4f}' for v in stats.t.interval(0.95, 32, d.mean(), stats.sem(d)))}], higher in {(d > 0).sum()} of 33; short {d[~LONG].mean():.4f}, long {d[LONG].mean():.4f}")
''',"plv-readings")
md("fig2b-rest-f2p-highest")
code('''
table = PLV[["cleaning", "filter", "F2F rest", "F2P rest", "P2P rest", "F2P>P2P t", "F2P>P2P p", "F2P>F2F t", "F2P>F2F p"]].copy()
n = ((table["F2P>P2P t"] > 0) & (table["F2P>P2P p"] < 0.05)).astype(int) + ((table["F2P>F2F t"] > 0) & (table["F2P>F2F p"] < 0.05))
table["outcome"] = n.map({0: "not", 1: "partial", 2: "reproduced"})
print("paper: F2P>P2P t(32) = 8.9443, F2P>F2F t(32) = 5.8607")
print(table.to_string(index=False, float_format="%.3g"))
verdicts(table, 0)
''',"claim:fig2b-rest-f2p-highest")
md("fig2b-rest-f2p-highest:result")
for S,cid,pt in (("F2P","fig2b-f2p-increase","4.8957"),("P2P","fig2b-p2p-increase","3.5254")):
    md(cid)
    code(f'''
table = PLV[["cleaning", "filter", "{S} rest", "{S} diff", "{S} t", "{S} p"]].copy()
table["outcome"] = np.where((table["{S} t"] > 0) & (table["{S} p"] < 0.05), "reproduced", "not")
print("paper: t(32) = {pt}")
print(table.to_string(index=False, float_format="%.4g"))
verdicts(table, 0)
''',"claim:"+cid)
    md(cid+":result")
md("fig2b-f2f-no-increase")
code('''
table = PLV[["cleaning", "filter", "F2F rest", "F2F diff", "F2F t", "F2F p"]].copy()
half = [stats.t.ppf(0.975, 32) * stats.sem((plv(c, f, "stim") - plv(c, f, "rest"))[:, 0]) for c, f in zip(table.cleaning, table["filter"])]
table["CI low"], table["CI high"] = table["F2F diff"] - half, table["F2F diff"] + half
table["outcome"] = np.where(table["F2F p"] >= 0.05, "reproduced", "not")
print("paper: t(32) = 1.3039, p = 0.2016. The claim is judged on the first row; the others are variants.")
print(table.to_string(index=False, float_format="%.3g"))
verdicts(table, 0)
''',"claim:fig2b-f2f-no-increase")
md("fig2b-f2f-no-increase:result")
md("fig2c-order-of-enhancement")
code('''
table = PLV[["cleaning", "filter", "F2F diff", "F2P diff", "P2P diff"]].copy()
table["outcome"] = ["reproduced" if b > c > a else "partial" if b > max(a, c) else "not" for a, b, c in zip(table["F2F diff"], table["F2P diff"], table["P2P diff"])]
print(table.to_string(index=False, float_format="%.4f"))
verdicts(table, 0)
''',"claim:fig2c-order-of-enhancement")
md("fig2c-order-of-enhancement:result")
md("fig2c-only-40hz")
code('''
F = g.FREQS
SPEC = {key: np.array([o["spectrum"][key] for o in res]) for key in res[0]["spectrum"]}   # participants, freqs, stim/rest, sets
i40, away = int(np.argmin(np.abs(F - 40))), np.abs(F - 40) > 0.51
rows = []
for (cleaning, filt), v in SPEC.items():
    d = (v[:, :, 0] - v[:, :, 1]).mean(0)
    row, largest, factor = {"cleaning": cleaning, "filter": filt}, [], []
    for k, name in enumerate(g.SETS):
        m = np.abs(d[away, k])
        row[name + " 40 Hz"], row[name + " other max"], row[name + " at Hz"] = d[i40, k], m.max(), F[away][m.argmax()]
        largest.append(d[:, k].argmax() == i40); factor.append(d[i40, k] > 2 * m.max())
    row["outcome"] = "reproduced" if all(largest[1:]) and all(factor[1:]) else "partial" if all(largest[1:]) else "not"
    rows.append(row)
table = pd.DataFrame(rows).sort_values("cleaning", kind="stable").reset_index(drop=True)
print(table.to_string(index=False, float_format="%.4f"))
print("\\nratio of the 40 Hz difference to the largest elsewhere:", {(c, f): (round(a / b, 2), round(x / y, 2)) for c, f, a, b, x, y in
      zip(table.cleaning, table["filter"], table["F2P 40 Hz"], table["F2P other max"], table["P2P 40 Hz"], table["P2P other max"])}, "(F2P, P2P)")
verdicts(table, 0)

fig, axes = plt.subplots(1, 3, figsize=(12, 3.2))
v = SPEC[MAIN]
for ax, y, name in ((axes[0], v[:, :, 0], "Stimulus"), (axes[1], v[:, :, 1], "Rest"), (axes[2], v[:, :, 0] - v[:, :, 1], "Stimulus minus rest")):
    for k, s in enumerate(g.SETS):
        m, se = y[:, :, k].mean(0), stats.sem(y[:, :, k])
        ax.plot(F, m, color=COLORS[s], lw=1.5, label=s); ax.fill_between(F, m - se, m + se, color=COLORS[s], alpha=0.2, lw=0)
    tidy(ax, "Centre frequency (Hz)", "PLV" if name != "Stimulus minus rest" else "PLV difference", f"{name}, mean and SEM")
    print(f"{name}: means from {y.mean(0).min():.3f} to {y.mean(0).max():.3f}, all inside the axes")
axes[0].legend(frameon=False)
plt.tight_layout(); plt.show()
''',"claim:fig2c-only-40hz")
md("fig2c-only-40hz:result")
md("fig2c-rest-f2p-all-bins")
code('''
rows = []
for (cleaning, filt), v in SPEC.items():
    m = v[:, :, 1].mean(0)
    margin = m[:, 1] - np.maximum(m[:, 0], m[:, 2])
    n = int((margin > 0).sum())
    rows.append({"cleaning": cleaning, "filter": filt, "bins F2P highest": n, "of": len(F), "smallest margin": margin.min(), "at Hz": F[margin.argmin()],
                 "outcome": "reproduced" if n == len(F) else "partial" if n >= 80 else "not"})
table = pd.DataFrame(rows)
print(table.to_string(index=False, float_format="%.3f"))
verdicts(table, 0)
''',"claim:fig2c-rest-f2p-all-bins")
md("fig2c-rest-f2p-all-bins:result")
md("fig2c-theta-alpha-peaks")
code('''
low = F <= 30
band = {"F2F": (8, 13), "F2P": (4, 8), "P2P": (8, 13)}
rows = []
for (cleaning, filt), v in SPEC.items():
    m, row, n = v.mean(0), {"cleaning": cleaning, "filter": filt}, 0
    for (c, cond), (k, s) in product(enumerate(("stim", "rest")), enumerate(g.SETS)):
        peak = F[low][m[low, c, k].argmax()]
        row[f"{s} {cond}"] = peak
        n += band[s][0] <= peak <= band[s][1]
    row["in band"], row["outcome"] = n, "reproduced" if n == 6 else "partial" if n >= 4 else "not"
    rows.append(row)
table = pd.DataFrame(rows)
print("peak frequency (Hz) of the mean PLV between 1 and 30 Hz")
print(table.to_string(index=False))
verdicts(table, 0)
''',"claim:fig2c-theta-alpha-peaks")
md("fig2c-theta-alpha-peaks:result")
md("er")
code('''
rows = []
for cleaning, filt, reading in product(g.CLEANINGS, g.FILTERS, g.ES_READINGS):
    er = (es(cleaning, reading, "stim") - es(cleaning, reading, "rest"))[:, FZ]
    d = plv(cleaning, filt, "stim") - plv(cleaning, filt, "rest")
    row = {"cleaning": cleaning, "filter": filt, "ES": ES_NAMES[reading], "scale": reading[2]}
    for k, s in enumerate(g.SETS):
        row[f"r {s}"], row[f"p {s}"] = stats.pearsonr(er, d[:, k])
    rows.append(row)
CORR = pd.DataFrame(rows)
print("paper: r = 0.247 (F2F), 0.894 (F2P), 0.595 (P2P)")
show = CORR[(CORR.scale == "linear")]
print(show.drop(columns="scale").to_string(index=False, float_format="%.3g"))
print("\\nwith power in dB (variant), range of r:", {s: (round(CORR[CORR.scale == 'dB'][f'r {s}'].min(), 3), round(CORR[CORR.scale == 'dB'][f'r {s}'].max(), 3)) for s in g.SETS})

fig, axes = plt.subplots(1, 3, figsize=(11, 3.2), sharex=True, sharey=True)
er = (es("deposited", g.MAIN_ES, "stim") - es("deposited", g.MAIN_ES, "rest"))[:, FZ]
d = plv(*MAIN, "stim") - plv(*MAIN, "rest")
for k, (ax, s) in enumerate(zip(axes, g.SETS)):
    ax.scatter(er, d[:, k], s=36, color=COLORS[s], edgecolor="white", lw=1)
    tidy(ax, "ER at Fz", "PLV, stimulus minus rest" if k == 0 else None, f"{s}: r = {stats.pearsonr(er, d[:, k])[0]:.3f}, n = 33")
print(f"plotted: ER {er.min():.2f} to {er.max():.2f}, PLV difference {d.min():.3f} to {d.max():.3f}, no point outside")
plt.show()
''',"correlation-readings")
for S,cid,pv,tol in (("F2P","fig2d-er-f2p-correlation","0.894","0.0894"),("P2P","fig2d-er-p2p-correlation","0.595","0.0595")):
    md(cid)
    code(f'''
table = CORR[["cleaning", "filter", "ES", "scale", "r {S}", "p {S}"]].copy()
within, positive = (table["r {S}"] - {pv}).abs() <= {tol}, (table["r {S}"] > 0) & (table["p {S}"] < 0.05)
table["outcome"] = np.where(within & positive, "reproduced", np.where(positive, "partial", "not"))
print("expected {pv} +/- {tol}")
r = table["r {S}"].iloc[0]
ci = np.tanh(np.arctanh(r) + np.array([-1.96, 1.96]) / np.sqrt(30))
print(f"main: r = {{r:.3f}}, 95% CI {{ci[0]:.3f}} to {{ci[1]:.3f}}, p = {{table['p {S}'].iloc[0]:.1e}}")
print(table[table.scale == "linear"].pivot_table(index=["cleaning", "filter"], columns="ES", values="outcome", aggfunc="first", sort=False).to_string())
verdicts(table[table.scale == "linear"], 0)
''',"claim:"+cid)
    md(cid+":result")
md("fig2d-er-f2f-no-correlation")
code('''
table = CORR[["cleaning", "filter", "ES", "r F2F", "p F2F"]].copy()
r, p = table["r F2F"].iloc[0], table["p F2F"].iloc[0]
ci = np.tanh(np.arctanh(r) + np.array([-1.96, 1.96]) / np.sqrt(30))
table["outcome"] = np.where(table["p F2F"] >= 0.05, "reproduced", "not")
print(f"paper: r = 0.247, p = 0.1667. Judged on the main reading: r = {r:.3f}, 95% CI {ci[0]:.3f} to {ci[1]:.3f}, p = {p:.3f}")
print(f"variants ({len(table) - 1}): r from {table['r F2F'].min():.3f} to {table['r F2F'].max():.3f}, smallest p {table['p F2F'].min():.3f}")
verdicts(table, 0)
''',"claim:fig2d-er-f2f-no-correlation")
md("fig2d-er-f2f-no-correlation:result")
md("sources")
code('''
aal, aal_names, yeo = g.atlases()
vox, region = g.labelled_points(aal)
net_vox, net = g.labelled_points(yeo, every=7)          # every 7th voxel of the 1 mm map
print("AAL regions:", len(np.unique(region)), "; network map labels:", np.unique(net).tolist(), "(7 is the default network)")
print("labels at the posterior cingulate (-5, -52, 28):", aal_names[region[np.linalg.norm(vox - [-5, -52, 28], axis=1).argmin()]], net[np.linalg.norm(net_vox - [-5, -52, 28], axis=1).argmin()],
      "; at the calcarine cortex (8, -88, 2):", aal_names[region[np.linalg.norm(vox - [8, -88, 2], axis=1).argmin()]], net[np.linalg.norm(net_vox - [8, -88, 2], axis=1).argmin()])
cortex = ((region < 7000) | (region // 1000 == 8)) & ~np.isin(region, g.NOT_CORTEX)
six = np.isin(region, sum(g.NAMED.values(), ()))
nearest = g.cKDTree(vox)
KEEP = {"rejected": "rejected", "rejected_rv": "rejected_rv", "all ICs": None}
rows, lobe_rows = [], []
for (name, keep_rule), reading, rule in product(KEEP.items(), g.ES_READINGS, "abc"):
    dip, w, owner = g.select_sources(recs, res, reading, rule, keep_rule)
    d, dn = g.density(vox, dip, w), g.density(net_vox, dip, w)
    base = {"cleaning": {"all ICs": "deposited"}.get(name, name), "ICs kept": name, "ES": ES_NAMES[reading], "scale": reading[2], "O9": rule, "ICs": len(set(owner))}
    a, b = d[six].mean() / d[cortex & ~six].mean(), dn[net == 7].mean() / dn[net < 7].mean()
    rows.append({**base, "six/rest": a, "DMN/rest": b, **{k: d[np.isin(region, c)].mean() / d[cortex].mean() for k, c in g.NAMED.items()},
                 "outcome": ["not", "partial", "reproduced"][(a > 1) + (b > 1)]})
    code_at = region[nearest.query(dip)[1]]
    share = pd.Series(w).groupby([g.LOBES[c // 1000] for c in code_at]).sum() / w.sum()
    strict = w[(code_at // 1000 == 6) & ~np.isin(code_at, (6001, 6002, 6401, 6402))].sum() / w.sum()
    lobe_rows.append({**base, **share.round(3).to_dict(), "parietal without postcentral and paracentral": strict,
                      "outcome": "reproduced" if share.get("parietal", 0) > 0.5 or share.idxmax() == "parietal" else "not"})
SOURCES, LOBE = pd.DataFrame(rows), pd.DataFrame(lobe_rows).fillna(0)
''',"sources-setup")
md("fig3-sources-overlap-dmn")
code('''
view = SOURCES[SOURCES.scale == "linear"].drop(columns=["scale", "cleaning"])
print("Mean density in the six named regions over the rest of the cortex, inside the default network over the other networks,")
print("and in each named region over the whole cortex (33 participants)")
print(view.to_string(index=False, float_format="%.2f"))
print("\\nrange over all", len(SOURCES), "rows, dB included: six/rest", SOURCES["six/rest"].min().round(2), "to", SOURCES["six/rest"].max().round(2), "; DMN/rest", SOURCES["DMN/rest"].min().round(2), "to", SOURCES["DMN/rest"].max().round(2))
verdicts(SOURCES, 0)
''',"claim:fig3-sources-overlap-dmn")
md("fig3-sources-overlap-dmn:result")
md("fig3-majority-parietal")
code('''
view = LOBE[LOBE.scale == "linear"].drop(columns=["scale", "cleaning"])
print("Share of the selected ICs by lobe of the nearest AAL region (weighted by ER for O9 b)")
print(view.to_string(index=False, float_format="%.2f"))
m = LOBE.iloc[0]
print("\\nmain, number of ICs:", {k: round(float(m[k] * m["ICs"]), 1) for k in g.LOBES.values()}, "of", m["ICs"], "; parietal without the postcentral gyrus and paracentral lobule:", round(float(m["parietal without postcentral and paracentral"] * m["ICs"]), 1))
print("largest parietal share under any row:", LOBE.parietal.max().round(2))
verdicts(LOBE, 0)
''',"claim:fig3-majority-parietal")
md("fig3-majority-parietal:result")
md("course")
code('''
def course(cleaning, filt):
    return [o["course"][cleaning, filt] for o in res]
STAMPS = ("end", "centre")
rows = []
for cleaning, filt, stamp in product(g.CLEANINGS, g.FILTERS, STAMPS):
    per = [g.session_means(c, stamp) for c in course(cleaning, filt)]
    s, q = np.array([p[0] for p in per]).mean(0), np.array([p[1] for p in per]).mean(0)       # trials x sets, rests x sets
    row, sets = {"cleaning": cleaning, "filter": filt, "O6": stamp}, []
    for k, name in enumerate(g.SETS):
        above = int((s[:, k] > q[:, k].mean()).sum())
        neighbours = sum(s[i, k] > q[j, k] for i in range(6) for j in (i - 1, i) if 0 <= j < 5)
        row[f"{name} (a) of 6"], row[f"{name} (b) of 10"] = above, neighbours
        sets.append((above == 6, neighbours == 10))
    a, b = (sets[1][r] + sets[2][r] for r in (0, 1))
    row["outcome"] = "reproduced" if max(a, b) == 2 else "partial" if max(a, b) == 1 else "not"
    rows.append(row)
TRIALS = pd.DataFrame(rows)
''',"course-setup")
md("fig4a-stimulus-above-rest-each-trial")
code('''
print("(a) trials above the mean of all rests, of 6; (b) trial and neighbouring-rest pairs with the trial higher, of 10")
print(TRIALS.to_string(index=False))
verdicts(TRIALS, 0)
per = [g.session_means(c) for c in course(*MAIN)]
s, q = np.array([p[0] for p in per]).mean(0), np.array([p[1] for p in per]).mean(0)
for k, name in enumerate(g.SETS):
    print(f"main, {name}: trials {np.round(s[:, k], 3)}, rests {np.round(q[:, k], 3)}")

C = np.array([c[: 1741] for c in course(*MAIN)])
t = g.course_times(C.shape[1])
show = t <= 345
fig, ax = plt.subplots(figsize=(12, 3.4))
for k in range(6):
    ax.axvspan(g.onset(k), g.onset(k) + 40, color="#eeeeee", lw=0)
for k, name in enumerate(g.SETS):
    m, se = C[:, show, k].mean(0), stats.sem(C[:, show, k])
    ax.plot(t[show], m, color=COLORS[name], lw=1, label=name); ax.fill_between(t[show], m - se, m + se, color=COLORS[name], alpha=0.2, lw=0)
tidy(ax, "Time (s); gray: stimulus", "PLV at 40 Hz (2 s windows)", "Mean and SEM of 33 participants, first six trials")
ax.legend(frameon=False, ncol=3)
print(f"plotted means from {C[:, show].mean(0).min():.3f} to {C[:, show].mean(0).max():.3f}, all inside the axes")
plt.show()
''',"claim:fig4a-stimulus-above-rest-each-trial")
md("fig4a-stimulus-above-rest-each-trial:result")
md("fig4a-f2p-highest-throughout")
code('''
rows = []
for cleaning, filt in product(g.CLEANINGS, g.FILTERS):
    m = np.array([c[:1741] for c in course(cleaning, filt)]).mean(0)
    w = (g.course_times(len(m)) >= 5) & (g.course_times(len(m)) <= 345 + 1e-6)     # first trial's onset to the end of the sixth
    margin = m[w, 1] - np.maximum(m[w, 0], m[w, 2])
    share = (margin > 0).mean()
    rows.append({"cleaning": cleaning, "filter": filt, "windows": int(w.sum()), "F2P highest": int((margin > 0).sum()), "smallest margin": margin.min(),
                 "outcome": "reproduced" if share == 1 else "partial" if share >= 0.9 else "not"})
table = pd.DataFrame(rows)
print(table.to_string(index=False, float_format="%.4f"))
verdicts(table, 0)
''',"claim:fig4a-f2p-highest-throughout")
md("fig4a-f2p-highest-throughout:result")
md("fig4a-no-cumulative-effect")
code('''
def slopes(courses, stamp, trials=6):
    y = np.array([g.session_means(c, stamp, trials)[0] for c in courses])                   # participants, trials, sets
    n = np.arange(trials) - (trials - 1) / 2
    return np.einsum("ptk,t->pk", y, n) / (n ** 2).sum()
def slope_row(b, **base):
    test, half = stats.ttest_1samp(b, 0), stats.t.ppf(0.975, len(b) - 1) * stats.sem(b)
    row = dict(base)
    for k, name in enumerate(g.SETS):
        row[name], row[name + " CI"], row[name + " p"] = b[:, k].mean(), f"[{b[:, k].mean() - half[k]:.4f}, {b[:, k].mean() + half[k]:.4f}]", test.pvalue[k]
    rises = [(test.statistic[k] > 0) and (test.pvalue[k] < 0.05) for k in range(3)]
    row["outcome"] = "not" if rises[1] or rises[2] else "partial" if rises[0] else "reproduced"
    return row
table = pd.DataFrame([slope_row(slopes(course(c, f), st), cleaning=c, filter=f, O6=st) for c, f, st in product(g.CLEANINGS, g.FILTERS, STAMPS)])
print("Slope of PLV per trial over trials 1 to 6, mean of 33 participants, 95% CI, t-test against 0")
print(table.to_string(index=False, float_format="%.4f"))
verdicts(table, 0)
ten = pd.DataFrame([slope_row(slopes([c for c, l in zip(course(*MAIN), LONG) if l], "end", 10), variant="ten trials, 26 long sessions")])
print("\\n", ten.to_string(index=False, float_format="%.4f"))
''',"claim:fig4a-no-cumulative-effect")
md("fig4a-no-cumulative-effect:result")
md("onset")
code('''
LOCKED = {}
for cleaning, filt, stamp, trials in product(g.CLEANINGS, g.FILTERS, STAMPS, (None, 6)):
    LOCKED[cleaning, filt, stamp, trials] = np.array([g.onset_locked(c, o["n_stim"], stamp, trials) for c, o in zip(course(cleaning, filt), res)])
MAIN4 = (*MAIN, "end", None)
T = g.EPOCH
fig, axes = plt.subplots(2, 3, figsize=(12, 5.6), sharex=True)
who = {"Normal": GROUP == "Normal", "MCI": GROUP == "MCI", "AD": np.char.endswith(GROUP.astype(str), "AD")}
SHADE = {"Normal": "#257de0", "MCI": "#f47230", "AD": "#00b894"}
w = (T >= -8) & (T <= 50)
for k, name in enumerate(g.SETS):
    y = LOCKED[MAIN4][:, w, k]
    m, se = y.mean(0), stats.sem(y)
    axes[0, k].plot(T[w], m, color=COLORS[name], lw=1.5); axes[0, k].fill_between(T[w], m - se, m + se, color=COLORS[name], alpha=0.2, lw=0)
    tidy(axes[0, k], None, "PLV at 40 Hz" if k == 0 else None, f"{name}: 33 participants, mean and SEM")
    for label, mask in who.items():
        axes[1, k].plot(T[w], y[mask].mean(0), color=SHADE[label], lw=1.5, label=f"{label} (n={mask.sum()})")
    tidy(axes[1, k], "Time from stimulus onset (s)", "PLV at 40 Hz" if k == 0 else None, f"{name}: by group")
    for ax in axes[:, k]:
        ax.axvline(0, color=MUTED, lw=0.8); ax.axvline(40, color=MUTED, lw=0.8)
    print(f"{name}: mean of all from {m.min():.3f} to {m.max():.3f}; group means from {min(y[v].mean(0).min() for v in who.values()):.3f} to {max(y[v].mean(0).max() for v in who.values()):.3f}; all inside the axes")
axes[1, 0].legend(frameon=False)
plt.tight_layout(); plt.show()
''',"onset-locked")
md("fig4b-onset-latency")
code('''
rows = []
for (cleaning, filt, stamp, trials), y in LOCKED.items():
    m = y.mean(0)
    row = {"cleaning": cleaning, "filter": filt, "O6": stamp, "O7": "all" if trials is None else "first 6"}
    n = []
    for r in "ab":
        t2, t3 = g.time_to_maximum(m[:, 1], r), g.time_to_maximum(m[:, 2], r)
        row[f"F2P ({r})"], row[f"P2P ({r})"] = t2, t3
        n.append((abs(t2 - 5) <= 1 + 1e-9) + (abs(t3 - 4) <= 1 + 1e-9))
    row["outcome"] = ["not", "partial", "reproduced"][max(n)]
    rows.append(row)
ONSET = pd.DataFrame(rows)
print("Seconds from onset to the maximum. Expected F2P 5 +/- 1, P2P 4 +/- 1")
print(ONSET.to_string(index=False))
verdicts(ONSET, 0)
m = LOCKED[MAIN4].mean(0)
for k in (1, 2):
    level = m[(T >= 10) & (T <= 40), k].mean()
    print(f"main, {g.SETS[k]}: mean from 10 to 40 s {level:.4f}; at onset {m[T == 0, k][0]:.4f}; seconds 1 to 8:", dict(zip(range(1, 9), np.round([m[np.isclose(T, v), k][0] for v in range(1, 9)], 3).tolist())),
          f"; highest value {m[(T > 0) & (T <= 40), k].max():.4f}")
''',"claim:fig4b-onset-latency")
md("fig4b-onset-latency:result")
md("fig4b-offset-decay")
code('''
rows = []
for (cleaning, filt, stamp, trials), y in LOCKED.items():
    m = y.mean(0)
    row = {"cleaning": cleaning, "filter": filt, "O6": stamp, "O7": "all" if trials is None else "first 6"}
    under, hit = [], []
    for r in "ab":
        (u2, l2, t2), (u3, l3, t3) = (g.time_to_return(m[:, k], r) for k in (1, 2))
        row.update({f"F2P low ({r})": l2, f"F2P back ({r})": t2, f"P2P low ({r})": l3, f"P2P back ({r})": t3})
        under.append(u2 and u3); hit.append(u2 and u3 and abs(t2 - 10) <= 1 + 1e-9 and abs(t3 - 5) <= 1 + 1e-9)
    row["undershoot in both"] = under[0], under[1]
    row["outcome"] = "reproduced" if any(hit) else "partial" if any(under) else "not"
    rows.append(row)
OFFSET = pd.DataFrame(rows)
print("Seconds from the stimulus end to the lowest point (low) and to the return to the initial level (back); NaN: no return within 20 s")
print("Expected return F2P 10 +/- 1, P2P 5 +/- 1. Initial level: (a) mean before onset, (b) value at onset")
print(OFFSET.to_string(index=False, float_format="%.1f"))
verdicts(OFFSET, 0)
m = LOCKED[MAIN4].mean(0)
for k in (1, 2):
    print(f"main, {g.SETS[k]}: before onset {m[(T >= -8) & (T <= 0), k].mean():.4f}, at onset {m[T == 0, k][0]:.4f}, at the end {m[np.isclose(T, 40), k][0]:.4f}, lowest after it {m[T > 40, k].min():.4f}; first return to (a) level after the end, not required to follow the lowest point:",
          next((round(float(v - 40), 1) for i, v in enumerate(T) if v > 40.2 and m[i, k] >= m[(T >= -8) & (T <= 0), k].mean() and m[i - 1, k] < m[(T >= -8) & (T <= 0), k].mean()), None), "s")
''',"claim:fig4b-offset-decay")
md("fig4b-offset-decay:result")
md("fig4b-p2p-faster")
code('''
table = ONSET[["cleaning", "filter", "O6", "O7"]].copy()
for r in "ab":
    table[f"rise faster ({r})"] = ONSET[f"P2P ({r})"] < ONSET[f"F2P ({r})"]
    table[f"return faster ({r})"] = OFFSET[f"P2P back ({r})"] < OFFSET[f"F2P back ({r})"]
n = table["rise faster (a)"].astype(int) + table["return faster (a)"]
table["outcome"] = n.map({0: "not", 1: "partial", 2: "reproduced"})
print("P2P shorter than F2P; judged on reading (a) of each claim above")
print(table.to_string(index=False))
verdicts(table, 0)
print("main:", {c: float(ONSET[c].iloc[0]) for c in ("F2P (a)", "P2P (a)")}, {c: float(OFFSET[c].iloc[0]) for c in ("F2P back (a)", "P2P back (a)")})
''',"claim:fig4b-p2p-faster")
md("fig4b-p2p-faster:result")
md("groups")
code('''
GROUPS = {"17 AD": who, "16 Mild AD": {**who, "AD": GROUP == "Mild AD"}}
PAIRS = [("Normal", "AD"), ("MCI", "AD"), ("Normal", "MCI")]
def counts(y, members, window):
    w = (T >= window[0] - 1e-9) & (T <= window[1] + 1e-9)
    return {(a, b): (g.ranksum_p(y[members[a]][:, w], y[members[b]][:, w]) < 0.05).sum(0) for a, b in PAIRS}      # per set
two = lambda a, b: "reproduced" if a and b else "partial" if a or b else "not"
rows = []
for (cleaning, filt, stamp, trials), y in LOCKED.items():
    if cleaning == "rejected_rv":
        continue
    for ad, members in GROUPS.items():
        for window in ((-8, 50), (0, 40)):
            c = counts(y, members, window)
            na, ma, nm = (c[p] for p in PAIRS)
            row = {"cleaning": cleaning, "filter": filt, "O6": stamp, "O7": "all" if trials is None else "first 6", "O8": ad, "window": window}
            for k, s in enumerate(g.SETS):
                row[s + " N-AD/MCI-AD/N-MCI"] = f"{na[k]}/{ma[k]}/{nm[k]}"
            ads, mcis = na + ma, ma + nm
            row["F2F-AD (a)"] = two(na[0] > nm[0], ma[0] > nm[0])
            row["F2F-AD (b)"] = two(ads[0] > ads[1], ads[0] > ads[2])
            pairs = [(ma[k] > na[k]) + (nm[k] > na[k]) for k in (1, 2)]
            row["MCI (a)"] = "reproduced" if min(pairs) == 2 else "partial" if max(pairs) == 2 or min(pairs) == 1 else "not"
            row["MCI (b)"] = two(mcis[1] > mcis[0], mcis[2] > mcis[0])
            rows.append(row)
SEP = pd.DataFrame(rows)
''',"groups-setup")
md("fig4b-f2f-separates-ad")
code('''
cols = [c for c in SEP if "/" in c]
base = ["cleaning", "filter", "O6", "O7", "O8"]
full = SEP[SEP.window == (-8, 50)].reset_index(drop=True)
print("Samples of 291 (0.2 s apart, -8 to 50 s) with rank-sum p < 0.05, for Normal-AD / MCI-AD / Normal-MCI")
print(full[full.O8 == "17 AD"][base + cols + ["F2F-AD (a)", "F2F-AD (b)"]].drop(columns="O8").to_string(index=False))
print("\\nmain, 0 to 40 s only:", SEP[SEP.window == (0, 40)][cols].iloc[0].to_dict())
print("main with 16 Mild AD:", full[full.O8 == "16 Mild AD"][cols].iloc[0].to_dict())
print("about 5% of samples (15) would be expected by chance in each comparison; neighbouring samples are not independent")
for r in "ab":
    print(f"\\nreading ({r})", end="")
    verdicts(full.rename(columns={f"F2F-AD ({r})": "outcome"}), 0)
''',"claim:fig4b-f2f-separates-ad")
md("fig4b-f2f-separates-ad:result")
md("fig4b-f2p-p2p-separate-mci")
code('''
print(full[full.O8 == "17 AD"][base + cols[1:] + ["MCI (a)", "MCI (b)"]].drop(columns="O8").to_string(index=False))
for r in "ab":
    print(f"\\nreading ({r})", end="")
    verdicts(full.rename(columns={f"MCI ({r})": "outcome"}), 0)
''',"claim:fig4b-f2p-p2p-separate-mci")
md("fig4b-f2p-p2p-separate-mci:result")
md("fig4b-group-order")
code('''
w = (T > 0) & (T <= 40)
rows = []
for (cleaning, filt, stamp, trials), y in LOCKED.items():
    v = y[:, w].mean(1)
    for ad, members in GROUPS.items():
        m = {n: v[members[n]].mean(0) for n in members}
        row = {"cleaning": cleaning, "filter": filt, "O6": stamp, "O7": "all" if trials is None else "first 6", "O8": ad}
        for k, s in enumerate(g.SETS):
            row[s + " N/MCI/AD"] = "/".join(f"{m[n][k]:.3f}" for n in ("Normal", "MCI", "AD"))
        lowest = [m["AD"][k] < min(m["Normal"][k], m["MCI"][k]) for k in range(3)]
        order = [m["AD"][k] < m["Normal"][k] < m["MCI"][k] for k in (1, 2)]
        row["outcome"] = "reproduced" if all(lowest) and m["MCI"][1] > m["Normal"][1] and m["MCI"][2] > m["Normal"][2] else "partial" if any(order) else "not"
        rows.append(row)
table = pd.DataFrame(rows)
print(table.to_string(index=False))
verdicts(table, 0)
v = LOCKED[MAIN4][:, w].mean(1)
print("\\nmain, rank-sum p of the participants' means:")
for a, b in PAIRS:
    print(f"  {a} and {b}:", {s: round(float(g.ranksum_p(v[who[a]], v[who[b]])[k]), 3) for k, s in enumerate(g.SETS)})
print("SD over participants within groups:", {n: np.round(v[k].std(0, ddof=1), 3).tolist() for n, k in who.items()})
''',"claim:fig4b-group-order")
md("fig4b-group-order:result")
md("summary")
PY
cat > $TMPDIR/w/dev.py <<'E'
import sys,re; sys.path.insert(0,sys.argv[1]); 
from cells import C
out=["import matplotlib; matplotlib.use('Agg')","import sys; sys.path.insert(0,'entries/lahijanian-2024')"]
for k,t,s in C:
    if k!='code': continue
    if t=='ANALYSE': s="import pickle\nkeep=[k for k,r in enumerate(recs) if r['s'] in g.INCLUDED]\nrecs=[recs[k] for k in keep]\nres=[o for o in pickle.load(open(sys.argv[1],'rb'))[0] if o['s'] in g.INCLUDED]"
    out.append(f"print('\\n=====',{t!r})\n"+s)
open(sys.argv[1]+'/dev_nb.py','w').write('\n'.join(out))
E
python3 $TMPDIR/w/dev.py $TMPDIR/w && time $TMPDIR/v/bin/python $TMPDIR/w/dev_nb.py $TMPDIR/w/O.pkl > $TMPDIR/w/dev.txt 2>&1; tail -5 $TMPDIR/w/dev.txt; wc $TMPDIR/w/dev.txt; date -u
```

```
real	0m31.693s
user	0m11.175s
sys	0m1.696s
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev_nb.py", line 259, in <module>
    "within rest range": n1, "above twice the mean": n2, "outcome": ["not", "partial", "reproduced"][(n1 > 0) + (n2 > 0)]})
                                                                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
TypeError: list indices must be integers or slices, not numpy.bool
  239  2585 18671 /tmp/claude-1001/w/dev.txt
Wed Dec 30 08:04:27 UTC 2026
```

**Agent**

A bug to fix carefully: adding two NumPy booleans gives a logical OR, not a count. I'm fixing every place that pattern occurs, and caching downloads for development runs only.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('cells.py').read()
for a,b in [
('[(n1 > 0) + (n2 > 0)]','[int(n1 > 0) + int(n2 > 0)]'),
('[(a > 1) + (b > 1)]','[int(a > 1) + int(b > 1)]'),
('n.append((abs(t2 - 5) <= 1 + 1e-9) + (abs(t3 - 4) <= 1 + 1e-9))','n.append(int(abs(t2 - 5) <= 1 + 1e-9) + int(abs(t3 - 4) <= 1 + 1e-9))'),
('sets.append((above == 6, neighbours == 10))','sets.append((int(above == 6), int(neighbours == 10)))'),
('[(ma[k] > na[k]) + (nm[k] > na[k]) for k in (1, 2)]','[int(ma[k] > na[k]) + int(nm[k] > na[k]) for k in (1, 2)]'),
]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open('cells.py','w').write(s)
d=open('dev.py').read()
d=d.replace('''out=["import matplotlib; matplotlib.use('Agg')","import sys; sys.path.insert(0,'entries/lahijanian-2024')"]''','''out=["""import matplotlib; matplotlib.use('Agg')
import sys,os,hashlib; sys.path.insert(0,'entries/lahijanian-2024')
import gamma40 as _g
_o=_g._open; _d=os.environ['TMPDIR']+'/w/cache/'; os.makedirs(_d,exist_ok=True)
def _c(r,tries=4):
    k=_d+hashlib.md5(repr((r if isinstance(r,str) else (r.full_url,r.data))).encode()).hexdigest()
    if not os.path.exists(k):
        b=_o(r); open(k,'wb').write(b)
    return open(k,'rb').read()
_g._open=_c"""]''')
open('dev.py','w').write(d)
E
cd - >/dev/null; python3 $TMPDIR/w/dev.py $TMPDIR/w && time $TMPDIR/v/bin/python $TMPDIR/w/dev_nb.py $TMPDIR/w/O.pkl > $TMPDIR/w/dev.txt 2>&1; tail -3 $TMPDIR/w/dev.txt; wc $TMPDIR/w/dev.txt; sed -n '1,135p' $TMPDIR/w/dev.txt | cut -c1-420
```

```
real	1m29.066s
user	1m27.473s
sys	0m1.839s
  MCI and AD: {'F2F': 0.151, 'F2P': 0.22, 'P2P': 0.132}
  Normal and MCI: {'F2F': 0.22, 'F2P': 0.093, 'P2P': 0.147}
SD over participants within groups: {'Normal': [0.037, 0.087, 0.052], 'MCI': [0.079, 0.114, 0.046], 'AD': [0.055, 0.105, 0.039]}
  1192  12617 115664 /tmp/claude-1001/w/dev.txt

===== None
read 35 recordings of ds005048 1.0.1 in 5 s

===== sanity
 sub       group  in_paper  seconds    Hz  trials  full_rests  sd_min  sd_max  ICs  rv_max      file_id
   1      Normal      True    350.0 250.0       6           5    1.44    2.71   17    0.32 f6beb74467a9
   2     Mild AD      True    350.0 250.0       6           5    0.46    1.23   15    0.47 b1fe568bddf1
   3      Normal      True    350.0 250.0       6           5    3.06    6.74   17    0.42 6ce2c94a70e1
   4     Mild AD      True    350.0 250.0       6           5    4.48   22.48   18    0.19 c2d61b552f8b
   5     Mild AD      True    350.0 250.0       6           5    5.41    9.75   17    0.24 4967fb64ae83
   6           -     False    350.0 250.0       6           5    6.15   14.75   18    0.23 b5e870a758ec
   7     Mild AD      True    350.0 250.0       6           5    3.01    6.28   18    0.53 89dfc4be1541
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '135,470p' $TMPDIR/w/dev.txt | grep -v "dB  \|rejected_rv .*dB" | cut -c1-330 | head -330
```

```
main reading: reproduced ; over the readings of the claims file: {'reproduced': 8}
main: difference 3.94 dB, 95% CI [2.78 5.1 ]; higher in the stimulus in 29 of 33; short sessions 4.25 (n=7), long 3.85 (n=26)
Stimulus: plotted from -72.9 to -1.8 dB, no point outside the axes
Rest: plotted from -68.3 to -2.9 dB, no point outside the axes

===== claim:fig1b-topography
   cleaning             ES  eight  other 11  (a)   (b)  of the eight in the top 8                        top 9    outcome
  deposited O2a O3a linear   2.80      1.67 True False                          7  O2 Fz P8 P4 O1 Pz F4 F3 Fp1 reproduced
  deposited O2a O3b linear   4.34      3.01 True False                          7  O2 P8 O1 P4 Fz Pz F3 F4 Fp1 reproduced
  deposited O2b O3a linear   3.83      2.28 True False                          7  O2 Fz P8 O1 P4 Pz F4 F3 Fp1 reproduced
  deposited O2b O3b linear   5.95      4.14 True False                          6   O2 P8 O1 Fz P4 Cz F4 Pz F3 reproduced
   rejected O2a O3a linear   2.77      1.72 True False                          6 O2 Fz O1 P4 P8 Pz F4 Fp1 Fp2 reproduced
   rejected O2a O3b linear   4.31      3.04 True False                          6 O2 P8 Fz P4 O1 Pz F4 Fp1 Fp2 reproduced
   rejected O2b O3a linear   3.80      2.37 True False                          6 O2 Fz O1 P4 P8 F4 Pz Fp2 Fp1 reproduced
   rejected O2b O3b linear   5.97      4.22 True False                          6 O2 P8 Fz P4 O1 Pz F4 Fp2 Fp1 reproduced
rejected_rv O2a O3a linear   2.67      1.65 True False                          6  O2 Fz P8 O1 P4 F4 Pz Fp1 F3 reproduced
rejected_rv O2a O3b linear   4.17      2.98 True False                          6  O2 P8 Fz P4 O1 Fp1 Pz F4 Cz reproduced
rejected_rv O2b O3a linear   3.69      2.28 True False                          6  O2 Fz P8 P4 O1 F4 Pz Fp1 F3 reproduced
rejected_rv O2b O3b linear   5.79      4.11 True False                          6  O2 P8 Fz O1 P4 F4 Pz Fp1 Cz reproduced

[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
F=$TMPDIR/w/dev.txt; grep -n "=====\|main reading\|^main\|^reading\|^short\|largest\|within a\|ten trials\|Normal and\|MCI and\|about 5" $F | sed -n '/claim:fig2c-only/,$p' | cut -c1-700; grep -n -A14 "claim:fig2c-only-40hz\|claim:fig2c-rest\|claim:fig2c-theta" $F | cut -c1-230
```

```
393:===== claim:fig2c-only-40hz
403:ratio of the 40 Hz difference to the largest elsewhere: {('deposited', 'a.i.w1'): (4.52, 1.36), ('deposited', 'a.ii.w1'): (5.03, 1.44), ('deposited', 'b.i.w1'): (2.79, 1.26), ('deposited', 'b.ii.w1'): (5.53, 2.05), ('deposited', 'a.i.w2'): (4.68, 2.22), ('rejected', 'a.i.w1'): (3.45, 0.38), ('rejected_rv', 'a.i.w1'): (3.73, 0.17)} (F2P, P2P)
405:main reading: partial ; over the readings of the claims file: {'partial': 3, 'reproduced': 2, 'not': 1}
410:===== claim:fig2c-rest-f2p-all-bins
420:main reading: reproduced ; over the readings of the claims file: {'reproduced': 6}
422:===== claim:fig2c-theta-alpha-peaks
433:main reading: reproduced ; over the readings of the claims file: {'reproduced': 5, 'partial': 1}
435:===== correlation-readings
502:===== claim:fig2d-er-f2p-correlation
504:main: r = 0.845, 95% CI 0.706 to 0.921, p = 6.3e-10
523:main reading: reproduced ; over the readings of the claims file: {'partial': 24, 'reproduced': 16}
525:===== claim:fig2d-er-p2p-correlation
527:main: r = 0.544, 95% CI 0.247 to 0.748, p = 1.1e-03
546:main reading: reproduced ; over the readings of the claims file: {'partial': 29, 'reproduced': 10, 'not': 1}
548:===== claim:fig2d-er-f2f-no-correlation
549:paper: r = 0.247, p = 0.1667. Judged on the main reading: r = 0.017, 95% CI -0.328 to 0.359, p = 0.923
552:main reading: reproduced ; over the readings of the claims file: {'reproduced': 80}
554:===== sources-setup
558:===== claim:fig3-sources-overlap-dmn
601:main reading: partial ; over the readings of the claims file: {'partial': 48}
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
F=$TMPDIR/w/dev.txt; p(){ awk -v a="===== $1" '$0==a{p=1;next} /^=====/{p=0} p' $F; }; p claim:fig4a-stimulus-above-rest-each-trial | grep -v rejected_rv; p claim:fig4a-f2p-highest-throughout; p claim:fig4a-no-cumulative-effect | grep -v rejected_rv; p claim:fig4b-onset-latency | grep -v rejected_rv; p claim:fig4b-offset-decay | grep -v rejected_rv
```

```
(a) trials above the mean of all rests, of 6; (b) trial and neighbouring-rest pairs with the trial higher, of 10
   cleaning  filter     O6  F2F (a) of 6  F2F (b) of 10  F2P (a) of 6  F2P (b) of 10  P2P (a) of 6  P2P (b) of 10    outcome
  deposited  a.i.w1    end             5              8             6             10             6             10 reproduced
  deposited  a.i.w1 centre             6              9             6             10             6             10 reproduced
  deposited a.ii.w1    end             6             10             6             10             6             10 reproduced
  deposited a.ii.w1 centre             6              9             6             10             6             10 reproduced
  deposited  b.i.w1    end             6              8             6             10             6             10 reproduced
  deposited  b.i.w1 centre             6              9             6             10             6             10 reproduced
  deposited b.ii.w1    end             6              9             6             10             6             10 reproduced
  deposited b.ii.w1 centre             6             10             6             10             6             10 reproduced
  deposited  a.i.w2    end             6             10             6             10             6             10 reproduced
  deposited  a.i.w2 centre             6             10             6             10             6             10 reproduced
   rejected  a.i.w1    end             4              8             6             10             4              8    partial
   rejected  a.i.w1 centre             4              8             6             10             4              7    partial
   rejected a.ii.w1    end             5              9             6             10             6              9 reproduced
   rejected a.ii.w1 centre             5              9             6             10             5              8    partial
   rejected 
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
F=$TMPDIR/w/dev.txt; p(){ awk -v a="===== $1" '$0==a{p=1;next} /^=====/{p=0} p' $F; }; p claim:fig4b-p2p-faster | grep -v rejected_rv; p claim:fig4b-f2f-separates-ad; p claim:fig4b-f2p-p2p-separate-mci; p claim:fig4b-group-order | grep -v rejected_rv; p sources-setup; p claim:fig3-sources-overlap-dmn | cut -c1-200| head -45 ; p claim:fig3-majority-parietal | grep -v rejected_rv
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b576640f-6719-4d61-8a90-5c3aafab39e8/tool-results/bj9tjd2kb.txt

Preview (first 2KB):
P2P shorter than F2P; judged on reading (a) of each claim above
   cleaning  filter     O6      O7  rise faster (a)  return faster (a)  rise faster (b)  return faster (b)    outcome
  deposited  a.i.w1    end     all             True              False            False              False    partial
  deposited  a.i.w1    end first 6             True              False             True              False    partial
  deposited  a.i.w1 centre     all             True              False            False              False    partial
  deposited  a.i.w1 centre first 6             True              False             True              False    partial
  deposited a.ii.w1    end     all             True              False            False              False    partial
  deposited a.ii.w1    end first 6             True               True            False              False reproduced
  deposited a.ii.w1 centre     all             True              False            False              False    partial
  deposited a.ii.w1 centre first 6             True               True            False               True reproduced
  deposited  b.i.w1    end     all            False              False            False              False        not
  deposited  b.i.w1    end first 6            False              False            False              False        not
  deposited  b.i.w1 centre     all            False              False            False              False        not
  deposited  b.i.w1 centre first 6            False              False            False              False        not
  deposited b.ii.w1    end     all             True              False            False              False    partial
  deposited b.ii.w1    end first 6             True 
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
F=$TMPDIR/w/dev.txt; p(){ awk -v a="===== $1" '$0==a{p=1;next} /^=====/{p=0} p' $F; }; p claim:fig4b-f2f-separates-ad | sed -n 1,14p;  p claim:fig4b-f2p-p2p-separate-mci | sed -n 1,12p; p claim:fig4b-group-order | sed -n 1,24p; p sources-setup; p claim:fig3-sources-overlap-dmn | grep "rejected \|six\|range" | cut -c1-230; p claim:fig3-majority-parietal | grep "rejected \|ICs kept"; p onset-locked; p claim:fig4b-p2p-faster | sed -n 1,24p | tail -8
```

```
Samples of 291 (0.2 s apart, -8 to 50 s) with rank-sum p < 0.05, for Normal-AD / MCI-AD / Normal-MCI
 cleaning  filter     O6      O7 F2F N-AD/MCI-AD/N-MCI F2P N-AD/MCI-AD/N-MCI P2P N-AD/MCI-AD/N-MCI F2F-AD (a) F2F-AD (b)
deposited  a.i.w1    end     all               1/42/21               35/1/55               5/54/10    partial    partial
deposited  a.i.w1    end first 6               1/51/24               24/4/47               3/40/11    partial reproduced
deposited  a.i.w1 centre     all               1/42/21               35/1/56               5/54/10    partial    partial
deposited  a.i.w1 centre first 6               1/51/24               26/4/46               3/40/11    partial reproduced
deposited a.ii.w1    end     all               3/41/23              39/13/49               2/43/16    partial        not
deposited a.ii.w1    end first 6               6/47/17              25/17/31                4/35/7    partial reproduced
deposited a.ii.w1 centre     all               3/43/23              39/13/47               2/43/16    partial    partial
deposited a.ii.w1 centre first 6               7/50/19              25/17/28                4/35/6    partial reproduced
deposited  b.i.w1    end     all                0/18/1               38/0/92                0/29/1    partial        not
deposited  b.i.w1    end first 6               1/33/10               22/2/61                0/32/1    partial reproduced
deposited  b.i.w1 centre     all                0/18/1               35/0/92                0/29/1    partial        not
deposited  b.i.w1 centre first 6               3/33/10               21/2/58                0/32/1    partial reproduced
 cleaning  filter     O6      O7 F2P N-AD/MCI-AD/N-MCI P2P N-AD/MCI-AD/N-MCI MCI (a)    MCI (b)
deposited  a.i.w1    end     all               35/1/55               5/54/10 partial    partial
deposited  a.i.w1    end first 6               24/4/47               3/40/11 partial        not
deposited  a.i.w1 centre     all      
[... 75 more lines not kept]
```

**Agent**

All 27 claims can be tested: 18 reproduced, 7 partially and 2 not. Now I'm writing the notebook text, the entry files and the attempt record.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text.py <<'PY'
import yaml
M={}
claims={c['id']:c for c in yaml.safe_load(open('claims/lahijanian-2024.yaml'))['claims']}
def claim(cid, extra=""):
    c=claims[cid]; M[cid]=f"### {cid}\n\n**Claim.** {c['statement']}\n\nSource: {c['source']}." + (f"\n\n{extra}" if extra else "")
STATUS={'fig1c-es-variability':1}
rows="\n".join(f"| {c} | {'with inputs' if v.get('data')=='with_inputs' else 'dataset'} | tested |" for c,v in claims.items())
M['header']=f'''# Reproducing Lahijanian et al. (2024) from OpenNeuro ds005048

**Paper.** Lahijanian M, Aghajan H, Vahabi Z (2024). Auditory gamma-band entrainment enhances default
mode network connectivity in dementia patients. *Scientific Reports* 14, 13153.
[doi:10.1038/s41598-024-63727-z](https://doi.org/10.1038/s41598-024-63727-z). The claims file was
written from the full text in PubMed Central (PMC11161471) and the supplement.

**Dataset.** [OPENNEURO:ds005048](https://openneuro.org/datasets/ds005048/versions/1.0.1), snapshot
1.0.1, doi:10.18112/openneuro.ds005048.v1.0.1. The paper cites 1.0.0. The two snapshots hold the
same files with the same checksums, apart from `CHANGES` and `dataset_description.json` (shown
below), so every result here is also a result on 1.0.0. 1.0.1 is pinned because it is the
snapshot this attempt was asked to read and the newest one, and nothing the analysis uses differs.
The data check prints the start of the checksum of each recording read.

**What it holds.** One preprocessed EEG recording for each of the 35 participants (19 channels,
250 Hz), with the ICA decomposition, the fitted dipoles and the event times. The 33 participants of
the paper are P1 to P35 without P6 and P13 (Methods, Participants).

**Outside inputs.** The head model the files name (`standard_vol.mat`, DIPFIT), the AAL atlas and the
Yeo 7-network map (FieldTrip's copies), each from a repository at a fixed commit, given in
`gamma40.py`. The atlases are used by the two Figure 3 claims, and the head model by the `rejected`
cleaning described below. No random numbers are drawn anywhere.

| Claim | Data | Status |
|---|---|---|
{rows}'''
M['check']='''## Data check

Each check of the description against the values is stated under its output.'''
M['findings_intro']='''The counts, groups, ages, sampling rate, channels, session types and average reference agree with
the paper and the sidecars. The `.set` files count samples from 1 and `events.tsv` gives seconds, so a
difference of one sample is expected. No recording is deposited twice.

Averaged over recordings, 40 Hz power at Fz follows the stimulus labels best with no shift, so the
events and the signals share a clock for the group. For one recording this needs a response to the
stimulus: the best shift is within 3 s of zero in 19 of 35, and for the 16 listed the clock is not
established by this check. The paper reports that not every participant responds.

Only 5 s are recorded after the last trial, so reading (b) of O5 (a 20 s rest after the last trial)
does not exist in these data and equals reading (a).

The next cells show the problems found. Each loads what it needs and can be run alone.'''
M['method']='''## Analysis of every participant

The method is that of the claims file (M1 to M8), with its readings (O1 to O10); `gamma40.py` cites
the source of each parameter.

**Which signals.** The deposited recordings are already preprocessed, so they are used as deposited,
as O1 of the claims file says, and only the final normalisation is added. They still hold every IC,
though, while the Methods end with "rejecting bad dipoles (sources) for further cleaning the data".
Every claim is therefore also computed after that step (`rejected`: ICs kept with residual variance below
15% and a dipole inside the brain). `rejected_rv`, residual variance alone, is a variant of this
entry and does not count among the readings.

**Main reading.** Where readings give different outcomes, the claims file says to adopt the one it
favours, or the first. That is: deposited signals; spectra of 20 s segments, ES per trial then
averaged, linear power (O2 a, O3 a); a Butterworth design of order 2, applied once forward, 0.5 Hz on
both sides (O4 a.i, w1); rests between trials (O5 a); windows stamped at their end (O6 a); all trials
of a session in Figure 4b (O7 a); Mild and Moderate AD together (O8 a). This choice was made before
the outcomes were compared. Each claim's first row is the main reading.

The filter names are O4's: a or b for the order, i or ii for one or two passes, w1 for 0.5 Hz and w2
for 0.25 Hz on each side. The spectrum over 89 centre frequencies was run for every filter on the
deposited signals, and with the main filter for the other cleanings.'''
M['plv']='''## Phase locking at 40 Hz

The table gives the four Figure 2b claims' numbers under every reading. With the deposited signals and
the narrower passband (w2, 0.25 Hz on each side) the statistics come close to the printed ones for the
rest to stimulus tests of F2P and P2P.'''
M['er']='''## Entrainment response and phase locking

ER is ES in the stimulus minus ES at rest, at Fz (M4). The table serves the three Figure 2d claims.'''
M['sources']='''## Sources

The dipoles and ICs are the deposited ones, so no ICA or dipole fit is repeated. ER per IC uses the
IC's activity (Methods, Source localization). The IC selection (O9), the 20 mm kernel, the AAL regions
and the Yeo default network (O10) are choices of the claims file, as the paper gives none. The main
reading takes, in each participant, the IC with the highest ER among those that pass the dipole rule,
as the Methods list the rejection of bad dipoles. "Cortex" is every AAL region but the hippocampus, amygdala,
deep nuclei and cerebellum. Lobes follow the hundreds of the AAL codes.'''
M['course']='''## Phase locking over time

PLV in 2 s windows every 0.2 s. The next claims average it over the first six trials and the five
rests between them (O7).'''
M['onset']='''## Around the stimulus

Onset-locked time courses, averaged over each participant's trials and then over participants.'''
M['groups']='''## Diagnostic groups

Rank-sum tests at each of the 291 time samples from -8 to 50 s, p < 0.05 without correction (M8).
The method follows MATLAB's `ranksum` (exact for Normal against MCI, otherwise the normal
approximation), as the paper worked in MATLAB; this is a standard choice.'''
R={}
def res(cid,t): R[cid]=t; M[cid+":result"]="**Result: "+t
for c in claims: claim(c)
A=" This is the main reading; the outcome rests on it as an assumption."
res('fig1a-psd-peak-40hz','reproduced.** Power at 40 Hz is 3.94 dB higher in the stimulus (95% CI 2.78 to 5.10, t(32) = 6.91, p = 7.9e-08). The mean stimulus spectrum has its maximum between 38 and 42 Hz at 40 Hz and the rest spectrum does not (39.45 Hz). All eight readings agree.')
res('fig1b-topography','reproduced.** The eight named channels have a mean ES of 2.80 against 1.67 for the other eleven, so reading (a) holds, under every reading of the method. Reading (b) does not: P8 ranks third and P3 is not among the top nine. The claims file notes that P8 is also high in the published map.')
res('discussion-temporal-lower','reproduced.** T7 and T8 have a mean ES of 0.78, and T7, T8, P7 and P8 of 1.67, below the frontal (2.74), parietal (2.55) and occipital (3.28) means. Every reading agrees.')
res('fig1c-es-fz-stimulus-vs-rest','reproduced.** ES at Fz is 3.27 in the stimulus and 0.01 at rest, t(32) = 6.39, p = 3.5e-07 (paper 6.95 and 7.2e-08). It is higher in 29 of 33 participants, and every reading gives p < 0.05.')
res('fig1c-es-variability','reproduced, resting on an assumption.** Stimulus ES at Fz runs from -0.28 to 8.27 (mean 3.27, SD 2.82). Seven participants lie within the range of the rest values and six are above twice the mean. When ES is taken from the PSD averaged over trials (O3 b), nobody exceeds twice the mean except under one dB variant, and the claim holds only in part. ES per trial, the first reading, is adopted: the Methods say ES "was calculated for each trial".')
res('fig2b-rest-f2p-highest','reproduced.** At rest F2P has a PLV of 0.491, above P2P (0.343, t(32) = 6.44, p = 3.0e-07) and F2F (0.292, t(32) = 7.41, p = 2.0e-08). All ten readings agree.')
res('fig2b-f2p-increase','reproduced.** F2P PLV rises by 0.068 from 0.491, t(32) = 4.35, p = 1.3e-04 (paper 4.90 and 2.7e-05). All ten readings give p < 0.001.')
res('fig2b-p2p-increase','not reproduced, resting on an assumption.** With the main reading P2P PLV rises by 0.0098 with t(32) = 1.97, p = 0.057, just short of the threshold (paper 3.53 and 0.0013). The outcome depends on what the paper leaves open. With the deposited signals, three of five filters give a significant rise, and the passband of 0.25 Hz on each side gives t(32) = 3.42, p = 0.0017, close to the paper. After the rejection of bad dipoles no filter does (largest t 1.57). The rise is positive under all ten readings.')
res('fig2b-f2f-no-increase','reproduced.** F2F PLV changes by 0.0006 (95% CI -0.0078 to 0.0090), t(32) = 0.14, p = 0.89. No variant finds a significant change; the smallest p is 0.226.')
res('fig2c-order-of-enhancement','reproduced, resting on an assumption.** The mean rise is 0.0680 for F2P, 0.0098 for P2P and 0.0006 for F2F. The order holds in nine of ten readings. In the tenth, and in three rows of the variant that rejects by residual variance alone, F2F is slightly above P2P.')
res('fig2c-only-40hz','partially reproduced, resting on an assumption.** The rise at 40 Hz is the largest of the spectrum for F2P (0.0680, 4.5 times the largest elsewhere) and P2P (0.0098), but for P2P it is only 1.36 times the largest elsewhere (0.0072 at 7 Hz), below the factor of two. Two filters (two passes with the lower order, and the narrower band) meet both parts. After dipole rejection the P2P rise at 40 Hz is not the largest.')
res('fig2c-rest-f2p-all-bins','reproduced.** At rest F2P is above both other sets at all 89 centre frequencies, by at least 0.135 in the main reading, and in every reading run.')
res('fig2c-theta-alpha-peaks','reproduced, resting on an assumption.** The PLV peaks at 6 Hz for F2P, 8.5 Hz for P2P, and 8 Hz (stimulus) and 9 Hz (rest) for F2F. The F2F peak in the stimulus sits on the 8 Hz edge that both bands accept. All five filters agree on the deposited signals; after dipole rejection the F2F peak is near 27 Hz and four of six peaks are in band.')
res('fig2d-er-f2p-correlation','reproduced, resting on an assumption.** r = 0.845 (95% CI 0.706 to 0.921, p = 6.3e-10), within 0.0894 of 0.894. With ES from the trial-averaged PSD (O3 b) r is lower, 0.565 to 0.768 over the readings with linear power, and the claim holds only in part. With the narrower passband r is 0.893.')
res('fig2d-er-p2p-correlation','reproduced, resting on an assumption.** r = 0.544 (95% CI 0.247 to 0.748, p = 1.1e-03), just within 0.0595 of 0.595. Ten of 40 readings are within tolerance, 29 are positive and significant but outside it, and one is not significant (p = 0.075).')
res('fig2d-er-f2f-no-correlation','reproduced.** r = 0.017 (95% CI -0.328 to 0.359, p = 0.92). None of the 119 variants is significant.')
res('fig3-sources-overlap-dmn','partially reproduced, resting on assumptions.** The density of the most responsive sources in the six named regions is 1.63 times that in the rest of the cortex, highest in the precuneus (2.45 times the cortical mean) and lowest in the superior frontal region (0.28). Inside the default network map it is 0.75 of that in the other networks. Both parts have the same direction in all 72 rows. The named parietal regions agree with the paper; the overlap with the default network as a whole does not. The IC selection, the atlas and the network map are choices of the claims file.')
res('fig3-majority-parietal','reproduced, resting on assumptions.** Of the 33 selected ICs, 12 (36%) have their nearest region in the parietal lobe, more than in any other lobe (occipital 5). That is reading (b); the share is never above half (at most 0.39), so reading (a) fails. A third of the 48 readings, most of them with every IC of ER 1 or more or with no dipole rejection, put more in the frontal lobe.')
res('fig4a-stimulus-above-rest-each-trial','reproduced, resting on an assumption.** All six trials are above the mean of the rests, and above each neighbouring rest, for F2P (0.669 to 0.684 against 0.610 to 0.631) and P2P (0.542 to 0.560 against 0.533 to 0.543). The margin for P2P is small. In three readings after dipole rejection it fails for P2P.')
res('fig4a-f2p-highest-throughout','reproduced, resting on an assumption.** F2P is above both other sets in all 1701 windows from the first onset to the end of the sixth trial, by at least 0.014. Under four of the ten readings it is not in 1 to 21 windows (at least 98.8% remain).')
res('fig4a-no-cumulative-effect','reproduced, resting on an assumption.** The slope per trial is -0.0007 for F2F, -0.0023 for F2P and -0.0016 for P2P, none significant (p = 0.57, 0.11, 0.18). No reading finds a rise; the significant slopes that occur are declines, as for F2P over the ten trials of the long sessions (-0.0030, p = 0.0024). The slope test is the claims file\'s, as the paper names none.')
res('fig4b-onset-latency','not reproduced, resting on an assumption.** PLV rises after onset, but with all trials the first maximum at the stimulus level is at 2.8 s for F2P and 2.6 s for P2P, and the highest value at 6.2 s and 15.4 s. None is within 1 s of 5 s and 4 s. The times are fragile: over the 40 readings nine have both within tolerance under (a) or (b), among them the first six trials with the main filter (5.4 and 3.2 s).')
res('fig4b-offset-decay','partially reproduced.** Both sets fall below their initial level after the stimulus. By the criterion F2P is back 6.6 s and P2P 14.6 s after the end (paper 10 and 5 s). P2P first comes back to its level at 3.6 s and then dips again to its lowest point at 13.2 s, which is why its return is late. All 40 readings give an undershoot in both sets and none gives both times.')
res('fig4b-p2p-faster','partially reproduced, resting on an assumption.** P2P reaches its maximum 0.2 s, one step of the windows, before F2P (2.6 against 2.8 s) but returns later (14.6 against 6.6 s). Over the readings the outcome goes from reproduced (8) to not reproduced (18), so these data do not settle which set is faster.')
res('fig4b-f2f-separates-ad','partially reproduced, resting on assumptions.** In F2F, MCI and AD differ at 42 samples, Normal and MCI at 21, and Normal and AD at 1, so (a) half holds: AD separates from MCI but not from Normal. Between sets (b), the two AD pairs have 43 samples in F2F against 36 in F2P and 59 in P2P, which is also half. The readings differ widely, and the count for Normal against AD is below the 15 expected by chance.')
res('fig4b-f2p-p2p-separate-mci','partially reproduced, resting on assumptions.** In P2P both MCI pairs have more significant samples (54 and 10) than Normal against AD (5). In F2P Normal and MCI differ at 55 samples, but MCI and AD at 1 and Normal and AD at 35. Reading (a) holds in one of the two sets. In (b) the MCI pairs total 56 in F2P and 64 in P2P against 63 in F2F, so it holds for P2P alone.')
res('fig4b-group-order','partially reproduced, resting on an assumption.** MCI has the highest mean PLV in all three sets. AD is the lowest in F2F (0.505 against 0.511 for Normal) and P2P (0.540 against 0.546), but not in F2P, where it is above Normal (0.669 against 0.638). No pair of groups differs significantly (smallest p 0.093), and the differences between AD and Normal are well below the spread within groups.')
OUT={c:('reproduced' if t.startswith('reproduced') else 'partially_reproduced' if t.startswith('part') else 'not_reproduced') for c,t in R.items()}
ASSUMED={c:'assumption' in t.split('**')[0] for c,t in R.items()}
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
nice={'reproduced':'Reproduced','partially_reproduced':'Partially reproduced','not_reproduced':'Not reproduced'}
tab="\n".join(f"| {c} | {nice[OUT[c]]} | {'yes' if ASSUMED[c] else 'no'} |" for c in claims)
from collections import Counter
cnt=Counter(OUT.values())
M['summary']=f'''## Summary

| Claim | Outcome | Rests on an assumption |
|---|---|---|
{tab}

{cnt['reproduced']} claims are reproduced, {cnt['partially_reproduced']} in part and {cnt['not_reproduced']} not. {SENT}

**What holds.** The 40 Hz response, its place on the scalp, and the rise of 40 Hz phase locking between
frontal and parietal sites hold under every reading. The rise among parietal sites, the timing within
trials and the differences between groups depend on details the paper leaves open.

**Differences from the paper's method.**

- The deposited signals still contain the ICs the Methods say were rejected. The main analysis uses
  them as deposited; the rejection is a second reading.
- The passband is read as 0.5 Hz on both sides of the centre (Methods). The Results and the Figure 2c
  legend speak of bins 0.5 Hz wide. That narrower band, on the deposited signals, gives statistics
  close to the printed ones for F2P (t = 4.70 against 4.90) and P2P (3.42 against 3.53), and the same
  correlations within 0.02 (0.893, 0.614 and 0.235 against 0.894, 0.595 and 0.247). This suggests, and
  does not prove, that the paper used it. It would make the P2P rise reproduced.
- The spectrum estimator, the trials and the maximum of Figure 4b, the selection of ICs and the
  atlases are not given in the paper.

**About the dataset.** The files are complete for these claims, and the recordings, events, groups and
channels agree with the paper. The README says bad dipoles were rejected, but all ICs are still in the
signals. The ASR cutoff differs between participants (3 to 10), and four recordings have a 70 Hz low-pass in
their history. One `.set` file carries a group label that `participants.tsv` leaves blank. The minute
of rest before the task and the raw recordings are not deposited. The channel files give no units.'''
PY
cat > $TMPDIR/w/build.py <<'E'
import sys,os; W=os.environ['TMPDIR']+'/w'; sys.path.insert(0,W)
import nbformat as nbf, re
from cells import C; from text import M
nb=nbf.v4.new_notebook(); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}}
for i,(k,t,s) in enumerate(C):
    if k=='code':
        c=nbf.v4.new_code_cell(s)
        if t and t not in('ANALYSE',): c.metadata['tags']=[t]
    else: c=nbf.v4.new_markdown_cell(M[t])
    c['id']=f"c{i:03d}"; nb.cells.append(c)
nbf.write(nb,'entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb')
E
cat > entries/lahijanian-2024/requirements.in <<'E'
h5py
matplotlib
nibabel
numpy
pandas
scipy
E
cat > entries/lahijanian-2024/entry.yaml <<'E'
schema_version: 1
name: lahijanian-2024
type: reproduction
title: 40 Hz auditory entrainment and frontoparietal phase locking in dementia (Lahijanian et al. 2024)
description: Tests the findings of Lahijanian, Aghajan and Vahabi (2024) on OpenNeuro ds005048, the
  preprocessed EEG of 35 elderly participants listening to a 40 Hz sound in trials of 40 s. It computes the
  entrainment score, the 40 Hz phase locking between frontal and parietal bipolar sites, its time
  course and group differences, and the place of the entrained sources, under each reading of the
  method details the paper leaves open.
license: Apache-2.0
notebooks:
- path: reproduce_lahijanian_2024.ipynb
  title: Reproducing Lahijanian et al. (2024) from OpenNeuro ds005048
  runtime_minutes: 7
helpers:
- gamma40.py
related:
- id: openneuro:ds005048/1.0.1
  relation: uses_data
- id: doi:10.1038/s41598-024-63727-z
  relation: reproduces
E
python3 -c "import nbformat,yaml" && python3 $TMPDIR/w/build.py && python3 tools/entry.py lock entries/lahijanian-2024 2>&1 | tail -3 && python3 tools/entry.py check entries/lahijanian-2024 2>&1 | tail; date -u; time python3 tools/entry.py run entries/lahijanian-2024 2>&1 | tail -8; date -u
```

```
wrote lahijanian-2024/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Wed Dec 30 08:07:49 UTC 2026
Installed kernelspec registry-lahijanian-2024 in executed/lahijanian-2024/.venv/share/jupyter/kernels/registry-lahijanian-2024
pass  reproduce_lahijanian_2024.ipynb  (318 s)

real	5m22.399s
user	13m31.745s
sys	0m26.192s
Wed Dec 30 08:13:11 UTC 2026
```

**Agent**

The clean run passed in 5.3 minutes. Now I'll check the executed outputs against my conclusions and look at the figures.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ex.py <<'E'
import nbformat,base64,os,sys
nb=nbformat.read('executed/lahijanian-2024/reproduce_lahijanian_2024.ipynb',4); W=os.environ['TMPDIR']+'/w'; k=0
o=open(W+'/ex.txt','w')
for c in nb.cells:
    if c.cell_type!='code': continue
    o.write(f"\n===== {c.metadata.get('tags',[None])[0]}\n")
    for q in c.outputs:
        if q.output_type=='stream':
            if q.name=='stderr': print('STDERR',c.metadata.get('tags'),q.text[:300])
            o.write(q.text)
        elif 'image/png' in q.get('data',{}):
            open(f'{W}/fig{k}.png','wb').write(base64.b64decode(q.data['image/png'])); k+=1
        elif q.output_type=='error': print('ERR',q.ename)
print(k,'figs')
E
$TMPDIR/v/bin/python -c "import nbformat" 2>/dev/null; python3 $TMPDIR/w/ex.py
diff <(grep -v "^read\|MAIN\|min$" $TMPDIR/w/dev.txt) $TMPDIR/w/ex.txt | head -20
$TMPDIR/v/bin/python - <<'E'
import os
import matplotlib.image as m, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as p
W=os.environ['TMPDIR']+'/w/'
ims=[m.imread(W+f'fig{i}.png') for i in range(5)]
w=max(i.shape[1] for i in ims)
im=np.concatenate([np.pad(i[...,:3],((0,8),(0,w-i.shape[1]),(0,0)),constant_values=1) for i in ims]); m.imsave(W+'all.png',im)
E
awk '/claim:fig3-majority/{p=1} p' $TMPDIR/w/ex.txt | grep " not$" | cut -c1-40
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/all.png"
}
```

```
5 figs
2a3
> read 35 recordings of ds005048 1.0.1 in 5 s
105c106,107
< ===== ANALYSE
---
> ===== None
> 33 participants in 3.3 min
1006a1009
> reading (a)
1008a1012
> reading (b)
1053a1058
> reading (a)
1055a1061
> reading (b)
   rejected O2a O3b linear  c  199      
   rejected O2b O3b linear  c  224      
rejected_rv O2a O3b linear  c  244      
rejected_rv O2b O3b linear  c  271      
[... 156 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/lp.py <<'E'
import sys,pickle,numpy as np,os; sys.path.insert(0,'entries/lahijanian-2024')
from scipy import signal
R=pickle.load(open(os.environ['TMPDIR']+'/w/R.pkl','rb'))
v=[]
for r in R:
    f,p=signal.welch(r['x'].astype(float),250,nperseg=1000); p=10*np.log10(p.mean(0)); v.append([p[(f>=a)&(f<=b)].mean() for a,b in((41,44),(47,49),(60,100))])
v=np.array(v); print((v[:,0]-v[:,1]).min(),(v[:,0]-v[:,1]).max(),(v[:,0]-v[:,2]).min())
E
$TMPDIR/v/bin/python $TMPDIR/w/lp.py
awk '/claim:fig3-majority/{p=1} /course-setup/{p=0} p' $TMPDIR/w/ex.txt | head -1
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/cells.py'; s=open(p).read()
a='''code(\'\'\'
import gamma40 as g
new, old = g.listing("1.0.1")'''
assert s.count(a)==1
s=s.replace(a,'''code(\'\'\'
import json
import gamma40 as g, numpy as np
from scipy import signal
files = g.listing()
print("filters in the eeg.json files:", {json.loads(g.read(files, g.eeg_path(s, "eeg.json")))["SoftwareFilters"]["FilterDescription"]["Description"] for s in (1, 20, 35)})
drop = {}
for r in g.load_all(files):
    f, p = signal.welch(r["x"], g.FS, nperseg=1000)
    db = 10 * np.log10(p.mean(0))
    drop[r["s"]] = db[(f >= 41) & (f <= 44)].mean() - db[(f >= 47) & (f <= 49)].mean()
print("fall in power from 41-44 Hz to 47-49 Hz (dB):", {s: round(float(v)) for s, v in drop.items()})
print(f"smallest {min(drop.values()):.1f}, largest {max(drop.values()):.1f}")
\'\'\',"finding-lowpass-45hz")
'''+a)
b='axes[1, 0].legend(frameon=False)'
assert s.count(b)==1
s=s.replace(b,'axes[1, 0].legend(frameon=False, ncol=3, loc="upper left", bbox_to_anchor=(0, -0.22))')
c='print("largest parietal share under any row:", LOBE.parietal.max().round(2))'
assert s.count(c)==1
s=s.replace(c,c+'''
fails = LOBE[(LOBE.outcome == "not") & (LOBE.cleaning != "rejected_rv")]
print("readings where another lobe has more, by ICs kept and selection rule:", fails.groupby(["ICs kept", "O9"]).size().to_dict())''')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/w/text.py'; s=open(p).read()
s=s.replace('''difference of one sample is expected. No recording''','''difference of one sample is expected. No recording''')
o='and four recordings have a 70 Hz low-pass in\ntheir history.'
assert o in s
s=s.replace(o,'and all signals are\nlow-passed near 45 Hz, which the sidecars do not say.')
open(p,'w').write(s)
d=os.environ['TMPDIR']+'/w/'
E
python3 $TMPDIR/w/build.py; (python3 tools/entry.py run entries/lahijanian-2024 > $TMPDIR/w/run.log 2>&1 &) ; 
cat > entries/lahijanian-2024/README.md.tmp <<'E'
E
rm entries/lahijanian-2024/README.md.tmp; date -u
```

```
27.316120642937186 41.169427798302905 46.64750689282003
===== claim:fig3-majority-parietal
Wed Dec 30 08:13:43 UTC 2026
```

**Agent**

While that runs, I'll write the attempt record and the README.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/record.py <<'E'
import os,sys,yaml,textwrap; W=os.environ['TMPDIR']+'/w'; sys.path.insert(0,W)
from text import OUT,ASSUMED,R,claims,SENT,nice,cnt
NB='reproduce_lahijanian_2024.ipynb'
PASS="Passband. The Methods give a filter \"with a bandwidth of 0.5 Hz (on both sides) of the type of a second-order Butterworth filter\"; the Results and the Figure 2c legend give bins of 0.5 Hz width. Assumed is 0.5 Hz on each side, a design of order 2 run once forward (O4 a.i, w1), because the Methods come first and speak of a near-linear phase response."
DEP="Signals. The Methods end the preprocessing with \"rejecting bad dipoles (sources) for further cleaning the data\", but the deposited signals still hold every IC. Assumed is that they are used as deposited (O1 of the claims file); the rejection (residual variance below 15%, dipole inside the brain) is run as the other reading."
PAR="Filter order, direction and passband, and the rejection of bad dipoles, are not settled by the paper. All readings were run and agree."
ESD="The spectrum estimator is not given in the paper. 20 s segments (O2 a) and whole intervals (O2 b) with a Hann taper, linear power, were run, with dB as a variant."
ESA="ES per participant. The Methods say both that ES is \"calculated independently for each participant\" and that it \"was calculated for each trial\". Assumed is ES per trial, then averaged (O3 a), from 20 s segments (O2 a)."
O7="Trials. The Figure 4b legend says \"the average of all trials\"; assumed is every trial of each session (O7 a), with the first six trials as the other reading. Window times are the window's end (O6 a)."
O8="Groups. Mild and Moderate AD are taken together (17), as Figure 4 has three groups (O8 a)."
RS="The rank-sum test uses the exact method for Normal against MCI and the normal approximation otherwise, as MATLAB's ranksum does (a standard choice)."
SRC="The number of most responsive ICs, the density kernel, the atlas and the default network map are not in the paper. Assumed are the choices of the claims file (O9, O10), with the IC of highest ER per participant (O9 a) among those passing the dipole rule, a 20 mm Gaussian, the AAL atlas and the Yeo 7-network map."
SRC2="The deposited ICs and dipoles are used; ICA and dipole fitting were not repeated."
D={
'fig1a-psd-peak-40hz':[ESD,"The paper reports no test for this increase; the claims file applies the paper's paired t-test to power in dB."],
'fig1b-topography':[ESD],'discussion-temporal-lower':[ESD],'fig1c-es-fz-stimulus-vs-rest':[ESD],
'fig1c-es-variability':[ESA],
'fig2b-rest-f2p-highest':[PAR],'fig2b-f2p-increase':[PAR],
'fig2b-p2p-increase':[PASS,DEP],'fig2b-f2f-no-increase':[PAR],
'fig2c-order-of-enhancement':[DEP,"The filter readings of O4 were all run and agree on the deposited signals."],
'fig2c-only-40hz':[PASS,DEP,"The spectrum was run for every filter on the deposited signals and with the main filter after dipole rejection, on every fifth sample of the phase."],
'fig2c-rest-f2p-all-bins':[PAR.replace("All readings were run","Every filter was run on the deposited signals and the main filter after rejection,")],
'fig2c-theta-alpha-peaks':[DEP,"The spectrum was run for every filter on the deposited signals and with the main filter after dipole rejection."],
'fig2d-er-f2p-correlation':[ESA,PASS,DEP],'fig2d-er-p2p-correlation':[ESA,PASS,DEP],
'fig2d-er-f2f-no-correlation':[ESD,PAR],
'fig3-sources-overlap-dmn':[SRC,SRC2],'fig3-majority-parietal':[SRC,SRC2],
'fig4a-stimulus-above-rest-each-trial':[DEP,"Participants with ten trials contribute their first six (O7), as Figure 4a spans six."],
'fig4a-f2p-highest-throughout':[PASS,DEP],
'fig4a-no-cumulative-effect':["The paper names no test. Assumed is the claims file's, a t-test of the participants' slopes over trials 1 to 6."],
'fig4b-onset-latency':[O7,PASS,DEP,"How the maximum was found is not stated; readings (a) first local maximum at the stimulus level and (b) highest value were run."],
'fig4b-offset-decay':["The initial value is not defined in the paper; readings (a) mean before onset and (b) value at onset were run. All readings of the filter, signals, window times and trials give the same outcome.","The curve is followed to 60 s after onset, 10 s beyond the paper's axis, where rest was recorded."],
'fig4b-p2p-faster':[O7,PASS,DEP],
'fig4b-f2f-separates-ad':[O7,O8,PASS,DEP,RS],'fig4b-f2p-p2p-separate-mci':[O7,O8,PASS,DEP,RS],
'fig4b-group-order':[O7,O8,PASS,DEP]}
Q_BAND=" Question for the authors. Did the 40 Hz filter pass 39.5 to 40.5 Hz or 39.75 to 40.25 Hz, and was it run once or forward and backward?"
Q_REJ=" Question for the authors. Were the phase locking values computed on the deposited signals, or after bad ICs were removed, and by which rule?"
Q_4=" Question for the authors. Which trials enter Figure 4b, and how was the time of the maximum found?"
Q={'fig2b-p2p-increase':Q_BAND+Q_REJ,'fig2c-only-40hz':Q_BAND+Q_REJ,'fig2c-order-of-enhancement':Q_REJ,'fig2c-theta-alpha-peaks':Q_REJ,
'fig1c-es-variability':" Question for the authors. Was ES taken per trial and averaged, or from the averaged PSD, and with which estimator?",
'fig2d-er-f2p-correlation':" Question for the authors. Was ES taken per trial and averaged, or from the averaged PSD, and with which estimator?"+Q_BAND+Q_REJ,
'fig2d-er-p2p-correlation':" Question for the authors. The same as for fig2d-er-f2p-correlation.",
'fig3-sources-overlap-dmn':" Question for the authors. How were the most responsive ICs chosen, and which atlas and default network map were used?",
'fig3-majority-parietal':" Question for the authors. How were the most responsive ICs chosen, and how were they given a lobe?",
'fig4a-stimulus-above-rest-each-trial':Q_REJ,'fig4a-f2p-highest-throughout':Q_BAND,
'fig4a-no-cumulative-effect':" Question for the authors. Was a cumulative effect tested, and how?",
'fig4b-onset-latency':Q_4+Q_BAND,'fig4b-p2p-faster':Q_4+Q_BAND,'fig4b-f2f-separates-ad':Q_4+Q_BAND,'fig4b-f2p-p2p-separate-mci':Q_4+Q_BAND,'fig4b-group-order':Q_4+Q_BAND}
Q_4s=" Question for the authors. Which trials enter Figure 4b, and which filter was used?"
for c in ('fig4b-f2f-separates-ad','fig4b-f2p-p2p-separate-mci','fig4b-group-order'): Q[c]=Q_4s
MEAS={'fig2d-er-f2p-correlation':[0.845],'fig2d-er-p2p-correlation':[0.544],'fig4b-onset-latency':[2.8,2.6],'fig4b-offset-decay':[6.6,14.6]}
out=[]
for c in claims:
    o={'claim':c,'outcome':OUT[c]}
    if ASSUMED[c]: o['assumed']=True
    o['notebook']=NB; o['output']='claim:'+c
    if c in MEAS: o['measured']=MEAS[c] if len(MEAS[c])>1 else MEAS[c][0]
    o['notes']=(R[c].split('** ',1)[1]+Q.get(c,''))
    o['deviations']=D[c]; out.append(o)
V=["1.0.0","1.0.1"]
def f(kind,sev,tag,st): return {'kind':kind,'about':'data','severity':sev,'statement':st,'notebook':NB,'output':tag,'versions':V}
finds=[
f('metadata_error','major','finding-dipoles-not-rejected',"The README describes a pipeline that ends with rejecting bad dipoles (sources) for further cleaning the data, but no IC has been removed from the deposited signals. Every IC of each decomposition is present (15 to 18 per participant), 152 of the 619 in the 35 files have a residual variance of 15% or more (up to 57%), and summing all ICs gives back the signals. A user who takes the signals as cleaned of bad sources would be mistaken, and it matters. The rise of 40 Hz phase locking among parietal sites has t(32) = 1.97 on the deposited signals and 0.81 after the rejection."),
f('metadata_error','minor','finding-preprocessing-differs',"The README and the paper say all participants were preprocessed identically. The EEGLAB histories in the .set files show an ASR burst cutoff of 3 in 2 participants, 5 in 15, 7 in 10 and 10 in 8, and a 70 Hz low-pass in 4 of the 35 only."),
f('metadata_insufficient','minor','finding-lowpass-45hz',"The signals of all 35 recordings are low-passed near 45 Hz (power falls by 27 to 41 dB between 41-44 Hz and 47-49 Hz). The eeg.json files list only a 1 Hz high-pass and a 50 Hz notch, so nothing above about 45 Hz can be analysed and the files do not say so."),
f('metadata_error','minor','finding-group-label',"The .set file of sub-06 gives the group as MCI, while participants.tsv leaves it blank. The paper excluded this participant because the diagnosis needed further examination."),
f('data_missing','minor','finding-rest-and-raw-missing',"The one minute of rest the Methods say was recorded before the task is not deposited (each file starts 5 s before the first trial), nor are the raw recordings, so the preprocessing cannot be checked or repeated. No claim needs them."),
f('metadata_insufficient','minor','finding-units',"channels.tsv gives n/a for the units and type of every channel. The size of the signals fits microvolts, but sub-02 is several times smaller than the others (median SD 0.77 against 4 to 9 in those shown), and nothing says whether its scale differs."),
{'kind':'methods_unavailable','statement':"The filter of the phase locking values is open. The Methods say 0.5 Hz on both sides, the Results and the Figure 2c legend say bins 0.5 Hz wide, and the direction of filtering is not given. The outcome for P2P sites depends on it (p = 0.057 with 0.5 Hz on each side, p = 0.0017 with 0.25 Hz). With 0.25 Hz on each side and the deposited signals the statistics are close to the printed ones (F2P t = 4.70 against 4.8957, P2P t = 3.42 against 3.5254, correlations 0.893 and 0.614 against 0.894 and 0.595). Was that the filter used, and was it run once or forward and backward?"},
{'kind':'methods_unavailable','statement':"Were the entrainment scores and phase locking values computed on the deposited signals, which hold all ICs, or after bad dipoles were rejected? If after, which residual variance and position rule was used?"},
{'kind':'methods_unavailable','statement':"The spectrum behind the entrainment score is not described (window length, taper, linear power or dB), nor whether the score is computed per trial and averaged or from the averaged spectrum. The correlation with F2P phase locking is 0.845 in the first case and 0.648 in the second. Which was used?"},
{'kind':'methods_unavailable','statement':"For Figure 4b, which trials are averaged (all of a session or the first six), what time is given to a 2 s window, and how were the times of the maximum and of the return found? The time to the maximum moves from 2.8 to 5.4 s for F2P with the choice of trials alone."},
{'kind':'methods_unavailable','statement':"For Figure 3, how were the most responsive ICs chosen (number or threshold of ER), and which density kernel, atlas and default network map were used?"},
{'kind':'paper_inconsistency','statement':"The Introduction says entrainment significantly increases synchrony between all sites of the three sets and that the quality of entrainment correlates with synchronization within each set. The Results find neither for the F2F sites (p = 0.2016 and p = 0.1667)."},
]
rec={'schema_version':3,'id':'lahijanian-2024-01',
'datasets':[{'archive':'openneuro','id':'ds005048','version':'1.0.1','doi':'10.18112/openneuro.ds005048.v1.0.1','relation':'primary'}],
'paper':'doi:10.1038/s41598-024-63727-z','date':__import__('datetime').date(2026,12,30),'entry':'lahijanian-2024',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/52703487887'}},
'inputs':[
{'what':"The boundary element head model standard_vol.mat, which the dataset's files name, used to tell which dipoles lie inside the brain.",'source':'https://github.com/sccn/dipfit at commit 11b264a49322bf1805d659d2415deb65dde39c80'},
{'what':"The AAL atlas (ROI_MNI_V4) and the Yeo et al. (2011) 7-network map on the Colin 27 brain, for the two Figure 3 claims.",'source':'https://github.com/fieldtrip/fieldtrip at commit 1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80, template/atlas'},
{'what':"The defaults of dipoledensity.m (20 mm Gaussian, weights of dipole pairs) and eeg_dipselect.m (15% residual variance, 1 mm depth), read from the source code.",'source':'https://github.com/sccn/eeglab at commit 99f20c75984ebca737c494c0b75dfda057902325'}],
'outcomes':out,'findings':finds}
class Dm(yaml.SafeDumper): pass
yaml.dump(rec,open('attempts/lahijanian-2024-01.yaml','w'),Dumper=yaml.SafeDumper,sort_keys=False,width=100,allow_unicode=True)
tab="\n".join(f"| {v['statement'].split('. ')[0].rstrip('.')} (`{c}`) | {nice[OUT[c]]}{'*' if ASSUMED[c] else ''} |" for c,v in claims.items())
open('entries/lahijanian-2024/README.md','w').write(f'''# Lahijanian, Aghajan & Vahabi (2024) from OpenNeuro ds005048

Tests the findings of [Lahijanian et al. (2024)](https://doi.org/10.1038/s41598-024-63727-z) on
[OPENNEURO:ds005048](https://openneuro.org/datasets/ds005048/versions/1.0.1), snapshot 1.0.1: EEG of 35
elderly participants (33 in the paper) during trials of a 40 Hz sound. All 27 claims were tested:
{cnt['reproduced']} reproduced, {cnt['partially_reproduced']} in part, {cnt['not_reproduced']} not.

| Claim | Outcome |
|---|---|
{tab}

\\* rests on an assumption about a method the paper leaves open.

{SENT}

The rise of 40 Hz phase locking between frontal and parietal sites holds under every reading of the
method. The rise among parietal sites depends on the passband and on whether bad dipoles are removed.

Checks made on the data: counts of participants, groups, trials and channels, ages, sampling rate,
average reference, event times against the `.set` files, duplicate recordings, and the clock of the
events against 40 Hz power (established for the group and for 19 of 35 recordings). The problems found
are in the attempt record, [`attempts/lahijanian-2024-01.yaml`](../../attempts/lahijanian-2024-01.yaml).

- `reproduce_lahijanian_2024.ipynb`: the analysis, about six minutes.
- `gamma40.py`: reads the recordings, ICA and dipoles from the pinned snapshot, and computes the
  entrainment score, phase locking values, time courses and source density.
''')
E
python3 $TMPDIR/w/record.py; grep -n '"statement"\|"required"' -A3 schemas/attempt.schema.json | head -40; python3 tools/entry.py check entries/lahijanian-2024 | tail; grep -n "—\|\brather\b" entries/lahijanian-2024/* attempts/lahijanian-2024-01.yaml | head; date -u; while pgrep -f "entry.py run" >/dev/null; do sleep 5; done; cat $TMPDIR/w/run.log; date -u; python3 $TMPDIR/w/ex.py; awk '/finding-lowpass/{p=1} /=====.versions/{p=0} p' $TMPDIR/w/ex.txt; grep "readings where" $TMPDIR/w/ex.txt
```

```
Exit code 143
Command timed out after 1h 0m 0s
7:  "required": [
8-    "schema_version",
9-    "id",
10-    "datasets",
--
32:        "required": [
33-          "archive",
34-          "id",
35-          "version",
--
94:        "required": [
95-          "why"
96-        ],
97-        "properties": {
--
129:      "required": [
130-        "date",
131-        "reason"
[... 25 more lines not kept]
```

**Agent**

My wait loop matched its own command line and wasted an hour, so that was my mistake. There is still plenty of time. Checking what state the run was left in.

**Agent calls Bash**

```bash
date -u; cat $TMPDIR/w/run.log; ls -la executed/lahijanian-2024 | head; python3 $TMPDIR/w/ex.py; awk '/finding-lowpass/{p=1} /===== versions/{p=0} p' $TMPDIR/w/ex.txt; grep "readings where" $TMPDIR/w/ex.txt; git status --short | head
```

```
Wed Dec 30 09:14:39 UTC 2026
total 1088
drwxr-xr-x 3 runner runner    4096 Dec 30 08:13 .
drwxr-xr-x 3 runner runner    4096 Dec 30 08:07 ..
-rw-r--r-- 1 runner runner     324 Dec 30 08:13 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 30 08:07 .venv
-rw-r--r-- 1 runner runner 1089627 Dec 30 08:13 reproduce_lahijanian_2024.ipynb
-rw-r--r-- 1 runner runner     178 Dec 30 08:13 result.json
5 figs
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
```

**Agent calls Bash**

```bash
rm -rf entries/lahijanian-2024/__pycache__; time timeout 1200 python3 tools/entry.py all entries/lahijanian-2024 2>&1 | tail -4; python3 $TMPDIR/w/ex.py; awk '/finding-lowpass/{p=1} /===== versions/{p=0} p' $TMPDIR/w/ex.txt; grep "readings where" $TMPDIR/w/ex.txt; python3 tools/entry.py handover entries/lahijanian-2024; ls executed/lahijanian-2024/handover; diff <(grep "main reading\|^main" $TMPDIR/w/dev.txt) <(grep "main reading\|^main" $TMPDIR/w/ex.txt) && echo same; date -u
```

```
Installed kernelspec registry-lahijanian-2024 in executed/lahijanian-2024/.venv/share/jupyter/kernels/registry-lahijanian-2024
0 error(s)
pass  reproduce_lahijanian_2024.ipynb  (319 s)

real	5m34.136s
user	13m24.306s
sys	0m27.413s
5 figs
===== finding-lowpass-45hz
filters in the eeg.json files: {'1Hz high pass filter, 50Hz notch filter'}
fall in power from 41-44 Hz to 47-49 Hz (dB): {1: 39, 2: 33, 3: 34, 4: 40, 5: 37, 6: 34, 7: 41, 8: 33, 9: 41, 10: 32, 11: 35, 12: 34, 13: 33, 14: 30, 15: 41, 16: 27, 17: 31, 18: 34, 19: 40, 20: 32, 21: 33, 22: 32, 23: 33, 24: 35, 25: 34, 26: 32, 27: 33, 28: 36, 29: 31, 30: 34, 31: 37, 32: 37, 33: 29, 34: 34, 35: 33}
smallest 27.3, largest 41.2

readings where another lobe has more, by ICs kept and selection rule: {('all ICs', 'b'): 6, ('all ICs', 'c'): 6, ('rejected', 'c'): 4}
wrote executed/lahijanian-2024/handover
gamma40.py
lahijanian-2024.yaml
reproduce_lahijanian_2024.ipynb
same
Wed Dec 30 09:20:43 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/text.py'; s=open(p).read()
a='''The table gives the four Figure 2b claims' numbers under every reading. With the deposited signals and
the narrower passband (w2, 0.25 Hz on each side) the statistics come close to the printed ones for the
rest to stimulus tests of F2P and P2P.'''
assert a in s; s=s.replace(a,"The table gives the four Figure 2b claims' numbers under every reading, with the printed statistics below it.")
b="A third of the 48 readings, most of them with every IC of ER 1 or more or with no dipole rejection, put more in the frontal lobe."
assert b in s; s=s.replace(b,"A third of the 48 readings, all of them taking every IC of ER 1 or more or leaving out the dipole rejection, put more in another lobe.")
open(p,'w').write(s)
E
sed -i 's/runtime_minutes: 7/runtime_minutes: 6/' entries/lahijanian-2024/entry.yaml
python3 $TMPDIR/w/build.py && python3 $TMPDIR/w/record.py && timeout 1200 python3 tools/entry.py all entries/lahijanian-2024 2>&1 | tail -2; python3 tools/entry.py handover entries/lahijanian-2024; rm -rf entries/lahijanian-2024/__pycache__; python3 - <<'E'
import nbformat
nb=nbformat.read('executed/lahijanian-2024/handover/reproduce_lahijanian_2024.ipynb',4)
print(sum('Result:' in c.source for c in nb.cells), any('## Summary' in c.source for c in nb.cells))
E
grep -nE "—|\brather\b|–" -r entries/lahijanian-2024 attempts/lahijanian-2024-01.yaml | head -3; git status --short | grep -v '^?? \.'; git diff --stat; sed -n 20,60p attempts/lahijanian-2024-01.yaml; date -u
```

```
0 error(s)
pass  reproduce_lahijanian_2024.ipynb  (314 s)
wrote executed/lahijanian-2024/handover
0 False
?? attempts/lahijanian-2024-01.yaml
?? entries/lahijanian-2024/
?? scripts
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/52703487887
inputs:
- what: The boundary element head model standard_vol.mat, which the dataset's files name, used to tell
    which dipoles lie inside the brain.
  source: https://github.com/sccn/dipfit at commit 11b264a49322bf1805d659d2415deb65dde39c80
- what: The AAL atlas (ROI_MNI_V4) and the Yeo et al. (2011) 7-network map on the Colin 27 brain, for
    the two Figure 3 claims.
  source: https://github.com/fieldtrip/fieldtrip at commit 1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80, template/atlas
- what: The defaults of dipoledensity.m (20 mm Gaussian, weights of dipole pairs) and eeg_dipselect.m
    (15% residual variance, 1 mm depth), read from the source code.
  source: https://github.com/sccn/eeglab at commit 99f20c75984ebca737c494c0b75dfda057902325
[... 29 more lines not kept]
```

**Agent**

All 27 claims in `claims/lahijanian-2024.yaml` were tested on ds005048 1.0.1: 18 reproduced, 7 partially, 2 not, none blocked. The entry passes its checks and a clean run, and the handover package is built. I have not verified my own work, and nothing is committed.

**Please act on this first:** the EEGLAB `history` field in all 35 `.set` files contains a word that looks like a person's surname, possibly the participant's. I left it out of the entry, the record and the findings. At least one was printed in this session's output, so clean the transcript before publishing it, and consider telling the dataset's owners privately.

## 1. Outcomes

An asterisk marks an outcome that rests on an assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1a-psd-peak-40hz | Reproduced | +3.94 dB, p = 7.9e-08 |
| fig1b-topography | Reproduced | score 2.80 against 1.67 |
| discussion-temporal-lower | Reproduced | T7 and T8 0.78, other regions at least 2.55 |
| fig1c-es-fz-stimulus-vs-rest | Reproduced | t = 6.39 (paper 6.95) |
| fig1c-es-variability | Reproduced* | range -0.28 to 8.27 |
| fig2b-rest-f2p-highest | Reproduced | t = 6.44 and 7.41 |
| fig2b-f2p-increase | Reproduced | t = 4.35 (paper 4.90) |
| fig2b-p2p-increase | **Not reproduced*** | t = 1.97, p = 0.057 (paper 3.53) |
| fig2b-f2f-no-increase | Reproduced | p = 0.89 |
| fig2c-order-of-enhancement | Reproduced* | 0.068, 0.010, 0.001 |
| fig2c-only-40hz | Partial* | P2P peak only 1.36 times the next largest |
| fig2c-rest-f2p-all-bins | Reproduced | 89 of 89 bins |
| fig2c-theta-alpha-peaks | Reproduced* | 6 of 6 peaks in band |
| fig2d-er-f2p-correlation | Reproduced* | r = 0.845 (paper 0.894) |
| fig2d-er-p2p-correlation | Reproduced* | r = 0.544 (paper 0.595) |
| fig2d-er-f2f-no-correlation | Reproduced | r = 0.017 |
| fig3-sources-overlap-dmn | Partial* | named regions 1.63 times the rest of cortex; default network 0.75 times the others |
| fig3-majority-parietal | Reproduced* | 12 of 33 sources, the largest share |
| fig4a-stimulus-above-rest-each-trial | Reproduced* | 6 of 6 trials, both sets |
| fig4a-f2p-highest-throughout | Reproduced* | all 1701 windows |
| fig4a-no-cumulative-effect | Reproduced* | no rising slope |
| fig4b-onset-latency | **Not reproduced*** | 2.8 and 2.6 s (paper 5 and 4 s) |
| fig4b-offset-decay | Partial | 6.6 and 14.6 s (paper 10 and 5 s) |
| fig4b-p2p-faster | Partial* | faster rise, slower return |
| fig4b-f2f-separates-ad | Partial* | AD separates from MCI, not from Normal |
| fig4b-f2p-p2p-separate-mci | Partial* | holds for P2P only |
| fig4b-group-order | Partial* | in F2P, AD is above Normal |

## 2. Dataset, assumptions and questions

**Findings about the data** (one major, the rest minor)
- **Major:** the README says bad dipoles were rejected, but every IC is still in the signals. Rejecting them lowers the P2P t from 1.97 to 0.81.
- The ASR cutoff ranges from 3 to 10 across participants, although the paper says preprocessing was identical.
- All signals are low-passed near 45 Hz, which the sidecars do not mention.
- sub-06 has a group label in its `.set` file that `participants.tsv` leaves blank.
- The one-minute rest before the task and the raw recordings are not deposited.
- The channel files give no units.

**Main assumptions**
- The signals are used as deposited, without rejecting dipoles.
- The filter passes 0.5 Hz on each side of the centre and runs once forward.
- The entrainment score is computed per trial, then averaged.
- Figure 4b uses all trials of a session.

**The passband matters most.** With 0.25 Hz on each side, the results come close to the paper: t = 4.70 and 3.42 (paper 4.90 and 3.53), and r = 0.893 and 0.614. The P2P rise would then be reproduced. I kept the claims file's main reading and recorded this as evidence.

**Questions for the authors**
- Which passband and filter direction were used?
- Were bad dipoles removed before computing phase locking?
- How was the spectrum behind the entrainment score computed, and was the score taken per trial?
- Which trials enter Figure 4b, and how were its times found?
- How were the Figure 3 sources chosen, and with which atlas and network map?

I asked a reader no questions.

## 3. Points where the protocol was unclear

1. **Version:** the protocol says to pin the version the paper cites (1.0.0), but the task pins 1.0.1. I used 1.0.1 and showed that only two text files differ.
2. **Already-cleaned data:** O1 says to use preprocessed files as deposited, but not what to do when a described step was never applied. I used them as deposited and ran the rejection as a second reading.
3. **Evidence for a reading:** nothing says what to do when a reading other than the favoured one matches the printed numbers. I kept the favoured one.
4. **Crossing readings:** it is unclear whether all combinations must be run. I crossed most, but ran the 89-bin spectrum after rejection with the main filter only.
5. **Clock check:** the suggested check needs a response, and some participants show none. It holds for the group and for 19 of 35 recordings.
6. **Personal data:** there is no rule for possible identifiers in a public dataset. I kept them out of the record and told you here.
7. **Handover:** the tool removes only "Result" cells and the summary, so a conclusion in a method cell would reach the verifier. I moved one.

## 4. Runtime and failures

- The notebook takes about 5.3 minutes and roughly 1 GB per process. The work ended at 09:27 UTC.
- About an hour was lost to a faulty wait loop of mine around a background run, which should have been in the foreground. I repeated that run properly.
- `git status` lists untracked dotfiles such as `.bashrc`, which look like sandbox placeholders, and a `scripts` folder I did not create. Stage only `entries/lahijanian-2024/` and `attempts/lahijanian-2024-01.yaml`.

## End of run

50 turns, 101 minutes, $8.13 at API prices, result: success.
