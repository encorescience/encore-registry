# speed-2020 · author · run 51899901118

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/speed-2020.yaml; ls -la paper entries attempts claims docs docs/archives; wc paper/*
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/03edbd5e-dd10-46cf-b65e-96ab8e2344b3/tool-results/bttds8xhy.txt

Preview (first 2KB):
Sat Dec 26 05:17:40 UTC 2026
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
[... 44 more lines not kept]
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
wc -c -l claims/speed-2020.yaml paper/* docs/*.md docs/archives/* README.md entries/fouke-2025/* attempts/fouke* ; ls entries tools; grep -c "^  - id:" claims/speed-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/speed-2020.yaml",
 "limit": 600,
 "allow_large": true
}
```

```
1	# Claims for Speed, Del Rosario, Mikail & Haider (2020), "Spatial attention enhances network,
2	# cellular and subthreshold responses in mouse visual cortex", Nature Communications,
3	# doi:10.1038/s41467-020-14355-4. Tested on FIGSHARE:12568577.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read. The version of record (PubMed Central, PMC6981183) as supplied under paper/: main
9	# text, legends and Methods. The supplement was not under paper/. It was fetched on 2026-12-26 from
10	# the PMC open-access bucket (pmc-oa-opendata, PMC6981183.1): Supplementary Information
11	# (41467_2020_14355_MOESM1_ESM.pdf, Supplementary Figures 1 to 11; all legends were read, and the
12	# panels of Supplementary Figures 3, 7, 8 and 10 viewed), the peer review file (MOESM2) and the
13	# reporting summary (MOESM3). Main Figures 1 to 7 were viewed as images from the same place. Every quote is from the
14	# main text. The p-values of Supplementary Figures 3 and 5 (0.16, 0.12, 0.31) are printed only in
15	# the supplement, so the checker finds them only when the supplement's text is given to it as well.
16	#
17	# Code. The paper links none: data and code are "available from the corresponding author upon
18	# reasonable request". The archive describes FIGSHARE:12568577 as the data and code that replicate
19	# each main text figure. That code is among the dataset's files, which a reader may not open, so it
20	# was not read. It is the paper's own analysis code: where a criterion below names a detail as open
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/speed-2020.yaml",
 "offset": 601,
 "limit": 680,
 "allow_large": true
}
```

```
601	  expected:
602	  - quantity: FS early response, detect outside RF
603	    value: 3.3
604	    tolerance: 0.2
605	    unit: spikes/s
606	  - quantity: FS early response, detect inside RF
607	    value: 4.4
608	    tolerance: 0.2
609	    unit: spikes/s
610	  - quantity: FS late response, detect outside RF
611	    value: 3.1
612	    tolerance: 0.2
613	    unit: spikes/s
614	  - quantity: FS late response, detect inside RF
615	    value: 4.8
616	    tolerance: 0.2
617	    unit: spikes/s
618	  criterion: >-
619	    Mean firing rate after RF probes before correct detection on Trials 4 to 6 (Fig. 7d legend says so
620	    for these bars), from 0 to 0.15 s and 0.15 to 0.3 s after probe onset. The sample of the test has
[... 660 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/figshare.md docs/archives.md; curl -s https://api.figshare.com/v2/articles/12568577/versions/1 | python3 -m json.tool; curl -s https://api.figshare.com/v2/articles/12568577/versions; cat papers/datasets/speed-2020.yaml; ls papers/author-notes | head; ls questions | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import fsspec,zipfile,io
b=fsspec.open("https://ndownloader.figshare.com/files/23441993",block_size=2**20).open().read()
import hashlib;print(hashlib.md5(b).hexdigest())
z=zipfile.ZipFile(io.BytesIO(b))
for i in z.infolist(): print(i.file_size,i.filename)
E
cat > $TMPDIR/w/req.txt <<E
fsspec
aiohttp
requests
scipy
numpy
h5py
matplotlib
pandas
E
echo $TMPDIR; uv venv -q $TMPDIR/v && uv pip install -q -p $TMPDIR/v -r $TMPDIR/w/req.txt; $TMPDIR/v/bin/python -I $TMPDIR/w/ls.py; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; git status --short
```

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000
```

```
/tmp/claude-1001
14c300e4e9aeeb8ed5dd4a645f4aa8b3
0 Data_for_figshare/F1/
1027 Data_for_figshare/F1/behaviorData.mat
3653 Data_for_figshare/F1/Fig1f.m
6885451 Data_for_figshare/F1/Grating_Resps_LFP_L4.mat
1380 Data_for_figshare/F1/plot_Grating_Resps.m
0 Data_for_figshare/F2/
28863 Data_for_figshare/F2/Fig2aData.mat
6967 Data_for_figshare/F2/Fig2B_C_Data.mat
403 Data_for_figshare/F2/plot_fig2A.m
714 Data_for_figshare/F2/plot_fig2BC.m
0 Data_for_figshare/F3/
2001180 Data_for_figshare/F3/Bar_Resps_LFP_L4.mat
52288 Data_for_figshare/F3/FS_RespProfs_Norm.mat
1508 Data_for_figshare/F3/plot_LFP_Bar_Resps.m
5638 Data_for_figshare/F3/plotSpike_Bar_Resps.m
61771 Data_for_figshare/F3/RS_RespProfs_Norm.mat
0 Data_for_figshare/F4/
707 Data_for_figshare/F4/plot_Fig_4B.m
[... 86 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/code.py <<'E'
import fsspec,zipfile,io
b=fsspec.open("https://ndownloader.figshare.com/files/23441993",block_size=2**20).open().read()
z=zipfile.ZipFile(io.BytesIO(b))
for i in z.infolist():
    if i.filename.endswith('.m') : print('=====',i.filename); print(z.read(i).decode('latin1').replace('\r\n','\n').replace('\r','\n'))
E
$TMPDIR/v/bin/python -I $TMPDIR/w/code.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/st.py <<'E'
import fsspec,zipfile,io,numpy as np
import scipy.io as sio
b=fsspec.open("https://ndownloader.figshare.com/files/23441993",block_size=2**20).open().read()
z=zipfile.ZipFile(io.BytesIO(b))
def desc(n,v,d=0):
    p='  '*d
    if isinstance(v,np.ndarray):
        s=f"{p}{n}: {v.dtype if v.dtype.names is None else 'struct'} {v.shape}"
        if v.dtype.names:
            print(s)
            if v.size:
                for k in v.dtype.names: desc(k,v.flat[0][k],d+1)
        elif v.dtype==object:
            print(s, [x.shape for x in v.flat[:12]]); 
            if v.size and d<6: desc('[0]',v.flat[0],d+1)
        elif v.dtype.kind in 'fiu' and v.size:
            f=v.astype(float); print(s,'min %.4g max %.4g mean %.4g nan %d'%(np.nanmin(f),np.nanmax(f),np.nanmean(f),np.isnan(f).sum()), v.ravel()[:6])
        else: print(s, v if v.size<20 else '')
    else: print(p,n,type(v),v)
for i in z.infolist():
    if i.filename.endswith('.mat'):
        r=z.read(i); print('=====',i.filename,r[:60])
        try:
            m=sio.loadmat(io.BytesIO(r))
            for k,v in m.items():
                if k[:2]!='__': desc(k,v)
        except NotImplementedError as e: print(e)
E
$TMPDIR/v/bin/python -I $TMPDIR/w/st.py
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-020-14355-4.txt"
}
```

```
===== Data_for_figshare/F1/Fig1f.m
%% Fig. 1F
%% load
clear all
load behaviorData

%% calculate probabilities
% allmTrialY(:,K) = (trials,mice)
allCounts = sum([sum(allmTrialY);sum(allmNoLickY);sum(allmMissesY);sum(allmFAY)]);

for i = 1:15
    hitProbs(:,i) = allmTrialY(:,i)./allCounts(1,i);
    missProbs(:,i) = allmMissesY(:,i)./allCounts(1,i);
    noLickProbs(:,i) = allmNoLickY(:,i)./allCounts(1,i);
    falseAlarmProbs(:,i) = allmFAY(:,i)./allCounts(1,i);
end

%% jackknife

idx = nchoosek(1:15,14);
[... 797 more lines not kept]
```

```
/tmp/claude-1001/w/st.py:17: RuntimeWarning: All-NaN slice encountered
  f=v.astype(float); print(s,'min %.4g max %.4g mean %.4g nan %d'%(np.nanmin(f),np.nanmax(f),np.nanmean(f),np.isnan(f).sum()), v.ravel()[:6])
/tmp/claude-1001/w/st.py:17: RuntimeWarning: Mean of empty slice
  f=v.astype(float); print(s,'min %.4g max %.4g mean %.4g nan %d'%(np.nanmin(f),np.nanmax(f),np.nanmean(f),np.isnan(f).sum()), v.ravel()[:6])
===== Data_for_figshare/F1/behaviorData.mat b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Wed Mar '
allmFAY: uint8 (15, 15) min 0 max 16 mean 4.538 nan 0 [0 3 0 3 4 7]
allmMissesY: uint8 (15, 15) min 0 max 21 mean 5.542 nan 0 [0 5 3 4 1 7]
allmNoLickY: uint8 (15, 15) min 0 max 64 mean 8.964 nan 0 [6 2 6 1 1 7]
allmTrialY: uint8 (15, 15) min 3 max 168 mean 38.29 nan 0 [ 5 21 11 21 29 31]
===== Data_for_figshare/F1/Grating_Resps_LFP_L4.mat b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Mon Mar '
In_Grating_Resps: object (1, 21) [(1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25)]
  [0]: object (1, 25) [(3, 401), (3, 401), (3, 401), (3, 401), (3, 401), (3, 401), (3, 401), (3, 401), (3, 401), (3, 401), (3, 401), (3, 401)]
    [0]: float64 (3, 401) min -831.3 max 1229 mean -8.289 nan 0 [ 65.156137    52.89123304  -1.96328949 -44.41598553 -28.45573385
  35.6840692 ]
Out_Grating_Resps: object (1, 21) [(1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25), (1, 25)]
  [0]: object (1, 25) [(2, 401), (2, 401), (2, 401), (2, 401), (2, 401), (2, 401), (2, 401), (2, 401), (2, 401), (2, 401), (2, 401), (2, 401)]
    [0]: float64 (2, 401) min -817.5 max 408.8 mean -65.18 nan 0 [ 53.9259935   11.88697662   2.86105322  41.03097869 111.66767087
 180.56050663]
===== Data_for_figshare/F2/Fig2aData.mat b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Tue Mar '
areaTraces: float64 (10, 17, 22) min -0.5057 max 5.163 mean -0.03889 nan 13 [ 0.49034019 -0.1293064
[... 83 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ld.py <<'E'
import fsspec,zipfile,io,numpy as np,scipy.io as sio,scipy.stats as st
z=zipfile.ZipFile(io.BytesIO(fsspec.open("https://ndownloader.figshare.com/files/23441993",block_size=2**20).open().read()))
def L(n): return {k:v for k,v in sio.loadmat(io.BytesIO(z.read('Data_for_figshare/'+n))).items() if k[:2]!='__'}
E
cat > $TMPDIR/w/e1.py <<'E'
import os,sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ld.py')).read())
np.set_printoptions(linewidth=220,precision=4,suppress=True)
b=L('F1/behaviorData.mat')
for k,v in b.items(): print(k);print(v)
print({k:(b[k]==L('F7/behaviorData.mat')[k]).all() for k in b})
for f in ('F1/Grating_Resps_LFP_L4.mat','F3/Bar_Resps_LFP_L4.mat'):
  for k,c in L(f).items():
    print('##',f,k)
    for j in range(21):
        s=c[0,j]; print(j,s.shape,' '.join('%s%s'%(x.shape[0] if x.shape[1]>1 else 'n', '' if x.shape[1] in(1,401) and not np.isnan(x).all() else ('*' if np.isnan(x).all() else 'W%d'%x.shape[1])) if x.size else 'e' for x in s.ravel()))
for ct in 'FS','RS':
  d=L(f'F3/{ct}_RespProfs_Norm.mat')
  for k in ('ie','il','oe','ol'):
    x=d[k]/.025; print(ct,k,x.shape,'zero rows',(x==0).all(1).sum(),'nan',np.isnan(x).sum()); print(x.mean(0)); print('row means',x.mean(1))
E
$TMPDIR/v/bin/python $TMPDIR/w/e1.py
```

**Agent calls Bash**

```bash
sed -n 1,400p tools/entry.py; ls schemas; ls tools/runner
```

**Agent calls Bash**

```bash
sed -n 1,140p attempts/fouke-2025-01.yaml; echo ......; tail -230 attempts/fouke-2025-01.yaml; cat questions/README.md | head -60; cat .gitignore
```

```
allmFAY
[[ 0  3  0  3  4  7  1  1  2  0  0  1  4  3  0]
 [ 2  4  3  6  6  6  0  1  1  2  2  0  8  6  3]
 [ 1  4  7  9  3 14  3  2  5  3  1  3 11  8  5]
 [ 1  2  6  9  4  9  0  3  3  2  2  3 15  3  2]
 [ 2  4  8  3  6 12  1  3  7  0  1  2  9  7  4]
 [ 1  7  7  4  4  5  7  2  6  4  1  0  7  7  3]
 [ 3  6  7  4  9  6  4  4  7  9  0  5 15  1  3]
 [ 0  6  5  3  1  5  5  6  3  3  0  1 16  4  3]
 [ 0  6  6  4  5 10  3  6  2  4  0  0 13  9  6]
 [ 1  3  8  5  8  9  7  4  5  3  1  3 15  6  4]
 [ 2  5  5  6  7 10  3  5  3  2  3  1 11  6  3]
 [ 0  5 10  6  4 11  3  5  3  2  1  1 11  5  5]
 [ 3  3  5  1  5 12  0  2  5  4  0  3 13  4  3]
 [ 0  5  6  8 11 12  3  7  4  3  1  3  7  1  9]
 [ 2  5  7  6  6  9  3  4  4  4  1  3 12  7  5]]
allmMissesY
[[ 0  5  3  4  1  7  6 19  6  9  3  1 17 10  7]
 [ 2  6  1  3  5  4  5 21  6 11  0  2 17 11 11]
 [ 3  3  1  2  0  3  6 17  7  6  2  3 12 11  5]
[... 165 more lines not kept]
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
[... 392 more lines not kept]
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
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e2.py <<'E'
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ld.py')).read())
np.set_printoptions(linewidth=200,precision=4,suppress=True)
print("== LOO test")
for ct in 'FS','RS':
  d=L(f'F3/{ct}_RespProfs_Norm.mat')
  for k in ('ie','im1','im2','il','oe','om1','om2','ol'):
    x=d[k][:,:18]; n=len(x)
    # jackknife pseudo-values up to S: x_i = S-(n-1)m_i, S = sum(m)
    S=x.sum(0); v=(S-(n-1)*x)/.025
    ties=[ (np.isclose(x[:,j],x[:,j].max(),rtol=1e-9)).sum() for j in range(18)]
    print(ct,k,n,'pseudo min %.3f max %.2f mean %.3f'%(v.min(),v.max(),v.mean()),'ties at max',ties,'neuron-mean sd %.2f'%v.mean(1).std(ddof=1))
v=(L('F3/FS_RespProfs_Norm.mat')['il']); n=len(v); w=(v.sum(0)-(n-1)*v)[:,:18]
print(w[:8])
print("== noise corr")
d=L('F5/Fig5_Data.mat')
for k,x in d.items():
    nn=np.isnan(x).any(1); y=x[~nn]
    print(k,x.shape,'nan rows',nn.sum(),'zero-lag',y[:,18].mean(),'sem',y[:,18].std(ddof=1)/len(y)**.5,'max',y.max(1).mean(),'allzero',(y==0).all(1).sum(),'uniq',len(np.unique(y,axis=0)))
    print(y.mean(0)); 
    # same-train test: norm bounds
    print('zero-lag=0 frac',(np.abs(y[:,18])<1e-12).mean(), y[:3])
E
$TMPDIR/v/bin/python $TMPDIR/w/e2.py
```

```
== LOO test
FS ie 44 pseudo min -15.971 max 34.58 mean 3.018 ties at max [np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1)] neuron-mean sd 7.22
FS im1 48 pseudo min -13.656 max 54.54 mean 3.437 ties at max [np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1)] neuron-mean sd 7.38
FS im2 50 pseudo min -19.778 max 52.21 mean 3.963 ties at max [np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1)] neuron-mean sd 9.43
FS il 51 pseudo min -20.107 max 54.15 mean 4.422 ties at max [np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1)] neuron-mean sd 9.21
FS oe 46 pseudo min -19.778 max 51.13 mean 3.274 ties at max [np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1)] neuron-mean sd 11.02
FS om1 48 pseudo min -18.578 max 48.67 mean 3.269 ties at max [np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1)] neuron-mean sd 8.61
FS om2 48 pseudo min -17.483 max 36.91 mean 3.144 ties at max [np.int64(1), np.int64(1),
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e3.py <<'E'
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ld.py')).read())
np.set_printoptions(linewidth=200,precision=3,suppress=True)
d=L('F7/VmData.mat')
print(d['vmBarLocations'].ravel())
for side,s in (('in','inRF'),('out','outRF')):
  r=d[s][0,0]
  for k in ('bCorrect','wCorrect'):
    for j in range(6):
      x=r[k][0,j]; print(side,k,j,x.shape,'nanrows',np.isnan(x).all(1).astype(int),'pre',np.nanmean(x[:,5:75],1),'post',np.nanmean(x[:,100:200],1),'sd',np.nanstd(x[:,5:75],1))
  sd=r['VmSD_'+side].ravel(); print(side,'SD',sd.size,sd.mean(),np.median(sd),sd.std(ddof=1)/sd.size**.5)
a=L('F2/Fig2aData.mat'); b=L('F2/Fig2B_C_Data.mat')
print('pupil',a['t']); ar=a['areaTraces']; print('area traces trialxtime mean',np.nanmean(ar,(1,2)));
A=b['areas'];X=b['xPositions']
print('A',np.nanmean(A,0),'\n',np.nanstd(A,0,ddof=1)/22**.5); print('X',np.nanmean(X,0),'\n',np.nanstd(X,0,ddof=1)/22**.5, np.nanstd(X,0,ddof=1))
print(A[:,:6]);print(X[:,:6])
print('nan',np.argwhere(np.isnan(A)).tolist(),np.argwhere(np.isnan(X)).tolist())
m=np.nanmean(ar,1).T; print('traces mean over window vs areas', np.nanmax(np.abs(m-A[:,:10])), np.corrcoef(m[:,0],A[:,0]))
for nm,Z in (('A',A),('X',X)):
  print(nm,'1v5',st.wilcoxon(Z[:,0],Z[:,4]),st.ranksums(Z[:,0],Z[:,4]), np.nanmean(Z[:,0]),np.nanmean(Z[:,4]),np.median(Z[:,0]),np.median(Z[:,4]))
  o=[i for i in range(22)]
p=L('F4/pupilSplitLFP.mat'); t=np.arange(-50,401)/1000
for k in ('FirstQ','SecondQ','ThirdQ','FourthQ'):
  x=p[k]; m=x.mean(0); w=(t>=0)&(t<=.15); print(k,x.shape,'peakneg of mean',m[w].min(),t[w][m[w].argmin()],'mean .075-.15',m[(t>=.075)&(t<=.15)].mean(),'row minima',np.round(x[:,w].min(1)),'sd',np.round(x.std(1)))
e=L('F6/earlyLate_LFPPower.mat')
for l in 'L23','L4','L56':
  E,La=e[l+'_Early'].ravel(),e[l+'_Late'].ravel(); MI=(La-E)/(La+E); print(l,len(MI),MI.mean(),np.median(MI),MI.std(ddof=1)/len(MI)**.5,st.wilcoxon(MI),st.wilcoxon(E,La),st.wilcoxon(MI,alternative='less').pvalue,np.sort(MI))
E
$TMPDIR/v/bin/python $TMPDIR/w/e3.py
```

```
/tmp/claude-1001/w/e3.py:10: RuntimeWarning: Mean of empty slice
  x=r[k][0,j]; print(side,k,j,x.shape,'nanrows',np.isnan(x).all(1).astype(int),'pre',np.nanmean(x[:,5:75],1),'post',np.nanmean(x[:,100:200],1),'sd',np.nanstd(x[:,5:75],1))
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/lib/_nanfunctions_impl.py:1998: RuntimeWarning: Degrees of freedom <= 0 for slice.
  var = nanvar(a, axis=axis, dtype=dtype, out=out, ddof=ddof,
[-25.714 -13.571  -1.429  10.714  22.857  35.     47.143  59.286  71.429  83.571  95.714 107.857 120.   ]
in bCorrect 0 (3, 401) nanrows [1 1 1] pre [nan nan nan] post [nan nan nan] sd [nan nan nan]
in bCorrect 1 (3, 401) nanrows [0 0 0] pre [-50.813 -50.303 -51.848] post [-50.665 -50.339 -51.339] sd [0.591 0.898 0.267]
in bCorrect 2 (3, 401) nanrows [0 0 0] pre [-65.294 -65.372 -64.6  ] post [-65.188 -65.187 -64.517] sd [0.893 1.027 1.083]
in bCorrect 3 (3, 401) nanrows [0 0 0] pre [-61.016 -74.196 -59.464] post [-57.909 -67.961 -59.044] sd [1.295 1.085 0.622]
in bCorrect 4 (3, 401) nanrows [0 1 0] pre [-66.961     nan -61.936] post [-67.35      nan -57.318] sd [0.791   nan 1.159]
in bCorrect 5 (3, 401) nanrows [1 1 0] pre [    nan     nan -67.182] post [    nan     nan -68.491] sd [ nan  nan 1.24]
in wCorrect 0 (3, 401) nanrows [1 1 1] pre [nan nan nan] post [nan nan nan] sd [nan nan nan]
in wCorrect 1 (3, 401) nanrows [0 0 0] pre [-54.243 -53.143 -51.439] post [-52.341 -51.768 -51.972] sd [0.475 0.944 0.914]
in wCorrect 2 (3, 401) nanrows [0 0 0] pre [-65.231 -64.887 -64.631] post [-66.953 -63.588 -63.729] sd [0.393 0.492 0.349]
in wCorrect 3 (3, 401) nanrows [0 0 0] pre [-67.69  -62.982 -58.847] post [-65.913 -59.565 -64.023] sd [1.125 0.761 2.725]
in wCorrect 4 (3, 401) nanrows [0 0 1] pre [-54.893 -66.676     nan] post [-59.98  -62.152     nan] sd [1.324 0.776   nan]
in wCorrect 5 (3, 401) nanrows [0 1 1] pre [-69.651     nan     nan] post [-66.741     nan     nan] sd [0.968   nan   nan]
in SD 103 2.2966536098840282 1.90444033020130
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e4.py <<'E'
import os,itertools
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ld.py')).read())
from scipy.stats import norm
np.set_printoptions(linewidth=200,precision=3,suppress=True)
b={k:v.astype(float) for k,v in L('F1/behaviorData.mat').items()}
H,N,M,F=b['allmTrialY'],b['allmNoLickY'],b['allmMissesY'],b['allmFAY']; T=H+N+M+F
print('total',T.sum(),H.sum(),N.sum(),M.sum(),F.sum(), 'per trial pos total per mouse', T[0], (T==T[0]).all())
def jk(X,den): return np.array([[X[t].sum()-X[t,i] for i in range(15)] for t in range(15)])/np.array([[den[t].sum()-den[t,i] for i in range(15)] for t in range(15)])
def pr(nm,h,m,f):
    d=norm.ppf(h)-norm.ppf(f); c=-(norm.ppf(h)+norm.ppf(f))/2
    ok=np.isfinite(d)
    for n,x in (('hit',h),('miss',m),('fa',f),('d',d),('crit',c)):
        a,bb=x[:3].ravel(),x[3:6].ravel(); a,bb=a[np.isfinite(a)],bb[np.isfinite(bb)]
        a1,a5=x[0],x[4]; g=np.isfinite(a1)&np.isfinite(a5)
        print(f'{nm} {n}: 1-3 {a.mean():.3f} 4-6 {bb.mean():.3f} chg {100*(bb.mean()/a.mean()-1):.1f}% sem15 {a.std(ddof=1)/15**.5:.3f},{bb.std(ddof=1)/15**.5:.3f} rs p {st.ranksums(a,bb).pvalue:.2g} | t1 {a1[g].mean():.3f} t5 {a5[g].mean():.3f} chg {100*(a5[g].mean()/a1[g].mean()-1):.1f} rs {st.ranksums(a1[g],a5[g]).pvalue:.2g} sr {st.wilcoxon(a1[g],a5[g]).pvalue:.2g} n{g.sum()}')
pr('jk code',jk(H,T),jk(M+N,T),jk(F,T))
pr('jk code, miss=lateonly',jk(H,T),jk(M,T),jk(F,T)); pr('jk, nolick',jk(H,T),jk(N,T),jk(F,T))
S=H+M+N
pr('jk stim den',jk(H,S),jk(M+N,S),jk(F,S/4))
pr('mouse code',H/T,(M+N)/T,F/T)
Sx=S; pr('mouse stim den',H/S,(M+N)/S,F/(S/4))
x=jk(H,T);print('per trial jk hit',x.mean(1));x=jk(M+N,T);print(x.mean(1));x=jk(F,T);print(x.mean(1))
E
$TMPDIR/v/bin/python $TMPDIR/w/e4.py
cat > $TMPDIR/w/e5.py <<'E'
import os,itertools
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ld.py')).read())
np.set_printoptions(linewidth=200,precision=2,suppress=True)
G=L('F1/Grating_Resps_LFP_L4.mat'); B=L('F3/Bar_Resps_LFP_L4.mat')
import warnings; warnings.filterwarnings('ignore')
for nm,c in (('Gin',G['In_Grating_Resps']),('Gout',G['Out_Grating_Resps'])):
  for j in (0,1,2,3,6,7,12,20):
    s=c[0,j]; a=np.array([[np.isnan(s[0,k][r]).mean() for k in range(25)] for r in range(s[0,0].shape[0])]); print(nm,j); print(a.astype(int) if ((a==0)|(a==1)).all() else a)
# duplicates: correlate concatenated mean traces across sessions
def vec(c,j):
    out=[]
    for k in range(25):
        x=c[0,j][0,k]
        out.append(x if x.size else np.full((1,401),np.nan))
    return out
for nm,c in (('Gin',G['In_Grating_Resps']),('Gout',G['Out_Grating_Resps']),('Bin',B['In_Bar_Resps']),('Bout',B['Out_Bar_Resps'])):
  V=[vec(c,j) for j in range(21)]
  for i,j in itertools.combinations(range(21),2):
    if V[i][0].shape!=V[j][0].shape: continue
    p=np.concatenate([q.ravel() for q in V[i]]);q=np.concatenate([q.ravel() for q in V[j]]); g=np.isfinite(p)&np.isfinite(q)
    if g.sum()>2000:
      r=np.corrcoef(p[g],q[g])[0,1]
      if abs(r)>.35: print(nm,i,j,'r %.3f'%r,'n',g.sum(),'nan pattern same',(np.isfinite(p)==np.isfinite(q)).all(), 'identical',np.allclose(p[g],q[g]))
E
$TMPDIR/v/bin/python $TMPDIR/w/e5.py
```

```
total 12900.0 8615.0 2017.0 1247.0 1021.0 per trial pos total per mouse [ 11.  31.  20.  29.  35.  52.  47.  90.  43.  38.  10.  19. 221. 158.  56.] True
jk code hit: 1-3 0.628 4-6 0.673 chg 7.1% sem15 0.005,0.003 rs p 8.9e-16 | t1 0.607 t5 0.672 chg 10.7 rs 3.1e-06 sr 6.1e-05 n15
jk code miss: 1-3 0.310 4-6 0.250 chg -19.4% sem15 0.010,0.003 rs p 2.7e-15 | t1 0.359 t5 0.248 chg -31.0 rs 3.1e-06 sr 6.1e-05 n15
jk code fa: 1-3 0.061 4-6 0.077 chg 25.3% sem15 0.006,0.002 rs p 0.0029 | t1 0.034 t5 0.081 chg 138.0 rs 3.1e-06 sr 6.1e-05 n15
jk code d: 1-3 1.903 4-6 1.875 chg -1.5% sem15 0.047,0.015 rs p 0.089 | t1 2.099 t5 1.847 chg -12.0 rs 3.1e-06 sr 6.1e-05 n15
jk code crit: 1-3 0.624 4-6 0.489 chg -21.6% sem15 0.031,0.005 rs p 5e-08 | t1 0.779 t5 0.479 chg -38.5 rs 3.1e-06 sr 6.1e-05 n15
jk code, miss=lateonly hit: 1-3 0.628 4-6 0.673 chg 7.1% sem15 0.005,0.003 rs p 8.9e-16 | t1 0.607 t5 0.672 chg 10.7 rs 3.1e-06 sr 6.1e-05 n15
jk code, miss=lateonly miss: 1-3 0.110 4-6 0.094 chg -14.5% sem15 0.003,0.002 rs p 4e-07 | t1 0.114 t5 0.098 chg -14.2 rs 3.7e-05 sr 6.1e-05 n15
jk code, miss=lateonly fa: 1-3 0.061 4-6 0.077 chg 25.3% sem15 0.006,0.002 rs p 0.0029 | t1 0.034 t5 0.081 chg 138.0 rs 3.1e-06 sr 6.1e-05 n15
jk code, miss=lateonly d: 1-3 1.903 4-6 1.875 chg -1.5% sem15 0.047,0.015 rs p 0.089 | t1 2.099 t5 1.847 chg -12.0 rs 3.1e-06 sr 6.1e-05 n15
jk code, miss=lateonly crit: 1-3 0.624 4-6 0.489 chg -21.6% sem15 0.031,0.005 rs p 5e-08 | t1 0.779 t5 0.479 chg -38.5 rs 3.1e-06 sr 6.1e-05 n15
jk, nolick hit: 1-3 0.628 4-6 0.673 chg 7.1% sem15 0.005,0.003 rs p 8.9e-16 | t1 0.607 t5 0.672 chg 10.7 rs 3.1e-06 sr 6.1e-05 n15
jk, nolick miss: 1-3 0.200 4-6 0.156 chg -22.1% sem15 0.009,0.002 rs p 1.9e-15 | t1 0.245 t5 0.150 chg -38.8 rs 3.1e-06 sr 6.1e-05 n15
jk, nolick fa: 1-3 0.061 4-6 0.077 chg 25.3% sem15 0.006,0.002 rs p 0.0029 | t1 0.034 t5 0.081 chg 138.0 rs 3.1e-06 sr 6.1e-05 n15
jk, nolick d: 1-3 1.903 4-6 1.875 chg -1.5% sem15 0.047,0.015 rs p 0.089 | t1 2.099 t5 1
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e6.py <<'E'
import os,itertools,warnings; warnings.filterwarnings('ignore')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ld.py')).read())
np.set_printoptions(linewidth=200,precision=1,suppress=True)
G=L('F1/Grating_Resps_LFP_L4.mat'); B=L('F3/Bar_Resps_LFP_L4.mat'); t=np.arange(-50,351)/1000
def sess(c,tr,base):
    o=[]
    for j in range(21):
        x=[c[0,j][0,k] for k in tr if c[0,j][0,k].size]
        x=np.vstack(x) if x else np.full((1,401),np.nan)
        if base: x=x-np.nanmean(x[:,t<0],1,keepdims=True)
        o.append(np.nanmean(x,0))
    return np.array(o)
for nm,c in (('G in',G['In_Grating_Resps']),('G out',G['Out_Grating_Resps']),('B in',B['In_Bar_Resps']),('B out',B['Out_Bar_Resps'])):
  for base in (0,1):
    e,l=sess(c,range(0,3),base),sess(c,range(3,6),base); t1,t5=sess(c,[0],base),sess(c,[4],base)
    me,ml=np.nanmean(e,0),np.nanmean(l,0)
    if base==0: print(nm,'baseline of session means',np.nanmean(e[:,t<0],1))
    w=(t>=0)&(t<=.15); w2=(t>=.075)&(t<=.15)
    print('##',nm,'base',base,'n',np.isfinite(e[:,60]).sum())
    print('  grand mean early every 10ms',me[50::10]); print('  grand late',ml[50::10])
    for wn,ww in (('neg0-.15',(t>=0)&(t<=.15)),('neg.03-.12',(t>=.03)&(t<=.12))):
      print('  pk grand',wn,me[ww].min(),t[ww][me[ww].argmin()],ml[ww].min(),t[ww][ml[ww].argmin()],'chg %.0f%%'%(100*(ml[ww].min()/me[ww].min()-1)))
      a,b=-e[:,ww].min(1),-l[:,ww].min(1); g=np.isfinite(a)&np.isfinite(b); a,b=a[g],b[g]
      print('  sess pk',a.mean(),b.mean(),'chg of mean %.0f mean chg %.0f med %.0f'%(100*(b.mean()/a.mean()-1),100*np.mean(b/a-1),100*np.median(b/a-1)),'sign %d/%d p %.3g'%((b>a).sum(),len(a),st.binomtest(int((b>a).sum()),len(a)).pvalue),'sr %.3g rs %.3g'%(st.wilcoxon(a,b).pvalue,st.ranksums(a,b).pvalue))
      ptp=np.ptp(e[:,ww],axis=1)[g],np.ptp(l[:,ww],axis=1)[g]; print('  p2p chg %.0f'%(100*(ptp[1].mean()/ptp[0].mean()-1)))
    a,b=-e[:,w2].mean(1),-l[:,w2].mean(1); g=np.isfinite(a)&np.isfinite(b); a,b=a[g],b[g]
    print('  mean.075-.15',a.mean(),b.mean(),'chg %.0f'%(100*(b.mean()/a.mean()-1)),'sign %d/%d p %.3g sr %.3g rs %.3g'%((b>a).sum(),len(a),st.binomtest(int((b>a).sum()),len(a)).pvalue,st.wilcoxon(a,b).pvalue,st.ranksums(a,b).pvalue), 'mean ratio %.0f'%(100*np.mean(b/a-1)))
    print('  t1/t5 pk', np.nanmean(t1,0)[w].min(),np.nanmean(t5,0)[w].min())
E
$TMPDIR/v/bin/python $TMPDIR/w/e6.py
```

```
G in baseline of session means [ 0.  0.  0.  0. -0. -0.  0. -0. -0. nan nan  0. -0. -0. -0.  0. -0. -0.  0.  0.  0.]
## G in base 0 n 19
  grand mean early every 10ms [ -12.8   -7.5  -12.9  -21.6  -43.6  -75.1 -113.4 -113.7 -117.1  -90.   -49.3    8.5   40.7   57.    81.4   97.7  115.4  129.1  113.3   78.6   61.3   47.    12.3  -15.6  -36.1  -71.9  -66.6  -69.4
  -80.2  -75.6  -82.8  -83.6  -85.3  -74.7  -77.5  -90.1]
  grand late [ -27.9  -32.2  -30.2  -58.4  -77.2 -115.3 -182.6 -170.7 -151.7 -122.5  -92.9  -63.2  -31.1   -3.9   39.7   79.8  118.4  145.6  133.5  135.8  128.3   94.8   63.4   27.8   -0.2  -10.3  -53.4  -83.5
 -102.7 -111.8  -86.7  -77.9  -60.   -26.8  -39.4  -37.7]
  pk grand neg0-.15 -120.99737535403983 0.062 -194.45194716129677 0.066 chg 61%
  sess pk 228.1965538733182 270.92011670264174 chg of mean 19 mean chg 24 med 20 sign 12/19 p 0.359 sr 0.352 rs 0.782
  p2p chg -4
  pk grand neg.03-.12 -120.99737535403983 0.062 -194.45194716129677 0.066 chg 61%
  sess pk 211.8289122474039 270.837603160896 chg of mean 28 mean chg 28 med 20 sign 12/19 p 0.359 sr 0.169 rs 0.589
  p2p chg 1
  mean.075-.15 2.364244021629316 53.60564176975214 chg 2167 sign 13/19 p 0.167 sr 0.145 rs 0.194 mean ratio -134
  t1/t5 pk -101.16541928773286 -278.61087046449
## G in base 1 n 19
  grand mean early every 10ms [ -12.8   -7.5  -12.9  -21.6  -43.6  -75.1 -113.4 -113.7 -117.1  -90.   -49.3    8.5   40.7   57.    81.4   97.7  115.4  129.1  113.3   78.6   61.3   47.    12.3  -15.6  -36.1  -71.9  -66.6  -69.4
  -80.2  -75.6  -82.8  -83.6  -85.3  -74.7  -77.5  -90.1]
  grand late [ -27.9  -32.2  -30.2  -58.4  -77.2 -115.3 -182.6 -170.7 -151.7 -122.5  -92.9  -63.2  -31.1   -3.9   39.7   79.8  118.4  145.6  133.5  135.8  128.3   94.8   63.4   27.8   -0.2  -10.3  -53.4  -83.5
 -102.7 -111.8  -86.7  -77.9  -60.   -26.8  -39.4  -37.7]
  pk grand neg0-.15 -120.99737535403986 0.062 -194.45194716129677 0.066 chg 61%
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e7.py <<'E'
import os,itertools,warnings; warnings.filterwarnings('ignore')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ld.py')).read())
np.set_printoptions(linewidth=200,precision=2,suppress=True)
R={}
for ct in 'FS','RS':
  d=L(f'F3/{ct}_RespProfs_Norm.mat')
  for wn,s in (('early',slice(4,10)),('late',slice(10,16)),('0-.3',slice(4,16)),('code12:18',slice(11,18))):
    q={k:v[:,s].mean(1)/.025 for k,v in d.items()}
    f=lambda a,b:'%.3f±%.3f vs %.3f±%.3f diff %.3f (%.1f%%) p %.2g z %.1f'%(q[a].mean(),q[a].std(ddof=1),q[b].mean(),q[b].std(ddof=1),q[a].mean()-q[b].mean(),100*(q[a].mean()/q[b].mean()-1),st.ranksums(q[a],q[b]).pvalue,(q[a].mean()-q[b].mean())/np.hypot(q[a].std(ddof=1),q[b].std(ddof=1)))
    print(ct,wn,'in late v early',f('il','ie'),'| late in v out',f('il','ol'),'| out late v early',f('ol','oe'))
  il=d['il']; a,b=il[:,4:10].mean(1)/.025,il[:,10:16].mean(1)/.025; print(ct,'late vs early act',a.mean(),b.mean(),st.ranksums(a,b).pvalue,st.wilcoxon(a,b).pvalue)
  x=il[:,:18]; print('row corr across bins', np.corrcoef(x.T)[np.triu_indices(18,1)].mean(), 'shapiro row means',st.shapiro(x.mean(1)).pvalue,'skew',st.skew(x.mean(1)),'sd bin',x.std(0,ddof=1).mean()/.025,'cv',(x.std(0)/x.mean(0)).mean())
# Vm: port of Fig7.m
d=L('F7/VmData.mat')
def arr(s):
    r=d[s][0,0]; return np.vstack([np.nanmean(r[k][0,j],0) for k in ('bCorrect','wCorrect') for j in range(6)])
I,O=arr('inRF'),arr('outRF')
DC=[];T=[];To=[];Ti=[]
for ex in range(12):
    ix=[i for i in range(12) if i!=ex]
    m=lambda X,s:np.nanmean(X[ix][:,s],0)
    DC.append(m(I,slice(4,75))-m(O,slice(4,75))); T.append(m(I,slice(99,200))-m(O,slice(99,200)))
    To.append(m(O,slice(99,200))-np.nanmean(O[ix][:,99])); Ti.append(m(I,slice(99,200))-np.nanmean(I[ix][:,99]))
DC,T,To,Ti=map(np.array,(DC,T,To,Ti))
print('DC',DC.mean(1).mean(),DC.mean(1).std(ddof=1)); print('trans',T.max(1).mean()-T[:,:20].mean(1).mean(),T.max(1).std(ddof=1))
o,i=To[:,:50].max(1),Ti[:,:50].max(1); print('out',o.mean(),o.std(ddof=1),'in',i.mean(),i.std(ddof=1),'pct',100*np.mean((i-o)/o),100*np.std((i-o)/o,ddof=1)/12**.5, 'sr',st.wilcoxon(o,i).pvalue)
MI,MO=np.nanmean(I,0),np.nanmean(O,0)
print('in',MI[::20]);print('out',MO[::20]); print('diff',(MI-MO)[::20])
base=(MI-MO)[4:75].mean()
print('T mean 100:200 minus dc', (MI-MO)[99:200].mean()-base)
for w in ((0,50),(4,75),(0,100)):
    print(w,'delta in',MI[99:200].mean()-MI[w[0]:w[1]].mean(),'out',MO[99:200].mean()-MO[w[0]:w[1]].mean())
for n in range(6):
    f=lambda X:np.nanmean(X[[n,n+6]],0)
    a,b=f(I),f(O); print('neuron',n,'in pre',np.nanmean(a[4:75]),'out pre',np.nanmean(b[4:75]),'trans in',np.nanmean(a[99:200])-np.nanmean(a[4:75]),'out',np.nanmean(b[99:200])-np.nanmean(b[4:75]))
p=[0+1,2,5,7,8,11]
print('paired neurons only 1,2,5: DC',np.nanmean(np.nanmean(I[p],0)[4:75]-np.nanmean(O[p],0)[4:75]))
si,so=d['inRF'][0,0]['VmSD_in'].ravel(),d['outRF'][0,0]['VmSD_out'].ravel()
print('SD',si.mean(),so.mean(),100*(si.mean()/so.mean()-1),st.ranksums(si,so).pvalue,st.mannwhitneyu(si,so,alternative='greater').pvalue)
f=L('F5/Fig5_Data.mat')
z={k:v[:,18] for k,v in f.items()}; z={k:v[np.isfinite(v)] for k,v in z.items()}
for c in 'RS','FS','FSRS': print(c,z[c+'_out'].mean(),z[c+'_in'].mean(),st.ranksums(z[c+'_out'],z[c+'_in']).pvalue, np.median(z[c+'_out']),np.median(z[c+'_in']))
o=np.concatenate([z[c+'_out'] for c in('RS','FS','FSRS')]);i=np.concatenate([z[c+'_in'] for c in('RS','FS','FSRS')]); print('pooled',o.mean(),i.mean(),st.ranksums(o,i).pvalue,len(o),len(i))
E
$TMPDIR/v/bin/python $TMPDIR/w/e7.py; date -u
```

```
FS early in late v early 4.360±0.210 vs 3.096±0.172 diff 1.265 (40.9%) p 5.6e-17 z 4.7 | late in v out 4.360±0.210 vs 3.432±0.222 diff 0.929 (27.1%) p 7.4e-18 z 3.0 | out late v early 3.432±0.222 vs 3.543±0.290 diff -0.112 (-3.2%) p 0.015 z -0.3
FS late in late v early 4.843±0.186 vs 2.982±0.173 diff 1.860 (62.4%) p 5.6e-17 z 7.3 | late in v out 4.843±0.186 vs 2.973±0.187 diff 1.870 (62.9%) p 7e-18 z 7.1 | out late v early 2.973±0.187 vs 3.242±0.254 diff -0.269 (-8.3%) p 1.4e-07 z -0.9
FS 0-.3 in late v early 4.602±0.191 vs 3.039±0.165 diff 1.562 (51.4%) p 5.6e-17 z 6.2 | late in v out 4.602±0.191 vs 3.202±0.199 diff 1.399 (43.7%) p 7e-18 z 5.1 | out late v early 3.202±0.199 vs 3.393±0.269 diff -0.191 (-5.6%) p 0.00011 z -0.6
FS code12:18 in late v early 4.753±0.183 vs 3.012±0.170 diff 1.742 (57.8%) p 5.6e-17 z 7.0 | late in v out 4.753±0.183 vs 3.131±0.199 diff 1.623 (51.8%) p 7e-18 z 6.0 | out late v early 3.131±0.199 vs 3.222±0.237 diff -0.091 (-2.8%) p 0.022 z -0.3
FS late vs early act 4.360464745154165 4.842610488522684 2.6444166487563426e-16 5.145276051717656e-10
row corr across bins 0.6476049477118146 shapiro row means 0.34815406025141216 skew -0.3643441084917449 sd bin 0.22501240305701514 cv 0.05061012528580541
RS early in late v early 2.064±0.050 vs 1.846±0.051 diff 0.219 (11.8%) p 8.9e-20 z 3.1 | late in v out 2.064±0.050 vs 1.858±0.056 diff 0.206 (11.1%) p 7.9e-21 z 2.7 | out late v early 1.858±0.056 vs 1.875±0.054 diff -0.018 (-0.9%) p 0.17 z -0.2
RS late in late v early 2.104±0.060 vs 1.972±0.047 diff 0.132 (6.7%) p 1.2e-16 z 1.7 | late in v out 2.104±0.060 vs 1.812±0.044 diff 0.292 (16.1%) p 7.5e-21 z 3.9 | out late v early 1.812±0.044 vs 1.869±0.060 diff -0.056 (-3.0%) p 4.3e-07 z -0.8
RS 0-.3 in late v early 2.084±0.053 vs 1.909±0.048 diff 0.175 (9.2%) p 2.5e-19 z 2.5 | late in v out 2.084±0.053 vs 1.835±0.049 diff 0.249 (13.6%) p 7.5e-21 z 3.4 | out late v early 1.835±0.049 vs 1.872±0.054 diff -0.037 (-2.0%) p 0.0005 z -0.5
RS code12:18 in late v ea
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e8.py <<'E'
import os,itertools,warnings; warnings.filterwarnings('ignore')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ld.py')).read())
from scipy.signal import welch
np.set_printoptions(linewidth=200,precision=3,suppress=True)
G=L('F1/Grating_Resps_LFP_L4.mat'); B=L('F3/Bar_Resps_LFP_L4.mat'); t=np.arange(-50,351)/1000
P=lambda k,n:st.binomtest(int(k),int(n)).pvalue
def cube(c):  # session -> blocks x trial x time
    out=[]
    for j in range(21):
        nb=c[0,j][0,0].shape[0]; a=np.full((nb,25,401),np.nan)
        for k in range(25):
            x=c[0,j][0,k]
            if x.size: a[:,k]=x
        out.append(a)
    return out
Gi,Go,Bi,Bo=[cube(c) for c in (G['In_Grating_Resps'],G['Out_Grating_Resps'],B['In_Bar_Resps'],B['Out_Bar_Resps'])]
print('blocks in',sum(len(a) for a in Gi), 'nonempty',sum(np.isfinite(a[:,0,0]).sum() for a in Gi),'contiguous',all((np.diff(np.isfinite(a[:,:,0]).astype(int),axis=1)<=0).all() for a in Gi+Go), 'partial nan',sum(((np.isnan(a).any(2))&(~np.isnan(a).all(2))).sum() for a in Gi+Go+Bi+Bo))
print('trials in',sum(np.isfinite(a[:,:,0]).sum() for a in Gi))
# block-level
E=np.array([np.nanmean(b[:3],0) for a in Gi for b in a]); La=np.array([np.nanmean(b[3:6],0) for a in Gi for b in a])
T1=np.array([b[0] for a in Gi for b in a]);T5=np.array([b[4] for a in Gi for b in a])
def cmp(nm,E,La):
  for wn,f in (('peak0-.15',lambda x:-x[:,(t>=0)&(t<=.15)].min(1)),('peak.03-.12',lambda x:-x[:,(t>=.03)&(t<=.12)].min(1)),('peak.04-.1',lambda x:-x[:,(t>=.04)&(t<=.1)].min(1)),('mean',lambda x:-x[:,(t>=.075)&(t<=.15)].mean(1))):
    a,b=f(E),f(La); g=np.isfinite(a)&np.isfinite(b);a,b=a[g],b[g]
    me,ml=np.nanmean(E[g],0),np.nanmean(La[g],0); ga,gb=f(me[None])[0],f(ml[None])[0]
    print(f'{nm} {wn} n{g.sum()} {a.mean():.1f}->{b.mean():.1f} {100*(b.mean()/a.mean()-1):.0f}% | of grand mean {ga:.1f}->{gb:.1f} {100*(gb/ga-1):.0f}% | mean of pct {100*np.mean(b/a-1):.0f} med {100*np.median(b/a-1):.0f} | sign {(b>a).sum()} p {P((b>a).sum(),len(a)):.3g} sr {st.wilcoxon(a,b).pvalue:.3g} rs {st.ranksums(a,b).pvalue:.3g}')
cmp('Gin blocks 1-3v4-6',E,La); cmp('Gin blocks 1v5',T1,T5)
S=lambda C,tr:np.array([np.nanmean(a[:,tr].reshape(-1,401),0) for a in C])
cmp('Gin sess',S(Gi,[0,1,2]),S(Gi,[3,4,5])); cmp('Gin sess 1v5',S(Gi,[0]),S(Gi,[4]))
keep=[j for j in range(21) if j not in (1,3,5)]
cmp('Gin sess dedup',S(Gi,[0,1,2])[keep],S(Gi,[3,4,5])[keep])
cmp('Bin',S(Bi,[0,1,2]),S(Bi,[3,4,5]));cmp('Bin 1v5',S(Bi,[0]),S(Bi,[4])); cmp('Bout',S(Bo,[0,1,2]),S(Bo,[3,4,5])); cmp('late: Out->In',S(Bo,[3,4,5]),S(Bi,[3,4,5]))
# time course & tau
from scipy.optimize import curve_fit
for nm,C in (('G',Gi),('B',Bi)):
  for wn,f in (('peak',lambda m:-m[(t>=0)&(t<=.15)].min()),('mean',lambda m:-m[(t>=.075)&(t<=.15)].mean())):
    for how in ('sess','grand'):
      y=np.array([np.nanmean([f(x) for x in S(C,[k]) if np.isfinite(x).all()]) if how=='sess' else f(np.nanmean(S(C,[k]),0)) for k in range(11)]); print(nm,wn,how,y)
      for nam,fn,p0 in (('off',lambda n,a,b,tau:a-b*np.exp(-n/tau),(y[-3:].mean(),50,4)),('nooff',lambda n,b,tau:b*(1-np.exp(-n/tau)),(y[-3:].mean(),2))):
        try: p,_=curve_fit(fn,np.arange(1,12),y,p0,maxfev=20000); print('   ',nam,p)
        except Exception as e: print('   ',nam,e)
# duplicate: per-trial correlations
for i,j in ((0,1),(2,3),(4,5),(7,10),(8,9),(16,19)):
  for nm,C in (('Gi',Gi),('Go',Go),('Bi',Bi),('Bo',Bo)):
    a,b=C[i],C[j]
    if a.shape!=b.shape: continue
    r=[np.corrcoef(a[p,k],b[p,k])[0,1] for p in range(a.shape[0]) for k in range(25) if np.isfinite(a[p,k,0]) and np.isfinite(b[p,k,0])]
    sh=[np.corrcoef(a[p,k],b[p,(k+1)%25])[0,1] for p in range(a.shape[0]) for k in range(25) if np.isfinite(a[p,k,0]) and np.isfinite(b[p,(k+1)%25,0])]
    if r: print(i,j,nm,'median same-trial r %.2f'%np.median(r),'next trial %.2f'%np.median(sh),len(r), 'same nan',(np.isfinite(a)==np.isfinite(b)).all())
# quartiles
p=L('F4/pupilSplitLFP.mat'); tt=np.arange(-50,401)/1000
fp=lambda x:-x[:,(tt>=0)&(tt<=.15)].min(1); fm=lambda x:-x[:,(tt>=.075)&(tt<=.15)].mean(1)
late=np.pad(S(Bi,[3,4,5]),((0,0),(0,50)),constant_values=np.nan); late=late[np.isfinite(late[:,60])]
for nm,f in (('peak',fp),('mean',fm)):
  a,b,c=f(p['FirstQ']),f(p['FourthQ']),f(late); print(nm,a.mean(),b.mean(),'late',c.mean(),'rs Q1vQ4',st.ranksums(a,b).pvalue,'Q1vlate',st.ranksums(a,c).pvalue,'Q4vlate',st.ranksums(b,c).pvalue,'grand',f(p['FirstQ'].mean(0)[None]),f(p['FourthQ'].mean(0)[None]),f(late.mean(0)[None]))
print('Q baselines',[np.abs(p[k][:,:50].mean(1)).max() for k in ('FirstQ','FourthQ')])
print('dup rows in quartiles', [np.abs(np.corrcoef(p[k])[np.triu_indices(len(p[k]),1)]).max() for k in ('FirstQ','SecondQ','ThirdQ','FourthQ')])
# power
def pw(x,lo,hi,fs=1000):
  n=len(x); L_=int(n/4.5); f,q=welch(x,fs,'hamming',L_,L_//2,nfft=max(256,1),detrend=False); m=(f>=lo)&(f<=hi); return np.trapezoid(q[m],f[m])
e=L('F6/earlyLate_LFPPower.mat')
seg=(t>=0)&(t<=.35)
E1=[np.nanmean([pw(b[0][seg],0,10) for b in a if np.isfinite(b[0,0])]) if np.isfinite(a[:,0,0]).any() else np.nan for a in Gi]
L5=[np.nanmean([pw(b[4][seg],0,10) for b in a if np.isfinite(b[4,0])]) if np.isfinite(a[:,4,0]).any() else np.nan for a in Gi]
E1,L5=np.array(E1),np.array(L5); g=np.isfinite(E1); print(E1[g],e['L4_Early'].ravel(),np.corrcoef(E1[g],e['L4_Early'].ravel())[0,1],np.corrcoef(L5[g],e['L4_Late'].ravel())[0,1]); mi=(L5-E1)/(L5+E1); mi=mi[g]; print('MI recomputed',mi.mean(),st.wilcoxon(mi).pvalue)
for band in ((30,80),(30,100),(20,100),(50,70),(40,90)):
  I=np.array([np.nanmean([10*np.log10(pw(x[seg],*band)) for b in a for x in b if np.isfinite(x[0])]) if np.isfinite(a).any() else np.nan for a in Gi]); O=np.array([np.nanmean([10*np.log10(pw(x[seg],*band)) for b in a for x in b if np.isfinite(x[0])]) if np.isfinite(a).any() else np.nan for a in Go]); g=np.isfinite(I)
  a1=np.array([np.nanmean([pw(b[0][seg],*band) for b in a if np.isfinite(b[0,0])]) if np.isfinite(a).any() else np.nan for a in Gi]);a5=np.array([np.nanmean([pw(b[4][seg],*band) for b in a if np.isfinite(b[4,0])]) if np.isfinite(a).any() else np.nan for a in Gi])
  print(band,'in',I[g].mean(),I[g].std(ddof=1),'out',O[g].mean(),O[g].std(ddof=1),st.wilcoxon(I[g],O[g]).pvalue,'t1vt5',st.wilcoxon(a1[g],a5[g]).pvalue)
for l,k in (('L23',15),('L4',19),('L56',18)):
  MI=((e[l+'_Late']-e[l+'_Early'])/(e[l+'_Late']+e[l+'_Early'])).ravel(); print(l,'neg',(MI<0).sum(),'pos',(MI>0).sum(),'one-tail sign left',st.binom.cdf((MI>0).sum(),k,.5),'right',st.binom.sf((MI>0).sum()-1,k,.5))
E
$TMPDIR/v/bin/python $TMPDIR/w/e8.py
for q in "Haider Schulz Hausser Carandini millisecond coupling local field potentials synaptic currents awake" "Speed Haider spatial attention mouse visual cortex" "Haider visual cortex mouse Georgia Tech LFP membrane potential"; do curl -s -X POST https://api.figshare.com/v2/articles/search -H 'Content-Type: application/json' -d "{\"search_for\":\"$q\",\"page_size\":8}" | python3 -c "import json,sys;[print('fig',a['id'],a['title'][:120]) for a in json.load(sys.stdin)]"; curl -s -G https://zenodo.org/api/records --data-urlencode "q=$q" -d size=5 | python3 -c "import json,sys;d=json.load(sys.stdin);[print('zen',a['id'],a['metadata']['title'][:120]) for a in d['hits']['hits']]"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC6981183.1/" | grep -o '<Key>[^<]*' | sed 's/<Key>//'; mkdir -p pp; for i in 1 3 4 7; do curl -s -o pp/f$i.jpg "https://pmc-oa-opendata.s3.amazonaws.com/PMC6981183.1/41467_2020_14355_Fig${i}_HTML.jpg" & done; curl -s -o pp/s.pdf "https://pmc-oa-opendata.s3.amazonaws.com/PMC6981183.1/41467_2020_14355_MOESM1_ESM.pdf" & wait; file pp/*; which pdftotext && pdftotext -layout pp/s.pdf pp/s.txt; wc pp/s.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  cat schemas/attempt.schema.json | python3 -c "import json,sys;print(json.dumps(json.load(sys.stdin)))" | head -c 14000; echo; sed -n 400,560p tools/entry.py; cat entries/fouke-2025/requirements.in; ls paper; grep -n "fouke" README.md tools/readme_row.py | head; git status --short | head -20
```

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 181 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/pp/f1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/pp/f3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/pp/f7.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv pip install -q -p $TMPDIR/v pypdf pillow pymupdf; $TMPDIR/v/bin/python -I - <<E
import pymupdf
d=pymupdf.open("$TMPDIR/w/pp/s.pdf")
for p in d: print('-----',p.number); print(p.get_text()[:3500])
E
$TMPDIR/v/bin/python -I - <<E
from PIL import Image
im=Image.open("$TMPDIR/w/pp/f1.jpg"); print(im.size)
im.crop((0,480,758,731)).resize((2274,753),3).save("$TMPDIR/w/pp/f1c.png")
E
```

```
----- 0
Spatial attention enhances network, cellular and subthreshold 
responses in mouse visual cortex  
Speed et al. 
 
Supplementary Figures 1-11 
 
 
 
 
 
 
 
 
 
 
 

----- 1
 
[... 202 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/a5b976f00b90a815c5839d1c7632d290/dataviz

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
cat > $TMPDIR/w/e9.py <<'E'
import os,itertools,warnings; warnings.filterwarnings('ignore')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ld.py')).read())
G=L('F1/Grating_Resps_LFP_L4.mat'); B=L('F3/Bar_Resps_LFP_L4.mat'); t=np.arange(-50,351)/1000
def S(c,tr):
    o=[]
    for j in range(21):
        x=[c[0,j][0,k] for k in tr if c[0,j][0,k].size]; x=np.vstack(x) if x else np.full((1,401),np.nan); o.append(np.nanmean(x,0))
    return np.array(o)
Gi,Bi,Bo=G['In_Grating_Resps'],B['In_Bar_Resps'],B['Out_Bar_Resps']
sets={'Gin':(S(Gi,[0,1,2]),S(Gi,[3,4,5])),'Bin':(S(Bi,[0,1,2]),S(Bi,[3,4,5])),'Bout':(S(Bo,[0,1,2]),S(Bo,[3,4,5])),'lateOutIn':(S(Bo,[3,4,5]),S(Bi,[3,4,5]))}
for nm,(E,La) in sets.items():
  rows=[]
  for a0 in (0,10,20,30,40,50,60):
    for b0 in (90,100,110,120,130,140,150):
      w=(t>=a0/1000)&(t<=b0/1000); a,b=-E[:,w].min(1),-La[:,w].min(1); g=np.isfinite(a+b); a,b=a[g],b[g]; k=(b>a).sum()
      rows.append((a0,b0,a.mean(),b.mean(),100*(b.mean()/a.mean()-1),st.ranksums(a,b).pvalue,st.wilcoxon(a,b).pvalue,st.binomtest(int(k),len(a)).pvalue))
  r=np.array(rows); print(nm,'pct %.0f..%.0f'%(r[:,4].min(),r[:,4].max()),'rs p min %.3f n<.05 %d'%(r[:,5].min(),(r[:,5]<.05).sum()),'sr min %.3f n %d'%(r[:,6].min(),(r[:,6]<.05).sum()),'sign min %.3f n %d'%(r[:,7].min(),(r[:,7]<.05).sum()),'of',len(r), 'rs&tol',[(int(x[0]),int(x[1]),round(x[4]),round(x[5],3)) for x in r if x[5]<.05])
d=L('F7/VmData.mat')
def arr(s):
    r=d[s][0,0]; return np.vstack([np.nanmean(r[k][0,j],0) for k in ('bCorrect','wCorrect') for j in range(6)])
I,O=np.nanmean(arr('inRF'),0),np.nanmean(arr('outRF'),0); D=I-O
print('tonic timepoints',st.wilcoxon(D[4:75]).pvalue,'transient tp',st.wilcoxon(D[99:200]-D[4:75].mean()).pvalue,(D[99:200]-D[4:75].mean()).mean())
for a in (4,99,199,299): w=D[a:a+101]; print(a,'max-first20',w.max()-w[:20].mean(),'first20-min',w[:20].mean()-w.min())
FS,RS=[{k:v[:,4:10].mean(1)/.025 for k,v in L(f'F3/{c}_RespProfs_Norm.mat').items()} for c in ('FS','RS')]
o,i=sets['lateOutIn']; 
for nm,f in (('peak',lambda x:-x[:,(t>=0)&(t<=.15)].min(1)),('mean',lambda x:-x[:,(t>=.075)&(t<=.15)].mean(1))):
  a,b=f(o),f(i); g=np.isfinite(a+b); a,b=a[g],b[g]
  for lab,l in (('norm by mean out',100*(b/a.mean()-1)),('per session',100*(b/a-1))):
    print(nm,lab,l.mean(),np.median(l),st.kruskal(l,100*(FS['il']/FS['ol'].mean()-1),100*(RS['il']/RS['ol'].mean()-1)))
E
$TMPDIR/v/bin/python $TMPDIR/w/e9.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "entries/fouke-2025/entry.yaml"
}
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
for c in nb['cells'][:9]: print('---',c['cell_type'],c['metadata'],c.get('id'));print(''.join(c['source'])[:1800])
print(''.join(nb['cells'][-1]['source'])[:2500])
E
sed -n 1,60p entries/fouke-2025/omr.py; sed -n 60,160p docs/design.md; ls summaries | head -3; grep -n "attempts\|entries\|findings" README.md | head -20
```

```
Gin pct 19..29 rs p min 0.457 n<.05 0 sr min 0.113 n 0 sign min 0.064 n 0 of 49 rs&tol []
Bin pct 26..87 rs p min 0.027 n<.05 12 sr min 0.048 n 1 sign min 0.238 n 0 of 49 rs&tol [(0, 100, 58, np.float64(0.031)), (0, 110, 51, np.float64(0.05)), (0, 130, 45, np.float64(0.05)), (10, 100, 65, np.float64(0.034)), (10, 130, 51, np.float64(0.05)), (20, 100, 75, np.float64(0.04)), (20, 130, 56, np.float64(0.046)), (30, 100, 82, np.float64(0.027)), (30, 110, 64, np.float64(0.046)), (30, 130, 54, np.float64(0.046)), (40, 100, 81, np.float64(0.04)), (50, 100, 81, np.float64(0.043))]
Bout pct -26..7 rs p min 0.155 n<.05 0 sr min 0.442 n 0 sign min 0.815 n 0 of 49 rs&tol []
lateOutIn pct 19..85 rs p min 0.046 n<.05 2 sr min 0.016 n 17 sign min 0.004 n 3 of 49 rs&tol [(0, 100, 54, np.float64(0.046)), (0, 110, 43, np.float64(0.049))]
tonic timepoints 2.429760002086979e-13 transient tp 1.7251955588649192e-10 0.49778933344655063
4 max-first20 0.5065747010835366 first20-min 1.662204501840499
99 max-first20 2.3216111460815103 first20-min 0.5164258529703414
199 max-first20 0.4665854423888396 first20-min 1.1147937100699332
299 max-first20 2.6535566848719183 first20-min 0.7341736542898802
peak norm by mean out 23.913813910562922 9.486400926592298 KruskalResult(statistic=np.float64(61.248795405667295), pvalue=np.float64(5.0117923172934416e-14))
peak per session 36.114668327810406 24.23233248134029 KruskalResult(statistic=np.float64(58.512836680489215), pvalue=np.float64(1.9683347263169728e-13))
mean norm by mean out 66.41690974792111 26.70657454248968 KruskalResult(statistic=np.float64(57.346018117727056), pvalue=np.float64(3.5275273217017714e-13))
mean per session 2672.902850392229 -5.6138421217853836 KruskalResult(statistic=np.float64(60.059804788126655), pvalue=np.float64(9.081949823701137e-14))
Sat Dec 26 05:24:27 UTC 2026
```

```
1	schema_version: 1
2	name: fouke-2025
3	type: reproduction
4	title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
5	description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
6	  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
7	  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
8	  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
9	  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
10	license: Apache-2.0
11	notebooks:
12	- path: reproduce_fouke_2025.ipynb
13	  title: Reproducing Fouke et al. (2025) from dandiset 001453
14	  runtime_minutes: 6
15	helpers:
16	- omr.py
17	related:
18	- id: dandi:001453/0.250518.1950
19	  relation: uses_data
20	- id: doi:10.1016/j.cub.2025.04.027
[... 2 more lines not kept]
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
--- markdown {} 55a2264c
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

[... 364 more lines not kept]
```

**Agent**

Writing the helper and the notebook now.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz && grep -n -i "slot\|#" references/palette.md | grep -i "#[0-9a-f]\{6\}" | head -24
```

```
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
60:| 7 | violet | `#6a4ce2` | `#9887ef` |
61:| 8 | red | `#ec4647` | `#eb6263` |
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p entries/speed-2020
cat > entries/speed-2020/requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
pandas
requests
scipy
E
cat > entries/speed-2020/speed2020.py <<'E'
"""Loading and measures for FIGSHARE:12568577, the data and code of Speed et al. (2020).

Speed, Del Rosario, Mikail & Haider (2020), Nature Communications 11, 505,
doi:10.1038/s41467-020-14355-4.

The dataset is one zip of processed MATLAB files, one folder per main figure, with the authors'
plotting scripts ("the deposited code" below). It is streamed into memory from the pinned version;
nothing is written to disk.

Where the parameters come from:

- LFP time base, -0.05 to 0.35 s in 1 ms steps, and microvolts: deposited code,
  F1/plot_Grating_Resps.m and F3/plot_LFP_Bar_Resps.m. The same scripts give the session average
  (all blocks and the three trials of a group stacked, then averaged).
- Trials 1 to 3 against 4 to 6: legends of Fig. 1g to 1j and 3b.
- LFP response, reading 1, early peak negativity. The paper gives no window. ASSUMPTION: 0 to 0.15 s,
  the only bound the paper gives for "early" ("short latency (<0.15 s)", Results, Enhancement of
  excitatory and inhibitory neuron responses; Fig. 3e). `window_sweep` shows other windows.
- LFP response, reading 2, mean from 0.075 to 0.15 s: legend of Supplementary Fig. 4c, as the claims
  file gives it.
- Spike profiles: 19 values at -0.1 to 0.35 s in 25 ms steps (F3/plotSpike_Bar_Resps.m), divided by
  0.025 to give spikes/s (same script). The last value is 0 in every row, as the last bin of MATLAB's
  histc is, so value i is taken as the count from t[i] to t[i] + 0.025 s. Early is 0 to 0.15 s and
  late 0.15 to 0.3 s (legend of Fig. 3e).
- Membrane potential: sample 1 is probe onset and samples are 1 ms (axis of Fig. 7c against the
  sample numbers plotted by F7/Fig7.m). The sample ranges in `vm_components` are those of Fig7.m.
- Behaviour: the rates, the leave-one-mouse-out samples, d' and the criterion follow F1/Fig1f.m.
"""

from __future__ import annotations

import functools
import hashlib
import io
import time
import zipfile

import fsspec
import numpy as np
import scipy.io as sio
from scipy import stats
from scipy.signal import welch

FIGSHARE_ID = "12568577"
VERSION = "1"
DOI = "10.35092/yhjc.12568577.v1"
FILE_ID = "23441993"
MD5 = "14c300e4e9aeeb8ed5dd4a645f4aa8b3"
URL = f"https://ndownloader.figshare.com/files/{FILE_ID}"

T_LFP = np.arange(-50, 351) / 1000          # s from stimulus onset
T_PUPIL_SPLIT = np.arange(-50, 401) / 1000  # s, F4/plot_Fig_4B.m
T_SPIKE = np.arange(-4, 15) * 0.025         # s, left edge of each 25 ms bin
PEAK_WINDOW = (0.0, 0.15)                   # assumption, see above
MEAN_WINDOW = (0.075, 0.15)                 # Supplementary Fig. 4c
EARLY, LATE = slice(4, 10), slice(10, 16)   # bins from 0 to 0.15 s and 0.15 to 0.3 s
CODE_WINDOW = slice(11, 18)                 # 12:18 in plotSpike_Bar_Resps.m, 0.175 to 0.35 s
FIRST, SECOND = (0, 1, 2), (3, 4, 5)        # trials 1 to 3 and 4 to 6


@functools.cache
def archive() -> zipfile.ZipFile:
    """The dataset's one file, in memory, checked against the MD5 the archive gives."""
    for attempt in range(4):
        try:
            with fsspec.open(URL, block_size=2**20) as f:
                raw = f.read()
            if hashlib.md5(raw).hexdigest() == MD5:
                return zipfile.ZipFile(io.BytesIO(raw))
            problem = "the MD5 does not match"
        except Exception as error:  # the archive's download link can fail for a moment
            problem = repr(error)
        time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"could not read {URL}: {problem}")


@functools.cache
def mat(name: str) -> dict:
    """The variables of one MATLAB file, such as mat("F1/behaviorData.mat")."""
    found = sio.loadmat(io.BytesIO(archive().read(f"Data_for_figshare/{name}")))
    return {k: v for k, v in found.items() if not k.startswith("__")}


def script(name: str) -> str:
    return archive().read(f"Data_for_figshare/{name}").decode("latin1")


# --- LFP ----------------------------------------------------------------------

@functools.cache
def lfp(name: str) -> tuple:
    """Per session an array of block row x trial position x time. NaN where there is no trial."""
    file = {"Grating": "F1/Grating_Resps_LFP_L4.mat", "Bar": "F3/Bar_Resps_LFP_L4.mat"}[name.split("_")[1]]
    cells, out = mat(file)[f"{name}_Resps"], []
    for j in range(cells.shape[1]):
        session = cells[0, j]
        a = np.full((session[0, 0].shape[0], session.shape[1], len(T_LFP)), np.nan)
        for k in range(session.shape[1]):
            if session[0, k].size:
                a[:, k] = session[0, k]
        out.append(a)
    return tuple(out)


def session_means(name: str, trials) -> np.ndarray:
    """Session x time: the mean over blocks and the given trial positions (deposited code)."""
    return np.array([np.nanmean(a[:, list(trials)].reshape(-1, a.shape[2]), axis=0) for a in lfp(name)])


def block_means(name: str, trials) -> np.ndarray:
    return np.array([np.nanmean(block[list(trials)], axis=0) for a in lfp(name) for block in a])


def peak(x, window=PEAK_WINDOW, t=T_LFP):
    """Size of the most negative value in the window, positive for a negative response."""
    x = np.atleast_2d(x)
    return -x[:, (t >= window[0] - 1e-9) & (t <= window[1] + 1e-9)].min(axis=1)


def mean_response(x, window=MEAN_WINDOW, t=T_LFP):
    """Minus the mean in the window, positive for a negative response."""
    x = np.atleast_2d(x)
    return -x[:, (t >= window[0] - 1e-9) & (t <= window[1] + 1e-9)].mean(axis=1)


MEASURES = {"peak 0-0.15 s": peak, "mean 0.075-0.15 s": mean_response}


def compare(before: np.ndarray, after: np.ndarray, measure) -> dict:
    """Two sets of paired responses: means, changes and tests, over rows that have both."""
    keep = np.isfinite(before[:, 0]) & np.isfinite(after[:, 0])
    a, b = measure(before[keep]), measure(after[keep])
    ga, gb = measure(before[keep].mean(axis=0))[0], measure(after[keep].mean(axis=0))[0]
    up = int((b > a).sum())
    return {"n": len(a), "before_uV": a.mean(), "after_uV": b.mean(),
            "change_of_mean_%": 100 * (b.mean() / a.mean() - 1), "mean_of_changes_%": 100 * np.mean(b / a - 1),
            "change_of_average_trace_%": 100 * (gb / ga - 1), "trace_before": ga, "trace_after": gb,
            "n_larger": up, "p_sign": stats.binomtest(up, len(a)).pvalue,
            "p_signedrank": stats.wilcoxon(a, b).pvalue, "p_ranksum": stats.ranksums(a, b).pvalue}


def window_sweep(before, after) -> list[dict]:
    """The peak measure in 49 windows, starting 0 to 0.06 s and ending 0.09 to 0.15 s."""
    rows = []
    for start in np.arange(0, 0.061, 0.01):
        for stop in np.arange(0.09, 0.151, 0.01):
            rows.append({"start": start, "stop": stop,
                         **compare(before, after, functools.partial(peak, window=(start, stop)))})
    return rows


# --- spikes -------------------------------------------------------------------

def spike_rates(cell_type: str, window: slice) -> dict:
    """Rate in the window for every row of FS or RS. i/o: detect inside/outside RF; e/l: trials 1 to 3/4 to 6."""
    return {k: v[:, window].mean(axis=1) / 0.025 for k, v in mat(f"F3/{cell_type}_RespProfs_Norm.mat").items()}


# --- behaviour ----------------------------------------------------------------

def behaviour() -> dict:
    """Counts, trial position x mouse."""
    names = {"hit": "allmTrialY", "nolick": "allmNoLickY", "late": "allmMissesY", "fa": "allmFAY"}
    return {k: mat("F1/behaviorData.mat")[v].astype(float) for k, v in names.items()}


def leave_one_out(x: np.ndarray) -> np.ndarray:
    """Sums over all mice but one, trial position x mouse left out (Fig1f.m)."""
    return x.sum(axis=1, keepdims=True) - x


# --- membrane potential -------------------------------------------------------

def vm_rows(side: str) -> np.ndarray:
    """12 rows (6 neuron slots for black probes, then 6 for white) x time in ms, mean of 3 positions (Fig7.m)."""
    cells = mat("F7/VmData.mat")[side][0, 0]
    return np.vstack([np.nanmean(cells[k][0, j], axis=0) for k in ("bCorrect", "wCorrect") for j in range(6)])


def vm_components(inside: np.ndarray, outside: np.ndarray) -> dict:
    """Port of F7/Fig7.m: leave-one-row-out values of the tonic and transient components."""
    dc, tr, t_in, t_out = [], [], [], []
    for left in range(len(inside)):
        keep = np.arange(len(inside)) != left
        i, o = np.nanmean(inside[keep], axis=0), np.nanmean(outside[keep], axis=0)
        dc.append(i[4:75].mean() - o[4:75].mean())
        diff = (i - o)[99:200]
        tr.append((diff.max(), diff[:20].mean()))
        t_in.append((i[99:200] - i[99])[:50].max())
        t_out.append((o[99:200] - o[99])[:50].max())
    tr = np.array(tr)
    return {"tonic": np.array(dc), "transient": tr[:, 0].mean() - tr[:, 1].mean(), "transient_sd": tr[:, 0].std(ddof=1),
            "transient_max": tr[:, 0], "peak_in": np.array(t_in), "peak_out": np.array(t_out)}


# --- power --------------------------------------------------------------------

def band_power(x: np.ndarray, low: float, high: float, fs: float = 1000.0) -> float:
    """Integral of Welch's estimate with MATLAB pwelch's defaults: 8 segments, half overlap, Hamming, no detrending."""
    n = int(len(x) / 4.5)
    f, p = welch(x, fs, "hamming", n, n // 2, nfft=256, detrend=False)
    band = (f >= low) & (f <= high)
    return np.trapezoid(p[band], f[band])
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/w/build.py <<'PYEOF'
import nbformat as nbf, yaml, sys, hashlib
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell
cells=[]
def cid(): return hashlib.md5(str(len(cells)).encode()).hexdigest()[:8]
def M(s): c=new_markdown_cell(s.strip('\n')); c['id']=cid(); cells.append(c)
def C(s,*tags): c=new_code_cell(s.strip('\n')); c['id']=cid(); c.metadata['tags']=list(tags) if tags else []; cells.append(c)
claims={c['id']:c for c in yaml.safe_load(open('claims/speed-2020.yaml'))['claims']}
rec=yaml.safe_load(open('attempts/speed-2020-01.yaml')) if len(sys.argv)<2 else None
out={o['claim']:o for o in rec['outcomes']} if rec else {}
def label(k):
    o=out.get(k)
    if not o: return '?'
    return o['outcome'].replace('_',' ')+(': '+o['blocked_by'].replace('_',' ') if o['outcome']=='blocked' else '')+(' (rests on an assumption)' if o.get('assumed') else '')
def quote(k):
    c=claims[k]; q=c.get('quote') or c.get('inferred')
    return f"> {q}\n>\n> {c['source']}\n\nClaim `{k}`: {c['statement']}"

status='\n'.join(f"| {k} | {'blocked' if out.get(k,{}).get('outcome')=='blocked' else 'tested'} |" for k in claims)
M(f"""
# Reproducing Speed et al. (2020) from FIGSHARE:12568577

Paper: Speed A, Del Rosario J, Mikail N, Haider B (2020). Spatial attention enhances network, cellular
and subthreshold responses in mouse visual cortex. *Nature Communications* 11, 505.
[doi:10.1038/s41467-020-14355-4](https://doi.org/10.1038/s41467-020-14355-4). The claims file was
written from the version of record in PubMed Central (PMC6981183) with its supplement.

Dataset: [FIGSHARE:12568577](https://doi.org/10.35092/yhjc.12568577.v1), version 1. The paper cites no
dataset (it offers data on request); version 1 is the only published version, so it is the one pinned.
One file is read, `Speed_et_al_(2020)_NatureCommunications_Data_and_code.zip`, MD5
14c300e4e9aeeb8ed5dd4a645f4aa8b3, streamed into memory.

What the dataset holds: processed arrays for parts of main Figures 1 to 7, and the authors' MATLAB
scripts that plot them. There are no raw recordings, spike times, licks, stimulus contrasts or
per-trial tables. Where the claims file leaves a detail open, the authors' scripts ("the deposited
code") choose among the readings, as the claims file says.

No random numbers are drawn anywhere in this notebook.

| Claim | Status |
|---|---|
{status}
""")
C("""
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import curve_fit

import speed2020 as sp

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200, "display.precision", 3)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#9c9c9c",
                     "lines.linewidth": 2, "figure.dpi": 100})
BLUE, ORANGE, INK = "#257de0", "#f47230", "#666666"
started = time.time()
files = sp.archive().infolist()
print(f"figshare {sp.FIGSHARE_ID} version {sp.VERSION}: {len(files)} members, read in {time.time() - started:.0f} s")
for f in files:
    if not f.is_dir():
        print(f"{f.file_size:>10}  {f.filename}")
""")
M("""
## Data check

Everything the files hold is listed: every variable of every MATLAB file, with its shape and range.
""")
C("""
for f in files:
    if not f.filename.endswith(".mat"):
        continue
    name = f.filename.removeprefix("Data_for_figshare/")
    print(name)
    for key, v in sp.mat(name).items():
        if v.dtype.names:
            for field in v.dtype.names:
                x = v[0, 0][field]
                print(f"    {key}.{field}: {x.shape}", "cells of " + str(x[0, 0].shape) if x.dtype == object else
                      f"range {np.nanmin(x):.3g} to {np.nanmax(x):.3g}")
        elif v.dtype == object:
            print(f"    {key}: {v.shape[1]} sessions x {v[0, 0].shape[1]} trial positions")
        else:
            print(f"    {key}: {v.shape} range {np.nanmin(v):.4g} to {np.nanmax(v):.4g}, NaN {int(np.isnan(v.astype(float)).sum())}")
""", "sanity")
C("""
rows = []
for j in range(21):
    row = {"session": j + 1}
    for name in ("In_Grating", "Out_Grating", "In_Bar", "Out_Bar"):
        a = sp.lfp(name)[j]
        has = np.isfinite(a[:, :, 0])
        row[name + "_rows"], row[name + "_filled"] = a.shape[0], int(has.sum())
    rows.append(row)
info = pd.DataFrame(rows)
print("Rows (blocks for gratings, one average for bars) and filled row x trial cells per session:")
print(info.to_string(index=False))
grating = [a for name in ("In_Grating", "Out_Grating") for a in sp.lfp(name)]
print("\\nSum of rows, In_Grating:", info.In_Grating_rows.sum(), "; rows with data:",
      sum(int(np.isfinite(a[:, 0, 0]).sum()) for a in sp.lfp("In_Grating")), "(paper: 143 blocks, 21 sessions)")
print("Every grating block is filled from position 1 without gaps:",
      all((np.diff(np.isfinite(a[:, :, 0]).astype(int), axis=1) <= 0).all() for a in grating))
allv = np.concatenate([a[np.isfinite(a)] for a in grating])
print(f"Grating LFP values: 1st to 99th percentile {np.percentile(allv, 1):.0f} to {np.percentile(allv, 99):.0f}, "
      f"range {allv.min():.0f} to {allv.max():.0f}")
base = [np.abs(np.nanmean(sp.session_means(n, range(3))[:, sp.T_LFP < 0], axis=1)) for n in ("In_Grating", "In_Bar", "Out_Bar")]
print("Largest absolute mean before stimulus onset, any session:", f"{max(np.nanmax(b) for b in base):.1e}")
""", "sanity")
M("""
The LFP arrays have the 401 samples that the deposited code plots from -0.05 to 0.35 s, and their mean
before time 0 is 0, so the pre-stimulus baseline the Methods describe is already subtracted and time 0
is the end of that baseline. The scripts label the values microvolts; a range of a few hundred is
consistent with that. Grating blocks have no gaps although mice miss trials, so the trial position is
the position among correct detection trials (reading (b) of the claims file's header); reading (a)
cannot be run. No file names a mouse, so results cannot be broken down by animal except for the
behavioural counts, which have one column per mouse. Results are given per session where the file has
sessions.

### Problems found in the files

Each cell below shows one problem and can be run on its own after the first cell.
""")
C("""
# Sessions 1/2, 3/4 and 5/6 hold the same trials: same blocks and lengths, and correlated single-trial LFP.
import numpy as np, speed2020 as sp
for name in ("In_Grating", "Out_Grating"):
    s = sp.lfp(name)
    same = [(i + 1, j + 1) for i in range(21) for j in range(i + 1, 21) if s[i].shape == s[j].shape
            and np.isfinite(s[i]).any() and (np.isfinite(s[i]) == np.isfinite(s[j])).all()]
    print(name, "session pairs with identical block lengths:", same)
    for i, j in same:
        a, b = s[i - 1], s[j - 1]
        r = lambda shift: np.median([np.corrcoef(a[p, k], b[p, k + shift])[0, 1] for p in range(len(a)) for k in range(24)
                                     if np.isfinite(a[p, k, 0]) and np.isfinite(b[p, k + shift, 0])])
        print(f"  {i} and {j}: median correlation, same trial {r(0):.2f}, next trial {r(1):.2f}; identical values: {np.array_equal(a, b, equal_nan=True)}")
""", "finding-paired-sessions")
C("""
# Sessions 10 and 11 hold no LFP at all, and the "Out" gratings have two rows in every session.
import numpy as np, speed2020 as sp
for name in ("In_Grating", "Out_Grating", "In_Bar", "Out_Bar"):
    s = sp.lfp(name)
    print(name, "sessions with only NaN:", [j + 1 for j, a in enumerate(s) if not np.isfinite(a).any()],
          "; rows per session:", [a.shape[0] for a in s])
""", "finding-empty-sessions")
C("""
# The behaviour file does not give the numbers of Fig. 1f under the authors' own script (Fig1f.m).
import numpy as np, speed2020 as sp
from scipy.stats import norm
c = sp.behaviour()
total = sum(c.values())
print("Trials per position, by mouse:", total[0].astype(int).tolist(), "; same at every position:", bool((total == total[0]).all()))
print("Sum per position:", int(total[0].sum()), "(paper: 143 blocks); all trials:", int(total.sum()))
hit, fa = [sp.leave_one_out(c[k]) / sp.leave_one_out(total) for k in ("hit", "fa")]
d = norm.ppf(hit) - norm.ppf(fa)
print(f"d' trials 1 to 3: {d[:3].mean():.2f}, trials 4 to 6: {d[3:6].mean():.2f} (paper: 1.1 and 1.6)")
print("Mean d' at positions 1 to 7:", d[:7].mean(axis=1).round(2).tolist())
print("Variables:", list(sp.mat("F1/behaviorData.mat")), "- none counts blank trials or correct rejects by name")
""", "finding-behaviour")
C("""
# The rows of the spike profiles are not neurons: fewer rows than neurons, and almost no spread between them.
import numpy as np, speed2020 as sp
for ct, n, sem in (("FS", 67, 0.2), ("RS", 225, 0.05)):
    r = sp.spike_rates(ct, sp.EARLY)
    print(ct, "rows per array:", {k: len(v) for k, v in r.items()}, f"(paper: {n} neurons, 21 sessions)")
    x = r["il"]
    print(f"   early rate, detect inside, trials 4 to 6: mean {x.mean():.2f}, rows from {x.min():.2f} to {x.max():.2f}; "
          f"SD of rows {x.std(ddof=1):.3f}, SD/sqrt(rows) {x.std(ddof=1) / len(x)**0.5:.3f}; the paper prints s.e.m. {sem}")
""", "finding-spike-rows")
C("""
# The noise correlation arrays have tens of rows per pair, with nothing that says which pair a row is.
import speed2020 as sp
pairs = {"FS": 95, "RS": 797, "FSRS": 608}
for k, v in sp.mat("F5/Fig5_Data.mat").items():
    n = pairs[k.split("_")[0]]
    print(f"{k}: {v.shape[0]} rows x {v.shape[1]} lags; the paper has {n} pairs, so {v.shape[0] / n:.1f} rows per pair")
""", "finding-noise-rows")
C("""
# Membrane potential: neurons in slots 4 and 5 have no detect outside RF data.
import numpy as np, speed2020 as sp
rows_in, rows_out = sp.vm_rows("inRF"), sp.vm_rows("outRF")
for slot in range(6):
    v = [np.nanmean(r[[slot, slot + 6]][:, 4:75]) if np.isfinite(r[[slot, slot + 6]]).any() else np.nan for r in (rows_in, rows_out)]
    print(f"slot {slot + 1}: mean Vm 5 to 75 ms, inside {v[0]:.1f} mV, outside {v[1]:.1f} mV")
vm = sp.mat("F7/VmData.mat")
print("VmSD values: inside", vm["inRF"][0, 0]["VmSD_in"].size, ", outside", vm["outRF"][0, 0]["VmSD_out"].size, "; no neuron or block given")
""", "finding-vm-neurons")
C("""
# What the scripts state about units, and the pupil area values they call "% From Mean".
import numpy as np, speed2020 as sp
print([l.strip() for l in sp.script("F2/plot_fig2A.m").splitlines() if "label" in l])
a = sp.mat("F2/Fig2aData.mat")["areaTraces"]
print(f"pupil area traces: min {np.nanmin(a):.2f}, max {np.nanmax(a):.2f}, 1st and 99th percentile {np.nanpercentile(a, 1):.2f}, {np.nanpercentile(a, 99):.2f}")
print("README or text file in the zip:", [f.filename for f in sp.archive().infolist() if not f.filename.endswith((".m", ".mat", "/"))])
""", "finding-units")
M("""
Sessions 1 and 2, 3 and 4, and 5 and 6 are the same trials recorded at two sites: the block lengths are
identical, and single trials correlate at 0.50 to 0.81 with the same trial of the partner and much less
with the next one. The Methods mention probes with two 16-channel shanks, which would give this. The
LFP arrays therefore hold 19 recordings from at most 16 separate sessions. Tests over sessions below
use all 19, as the paper does, with a variant that keeps one of each pair.

The pupil area runs from about -0.5 to 5. A fraction of the mean cannot go below -1, and a percent
deviation of half a percent would be a pupil that hardly moves, so the values look like fractions, not
the percent the script and the paper state. The files do not settle it.

### What the files lack

Claims that need data the files do not hold are blocked. The listing above is the whole dataset; this
cell looks for each missing variable by name in it.
""")
blocked_missing=[k for k in claims if out.get(k,{}).get('blocked_by')=='data_missing']
C("""
names = [n for f in files if f.filename.endswith(".mat") for n in sp.mat(f.filename.removeprefix("Data_for_figshare/"))]
code = " ".join(sp.script(f.filename.removeprefix("Data_for_figshare/")) for f in files if f.filename.endswith(".m"))
print("All variables:", sorted(set(names)))
for word in ("contrast", "reaction", "light", "laser", "lick", "width", "depth", "L23", "blank", "gamma", "pwelch", "xcorr", "fano", "filter", "distance"):
    print(f"{word:>10}: in variables {[n for n in names if word.lower() in n.lower()]}, times in scripts {code.lower().count(word.lower())}")
""", "sanity")
M("""
The `L23` variables are integrated 0 to 10 Hz power only; the LFP traces are from layer 4 alone. `lick`
appears in the names of the behavioural counts, with no lick times. No script computes gamma power,
noise correlations or power spectra; those steps came before the files.
""")

# ---------------- behaviour
M("## Behaviour within a block (Fig. 1f)\n\n"+quote('fig1f-hit-miss-false-alarm-rates')+"\n\n"+quote('fig1f-dprime-improves')+"\n\n"+quote('text-criterion-decreases')+"""

The criterion's samples, blocks or sessions, are not in the file, which has counts per trial position
and mouse. Two samples can be formed: mice, and the deposited script's leave-one-mouse-out sums. Rates
need a denominator. The Methods take hits over stimulus trials and false alarms over blank trials, but
the file does not say which trials were blanks. Three readings are run:

- code: every rate over all trials of the position, misses as no lick plus late lick (Fig1f.m);
- 20% blanks: hits and misses over stimulus trials (hit, no lick, late), false alarms over a number of
  blanks taken as a quarter of the stimulus trials (blanks are 20% of trials, Methods, Behavioral training);
- no lick as correct reject: `NoLick` read as the blank trials without a lick, `Misses` as the misses.

Rates of 0 or 1, which occur for single mice, are left out of d' (reading a) or moved by half a trial
(reading b).""")
C("""
counts = sp.behaviour()
H, N, L, F = (counts[k] for k in ("hit", "nolick", "late", "fa"))
readings = {"code": (H, N + L, F, H + N + L + F, H + N + L + F), "20% blanks": (H, N + L, F, H + N + L, (H + N + L) / 4),
            "no lick = correct reject": (H, L, F, H + L, F + N)}
rate_rows, sdt_rows = [], []
for reading, (h, m, f, stim, blank) in readings.items():
    for sample, sum_over in (("leave-one-out", sp.leave_one_out), ("mice", lambda x: x)):
        n_s, n_b = sum_over(stim), sum_over(blank)
        rates = {"hit": sum_over(h) / n_s, "miss": sum_over(m) / n_s, "false alarm": sum_over(f) / n_b}
        for what, r in rates.items():
            a, b = r[:3].ravel(), r[3:6].ravel()
            rate_rows.append({"reading": reading, "sample": sample, "rate": what, "trials 1-3": np.nanmean(a), "trials 4-6": np.nanmean(b),
                              "change_%": 100 * (np.nanmean(b) / np.nanmean(a) - 1), "p_ranksum": stats.ranksums(a[np.isfinite(a)], b[np.isfinite(b)]).pvalue})
        for extreme in ("left out", "half trial"):
            hr, fr = rates["hit"].copy(), rates["false alarm"].copy()
            if extreme == "half trial":
                hr, fr = np.clip(hr, 0.5 / n_s, 1 - 0.5 / n_s), np.clip(fr, 0.5 / n_b, 1 - 0.5 / n_b)
            zh, zf = stats.norm.ppf(hr), stats.norm.ppf(fr)
            for what, x in (("d'", zh - zf), ("criterion", -(zh + zf) / 2)):
                for groups, a, b in (("1-3 v 4-6", x[:3].ravel(), x[3:6].ravel()), ("1 v 5", x[0], x[4])):
                    used = np.isfinite(a) & np.isfinite(b) if groups == "1 v 5" else None
                    a2, b2 = (a[used], b[used]) if used is not None else (a[np.isfinite(a)], b[np.isfinite(b)])
                    sdt_rows.append({"measure": what, "reading": reading, "sample": sample, "rates of 0 or 1": extreme, "trials": groups,
                                     "n": f"{len(a2)}, {len(b2)}", "first": a2.mean(), "second": b2.mean(), "p_ranksum": stats.ranksums(a2, b2).pvalue,
                                     "p_signedrank": stats.wilcoxon(a2, b2).pvalue if used is not None else np.nan})
rates = pd.DataFrame(rate_rows)
print("Paper: hit +27% (p < 0.001), miss -50% (p < 0.001), false alarm -16% (p = 0.4)")
print(rates.to_string(index=False, float_format=lambda v: f"{v:.3g}"))
""", "claim:fig1f-hit-miss-false-alarm-rates")
C("""
sdt = pd.DataFrame(sdt_rows)
show = lambda what: print(sdt[sdt.measure == what].drop(columns="measure").to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("d'. Paper: 1.1 on trials 1 to 3, 1.6 on trials 4 to 6, p < 0.001")
show("d'")
dp = sdt[sdt.measure == "d'"]
print(f"\\nChange of d' over all rows: {(dp.second - dp['first']).min():.2f} to {(dp.second - dp['first']).max():.2f}")
print("\\nPer mouse, code's rates, d' over pooled trials 1 to 3 and 4 to 6:")
T = H + N + L + F
pooled = lambda x, s: x[s].sum(axis=0) / T[s].sum(axis=0)
per_mouse = [stats.norm.ppf(pooled(H, s)) - stats.norm.ppf(pooled(F, s)) for s in (slice(0, 3), slice(3, 6))]
print(np.round(per_mouse, 2), "\\nmice with a finite d' in both:", int(np.isfinite(per_mouse).all(axis=0).sum()),
      "; rising:", int((per_mouse[1] > per_mouse[0])[np.isfinite(per_mouse).all(axis=0)].sum()))
""", "claim:fig1f-dprime-improves")
C("""
print("Criterion. Paper: 0.37 on the first trials, 0.22 on the fifth, p < 0.001")
show("criterion")
""", "claim:text-criterion-decreases")
M("""
**Result: fig1f-hit-miss-false-alarm-rates is not reproduced.** With the authors' script the hit rate rises by
7% and the miss rate falls by 19%, not 27% and 50%, and the false alarm rate rises by 25% (p = 0.003) where
the paper has a fall of 16% (p = 0.4). The false alarm rate rises under all three readings and both samples.
""")
M("""
**Result: fig1f-dprime-improves is not reproduced.** The authors' script gives a d' of 1.90 on trials 1 to 3 and
1.88 on trials 4 to 6. Under every reading, sample and treatment of extreme rates d' does not rise.
""")
M("""
**Result: text-criterion-decreases is partially reproduced, on an assumption.** With the authors' script the
criterion falls from 0.62 to 0.49 (trials 1 to 3 against 4 to 6, p = 5e-8) or from 0.78 to 0.48 (trial 1
against 5), so the direction and the test hold and the values are outside tolerance. The assumption is that
the script's leave-one-mouse-out values stand for the sample the paper does not state. They are not
independent; with mice as the sample and the script's rates the fall from trials 1 to 3 to trials 4 to 6 has
p = 0.16.
""")

# --------------- LFP
M("## LFP responses to detected gratings (Fig. 1g to 1j)\n\n"+quote('fig1gj-l4-lfp-response-increases')+"""

The response is averaged over all blocks and the three trials of a session, as in the deposited script.
The paper gives no window for the peak. Early is taken as 0 to 0.15 s, the paper's own bound for "early"
(Results: "prominent at short latency (<0.15 s)"), and 49 other windows are shown.""")
C("""
one_of_pair = [j for j in range(21) if j not in (1, 3, 5)]
def table(name_before, before, name_after, after, sets=("sessions", "blocks", "one of each pair")):
    rows = []
    for unit in sets:
        make = sp.block_means if unit == "blocks" else sp.session_means
        a, b = make(name_before, before), make(name_after, after)
        if unit == "one of each pair":
            a, b = a[one_of_pair], b[one_of_pair]
        for label, measure in sp.MEASURES.items():
            rows.append({"unit": unit, "measure": label, **sp.compare(a, b, measure)})
    return pd.DataFrame(rows)
def sweep_summary(before, after, test, low, high):
    s = pd.DataFrame(sp.window_sweep(before, after))
    hit = s[(s[test] < 0.05)]
    both = hit[hit["change_of_mean_%"].between(low, high)]
    print(f"49 peak windows: change of mean {s['change_of_mean_%'].min():.0f} to {s['change_of_mean_%'].max():.0f}%, "
          f"{test} from {s[test].min():.3f}; below 0.05 in {len(hit)}, of which {len(both)} with the change within {low} to {high}%")
    return s
fmt = dict(index=False, float_format=lambda v: f"{v:.3g}")
print("Paper: +72%, sign test p < 0.01")
print(table("In_Grating", sp.FIRST, "In_Grating", sp.SECOND).to_string(**fmt))
print("\\nTrial 1 against trial 5:")
print(table("In_Grating", (0,), "In_Grating", (4,), ("sessions", "blocks")).to_string(**fmt))
first, second = sp.session_means("In_Grating", sp.FIRST), sp.session_means("In_Grating", sp.SECOND)
sweep_summary(first, second, "p_sign", 64.8, 79.2)
print("Peak per session, trials 1 to 3:", sp.peak(first).round(0).tolist())
print("Peak per session, trials 4 to 6:", sp.peak(second).round(0).tolist())
""", "claim:fig1gj-l4-lfp-response-increases")
C("""
def traces(ax, name, title):
    for trials, color, label in ((sp.FIRST, INK, "trials 1 to 3"), (sp.SECOND, BLUE, "trials 4 to 6")):
        s = sp.session_means(name, trials)
        s = s[np.isfinite(s[:, 0])]
        m, e = s.mean(axis=0), s.std(axis=0, ddof=1) / len(s)**0.5
        ax.plot(sp.T_LFP, m, color=color, label=f"{label} (n = {len(s)})")
        ax.fill_between(sp.T_LFP, m - e, m + e, color=color, alpha=0.18, lw=0)
        print(f"{title}, {label}: trace range {m.min():.0f} to {m.max():.0f} uV, trough before 0.15 s "
              f"{m[(sp.T_LFP >= 0) & (sp.T_LFP <= 0.15)].min():.0f} uV")
    ax.axvline(0, color="#c8c8c8", lw=1, zorder=0)
    ax.set(title=title, xlabel="time from onset (s)", ylim=(-280, 230))
fig, axes = plt.subplots(1, 3, figsize=(12, 3.4), sharey=True, layout="constrained")
traces(axes[0], "In_Grating", "Grating, detect inside RF")
traces(axes[1], "In_Bar", "Probe, detect inside RF")
traces(axes[2], "Out_Bar", "Probe, detect outside RF")
axes[0].set_ylabel("L4 LFP (uV), mean and s.e.m.")
axes[0].legend(frameon=False, fontsize=8, loc="upper left")
plt.show()
""")
M("""
**Result: fig1gj-l4-lfp-response-increases is not reproduced.** The response is larger on trials 4 to 6 in
direction: the trough of the averaged trace grows by 61%, near the paper's 72% but outside its tolerance, and
the mean of the sessions' peaks grows by 19%. The sign test does not find it: 12 of 19 sessions rise (p = 0.36),
13 of 19 with the mean from 0.075 to 0.15 s (p = 0.17), and 54 of 103 blocks (p = 0.69). No peak window gives
p < 0.05.
""")

M("## LFP responses to probes (Fig. 3b)\n\n"+quote('fig3b-lfp-probe-response-inside-rf')+"\n\n"+quote('fig3b-lfp-probe-response-outside-rf')+"""

The bar arrays hold one trace per session and trial position, already averaged over probes and blocks.""")
C("""
print("Paper: +79 +/- 38%, rank-sum p < 0.05")
only = ("sessions", "one of each pair")
print(table("In_Bar", sp.FIRST, "In_Bar", sp.SECOND, only).to_string(**fmt))
print("\\nTrial 1 against trial 5:")
print(table("In_Bar", (0,), "In_Bar", (4,), ("sessions",)).to_string(**fmt))
s = sweep_summary(sp.session_means("In_Bar", sp.FIRST), sp.session_means("In_Bar", sp.SECOND), "p_ranksum", 41, 117)
print(s.pivot(index="start", columns="stop", values="p_ranksum").round(3).to_string())
""", "claim:fig3b-lfp-probe-response-inside-rf")
M("""
**Result: fig3b-lfp-probe-response-inside-rf is not reproduced, on an assumption.** The average trace shows
the effect (trough -20 uV on trials 1 to 3, -118 uV on trials 4 to 6 over 18 sessions), but across sessions it
is not significant: the peak from 0 to 0.15 s grows by 29% (rank-sum p = 0.13, 10 of 18 sessions) and the mean
from 0.075 to 0.15 s from 7 to 64 uV (p = 0.25). The outcome rests on the assumed peak window. In 12 of 49
windows, most of them ending at 0.10 s, the rank-sum test gives p < 0.05 with a change of 45 to 82%, inside
the paper's 79 +/- 38%, and the claim would be reproduced.
""")
C("""
print("Paper: no difference")
print(table("Out_Bar", sp.FIRST, "Out_Bar", sp.SECOND, only).to_string(**fmt))
sweep_summary(sp.session_means("Out_Bar", sp.FIRST), sp.session_means("Out_Bar", sp.SECOND), "p_ranksum", -100, 1000);
""", "claim:fig3b-lfp-probe-response-outside-rf")
M("""
**Result: fig3b-lfp-probe-response-outside-rf is reproduced.** The response does not change across the block
(peak -8%, p = 0.61; mean -16%, p = 0.83), and no peak window gives p < 0.05.
""")

M("## Probe responses inside against outside the RF (Fig. 7d, LFP)\n\n"+quote('fig7d-lfp-inside-vs-outside'))
C("""
print("Paper: 80 +/- 20 uV outside, 150 +/- 30 uV inside, signed-rank p < 0.05 (before = outside, after = inside)")
print(table("Out_Bar", sp.SECOND, "In_Bar", sp.SECOND, only).to_string(**fmt))
s = pd.DataFrame(sp.window_sweep(sp.session_means("Out_Bar", sp.SECOND), sp.session_means("In_Bar", sp.SECOND)))
ok = s.before_uV.between(60, 100) & s.after_uV.between(120, 180)
print(f"49 peak windows: signed-rank p from {s.p_signedrank.min():.3f}, below 0.05 in {(s.p_signedrank < 0.05).sum()}; "
      f"both values within tolerance in {ok.sum()}; both conditions in {(ok & (s.p_signedrank < 0.05)).sum()}")
""", "claim:fig7d-lfp-inside-vs-outside")
RES={}
M("@@R7DLFP@@")

M("## Spiking responses to probes (Fig. 3c to 3f)\n\n"+quote('fig3c-fs-probe-response-inside-rf')+"\n\n"+quote('fig3d-rs-probe-response-inside-rf')+"""

The rows of the deposited arrays are not neurons (cell `finding-spike-rows`). The SD of the rows equals the
s.e.m. the paper prints, which is what averages over resampled populations would give, and the deposited
script runs the paper's rank-sum tests on these rows. That is the only sample that can be tested, and it is
assumed here to be the paper's. If the rows are resampled averages the p-values depend on how many were
drawn, so the table also gives the difference divided by the combined SD of the rows (`z_rows`), which would be
the proper scale in that case. `ie`, `il`: detect inside RF, trials 1 to 3 and 4 to 6; `oe`, `ol`: the same outside.""")
C("""
WINDOWS = {"0-0.15 s": sp.EARLY, "0.15-0.3 s": sp.LATE, "0-0.3 s": slice(4, 16), "script, 0.175-0.35 s": sp.CODE_WINDOW}
def spikes(cell_type, pairs, windows=WINDOWS):
    rows = []
    for w, bins in windows.items():
        r = sp.spike_rates(cell_type, bins)
        for a, b in pairs:
            x, y = r[a], r[b]
            rows.append({"cells": cell_type, "window": w, "compare": f"{a} v {b}", "first": y.mean(), "sd_first": y.std(ddof=1), "second": x.mean(),
                         "sd_second": x.std(ddof=1), "difference": x.mean() - y.mean(), "change_%": 100 * (x.mean() / y.mean() - 1),
                         "p_ranksum": stats.ranksums(x, y).pvalue, "z_rows": (x.mean() - y.mean()) / np.hypot(x.std(ddof=1), y.std(ddof=1))})
    return pd.DataFrame(rows)
print("Paper: +1.1 +/- 0.4 spikes/s, p < 0.001. Reading (a) is il v ie, (b) is il v ol; first is the value after 'v'")
print(spikes("FS", (("il", "ie"), ("il", "ol"))).to_string(**fmt))
""", "claim:fig3c-fs-probe-response-inside-rf")
C("""
print("Paper: +0.2 +/- 0.1 spikes/s, p < 0.001")
print(spikes("RS", (("il", "ie"), ("il", "ol"))).to_string(**fmt))
""", "claim:fig3d-rs-probe-response-inside-rf")
M("""
**Result: fig3c-fs-probe-response-inside-rf is reproduced, on an assumption.** From 0 to 0.15 s FS rates rise by
1.26 spikes/s from trials 1 to 3 to trials 4 to 6 inside the RF, and are 0.93 spikes/s higher inside than
outside, both within 1.1 +/- 0.4 with p < 1e-16 over the rows. The assumption is the sample.
""")
M("""
**Result: fig3d-rs-probe-response-inside-rf is reproduced, on an assumption.** From 0 to 0.15 s RS rates rise by
0.22 spikes/s over the block and are 0.21 higher inside than outside, both within 0.2 +/- 0.1 with p < 1e-18
over the rows. The assumption is the sample.
""")
M(quote('fig3cd-no-change-outside-rf'))
C("""
two = {k: WINDOWS[k] for k in ("0-0.15 s", "0.15-0.3 s", "script, 0.175-0.35 s")}
print(pd.concat([spikes(c, (("ol", "oe"),), two) for c in ("FS", "RS")]).to_string(**fmt))
""", "claim:fig3cd-no-change-outside-rf")
M("""
**Result: fig3cd-no-change-outside-rf is not reproduced, on an assumption.** With the rows as the sample, the one
that the FS claim settles on, the paper's test finds a change: FS rates fall by 3% (p = 0.015) and 8%
(p = 1e-7) in the two windows, and RS rates by 3% in the later one (p = 4e-7; early p = 0.17). The deposited
script runs this same test, in its own window, and gets p = 0.022 and 1.5e-4. The falls are small, less than
one combined SD of the rows. If the rows are resampled averages, this outcome is a property of the test and
not evidence of a change, and the p-values of the other spike claims are inflated in the same way.
""")
M(quote('fig3e-fs-early-and-late')+"\n\n"+quote('fig3f-rs-early-and-late'))
C("""
two = {k: WINDOWS[k] for k in ("0-0.15 s", "0.15-0.3 s")}
def against(cell_type, printed):
    r = [sp.spike_rates(cell_type, w)[k].mean() for w in (sp.EARLY, sp.LATE) for k in ("ol", "il")]
    for what, got, (value, tol) in zip(("early out", "early in", "late out", "late in"), r, printed):
        print(f"{cell_type} {what}: {got:.3f}, paper {value} +/- {tol}, within: {abs(got - value) <= tol}")
against("FS", ((3.3, 0.2), (4.4, 0.2), (3.1, 0.2), (4.8, 0.2)))
print(spikes("FS", (("il", "ol"),), two).to_string(**fmt))
""", "claim:fig3e-fs-early-and-late")
C("""
against("RS", ((1.8, 0.06), (2.08, 0.05), (1.8, 0.05), (2.13, 0.07)))
print(spikes("RS", (("il", "ol"),), two).to_string(**fmt))
print("\\nWith the bins one step earlier (value i as the count up to t[i]):")
for c in ("FS", "RS"):
    print(c, [round(sp.spike_rates(c, w)[k].mean(), 3) for w in (slice(5, 11), slice(11, 17)) for k in ("ol", "il")])
""", "claim:fig3f-rs-early-and-late")
C("""
for c in ("FS", "RS"):
    early, late = sp.spike_rates(c, sp.EARLY)["il"], sp.spike_rates(c, sp.LATE)["il"]
    print(f"{c}, detect inside RF, trials 4 to 6: early {early.mean():.3f}, late {late.mean():.3f}, difference {late.mean() - early.mean():.3f}, "
          f"rank-sum p = {stats.ranksums(late, early).pvalue:.2g}; rows with late above early {(late > early).sum()} of {len(late)}")
""", "claim:fig3ef-late-greater-than-early")
M("""
**Result: fig3e-fs-early-and-late is reproduced, on an assumption.** The four FS means (3.43, 4.36, 2.97 and 4.84
spikes/s) are within 0.2 of the paper's, and inside is higher than outside in both windows (p < 1e-16 over
the rows, the assumed sample).
""")
M("""
**Result: fig3f-rs-early-and-late is reproduced, on an assumption.** The four RS means (1.858, 2.064, 1.812 and
2.104 spikes/s) are within tolerance, the first by 0.002, and inside is higher than outside in both windows
(p < 1e-19 over the rows, the assumed sample).
""")
M(quote('fig3ef-late-greater-than-early')+"""

**Result: fig3ef-late-greater-than-early is reproduced, on an assumption.** On detect inside RF trials the late
rate is higher than the early one for FS (by 0.48 spikes/s, p = 3e-16) and RS (by 0.04, p = 2e-4), over the
rows, the assumed sample.
""")
M(quote('text-fs-enhanced-more-than-rs'))
C("""
print("Paper: FS 32%, RS 13%. il v ol: against detect outside RF on trials 4 to 6. il v ie: over the block inside the RF")
t = pd.concat([spikes(c, (("il", "ol"), ("il", "ie"))) for c in ("FS", "RS")])
print(t.pivot(index=["window", "compare"], columns="cells", values="change_%").round(1).to_string())
print("Within tolerance: FS 28.8 to 35.2, RS 11.7 to 14.3")
""", "claim:text-fs-enhanced-more-than-rs")
M("""
**Result: text-fs-enhanced-more-than-rs is partially reproduced.** FS rates are enhanced more than RS rates in
every window and under both readings. The sizes are not the printed ones: 27% and 11% early against detect
outside, and 41% and 12% over the block, where the paper has 32% and 13%.
""")

M(quote('fig7d-lfp-modulated-more-than-spiking')+"""

Only one of the two samples can be formed: sessions for the LFP, and the rows of the spike arrays for FS and RS.
A session's percent change divides by its own response outside the RF, which can be near zero, so the main
version divides by the mean response outside, and the per-session version is shown beside it.""")
C("""
out_l, in_l = sp.session_means("Out_Bar", sp.SECOND), sp.session_means("In_Bar", sp.SECOND)
keep = np.isfinite(out_l[:, 0]) & np.isfinite(in_l[:, 0])
fs, rs = (100 * (sp.spike_rates(c, sp.EARLY)["il"] / sp.spike_rates(c, sp.EARLY)["ol"].mean() - 1) for c in ("FS", "RS"))
print("Paper: LFP 79%, FS 32%, RS 13%, Kruskal-Wallis p < 0.05")
for label, measure in sp.MEASURES.items():
    a, b = measure(out_l[keep]), measure(in_l[keep])
    for how, x in (("over the mean outside", 100 * (b / a.mean() - 1)), ("per session", 100 * (b / a - 1))):
        print(f"{label}, {how}: LFP mean {x.mean():.0f}% (median {np.median(x):.0f}, n = {len(x)}), FS {fs.mean():.1f}%, RS {rs.mean():.1f}%, "
              f"p = {stats.kruskal(x, fs, rs).pvalue:.2g}")
print(f"Kruskal-Wallis without the LFP (FS against RS only): p = {stats.kruskal(fs, rs).pvalue:.2g}")
x = 100 * (sp.mean_response(in_l[keep]) / sp.mean_response(out_l[keep]).mean() - 1)
print(f"LFP against FS, rank-sum, mean 0.075-0.15 s: p = {stats.ranksums(x, fs).pvalue:.2g}")
""", "claim:fig7d-lfp-modulated-more-than-spiking")
M("@@R7DMOD@@")

M("## Arousal (Fig. 4)\n\n"+quote('fig4-arousal-does-not-explain-enhancement')+"""

The file has rows per quartile (16, 14, 23 and 16) with no identifiers. The third quartile has more rows than
there are sessions, so rows are not sessions, and only pooled quartiles can be tested. The deposited script
treats the rows as the sample. For probes the paper itself uses the mean from 0.075 to 0.15 s (Supplementary
Fig. 4c), a measure that averaging fewer trials does not bias; the minimum of a noisier trace is lower.""")
C("""
q = sp.mat("F4/pupilSplitLFP.mat")
late = sp.session_means("In_Bar", sp.SECOND)
late = late[np.isfinite(late[:, 0])]
print("Rows:", {k: len(v) for k, v in q.items()}, "; trials 4 to 6:", len(late), "sessions")
for label, measure in sp.MEASURES.items():
    r = {k: measure(v, t=sp.T_PUPIL_SPLIT) for k, v in q.items()}
    l = measure(late)
    print(f"{label}: means", {k: round(v.mean(), 1) for k, v in r.items()}, f"trials 4 to 6 {l.mean():.1f} uV")
    print(f"    first against fourth quartile p = {stats.ranksums(r['FirstQ'], r['FourthQ']).pvalue:.3f}; against trials 4 to 6: first p = "
          f"{stats.ranksums(r['FirstQ'], l).pvalue:.3f}, fourth p = {stats.ranksums(r['FourthQ'], l).pvalue:.3f}")
    print("    of the average trace: first", measure(q["FirstQ"].mean(axis=0), t=sp.T_PUPIL_SPLIT).round(0), "fourth",
          measure(q["FourthQ"].mean(axis=0), t=sp.T_PUPIL_SPLIT).round(0), "trials 4 to 6", measure(late.mean(axis=0)).round(0))
print("SD over time of a row, median: first", np.median(q["FirstQ"].std(axis=1)).round(0), "fourth", np.median(q["FourthQ"].std(axis=1)).round(0),
      "trials 4 to 6", np.median(late.std(axis=1)).round(0))
""", "claim:fig4-arousal-does-not-explain-enhancement")
M("""
**Result: fig4-arousal-does-not-explain-enhancement is reproduced, on an assumption.** With the mean from 0.075 to
0.15 s, adopted here because the paper uses it for probes, the first and fourth quartiles do not differ (20 and
52 uV, p = 0.39) and both are below trials 4 to 6 (82 uV), though neither difference from trials 4 to 6 is
significant (p = 0.11 and 0.64). The peak from 0 to 0.15 s gives the opposite: the fourth quartile is larger than
the first (317 against 224 uV, p = 0.032) and both are above trials 4 to 6 (205 uV). In the average traces, too,
the trough of the fourth quartile (136 uV) is deeper than that of trials 4 to 6 (118 uV).
""")

M("## Pupil (Fig. 2)\n\n"+quote('fig2ab-pupil-area-stable')+"\n\n"+quote('fig2c-pupil-position-stable'))
C("""
area = sp.mat("F2/Fig2B_C_Data.mat")["areas"]
a, b = area[:, 0], area[:, 4]
print(f"{len(area)} rows (sessions). Paper: 0.03 +/- 0.17% and 0.04 +/- 0.07%, p = 0.10")
print(f"trial 1 {a.mean():.3f} (SD {a.std(ddof=1):.2f}), trial 5 {b.mean():.3f} (SD {b.std(ddof=1):.2f}), change {b.mean() - a.mean():.3f}")
print(f"signed-rank p = {stats.wilcoxon(a, b).pvalue:.3f}; rank-sum p = {stats.ranksums(a, b).pvalue:.3f}")
tr = np.nanmean(sp.mat("F2/Fig2aData.mat")["areaTraces"], axis=1)
print(f"variant, mean of the traces of Fig. 2a over -0.53 to 0 s: trial 1 {np.nanmean(tr[0]):.3f}, trial 5 {np.nanmean(tr[4]):.3f}, "
      f"signed-rank p = {stats.wilcoxon(tr[0], tr[4], nan_policy='omit').pvalue:.3f}")
""", "claim:fig2ab-pupil-area-stable")
C("""
pos = sp.mat("F2/Fig2B_C_Data.mat")["xPositions"]
a, b = pos[:, 0], pos[:, 4]
print(f"{len(pos)} rows (sessions). Paper: 1.6 +/- 3.6 and 0.14 +/- 2.4 degrees, p = 0.02")
print(f"trial 1 {a.mean():.3f} (SD {a.std(ddof=1):.1f}), trial 5 {b.mean():.3f} (SD {b.std(ddof=1):.1f}), change {b.mean() - a.mean():.2f} degrees")
print(f"signed-rank p = {stats.wilcoxon(a, b).pvalue:.3f}; rank-sum p = {stats.ranksums(a, b).pvalue:.3f}")
print(f"absolute change per session: median {np.median(np.abs(b - a)):.1f}, largest {np.abs(b - a).max():.1f}; sessions above 2 degrees {(np.abs(b - a) > 2).sum()}")
""", "claim:fig2c-pupil-position-stable")
M("""
**Result: fig2ab-pupil-area-stable is reproduced.** The means on trials 1 and 5 are the printed 0.03 and 0.04, and
the signed-rank test finds no change (p = 0.32). The printed p = 0.10 is that of an unpaired rank-sum test (0.096).
""")
M("@@R2C@@")

M("## Noise correlations (Fig. 5)\n\n"+quote('text-noise-correlations-reduced')+"""

The file holds finished cross-correlation curves at lags of 25 ms, so the 25 ms bin is the one used and the
smoothing cannot be varied. Rows are more numerous than pairs and carry no pair identifier, so the test is over
rows. The peak is the value at zero lag; the maximum of each row is the second reading.""")
C("""
nc = sp.mat("F5/Fig5_Data.mat")
finite = {k: v[np.isfinite(v).all(axis=1)] for k, v in nc.items()}
print("Rows dropped for NaN:", {k: len(nc[k]) - len(v) for k, v in finite.items()})
def noise(kinds, printed):
    o, i = (np.vstack([finite[f"{k}_{side}"] for k in kinds]) for side in ("out", "in"))
    print("Paper:", printed)
    for how, f in (("zero lag", lambda x: x[:, 18]), ("maximum of each row", lambda x: x.max(axis=1))):
        a, b = f(o), f(i)
        print(f"{how}: outside {a.mean():.4f} +/- {a.std(ddof=1) / len(a)**0.5:.4f} (n = {len(a)}), inside {b.mean():.4f} +/- "
              f"{b.std(ddof=1) / len(b)**0.5:.4f} (n = {len(b)}), rank-sum p = {stats.ranksums(a, b).pvalue:.3g}; medians {np.median(a):.4f}, {np.median(b):.4f}")
noise(("RS", "FS", "FSRS"), "outside 0.021 +/- 0.001, inside 0.017 +/- 0.001, p < 0.01")
""", "claim:text-noise-correlations-reduced")
C("""
noise(("RS",), "outside 0.0143 +/- 0.001, inside 0.0137 +/- 0.001, p = 0.98")
""", "claim:fig5a-noise-correlation-rs-rs")
C("""
noise(("FS",), "outside 0.029 +/- 0.004, inside 0.020 +/- 0.003, p = 0.23")
""", "claim:fig5b-noise-correlation-fs-fs")
C("""
noise(("FSRS",), "outside 0.029 +/- 0.002, inside 0.022 +/- 0.001, p < 0.001")
""", "claim:fig5c-noise-correlation-fs-rs")
M("""
**Result: text-noise-correlations-reduced is reproduced.** Pooled, the correlation at zero lag is 0.0212 outside and
0.0173 inside (p = 0.005 over rows).
""")
M(quote('fig5a-noise-correlation-rs-rs')+"\n\n**Result: fig5a-noise-correlation-rs-rs is reproduced.** The means are 0.0143 and 0.0137 and p = 0.98, as printed.")
M(quote('fig5b-noise-correlation-fs-fs')+"\n\n**Result: fig5b-noise-correlation-fs-fs is reproduced.** The means are 0.029 and 0.020 and p = 0.23, as printed.")
M(quote('fig5c-noise-correlation-fs-rs')+"""

**Result: fig5c-noise-correlation-fs-rs is reproduced.** The means are 0.0288 and 0.0219, p = 1.8e-4. The p-values
and the s.e.m. the paper prints for Fig. 5 are those over rows, of which there are 38 to 66 per pair, so its
n is not the number of pairs it states. A test over pairs cannot be run on the file.
""")

M("## Low-frequency power (Fig. 6)\n\n"+quote('fig6b-l4-low-frequency-power')+"\n\n"+quote('fig6b-l56-low-frequency-power')+"\n\n"+quote('text-l23-low-frequency-power')+"""

The file holds one integrated power per session, named early and late, so the stretch of LFP and the segment
length were fixed before the deposit and cannot be varied.""")
C("""
power = sp.mat("F6/earlyLate_LFPPower.mat")
def mi_table(layer, printed):
    e, l = power[f"{layer}_Early"].ravel(), power[f"{layer}_Late"].ravel()
    mi = (l - e) / (l + e)
    print(f"{layer}: n = {len(mi)} sessions; mean MI {mi.mean():.3f} +/- {mi.std(ddof=1) / len(mi)**0.5:.3f}, median {np.median(mi):.3f}; paper {printed}")
    print(f"  signed-rank against 0: two-sided p = {stats.wilcoxon(mi).pvalue:.4f}, one-sided (below 0) p = {stats.wilcoxon(mi, alternative='less').pvalue:.4f}")
    up = int((mi > 0).sum())
    print(f"  sign test, {len(mi) - up} of {len(mi)} below 0: two-sided p = {stats.binomtest(up, len(mi)).pvalue:.4f}, "
          f"one-sided (below 0) p = {stats.binomtest(up, len(mi), alternative='less').pvalue:.4f}")
    print("  MI per session:", np.sort(mi).round(2).tolist())
mi_table("L4", "-0.07 +/- 0.06, p < 0.05, signed-rank")
""", "claim:fig6b-l4-low-frequency-power")
C("""
mi_table("L56", "-0.12 +/- 0.05, p < 0.05, signed-rank")
""", "claim:fig6b-l56-low-frequency-power")
C("""
mi_table("L23", "-0.09 +/- 0.09, p = 0.70, signed-rank")
print("Tests named in plot_Figure6.m:", sorted({l.strip() for l in sp.script("F6/plot_Figure6.m").splitlines() if "test" in l}))
""", "claim:text-l23-low-frequency-power")
M("""
**Result: fig6b-l4-low-frequency-power is not reproduced.** The mean MI is the printed -0.07 +/- 0.06, but the paper's
signed-rank test, two-sided as the claims file sets it, does not find it below zero (p = 0.080, n = 19).
Other tests do: the same test one-sided (p = 0.040) and the sign test (15 of 19 sessions below zero,
two-sided p = 0.019). The effect is there in size; whether it is significant depends on the test.
""")
M("""
**Result: fig6b-l56-low-frequency-power is reproduced.** The mean MI is -0.12 +/- 0.05 and the signed-rank test gives
p = 0.0066 (n = 18).
""")
M("""
**Result: text-l23-low-frequency-power is reproduced.** The mean MI is -0.09 +/- 0.09 with p = 0.52 (n = 15). The
printed p = 0.70 is not that of a signed-rank test on these values; it equals the one-sided sign test (0.696),
the test named in a comment of the deposited script.
""")

M("## Gamma power\n\n"+quote('text-gamma-not-modulated-across-trials')+"\n\n"+quote('text-gamma-larger-inside-rf')+"""

The claims file blocks these claims if the deposited code does not fix the band, and no script computes gamma
power. The L4 grating traces are in the file, so five common bands are shown, over 0 to 0.35 s, without
deciding an outcome.""")
C("""
assert "gamma" not in code.lower() and "pwelch" not in code.lower()
seg = (sp.T_LFP >= 0) & (sp.T_LFP <= 0.35)
def per_session(name, band, trials):
    return np.array([np.nan if not np.isfinite(a[:, trials, 0]).any() else
                     np.mean([sp.band_power(x[seg], *band) for x in a[:, trials].reshape(-1, a.shape[2]) if np.isfinite(x[0])]) for a in sp.lfp(name)])
rows = []
for band in ((30, 80), (30, 100), (20, 100), (50, 70), (40, 90)):
    one, five = per_session("In_Grating", band, [0]), per_session("In_Grating", band, [4])
    inside, outside = (10 * np.log10(per_session(n, band, list(range(25)))) for n in ("In_Grating", "Out_Grating"))
    k = np.isfinite(one) & np.isfinite(five)
    g = np.isfinite(inside) & np.isfinite(outside)
    rows.append({"band_Hz": band, "MI trial 5 v 1": ((five - one) / (five + one))[k].mean(), "p trial 1 v 5": stats.wilcoxon(one[k], five[k]).pvalue,
                 "inside_dB": inside[g].mean(), "outside_dB": outside[g].mean(), "p inside v outside": stats.wilcoxon(inside[g], outside[g]).pvalue})
gamma = pd.DataFrame(rows)
print("Paper: 24.6 dB inside, 24.0 dB outside, p < 0.05; no change over trials")
print(gamma.to_string(**fmt))
""", "claim:text-gamma-not-modulated-across-trials", "claim:text-gamma-larger-inside-rf")
M("@@RGAMMA@@")

M("## Time course of the LFP response\n\n"+quote('text-lfp-same-time-constant')+"""

This claim depends on the reaction time claim, which is blocked because no reaction times are in the files, so it
is blocked too (protocol, Author, step 1.5). The fits its criterion describes are shown without deciding an
outcome: the exponential of Fig. 1e, with and without an offset, on trial positions 1 to 11.""")
C("""
pos11 = np.arange(1, 12)
forms = {"offset": (lambda n, a, b, tau: a - b * np.exp(-n / tau), 3), "no offset": (lambda n, a, tau: a * (1 - np.exp(-n / tau)), 2)}
for name in ("In_Grating", "In_Bar"):
    for label, measure in sp.MEASURES.items():
        y = np.array([np.nanmean(measure(sp.session_means(name, (k,)))) for k in range(11)])
        print(name, label, y.round(0).tolist())
        for form, (f, n) in forms.items():
            try:
                p, cov = curve_fit(f, pos11, y, (y[-4:].mean(), 50, 4)[:1] + ((50, 4) if n == 3 else (3,)), maxfev=20000)
                r2 = 1 - ((y - f(pos11, *p))**2).sum() / ((y - y.mean())**2).sum()
                print(f"    {form}: tau = {p[-1]:.3g} trials (standard error {cov[-1, -1]**0.5:.2g}), R2 = {r2:.2f}")
            except RuntimeError:
                print(f"    {form}: did not converge")
""", "claim:text-lfp-same-time-constant")
M("@@RTAU@@")

M("## Membrane potential (Fig. 7c and 7d)\n\n"+quote('fig7c-vm-depolarization')+"""

`vm_components` is a port of the deposited script Fig7.m. The tonic part is the inside minus outside difference
from 5 to 75 ms after probe onset. The transient is the maximum of the difference from 100 to 200 ms, minus its
mean over the first 20 ms of that window, not the mean over 0.1 to 0.2 s that the legend suggests. Each value comes from
leaving out one of 12 rows, of which row 1 and row 7 are empty.""")
C("""
rows_in, rows_out = sp.vm_rows("inRF"), sp.vm_rows("outRF")
c = sp.vm_components(rows_in, rows_out)
diff = np.nanmean(rows_in, axis=0) - np.nanmean(rows_out, axis=0)
tonic, win = diff[4:75], diff[99:200]
print(f"tonic, script: {c['tonic'].mean():.2f} +/- {c['tonic'].std(ddof=1):.2f} mV (paper 4.9 +/- 0.4)")
print(f"transient, script (maximum): {c['transient']:.2f} +/- {c['transient_sd']:.2f} mV (paper 2.2 +/- 0.3)")
print(f"transient, mean over 0.1 to 0.2 s minus the tonic part: {win.mean() - tonic.mean():.2f} mV")
print(f"tonic, whole response (0 to 0.4 s): {diff.mean():.2f} mV")
up = c["transient_max"] - c["tonic"]
print(f"tests: sign test over the script's 12 values, tonic p = {stats.binomtest(int((c['tonic'] > 0).sum()), 12).pvalue:.2g}, transient p = {stats.binomtest(int((up > 0).sum()), 12).pvalue:.2g}")
print(f"       signed-rank over time points of the mean response, tonic p = {stats.wilcoxon(tonic).pvalue:.2g}, transient p = {stats.wilcoxon(win - tonic.mean()).pvalue:.2g}")
print("\\nThe script's transient formula in other windows of the same traces (maximum minus mean of first 20 ms), and with the sign turned:")
for start in (4, 99, 199, 299):
    w = diff[start:start + 101]
    print(f"  {start + 1} to {start + 101} ms: maximum {w.max() - w[:20].mean():.2f} mV, minimum {w.min() - w[:20].mean():.2f} mV")
print("\\nPer neuron slot (mean of black and white probes):")
for s in range(6):
    i, o = (np.nanmean(r[[s, s + 6]], axis=0) for r in (rows_in, rows_out))
    part = lambda v: v[99:200].mean() - v[4:75].mean()
    print(f"  slot {s + 1}: tonic inside {i[4:75].mean():.1f}, outside {o[4:75].mean():.1f}, difference {i[4:75].mean() - o[4:75].mean():.1f}; "
          f"0.1 to 0.2 s above tonic, inside {part(i):.2f}, outside {part(o):.2f}, difference {part(i) - part(o):.2f} mV")
""", "claim:fig7c-vm-depolarization")
C("""
fig, ax = plt.subplots(figsize=(6, 3.4), layout="constrained")
for r, color, label in ((rows_in, BLUE, "detect inside RF"), (rows_out, INK, "detect outside RF")):
    m = np.nanmean(r, axis=0)
    ax.plot(np.arange(401) / 1000, m, color=color)
    ax.annotate(label, (0.4, m[-1]), xytext=(4, 0), textcoords="offset points", va="center", color="#191919", fontsize=9, annotation_clip=False)
    print(f"{label}: {np.isfinite(r).all(axis=1).sum()} rows with data, mean trace {m.min():.1f} to {m.max():.1f} mV")
ax.axvspan(0.1, 0.2, color="#e8e8e8", zorder=0)
ax.set(xlabel="time from probe onset (s); shaded, 0.1 to 0.2 s", ylabel="mean Vm (mV)", ylim=(-70, -58))
plt.show()
""")
M("""
**Result: fig7c-vm-depolarization is reproduced, on an assumption.** The authors' script gives a tonic difference of
4.94 +/- 0.36 mV and a transient of 2.33 +/- 0.34 mV, both within tolerance, with p < 0.001 (sign test over its
leave-one-out values, signed-rank test over time points). The assumption is that the script's transient, a
maximum, is the paper's measure. The mean over 0.1 to 0.2 s above the tonic part is 0.50 mV. The evidence behind the numbers
is thin: only three neurons have data outside the RF, against five inside; the tonic difference in those three is
12.8, 3.4 and 0.5 mV; the transient is larger inside in one of the three; and the same maximum taken from 0.3 to
0.4 s is 2.65 mV, larger than that of the response window.
""")
M(quote('fig7d-vm-transient-percent'))
C("""
i, o = c["peak_in"], c["peak_out"]
pct = 100 * (i - o) / o
print("Paper: +108 +/- 20%, p < 0.001; bars of Fig. 7d about 0.8 and 1.6 mV")
print(f"peak above the value at 0.1 s, 0.1 to 0.15 s (script): outside {o.mean():.2f}, inside {i.mean():.2f} mV, increase {pct.mean():.0f} +/- {pct.std(ddof=1) / 12**0.5:.0f}%, "
      f"signed-rank over the script's 12 values p = {stats.wilcoxon(i, o).pvalue:.2g}")
mi_, mo_ = np.nanmean(rows_in, axis=0), np.nanmean(rows_out, axis=0)
for label, b in (("value at 0.1 s", slice(99, 100)), ("mean 5 to 75 ms", slice(4, 75)), ("mean 0 to 50 ms", slice(0, 50))):
    a_, b_ = mi_[99:200] - mi_[b].mean(), mo_[99:200] - mo_[b].mean()
    print(f"mean 0.1 to 0.2 s above {label}: outside {b_.mean():.2f}, inside {a_.mean():.2f} mV, increase {100 * (a_.mean() / b_.mean() - 1):.0f}%, "
          f"signed-rank over time points p = {stats.wilcoxon(a_, b_).pvalue:.2g}; peak: outside {b_.max():.2f}, inside {a_.max():.2f}, increase {100 * (a_.max() / b_.max() - 1):.0f}%")
""", "claim:fig7d-vm-transient-percent")
M("@@R7DPCT@@")
M(quote('fig7d-vm-sd-increases'))
C("""
vm = sp.mat("F7/VmData.mat")
sd_in, sd_out = vm["inRF"][0, 0]["VmSD_in"].ravel(), vm["outRF"][0, 0]["VmSD_out"].ravel()
for label, x in (("inside", sd_in), ("outside", sd_out)):
    print(f"{label}: n = {len(x)}, mean {x.mean():.2f} +/- {x.std(ddof=1) / len(x)**0.5:.2f} mV, median {np.median(x):.2f}, range {x.min():.2f} to {x.max():.2f}")
print("Paper, text: 2.5 +/- 0.1 inside, 2.1 +/- 0.1 outside, p = 0.01 signed-rank; legend of Fig. 7d: +23 +/- 1.1%")
print(f"increase {100 * (sd_in.mean() / sd_out.mean() - 1):.1f}%; rank-sum two-sided p = {stats.ranksums(sd_in, sd_out).pvalue:.4f}, "
      f"one-sided as in Fig7.m p = {stats.mannwhitneyu(sd_in, sd_out, alternative='greater').pvalue:.4f}")
""", "claim:fig7d-vm-sd-increases")
M("""
**Result: fig7d-vm-sd-increases is partially reproduced, on an assumption.** The SD is larger inside the RF, but the values
(2.30 and 1.82 mV) are below the printed 2.5 and 2.1, and the increase is 26%, outside 23 +/- 1.1%. The
paper's signed-rank test cannot be run on 103 and 150 unpaired values; the rank-sum test of the deposited
script, assumed in its place, gives p = 0.005 two-sided.
""")

n={}
for o in out.values(): n[o['outcome']]=n.get(o['outcome'],0)+1
summ='\n'.join(f"| {k} | {label(k)} |" for k in claims)
M(f"""
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

| Claim | Outcome |
|---|---|
{summ}

How the analysis differs from the paper's:

- It starts from processed arrays. Spike sorting, layer assignment, probe selection, noise correlation and
  power spectra were done before the deposit and could not be checked.
- The LFP has 19 sessions with data, not 21, and three pairs of them share their trials.
- The LFP response window, the sample of the spike tests and the sample of the behavioural and membrane
  potential tests are not in the paper. The choices made are stated in each section and the outcomes that rest
  on them are marked.

What was found about the dataset:

- It holds data for parts of Figures 1 to 7. Nothing for Fig. 1b to 1e, 6a, 7a and 7b, or any supplementary
  figure, is in it, although its description says it replicates each main figure.
- The behavioural counts do not give Fig. 1f, even with the authors' own script.
- Rows of the spike, noise correlation, pupil quartile and membrane potential arrays are not identified, and
  those of the spike profiles are not neurons.
- Two of the five neurons of Fig. 7c have no data for detection outside the RF.
- Units and time bases are only in the plotting scripts, and the pupil area looks like a fraction, not a percent.

What was found about the paper: several printed statistics come from a test or a measure other than the one
named (the L2/3 power p-value, the pupil area p-value, the transient depolarization), and several tests in the
deposited code run on leave-one-out averages, which are not independent samples.
""")
texts=yaml.safe_load(open(sys.argv[2] if len(sys.argv)>2 else __import__('os').environ['TMPDIR']+'/w/texts.yaml'))
for c in cells:
    if c.source.startswith('@@'): c['source']=texts[c.source.strip('@')].strip()
nb=new_notebook(cells=cells); nb.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}}; nb.nbformat_minor=5
nbf.validate(nb); nbf.write(nb,'entries/speed-2020/reproduce_speed_2020.ipynb')
PYEOF
cat > $TMPDIR/w/texts.yaml <<'E'
R7DLFP: x
R7DMOD: x
R2C: x
RGAMMA: x
RTAU: x
R7DPCT: x
E
cat > $TMPDIR/w/dump.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
for c in nb.cells:
    if c.cell_type=='code':
        print('=====',c.metadata.get('tags'))
        for o in c.outputs: print(o.get('text') or o.get('evalue') or '[fig]')
E
cat > $TMPDIR/w/run.sh <<'E'
cd entries/speed-2020 && PYTHONDONTWRITEBYTECODE=1 $TMPDIR/v/bin/python -m jupyter nbconvert --to notebook --execute --allow-errors reproduce_speed_2020.ipynb --output-dir $TMPDIR/w/ex 2>&1 | tail -3
E
uv pip install -q -p $TMPDIR/v ipykernel nbconvert jupyter-core; python3 -c "import nbformat,yaml" && python3 $TMPDIR/w/build.py x $TMPDIR/w/texts.yaml && time bash $TMPDIR/w/run.sh; $TMPDIR/v/bin/python $TMPDIR/w/dump.py $TMPDIR/w/ex/reproduce_speed_2020.ipynb
```

```
<persisted-output>
Output too large (43.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/03edbd5e-dd10-46cf-b65e-96ab8e2344b3/tool-results/bqqkikm9r.txt

Preview (first 2KB):
[NbConvertApp] Converting notebook reproduce_speed_2020.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 347509 bytes to /tmp/claude-1001/w/ex/reproduce_speed_2020.ipynb

real	0m20.272s
user	0m14.416s
sys	0m0.711s
===== []
figshare 12568577 version 1: 30 members, read in 5 s
      1027  Data_for_figshare/F1/behaviorData.mat
      3653  Data_for_figshare/F1/Fig1f.m
   6885451  Data_for_figshare/F1/Grating_Resps_LFP_L4.mat
      1380  Data_for_figshare/F1/plot_Grating_Resps.m
     28863  Data_for_figshare/F2/Fig2aData.mat
      6967  Data_for_figshare/F2/Fig2B_C_Data.mat
       403  Data_for_figshare/F2/plot_fig2A.m
[... 27 more lines not kept]
```

**Agent**

The notebook runs in 20 seconds. Reading every output against the drafted conclusions.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/03edbd5e-dd10-46cf-b65e-96ab8e2344b3/tool-results/bqqkikm9r.txt",
 "offset": 50,
 "limit": 260,
 "allow_large": true
}
```

```
50	    In_Bar_Resps: 21 sessions x 25 trial positions
51	    Out_Bar_Resps: 21 sessions x 25 trial positions
52	F3/FS_RespProfs_Norm.mat
53	    ie: (44, 19) range 0 to 0.1044, NaN 0
54	    il: (51, 19) range 0 to 0.1441, NaN 0
55	    im1: (48, 19) range 0 to 0.1115, NaN 0
56	    im2: (50, 19) range 0 to 0.136, NaN 0
57	    oe: (46, 19) range 0 to 0.1115, NaN 0
58	    ol: (49, 19) range 0 to 0.1238, NaN 0
59	    om1: (48, 19) range 0 to 0.1301, NaN 0
60	    om2: (48, 19) range 0 to 0.1309, NaN 0
61	F3/RS_RespProfs_Norm.mat
62	    ie: (52, 19) range 0 to 0.06139, NaN 0
63	    il: (60, 19) range 0 to 0.07154, NaN 0
64	    im1: (57, 19) range 0 to 0.06494, NaN 0
65	    im2: (59, 19) range 0 to 0.07042, NaN 0
66	    oe: (55, 19) range 0 to 0.06261, NaN 0
67	    ol: (58, 19) range 0 to 0.06053, NaN 0
68	    om1: (57, 19) range 0 to 0.06112, NaN 0
69	    om2: (57, 19) range 0 to 0.05747, NaN 0
[... 240 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/03edbd5e-dd10-46cf-b65e-96ab8e2344b3/tool-results/bqqkikm9r.txt",
 "offset": 310,
 "limit": 500,
 "allow_large": true
}
```

```
310	Peak per session, trials 1 to 3: [218.0, 383.0, 253.0, 95.0, 154.0, 451.0, 174.0, 87.0, 216.0, nan, nan, 77.0, 88.0, 150.0, 190.0, 445.0, 593.0, 222.0, 118.0, 102.0, 319.0]
311	Peak per session, trials 4 to 6: [309.0, 568.0, 360.0, 89.0, 185.0, 466.0, 461.0, 132.0, 256.0, nan, nan, 143.0, 23.0, 75.0, 314.0, 304.0, 181.0, 116.0, 170.0, 43.0, 952.0]
312	
313	===== []
314	Grating, detect inside RF, trials 1 to 3: trace range -121 to 138 uV, trough before 0.15 s -121 uV
315	Grating, detect inside RF, trials 4 to 6: trace range -194 to 146 uV, trough before 0.15 s -194 uV
316	Probe, detect inside RF, trials 1 to 3: trace range -23 to 78 uV, trough before 0.15 s -20 uV
317	Probe, detect inside RF, trials 4 to 6: trace range -118 to 24 uV, trough before 0.15 s -118 uV
318	Probe, detect outside RF, trials 1 to 3: trace range -86 to 27 uV, trough before 0.15 s -62 uV
319	Probe, detect outside RF, trials 4 to 6: trace range -83 to 27 uV, trough before 0.15 s -83 uV
320	
321	[fig]
322	===== ['claim:fig3b-lfp-probe-response-inside-rf']
323	Paper: +79 +/- 38%, rank-sum p < 0.05
324	            unit           measure  n  before_uV  after_uV  change_of_mean_%  mean_of_changes_%  change_of_average_trace_%  trace_before  trace_after  n_larger  p_sign  p_signedrank  p_ranksum
325	        sessions     peak 0-0.15 s 18        135       173              28.7               -114                        329          20.4         87.7        10   0.815         0.325      0.129
326	        sessions mean 0.075-0.15 s 18       7.26      64.3               785              -39.4                        785          7.26         64.3        13  0.0963        0.0987      0.255
327	one of each pair     peak 0-0.15 s 16        135       176              30.3               -105                        255          25.4         89.9         9   0.804         0.375      0.105
328	one of each pair mean 0.075-0.15 s 16        8.2      61.3               647              -34.1                        647
[... 252 more lines not kept]
```

**Agent**

Two corrections to my drafts (d' is 1.87, and n differs by one between the two probe averages). There's also a single grating trace reaching -23 mV that I need to locate before finalising.

**Agent calls Bash**

```bash
cd entries/speed-2020 && PYTHONDONTWRITEBYTECODE=1 $TMPDIR/v/bin/python - <<'E'
import speed2020 as sp,numpy as np,warnings; warnings.filterwarnings('ignore')
for n in ("In_Grating","Out_Grating","In_Bar","Out_Bar"):
    for j,a in enumerate(sp.lfp(n)):
        m=np.nanmax(np.abs(a),axis=2)
        for b,k in np.argwhere(m>3000): print(n,'session',j+1,'block',b+1,'trial',k+1,m[b,k], 'next largest',np.sort(m[np.isfinite(m)])[-3:])
a=[x.copy() for x in sp.lfp("In_Grating")]
E
```

```
In_Grating session 17 block 2 trial 1 11340.274310385414 next largest [ 1085.8436198   1231.03572259 11340.27431039]
In_Grating session 21 block 1 trial 5 23124.157932866143 next largest [ 4205.12494313  4975.77532795 23124.15793287]
In_Grating session 21 block 2 trial 11 4975.775327952955 next largest [ 4205.12494313  4975.77532795 23124.15793287]
In_Grating session 21 block 7 trial 8 4205.124943125257 next largest [ 4205.12494313  4975.77532795 23124.15793287]
In_Bar session 21 block 1 trial 19 6836.5724848893215 next largest [ 911.82959711 1149.10639444 6836.57248489]
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/build.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r('''C("""
# The behaviour file does not give''','''C("""
# A few single trials are artefact-sized, and two of them fall on trials 1 and 5 of the detected gratings.
import numpy as np, speed2020 as sp
for name in ("In_Grating", "Out_Grating", "In_Bar", "Out_Bar"):
    size = [np.nanmax(np.abs(a), axis=2) for a in sp.lfp(name)]
    every = np.concatenate([m[np.isfinite(m)] for m in size])
    print(f"{name}: {len(every)} traces, largest absolute value of a trace: median {np.median(every):.0f}, 99th percentile {np.percentile(every, 99):.0f} uV; above 3000:",
          [(f"session {j + 1}", f"block {b + 1}", f"trial {k + 1}", round(float(m[b, k]))) for j, m in enumerate(size) for b, k in np.argwhere(m > 3000)])
""", "finding-lfp-outliers")
C("""
# The behaviour file does not give''')
r('''print("Peak per session, trials 1 to 3:"''','''def without_large(name, trials, limit=3000):
    kept = [np.where((np.nanmax(np.abs(a), axis=2) > limit)[:, :, None], np.nan, a) for a in sp.lfp(name)]
    return np.array([np.nanmean(a[:, list(trials)].reshape(-1, a.shape[2]), axis=0) for a in kept])
print("Without the traces above 3000 uV (cell finding-lfp-outliers):")
print(pd.DataFrame([{"measure": k, **sp.compare(without_large("In_Grating", sp.FIRST), without_large("In_Grating", sp.SECOND), m)}
                    for k, m in sp.MEASURES.items()]).to_string(**fmt))
print("Peak per session, trials 1 to 3:"''')
r("1.88 on trials 4 to 6. Under","1.87 on trials 4 to 6. Under")
r("""p = 0.16.
\""")""","""p = 0.16 when rates of 0 are left out and p = 0.042 when they are moved by half a trial.
\""")""")
r("the effect (trough -20 uV on trials 1 to 3, -118 uV on trials 4 to 6 over 18 sessions)","the effect (trough -20 uV on trials 1 to 3, -88 uV on trials 4 to 6 in the 18 sessions with both)")
r("windows, most of them ending at 0.10 s,","windows, six of them ending at 0.10 s,")
r("print(c, [round(sp.spike_rates(c, w)[k].mean(), 3)","print(c, [round(float(sp.spike_rates(c, w)[k].mean()), 3)")
r("{k: round(v.mean(), 1) for k, v in r.items()}","{k: round(float(v.mean()), 1) for k, v in r.items()}")
r("- Two of the five neurons","- Three grating traces reach 4 to 23 mV, against a median near 0.5 mV; the two largest are on trials 1 and 5.\n- Two of the five neurons") if False else None
open(p,'w').write(s)
E
python3 $TMPDIR/w/build.py x $TMPDIR/w/texts.yaml && bash $TMPDIR/w/run.sh >/dev/null; $TMPDIR/v/bin/python $TMPDIR/w/dump.py $TMPDIR/w/ex/reproduce_speed_2020.ipynb > $TMPDIR/w/d.txt; grep -A6 "finding-lfp-outliers'" $TMPDIR/w/d.txt; grep -A5 "Without the traces" $TMPDIR/w/d.txt
$TMPDIR/v/bin/python - <<'E'
import nbformat,base64,os
nb=nbformat.read(os.environ['TMPDIR']+'/w/ex/reproduce_speed_2020.ipynb',4);i=0
for c in nb.cells:
    for o in c.get('outputs',[]):
        d=o.get('data',{}).get('image/png')
        if d: open(os.environ['TMPDIR']+f'/w/fig{i}.png','wb').write(base64.b64decode(d)); i+=1
E
tail -5 $TMPDIR/w/build.py | head -3; git status --short
```

```
===== ['finding-lfp-outliers']
In_Grating: 1512 traces, largest absolute value of a trace: median 732, 99th percentile 1761 uV; above 3000: [('session 17', 'block 2', 'trial 1', 11340), ('session 21', 'block 1', 'trial 5', 23124), ('session 21', 'block 2', 'trial 11', 4976), ('session 21', 'block 7', 'trial 8', 4205)]
Out_Grating: 665 traces, largest absolute value of a trace: median 628, 99th percentile 1845 uV; above 3000: []
In_Bar: 307 traces, largest absolute value of a trace: median 367, 99th percentile 1422 uV; above 3000: [('session 21', 'block 1', 'trial 19', 6837)]
Out_Bar: 336 traces, largest absolute value of a trace: median 352, 99th percentile 1335 uV; above 3000: []

===== ['finding-behaviour']
Without the traces above 3000 uV (cell finding-lfp-outliers):

          measure  n  before_uV  after_uV  change_of_mean_%  mean_of_changes_%  change_of_average_trace_%  trace_before  trace_after  n_larger  p_sign  p_signedrank  p_ranksum
    peak 0-0.15 s 19        201       235                17               24.2                       59.1           107          170        12   0.359         0.241       0.53
mean 0.075-0.15 s 19      -21.5      34.3              -260               -119                       -260         -21.5         34.3        14  0.0636        0.0663      0.215

texts=yaml.safe_load(open(sys.argv[2] if len(sys.argv)>2 else __import__('os').environ['TMPDIR']+'/w/texts.yaml'))
for c in cells:
    if c.source.startswith('@@'): c['source']=texts[c.source.strip('@')].strip()
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/texts.yaml <<'E'
R7DLFP: |
  **Result: fig7d-lfp-inside-vs-outside is not reproduced, on an assumption.** On trials 4 to 6 the response is
  larger inside in direction, but not significantly: peak from 0 to 0.15 s, 166 uV outside and 205 inside
  (signed-rank p = 0.17, 12 of 19 sessions); mean from 0.075 to 0.15 s, 49 and 82 uV (p = 0.10). Neither pair is
  within the paper's 80 +/- 20 and 150 +/- 30 uV. The outcome rests on the assumed peak window: in 3 of 49
  windows both values are within tolerance with p < 0.05.
R7DMOD: |
  **Result: fig7d-lfp-modulated-more-than-spiking is partially reproduced, on an assumption.** With the mean from 0.075
  to 0.15 s, the measure the paper uses for probes, the order holds (LFP 66%, FS 27%, RS 11%) and the
  Kruskal-Wallis test has p = 3.5e-13, but LFP, FS and RS are all outside tolerance. The test does not support the
  statement about the LFP: FS against RS alone gives p = 4e-18, and LFP against FS p = 0.97. With the peak the
  LFP change over the mean response outside is 24%, below FS. The assumptions are the measure and the sample.
R2C: |
  **Result: fig2c-pupil-position-stable is reproduced.** The mean position is 1.58 degrees on trial 1 and 0.14 on
  trial 5, a change of 1.44 degrees, with the printed p (0.021). The claim is about the mean: single
  sessions move by a median of 2.7 degrees, and 13 of 22 by more than 2.
RGAMMA: |
  **Result: both gamma claims are blocked (methods underspecified).** The paper gives no band and the scripts have none.
  For information, no band shown changes from trial 1 to trial 5 in L4 (p from 0.49), and inside is not
  significantly larger than outside in any: it is lower in four of the five bands, with p = 0.032 in two of them.
  The levels are 28 to 38 dB, not 24, so the paper's band, segment or scale differs.
RTAU: |
  **Result: text-lfp-same-time-constant is blocked (data missing).** For information, the fits do not determine a time
  constant: for gratings they fail or give R2 of 0.11 or less, and for probes they give 1.2 to 3.4 trials with R2
  of 0.33 to 0.46. None is within 4.5 +/- 0.5 trials.
R7DPCT: |
  **Result: fig7d-vm-transient-percent is reproduced, on an assumption.** The authors' script gives +108 +/- 20%, from 0.82
  to 1.62 mV, with p < 0.001 over its 12 leave-one-out values. The assumption is its measure, the largest value from 0.1 to
  0.15 s above the single sample at 0.1 s. The size depends on that choice: other baselines and the whole
  0.1 to 0.2 s window give 7 to 37% for the peak and 73% or more for the mean, all larger inside. Two of the five neurons have no
  data outside the RF.
E
cat > entries/speed-2020/entry.yaml <<'E'
schema_version: 1
name: speed-2020
type: reproduction
title: Spatial attention in mouse visual cortex (Speed et al. 2020)
description: Tests the findings of Speed, Del Rosario, Mikail and Haider (2020) on figshare 12568577,
  which holds processed arrays and plotting scripts for parts of the main figures. It covers
  behaviour within a block, layer 4 LFP responses to gratings and probes, spike responses of fast and
  regular spiking neurons, pupil measures, noise correlations, low-frequency power and membrane
  potential. Contrast, reaction time, inactivation, blank trial and out of task data are not in the
  dataset.
license: Apache-2.0
notebooks:
- path: reproduce_speed_2020.ipynb
  title: Reproducing Speed et al. (2020) from FIGSHARE:12568577
  runtime_minutes: 1
helpers:
- speed2020.py
related:
- id: figshare:12568577/1
  relation: uses_data
- id: doi:10.1038/s41467-020-14355-4
  relation: reproduces
E
cat > $TMPDIR/w/rec.py <<'PY'
import yaml
NB='reproduce_speed_2020.ipynb'
claims=[c['id'] for c in yaml.safe_load(open('claims/speed-2020.yaml'))['claims']]
O={}
def T(k,o,notes,dev=None,meas=None,assumed=False):
    d={'claim':k,'outcome':o,'notebook':NB,'output':'claim:'+k,'notes':notes}
    if meas is not None: d['measured']=meas
    if dev: d['deviations']=dev
    if assumed: d['assumed']=True
    O[k]=d
def B(k,why,notes,shown=False):
    d={'claim':k,'outcome':'blocked','blocked_by':why,'notes':notes}
    if shown: d.update(notebook=NB,output='claim:'+k)
    O[k]=d
R,P,N='reproduced','partially_reproduced','not_reproduced'
LFPN='19 sessions have LFP data where the paper has 21, and three pairs of them share their trials, so there are at most 16 separate sessions.'
WIN='Assumption. The paper gives no window for the early peak. It is taken as 0 to 0.15 s, the bound the paper gives for early activity ("prominent at short latency (<0.15 s)", Results, Enhancement of excitatory and inhibitory neuron responses; Fig. 3e legend). 49 other windows are shown.'
ROWS='Assumption. The sample of the rank-sum test is taken to be the rows of the deposited arrays, as in the deposited script plotSpike_Bar_Resps.m. These are 44 to 60 rows per array, not the 67 FS or 225 RS neurons, and look like averages over resampled populations, so the p-values depend on how many rows were made.'
BINS='The last of the 19 bins is 0 in every row, as in MATLAB histc, so value i is taken as the count from t(i) to t(i) + 25 ms. Bins one step earlier leave all means within tolerance.'
QROW=' Question for the authors. What is one row of FS_RespProfs_Norm and RS_RespProfs_Norm, and how was it normalised?'
QWIN=' Question for the authors. In which window, and by which measure, was the LFP response taken for the tests of Fig. 1j, 3b and 7d?'
BLK='The file has counts per trial position and mouse, with no blocks or sessions. The samples run are mice and the leave-one-mouse-out values of the deposited script Fig1f.m.'
DEN='The Methods take false alarms over blank trials, which the file does not count. Three readings of the denominators are run, that of Fig1f.m (all trials of the position), blanks as 20% of trials (Methods, Behavioral training), and the no lick count read as correct rejects.'
T('fig1f-hit-miss-false-alarm-rates',N,'With the deposited script the hit rate goes from 0.628 to 0.673 (+7.1%, p = 9e-16), the miss rate from 0.310 to 0.250 (-19.4%, p = 3e-15) and the false alarm rate from 0.061 to 0.077 (+25.3%, p = 0.003, where the paper has a fall and p = 0.4). Over the three denominators and two samples the hit rate rises by 3 to 9%, the miss rate falls by 16 to 20% and the false alarm rate rises by 25 to 40%. With mice as the sample no change is significant (p 0.06 to 0.21). The file holds 860 trials per position where the paper has 143 blocks, so it may not be the data of Fig. 1f.',[BLK,DEN],[7.1,-19.4,25.3])
T('fig1f-dprime-improves',N,"The deposited script gives a d' of 1.90 on trials 1 to 3 and 1.87 on trials 4 to 6 (p = 0.09). Over all readings of the denominators, samples and treatments of extreme rates the change is -0.64 to -0.03, never a rise. The nearest start, 1.11 with blanks as 20% of trials, goes to 1.04. By mouse, 5 of 15 rise. The file may not be the data of Fig. 1f.",[BLK,DEN],[1.90,1.87])
T('text-criterion-decreases',P,"The criterion falls from 0.62 to 0.49 (trials 1 to 3 against 4 to 6, p = 5e-8) and from 0.78 to 0.48 (trial 1 against 5, p = 3e-6), outside the tolerances around 0.37 and 0.22. With blanks as 20% of trials it goes from 0.38 to -0.12 (trial 1 against 5). It falls under every reading. With mice as the sample and the script's rates, p = 0.16 for trials 1 to 3 against 4 to 6 when rates of 0 are left out and 0.042 when they are moved by half a trial. Question for the authors. What is the sample of this test, and how were the rates defined?",[DEN,'Assumption. The leave-one-mouse-out values of the deposited script Fig1f.m stand for the sample the paper does not state. They are not independent, which makes the p-value small.'],[0.62,0.49],True)
T('fig1gj-l4-lfp-response-increases',N,'The peak from 0 to 0.15 s grows by 19% in the mean of sessions (228 to 271 uV) and by 61% in the average trace (121 to 194 uV); the paper has 72%. Sign test 12 of 19 sessions (p = 0.36) and 54 of 103 blocks (p = 0.69); with the mean from 0.075 to 0.15 s, 13 of 19 (p = 0.17). Trial 1 against 5, 11 of 19 (p = 0.65), average trace +175%. None of 49 peak windows gives p < 0.05. With one of each pair of sessions that share trials the average trace grows by 36%; without the four traces above 3000 uV by 59% (p = 0.36).',['The paper gives no window for the early peak. 0 to 0.15 s is used and 49 others are run; no reading changes the outcome.',LFPN,'Only the position among correct trials can be run, as the grating blocks have no gaps.'],[19.0])
T('fig3b-lfp-probe-response-inside-rf',N,'Peak from 0 to 0.15 s, 135 to 173 uV (+29%), rank-sum p = 0.13, 10 of 18 sessions; mean from 0.075 to 0.15 s, 7 to 64 uV (+785%), p = 0.25. In the average trace the trough goes from -20 to -88 uV. In 12 of 49 peak windows, six of them ending at 0.10 s, p is below 0.05 (lowest 0.027) with a change of 45 to 82%, and the claim would be reproduced.'+QWIN,[WIN,LFPN+' One more session has no data on trials 1 to 3 (n = 18).'],[28.7],True)
T('fig3b-lfp-probe-response-outside-rf',R,'Peak 161 to 148 uV (-8%), rank-sum p = 0.61; mean from 0.075 to 0.15 s, 43 to 36 uV (-16%), p = 0.83; n = 18 sessions. No peak window of 49 gives p < 0.05 (lowest 0.155).',['The peak window is not given by the paper; no window of 49 changes the outcome.',LFPN])
T('fig7d-lfp-inside-vs-outside',N,'Trials 4 to 6, 19 sessions. Peak from 0 to 0.15 s, 0.166 mV outside and 0.205 inside, signed-rank p = 0.17, larger inside in 12 of 19; mean from 0.075 to 0.15 s, 0.049 and 0.082 mV, p = 0.10. The average trace has troughs of 0.083 and 0.118 mV. In 17 of 49 peak windows p is below 0.05, and in 3 both values are within tolerance as well.'+QWIN,[WIN,LFPN],[0.166,0.205],True)
T('fig4-arousal-does-not-explain-enhancement',R,'Mean from 0.075 to 0.15 s, first quartile 20 uV, fourth 52 uV (rank-sum p = 0.39), trials 4 to 6 82 uV, though neither quartile differs significantly from trials 4 to 6 (p = 0.11 and 0.64). With the peak from 0 to 0.15 s the claim would not be reproduced, as the fourth quartile is larger than the first (317 against 224 uV, p = 0.032) and both are above trials 4 to 6 (205 uV). In the average traces the trough of the fourth quartile (136 uV) is deeper than that of trials 4 to 6 (118 uV). Question for the authors. How was the size of the response compared, and what is one row of pupilSplitLFP.mat?',['Assumption. The mean from 0.075 to 0.15 s is adopted over the peak, as the paper uses that window for probe responses (Supplementary Fig. 4c legend) and the minimum of a noisier trace is lower, while the quartile rows are noisier than the session averages.','The rows of a quartile (16 and 16) are the sample, as in the deposited script. They have no identifiers and are not sessions (the third quartile has 23), so quartiles formed per session cannot be told from pooled ones.',LFPN],None,True)
T('fig3c-fs-probe-response-inside-rf',R,'0 to 0.15 s, reading (a) trials 4 to 6 against 1 to 3, 3.10 to 4.36 spikes/s (+1.26, p = 6e-17); reading (b) inside against outside, 3.43 to 4.36 (+0.93, p = 7e-18). Over 0 to 0.3 s the increases are 1.56 and 1.40, the second within tolerance. In units of the combined SD of the rows the differences are 4.7 and 3.0.'+QROW,[ROWS,BINS],[1.26],True)
T('fig3d-rs-probe-response-inside-rf',R,'0 to 0.15 s, reading (a) 1.85 to 2.06 spikes/s (+0.22, p = 9e-20); reading (b) 1.86 to 2.06 (+0.21, p = 8e-21). Over 0 to 0.3 s, 0.18 and 0.25. In units of the combined SD of the rows the differences are 3.1 and 2.7.'+QROW,[ROWS,BINS],[0.219],True)
T('fig3cd-no-change-outside-rf',N,'With the sample of the FS claim, rates outside the RF fall from trials 1 to 3 to trials 4 to 6. FS 3.54 to 3.43 (-3.2%, p = 0.015) at 0 to 0.15 s and 3.24 to 2.97 (-8.3%, p = 1.4e-7) at 0.15 to 0.3 s; RS 1.88 to 1.86 (p = 0.17) and 1.87 to 1.81 (-3.0%, p = 4.3e-7). The deposited script runs the same test in its own window (0.175 to 0.35 s) and gives p = 0.022 and 1.5e-4. The falls are below one combined SD of the rows. If the rows are resampled averages the outcome is a property of the test, not evidence of a change.'+QROW,[ROWS,BINS],None,True)
T('fig3e-fs-early-and-late',R,'Early 3.43 outside and 4.36 inside (p = 7e-18), late 2.97 and 4.84 (p = 7e-18), all within 0.2 of the paper.'+QROW,[ROWS,BINS],[3.432,4.360,2.973,4.843],True)
T('fig3f-rs-early-and-late',R,'Early 1.858 outside (within tolerance by 0.002) and 2.064 inside (p = 8e-21), late 1.812 and 2.104 (p = 8e-21).'+QROW,[ROWS,BINS],[1.858,2.064,1.812,2.104],True)
T('fig3ef-late-greater-than-early',R,'Inside the RF on trials 4 to 6, FS 4.36 early and 4.84 late (p = 3e-16), RS 2.06 and 2.10 (p = 2.3e-4).'+QROW,[ROWS,BINS],None,True)
T('text-fs-enhanced-more-than-rs',P,'Early, against detect outside, FS 27.1% and RS 11.1%; over the block inside the RF, 40.9% and 11.8% (RS within tolerance, FS not). FS is above RS in every window and reading. The means of Fig. 3e as printed (4.4 over 3.3) give 33%, but the arrays give 27%.',[BINS],[27.1,11.1])
T('fig7d-lfp-modulated-more-than-spiking',P,'With the mean from 0.075 to 0.15 s, LFP 66%, FS 27.1%, RS 11.1%, Kruskal-Wallis p = 3.5e-13. All three are outside tolerance and the order holds. The test is carried by FS against RS (p = 4e-18 without the LFP); LFP against FS has p = 0.97 and the median LFP change is 27%. With the peak from 0 to 0.15 s the LFP change over the mean response outside is 24%, below FS, and the order fails.'+QWIN,['Assumption. The mean from 0.075 to 0.15 s is adopted for the LFP, as the paper uses it for probe responses (Supplementary Fig. 4c legend).',ROWS,"A session's LFP change is divided by the mean response outside over sessions, as single sessions have responses near zero (the per-session mean is 2673%). Both are shown.",LFPN],[66.4,27.1,11.1],True)
T('fig2ab-pupil-area-stable',R,'Trial 1 0.029, trial 5 0.042, signed-rank p = 0.32 over 22 sessions. The printed p = 0.10 is that of an unpaired rank-sum test (0.096). The change, 0.013, is below the 0.1 of the text if the values are percent; they look like fractions, which would make it 1.3%.',['The sample is the 22 rows of the file, one per session; the 426 blocks are not in it.'])
T('fig2c-pupil-position-stable',R,'Trial 1 1.585 degrees, trial 5 0.142, mean change 1.44 degrees, signed-rank p = 0.021 over 22 sessions. Single sessions change by a median of 2.7 degrees, 13 of 22 by more than 2.',['The sample is the 22 rows of the file, one per session; the 426 blocks are not in it.'],[1.585,0.142])
NCD=['The file holds finished cross-correlation curves at 25 ms lags, so the 1 ms bin and the width of the Gaussian cannot be varied.','The test is over the rows of the file, 38 to 66 per pair and without a pair identifier, not over pairs. The printed p-values and s.e.m. are those over rows.']
T('text-noise-correlations-reduced',R,'Zero lag, 0.0212 outside (n = 63721 rows) and 0.0173 inside (n = 96131), rank-sum p = 0.005. With the maximum of each row, 0.551 and 0.558. 52 rows with NaN are left out.',NCD,[0.0212,0.0173])
T('fig5a-noise-correlation-rs-rs',R,'Zero lag, 0.0143 outside and 0.0137 inside, p = 0.98. With the maximum of each row, 0.559 and 0.553, p = 1.5e-7; the printed values are those at zero lag.',NCD,[0.0143,0.0137])
T('fig5b-noise-correlation-fs-fs',R,'Zero lag, 0.0292 outside and 0.0203 inside, p = 0.23. With the maximum of each row, 0.553 and 0.586, p = 3e-14; the printed values are those at zero lag.',NCD,[0.0292,0.0203])
T('fig5c-noise-correlation-fs-rs',R,'Zero lag, 0.0288 outside and 0.0219 inside, p = 1.8e-4. With the maximum of each row, 0.541 and 0.561.',NCD,[0.0288,0.0219])
PW=['The file holds one integrated power value per session, so the stretch of LFP and the pwelch segment cannot be varied.']
T('fig6b-l4-low-frequency-power',N,'Mean MI -0.070 +/- 0.056 (median -0.127), as printed, but the two-sided signed-rank test has p = 0.080 (n = 19). One-sided it has p = 0.040, and the sign test (15 of 19 below zero) p = 0.019 two-sided. The size is the paper\'s; whether it is significant depends on the test. The claims file sets the signed-rank test, two-sided.',PW+['19 sessions, where the paper has 21.'],[-0.070])
T('fig6b-l56-low-frequency-power',R,'Mean MI -0.119 +/- 0.049 (median -0.157), signed-rank p = 0.0066, 14 of 18 sessions below zero.',PW+['18 sessions, where the paper has 21.'],[-0.119])
T('text-l23-low-frequency-power',R,'Mean MI -0.093 +/- 0.085 (median 0.004), signed-rank p = 0.52, n = 15. The printed p = 0.70 equals a one-sided sign test (0.696).',PW,[-0.093])
VN='Two of the five neurons with data inside the RF have none outside it, so the means compare five neurons with three.'
T('fig7c-vm-depolarization',R,'The deposited script gives a tonic difference of 4.94 +/- 0.36 mV and a transient of 2.33 +/- 0.34 mV, p = 4.9e-4 each (sign test over 12 leave-one-out values); over time points p is below 1e-9. The mean over 0.1 to 0.2 s above the tonic part, the reading the legend suggests, is 0.50 mV, far from 2.2. The same maximum from 0.3 to 0.4 s is 2.65 mV. In the three neurons with data on both sides the tonic difference is 12.8, 3.4 and 0.5 mV and the transient difference -0.11, -0.54 and 1.22 mV. Question for the authors. Is the 2.2 mV the maximum of the difference, and why do two neurons have no detect outside RF data?',['Assumption. The transient is the maximum of the inside minus outside difference from 0.1 to 0.2 s, minus its mean over the first 20 ms, and the sample is the 12 leave-one-out values, as in the deposited script Fig7.m. The legend of Fig. 7c names only the window and a DC subtraction.','The tonic window is 5 to 75 ms after probe onset (Fig7.m), not before onset; the arrays start at onset, by the axis of Fig. 7c.',VN],[4.94,2.33],True)
T('fig7d-vm-transient-percent',R,'The deposited script gives 0.82 mV outside and 1.62 inside, +108 +/- 20%, signed-rank p = 4.9e-4 over 12 leave-one-out values. Over 0.1 to 0.2 s with other baselines the peak grows by 7 to 37% and the mean by 73% or more. The direction is the same in all. Question for the authors. Is a single sample, at 0.1 s, the intended baseline?',['Assumption. The response is the largest value from 0.1 to 0.15 s above the value at 0.1 s and the sample is the leave-one-out values, as in the deposited script Fig7.m. The paper does not state the window or the baseline.',VN],[107.9],True)
T('fig7d-vm-sd-increases',P,'Inside 2.30 +/- 0.11 mV (n = 103), outside 1.82 +/- 0.06 (n = 150), +26.2%, rank-sum p = 0.005 two-sided and 0.0025 one-sided. The text prints 2.5 and 2.1 mV and the legend +23 +/- 1.1%; the bars of Fig. 7d look like the values of the file. Question for the authors. Which are the correct values, and which test was used?',['Assumption. The rank-sum test of the deposited script Fig7.m stands in for the signed-rank test the paper names, which cannot be run on 103 and 150 unpaired values.','The file does not say what one value is or how spontaneous periods and spikes were treated.'],[2.30,1.82],True)
g='The paper gives no band for gamma, nor the layer or the reference of the decibel scale, and the deposited scripts compute no gamma power. '
B('text-gamma-not-modulated-across-trials','methods_underspecified',g+'For information, the L4 grating traces show no change from trial 1 to trial 5 in any of five common bands from 20 to 100 Hz (p from 0.49). Question for the authors. Which band was used?',True)
B('text-gamma-larger-inside-rf','methods_underspecified',g+'For information, over five common bands from 20 to 100 Hz the L4 power is 28 to 38 dB, lower inside than outside in four, with p = 0.032 in two of them. Question for the authors. Which band, layer and scale were used?',True)
B('text-lfp-same-time-constant','data_missing','Depends on fig1e-reaction-time-improves, which is blocked as no reaction times are in the dataset. The fits the criterion describes were run for information. For gratings they do not determine a time constant (R2 at most 0.11), and for probes they give 1.2 to 3.4 trials (R2 0.33 to 0.46). None is within 4.5 +/- 0.5.',True)
m={'fig1b-dprime-increases-with-contrast':'No stimulus contrast is in the dataset. The behavioural counts are pooled over contrasts.',
'fig1c-v1-inactivation-abolishes-monocular':'No inactivation data are in the dataset.','figs1d-binocular-detection-spared':'No inactivation data and no binocular behaviour are in the dataset.',
'fig1d-example-session-reaction-times':'No lick or reaction times are in the dataset.','fig1e-reaction-time-improves':'No lick or reaction times are in the dataset. The F1 folder has only the counts and the L4 LFP.',
'figs2-lfp-increase-most-prominent-l4':'The LFP traces are from layer 4 only. Other layers appear only as integrated 0 to 10 Hz power.','figs3-licking-does-not-increase':'No lick times or counts of stray or consummatory licks are in the dataset.',
'figs4c-lfp-rf-larger-inside':'The probe responses are already averaged over the three RF positions; the responses at the other positions, which the average from 0 to 100 degrees needs, are not in the dataset.',
'text-modulation-stronger-near-rf-center':'No RF or grating positions are in the dataset, so sessions cannot be split by distance.','figs5-probes-do-not-affect-behavior':'No probe times, licks or trial tables are in the dataset.',
'figs10-contrast-gain-over-response-gain':'The responses to probes of several contrasts outside the task, and the spike responses to gratings, are not in the dataset.','figs10-lfp-contrast-gain':'The LFP responses to probes of several contrasts outside the task are not in the dataset.',
'figs7-no-firing-increase-on-blanks':'No spikes on blank trials are in the dataset.','figs8-blank-rates-inside-vs-outside':'No spikes on blank trials are in the dataset.',
'fig7a-vm-predicted-from-lfp':'The coupling filter from simultaneous LFP and membrane potential recordings (Haider et al. 2016) is not in the dataset. The paper names no deposit of it, and searches of Figshare and Zenodo by title, authors and topic found none.',
'figs6-spike-widths-bimodal':'No spike widths or waveforms are in the dataset, and the rows of the spike arrays are not neurons, so the counts cannot be checked either.',
'figs11a-vm-and-lfp-tuning-overlap-stimulus':'The file lists 13 probe locations but holds membrane potential responses at three unnamed ones, and the LFP only averaged over the RF. The 16 position tuning is not in the dataset.',
'figs11b-vm-rate-power-law':'Uses only recordings of Haider et al. 2016. The paper names no deposit of them, and searches of Figshare and Zenodo by title, authors and topic found none.',
'text-fano-factor-not-reduced':'No spike counts of single neurons on single trials are in the dataset. The spike arrays are population averages.'}
for k,v in m.items(): B(k,'data_missing',v)
assert set(O)==set(claims),(set(claims)^set(O))
F=[]
def f(kind,st,sev=None,out=None,about=None):
    d={'kind':kind}
    if about: d['about']=about
    d['statement']=st
    if sev: d['severity']=sev
    if out: d.update(notebook=NB,output=out)
    F.append(d)
f('data_missing','The dataset is described as all data needed to replicate each main figure, but it has nothing for Fig. 1b (contrast), 1c (inactivation), 1d and 1e (reaction times), 6a, 7a and 7b, and no data of any supplementary figure. The LFP traces are from layer 4 only, and there are no spike times, licks or trial tables. 19 of 52 claims are blocked for this and one more through a dependency.','major','sanity')
f('other',"The behavioural counts (behaviorData.mat, in F1 and F7) do not give Fig. 1f. The authors' script Fig1f.m, run on them, gives a d' of 1.90 on trials 1 to 3 and 1.87 on trials 4 to 6, where the paper has 1.1 and 1.6. The file holds 860 trials at every position, where the paper has 143 blocks.",'major','finding-behaviour','data')
f('metadata_insufficient','The behavioural counts do not say how many trials were blanks, and allmNoLickY and allmMissesY are not described. The false alarm rate of the Methods, over blank trials, cannot be computed.','major','finding-behaviour')
f('metadata_insufficient','The rows of the spike response arrays (FS_RespProfs_Norm.mat, RS_RespProfs_Norm.mat) are not described and are not neurons. There are 44 to 60 rows per array, where the paper has 67 FS and 225 RS neurons, and they differ by a few percent. The SD of the rows equals the s.e.m. the paper prints, as averages over resampled populations would give. Treating rows as neurons gives p-values without meaning.','major','finding-spike-rows')
f('data_missing','VmData.mat has no detect outside RF responses for two of the five neurons (slots 4 and 5), so the inside minus outside comparison of Fig. 7c and 7d sets five neurons against three.','major','finding-vm-neurons')
f('identifier_missing','In the LFP arrays sessions 1 and 2, 3 and 4, and 5 and 6 are the same trials recorded at two sites (identical block lengths, single trials correlated at 0.50 to 0.81 with the same trial of the partner). Nothing in the files says so, and there are no session or mouse identifiers. The 19 sessions with data are at most 16 separate ones.','major','finding-paired-sessions')
f('identifier_missing','The noise correlation arrays (Fig5_Data.mat) have 3596 to 52574 rows, 38 to 66 per pair the paper counts, with no pair, neuron or session identifier. Averages or tests per pair cannot be made.','major','finding-noise-rows')
f('data_missing','Sessions 10 and 11 of the LFP arrays hold only NaN, for gratings and probes, so 19 of the 21 sessions have data. The detect outside RF gratings have exactly two rows in every session, where the inside ones have 2 to 12, with no explanation.','minor','finding-empty-sessions')
f('other','Four grating traces and one probe trace exceed 3000 uV, against a median of 732 and 367 uV for the largest value of a trace. The two largest grating traces, 11 and 23 mV, fall on trials 1 and 5, the positions the paper compares. Leaving them out changes no outcome here.','minor','finding-lfp-outliers','data')
f('metadata_insufficient','No file states units, sampling rates or time bases, and there is no README. They have to be taken from the plotting scripts, and for the membrane potential from the axis of Fig. 7c. The pupil area is labelled percent from mean, but values from -0.51 to 5.16 look like fractions of the mean.','minor','finding-units')
f('code_mismatch','The tests behind several printed p-values are not the ones the paper names. The L2/3 power p = 0.70 (named signed-rank) equals a one-sided sign test (0.696), the test in a comment of plot_Figure6.m; the signed-rank test gives 0.52, and for L4 0.080 where the paper has p < 0.05. The pupil area p = 0.10 is an unpaired rank-sum test on paired sessions (signed-rank 0.32).')
f('code_mismatch','The transient depolarization of 2.2 mV is described as the difference from 0.1 to 0.2 s after DC subtraction. The script Fig7.m takes the maximum of the difference in that window minus its mean over the first 20 ms (2.33 mV). The mean over the window above the tonic part is 0.50 mV, and the same maximum from 0.3 to 0.4 s is 2.65 mV.')
f('code_mismatch','Tests in the deposited scripts run on values that are not independent samples. Fig1f.m and Fig7.m test leave-one-out averages (15 mice, 12 rows). Their p-values reflect the number of averages, not of mice or neurons, and the paper does not mention the procedure.')
f('paper_inconsistency','The paper states no change in FS and RS responses over the block outside the RF. The script plotSpike_Bar_Resps.m computes this test and gives p = 0.022 (FS) and 1.5e-4 (RS), small falls that the same test, as used for the changes inside the RF, calls significant.')
f('paper_inconsistency','The text gives the spontaneous SD of the membrane potential as 2.5 and 2.1 mV with a signed-rank test. The file has 2.30 and 1.82 mV, as the bars of Fig. 7d appear to, with 103 and 150 unpaired values on which a signed-rank test cannot be run; the script uses a one-sided rank-sum test.')
f('paper_inconsistency','The s.e.m. and p-values of Fig. 5 are those over 3596 to 52574 rows, not over the 95, 797 and 608 pairs the legend gives as n.')
f('methods_unavailable','The paper does not say how the size of an LFP response was measured for the tests of Fig. 1j, 3b, 4 and 7d. The outcomes for probes depend on it. With a peak window ending at 0.10 s Fig. 3b would be reproduced, and with one ending at 0.15 s it is not. Which measure, window and sample were used?')
f('methods_unavailable','The paper does not say what the sample of the spike response tests is. What is one row of the FS and RS arrays, how was it normalised, and is a test over neurons available?')
f('methods_unavailable','The paper gives no frequency limits for gamma, nor the layer and reference of the 24.6 and 24.0 dB values, and the scripts do not compute them. Which were used?')
f('methods_unavailable','The paper does not state the sample of the tests on detection sensitivity and criterion, or how rates were formed from the counts. Which trials are the denominators, what are allmNoLickY and allmMissesY, and which data made Fig. 1f?')
f('methods_unavailable','The paper does not state the sample, baseline or measure of the membrane potential tests of Fig. 7c and 7d. Is the maximum of the script intended, with a single sample at 0.1 s as the baseline, and why do two neurons have no detect outside RF data?')
nb=sum(o.get('blocked_by')=='data_missing' for o in O.values()); print(len(claims),'claims; data_missing',nb, len(m))
import collections; print(collections.Counter(o['outcome'] for o in O.values()))
rec={'schema_version':3,'id':'speed-2020-01','datasets':[{'archive':'figshare','id':'12568577','version':'1','doi':'10.35092/yhjc.12568577.v1','relation':'primary'}],
'paper':'doi:10.1038/s41467-020-14355-4','date':'2026-12-26','entry':'speed-2020',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/51899901118'}},
'outcomes':[O[k] for k in claims],'findings':F}
F[0]['statement']=F[0]['statement'].replace('19 of 52 claims',f'{len(m)} of {len(claims)} claims')
yaml.safe_dump(rec,open('attempts/speed-2020-01.yaml','w'),sort_keys=False,allow_unicode=True,width=100)
def lab(o): return o['outcome'].replace('_',' ').capitalize()+(', '+o['blocked_by'].replace('_',' ') if 'blocked_by' in o else '')+(', on an assumption' if o.get('assumed') else '')
table='\n'.join(f"| {k} | {lab(O[k])} |" for k in claims)
open('entries/speed-2020/README.md','w').write(f"""# Speed, Del Rosario, Mikail & Haider (2020) from FIGSHARE:12568577

Tests the findings of [Speed et al. (2020)](https://doi.org/10.1038/s41467-020-14355-4) that can be tested
on [FIGSHARE:12568577](https://doi.org/10.35092/yhjc.12568577.v1), version 1: processed arrays and the authors'
plotting scripts for parts of the main figures.

| Claim | Outcome |
|---|---|
{table}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Outcomes marked "on an assumption" rest on a choice the paper does not make, mostly the window of the LFP
response or the sample of a test. The attempt record gives each choice, the results under the
others, and the problems found: [`attempts/speed-2020-01.yaml`](../../attempts/speed-2020-01.yaml).

Checks made on the data: the MD5 of the file, every variable's shape and range, the pre-stimulus baseline of
the LFP, gaps in the trial positions, sessions that share trials, artefact-sized traces, and the rows of each
array against the counts in the paper.

- `reproduce_speed_2020.ipynb`: the analysis. It takes less than a minute.
- `speed2020.py`: loading the files, and the LFP, spike, behaviour and membrane potential measures. Other
  notebooks on this dataset can import it.
""")
PY
python3 $TMPDIR/w/rec.py && python3 $TMPDIR/w/build.py && python tools/entry.py lock entries/speed-2020 && python tools/entry.py all entries/speed-2020 2>&1 | tail -20; date -u
```

```
50 claims; data_missing 20 19
Counter({'blocked': 22, 'reproduced': 17, 'not_reproduced': 7, 'partially_reproduced': 4})
wrote speed-2020/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-speed-2020 in executed/speed-2020/.venv/share/jupyter/kernels/registry-speed-2020
0 error(s)
pass  reproduce_speed_2020.ipynb  (20 s)
Sat Dec 26 05:31:40 UTC 2026
```

**Agent**

Checks pass. A few wording fixes, a prose lint, then the final run and handover.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/build.py'; s=open(p).read()
a="- Two of the five neurons of Fig. 7c have no data for detection outside the RF.\n"
assert a in s
s=s.replace(a,"- Three pairs of LFP sessions share their trials, two sessions are empty, and a few single traces are\n  artefact-sized.\n"+a)
open(p,'w').write(s)
t=os.environ['TMPDIR']+'/w/texts.yaml'; x=open(t).read(); assert "with the printed p (0.021)" in x
open(t,'w').write(x.replace("with the printed p (0.021)","with signed-rank p = 0.021 (printed 0.02)"))
E
python3 $TMPDIR/w/build.py && python tools/entry.py all entries/speed-2020 2>&1 | tail -3 && python tools/entry.py handover entries/speed-2020
grep -n -i "\brather\b\|—\|genuinely\|worth noting" entries/speed-2020/README.md entries/speed-2020/speed2020.py attempts/speed-2020-01.yaml entries/speed-2020/entry.yaml; grep -c -i "\brather\b\|—" entries/speed-2020/*.ipynb
python3 - <<'E'
import nbformat,re,yaml
nb=nbformat.read('executed/speed-2020/reproduce_speed_2020.ipynb',4)
print([o for c in nb.cells if c.cell_type=='code' for o in c.outputs if o.output_type=='error' or o.get('name')=='stderr'])
print('@@' in str(nb), sum('**Result' in c.source for c in nb.cells))
res=' '.join(c.source for c in nb.cells if c.cell_type=='markdown')
r=yaml.safe_load(open('attempts/speed-2020-01.yaml'))
for o in r['outcomes']:
    if o['outcome']!='blocked':
        m=re.search(re.escape(o['claim'])+r' is ([^.*]*)\.',res); print(o['claim'],o['outcome'],bool(o.get('assumed')),'|',m and m.group(1))
E
ls executed/speed-2020 executed/speed-2020/handover; git status --short; date -u
```

```
Installed kernelspec registry-speed-2020 in executed/speed-2020/.venv/share/jupyter/kernels/registry-speed-2020
0 error(s)
pass  reproduce_speed_2020.ipynb  (20 s)
wrote executed/speed-2020/handover
0
[]
False 30
fig1f-hit-miss-false-alarm-rates not_reproduced False | not reproduced
fig1f-dprime-improves not_reproduced False | not reproduced
text-criterion-decreases partially_reproduced True | partially reproduced, on an assumption
fig1gj-l4-lfp-response-increases not_reproduced False | not reproduced
fig2ab-pupil-area-stable reproduced False | reproduced
fig2c-pupil-position-stable reproduced False | reproduced
fig3b-lfp-probe-response-inside-rf not_reproduced True | not reproduced, on an assumption
fig3b-lfp-probe-response-outside-rf reproduced False | reproduced
fig4-arousal-does-not-explain-enhancement reproduced True | reproduced, on an assumption
fig3c-fs-probe-response-inside-rf reproduced True | reproduced, on an assumption
fig3d-rs-probe-response-inside-rf reproduced True | reproduced, on an assumption
fig3cd-no-change-outside-rf not_reproduced True | not reproduced, on an assumption
fig3e-fs-early-and-late reproduced True | reproduced, on an assumption
[... 38 more lines not kept]
```

**Agent**

The attempt on speed-2020 is finished. Of 50 claims, 17 are reproduced, 4 partially reproduced, 7 not reproduced and 22 blocked. The entry passes its checks and runs from a clean environment. The handover package is built, and I have not verified my own work.

## 1. Outcomes

An asterisk marks an outcome that rests on a stated assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig2ab-pupil-area-stable | reproduced | 0.029 to 0.042, p = 0.32 |
| fig2c-pupil-position-stable | reproduced | 1.58 to 0.14 degrees |
| fig3b-lfp-probe-response-outside-rf | reproduced | −8%, p = 0.61 |
| fig3c-fs-probe-response-inside-rf | reproduced* | +1.26 spikes/s |
| fig3d-rs-probe-response-inside-rf | reproduced* | +0.22 spikes/s |
| fig3e-fs-early-and-late | reproduced* | all four means within tolerance |
| fig3f-rs-early-and-late | reproduced* | all four within tolerance, one by only 0.002 |
| fig3ef-late-greater-than-early | reproduced* | both cell types, p ≤ 2e-4 |
| fig4-arousal-does-not-explain-enhancement | reproduced* | the peak measure would not reproduce it |
| text-noise-correlations-reduced, fig5a, fig5b, fig5c | reproduced (4) | means match, and p matches where a value is printed |
| fig6b-l56-low-frequency-power | reproduced | MI −0.12, p = 0.007 |
| text-l23-low-frequency-power | reproduced | MI −0.09, p = 0.52 |
| fig7c-vm-depolarization | reproduced* | 4.94 and 2.33 mV |
| fig7d-vm-transient-percent | reproduced* | +108% |
| text-criterion-decreases | partial* | 0.62 to 0.49 (paper 0.37 to 0.22) |
| text-fs-enhanced-more-than-rs | partial | 27% and 11% (paper 32% and 13%) |
| fig7d-vm-sd-increases | partial* | 2.30 and 1.82 mV (paper 2.5 and 2.1) |
| fig7d-lfp-modulated-more-than-spiking | partial* | 66%, 27% and 11% |
| fig1f-hit-miss-false-alarm-rates | not reproduced | +7%, −19%, +25% |
| fig1f-dprime-improves | not reproduced | 1.90 to 1.87 |
| fig1gj-l4-lfp-response-increases | not reproduced | +19% by session, sign test p = 0.36 |
| fig3b-lfp-probe-response-inside-rf | not reproduced* | +29%, p = 0.13 |
| fig3cd-no-change-outside-rf | not reproduced* | small but significant falls |
| fig6b-l4-low-frequency-power | not reproduced | MI −0.07 as printed, but p = 0.080 |
| fig7d-lfp-inside-vs-outside | not reproduced* | 0.17 and 0.21 mV, p = 0.17 |
| text-gamma-not-modulated-across-trials, text-gamma-larger-inside-rf | blocked | methods underspecified |
| 20 others (listed in the entry's README) | blocked | data missing |

## 2. The dataset, assumptions and questions

**Problems in the dataset**
- **Missing content:** it holds processed arrays for only parts of the main figures. Contrast, reaction time, inactivation, blank-trial, spike-width and out-of-task data are absent.
- **Behaviour counts:** they do not give Fig. 1f, even with the authors' own script.
- **Membrane potential:** two of the five neurons have no data for detection outside the RF.
- **LFP sessions:** three pairs of sessions share the same trials, and two sessions are empty.
- **Unidentified rows:** the spike array rows are not neurons, and the noise correlation rows are not pairs.

**Problems in the paper**
- The L2/3 p = 0.70 matches a one-sided sign test, not the signed-rank test the paper names.
- The 2.2 mV transient is a maximum in the script. The mean over that window is 0.50 mV.

**Assumptions**
- **LFP peak window:** 0 to 0.15 s. Fig. 3b inside the RF would be reproduced in 12 of the 49 other windows tried.
- **LFP measure for Fig. 4 and the LFP against spiking comparison:** the mean from 0.075 to 0.15 s.
- **Spike tests:** the sample is the array rows.
- **Criterion and membrane potential:** the scripts' own samples and measures.

**Questions for the paper's authors** (recorded as findings)
- Which LFP window and measure were used?
- What is one row of the spike arrays?
- What are the gamma band, layer and dB reference?
- How were the behavioural rates and samples defined?
- What are the membrane potential baseline and measure, and why do two neurons lack data?

I asked a reader nothing.

## 3. Protocol points

1. **Blocked dependencies:** a claim that depends on a blocked claim must be blocked, even when its criterion can be run. I blocked `text-lfp-same-time-constant` and showed the fits for information.
2. **Continuous choices:** "run every reading" does not say what to do with something like a peak window. I adopted the paper's only bound for "early" and showed a 49-window sweep.
3. **Conflicting rules:** step 3 accepts a match under any reading, while step 1.6 asks for the best-supported one. I used step 1.6 for method details.
4. **Matching value, failed test:** the protocol does not cover this case (L4 power). The claims file's rule gives "not reproduced", which I followed.
5. **Deposited code:** the protocol covers code the paper links, not code inside the dataset. I followed the claims file and let that code choose among readings.
6. **Invalid samples:** nothing covers paper tests run on resampled averages. I ran them as written and flagged the p-values.
7. **Finding kinds:** none fits "the file does not reproduce its own figure". I used `other`, about the data.
8. **Supplement:** it was not under `paper/`. I read it and Figures 1, 3 and 7 from the PMC open-access bucket, in a temporary folder outside the repository.

## 4. Runtime and failures

The notebook runs in 20 s, and the whole attempt took about 30 minutes. No final run failed, and no claim was blocked for time or size.

`git status` also lists untracked items I did not create: dotfiles such as `.bashrc` and `.mcp.json`, and `scripts`. The dotfiles look like sandbox placeholders. The workflow should commit only `entries/speed-2020/` and `attempts/speed-2020-01.yaml`.

## End of run

44 turns, 16 minutes, $5.40 at API prices, result: success.
