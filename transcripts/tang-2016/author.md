# tang-2016 · author · run 51879539475

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls -R paper entries/fouke-2025 /tmp/dryad/b2t22; ls claims attempts entries
```

**Agent calls Bash**

```bash
cat claims/tang-2016.yaml README.md
```

**Agent calls Bash**

```bash
cat docs/design.md docs/archives/dryad.md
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
[... 315 more lines not kept]
```

```
<persisted-output>
Output too large (63.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0f4f3b5f-0966-45d1-bc3b-29890d2e66f6/tool-results/b064mfpte.txt

Preview (first 2KB):
# Claims for Tang, Ardila Jimenez, Chakraborty & Schultz (2016), "Visual Receptive Field Properties of
# Neurons in the Mouse Lateral Geniculate Nucleus", PLOS ONE, doi:10.1371/journal.pone.0146017.
# Dataset: DRYAD:b2t22 (papers/datasets/tang-2016.yaml).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text with Methods and tables (PMC4712148, JATS XML flattened to
# text). The article lists no supplement. The stored text drops the equation of the orientation and
# direction indices and garbles the others, so the six equations were read from the publisher's JATS XML of
# the same version (journals.plos.org). No PDF was supplied and no figure image was opened; every number
# here is from the text, legends or tables.
#
# Code: the article links no code repository. The archive's description of the dataset mentions sample
# MATLAB code for generating figures. It is one of the dataset's files, so the reader did not open it. An
# author who reads it should follow the Methods where they speak, use the code where they are silent, and
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (79.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0f4f3b5f-0966-45d1-bc3b-29890d2e66f6/tool-results/bplkrq1fm.txt

Preview (first 2KB):
Sat Dec 26 01:57:31 UTC 2026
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

**Agent calls Bash**

```bash
sed -n 45,420p docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,1100p docs/protocol.md
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p claims/tang-2016.yaml
```

**Agent calls Bash**

```bash
sed -n 330,900p claims/tang-2016.yaml
```

```
# Claims for Tang, Ardila Jimenez, Chakraborty & Schultz (2016), "Visual Receptive Field Properties of
# Neurons in the Mouse Lateral Geniculate Nucleus", PLOS ONE, doi:10.1371/journal.pone.0146017.
# Dataset: DRYAD:b2t22 (papers/datasets/tang-2016.yaml).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text with Methods and tables (PMC4712148, JATS XML flattened to
# text). The article lists no supplement. The stored text drops the equation of the orientation and
# direction indices and garbles the others, so the six equations were read from the publisher's JATS XML of
# the same version (journals.plos.org). No PDF was supplied and no figure image was opened; every number
# here is from the text, legends or tables.
#
# Code: the article links no code repository. The archive's description of the dataset mentions sample
# MATLAB code for generating figures. It is one of the dataset's files, so the reader did not open it. An
# author who reads it should follow the Methods where they speak, use the code where they are silent, and
# show the code's choice as a variant where they disagree (protocol, Reader, step 2).
#
# Data the paper used: extracellular recordings from the LGN of 20 adult (2 to 4 months) female C57Bl/6
# mice under isoflurane with chlorprothixene, 28 penetrations, 16-channel NeuroNexus arrays
[... 310 more lines not kept]
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0f4f3b5f-0966-45d1-bc3b-29890d2e66f6/tool-results/bkhhm36ba.txt

Preview (first 2KB):
    included for temporal frequency tuning analysis, four cells (6.9%) showed low-pass filtering
    characteristics ( Fig 5A ), while five cells (8.6%) showed high-pass filtering characteristics
  depends_on:
  - tf-well-fitted
  expected:
  - quantity: band-pass units
    value: 84.5
    tolerance: 8.45
    unit: percent of units
  - quantity: low-pass units
    value: 4
    tolerance: 0.4
    unit: units
  - quantity: high-pass units
    value: 5
    tolerance: 0.5
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
ls; ls -laR paper entries/fouke-2025 /tmp/dryad/b2t22; ls claims attempts entries papers
```

```
<persisted-output>
Output too large (31.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0f4f3b5f-0966-45d1-bc3b-29890d2e66f6/tool-results/bu9g436oi.txt

Preview (first 2KB):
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
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 365,620p claims/tang-2016.yaml | cut -c1-2000
```

```
- quantity: median high50
    value: 6.0
    tolerance: 0.6
    unit: Hz
  - quantity: median low50
    value: 1.4
    tolerance: 0.14
    unit: Hz
  - quantity: median bandwidth
    value: 4.7
    tolerance: 0.47
    unit: Hz
  criterion: low50 and high50 are the temporal frequencies at which the fitted response amplitude reaches 50%
    of its maximum before and after the peak, and bandwidth is their difference (Methods, Data analysis),
    over the band-pass cells. The amplitude readings are (a) the fitted rate itself and (b) the fitted rate
    above the baseline of that side, b1 or b2. Reproduced when all three are within tolerance under one
    reading, partially when one or two are.
- id: fig4e-preferred-tf
  statement: Band-pass cells prefer temporal frequencies of 2.0 to 5.5 Hz, with a median of 3.2 Hz (quartiles
    2.9 and 3.6).
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 620,900p claims/tang-2016.yaml
```

```
index above 1.
  source: Figure 9C; Results, Transient/sustained responses, paragraph 3
  quote: The majority of the cells in our dataset (121 out of 127, 95.3%) responded transiently.
  expected:
    quantity: transient units
    value: 95.3
    tolerance: 9.53
    unit: percent of units
  criterion: The index is the average firing rate in the first 50 ms of the response over the average rate in
    the rest of it, transient above 1 (Methods, Data analysis). The Discussion (Transient/Sustained
    responses) puts the window at the first 50 ms after response onset against the rest of the 600 ms
    stimulus. Two details are open. The window starts at (a) the stimulus onset or (b) the onset of the
    response, for which no detection rule is given; taking the 50 ms bin of the histogram (the bin of Figure
    9A) with the largest rise after stimulus onset is an assumption, not the paper's. The stimulus is (i) the one of
    white and black that drives the unit more, or matches its ON or OFF sign, or (ii) both pooled. No
    subtraction of the spontaneous rate is mentioned, so none is made. The number of sustained units (6 in
    the paper) is reported.
- id: fig10a-on-higher-gain
  statement: ON-centre cells have a higher contrast gain than OFF-centre cells (1.10 +/- 0.05 against 0.87 +/-
    0.06 spikes/s, P < 0.01).
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
cat /tmp/dryad/b2t22/2614/samplePlots.m; which pdftotext; cat papers/datasets/tang-2016.yaml; ls papers questions | grep -i tang; ls papers/author-notes 2>/dev/null; cat attempts/fouke-2025-01.yaml | head -150; cat entries/fouke-2025/{entry.yaml,README.md,requirements.in}
```

```
% SAJ

% load 185 cells used for analysis in the article
load('cells.mat');

% Plot spatial frequency tuning
% select cell number
cid = 2;

% tuning info
parameter = cells(cid).sf_tuning(:,1); % stimulus parameter
tuning = cells(cid).sf_tuning(:,2); % mean response
tuningSEM = cells(cid).sf_tuning(:,3); % standard error of the mean

% fit info
parameterfit = cells(cid).sf_curvefit(:,1); % 
tuningfit = cells(cid).sf_curvefit(:,2);

hf = figure;
heb = errorbar(parameter,tuning,tuningSEM,'ok'); % plot samples
[... 285 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/dryad/b2t22/2614/README_for_cells.pdf"
}
```

**Agent calls Bash**

```bash
wc paper/*; cut -c1-6000 paper/*.txt | head -c 29000
```

```
PDF file read: /tmp/dryad/b2t22/2614/README_for_cells.pdf (35.6KB)
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 58000 paper/*.txt | tail -c +29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +58000 paper/*.txt | head -c 26000; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 885,1100p claims/tang-2016.yaml; nproc; python3 -c "import scipy,numpy,pandas;print(scipy.__version__)"; curl -s https://datadryad.org/api/v2/versions/2614/files; echo; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.b2t22"; echo; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.b2t22/versions" | head -c 3000; cd /tmp/dryad/b2t22/2614; md5sum *; sha256sum *; head -c 128 cells.mat
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
tail -c 7900 paper/*.txt | head -c 0; tail -c +84000 paper/*.txt | grep -n -i "DS/OS\|region\|linear" | cut -c1-900 | head -20; echo $TMPDIR; uv venv $TMPDIR/v -p 3.12 -q && VIRTUAL_ENV=$TMPDIR/v uv pip install -q numpy scipy pandas matplotlib nbformat statsmodels; git check-ignore executed
cat > $TMPDIR/s.py <<'E'
import scipy.io as sio, numpy as np
m=sio.loadmat('/tmp/dryad/b2t22/2614/cells.mat',squeeze_me=False,struct_as_record=True)
print(m.keys()); c=m['cells']; print(c.shape,c.dtype.names)
def d(x,l=0):
    p='  '*l
    if x.dtype.names:
        for n in x.dtype.names: print(p,n, x[n].flat[0].shape if x.size else None); 
        if x.size:
            for n in x.dtype.names: d(x[n].flat[0],l+1)
    elif x.dtype==object: print(p,'cell',x.shape,[ (y.dtype,y.shape) for y in x.flat[:3]])
    else: print(p,x.dtype,x.shape, x.flat[:12] if x.size else '')
for n in c.dtype.names:
    e=[x.size for x in c[n].flat]; import collections
    print('==',n,'nonempty',sum(1 for z in e if z),collections.Counter(str(x.shape) for x in c[n].flat).most_common(5))
    d(c[n].flat[1],1)
E
$TMPDIR/v/bin/python -I $TMPDIR/s.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/load.py <<'E'
import scipy.io as sio, numpy as np, pandas as pd, collections, re
np.set_printoptions(precision=4,suppress=True,linewidth=170)
C=sio.loadmat('/tmp/dryad/b2t22/2614/cells.mat')['cells'][0]
S=lambda n: np.array([float(x[n].flat[0]) if x[n].size else np.nan for x in C])
E
cat > $TMPDIR/s2.py <<'E'
exec(open('/tmp/claude-1001/load.py').read())
names=[str(x['name'][0]) for x in C]
print(names[:8]); ex=[n.split(' - ')[-1] for n in names]; print(len(set(ex)),collections.Counter(ex)); print('mice',len(set(e.split('_')[0] for e in ex)))
print('dup names',[k for k,v in collections.Counter(names).items() if v>1])
q=lambda v:(np.isfinite(v).sum(),np.nanpercentile(v,[0,25,50,75,100]),np.nanmean(v))
for n in ['Spont_mean','Spont_SEM','sf_preferred','sf_cutoff','sf_latency','c_gain','c_c50','d_preferred','d_DSI','d_OSI','f_transient_index']: 
    v=S(n); print(n,q(v),collections.Counter(v[np.isnan(v)|(v==0)|(v<0)|(v==v.round(0))]).most_common(3))
rc=np.array([x['rf_center'][0] for x in C]);rs=np.array([x['rf_sigma'][0] for x in C])
print('center',q(rc[:,0]),q(rc[:,1]));print('sig',q(rs[:,0]),q(rs[:,1]))
r=rs[:,0]/rs[:,1];ci=(r>=.7)&(r<=1.3);R=rs.mean(1);print('circ',ci.sum(),q(R[ci]),(R[ci]>10).sum())
print('spont<5',(S('Spont_mean')<5).sum())
sta=np.array([x['rf_sta_lat'] for x in C]);print(sta.shape,sta.mean((1,2))[:20],sta.min(),sta.max())
pol=[]
for k in range(185):
    a=sta[k]-np.median(sta[k]); i=np.unravel_index(np.abs(a).argmax(),a.shape); xd=C[k]['rf_xdeg'][0];yd=C[k]['rf_ydeg'][0]
    ix=np.abs(xd-rc[k,0]).argmin();iy=np.abs(yd-rc[k,1]).argmin(); pol.append((np.sign(a[i]),xd[i[0]]-rc[k,0],yd[i[1]]-rc[k,1],np.sign(a[ix,iy])))
pol=np.array(pol);print('ON by peak',(pol[:,0]>0).sum(),'by centre',(pol[:,3]>0).sum(),'offsets',np.abs(pol[:,1:3]).max(0),np.median(np.abs(pol[:,1:3]),0))
print('axes same',len({x['rf_xdeg'].tobytes() for x in C}),len({x['rf_ydeg'].tobytes() for x in C}),C[0]['rf_xdeg'][0][[0,-1]],C[0]['rf_ydeg'][0][[0,-1]])
for t in ['sf','tf','c','d']:
    print(t,'params',collections.Counter(tuple(np.round(x[t+'_tuning'][:,0],3)) for x in C).most_common(4))
g=S('c_gain');h=S('c_c50');P=[x['c_fit']['param'][0,0][0] if x['c_fit'].size else None for x in C]
fl=[(float(x['c_fit']['lmserror'][0,0].flat[0]),int(x['c_fit']['flag'][0,0].flat[0])) if x['c_fit'].size else None for x in C]
print('flags',collections.Counter(f[1] for f in fl if f), 'err',q(np.array([f[0] for f in fl if f])))
print('gain=par1',sum(np.isclose(p[1],a) for p,a in zip(P,g) if p is not None),'c50=par3',sum(np.isclose(p[3],a) for p,a in zip(P,h) if p is not None))
PP=np.array([p for p in P if p is not None]);print('params',[q(PP[:,j]) for j in range(4)])
gg=np.array([a for p,a in zip(P,g) if p is not None]);print('gain in fitted',gg.mean(),gg.std(ddof=1)/len(gg)**.5)
hh=PP[:,3];print('h',hh.mean(),hh.std(ddof=1)/len(hh)**.5)
print('missing vals of c_gain when none',[g[i] for i in range(185) if P[i] is None][:4])
E
$TMPDIR/v/bin/python $TMPDIR/s2.py; date -u
```

```
['ID:2. ch1-3 - m0720_mea1', 'ID:9. ch4-5 - m0720_mea1', 'ID:16. ch8-6 - m0720_mea1', 'ID:20. ch9-3 - m0720_mea1', 'ID:22. ch10-11 - m0720_mea1', 'ID:31. ch14-6 - m0720_mea1', 'ID:8. ch3-6 - m0719_mea2', 'ID:11. ch5-3 - m0719_mea2']
28 Counter({'m0704_mea1': 15, 'm0711_mea1': 12, 'm0713_mea1': 11, 'm0712_mea1': 11, 'm0710_mea1': 11, 'm0679_mea2': 11, 'm0713_mea2': 9, 'm0709_mea1': 9, 'm0696_mea1': 8, 'm0682_mea1': 8, 'm0680_mea1': 8, 'm0704_mea2': 7, 'm0679_mea1': 7, 'm0720_mea1': 6, 'm0712_mea2': 6, 'm0706_mea1': 6, 'm0680_mea3': 6, 'm0679_mea3': 6, 'm0703_mea1': 5, 'm0717_mea2': 4, 'm0680_mea2': 4, 'm0679_mea4': 4, 'm0719_mea2': 3, 'm0719_mea1': 2, 'm0718_mea1': 2, 'm0712_mea3': 2, 'm0717_mea1': 1, 'm0697_mea2': 1})
mice 17
dup names []
Spont_mean (np.int64(185), array([ 0.0912,  0.8805,  1.9779,  4.2205, 20.703 ]), np.float64(3.100071799911418)) []
Spont_SEM (np.int64(185), array([0.0167, 0.0587, 0.1105, 0.1727, 0.5661]), np.float64(0.13102609084163994)) []
sf_preferred (np.int64(185), array([0.   , 0.   , 0.   , 0.042, 0.96 ]), np.float64(0.042313513513513513)) [(np.float64(0.0), 96)]
sf_cutoff (np.int64(185), array([0.   , 0.128, 0.22 , 0.435, 0.96 ]), np.float64(0.3125027027027027)) [(np.float64(0.0), 4)]
sf_latency (np.int64(185), array([0.   , 0.038, 0.067, 0.113, 0.397]), np.float64(0.0852864864864865)) [(np.float64(0.0), 16)]
c_gain (np.int64(131), array([-0.9019,  0.9015,  1.166 ,  2.4647, 49.8747]), np.float64(5.565624039781151)) [(np.float64(-0.9019254419040423), 1), (np.float64(nan), 1), (np.float64(nan), 1)]
c_c50 (np.int64(131), array([ 0.0642,  0.4592,  0.6192,  1.3265, 49.4828]), np.float64(5.02967787450592)) [(np.float64(nan), 1), (np.float64(nan), 1), (np.float64(nan), 1)]
d_preferred (np.int64(137), array([-178.9703, -107.5977,   42.511 ,   90.    ,  179.5446]), np.float64(-0.16460701822377177)) [(np.float64(-161.85657827706484), 1), (np.float64(-118.73228052464476), 1), (np.float64(90.0), 1)]
d_DSI (np.int64(137), array([0.0024, 0.0385, 0.0717,
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s3.py <<'E'
exec(open('/tmp/claude-1001/load.py').read())
q=lambda v:(np.isfinite(v).sum(),np.nanpercentile(v,[0,25,50,75,100]))
P=np.array([x['c_fit']['param'][0,0][0] if x['c_fit'].size else [np.nan]*4 for x in C]);g=S('c_gain')
print('gain=par1-par0',np.nansum(np.isclose(P[:,1]-P[:,0],g)))
D={'sf':7,'tf':14,'c':7,'d':7}
for t,T in D.items():
    mn=[[],[],[]];mx=[[],[],[]];cnt=0;diffs=[];sems=[];emp=0;uns=0;sr=[];allr=[]
    for k,x in enumerate(C):
        s=x[t+'_spikes']
        if not s.size: continue
        cnt+=1
        n=np.array([[[s[i,j,r].size for r in range(s.shape[2])] for j in range(3)] for i in range(s.shape[0])])
        for j in range(3):
            v=[s[i,j,r].ravel() for i in range(s.shape[0]) for r in range(s.shape[2]) if s[i,j,r].size]
            if v:
                v2=np.concatenate(v);mn[j].append(v2.min());mx[j].append(v2.max())
                uns+=sum((np.diff(a.astype(float))<0).any() for a in v)
        tun=x[t+'_tuning'];r=n[:,1]/T
        diffs.append(np.abs(r.mean(1)-tun[:,1]).max()); sems.append(np.abs(r.std(1,ddof=1)/r.shape[1]**.5-tun[:,2]).max()); 
        ratio=tun[:,1].sum()/max(r.mean(1).sum(),1e-9);allr.append(ratio)
        sr.append((n[:,0].mean(),n[:,2].mean()))
        z=(n.sum(1)==0).all(0); emp+=z.sum() 
    print(t,cnt,'times',[(round(min(a),3),round(max(b),3)) if a else None for a,b in zip(mn,mx)],'unsorted',uns,'maxdiff',q(np.array(diffs)),'semdiff',q(np.array(sems)),'ratio',q(np.array(allr)),'empty repeats',emp)
    sr=np.array(sr);print('  blank rates pre/post vs Spont',np.median(sr,0),np.median(S('Spont_mean')), np.corrcoef(sr.mean(1),[float(x['Spont_mean'][0,0]) for x in C if x[t+'_spikes'].size]))
f=[x['f_spikes'] for x in C]
for n in ['spk_on','spk_off','spk_onoff','spk_offon']:
    v=[np.concatenate([a.ravel() for a in y[n][0,0].ravel() if a.size]) for y in f if y.size and any(a.size for a in y[n][0,0].ravel())];print(n,min(a.min() for a in v),max(a.max() for a in v),len(v),collections.Counter(y[n][0,0].shape for y in f if y.size))
for k in (0,1,2):
    t=C[k]['tf_tuning'];print(k,t[:,1]);s=C[k]['tf_spikes'];print([np.mean([s[i,1,r].size for r in range(4)])/14 for i in range(10)]);
    t=C[k]['sf_tuning'];print(k,t[:,1]);s=C[k]['sf_spikes'];print([np.mean([s[i,1,r].size for r in range(s.shape[2])])/7 for i in range(10)]);
# duplicates
def h(x,t):
    s=x[t+'_spikes']
    return np.concatenate([[len(a.ravel())] +list(a.ravel()) for a in s.ravel()]).astype(float).tobytes() if s.size else None
for t in D:
    c=collections.defaultdict(list)
    for k,x in enumerate(C):
        z=h(x,t)
        if z: c[z].append(k)
    print(t,'identical spike sets',[v for v in c.values() if len(v)>1])
for n in ['rf_sta_lat','sf_tuning','tf_tuning','c_tuning','d_tuning','rf_center','rf_sigma','Spont_mean']:
    c=collections.defaultdict(list)
    for k,x in enumerate(C):
        if not np.isnan(x[n]).any(): c[x[n].tobytes()].append(k)
    print(n,'dups',[v for v in c.values() if len(v)>1])
# same data across sets
E
$TMPDIR/v/bin/python $TMPDIR/s3.py
```

```
gain=par1-par0 131
sf 185 times [(np.float64(0.0), np.float64(1.002)), (np.float64(1.001), np.float64(7.999)), (np.float64(7.998), np.float64(9.001))] unsorted 0 maxdiff (np.int64(185), array([0.0002, 0.0018, 0.0038, 0.0063, 0.0161])) semdiff (np.int64(185), array([0.0001, 0.0002, 0.0005, 0.0009, 0.0031])) ratio (np.int64(185), array([1.0004, 1.0004, 1.0004, 1.0004, 1.0004])) empty repeats 1
  blank rates pre/post vs Spont [1.5  2.05] 1.977898541858891 [[1.     0.8562]
 [0.8562 1.    ]]
tf 185 times [(np.float64(0.0), np.float64(1.002)), (np.float64(1.002), np.float64(14.997)), (np.float64(14.996), np.float64(15.999))] unsorted 0 maxdiff (np.int64(185), array([0.0004, 0.0019, 0.004 , 0.0067, 0.0175])) semdiff (np.int64(185), array([0.0001, 0.0004, 0.0007, 0.0011, 0.0027])) ratio (np.int64(185), array([1.0004, 1.0004, 1.0004, 1.0004, 1.0004])) empty repeats 0
  blank rates pre/post vs Spont [1.275 2.025] 1.977898541858891 [[1.     0.9476]
 [0.9476 1.    ]]
c 131 times [(np.float64(0.0), np.float64(1.002)), (np.float64(1.002), np.float64(7.999)), (np.float64(7.996), np.float64(9.001))] unsorted 0 maxdiff (np.int64(131), array([0.0003, 0.0022, 0.004 , 0.0073, 0.0178])) semdiff (np.int64(131), array([0.0001, 0.0002, 0.0004, 0.0006, 0.0023])) ratio (np.int64(131), array([1.0004, 1.0004, 1.0004, 1.0004, 1.0004])) empty repeats 0
  blank rates pre/post vs Spont [1.8667 3.2167] 1.977898541858891 [[1.    0.968]
 [0.968 1.   ]]
d 139 times [(np.float64(0.0), np.float64(1.002)), (np.float64(1.002), np.float64(7.999)), (np.float64(7.999), np.float64(9.001))] unsorted 0 maxdiff (np.int64(139), array([0.0005, 0.0016, 0.0037, 0.0063, 0.0136])) semdiff (np.int64(139), array([0.0001, 0.0002, 0.0005, 0.0008, 0.0019])) ratio (np.int64(139), array([1.0004, 1.0004, 1.0004, 1.0004, 1.0004])) empty repeats 0
  blank rates pre/post vs Spont [1.3542 2.4792] 1.977898541858891 [[1.     0.8967]
 [0.8967 1.    ]]
spk_on 1.0000000486343197e-05 1.0018275000006298 131 Counter({(400, 1): 89, (10, 2
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s4.py <<'E'
exec(open('/tmp/claude-1001/load.py').read())
q=lambda v:(np.isfinite(v).sum(),np.nanpercentile(v,[0,25,50,75,100]))
names=[str(x['name'][0]).split(' - ')[1] for x in C]
r2=[];pk=[];cut=[]
for x in C:
    t=x['sf_tuning'];f=x['sf_curvefit'];y=np.interp(t[:,0],f[:,0],f[:,1]);r2.append(1-((y-t[:,1])**2).sum()/((t[:,1]-t[:,1].mean())**2).sum())
    i=f[:,1].argmax();pk.append(f[i,0]);j=np.where(f[i:,1]<.01*f[i,1])[0];cut.append(f[i+j[0],0] if len(j) else np.nan)
r2=np.array(r2);pk=np.array(pk);cut=np.array(cut)
sp=S('sf_preferred');sc=S('sf_cutoff')
print('stored r2',q(r2),[(th,(r2>=th).sum()) for th in (.8,.85,.9,.95)]);print('pref=pk',np.isclose(sp,pk).sum(),'cut eq',np.isclose(sc,cut).sum(),np.c_[sp,pk,sc,cut,r2][:25])
for th in (.8,.85,.9,.95):
    w=r2>=th; print(th,w.sum(),'lowpass sp==0',(sp[w]==0).sum(),'<=.02',(sp[w]<=.02).sum(),'med pref bp',q(sp[w&(sp>.0)]),q(sp[w&(sp>.02)]),'cut',q(sc[w&(sp>0)]),q(sc[w&(sp>.02)]))
r2=[]
for x in C:
    if not x['c_curvefit'].size: continue
    t=x['c_tuning'];f=x['c_curvefit'];y=np.interp(t[:,0],f[:,0],f[:,1]);r2.append((1-((y-t[:,1])**2).sum()/((t[:,1]-t[:,1].mean())**2).sum(),x['c_fit']['lmserror'][0,0].flat[0],f[-1,1],x['c_fit']['Y'][0,0][0,-1],t[-1,1],t[:,1].max(),f[:,1].max()/x['c_fit']['Y'][0,0][0].max(), np.corrcoef(f[:,1],x['c_fit']['Y'][0,0][0])[0,1]))
r2=np.array(r2);print(r2[:15]);v=r2[:,0];print(q(v),[(th,(v>=th).sum()) for th in (.7,.8,.85,.9,.95)])
fi=S('f_transient_index')
fmt=np.array([x['f_spikes']['spk_on'][0,0].shape[0] if x['f_spikes'].size else 0 for x in C])
print('sess per format',{k:sorted(set(np.array(names)[fmt==k])) for k in (0,10,400)})
print('idx>1',(fi>1).sum(),(fi==0).sum(),((fi>0)&(fi<=1)).sum())
dsi,osi=S('d_DSI'),S('d_OSI');print('ds',(dsi>.33).sum(),(osi>.6).sum(),((dsi>.33)&(osi>.6)).sum(),[(i,dsi[i].round(3),osi[i].round(3)) for i in range(185) if dsi[i]>.33 or osi[i]>.6])
print([ (i,C[i]['d_tuning'][:,1]) for i in range(185) if C[i]['d_tuning'].size>1 and np.isnan(dsi[i])])
def ind(r,s,clip):
    r=r-s
    if clip: r=np.maximum(r,0)
    t=np.deg2rad(np.arange(0,360,45));return abs((r*np.exp(1j*t)).sum()/r.sum()),abs((r*np.exp(2j*t)).sum()/r.sum())
for nm in ('Spont','blank','none'):
  for clip in (0,1):
    a=[]
    for x in C:
        if x['d_tuning'].size<2: a.append((np.nan,)*2);continue
        s={'Spont':x['Spont_mean'][0,0],'none':0,'blank':np.mean([z.size for z in x['d_spikes'][:,[0,2]].ravel()])}[nm]
        a.append(ind(x['d_tuning'][:,1],s,clip))
    a=np.array(a);print(nm,clip,'match stored',np.isclose(a[:,0],dsi,atol=1e-3).sum(),np.isclose(a[:,1],osi,atol=1e-3).sum(),'med',np.nanmedian(a,0),'n>',(a[:,0]>.33).sum(),(a[:,1]>.6).sum())
E
$TMPDIR/v/bin/python $TMPDIR/s4.py
```

```
/tmp/claude-1001/s4.py:27: RuntimeWarning: invalid value encountered in scalar divide
  t=np.deg2rad(np.arange(0,360,45));return abs((r*np.exp(1j*t)).sum()/r.sum()),abs((r*np.exp(2j*t)).sum()/r.sum())
stored r2 (np.int64(185), array([0.4546, 0.8189, 0.9361, 0.974 , 0.9986])) [(0.8, np.int64(145)), (0.85, np.int64(128)), (0.9, np.int64(114)), (0.95, np.int64(83))]
pref=pk 185 cut eq 0 [[0.031  0.031  0.09      nan 0.9517]
 [0.035  0.035  0.256     nan 0.8891]
 [0.041  0.041  0.136     nan 0.9768]
 [0.     0.     0.859     nan 0.9396]
 [0.     0.     0.087     nan 0.857 ]
 [0.026  0.026  0.139     nan 0.9659]
 [0.045  0.045  0.2       nan 0.987 ]
 [0.     0.     0.269     nan 0.9241]
 [0.126  0.126  0.406     nan 0.9579]
 [0.     0.     0.435     nan 0.8733]
 [0.134  0.134  0.477     nan 0.8291]
 [0.     0.     0.113     nan 0.9864]
 [0.03   0.03   0.104     nan 0.9853]
 [0.     0.     0.144     nan 0.9542]
 [0.032  0.032  0.141     nan 0.9896]
 [0.054  0.054  0.351     nan 0.9986]
 [0.033  0.033  0.161     nan 0.9806]
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s5.py <<'E'
exec(open('/tmp/claude-1001/load.py').read())
q=lambda v:(np.isfinite(v).sum(),np.nanpercentile(v,[0,25,50,75,100]))
rows=[]
for k,x in enumerate(C):
    if not x['c_fit'].size: continue
    F=x['c_fit'];X=F['X'][0,0][0];Y=F['Y'][0,0][0];e=F['lmserror'][0,0].flat[0];p=F['param'][0,0][0]
    t=x['c_tuning'];pred=np.interp(t[:,0],X,Y);y=t[:,1];ss=((pred-y)**2).sum();
    rows.append((k,e,ss,ss/(y**2).sum(),ss/((y-y.mean())**2).sum(),((pred-y)**2/y.max()**2).sum(),((pred-y)**2/y.max()**2).mean(),Y[-1],y.max()))
rows=np.array(rows)
for j in range(2,7): 
    r=rows[:,1]/rows[:,j];print(j,q(r))
print('lms<.05',(rows[:,1]<.05).sum(),(rows[:,1]<=.02).sum())
def feats(X,Y,b,amp):
    A=Y-b if amp else Y
    full=A[-1]
    def cr(fr):
        i=np.where(A>=fr*full)[0]
        if not len(i) or i[0]==0: return np.nan
        i=i[0];return X[i-1]+(fr*full-A[i-1])/(A[i]-A[i-1])*(X[i]-X[i-1])
    c20,c50=cr(.2),cr(.5); s=np.interp(c20,X,np.gradient(A,X)) if np.isfinite(c20) else np.nan
    return c20,c50,s
for amp in (0,1):
  for norm in (0,1):
    a=[];gid=[]
    for k,x in enumerate(C):
        if not x['c_fit'].size: continue
        F=x['c_fit'];X=np.linspace(0,1,2001);p=F['param'][0,0][0];b,R,n,h=p
        Y=b+(R-b)*X**n/(X**n+h**n)
        # scale
        raw=x['c_curvefit'][-1,1]/F['Y'][0,0][0][-1]
        sc=x['c_curvefit'][-1,1]/Y[-1]
        nm=x['c_tuning'][:,1].max()
        Y=Y*sc
        b2=b*sc
        d={0:1,1:nm}[norm]
        a.append(feats(X,Y/d,b2/d,amp));gid.append(rows[len(gid),1])
    a=np.array(a);gid=np.array(gid)
    for w,nmw in ((gid>-1,'all'),(gid<.05,'lms')):
        v=a[w];print('amp',amp,'norm',norm,nmw,'c50',np.nanmean(v[:,1]).round(3),(np.nanstd(v[:,1],ddof=1)/np.isfinite(v[:,1]).sum()**.5).round(3),q(v[:,1]),'gain',np.nanmean(v[:,2]).round(3),(np.nanstd(v[:,2],ddof=1)/np.isfinite(v[:,2]).sum()**.5).round(3),q(v[:,2]))
k=0;F=C[0]['c_fit'];print(F['param'][0,0],F['Y'][0,0][0][[0,20,50,100]],C[0]['c_tuning'],C[0]['c_curvefit'][[0,20,50,100],1])
b,R,n,h=F['param'][0,0][0];print(b+(R-b)*np.array([0,.2,.5,1])**n/(np.array([0,.2,.5,1])**n+h**n))
# sf cutoff rule
sc=S('sf_cutoff')
for nm in ('zero','min','end','first'):
    c=[]
    for x in C:
        f=x['sf_curvefit'];y=f[:,1];b={'zero':0,'min':y.min(),'end':y[-1],'first':y[0]}[nm];A=y-b;i=A.argmax();j=np.where(A[i:]<=.01*A[i])[0];c.append(f[i+j[0],0] if len(j) else np.nan)
    c=np.array(c);print(nm,(np.abs(c-sc)<=.0021).sum(),np.c_[c,sc][:12].tolist())
E
$TMPDIR/v/bin/python $TMPDIR/s5.py
```

```
2 (np.int64(131), array([0.0005, 0.0032, 0.0113, 0.0353, 1.6185]))
3 (np.int64(131), array([1.2753, 2.5691, 2.992 , 3.5745, 4.8187]))
4 (np.int64(131), array([0.0405, 0.2577, 0.412 , 0.553 , 0.824 ]))
5 (np.int64(131), array([0.9967, 0.9997, 1.    , 1.0002, 1.0047]))
6 (np.int64(131), array([5.9799, 5.9979, 5.9998, 6.0012, 6.0285]))
lms<.05 128 118
amp 0 norm 0 all c50 0.341 0.016 (np.int64(114), array([0.0024, 0.2178, 0.3276, 0.4501, 0.8081])) gain 62.851 36.471 (np.int64(77), array([   0.2116,    6.365 ,   13.1903,   36.6205, 2820.093 ]))
amp 0 norm 0 lms c50 0.348 0.016 (np.int64(111), array([0.0024, 0.2414, 0.3357, 0.4563, 0.8081])) gain 63.153 37.447 (np.int64(75), array([   0.2116,    6.2953,   13.134 ,   33.8974, 2820.093 ]))
amp 0 norm 1 all c50 0.341 0.016 (np.int64(114), array([0.0024, 0.2178, 0.3276, 0.4501, 0.8081])) gain 4.628 2.682 (np.int64(77), array([  0.0871,   0.9153,   1.443 ,   2.3504, 207.9311]))
amp 0 norm 1 lms c50 0.348 0.016 (np.int64(111), array([0.0024, 0.2414, 0.3357, 0.4563, 0.8081])) gain 4.562 2.753 (np.int64(75), array([  0.0871,   0.9018,   1.4353,   2.3034, 207.9311]))
amp 1 norm 0 all c50 0.424 0.016 (np.int64(130), array([0.036 , 0.3028, 0.4256, 0.5586, 0.8199])) gain 35.229 11.203 (np.int64(130), array([   1.2284,    6.3647,   13.2206,   30.4482, 1436.5902]))
amp 1 norm 0 lms c50 0.427 0.015 (np.int64(127), array([0.036 , 0.3071, 0.4264, 0.556 , 0.8199])) gain 35.232 11.462 (np.int64(127), array([   1.2284,    6.4088,   13.1903,   29.8678, 1436.5902]))
amp 1 norm 1 all c50 0.424 0.016 (np.int64(130), array([0.036 , 0.3028, 0.4256, 0.5586, 0.8199])) gain 2.641 0.814 (np.int64(130), array([  0.2418,   0.9581,   1.2717,   2.05  , 105.9227]))
amp 1 norm 1 lms c50 0.427 0.015 (np.int64(127), array([0.036 , 0.3071, 0.4264, 0.556 , 0.8199])) gain 2.588 0.831 (np.int64(127), array([  0.2418,   0.9643,   1.2688,   1.996 , 105.9227]))
[[ 0.3085  6.8695  0.5817 47.1898]] [ 9.2599 17.1372 22.315  28.1749] [[ 0.1    13.8199  3.5088]
 [ 0.196
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s6.py <<'E'
exec(open('/tmp/claude-1001/load.py').read())
q=lambda v:(np.isfinite(v).sum(),np.nanpercentile(v,[0,25,50,75,100]))
ms=lambda v:(len(v),v.mean().round(4),(v.std(ddof=1)/len(v)**.5).round(4),v.min().round(3),v.max().round(3))
e=np.array([];) if 0 else np.array([x['c_fit']['lmserror'][0,0].flat[0] if x['c_fit'].size else np.nan for x in C])
g=S('c_gain');h=S('c_c50');rc=np.array([x['rf_center'][0] for x in C])
sta=np.array([x['rf_sta_lat'] for x in C]);xd=C[0]['rf_xdeg'][0];yd=C[0]['rf_ydeg'][0]
on=np.array([np.sign((lambda a:a.flat[np.abs(a).argmax()])(s-np.median(s))) for s in sta])>0
on2=np.array([(s[np.abs(xd-c[0]).argmin(),np.abs(yd-c[1]).argmin()]-np.median(s))>0 for s,c in zip(sta,rc)]);print('on',on.sum(),on2.sum())
from scipy import stats
for o in (on,on2):
  for nm,w in {'e<.05':e<.05,'g range':(e<.05)&(g>=.15)&(g<=1.78),'h range':(e<.05)&(h>=.1)&(h<=.98),'both':(e<.05)&(g>=.15)&(g<=1.78)&(h<=.98)&(h>=.1),'h<=1':(e<.05)&(h<=1)}.items():
    print(nm,'gain',ms(g[w]),'h',ms(h[w]),'| ON',ms(g[w&o]),ms(h[w&o]),'OFF',ms(g[w&~o]),ms(h[w&~o]), stats.ttest_ind(g[w&o],g[w&~o]).pvalue.round(4),stats.ttest_ind(h[w&o],h[w&~o]).pvalue.round(4))
sse=[];r2=[]
for x in C:
    t=x['sf_tuning'];f=x['sf_curvefit'];y=np.interp(t[:,0],f[:,0],f[:,1]);sse.append(((y-t[:,1])**2).sum()/t[:,1].max()**2);r2.append(1-((y-t[:,1])**2).sum()/((t[:,1]-t[:,1].mean())**2).sum())
sse=np.array(sse);r2=np.array(r2);sp=S('sf_preferred');sc=S('sf_cutoff')
for th in (.02,.03,.04,.05,.06,.1): 
    w=sse<th;print('sf sse<',th,w.sum(),'lp',(sp[w]==0).sum(),(sp[w]<=.02).sum(),q(sp[w&(sp>0)]),q(sc[w&(sp>0)]))
print('r2 near',[(t,(r2>=t).sum()) for t in (.94,.945,.947,.95)])
w=r2>=.93; print(np.sort(r2)[::-1][85:100])
E
$TMPDIR/v/bin/python $TMPDIR/s6.py
```

```
Exit code 1
  File "/tmp/claude-1001/s6.py", line 4
    e=np.array([];) if 0 else np.array([x['c_fit']['lmserror'][0,0].flat[0] if x['c_fit'].size else np.nan for x in C])
                 ^
SyntaxError: invalid syntax
```

**Agent calls Bash**

```bash
sed -i 's/^e=np.array(\[\];) if 0 else /e=/' $TMPDIR/s6.py; $TMPDIR/v/bin/python $TMPDIR/s6.py
```

```
on 87 88
e<.05 gain (128, np.float64(5.3864), np.float64(1.0713), np.float64(-0.902), np.float64(49.875)) h (128, np.float64(4.9903), np.float64(0.9855), np.float64(0.078), np.float64(49.483)) | ON (64, np.float64(2.8741), np.float64(0.8305), np.float64(0.156), np.float64(48.692)) (64, np.float64(3.1103), np.float64(1.0488), np.float64(0.078), np.float64(49.483)) OFF (64, np.float64(7.8988), np.float64(1.9332), np.float64(-0.902), np.float64(49.875)) (64, np.float64(6.8703), np.float64(1.6442), np.float64(0.181), np.float64(49.066)) 0.0184 0.0561
g range gain (89, np.float64(0.9847), np.float64(0.0383), np.float64(0.156), np.float64(1.653)) h (89, np.float64(0.5186), np.float64(0.023), np.float64(0.078), np.float64(1.261)) | ON (50, np.float64(0.9461), np.float64(0.0518), np.float64(0.156), np.float64(1.633)) (50, np.float64(0.4616), np.float64(0.0287), np.float64(0.078), np.float64(0.835)) OFF (39, np.float64(1.0341), np.float64(0.0565), np.float64(0.226), np.float64(1.653)) (39, np.float64(0.5916), np.float64(0.0345), np.float64(0.181), np.float64(1.261)) 0.2567 0.0045
h range gain (87, np.float64(0.9819), np.float64(0.0393), np.float64(0.156), np.float64(1.781)) h (87, np.float64(0.5129), np.float64(0.0208), np.float64(0.102), np.float64(0.919)) | ON (49, np.float64(0.9456), np.float64(0.0528), np.float64(0.156), np.float64(1.633)) (49, np.float64(0.4695), np.float64(0.0282), np.float64(0.102), np.float64(0.835)) OFF (38, np.float64(1.0287), np.float64(0.0586), np.float64(0.226), np.float64(1.781)) (38, np.float64(0.5689), np.float64(0.0287), np.float64(0.181), np.float64(0.919)) 0.2966 0.0167
both gain (86, np.float64(0.9726), np.float64(0.0386), np.float64(0.156), np.float64(1.653)) h (86, np.float64(0.5089), np.float64(0.0206), np.float64(0.102), np.float64(0.919)) | ON (49, np.float64(0.9456), np.float64(0.0528), np.float64(0.156), np.float64(1.633)) (49, np.float64(0.4695), np.float64(0.0282), np.float64(0.102), np.float64(0.835)) OFF (37, np.float64(1.0083)
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s7.py <<'E'
exec(open('/tmp/claude-1001/load.py').read())
from scipy import stats
q=lambda v:(np.isfinite(v).sum(),np.nanpercentile(v,[0,25,50,75,100]))
sp=S('Spont_mean')
ev=[max(np.nanmax(x[t+'_tuning'][:,1]) if x[t+'_tuning'].size>1 else -1 for t in ('sf','tf','c','d')) for x in C];ev=np.array(ev)
blank=np.array([np.mean(np.concatenate([[z.size for z in x[t+'_spikes'][:,[0,2]].ravel()] for t in ('sf','tf','c','d') if x[t+'_spikes'].size])) for x in C])
for nm,s in (('Spont',sp),('blank',blank)):
    b=(s*ev).sum()/(s*s).sum();rr=((ev-b*s)**2).sum()
    print(nm,q(s),(s<5).sum(),'ev',q(ev),(ev>35).sum(),(ev>s).sum(),'slope',b,'R2',1-rr/((ev-ev.mean())**2).sum(),1-rr/(ev**2).sum(),stats.pearsonr(s,ev)[0]**2)
for t in ('sf','tf','c','d'):
    e=np.array([np.nanmax(x[t+'_tuning'][:,1]) if x[t+'_tuning'].size>1 else np.nan for x in C]);print(t,q(e),(e<sp).sum())
f=[x['f_spikes'] for x in C];fi=S('f_transient_index')
def rate(y,n,w):
    s=y[n][0,0];v=np.concatenate([a.ravel() for a in s.ravel()]);return ((v>=w[0])&(v<w[1])).sum()/s.size/(w[1]-w[0])
idx={}
for k,x in enumerate(C):
    if not x['f_spikes'].size: continue
    y=x['f_spikes'];T=.6 if y['spk_on'][0,0].shape[0]==400 else 1.0
    H={}
    for n in ('spk_on','spk_off'):
        H[n]=[rate(y,n,(0,.05))/max(rate(y,n,(.05,T)),1e-9)]
        v=np.concatenate([a.ravel() for a in y[n][0,0].ravel()]);h=np.histogram(v,np.arange(0,T+.001,.05))[0].astype(float)
        i=h[:-1].argmax();H[n]+= [h[i]/max(h[i+1:].mean(),1e-9), h.max()/max(np.delete(h,h.argmax()).mean(),1e-9),v.max(),h]
    idx[k]=H
    if len(idx)<16 or 40<len(idx)<52: print(k,T,fi[k].round(3),{n:[np.round(z,3) for z in H[n][:4]] for n in H},H['spk_on'][4][:12],H['spk_off'][4][:12])
E
$TMPDIR/v/bin/python $TMPDIR/s7.py
```

```
Spont (np.int64(185), array([ 0.0912,  0.8805,  1.9779,  4.2205, 20.703 ])) 149 ev (np.int64(185), array([ 1.4649,  6.717 , 12.0586, 19.4127, 43.775 ])) 7 185 slope 3.2718150121415324 R2 0.13059963381512296 0.7250180025999566 0.4754530562720091
blank (np.int64(185), array([ 0.0913,  0.8702,  1.8798,  4.2163, 21.0889])) 148 ev (np.int64(185), array([ 1.4649,  6.717 , 12.0586, 19.4127, 43.775 ])) 7 185 slope 3.2604972095198064 R2 0.12318801165291915 0.7226737861199468 0.48064363845223
sf (np.int64(185), array([ 0.6193,  4.2262,  9.1228, 15.649 , 36.3002])) 4
tf (np.int64(185), array([ 0.9647,  4.6984,  9.754 , 16.3638, 41.9282])) 0
c (np.int64(131), array([ 0.786 ,  5.3379,  9.4183, 17.7716, 43.775 ])) 3
d (np.int64(139), array([ 1.1671,  4.0612,  8.9798, 15.5538, 33.7755])) 2
0 0.6 3.6 {'spk_on': [np.float64(3.437), np.float64(3.437), np.float64(3.437), np.float64(0.601)], 'spk_off': [np.float64(3.338), np.float64(3.338), np.float64(3.338), np.float64(0.6)]} [862. 646. 146. 303. 251. 194. 194. 209. 219. 211. 187. 199.] [966. 521. 615. 703. 475. 249. 104.  79. 105.  89. 113. 130.]
1 0.6 1.983 {'spk_on': [np.float64(2.164), np.float64(4.521), np.float64(3.229), np.float64(0.601)], 'spk_off': [np.float64(1.337), np.float64(4.469), np.float64(3.391), np.float64(0.601)]} [ 765.  730. 1056.  792.  389.  235.  172.  119.  106.   99.   89.  101.] [ 98. 164. 213.  50.   7.   2.  10.   8.  33.  63. 110. 146.]
2 0.6 3.962 {'spk_on': [np.float64(2.406), np.float64(2.406), np.float64(2.406), np.float64(0.601)], 'spk_off': [np.float64(3.817), np.float64(5.904), np.float64(4.185), np.float64(0.567)]} [252. 158.  81.  90. 134.  90. 131. 108. 115.  77.  78.  90.] [229. 245. 221. 123.  30.  14.   3.   8.   5.   4.   4.   3.]
3 0.6 2.914 {'spk_on': [np.float64(1.669), np.float64(3.416), np.float64(3.122), np.float64(0.601)], 'spk_off': [np.float64(2.927), np.float64(2.927), np.float64(2.927), np.float64(0.601)]} [ 659. 1106.  693.  209.  292.  341.  288.  305.  278.  286.  275.  271.] 
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s8.py <<'E'
exec(open('/tmp/claude-1001/load.py').read())
names=[str(x['name'][0]) for x in C];ex=[n.split(' - ')[1] for n in names]
# concatenated spikes on virtual clock from all shared sets
def tr(x):
    o=[];off=0
    for t,T in (('sf',10),('tf',17),('c',10),('d',10)):
        s=x[t+'_spikes']
        if not s.size: continue
        for i in range(s.shape[0]):
            for r in range(s.shape[2]):
                for j in range(3):
                    if s[i,j,r].size:o.append(s[i,j,r].ravel().astype(float)+off)
                off+=T
    return np.sort(np.concatenate(o)),off
TR=[tr(x) for x in C];res=[]
for a in range(185):
    for b in range(a+1,185):
        if TR[a][1]!=TR[b][1] and ex[a]==ex[b]: print('len mismatch',a,b)
        A,B=TR[a][0],TR[b][0]
        i=np.searchsorted(B,A);d=np.minimum(np.abs(A-B[np.clip(i,0,len(B)-1)]),np.abs(A-B[np.clip(i-1,0,len(B)-1)]))
        n=(d<=.0005).sum();e=len(A)*len(B)/min(TR[a][1],TR[b][1])*.001
        res.append((n/min(len(A),len(B)),n,e,a,b,ex[a]==ex[b],len(A),len(B)))
res.sort(reverse=True)
for r in res[:15]: print([np.round(z,3) if isinstance(z,float) else z for z in r],names[r[3]],names[r[4]])
print('across sessions top',[r[:5] for r in res if not r[5]][:3])
isi=np.array([(np.diff(t[0])<.001).mean() for t in TR]);print('isi<1ms',np.percentile(isi,[50,90,100]),np.where(isi>.01)[0])
print('duplicate spikes',sum((np.diff(t[0])==0).sum() for t in TR))
E
$TMPDIR/v/bin/python $TMPDIR/s8.py
```

```
[np.float64(0.784), np.int64(6991), np.float64(45.197), 61, 63, True, 11962, 8917] ID:10. ch5-4 - m0711_mea1 ID:13. ch6-3 - m0711_mea1
[np.float64(0.659), np.int64(7767), np.float64(148.429), 23, 24, True, 11786, 29721] ID:21. ch9-9 - m0713_mea2 ID:24. ch10-6 - m0713_mea2
[np.float64(0.53), np.int64(8160), np.float64(169.182), 50, 54, True, 27034, 15395] ID:18. ch7-3 - m0712_mea1 ID:30. ch13-3 - m0712_mea1
[np.float64(0.464), np.int64(4888), np.float64(88.726), 95, 96, True, 19859, 10544] ID:5. ch3-5 - m0704_mea2 ID:6. ch4-2 - m0704_mea2
[np.float64(0.458), np.int64(1876), np.float64(29.664), 169, 170, True, 4096, 9270] ID:8. ch2-10 - m0679_mea2 ID:10. ch3-7 - m0679_mea2
[np.float64(0.452), np.int64(4034), np.float64(130.116), 57, 63, True, 34437, 8917] ID:4. ch3-6 - m0711_mea1 ID:13. ch6-3 - m0711_mea1
[np.float64(0.373), np.int64(4462), np.float64(174.549), 57, 61, True, 34437, 11962] ID:4. ch3-6 - m0711_mea1 ID:10. ch5-4 - m0711_mea1
[np.float64(0.343), np.int64(1653), np.float64(21.612), 151, 153, True, 5744, 4816] ID:10. ch6-5 - m0680_mea1 ID:13. ch8-3 - m0680_mea1
[np.float64(0.245), np.int64(2302), np.float64(137.223), 57, 58, True, 34437, 9404] ID:4. ch3-6 - m0711_mea1 ID:5. ch4-6 - m0711_mea1
[np.float64(0.243), np.int64(1958), np.float64(47.172), 19, 20, True, 8042, 13843] ID:2. ch1-3 - m0713_mea2 ID:4. ch2-6 - m0713_mea2
[np.float64(0.238), np.int64(316), np.float64(2.478), 142, 144, True, 2387, 1329] ID:16. ch9-2 - m0680_mea3 ID:22. ch12-5 - m0680_mea3
[np.float64(0.216), np.int64(3778), np.float64(205.29), 46, 48, True, 17506, 28848] ID:1. ch1-3 - m0712_mea1 ID:9. ch3-5 - m0712_mea1
[np.float64(0.215), np.int64(789), np.float64(19.656), 164, 166, True, 3673, 6850] ID:15. ch14-2 - m0679_mea3 ID:19. ch16-7 - m0679_mea3
[np.float64(0.209), np.int64(1901), np.float64(114.703), 24, 26, True, 29721, 9108] ID:24. ch10-6 - m0713_mea2 ID:37. ch14-7 - m0713_mea2
[np.float64(0.204), np.int64(5401), np.float64(385.578), 57, 59, True, 34437, 26424] ID:4. ch3-6 - m07
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s9.py <<'E'
exec(open('/tmp/claude-1001/load.py').read())
from scipy import stats
q=lambda v:(np.isfinite(v).sum(),np.nanpercentile(v,[0,25,50,75,100]))
sp=S('Spont_mean')
E={t:np.array([np.nanmax(x[t+'_tuning'][:,1]) if x[t+'_tuning'].size>1 else np.nan for x in C]) for t in ('sf','tf','c','d')}
import itertools
for r in (1,2,3,4):
  for c in itertools.combinations(E,r):
    ev=np.nanmax([E[t] for t in c],0);d=ev-sp;ok=np.isfinite(d);d=d[ok];s=sp[ok]
    b=(s*d).sum()/(s*s).sum();print(c,ok.sum(),q(d),'d>s',(d>s).sum(),'b',b.round(3),'R2',(1-((d-b*s)**2).sum()/((d-d.mean())**2).sum()).round(3),(stats.pearsonr(s,d)[0]**2).round(3))
mt=[np.array([x[t+'_tuning'][:,1].mean() for x in C]) for t in ('sf','tf')];print('mean over conds',q(mt[0]),q(mt[1]))
exec(open('/tmp/claude-1001/s8.py').read().split('TR=[')[0].split('\n',1)[1])
for a,b in ((61,63),(23,24),(50,54),(95,96),(169,170),(57,63),(57,61),(151,153),(57,58),(19,20),(142,144)):
    A,B=tr(C[a])[0],tr(C[b])[0]
    d=np.concatenate([B[np.searchsorted(B,t-.01):np.searchsorted(B,t+.01)]-t for t in A])*1000
    h,e=np.histogram(d,np.arange(-10.05,10.1,.1));i=h.argmax()
    sa,sb=C[a]['rf_sta_lat'],C[b]['rf_sta_lat']
    print(a,b,len(A),len(B),'peak lag ms',(e[i]+.05).round(2),'n in peak bin',h[i],'+-0.2ms',(np.abs(d-e[i]-.05)<.25).sum(),'baseline/bin',np.median(h),'STA r',np.corrcoef(sa.ravel(),sb.ravel())[0,1].round(3), 'gap', np.diff(np.sort(np.r_[A]))[...].min()*1000, np.diff(B).min()*1000)
E
$TMPDIR/v/bin/python $TMPDIR/s9.py
```

```
/tmp/claude-1001/s9.py:9: RuntimeWarning: All-NaN axis encountered
  ev=np.nanmax([E[t] for t in c],0);d=ev-sp;ok=np.isfinite(d);d=d[ok];s=sp[ok]
('sf',) 185 (np.int64(185), array([-5.1231,  2.625 ,  6.6654, 10.9594, 34.5087])) d>s 158 b 1.561 R2 -0.32 0.099
('tf',) 185 (np.int64(185), array([ 0.3754,  3.3371,  6.9104, 11.711 , 38.6689])) d>s 167 b 1.881 R2 -0.112 0.205
('c',) 131 (np.int64(131), array([-1.8   ,  3.46  ,  6.7713, 12.9147, 28.2061])) d>s 113 b 1.674 R2 -0.11 0.212
('d',) 139 (np.int64(139), array([-0.1518,  2.8956,  5.5537, 10.6529, 29.026 ])) d>s 114 b 1.261 R2 -0.346 0.116
('sf', 'tf') 185 (np.int64(185), array([ 0.6402,  4.6366,  8.6603, 14.9731, 38.6689])) d>s 174 b 2.124 R2 -0.33 0.174
('sf', 'c') 185 (np.int64(185), array([-1.0331,  4.1707,  7.852 , 13.8041, 34.5087])) d>s 169 b 2.0 R2 -0.224 0.197
('sf', 'd') 185 (np.int64(185), array([-0.1518,  3.9963,  7.7867, 12.9856, 34.5087])) d>s 172 b 1.822 R2 -0.407 0.143
('tf', 'c') 185 (np.int64(185), array([ 0.3754,  3.6858,  7.2961, 12.3607, 38.6689])) d>s 171 b 2.035 R2 -0.138 0.226
('tf', 'd') 185 (np.int64(185), array([ 0.3754,  3.7521,  7.2961, 12.5809, 38.6689])) d>s 171 b 1.985 R2 -0.147 0.217
('c', 'd') 139 (np.int64(139), array([-0.1518,  3.7863,  7.2419, 13.6152, 29.026 ])) d>s 127 b 1.817 R2 -0.156 0.242
('sf', 'tf', 'c') 185 (np.int64(185), array([ 0.6402,  4.8058,  9.3128, 16.0117, 38.6689])) d>s 176 b 2.221 R2 -0.329 0.188
('sf', 'tf', 'd') 185 (np.int64(185), array([ 0.6402,  4.9696,  8.9917, 15.5773, 38.6689])) d>s 177 b 2.189 R2 -0.348 0.181
('sf', 'c', 'd') 185 (np.int64(185), array([-0.1518,  4.4263,  8.3577, 14.1739, 34.5087])) d>s 174 b 2.08 R2 -0.266 0.205
('tf', 'c', 'd') 185 (np.int64(185), array([ 0.3754,  4.2089,  7.368 , 13.5333, 38.6689])) d>s 173 b 2.103 R2 -0.154 0.231
('sf', 'tf', 'c', 'd') 185 (np.int64(185), array([ 0.6402,  4.9699,  9.4025, 16.0117, 38.6689])) d>s 178 b 2.272 R2 -0.337 0.194
mean over conds (np.int64(185), array([ 0.2763,  2.0937,  4.4875,  8.3843, 
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s10.py <<'E'
exec(open('/tmp/claude-1001/load.py').read())
fi=S('f_transient_index');K=[k for k in range(185) if C[k]['f_spikes'].size and fi[k]>0]
H={}
for k in K:
    y=C[k]['f_spikes']
    for n in ('spk_on','spk_off','spk_onoff','spk_offon'):
        v=np.concatenate([a.ravel() for a in y[n][0,0].ravel()]);H[k,n]=np.histogram(v,np.arange(0,2.0001,.01))[0].astype(float)
f=np.array([fi[k] for k in K]);T=np.array([60 if C[k]['f_spikes']['spk_on'][0,0].shape[0]==400 else 100 for k in K])
best=[]
def test(nm,v):
    v=np.array(v);r=v/f;best.append((np.mean(np.abs(r-1)<.02),np.corrcoef(np.argsort(np.argsort(v)),np.argsort(np.argsort(f)))[0,1],np.nanmedian(r),nm))
def g(h,s,w,t0,Te,how):
    if how=='after': rest=h[s+w:Te]
    elif how=='all': rest=h[t0:Te]
    else: rest=np.r_[h[t0:s],h[s+w:Te]]
    return h[s:s+w].mean()/max(rest.mean() if len(rest) else 0,1e-9)
for how in ('after','other','all'):
  for w in (1,2,5,10):
    for t0 in (0,2,3,4,5):
      for Tend in ('T',60,50,40,30):
        R={}
        for sel in ('peak','start','peakgrid'):
          for n in ('spk_on','spk_off'):
            o=[]
            for i,k in enumerate(K):
                Te=T[i] if Tend=='T' else Tend;h=H[k,n][:Te]
                if sel=='start': s=t0
                elif sel=='peak': 
                    c=np.convolve(h,np.ones(w),'valid')[t0:];s=t0+c.argmax()
                else:
                    c=h[t0:t0+(len(h)-t0)//w*w].reshape(-1,w).sum(1);s=t0+w*c.argmax()
                o.append(g(h,s,w,t0,Te,how))
            R[sel,n]=np.array(o)
          a,b=R[sel,'spk_on'],R[sel,'spk_off'];nm=(how,w,t0,Tend,sel)
          test(nm+('on',),a);test(nm+('off',),b);test(nm+('max',),np.maximum(a,b));test(nm+('min',),np.minimum(a,b));test(nm+('mean',),(a+b)/2)
          no=np.array([H[k,'spk_on'].max() for k in K])>np.array([H[k,'spk_off'].max() for k in K]);test(nm+('pref',),np.where(no,a,b))
best.sort(key=lambda z:-z[0]);print(*best[:12],sep='\n');best.sort(key=lambda z:-z[1]);print(*best[:12],sep='\n')
E
$TMPDIR/v/bin/python $TMPDIR/s10.py; date -u
```

```
(np.float64(0.11811023622047244), np.float64(0.25627460629921256), np.float64(1.4614475317036684), ('after', 5, 0, 'T', 'peak', 'off'))
(np.float64(0.11811023622047244), np.float64(0.26743532058492686), np.float64(1.3619644715736212), ('after', 5, 0, 'T', 'peak', 'pref'))
(np.float64(0.11023622047244094), np.float64(0.21012607799025118), np.float64(1.0899393920048515), ('after', 5, 0, 'T', 'peak', 'min'))
(np.float64(0.11023622047244094), np.float64(0.3629839238845144), np.float64(1.2446808510638296), ('after', 5, 0, 60, 'peak', 'pref'))
(np.float64(0.10236220472440945), np.float64(0.32390677727784023), np.float64(1.3019859292902307), ('after', 5, 0, 60, 'peak', 'off'))
(np.float64(0.10236220472440945), np.float64(0.3107365485564304), np.float64(1.2137613688500257), ('other', 5, 0, 'T', 'peak', 'off'))
(np.float64(0.09448818897637795), np.float64(0.2906296869141357), np.float64(1.0361884398233552), ('after', 5, 0, 60, 'peak', 'min'))
(np.float64(0.08661417322834646), np.float64(0.38720941132358455), np.float64(2.050601250034374), ('after', 5, 0, 'T', 'peak', 'max'))
(np.float64(0.08661417322834646), np.float64(0.4685332302212223), np.float64(1.8588571036038581), ('after', 5, 0, 60, 'peak', 'max'))
(np.float64(0.08661417322834646), np.float64(0.3709341019872515), np.float64(1.1734446759798747), ('other', 5, 0, 60, 'peak', 'off'))
(np.float64(0.08661417322834646), np.float64(0.36729002624671914), np.float64(0.9736742992537206), ('all', 2, 2, 60, 'peakgrid', 'min'))
(np.float64(0.08661417322834646), np.float64(0.41719980314960625), np.float64(0.9960181800093615), ('all', 2, 3, 30, 'peak', 'max'))
(np.float64(0.03937007874015748), np.float64(0.5533605174353206), np.float64(1.4288442915303052), ('other', 1, 0, 40, 'peak', 'mean'))
(np.float64(0.03937007874015748), np.float64(0.5533605174353206), np.float64(1.4288442915303052), ('other', 1, 0, 40, 'peakgrid', 'mean'))
(np.float64(0.015748031496062992), np.float64(0.5523352549681289), np.float64(1.3244022593351579), ('all'
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "dryad\|/tmp\|local path\|literal\|argparse\|def \|tag" tools/entry.py | head -120; ls schemas; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata']);
for c in n['cells'][:7]: print('---',c['cell_type'],c['metadata'],''.join(c['source'])[:2500])
for c in n['cells'][-2:]: print('---',c['cell_type'],c['metadata'],''.join(c['source'])[:3000])
E
```

```
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
22:- no notebook or helper embeds a large literal array or an encoded image, or
47:import argparse
71:MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"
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
239:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/tang-2016; cat > entries/tang-2016/lgn.py <<'E'
"""Mouse LGN recordings of Tang et al. (2016), DRYAD:b2t22: loading, tuning fits and response measures.

Every function says where its method comes from: the claim's criterion (claims/tang-2016.yaml, which cites
the paper), a passage of the paper, an assumption, or a standard choice that cannot change a result.

Units: rates in spikes/s, times in s from the start of the trial (the grating starts at 1 s), spatial
frequency in c/deg, temporal frequency in Hz, contrast from 0 to 1, positions and radii in deg.
"""
import hashlib
import re

import numpy as np
import pandas as pd
import scipy.io
from scipy.optimize import least_squares

PATH = "/tmp/dryad/b2t22/2614/cells.mat"  # version 2614, staged from Dryad (docs/archives/dryad.md)
MD5 = "097ca093b6b4ec21489cb21e2212769b"  # the digest Dryad's file list gives
SETS = {"sf": 7.0, "tf": 14.0, "c": 7.0, "d": 7.0}  # grating duration in s (Table 1)


# ---------------------------------------------------------------- loading

def load(path=PATH):
    """The struct array `cells`, one record per unit, after checking the file's digest."""
    with open(path, "rb") as f:
        digest = hashlib.md5(f.read()).hexdigest()
    assert digest == MD5, digest
    return scipy.io.loadmat(path)["cells"][0]


def scalar(cells, name):
    """A stored per-unit number as an array (NaN where the field is empty)."""
    return np.array([float(c[name].flat[0]) if c[name].size else np.nan for c in cells])


def has(c, s):
    return c[s + "_spikes"].size > 0


def tuning(c, s):
    """Stored (parameter, mean rate, SEM) of one stimulus set, or None when the unit was not given it."""
    t = c[s + "_tuning"]
    return t if t.shape[0] > 1 else None


def counts(c, s):
    """Spike counts, parameter x (blank before, grating, blank after) x repeat."""
    return np.array([[[r.size for r in p] for p in q] for q in c[s + "_spikes"]])


def session_table(cells):
    names = [str(c["name"][0]) for c in cells]
    exp = [n.split(" - ")[1] for n in names]
    return pd.DataFrame({"name": names, "session": exp, "mouse": [e.split("_")[0] for e in exp]})


def blank_rate(c):
    """Rate in the 1 s blank screens before and after every grating (reading b of the spontaneous period)."""
    return float(np.mean(np.concatenate([counts(c, s)[:, [0, 2]].ravel() for s in SETS if has(c, s)])))


def polarity(c):
    """Sign of the receptive field centre in the stored spike-triggered average: (at the largest absolute
    deviation, at the stored centre). The background is the median of the map, a standard choice."""
    a = c["rf_sta_lat"] - np.median(c["rf_sta_lat"])
    x, y = c["rf_center"][0]
    i, j = np.abs(c["rf_xdeg"][0] - x).argmin(), np.abs(c["rf_ydeg"][0] - y).argmin()
    return np.sign(a.flat[np.abs(a).argmax()]), np.sign(a[i, j])


def fit_rf(c, step=3):
    """2D Gaussian (Eq. 1, read as the usual Gaussian) fitted to the stored average less its median, from
    its largest deviation, on every third pixel (1.6 deg; standard choices). Returns xc, yc, sx, sy, r2."""
    a = (c["rf_sta_lat"] - np.median(c["rf_sta_lat"]))[::step, ::step]
    x, y = c["rf_xdeg"][0][::step], c["rf_ydeg"][0][::step]
    X, Y = np.meshgrid(x, y, indexing="ij")
    k = np.unravel_index(np.abs(a).argmax(), a.shape)
    scale = abs(a[k])

    def model(p):
        return p[0] * np.exp(-(X - p[1]) ** 2 / (2 * p[3] ** 2) - (Y - p[2]) ** 2 / (2 * p[4] ** 2))

    best = min((least_squares(lambda p: (model(p) - a / scale).ravel(),
                              [np.sign(a[k]), x[k[0]], y[k[1]], s, s],
                              bounds=([-5, x[0] - 20, y[0] - 20, 0.5, 0.5], [5, x[-1] + 20, y[-1] + 20, 60, 60]))
                for s in (3, 7, 12)), key=lambda r: r.cost)
    return (*best.x[1:5], 1 - 2 * best.cost / ((a / scale - (a / scale).mean()) ** 2).sum())


# ---------------------------------------------------------------- tuning fits

def r2(y, pred):
    """Share of the variance of the mean tuning curve explained by the fit."""
    return 1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum()


def nsse(y, pred):
    """Summed squared error of the rates divided by their peak: the `lmserror` of the stored fits."""
    return ((y - pred) ** 2).sum() / y.max() ** 2


def dog(v, p):
    """Eq. 2. p = b, kc, ks, rc, rs."""
    b, kc, ks, rc, rs = p
    return b + (kc - b) * (np.exp(-(np.pi * rc * v) ** 2) - ks * np.exp(-(np.pi * rs * v) ** 2))


def two_half(w, p):
    """Eqs. 3 and 4 with one s, as printed. p = b1, b2, a, p, s."""
    b1, b2, a, pk, s = p
    b = np.where(w < pk, b1, b2)
    return b + (a - b) * np.exp(-((pk - w) / s) ** 2)


def hyper(c, p):
    """Eq. 5. p = b, Rmax, n, h."""
    b, rm, n, h = p
    c = np.asarray(c, float)
    return b + (rm - b) / (1 + (h / np.maximum(c, 1e-12)) ** n)


def _starts(y, designs, keep):
    """Linear least squares for each pair of shape parameters; the best few, as (shape, coefficients)."""
    out = []
    for shape, D in designs:
        k = np.linalg.lstsq(D, y, rcond=None)[0]
        out.append((((D @ k - y) ** 2).sum(), shape, k))
    out.sort(key=lambda t: t[0])
    return [(s, k) for _, s, k in out[:keep]]


def _fit(model, x, y, starts, lo, hi):
    """Best of several bounded least-squares fits to the peak-normalised rates (normalising does not change
    the variance explained). Several starts and the best fit kept: standard choice (claims file, Fits)."""
    lo, hi = np.array(lo, float), np.array(hi, float)
    best = None
    for p0 in starts:
        p0 = np.clip(p0, lo + 1e-6, hi - 1e-6)
        try:
            r = least_squares(lambda p: model(x, p) - y, p0, bounds=(lo, hi), max_nfev=400, x_scale="jac")
        except ValueError:
            continue
        if best is None or r.cost < best.cost:
            best = r
    return best.x


BIG = 50.0  # outer bound of the free parameters on peak-normalised rates; the stored contrast fits end at 50


def fit_sf(t, nonneg=True):
    """Eq. 2 by least squares. nonneg holds kc, ks, rc and rs at or above zero."""
    v, y = t[:, 0], t[:, 1] / t[:, 1].max()
    R = np.geomspace(0.3, 60, 18)
    des = [((rc, rs), np.c_[np.ones(10), np.exp(-(np.pi * rc * v) ** 2), -np.exp(-(np.pi * rs * v) ** 2)])
           for rc in R for rs in R if rs != rc]
    st = [[k[0], k[0] + k[1], k[2] / k[1] if abs(k[1]) > 1e-9 else 0, *s] for s, k in _starts(y, des, 8)]
    lo = [-BIG, 0 if nonneg else -BIG, 0 if nonneg else -BIG, 0, 0]  # rc and rs enter squared
    p = _fit(dog, v, y, st + [[0.1, 1, 0.3, 5, 15]], lo, [BIG, BIG, BIG, 200, 200])
    p[:2] *= t[:, 1].max()
    return p


def fit_tf(t, inside=True):
    """Eqs. 3 and 4 by least squares, with the peak p held inside 0.3 to 9.6 Hz or left free (0 to 20)."""
    w, y = t[:, 0], t[:, 1] / t[:, 1].max()
    P = np.r_[np.linspace(0.3, 9.6, 32)] if inside else np.linspace(0.05, 14, 40)
    des = []
    for pk in P:
        for s in np.geomspace(0.2, 12, 14):
            g = np.exp(-((pk - w) / s) ** 2)
            low = w < pk
            des.append(((pk, s), np.c_[(1 - g) * low, (1 - g) * ~low, g]))
    st = [[*k, *s] for s, k in _starts(y, des, 10)]
    lo, hi = [-BIG, -BIG, -BIG, 0.3 if inside else 0, 0.05], [BIG, BIG, BIG, 9.6 if inside else 20, 50]
    p = _fit(two_half, w, y, st, lo, hi)
    p[:3] *= t[:, 1].max()
    return p


def fit_c(t, positive=True):
    """Eq. 5 by least squares. positive holds h, n and Rmax above zero."""
    c, y = t[:, 0], t[:, 1] / t[:, 1].max()
    des = [((n, h), np.c_[np.ones(6), 1 / (1 + (h / c) ** n)])
           for n in np.geomspace(0.3, 30, 14) for h in np.geomspace(0.03, 10, 18)]
    st = [[k[0], k[0] + k[1], *s] for s, k in _starts(y, des, 8)]
    lo = [-BIG, 0 if positive else -BIG, 0 if positive else -BIG, 1e-3]  # h to a real power needs h > 0
    p = _fit(hyper, c, y, st, lo, [BIG] * 4)
    p[:2] *= t[:, 1].max()
    return p


# ---------------------------------------------------------------- measures on the fitted curves

SFGRID = np.arange(0, 0.9605, 0.001)  # the grid of the stored spatial frequency fits
TFGRID = np.arange(0.3, 9.6005, 0.005)  # the band presented (Table 1)


def crossings(x, y, level):
    """First x at which y falls to its level after, and before, its peak (NaN when it does not)."""
    i = int(y.argmax())
    out = []
    for idx in (np.arange(i, len(y)), np.arange(i, -1, -1)):
        lev = level(idx) if callable(level) else level
        below = np.where(y[idx] <= lev)[0]
        if not len(below) or below[0] == 0:
            out.append(np.nan)
            continue
        a, b = idx[below[0] - 1], idx[below[0]]
        out.append(x[a] + (lev - y[a]) / (y[b] - y[a]) * (x[b] - x[a]))
    return out


def sf_measures(p):
    """Preferred frequency (peak of the fitted function) and the frequency at 1% of the peak amplitude, for
    the amplitude as (a) the fitted rate and (b) the rate above b."""
    y = dog(SFGRID, p)
    pk = y.max()
    return dict(pref=SFGRID[y.argmax()], cut_a=crossings(SFGRID, y, 0.01 * pk)[0],
                cut_b=crossings(SFGRID, y, p[0] + 0.01 * (pk - p[0]))[0])


def tf_measures(p):
    """Peak in the band, and low50 and high50 for the amplitude as (a) the fitted rate and (b) the rate above
    the baseline of that side."""
    y = two_half(TFGRID, p)
    pk = y.max()
    ha, la = crossings(TFGRID, y, 0.5 * pk)
    hb = crossings(TFGRID, y, p[1] + 0.5 * (pk - p[1]))[0]
    lb = crossings(TFGRID, y, p[0] + 0.5 * (pk - p[0]))[1]
    peak = TFGRID[y.argmax()]
    return dict(pref=peak, p=p[3], low_a=la, high_a=ha, low_b=lb, high_b=hb,
                edge="low" if peak <= 0.3 + 1e-9 else "high" if peak >= 9.6 - 1e-9 else "band")


def c_measures(p):
    """Contrast at 50% of the response at full contrast (1.0) and tangent slope at 20% of it, per unit
    contrast, for the amplitude as (a) the fitted rate and (b) the rate above b."""
    b, rm, n, h = p
    full = float(hyper(1.0, p))
    out = {}
    for tag, base in (("a", 0.0), ("b", b)):
        for f, key in ((0.5, "c50_"), (0.2, "c20_")):
            target = base + f * (full - base)
            q = (target - b) / (rm - b) if rm != b else np.nan  # c^n / (c^n + h^n)
            out[key + tag] = h * (q / (1 - q)) ** (1 / n) if 0 < q < 1 and n > 0 else np.nan
        c = out["c20_" + tag]
        u = (h / c) ** n if np.isfinite(c) else np.nan
        out["gain_" + tag] = (rm - b) * n * u / (c * (1 + u) ** 2) if np.isfinite(c) else np.nan
    return out


# ---------------------------------------------------------------- spikes

def f1_f0(c, i, spont, rate=1.0):
    """(F1 amplitude, F0) of the average response to condition i of the spatial frequency set: the discrete
    Fourier coefficient at the drift frequency of the spike times themselves (no bin), twice its modulus,
    and the mean rate less the spontaneous rate (Methods, Data analysis; Results, Linearity)."""
    s = c["sf_spikes"][i, 1]
    t = np.concatenate([a.ravel() for a in s]).astype(float) - 1.0
    norm = len(s) * SETS["sf"]
    return 2 * abs(np.exp(-2j * np.pi * rate * t).sum()) / norm, len(t) / norm - spont


def selectivity(rates, spont, clip):
    """DSI and OSI (absolute values of Eq. 6) after subtracting the spontaneous rate; clip sets negative
    responses to zero."""
    r = rates - spont
    if clip:
        r = np.maximum(r, 0)
    if r.sum() == 0:
        return np.nan, np.nan
    th = np.deg2rad(np.arange(0, 360, 45))
    return abs((r * np.exp(1j * th)).sum() / r.sum()), abs((r * np.exp(2j * th)).sum() / r.sum())


def flicker(c):
    """Spike times of the two flicker phases pooled over presentations, their number and duration, or None.
    The phase lasts 0.6 s in some sessions and 1.0 s in others, read from the spike times."""
    if not c["f_spikes"].size:
        return None
    out = {}
    for k in ("spk_on", "spk_off"):
        s = c["f_spikes"][k][0, 0]
        out[k] = (np.concatenate([a.ravel() for a in s.ravel()]).astype(float), s.size)
    out["dur"] = 0.6 if max(out["spk_on"][0].max(), out["spk_off"][0].max()) < 0.7 else 1.0
    return out


def transient_index(times, dur, onset):
    """Rate in the first 50 ms of the response over the rate in the rest of it (Methods, Data analysis).
    onset "stimulus": from 0. onset "response": from the 50 ms bin with the largest rise after stimulus
    onset, the bin before being the last of the phase (the phases alternate); an assumption."""
    start = 0.0
    if onset == "response":
        h = np.histogram(times, np.arange(0, dur + 1e-9, 0.05))[0].astype(float)
        start = 0.05 * int(np.diff(np.r_[h[-1], h])[:-1].argmax())
    first = ((times >= start) & (times < start + 0.05)).sum() / 0.05
    rest = (times >= start + 0.05).sum() / (dur - start - 0.05)
    return first / rest if rest > 0 else np.inf


# ---------------------------------------------------------------- units that share spikes

def spike_train(c):
    """All spikes of the four grating sets on one artificial clock (sets, conditions and repeats in file
    order), so that units of one session can be compared, and its length in s."""
    out, off = [], 0.0
    for s, d in SETS.items():
        if has(c, s):
            for q in c[s + "_spikes"]:
                for r in range(q.shape[1]):
                    out += [q[j, r].ravel().astype(float) + off for j in range(3)]
                    off += d + 3
    return np.sort(np.concatenate(out)), off


def shared(a, b, tol=5e-4):
    """Number of spikes of train a that have a spike of train b within tol seconds."""
    i = np.searchsorted(b, a)
    return int((np.minimum(np.abs(a - b[np.clip(i, 0, len(b) - 1)]), np.abs(a - b[np.clip(i - 1, 0, len(b) - 1)])) <= tol).sum())
E
cat > $TMPDIR/t1.py <<'E'
import sys,time,resource;sys.path.insert(0,'entries/tang-2016')
import numpy as np,pandas as pd,lgn
np.set_printoptions(precision=4,suppress=True,linewidth=170)
C=lgn.load();sp=lgn.scalar(C,'Spont_mean')
q=lambda v:(np.isfinite(v).sum(),np.nanpercentile(v,[0,25,50,75,100]).round(4))
t0=time.time();F={}
for k in ((True,'sf1'),(False,'sf0')):F[k[1]]=[lgn.fit_sf(c['sf_tuning'],k[0]) for c in C];print(time.time()-t0)
for k in ((True,'tf1'),(False,'tf0')):F[k[1]]=[lgn.fit_tf(c['tf_tuning'],k[0]) for c in C];print(time.time()-t0)
for k in ((True,'c1'),(False,'c0')):F[k[1]]=[lgn.fit_c(c['c_tuning'],k[0]) if lgn.has(c,'c') else None for c in C];print(time.time()-t0)
import pickle;pickle.dump(F,open('/tmp/claude-1001/F.pkl','wb'))
on=np.array([lgn.polarity(c)[0]>0 for c in C])
for k,f in F.items():
    s=k[:-1];m={'sf':lgn.dog,'tf':lgn.two_half,'c':lgn.hyper}[s]
    R=np.array([lgn.r2(c[s+'_tuning'][:,1],m(c[s+'_tuning'][:,0],p)) if p is not None else np.nan for c,p in zip(C,f)])
    N=np.array([lgn.nsse(c[s+'_tuning'][:,1],m(c[s+'_tuning'][:,0],p)) if p is not None else np.nan for c,p in zip(C,f)])
    print('=====',k,'r2>=.95',(R>=.95).sum(),'nsse<.05',(N<.05).sum())
    mm={'sf':lgn.sf_measures,'tf':lgn.tf_measures,'c':lgn.c_measures}[s]
    M=pd.DataFrame([mm(p) if p is not None else {} for p in f])
    for nm,w in (('r2',R>=.95),('nsse',N<.05)):
        D=M[w]
        if s=='sf':
            lp=D.pref<=.02;meas=np.array([c['sf_tuning'][:,1].argmax()==0 for c in C])[w]
            print(nm,'lp',lp.sum(),meas.sum(),'pref',q(D.pref[~lp]),q(D.pref[~meas]),'cut',q(D.cut_a[~lp]),q(D.cut_b[~lp]),q(D.cut_b[~meas]))
        if s=='tf':
            print(nm,D.edge.value_counts().to_dict())
            for r in 'ab':
                lo,hi=D['low_'+r].notna(),D['high_'+r].notna();print('  50',r,'band',(lo&hi).sum(),'low',(~lo&hi).sum(),'high',(lo&~hi).sum(),'none',(~lo&~hi).sum())
                B=D[D.edge=='band'];print('   ',q(B['high_'+r]),q(B['low_'+r]),q(B['high_'+r]-B['low_'+r]),'pref',q(B.pref))
        if s=='c':
            print(nm,*[(x,D[x].mean().round(3),D[x].sem().round(3),D[x].median().round(3),q(D[x])) for x in ('c50_a','c50_b','gain_a','gain_b')],sep='\n   ')
            P=np.array([p for p,z in zip(f,w) if z]);print('dec',(P[:,1]<P[:,0]).sum(),'h',q(P[:,3]))
print('rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3)
E
OPENBLAS_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/t1.py
```

```
/tmp/claude-1001/v/lib/python3.12/site-packages/numpy/lib/_nanfunctions_impl.py:1396: RuntimeWarning: All-NaN slice encountered
  return _nanquantile_unchecked(
58.89884042739868
117.07253074645996
132.24792671203613
148.4245548248291
164.0543918609619
179.66680765151978
===== sf1 r2>=.95 71 nsse<.05 79
r2 lp 19 25 pref (np.int64(52), array([0.022 , 0.026 , 0.0305, 0.041 , 0.153 ])) (np.int64(46), array([0.    , 0.026 , 0.0315, 0.041 , 0.153 ])) cut (np.int64(0), array([nan, nan, nan, nan, nan])) (np.int64(52), array([0.0609, 0.1168, 0.1499, 0.2068, 0.4502])) (np.int64(45), array([0.0891, 0.1369, 0.1578, 0.2314, 0.4813]))
nsse lp 24 28 pref (np.int64(55), array([0.022, 0.026, 0.032, 0.042, 0.153])) (np.int64(51), array([0.   , 0.026, 0.032, 0.041, 0.153])) cut (np.int64(0), array([nan, nan, nan, nan, nan])) (np.int64(54), array([0.0609, 0.1239, 0.1543, 0.216 , 0.5453])) (np.int64(48), array([0.0891, 0.1341, 0.1636, 0.2321, 0.5453]))
===== sf0 r2>=.95 85 nsse<.05 97
r2 lp 39 36 pref (np.int64(46), array([0.022 , 0.026 , 0.0335, 0.0425, 0.153 ])) (np.int64(49), array([0.   , 0.023, 0.03 , 0.041, 0.153])) cut (np.int64(0), array([nan, nan, nan, nan, nan])) (np.int64(46), array([0.0609, 0.1218, 0.1499, 0.2076, 0.4502])) (np.int64(46), array([0.0891, 0.1373, 0.1844, 0.305 , 0.8246]))
nsse lp 49 43 pref (np.int64(48), array([0.022 , 0.026 , 0.0335, 0.0442, 0.153 ])) (np.int64(54), array([0.    , 0.0193, 0.03  , 0.0402, 0.153 ])) cut (np.int64(0), array([nan, nan, nan, nan, nan])) (np.int64(47), array([0.0609, 0.1316, 0.1578, 0.2133, 0.4502])) (np.int64(48), array([0.0891, 0.1372, 0.188 , 0.3066, 0.9151]))
===== tf1 r2>=.95 61 nsse<.05 106
r2 {'band': 57, 'low': 3, 'high': 1}
  50 a band 42 low 8 high 10 none 1
    (np.int64(47), array([2.6154, 5.6111, 7.0106, 8.051 , 9.5897])) (np.int64(51), array([0.3257, 0.6031, 0.8922, 1.0948, 1.8945])) (np.int64(42), array([2.2568, 4.8999, 6.1375, 7.023 , 9.1345])) pref (np.int64(57), array([0.59 , 2.225, 3.055, 3.475, 6.115]))
  50 b
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
p='entries/tang-2016/lgn.py';s=open(p).read()
a=s.index("def _starts(");b=s.index("# ---------------------------------------------------------------- measures on")
new='''# Each function is linear in its rates once two shape parameters are fixed, so the fit solves the linear part
# exactly and searches the two shapes: a grid over their range, then a bounded least-squares refinement from
# the best grid points, keeping the best (several starts, the claims file's standard choice). Rates are divided by
# the peak first, which changes no variance explained.

def _search(x, y, design, solve, g1, g2, keep=4):
    """Best (shape 1, shape 2, linear coefficients). Shapes are searched on a log scale inside the grid."""
    def resid(q):
        return solve(design(x, *np.exp(q)), y)[1]

    grid = [(float((resid(np.log([u, v])) ** 2).sum()), u, v) for u in g1 for v in g2]
    grid.sort()
    lo, hi = np.log([g1[0], g2[0]]) - 1e-9, np.log([g1[-1], g2[-1]]) + 1e-9
    best = grid[0]
    for _, u, v in grid[:keep]:
        r = least_squares(resid, np.clip(np.log([u, v]), lo, hi), bounds=(lo, hi), max_nfev=60)
        if 2 * r.cost < best[0]:
            best = (2 * r.cost, *np.exp(r.x))
    return best[1], best[2], solve(design(x, best[1], best[2]), y)[0]


def _lsq(D, y):
    k = np.linalg.lstsq(D, y, rcond=1e-10)[0]
    return k, D @ k - y


def _dog_design(v, rc, rs):  # columns for kc, A = kc - b and A ks
    return np.c_[np.ones(len(v)), np.exp(-(np.pi * rc * v) ** 2) - 1, -np.exp(-(np.pi * rs * v) ** 2)]


def _dog_nonneg(D, y):
    """kc >= 0 and ks >= 0, with A = kc - b of either sign (A and A ks then share their sign)."""
    best = None
    for sign in (1, -1):
        S = D * [1, sign, sign]
        k, res = nnls(S, y)
        if best is None or res < best[0]:
            best = (res, k * [1, sign, sign], S @ k - y)
    return best[1], best[2]


def _two_half_design(w, p, s):
    g, low = np.exp(-((p - w) / s) ** 2), w < p
    return np.c_[(1 - g) * low, (1 - g) * ~low, g]


def _hyper_design(c, n, h):
    g = 1 / (1 + (h / c) ** n)
    return np.c_[1 - g, g]


def _hyper_positive(D, y):
    k, r = _lsq(D, y)
    if k[1] < 0:  # Rmax at its bound of zero
        b = (D[:, 0] @ y) / (D[:, 0] @ D[:, 0])
        k = np.array([b, 0.0])
        r = D @ k - y
    return k, r


def fit_sf(t, nonneg=True):
    """Eq. 2 by least squares. nonneg holds kc, ks, rc and rs at or above zero; without it kc and ks are free
    (rc and rs enter squared, so their sign has no meaning). Radii are searched from 0.1 to 100 deg."""
    pk = t[:, 1].max()
    R = np.geomspace(0.1, 100, 22)
    rc, rs, (kc, A, B) = _search(t[:, 0], t[:, 1] / pk, _dog_design, _dog_nonneg if nonneg else _lsq, R, R)
    return np.array([(kc - A) * pk, kc * pk, B / A if A else 0.0, rc, rs])


def fit_tf(t, inside=True):
    """Eqs. 3 and 4 by least squares, with the peak p held inside 0.3 to 9.6 Hz or free from 0.05 to 30 Hz."""
    pk = t[:, 1].max()
    P = np.geomspace(0.3, 9.6, 36) if inside else np.geomspace(0.05, 30, 50)
    p, s, (b1, b2, a) = _search(t[:, 0], t[:, 1] / pk, _two_half_design, _lsq, P, np.geomspace(0.1, 30, 20))
    return np.array([b1 * pk, b2 * pk, a * pk, p, s])


def fit_c(t, positive=True):
    """Eq. 5 by least squares, n from 0.1 to 50 and h from 0.01 to 50 (the stored fits end at 50). positive
    holds Rmax at or above zero, and without it n may be negative as well."""
    pk = t[:, 1].max()
    best = None
    for sign in (1,) if positive else (1, -1):
        n, h, (b, rm) = _search(t[:, 0], t[:, 1] / pk, lambda c, n, h: _hyper_design(c, sign * n, h),
                                _hyper_positive if positive else _lsq,
                                np.geomspace(0.1, 50, 22), np.geomspace(0.01, 50, 28))
        q = np.array([b * pk, rm * pk, sign * n, h])
        cost = ((hyper(t[:, 0], q) - t[:, 1]) ** 2).sum()
        if best is None or cost < best[0] - 1e-12:
            best = (cost, q)
    return best[1]


def _fit_job(job):
    kind, t, flag = job
    return None if t is None else {"sf": fit_sf, "tf": fit_tf, "c": fit_c}[kind](t, flag)


def fit_all(cells, workers=4):
    """The three fits, constrained ("sf", True) and not ("sf", False), for every unit, in parallel."""
    keys = [(s, f) for s in ("sf", "tf", "c") for f in (True, False)]
    jobs = [(s, tuning(c, s), f) for s, f in keys for c in cells]
    with ProcessPoolExecutor(workers) as ex:
        out = list(ex.map(_fit_job, jobs, chunksize=12))
    return {k: out[i * len(cells):(i + 1) * len(cells)] for i, k in enumerate(keys)}


'''
s=s[:a]+new+s[b:]
s=s.replace("import re\n","from concurrent.futures import ProcessPoolExecutor\n").replace("import least_squares","import least_squares, nnls")
open(p,'w').write(s)
E
python3 $TMPDIR/patch.py
cat > $TMPDIR/t2.py <<'E'
import sys,time,pickle;sys.path.insert(0,'entries/tang-2016')
import numpy as np,lgn
C=lgn.load();t0=time.time();F=lgn.fit_all(C);print('fits',time.time()-t0)
pickle.dump(F,open('/tmp/claude-1001/F.pkl','wb'))
M={'sf':lgn.dog,'tf':lgn.two_half,'c':lgn.hyper}
for (s,f),ps in F.items():
    ix=[i for i,p in enumerate(ps) if p is not None]
    R=np.array([lgn.r2(C[i][s+'_tuning'][:,1],M[s](C[i][s+'_tuning'][:,0],ps[i])) for i in ix]);N=np.array([lgn.nsse(C[i][s+'_tuning'][:,1],M[s](C[i][s+'_tuning'][:,0],ps[i])) for i in ix])
    print(s,f,'r2',(R>=.95).sum(),'nsse',(N<.05).sum(),end=' ')
    if s!='tf':
        st=np.array([lgn.r2(C[i][s+'_tuning'][:,1],np.interp(C[i][s+'_tuning'][:,0],C[i][s+'_curvefit'][:,0],C[i][s+'_curvefit'][:,1])) for i in ix])
        w=np.where(st>R+.002)[0];print('stored better',len(w),[(ix[j],st[j].round(3),R[j].round(3)) for j in w[:12]],'stored>.95',(st>=.95).sum(),'mine better by .01',(R>st+.01).sum())
    else: print()
E
OPENBLAS_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/t2.py; date -u
```

```
fits 23.79987359046936
sf True r2 70 nsse 77 stored better 52 [(3, np.float64(0.94), np.float64(0.862)), (7, np.float64(0.924), np.float64(0.868)), (9, np.float64(0.873), np.float64(0.87)), (13, np.float64(0.954), np.float64(0.951)), (44, np.float64(0.989), np.float64(0.864)), (45, np.float64(0.956), np.float64(0.88)), (49, np.float64(0.57), np.float64(0.497)), (50, np.float64(0.728), np.float64(-1.126)), (51, np.float64(0.903), np.float64(0.853)), (52, np.float64(0.843), np.float64(0.716)), (53, np.float64(0.797), np.float64(-0.901)), (55, np.float64(0.728), np.float64(0.652))] stored>.95 83 mine better by .01 8
sf False r2 85 nsse 97 stored better 5 [(13, np.float64(0.954), np.float64(0.951)), (84, np.float64(0.686), np.float64(0.684)), (96, np.float64(0.733), np.float64(0.731)), (111, np.float64(0.869), np.float64(0.861)), (144, np.float64(0.971), np.float64(0.968))] stored>.95 83 mine better by .01 28
tf True r2 61 nsse 106 
tf False r2 61 nsse 106 
c True r2 104 nsse 128 stored better 0 [] stored>.95 104 mine better by .01 2
c False r2 104 nsse 128 stored better 0 [] stored>.95 104 mine better by .01 2
Sat Dec 26 02:06:26 UTC 2026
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/447936a94b5ec49ff5b4aa22436751dc/dataviz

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
python3 - <<'E'
p='entries/tang-2016/lgn.py';s=open(p).read()
s=s.replace("""    return np.array([(kc - A) * pk, kc * pk, B / A if A else 0.0, rc, rs])""","""    if A == 0:  # the limit of a vanishing kc - b with a finite surround: keep the product (kc - b) ks
        A = np.copysign(1e-9, B)
    return np.array([(kc - A) * pk, kc * pk, B / A, rc, rs])""")
s=s.replace("R = np.geomspace(0.1, 100, 22)","R = np.geomspace(0.05, 100, 26)").replace("searched from 0.1 to 100 deg","searched from 0.05 to 100 deg").replace("g1, g2, keep=4)","g1, g2, keep=6)")
open(p,'w').write(s)
E
time OPENBLAS_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/t2.py
cat > $TMPDIR/t3.py <<'E'
import sys,pickle;sys.path.insert(0,'entries/tang-2016')
import numpy as np,lgn,collections
C=lgn.load();q=lambda v:(np.isfinite(v).sum(),np.nanpercentile(v,[0,25,50,75,100]).round(3))
# TF label check
fr=C[0]['tf_tuning'][:,0];hit=np.zeros((10,10))
for c in C:
    for i in range(10):
        t=np.concatenate([a.ravel() for a in c['tf_spikes'][i,1]]).astype(float)-1
        if len(t)>50: hit[i,np.argmax([abs(np.exp(-2j*np.pi*f*t).sum()) for f in fr])]+=1
print(hit.astype(int))
# flicker labels
on=np.array([lgn.polarity(c)[0]>0 for c in C]);r=[]
for c,o in zip(C,on):
    f=lgn.flicker(c)
    if f: r.append((o,f['dur'],*(((f[k][0]>.03)&(f[k][0]<.15)).sum()/f[k][1]/.12 for k in ('spk_on','spk_off'))))
r=np.array(r)
for d in (.6,1): 
    w=r[:,1]==d;print(d,'ON pref white',(r[w&(r[:,0]==1),2]>r[w&(r[:,0]==1),3]).mean(),'OFF pref white',(r[w&(r[:,0]==0),2]>r[w&(r[:,0]==0),3]).mean(),w.sum())
# refit RF
R=np.array([lgn.fit_rf(c) for c in C]);rs=np.array([c['rf_sigma'][0] for c in C]);rc=np.array([c['rf_center'][0] for c in C])
print('centre diff',q(np.hypot(*(R[:,:2]-rc).T)),'sig ratio',q(R[:,2]/rs[:,0]),q(R[:,3]/rs[:,1]),'r2',q(R[:,4]))
for nm,s in (('mine',R[:,2:4]),('stored',rs)):
    ra=s[:,0]/s[:,1];w=(ra>=.7)&(ra<=1.3);m=s.mean(1)[w];print(nm,w.sum(),q(m),(m>10).sum(), 'inverse',((1/ra>=.7)&(1/ra<=1.3)).sum())
print('nine',(rs[:,0]/rs[:,1])[[4,21,36,69,76,77,98,99,118]].round(2))
print('centres in',((rc[:,0]>40)&(rc[:,0]<100)&(rc[:,1]>-30)&(rc[:,1]<0)).sum(),((rc[:,0]>40)&(rc[:,0]<100)).sum(),((rc[:,1]>-30)&(rc[:,1]<0)).sum())
print('bad sigma',np.where((rs>20).any(1)|(rs<1).any(1))[0],rs[(rs>20).any(1)|(rs<1).any(1)])
fi=lgn.scalar(C,'f_transient_index');print('zero idx',[(i,[lgn.flicker(C[i])[k][0].size for k in ('spk_on','spk_off')]) for i in np.where(fi==0)[0]])
E
time $TMPDIR/v/bin/python $TMPDIR/t3.py
```

```
fits 30.09804654121399
sf True r2 72 nsse 79 stored better 48 [(3, np.float64(0.94), np.float64(0.862)), (7, np.float64(0.924), np.float64(0.868)), (9, np.float64(0.873), np.float64(0.87)), (13, np.float64(0.954), np.float64(0.951)), (44, np.float64(0.989), np.float64(0.864)), (45, np.float64(0.956), np.float64(0.88)), (49, np.float64(0.57), np.float64(0.497)), (50, np.float64(0.728), np.float64(0.632)), (51, np.float64(0.903), np.float64(0.854)), (52, np.float64(0.843), np.float64(0.716)), (53, np.float64(0.797), np.float64(0.642)), (55, np.float64(0.728), np.float64(0.652))] stored>.95 83 mine better by .01 8
sf False r2 85 nsse 97 stored better 3 [(25, np.float64(0.981), np.float64(0.979)), (86, np.float64(0.986), np.float64(0.982)), (96, np.float64(0.733), np.float64(0.731))] stored>.95 83 mine better by .01 28
tf True r2 61 nsse 106 
tf False r2 61 nsse 106 
c True r2 104 nsse 128 stored better 0 [] stored>.95 104 mine better by .01 2
c False r2 104 nsse 128 stored better 0 [] stored>.95 104 mine better by .01 2

real	0m31.541s
user	1m58.461s
sys	0m0.362s
[[113   7  25   2   1   4   1   2   1   0]
 [ 10 119   3  10   4   4   5   0   1   0]
 [  0   4 133  30   1   2   0   0   1   1]
 [  3   1   2 137   0  33   0   2   0   0]
 [  5   1   3   0 140   0  26   4   2   1]
 [  0   2   1   0   0 148   0  26   2   5]
 [  2   1   0   1   1   0 141   1  28   5]
 [  0   3   0   2   0   0   0 135   0  32]
 [  2   1   1   1   0   1   0   0 154   0]
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | cut -c1-220
cat > $TMPDIR/nb1.py <<'E'
# %% code
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import linear_sum_assignment

import lgn

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 180, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()
cells = lgn.load()  # checks the file's digest
units = lgn.session_table(cells)
N = len(cells)
spont = lgn.scalar(cells, "Spont_mean")
blank = np.array([lgn.blank_rate(c) for c in cells])
SPONT = {"(a) stored Spont_mean": spont, "(b) 1 s blanks": blank}
given = {s: np.array([lgn.has(c, s) for c in cells]) for s in lgn.SETS}
print(f"{N} units loaded in {time.time() - started:.0f} s")


def quart(v):
    """median (lower quartile, upper quartile), range and n of the defined values. Quartiles by the
    definition MATLAB uses (hazen), as the paper's analysis was in MATLAB."""
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    if not len(v):
        return "no defined value"
    q = np.percentile(v, [25, 50, 75], method="hazen")
    return f"{q[1]:.4g} ({q[0]:.4g}, {q[2]:.4g}), range {v.min():.4g} to {v.max():.4g}, n = {len(v)}"


def msem(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return f"{v.mean():.3f} +/- {v.std(ddof=1) / np.sqrt(len(v)):.3f} (n = {len(v)}, range {v.min():.3g} to {v.max():.3g})"


def within(value, expected, tol):
    return "within" if abs(value - expected) <= tol + 1e-9 else "OUTSIDE"


def by_mouse(mask, among=None, label=""):
    """Count of units with a property, of those tested, per mouse."""
    among = np.ones(N, bool) if among is None else among
    g = pd.DataFrame({"m": units.mouse, "k": mask & among, "n": among}).groupby("m").sum()
    print(f"  per mouse, {label}: " + ", ".join(f"{m} {int(r.k)}/{int(r.n)}" for m, r in g.iterrows() if r.n))


# %% md
## Data check

What the file holds, and each check of the description against the values.
# %% code [sanity]
print("Fields:", ", ".join(cells.dtype.names))
print(f"\nUnits {N}; sessions (penetrations) {units.session.nunique()}; mouse numbers in the names {units.mouse.nunique()}"
      f" (paper: 185 units, 28 penetrations, 20 mice); duplicated unit names {units.name.duplicated().sum()}")
print("Units per session:", units.session.value_counts().to_dict())
rows = []
for s, dur in lgn.SETS.items():
    n, t0, t1, dev, reps = [], [], [], [], []
    for c in cells[given[s]]:
        k = lgn.counts(c, s)
        reps.append(k.shape[2])
        dev.append(np.abs(k[:, 1].mean(1) / dur - c[s + "_tuning"][:, 1]).max())
        times = np.concatenate([a.ravel() for a in c[s + "_spikes"][:, 1].ravel()])
        t0.append(times.min()), t1.append(times.max())
    par = cells[given[s]][0][s + "_tuning"][:, 0]
    same = all(np.allclose(c[s + "_tuning"][:, 0], par) for c in cells[given[s]])
    rows.append(dict(set=s, units=int(given[s].sum()), conditions=par.round(3).tolist(), same_in_all=same,
                     repeats=pd.Series(reps).value_counts().to_dict(), first_grating_spike=min(t0),
                     last_grating_spike=max(t1), max_rate_difference=max(dev)))
print("\nGrating sets (times in s from trial start; max_rate_difference is between the stored mean rate and the "
      "one counted from the spike times over the whole grating, spikes/s):")
for r in rows:
    print("  ", r)
print("\nRanges: Spont_mean", quart(spont), "spikes/s; receptive field axes",
      cells[0]["rf_xdeg"][0][[0, -1]].round(2), cells[0]["rf_ydeg"][0][[0, -1]].round(2), "deg")
print("Blank screens against Spont_mean: Pearson r =", round(np.corrcoef(spont, blank)[0, 1], 3),
      "; medians", round(np.median(blank), 3), round(np.median(spont), 3))
# %% md
The stored mean rates are the spike counts over the whole 7 s or 14 s grating divided by its duration, to
0.02 spikes/s, so the paper's "mean firing rate" is over the whole grating. This settles, from the data, the
assumption the claims file names in `sf-well-fitted`. The conditions and durations are those of Table 1. Eleven
units have 7 repeats of the spatial frequency set, not 6. The names hold 17 mouse numbers, not 20.
# %% code [sanity]
# Do the spike times share the clock of the stimulus, and are the condition labels right? For each temporal
# frequency condition, which of the ten presented frequencies modulates the response most?
f = cells[0]["tf_tuning"][:, 0]
hit = np.zeros((10, 10), int)
for c in cells:
    for i in range(10):
        t = np.concatenate([a.ravel() for a in c["tf_spikes"][i, 1]]).astype(float) - 1
        if len(t) > 50:
            hit[i, np.argmax([abs(np.exp(-2j * np.pi * x * t).sum()) for x in f])] += 1
print("Temporal frequency set: responses (units with more than 50 spikes) by presented frequency (rows) and the "
      "frequency that modulates them most (columns):")
print(pd.DataFrame(hit, index=f, columns=f).to_string())
print(f"On the diagonal: {np.trace(hit)} of {hit.sum()} ({100 * np.trace(hit) / hit.sum():.1f}%; chance 10%)")
for s in ("sf", "c", "d"):
    amp = {x: [] for x in (0.7, 1.0, 1.3)}
    for c in cells[given[s]]:
        i = c[s + "_tuning"][:, 1].argmax()
        t = np.concatenate([a.ravel() for a in c[s + "_spikes"][i, 1]]).astype(float) - 1
        for x in amp:
            amp[x].append(abs(np.exp(-2j * np.pi * x * t).sum()) / len(t))
    print(f"{s} set, strongest condition: median modulation at 0.7, 1.0 (the drift frequency) and 1.3 Hz:",
          [round(float(np.median(v)), 3) for v in amp.values()])
flick = [lgn.flicker(c) for c in cells]
has_f = np.array([x is not None for x in flick])
dur = np.array([x["dur"] if x else np.nan for x in flick])
pol = np.array([lgn.polarity(c) for c in cells])
on = pol[:, 0] > 0
early = np.array([[((x[k][0] >= 0.03) & (x[k][0] < 0.15)).sum() / x[k][1] for k in ("spk_on", "spk_off")] if x else
                  [np.nan] * 2 for x in flick])
for d in (0.6, 1.0):
    for name, w in (("ON", on), ("OFF", ~on)):
        k = has_f & (dur == d) & w
        print(f"Flicker phases of {d} s, {name} units: {(early[k, 0] > early[k, 1]).sum()} of {k.sum()} fire more "
              "30 to 150 ms after the start of spk_on than of spk_off")
# %% md
The spike times share the clock of the gratings, and the temporal frequency labels are right. With the 0.6 s
flicker, units with an ON receptive field mostly prefer `spk_on` and OFF units `spk_off`, which is consistent
with `spk_on` being the white phase; in the 1.0 s sessions the two groups do not separate, so there this could
not be established. The next cells show the problems found in the data.
# %% code [finding-shared-spikes]
import lgn
cells = lgn.load()
session = lgn.session_table(cells).session.values
trains = [lgn.spike_train(c) for c in cells]
pairs = []
for a in range(len(cells)):
    for b in range(a + 1, len(cells)):
        if session[a] == session[b]:
            (A, T), (B, _) = trains[a], trains[b]
            small, large = (a, b) if len(A) <= len(B) else (b, a)
            n = lgn.shared(trains[small][0], trains[large][0])
            by_chance = len(A) * len(B) / T * 0.001
            pairs.append(dict(smaller=str(cells[small]["name"][0]), larger=str(cells[large]["name"][0]), i=small, j=large,
                              spikes=len(trains[small][0]), shared=n, percent=100 * n / len(trains[small][0]),
                              expected_by_chance=by_chance))
pairs = pd.DataFrame(pairs).sort_values("percent", ascending=False)
print("Pairs of units in one session, spikes of the smaller unit that coincide within 0.5 ms with the larger's")
print("(all spikes of the four grating sets):")
print(pairs[pairs.percent >= 20].round(1).to_string(index=False))
print("pairs with at least 20%:", (pairs.percent >= 20).sum(), "; at least 40%:", (pairs.percent >= 40).sum(),
      "; pairs in the same session:", len(pairs), "; median percent", round(pairs.percent.median(), 2))
# %% code [finding-shared-spikes-lag]
print("Spike time differences of the pairs above 40%: share of the coincidences within 10 ms that lie in the")
print("0.5 ms around the peak (2.5% if flat), the peak lag, and the correlation of the two receptive fields:")
for _, p in pairs[pairs.percent >= 40].iterrows():
    A, B = trains[p.i][0], trains[p.j][0]
    d = np.concatenate([B[np.searchsorted(B, t - .01):np.searchsorted(B, t + .01)] - t for t in A]) * 1000
    h, e = np.histogram(d, np.arange(-10.05, 10.1, 0.1))
    m = e[h.argmax()] + 0.05
    r = np.corrcoef(cells[p.i]["rf_sta_lat"].ravel(), cells[p.j]["rf_sta_lat"].ravel())[0, 1]
    print(f"  {p.smaller} / {p.larger}: {100 * (np.abs(d - m) < 0.25).mean():.0f}%, lag {m:.1f} ms, r = {r:.2f}")
drop = np.zeros(N, bool)
drop[pairs[pairs.percent >= 40].i.values] = True
print("Units left out in the check 'without shared units' below:", drop.sum())
# %% code [finding-contrast-fields]
par = np.array([c["c_fit"]["param"][0, 0][0] if c["c_fit"].size else [np.nan] * 4 for c in cells])  # b, Rmax, n, h
gain_s, c50_s = lgn.scalar(cells, "c_gain"), lgn.scalar(cells, "c_c50")
ok = np.isfinite(gain_s)
X = np.linspace(0, 1, 101)
Y = np.array([lgn.hyper(X, p) for p in par[ok]])
print("stored fit parameters give the stored curve c_fit.Y: largest difference",
      f"{max(np.abs(y - c['c_fit']['Y'][0, 0][0]).max() for y, c in zip(Y, cells[ok])):.2g}")
print("c_gain equals Rmax - b of the fit to peak-normalised rates in", np.isclose(gain_s, par[:, 1] - par[:, 0])[ok].sum(), "of", ok.sum())
print("c_c50 equals the parameter h in", np.isclose(c50_s, par[:, 3])[ok].sum(), "of", ok.sum())
print("c_gain", quart(gain_s), "\nc_c50", quart(c50_s), "; above the full contrast of 1:", (c50_s > 1).sum())
true50 = np.array([lgn.c_measures(p)["c50_b"] for p in par[ok]])
print("contrast at 50% of the response at full contrast on the same stored curves:", quart(true50))
# %% code [finding-rf-sigma]
sig = np.array([c["rf_sigma"][0] for c in cells])
cen = np.array([c["rf_center"][0] for c in cells])
bad = (sig < 1).any(1) | (sig > 20).any(1)
print("rf_sigma below 1 deg or above 20 deg on an axis (the map is 109 x 68 deg):")
print(pd.DataFrame({"unit": units.name[bad], "sigma_x": sig[bad, 0], "sigma_y": sig[bad, 1]}).round(5).to_string())
# %% code [finding-flicker-format]
fi = lgn.scalar(cells, "f_transient_index")
ns = np.array([x["spk_on"][1] if x else 0 for x in flick])
print("Units by phase duration (s, last spike) and presentations of each polarity:")
print(pd.crosstab(dur[has_f], ns[has_f], rownames=["phase"], colnames=["presentations"]).to_string())
print("sessions with 1 s phases:", sorted(set(units.session[dur == 1.0])))
print("f_transient_index is exactly 0 in", (fi == 0).sum(), "units, which have",
      [int(flick[i]["spk_on"][0].size + flick[i]["spk_off"][0].size) for i in np.where(fi == 0)[0]], "flicker spikes")
# %% code [finding-counts]
dsi_s, osi_s = lgn.scalar(cells, "d_DSI"), lgn.scalar(cells, "d_OSI")
print("Units with direction spikes:", given["d"].sum(), "; with stored DSI and OSI:", np.isfinite(dsi_s).sum(), "(paper: 129)")
print("Units with flicker spikes:", has_f.sum(), "; with a stored index above 0:", (fi > 0).sum(), "(paper: 127)")
print("Mouse numbers:", units.mouse.nunique(), "(paper: 20 mice)", sorted(units.mouse.unique()))
E
```

````
# Reference palette

This is the **reference instance** of the data-viz method: every parameter the
method needs, filled in with a validated default palette. The rest of the skill
is system-agnostic - **to target your brand, substitute this file's values** and
re-run the validator. Nothing else changes.

## How to use these values

Everything below is plain hex. In an HTML chart, **define the slots you use as
CSS custom properties in a local `<style>` block** at the top of the file, then
reference them by role throughout - so the light/dark values swap in one place,
and the chart body is written against roles rather than raw hex:

```css
.viz-root {
  color-scheme: light;
  --surface-1:      #ffffff;   /* chart surface */
  --text-primary:   #191919;
  --text-secondary: #666666;
[... 40 more lines not kept]
````

**Agent calls Bash**

```bash
cat > $TMPDIR/nb2.py <<'E'
# %% code
# All tuning fits, with and without the constraints the criteria name. The fits use no random numbers.
started = time.time()
fits = lgn.fit_all(cells)
MODEL = {"sf": lgn.dog, "tf": lgn.two_half, "c": lgn.hyper}
R2, SSE = {}, {}
for (s, flag), ps in fits.items():
    for name, store, fun in (("r2", R2, lgn.r2), ("sse", SSE, lgn.nsse)):
        store[s, flag] = np.array([fun(c[s + "_tuning"][:, 1], MODEL[s](c[s + "_tuning"][:, 0], p)) if p is not None
                                   else np.nan for c, p in zip(cells, ps)])
for s in ("sf", "c"):  # the authors' stored curves
    for store, fun in ((R2, lgn.r2), (SSE, lgn.nsse)):
        store[s, "stored"] = np.array([fun(c[s + "_tuning"][:, 1], np.interp(c[s + "_tuning"][:, 0], *c[s + "_curvefit"].T))
                                       if g else np.nan for c, g in zip(cells, given[s])])
print(f"fits done in {time.time() - started:.0f} s")
tab = pd.DataFrame([dict(set=s, fit={True: "constrained", False: "free", "stored": "stored by the authors"}[k], n=int(np.isfinite(v).sum()),
                         r2_90=int((v >= .9).sum()), r2_95=int((v >= .95).sum()), r2_975=int((v >= .975).sum()),
                         sse_05=int((SSE[s, k] < .05).sum()), median_r2=np.nanmedian(v)) for (s, k), v in R2.items()])
print("Units by variance explained (r2_95 is the criterion), and by summed squared error of the peak-normalised rates below 0.05:")
print(tab.round(3).to_string(index=False))
print("Stored curve better than the free fit by more than 0.005 in variance explained: sf",
      (R2["sf", "stored"] > R2["sf", False] + .005).sum(), ", c", (R2["c", "stored"] > R2["c", False] + .005).sum())
print("Stored curve better than the constrained fit by more than 0.005: sf", (R2["sf", "stored"] > R2["sf", True] + .005).sum())
# %% code [finding-fit-criterion]
import numpy as np
import lgn
cells = lgn.load()
for s, printed in (("sf", 92), ("c", 128)):
    v, e = [], []
    for c in cells:
        if lgn.has(c, s):
            x, y = c[s + "_tuning"][:, 0], c[s + "_tuning"][:, 1]
            fit = np.interp(x, *c[s + "_curvefit"].T)
            v.append(1 - ((y - fit) ** 2).sum() / ((y - y.mean()) ** 2).sum())
            e.append(((y - fit) ** 2).sum() / y.max() ** 2)
    v, e = np.array(v), np.array(e)
    print(f"{s}: stored curves that explain at least 95% of the variance {(v >= .95).sum()}; with a summed squared error "
          f"of the peak-normalised rates below 0.05 {(e < .05).sum()}; printed {printed}. "
          f"Lowest variance explained among the latter {v[e < .05].min():.3f}")
err = np.array([c["c_fit"]["lmserror"][0, 0].flat[0] for c in cells if lgn.has(c, "c")])
print("c: the stored field lmserror equals that summed squared error within 1% in", (np.abs(err / e - 1) < .01).sum(), "of", len(e))
# %% md
**How the paper's units were chosen.** The paper says a unit was kept when its fit explained at least 95% of the
variance. On the authors' own stored curves, that rule gives fewer units than printed. The printed counts, 92 and
128, are exactly those of another rule: summed squared error of the peak-normalised rates below 0.05. The claims
file defines the criterion as variance explained, so the outcomes below use it, and the authors' apparent rule is
shown as a variant ("SSE rule").
# %% md
## Units and receptive fields

### unit-yield

> Of 189 well-isolated LGN units with centre-surround receptive fields, from 28 penetrations in 20 mice, 4 (2.1%)
> did not respond to any drifting grating, which left 185 units.
# %% code [claim:unit-yield]
print(f"units in the file {N} (paper 185, {within(N, 185, 18.5)}); sessions {units.session.nunique()} (paper 28)")
print("fields that mark an excluded unit: none; the README says the file holds the 185 cells of the article")
ev = {s: np.array([c[s + "_tuning"][:, 1].max() if g else np.nan for c, g in zip(cells, given[s])]) for s in lgn.SETS}
evoked = np.nanmax(np.array(list(ev.values())), 0)
print("units whose largest grating response is at or below the spontaneous rate:", (evoked <= spont).sum())
print("units per session: min", units.session.value_counts().min(), "max", units.session.value_counts().max(), "(paper 3 to 12)")
# %% md
**Result: partially reproduced.** The file holds 185 units from 28 sessions. The 4 excluded units are not in it, so
their number cannot be checked. Sessions hold 1 to 15 units, where the paper says 3 to 12.

### on-off-proportions

> ON-centre and OFF-centre cells are similarly frequent, 90 of 185 (48.6%) ON and 95 of 185 (51.4%) OFF.
# %% code [claim:on-off-proportions]
for name, w in (("sign of the largest deviation of the average", pol[:, 0] > 0), ("sign at the stored centre", pol[:, 1] > 0)):
    print(f"{name}: ON {w.sum()} ({within(w.sum(), 90, 9)}), OFF {(~w).sum()} ({within((~w).sum(), 95, 9.5)}); {100 * w.mean():.1f}% ON")
print("units whose sign differs between the two:", (pol[:, 0] != pol[:, 1]).sum())
print("without shared units: ON", (on & ~drop).sum(), "OFF", (~on & ~drop).sum())
by_mouse(on, label="ON units")
# %% md
**Result: reproduced.** The stored spike-triggered averages give 87 ON and 98 OFF units by the sign of the
largest deviation, and 88 and 97 by the sign at the stored centre. The file stores the average at one lag, the
authors' choice, and no ON or OFF label.

### fig1d-rf-centres

> Most receptive field centres lie between -30 and 0 deg vertically and between 40 and 100 deg horizontally on the
> monitor.
# %% code [claim:fig1d-rf-centres]
rf = np.array([lgn.fit_rf(c) for c in cells])  # refit: xc, yc, sx, sy, r2
for name, p in (("stored rf_center", cen), ("refit", rf[:, :2])):
    x, y = (p[:, 0] >= 40) & (p[:, 0] <= 100), (p[:, 1] >= -30) & (p[:, 1] <= 0)
    print(f"{name}: both {(x & y).sum()} of {N} ({100 * (x & y).mean():.1f}%), x alone {x.sum()} ({100 * x.mean():.1f}%), y alone {y.sum()} ({100 * y.mean():.1f}%)")
x, y = (cen[:, 0] >= 40) & (cen[:, 0] <= 100), (cen[:, 1] >= -30) & (cen[:, 1] <= 0)
print("without shared units: both", (x & y & ~drop).sum(), "of", (~drop).sum())
print("x:", quart(cen[:, 0]), "\ny:", quart(cen[:, 1]))
print("distance between stored and refitted centres (deg):", quart(np.hypot(*(rf[:, :2] - cen).T)))
by_mouse(x & y, label="both in range")
fig, ax = plt.subplots(figsize=(6.2, 4))
for w, c, l in ((on, BLUE, "ON"), (~on, ORANGE, "OFF")):
    ax.scatter(*cen[w].T, s=34, color=c, edgecolor="white", lw=1, label=l)
ax.add_patch(plt.Rectangle((40, -30), 60, 30, fill=False, ec=MUTED, ls="--"))
ax.set(xlabel="horizontal position (deg)", ylabel="vertical position (deg)", xlim=(0, 109), ylim=(-35, 35),
       title="Receptive field centres; dashed, the paper's ranges")
ax.legend(frameon=False)
plt.show()
# %% md
@fig1d
# %% md
### fig1e-circular-fields

> Receptive fields are mostly circular; 139 of 185 units (75.1%) have a horizontal to vertical radius ratio between
> 0.7 and 1.3.
# %% code [claim:fig1e-circular-fields]
circ = {}
for name, q in (("stored rf_sigma", sig), ("refit", rf[:, 2:4])):
    r = q[:, 0] / q[:, 1]
    circ[name] = (r >= .7) & (r <= 1.3)
    k = circ[name]
    print(f"{name}: circular {k.sum()} of {N} ({100 * k.mean():.1f}%, {within(100 * k.mean(), 75.1, 7.51)}); ratio {quart(r)}")
    print(f"   wider horizontally {(r > 1.3).sum()}, wider vertically {(r < .7).sum()}; circular by the inverse ratio {((1 / r >= .7) & (1 / r <= 1.3)).sum()}")
c0 = circ["stored rf_sigma"]
print(f"stored, without the {bad.sum()} degenerate fits: {c0[~bad].sum()} of {(~bad).sum()} ({100 * c0[~bad].mean():.1f}%)")
print(f"without shared units: {c0[~drop].sum()} of {(~drop).sum()} ({100 * c0[~drop].mean():.1f}%)")
for lo, hi in ((.65, 1.35), (.6, 1.4)):
    r = sig[:, 0] / sig[:, 1]
    print(f"   ratio limits {lo} to {hi}: {((r >= lo) & (r <= hi)).sum()}")
by_mouse(c0, label="circular (stored)")
# %% md
@fig1e
# %% md
### rf-radius

> Among the circular units the median receptive field centre radius is 6.5 deg (quartiles 5.3 and 8.1), 5 of 139
> (3.6%) exceed 10 deg, and the largest is 11.5 deg.
# %% code [claim:rf-radius]
radius = sig.mean(1)
for name, q in (("stored rf_sigma", sig), ("refit", rf[:, 2:4])):
    m = q.mean(1)[circ[name]]
    print(f"{name}: {quart(m)}; above 10 deg {(m > 10).sum()}")
    print(f"   median {within(np.median(m), 6.5, .65)}, count above 10 {within((m > 10).sum(), 5, .5)}, largest {within(m.max(), 11.5, 1.15)}")
m = pd.Series(radius[c0]).groupby(units.mouse[c0].values).median()
print("  per mouse, median radius:", m.round(1).to_dict())
# %% md
@rfradius
# %% md
## Firing rates

### spontaneous-below-5

> Most units (149 of 185, 80.5%) fire below 5 spikes/s spontaneously, with a median spontaneous rate of 2.0 spikes/s
> (quartiles 0.9 and 4.3).
# %% code [claim:spontaneous-below-5]
for name, v in SPONT.items():
    print(f"{name}: below 5 spikes/s {(v < 5).sum()} ({100 * (v < 5).mean():.1f}%, {within(100 * (v < 5).mean(), 80.5, 8.05)}); {quart(v)} (median {within(np.median(v), 2, .2)})")
print("without shared units:", (spont[~drop] < 5).sum(), "of", (~drop).sum(), "; median", round(np.median(spont[~drop]), 3))
by_mouse(spont < 5, label="below 5 spikes/s")
# %% md
@spont
# %% md
### fig2a-evoked-rate

> The median evoked firing rate is 7.3 spikes/s (quartiles 3.7 and 13.0), with rates up to 35 spikes/s.
# %% code [claim:fig2a-evoked-rate]
print(f"largest mean rate over all grating conditions: {quart(evoked)}")
print(f"   median {within(np.median(evoked), 7.3, .73)}, largest {within(evoked.max(), 35, 3.5)}; units above 35 spikes/s {(evoked > 35).sum()}")
print("Variants (not in the criterion):")
for s in lgn.SETS:
    print(f"   {s} set only: {quart(ev[s])}; less the spontaneous rate: {quart(ev[s] - spont)}")
print("   all sets, less the spontaneous rate:", quart(evoked - spont))
m = pd.Series(evoked).groupby(units.mouse).median()
print("  per mouse, median evoked rate:", m.round(1).to_dict())
# %% md
@evoked
# %% md
### evoked-above-spontaneous

> The evoked rate exceeds the spontaneous rate in 183 of 185 units (98.9%).
# %% code [claim:evoked-above-spontaneous]
for name, v in SPONT.items():
    k = evoked > v
    print(f"{name}: {k.sum()} of {N} ({100 * k.mean():.1f}%, {within(100 * k.mean(), 98.9, 9.89)}); smallest difference {(evoked - v).min():.2f} spikes/s")
print("variant, evoked less spontaneous above spontaneous:", (evoked - spont > spont).sum())
print("The maximum over up to 34 conditions is biased upwards: units whose mean rate over all conditions exceeds Spont_mean:",
      sum(np.concatenate([c[s + "_tuning"][:, 1] for s in lgn.SETS if lgn.has(c, s)]).mean() > v for c, v in zip(cells, spont)))
# %% md
@evabove
# %% md
### fig2b-evoked-slope

> Evoked activity is about 125% higher than spontaneous activity; the least-squares line of evoked on spontaneous rate
> is y = 2.25x (95% confidence interval 2.08 to 2.42, R2 = 0.31).
# %% code [claim:fig2b-evoked-slope]
def line(x, y):
    b = (x * y).sum() / (x * x).sum()
    e = y - b * x
    half = stats.t.ppf(.975, len(x) - 1) * np.sqrt((e ** 2).sum() / (len(x) - 1) / (x * x).sum())
    return (f"slope {b:.3f} (95% CI {b - half:.2f} to {b + half:.2f}, {within(b, 2.25, .17)}); R2 (a) about the mean "
            f"{1 - (e ** 2).sum() / ((y - y.mean()) ** 2).sum():.3f}, (b) about zero {1 - (e ** 2).sum() / (y ** 2).sum():.3f}, "
            f"(c) squared correlation {stats.pearsonr(x, y)[0] ** 2:.3f} (expected 0.31 +/- 0.031)")
for name, v in SPONT.items():
    print(f"{name}: {line(v, evoked)}")
print("without shared units:", line(spont[~drop], evoked[~drop]))
print("variant, evoked less spontaneous:", line(spont, evoked - spont))
# %% md
@slope
E
cat > $TMPDIR/dev.py <<'E'
import sys,re,pickle,io
sys.path.insert(0,'entries/tang-2016')
import matplotlib;matplotlib.use('Agg')
import lgn;F=pickle.load(open('/tmp/claude-1001/F.pkl','rb'));lgn.fit_all=lambda c,**k:F
src=''.join(open(f).read() for f in sys.argv[1:])
g={}
exec("BLUE,ORANGE,MUTED='b','r','k'",g)
for b in re.split(r'^# %% ',src,flags=re.M)[1:]:
    h,_,body=b.partition('\n')
    if h.startswith('code'):
        print('\n#####',h); exec(compile(body,h,'exec'),g)
E
OPENBLAS_NUM_THREADS=2 $TMPDIR/v/bin/python $TMPDIR/dev.py $TMPDIR/nb1.py $TMPDIR/nb2.py > $TMPDIR/o1.txt 2>$TMPDIR/e1.txt; tail -5 $TMPDIR/e1.txt; cut -c1-420 $TMPDIR/o1.txt; date -u
```

```
##### code
185 units loaded in 1 s

##### code [sanity]
Fields: name, Spont_mean, Spont_SEM, rf_sta_lat, rf_xdeg, rf_ydeg, rf_center, rf_sigma, sf_tuning, sf_preferred, sf_cutoff, sf_latency, sf_spikes, tf_tuning, tf_spikes, c_tuning, c_gain, c_c50, c_fit, c_spikes, d_tuning, d_preferred, d_DSI, d_OSI, d_spikes, f_transient_index, f_spikes, sf_curvefit, c_curvefit

Units 185; sessions (penetrations) 28; mouse numbers in the names 17 (paper: 185 units, 28 penetrations, 20 mice); duplicated unit names 0
Units per session: {'m0704_mea1': 15, 'm0711_mea1': 12, 'm0713_mea1': 11, 'm0712_mea1': 11, 'm0710_mea1': 11, 'm0679_mea2': 11, 'm0713_mea2': 9, 'm0709_mea1': 9, 'm0696_mea1': 8, 'm0682_mea1': 8, 'm0680_mea1': 8, 'm0704_mea2': 7, 'm0679_mea1': 7, 'm0720_mea1': 6, 'm0712_mea2': 6, 'm0706_mea1': 6, 'm0680_mea3': 6, 'm0679_mea3': 6, 'm0703_mea1': 5, 'm0717_mea2': 4, 'm0680_mea2': 4, 'm0679_mea4': 4, 'm0719_mea2': 3, 'm0

Grating sets (times in s from trial start; max_rate_difference is between the stored mean rate and the one counted from the spike times over the whole grating, spikes/s):
   {'set': 'sf', 'units': 185, 'conditions': [0.02, 0.03, 0.04, 0.06, 0.08, 0.12, 0.16, 0.32, 0.64, 0.96], 'same_in_all': True, 'repeats': {6: 174, 7: 11}, 'first_grating_spike': np.float64(1.0012650000000463), 'last_grating_spike': np.float64(7.999265000000037), 'max_rate_difference': np.float64(0.016095123395956534)}
   {'set': 'tf', 'units': 185, 'conditions': [0.3, 0.4, 0.6, 1.2, 1.6, 2.4, 3.2, 4.8, 6.4, 9.6], 'same_in_all': True, 'repeats': {4: 185}, 'first_grating_spike': np.float64(1.0020450000004075), 'last_grating_spike': np.float64(14.996502499999849), 'max_rate_difference': np.float64(0.017507132442055706)}
   {'set': 'c', 'units': 131, 'conditions': [0.1, 0.196, 0.392, 0.588, 0.784, 0.98], 'same_in_all': True, 'repeats': {10: 131}, 'first_grating_spike': np.float64(1.002037500000057), 'last_grating_spike': np.float64(7.9991200000005165), 'max_rate_difference': np.float64(0.01
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='/tmp/claude-1001/nb1.py';s=open(p).read()
s=s.replace('''print("stored fit parameters give the stored curve c_fit.Y: largest difference",
      f"{max(np.abs(y - c['c_fit']['Y'][0, 0][0]).max() for y, c in zip(Y, cells[ok])):.2g}")''','''print("stored parameters times the unit's peak rate give the stored curve c_curvefit: largest difference",
      f"{max(np.abs(y * c['c_tuning'][:, 1].max() - c['c_curvefit'][:, 1]).max() for y, c in zip(Y, cells[ok])):.2g} spikes/s")''')
open(p,'w').write(s)
E
cat > $TMPDIR/nb3.py <<'E'
# %% md
## Spatial frequency

### sf-well-fitted

> 92 of 185 units have spatial frequency tuning well fitted by a difference of Gaussians (at least 95% of the variance
> explained).
# %% code [claim:sf-well-fitted]
sf_ok = {"free": R2["sf", False] >= .95, "constrained": R2["sf", True] >= .95, "stored": R2["sf", "stored"] >= .95,
         "stored, SSE rule": SSE["sf", "stored"] < .05}
for k, w in sf_ok.items():
    print(f"{k}: {w.sum()} of {N} ({within(w.sum(), 92, 9.2)})")
print("free and stored agree on", (sf_ok["free"] == sf_ok["stored"]).sum(), "units")
P = np.array(fits["sf", False])
print("free fits kept, with a negative kc or ks:", (sf_ok["free"] & ((P[:, 1] < 0) | (P[:, 2] < 0))).sum(), "of", sf_ok["free"].sum())
print("free, threshold 0.90:", (R2["sf", False] >= .9).sum(), "; 0.975:", (R2["sf", False] >= .975).sum())
print("without shared units, free:", (sf_ok["free"] & ~drop).sum(), "of", (~drop).sum())
by_mouse(sf_ok["free"], label="well fitted (free)")
# %% md
@sfwell
# %% md
### sf-low-pass-half

> Over half of the well-fitted neurons (47 of 92, 51.1%) are low-pass for spatial frequency, and the other 45 are
> band-pass.
# %% code [claim:sf-low-pass-half]
stored_pref, stored_cut = lgn.scalar(cells, "sf_preferred"), lgn.scalar(cells, "sf_cutoff")
SFM = {k: pd.DataFrame([lgn.sf_measures(p) for p in fits["sf", f]]) for k, f in (("free", False), ("constrained", True))}
SFM["stored"] = pd.DataFrame(dict(pref=stored_pref, cut_b=stored_cut))
SFM["stored, SSE rule"] = SFM["stored"]
first = np.array([c["sf_tuning"][:, 1].argmax() == 0 for c in cells])
LOW = {k: {"(a) fitted peak at or below 0.02": (m.pref <= .02).values, "(b) largest mean at 0.02": first} for k, m in SFM.items()}
for k, w in sf_ok.items():
    for r, low in LOW[k].items():
        v = 100 * low[w].mean()
        print(f"{k}, {r}: low-pass {low[w].sum()} of {w.sum()} ({v:.1f}%, {within(v, 51.1, 5.11)}), other {(~low[w]).sum()}")
print("of all 185 units, largest mean at 0.02 c/deg:", first.sum())
by_mouse(LOW["free"]["(a) fitted peak at or below 0.02"], sf_ok["free"], "low-pass (free, a)")
# %% md
@sflow
# %% md
### fig3b-preferred-sf

> The median preferred spatial frequency of the band-pass cells is 0.035 c/deg (quartiles 0.0307 and 0.045).
# %% code [claim:fig3b-preferred-sf]
for k, w in sf_ok.items():
    for r, low in LOW[k].items():
        v = SFM[k].pref[w & ~low]
        print(f"{k}, {r}: {quart(v)} ({within(v.median(), .035, .0035)})")
w = sf_ok["free"] & ~LOW["free"]["(a) fitted peak at or below 0.02"]
print("  per mouse, median (free, a):", SFM["free"].pref[w].groupby(units.mouse[w]).median().round(3).to_dict())
print("free fit peaks between the two lowest frequencies tested (0.02 and 0.03):", ((SFM["free"].pref[w] > .02) & (SFM["free"].pref[w] < .03)).sum())
# %% md
@sfpref
# %% md
### fig3c-cutoff-sf

> The median spatial frequency cut-off of the band-pass cells is low, 0.16 c/deg (quartiles 0.13 and 0.25).
# %% code [claim:fig3c-cutoff-sf]
for k, w in sf_ok.items():
    for r, low in LOW[k].items():
        for amp in (("cut_a", "cut_b") if "cut_a" in SFM[k] else ("cut_b",)):
            v = SFM[k][amp][w & ~low]
            d = f"{quart(v)} ({within(v.median(), .16, .016)})" if v.notna().any() else "no cell has a cut-off"
            print(f"{k}, {r}, amplitude ({amp[-1]}): defined in {v.notna().sum()} of {len(v)}; {d}")
end = np.array([lgn.crossings(c["sf_curvefit"][:, 0], c["sf_curvefit"][:, 1],
                              c["sf_curvefit"][-1, 1] + .01 * (c["sf_curvefit"][:, 1].max() - c["sf_curvefit"][-1, 1]))[0] for c in cells])
print("The stored sf_cutoff is where the stored curve reaches 1% of its peak above its last value, within 0.002 c/deg, in",
      (np.abs(end - stored_cut) <= .002).sum(), "of", N, "units: the authors' amplitude is close to reading (b)")
# %% md
@sfcut
# %% md
## Temporal frequency

### tf-well-fitted

> 58 units have temporal frequency tuning well fitted by the two-half-Gaussian function and enter the temporal frequency
> analysis.
# %% code [claim:tf-well-fitted]
tf_ok = R2["tf", True] >= .95
for name, w in (("peak held in the band", tf_ok), ("peak free", R2["tf", False] >= .95)):
    print(f"{name}: {w.sum()} of {N} ({within(w.sum(), 58, 5.8)})")
print("SSE rule:", (SSE["tf", True] < .05).sum(), "; threshold 0.90:", (R2["tf", True] >= .9).sum(), "; 0.975:", (R2["tf", True] >= .975).sum())
print("without shared units:", (tf_ok & ~drop).sum())
by_mouse(tf_ok, label="well fitted")
# %% md
@tfwell
# %% md
### tf-tuning-types

> Most temporal frequency tuning is band-pass (49 of 58, 84.5%), with a few low-pass (4, 6.9%) and high-pass (5, 8.6%)
> cells.
# %% code [claim:tf-tuning-types]
TFM = pd.DataFrame([lgn.tf_measures(p) for p in fits["tf", True]])
TYPES = {"(a) by the peak": TFM.edge.map({"band": "band", "low": "low", "high": "high"}).values}
for amp in "ab":
    lo, hi = TFM["low_" + amp].notna(), TFM["high_" + amp].notna()
    TYPES[f"(b) by the 50% points, amplitude ({amp})"] = np.select([lo & hi, ~lo & hi, lo & ~hi], ["band", "low", "high"], "neither")
for r, ty in TYPES.items():
    n = pd.Series(ty[tf_ok]).value_counts()
    b, l, h, x = (int(n.get(k, 0)) for k in ("band", "low", "high", "neither"))
    v = 100 * b / tf_ok.sum()
    print(f"{r}: band-pass {b} of {tf_ok.sum()} ({v:.1f}%, {within(v, 84.5, 8.45)}), low-pass {l} ({within(l, 4, .4)}), high-pass {h} ({within(h, 5, .5)}), no 50% point {x}")
t = pd.Series([c["tf_tuning"][:, 1].argmax() for c in cells])[tf_ok]
print("largest measured mean at the lowest frequency:", (t == 0).sum(), ", at the highest:", (t == 9).sum())
by_mouse(TYPES["(a) by the peak"] == "band", tf_ok, "band-pass (a)")
# %% md
@tftypes
# %% md
### fig4-bandpass-cutoffs

> In band-pass cells the median high50 is 6.0 Hz (quartiles 5.3 and 7.0), the median low50 1.40 Hz (1.07 and 1.60) and
> the median bandwidth 4.70 Hz (4.07 and 5.60).
# %% code [claim:fig4-bandpass-cutoffs]
for amp in "ab":
    TFM["bw_" + amp] = TFM["high_" + amp] - TFM["low_" + amp]
def three(w):
    for amp in "ab":
        for m, e, tol in (("high", 6.0, .6), ("low", 1.4, .14), ("bw", 4.7, .47)):
            v = TFM[f"{m}_{amp}"][w]
            print(f"   amplitude ({amp}) {m}: {quart(v)} ({within(v.median(), e, tol)})")
for r in TYPES:
    w = tf_ok & (TYPES[r] == "band")
    print(f"band-pass {r}, {w.sum()} cells:")
    three(w)
# %% md
@tfcut
# %% md
### fig4e-preferred-tf

> Band-pass cells prefer temporal frequencies of 2.0 to 5.5 Hz, with a median of 3.2 Hz (quartiles 2.9 and 3.6).
# %% code [claim:fig4e-preferred-tf]
for r, ty in TYPES.items():
    v = TFM.p[tf_ok & (ty == "band")]
    print(f"{r}: {quart(v)}; median {within(v.median(), 3.2, .32)}; cells outside 1.8 to 6.05 Hz: {((v < 1.8) | (v > 6.05)).sum()} of {len(v)}")
w = tf_ok & (TYPES["(a) by the peak"] == "band")
print("  per mouse, median (a):", TFM.p[w].groupby(units.mouse[w]).median().round(2).to_dict())
fig, ax = plt.subplots(figsize=(6.2, 3))
ax.hist(TFM.p[w], np.arange(0, 7.01, .5), color=BLUE, edgecolor="white", lw=2)
ax.axvline(3.2, color=MUTED, ls="--")
ax.set(xlabel="preferred temporal frequency (Hz)", ylabel="cells", title="Band-pass cells; dashed, the paper's median")
plt.show()
# %% md
@tfpref
# %% md
### fig5-low-high-pass-values

> The four low-pass cells have high50 values of 1.1, 6.2, 6.2 and 6.8 Hz, and the five high-pass cells low50 values of
> 4.1, 2.3, 5.4, 1.7 and 1.4 Hz.
# %% code [claim:fig5-low-high-pass-values]
def pairs_within(found, printed):
    """Largest number of printed values that can each be paired with a different found value within 10%."""
    if not len(found):
        return 0
    ok = np.abs(np.asarray(found)[None] - np.asarray(printed)[:, None]) <= .1 * np.asarray(printed)[:, None]
    return int(ok[linear_sum_assignment(-ok.astype(int))].sum())
for r, ty in TYPES.items():
    for amp in "ab":
        h = np.sort(TFM["high_" + amp][tf_ok & (ty == "low")].dropna())
        l = np.sort(TFM["low_" + amp][tf_ok & (ty == "high")].dropna())
        k = pairs_within(h, [1.1, 6.2, 6.2, 6.8]) + pairs_within(l, [1.4, 1.7, 2.3, 4.1, 5.4])
        print(f"{r}; amplitude ({amp}): low-pass {(tf_ok & (ty == 'low')).sum()} cells, high50 {h.round(2).tolist()}; "
              f"high-pass {(tf_ok & (ty == 'high')).sum()} cells, low50 {l.round(2).tolist()}; printed values paired within 10%: {k} of 9")
# %% md
@tfvals
# %% md
## Direction and orientation selectivity

### fig8-selective-cells

> A small proportion of cells are selective, 7 of 129 for direction (DSI above 0.33) and 2 of 129 for orientation (OSI
> above 0.6), together 7.0%.
# %% code [claim:fig8-selective-cells]
SEL = {}
for sp_name, v in SPONT.items():
    for clip in (False, True):
        SEL[sp_name + (", negative set to 0" if clip else ", negative kept")] = np.array(
            [lgn.selectivity(c["d_tuning"][:, 1], s, clip) if g else (np.nan, np.nan) for c, s, g in zip(cells, v, given["d"])])
SEL["stored d_DSI, d_OSI"] = np.c_[dsi_s, osi_s]
for k, v in SEL.items():
    ds, os_, n = v[:, 0] > .33, v[:, 1] > .6, np.isfinite(v[:, 0]).sum()
    e = 100 * (ds | os_).sum() / n
    print(f"{k}: DS {ds.sum()} ({within(ds.sum(), 7, .7)}), OS {os_.sum()} ({within(os_.sum(), 2, .2)}), both {(ds & os_).sum()}, "
          f"either {(ds | os_).sum()} of {n} ({e:.1f}%, {within(e, 7, .7)})")
MAIN = "(a) stored Spont_mean, negative set to 0"
d = np.abs(SEL[MAIN] - SEL["stored d_DSI, d_OSI"])
print("stored indices equal the reading '(a), negative set to 0' within 0.001 in", (np.nanmax(d, 1) < .001).sum(), "units")
sel = (SEL[MAIN][:, 0] > .33) | (SEL[MAIN][:, 1] > .6)
t = pd.DataFrame({"unit": units.name, "DSI": SEL[MAIN][:, 0], "OSI": SEL[MAIN][:, 1], "peak_rate": ev["d"], "Spont_mean": spont,
                  "directions_above_spont": [(c["d_tuning"][:, 1] > s).sum() if g else 0 for c, s, g in zip(cells, spont, given["d"])]})
print(t[sel].round(2).to_string())
print("without shared units:", (sel & ~drop).sum())
by_mouse(sel, given["d"], "selective")
# %% md
@dsos
# %% md
### fig8cd-median-indices

> Most cells are not direction or orientation selective; the median DSI is 0.0717 (quartiles 0.0380 and 0.1261) and the
> median OSI 0.1332 (0.0824 and 0.2060).
# %% code [claim:fig8cd-median-indices]
for k, v in SEL.items():
    m = np.nanmedian(v, 0)
    print(f"{k}:\n   DSI {quart(v[:, 0])} ({within(m[0], .0717, .00717)})\n   OSI {quart(v[:, 1])} ({within(m[1], .1332, .01332)})")
# %% md
@dsmed
# %% md
### dsos-noncircular

> 3 of the 9 direction or orientation selective cells have non-circular receptive fields.
# %% code [claim:dsos-noncircular]
ratio = {"stored rf_sigma": sig[:, 0] / sig[:, 1], "refit": rf[:, 2] / rf[:, 3]}
for k, r in ratio.items():
    n = (~circ[k] & sel).sum()
    print(f"{k}: non-circular {n} of {sel.sum()} ({within(n, 3, .3)}); ratios {r[sel].round(3).tolist()}")
print("stored radii of the nine (deg):", [tuple(float(z) for z in q) for q in sig[sel].round(4)])
# %% md
@dsround
# %% md
## Linearity

### fig6c-mostly-linear

> Most cells respond linearly (F1/F0 above 1), 88 of 92 (95.6%), and four are non-linear.
# %% code [claim:fig6c-mostly-linear]
sfx = cells[0]["sf_tuning"][:, 0]
near = {k: np.array([np.abs(sfx - p).argmin() for p in SFM[k].pref]) for k in ("free", "constrained", "stored")}
near["stored, SSE rule"] = near["stored"]
best = np.array([c["sf_tuning"][:, 1].argmax() for c in cells])
def lin(cond, v):
    return np.array([lgn.f1_f0(c, i, s) for c, i, s in zip(cells, cond, v)])
LIN = {}
for k in sf_ok:
    w = sf_ok[k]
    for sp_name, v in SPONT.items():
        q = lin(near[k], v)
        for f, scale in (("F1 amplitude", 1), ("F1 modulus", .5)):
            r = np.abs(scale * q[:, 0] / q[:, 1])
            LIN[k, sp_name, f] = r, q[:, 1]
            for z, keep in (("|ratio|", w), ("F0 <= 0 left out", w & (q[:, 1] > 0))):
                p = 100 * (r[keep] > 1).mean()
                print(f"{k:17s} {sp_name:22s} {f:12s} {z:16s}: linear {(r[keep] > 1).sum()} of {keep.sum()} ({p:.1f}%, {within(p, 95.6, 9.56)}), "
                      f"non-linear {(r[keep] <= 1).sum()}, median {np.median(r[keep]):.2f}")
r = LIN["free", "(a) stored Spont_mean", "F1 amplitude"][0]
by_mouse(r > 1, sf_ok["free"], "linear (free, a, amplitude, |ratio|)")
# %% md
@linear
# %% md
### table2-linearity-index

> The median F1/F0 is 13.66 (quartiles 5.71 and 34.6) over all cells and 45.6 (9.36 and 87.7) over the direction or
> orientation selective cells, which are thus more linear than the general population.
# %% code [claim:table2-linearity-index]
def med(r, w):
    return f"{np.median(r[w]):.2f} (n = {w.sum()})"
for (k, sp_name, f), (r, f0) in LIN.items():
    w = sf_ok[k]
    # all nine: a cell without a good fit takes the condition with the largest mean response
    q = lin(np.where(w, near[k], best), SPONT[sp_name])
    r9 = np.abs((1 if "amp" in f else .5) * q[:, 0] / q[:, 1])
    pos = f0 > 0
    print(f"{k}, {sp_name}, {f}: all {med(r, w)}; DS/OS among them {med(r, w & sel)}; all nine DS/OS {med(r9, sel)}; "
          f"F0 > 0 only: all {med(r, w & pos)}, DS/OS {med(r, w & sel & pos)}, all nine {med(r9, sel & (q[:, 1] > 0))}")
w = sf_ok["free"]
r = LIN["free", "(a) stored Spont_mean", "F1 amplitude"][0]
print("Mann-Whitney, DS/OS against the rest of the well fitted (not in the paper): p =", round(stats.mannwhitneyu(r[w & sel], r[w & ~sel]).pvalue, 3))
print("largest possible F1/F0 without subtracting the spontaneous rate is 2; units above 2 here:", (r[w] > 2).sum())
# %% md
@lintab
# %% md
### dsos-linear

> 8 of the 9 direction or orientation selective cells respond linearly.
# %% code [claim:dsos-linear]
for k in ("free", "stored"):
    for sp_name, v in SPONT.items():
        q = lin(np.where(sf_ok[k], near[k], best), v)[sel]
        for f, sc in (("F1 amplitude", 1), ("F1 modulus", .5)):
            r = sc * q[:, 0] / q[:, 1]
            n = (np.abs(r) > 1).sum()
            print(f"{k}, {sp_name}, {f}: |ratio| above 1 in {n} of {sel.sum()} ({within(n, 8, .8)}); F0 <= 0 in {(r <= 0).sum()}, "
                  f"positive ratios above 1: {(r > 1).sum()} of {(r > 0).sum()}; {np.sort(r).round(2).tolist()}")
# %% md
@dslin
E
OPENBLAS_NUM_THREADS=2 $TMPDIR/v/bin/python $TMPDIR/dev.py $TMPDIR/nb1.py $TMPDIR/nb2.py $TMPDIR/nb3.py > $TMPDIR/o1.txt 2>$TMPDIR/e1.txt; tail -5 $TMPDIR/e1.txt; sed -n '/finding-contrast/,/finding-rf/p;/claim:sf-well/,$p' $TMPDIR/o1.txt| cut -c1-500
```

```
##### code [finding-contrast-fields]
stored parameters times the unit's peak rate give the stored curve c_curvefit: largest difference 0.012 spikes/s
c_gain equals Rmax - b of the fit to peak-normalised rates in 131 of 131
c_c50 equals the parameter h in 131 of 131
c_gain 1.166 (0.8965, 2.487), range -0.9019 to 49.87, n = 131 
c_c50 0.6192 (0.4585, 1.344), range 0.06417 to 49.48, n = 131 ; above the full contrast of 1: 41
contrast at 50% of the response at full contrast on the same stored curves: 0.4264 (0.3028, 0.5656), range 0.03596 to 0.9682, n = 131

##### code [finding-rf-sigma]
##### code [claim:sf-well-fitted]
free: 85 of 185 (within)
constrained: 72 of 185 (OUTSIDE)
stored: 83 of 185 (within)
stored, SSE rule: 92 of 185 (within)
free and stored agree on 183 units
free fits kept, with a negative kc or ks: 49 of 85
free, threshold 0.90: 118 ; 0.975: 46
without shared units, free: 82 of 180
  per mouse, well fitted (free): m0679 15/28, m0680 3/18, m0682 5/8, m0696 2/8, m0697 1/1, m0703 5/5, m0704 5/22, m0706 3/6, m0709 6/9, m0710 2/11, m0711 9/12, m0712 4/19, m0713 13/20, m0717 5/5, m0718 2/2, m0719 2/5, m0720 3/6

[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb4.py <<'E'
# %% md
## Contrast

### contrast-well-fitted

> 131 of 185 units were characterised for contrast tuning, and the hyperbolic function explains at least 95% of the
> variance in 128 of them.
# %% code [claim:contrast-well-fitted]
c_ok = {"constrained": R2["c", True] >= .95, "free": R2["c", False] >= .95, "stored": R2["c", "stored"] >= .95,
        "stored, SSE rule": SSE["c", "stored"] < .05}
print(f"units given the contrast set: {given['c'].sum()} ({within(given['c'].sum(), 131, 13.1)})")
for k, w in c_ok.items():
    print(f"{k}: {w.sum()} ({within(w.sum(), 128, 12.8)}), {100 * w.sum() / given['c'].sum():.1f}% of those given it")
for th in (.7, .8, .9, .975):
    print(f"   threshold {th}: {(R2['c', True] >= th).sum()}")
print("without shared units:", (c_ok["constrained"] & ~drop).sum(), "of", (given["c"] & ~drop).sum())
by_mouse(c_ok["constrained"], given["c"], "well fitted")
# %% md
@cwell
# %% md
### contrast-all-increase

> All cells increase their firing rate with increasing contrast, and none is suppressed by contrast.
# %% code [claim:contrast-all-increase]
Pc = {k: np.array([p if p is not None else [np.nan] * 4 for p in fits["c", f]]) for k, f in (("constrained", True), ("free", False))}
Pc["stored"] = np.c_[par[:, :2] * ev["c"][:, None], par[:, 2:]]
Pc["stored, SSE rule"] = Pc["stored"]
for k, w in c_ok.items():
    up = (Pc[k][:, 1] - Pc[k][:, 0]) * np.sign(Pc[k][:, 2]) > 0
    print(f"{k}: fitted curve rises in {(up & w).sum()} of {w.sum()}; falls in {units.name[w & ~up].tolist()}")
lo_hi = np.array([c["c_tuning"][[0, -1], 1] if g else [np.nan] * 2 for c, g in zip(cells, given["c"])])
rise = lo_hi[:, 1] - lo_hi[:, 0]
for k, w in (("well fitted", c_ok["constrained"]), ("all given the set", given["c"])):
    print(f"variant, mean rate at 0.98 above that at 0.10, {k}: {(rise[w] > 0).sum()} of {w.sum()}; change {quart(rise[w])} spikes/s")
i = np.where(given["c"] & ~(rise > 0))[0]
for j in i:
    print("   falls:", units.name[j], cells[j]["c_tuning"][:, 1].round(2).tolist(), "variance explained", R2["c", True][j].round(3))
# %% md
@cup
# %% md
### fig7e-contrast-gain

> The mean contrast gain is 0.98 +/- 0.04 spikes/s (SEM), ranging from 0.15 to 1.78, almost twice the 0.47 +/- 0.05
> spikes/s of an earlier study.
# %% code [claim:fig7e-contrast-gain]
CM = {k: pd.DataFrame([lgn.c_measures(p) if np.isfinite(p).all() else {} for p in v]) for k, v in Pc.items()}
for k, w in c_ok.items():
    for a in "ab":
        g = CM[k]["gain_" + a][w]
        for unit, z in (("per unit contrast", 1), ("per percent", 100)):
            print(f"{k}, amplitude ({a}), {unit}: {msem(g / z)}, median {g.median() / z:.3g} ({within(g.mean() / z, .98, .04)}); no such point in {g.isna().sum()}")
print("Variants (not in the criterion):")
w = c_ok["stored, SSE rule"]
g = CM["stored"]["gain_b"] / ev["c"]
print("   tangent slope of the stored curves, rates divided by the unit's peak:", msem(g[w]), "median", round(g[w].median(), 3))
print("   stored c_gain (Rmax - b, peak-normalised), 128 units of the SSE rule:", msem(gain_s[w]))
in_range = w & (c50_s >= .10) & (c50_s <= .98)
print("   stored c_gain, those of the 128 with c_c50 inside the printed range 0.10 to 0.98:", msem(gain_s[in_range]))
# %% md
@cgain
# %% md
### fig7f-c50

> C50 is spread widely, from 0.10 to 0.98, with a mean of 0.51 +/- 0.02 (SEM).
# %% code [claim:fig7f-c50]
for k, w in c_ok.items():
    for a in "ab":
        g = CM[k]["c50_" + a][w]
        print(f"{k}, amplitude ({a}): {msem(g)} ({within(g.mean(), .51, .02)}); no such point in {g.isna().sum()}")
    h = Pc[k][w, 3]
    print(f"   variant, parameter h: {msem(h)}, median {np.median(h):.3f}")
print("stored c_c50 (h), those of the 128 inside the printed range 0.10 to 0.98:", msem(c50_s[in_range]), "of", w.sum())
g = CM["constrained"].c50_b[c_ok["constrained"]]
print("  per mouse, median (constrained, b):", g.groupby(units.mouse[g.index]).median().round(2).to_dict())
fig, ax = plt.subplots(figsize=(6.2, 3))
ax.hist(g, np.arange(0, 1.01, .1), color=BLUE, edgecolor="white", lw=2)
ax.axvline(.51, color=MUTED, ls="--")
ax.set(xlabel="contrast at 50% of the response at full contrast", ylabel="cells", title="C50, amplitude above b; dashed, the paper's mean")
plt.show()
# %% md
@c50
# %% md
### fig7ad-contrast-response-types (blocked: methods underspecified)

> Contrast responses fall into four types, with early saturation at low threshold (11 of 128), sigmoid (9), nearly
> linear without saturation (50), and a rise only at higher contrast (58).

Neither the paper, the README nor `samplePlots.m` gives a rule, and no field holds the type. For information:
# %% code [claim:fig7ad-contrast-response-types]
w = c_ok["constrained"]
print("fields naming a type:", [n for n in cells.dtype.names if "type" in n.lower() or "class" in n.lower()])
print("exponent n:", quart(Pc["constrained"][w, 2]), "\nhalf-saturation h:", quart(Pc["constrained"][w, 3]))
print(pd.crosstab(pd.cut(Pc["constrained"][w, 2], [0, 1, 2, 4, 50.1]), pd.cut(Pc["constrained"][w, 3], [0, .3, .6, 1, 50.1]),
                  rownames=["n"], colnames=["h"]).to_string())
# %% md
## Flicker

### fig9c-mostly-transient

> Most cells respond transiently to full-field flicker, 121 of 127 (95.3%) with a transient/sustained index above 1.
# %% code [claim:fig9c-mostly-transient]
TR = {}
mean_rate = np.array([[x[k][0].size / x[k][1] / x["dur"] for k in ("spk_on", "spk_off")] if x else [np.nan] * 2 for x in flick])
for onset in ("stimulus", "response"):
    idx = np.full((N, 3), np.nan)
    for i, x in enumerate(flick):
        if x:
            idx[i, :2] = [lgn.transient_index(x[k][0], x["dur"], onset) for k in ("spk_on", "spk_off")]
            both = np.concatenate([x["spk_on"][0], x["spk_off"][0]])
            idx[i, 2] = lgn.transient_index(both, x["dur"], onset)
    a = "(a) stimulus onset" if onset == "stimulus" else "(b) response onset"
    TR[a, "(i) stimulus with more spikes"] = np.where(mean_rate[:, 0] >= mean_rate[:, 1], idx[:, 0], idx[:, 1])
    TR[a, "(i) stimulus of the unit's sign"] = np.where(on, idx[:, 0], idx[:, 1])
    TR[a, "(ii) both pooled"] = idx[:, 2]
for k, v in TR.items():
    for name, w in (("all", has_f), ("0.6 s phases", dur == .6), ("1.0 s phases", dur == 1)):
        p = 100 * (v[w] > 1).mean()
        print(f"{k[0]}, {k[1]}, {name}: transient {(v[w] > 1).sum()} of {w.sum()} ({p:.1f}%, {within(p, 95.3, 9.53)}), sustained {(v[w] <= 1).sum()}, median {np.median(v[w]):.2f}")
w = fi > 0
print(f"stored f_transient_index: above 1 in {(fi[w] > 1).sum()} of {w.sum()} above 0 ({100 * (fi[w] > 1).mean():.1f}%, {within(100 * (fi[w] > 1).mean(), 95.3, 9.53)}); median {np.median(fi[w]):.2f}")
print("rank correlation of the stored index with each reading:", {" ".join(z[:3] if z[0] == "(" else z for z in k): round(stats.spearmanr(fi[w], v[w])[0], 2) for k, v in TR.items()})
main = TR["(b) response onset", "(i) stimulus with more spikes"]
by_mouse(main > 1, has_f, "transient (b, i)")
# %% md
@flick
# %% md
## ON against OFF units

The polarity is the sign of the largest deviation of the stored average; the sign at the stored centre is a variant.
# %% code
def ttest(v, w, on=on):
    a, b = v[w & on & np.isfinite(v)], v[w & ~on & np.isfinite(v)]
    return dict(on=a.mean(), sem_on=stats.sem(a), n_on=len(a), off=b.mean(), sem_off=stats.sem(b), n_off=len(b), p=stats.ttest_ind(a, b).pvalue)


def show(name, r, e=None):
    t = f"{name}: ON {r['on']:.3f} +/- {r['sem_on']:.3f} (n = {r['n_on']}), OFF {r['off']:.3f} +/- {r['sem_off']:.3f} (n = {r['n_off']}), p = {r['p']:.3g}"
    if e:
        t += f"; ON {within(r['on'], e[0], e[1])}, OFF {within(r['off'], e[2], e[3])}"
    print(t)


on2 = pol[:, 1] > 0
# %% md
### fig10a-on-higher-gain

> ON-centre cells have a higher contrast gain than OFF-centre cells (1.10 +/- 0.05 against 0.87 +/- 0.06 spikes/s, P <
> 0.01).
# %% code [claim:fig10a-on-higher-gain]
e = (1.10, .05, .87, .06)
for k, w in c_ok.items():
    for a in "ab":
        v = CM[k]["gain_" + a].values
        show(f"{k}, amplitude ({a}), per unit contrast", ttest(v, w), e)
        show("      per percent contrast", ttest(v / 100, w), e)
        x, y = v[w & on & np.isfinite(v)], v[w & ~on & np.isfinite(v)]
        print(f"      medians ON {np.median(x):.2f}, OFF {np.median(y):.2f} (per unit contrast), Mann-Whitney p = {stats.mannwhitneyu(x, y).pvalue:.3g}")
print("Variants (not in the criterion):")
show("   polarity at the centre (constrained, b)", ttest(CM["constrained"].gain_b.values, c_ok["constrained"], on2))
show("   stored c_gain, 128 units", ttest(gain_s, c_ok["stored, SSE rule"]), e)
show("   stored c_gain, c_c50 from 0.10 to 0.98", ttest(gain_s, in_range), e)
# %% md
@f10a
# %% md
### fig10b-on-lower-c50

> ON-centre cells have a lower C50 than OFF-centre cells (0.47 +/- 0.03 against 0.56 +/- 0.03, P < 0.05).
# %% code [claim:fig10b-on-lower-c50]
e = (.47, .03, .56, .03)
for k, w in c_ok.items():
    for a in "ab":
        show(f"{k}, amplitude ({a})", ttest(CM[k]["c50_" + a].values, w), e)
print("Variants (not in the criterion):")
show("   polarity at the centre (constrained, a)", ttest(CM["constrained"].c50_a.values, c_ok["constrained"], on2), e)
show("   polarity at the centre (constrained, b)", ttest(CM["constrained"].c50_b.values, c_ok["constrained"], on2), e)
show("   without shared units (constrained, b)", ttest(CM["constrained"].c50_b.values, c_ok["constrained"] & ~drop), e)
show("   stored c_c50 (h), those from 0.10 to 0.98", ttest(c50_s, in_range), e)
# %% md
@f10b
# %% code
# The temporal frequency comparisons, under both readings of the units and of the amplitude.
UNITS = {"(a) band-pass by the peak": tf_ok & (TYPES["(a) by the peak"] == "band"), "(b) all fitted": tf_ok}
for amp in "ab":
    UNITS[f"(a) band-pass by the 50% points ({amp})"] = tf_ok & (TYPES[f"(b) by the 50% points, amplitude ({amp})"] == "band")
def tf_compare(measure, e):
    for u, w in UNITS.items():
        for amp in ("",) if measure == "p" else ("_a", "_b"):
            show(f"{u}{', amplitude (' + amp[-1] + ')' if amp else ''}", ttest(TFM[measure + amp].values, w), e)
# %% md
### fig10c-on-lower-preferred-tf

> ON-centre cells prefer lower temporal frequencies than OFF-centre cells (3.1 +/- 0.1 against 3.6 +/- 0.2 Hz, P <
> 0.01).
# %% code [claim:fig10c-on-lower-preferred-tf]
tf_compare("p", (3.1, .1, 3.6, .2))
show("variant, polarity at the centre, all fitted", ttest(TFM.p.values, tf_ok, on2))
show("variant, without shared units, all fitted", ttest(TFM.p.values, tf_ok & ~drop))
# %% md
@f10c
# %% md
### fig10d-on-narrower-bandwidth

> ON-centre cells have a narrower temporal frequency bandwidth than OFF-centre cells (4.9 +/- 0.3 against 6.5 +/- 0.3
> Hz, P < 0.001).
# %% code [claim:fig10d-on-narrower-bandwidth]
tf_compare("bw", (4.9, .3, 6.5, .3))
show("variant, polarity at the centre, all fitted, amplitude (a)", ttest(TFM.bw_a.values, tf_ok, on2))
# %% md
@f10d
# %% md
### fig10f-on-higher-low50

> ON-centre cells have a higher low50 than OFF-centre cells (1.0 +/- 0.1 against 0.6 +/- 0.1 Hz, P < 0.01).
# %% code [claim:fig10f-on-higher-low50]
tf_compare("low", (1.0, .1, .6, .1))
show("variant, polarity at the centre, all fitted, amplitude (a)", ttest(TFM.low_a.values, tf_ok, on2))
# %% md
@f10f
# %% md
### fig10e-high50-comparable

> The high50 of ON-centre and OFF-centre cells is comparable (7.2 +/- 0.4 against 7.6 +/- 0.3 Hz, P > 0.1).

The reading is chosen first, as the criterion says, by its distance from the six printed means of Figure 10C, 10D and
10F (mean absolute difference relative to the printed value), and only then is the test on high50 read.
# %% code [claim:fig10e-high50-comparable]
dist = {}
for u, w in UNITS.items():
    for amp in "ab":
        r = [ttest(TFM[m].values, w) for m in ("p", "bw_" + amp, "low_" + amp)]
        got = np.array([z for q in r for z in (q["on"], q["off"])])
        want = np.array([3.1, 3.6, 4.9, 6.5, 1.0, .6])
        dist[u, amp] = np.mean(np.abs(got - want) / want)
for k, v in sorted(dist.items(), key=lambda t: t[1]):
    print(f"distance {v:.3f}  {k[0]}, amplitude ({k[1]})")
chosen = min(dist, key=dist.get)
print("chosen:", chosen)
r = ttest(TFM["high_" + chosen[1]].values, UNITS[chosen[0]])
show("CHOSEN, high50", r)
print(f"difference OFF less ON: {r['off'] - r['on']:.2f} Hz (paper 7.6 - 7.2 = 0.4)")
print("all readings:")
tf_compare("high", None)
# %% md
@f10e
# %% md
### on-off-overlap-size-rates

> ON and OFF cells overlap considerably in receptive field size and in spontaneous and evoked activity.
# %% code [claim:on-off-overlap-size-rates]
def two_group(name, v, w, on=on):
    """The test of the Methods: t-test when both groups pass D'Agostino-Pearson (used above 30 values), else Mann-Whitney."""
    a, b = v[w & on & np.isfinite(v)], v[w & ~on & np.isfinite(v)]
    normal = [len(x) > 30 and stats.normaltest(x).pvalue > .05 for x in (a, b)]
    t = all(normal)
    p = stats.ttest_ind(a, b).pvalue if t else stats.mannwhitneyu(a, b).pvalue
    qa, qb = (np.percentile(x, [25, 75], method="hazen") for x in (a, b))
    print(f"{name}: {'t-test' if t else 'Mann-Whitney'} p = {p:.3g}{'  DIFFERS' if p < .05 else ''}; interquartile ranges overlap: {max(qa[0], qb[0]) <= min(qa[1], qb[1])}"
          f"\n     ON {quart(a)}\n     OFF {quart(b)}")
    return p
allu = np.ones(N, bool)
ps = [two_group("radius (circular units, deg)", radius, c0), two_group("spontaneous rate", spont, allu), two_group("evoked rate", evoked, allu)]
print("measures that differ:", sum(p < .05 for p in ps), "of 3")
print("with the polarity at the centre:")
ps2 = [two_group("radius", radius, c0, on2), two_group("spontaneous rate", spont, allu, on2), two_group("evoked rate", evoked, allu, on2)]
print("measures that differ:", sum(p < .05 for p in ps2), "of 3")
# %% md
@overlap
# %% md
### on-off-other-properties-comparable

> ON and OFF cells are comparable in spatial frequency tuning, direction and orientation selectivity, transient or
> sustained response, and linearity.
# %% code [claim:on-off-other-properties-comparable]
low = LOW["free"]["(a) fitted peak at or below 0.02"]
r1 = LIN["free", "(a) stored Spont_mean", "F1 amplitude"][0]
tests = [("preferred spatial frequency (free, a)", SFM["free"].pref.values, sf_ok["free"] & ~low),
         ("cut-off spatial frequency (free, a, amplitude b)", SFM["free"].cut_b.values, sf_ok["free"] & ~low),
         ("DSI", SEL[MAIN][:, 0], allu), ("OSI", SEL[MAIN][:, 1], allu),
         ("transient index (response onset, stimulus with more spikes)", main, has_f),
         ("F1/F0", r1, sf_ok["free"])]
ps = [two_group(*t) for t in tests]
print("measures that differ:", sum(p < .05 for p in ps), "of 6")
print("\nOther readings:")
low2 = LOW["free"]["(b) largest mean at 0.02"]
two_group("preferred spatial frequency (free, b)", SFM["free"].pref.values, sf_ok["free"] & ~low2)
two_group("cut-off (free, b)", SFM["free"].cut_b.values, sf_ok["free"] & ~low2)
for k, v in TR.items():
    two_group("transient index " + ", ".join(k), v, has_f)
two_group("stored transient index", fi, fi > 0)
print("\nwith the polarity at the centre, measures that differ:")
print(sum(two_group(*t, on2) < .05 for t in tests), "of 6")
# %% md
@others
# %% md
## Location in the LGN: blocked, data missing

`fig11-3d-model`, `fig11fg-cell-regions`, `fig11h-on-off-regions`, `fig11h-dsos-regions` and `fig11h-nonlinear-regions`
need the reconstructed volume, or a region or position for each unit.
# %% code [finding-no-location]
import lgn
cells = lgn.load()
print("fields of a unit:", ", ".join(cells.dtype.names))
words = ("region", "loc", "pos", "depth", "anterior", "coord", "polarity", "type", "onoff")
print("fields naming a location or a polarity:", [n for n in cells.dtype.names if any(w in n.lower() for w in words)])
print("temporal frequency fields:", [n for n in cells.dtype.names if n.startswith("tf_")], "(no fit or derived value, unlike sf_ and c_)")
print("a unit's name gives its cluster, channel and session:", str(cells[0]["name"][0]))
# %% code
print(f"notebook time {(time.time() - t_start) / 60:.1f} min")
E
sed -i 's/^started = time.time()$/started = t_start = time.time()/;' $TMPDIR/nb1.py
sed -i "s/^pd.set_option/BLUE, ORANGE, MUTED = \"#257de0\", \"#f47230\", \"#666666\"\nplt.rcParams.update({\"axes.spines.top\": False, \"axes.spines.right\": False})\npd.set_option/" $TMPDIR/nb1.py
OPENBLAS_NUM_THREADS=2 $TMPDIR/v/bin/python $TMPDIR/dev.py $TMPDIR/nb[1234].py > $TMPDIR/o1.txt 2>$TMPDIR/e1.txt; tail -5 $TMPDIR/e1.txt; sed -n '/claim:contrast-well/,$p' $TMPDIR/o1.txt| cut -c1-420; date -u
```

```
##### code [claim:contrast-well-fitted]
units given the contrast set: 131 (within)
constrained: 104 (OUTSIDE), 79.4% of those given it
free: 104 (OUTSIDE), 79.4% of those given it
stored: 104 (OUTSIDE), 79.4% of those given it
stored, SSE rule: 128 (within), 97.7% of those given it
   threshold 0.7: 128
   threshold 0.8: 123
   threshold 0.9: 117
   threshold 0.975: 93
without shared units: 100 of 127
  per mouse, well fitted: m0696 4/8, m0697 1/1, m0703 5/5, m0704 16/22, m0706 3/6, m0709 7/9, m0710 10/11, m0711 12/12, m0712 17/19, m0713 17/20, m0717 5/5, m0718 2/2, m0719 5/5, m0720 0/6

##### code [claim:contrast-all-increase]
constrained: fitted curve rises in 104 of 104; falls in []
free: fitted curve rises in 104 of 104; falls in []
stored: fitted curve rises in 104 of 104; falls in []
stored, SSE rule: fitted curve rises in 127 of 128; falls in ['ID:20. ch9-6 - m0712_mea2']
variant, mean rate at 0.98 above that at 0.10, well fitted: 104 of 104; change 7.589 (4.159, 13.71), range 0.8432 to 26.83, n = 104 spikes/s
variant, mean rate at 0.98 above that at 0.10, all given the set: 130 of 131; change 6.717 (3.455, 12.71), range -0.05717 to 26.83, n = 131 spikes/s
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
p='entries/tang-2016/lgn.py';s=open(p).read()
a=s.index("def fit_c(");b=s.index("def _fit_job(")
s=s[:a]+'''def fit_c(t, positive=True):
    """Eq. 5 by least squares, n from 0.1 to 50 and h from 0.01 to 50 (the stored fits end at 50). positive
    holds Rmax at or above zero. n is always positive: changing its sign and swapping b and Rmax gives the
    same curve, so a negative n adds nothing. h must be positive for a real power."""
    pk = t[:, 1].max()
    n, h, (b, rm) = _search(t[:, 0], t[:, 1] / pk, _hyper_design, _hyper_positive if positive else _lsq,
                            np.geomspace(0.1, 50, 22), np.geomspace(0.01, 50, 28))
    return np.array([b * pk, rm * pk, n, h])


'''+s[b:]
open(p,'w').write(s)
p='/tmp/claude-1001/nb2.py';s=open(p).read()
s=s.replace("""by_mouse(on, label="ON units")
# %% md
**Result: reproduced.** The stored spike-triggered averages give 87 ON and 98 OFF units by the sign of the
largest deviation, and 88 and 97 by the sign at the stored centre. The file stores the average at one lag, the
authors' choice, and no ON or OFF label.

### fig1d""","""by_mouse(on, label="ON units")
print("of the units whose sign differs, with a degenerate stored fit (below):", (bad & (pol[:, 0] != pol[:, 1])).sum())
# %% md
@onoff
# %% md
### fig1d""")
s=s.replace("""**Result: partially reproduced.** The file holds 185 units from 28 sessions. The 4 excluded units are not in it, so
their number cannot be checked. Sessions hold 1 to 15 units, where the paper says 3 to 12.

###""","""@yield
# %% md
###""").replace("(below):","(printed above):")
open(p,'w').write(s)
E
python3 $TMPDIR/fix.py
OPENBLAS_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/t2.py | tail -3
OPENBLAS_NUM_THREADS=2 $TMPDIR/v/bin/python $TMPDIR/dev.py $TMPDIR/nb[1234].py > $TMPDIR/o1.txt 2>$TMPDIR/e1.txt; tail -5 $TMPDIR/e1.txt; grep -n "^free, amp\|sign differs\|free: fitted" $TMPDIR/o1.txt| cut -c1-300
sed -n 691,731p tools/entry.py; sed -n 488,505p tools/entry.py; cat schemas/record.schema.json | head -5; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties'].get('findings') or s,indent=0)[:5000]); print(json.dumps(s.get('$defs',{}).get('outcome',s['properties'].get('outcomes')))[:3500])
E
sed -n 150,400p attempts/fouke-2025-01.yaml | grep -n "findings:" -A25
```

```
tf False r2 61 nsse 106 
c True r2 104 nsse 128 stored better 0 [] stored>.95 104 mine better by .01 2
c False r2 104 nsse 128 stored better 0 [] stored>.95 104 mine better by .01 2
140:units whose sign differs between the two: 7
143:of the units whose sign differs, with a degenerate stored fit (printed above): 6
424:free: fitted curve rises in 104 of 104; falls in []
436:free, amplitude (a), per unit contrast: 38.536 +/- 10.324 (n = 70, range 0.211 to 668), median 11.8 (OUTSIDE); no such point in 34
437:free, amplitude (a), per percent: 0.385 +/- 0.103 (n = 70, range 0.00211 to 6.68), median 0.118 (OUTSIDE); no such point in 34
438:free, amplitude (b), per unit contrast: 4627.496 +/- 3816.907 (n = 104, range 1.23 to 3.95e+05), median 14.5 (OUTSIDE); no such point in 0
439:free, amplitude (b), per percent: 46.275 +/- 38.169 (n = 104, range 0.0123 to 3.95e+03), median 0.145 (OUTSIDE); no such point in 0
457:free, amplitude (a): 0.362 +/- 0.016 (n = 100, range 0.0333 to 0.808) (OUTSIDE); no such point in 4
458:free, amplitude (b): 0.409 +/- 0.019 (n = 104, range 0.00235 to 0.82) (OUTSIDE); no such point in 0
512:free, amplitude (a), per unit contrast: ON 39.056 +/- 8.897 (n = 34), OFF 38.044 +/- 18.388 (n = 36), p = 0.961; ON OUTSIDE, OFF OUTSIDE
515:free, amplitude (b), per unit contrast: ON 9290.139 +/- 7767.443 (n = 51), OFF 140.801 +/- 113.549 (n = 53), p = 0.233; ON OUTSIDE, OFF OUTSIDE
538:free, amplitude (a): ON 0.329 +/- 0.020 (n = 48), OFF 0.393 +/- 0.024 (n = 52), p = 0.0441; ON OUTSIDE, OFF OUTSIDE
539:free, amplitude (b): ON 0.363 +/- 0.028 (n = 51), OFF 0.453 +/- 0.025 (n = 53), p = 0.018; ON OUTSIDE, OFF OUTSIDE
def strip_conclusions(nb):
    """The notebook without the author's conclusions, for a verifier's first round."""
    kept = []
    for cell in nb.cells:
[... 174 more lines not kept]
```

**Agent**

Now the conclusions, header and summary, plus the script that assembles the notebook and the entry files.

**Agent calls Bash**

```bash
cat > $TMPDIR/res.py <<'E'
RP,PR,NR="reproduced","partially reproduced","not reproduced"
RES={
"@yield":(PR,"The file holds 185 units from 28 sessions. The 4 excluded units are not in it, so their number cannot be checked. Every unit's largest grating response is above its spontaneous rate. Sessions hold 1 to 15 units, where the paper says 3 to 12."),
"@onoff":(RP,"The stored spike-triggered averages give 87 ON and 98 OFF units by the sign of the largest deviation, and 88 and 97 by the sign at the stored centre; both are within tolerance. The two disagree on 7 units, 6 of which have a degenerate stored Gaussian fit. The file stores the average at one lag, the authors' choice, and no ON or OFF label. The sign of the largest deviation is used below, as an assumption, because it does not depend on the fitted centre."),
"@fig1d":(RP,"It holds under the criterion's second reading, each axis taken separately: 73.0% of units lie in the horizontal range and 66.5% in the vertical one. Under the first reading, both coordinates inside at once, it narrowly fails, with 89 of 185 units (48.1%). Refitted centres give the same picture (47.0%, 71.4% and 64.9%)."),
"@fig1e":(PR,"Most receptive fields are circular by the paper's rule, but fewer than printed: 123 of 185 (66.5%) from the stored radii, below the tolerance of 67.6%, and 122 (65.9%) from a refit of the stored averages. Leaving out the 11 degenerate stored fits gives 70.7%."),
"@rfradius":(PR,"The median radius of the circular units is 6.38 deg and the largest 11.4 deg, both within tolerance. Four units exceed 10 deg, where the paper has 5, and the number of circular units is 123, not 139."),
"@spont":(RP,"149 of 185 units (80.5%) fire below 5 spikes/s and the median is 1.98 spikes/s, from the stored Spont_mean; the 1 s blank screens give 148 units and 1.88 spikes/s."),
"@evoked":(NR,"The largest mean rate over all grating conditions has a median of 12.06 spikes/s and a maximum of 43.8, against 7.3 and 35. Subtracting the spontaneous rate gives a median of 9.40 and a maximum of 38.7, which does not match either. No single stimulus set gives the printed median and quartiles."),
"@evabove":(RP,"The evoked rate is above the spontaneous rate in all 185 units under both readings of the spontaneous period, within the tolerance of the printed 98.9%. The paper's two exceptions are not found."),
"@slope":(NR,"The line through zero has a slope of 3.27 (95% CI 2.98 to 3.56) and an R2 of 0.13, 0.73 or 0.48 under the three definitions, against 2.25 and 0.31. With the spontaneous rate subtracted from the evoked rate the slope is 2.27, close to the printed one, but no R2 then matches."),
"@sfwell":(RP,"With kc and ks free, 85 of 185 units reach 95% of the variance, within the tolerance of 92 +/- 9.2; the authors' stored curves give 83. With kc and ks held non-negative the count is 72, outside it. The free fit is adopted as an assumption: it agrees with the stored curves on 183 of 185 units, and 44 stored curves are better than the constrained fit allows. The printed 92 itself is the count of stored curves under the SSE rule."),
"@sflow":(RP,"With the free fit and the fitted peak (reading a), 40 of 85 units (47.1%) are low-pass, within the tolerance of 51.1 +/- 5.11, though not over half. The largest measured mean (reading b) gives 42.4%, outside it. The stored curves give 42 of 83 (50.6%). With the constrained fit neither reading matches, so the outcome rests on the free fit."),
"@sfpref":(RP,"With the free fit and reading (a) the median preferred spatial frequency of the 45 band-pass units is 0.034 c/deg, and 0.035 from the stored curves. Reading (b) gives 0.030, just outside the tolerance. In 16 of the 45 cells the fitted peak lies between the two lowest frequencies tested."),
"@sfcut":(RP,"With the amplitude measured above b, the median cut-off of the 45 band-pass units is 0.149 c/deg, within 0.16 +/- 0.016; the stored curves also give 0.149. With the fitted rate itself as the amplitude no cell has a cut-off. With band-pass defined by the measured means (reading b) the median is 0.184, outside the tolerance."),
"@tfwell":(RP,"61 of 185 units reach 95% of the variance, against 58, with the peak held in the band or free. The SSE rule, which gives the printed counts for spatial frequency and contrast, gives 106 here."),
"@tftypes":(NR,"No reading matches. By the fitted peak, 57 of 61 units (93.4%) are band-pass, 3 low-pass and 1 high-pass, so band-pass is just above the tolerance (up to 92.95%). By the 50% points, 42 (68.9%) or 16 (26.2%) are band-pass. Band-pass tuning is the commonest type under the first two readings, and all three types occur under each."),
"@tfcut":(PR,"With the amplitude above the baseline of each side, the median high50 of the band-pass units is 5.82 Hz and the median bandwidth 5.06 Hz, both within tolerance, but the median low50 is 0.55 Hz, not 1.40. The low50 then exists in 17 of 57 cells only. With the fitted rate itself all three are outside (7.01, 0.89 and 6.14 Hz)."),
"@tfpref":(PR,"With band-pass taken by the fitted peak, the median preferred temporal frequency is 3.03 Hz, within 3.2 +/- 0.32, but 9 of 57 cells lie outside 1.8 to 6.05 Hz (range 0.59 to 6.11). Taking band-pass by the 50% points above the baseline meets both conditions (3.31 Hz, 1.99 to 4.08), but keeps only 16 cells. The first definition is adopted as an assumption, since its number of band-pass cells (57) is the closest to the paper's 49 with the second (42)."),
"@tfvals":(PR,"The numbers of cells do not match under any reading. By the 50% points of the fitted rate, 8 low-pass and 10 high-pass units are found, and 5 of the 9 printed values have a partner within 10% among their 18 values, which meets the criterion's bound for a partial match. With twice as many values as printed, some of these matches are expected by chance. By the fitted peak, 2 of 9 have a partner."),
"@dsos":(PR,"With Spont_mean subtracted and negative responses set to zero, 9 units are selective, 6.6% of 137, within 10% of the printed 7.0%. They are 8 above the DSI threshold and 3 above the OSI threshold, with 2 above both, where the paper has 7 and 2. This reading gives the stored indices in all 137 units. Several of the nine rest on few responses: one has a single direction above the spontaneous rate and another two."),
"@dsmed":(RP,"The median DSI is 0.0717 and the median OSI 0.1332, the printed values, with the printed quartiles, over 137 units. The paper gives 129 units. All four readings are within tolerance."),
"@dsround":(PR,"A minority of the nine selective units have non-circular receptive fields, but not three: 4 from the stored radii (ratios 0.15, 1.36, 1.33 and 1.31) and 2 from the refit. The unit with the ratio 0.15 has a degenerate stored fit, with radii of 0.0001 and 0.0004 deg."),
"@linear":(NR,"Under every reading fewer than half of the units are linear. With F1 as the amplitude, 35 of 85 units (41.2%) have F1/F0 above 1, and with the modulus 4 (4.7%), against 95.6%. The stored curves and the SSE rule give at most 44.6%. The gratings do modulate the units at 1 Hz (data check), but the modulation is mostly smaller than the mean response."),
"@lintab":(PR,"The median F1/F0 over all well-fitted units is 0.86, far from 13.66, under every reading below 1. All nine DS/OS units have a higher median (1.37), as the paper says, but the 3 that are among the well fitted do not (0.85). The difference is not significant (p = 0.88 for the 3 against the rest). The printed medians imply another scale for F1/F0, which the paper does not give."),
"@dslin":(NR,"5 of the 9 selective units have F1/F0 above 1 with F1 as the amplitude, and 2 or 3 with the modulus, against 8."),
"@cwell":(PR,"131 units were given the contrast set, as printed. The hyperbolic function explains at least 95% of the variance in 104 of them (79.4%), from this fit and from the authors' stored curves, below the tolerance around 128. The 128 stored curves with a summed squared error below 0.05 (SSE rule) explain as little as 52% of the variance."),
"@cup":(RP,"The fitted curve rises with contrast in all 104 well-fitted units, and the mean rate at 0.98 is above that at 0.10 in all of them. Of all 131 units one does not rise. It is badly fitted (52.6% of the variance) and its rates are flat, 0.54 to 0.79 spikes/s."),
"@cgain":(NR,"The tangent slope at 20% of the response at full contrast has a median of 11.8 (fitted rate) or 14.5 spikes/s (rate above b) per unit contrast, or 0.118 and 0.145 per percent. The means, 38.5 and 4627, are set by a few very steep fits; none is near 0.98. The printed mean, SEM and range are those of another quantity: the stored c_gain, which is Rmax - b of a fit to peak-normalised rates, over the 87 units whose stored c_c50 lies in the printed C50 range (0.982 +/- 0.039, 0.156 to 1.78)."),
"@c50":(NR,"The contrast at 50% of the response at full contrast has a mean of 0.36 (fitted rate) or 0.41 (rate above b), below 0.51 +/- 0.02, and is spread widely, from 0.002 to 0.82 for the latter. The printed mean is that of the stored c_c50, the parameter h, over the 87 of 128 units where it lies between 0.10 and 0.98 (0.513 +/- 0.021)."),
"@flick":(RP,"When the first 50 ms are counted from the response onset, 98.5% to 99.2% of 131 units are transient, within the tolerance of 95.3%. When they are counted from the stimulus onset, 69.5% to 84.7% are, outside it. The Discussion words the window as after response onset, which supports the first. The onset rule, the bin with the largest rise, is an assumption, and it favours a high index because it picks a peak. The stored index is above 1 in 121 of 127 units, the printed counts, but no reading reproduces its values (rank correlations 0.03 to 0.27)."),
"@f10a":(NR,"The mean gain does not differ between ON and OFF units under any reading (p from 0.18 to 0.96), and no mean is near the printed ones. The stored c_gain over the 87 units that give the printed overall mean is 0.95 for ON and 1.03 for OFF units (p = 0.30), so it does not show the difference either."),
"@f10b":(PR,"ON units have a lower C50 than OFF units, 0.33 against 0.39 (fitted rate, p = 0.044) and 0.36 against 0.45 (rate above b, p = 0.018), but the means are outside the tolerances. With the polarity read at the stored centre the p-values are 0.032 and 0.055. The stored h, limited to 0.10 to 0.98, gives 0.47 and 0.57 (p = 0.017), the printed values."),
"@f10c":(NR,"ON units prefer slightly lower temporal frequencies under every reading, but the difference is not significant (p from 0.081 to 0.49). Over all 61 fitted units the means are 2.6 and 2.9 Hz. The means match the printed ones only in the 16 units that are band-pass by the 50% points above the baseline."),
"@f10d":(NR,"The bandwidth does not differ significantly between ON and OFF units under any reading (p from 0.19 to 0.88). The measure exists in 12 to 42 of the 61 fitted units."),
"@f10f":(NR,"The low50 does not differ significantly under any reading (p from 0.095 to 0.98), and with the amplitude as the fitted rate it is lower in ON units (0.79 against 0.98 Hz over all fitted units), the opposite of the paper. With the polarity read at the stored centre that opposite difference has p = 0.033."),
"@f10e":(RP,"Under the reading closest to the printed means of the other three panels (band-pass by the 50% points of the fitted rate, 50% points above the baseline), high50 is 5.5 Hz in ON and 5.7 Hz in OFF units, p = 0.73. Seven of the eight readings agree. One, with 5 ON and 8 OFF units, finds a difference (p = 0.037), so the outcome rests on the choice of reading. Both means are below the printed 7.2 and 7.6 Hz."),
"@overlap":(RP,"Radius (p = 0.14), spontaneous rate (p = 0.56) and evoked rate (p = 0.29) do not differ between ON and OFF units, and the interquartile ranges overlap for all three. Reading overlap as the absence of a significant difference is the criterion's assumption."),
"@others":(RP,"None of the six measures differs at 0.05; the smallest p-values are 0.051 (OSI) and 0.093 (cut-off). With the polarity read at the stored centre, OSI (p = 0.026) and the transient index (p = 0.037) differ, which would make the outcome partial. The outcome rests on the assumption that the polarity is the sign of the largest deviation."),
}
E
cat > $TMPDIR/build.py <<'E'
import re,textwrap,nbformat,yaml,json,sys
T='/tmp/claude-1001/';exec(open(T+'res.py').read())
E='entries/tang-2016/'
src=''.join(open(T+f'nb{i}.py').read() for i in (1,2,3,4))
claims=yaml.safe_load(open('claims/tang-2016.yaml'))['claims']
order=[];cur=None;out={}
for l in src.splitlines():
    m=re.match(r'# %% code \[claim:(.*)\]',l)
    if m: cur=m[1];order.append(cur)
    if l.startswith('@'): out[cur]=RES[l][0]
BLOCK={"fig7ad-contrast-response-types":"blocked: methods underspecified"}
for c in claims:
    if c['id'].startswith('fig11'): BLOCK[c['id']]="blocked: data missing"
assert set(out)|set(BLOCK)=={c['id'] for c in claims},set(c['id'] for c in claims)^(set(out)|set(BLOCK))
json.dump({'out':out,'block':BLOCK},open(T+'out.json','w'))
head='''# Reproducing Tang et al. (2016) from Dryad b2t22

**Paper.** Tang J, Ardila Jimenez SC, Chakraborty S, Schultz SR (2016). Visual Receptive Field Properties of Neurons in
the Mouse Lateral Geniculate Nucleus. *PLOS ONE*. [doi:10.1371/journal.pone.0146017](https://doi.org/10.1371/journal.pone.0146017).
The claims file was written from the full text of the version of record (PMC4712148).

**Dataset.** [DRYAD:b2t22](https://doi.org/10.5061/dryad.b2t22), version id 2614. It is the only version Dryad lists
(version number 1), so there was no other to choose, and the paper cites none. Files, with the MD5 of Dryad's file list, which
the staged copies match:

| File | MD5 | SHA-256 of the copy read |
|---|---|---|
| cells.mat | 097ca093b6b4ec21489cb21e2212769b | 476c79ae62508423fb757236213f33e3334f9ba0569e497d9cfc8a8ff10a2ae2 |
| README_for_cells.pdf | 5a22d591e5447b49fbeab4a0b947f9f4 | e4a7ee9ee1efb06840f6787727d4b24a77421954b2b07a272d0f2aa39c4905ef |
| samplePlots.m | a069755d50a4d69c3afe5123e4904e28 | cfa04530643c5b96a100bb6c758f97631e4c176147ee20218155476674f4e490 |

**What it holds.** For 185 units: spike times of every grating and flicker trial, mean tuning curves, the authors' fitted
curves for spatial frequency and contrast, receptive field maps with fitted centres and radii, and derived values. It holds
no location in the LGN, no ON or OFF label and no temporal frequency fits. `samplePlots.m` only plots stored fields; it
contains no analysis.

**Outside inputs.** None. No random numbers are drawn anywhere in this notebook.

**How readings are shown.** Where a criterion names several readings, each is printed. "Free" and "constrained" are this
notebook's fits without and with the bounds the criterion names; "stored" are the authors' curves; "SSE rule" is explained
under the fits. "Within" and "OUTSIDE" compare a value with the claims file's tolerance.

| Claim | Status |
|---|---|
'''+'\n'.join(f"| {c['id']} | {'tested' if c['id'] in out else BLOCK[c['id']]} |" for c in claims)
n=lambda k:sum(v==k for v in out.values())
summ='''## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from
the paper's method.

| Claim | Outcome |
|---|---|
'''+'\n'.join(f"| {c['id']} | {out.get(c['id']) or BLOCK[c['id']]} |" for c in claims)+f'''

{n(RP)} reproduced, {n(PR)} partially reproduced, {n(NR)} not reproduced, {len(BLOCK)} blocked.

**How the analysis differs from the paper's.** The tuning curves were fitted again, since the paper gives no starting values or
bounds, and units were kept by the variance explained, as the paper words it. The authors' stored curves show that their
counts came from another rule. The contrast gain and C50 follow the Methods' definitions, which the stored values do not.
ON and OFF come from the sign of the stored average, as the file has no label. The choices the paper leaves open were run
under each reading.

**What was found about the dataset.**

- In six pairs of units from one session, 45% to 78% of the smaller unit's spikes coincide within 0.5 ms with the larger
  unit's, at one fixed lag. Fifteen pairs share at least 20%. Leaving out five of the units changes no outcome where this was
  checked.
- `c_gain` and `c_c50` are the fit parameters Rmax - b and h, of a fit to peak-normalised rates, not the contrast gain and
  C50 of the Methods. `c_c50` is above 1, beyond full contrast, in 41 of 131 units.
- No unit has a location, a polarity label or a temporal frequency fit.
- 42 units from six sessions have flicker phases of 1.0 s with 200 presentations each, where the paper describes 0.6 s and 400.
- Eleven units have a degenerate stored receptive field fit.
- 137 units have direction indices, not 129, and the unit names hold 17 mouse numbers, not 20.

**What was found about the paper.** The rule for a good fit, the contrast gain and C50, and the scale of F1/F0 are not as the Methods
describe them; the evoked rates do not follow from the stored responses.'''
summ=summ.replace("**How the analysis differs from the paper's.**","### Differences from the paper's method\n\n").replace("**What was found about the dataset.**","### Findings about the dataset").replace("**What was found about the paper.** ","### Findings about the paper\n\n")
for a in ("Paper","Dataset","What it holds","Outside inputs","How readings are shown"): head=head.replace(f"**{a}.**",f"{a}:")
cells=[nbformat.v4.new_markdown_cell(head)]
for b in re.split(r'^# %% ',src,flags=re.M)[1:]:
    h,_,body=b.partition('\n');body=body.strip('\n')
    if h.startswith('md'):
        if body.startswith('@'):
            o,t=RES[body];body='\n'.join(textwrap.wrap(f"**Result: {o}.** {t}",118,break_long_words=False,break_on_hyphens=False))
        body=body.replace("**How the paper's units were chosen.**","How the paper's units were chosen:")
        cells.append(nbformat.v4.new_markdown_cell(body))
    else:
        m=re.search(r'\[(.*)\]',h);c=nbformat.v4.new_code_cell(body)
        if m: c.metadata['tags']=[m[1]]
        cells.append(c)
cells.append(nbformat.v4.new_markdown_cell(summ))
for i,c in enumerate(cells): c['id']=f'c{i:03d}'
nb=nbformat.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
nbformat.write(nb,E+'reproduce_tang_2016.ipynb')
open(E+'requirements.in','w').write('matplotlib\nnumpy\npandas\nscipy\n')
open(E+'entry.yaml','w').write('''schema_version: 1
name: tang-2016
type: reproduction
title: Receptive field properties of mouse LGN neurons (Tang et al. 2016)
description: Tests the findings of Tang, Ardila Jimenez, Chakraborty and Schultz (2016) on Dryad dataset
  b2t22, which holds spike times, tuning curves and receptive field maps of 185 units from the mouse
  lateral geniculate nucleus. It refits the spatial frequency, temporal frequency and contrast tuning,
  recomputes linearity, direction selectivity and the flicker response from the spikes, and compares
  ON and OFF units. The locations of the units in the nucleus are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_tang_2016.ipynb
  title: Reproducing Tang et al. (2016) from Dryad b2t22
  runtime_minutes: 2
helpers:
- lgn.py
related:
- id: dryad:b2t22/2614
  relation: uses_data
- id: doi:10.1371/journal.pone.0146017
  relation: reproduces
''')
title={c['id']:c['statement'] for c in claims}
open(E+'README.md','w').write('''# Tang, Ardila Jimenez, Chakraborty & Schultz (2016) from Dryad b2t22

Tests the findings of [Tang et al. (2016)](https://doi.org/10.1371/journal.pone.0146017) on
[DRYAD:b2t22](https://doi.org/10.5061/dryad.b2t22), version id 2614, which holds the spike times, tuning
curves and receptive field maps of 185 units from the mouse lateral geniculate nucleus.

| Claim | Outcome |
|---|---|
'''+'\n'.join(f"| {' '.join(title[c['id']].split())} | {(out.get(c['id']) or BLOCK[c['id']]).capitalize()} |" for c in claims)+'''

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the stored mean rates against counts from the spike times, the conditions and
durations against Table 1, the clock of the spike times and the temporal frequency labels against the
modulation of the responses, the flicker labels against the receptive field polarity, the stored fits
and indices against recomputed ones, and the units of each session against each other for shared spikes.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/tang-2016-01.yaml`](../../attempts/tang-2016-01.yaml).

- `reproduce_tang_2016.ipynb`: the analysis. It takes about a minute.
- `lgn.py`: loading, the tuning fits, and the measures. Other notebooks on this dataset can import it.
''')
print(out);print(len(out),n(RP),n(PR),n(NR),len(BLOCK))
E
$TMPDIR/v/bin/python $TMPDIR/build.py && time python tools/entry.py lock entries/tang-2016 2>&1 | tail -5; time python tools/entry.py all entries/tang-2016 2>&1 | tail -15; ls executed/tang-2016; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/build.py", line 1, in <module>
    import re,textwrap,nbformat,yaml,json,sys
ModuleNotFoundError: No module named 'yaml'
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]
entry.py: error: [PosixPath('entries/tang-2016')] has no entry.yaml

real	0m0.211s
user	0m0.146s
sys	0m0.033s
ls: cannot access 'executed/tang-2016': No such file or directory
Sat Dec 26 02:14:29 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='/tmp/claude-1001/res.py';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("The first definition is adopted as an assumption, since its number of band-pass cells (57) is the closest to the paper's 49 with the second (42).","The 50% points of the fitted rate give the same result as the peak (3.04 Hz, 5 of 42 cells outside). The definition by the peak is adopted as an assumption: it and the second, with 57 and 42 cells, come nearest to the paper's 49, and both give this outcome.")
r("p from 0.18 to 0.96","p from 0.23 to 0.96")
open(p,'w').write(s)
p='/tmp/claude-1001/build.py';s=open(p).read()
r("Leaving out five of the units changes no outcome where this was\n  checked.","Leaving out five of the units moves the results little where this was\n  checked.")
open(p,'w').write(s)
E
uv pip install -q --python $TMPDIR/v/bin/python pyyaml jsonschema
$TMPDIR/v/bin/python $TMPDIR/build.py && time python tools/entry.py lock entries/tang-2016 2>&1 | tail -5; python tools/entry.py check entries/tang-2016 | tail; time python tools/entry.py run entries/tang-2016 2>&1 | tail -15; ls executed/tang-2016; date -u
```

```
{'unit-yield': 'partially reproduced', 'on-off-proportions': 'reproduced', 'fig1d-rf-centres': 'reproduced', 'fig1e-circular-fields': 'partially reproduced', 'rf-radius': 'partially reproduced', 'spontaneous-below-5': 'reproduced', 'fig2a-evoked-rate': 'not reproduced', 'evoked-above-spontaneous': 'reproduced', 'fig2b-evoked-slope': 'not reproduced', 'sf-well-fitted': 'reproduced', 'sf-low-pass-half': 'reproduced', 'fig3b-preferred-sf': 'reproduced', 'fig3c-cutoff-sf': 'reproduced', 'tf-well-fitted': 'reproduced', 'tf-tuning-types': 'not reproduced', 'fig4-bandpass-cutoffs': 'partially reproduced', 'fig4e-preferred-tf': 'partially reproduced', 'fig5-low-high-pass-values': 'partially reproduced', 'fig8-selective-cells': 'partially reproduced', 'fig8cd-median-indices': 'reproduced', 'dsos-noncircular': 'partially reproduced', 'fig6c-mostly-linear': 'not reproduced', 'table2-linearity-index': 'partially reproduced', 'dsos-linear': 'not reproduced', 'contrast-well-fitted': 'partially reproduced', 'contrast-all-increase': 'reproduced', 'fig7e-contrast-gain': 'not reproduced', 'fig7f-c50': 'not reproduced', 'fig9c-mostly-transient': 'reproduced', 'fig10a-on-higher-gain': 'not reproduced', 'fig10b-on-lower-c50': 'partially reproduced', 'fig10c-on-lower-preferred-tf': 'not reproduced', 'fig10d-on-narrower-bandwidth': 'not reproduced', 'fig10f-on-higher-low50': 'not reproduced', 'fig10e-high50-comparable': 'reproduced', 'on-off-overlap-size-rates': 'reproduced', 'on-off-other-properties-comparable': 'reproduced'}
37 15 11 11 6
wrote tang-2016/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.388s
user	0m0.239s
sys	0m0.067s
error: entries/tang-2016/lgn.py: names a local path; stream the data from the archive
1 error(s)
Installed kernelspec registry-tang-2016 in executed/tang-2016/.venv/share/jupyter/kernels/registry-tang-2016
pass  reproduce_tang_2016.ipynb  (56 s)

real	0m59.853s
user	2m35.750s
sys	0m4.826s
reproduce_tang_2016.ipynb
result.json
Sat Dec 26 02:15:51 U
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "LOCAL_PATH\|ENCORE_LOCAL_DATA\|staged\|/tmp" -r tools/*.py docs/archives* docs/*.md .github/workflows/check.yml | grep -v "pilot-notes" | cut -c1-260 | head -50; sed -n 475,487p tools/entry.py
```

```
tools/build_site.py:4:    python tools/build_site.py --demo 150 --output /tmp/demo-site
tools/entry.py:75:LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
tools/entry.py:476:    """Whether a local path in the code is inside the dataset directory `encore check` gave (ENCORE_LOCAL_DATA):
tools/entry.py:478:    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
tools/entry.py:495:    if any(not _local_data(code, m.start() + 1) for m in LOCAL_PATH.finditer(code)):
tools/stage_files.py:8:the agent's commands; its files go to /tmp/<archive>/<id>/<version>/, where its access sentence tells the agent
tools/stage_files.py:28:    staged = [a for a in ALL.values() if a.stage]
tools/stage_files.py:30:        keys = [t["key"] for t in datasets.targets() if t["archive"] in {a.key for a in staged}]
tools/stage_files.py:41:            print(f"::warning::{datasets.label(key)}: no {', '.join(missing)}, so its files are not staged")
tools/stage_files.py:50:            print(f"::error::{datasets.label(key)}: the files were not staged: {type(err).__name__}: {err}")
tools/submission.py:15:`pack` reads the changes a run left staged in a checkout of the registry (`git add`), against the commit checked out:
tools/submission.py:134:def staged(root: Path) -> tuple[list[str], list[str]]:
tools/submission.py:148:    changed, removed = staged(root)
docs/archives/dryad.md:37:  `/tmp/dryad/<id>/<version id>/` and checks each against the SHA-256 the file
docs/archives.md:56:   repository's secrets. The access sentence then points agents to the staged
docs/archives.md:56:   repository's secrets. The access sentence then points agents to the staged
.github/workflows/check.yml:107:      - name: Which datasets' files the entry needs staged
.github/workflows/check.yml:108:        id: staged
.github/workflows/check.yml:128:          print("key=" + ("staged-" + "-".join(sorted(keys)) if keys else ""))
.github/workflows/check.yml:132: 
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
ls tools tools/archives 2>/dev/null | head -80; grep -rn "access\b.*=\|def access\|def stage\|\"/tmp\|'/tmp\|gettempdir\|Path(\"/" tools --include=*.py | cut -c1-240 | head -30; sed -n 45,75p docs/archives.md; grep -rn "local path" docs/*.md docs/archives tests | grep -v pilot-notes | cut -c1-240 | head
```

```
tools:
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
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/tang-2016; ENCORE_LOCAL_DATA=/tmp/dryad/b2t22/2614 python tools/entry.py check entries/tang-2016
cat > $TMPDIR/cmp.py <<'E'
import nbformat,difflib,base64
nb=nbformat.read('executed/tang-2016/reproduce_tang_2016.ipynb',4)
t=''.join(o.get('text','') for c in nb.cells if c.cell_type=='code' for o in c.outputs if o.output_type=='stream')
import re
d=re.sub(r'^\n?#####.*\n','',open('/tmp/claude-1001/o1.txt').read(),flags=re.M)
a=[l for l in d.splitlines() if l.strip()];b=[l for l in t.splitlines() if l.strip()]
for l in list(difflib.unified_diff(a,b,lineterm='',n=0))[:60]: print(l[:230])
k=0
for c in nb.cells:
    if c.cell_type=='code':
        for o in c.outputs:
            if o.output_type=='error' or o.get('name')=='stderr': print('ERR',o)
            if 'data' in o and 'image/png' in o['data']: open(f'/tmp/claude-1001/fig{k}.png','wb').write(base64.b64decode(o['data']['image/png']));k+=1
print(k)
E
$TMPDIR/v/bin/python $TMPDIR/cmp.py
$TMPDIR/v/bin/python -c "
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as p
f,a=p.subplots(1,3,figsize=(15,4))
for i,x in enumerate(a): x.imshow(p.imread(f'/tmp/claude-1001/fig{i}.png'));x.axis('off')
f.savefig('/tmp/claude-1001/figs.png')"
```

**Agent calls Bash**

```bash
sed -n 1,400p $TMPDIR/o1.txt | grep -n "SSE rule: \|ratio\b" | head -4; python3 -c "
import re;s=open('/tmp/claude-1001/res.py').read();print('—' in s,'rather' in s)"; sed -n 1,15p questions/$(ls questions | head -1) | head -5; grep -n "attempt_date\|\"date\"\|\"required\"" schemas/attempt.schema.json | head
```

```
error: entries/tang-2016/lgn.py: names a local path; stream the data from the archive
1 error(s)
0 error(s)
--- 
+++ 
@@ -89 +89 @@
-fits done in 0 s
+fits done in 34 s
@@ -594 +594 @@
-notebook time 0.2 min
+notebook time 0.8 min
3
```

```
155:stored rf_sigma: circular 123 of 185 (66.5%, OUTSIDE); ratio 1.025 (0.868, 1.29), range 0.02207 to 116.4, n = 185
156:   wider horizontally 43, wider vertically 19; circular by the inverse ratio 127
157:refit: circular 122 of 185 (65.9%, OUTSIDE); ratio 0.9916 (0.8429, 1.242), range 0.1784 to 1.886, n = 185
158:   wider horizontally 39, wider vertically 24; circular by the inverse ratio 130
False False
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
7:  "required": [
12:    "date",
32:        "required": [
94:        "required": [
117:    "date": {
119:      "format": "date"
129:      "required": [
130:        "date",
134:        "date": {
136:          "format": "date"
```

**Agent**

The path is the only error, and the executed notebook gives exactly the numbers my conclusions quote. I'm viewing the figures and writing the attempt record.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import json,yaml,re
T='/tmp/claude-1001/';exec(open(T+'res.py').read());J=json.load(open(T+'out.json'))
src=''.join(open(T+f'nb{i}.py').read() for i in (1,2,3,4));key={};cur=None
for l in src.splitlines():
    m=re.match(r'# %% code \[claim:(.*)\]',l)
    if m: cur=m[1]
    if l.startswith('@'): key[cur]=l
NBK='reproduce_tang_2016.ipynb'
claims=yaml.safe_load(open('claims/tang-2016.yaml'))['claims']
M={'unit-yield':[185,0],'on-off-proportions':[87,98],'fig1e-circular-fields':66.5,'rf-radius':[6.375,4,11.4],'spontaneous-below-5':[80.5,1.978],
'fig2a-evoked-rate':[12.06,43.77],'evoked-above-spontaneous':100.0,'fig2b-evoked-slope':[3.272,0.131],'sf-well-fitted':85,'sf-low-pass-half':47.1,
'fig3b-preferred-sf':0.034,'fig3c-cutoff-sf':0.149,'tf-well-fitted':61,'tf-tuning-types':[93.4,3,1],'fig4-bandpass-cutoffs':[5.822,0.5544,5.055],
'fig4e-preferred-tf':3.031,'fig6c-mostly-linear':41.2,'table2-linearity-index':[0.86,1.37],'dsos-linear':5,'contrast-well-fitted':[131,104],
'fig7e-contrast-gain':38.54,'fig7f-c50':0.362,'fig8-selective-cells':[8,3],'fig8cd-median-indices':[0.0717,0.1332],'dsos-noncircular':4,
'fig9c-mostly-transient':98.5,'fig10a-on-higher-gain':[39.06,38.04],'fig10b-on-lower-c50':[0.329,0.393],'fig10c-on-lower-preferred-tf':[2.678,2.893],
'fig10d-on-narrower-bandwidth':[6.006,6.090],'fig10f-on-higher-low50':[0.785,0.937]}
del M['unit-yield']
FIT="The paper gives no starting values or bounds; a grid of shape parameters followed by bounded least squares is used, a standard choice."
FREE="Assumed: kc and ks of Eq. 2 are not held non-negative. The paper gives no bounds. The free fit agrees with the authors' stored curves, which reach variances the constrained fit cannot."
POL="Assumed: ON or OFF is the sign of the largest deviation of the stored spike-triggered average from its median. The Methods say only that polarity comes from the receptive field; the sign at the stored centre, which differs in 7 units, is shown as a variant."
SP="The spontaneous period is not named in the paper; both readings of the criterion are shown."
D={
'unit-yield':["The excluded units are not in the file, so only the 185 is tested."],
'on-off-proportions':["The file has no ON or OFF label. The sign is read from the stored average, at the one lag the authors stored, in two ways that agree on the outcome."],
'fig1d-rf-centres':["The stored centres are used, with a refit as a check. The criterion's two readings disagree; the claim is reproduced under the second (each axis separately) and not under the first (both at once, 48.1%)."],
'fig1e-circular-fields':["The stored radii are used, as the criterion says; the refit is a check."],
'rf-radius':["The stored radii are used; the count is over 123 circular units, not 139."],
'spontaneous-below-5':[SP],
'fig2a-evoked-rate':["The response is the mean rate over the whole grating, which the stored tuning curves are."],
'evoked-above-spontaneous':[SP],
'fig2b-evoked-slope':[SP,"R2 of a line through zero is computed in the criterion's three ways."],
'sf-well-fitted':[FREE,FIT],'sf-low-pass-half':[FREE,"The two readings of low-pass disagree; the claim matches under reading (a) and not (b)."],
'fig3b-preferred-sf':[FREE,"The two readings of low-pass disagree; the claim matches under reading (a) and not (b)."],
'fig3c-cutoff-sf':[FREE,"The amplitude is the fitted rate above b (reading b); under reading (a) no cell has a cut-off. The claim matches with band-pass by the fitted peak and not by the largest measured mean."],
'tf-well-fitted':[FIT],'tf-tuning-types':["The paper gives no rule for the types; the criterion's readings are all shown."],
'fig4-bandpass-cutoffs':["Band-pass units are those of each reading of tf-tuning-types; the measured values are for band-pass by the fitted peak and the amplitude above the baseline of each side."],
'fig4e-preferred-tf':["Assumed: band-pass cells are those whose fitted peak lies inside the band presented. The paper gives no rule. This definition and the one by the 50% points of the fitted rate give numbers of cells near the paper's 49 and the same outcome; the third keeps 16 cells and would give reproduced."],
'fig5-low-high-pass-values':["The numbers of cells differ from the paper's, so values are paired by the largest number of one-to-one matches within 10%, not in sorted order."],
'fig6c-mostly-linear':["F1 is computed from the spike times without bins; the paper gives no bin.","The units are the 85 well fitted here, not the paper's 92."],
'table2-linearity-index':["The unit F1/F0 readings are those of fig6c-mostly-linear. A selective unit without a good spatial frequency fit takes the tested frequency with the largest response. The measured values are for the 85 well-fitted units and for all nine selective units; the DS/OS median is higher only in this second reading of the units."],
'dsos-linear':["A selective unit without a good spatial frequency fit takes the tested frequency with the largest response."],
'contrast-well-fitted':[FIT],'contrast-all-increase':["The units are the 104 well fitted here, not 128."],
'fig7e-contrast-gain':["The units are the 104 well fitted here, not 128. The measured value is for the fitted rate as amplitude, per unit contrast."],
'fig7f-c50':["The units are the 104 well fitted here, not 128. The measured value is for the fitted rate as amplitude."],
'fig8-selective-cells':["Negative responses are set to zero, the criterion's second reading, which reproduces the stored indices. The cells above both thresholds are counted in both."],
'fig8cd-median-indices':["137 units have an index in this reading, where the paper has 129."],
'dsos-noncircular':["The stored radii are used; the refit is a check. The criterion gives no rule for a partial match; partial is used because non-circular fields are found in a minority of the nine, but not in three."],
'fig9c-mostly-transient':["Assumed: the response starts at the 50 ms bin with the largest rise after stimulus onset. The Methods say the first 50 ms of the response and the Discussion after response onset, with no detection rule. Counting from the stimulus onset gives 69.5% to 84.7%, outside the tolerance.","42 of the 131 units have phases of 1.0 s, not 0.6 s.","The white phase is taken to be spk_on, from the legend of Figure 9A and the README; the 0.6 s sessions are consistent with this and the 1.0 s ones do not show it."],
'fig10a-on-higher-gain':[POL],'fig10b-on-lower-c50':[POL],'fig10c-on-lower-preferred-tf':[POL],'fig10d-on-narrower-bandwidth':[POL],'fig10f-on-higher-low50':[POL],
'fig10e-high50-comparable':["Assumed: the reading is the one nearest to the printed means of Figure 10C, 10D and 10F (mean relative difference), as the criterion says. One of the eight readings gives another outcome.",POL],
'on-off-overlap-size-rates':["Assumed, as the criterion says: overlap is read as the absence of a significant difference.",POL],
'on-off-other-properties-comparable':[POL,"The spatial frequency measures use the free fit and reading (a) of low-pass, F1/F0 the amplitude and Spont_mean, and the transient index the response onset. The other readings of low-pass and of the transient index shown also find no difference."],
}
ASS={'sf-well-fitted','sf-low-pass-half','fig3b-preferred-sf','fig3c-cutoff-sf','fig4e-preferred-tf','fig9c-mostly-transient','fig10e-high50-comparable','on-off-overlap-size-rates','on-off-other-properties-comparable'}
Q={'sf-well-fitted':" Question for the authors: were the parameters of Eq. 2 bounded, and was the criterion the variance explained or the summed squared error of peak-normalised rates?",
'fig4e-preferred-tf':" Question for the authors: by what rule was a unit called band-pass, low-pass or high-pass?",
'fig9c-mostly-transient':" Question for the authors: how was the response onset found, and which stimulus was used?",
'fig6c-mostly-linear':" Question for the authors: how is F1 scaled, and which spontaneous rate is subtracted?",
'fig10e-high50-comparable':" Question for the authors: which units enter Figure 10C to 10F, and is the 50% amplitude measured above the baseline?",
'on-off-other-properties-comparable':" Question for the authors: how was the polarity read from the spike-triggered average, and can the ON and OFF labels be shared?"}
B={'fig7ad-contrast-response-types':('methods_underspecified',"The paper describes the four types in words, with no rule. Neither the README, samplePlots.m nor any field of the file gives a rule or the type of a unit. The spread of the fitted exponent (median 1.68) and half-saturation (median 0.70) over the 104 well-fitted units is shown for information. Question for the authors: how were the units assigned to the four types?")}
for c in claims:
    if c['id'].startswith('fig11'):
        B[c['id']]=('data_missing',"The dataset holds no image stack or volume. The paper names no other archive for them, and Dryad lists three files, none of them images." if c['id']=='fig11-3d-model' else "No field gives a unit's region or position in the LGN, and the README describes none. A unit's name gives only its cluster, channel and session.")
outs=[]
for c in claims:
    i=c['id'];tag='claim:'+i
    if i in B:
        o=dict(claim=i,outcome='blocked',blocked_by=B[i][0],notebook=NBK,output=tag if 'fig7' in i else 'finding-no-location',notes=B[i][1])
    else:
        o=dict(claim=i,outcome=J['out'][i].replace(' ','_'),notebook=NBK,output=tag)
        if i in M: o['measured']=M[i]
        if i in ASS: o['assumed']=True
        o['notes']=RES[key[i]][1]+Q.get(i,'');o['deviations']=D[i]
    outs.append(o)
def f(kind,st,sev=None,tag=None,about=None):
    d=dict(kind=kind,statement=st)
    if about:d['about']=about
    if sev:d['severity']=sev
    if tag:d.update(notebook=NBK,output=tag)
    return d
F=[
f('other',"Units of one session share spikes. In six pairs, 45% to 78% of the smaller unit's spikes coincide within 0.5 ms with a spike of the larger unit, at one fixed lag of at most 0.2 ms, where 0.2% to 1.2% would by chance; 15 of 698 pairs share at least 20%. This is consistent with spikes of one neuron having been sorted into two units. The units are not independent, and nothing in the file marks them. The highest are ID:13 and ID:10 of m0711_mea1, ID:21 and ID:24 of m0713_mea2, and ID:30 and ID:18 of m0712_mea1.",'critical','finding-shared-spikes','data'),
f('metadata_error',"c_gain and c_c50 are described as the contrast gain and C50, but hold the parameters Rmax - b and h of a fit to peak-normalised rates, in all 131 units. They are not the tangent slope at 20% and the contrast at 50% of the response at full contrast that the Methods define. c_c50 is above 1, beyond full contrast, in 41 units, and c_gain reaches 49.9.",'major','finding-contrast-fields'),
f('data_missing',"No unit has a location in the LGN (region, position or depth), and the reconstructed volume is not in the dataset, so the five claims on Figure 11 cannot be tested. No unit has an ON or OFF label, and temporal frequency has no fits or derived values, unlike spatial frequency and contrast.",'major','finding-no-location'),
f('metadata_insufficient',"The flicker stimulus differs between sessions, which the README does not say. In 42 units of six sessions the phases last 1.0 s, with 200 presentations of each polarity; in 89 units they last 0.6 s with 400, as the paper describes for all. The README gives f_spikes as parameters by period by repeats, but it is a structure with the fields spk_on, spk_off, spk_onoff and spk_offon, which are not described. f_transient_index is 0 in 4 units that do have spikes.",'minor','finding-flicker-format'),
f('metadata_error',"rf_sigma is degenerate in 11 units, with radii below 1 deg (as low as 0.00001) or above 20 deg (up to 485) on a map of 109 by 68 deg. Failed fits are not marked.",'minor','finding-rf-sigma'),
f('other',"Counts differ from the paper: 139 units have direction responses and 137 stored indices, where the paper has 129 (the printed medians and quartiles are those of the 137), and the unit names hold 17 mouse numbers, where the paper has 20 mice.",'minor','finding-counts','data'),
f('code_mismatch',"The paper says a unit was kept when its fit explained at least 95% of the variance. The authors' stored curves do so in 83 units for spatial frequency and 104 for contrast. The printed 92 and 128 are the numbers of stored curves whose summed squared error, on peak-normalised rates, is below 0.05, a rule that keeps fits explaining as little as 52% of the variance.",None,'finding-fit-criterion'),
f('code_mismatch',"The printed mean, SEM and range of the contrast gain (0.98 +/- 0.04, 0.15 to 1.78) and mean of C50 (0.51 +/- 0.02) are those of the stored fit parameters Rmax - b and h over the 87 of 128 units whose h lies between 0.10 and 0.98 (0.982 +/- 0.039, 0.156 to 1.78, and 0.513 +/- 0.021), not of the quantities the Methods define over 128 units. The paper mentions no exclusion of the other 41 units.",None,'claim:fig7e-contrast-gain'),
f('methods_unavailable',"The scale of F1/F0 is not given. The spikes give a median of 0.86 with F1 as an amplitude, where the paper prints 13.66 and finds 95.6% of cells above 1 where 41% are here. How was F1 computed and scaled, over which window and bin, and which spontaneous rate was subtracted?",None,'claim:fig6c-mostly-linear'),
f('methods_unavailable',"The printed evoked rates (median 7.3, up to 35 spikes/s) do not follow from the largest mean response to any grating (12.1 and 43.8), with or without the spontaneous rate subtracted; the printed slope of 2.25 is close to that of the subtracted rate (2.27). How was the evoked rate computed?",None,'claim:fig2a-evoked-rate'),
f('methods_unavailable',"Were the parameters of the difference of Gaussians (Eq. 2) bounded? With kc and ks held non-negative 72 units are well fitted, and without bounds 85. The free fit was assumed.",None,'claim:sf-well-fitted'),
f('methods_unavailable',"By what rule was a unit called low-pass, band-pass or high-pass, for spatial and for temporal frequency, and is the response amplitude at 1% or 50% of the peak measured from zero or from the fitted baseline? The readings give between 16 and 57 band-pass units of 61 for temporal frequency. Band-pass by the fitted peak was assumed for the preferred temporal frequency.",None,'claim:tf-tuning-types'),
f('methods_unavailable',"How was the onset of the flicker response found, and which of the two stimuli was used? From stimulus onset at most 84.7% of units are transient, from the largest rise at least 98.5%, and no reading gives the stored index. The largest rise was assumed.",None,'claim:fig9c-mostly-transient'),
f('methods_unavailable',"Which units enter Figure 10C to 10F, and how was the ON or OFF polarity read from the spike-triggered average? The sign of the largest deviation was assumed; read at the fitted centre, 7 units change sign and two more measures differ between ON and OFF units.",None,'claim:on-off-other-properties-comparable'),
f('methods_unavailable',"How were the 128 units assigned to the four types of contrast response of Figure 7A to 7D? The paper gives no rule.",None,'claim:fig7ad-contrast-response-types'),
]
rec=dict(schema_version=3,id='tang-2016-01',datasets=[dict(archive='dryad',id='b2t22',version='2614',doi='10.5061/dryad.b2t22',relation='primary')],
 paper='doi:10.1371/journal.pone.0146017',date='2026-12-26',entry='tang-2016',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),
  runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/51879539475')),outcomes=outs,findings=F)
class Q2(str):pass
yaml.add_representer(Q2,lambda d,v:d.represent_scalar('tag:yaml.org,2002:str',v,style="'"))
rec['date']=Q2(rec['date']) if False else __import__('datetime').date(2026,12,26)
s=yaml.dump(rec,sort_keys=False,width=100,allow_unicode=True)
assert '—' not in s and ' rather ' not in s
open('attempts/tang-2016-01.yaml','w').write(s)
import collections;print(collections.Counter(o['outcome'] for o in outs))
E
$TMPDIR/v/bin/python $TMPDIR/rec.py
python tools/entry.py all entries/tang-2016; ENCORE_LOCAL_DATA=/tmp/dryad/b2t22/2614 python tools/entry.py all entries/tang-2016; python tools/entry.py handover entries/tang-2016; ls executed/tang-2016/handover; git status --short; grep -c "Result:" executed/tang-2016/handover/*.ipynb; sed -n '/finding-shared-spikes-lag/,/Units left/p' $TMPDIR/o1.txt | head -9; date -u
```

```
Counter({'reproduced': 15, 'partially_reproduced': 11, 'not_reproduced': 11, 'blocked': 6})
error: entries/tang-2016/lgn.py: names a local path; stream the data from the archive
1 error(s)
0 error(s)
pass  reproduce_tang_2016.ipynb  (56 s, reused)
reused the executed copies of 2026-12-26 02:15 UTC: nothing the run reads has changed since (hash 42aec398330d). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/tang-2016/handover
lgn.py
reproduce_tang_2016.ipynb
tang-2016.yaml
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
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
def r(p,a,b):
    p='/tmp/claude-1001/'+p;s=open(p).read();assert a in s,a;open(p,'w').write(s.replace(a,b))
r('rec.py',"where 0.2% to 1.2% would by chance","where 0.5% to 1.5% would by chance")
r('res.py',"No single stimulus set gives the printed median and quartiles.","The nearest variant is the contrast set alone less the spontaneous rate (131 units), with 6.77 (3.46, 13.0), but its maximum is 28.2.")
r('nb2.py',"""ax.legend(frameon=False)""","""ax.legend(frameon=False, loc="center left", bbox_to_anchor=(1, .5))""")
E
$TMPDIR/v/bin/python $TMPDIR/build.py >/dev/null && $TMPDIR/v/bin/python $TMPDIR/rec.py
ENCORE_LOCAL_DATA=/tmp/dryad/b2t22/2614 python tools/entry.py all entries/tang-2016 | tail -3; python tools/entry.py handover entries/tang-2016; $TMPDIR/v/bin/python $TMPDIR/cmp.py; python tools/entry.py check entries/tang-2016; rm -rf entries/tang-2016/__pycache__; ls -a entries/tang-2016; grep -n "Result" executed/tang-2016/handover/reproduce_tang_2016.ipynb | head -3; git diff --stat; date -u
```

```
Counter({'reproduced': 15, 'partially_reproduced': 11, 'not_reproduced': 11, 'blocked': 6})
Installed kernelspec registry-tang-2016 in executed/tang-2016/.venv/share/jupyter/kernels/registry-tang-2016
0 error(s)
pass  reproduce_tang_2016.ipynb  (55 s)
wrote executed/tang-2016/handover
--- 
+++ 
@@ -89 +89 @@
-fits done in 0 s
+fits done in 35 s
@@ -594 +594 @@
-notebook time 0.2 min
+notebook time 0.8 min
3
error: entries/tang-2016/lgn.py: names a local path; stream the data from the archive
1 error(s)
.
..
README.md
entry.yaml
[... 5 more lines not kept]
```

**Agent**

The attempt on `tang-2016` is finished and the notebook runs cleanly, but **`python tools/entry.py check` fails with one error, and CI probably will too.** The check rejects the staged Dryad path that the docs tell notebooks to read (point 1 in section 3). Of 43 claims, 15 are reproduced, 11 partially reproduced, 11 not reproduced and 6 blocked.

## 1. Outcomes

An asterisk marks an outcome that rests on a stated assumption.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| unit-yield | partial | 185 units; the 4 excluded are not in the file |
| on-off-proportions | reproduced | 87 ON, 98 OFF (90, 95) |
| fig1d-rf-centres | reproduced | 73% and 66% per axis; 48.1% with both at once |
| fig1e-circular-fields | partial | 66.5% (75.1%) |
| rf-radius | partial | median 6.4 deg, max 11.4, 4 above 10 deg (6.5, 11.5, 5) |
| spontaneous-below-5 | reproduced | 80.5%, median 1.98 (80.5%, 2.0) |
| fig2a-evoked-rate | not reproduced | median 12.1, max 43.8 (7.3, 35) |
| evoked-above-spontaneous | reproduced | 185 of 185 (183) |
| fig2b-evoked-slope | not reproduced | 3.27 (2.25) |
| sf-well-fitted* | reproduced | 85 (92) |
| sf-low-pass-half* | reproduced | 47.1% (51.1%) |
| fig3b-preferred-sf* | reproduced | 0.034 (0.035) |
| fig3c-cutoff-sf* | reproduced | 0.149 (0.16) |
| tf-well-fitted | reproduced | 61 (58) |
| tf-tuning-types | not reproduced | 57 band-pass, 3 low-pass, 1 high-pass of 61 (49, 4, 5 of 58) |
| fig4-bandpass-cutoffs | partial | high50 5.8, bandwidth 5.1, low50 0.55 (6.0, 4.7, 1.4) |
| fig4e-preferred-tf* | partial | median 3.03 Hz (3.2), wider range |
| fig5-low-high-pass-values | partial | 5 of 9 values paired; cell counts differ |
| fig6c-mostly-linear | not reproduced | 41% (95.6%) |
| table2-linearity-index | partial | 0.86 all, 1.37 DS/OS (13.66, 45.6) |
| dsos-linear | not reproduced | 5 of 9 (8) |
| contrast-well-fitted | partial | 131 tested, 104 well fitted (131, 128) |
| fig7ad-contrast-response-types | blocked | methods underspecified |
| contrast-all-increase | reproduced | 104 of 104 |
| fig7e-contrast-gain | not reproduced | 38.5 per unit contrast (0.98) |
| fig7f-c50 | not reproduced | 0.36 or 0.41 (0.51) |
| fig8-selective-cells | partial | 9 cells, 6.6%; 8 DS, 3 OS, 2 of them both (7, 2) |
| fig8cd-median-indices | reproduced | 0.0717, 0.1332 (identical) |
| dsos-noncircular | partial | 4 of 9 (3) |
| fig9c-mostly-transient* | reproduced | 98.5% (95.3%) |
| fig10a-on-higher-gain | not reproduced | no difference |
| fig10b-on-lower-c50 | partial | 0.33 against 0.39, p = 0.044 (0.47, 0.56) |
| fig10c, fig10d, fig10f | not reproduced | no significant difference |
| fig10e-high50-comparable* | reproduced | p = 0.73 |
| on-off-overlap-size-rates* | reproduced | 0 of 3 measures differ |
| on-off-other-properties-comparable* | reproduced | 0 of 6 measures differ |
| fig11 claims (5) | blocked | data missing |

## 2. Findings, assumptions and questions

**Dataset**
- **Shared spikes (critical):** in six pairs of units from the same session, 45% to 78% of the smaller unit's spikes coincide with the other's within 0.5 ms. Chance would give about 1%. This is consistent with one neuron's spikes being split across two units.
- **Mislabelled contrast fields (major):** `c_gain` and `c_c50` hold raw fit parameters, not the contrast gain and C50 the Methods define.
- **Missing data (major):** there are no unit locations, ON/OFF labels or temporal frequency fits.
- **Minor:**
  - 42 units had 1.0 s flicker, not 0.6 s.
  - 11 stored receptive field fits are degenerate.
  - 137 units have direction indices (paper 129), and the names hold 17 mouse numbers (paper 20).

**Paper**
- **Fit rule:** the printed 92 and 128 well-fitted units are not those explaining 95% of the variance. They match exactly the stored curves whose squared error on peak-normalised rates is below 0.05.
- **Contrast gain and C50:** the printed means match the raw parameters over 87 of the 128 units.

**Assumptions**
- The spatial frequency fit has no sign bounds on `kc` and `ks`.
- Band-pass means the fitted peak lies inside the tested band (used for fig4e).
- The flicker response starts at the 50 ms bin with the largest rise.
- ON or OFF is the sign of the largest deviation in the receptive field map.
- For fig10e, the reading closest to the other printed means is used; for ON/OFF overlap, no significant difference counts as overlap. Both come from the claims file.

**Questions for the authors:**
- How was F1/F0 scaled?
- How was the evoked rate computed?
- Were the fits bounded?
- What rules defined the tuning and contrast types, and how was the 50% amplitude measured?
- How was flicker onset found?
- Which units enter Figure 10C to 10F, and how was polarity read?

I asked a reader nothing.

## 3. Protocol points

1. **Staged path rejected.** `docs/archives/dryad.md` says notebooks read `/tmp/dryad/...`, but the check forbids any quoted `/tmp/` path. I left the path visible in `lgn.py` and did not disguise it. With `ENCORE_LOCAL_DATA` set to the staged folder, the check gives 0 errors. The tool needs an exception for staged archives.
2. **"Do not read local paths"** (step 3) also conflicts with staged archives. I followed the Dryad page.
3. **Digest type.** The Dryad page says staging checks SHA-256, but this file list has only MD5. I recorded both.
4. **Readings that disagree.** Reader step 3 says a match under any listed reading of a reported number counts as reproduced; author step 1.6 says to adopt one as an assumption. I used the first for fig1d and the second where a method choice decided the result.
5. **No rule for a partial match** in some criteria (dsos-noncircular, contrast-well-fitted, fig1e). I used partial when part of the finding held, and gave the reason in the notes.
6. **The authors' apparent rule differs from the paper's wording**, and the protocol doesn't cover this. I kept the criterion and showed their rule as a variant.
7. **Partly shared units.** The protocol covers whole duplicate recordings only. I kept all units and repeated some of the results without five of them; those moved little.

## 4. Runtime and failures

- The notebook takes about 55 s from a clean environment, and the whole run took about 35 minutes.
- The path check above is the only failure left.
- The handover files are in `executed/tang-2016/handover/`. Nothing is committed.

## End of run

48 turns, 24 minutes, $5.30 at API prices, result: success.
