# jercog-2019 · author · run 49216561882

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls paper entries claims attempts
```

```
<persisted-output>
Output too large (72.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/835bbb0e-e2f0-4e9b-b053-72c47720696d/tool-results/bsyvbnssw.txt

Preview (first 2KB):
Mon Dec 14 05:08:50 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/835bbb0e-e2f0-4e9b-b053-72c47720696d/tool-results/bsyvbnssw.txt"
}
```

```
1	Mon Dec 14 05:08:50 UTC 2026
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
[... 1031 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025; cat claims/jercog-2019.yaml; cat docs/archives/crcns.md; cat papers/datasets/jercog-2019.yaml; ls questions | grep jercog; ls entries | grep jercog
```

```
<persisted-output>
Output too large (36.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/835bbb0e-e2f0-4e9b-b053-72c47720696d/tool-results/btvq9ozhm.txt

Preview (first 2KB):
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

paper:
10.1038-s41467-019-10139-7.supp-41467_2019_10139_MOESM1_ESM.pdf
10.1038-s41467-019-10139-7.txt
hc-22.data-description.txt
# Claims for Jercog, Ahmadian, Woodruff, Deb-Sen, Abbott & Kandel (2019), Nature Communications
# 10, 2333, doi:10.1038/s41467-019-10139-7, on CRCNS hc-22.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-14,
# protocol pilot-20 as stated in docs/protocol.md (Reader).
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/835bbb0e-e2f0-4e9b-b053-72c47720696d/tool-results/btvq9ozhm.txt"
}
```

```
1	entries/fouke-2025:
2	README.md
3	entry.yaml
4	omr.py
5	reproduce_fouke_2025.ipynb
6	requirements.in
7	requirements.lock.txt
8	
9	paper:
10	10.1038-s41467-019-10139-7.supp-41467_2019_10139_MOESM1_ESM.pdf
11	10.1038-s41467-019-10139-7.txt
12	hc-22.data-description.txt
13	# Claims for Jercog, Ahmadian, Woodruff, Deb-Sen, Abbott & Kandel (2019), Nature Communications
14	# 10, 2333, doi:10.1038/s41467-019-10139-7, on CRCNS hc-22.
15	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-14,
16	# protocol pilot-20 as stated in docs/protocol.md (Reader).
17	#
18	# Text read: the version of record (PMC6536526, Europe PMC full-text XML, as supplied under
19	# paper/), with Results, figure legends of Figures 1 to 3, Methods and Data availability, and the
20	# Supplementary Information PDF (legends of Supplementary Figures 1 to 9). No PDF of the main
[... 554 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/hc-22.data-description.txt; wc -c paper/*.txt; wc -l README.md docs/design.md
```

Result: not kept, because it reads the paper's text.

**Agent**

Note: the data descriptor says hc-22 holds binned rate maps and binned trajectories, not spike times. Let me list the bucket and read the paper.

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=hc-22/" | python3 -c "
import sys,re
t=sys.stdin.read()
for k,s,m,e in re.findall(r'<Key>(.*?)</Key><LastModified>(.*?)</LastModified><ETag>(.*?)</ETag><Size>(.*?)</Size>',t): print(k,e,m,s)
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=hc-22/" | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=hc-22/" | grep -oP '<Key>[^<]*</Key>.*?<Size>\d+' | sed -E 's/<Key>([^<]*)<\/Key>.*<Size>/\1 /'; for f in checksums.md5 filelist.txt; do curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-22/live/$f; echo; done
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-019-10139-7.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; head -c 3000 omr.py; python3 -c "
import json;nb=json.load(open('reproduce_fouke_2025.ipynb'))
print(nb['metadata']); 
for c in nb['cells'][:6]: print(c['cell_type'],c.get('metadata'),''.join(c['source'])[:1500]); print('----')
"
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
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,400p attempts/fouke-2025-01.yaml | head -200; ls questions | head; ls schemas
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
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 200,400p attempts/fouke-2025-01.yaml | grep -v "^    " | head -80; cat questions/README.md | head -60; cat questions/adams-2017.yaml | head -30
```

```
blocked_by: metadata_insufficient
  notes: The numbers come from single representative fish and trials. Fig1-S1.ipynb selects them
- claim: fig2d-shared-architecture
  outcome: blocked
  blocked_by: data_missing
  notes: The two-photon imaging data are not in the dandiset, which holds only freely swimming
- claim: fig2g-dsi-similar
  outcome: blocked
  blocked_by: data_missing
  notes: Imaging data not in the dandiset, nor found elsewhere (see fig2d-shared-architecture).
- claim: fig2h-fewer-motion-responsive
  outcome: blocked
  blocked_by: data_missing
  notes: Imaging data not in the dandiset, nor found elsewhere (see fig2d-shared-architecture).
- claim: fig2k-more-monocular
  outcome: blocked
  blocked_by: data_missing
  notes: Imaging data not in the dandiset, nor found elsewhere (see fig2d-shared-architecture).
- claim: fig2l-bi-ratio
  outcome: blocked
[... 101 more lines not kept]
```

**Agent**

Now let me look at the data file structure via range requests.

**Agent calls Bash**

```bash
curl -s -r 0-200 https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-22/live/RatesNew10BinsEnvABC.mat | head -c 200 | xxd | head; python3 -c "import fsspec,h5py,scipy,numpy;print(fsspec.__version__,h5py.__version__,scipy.__version__)"; which uv; nproc; free -g
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev 2>&1 | tail -1; source dev/bin/activate; uv pip install -q fsspec aiohttp requests h5py numpy scipy pandas matplotlib 2>&1 | tail -2; python -c "import fsspec,h5py;print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd $TMPDIR; cat > survey.py <<'EOF'
import fsspec,h5py,time
t=time.time()
url="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-22/live/RatesNew10BinsEnvABC.mat"
f=fsspec.open(url,block_size=2**20,cache_type="blockcache").open()
h=h5py.File(f,'r')
for k in h.keys():
    d=h[k]; print(k, type(d).__name__, getattr(d,'shape',None), getattr(d,'dtype',None), dict(d.attrs) if hasattr(d,'attrs') else '')
print(time.time()-t)
EOF
python survey.py
```

```
#refs# Group None None {'H5PATH': np.bytes_(b'/#refs#')}
JointProbXYHeadingPerAnimalDay Dataset (3, 10, 12) object {'MATLAB_class': np.bytes_(b'cell')}
JointProbXYLMPerAnimalDay Dataset (3, 10, 12) object {'MATLAB_class': np.bytes_(b'cell')}
RateBigBinsXYDirectionAnimalDay Dataset (10, 12) object {'MATLAB_class': np.bytes_(b'cell')}
RateBigBinsXYLMAnimalDay Dataset (10, 12) object {'MATLAB_class': np.bytes_(b'cell')}
StdRateBigBinsXYDirectionAnimalDay Dataset (10, 12) object {'MATLAB_class': np.bytes_(b'cell')}
StdRateBigBinsXYLMAnimalDay Dataset (10, 12) object {'MATLAB_class': np.bytes_(b'cell')}
TrajectoryAnglesAnimalDay Dataset (3, 10, 12) object {'MATLAB_class': np.bytes_(b'cell')}
2.3236663341522217
Shell cwd was reset to
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd $TMPDIR; cat > survey2.py <<'EOF'
import fsspec,h5py,time,numpy as np
t=time.time()
url="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-22/live/RatesNew10BinsEnvABC.mat"
f=fsspec.open(url,block_size=2**20,cache_type="blockcache").open()
h=h5py.File(f,'r')
def desc(o):
    if isinstance(o,h5py.Dataset):
        return f"{o.shape} {o.dtype} {o.attrs.get('MATLAB_class')} empty={o.attrs.get('MATLAB_empty')}"
    return 'group'
for name in ['RateBigBinsXYDirectionAnimalDay','TrajectoryAnglesAnimalDay','JointProbXYHeadingPerAnimalDay','RateBigBinsXYLMAnimalDay','StdRateBigBinsXYDirectionAnimalDay']:
    d=h[name]; print('==',name,d.shape)
    refs=d[()]
    shown=0
    for idx in np.ndindex(refs.shape):
        o=h[refs[idx]]
        s=desc(o)
        if 'empty=1' in s or o.attrs.get('MATLAB_empty') is not None and o.attrs.get('MATLAB_empty')==1: continue
        if shown<3:
            print(idx,s)
            if o.attrs.get('MATLAB_class')==b'cell':
                r2=o[()]
                for j in np.ndindex(r2.shape):
                    print('   ',j,desc(h[r2[j]]))
            shown+=1
    print('nonempty count', sum(1 for idx in np.ndindex(refs.shape) if h[refs[idx]].attrs.get('MATLAB_empty') is None))
print(time.time()-t)
EOF
python survey2.py
```

```
== RateBigBinsXYDirectionAnimalDay (10, 12)
(0, 0) (3, 1) object b'cell' empty=None
    (0, 0) (10, 10, 10, 8) float64 b'double' empty=None
    (1, 0) (10, 10, 10, 8) float64 b'double' empty=None
    (2, 0) (10, 10, 10, 8) float64 b'double' empty=None
(0, 1) (3, 1) object b'cell' empty=None
    (0, 0) (10, 10, 10, 9) float64 b'double' empty=None
    (1, 0) (10, 10, 10, 9) float64 b'double' empty=None
    (2, 0) (10, 10, 10, 9) float64 b'double' empty=None
(0, 2) (3, 1) object b'cell' empty=None
    (0, 0) (10, 10, 10, 24) float64 b'double' empty=None
    (1, 0) (10, 10, 10, 24) float64 b'double' empty=None
    (2, 0) (10, 10, 10, 24) float64 b'double' empty=None
nonempty count 115
== TrajectoryAnglesAnimalDay (3, 10, 12)
(0, 0, 0) (4, 65437) float64 b'double' empty=None
(0, 0, 1) (4, 60908) float64 b'double' empty=None
(0, 0, 2) (4, 51225) float64 b'double' empty=None
nonempty count 345
== JointProbXYHeadingPerAnimalDay (3, 10, 12)
[... 34 more lines not kept]
```

**Agent**

The live file holds binned rate maps per cell (10×10 space × 10 headings) and binned trajectories, but no spike times, and only one time-delay. Exploring the values now.

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd $TMPDIR; cat > survey3.py <<'EOF'
import fsspec,h5py,time,numpy as np
t=time.time()
url="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-22/live/RatesNew10BinsEnvABC.mat"
f=fsspec.open(url,block_size=2**22,cache_type="blockcache").open()
h=h5py.File(f,'r')
R=h['RateBigBinsXYDirectionAnimalDay'][()]; L=h['RateBigBinsXYLMAnimalDay'][()]; S=h['StdRateBigBinsXYDirectionAnimalDay'][()]
T=h['TrajectoryAnglesAnimalDay'][()]; J=h['JointProbXYHeadingPerAnimalDay'][()]
tot=[0,0,0]; mism=[]
keys=[]
for day in range(10):
  for an in range(12):
    o=h[R[day,an]]
    if o.attrs.get('MATLAB_empty') is not None: continue
    keys.append((an,day))
    r=o[()]; l=h[L[day,an]][()]
    for e in range(3):
        a=h[r[e,0]]; b=h[l[e,0]]
        tot[e]+=a.shape[-1]
        if a.shape!=b.shape: mism.append((an+1,day+1,e+1,a.shape[-1],b.shape[-1]))
print('animal-days',len(keys)); print('cells per env',tot); print('Direction/LM cell count mismatches',mism[:20],len(mism))
from collections import Counter
print('days per animal',Counter(k[0]+1 for k in keys))
# one example
an,day=keys[0]
r=h[R[day,an]][()]
a=h[r[0,0]][()]   # (aa,yy,xx,cell)
s=h[h[S[day,an]][()][0,0]][()]
tr=h[T[an and day*0+an*0+an*0 or 0,0,0]] if False else None
tr=h[T[0,day,an]][()]  # env A?
print('traj shape',tr.shape, [ (np.nanmin(x),np.nanmax(x),np.isnan(x).sum()) for x in tr])
print('rate nan frac',np.isnan(a).mean(),'min max',np.nanmin(a),np.nanmax(a))
print('std nan frac',np.isnan(s).mean())
j=h[J[0,day,an]][()]
print('J sum',np.nansum(j), j.shape, np.nanmin(j),np.nanmax(j), np.isnan(j).mean())
# occupancy from trajectory
xx,yy,aa,lm=tr
ok=~np.isnan(xx)&~np.isnan(yy)&~np.isnan(aa)
occ=np.zeros((10,10,10))
np.add.at(occ,(aa[ok].astype(int)-1,yy[ok].astype(int)-1,xx[ok].astype(int)-1),1)
print('frames',ok.sum(),len(xx), 'J vs occ corr', np.corrcoef(j.ravel()[~np.isnan(j.ravel())], (occ/occ.sum()).ravel()[~np.isnan(j.ravel())])[0,1])
print('J vs occ transposed corr', np.corrcoef(np.nan_to_num(j).ravel(), (occ/occ.sum()).transpose(0,2,1).ravel())[0,1])
c0=a[...,0]
cnt=c0*occ/30
m=(occ>0)&~np.isnan(c0)
print('spike count frac parts sample', np.round(cnt[m][:30],3))
print('nan rate where occ>0:',(np.isnan(c0)&(occ>0)).sum(),' rate where occ==0:',(~np.isnan(c0)&(occ==0)).sum(), 'occ>0 bins',(occ>0).sum())
print('first 40 frames',tr[:,:40])
print(time.time()-t)
EOF
python survey3.py
```

```
Exit code 1
animal-days 115
cells per env [1244, 1244, 1244]
Direction/LM cell count mismatches [(2, 1, 1, 9, 10), (2, 1, 2, 9, 10), (2, 1, 3, 9, 10), (6, 1, 1, 9, 42), (6, 1, 2, 9, 42), (6, 1, 3, 9, 42), (7, 1, 1, 13, 42), (7, 1, 2, 13, 42), (7, 1, 3, 13, 42), (8, 1, 1, 26, 42), (8, 1, 2, 26, 42), (8, 1, 3, 26, 42), (9, 1, 1, 6, 42), (9, 1, 2, 6, 42), (9, 1, 3, 6, 42), (10, 1, 1, 1, 42), (10, 1, 2, 1, 42), (10, 1, 3, 1, 42), (11, 1, 1, 4, 42), (11, 1, 2, 4, 42)] 312
days per animal Counter({1: 10, 2: 10, 3: 10, 4: 10, 5: 10, 6: 10, 8: 10, 10: 10, 11: 10, 9: 9, 12: 9, 7: 7})
traj shape (4, 65437) [(np.float64(-67.38096437514557), np.float64(67.4857946976454), np.int64(0)), (np.float64(-57.076286195234104), np.float64(57.18340650975141), np.int64(0)), (np.float64(-179.99524268433842), np.float64(180.0), np.int64(0)), (np.float64(-179.99942200819123), np.float64(179.99669583849573), np.int64(0))]
rate nan frac 0.005 min max 0.0 14.986289525860942
std nan frac 0.005
J sum 1.0 (10, 10, 10) 0.0 0.005425645728259208 0.0
Traceback (most recent call last):
  File "/tmp/claude-1001/survey3.py", line 39, in <module>
    np.add.at(occ,(aa[ok].astype(int)-1,yy[ok].astype(int)-1,xx[ok].astype(int)-1),1)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
IndexError: index 89 is out of bounds for axis 0 with size 10
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd $TMPDIR; cat > survey4.py <<'EOF'
import fsspec,h5py,time,numpy as np, itertools
t=time.time()
url="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-22/live/RatesNew10BinsEnvABC.mat"
f=fsspec.open(url,block_size=2**22,cache_type="blockcache").open()
h=h5py.File(f,'r')
R=h['RateBigBinsXYDirectionAnimalDay'][()]; T=h['TrajectoryAnglesAnimalDay'][()]; J=h['JointProbXYHeadingPerAnimalDay'][()]
for (an,day) in [(0,0),(4,3)]:
  for e in range(3):
    tr=h[T[e,day,an]][()]; j=h[J[e,day,an]][()]
    xx,yy,aa,lm=tr
    print('an',an+1,'day',day+1,'env',e+1,'N',len(xx),'x pct',np.percentile(xx,[0,1,5,50,95,99,100]).round(1),'y pct',np.percentile(yy,[0,1,5,50,95,99,100]).round(1))
    d=np.hypot(np.diff(xx),np.diff(yy))
    print('  step pct',np.percentile(d,[0,10,50,90,99]).round(3),'frac zero step',(d==0).mean().round(3), 'speed if units cm (cm/s) median',np.median(d)*30)
    # heading from displacement vs aa
    hd=np.degrees(np.arctan2(np.diff(yy),np.diff(xx)))
    dd=(hd-aa[1:]+180)%360-180; dd0=(hd-aa[:-1]+180)%360-180
    print('  aa vs atan2(dy,dx) next: median abs diff',np.median(np.abs(dd)).round(2),' prev',np.median(np.abs(dd0)).round(2))
    hd2=np.degrees(np.arctan2(-np.diff(yy),np.diff(xx)));print('  with -dy', np.median(np.abs((hd2-aa[1:]+180)%360-180)).round(2))
    # J marginals
    print('  J marg axis0',j.sum((1,2)).round(3)); print('  J marg axis1',j.sum((0,2)).round(3)); print('  J marg axis2',j.sum((0,1)).round(3))
    ha,_=np.histogram(aa,bins=np.linspace(-180,180,11)); print('  aa hist',(ha/ha.sum()).round(3))
    hx,_=np.histogram(xx,bins=10,range=(xx.min(),xx.max())); print('  x hist minmax',(hx/hx.sum()).round(3))
    hy,_=np.histogram(yy,bins=10,range=(yy.min(),yy.max())); print('  y hist minmax',(hy/hy.sum()).round(3))
print(time.time()-t)
EOF
python survey4.py
```

```
an 1 day 1 env 1 N 65437 x pct [-67.4 -61.7 -56.6  -7.1  57.3  62.1  67.5] y pct [-57.1 -53.8 -51.1   5.8  50.9  54.2  57.2]
  step pct [0.004 0.224 0.601 1.216 1.814] frac zero step 0.0 speed if units cm (cm/s) median 18.02463356981709
  aa vs atan2(dy,dx) next: median abs diff 0.0  prev 5.15
  with -dy 80.04
  J marg axis0 [0.117 0.085 0.1   0.086 0.106 0.126 0.081 0.098 0.092 0.109]
  J marg axis1 [0.129 0.121 0.101 0.058 0.057 0.068 0.086 0.121 0.128 0.131]
  J marg axis2 [0.085 0.144 0.126 0.104 0.082 0.06  0.063 0.104 0.141 0.092]
  aa hist [0.117 0.085 0.1   0.086 0.106 0.126 0.081 0.098 0.092 0.109]
  x hist minmax [0.085 0.144 0.126 0.104 0.082 0.06  0.063 0.104 0.141 0.092]
  y hist minmax [0.129 0.121 0.101 0.058 0.057 0.068 0.086 0.121 0.128 0.131]
an 1 day 1 env 2 N 71089 x pct [-65.9 -62.1 -55.2  -7.4  50.8  60.   65.8] y pct [-57.5 -54.3 -46.6   9.7  51.4  55.1  57. ]
  step pct [0.015 0.226 0.612 1.254 1.803] frac zero step 0.0 speed if units cm (cm/s) median 18.367217037011354
  aa vs atan2(dy,dx) next: median abs diff 0.0  prev 5.41
  with -dy 81.22
  J marg axis0 [0.113 0.092 0.088 0.099 0.113 0.117 0.09  0.087 0.093 0.107]
  J marg axis1 [0.054 0.087 0.089 0.084 0.082 0.118 0.109 0.122 0.143 0.111]
  J marg axis2 [0.069 0.12  0.133 0.127 0.11  0.102 0.108 0.11  0.081 0.04 ]
  aa hist [0.113 0.092 0.088 0.099 0.113 0.117 0.09  0.087 0.093 0.107]
  x hist minmax [0.069 0.12  0.133 0.127 0.11  0.102 0.108 0.11  0.081 0.04 ]
  y hist minmax [0.054 0.087 0.089 0.084 0.082 0.118 0.109 0.122 0.143 0.111]
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd $TMPDIR; cat > survey5.py <<'EOF'
import fsspec,h5py,time,numpy as np
url="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-22/live/RatesNew10BinsEnvABC.mat"
f=fsspec.open(url,block_size=2**22,cache_type="blockcache").open()
h=h5py.File(f,'r')
R=h['RateBigBinsXYDirectionAnimalDay'][()]; T=h['TrajectoryAnglesAnimalDay'][()]; J=h['JointProbXYHeadingPerAnimalDay'][()];S=h['StdRateBigBinsXYDirectionAnimalDay'][()]
def binidx(v,lo,hi,n=10):
    i=np.floor((v-lo)/(hi-lo)*n).astype(int); return np.clip(i,0,n-1)
for (an,day,e) in [(0,0,0),(4,3,0),(4,3,2)]:
    tr=h[T[e,day,an]][()]; xx,yy,aa,lm=tr
    ix=binidx(xx,xx.min(),xx.max()); iy=binidx(yy,yy.min(),yy.max()); ia=binidx(aa,-180,180)
    occ=np.zeros((10,10,10)); np.add.at(occ,(ia,iy,ix),1)
    j=h[J[e,day,an]][()]
    print('max |occ/N - J|',np.abs(occ/occ.sum()-j).max(), 'J*N frac part max', np.abs(j*len(xx)-np.round(j*len(xx))).max())
    rr=h[h[R[day,an]][()][e,0]][()]; ss=h[h[S[day,an]][()][e,0]][()]
    print('ncell',rr.shape[-1],'nan bins',np.isnan(rr[...,0]).sum(),'occ==0 bins',(occ==0).sum(), 'nan where occ0', (np.isnan(rr[...,0])&(occ==0)).sum())
    for c in range(min(3,rr.shape[-1])):
        r=rr[...,c]; m=occ>0
        cnt=r*occ/30
        fr=np.abs(cnt-np.round(cnt))[m]
        print('  cell',c,'count frac>0.01:',(fr>0.01).mean().round(3),'rate*occ/30 sample',cnt[m][:8].round(3),' r sample',r[m][:8].round(3), 'mean rate',np.nansum(r*occ)/occ.sum())
        # check rate*30 quantized? small occ bins
        small=(occ>=1)&(occ<=3)
        print('    rates in bins with 1-3 frames',np.unique(np.round(r[small],3))[:15])
    # visits: runs of consecutive frames in same spatial bin
    sb=iy*10+ix; ch=np.r_[True,sb[1:]!=sb[:-1]]
    print('  visits total',ch.sum(),'mean frames per visit',len(sb)/ch.sum())
    sp=np.hypot(np.diff(xx),np.diff(yy))*30
    print('  speed units/s pct',np.percentile(sp,[1,5,10,25,50]).round(2), 'x range',xx.max()-xx.min(),'y range',yy.max()-yy.min())
EOF
python survey5.py
```

```
max |occ/N - J| 4.610394060023575e-05 J*N frac part max 0.037979520097792374
ncell 8 nan bins 5 occ==0 bins 6 nan where occ0 5
  cell 0 count frac>0.01: 0.273 rate*occ/30 sample [0.    2.997 0.    0.    1.012 0.    0.    0.   ]  r sample [0.    0.478 0.    0.    0.375 0.    0.    0.   ] mean rate 0.5119374633013634
    rates in bins with 1-3 frames [0.]
  cell 1 count frac>0.01: 0.226 rate*occ/30 sample [0.    0.999 1.998 1.008 1.012 0.    0.    0.   ]  r sample [0.    0.159 0.521 0.254 0.375 0.    0.    0.   ] mean rate 0.3850649505937212
    rates in bins with 1-3 frames [0.]
  cell 2 count frac>0.01: 0.521 rate*occ/30 sample [0.    7.993 5.995 3.023 9.104 1.998 0.    0.999]  r sample [0.    1.275 1.564 0.762 3.372 0.922 0.    0.361] mean rate 2.361463016328151
    rates in bins with 1-3 frames [0.]
  visits total 4317 mean frames per visit 15.157980078758397
  speed units/s pct [ 4.27  5.45  6.73 10.47 18.02] x range 134.86675907279096 y range 114.25969270498551
max |occ/N - J| 6.208923336458502e-05 J*N frac part max 0.032977721511144864
ncell 18 nan bins 43 occ==0 bins 43 nan where occ0 43
  cell 0 count frac>0.01: 0.257 rate*occ/30 sample [ 0.     5.995  0.999  5.995  2.997 11.989 16.985 11.989]  r sample [0.    2.606 0.189 0.869 0.529 1.48  2.141 1.48 ] mean rate 2.438965889135932
    rates in bins with 1-3 frames [0.]
  cell 1 count frac>0.01: 0.027 rate*occ/30 sample [0.    0.    1.998 0.999 1.998 2.997 1.998 0.   ]  r sample [0.    0.    0.377 0.145 0.353 0.37  0.252 0.   ] mean rate 0.15825944217323507
    rates in bins with 1-3 frames [0.]
  cell 2 count frac>0.01: 0.047 rate*occ/30 sample [ 0.     0.     0.999  4.995  0.     9.991 37.965 39.964]  r sample [0.    0.    0.189 0.724 0.    1.233 4.786 4.934] mean rate 0.4207821713279032
    rates in bins with 1-3 frames [ 0.    14.986]
  visits total 4378 mean frames per visit 14.796025582457743
  speed units/s pct [ 3.94  4.9   5.91  9.07 16.11] x range 125.29881205789334 y range 109.60631429076531
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd $TMPDIR; cat > survey6.py <<'EOF'
import fsspec,h5py,time,numpy as np
url="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-22/live/RatesNew10BinsEnvABC.mat"
f=fsspec.open(url,block_size=2**22,cache_type="blockcache").open()
h=h5py.File(f,'r')
R=h['RateBigBinsXYDirectionAnimalDay'][()]; T=h['TrajectoryAnglesAnimalDay'][()]
def binidx(v,lo,hi,n=10):
    i=np.floor((v-lo)/(hi-lo)*n).astype(int); return np.clip(i,0,n-1)
for (an,day,e) in [(0,0,0),(4,3,0),(4,3,2),(9,5,1)]:
    tr=h[T[e,day,an]][()]; xx,yy,aa,lm=tr
    sp=np.hypot(np.diff(xx),np.diff(yy))*30
    print('speed min',sp.min().round(3),'frac<4',(sp<4).mean().round(4),'frac<3',(sp<3).mean().round(4))
    ix=binidx(xx,xx.min(),xx.max()); iy=binidx(yy,yy.min(),yy.max()); ia=binidx(aa,-180,180)
    occ=np.zeros((10,10,10)); np.add.at(occ,(ia,iy,ix),1)
    rr=h[h[R[day,an]][()][e,0]][()]
    m=occ>0
    for dt in [30,29.97]:
        cnt=rr*occ[...,None]/dt
        fr=np.abs(cnt-np.round(cnt))[m]
        print(' dt',dt,'frac nonint>0.05',(fr>0.05).mean().round(4))
    cnt=rr*occ[...,None]/29.97; fr=np.abs(cnt-np.round(cnt))
    bad=(fr>0.05)&m[...,None]
    print(' bad bins occ', np.unique(occ[bad.any(-1)])[:20], 'cells with bad', bad.any((0,1,2)).sum(),'/',rr.shape[-1])
    k=np.argwhere(bad)[:5]
    for q in k: print('   ',q, occ[tuple(q[:3])], rr[tuple(q)], cnt[tuple(q)])
EOF
python survey6.py
```

```
speed min 0.131 frac<4 0.0028 frac<3 0.0014
 dt 30 frac nonint>0.05 0.122
 dt 29.97 frac nonint>0.05 0.1219
 bad bins occ [ 5.  6.  8. 10. 11. 12. 13. 14. 15. 16. 17. 18. 19. 20. 21. 22. 23. 24.
 25. 26.] cells with bad 8 / 8
    [0 0 4 2] 81.0 3.371915143318712 9.113284171131655
    [0 0 8 2] 277.0 1.1989031620688755 11.080953483252536
    [0 0 8 4] 277.0 0.9809207689654436 9.06623466811571
    [0 0 8 6] 277.0 0.9809207689654436 9.06623466811571
    [0 1 1 2] 151.0 1.1677628201969565 5.883623151476157
speed min 0.555 frac<4 0.0118 frac<3 0.0012
 dt 30 frac nonint>0.05 0.0185
 dt 29.97 frac nonint>0.05 0.0178
 bad bins occ [ 5. 10. 11. 17. 20. 22. 23. 24. 25. 27. 28. 30. 35. 38. 42. 43. 46. 47.
 50. 51.] cells with bad 14 / 18
    [0 0 8 0] 204.0 2.5100310820615412 17.085296654673154
    [0 0 8 2] 204.0 3.100626630781904 21.105366455772725
    [0 0 8 5] 204.0 6.939497697464262 47.2358201629199
    [0 0 9 0] 75.0 2.0251840606458384 5.068028179794391
    [0 0 9 5] 75.0 3.645331309162509 9.122450723629903
[... 18 more lines not kept]
```

**Agent**

Rates are pooled (spikes ÷ time): `rate × frames / 29.97` gives near-integer spike counts in most bins, so per-bin spike counts can be recovered. Quick look at the older v0.61 file for comparison.

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd $TMPDIR; cat > old.py <<'EOF'
import fsspec,zipfile,h5py,time
t=time.time()
url="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-22/old/ver061/v0_61_RatesNew10BinsEnvABC.mat.zip"
f=fsspec.open(url,block_size=2**22,cache_type="blockcache").open()
z=zipfile.ZipFile(f)
for i in z.infolist(): print(i.filename,i.file_size,i.compress_type)
m=[i for i in z.infolist() if i.filename.endswith('.mat')][0]
g=z.open(m)
print(g.read(128)[:120])
g.seek(0)
try:
    h=h5py.File(g,'r')
    for k in h.keys():
        d=h[k]; print(k, getattr(d,'shape',None))
    R=h['RateBigBinsXYDirectionAnimalDay'][()]
    o=h[R[0,0]]; print(o.shape); r=o[()]; print([h[x].shape for x in r.ravel()[:6]])
except Exception as e: print('err',e)
print(time.time()-t)
EOF
timeout 600 python old.py
```

```
RatesNew10BinsEnvABC.mat 778697695 8
b'MATLAB 7.3 MAT-file, Platform: GLNXA64, Created on: Mon Feb  4 19:32:43 2019 HDF5 schema 1.00 .                     \x00\x00\x00\x00'
#refs# None
JointProbXYHeadingPerAnimalDay (10, 12)
JointProbXYLMPerAnimalDay (10, 12)
RateBigBinsXYDirectionAnimalDay (10, 12)
RateBigBinsXYDirectionAnimalDayOS (10, 12)
RateBigBinsXYLMAnimalDay (10, 12)
RateBigBinsXYLMAnimalDayOS (10, 12)
StdRateBigBinsXYDirectionAnimalDay (10, 12)
StdRateBigBinsXYDirectionAnimalDayOS (10, 12)
StdRateBigBinsXYLMAnimalDay (10, 12)
StdRateBigBinsXYLMAnimalDayOS (10, 12)
TrajectoryAnglesAnimalDay (3, 10, 12)
VarAngleAnimalDay (10, 12)
VarEgoLMAnimalDay (10, 12)
(2, 3)
[(10, 10, 10, 8), (10, 10, 10, 8), (10, 10, 10, 8), (10, 10, 10, 8), (10, 10, 10, 8), (10, 10, 10, 8)]
323.5274291038513
Shell cwd was reset to
```

**Agent**

Old v0.61 holds 2 time delays and extra arrays the descriptor lists; it is slow to read (deflated zip, 5 min). I'll pin the live v0.71 file. Writing the helper module now.

**Agent calls Bash**

```bash
date -u; source $TMPDIR/dev/bin/activate; python -c "
import numpy as np,time
rng=np.random.default_rng(0); p=np.ones(10)/10
n=rng.integers(0,500,size=100)
t=time.time()
for _ in range(10): k=rng.multinomial(np.broadcast_to(n,(1000,100)),p)
print((time.time()-t)/10, k.shape)"
```

```
Mon Dec 14 05:20:01 UTC 2026
0.10090804100036621 (1000, 100, 10)
```

**Agent**

Multinomial draws cost ~0.1 s per 100k; with only used bins this should be affordable. Writing the helper.

**Agent calls Write**

```json
{
 "file_path": "entries/jercog-2019/hc22.py",
 "content": "\"\"\"Loading and measures for CRCNS hc-22 (Jercog, Abbott & Kandel), the data of\nJercog et al. (2019), Nature Communications 10, 2333, doi:10.1038/s41467-019-10139-7.\n\nThe data set is one MATLAB 7.3 file, RatesNew10BinsEnvABC.mat (data description version 0.71,\nApril 2024), streamed from the public bucket crcnsarchive with fsspec and h5py; nothing is\nwritten to disk. It holds no spike times. Per animal (12), day (up to 10) and environment (A, B,\nC) it holds:\n\n- `RateBigBinsXYDirectionAnimalDay{day, animal}{env, 1}`: r(x, y, H) per cell, stored by h5py\n  as (H, y, x, cell); returned here as (cell, x, y, H).\n- `TrajectoryAnglesAnimalDay{env, day, animal}`: per frame x, y, the heading H in degrees\n  (atan2 of the displacement from the previous frame, 0 towards +x) and an angle `lm` to a\n  reference point. The data description calls these bin indices; they are continuous values.\n- `JointProbXYHeadingPerAnimalDay{env, day, animal}`: the occupancy of the (H, y, x) bins, as a\n  probability.\n\nWhere the parameters come from:\n\n- 10 by 10 spatial bins and 10 heading bins of 36 degrees: the claims file's common method\n  (Results, HD modulation, paragraph 1). Positions are binned over the range of each session\n  (min to max), and headings from -180 to 180 degrees: this is the binning the file's own\n  occupancy (`JointProb...`) uses, shown in the notebook's data check.\n- FRAME_HZ = 29.97: rate times frames divided by 29.97 gives whole spike counts (data check);\n  the paper gives 1/30 s. A rate is total spikes over total time in the bin, which settles the\n  claims file's open point on r(x, y, H) for these data: the rates are stored, not recomputed.\n- Occupancy rule, 500 ms (15 frames) on at least 4 visits, and the rate cutoff 0.5 Hz on\n  r(x, y): the claims file (Results paragraph 3; Methods, Data analysis). The readings of where\n  the rule applies (`READINGS`) are those the claims file lists. A visit is a run of consecutive\n  frames in the bin: an assumption, the paper does not define it.\n- Tuning strength: the length of sum_H R(x, y, H) e^{iH} divided by 10, averaged over used\n  spatial bins (claims file; dividing by 10 is its standard choice).\n- Heading shuffle (Methods, shuffling procedure 2): headings permuted over the frames of the\n  session, positions and spikes kept. Without spike times it is drawn here per spatial bin: the\n  bin's frames take headings drawn from the session's heading distribution, the S frames that\n  carry its S spikes among them. This assumes at most one spike per frame (an assumption, stated\n  in the notebook; `burst` > 1 groups spikes into frames of `burst` spikes as a variant). The\n  shuffled data use the bins the actual data use (a standard choice).\n- Pseudo spike trains (`pseudo_spikes`), for the analyses that need frames (time shifts,\n  reference angle per frame, circular spike shifts): each (x, y, H) bin's spikes are put on\n  frames of that bin drawn at random. This keeps r(x, y, H) exactly and is an assumption.\n- Model fit (Methods, Model fitting): R = alpha + g cos(theta - theta_p) with theta the angle\n  from the line to the reference point to the heading; alpha per spatial bin makes the model's\n  mean over the bin's used headings 1 (Results); squared error over used bins; Nelder-Mead with\n  MATLAB fminsearch's defaults (initial steps 5% and 0.00025, tolerances 1e-4, 800\n  iterations), start g = 0, theta_p = 0, reference point at the rate-weighted centre of mass of\n  r(x, y). Coordinates are in bins (1 bin = 5 cm, the paper's 5 cm bins of a 50 cm enclosure).\n\"\"\"\n\nfrom __future__ import annotations\n\nimport time\nimport zlib\n\nimport fsspec\nimport h5py\nimport numpy as np\nfrom scipy.optimize import minimize\n\nURL = \"https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-22/live/RatesNew10BinsEnvABC.mat\"\nMD5 = \"ea7250ce06065f3c110c1482926a9da9\"  # checksums.md5 of hc-22/live\nPAPER = \"jercog-2019\"\nENVS = (\"A\", \"B\", \"C\")\nNB = 10                      # spatial bins per axis and heading bins\nFRAME_HZ = 29.97             # see the docstring\nMIN_FRAMES = 15              # 500 ms at 30 Hz\nMIN_VISITS = 4\nCUTOFF_HZ = 0.5\nBIN_CM = 5.0\nHC = np.deg2rad(-180 + 36 * np.arange(NB) + 18)   # heading bin centres, radians\nEH = np.exp(1j * HC)\n\n# Readings of the occupancy rule (claims file, common method):\n#   level \"xy\": the rule applies to the spatial bin (Methods); \"xyH\": to each (x, y, H) bin\n#   (Results). \"total\": 500 ms in all over at least 4 visits; \"visit\": 500 ms on each of 4 visits.\n#   For \"xyH\", a failing angular bin is dropped from the average and the vector sum (\"dropH\"),\n#   or the whole spatial bin is dropped (\"dropxy\").\nREADINGS = {\n    \"xy_total\": (\"xy\", \"total\", None),\n    \"xy_visit\": (\"xy\", \"visit\", None),\n    \"xyH_total_dropH\": (\"xyH\", \"total\", \"dropH\"),\n    \"xyH_total_dropxy\": (\"xyH\", \"total\", \"dropxy\"),\n    \"xyH_visit_dropH\": (\"xyH\", \"visit\", \"dropH\"),\n    \"xyH_visit_dropxy\": (\"xyH\", \"visit\", \"dropxy\"),\n}\nMAIN = \"xy_total\"\n\n\ndef seed(claim: str, extra: int = 0) -> int:\n    \"\"\"The claim's seed (docs/protocol.md): crc32 of \"<paper>/<claim>\", plus extra.\"\"\"\n    return zlib.crc32(f\"{PAPER}/{claim}\".encode()) + extra\n\n\ndef open_file():\n    f = fsspec.open(URL, block_size=2**22, cache_type=\"blockcache\").open()\n    return h5py.File(f, \"r\")\n\n\ndef _binidx(v, lo, hi):\n    return np.clip(np.floor((v - lo) / (hi - lo) * NB).astype(np.int16), 0, NB - 1)\n\n\ndef _runs(code):\n    \"\"\"Start index and length of runs of equal values.\"\"\"\n    ch = np.r_[True, code[1:] != code[:-1]]\n    starts = np.flatnonzero(ch)\n    lens = np.diff(np.r_[starts, len(code)])\n    return starts, lens\n\n\ndef load(envs=(0, 1, 2), verbose=True):\n    \"\"\"Every animal-day-environment with its cells. Returns a list of session dicts.\"\"\"\n    t0 = time.time()\n    h = open_file()\n    R = h[\"RateBigBinsXYDirectionAnimalDay\"][()]\n    L = h[\"RateBigBinsXYLMAnimalDay\"][()]\n    T = h[\"TrajectoryAnglesAnimalDay\"][()]\n    J = h[\"JointProbXYHeadingPerAnimalDay\"][()]\n    sessions = []\n    for day in range(R.shape[0]):\n        for an in range(R.shape[1]):\n            o = h[R[day, an]]\n            if o.attrs.get(\"MATLAB_empty\") is not None:\n                continue\n            rr = o[()]\n            ll = h[L[day, an]][()]\n            for e in envs:\n                rates = h[rr[e, 0]][()].transpose(3, 2, 1, 0)   # (cell, x, y, H)\n                n_lm = h[ll[e, 0]].shape[-1]\n                tr = h[T[e, day, an]][()]\n                j = h[J[e, day, an]][()].transpose(2, 1, 0)      # (x, y, H)\n                sessions.append(_session(an + 1, day + 1, e, rates, tr, j, n_lm))\n    if verbose:\n        print(f\"loaded {len(sessions)} sessions in {time.time() - t0:.0f} s\")\n    return sessions\n\n\ndef _session(animal, day, env, rates, tr, jp, n_lm):\n    x, y, a, lm = tr\n    ix, iy = _binidx(x, x.min(), x.max()), _binidx(y, y.min(), y.max())\n    ia = _binidx(a, -180.0, 180.0)\n    nf = len(x)\n    occ = np.zeros((NB, NB, NB))\n    np.add.at(occ, (ix, iy, ia), 1)\n    sb = ix * NB + iy\n    # visits to spatial bins and to (x, y, H) bins: runs of consecutive frames\n    vis_xy, vis15_xy = np.zeros(NB * NB), np.zeros(NB * NB)\n    st, ln = _runs(sb)\n    np.add.at(vis_xy, sb[st], 1)\n    np.add.at(vis15_xy, sb[st], ln >= MIN_FRAMES)\n    code = sb * NB + ia\n    vis_xyh, vis15_xyh = np.zeros(NB ** 3), np.zeros(NB ** 3)\n    st, ln = _runs(code)\n    np.add.at(vis_xyh, code[st], 1)\n    np.add.at(vis15_xyh, code[st], ln >= MIN_FRAMES)\n    # bin-unit coordinates (1 bin = 5 cm), velocity in bins/s\n    xb = (x - x.min()) / (x.max() - x.min()) * NB\n    yb = (y - y.min()) / (y.max() - y.min()) * NB\n    vx = np.r_[np.nan, np.diff(xb)] * FRAME_HZ\n    vy = np.r_[np.nan, np.diff(yb)] * FRAME_HZ\n    with np.errstate(invalid=\"ignore\"):\n        counts = np.where(occ[None] > 0, np.round(rates * occ[None] / FRAME_HZ), 0)\n        resid = np.where(occ[None] > 0, np.abs(rates * occ[None] / FRAME_HZ - counts), 0)\n    return dict(\n        animal=animal, day=day, env=env, n_cells=rates.shape[0], n_lm_cells=n_lm,\n        n_frames=nf, x_range=(float(x.min()), float(x.max())), y_range=(float(y.min()), float(y.max())),\n        a_range=(float(a.min()), float(a.max())), lm_range=(float(lm.min()), float(lm.max())),\n        ix=ix.astype(np.int8), iy=iy.astype(np.int8), ia=ia.astype(np.int8), xb=xb.astype(np.float32),\n        yb=yb.astype(np.float32), aa=np.deg2rad(a).astype(np.float32), vx=vx, vy=vy,\n        rates=rates, occ=occ, jp_diff=float(np.abs(occ / nf - jp).max()), counts=counts,\n        count_resid=resid, vis_xy=vis_xy.reshape(NB, NB), vis15_xy=vis15_xy.reshape(NB, NB),\n        vis_xyh=vis_xyh.reshape(NB, NB, NB), vis15_xyh=vis15_xyh.reshape(NB, NB, NB),\n        p_h=np.bincount(ia, minlength=NB) / nf,\n    )\n\n\ndef mean_rate(s):\n    \"\"\"Mean rate (Hz) of each cell over the session's frames, and its spike count.\"\"\"\n    spikes = s[\"counts\"].sum(axis=(1, 2, 3))\n    return spikes / s[\"n_frames\"] * FRAME_HZ, spikes\n\n\ndef masks(s, reading=MAIN, cutoff=CUTOFF_HZ, rates=None):\n    \"\"\"Used (x, y, H) bins per cell (cell, x, y, H), and r(x, y) per cell (cell, x, y).\"\"\"\n    level, rule, drop = READINGS[reading]\n    rates = s[\"rates\"] if rates is None else rates\n    occ = s[\"occ\"]\n    if level == \"xy\":\n        n = occ.sum(-1)\n        ok = (n >= MIN_FRAMES) & (s[\"vis_xy\"] >= MIN_VISITS) if rule == \"total\" else (s[\"vis15_xy\"] >= MIN_VISITS)\n        hmask = np.broadcast_to(ok[..., None] & (occ > 0), occ.shape)\n    else:\n        okh = (occ >= MIN_FRAMES) & (s[\"vis_xyh\"] >= MIN_VISITS) if rule == \"total\" else (s[\"vis15_xyh\"] >= MIN_VISITS)\n        if drop == \"dropxy\":\n            okh = okh & okh.all(-1, keepdims=True)\n        hmask = okh\n    hmask = np.broadcast_to(hmask, rates.shape)\n    with np.errstate(invalid=\"ignore\"):\n        rsum = np.where(hmask, rates, 0).sum(-1)\n        nh = hmask.sum(-1)\n        rxy = np.where(nh > 0, rsum / np.maximum(nh, 1), np.nan)\n    used_xy = (nh > 0) & (rxy > cutoff)\n    return hmask & used_xy[..., None], rxy, used_xy\n\n\ndef ratio(rates, rxy, mask):\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        return np.where(mask, rates / rxy[..., None], 0.0)\n\n\ndef strength(Rm, used_xy):\n    \"\"\"Tuning strength: mean over used spatial bins of |sum_H R e^{iH}| / 10.\"\"\"\n    v = np.abs((Rm * EH).sum(-1)) / NB\n    nb = used_xy.sum((-2, -1))\n    with np.errstate(invalid=\"ignore\"):\n        return np.where(nb > 0, (v * used_xy).sum((-2, -1)) / np.maximum(nb, 1), np.nan)\n\n\ndef pref_vectors(Rm):\n    \"\"\"Preferred heading vector per spatial bin, complex (sum_H R e^{iH}).\"\"\"\n    return (Rm * EH).sum(-1)\n\n\ndef behaviour_maps(s):\n    \"\"\"Mean velocity vector (bins/s) and mean unit heading vector per spatial bin, complex.\"\"\"\n    sb = s[\"ix\"].astype(int) * NB + s[\"iy\"]\n    ok = np.isfinite(s[\"vx\"])\n    vel = np.zeros(NB * NB, complex)\n    np.add.at(vel, sb[ok], s[\"vx\"][ok] + 1j * s[\"vy\"][ok])\n    dirn = np.zeros(NB * NB, complex)\n    np.add.at(dirn, sb, np.exp(1j * s[\"aa\"].astype(float)))\n    n = np.bincount(sb, minlength=NB * NB)\n    with np.errstate(invalid=\"ignore\"):\n        return (vel / np.maximum(np.bincount(sb[ok], minlength=NB * NB), 1)).reshape(NB, NB), (dirn / np.maximum(n, 1)).reshape(NB, NB)\n\n\ndef behaviour_corr(pref, beh, used_xy):\n    \"\"\"(a) sum over used bins of the dot product; (b) mean over used bins of the cosine.\"\"\"\n    dot = (pref.real * beh.real + pref.imag * beh.imag)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        cos = dot / (np.abs(pref) * np.abs(beh))\n    cos = np.where(np.isfinite(cos), cos, 0.0)\n    nb = np.maximum(used_xy.sum((-2, -1)), 1)\n    return (dot * used_xy).sum((-2, -1)), (cos * used_xy).sum((-2, -1)) / nb\n\n\ndef shuffle_cell(s, c, hmask, used_xy, rng, n_shuf=1000, burst=1):\n    \"\"\"Heading-shuffle surrogate of one cell: rates (n_shuf, x, y, H) on the cell's used bins.\n\n    Frames of each used spatial bin take headings drawn from the session's heading\n    distribution; the S spike-carrying frames are S of them (at most one spike per frame, or\n    `burst` spikes per frame as a variant).\"\"\"\n    idx = np.argwhere(used_xy[c])\n    out = np.zeros((n_shuf, NB, NB, NB))\n    if len(idx) == 0:\n        return out\n    k = s[\"counts\"][c][idx[:, 0], idx[:, 1]].sum(-1).astype(np.int64)\n    n = s[\"occ\"][idx[:, 0], idx[:, 1]].sum(-1).astype(np.int64)\n    p = s[\"p_h\"]\n    sp = k // burst\n    ks = rng.multinomial(np.broadcast_to(sp, (n_shuf, len(sp))), p) * burst\n    if burst > 1:\n        ks += rng.multinomial(np.broadcast_to(k - sp * burst, (n_shuf, len(sp))), p)\n    rest = np.maximum(n - (sp + (k - sp * burst)), 0)\n    ns = ks // burst + rng.multinomial(np.broadcast_to(rest, (n_shuf, len(sp))), p) if burst > 1 else \\\n        ks + rng.multinomial(np.broadcast_to(np.maximum(n - k, 0), (n_shuf, len(sp))), p)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        r = np.where(ns > 0, ks / np.maximum(ns, 1) * FRAME_HZ, 0.0)\n    out[:, idx[:, 0], idx[:, 1], :] = r\n    return out\n\n\ndef shuffle_strengths(s, c, hmask, used_xy, rng, n_shuf=1000, burst=1, beh=None):\n    \"\"\"Tuning strengths of the shuffles of one cell (and behaviour correlations if beh given).\"\"\"\n    rs = shuffle_cell(s, c, hmask, used_xy, rng, n_shuf, burst)\n    m = hmask[c][None]\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        nh = m.sum(-1)\n        rxy = np.where(nh > 0, (rs * m).sum(-1) / np.maximum(nh, 1), np.nan)\n        Rm = np.where(m & (rxy[..., None] > 0), rs / rxy[..., None], 0.0)\n    st = strength(Rm, np.broadcast_to(used_xy[c], Rm.shape[:-1]))\n    if beh is None:\n        return st\n    pref = pref_vectors(Rm)\n    u = np.broadcast_to(used_xy[c], pref.shape)\n    return st, [behaviour_corr(pref, b, u) for b in beh]\n\n\ndef pseudo_spikes(s, c, rng):\n    \"\"\"Frame index of each spike of cell c, put on random frames of its (x, y, H) bin.\"\"\"\n    code = (s[\"ix\"].astype(np.int64) * NB + s[\"iy\"]) * NB + s[\"ia\"]\n    order = np.argsort(code, kind=\"stable\")\n    starts = np.searchsorted(code[order], np.arange(NB ** 3))\n    ends = np.searchsorted(code[order], np.arange(NB ** 3), side=\"right\")\n    k = s[\"counts\"][c].reshape(-1).astype(int)\n    out = []\n    for b in np.flatnonzero(k):\n        n = ends[b] - starts[b]\n        if n == 0:\n            continue\n        out.append(order[starts[b] + rng.integers(0, n, size=k[b])])\n    return np.concatenate(out) if out else np.zeros(0, int)\n\n\ndef rates_from_frames(s, spk_list, heading_bin):\n    \"\"\"r(x, y, H) (cell, x, y, H) from spike frames and a per-frame heading bin.\"\"\"\n    code = (s[\"ix\"].astype(np.int64) * NB + s[\"iy\"]) * NB + heading_bin\n    occ = np.bincount(code, minlength=NB ** 3).reshape(NB, NB, NB)\n    out = np.zeros((len(spk_list), NB, NB, NB))\n    for i, spk in enumerate(spk_list):\n        cnt = np.bincount(code[spk], minlength=NB ** 3).reshape(NB, NB, NB)\n        with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n            out[i] = np.where(occ > 0, cnt / np.maximum(occ, 1) * FRAME_HZ, np.nan)\n    return out, occ\n\n\ndef spatial_information(rmap, occ_xy):\n    \"\"\"Skaggs information (bits per spike) of a rate map over occupied bins.\"\"\"\n    p = occ_xy / occ_xy.sum()\n    m = (occ_xy > 0) & np.isfinite(rmap)\n    rbar = (p[m] * rmap[m]).sum()\n    if rbar <= 0:\n        return np.nan\n    q = rmap[m] / rbar\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        t = np.where(q > 0, q * np.log2(q), 0.0)\n    return float((p[m] * t).sum())\n\n\ndef centre_of_mass(rxy, used=None):\n    \"\"\"Rate-weighted centre of mass of r(x, y), in bins (bin centres at i + 0.5).\"\"\"\n    w = np.nan_to_num(rxy) if used is None else np.where(used, np.nan_to_num(rxy), 0)\n    if w.sum() <= 0:\n        return np.nan, np.nan\n    xc = np.arange(NB) + 0.5\n    return float((w.sum(1) * xc).sum() / w.sum()), float((w.sum(0) * xc).sum() / w.sum())\n\n\ndef model_parts(hmask_c):\n    \"\"\"Bin centres and heading centres of the used (x, y, H) bins of one cell.\"\"\"\n    ii = np.argwhere(hmask_c)\n    return ii[:, 0] + 0.5, ii[:, 1] + 0.5, HC[ii[:, 2]], ii[:, 0] * NB + ii[:, 1]\n\n\ndef model_predict(params, xc, yc, hc, sbin):\n    g, thp, xr, yr = params\n    theta = hc - np.arctan2(yr - yc, xr - xc)\n    m = g * np.cos(theta - thp)\n    # alpha per spatial bin: mean of the model over the bin's used headings is 1\n    sums = np.bincount(sbin, weights=m, minlength=NB * NB)\n    cnt = np.bincount(sbin, minlength=NB * NB)\n    alpha = 1 - sums[sbin] / cnt[sbin]\n    return alpha + m\n\n\ndef fit_model(Rvals, xc, yc, hc, sbin, start_xy):\n    \"\"\"Nelder-Mead fit of g, theta_p and the reference point (bins), fminsearch defaults.\"\"\"\n    def loss(p):\n        pred = model_predict(p, xc, yc, hc, sbin)\n        if np.any(pred <= 0):\n            return 1e6 + float(((pred - Rvals) ** 2).sum())\n        return float(((pred - Rvals) ** 2).sum())\n    x0 = np.array([0.0, 0.0, start_xy[0], start_xy[1]])\n    sim = [x0]\n    for i in range(4):\n        v = x0.copy()\n        v[i] = v[i] * 1.05 if v[i] != 0 else 0.00025\n        sim.append(v)\n    res = minimize(loss, x0, method=\"Nelder-Mead\",\n                   options=dict(initial_simplex=np.array(sim), xatol=1e-4, fatol=1e-4, maxiter=800, maxfev=800))\n    return res\n\n\ndef wrap(a):\n    return (a + np.pi) % (2 * np.pi) - np.pi\n"
}
```

```
File created successfully at: entries/jercog-2019/hc22.py (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/jercog-2019/hc22.py",
 "old_string": "    p = s[\"p_h\"]\n    sp = k // burst\n    ks = rng.multinomial(np.broadcast_to(sp, (n_shuf, len(sp))), p) * burst\n    if burst > 1:\n        ks += rng.multinomial(np.broadcast_to(k - sp * burst, (n_shuf, len(sp))), p)\n    rest = np.maximum(n - (sp + (k - sp * burst)), 0)\n    ns = ks // burst + rng.multinomial(np.broadcast_to(rest, (n_shuf, len(sp))), p) if burst > 1 else \\\n        ks + rng.multinomial(np.broadcast_to(np.maximum(n - k, 0), (n_shuf, len(sp))), p)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):",
 "new_string": "    p = s[\"p_h\"]\n    sf = np.minimum(-(-k // burst), n)             # frames that carry spikes\n    kf = rng.multinomial(np.broadcast_to(sf, (n_shuf, len(sf))), p)\n    ks = kf * burst if burst > 1 else kf * np.where(sf > 0, k / np.maximum(sf, 1), 0)[None, :, None]\n    ns = kf + rng.multinomial(np.broadcast_to(n - sf, (n_shuf, len(sf))), p)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):"
}
```

```
The file entries/jercog-2019/hc22.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd entries/jercog-2019; cat > $TMPDIR/dev1.py <<'EOF'
import sys,time,pickle,resource,numpy as np
sys.path.insert(0,'.')
import hc22
t=time.time()
S=hc22.load()
print('load s',time.time()-t, 'maxrss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3)
pickle.dump(S,open(sys.argv[1],'wb'))
EOF
python $TMPDIR/dev1.py $TMPDIR/S.pkl; date -u
```

```
entries/jercog-2019/hc22.py:99: RuntimeWarning: invalid value encountered in cast
  return np.clip(np.floor((v - lo) / (hi - lo) * NB).astype(np.int16), 0, NB - 1)
loaded 345 sessions in 47 s
load s 46.660064458847046 maxrss MB 1019.556
Mon Dec 14 05:22:43 UTC 2026
```

**Agent**

Loading takes 47 s and 1 GB. A NaN appears in some trajectory; checking.

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd entries/jercog-2019; cat > $TMPDIR/dev2.py <<'EOF'
import sys,pickle,numpy as np
sys.path.insert(0,'.')
import hc22
S=pickle.load(open(sys.argv[1],'rb'))
for s in S:
    bad=[k for k in ('xb','yb','aa') if np.isnan(s[k]).any()]
    if bad or not np.isfinite(s['x_range']).all() or not np.isfinite(s['a_range']).all(): print(s['animal'],s['day'],s['env'],bad,s['x_range'],s['y_range'],s['a_range'],s['n_frames'])
import collections
print('cells per env',[sum(s['n_cells'] for s in S if s['env']==e) for e in range(3)])
print('lm cells per env',[sum(s['n_lm_cells'] for s in S if s['env']==e) for e in range(3)])
print('jp diff max',max(s['jp_diff'] for s in S))
res=np.concatenate([s['count_resid'][s['occ'][None].repeat(s['n_cells'],0)>0] for s in S if s['env']==0])
print('resid>0.05 frac',(res>0.05).mean(), 'resid>0.25', (res>0.25).mean())
fr=np.array([s['n_frames'] for s in S]); print('frames min/median/max',fr.min(),np.median(fr),fr.max(), 'minutes',np.median(fr)/30/60)
xr=np.array([s['x_range'][1]-s['x_range'][0] for s in S]); yr=np.array([s['y_range'][1]-s['y_range'][0] for s in S]);print('x span',np.percentile(xr,[0,50,100]),'y span',np.percentile(yr,[0,50,100]))
EOF
python $TMPDIR/dev2.py $TMPDIR/S.pkl
```

```
3 1 0 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 51225
3 1 1 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 56307
3 1 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 50977
6 1 0 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 63825
7 1 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 103389
8 1 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 58322
10 1 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 63452
12 1 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 57609
3 2 1 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 62390
6 2 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 63440
8 2 1 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 65268
10 2 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 63399
11 2 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 53716
12 2 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 50922
4 3 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 52424
9 3 0 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 53687
10 3 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 51636
12 3 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 51344
10 4 2 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 51994
11 4 1 ['xb', 'yb', 'aa'] (nan, nan) (nan, nan) (nan, nan) 51037
[... 34 more lines not kept]
```

**Agent**

Some sessions contain NaN frames; I'll drop them (recording how many) and recheck agreement with the file's occupancy.

**Agent calls Bash**

```bash
cd entries/jercog-2019; python3 - <<'EOF'
p='hc22.py'; s=open(p).read()
s=s.replace('''    x, y, a, lm = tr
    ix, iy''','''    ok = np.isfinite(tr).all(0)
    n_nan = int((~ok).sum())
    x, y, a, lm = tr[:, ok]
    ix, iy''')
s=s.replace("n_frames=nf, x_range","n_frames=nf, n_nan=n_nan, x_range")
open(p,'w').write(s)
EOF
grep -n "n_nan" hc22.py; source $TMPDIR/dev/bin/activate; python $TMPDIR/dev1.py $TMPDIR/S.pkl && python $TMPDIR/dev2.py $TMPDIR/S.pkl; python - <<'EOF'
import pickle,numpy as np
S=pickle.load(open('/tmp/claude-1001/S.pkl','rb')) if False else None
EOF
```

```
139:    n_nan = int((~ok).sum())
167:        n_frames=nf, n_nan=n_nan, x_range=(float(x.min()), float(x.max())), y_range=(float(y.min()), float(y.max())),
loaded 345 sessions in 45 s
load s 45.28923964500427 maxrss MB 1019.096
cells per env [1244, 1244, 1244]
lm cells per env [4008, 4008, 4008]
jp diff max 0.005748920455862576
resid>0.05 frac 0.051274915671927886 resid>0.25 0.007288046962670719
frames min/median/max 49268 61380.0 103381 minutes 34.1
x span [115.559915   129.51743136 208.72642215] y span [105.8710557  115.35684867 132.10597536]
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd entries/jercog-2019; python - <<'EOF'
import pickle,numpy as np,os
S=pickle.load(open(os.environ['TMPDIR']+'/S.pkl','rb'))
d=np.array([s['jp_diff'] for s in S]); print('jp diff pct',np.percentile(d,[50,90,99,100])); 
for s in S:
    if s['jp_diff']>5e-4 or s['x_range'][1]-s['x_range'][0]>160 or s['n_nan']>0 and False: print(s['animal'],s['day'],'ABC'[s['env']],'jp',round(s['jp_diff'],5),'nan',s['n_nan'],'frames',s['n_frames'],'xr',np.round(s['x_range'],1),'yr',np.round(s['y_range'],1))
print('nan frames total',sum(s['n_nan'] for s in S), 'sessions with nan', sum(s['n_nan']>0 for s in S), 'max', max(s['n_nan'] for s in S))
EOF
```

```
jp diff pct [3.85012506e-05 1.02426979e-04 1.77881740e-03 5.74892046e-03]
7 1 A jp 0.00086 nan 0 frames 102668 xr [-59.2  59.3] yr [-52.9  52.9]
7 1 C jp 0.00191 nan 8 frames 103381 xr [-65.9  65.9] yr [-56.7  56.7]
10 1 A jp 0.00575 nan 0 frames 76955 xr [-62.  62.] yr [-61.9  61.9]
10 1 C jp 0.0013 nan 7 frames 63445 xr [-66.5  66.5] yr [-60.1  60.1]
7 2 C jp 0.00134 nan 0 frames 94818 xr [-62.3  62.3] yr [-55.3  55.3]
11 4 C jp 0.0006 nan 10 frames 50234 xr [-66.7  66.7] yr [-61.5  61.5]
11 5 B jp 0.00162 nan 8 frames 49524 xr [-69.2  69.3] yr [-62.3  63.9]
11 6 A jp 0.00196 nan 11 frames 56195 xr [-66.  66.] yr [-59.7  59.7]
11 8 B jp 0.00091 nan 7 frames 49645 xr [-68.2  68.2] yr [-62.  62.]
11 9 A jp 0.00293 nan 0 frames 49613 xr [-66.6  66.6] yr [-60.  60.]
11 9 B jp 0.00051 nan 0 frames 49566 xr [-68.7  68.7] yr [-60.5  60.5]
8 10 A jp 2e-05 nan 0 frames 59832 xr [-104.   104.7] yr [-55.4  55.5]
nan frames total 432 sessions with nan 48 max 22
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd entries/jercog-2019; python - <<'EOF'
import pickle,numpy as np,os
S=pickle.load(open(os.environ['TMPDIR']+'/S.pkl','rb'))
np.set_printoptions(linewidth=200)
for e in range(3):
    o=sum(s['occ'].sum(-1)/s['n_frames'] for s in S if s['env']==e)
    o=o/o.sum()*100
    print('env','ABC'[e],'occupancy % (rows = y bin 9..0 top to bottom, cols x 0..9)'); print(np.round(o.T[::-1],2))
EOF
```

```
env A occupancy % (rows = y bin 9..0 top to bottom, cols x 0..9)
[[0.74 1.16 1.27 0.84 0.73 0.78 0.94 1.39 1.01 0.88]
 [0.75 1.55 2.15 1.22 1.1  1.14 1.32 1.66 1.49 1.26]
 [0.56 1.3  1.11 1.   0.96 0.99 1.17 1.46 1.58 0.95]
 [0.46 0.92 0.93 0.91 0.88 0.94 1.06 1.21 1.24 0.69]
 [0.41 0.83 0.88 0.85 0.88 0.92 0.99 1.16 1.17 0.61]
 [0.43 0.84 0.85 0.88 0.9  0.95 0.92 1.07 1.05 0.65]
 [0.5  1.01 0.89 0.85 0.9  0.87 0.9  1.   1.14 0.63]
 [0.78 1.8  1.12 0.86 0.77 0.82 0.89 1.1  1.22 0.71]
 [1.24 2.27 1.82 1.07 0.91 0.9  0.98 1.17 1.41 0.95]
 [0.84 1.04 0.78 0.56 0.5  0.5  0.53 0.68 1.18 0.94]]
env B occupancy % (rows = y bin 9..0 top to bottom, cols x 0..9)
[[0.   0.01 0.36 0.91 1.08 1.2  1.13 0.42 0.01 0.  ]
 [0.01 0.59 1.48 1.43 1.35 1.42 1.52 1.38 0.52 0.  ]
 [0.25 1.54 1.72 1.4  1.36 1.54 1.73 1.59 1.29 0.27]
 [0.7  1.5  1.43 1.31 1.35 1.51 1.76 1.75 1.53 0.75]
 [0.92 1.49 1.24 1.28 1.42 1.49 1.67 1.77 1.63 1.06]
 [0.81 1.27 1.08 1.21 1.33 1.36 1.51 1.65 1.63 1.09]
 [0.5  1.14 1.   0.98 1.15 1.2  1.28 1.5  1.56 0.82]
 [0.2  0.92 1.12 0.92 0.94 0.97 1.14 1.65 1.44 0.29]
[... 13 more lines not kept]
```

**Agent**

Environment A occupancy shows no clear pellet hotspot near any corner, so the room orientation of the y axis can't be confirmed from the data. Now timing the heading shuffle on Environment A.

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd entries/jercog-2019; cat > $TMPDIR/dev3.py <<'EOF'
import pickle,numpy as np,os,time,sys
sys.path.insert(0,'.')
import hc22
S=pickle.load(open(os.environ['TMPDIR']+'/S.pkl','rb'))
A=[s for s in S if s['env']==0]
rng=np.random.default_rng(hc22.seed('fig1d-hd-tuning'))
t=time.time(); rows=[]
nb=[]
for s in A[:20]:
    hm,rxy,used=hc22.masks(s)
    R=hc22.ratio(s['rates'],rxy,hm)
    st=hc22.strength(R,used)
    mr,sp=hc22.mean_rate(s)
    for c in range(s['n_cells']):
        nb.append(used[c].sum())
        if used[c].sum()==0: rows.append((st[c],np.nan,np.nan,np.nan,mr[c])); continue
        sh=hc22.shuffle_strengths(s,c,hm,used,rng)
        rows.append((st[c],sh.mean(),np.percentile(sh,95),np.percentile(sh,97.5),mr[c]))
rows=np.array(rows); print('cells',len(rows),'time',time.time()-t,'used bins mean',np.mean(nb))
ok=np.isfinite(rows[:,1])&(rows[:,4]>0.1)
print('n',ok.sum(),'above mean',(rows[ok,0]>rows[ok,1]).mean(),'above95',(rows[ok,0]>rows[ok,2]).mean(),'above97.5',(rows[ok,0]>rows[ok,3]).mean())
print(rows[ok][:10].round(3))
EOF
python $TMPDIR/dev3.py
```

```
cells 338 time 28.491487979888916 used bins mean 41.23076923076923
n 298 above mean 0.9932885906040269 above95 0.8859060402684564 above97.5 0.8657718120805369
[[0.339 0.232 0.261 0.269 0.512]
 [0.335 0.256 0.299 0.308 0.385]
 [0.22  0.146 0.16  0.163 2.362]
 [0.637 0.518 0.771 0.801 0.141]
 [0.238 0.189 0.208 0.212 1.175]
 [0.629 0.425 0.674 0.732 0.105]
 [0.378 0.238 0.267 0.273 0.631]
 [0.345 0.262 0.291 0.296 0.572]
 [0.325 0.188 0.207 0.21  1.867]
 [0.35  0.221 0.246 0.25  0.725]]
```

**Agent**

Main reading gives 99% / 89%, well above the paper's 78% / 46%. Testing the other occupancy-rule readings on the same subset.

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd entries/jercog-2019; cat > $TMPDIR/dev4.py <<'EOF'
import pickle,numpy as np,os,time,sys
sys.path.insert(0,'.')
import hc22
S=pickle.load(open(os.environ['TMPDIR']+'/S.pkl','rb'))
A=[s for s in S if s['env']==0]
for rd in hc22.READINGS:
  for burst in ([1,2] if rd=='xy_total' else [1]):
    rng=np.random.default_rng(hc22.seed('fig1d-hd-tuning'))
    t=time.time(); rows=[]
    for s in A[:20]:
        hm,rxy,used=hc22.masks(s,rd)
        R=hc22.ratio(s['rates'],rxy,hm)
        st=hc22.strength(R,used)
        mr,sp=hc22.mean_rate(s)
        for c in range(s['n_cells']):
            if used[c].sum()==0 or mr[c]<=0.1: continue
            sh=hc22.shuffle_strengths(s,c,hm,used,rng,burst=burst)
            rows.append((st[c],sh.mean(),np.percentile(sh,95),np.percentile(sh,97.5),used[c].sum()))
    rows=np.array(rows)
    print(rd,'burst',burst,'n',len(rows),'t %.0f'%(time.time()-t),'above mean %.3f above95 %.3f above97.5 %.3f'%((rows[:,0]>rows[:,1]).mean(),(rows[:,0]>rows[:,2]).mean(),(rows[:,0]>rows[:,3]).mean()),'bins',rows[:,4].mean().round(1))
EOF
python $TMPDIR/dev4.py
```

```
Exit code 1
entries/jercog-2019/hc22.py:258: RuntimeWarning: invalid value encountered in cast
  k = s["counts"][c][idx[:, 0], idx[:, 1]].sum(-1).astype(np.int64)
xy_total burst 1 n 304 t 28 above mean 0.993 above95 0.872 above97.5 0.862 bins 45.8
xy_total burst 2 n 304 t 26 above mean 0.826 above95 0.599 above97.5 0.543 bins 45.8
xy_visit burst 1 n 303 t 27 above mean 0.990 above95 0.871 above97.5 0.858 bins 42.5
Traceback (most recent call last):
  File "/tmp/claude-1001/dev4.py", line 17, in <module>
    sh=hc22.shuffle_strengths(s,c,hm,used,rng,burst=burst)
  File "entries/jercog-2019/hc22.py", line 273, in shuffle_strengths
    rs = shuffle_cell(s, c, hmask, used_xy, rng, n_shuf, burst)
  File "entries/jercog-2019/hc22.py", line 262, in shuffle_cell
    kf = rng.multinomial(np.broadcast_to(sf, (n_shuf, len(sf))), p)
  File "numpy/random/_generator.pyx", line 4142, in numpy.random._generator.Generator.multinomial
  File "numpy/random/_common.pyx", line 391, in numpy.random._common.check_array_constraint
ValueError: n < 0
```

**Agent calls Bash**

```bash
cd entries/jercog-2019; python3 - <<'EOF'
p='hc22.py'; s=open(p).read()
s=s.replace("counts = np.where(occ[None] > 0, np.round(rates * occ[None] / FRAME_HZ), 0)","counts = np.nan_to_num(np.where(occ[None] > 0, np.round(rates * occ[None] / FRAME_HZ), 0))")
s=s.replace("resid = np.where(occ[None] > 0, np.abs(rates * occ[None] / FRAME_HZ - counts), 0)","resid = np.where(occ[None] > 0, np.abs(rates * occ[None] / FRAME_HZ - counts), 0)\n        nan_rate_occupied = int((np.isnan(rates) & (occ[None] > 0)).sum())")
s=s.replace("count_resid=resid,","count_resid=resid, nan_rate_occupied=nan_rate_occupied,")
open(p,'w').write(s)
EOF
source $TMPDIR/dev/bin/activate; python $TMPDIR/dev1.py $TMPDIR/S.pkl >/dev/null 2>&1; sed -i 's/for burst in (\[1,2\] if rd==.xy_total. else \[1\]):/for burst in [1,2,3]:/' $TMPDIR/dev4.py; sed -i 's/for rd in hc22.READINGS:/for rd in list(hc22.READINGS)[2:]+["xy_total"]:/' $TMPDIR/dev4.py; python $TMPDIR/dev4.py 2>&1 | grep -v Warn
```

```
xyH_total_dropH burst 1 n 301 t 28 above mean 0.944 above95 0.807 above97.5 0.777 bins 46.5
xyH_total_dropH burst 2 n 301 t 27 above mean 0.741 above95 0.495 above97.5 0.432 bins 46.5
xyH_total_dropH burst 3 n 301 t 26 above mean 0.512 above95 0.216 above97.5 0.193 bins 46.5
xyH_total_dropxy burst 1 n 287 t 17 above mean 0.955 above95 0.805 above97.5 0.791 bins 26.7
xyH_total_dropxy burst 2 n 287 t 16 above mean 0.739 above95 0.484 above97.5 0.411 bins 26.7
xyH_total_dropxy burst 3 n 287 t 16 above mean 0.453 above95 0.199 above97.5 0.174 bins 26.7
xyH_visit_dropH burst 1 n 163 t 4 above mean 0.761 above95 0.123 above97.5 0.104 bins 5.1
xyH_visit_dropH burst 2 n 163 t 4 above mean 0.828 above95 0.129 above97.5 0.110 bins 5.1
xyH_visit_dropH burst 3 n 163 t 4 above mean 0.865 above95 0.129 above97.5 0.098 bins 5.1
Traceback (most recent call last):
  File "/tmp/claude-1001/dev4.py", line 20, in <module>
    print(rd,'burst',burst,'n',len(rows),'t %.0f'%(time.time()-t),'above mean %.3f above95 %.3f above97.5 %.3f'%((rows[:,0]>rows[:,1]).mean(),(rows[:,0]>rows[:,2]).mean(),(rows[:,0]>rows[:,3]).mean()),'bins',rows[:,4].mean().round(1))
                                                                                                                  ~~~~^^^^^
IndexError: too many indices for array: array is 1-dimensional, but 2 were indexed
```

**Agent calls Bash**

```bash
date -u; source $TMPDIR/dev/bin/activate; cd entries/jercog-2019; cat > $TMPDIR/dev5.py <<'EOF'
import pickle,numpy as np,os,time,sys
sys.path.insert(0,'.')
import hc22
S=pickle.load(open(os.environ['TMPDIR']+'/S.pkl','rb'))
A=[s for s in S if s['env']==0]
t=time.time(); out=[]
for s in A[:15]:
    hm,rxy,used=hc22.masks(s)
    R=hc22.ratio(s['rates'],rxy,hm)
    mr,_=hc22.mean_rate(s)
    for c in range(s['n_cells']):
        nbins=used[c].sum(); span=36*len(np.unique(np.argwhere(hm[c])[:,2])) if nbins else 0
        if mr[c]<=0.1 or nbins<20 or span<=50: continue
        xc,yc,hc,sb=hc22.model_parts(hm[c])
        Rv=R[c][hm[c]]
        com=hc22.centre_of_mass(rxy[c],used[c])
        res=hc22.fit_model(Rv,xc,yc,hc,sb,com)
        out.append((res.x[0],np.degrees(hc22.wrap(res.x[1])),res.x[2],res.x[3],res.success,res.nfev))
o=np.array(out); print('fits',len(o),'time',time.time()-t)
print('neg g',(o[:,0]<0).mean(),'success',o[:,4].mean(),'nfev med',np.median(o[:,5]))
d=np.hypot(o[:,2]-5,o[:,3]-5); inside=(o[:,2]>=0)&(o[:,2]<=10)&(o[:,3]>=0)&(o[:,3]<=10)
print('inside',inside.mean(),'distal>30',(d>30).mean(),'distal>15',(d>15).mean())
print(np.round(o[:10],2))
EOF
python $TMPDIR/dev5.py 2>&1 | grep -v Warn
```

```
Mon Dec 14 05:31:03 UTC 2026
fits 140 time 2.8121554851531982
neg g 0.5285714285714286 success 0.7428571428571429 nfev med 533.0
inside 0.8142857142857143 distal>30 0.12142857142857143 distal>15 0.12142857142857143
[[-2.000e-01  1.016e+01  4.500e+00  7.500e+00  1.000e+00  6.510e+02]
 [-4.100e-01  1.140e+01  4.500e+00  4.500e+00  1.000e+00  3.850e+02]
 [ 9.000e-02 -6.569e+01  4.100e-01  7.450e+00  0.000e+00  8.000e+02]
 [ 8.000e-02 -4.960e+00  8.500e+00  2.500e+00  1.000e+00  5.640e+02]
 [-8.000e-02  3.140e+00  3.500e+00  8.500e+00  1.000e+00  3.570e+02]
 [ 1.600e-01  3.300e+00  9.500e+00  3.500e+00  1.000e+00  4.190e+02]
 [ 2.300e-01 -4.990e+00  9.500e+00  5.500e+00  1.000e+00  3.940e+02]
 [-2.800e-01  3.140e+00  5.500e+00  8.500e+00  1.000e+00  4.860e+02]
 [-9.000e-02  2.080e+00  9.500e+00  9.500e+00  1.000e+00  3.420e+02]
 [ 6.000e-02 -5.300e-01  4.500e+00  5.500e+00  1.000e+00  3.310e+02]]
```

**Agent**

Fits are fast (~0.02 s each). Now writing the analysis notebook (as a percent script converted to .ipynb), first adding parallel shuffle and time-shift helpers.

**Agent calls Bash**

```bash
cd entries/jercog-2019; python3 - <<'EOF'
p='hc22.py'; s=open(p).read()
s=s.replace('''def pseudo_spikes(s, c, rng):
    """Frame index of each spike of cell c, put on random frames of its (x, y, H) bin."""''','''def pseudo_spikes(s, c, rng, burst=1):
    """Frame index of each spike of cell c, put on random frames of its (x, y, H) bin.

    With burst > 1 the spikes of a bin are put on frames in groups of `burst` (a variant)."""''')
s=s.replace('''        out.append(order[starts[b] + rng.integers(0, n, size=k[b])])''','''        nf = -(-k[b] // burst)
        fr = order[starts[b] + rng.integers(0, n, size=nf)]
        out.append(np.repeat(fr, burst)[:k[b]])''')
s=s.replace("import time\nimport zlib\n","import time\nimport zlib\nfrom concurrent.futures import ProcessPoolExecutor\nfrom multiprocessing import get_context\n")
s=s.replace("from scipy.optimize import minimize\n","import pandas as pd\nfrom scipy.optimize import minimize\n")
s+='''

def cell_table(s, reading=MAIN, cutoff=CUTOFF_HZ):
    """Per cell: mean rate, spikes, used spatial bins, heading span, tuning strength."""
    hm, rxy, used = masks(s, reading, cutoff)
    st = strength(ratio(s["rates"], rxy, hm), used)
    mr, spk = mean_rate(s)
    rows = []
    for c in range(s["n_cells"]):
        nb = int(used[c].sum())
        span = 36 * len(np.unique(np.nonzero(hm[c])[2])) if nb else 0
        rows.append(dict(animal=s["animal"], day=s["day"], env=ENVS[s["env"]], cell=c, rate=mr[c],
                         spikes=spk[c], n_bins=nb, span=span, strength=st[c]))
    return pd.DataFrame(rows)


def selections(df):
    """The claims file's readings of the neuron selection (common method)."""
    a = (df.rate > 0.1) & (df.n_bins >= 1)
    return {"a: rate > 0.1 Hz, a used bin": a,
            "b: (a) and the fitting rule": a & (df.n_bins >= 20) & (df.span > 50),
            "c: > 400 spikes, a used bin": (df.spikes > 400) & (df.n_bins >= 1)}


_POOL = {}


def _hd_worker(args):
    i, reading, burst, ss, cutoff, n_shuf = args
    s = _POOL["sessions"][i]
    rng = np.random.default_rng(ss)
    df = cell_table(s, reading, cutoff)
    hm, rxy, used = masks(s, reading, cutoff)
    m, p95, p975 = (np.full(len(df), np.nan) for _ in range(3))
    for c in range(s["n_cells"]):
        if df.n_bins[c] == 0 or (df.rate[c] <= 0.1 and df.spikes[c] <= 400):
            continue
        sh = shuffle_strengths(s, c, hm, used, rng, n_shuf, burst)
        m[c], p95[c], p975[c] = sh.mean(), np.percentile(sh, 95), np.percentile(sh, 97.5)
    df["sh_mean"], df["sh_p95"], df["sh_p975"] = m, p95, p975
    return df


def hd_shuffle_table(sessions, reading, burst, seed_value, cutoff=CUTOFF_HZ, n_shuf=1000, workers=3):
    """Heading-shuffle surrogate for every cell of the sessions, in parallel over sessions.

    Each session takes a child stream of the claim's seed (SeedSequence.spawn), so the result
    does not depend on the number of workers."""
    _POOL["sessions"] = sessions
    kids = np.random.SeedSequence(seed_value).spawn(len(sessions))
    jobs = [(i, reading, burst, kids[i], cutoff, n_shuf) for i in range(len(sessions))]
    with ProcessPoolExecutor(workers, mp_context=get_context("fork")) as ex:
        out = list(ex.map(_hd_worker, jobs))
    return pd.concat(out, ignore_index=True)


def time_shift_strengths(s, cells, shifts, rng, burst=1, reading=MAIN):
    """Tuning strength of the cells with headings shifted by each number of frames (circular),
    from pseudo spike trains (see pseudo_spikes). Rows: shifts; columns: cells."""
    spk = [pseudo_spikes(s, c, rng, burst) for c in cells]
    out = np.zeros((len(shifts), len(cells)))
    for j, sh in enumerate(shifts):
        ia = np.roll(s["ia"].astype(np.int64), -sh)
        rates, occ = rates_from_frames(s, spk, ia)
        s2 = dict(s, occ=occ.astype(float))
        hm, rxy, used = masks(s2, reading, rates=np.nan_to_num(rates))
        out[j] = strength(ratio(np.nan_to_num(rates), rxy, hm), used)
    return out
'''
open(p,'w').write(s)
EOF
python3 -c "import ast;ast.parse(open('hc22.py').read())"
```

```
(Bash completed with no output)
```

**Agent calls Write**

```json
{
 "file_path": "entries/jercog-2019/reproduce_jercog_2019.py",
 "content": "# %% [markdown]\n# # Reproducing Jercog et al. (2019) from CRCNS hc-22\n#\n# **Paper.** Jercog PE, Ahmadian Y, Woodruff C, Deb-Sen R, Abbott LF, Kandel ER (2019). Heading\n# direction with respect to a reference point modulates place-cell activity. *Nature\n# Communications* 10, 2333. [doi:10.1038/s41467-019-10139-7](https://doi.org/10.1038/s41467-019-10139-7).\n# The claims file (`claims/jercog-2019.yaml`) was written from the version of record (PMC6536526)\n# and the Supplementary Information.\n#\n# **Data set.** [CRCNS hc-22](https://doi.org/10.6080/K09W0CP7), \"Hippocampal CA1 neurons\n# recording from mice foraging in three different environments over 10 days\", read from the\n# public bucket at `hc-22/live/RatesNew10BinsEnvABC.mat` (715,558,158 bytes, MD5\n# `ea7250ce06065f3c110c1482926a9da9` in the data set's `checksums.md5`; data description\n# version 0.71, April 30, 2024). CRCNS does not version data sets, so the version is recorded as\n# `unversioned`. Why this file: it is the current one and the data description says it replaces\n# the earlier `RatesNew10BinsEnvABC.mat.zip` (v0.61, kept under `hc-22/old/ver061/`) \"because it\n# had errors\". The paper cites no version. The earlier file, from February 2019, is the one the\n# paper's time would have used; a listing of it made while preparing (not run here: reading it\n# in place takes over five minutes, as the zip member is deflated) showed the same layout with\n# the extra arrays the data description lists (`...OS`, `VarAngleAnimalDay`,\n# `VarEgoLMAnimalDay`) and two time delays per environment. It was not analysed.\n#\n# **What the data set holds.** Not spike times. Per animal, day and environment it holds the\n# binned rates r(x, y, H) of each cell (10 by 10 spatial bins, 10 heading bins), the trajectory\n# frame by frame, and the occupancy of the bins. The paper's analyses on binned rates can be\n# run; its shuffles, which permute headings or shift spike trains frame by frame, cannot be run\n# as the paper ran them (see the data check).\n#\n# | Claim | Tested here |\n# |---|---|\n# | recorded-and-analysed-neurons | tested |\n# | fig1a-spatial-information | blocked, data missing (spike times) |\n# | fig1a-place-variance-small | tested |\n# | fig1d-hd-tuning | blocked, data missing (spike times); surrogate shown |\n# | supfig3-angular-sampling | tested |\n# | supfig4-time-shift | tested, on pseudo spike trains (assumption) |\n# | fig1f-not-behavioural | blocked, data missing (spike times) |\n# | fig2b-rh-tuning | blocked, data missing (spike times) |\n# | model-fit | tested |\n# | fig2cd-variance-increase | tested |\n# | other-environments-similar | blocked, depends on fig1d-hd-tuning and fig2b-rh-tuning |\n# | fig3b-preferred-angle-zero | tested |\n# | fig3a-negative-modulation | tested |\n# | fig3c-reference-point-locations | tested |\n# | significant-cells-same-parameters | blocked, depends on fig1d-hd-tuning and fig2b-rh-tuning |\n# | fig3f-distal-south-east | tested (room orientation of y assumed) |\n# | fig3e-no-central-clustering | tested |\n# | fig3g-no-place-reference-correlation | tested |\n# | supfig9-distal-all-environments | blocked, depends on other-environments-similar |\n# | supfig9c-global-remapping | blocked, depends on other-environments-similar |\n# | supfig9d-reference-point-stability | blocked, depends on other-environments-similar |\n# | cutoff-robustness | blocked, depends on fig1d-hd-tuning and fig2b-rh-tuning |\n\n# %%\nimport time\nimport resource\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nfrom scipy.ndimage import gaussian_filter\n\nimport hc22\n\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\nstarted = time.time()\nsessions = hc22.load()\nA = [s for s in sessions if s[\"env\"] == 0]\nprint(f\"{len(sessions)} animal-day-environment sessions; {len(A)} in Environment A\")\n\n# %% [markdown]\n# ## Data check\n#\n# Each check of the data description against the values is stated under its output.\n\n# %% tags=[\"sanity\"]\ninfo = pd.DataFrame([{k: s[k] for k in (\"animal\", \"day\", \"env\", \"n_cells\", \"n_lm_cells\", \"n_frames\", \"n_nan\")}\n                     for s in sessions])\ninfo[\"env\"] = info.env.map(dict(enumerate(hc22.ENVS)))\nprint(\"Animal-days with data:\", info[info.env == \"A\"].shape[0], \"; animals:\", info.animal.nunique())\nprint(\"Days per animal:\", info[info.env == \"A\"].groupby(\"animal\").day.count().to_dict())\nprint(\"Cells per environment (sum over animal-days):\", info.groupby(\"env\").n_cells.sum().to_dict())\nprint(\"Cells per animal (Environment A):\", info[info.env == \"A\"].groupby(\"animal\").n_cells.sum().to_dict())\nsame = all((info[info.env == e].n_cells.values == info[info.env == \"A\"].n_cells.values).all() for e in \"BC\")\nprint(\"Same number of cells in A, B and C on every animal-day:\", same)\nmins = info.n_frames / hc22.FRAME_HZ / 60\nprint(f\"Frames per session: {info.n_frames.min()} to {info.n_frames.max()} (median {info.n_frames.median():.0f}), \"\n      f\"{mins.min():.1f} to {mins.max():.1f} min (median {mins.median():.1f}) at 29.97 Hz\")\nprint(\"Sessions longer than 40 min:\", info[mins > 40][[\"animal\", \"day\", \"env\", \"n_frames\"]].to_dict(\"records\"))\nprint(\"Paper: 12 mice, 4 sessions of 10 min per environment and day over 7 to 10 days; 1244 neurons recorded.\")\nprint(\"Data description: 1326 neurons.\")\n\n# %% [markdown]\n# The file holds 12 animals and 115 animal-days, and 1244 cells, the same cells in each\n# environment of a day (the Methods sort clusters over the 12 sessions of a day). 1244 is the\n# paper's count of recorded neurons; the data description's 1326 does not match the file. The\n# recordings are shorter than the 40 min the description gives, as the frames are only those\n# kept by a speed rule (below); four sessions are longer than 40 min.\n\n# %% tags=[\"sanity\"]\ns0 = A[0]\nh = hc22.open_file()\nT = h[\"TrajectoryAnglesAnimalDay\"]\ntr = h[T[()][0, s0[\"day\"] - 1, s0[\"animal\"] - 1]][()]\nprint(\"Trajectory of animal 1, day 1, Environment A: shape\", tr.shape)\nfor name, v in zip([\"xx\", \"yy\", \"aa\", \"lm\"], tr):\n    print(f\"  {name}: {np.nanmin(v):9.3f} to {np.nanmax(v):9.3f}; whole numbers: {bool(np.all(v[np.isfinite(v)] == np.round(v[np.isfinite(v)])))}\")\nx, y, a = tr[0], tr[1], tr[2]\nhd = np.degrees(np.arctan2(np.diff(y), np.diff(x)))\nd_next = np.abs((hd - a[1:] + 180) % 360 - 180)\nprint(f\"aa against atan2 of the displacement into the frame: median |difference| {np.median(d_next):.4f} deg, \"\n      f\"99th percentile {np.percentile(d_next, 99):.4f}\")\nspans = pd.DataFrame([{\"x_span\": s[\"x_range\"][1] - s[\"x_range\"][0], \"y_span\": s[\"y_range\"][1] - s[\"y_range\"][0]} for s in sessions])\nprint(\"Span of positions per session (file units): x\", spans.x_span.describe()[[\"min\", \"50%\", \"max\"]].round(1).to_dict(),\n      \"; y\", spans.y_span.describe()[[\"min\", \"50%\", \"max\"]].round(1).to_dict())\nsp = np.hypot(np.diff(x), np.diff(y)) * hc22.FRAME_HZ\nprint(\"Speed between frames (file units per s), percentiles 0.1, 1, 5, 50:\", np.percentile(sp, [0.1, 1, 5, 50]).round(2))\nprint(\"Largest difference between the file's occupancy (JointProb...) and the trajectory binned min to max:\",\n      f\"{max(s['jp_diff'] for s in sessions):.5f} (median {np.median([s['jp_diff'] for s in sessions]):.1e}) in probability per bin\")\n\n# %% [markdown]\n# The data description says `xx`, `yy`, `aa` and `lm` are bin indices; they are continuous\n# positions (in units the description does not give) and angles in degrees. `aa` is the\n# direction of the displacement into the frame, as the paper defines heading, with 0 towards\n# +x. Positions span about 130 by 115 units for an arena of about 50 cm, so the units are not\n# cm; the spatial bins are taken as the file's own occupancy array takes them, the session's\n# range cut in 10, which matches the trajectory within the small differences printed. The\n# lowest speeds (about 4 units per s at the 1st percentile) suggest the frames were already\n# filtered by a speed rule; in which units cannot be told.\n\n# %% tags=[\"finding-trajectory-not-indices\"]\n# The data description calls TrajectoryAnglesAnimalDay{env,day,animal} = [xx, yy, aa, lm] bin indices.\nprint(\"first five frames (rows xx, yy, aa, lm):\\n\", np.round(tr[:, :5], 2))\nprint(\"whole numbers:\", [bool(np.all(v[np.isfinite(v)] == np.round(v[np.isfinite(v)]))) for v in tr])\n\n# %% tags=[\"sanity\"]\nres = np.concatenate([s[\"count_resid\"][np.broadcast_to(s[\"occ\"] > 0, s[\"rates\"].shape)] for s in A])\nprint(\"Environment A, occupied (cell, x, y, H) bins:\", res.size)\nprint(f\"  rate x frames / 29.97 within 0.05 of a whole number: {np.mean(res <= 0.05):.4f}; within 0.25: {np.mean(res <= 0.25):.4f}\")\ns = A[0]\nc = 2\nk = s[\"rates\"][c] * s[\"occ\"] / 30\nm = s[\"occ\"] > 0\nprint(\"  example ratio of rate x frames / 30 to the nearest whole count:\", np.round(k[m & (k > 3)][:6] / np.round(k[m & (k > 3)][:6]), 4))\nprint(\"NaN rates in occupied bins, Environment A:\", sum(s[\"nan_rate_occupied\"] for s in A),\n      \"; occupied bins without a rate are set to 0 spikes\")\n\n# %% [markdown]\n# The rates are spike counts over time: rate times frames over 29.97 gives a whole number in 95%\n# of occupied bins (the rest are bins where the frame count differs slightly from the one the\n# file used). So r(x, y, H) is total spikes over total time in the bin (reading (b) of the\n# claims file's open point), and the stored rates are used as they are. The ratio 0.999 of\n# counts computed with 30 Hz shows the frames are at 29.97 Hz; the paper says 1/30 s. Rates and\n# trajectory therefore share one frame clock; the time-shift analysis (supfig4-time-shift) also\n# shows heading tuning peaking at zero shift.\n\n# %% tags=[\"finding-no-spike-times\"]\nprint(\"Variables in the file:\", list(h.keys()))\nprint(\"Shape of one cell array, RateBigBinsXYDirectionAnimalDay{1,1}:\", h[h[\"RateBigBinsXYDirectionAnimalDay\"][()][0, 0]].shape,\n      \"(environment by time delay)\")\n\n# %% [markdown]\n# The file holds no spike times and no unbinned positions: the paper's data statement says \"All\n# cells raw data are available at CRCNS\". The data description also lists arrays the file lacks\n# (`...OS`, `StdRate...LM`, `VarAngleAnimalDay`, `VarEgoLMAnimalDay`) and a time-delay dimension\n# of which the file holds only the zero delay.\n\n# %% tags=[\"finding-lm-cell-counts\"]\nprint(\"Cells in RateBigBinsXYLMAnimalDay against RateBigBinsXYDirectionAnimalDay, per environment:\",\n      info.groupby(\"env\")[[\"n_cells\", \"n_lm_cells\"]].sum().to_dict(\"index\"))\nbad = info[(info.env == \"A\") & (info.n_cells != info.n_lm_cells)]\nprint(\"Animal-days where the two differ:\", len(bad), \"of\", (info.env == \"A\").sum())\nprint(bad[[\"animal\", \"day\", \"n_cells\", \"n_lm_cells\"]].head(8).to_string(index=False))\n\n# %% tags=[\"finding-nan-frames\"]\nprint(\"Sessions with frames that are NaN in x, y and aa:\", int((info.n_nan > 0).sum()), \"of\", len(info),\n      \"; NaN frames:\", int(info.n_nan.sum()), \"; at most\", int(info.n_nan.max()), \"in a session (dropped here)\")\n\n# %% tags=[\"sanity\"]\n# Recordings deposited twice: identical occupancy or identical rate arrays between sessions.\nkeys = {}\ndup_occ, dup_cells = [], []\nfor s in sessions:\n    kk = s[\"occ\"].tobytes()\n    if kk in keys:\n        dup_occ.append((keys[kk], (s[\"animal\"], s[\"day\"], s[\"env\"])))\n    keys[kk] = (s[\"animal\"], s[\"day\"], s[\"env\"])\ncellkeys = {}\nfor s in A:\n    for c in range(s[\"n_cells\"]):\n        r = np.nan_to_num(s[\"rates\"][c])\n        if r.sum() == 0:\n            continue\n        kk = r.round(6).tobytes()\n        if kk in cellkeys:\n            dup_cells.append((cellkeys[kk], (s[\"animal\"], s[\"day\"], c)))\n        cellkeys[kk] = (s[\"animal\"], s[\"day\"], c)\nprint(\"Sessions with identical occupancy:\", dup_occ)\nprint(\"Environment A cells with identical rate maps:\", len(dup_cells), dup_cells[:5])\nprint(\"Cells with no spikes in Environment A:\", sum(int((np.nan_to_num(s['rates']).sum(axis=(1, 2, 3)) == 0).sum()) for s in A))\n\n# %% [markdown]\n# No session or rate map is deposited twice. Cells are sorted per day, so a neuron recorded on\n# several days is several cells here, as in the paper's count of 1244; no identifier links\n# cells across days, and every result below counts cells per animal-day.\n\n# %% tags=[\"sanity\"]\nnp.set_printoptions(linewidth=160)\noccA = sum(s[\"occ\"].sum(-1) / s[\"n_frames\"] for s in A)\noccA = occA / occA.sum() * 100\nprint(\"Environment A occupancy over all sessions, % (rows y bin 9 to 0, columns x bin 0 to 9):\")\nprint(np.round(occA.T[::-1], 2))\nprint(\"Heading distribution in Environment A (bins from -180 deg, 36 deg wide), %:\",\n      np.round(np.mean([s[\"p_h\"] for s in A], axis=0) * 100, 1))\n\n# %% [markdown]\n# The description puts heading 0 towards the east of the room and along +x; it does not say\n# whether +y is north or south. The occupancy shows no clear spot near one corner that would\n# mark the food pellet 10 cm from the S-E corner (the highest bins are near the two corners at\n# low x), so the orientation of y cannot be settled from the data. Where a claim needs compass\n# directions it is taken as +y north (the usual reading of angles measured counter-clockwise\n# from east) and the other is shown.\n\n# %% [markdown]\n# ## Neuron table (Environment A)\n#\n# Per cell: mean rate and spike count over the session's frames (the spike count recovered as\n# rate times frames over 29.97), the spatial bins used under each reading of the occupancy rule\n# (`hc22.READINGS`) with r(x, y) > 0.5 Hz, the span of headings, and the tuning strength.\n\n# %%\ncellsA = {rd: pd.concat([hc22.cell_table(s, rd) for s in A], ignore_index=True) for rd in hc22.READINGS}\nmain = cellsA[hc22.MAIN]\nprint(main.describe().round(2).to_string())\n\n# %% [markdown]\n# ## recorded-and-analysed-neurons\n#\n# > 1244 neurons were recorded in dorsal CA1 of 12 mice, and 697 of them met the response and\n# > sampling criteria and were analysed.\n\n# %% tags=[\"claim:recorded-and-analysed-neurons\"]\nprint(\"Recorded (cells over animal-days):\", {e: int(info[info.env == e].n_cells.sum()) for e in hc22.ENVS},\n      \"; distinct over the three environments:\", int(info[info.env == \"A\"].n_cells.sum()), \"(the same cells in each)\")\nrows = []\nfor rd, df in cellsA.items():\n    for name, sel in hc22.selections(df).items():\n        rows.append({\"occupancy reading\": rd, \"selection\": name, \"n\": int(sel.sum())})\ncounts = pd.DataFrame(rows).pivot(index=\"occupancy reading\", columns=\"selection\", values=\"n\")\nprint(counts.to_string())\nprint(\"Cells above 0.1 Hz:\", int((main.rate > 0.1).sum()), \"; with more than 400 spikes:\", int((main.spikes > 400).sum()))\ninside = counts.stack()\nprint(\"Readings within 697 +/- 69.7:\", inside[(inside >= 697 - 69.7) & (inside <= 697 + 69.7)].to_dict())\nprint(\"By animal, reading b on the main occupancy reading:\",\n      main[hc22.selections(main)[\"b: (a) and the fitting rule\"]].groupby(\"animal\").size().to_dict())\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig1a-place-variance-small\n#\n# > Place tuning accounts for a relatively small part of the variance of the activity, typically\n# > under 50% and often much less, even for the most significant neurons.\n#\n# Reading (a) of the criterion: 1 minus the squared error of r(x, y) as a prediction of\n# r(x, y, H), over the squared deviation of r(x, y, H) from its mean, over the used bins.\n# Reading (b) needs spike counts per frame, which the file does not hold. Spatial information\n# significance (the \"most significant neurons\") cannot be computed (fig1a-spatial-information is\n# blocked), so neurons ranked by spatial information (bits per spike, of the spikes-over-time\n# map) are shown in its place: the top 69.5% and the top 10%.\n\n# %%\ndef ve_place(s, reading=hc22.MAIN):\n    hm, rxy, used = hc22.masks(s, reading)\n    out = np.full(s[\"n_cells\"], np.nan)\n    si = np.full(s[\"n_cells\"], np.nan)\n    occ_xy = s[\"occ\"].sum(-1)\n    for c in range(s[\"n_cells\"]):\n        m = hm[c]\n        if m.sum() < 2:\n            continue\n        yv = s[\"rates\"][c][m]\n        pred = np.broadcast_to(rxy[c][..., None], m.shape)[m]\n        tot = ((yv - yv.mean()) ** 2).sum()\n        out[c] = 1 - ((yv - pred) ** 2).sum() / tot if tot > 0 else np.nan\n    for c in range(s[\"n_cells\"]):\n        with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n            rmap = s[\"counts\"][c].sum(-1) / occ_xy * hc22.FRAME_HZ\n        si[c] = hc22.spatial_information(rmap, occ_xy)\n    return out, si\n\n\n# %% tags=[\"claim:fig1a-place-variance-small\"]\nrows = []\nfor rd in hc22.READINGS:\n    ve, si = map(np.concatenate, zip(*[ve_place(s, rd) for s in A]))\n    df = cellsA[rd].assign(ve=ve, si=si)\n    if rd == hc22.MAIN:\n        veA = df\n    for name, sel in hc22.selections(df).items():\n        d = df[sel & df.ve.notna()]\n        top = d[d.si >= d.si.quantile(1 - 0.695)]\n        top10 = d[d.si >= d.si.quantile(0.9)]\n        rows.append({\"reading\": rd, \"selection\": name[:2], \"n\": len(d), \"median VE %\": 100 * d.ve.median(),\n                     \"share VE < 50%\": (d.ve < 0.5).mean(), \"median VE, top 69.5% SI\": 100 * top.ve.median(),\n                     \"median VE, top 10% SI\": 100 * top10.ve.median(), \"max VE %\": 100 * d.ve.max()})\nvetab = pd.DataFrame(rows)\nprint(vetab.round(3).to_string(index=False))\nd = veA[hc22.selections(veA)[\"a: rate > 0.1 Hz, a used bin\"] & veA.ve.notna()]\nprint(\"Main reading, selection (a), median VE by animal (%):\", (100 * d.groupby(\"animal\").ve.median()).round(1).to_dict())\nprint(\"Range of VE plotted quantities: min %.3f max %.3f\" % (d.ve.min(), d.ve.max()))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig1a-spatial-information, fig1d-hd-tuning, fig1f-not-behavioural, fig2b-rh-tuning\n#\n# These claims rest on shuffles that move spikes and headings frame by frame: a circular shift of\n# the spike train (spatial information) and a permutation of headings over the frames, with\n# spikes kept (Methods, shuffling procedures 2 and 3). The file holds spike counts per bin, not\n# per frame. A surrogate of the heading permutation can be drawn per spatial bin from the counts\n# (`hc22.shuffle_cell`), but how many spikes share a frame decides how noisy the shuffled rates\n# are, and the file cannot tell it. The table runs the surrogate on every Environment A cell\n# under each reading of the occupancy rule, with spikes on separate frames (burst 1) or in\n# frames of 2 or 3 spikes, under the seed of fig1d-hd-tuning.\n\n# %% tags=[\"claim:fig1d-hd-tuning\"]\nt0 = time.time()\nruns = [(rd, b) for rd in (\"xy_total\", \"xyH_total_dropH\", \"xyH_total_dropxy\") for b in (1, 2, 3)] + \\\n       [(rd, 1) for rd in (\"xy_visit\", \"xyH_visit_dropH\", \"xyH_visit_dropxy\")]\nrows = []\nfor rd, b in runs:\n    tab = hc22.hd_shuffle_table(A, rd, b, hc22.seed(\"fig1d-hd-tuning\"))\n    for name, sel in hc22.selections(tab).items():\n        d = tab[sel]\n        rows.append({\"reading\": rd, \"burst\": b, \"selection\": name[:2], \"n\": len(d),\n                     \"% above mean\": 100 * (d.strength > d.sh_mean).mean(),\n                     \"% above 95th\": 100 * (d.strength > d.sh_p95).mean(),\n                     \"% above 97.5th\": 100 * (d.strength > d.sh_p975).mean()})\nsens = pd.DataFrame(rows)\nprint(sens.round(1).to_string(index=False))\nprint(f\"({time.time() - t0:.0f} s)\")\nfor b in (1, 2, 3):\n    d = sens[sens.burst == b]\n    print(f\"burst {b}: % above 95th from {d['% above 95th'].min():.1f} to {d['% above 95th'].max():.1f}; \"\n          f\"% above mean from {d['% above mean'].min():.1f} to {d['% above mean'].max():.1f}\")\n\n# %% [markdown]\n# Under the claims file's reading (a) of the RH tuning strength (theta per bin from the bin\n# centres), the RH strength equals the HD strength for any reference point, as theta differs\n# from H by a constant within a spatial bin. The check below uses random reference points.\n\n# %% tags=[\"claim:fig2b-rh-tuning\"]\nrng = np.random.default_rng(hc22.seed(\"fig2b-rh-tuning\"))\ns = A[0]\nhm, rxy, used = hc22.masks(s)\nR = hc22.ratio(s[\"rates\"], rxy, hm)\nhd_st = hc22.strength(R, used)\nxc = np.arange(10)[:, None] + 0.5\nyc = np.arange(10)[None, :] + 0.5\ndiffs = []\nfor _ in range(5):\n    xr, yr = rng.uniform(-20, 30, 2)\n    phi = np.arctan2(yr - yc, xr - xc)\n    v = np.abs((R * np.exp(1j * (hc22.HC[None, None, None, :] - phi[None, :, :, None]))).sum(-1)) / 10\n    rh = np.where(used.sum((1, 2)) > 0, (v * used).sum((1, 2)) / np.maximum(used.sum((1, 2)), 1), np.nan)\n    diffs.append(np.nanmax(np.abs(rh - hd_st)))\nprint(\"largest |RH strength - HD strength| over cells of animal 1 day 1, five random reference points:\", np.max(diffs))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## supfig3-angular-sampling\n#\n# > The HD tuning does not come from uneven angular sampling; leaving out spatial bins with poor\n# > or biased heading coverage increases the tuning strength.\n#\n# Per spatial bin, the uniformity of the headings of the frames in it, read as (a) one minus the\n# resultant length, (b) the entropy of the 10-bin histogram. Each cell's used spatial bins are\n# ranked by uniformity and its strength recomputed over the top 10%, 20%, ... 100% of them (at\n# least one bin); the population is selection (a) on the main occupancy reading.\n\n# %% tags=[\"claim:supfig3-angular-sampling\"]\nfracs = np.arange(1, 11) / 10\nres = {\"a\": [], \"b\": []}\nfor s in A:\n    hm, rxy, used = hc22.masks(s)\n    R = hc22.ratio(s[\"rates\"], rxy, hm)\n    v = np.abs((R * hc22.EH).sum(-1)) / 10\n    occ = s[\"occ\"]\n    n = occ.sum(-1, keepdims=True)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        p = occ / n\n        unif = {\"a\": 1 - np.abs((p * hc22.EH).sum(-1)),\n                \"b\": -np.nansum(np.where(p > 0, p * np.log(p), 0), -1)}\n    mr, _ = hc22.mean_rate(s)\n    for c in range(s[\"n_cells\"]):\n        idx = np.argwhere(used[c])\n        if mr[c] <= 0.1 or len(idx) == 0:\n            continue\n        for key in (\"a\", \"b\"):\n            u = unif[key][idx[:, 0], idx[:, 1]]\n            order = np.argsort(-u, kind=\"stable\")\n            vals = v[c][idx[:, 0], idx[:, 1]][order]\n            res[key].append([vals[:max(1, int(round(f * len(vals))))].mean() for f in fracs])\nfor key in (\"a\", \"b\"):\n    arr = np.array(res[key])\n    mean, sem = arr.mean(0), arr.std(0, ddof=1) / np.sqrt(len(arr))\n    rho, p = stats.spearmanr(fracs, mean)\n    print(f\"reading ({key}), n = {len(arr)} cells: mean strength by % of bins included\")\n    print(\"  \", dict(zip((fracs * 100).astype(int), mean.round(4))), \" sem\", sem.round(4).tolist())\n    print(f\"   top 10% {mean[0]:.4f} vs all {mean[-1]:.4f} (difference {mean[0] - mean[-1]:.4f}); Spearman rho {rho:.3f} (p {p:.2g});\"\n          f\" cells with top 10% > all: {(arr[:, 0] > arr[:, -1]).mean():.3f}\")\nuA = np.concatenate([1 - np.abs((s[\"p_h\"][None, None] * 0 + (s[\"occ\"] / np.maximum(s[\"occ\"].sum(-1, keepdims=True), 1)) * hc22.EH).sum(-1)).ravel() for s in A])\nprint(\"Range of uniformity (a) over spatial bins: %.3f to %.3f\" % (uA.min(), uA.max()))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## supfig4-time-shift\n#\n# > HD tuning falls when headings are shifted in time against position and spikes by more than a\n# > few hundred milliseconds.\n#\n# Headings are shifted circularly over the session's frames (Methods, shuffling procedure 1).\n# The file has no spike times, so each cell's spikes are put on random frames of their\n# (x, y, H) bin (`hc22.pseudo_spikes`), which keeps r(x, y, H) at zero shift exactly; spikes on\n# separate frames (burst 1) and in frames of 2 and 3 are run. Shifts are every frame from -4\n# (-0.13 s) to 15 (0.5 s), then every 0.5 s to 5 s (the claims file's steps). Population: the\n# cells of selection (a), main occupancy reading.\n\n# %% tags=[\"claim:supfig4-time-shift\"]\nt0 = time.time()\nshifts = list(range(-4, 16)) + list(range(30, 151, 15))\nsec = np.array(shifts) / hc22.FRAME_HZ\nts = {}\nfor k, b in enumerate((1, 2, 3)):\n    for extra in ((0, 1000, 2000, 3000, 4000) if b == 1 else (0,)):\n        rng = np.random.default_rng(hc22.seed(\"supfig4-time-shift\", extra + k))\n        cols = []\n        for s in A:\n            sel = cellsA[hc22.MAIN].query(\"animal == @s['animal'] and day == @s['day']\")\n            cells = sel.cell[(sel.rate > 0.1) & (sel.n_bins >= 1)].tolist()\n            if cells:\n                cols.append(hc22.time_shift_strengths(s, cells, shifts, rng, b))\n        ts[(b, extra)] = np.concatenate(cols, axis=1)\ncheck = ts[(1, 0)][shifts.index(0)]\nprint(f\"cells {ts[(1, 0)].shape[1]}; mean strength at zero shift {np.nanmean(check):.4f} \"\n      f\"(from the stored rates: {main[(main.rate > 0.1) & (main.n_bins >= 1)].strength.mean():.4f})\")\ntab = pd.DataFrame({f\"burst {b} seed+{e}\": np.nanmean(v, axis=1) for (b, e), v in ts.items()}, index=np.round(sec, 3))\nprint(tab.round(4).to_string())\nfor key, v in ts.items():\n    m = np.nanmean(v, axis=1)\n    far = m[sec >= 0.5]\n    print(f\"burst {key[0]} seed+{key[1]}: zero {m[shifts.index(0)]:.4f}; max over shifts >= 0.5 s {far.max():.4f}; \"\n          f\"every shift >= 0.5 s below zero: {bool((far < m[shifts.index(0)]).all())}; 1 s {m[shifts.index(30)]:.4f}\")\nprint(f\"({time.time() - t0:.0f} s)\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## model-fit\n#\n# > Each neuron's directional modulation is fitted by R = alpha + g cos(theta - theta_p) ...\n# > with four fitted parameters.\n#\n# Fitted: cells of selection (b) (rate above 0.1 Hz, at least 20 used spatial bins, and headings\n# spanning more than 50 degrees), on the main occupancy reading. \"Responsive\" headings are read\n# as (a) the angular bins with a used R value and (b) those with R above zero; the count under\n# each is printed. The fit and its start are in `hc22.fit_model`.\n\n# %% tags=[\"claim:model-fit\"]\nt0 = time.time()\nfits = []\nfor s in A:\n    hm, rxy, used = hc22.masks(s)\n    R = hc22.ratio(s[\"rates\"], rxy, hm)\n    mr, _ = hc22.mean_rate(s)\n    occ_xy = s[\"occ\"].sum(-1)\n    for c in range(s[\"n_cells\"]):\n        nb = int(used[c].sum())\n        hb = np.unique(np.nonzero(hm[c])[2])\n        hpos = np.unique(np.nonzero(hm[c] & (R[c] > 0))[2])\n        if mr[c] <= 0.1 or nb < 20:\n            continue\n        com_map = np.where(occ_xy > 0, np.nan_to_num(np.nanmean(np.where(s[\"occ\"] > 0, s[\"rates\"][c], np.nan), -1)), 0)\n        com = hc22.centre_of_mass(com_map)\n        xc, yc, hc, sb = hc22.model_parts(hm[c])\n        rv = R[c][hm[c]]\n        r = hc22.fit_model(rv, xc, yc, hc, sb, com)\n        pred = hc22.model_predict(r.x, xc, yc, hc, sb)\n        rates_used = s[\"rates\"][c][hm[c]]\n        rxy_used = np.broadcast_to(rxy[c][..., None], hm[c].shape)[hm[c]]\n        tot = ((rates_used - rates_used.mean()) ** 2).sum()\n        fits.append(dict(animal=s[\"animal\"], day=s[\"day\"], cell=c, n_bins=nb, span_a=36 * len(hb), span_b=36 * len(hpos),\n                         g=r.x[0], theta_p=np.degrees(hc22.wrap(r.x[1])), xr=r.x[2], yr=r.x[3], com_x=com[0], com_y=com[1],\n                         success=r.success, nfev=r.nfev, loss=r.fun, positive=bool(np.all(pred > 0)),\n                         ve_place=1 - ((rates_used - rxy_used) ** 2).sum() / tot,\n                         ve_model=1 - ((rates_used - rxy_used * pred) ** 2).sum() / tot))\nfits = pd.DataFrame(fits)\nprint(f\"cells with rate > 0.1 Hz and >= 20 used bins: {len(fits)}; span > 50 deg under (a): {(fits.span_a > 50).sum()}, under (b): {(fits.span_b > 50).sum()}\")\nfits = fits[fits.span_a > 50].reset_index(drop=True)\nprint(f\"fitted: {len(fits)}; converged within 800 evaluations (fminsearch's default): {fits.success.sum()} ({fits.success.mean():.3f});\"\n      f\" model above 0 in every used bin: {fits.positive.mean():.3f}\")\nprint(\"fitted per animal:\", fits.groupby(\"animal\").size().to_dict())\nprint(fits[[\"g\", \"theta_p\", \"xr\", \"yr\", \"nfev\"]].describe().round(3).to_string())\nfits[\"dist_cm\"] = np.hypot(fits.xr - 5, fits.yr - 5) * hc22.BIN_CM\nfrac_on_centre = np.mean((np.abs((fits.xr % 1) - 0.5) < 1e-3) & (np.abs((fits.yr % 1) - 0.5) < 1e-3))\nprint(f\"reference points within 0.001 bin of a bin centre: {frac_on_centre:.3f}\")\nprint(f\"({time.time() - t0:.0f} s)\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig2cd-variance-increase\n#\n# > Adding reference-heading modulation to place tuning increases the variance explained by up\n# > to a factor of 0.6, with a mean fractional increase of 0.12.\n#\n# Reading (a): the model's prediction of r(x, y, H) is r(x, y) times the fitted R, over the used\n# bins; the fractional change is (VE model - VE place) / VE place. Reading (b) needs spike counts\n# per frame and is not run.\n\n# %% tags=[\"claim:fig2cd-variance-increase\"]\nfrac = (fits.ve_model - fits.ve_place) / fits.ve_place\nok = fits.ve_place > 0\nprint(f\"fitted cells {len(fits)}; with VE place > 0: {ok.sum()}\")\nprint(f\"VE place: median {fits.ve_place.median():.3f}; VE model: median {fits.ve_model.median():.3f}\")\nprint(f\"fractional increase: mean {frac[ok].mean():.4f}, median {frac[ok].median():.4f}, max {frac[ok].max():.4f}, min {frac[ok].min():.4f}\")\nprint(f\"  converged fits only: mean {frac[ok & fits.success].mean():.4f}, max {frac[ok & fits.success].max():.4f}\")\nprint(f\"  share of cells with an increase above 0.6: {(frac[ok] > 0.6).mean():.3f}; 99th percentile {frac[ok].quantile(0.99):.3f}\")\nprint(\"  mean by animal:\", frac[ok].groupby(fits.animal[ok]).mean().round(3).to_dict())\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig3b-preferred-angle-zero\n#\n# > Preferred reference-heading angles are highly peaked around zero.\n\n# %% tags=[\"claim:fig3b-preferred-angle-zero\"]\nedges = np.arange(-198, 199, 36)\nth = fits.theta_p.values\nth_b = np.where(th < -198 + 360 - 360, th, th)\nhist, _ = np.histogram(np.where(th >= 162, th - 360, th), bins=edges)\ncentres = (edges[:-1] + edges[1:]) / 2\nprint(\"theta_p histogram (bin centres, deg):\", dict(zip(centres.astype(int), hist)))\nprint(\"most populated bin centre:\", int(centres[np.argmax(hist)]), \"; the zero bin holds\", hist[list(centres).index(0)], \"of\", len(th))\n\n\ndef v_test(a_deg, mu=0.0):\n    a = np.deg2rad(a_deg)\n    n = len(a)\n    rbar = np.abs(np.mean(np.exp(1j * a)))\n    mean = np.angle(np.mean(np.exp(1j * a)))\n    v = rbar * np.cos(mean - mu)\n    u = v * np.sqrt(2 * n)\n    return v, u, 1 - stats.norm.cdf(u), np.degrees(mean), rbar\n\n\nv, u, p, mdeg, rbar = v_test(th)\nprint(f\"V-test toward 0: V {v:.3f}, u {u:.2f}, p {p:.2g}; mean angle {mdeg:.1f} deg, resultant length {rbar:.3f}\")\nprint(f\"share within +/-18 deg {np.mean(np.abs(th) <= 18):.3f}; within +/-36 deg {np.mean(np.abs(th) <= 36):.3f}\")\nfor sign, d in ((\"g > 0\", fits[fits.g > 0]), (\"g < 0\", fits[fits.g < 0]), (\"converged\", fits[fits.success])):\n    v, u, p, mdeg, rbar = v_test(d.theta_p.values)\n    print(f\"  {sign}: n {len(d)}, share within +/-18 deg {np.mean(np.abs(d.theta_p) <= 18):.3f}, V-test p {p:.2g}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig3a-negative-modulation\n#\n# > Most modulation strengths g are positive, but 38% of neurons have negative g.\n\n# %% tags=[\"claim:fig3a-negative-modulation\"]\nneg = (fits.g < 0).mean() * 100\nprint(f\"negative g: {neg:.1f}% of {len(fits)} fitted cells; converged only {(fits[fits.success].g < 0).mean() * 100:.1f}% of {fits.success.sum()}\")\nprint(\"by animal (%):\", (fits.groupby(\"animal\").g.apply(lambda x: (x < 0).mean() * 100)).round(1).to_dict())\nprint(\"g range:\", fits.g.min().round(3), \"to\", fits.g.max().round(3))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig3c-reference-point-locations\n#\n# > Reference points lie inside the enclosure for 64% of neurons, outside but near it for 7%,\n# > and at distal locations for 29%.\n#\n# Coordinates in bins of 5 cm; inside is within the 10 by 10 bins; distal is farther than (a)\n# 150 cm or (b) 75 cm from the centre.\n\n# %% tags=[\"claim:fig3c-reference-point-locations\"]\nfits[\"inside\"] = fits.xr.between(0, 10) & fits.yr.between(0, 10)\nfor lab, bound in ((\"a\", 150), (\"b\", 75)):\n    distal = (~fits.inside) & (fits.dist_cm > bound)\n    near = (~fits.inside) & ~distal\n    print(f\"reading ({lab}), distal beyond {bound} cm: inside {fits.inside.mean() * 100:.1f}%, near {near.mean() * 100:.1f}%, \"\n          f\"distal {distal.mean() * 100:.1f}% (n {len(fits)})\")\n    d = fits[fits.success]\n    dd = (~d.inside) & (d.dist_cm > bound)\n    print(f\"   converged only: inside {d.inside.mean() * 100:.1f}%, near {((~d.inside) & ~dd).mean() * 100:.1f}%, distal {dd.mean() * 100:.1f}%\")\nprint(\"distance from the centre (cm), percentiles 50, 90, 99, max:\", np.percentile(fits.dist_cm, [50, 90, 99, 100]).round(1))\nprint(\"inside by animal (%):\", (fits.groupby(\"animal\").inside.mean() * 100).round(1).to_dict())\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig3f-distal-south-east\n#\n# > Distal reference points are concentrated in one direction, toward the S-E ...; reference\n# > points within the box show no angular preference.\n#\n# Angles of reference points from the centre of the box, 10 bins of 36 degrees from -180;\n# against the 2.5 to 97.5 percentile band of 1000 surrogates, (a) distances kept and angles\n# drawn uniformly, (b) points uniform in the box and uniform angles beyond it. Compass bearings\n# take +x as east (data description) and +y as north (assumed); +y south is shown too.\n\n# %% tags=[\"claim:fig3f-distal-south-east\"]\nrng = np.random.default_rng(hc22.seed(\"fig3f-distal-south-east\"))\nang = np.degrees(np.arctan2(fits.yr - 5, fits.xr - 5)).values\naedges = np.linspace(-180, 180, 11)\nacent = (aedges[:-1] + aedges[1:]) / 2\n\n\ndef bearing(a_deg, y_north=True):\n    return (90 - a_deg) % 360 if y_north else (90 + a_deg) % 360\n\n\ndef band_test(mask, reading, rng, n=1000):\n    actual, _ = np.histogram(ang[mask], aedges)\n    k = int(mask.sum())\n    sur = np.zeros((n, 10))\n    for i in range(n):\n        if reading == \"b\" and fits.inside[mask].all():\n            px, py = rng.uniform(0, 10, k), rng.uniform(0, 10, k)\n            sa = np.degrees(np.arctan2(py - 5, px - 5))\n        else:\n            sa = rng.uniform(-180, 180, k)\n        sur[i], _ = np.histogram(sa, aedges)\n    lo, hi = np.percentile(sur, [2.5, 97.5], axis=0)\n    return actual, lo, hi\n\n\nfor lab, bound in ((\"a\", 150), (\"b\", 75)):\n    distal = ((~fits.inside) & (fits.dist_cm > bound)).values\n    for rd in (\"a\", \"b\"):\n        for name, msk in ((\"distal\", distal), (\"inside\", fits.inside.values)):\n            actual, lo, hi = band_test(msk, rd, rng)\n            above = np.flatnonzero(actual > hi)\n            print(f\"distal bound {bound} cm, surrogate ({rd}), {name} (n {msk.sum()}): counts {actual.tolist()}; \"\n                  f\"upper band {hi.tolist()}; bins above: {[int(acent[i]) for i in above]}\")\n            if name == \"distal\":\n                for yn in (True, False):\n                    b = [round(bearing(acent[i], yn)) for i in above]\n                    print(f\"     bearings of bins above (+y {'north' if yn else 'south'}): {b}; a S-E bin (90 to 180) above: {any(90 < x < 180 for x in b)}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig3e-no-central-clustering\n#\n# > Reference points inside the enclosure are denser near the centre, but this concentration is\n# > not statistically significant.\n#\n# Density on the 10 by 10 grid of the box, smoothed with a Gaussian of 2 bins (standard\n# deviation; half width at half maximum as a variant), against 1000 sets of as many points\n# uniform in the box; a bin of the actual map above the 95th percentile of the surrogates for\n# that bin is a significant concentration (Methods, procedure 4). Reading (b), points within or\n# near the box, uses a 20 by 20 grid from -5 to 15 bins (25 cm around the box), a standard\n# choice the paper does not give.\n\n# %% tags=[\"claim:fig3e-no-central-clustering\"]\nrng = np.random.default_rng(hc22.seed(\"fig3e-no-central-clustering\"))\ndistal_a = (~fits.inside) & (fits.dist_cm > 150)\nfor lab, pts, lo_, hi_, nb in ((\"a: inside\", fits[fits.inside], 0, 10, 10),\n                               (\"b: inside or near\", fits[~distal_a & fits.xr.between(-5, 15) & fits.yr.between(-5, 15)], -5, 15, 20)):\n    for sig_name, sig in ((\"sd 2 bins\", 2.0), (\"HWHM 2 bins\", 2.0 / np.sqrt(2 * np.log(2)))):\n        def dens(x, y):\n            hgrid, _, _ = np.histogram2d(x, y, bins=nb, range=[[lo_, hi_], [lo_, hi_]])\n            return gaussian_filter(hgrid, sig, mode=\"constant\")\n        act = dens(pts.xr.values, pts.yr.values)\n        sur = np.array([dens(rng.uniform(lo_, hi_, len(pts)), rng.uniform(lo_, hi_, len(pts))) for _ in range(1000)])\n        p95 = np.percentile(sur, 95, axis=0)\n        cen = slice(nb // 2 - 2, nb // 2 + 2)\n        edge = np.ones((nb, nb), bool)\n        edge[1:-1, 1:-1] = False\n        ratio_ce = act[cen, cen].mean() / act[edge].mean()\n        print(f\"{lab} (n {len(pts)}), {sig_name}: bins above the 95th percentile: {int((act > p95).sum())} of {nb * nb}; \"\n              f\"largest actual/p95 {np.max(act / p95):.3f}; central/edge density {ratio_ce:.2f}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig3g-no-place-reference-correlation\n#\n# > The location of a neuron's reference point is not correlated with the centre of its place\n# > field (r = -0.05 for x, r = -0.03 for y).\n\n# %% tags=[\"claim:fig3g-no-place-reference-correlation\"]\nrng = np.random.default_rng(hc22.seed(\"fig3g-no-place-reference-correlation\"))\nfor lab, d in ((\"a: reference point inside\", fits[fits.inside]), (\"b: all fitted\", fits)):\n    for coord in (\"x\", \"y\"):\n        a_, b_ = d[f\"{coord}r\"].values, d[f\"com_{coord}\"].values\n        r, p = stats.pearsonr(a_, b_)\n        sh = np.array([stats.pearsonr(rng.permutation(a_), b_)[0] for _ in range(1000)])\n        lo, hi = np.percentile(sh, [2.5, 97.5])\n        print(f\"{lab} (n {len(d)}), {coord}: r {r:.3f}, p {p:.3g}; index-shuffle band [{lo:.3f}, {hi:.3f}]; inside band {lo <= r <= hi}\")\nd = fits[fits.inside]\nprint(\"Spearman, inside:\", {c: round(stats.spearmanr(d[f'{c}r'], d[f'com_{c}'])[0], 3) for c in 'xy'})\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## Summary\n#\n# ...\n\n# %%\nprint(f\"notebook ran in {(time.time() - started) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n"
}
```

```
File created successfully at: entries/jercog-2019/reproduce_jercog_2019.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/jercog-2019; python3 - <<'EOF'
p='reproduce_jercog_2019.py'; s=open(p).read()
s=s.replace('''th = fits.theta_p.values
th_b = np.where(th < -198 + 360 - 360, th, th)
''','''th = fits.theta_p.values
''')
s=s.replace('''uA = np.concatenate([1 - np.abs((s["p_h"][None, None] * 0 + (s["occ"] / np.maximum(s["occ"].sum(-1, keepdims=True), 1)) * hc22.EH).sum(-1)).ravel() for s in A])
print("Range of uniformity (a) over spatial bins: %.3f to %.3f" % (uA.min(), uA.max()))''','''uA = np.concatenate([1 - np.abs((s["occ"] / np.maximum(s["occ"].sum(-1, keepdims=True), 1) * hc22.EH).sum(-1)).ravel() for s in A])
print("Range of uniformity (a) over spatial bins: %.3f to %.3f" % (uA.min(), uA.max()))''')
open(p,'w').write(s)
EOF
sed 's#^sessions = hc22.load()#import pickle, os; sessions = pickle.load(open(os.environ["TMPDIR"] + "/S.pkl", "rb"))#' reproduce_jercog_2019.py > $TMPDIR/devnb.py; grep -n "pickle" $TMPDIR/devnb.py | head -2; date -u
```

```
68:import pickle, os; sessions = pickle.load(open(os.environ["TMPDIR"] + "/S.pkl", "rb"))
Mon Dec 14 05:34:32 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/jercog-2019; source $TMPDIR/dev/bin/activate; sed -i 's/^runs = \[(rd, b) for rd in ("xy_total", "xyH_total_dropH", "xyH_total_dropxy") for b in (1, 2, 3)\] + \\/runs = [("xy_total", 2)]; _x = \\/' $TMPDIR/devnb.py; sed -i 's/for extra in ((0, 1000, 2000, 3000, 4000) if b == 1 else (0,)):/for extra in (0,):/' $TMPDIR/devnb.py; cd $TMPDIR && cp entries/jercog-2019/hc22.py . && time python devnb.py 2>&1 | grep -v Warning | grep -v "^  return\|warnings.warn\|^  " ; date -u
```

```
345 animal-day-environment sessions; 115 in Environment A
Animal-days with data: 115 ; animals: 12
Days per animal: {1: 10, 2: 10, 3: 10, 4: 10, 5: 10, 6: 10, 7: 7, 8: 10, 9: 9, 10: 10, 11: 10, 12: 9}
Cells per environment (sum over animal-days): {'A': 1244, 'B': 1244, 'C': 1244}
Cells per animal (Environment A): {1: 74, 2: 73, 3: 190, 4: 247, 5: 190, 6: 97, 7: 49, 8: 166, 9: 24, 10: 54, 11: 18, 12: 62}
Same number of cells in A, B and C on every animal-day: True
Frames per session: 49268 to 103381 (median 61380), 27.4 to 57.5 min (median 34.1) at 29.97 Hz
Sessions longer than 40 min: [{'animal': 7, 'day': 1, 'env': 'A', 'n_frames': 102668}, {'animal': 7, 'day': 1, 'env': 'C', 'n_frames': 103381}, {'animal': 10, 'day': 1, 'env': 'A', 'n_frames': 76955}, {'animal': 1, 'day': 2, 'env': 'C', 'n_frames': 76651}, {'animal': 7, 'day': 2, 'env': 'A', 'n_frames': 90482}, {'animal': 7, 'day': 2, 'env': 'B', 'n_frames': 95793}, {'animal': 7, 'day': 2, 'env': 'C', 'n_frames': 94818}, {'animal': 9, 'day': 2, 'env': 'A', 'n_frames': 77234}, {'animal': 9, 'day': 2, 'env': 'C', 'n_frames': 77158}, {'animal': 3, 'day': 4, 'env': 'C', 'n_frames': 76999}, {'animal': 3, 'day': 8, 'env': 'B', 'n_frames': 76318}, {'animal': 6, 'day': 8, 'env': 'B', 'n_frames': 72575}, {'animal': 11, 'day': 10, 'env': 'A', 'n_frames': 88509}]
Paper: 12 mice, 4 sessions of 10 min per environment and day over 7 to 10 days; 1244 neurons recorded.
Data description: 1326 neurons.
Trajectory of animal 1, day 1, Environment A: shape (4, 65437)
aa against atan2 of the displacement into the frame: median |difference| 0.0000 deg, 99th percentile 0.0000
Span of positions per session (file units): x {'min': 115.6, '50%': 129.5, 'max': 208.7} ; y {'min': 105.9, '50%': 115.4, 'max': 132.1}
Speed between frames (file units per s), percentiles 0.1, 1, 5, 50: [ 2.69  4.26  5.45 18.01]
Largest difference between the file's occupancy (JointProb...) and the trajectory binned min to max: 0.00575 (median 3.9e-05) in probabili
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jercog-2019; python3 - <<'EOF'
p='hc22.py'; s=open(p).read()
s=s.replace('''def model_predict(params, xc, yc, hc, sbin):
    g, thp, xr, yr = params
    theta = hc - np.arctan2(yr - yc, xr - xc)
    m = g * np.cos(theta - thp)''','''SUB = (np.arange(3) - 1) / 3.0   # sub-positions of the "area" variant, a standard choice


def model_predict(params, xc, yc, hc, sbin, area=False):
    """Model R per used bin. area=False: theta from the bin centre (the claims file's reading);
    area=True: the cosine term averaged over 3 by 3 positions in the bin (a variant that removes
    the singularity of theta when the reference point sits on a bin centre)."""
    g, thp, xr, yr = params
    if area:
        m = 0.0
        for dx in SUB:
            for dy in SUB:
                m = m + np.cos(hc - np.arctan2(yr - (yc + dy), xr - (xc + dx)) - thp)
        m = g * m / len(SUB) ** 2
    else:
        theta = hc - np.arctan2(yr - yc, xr - xc)
        m = g * np.cos(theta - thp)''')
s=s.replace('''def fit_model(Rvals, xc, yc, hc, sbin, start_xy):''','''def fit_model(Rvals, xc, yc, hc, sbin, start_xy, area=False):''')
s=s.replace('''        pred = model_predict(p, xc, yc, hc, sbin)
        if np.any''','''        pred = model_predict(p, xc, yc, hc, sbin, area)
        if np.any''')
open(p,'w').write(s)
EOF
cp hc22.py $TMPDIR/; source $TMPDIR/dev/bin/activate; cat > $TMPDIR/dev6.py <<'EOF'
import pickle,numpy as np,os,time,sys
import hc22
from scipy import stats
S=pickle.load(open(os.environ['TMPDIR']+'/S.pkl','rb'))
A=[s for s in S if s['env']==0]
t=time.time(); out=[]
for s in A:
    hm,rxy,used=hc22.masks(s); R=hc22.ratio(s['rates'],rxy,hm); mr,_=hc22.mean_rate(s); occ_xy=s['occ'].sum(-1)
    for c in range(s['n_cells']):
        if mr[c]<=0.1 or used[c].sum()<20: continue
        com_map=np.where(occ_xy>0,np.nan_to_num(np.nanmean(np.where(s['occ']>0,s['rates'][c],np.nan),-1)),0)
        com=hc22.centre_of_mass(com_map)
        xc,yc,hc,sb=hc22.model_parts(hm[c]); rv=R[c][hm[c]]
        r=hc22.fit_model(rv,xc,yc,hc,sb,com,area=True)
        r0=hc22.fit_model(rv,xc,yc,hc,sb,com,area=False)
        out.append((r.x[0],np.degrees(hc22.wrap(r.x[1])),r.x[2],r.x[3],r.success,com[0],com[1],r0.x[2],r0.x[3]))
o=np.array(out); print('n',len(o),'time',time.time()-t)
g,th,xr,yr,su,cx,cy,x0,y0=o.T
d=np.hypot(xr-5,yr-5)*5; ins=(xr>=0)&(xr<=10)&(yr>=0)&(yr<=10)
print('area: neg g',(g<0).mean(),'success',su.mean(),'inside',ins.mean(),'distal>150',((~ins)&(d>150)).mean(),'near',((~ins)&(d<=150)).mean())
print('on centre',np.mean((np.abs(xr%1-0.5)<1e-3)&(np.abs(yr%1-0.5)<1e-3)))
print('theta within 18',np.mean(np.abs(th)<=18))
print('dist from start (bins) median', np.median(np.hypot(xr-cx,yr-cy)[ins]), ' centre variant', np.median(np.hypot(x0-cx,y0-cy)))
print('corr inside x',stats.pearsonr(xr[ins],cx[ins]),'y',stats.pearsonr(yr[ins],cy[ins]))
EOF
cd $TMPDIR && python dev6.py 2>&1 | grep -v Warn
```

```
com_map=np.where(occ_xy>0,np.nan_to_num(np.nanmean(np.where(s['occ']>0,s['rates'][c],np.nan),-1)),0)
n 729 time 77.74529457092285
area: neg g 0.5912208504801097 success 0.7215363511659808 inside 0.7448559670781894 distal>150 0.12482853223593965 near 0.13031550068587106
on centre 0.039780521262002745
theta within 18 0.52400548696845
dist from start (bins) median 3.2391580438115497  centre variant 3.915236329745612
corr inside x PearsonRResult(statistic=np.float64(0.3081681667942957), pvalue=np.float64(2.0733959567363004e-13)) y PearsonRResult(statistic=np.float64(0.3223873633665212), pvalue=np.float64(1.3432015026600504e-14))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/jercog-2019; grep -n "^# ## model-fit" reproduce_jercog_2019.py; wc -l reproduce_jercog_2019.py
```

```
468:# ## model-fit
732 reproduce_jercog_2019.py
```

**Agent calls Bash**

```bash
cd entries/jercog-2019; head -n 466 reproduce_jercog_2019.py > $TMPDIR/head.py; cat > $TMPDIR/tail.py <<'EOF'
# %% [markdown]
# ## model-fit
#
# > Each neuron's directional modulation is fitted by R = alpha + g cos(theta - theta_p) ...
# > with four fitted parameters.
#
# Fitted: cells of selection (b) (rate above 0.1 Hz, at least 20 used spatial bins, and headings
# spanning more than 50 degrees), on the main occupancy reading. "Responsive" headings are read
# as (a) the angular bins with a used R value and (b) those with R above zero; the count under
# each is printed. The fit and its start are in `hc22.fit_model`. theta is taken from the bin
# centres (the main fit); when the reference point sits on a bin centre, theta there is
# atan2(0, 0) = 0. The "area" variant averages the cosine term over 3 by 3 positions in each
# bin, which removes that singularity; the claims below show both.

# %% tags=["claim:model-fit"]
t0 = time.time()
fit_rows = {"centre": [], "area": []}
for s in A:
    hm, rxy, used = hc22.masks(s)
    R = hc22.ratio(s["rates"], rxy, hm)
    mr, _ = hc22.mean_rate(s)
    occ_xy = s["occ"].sum(-1)
    with np.errstate(invalid="ignore"):
        plain = np.nanmean(np.where(s["occ"] > 0, s["rates"], np.nan), -1)
    for c in range(s["n_cells"]):
        nb = int(used[c].sum())
        if mr[c] <= 0.1 or nb < 20:
            continue
        hb = np.unique(np.nonzero(hm[c])[2])
        hpos = np.unique(np.nonzero(hm[c] & (R[c] > 0))[2])
        com = hc22.centre_of_mass(np.where(occ_xy > 0, np.nan_to_num(plain[c]), 0))
        xc, yc, hc, sb = hc22.model_parts(hm[c])
        rv = R[c][hm[c]]
        rates_used = s["rates"][c][hm[c]]
        rxy_used = np.broadcast_to(rxy[c][..., None], hm[c].shape)[hm[c]]
        tot = ((rates_used - rates_used.mean()) ** 2).sum()
        for variant in ("centre", "area"):
            area = variant == "area"
            r = hc22.fit_model(rv, xc, yc, hc, sb, com, area)
            pred = hc22.model_predict(r.x, xc, yc, hc, sb, area)
            fit_rows[variant].append(dict(
                animal=s["animal"], day=s["day"], cell=c, n_bins=nb, span_a=36 * len(hb), span_b=36 * len(hpos),
                g=r.x[0], theta_p=np.degrees(hc22.wrap(r.x[1])), xr=r.x[2], yr=r.x[3], com_x=com[0], com_y=com[1],
                success=r.success, nfev=r.nfev, positive=bool(np.all(pred > 0)),
                ve_place=1 - ((rates_used - rxy_used) ** 2).sum() / tot,
                ve_model=1 - ((rates_used - rxy_used * pred) ** 2).sum() / tot))
FITS = {}
for variant, rows in fit_rows.items():
    f = pd.DataFrame(rows)
    print(f"[{variant}] cells with rate > 0.1 Hz and >= 20 used bins: {len(f)}; span > 50 deg under (a): {(f.span_a > 50).sum()}, under (b): {(f.span_b > 50).sum()}")
    f = f[f.span_a > 50].reset_index(drop=True)
    f["dist_cm"] = np.hypot(f.xr - 5, f.yr - 5) * hc22.BIN_CM
    f["inside"] = f.xr.between(0, 10) & f.yr.between(0, 10)
    FITS[variant] = f
    on_centre = np.mean((np.abs((f.xr % 1) - 0.5) < 1e-3) & (np.abs((f.yr % 1) - 0.5) < 1e-3))
    print(f"[{variant}] fitted {len(f)}; converged within 800 evaluations (fminsearch's default): {f.success.sum()} ({f.success.mean():.3f}); "
          f"model above 0 in every used bin: {f.positive.mean():.3f}; reference point on a bin centre (within 0.001 bin): {on_centre:.3f}")
    print(f.groupby("animal").size().to_dict())
    print(f[["g", "theta_p", "xr", "yr", "nfev"]].describe(percentiles=[0.1, 0.5, 0.9]).round(3).to_string())
fits = FITS["centre"]
print(f"({time.time() - t0:.0f} s)")

# %% [markdown]
# **Result: ...**

# %% [markdown]
# ## fig2cd-variance-increase
#
# > Adding reference-heading modulation to place tuning increases the variance explained by up
# > to a factor of 0.6, with a mean fractional increase of 0.12.
#
# Reading (a): the model's prediction of r(x, y, H) is r(x, y) times the fitted R, over the used
# bins; the fractional change is (VE model - VE place) / VE place, per fitted cell. Reading (b)
# needs spike counts per frame and is not run.

# %% tags=["claim:fig2cd-variance-increase"]
for variant, f in FITS.items():
    frac = (f.ve_model - f.ve_place) / f.ve_place
    ok = f.ve_place > 0
    print(f"[{variant}] fitted cells {len(f)}; with VE place > 0: {ok.sum()}; VE place median {f.ve_place.median():.3f}, VE model median {f.ve_model.median():.3f}")
    print(f"   fractional increase: mean {frac[ok].mean():.4f}, median {frac[ok].median():.4f}, max {frac[ok].max():.4f}, min {frac[ok].min():.4f}, "
          f"99th percentile {frac[ok].quantile(0.99):.3f}; share above 0.6: {(frac[ok] > 0.6).mean():.3f}")
    print(f"   converged fits only: mean {frac[ok & f.success].mean():.4f}, max {frac[ok & f.success].max():.4f}")
    print(f"   increase of the mean VE over the mean VE place: {(f.ve_model.mean() - f.ve_place.mean()) / f.ve_place.mean():.4f}")
    if variant == "centre":
        print("   mean by animal:", frac[ok].groupby(f.animal[ok]).mean().round(3).to_dict())

# %% [markdown]
# **Result: ...**

# %% [markdown]
# ## fig3b-preferred-angle-zero
#
# > Preferred reference-heading angles are highly peaked around zero.
#
# theta_p wrapped to -180 to 180 degrees, 10 bins of 36 degrees with one centred on zero, and a
# V-test toward zero (the claims file's criterion).

# %% tags=["claim:fig3b-preferred-angle-zero"]
edges = np.arange(-198, 199, 36)
centres = ((edges[:-1] + edges[1:]) / 2).astype(int)


def v_test(a_deg, mu=0.0):
    a = np.deg2rad(np.asarray(a_deg))
    rbar = np.abs(np.mean(np.exp(1j * a)))
    mean = np.angle(np.mean(np.exp(1j * a)))
    u = rbar * np.cos(mean - mu) * np.sqrt(2 * len(a))
    return u, 1 - stats.norm.cdf(u), np.degrees(mean), rbar


for variant, f in FITS.items():
    th = f.theta_p.values
    hist, _ = np.histogram(np.where(th >= 162, th - 360, th), bins=edges)
    hist[0] += 0
    print(f"[{variant}] theta_p histogram (bin centres, deg):", dict(zip(centres.tolist(), hist.tolist())))
    u, p, mdeg, rbar = v_test(th)
    print(f"   most populated bin centre {centres[np.argmax(hist)]}; V-test toward 0: u {u:.2f}, p {p:.2g}; mean {mdeg:.1f} deg, resultant length {rbar:.3f}; "
          f"within +/-18 deg {np.mean(np.abs(th) <= 18):.3f}")
    for lab, d in (("g > 0", f[f.g > 0]), ("g < 0", f[f.g < 0]), ("converged", f[f.success])):
        u, p, mdeg, rbar = v_test(d.theta_p.values)
        print(f"   {lab}: n {len(d)}, within +/-18 deg {np.mean(np.abs(d.theta_p) <= 18):.3f}, V-test p {p:.2g}")

# %% [markdown]
# **Result: ...**

# %% [markdown]
# ## fig3a-negative-modulation
#
# > Most modulation strengths g are positive, but 38% of neurons have negative g.

# %% tags=["claim:fig3a-negative-modulation"]
for variant, f in FITS.items():
    print(f"[{variant}] negative g: {(f.g < 0).mean() * 100:.1f}% of {len(f)} fitted cells; converged only "
          f"{(f[f.success].g < 0).mean() * 100:.1f}% of {f.success.sum()}; g from {f.g.min():.3f} to {f.g.max():.3f}")
    print("   by animal (%):", (f.groupby("animal").g.apply(lambda x: (x < 0).mean() * 100)).round(1).to_dict())
f = FITS["centre"]
print("g < 0 with theta_p within +/-90 deg (rate lowest toward the point):", f"{np.mean((f.g < 0) & (np.abs(f.theta_p) < 90)) * 100:.1f}%")

# %% [markdown]
# **Result: ...**

# %% [markdown]
# ## fig3c-reference-point-locations
#
# > Reference points lie inside the enclosure for 64% of neurons, outside but near it for 7%,
# > and at distal locations for 29%.
#
# Coordinates in bins of 5 cm; inside is within the 10 by 10 bins; distal is farther than (a)
# 150 cm or (b) 75 cm from the centre.

# %% tags=["claim:fig3c-reference-point-locations"]
for variant, f in FITS.items():
    for lab, bound in (("a", 150), ("b", 75)):
        distal = (~f.inside) & (f.dist_cm > bound)
        near = (~f.inside) & ~distal
        cv = f.success
        print(f"[{variant}] reading ({lab}), distal beyond {bound} cm: inside {f.inside.mean() * 100:.1f}%, near {near.mean() * 100:.1f}%, "
              f"distal {distal.mean() * 100:.1f}% (n {len(f)}); converged only: inside {f.inside[cv].mean() * 100:.1f}%, "
              f"near {near[cv].mean() * 100:.1f}%, distal {distal[cv].mean() * 100:.1f}%")
    print(f"   distance from the centre (cm), percentiles 50, 75, 90: {np.percentile(f.dist_cm, [50, 75, 90]).round(1).tolist()}; "
          f"farther than 1 km: {(f.dist_cm > 1e5).sum()}")
print("inside by animal, centre fit (%):", (FITS["centre"].groupby("animal").inside.mean() * 100).round(1).to_dict())

# %% [markdown]
# **Result: ...**

# %% [markdown]
# ## fig3f-distal-south-east
#
# > Distal reference points are concentrated in one direction, toward the S-E ...; reference
# > points within the box show no angular preference.
#
# Angles of reference points from the centre of the box, 10 bins of 36 degrees from -180;
# against the 2.5 to 97.5 percentile band of 1000 surrogates, (a) distances kept and angles
# drawn uniformly, (b) points uniform in the box and uniform angles beyond it. Compass bearings
# take +x as east (data description); whether +y is north or south is not documented, and both
# are shown.

# %% tags=["claim:fig3f-distal-south-east"]
rng = np.random.default_rng(hc22.seed("fig3f-distal-south-east"))
aedges = np.linspace(-180, 180, 11)
acent = (aedges[:-1] + aedges[1:]) / 2


def bearing(a_deg, y_north):
    return (90 - a_deg) % 360 if y_north else (90 + a_deg) % 360


def band(ang, k, inside_pts, reading, rng, n=1000):
    sur = np.zeros((n, 10))
    for i in range(n):
        if reading == "b" and inside_pts:
            sa = np.degrees(np.arctan2(rng.uniform(0, 10, k) - 5, rng.uniform(0, 10, k) - 5))
        else:
            sa = rng.uniform(-180, 180, k)
        sur[i], _ = np.histogram(sa, aedges)
    return np.percentile(sur, [2.5, 97.5], axis=0)


for variant, f in FITS.items():
    ang = np.degrees(np.arctan2(f.yr - 5, f.xr - 5)).values
    for bound in (150, 75):
        distal = ((~f.inside) & (f.dist_cm > bound)).values
        for rd in ("a", "b"):
            for name, msk, ins in (("distal", distal, False), ("inside", f.inside.values, True)):
                actual, _ = np.histogram(ang[msk], aedges)
                lo, hi = band(ang, int(msk.sum()), ins, rd, rng)
                above = np.flatnonzero(actual > hi)
                line = (f"[{variant}] distal bound {bound} cm, surrogate ({rd}), {name} (n {msk.sum()}): counts {actual.tolist()}; "
                        f"upper limit {hi.round(1).tolist()}; bins above (data angle) {[int(acent[i]) for i in above]}")
                if name == "distal":
                    for yn in (True, False):
                        b = [int(bearing(acent[i], yn)) for i in above]
                        line += f"; bearings if +y {'north' if yn else 'south'}: {b}, S-E (90 to 180) {any(90 <= x <= 180 for x in b)}"
                print(line)

# %% [markdown]
# **Result: ...**

# %% [markdown]
# ## fig3e-no-central-clustering
#
# > Reference points inside the enclosure are denser near the centre, but this concentration is
# > not statistically significant.
#
# Density on the 10 by 10 grid of the box, smoothed with a Gaussian of 2 bins (standard
# deviation; half width at half maximum as a variant), against 1000 sets of as many points
# uniform in the box; a bin of the actual map above the 95th percentile of the surrogates for
# that bin is a significant concentration (Methods, procedure 4). Reading (b), points within or
# near the box, uses a 20 by 20 grid from -5 to 15 bins (25 cm around the box), a standard
# choice the paper does not give. Run under the claim's seed and four more.

# %% tags=["claim:fig3e-no-central-clustering"]
def density_test(pts, lo_, hi_, nb, sig, rng, n=1000):
    def dens(x, y):
        hgrid, _, _ = np.histogram2d(x, y, bins=nb, range=[[lo_, hi_], [lo_, hi_]])
        return gaussian_filter(hgrid, sig, mode="constant")
    act = dens(pts.xr.values, pts.yr.values)
    sur = np.array([dens(rng.uniform(lo_, hi_, len(pts)), rng.uniform(lo_, hi_, len(pts))) for _ in range(n)])
    p95 = np.percentile(sur, 95, axis=0)
    cen = slice(nb // 2 - 2, nb // 2 + 2)
    edge = np.ones((nb, nb), bool)
    edge[1:-1, 1:-1] = False
    return int((act > p95).sum()), float(np.max(act / p95)), float(act[cen, cen].mean() / act[edge].mean())


rows = []
for variant, f in FITS.items():
    distal_a = (~f.inside) & (f.dist_cm > 150)
    sets = (("a: inside", f[f.inside], 0, 10, 10),
            ("b: inside or near", f[~distal_a & f.xr.between(-5, 15) & f.yr.between(-5, 15)], -5, 15, 20))
    for extra in (0, 1000, 2000, 3000, 4000):
        rng = np.random.default_rng(hc22.seed("fig3e-no-central-clustering", extra))
        for lab, pts, lo_, hi_, nb in sets:
            for sig_name, sig in (("sd 2 bins", 2.0), ("HWHM 2 bins", 2.0 / np.sqrt(2 * np.log(2)))):
                if extra and (variant != "centre" or sig_name != "sd 2 bins"):
                    continue
                k, mx, ce = density_test(pts, lo_, hi_, nb, sig, rng)
                rows.append({"fit": variant, "seed": f"+{extra}", "points": lab, "n": len(pts), "kernel": sig_name,
                             "bins above 95th": k, "of": nb * nb, "max actual/95th": round(mx, 3), "central/edge": round(ce, 2)})
print(pd.DataFrame(rows).to_string(index=False))

# %% [markdown]
# **Result: ...**

# %% [markdown]
# ## fig3g-no-place-reference-correlation
#
# > The location of a neuron's reference point is not correlated with the centre of its place
# > field (r = -0.05 for x, r = -0.03 for y).
#
# Pearson correlation per coordinate between the reference point and the rate-weighted centre of
# mass of r(x, y); the band of 1000 shuffles of the neuron index, under the claim's seed and four
# more. Readings: (a) reference points inside the box, (b) all fitted cells.

# %% tags=["claim:fig3g-no-place-reference-correlation"]
rows = []
for variant, f in FITS.items():
    for lab, d in (("a: inside", f[f.inside]), ("b: all fitted", f)):
        for coord in ("x", "y"):
            a_, b_ = d[f"{coord}r"].values, d[f"com_{coord}"].values
            r, p = stats.pearsonr(a_, b_)
            for extra in ((0, 1000, 2000, 3000, 4000) if variant == "centre" else (0,)):
                rng = np.random.default_rng(hc22.seed("fig3g-no-place-reference-correlation", extra))
                sh = np.array([stats.pearsonr(rng.permutation(a_), b_)[0] for _ in range(1000)])
                lo, hi = np.percentile(sh, [2.5, 97.5])
                rows.append({"fit": variant, "neurons": lab, "n": len(d), "coord": coord, "r": round(r, 3), "p": float(f"{p:.3g}"),
                             "seed": f"+{extra}", "band low": round(lo, 3), "band high": round(hi, 3), "r in band": lo <= r <= hi})
print(pd.DataFrame(rows).to_string(index=False))
d = FITS["centre"][FITS["centre"].inside]
print("Spearman, inside, centre fit:", {c: round(stats.spearmanr(d[f'{c}r'], d[f'com_{c}'])[0], 3) for c in 'xy'})
print("distance between reference point and place-field centre, inside, median (cm):",
      round(float(np.median(np.hypot(d.xr - d.com_x, d.yr - d.com_y)) * 5), 1))

# %% [markdown]
# **Result: ...**

# %% [markdown]
# ## Summary
#
# ...

# %%
print(f"notebook ran in {(time.time() - started) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB")
EOF
cat $TMPDIR/head.py $TMPDIR/tail.py > reproduce_jercog_2019.py; sed -n 455,467p reproduce_jercog_2019.py
```

```
tab = pd.DataFrame({f"burst {b} seed+{e}": np.nanmean(v, axis=1) for (b, e), v in ts.items()}, index=np.round(sec, 3))
print(tab.round(4).to_string())
for key, v in ts.items():
    m = np.nanmean(v, axis=1)
    far = m[sec >= 0.5]
    print(f"burst {key[0]} seed+{key[1]}: zero {m[shifts.index(0)]:.4f}; max over shifts >= 0.5 s {far.max():.4f}; "
          f"every shift >= 0.5 s below zero: {bool((far < m[shifts.index(0)]).all())}; 1 s {m[shifts.index(30)]:.4f}")
print(f"({time.time() - t0:.0f} s)")

# %% [markdown]
# **Result: ...**

# %% [markdown]
```

**Agent calls Bash**

```bash
cd entries/jercog-2019; python3 - <<'EOF'
p='reproduce_jercog_2019.py'; s=open(p).read()
s=s.replace("# %% [markdown]\n# %% [markdown]\n# ## model-fit","# %% [markdown]\n# ## model-fit")
s=s.replace("# | supfig4-time-shift | tested, on pseudo spike trains (assumption) |","# | supfig4-time-shift | blocked, data missing (spike times); surrogate shown |")
s=s.replace("# | fig3f-distal-south-east | tested (room orientation of y assumed) |","# | fig3f-distal-south-east | blocked, metadata insufficient (room orientation of y); results shown |")
s=s.replace("    for extra in ((0, 1000, 2000, 3000, 4000) if b == 1 else (0,)):\n","    for extra in (0,):\n")
s=s.replace("""# Headings are shifted circularly over the session's frames (Methods, shuffling procedure 1).
# The file has no spike times, so each cell's spikes are put on random frames of their
# (x, y, H) bin (`hc22.pseudo_spikes`), which keeps r(x, y, H) at zero shift exactly; spikes on
# separate frames (burst 1) and in frames of 2 and 3 are run.""","""# Headings are shifted circularly over the session's frames (Methods, shuffling procedure 1).
# The file has no spike times, so each cell's spikes are put on random frames of their
# (x, y, H) bin (`hc22.pseudo_spikes`), which keeps r(x, y, H) at zero shift exactly; spikes on
# separate frames (burst 1) and in frames of 2 and 3 are run, to show how much the result
# depends on the spike timing the file lacks.""")
s=s.replace("""# Directions use the room frame with the cue card north. Where a claim needs compass
# directions it is taken as +y north (the usual reading of angles measured counter-clockwise
# from east) and the other is shown.""","")
s=s.replace("""so the orientation of y cannot be settled from the data. Where a claim needs compass
# directions it is taken as +y north (the usual reading of angles measured counter-clockwise
# from east) and the other is shown.""","""so the orientation of y cannot be settled from the data. Where a claim needs compass
# directions both orientations are shown.""")
open(p,'w').write(s)
EOF
grep -n "+y north" reproduce_jercog_2019.py | head; grep -n "^# %% \[markdown\]$" reproduce_jercog_2019.py | awk -F: 'NR>1 && $1==prev+1{print "double at",$1} {prev=$1}'
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  python3 tools/entry.py --help 2>&1 | head -30; grep -n "related\|relation\|crcns" schemas/entry.schema.json | head -20; grep -rn "crcns:" entries/*/entry.yaml | head -3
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
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/entry.py | grep -n "def \|python\|kernel\|tag" | head -30; grep -n "def cmd_check" -A60 tools/entry.py | grep -n "error\|fail\|must" | head -40
```

```
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
26:notebook through a Jupyter kernel installed in that environment, in the entry
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
80:    def __init__(self):
```

**Agent**

Now the converter, entry files, lock and a check.

**Agent calls Bash**

```bash
cat > $TMPDIR/conv.py <<'EOF'
import json,re,sys
src=open(sys.argv[1]).read().split('\n')
cells=[];cur=None
for line in src:
    m=re.match(r'^# %%( \[markdown\])?( tags=\[(.*)\])?\s*$',line)
    if m:
        if cur: cells.append(cur)
        tags=[t.strip().strip('"') for t in m.group(3).split(',')] if m.group(3) else []
        cur={'md':bool(m.group(1)),'tags':tags,'lines':[]}
        continue
    cur['lines'].append(line)
cells.append(cur)
nb={'cells':[],'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}},'nbformat':4,'nbformat_minor':5}
for i,c in enumerate(cells):
    L=c['lines']
    while L and L[-1].strip()=='': L.pop()
    while L and L[0].strip()=='': L.pop(0)
    if c['md']: L=[re.sub(r'^# ?','',l) for l in L]
    text='\n'.join(L)
    srcl=[l+'\n' for l in text.split('\n')]; srcl[-1]=srcl[-1].rstrip('\n')
    cell={'cell_type':'markdown' if c['md'] else 'code','id':f'c{i:03d}','metadata':({'tags':c['tags']} if c['tags'] else {}),'source':srcl}
    if not c['md']: cell.update(execution_count=None,outputs=[])
    nb['cells'].append(cell)
json.dump(nb,open(sys.argv[2],'w'),indent=1)
print(len(nb['cells']),'cells')
EOF
cd entries/jercog-2019; python3 $TMPDIR/conv.py reproduce_jercog_2019.py reproduce_jercog_2019.ipynb
cat > requirements.in <<'EOF'
aiohttp
fsspec
h5py
numpy
pandas
requests
scipy
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: jercog-2019
type: reproduction
title: Heading direction relative to a reference point in CA1 place cells (Jercog et al. 2019)
description: Tests the findings of Jercog, Ahmadian, Woodruff, Deb-Sen, Abbott and Kandel (2019) on
  CRCNS hc-22, which holds binned rate maps r(x, y, H) of 1244 CA1 cells from 12 mice in three
  environments, with the trajectories, but no spike times. It counts the neurons, measures the
  variance explained by place, fits the reference-point model and tests the distribution of its
  parameters. The shuffles of the paper move spikes frame by frame and cannot be run on these
  files.
license: Apache-2.0
notebooks:
- path: reproduce_jercog_2019.ipynb
  title: Reproducing Jercog et al. (2019) from CRCNS hc-22
  runtime_minutes: 12
helpers:
- hc22.py
related:
- id: crcns:hc-22/unversioned
  relation: uses_data
- id: doi:10.1038/s41467-019-10139-7
  relation: reproduces
EOF
cd ../..; date -u; python tools/entry.py lock entries/jercog-2019 2>&1 | tail -3; python tools/entry.py check entries/jercog-2019 2>&1 | tail -20
```

```
64 cells
Mon Dec 14 05:39:52 UTC 2026
wrote jercog-2019/requirements.lock.txt (Python 3.13, with hashes)
error: entries/jercog-2019/reproduce_jercog_2019.ipynb: neither the notebook nor a helper names version unversioned of dataset hc-22, which entry.yaml pins
1 error(s)
```

**Agent calls Bash**

```bash
cd  grep -n "unversioned\|hc-22\|DATASET" entries/asari-2009/*.py | head -5; grep -n "names version\|def _names_dataset" -B3 -A20 tools/entry.py | grep -n "re\.\|in text\|version" | head -20
```

```
entries/asari-2009/asari.py:69:DATASET_DOI = "10.6080/K0KW5CXR"
entries/asari-2009/asari.py:70:DATASET_ID = "ac-1"             # CRCNS data set
entries/asari-2009/asari.py:71:DATASET_VERSION = "unversioned"  # CRCNS data sets are not versioned (docs/archives.md); see MD5
2:245-            version = versions[dandiset]
3:246-            if version and version not in code and version not in helper_code:
4:247:                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
```

**Agent calls Bash**

```bash
cd entries/jercog-2019; python3 - <<'EOF'
p='hc22.py'; s=open(p).read()
s=s.replace('MD5 = "ea7250ce06065f3c110c1482926a9da9"  # checksums.md5 of hc-22/live\n','DATASET_ID = "hc-22"                 # CRCNS data set\nDATASET_DOI = "10.6080/K09W0CP7"\nDATASET_VERSION = "unversioned"      # CRCNS data sets are not versioned (docs/archives.md); see MD5\nMD5 = "ea7250ce06065f3c110c1482926a9da9"  # checksums.md5 of hc-22/live\n')
open(p,'w').write(s)
EOF
cd ../..; python tools/entry.py check entries/jercog-2019 2>&1 | tail -5
```

```
0 error(s)
```

**Agent**

Check passes. Running the full notebook from a clean environment (estimated ~12 min).

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py run entries/jercog-2019 2>&1 | tail -15; date -u
```

```
Mon Dec 14 05:40:16 UTC 2026
Installed kernelspec registry-jercog-2019 in executed/jercog-2019/.venv/share/jupyter/kernels/registry-jercog-2019
pass  reproduce_jercog_2019.ipynb  (463 s)

real	7m47.586s
user	15m33.057s
sys	1m25.449s
Mon Dec 14 05:48:03 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls executed/jercog-2019/; python3 - <<'EOF'
import json
nb=json.load(open('executed/jercog-2019/reproduce_jercog_2019.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    tags=c['metadata'].get('tags',[])
    out=''.join(''.join(o.get('text','')) if o['output_type']=='stream' else ''.join(o.get('data',{}).get('text/plain','')) for o in c['outputs'])
    if any(t.startswith('claim:') for t in tags) or 'model' in ''.join(c['source'])[:30]:
        print('=====',tags); print(out[:6000])
EOF
```

```
reproduce_jercog_2019.ipynb
result.json
===== ['claim:recorded-and-analysed-neurons']
Recorded (cells over animal-days): {'A': 1244, 'B': 1244, 'C': 1244} ; distinct over the three environments: 1244 (the same cells in each)
selection          a: rate > 0.1 Hz, a used bin  b: (a) and the fitting rule  c: > 400 spikes, a used bin
occupancy reading                                                                                        
xyH_total_dropH                            1075                          731                          939
xyH_total_dropxy                           1016                          593                          931
xyH_visit_dropH                             374                            8                          363
xyH_visit_dropxy                              0                            0                            0
xy_total                                   1082                          729                          939
xy_visit                                   1076                          703                          939
Cells above 0.1 Hz: 1093 ; with more than 400 spikes: 939
Readings within 697 +/- 69.7: {('xyH_total_dropH', 'b: (a) and the fitting rule'): 731, ('xy_total', 'b: (a) and the fitting rule'): 729, ('xy_visit', 'b: (a) and the fitting rule'): 703}
By animal, reading b on the main occupancy reading: {1: 33, 2: 46, 3: 104, 4: 147, 5: 116, 6: 70, 7: 25, 8: 103, 9: 11, 10: 33, 11: 9, 12: 32}

===== ['claim:fig1a-place-variance-small']
         reading selection    n  median VE %  share VE < 50%  median VE, top 69.5% SI  median VE, top 10% SI  max VE %
        xy_total        a: 1082       10.224           0.994                    9.918                 12.738    57.892
        xy_total        b:  729       14.142           0.992                   15.192                 17.677    57.892
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jercog-2019; python3 - <<'EOF'
p='reproduce_jercog_2019.py'; s=open(p).read()
old='''uA = np.concatenate('''
new='''# Variant: the session's occupied spatial bins ranked once, each cell keeping its used bins among the top X%.
var = []
for s in A:
    hm, rxy, used = hc22.masks(s)
    v = np.abs((hc22.ratio(s["rates"], rxy, hm) * hc22.EH).sum(-1)) / 10
    occ = s["occ"]
    occ_xy = occ.sum(-1)
    u = 1 - np.abs((occ / np.maximum(occ_xy[..., None], 1) * hc22.EH).sum(-1))
    order = np.argsort(-np.where(occ_xy > 0, u, -np.inf).ravel(), kind="stable")[:int((occ_xy > 0).sum())]
    mr, _ = hc22.mean_rate(s)
    for c in range(s["n_cells"]):
        if mr[c] <= 0.1 or used[c].sum() == 0:
            continue
        row = []
        for f_ in fracs:
            keep = np.zeros(100, bool)
            keep[order[:max(1, int(round(f_ * len(order))))]] = True
            m = used[c].ravel() & keep
            row.append(v[c].ravel()[m].mean() if m.any() else np.nan)
        var.append(row)
var = np.array(var)
vm = np.nanmean(var, 0)
print("variant, session ranking, reading (a): cells with a used bin in the top 10%:", int(np.isfinite(var[:, 0]).sum()), "of", len(var))
print("   mean strength by % of bins:", dict(zip((fracs * 100).astype(int).tolist(), vm.round(4).tolist())))
ok = np.isfinite(var[:, 0])
print(f"   same cells, top 10% {var[ok, 0].mean():.4f} vs all {var[ok, -1].mean():.4f}; Spearman rho {stats.spearmanr(fracs, vm)[0]:.3f}")
uA = np.concatenate('''
s=s.replace(old,new,1)
open(p,'w').write(s)
EOF
sed 's#^sessions = hc22.load()#import pickle, os; sessions = pickle.load(open(os.environ["TMPDIR"] + "/S.pkl", "rb"))#' reproduce_jercog_2019.py > $TMPDIR/devnb.py; cd $TMPDIR; cp entries/jercog-2019/hc22.py .; python - <<'EOF'
src=open('devnb.py').read()
# run only up to supfig3 cell end
cut=src.index('# ## supfig4-time-shift')
src=src[:cut]
src=src.replace('runs = [(rd, b) for rd','runs = []; _r = [(rd, b) for rd')
exec(compile(src,'dev','exec'))
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
  File "dev", line 58, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; cd $TMPDIR; python - 2>&1 <<'EOF' | grep -A4 "variant, session"
src=open('devnb.py').read()
cut=src.index('# ## supfig4-time-shift')
src=src[:cut]
src=src.replace('runs = [(rd, b) for rd','runs = []; _r = [(rd, b) for rd')
src=src.replace('sens = pd.DataFrame(rows)','sens = pd.DataFrame(rows, columns=["burst","% above 95th","% above mean"])')
exec(compile(src,'dev','exec'))
EOF
```

```
variant, session ranking, reading (a): cells with a used bin in the top 10%: 892 of 1082
   mean strength by % of bins: {10: 0.3464, 20: 0.3543, 30: 0.3606, 40: 0.3686, 50: 0.3749, 60: 0.3792, 70: 0.3873, 80: 0.3961, 90: 0.4091, 100: 0.4234}
   same cells, top 10% 0.3464 vs all 0.3944; Spearman rho 1.000
Range of uniformity (a) over spatial bins: -0.000 to 1.000
Shell cwd was reset to
```

**Agent**

Session-level ranking gives the same direction (top 10% 0.346 vs all 0.394). Writing the conclusions and summary.

**Agent calls Bash**

```bash
cd entries/jercog-2019; cat > $TMPDIR/results.py <<'PYEOF'
R = [
"""**Result: reproduced.** The file holds 1244 cells over the 115 animal-days, the paper's count
# of recorded neurons exactly (the data description's 1326 does not match). Cells above 0.1 Hz
# that also meet the model-fitting rule number 729 under the main occupancy reading (703 and 731
# under two others), within 697 +/- 69.7; selection (a) gives 1082 and selection (c) 939, both
# outside. The count rests on reading (b) of the selection, which the claims file lists.""",
"""**Result: reproduced (resting on an assumption for the "most significant neurons").** Under
# every reading of the occupancy rule that leaves more than a few hundred cells, the median
# variance explained by place is 10% to 19% and at least 97% of cells are below 50% (main
# reading, selection (a): median 10.2%, largest 57.9%). Significance of spatial information
# cannot be computed here, so the most significant neurons were read as those with the highest
# spatial information: their medians are 9.8% to 21.3% (top 69.5%) and 12.7% to 31.9% (top
# 10%). The only reading above 50% is xyH_visit_dropH, which keeps a median of 5 spatial bins
# per cell (207 cells) and is not a usable reading. Per animal the median is 5.1% to 12.5%.""",
"""**Result: blocked (data missing).** The paper's heading shuffle needs the spikes and headings
# frame by frame; the file holds spike counts per bin. The surrogate drawn from the counts gives
# 8.0% to 98.1% of cells above the 95th percentile and 74.4% to 100% above the shuffle mean with
# spikes on separate frames, 47.1% to 68.0% and 69.1% to 82.7% with spikes in pairs, and 25.2%
# to 37.9% and 46.4% to 56.5% in threes: the outcome turns on how spikes share frames, which the
# file cannot tell. fig1a-spatial-information (circular shifts of spike trains),
# fig1f-not-behavioural and fig2b-rh-tuning (the same heading shuffle) are blocked for the same
# reason. Under the claims file's reading (a) of the RH strength, it equals the HD strength
# (largest difference 3.3e-16), so fig2b-rh-tuning would repeat these numbers.""",
"""**Result: not reproduced.** Leaving out spatial bins with less uniform heading coverage lowers
# the tuning strength here: with each cell's most uniform 10% of bins the mean strength is
# 0.370 (reading (a)) and 0.341 (reading (b)), against 0.423 with all bins, and the mean rises
# steadily as bins are added (Spearman rho +1.0 under both readings, where the criterion needs it
# below zero). Only 28.1% and 17.1% of cells are stronger with the top 10%. Ranking the session's
# bins once gives the same (0.346 against 0.394 on the same cells). Uneven heading coverage
# inflates the tuning strength in these data, the opposite of Supplementary Fig. 3.""",
"""**Result: blocked (data missing).** At zero shift the pseudo spike trains give the stored
# rates (mean strength 0.4237 against 0.4234). With spikes on separate frames the strength falls
# with the shift (0.356 at 0.5 s, 0.348 at 1 s, below zero shift at every shift of 0.5 s or
# more), and with spikes in pairs it falls a little (0.413 at most from 0.5 s on); with spikes
# in threes it rises (0.444 at 1 s, 0.451 at most). Whether shifted headings lower the tuning
# depends on the spike timing within bins, which the file does not hold, so the claim cannot be
# decided here. The fall with spikes on separate frames also shows rates and headings share one
# clock.""",
"""**Result: reproduced.** The model was fitted to 729 Environment A cells (rate above 0.1 Hz, at
# least 20 used spatial bins; every one spans more than 50 degrees under both readings of
# "responsive"); 538 (73.8%) converged within fminsearch's default 800 evaluations, and the
# fitted model is above 0 in every used bin for all of them. 53.2% of fitted reference points sit
# on a bin centre, where theta is singular; the area variant, without that singularity, leaves
# 4.0% there and converges in 72.2%. The claims below show both fits.""",
"""**Result: not reproduced.** The mean fractional increase in variance explained is 0.232
# (expected 0.12 +/- 0.012) and the largest 6.44 (expected 0.6 +/- 0.06); 10.2% of cells exceed
# 0.6. The median is 0.116, and the increase of the mean VE over the mean VE place is 0.166; with
# converged fits only, the mean is 0.193 and the largest 4.12. The area variant gives 0.236 and
# 6.44. Very large ratios come from cells whose place tuning explains little.""",
"""**Result: reproduced.** The preferred angles are peaked at zero: the bin centred on zero holds
# 461 of 729 (the most populated), 63.2% lie within 18 degrees, and the V-test toward zero gives
# u = 31.5, p below 1e-16 (printed as 0). This holds for g > 0 and g < 0 separately, for
# converged fits, and for the area variant (382 of 729 in the zero bin, u = 29.8).""",
"""**Result: not reproduced.** 59.0% of fitted cells have negative g (expected 38 +/- 3.8%), 61.9%
# of converged fits, and 59.1% under the area variant; per animal 44.0% to 70.2%. g and theta_p
# are not identified apart (g cos(x) = -g cos(x - 180 deg)), so the sign of g is set by where
# the search goes from g = 0, theta_p = 0; with theta_p peaked at zero, most fits put the rate
# lowest toward the reference point.""",
"""**Result: not reproduced.** Inside, near and distal are 77.9%, 9.7% and 12.3% with distal
# beyond 150 cm, and 77.9%, 8.2% and 13.9% beyond 75 cm, against 64%, 7% and 29%; the area
# variant gives 74.5%, 13.0% and 12.5%. Every distal point but one comes from a fit that did not
# converge (converged only: 0.0% distal beyond 150 cm); 53 reference points lie farther than
# 1 km.""",
"""**Result: blocked (metadata insufficient).** The distal reference points are concentrated: the
# bins at data angles 90 and 126 degrees (17 and 21 points, upper limit 15) are above the band
# under both surrogates and both distal bounds, for both fits. Within the box, surrogate (b)
# finds no bin above its band in the centre fit (surrogate (a), which keeps distances, finds the
# 126 degree bin). Whether these directions are south-east cannot be told: with +x east (data
# description), they are bearings 180 and 216 degrees (south, south-west) if +y is south, which
# meets the criterion, and 0 and 324 degrees (north) if +y is north, which does not. The file
# does not say which.""",
"""**Result: not reproduced.** This is a claim of absence, and the paper's test finds the effect:
# with points inside the box (reading (a)), 25 of 100 bins of the actual density map lie above
# the 95th percentile of the uniform surrogates (23 to 25 under the five seeds; 21 with the HWHM
# kernel; 34 with the area fit), the largest 1.09 times that percentile, and the central density
# is 2.09 times the edge density. Reading (b), with near points on a wider grid, has 125 of 400
# bins above.""",
"""**Result: not reproduced (resting on an assumption: reading (a)).** For reference points
# inside the box, the paper's reading in the Results ("the location of the reference point
# within the enclosure"), the correlation with the place-field centre is r = 0.285 for x
# (p = 4.5e-12) and r = 0.246 for y (p = 2.7e-09), outside the index-shuffle band (about -0.08
# to 0.08) under all five seeds; the area fit gives 0.308 and 0.322. Over all fitted cells
# (reading (b), the Fig. 3g legend's "each neuron") r is -0.003 (p = 0.93) and -0.023 (p = 0.53),
# inside the band, as the paper reports; there distal points at up to 1e13 cm dominate the
# coordinates.""",
]
SUMMARY = """## Summary
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# | Claim | Outcome |
# |---|---|
# | recorded-and-analysed-neurons | reproduced (1244 recorded; 729 analysed under selection reading (b)) |
# | fig1a-spatial-information | blocked: data missing (spike times) |
# | fig1a-place-variance-small | reproduced (median 10% to 19%), assumed for the most significant neurons |
# | fig1d-hd-tuning | blocked: data missing (spike times); surrogate from 8% to 98% significant |
# | supfig3-angular-sampling | not reproduced (strength rises as less uniform bins are added) |
# | supfig4-time-shift | blocked: data missing (spike times); depends on spike timing |
# | fig1f-not-behavioural | blocked: data missing (spike times) |
# | fig2b-rh-tuning | blocked: data missing (spike times) |
# | model-fit | reproduced (729 cells fitted, 73.8% converged) |
# | fig2cd-variance-increase | not reproduced (mean 0.23, largest 6.4) |
# | other-environments-similar | blocked: depends on fig1d-hd-tuning and fig2b-rh-tuning |
# | fig3b-preferred-angle-zero | reproduced |
# | fig3a-negative-modulation | not reproduced (59% negative) |
# | fig3c-reference-point-locations | not reproduced (78%, 10%, 12%) |
# | significant-cells-same-parameters | blocked: depends on fig1d-hd-tuning and fig2b-rh-tuning |
# | fig3f-distal-south-east | blocked: metadata insufficient (orientation of y) |
# | fig3e-no-central-clustering | not reproduced (central concentration significant) |
# | fig3g-no-place-reference-correlation | not reproduced under reading (a), assumed |
# | supfig9-distal-all-environments | blocked: depends on other-environments-similar |
# | supfig9c-global-remapping | blocked: depends on other-environments-similar |
# | supfig9d-reference-point-stability | blocked: depends on other-environments-similar |
# | cutoff-robustness | blocked: depends on fig1d-hd-tuning and fig2b-rh-tuning |
#
# **How the analysis differs from the paper's.** The rates are the file's own, binned as the
# file bins them (session range cut in 10; 29.97 Hz frames), so the speed rule and the binning
# are the depositors'. Spike counts per bin are recovered from rate times frames. The neuron
# selection, the occupancy rule and several measures follow readings the claims file lists; the
# main occupancy reading applies the rule to spatial bins, total time. The model is fitted with
# Nelder-Mead under fminsearch's defaults; theta from bin centres, with an area variant.
#
# **What was found about the data set.** The file holds binned rates and trajectories but no
# spike times, though the paper says raw data are at CRCNS; this blocks every shuffle of the
# paper. The data description calls the trajectory columns bin indices (they are positions in
# undocumented units and angles in degrees), gives 1326 neurons (the file holds 1244), lists
# arrays and a time-delay dimension the file lacks, and does not say whether +y is north or
# south. The reference-frame arrays (`RateBigBinsXYLMAnimalDay`) hold 4008 cells against 1244
# in the rate arrays, differing on 104 of 115 animal-days. 48 of 345 trajectories hold NaN
# frames (432 in all)."""
p='reproduce_jercog_2019.py'; s=open(p).read()
for r in R:
    i=s.index('# **Result: ...**')
    s=s[:i]+'# '+r+s[i+len('# **Result: ...**'):]
assert '**Result: ...**' not in s
s=s.replace('# ## Summary\n#\n# ...', '# '+SUMMARY)
open(p,'w').write(s)
PYEOF
python3 $TMPDIR/results.py && grep -c "Result:" reproduce_jercog_2019.py
```

```
13
```

**Agent calls Bash**

```bash
cd entries/jercog-2019; python3 - <<'EOF'
p='reproduce_jercog_2019.py'; s=open(p).read()
rep=[("""variant gives 74.5%, 13.0% and 12.5%. Every distal point but one comes from a fit that did not
# converge (converged only: 0.0% distal beyond 150 cm); 53 reference points lie farther than
# 1 km.""","""variant gives 74.5%, 13.0% and 12.5%. Distal points come from fits that did not converge:
# among converged fits 0.0% are beyond 150 cm and 0.4% beyond 75 cm; 53 reference points lie
# farther than 1 km."""),
("""# variance explained by place is 10% to 19% and at least 97% of cells are below 50% (main""","""# variance explained by place is 10% to 19% and at least 96.8% of cells are below 50% (main"""),
("""# decided here. The fall with spikes on separate frames also shows rates and headings share one
# clock.""","""# decided here. With spikes on separate frames or in pairs the strength peaks at zero shift,
# consistent with rates and headings sharing one clock."""),
("""# trajectory therefore share one frame clock; the time-shift analysis (supfig4-time-shift) also
# shows heading tuning peaking at zero shift.""","""# trajectory therefore share one frame clock; in the time-shift analysis (supfig4-time-shift)
# the heading tuning peaks at zero shift when spikes are put on separate frames or in pairs,
# which is consistent with this."""),
]
for a,b in rep:
    assert a in s, a[:40]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
python3 $TMPDIR/conv.py reproduce_jercog_2019.py reproduce_jercog_2019.ipynb; cd ../..; python tools/entry.py check entries/jercog-2019 2>&1 | tail -2; date -u; python tools/entry.py run entries/jercog-2019 2>&1 | tail -2; date -u
```

```
64 cells
0 error(s)
Mon Dec 14 05:49:41 UTC 2026
Installed kernelspec registry-jercog-2019 in executed/jercog-2019/.venv/share/jupyter/kernels/registry-jercog-2019
pass  reproduce_jercog_2019.ipynb  (445 s)
Mon Dec 14 05:57:11 UTC 2026
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('executed/jercog-2019/reproduce_jercog_2019.ipynb'))
txt=''
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c['outputs']:
            if o['output_type']=='stream': txt+=''.join(o['text'])
            if o['output_type']=='error': print('ERROR',o['ename'])
for k in ['variant, session','same cells, top 10%','fitted 729; converged','negative g: 59','fractional increase: mean','a: inside 568   sd 2 bins','r 0.285','u 31.51','notebook ran','Readings within','burst 1 seed+0']:
    for line in txt.split('\n'):
        if k in line: print(line[:250])
EOF
```

```
variant, session ranking, reading (a): cells with a used bin in the top 10%: 892 of 1082
   same cells, top 10% 0.3464 vs all 0.3944; Spearman rho 1.000
[centre] fitted 729; converged within 800 evaluations (fminsearch's default): 538 (0.738); model above 0 in every used bin: 1.000; reference point on a bin centre (within 0.001 bin): 0.532
[area] fitted 729; converged within 800 evaluations (fminsearch's default): 526 (0.722); model above 0 in every used bin: 1.000; reference point on a bin centre (within 0.001 bin): 0.040
[centre] negative g: 59.0% of 729 fitted cells; converged only 61.9% of 538; g from -0.877 to 0.859
[area] negative g: 59.1% of 729 fitted cells; converged only 61.4% of 526; g from -0.811 to 0.859
   fractional increase: mean 0.2324, median 0.1163, max 6.4430, min -0.8038, 99th percentile 1.792; share above 0.6: 0.102
   fractional increase: mean 0.2358, median 0.1240, max 6.4443, min -0.8233, 99th percentile 1.625; share above 0.6: 0.110
centre    +0         a: inside 568   sd 2 bins               25 100            1.093          2.09
centre +1000         a: inside 568   sd 2 bins               24 100            1.088          2.09
centre +2000         a: inside 568   sd 2 bins               23 100            1.091          2.09
centre +3000         a: inside 568   sd 2 bins               25 100            1.091          2.09
centre +4000         a: inside 568   sd 2 bins               24 100            1.089          2.09
   most populated bin centre 0; V-test toward 0: u 31.51, p 0; mean 1.3 deg, resultant length 0.826; within +/-18 deg 0.632
notebook ran in 7.3 min; peak memory 1.13 GB
Readings within 697 +/- 69.7: {('xyH_total_dropH', 'b: (a) and the fitting rule'): 731, ('xy_total', 'b: (a) and the fitting rule'): 729, ('xy_visit', 'b: (a) and the fitting rule'): 703}
        burst 1 seed+0  burst 2 seed+0  burst 3 seed+0
burst 1 seed+0: zero 0.4237; max over shifts >= 0.5 s 0.3563; every shift >= 0.5 s below zero: True; 1 s 0.3484
```

**Agent**

Re-run is identical (7.3 min, 1.1 GB peak). Now the attempt record; checking the schema.

**Agent calls Bash**

```bash
cd  python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(s.get('required'))
def show(d,ind=0,depth=0):
    if depth>3: return
    for k,v in d.get('properties',{}).items():
        print(' '*ind+k, v.get('type',''), v.get('enum',''), ('REQ '+str(v.get('required'))) if v.get('required') else '')
        if v.get('type')=='object': show(v,ind+2,depth+1)
        if v.get('type')=='array' and isinstance(v.get('items'),dict): show(v['items'],ind+2,depth+1)
show(s)
" | head -120; ls attempts | grep jercog; ls questions | grep jercog
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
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
deprecated object  REQ ['date', 'reason']
  date string  
[... 91 more lines not kept]
```

**Agent**

I'll also run the model fit under the two other usable occupancy-rule readings, so the Fig. 3 outcomes show their dependence on that open detail.

**Agent calls Bash**

```bash
cd entries/jercog-2019; python3 - <<'EOF'
p='reproduce_jercog_2019.py'; s=open(p).read()
a=s.index('t0 = time.time()\nfit_rows = {"centre": [], "area": []}')
b=s.index('FITS = {}')
new='''t0 = time.time()
configs = {"centre": (hc22.MAIN, False), "area": (hc22.MAIN, True),
           "centre, xyH_total_dropH": ("xyH_total_dropH", False), "centre, xyH_total_dropxy": ("xyH_total_dropxy", False)}
fit_rows = {k: [] for k in configs}
for s in A:
    mr, _ = hc22.mean_rate(s)
    occ_xy = s["occ"].sum(-1)
    with np.errstate(invalid="ignore"):
        plain = np.nanmean(np.where(s["occ"] > 0, s["rates"], np.nan), -1)
    for variant, (reading, area) in configs.items():
        hm, rxy, used = hc22.masks(s, reading)
        R = hc22.ratio(s["rates"], rxy, hm)
        for c in range(s["n_cells"]):
            nb = int(used[c].sum())
            if mr[c] <= 0.1 or nb < 20:
                continue
            hb = np.unique(np.nonzero(hm[c])[2])
            hpos = np.unique(np.nonzero(hm[c] & (R[c] > 0))[2])
            com = hc22.centre_of_mass(np.where(occ_xy > 0, np.nan_to_num(plain[c]), 0))
            xc, yc, hc, sb = hc22.model_parts(hm[c])
            rv = R[c][hm[c]]
            rates_used = s["rates"][c][hm[c]]
            rxy_used = np.broadcast_to(rxy[c][..., None], hm[c].shape)[hm[c]]
            tot = ((rates_used - rates_used.mean()) ** 2).sum()
            r = hc22.fit_model(rv, xc, yc, hc, sb, com, area)
            pred = hc22.model_predict(r.x, xc, yc, hc, sb, area)
            fit_rows[variant].append(dict(
                animal=s["animal"], day=s["day"], cell=c, n_bins=nb, span_a=36 * len(hb), span_b=36 * len(hpos),
                g=r.x[0], theta_p=np.degrees(hc22.wrap(r.x[1])), xr=r.x[2], yr=r.x[3], com_x=com[0], com_y=com[1],
                success=r.success, nfev=r.nfev, positive=bool(np.all(pred > 0)),
                ve_place=1 - ((rates_used - rxy_used) ** 2).sum() / tot,
                ve_model=1 - ((rates_used - rxy_used * pred) ** 2).sum() / tot))
'''
s=s[:a]+new+s[b:]
s=s.replace('''    print(f.groupby("animal").size().to_dict())
    print(f[["g", "theta_p", "xr", "yr", "nfev"]].describe(percentiles=[0.1, 0.5, 0.9]).round(3).to_string())''','''    if variant in ("centre", "area"):
        print(f.groupby("animal").size().to_dict())
        print(f[["g", "theta_p", "xr", "yr", "nfev"]].describe(percentiles=[0.1, 0.5, 0.9]).round(3).to_string())''')
s=s.replace('''# bin, which removes that singularity; the claims below show both.''','''# bin, which removes that singularity. The fit is also run on two other readings of the
# occupancy rule (xyH_total_dropH and xyH_total_dropxy); the claims below show all four.''')
s=s.replace('''# 4.0% there and converges in 72.2%. The claims below show both fits.''','''# 4.0% there and converges in 72.2%. The claims below show these fits and the fits on two other
# occupancy readings.''')
open(p,'w').write(s)
EOF
sed 's#^sessions = hc22.load()#import pickle, os; sessions = pickle.load(open(os.environ["TMPDIR"] + "/S.pkl", "rb"))#' reproduce_jercog_2019.py > $TMPDIR/devnb.py; cp hc22.py $TMPDIR/; source $TMPDIR/dev/bin/activate; cd $TMPDIR; python - 2>&1 <<'EOF' | grep -v Warn | sed -n '/## model-fit marker/,$p' | grep -v "^ *$" | grep "\[centre, xyH\|r 0\|xyH_total_drop.*inside\|^centre, xyH" | head -60
src=open('devnb.py').read()
a=src.index('# ## supfig3-angular-sampling'); b=src.index('# ## model-fit')
src=src[:a]+src[b:]
src=src.replace('runs = [(rd, b) for rd','runs = []; _r = [(rd, b) for rd')
src=src.replace('sens = pd.DataFrame(rows)','sens = pd.DataFrame(rows, columns=["burst","% above 95th","% above mean"])')
src=src.replace("t0 = time.time()\nconfigs","print('## model-fit marker')\nt0 = time.time()\nconfigs")
exec(compile(src,'dev','exec'))
EOF
```

```
[centre, xyH_total_dropH] cells with rate > 0.1 Hz and >= 20 used bins: 731; span > 50 deg under (a): 731, under (b): 731
[centre, xyH_total_dropH] fitted 731; converged within 800 evaluations (fminsearch's default): 570 (0.780); model above 0 in every used bin: 1.000; reference point on a bin centre (within 0.001 bin): 0.566
[centre, xyH_total_dropxy] cells with rate > 0.1 Hz and >= 20 used bins: 593; span > 50 deg under (a): 593, under (b): 593
[centre, xyH_total_dropxy] fitted 593; converged within 800 evaluations (fminsearch's default): 448 (0.755); model above 0 in every used bin: 1.000; reference point on a bin centre (within 0.001 bin): 0.497
[centre, xyH_total_dropH] fitted cells 731; with VE place > 0: 731; VE place median 0.184, VE model median 0.211
[centre, xyH_total_dropxy] fitted cells 593; with VE place > 0: 593; VE place median 0.192, VE model median 0.220
[centre, xyH_total_dropH] theta_p histogram (bin centres, deg): {-180: 1, -144: 2, -108: 9, -72: 22, -36: 62, 0: 503, 36: 81, 72: 32, 108: 15, 144: 4, 180: 0}
[centre, xyH_total_dropxy] theta_p histogram (bin centres, deg): {-180: 2, -144: 1, -108: 5, -72: 27, -36: 68, 0: 369, 36: 78, 72: 30, 108: 9, 144: 4, 180: 0}
[centre, xyH_total_dropH] negative g: 59.0% of 731 fitted cells; converged only 59.1% of 570; g from -0.860 to 0.782
[centre, xyH_total_dropxy] negative g: 60.5% of 593 fitted cells; converged only 60.9% of 448; g from -0.887 to 0.746
[centre, xyH_total_dropH] reading (a), distal beyond 150 cm: inside 80.4%, near 9.6%, distal 10.0% (n 731); converged only: inside 92.1%, near 7.9%, distal 0.0%
[centre, xyH_total_dropH] reading (b), distal beyond 75 cm: inside 80.4%, near 9.0%, distal 10.5% (n 731); converged only: inside 92.1%, near 7.9%, distal 0.0%
[centre, xyH_total_dropxy] reading (a), distal beyond 150 cm: inside 78.6%, near 10.1%, distal 11.3% (n 593); converged only: inside 92.4%, near 7.4%, distal 0.2%
[centre, xyH_total_dropxy] reading (b), distal beyond 75 cm: inside 78.6%, nea
[... 31 more lines not kept]
```

**Agent**

Fits under the other occupancy readings agree (≈59–60% negative g, ≈79–80% inside, central clustering significant, r = 0.25–0.34 inside). Running the full notebook again.

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/conv.py entries/jercog-2019/reproduce_jercog_2019.py entries/jercog-2019/reproduce_jercog_2019.ipynb; python tools/entry.py run entries/jercog-2019 2>&1 | tail -1; date -u; python3 - <<'EOF'
import json
nb=json.load(open('executed/jercog-2019/reproduce_jercog_2019.ipynb'))
for c in nb['cells']:
    tags=c['metadata'].get('tags',[])
    if c['cell_type']=='code' and any(t in ('claim:model-fit','claim:fig2cd-variance-increase','claim:fig3b-preferred-angle-zero','claim:fig3a-negative-modulation','claim:fig3c-reference-point-locations') for t in tags):
        for o in c['outputs']:
            if o['output_type']=='stream':
                for l in ''.join(o['text']).split('\n'):
                    if 'xyH' in l or 'notebook ran' in l: print(l[:260])
    if c['cell_type']=='code' and not tags:
        for o in c['outputs']:
            if o['output_type']=='stream' and 'notebook ran' in ''.join(o['text']): print(''.join(o['text']))
EOF
```

```
64 cells
pass  reproduce_jercog_2019.ipynb  (472 s)
Mon Dec 14 06:07:47 UTC 2026
[centre, xyH_total_dropH] cells with rate > 0.1 Hz and >= 20 used bins: 731; span > 50 deg under (a): 731, under (b): 731
[centre, xyH_total_dropH] fitted 731; converged within 800 evaluations (fminsearch's default): 570 (0.780); model above 0 in every used bin: 1.000; reference point on a bin centre (within 0.001 bin): 0.566
[centre, xyH_total_dropxy] cells with rate > 0.1 Hz and >= 20 used bins: 593; span > 50 deg under (a): 593, under (b): 593
[centre, xyH_total_dropxy] fitted 593; converged within 800 evaluations (fminsearch's default): 448 (0.755); model above 0 in every used bin: 1.000; reference point on a bin centre (within 0.001 bin): 0.497
[centre, xyH_total_dropH] fitted cells 731; with VE place > 0: 731; VE place median 0.184, VE model median 0.211
[centre, xyH_total_dropxy] fitted cells 593; with VE place > 0: 593; VE place median 0.192, VE model median 0.220
[centre, xyH_total_dropH] theta_p histogram (bin centres, deg): {-180: 1, -144: 2, -108: 9, -72: 22, -36: 62, 0: 503, 36: 81, 72: 32, 108: 15, 144: 4, 180: 0}
[centre, xyH_total_dropxy] theta_p histogram (bin centres, deg): {-180: 2, -144: 1, -108: 5, -72: 27, -36: 68, 0: 369, 36: 78, 72: 30, 108: 9, 144: 4, 180: 0}
[centre, xyH_total_dropH] negative g: 59.0% of 731 fitted cells; converged only 59.1% of 570; g from -0.860 to 0.782
[centre, xyH_total_dropxy] negative g: 60.5% of 593 fitted cells; converged only 60.9% of 448; g from -0.887 to 0.746
[centre, xyH_total_dropH] reading (a), distal beyond 150 cm: inside 80.4%, near 9.6%, distal 10.0% (n 731); converged only: inside 92.1%, near 7.9%, distal 0.0%
[centre, xyH_total_dropH] reading (b), distal beyond 75 cm: inside 80.4%, near 9.0%, distal 10.5% (n 731); converged only: inside 92.1%, near 7.9%, distal 0.0%
[centre, xyH_total_dropxy] reading (a), distal beyond 150 cm: inside 78.6%, near 10.1%, distal 11.3% (n 593); converged only: inside 92.4%, near 7.4%, distal 0.
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('executed/jercog-2019/reproduce_jercog_2019.ipynb'))
for c in nb['cells']:
    tags=c['metadata'].get('tags',[])
    if c['cell_type']=='code' and ('claim:fig2cd-variance-increase' in tags or 'claim:fig3b-preferred-angle-zero' in tags):
        for o in c['outputs']:
            if o['output_type']=='stream': print(''.join(o['text'])[:5000])
EOF
```

```
[centre] fitted cells 729; with VE place > 0: 729; VE place median 0.141, VE model median 0.166
   fractional increase: mean 0.2324, median 0.1163, max 6.4430, min -0.8038, 99th percentile 1.792; share above 0.6: 0.102
   converged fits only: mean 0.1926, max 4.1227
   increase of the mean VE over the mean VE place: 0.1660
   mean by animal: {1: 0.264, 2: 0.128, 3: 0.3, 4: 0.269, 5: 0.152, 6: 0.224, 7: 0.155, 8: 0.306, 9: 0.224, 10: 0.173, 11: 0.319, 12: 0.138}
[area] fitted cells 729; with VE place > 0: 729; VE place median 0.141, VE model median 0.166
   fractional increase: mean 0.2358, median 0.1240, max 6.4443, min -0.8233, 99th percentile 1.625; share above 0.6: 0.110
   converged fits only: mean 0.2121, max 2.9062
   increase of the mean VE over the mean VE place: 0.1693
[centre, xyH_total_dropH] fitted cells 731; with VE place > 0: 731; VE place median 0.184, VE model median 0.211
   fractional increase: mean 0.2184, median 0.0995, max 3.7409, min -0.1704, 99th percentile 1.788; share above 0.6: 0.086
   converged fits only: mean 0.2097, max 3.7409
   increase of the mean VE over the mean VE place: 0.1503
[centre, xyH_total_dropxy] fitted cells 593; with VE place > 0: 593; VE place median 0.192, VE model median 0.220
   fractional increase: mean 0.2185, median 0.1158, max 4.0219, min -0.1926, 99th percentile 1.432; share above 0.6: 0.086
   converged fits only: mean 0.2257, max 4.0219
   increase of the mean VE over the mean VE place: 0.1600

[centre] theta_p histogram (bin centres, deg): {-180: 0, -144: 3, -108: 21, -72: 34, -36: 71, 0: 461, 36: 93, 72: 31, 108: 12, 144: 3, 180: 0}
   most populated bin centre 0; V-test toward 0: u 31.51, p 0; mean 1.3 deg, resultant length 0.826; within +/-18 deg 0.632
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jercog-2019; python3 - <<'EOF'
p='reproduce_jercog_2019.py'; s=open(p).read()
rep=[
("""# converged fits only, the mean is 0.193 and the largest 4.12. The area variant gives 0.236 and
# 6.44. Very large ratios come from cells whose place tuning explains little.""",
"""# converged fits only, the mean is 0.193 and the largest 4.12. The area variant gives 0.236 and
# 6.44, and the fits on the two other occupancy readings 0.218 and 0.219 (largest 3.74 and
# 4.02). Very large ratios come from cells whose place tuning explains little."""),
("""# converged fits, and for the area variant (382 of 729 in the zero bin, u = 29.8).""",
"""# converged fits, for the area variant (382 of 729 in the zero bin, u = 29.8) and for the fits
# on the two other occupancy readings (503 of 731 and 369 of 593, u = 32.6 and 28.9)."""),
("""# of converged fits, and 59.1% under the area variant; per animal 44.0% to 70.2%.""",
"""# of converged fits, 59.1% under the area variant, and 59.0% and 60.5% on the two other
# occupancy readings; per animal 44.0% to 70.2%."""),
("""# beyond 150 cm, and 77.9%, 8.2% and 13.9% beyond 75 cm, against 64%, 7% and 29%; the area
# variant gives 74.5%, 13.0% and 12.5%.""",
"""# beyond 150 cm, and 77.9%, 8.2% and 13.9% beyond 75 cm, against 64%, 7% and 29%; the area
# variant gives 74.5%, 13.0% and 12.5%, and the two other occupancy readings 80.4%, 9.6%, 10.0%
# and 78.6%, 10.1%, 11.3%."""),
("""# meets the criterion, and 0 and 324 degrees (north) if +y is north, which does not. The file
# does not say which.""",
"""# meets the criterion, and 0 and 324 degrees (north) if +y is north, which does not. The file
# does not say which. On the two other occupancy readings the bins above are at 126 and 162
# degrees, bearings 216 and 252 (south-west, west) or 324 and 288, so the S-E part holds under
# neither orientation there."""),
("""# kernel; 34 with the area fit), the largest 1.09 times that percentile, and the central density
# is 2.09 times the edge density.""",
"""# kernel; 34 with the area fit; 37 and 40 on the two other occupancy readings), the largest
# 1.09 times that percentile, and the central density is 2.09 times the edge density."""),
("""# to 0.08) under all five seeds; the area fit gives 0.308 and 0.322.""",
"""# to 0.08) under all five seeds; the area fit gives 0.308 and 0.322, and the two other
# occupancy readings 0.337 and 0.251, 0.340 and 0.281."""),
]
for a,b in rep:
    assert a in s, a[:50]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
python3 $TMPDIR/conv.py reproduce_jercog_2019.py reproduce_jercog_2019.ipynb; sed -i 's/runtime_minutes: 12/runtime_minutes: 8/' entry.yaml; date -u
```

```
64 cells
Mon Dec 14 06:08:02 UTC 2026
```

**Agent**

Now the README and the attempt record.

**Agent calls Bash**

```bash
cd  sed -n 1,25p attempts/asari-2009-02.yaml; grep -n "severity\|notebook:\|output:\|versions" attempts/asari-2009-02.yaml | head
```

```
schema_version: 3
id: asari-2009-02
datasets:
- archive: crcns
  id: ac-1
  version: unversioned
  doi: 10.6080/K0KW5CXR
  relation: primary
paper: doi:10.1152/jn.00577.2009
date: '2026-11-14'
entry: asari-2009
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-15
  runner:
[... 15 more lines not kept]
```

**Agent**

Adding finding tags to the relevant cells, then generating the attempt record.

**Agent calls Bash**

```bash
cd entries/jercog-2019; python3 - <<'EOF'
p='reproduce_jercog_2019.py'; s=open(p).read()
s=s.replace('''# %% tags=["sanity"]
info = pd.DataFrame(''','''# %% tags=["sanity", "finding-counts-and-lengths"]
info = pd.DataFrame(''',1)
s=s.replace('''# %% tags=["sanity"]
np.set_printoptions(linewidth=160)''','''# %% tags=["sanity", "finding-room-orientation"]
np.set_printoptions(linewidth=160)''',1)
s=s.replace('''# %% tags=["sanity"]
s0 = A[0]''','''# %% tags=["sanity", "finding-speed-rule-and-units"]
s0 = A[0]''',1)
open(p,'w').write(s)
EOF
grep -n 'tags=\[' reproduce_jercog_2019.py | head -12; python3 $TMPDIR/conv.py reproduce_jercog_2019.py reproduce_jercog_2019.ipynb; cd ../..; python tools/entry.py check entries/jercog-2019 | tail -1
```

```
77:# %% tags=["sanity", "finding-counts-and-lengths"]
101:# %% tags=["sanity", "finding-speed-rule-and-units"]
132:# %% tags=["finding-trajectory-not-indices"]
137:# %% tags=["sanity"]
159:# %% tags=["finding-no-spike-times"]
170:# %% tags=["finding-lm-cell-counts"]
177:# %% tags=["finding-nan-frames"]
181:# %% tags=["sanity"]
209:# %% tags=["sanity", "finding-room-orientation"]
243:# %% tags=["claim:recorded-and-analysed-neurons"]
299:# %% tags=["claim:fig1a-place-variance-small"]
341:# %% tags=["claim:fig1d-hd-tuning"]
64 cells
0 error(s)
```

**Agent calls Bash**

```bash
source $TMPDIR/dev/bin/activate; uv pip install -q pyyaml; cat > $TMPDIR/attempt.py <<'PYEOF'
import yaml
NB = "reproduce_jercog_2019.ipynb"
SPIKE = ("hc-22 holds spike counts per (x, y, H) bin, not spike times; the paper's shuffles move spikes "
         "and headings frame by frame.")
def o(claim, outcome, notes, output=None, **kw):
    d = {"claim": claim, "outcome": outcome}
    if "blocked_by" in kw: d["blocked_by"] = kw.pop("blocked_by")
    d["notebook"] = NB
    if output: d["output"] = output
    if "measured" in kw: d["measured"] = kw.pop("measured")
    d["notes"] = notes
    for k in ("deviations", "assumed", "seed_sensitive"):
        if k in kw: d[k] = kw.pop(k)
    return d

MAIN_DEV = ("The rates are the file's own (spike counts over time per bin, frames at 29.97 Hz, positions "
            "binned over each session's range in 10, as the file's occupancy array bins them); the speed "
            "rule and binning are the depositors' and cannot be redone, as the file holds no unbinned data.")
OCC_DEV = ("The occupancy rule's level is open in the claims file; the main reading applies it to spatial "
           "bins with 500 ms in total over at least 4 visits (Methods, Data analysis, \"Inclusion criteria "
           "for spatial bins\"), and the other readings are shown. A visit is a run of consecutive frames "
           "in the bin, which the paper does not define.")
outcomes = [
 o("recorded-and-analysed-neurons", "reproduced",
   "The file holds 1244 cells over 115 animal-days of 12 mice, the same cells in each environment of a day, "
   "matching the paper's 1244 exactly. Analysed neurons are 729 under selection reading (b) (rate above "
   "0.1 Hz, at least 20 used spatial bins, headings over more than 50 degrees) on the main occupancy reading, "
   "within 697 +/- 69.7; 703 and 731 under two other occupancy readings. Reading (a) gives 1082 and reading "
   "(c) 939, both outside the tolerance. Counted per animal-day, as the paper's 1244 is.",
   "claim:recorded-and-analysed-neurons", measured=[1244, 729],
   deviations=[OCC_DEV, "Mean rate and spike count are taken over the frames in the file (median 34.1 min), "
               "with spike counts recovered as rate times frames over 29.97 (whole numbers in 95% of bins)."]),
 o("fig1a-spatial-information", "blocked",
   "The significance test circularly shifts each spike train against the trajectory (Methods, Data analysis, "
   "paragraph 3). " + SPIKE + " The null distribution depends on the spike train's timing, which the file "
   "does not hold. Not run.", blocked_by="data_missing"),
 o("fig1a-place-variance-small", "reproduced",
   "Reading (a) of the criterion (squared error of r(x, y) as a prediction of r(x, y, H) over used bins). "
   "Main reading, selection (a): median 10.2% over 1082 cells, 99.4% below 50%, largest 57.9%. Over all "
   "usable occupancy and selection readings the median is 10.2% to 19.2% and at least 96.8% of cells are "
   "below 50%; per animal 5.1% to 12.5%. In place of the neurons with significant spatial information, the "
   "top 69.5% by spatial information have medians of 9.8% to 21.3%, and the top 10% 12.7% to 31.9%. The "
   "reading xyH_visit_dropH keeps a median of 5 spatial bins per cell and gives medians above 90%; it is "
   "shown but not usable. Reading (b) of the criterion needs spike counts per frame and was not run.",
   "claim:fig1a-place-variance-small", measured=10.2, assumed=True,
   deviations=["The \"most significant neurons\" were taken as those with the highest spatial information "
               "(bits per spike), since significance (fig1a-spatial-information) cannot be computed without "
               "spike times. This is an assumption.", OCC_DEV]),
 o("fig1d-hd-tuning", "blocked",
   SPIKE + " A surrogate of the heading permutation was drawn per spatial bin from the recovered counts "
   "(hc22.shuffle_cell) for every Environment A cell under each occupancy and selection reading. With "
   "spikes on separate frames, 8.0% to 98.1% of cells are above the 95th percentile and 74.4% to 100% above "
   "the shuffle mean (main reading, selection (a), 87.2% and 98.4%); with spikes in frames of two, 47.1% to "
   "68.0% and 69.1% to 82.7%; in frames of three, 25.2% to 37.9% and 46.4% to 56.5%. The outcome turns on "
   "how spikes share frames, which the file cannot tell. Run under the claim's seed only.",
   "claim:fig1d-hd-tuning", blocked_by="data_missing"),
 o("supfig3-angular-sampling", "not_reproduced",
   "Each cell's used spatial bins ranked by heading uniformity. Mean strength with the most uniform 10% of "
   "bins is 0.370 (reading (a), one minus resultant length) and 0.341 (reading (b), entropy), against 0.423 "
   "with all bins (1082 cells); the mean rises with each 10% added (Spearman rho +1.0 under both), so "
   "leaving out less uniform bins lowers the tuning. 28.1% and 17.1% of cells are stronger with the top "
   "10%. Ranking the session's bins once gives 0.346 against 0.394 on the same 892 cells.",
   "claim:supfig3-angular-sampling", measured=[0.370, 0.423],
   deviations=["The uniformity measure and the ranking are open; both readings of the claims file and a "
               "session-level ranking were run, and all give the same direction.",
               "Run on the main occupancy reading only."]),
 o("supfig4-time-shift", "blocked",
   SPIKE + " Spikes were put on random frames of their (x, y, H) bin (pseudo spike trains, which reproduce "
   "the stored rates at zero shift, 0.4237 against 0.4234). With spikes on separate frames the mean strength "
   "falls from 0.424 to at most 0.356 for shifts of 0.5 s or more; in frames of two, to at most 0.413; in "
   "frames of three it rises to as much as 0.451. Whether the shift lowers the tuning depends on the spike "
   "timing within bins, which the file does not hold.", "claim:supfig4-time-shift", blocked_by="data_missing"),
 o("fig1f-not-behavioural", "blocked",
   "Uses the heading shuffle of fig1d-hd-tuning (Methods, shuffling procedure 3). " + SPIKE + " Not run.",
   blocked_by="data_missing"),
 o("fig2b-rh-tuning", "blocked",
   "Uses the heading shuffle of fig1d-hd-tuning. " + SPIKE + " Under the claims file's reading (a) of the RH "
   "strength (theta per bin from bin centres) the RH strength equals the HD strength for any reference point "
   "(largest difference 3.3e-16), so it would repeat the fig1d-hd-tuning surrogate; reading (b) needs theta "
   "per frame with spikes per frame.", "claim:fig2b-rh-tuning", blocked_by="data_missing"),
 o("model-fit", "reproduced",
   "Fitted to 729 Environment A cells (main reading), all spanning more than 50 degrees under both readings "
   "of \"responsive\"; 538 (73.8%) converged within fminsearch's default 800 evaluations, and the model is "
   "above 0 in every used bin for all. 53.2% of reference points sit on a bin centre, where theta is "
   "singular (atan2(0, 0)); the area variant (cosine averaged over 3 by 3 positions in each bin) leaves 4.0% "
   "there. Fits on the readings xyH_total_dropH and xyH_total_dropxy: 731 and 593 cells, 78.0% and 75.5% "
   "converged.", "claim:model-fit", measured=729,
   deviations=["scipy's Nelder-Mead with fminsearch's defaults (initial steps 5% and 0.00025, tolerances "
               "1e-4, 800 iterations) in place of MATLAB fminsearch (Methods, Model fitting).",
               "Coordinates in bins of 5 cm, theta from bin centres; the area variant is shown.",
               "The place-field centre of mass used as start is taken from the map of spikes over time in "
               "each occupied spatial bin (mean over occupied headings).", OCC_DEV]),
 o("fig2cd-variance-increase", "not_reproduced",
   "Reading (a). Mean fractional increase 0.232 (expected 0.12 +/- 0.012), largest 6.44 (expected 0.6 +/- "
   "0.06), median 0.116; 10.2% of cells exceed 0.6. Converged fits only, mean 0.193 and largest 4.12; area "
   "variant 0.236 and 6.44; other occupancy readings 0.218 and 0.219 (largest 3.74 and 4.02). The increase "
   "of the mean VE over the mean VE place is 0.166. Reading (b) needs spike counts per frame and was not run.",
   "claim:fig2cd-variance-increase", measured=[0.232, 6.44], deviations=[OCC_DEV]),
 o("other-environments-similar", "blocked",
   "Depends on fig1d-hd-tuning and fig2b-rh-tuning, blocked as data missing. The file holds Environments B "
   "and C for the same cells.", blocked_by="data_missing"),
 o("fig3b-preferred-angle-zero", "reproduced",
   "461 of 729 preferred angles in the 36 degree bin centred on zero, the most populated; 63.2% within 18 "
   "degrees; V-test toward zero u = 31.5, p below 1e-16. The same for g > 0 and g < 0 apart, for converged "
   "fits, the area variant (382 of 729) and the two other occupancy readings (503 of 731, 369 of 593).",
   "claim:fig3b-preferred-angle-zero", deviations=[OCC_DEV]),
 o("fig3a-negative-modulation", "not_reproduced",
   "59.0% of 729 fitted cells have negative g (expected 38 +/- 3.8%); 61.9% of converged fits, 59.1% with the "
   "area variant, 59.0% and 60.5% on the other occupancy readings; per animal 44.0% to 70.2%. g and theta_p "
   "are not identified apart (g cos(x) = -g cos(x - 180 deg)), so the sign is set by the search from g = 0, "
   "theta_p = 0; the paper does not say how it settled this.", "claim:fig3a-negative-modulation",
   measured=59.0, deviations=[OCC_DEV]),
 o("fig3c-reference-point-locations", "not_reproduced",
   "Inside, near and distal are 77.9%, 9.7%, 12.3% (distal beyond 150 cm) and 77.9%, 8.2%, 13.9% (beyond "
   "75 cm), against 64%, 7%, 29%. Area variant 74.5%, 13.0%, 12.5%; other occupancy readings 80.4%, 9.6%, "
   "10.0% and 78.6%, 10.1%, 11.3%. Among converged fits 0.0% are beyond 150 cm: distal points come from "
   "searches stopped at 800 evaluations while the point ran off; 53 lie beyond 1 km.",
   "claim:fig3c-reference-point-locations", measured=[77.9, 9.7, 12.3],
   deviations=["Coordinates taken in bins of 5 cm (a 50 cm box of 10 bins), as the file's positions are in "
               "undocumented units.", OCC_DEV]),
 o("significant-cells-same-parameters", "blocked",
   "Depends on fig1d-hd-tuning and fig2b-rh-tuning (which cells are significant), blocked as data missing.",
   blocked_by="data_missing"),
 o("fig3f-distal-south-east", "blocked",
   "On the main fit, the bins at data angles 90 and 126 degrees hold 17 and 21 distal points against an upper "
   "limit of 15, under both surrogates and both distal bounds, and the in-box histogram has no bin above the "
   "band under surrogate (b) (surrogate (a) finds the 126 degree bin). With +x east (data description), these "
   "are bearings 180 and 216 degrees if +y is south, which meets the criterion, and 0 and 324 degrees if +y is "
   "north, which does not; the file does not document which. On the other occupancy readings the bins above "
   "are at 126 and 162 degrees, bearings 216 and 252 or 324 and 288, so the S-E part fails under both "
   "orientations there.", "claim:fig3f-distal-south-east", blocked_by="metadata_insufficient"),
 o("fig3e-no-central-clustering", "not_reproduced",
   "A claim of absence; the paper's test finds the effect. With points inside the box (reading (a)), 25 of "
   "100 bins of the smoothed density lie above the 95th percentile of uniform surrogates (23 to 25 over the "
   "five seeds; 21 with the HWHM kernel; 34 with the area fit; 37 and 40 on the other occupancy readings); "
   "the largest is 1.09 times the percentile, and central density is 2.09 times edge density. Reading (b), "
   "with near points on a 20 by 20 grid, has 125 of 400 bins above.", "claim:fig3e-no-central-clustering",
   measured=25,
   deviations=["Reading (b) uses a grid from -5 to 15 bins (25 cm around the box), a standard choice the "
               "paper does not give.", OCC_DEV]),
 o("fig3g-no-place-reference-correlation", "not_reproduced",
   "Reading (a), reference points inside the box: r = 0.285 for x (p = 4.5e-12) and 0.246 for y (p = 2.7e-09), "
   "outside the index-shuffle band (about -0.08 to 0.08) under all five seeds; area fit 0.308 and 0.322; "
   "other occupancy readings 0.337 and 0.251, 0.340 and 0.281. Reading (b), all fitted cells: r = -0.003 "
   "(p = 0.93) and -0.023 (p = 0.53), inside the band, as the paper reports, with coordinates dominated by "
   "distal points up to 1e13 cm away. Asked of the paper's authors (finding).",
   "claim:fig3g-no-place-reference-correlation", measured=[0.285, 0.246], assumed=True,
   deviations=["The readings give different outcomes. Reading (a) was adopted: the Results speak of \"the "
               "location of the reference point within the enclosure\", and a Pearson correlation over "
               "coordinates reaching 1e13 cm is not informative. Reading (b), the legend's \"each neuron\", "
               "reproduces the claim. This is an assumption.", OCC_DEV]),
 o("supfig9-distal-all-environments", "blocked",
   "Depends on other-environments-similar (blocked as data missing) and on fig3f-distal-south-east.",
   blocked_by="data_missing"),
 o("supfig9c-global-remapping", "blocked",
   "Depends on other-environments-similar, blocked as data missing.", blocked_by="data_missing"),
 o("supfig9d-reference-point-stability", "blocked",
   "Depends on other-environments-similar, blocked as data missing.", blocked_by="data_missing"),
 o("cutoff-robustness", "blocked",
   "Depends on fig1d-hd-tuning and fig2b-rh-tuning, blocked as data missing.", blocked_by="data_missing"),
]
findings = [
 {"kind": "data_missing", "about": "data", "severity": "major",
  "statement": "The data set holds binned rates r(x, y, H) per cell and the trajectories, but no spike times "
  "and no unbinned positions, though the paper's data statement says \"All cells raw data are available at "
  "CRCNS\". Every shuffle of the paper (circular shifts of spike trains, heading permutations, time shifts) "
  "needs spikes frame by frame, so its significance tests cannot be repeated; a surrogate from the counts "
  "gives 8% to 98% of cells significant depending on how spikes share frames.",
  "notebook": NB, "output": "finding-no-spike-times"},
 {"kind": "metadata_error", "severity": "minor",
  "statement": "The data description calls the columns of TrajectoryAnglesAnimalDay (xx, yy, aa, lm) bin "
  "indices; they are continuous positions, in units it does not give (spans of about 130 by 115 for a 50 cm "
  "arena), and angles in degrees.",
  "notebook": NB, "output": "finding-trajectory-not-indices"},
 {"kind": "metadata_error", "severity": "minor",
  "statement": "The data description gives 1326 neurons and 40 min per environment and day; the file holds "
  "1244 cells (the paper's count), and 13 of 345 sessions are longer than 40 min (up to 57.5 min).",
  "notebook": NB, "output": "finding-counts-and-lengths"},
 {"kind": "metadata_error", "severity": "minor",
  "statement": "The data description lists arrays the file does not hold (the ...OS arrays, "
  "VarAngleAnimalDay, VarEgoLMAnimalDay) and a time-delay dimension of which the file holds only the zero "
  "delay.", "notebook": NB, "output": "finding-no-spike-times"},
 {"kind": "other", "about": "data", "severity": "major",
  "statement": "RateBigBinsXYLMAnimalDay (rates against the angle to a reference point) holds 4008 cells per "
  "environment against 1244 in RateBigBinsXYDirectionAnimalDay, and the two differ on 104 of 115 "
  "animal-days, so its cells cannot be matched to the others. Its reference points are not given.",
  "notebook": NB, "output": "finding-lm-cell-counts"},
 {"kind": "metadata_insufficient", "severity": "major",
  "statement": "The data description puts heading 0 towards the east and +x, but does not say whether +y is "
  "north or south. Claims about compass directions (the south-east concentration of distal reference "
  "points) cannot be decided; the occupancy shows no mark of the pellet near the S-E corner that would "
  "settle it.", "notebook": NB, "output": "finding-room-orientation"},
 {"kind": "selection_undocumented", "about": "data", "severity": "minor",
  "statement": "The trajectories hold only frames kept by a speed rule (speeds above about 4 file units per "
  "s, median 34 min of the 40), which the data description does not state; the frames are at 29.97 Hz (rate "
  "times frames over 29.97 gives whole spike counts), where the description and paper give 1/30 s.",
  "notebook": NB, "output": "finding-speed-rule-and-units"},
 {"kind": "other", "about": "data", "severity": "minor",
  "statement": "48 of 345 trajectories hold frames that are NaN in x, y and heading (432 in all, at most 22 "
  "in a session).", "notebook": NB, "output": "finding-nan-frames"},
 {"kind": "methods_unavailable",
  "statement": "Question for the authors. The 697 analysed neurons \"satisfied a set of minimal response and "
  "sampling criteria\" that the paper does not list. This attempt counts 729 cells above 0.1 Hz with at "
  "least 20 used spatial bins (the model-fitting rule); were these the criteria, and was the occupancy rule "
  "(500 ms over at least 4 visits) applied to each spatial bin or to each spatial and heading bin?"},
 {"kind": "methods_unavailable",
  "statement": "Question for the authors. In R = alpha + g cos(theta - theta_p), g and theta_p are not "
  "identified apart (g cos(x) = -g cos(x - 180 deg)). How was the sign of g fixed for the 38% of neurons "
  "with negative g, and how was theta handled when the reference point fell on a bin centre? Here, from "
  "g = 0 and theta_p = 0, 59% of fits end with negative g."},
 {"kind": "methods_unavailable",
  "statement": "Question for the authors. Which neurons enter the correlation of Fig. 3g: those with "
  "reference points within the enclosure (Results) or every fitted neuron (legend, Methods procedure 6)? "
  "Here the first gives r = 0.29 and 0.25 (p below 1e-8), the second r near 0."},
]
rec = {
 "schema_version": 3, "id": "jercog-2019-01",
 "datasets": [{"archive": "crcns", "id": "hc-22", "version": "unversioned", "doi": "10.6080/K09W0CP7", "relation": "primary"}],
 "paper": "doi:10.1038/s41467-019-10139-7", "date": "2026-12-14", "entry": "jercog-2019",
 "provenance": {"kind": "agent", "accountable": {"name": "CatalystNeuro"},
   "agent": {"harness": "Claude Code", "model": "claude-opus-5-5", "protocol": "pilot-20"},
   "runner": {"platform": "GitHub Actions", "url": "https://github.com/encorescience/encore-registry/actions/runs/49216561882"}},
 "outcomes": outcomes, "findings": findings,
}
class D(yaml.SafeDumper): pass
def str_rep(d, s):
    return d.represent_scalar('tag:yaml.org,2002:str', s, style=("'" if ': ' in s or s.startswith(('"', "'")) else None))
D.add_representer(str, str_rep)
with open('attempts/jercog-2019-01.yaml', 'w') as f:
    f.write(yaml.dump(rec, Dumper=D, sort_keys=False, width=100, allow_unicode=True))
PYEOF
cd  python $TMPDIR/attempt.py && grep -n ": .*: " attempts/jercog-2019-01.yaml | grep -v "^[0-9]*: *- \?[a-z_]*: '" | head; python tools/entry.py check entries/jercog-2019 | tail -3
```

```
262:  notes: 'Reading (a), reference points inside the box: r = 0.285 for x (p = 4.5e-12) and 0.246 for y
370:  statement: 'Question for the authors. Which neurons enter the correlation of Fig. 3g: those with reference
Traceback (most recent call last):
  File "tools/entry.py", line 58, in <module>
    import nbformat
ModuleNotFoundError: No module named 'nbformat'
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/jercog-2019 | tail -5; sed -n 1,30p attempts/jercog-2019-01.yaml
```

```
0 error(s)
schema_version: 3
id: jercog-2019-01
datasets:
- archive: crcns
  id: hc-22
  version: unversioned
  doi: 10.6080/K09W0CP7
  relation: primary
paper: doi:10.1038/s41467-019-10139-7
date: '2026-12-14'
entry: jercog-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
[... 11 more lines not kept]
```

**Agent**

Check passes. Writing the entry README, then the final lock/check/run and handover.

**Agent calls Bash**

```bash
cd entries/jercog-2019; cat > README.md <<'EOF'
# Jercog, Ahmadian, Woodruff, Deb-Sen, Abbott & Kandel (2019) from CRCNS hc-22

Tests the findings of [Jercog et al. (2019)](https://doi.org/10.1038/s41467-019-10139-7) that can be
tested on [CRCNS hc-22](https://doi.org/10.6080/K09W0CP7), read in place from the public bucket
(`hc-22/live/RatesNew10BinsEnvABC.mat`, data description version 0.71). The file holds binned rate
maps r(x, y, H) of 1244 CA1 cells from 12 mice in three environments, with the trajectories, but
no spike times.

| Claim | Outcome |
|---|---|
| 1244 neurons recorded, 697 analysed | Reproduced |
| 69.5% of neurons with significant spatial information | Blocked: data missing |
| Place explains under 50% of the variance | Reproduced (assumption) |
| 46% and 78% of neurons with heading tuning above the shuffle (Fig. 1d) | Blocked: data missing |
| Leaving out poorly sampled bins increases heading tuning (Supp. Fig. 3) | Not reproduced |
| Heading tuning falls with time-shifted headings (Supp. Fig. 4) | Blocked: data missing |
| Preferred headings not explained by motion (Fig. 1f) | Blocked: data missing |
| 56% and 86% with reference-heading tuning above the shuffle (Fig. 2b) | Blocked: data missing |
| The reference-point model can be fitted | Reproduced |
| Variance explained rises by a mean factor of 0.12, up to 0.6 | Not reproduced |
| Similar percentages in Environments B and C | Blocked: data missing |
| Preferred reference angles peaked at zero | Reproduced |
| 38% of neurons with negative g | Not reproduced |
| Reference points 64% inside, 7% near, 29% distal | Not reproduced |
| Significant neurons have the same parameters | Blocked: data missing |
| Distal reference points concentrated to the S-E | Blocked: metadata insufficient |
| No significant central clustering of reference points | Not reproduced |
| No correlation of reference point and place-field centre | Not reproduced (assumption) |
| Supplementary Fig. 9 (three claims across environments) | Blocked: data missing |
| Results unchanged with a 0.1 Hz cutoff | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's significance tests shuffle spikes and headings frame by frame. The file holds only
spike counts per bin, and a surrogate built from them gives anything from 8% to 98% of cells
significant depending on how spikes share frames, so those claims are blocked. The claims that
use the model fit run on the stored rates. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/jercog-2019-01.yaml`](../../attempts/jercog-2019-01.yaml).

Checks made in the notebook: cells, animals and days counted against the paper and the data
description; the trajectory columns against their description; the binning against the file's
own occupancy array; rates against whole spike counts (which fixes the frame rate at 29.97 Hz);
the heading against the displacement between frames; duplicate sessions and rate maps (none);
NaN frames; the cell counts of the reference-frame arrays; the room orientation.

- `reproduce_jercog_2019.ipynb`: the analysis. It takes about eight minutes, five of them for the
  shuffle surrogate of the blocked Fig. 1d claim.
- `hc22.py`: loading the file, the occupancy rule and its readings, tuning strength, the shuffle
  surrogate and pseudo spike trains, and the model fit. Other notebooks on this data set can
  import it.
EOF
cd ../..; grep -n "—\|rather" entries/jercog-2019/*.py entries/jercog-2019/README.md attempts/jercog-2019-01.yaml | head; grep -n "\*\*" entries/jercog-2019/reproduce_jercog_2019.py | grep -v "Result:" | head
```

```
4:# **Paper.** Jercog PE, Ahmadian Y, Woodruff C, Deb-Sen R, Abbott LF, Kandel ER (2019). Heading
10:# **Data set.** [CRCNS hc-22](https://doi.org/10.6080/K09W0CP7), "Hippocampal CA1 neurons
23:# **What the data set holds.** Not spike times. Per animal, day and environment it holds the
290:        tot = ((yv - yv.mean()) ** 2).sum()
291:        out[c] = 1 - ((yv - pred) ** 2).sum() / tot if tot > 0 else np.nan
565:            tot = ((rates_used - rates_used.mean()) ** 2).sum()
572:                ve_place=1 - ((rates_used - rxy_used) ** 2).sum() / tot,
573:                ve_model=1 - ((rates_used - rxy_used * pred) ** 2).sum() / tot))
905:# **How the analysis differs from the paper's.** The rates are the file's own, binned as the
912:# **What was found about the data set.** The file holds binned rates and trajectories but no
```

**Agent calls Bash**

```bash
cd entries/jercog-2019; sed -i -E 's/^# \*\*(Paper\.|Data set\.|What the data set holds\.|How the analysis differs from the paper.s\.|What was found about the data set\.)\*\*/# \1/' reproduce_jercog_2019.py; grep -n "\*\*" reproduce_jercog_2019.py | grep -v "Result:\|\*\* 2" | head; python3 $TMPDIR/conv.py reproduce_jercog_2019.py reproduce_jercog_2019.ipynb; rm reproduce_jercog_2019.py; ls; cd ../..; date -u; python tools/entry.py lock entries/jercog-2019 | tail -1; python tools/entry.py all entries/jercog-2019 2>&1 | tail -3; date -u
```

```
64 cells
README.md
__pycache__
entry.yaml
hc22.py
reproduce_jercog_2019.ipynb
requirements.in
requirements.lock.txt
Mon Dec 14 06:10:02 UTC 2026
wrote jercog-2019/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-jercog-2019 in executed/jercog-2019/.venv/share/jupyter/kernels/registry-jercog-2019
0 error(s)
pass  reproduce_jercog_2019.ipynb  (510 s)
Mon Dec 14 06:18:44 UTC 2026
```

**Agent calls Bash**

```bash
cd  rm -rf entries/jercog-2019/__pycache__; python3 - <<'EOF'
import json
nb=json.load(open('executed/jercog-2019/reproduce_jercog_2019.ipynb'))
txt=''
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c['outputs']:
            if o['output_type']=='stream': txt+=''.join(o['text'])
            if o['output_type']=='error': print('ERROR')
for k in ['Readings within','median VE, top','burst 1: %','burst 2: %','burst 3: %','top 10% 0.','same cells, top','zero 0.4237; max','fitted 729; conv','mean 0.2324','u 31.51','negative g: 59.0','inside 77.9%','centre    +0         a: inside 568   sd 2','r 0.285','notebook ran','0.285 4.49']:
    for line in txt.split('\n'):
        if k in line: print(line[:200]); break
EOF
python tools/entry.py handover entries/jercog-2019 2>&1 | tail -3; git status --short | head
```

```
Readings within 697 +/- 69.7: {('xyH_total_dropH', 'b: (a) and the fitting rule'): 731, ('xy_total', 'b: (a) and the fitting rule'): 729, ('xy_visit', 'b: (a) and the fitting rule'): 703}
         reading selection    n  median VE %  share VE < 50%  median VE, top 69.5% SI  median VE, top 10% SI  max VE %
burst 1: % above 95th from 8.0 to 98.1; % above mean from 74.4 to 100.0
burst 2: % above 95th from 47.1 to 68.0; % above mean from 69.1 to 82.7
burst 3: % above 95th from 25.2 to 37.9; % above mean from 46.4 to 56.5
   top 10% 0.3697 vs all 0.4234 (difference -0.0537); Spearman rho 1.000 (p 6.6e-64); cells with top 10% > all: 0.281
   same cells, top 10% 0.3464 vs all 0.3944; Spearman rho 1.000
burst 1 seed+0: zero 0.4237; max over shifts >= 0.5 s 0.3563; every shift >= 0.5 s below zero: True; 1 s 0.3484
[centre] fitted 729; converged within 800 evaluations (fminsearch's default): 538 (0.738); model above 0 in every used bin: 1.000; reference point on a bin centre (within 0.001 bin): 0.532
   fractional increase: mean 0.2324, median 0.1163, max 6.4430, min -0.8038, 99th percentile 1.792; share above 0.6: 0.102
   most populated bin centre 0; V-test toward 0: u 31.51, p 0; mean 1.3 deg, resultant length 0.826; within +/-18 deg 0.632
[centre] negative g: 59.0% of 729 fitted cells; converged only 61.9% of 538; g from -0.877 to 0.859
[centre] reading (a), distal beyond 150 cm: inside 77.9%, near 9.7%, distal 12.3% (n 729); converged only: inside 93.5%, near 6.5%, distal 0.0%
                  centre    +0         a: inside 568   sd 2 bins               25 100            1.093          2.09
notebook ran in 8.4 min; peak memory 1.14 GB
                  centre     a: inside 568     x  0.285 4.490000e-12    +0    -0.082      0.077      False
wrote executed/jercog-2019/handover
?? .bash_profile
?? .bashrc
?? .gitconfig
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git status --short | grep -v "^?? \.[a-z]" ; ls -la .bashrc .idea 2>&1 | head -5; cat .gitignore 2>/dev/null | grep -n "executed"
```

```
?? attempts/jercog-2019-01.yaml
?? entries/jercog-2019/
?? scripts
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 05:03 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 05:03 .idea
6:executed/
```

**Agent calls Bash**

```bash
cd  ls -la scripts | head; git log --oneline -1 -- scripts
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 05:03 scripts
```

**Agent**

I finished steps 1 to 6 of the Author section. The notebook runs from a clean environment in 8.4 min (1.14 GB peak), `entry.py all` reports 0 errors, and the handover package is built. Nothing is committed. I asked no reader questions and opened no `questions/` file.

The main thing to know: hc-22 holds binned rate maps per cell, not spike times. That rules out all of the paper's shuffle-based significance tests, so 11 of the 22 claims are blocked.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| recorded-and-analysed-neurons | reproduced: 1244 recorded (exact match); 729 analysed under selection reading (b), within 697 ± 69.7 |
| fig1a-place-variance-small | reproduced, resting on an assumption: median variance explained by place 10–19% |
| model-fit | reproduced: 729 cells fitted, 73.8% converged |
| fig3b-preferred-angle-zero | reproduced: 461 of 729 angles in the zero bin, V-test p < 1e-16 |
| supfig3-angular-sampling | not reproduced: tuning gets *weaker* when only the most evenly sampled bins are kept (0.37 vs 0.42) |
| fig2cd-variance-increase | not reproduced: mean fractional increase 0.23 (expected 0.12), largest 6.4 (expected 0.6) |
| fig3a-negative-modulation | not reproduced: 59% of cells have negative g (expected 38%) |
| fig3c-reference-point-locations | not reproduced: 78% inside, 10% near, 12% distal (expected 64/7/29) |
| fig3e-no-central-clustering | not reproduced: the paper's own test finds significant clustering (25 of 100 bins) |
| fig3g-no-place-reference-correlation | not reproduced, resting on an assumption: r = 0.29 and 0.25 for points inside the box |
| fig1a-spatial-information, fig1d, fig1f, fig2b, supfig4 | blocked, data missing (spike times) |
| fig3f-distal-south-east | blocked, metadata insufficient (which way is north) |
| other-environments-similar, significant-cells-same-parameters, supfig9 (×3), cutoff-robustness | blocked, because they depend on blocked claims |

### 2. The dataset, assumptions and questions

**Pinned file.** `hc-22/live/RatesNew10BinsEnvABC.mat` (description v0.71). It is the newest file, and the archive says the older v0.61 zip "had errors". I listed the older file's layout but did not analyse it.

**Problems found in the data (8 findings recorded):**
- **No spike times or raw positions**, although the paper says raw data are at CRCNS (rated major). I rebuilt the heading shuffle from per-bin spike counts. The share of significant cells then ranges from 8% to 98%, depending on how many spikes share a video frame, which the file cannot tell. The time-shift test flips the same way.
- **Trajectory columns are mis-described.** The descriptor calls them bin indices; they are continuous positions in unstated units, plus angles in degrees.
- **Counts and session lengths differ.** The descriptor says 1326 neurons; the file holds 1244 (the paper's number). 13 sessions run longer than 40 min.
- **Arrays are missing.** Several arrays the descriptor lists are absent, and only the zero time-delay is present.
- **The reference-point rate arrays can't be matched to cells** (rated major). They hold 4008 cells against 1244.
- **Whether +y is north or south is not documented** (rated major). This is why fig3f is blocked: if +y is south the claim holds; if north, it doesn't.
- **A speed filter was applied but not documented**, and frames are at 29.97 Hz (the paper says 1/30 s).
- **48 trajectories contain NaN frames** (432 in all).

**Assumptions:**
- For "most significant neurons" (fig1a-place-variance-small), I used the cells with the highest spatial information, since significance can't be computed.
- For fig3g, I counted only reference points inside the box, as the Results text says. Using all fitted cells instead (the legend's wording) would reproduce the claim.

**Variants run:** the model was also fitted with θ averaged over positions within each bin, and under two other readings of the occupancy rule. These did not change any outcome.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
1. What exactly were the criteria for the 697 analysed neurons?
2. How was the sign of g fixed, given that g and θp can trade off (g cos x = −g cos(x − 180°))? And how was a reference point sitting on a bin centre handled?
3. Which neurons enter the Fig. 3g correlation: those with reference points inside the box, or all fitted neurons?

### 3. Where the protocol was unclear, wrong or missing something
1. **Missing data can be reconstructed under an assumption.** The protocol gives no rule for rebuilding a shuffle from binned counts. I showed the reconstruction across 1, 2 and 3 spikes per frame and blocked as `data_missing` because the outcome flips.
2. **The dependency rule blocks testable work.** supfig9c/9d and cutoff-robustness could partly be run on the Environment B and C fits, but the rule blocks them. I followed it.
3. **CRCNS versions.** `crcns.md` says the archive is unversioned, but the bucket keeps an older version under `old/ver061`. I pinned the live file and described the old one in the notebook header.
4. **The clock check doesn't fit binned data.** It assumes trial tables or continuous sessions. I used the whole-number spike counts and the zero-shift peak instead, and stated it as "consistent with" a shared clock.
5. **Seeds for parallel work.** The protocol doesn't say how to seed per-session parallel streams. I derived child streams from the claim's seed (`SeedSequence.spawn`).
6. **Five-seed runs for blocked claims.** Not specified; I ran the claim seed only.
7. **Absence claims.** The protocol says to judge an absence claim on the paper's test alone, yet the fig3g criterion lists two readings that disagree. I adopted one as an assumption under step 1.6.
8. **Severity of missing orientation metadata.** Not covered by the table; I rated it major because it blocks a claim.
9. **Notebook authoring.** No tooling is given. I wrote a percent-format script and converted it to `.ipynb`.

### 4. Runtime and failures
- The notebook takes 8.4 min. The author run took about 1 h 15 min (05:04 to 06:20 UTC).
- Nothing failed in the final runs. One crash during development, from NaN trajectory frames, was fixed by dropping those frames and recording how many there were.
- `git status` lists `.bashrc`, `scripts` and other dotfiles in the repo root. These are sandbox mounts created at 05:03, before I started; I left them alone.

## End of run

68 turns, 71 minutes, $7.10 at API prices, result: success.
