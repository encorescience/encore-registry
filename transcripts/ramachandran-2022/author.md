# ramachandran-2022 · author · run 48453599553

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cd  ls; ls docs entries attempts claims paper; wc -c docs/*.md README.md
```

```
Thu Dec 10 02:12:23 UTC 2026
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
[... 1258 more lines not kept]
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

**Agent calls Bash**

```bash
cd  cat claims/ramachandran-2022.yaml; cat papers/datasets/ramachandran-2022.yaml; ls papers/author-notes | grep rama; ls questions | grep rama; ls entries/ramachandran-2022 2>&1
```

```
Exit code 2
# Claims for Ramachandran, Niu, Yu & He (2022) on dandiset 000173.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol as stated in docs/protocol.md.
# Source: the author manuscript as served by PubMed Central (PMC9514023), full text flattened from
# JATS: Abstract, Introduction, Methods, Results, Discussion, Conclusions and figure legends. No
# PDF was supplied, so the figures themselves (the neuron and pair counts printed under each
# violin in Figures 3B, 4A and 5B to 5D, the layer depths of Figure 1B, the bars of Figure 4B)
# were not read. The paper cites no supplement. It links no analysis code ("custom code in
# MATLAB (R2019a)", Methods, Electrophysiological Preprocessing and Analysis), so no code was read.
# Its Data availability statement says only that the data will be made public; the dandiset
# description names this paper.
#
# Data the paper used, as it reports them (Methods, Setup and Experimental Design). Thirty adult
# male Wistar rats under isoflurane (2% during recording). A 32-channel single-shank
# three-column probe (A1x32-Poly3-10mm-50-177) in S1HL, inserted at 30 degrees. Peripheral
# electrical stimulation (TENS, 65 us pulses, 5 to 11 mA) of the right hind limb once every 5 s;
# stimulus onsets taken from the artifact on needle EMG electrodes. Each session is 30 min of
# peripheral stimulation (about 360 trials), 5 min of ultrasound, then 60 min of peripheral
# stimulation (about 720 trials). Ultrasound f0 0.5 MHz, PRF 3 kHz, tone burst 200 us, total duty
[... 107 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/ramachandran-2022.yaml",
 "offset": 60
}
```

```
60	#    (correlation), pooled over sessions (Figure 3B and 4A legends). Open, the Bonferroni
61	#    family: B1, all 21 pairs of the seven groups; B2, only the pairs the claim tests. The level
62	#    of significance is not stated; 0.05 after correction is used, and whether each corrected p
63	#    is also below the bound the paper prints is reported.
64	#  - Layers (Methods, paragraph 3; Figure 5). Units are placed in L2/3, L4 or L5 by their depth
65	#    along the probe, with the instantaneous firing rate profile during spontaneous activity
66	#    used to check that the highest rates fall in L5 (Figure 5A). The layer boundaries are in
67	#    Figure 1B, which the text does not give in numbers. L1, boundaries read from Figure 1B of
68	#    the published paper; L2, per session, L5 placed at the band of highest instantaneous firing
69	#    rate and L4 and L2/3 above it in order, with the same widths as L1. Open, the depth: D1,
70	#    along-probe distance converted to vertical depth with the 30 degree insertion angle; D2,
71	#    along-probe distance as depth. Layer pairs are pairs of units in the same layer; the layers
72	#    are compared "using the same process" (Kruskal-Wallis, then rank-sum tests with Bonferroni
73	#    correction over the three layer pairs).
74	schema_version: 2
75	dataset:
76	  archive: dandi
77	  id: "000173"
78	paper: doi:10.1088/1741-2552/ac889f
79	claims:
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat papers/datasets/ramachandran-2022.yaml; ls papers/author-notes | grep rama; ls questions | grep rama; ls -la entries/ramachandran-2022 2>&1; cat docs/archives/dandi.md
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1088/1741-2552/ac889f
title: Transcranial ultrasound neuromodulation induces neuronal correlation change in the rat somatosensory
  cortex
datasets:
- archive: dandi
  id: '000173'
  relation: primary
ls: cannot access 'papers/author-notes': No such file or directory
ls: cannot access 'entries/ramachandran-2022': No such file or directory
# DANDI

- **Datasets.** A dandiset, identified by six digits (`000003`). Targets are the
  public dandisets whose metadata names a paper (`targets/dandisets.json`, built
  by `tools/build_targets.py` and refreshed daily by the Track DANDI workflow).
- **Versions.** A published version (`0.220126.1855`) is fixed and has a DOI,
  `10.48324/dandi.<id>/<version>`. The draft can change. Pin the version the
  paper cites, or the latest published one. For a draft, record its
  modification time under `dataset: modified` in the attempt.
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -250
```

```
total 144
drwxr-xr-x   2 runner runner  4096 Dec 10 02:05 .
drwxr-xr-x 398 runner runner 20480 Dec 10 02:12 ..
-rw-r--r--   1 runner runner  2144 Dec 10 02:05 README.md
-rw-r--r--   1 runner runner   907 Dec 10 02:05 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 10 02:05 omr.py
-rw-r--r--   1 runner runner 79403 Dec 10 02:05 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 10 02:05 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 10 02:05 requirements.lock.txt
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
[... 268 more lines not kept]
```

**Agent**

Read the protocol, claims (21 claims) and reference formats. Now checking schemas and a recent pilot-20 record, then the dataset.

**Agent calls Bash**

```bash
cd  ls schemas; grep -l "protocol: pilot-20" attempts/*.yaml | head; ls tools
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
attempts/adams-2017-01.yaml
attempts/alvarez-estevez-2022-01.yaml
attempts/bhogal-2017-01.yaml
attempts/blasing-2022-01.yaml
attempts/calvigioni-2023-02.yaml
attempts/escalona-vargas-2015-01.yaml
attempts/giancardo-2016-01.yaml
attempts/ihmig-2020-01.yaml
attempts/jager-2018-01.yaml
attempts/matran-fernandez-2017-01.yaml
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -80 attempts/calvigioni-2023-02.yaml; grep -n "findings:" -A30 attempts/calvigioni-2023-02.yaml | head -60; cat entries/calvigioni-2023/entry.yaml
```

```
schema_version: 3
id: calvigioni-2023-02
datasets:
- archive: dandi
  id: "000473"
  version: 0.261121.1750
  doi: 10.48324/dandi.000473/0.261121.1750
  relation: primary
paper: doi:10.1038/s41593-023-01367-8
date: 2026-12-01
entry: calvigioni-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 146 more lines not kept]
```

**Agent**

Now the dataset survey.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/000173/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/000173/versions/" | python -m json.tool
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  grep -n -i "dandi\|data avail" paper/*.txt | head; wc -w paper/*.txt; for v in 0.220820.1811 0.220927.0404; do curl -s "https://api.dandiarchive.org/api/dandisets/000173/versions/$v/assets/?page_size=200" | python -c "
import json,sys; d=json.load(sys.stdin); print(d['count']); 
for a in d['results']: print(a['path'], a['size'], a['asset_id'][:8])" > $TMPDIR/assets_$v.txt; done; diff <(awk '{print $1,$2}' $TMPDIR/assets_0.220820.1811.txt) <(awk '{print $1,$2}' $TMPDIR/assets_0.220927.0404.txt) && echo same; head -30 $TMPDIR/assets_0.220927.0404.txt
```

Result: the fetched text is not kept.

**Agent**

Notable already: files come in pairs with identical sizes under different session dates. Checking.

**Agent calls Bash**

```bash
cd  sed -n 135,150p paper/*.txt; awk 'NR>1{print $2}' $TMPDIR/assets_0.220927.0404.txt | sort | uniq -c | awk '{print $1}' | sort | uniq -c; awk 'NR>1{split($1,a,"/"); print a[1]}' $TMPDIR/assets_0.220927.0404.txt | sort | uniq -c
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q -p 3.13 venv 2>&1 | tail -2; . venv/bin/activate; uv pip install -q pynwb remfile h5py numpy scipy pandas matplotlib dandi 2>&1 | tail -2; python -c "import pynwb; print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > probe.py <<'EOF'
import remfile, h5py, pynwb, requests, sys
V="0.220927.0404"
aid=sys.argv[1]
url=f"https://api.dandiarchive.org/api/assets/{aid}/download/"
r=requests.head(url,allow_redirects=True); u=r.url
f=h5py.File(remfile.File(u),'r')
def show(name,obj):
    if isinstance(obj,h5py.Dataset): print(name,obj.shape,obj.dtype, dict(obj.attrs).get('description',''))
    else: print(name, {k:v for k,v in obj.attrs.items() if k in ('neurodata_type','description')})
f.visititems(show)
io=pynwb.NWBHDF5IO(file=f,load_namespaces=True); nwb=io.read()
print(nwb)
print(nwb.session_description, nwb.session_start_time, nwb.experiment_description, nwb.identifier)
print(nwb.subject)
EOF
aid=$(curl -s "https://api.dandiarchive.org/api/dandisets/000173/versions/0.220927.0404/assets/?page_size=200" | python -c "import json,sys; d=json.load(sys.stdin); print([a['asset_id'] for a in d['results'] if a['path']=='sub-BH243/sub-BH243.nwb'][0])"); python probe.py $aid 2>&1 | head -150
```

Result: the fetched text is not kept.

**Agent**

The files hold only a units table with spike times (no depth, no stimulus or ultrasound times); the condition is in the identifier. Surveying all 118 files.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > survey.py <<'EOF'
import remfile, h5py, requests, numpy as np, json, hashlib
from concurrent.futures import ThreadPoolExecutor
V="0.220927.0404"
d=requests.get(f"https://api.dandiarchive.org/api/dandisets/000173/versions/{V}/assets/?page_size=200").json()['results']
def one(a):
    url=f"https://api.dandiarchive.org/api/dandisets/000173/versions/{V}/assets/{a['asset_id']}/"
    meta=requests.get(url).json()
    s3=[u for u in meta['contentUrl'] if 's3' in u][0]
    f=h5py.File(remfile.File(s3),'r')
    st=f['units/spike_times'][:]; idx=f['units/spike_times_index'][:]
    keys=list(f['units'].keys())
    out=dict(path=a['path'],ident=f['identifier'][()].decode(),start=f['session_start_time'][()].decode(),
      desc=f['session_description'][()].decode(),n_units=len(idx),n_spk=len(st),tmin=float(st.min()),tmax=float(st.max()),
      keys=keys, sha=hashlib.md5(st.tobytes()).hexdigest(), sorted=bool(all(np.all(np.diff(s)>=0) for s in np.split(st,idx[:-1]))),
      age=f['general/subject/age'][()].decode(), sha256=meta.get('digest',{}).get('dandi:sha2-256'),
      other=[k for k in f['general'].keys()]+list(f['acquisition'].keys())+list(f['processing'].keys())+list(f['intervals'].keys()))
    return out
with ThreadPoolExecutor(8) as ex: res=list(ex.map(one,d))
json.dump(res,open('survey.json','w'),indent=1)
for r in sorted(res,key=lambda r:r['ident']): print(r['path'][:45].ljust(45), r['ident'].ljust(22), r['start'][:10], r['n_units'], r['n_spk'], round(r['tmin'],1), round(r['tmax'],1), r['sha'][:6], r['sorted'], r['keys'] if r['keys']!=['id','spike_times','spike_times_index'] else '')
EOF
time python survey.py
```

```
sub-BH243/sub-BH243.nwb                       BH243_100sham          2021-11-03 20 117397 0.6 10644.9 20d3eb True 
sub-BH243/sub-BH243_ses-20211103_obj-zp74wq.n BH243_100sham          2021-11-03 20 117397 0.6 10644.9 20d3eb True 
sub-BH243/sub-BH243_ses-20211103_obj-1dppqzr. BH243_100sham          2021-11-03 20 117397 0.6 10644.9 20d3eb True 
sub-BH243/sub-BH243_ses-20211103_obj-1okdjl.n BH243_50sham           2021-11-03 20 111477 2.4 10643.6 fa938b True 
sub-BH243/sub-BH243_ses-20211103_obj-hmtn3m.n BH243_50sham           2021-11-03 20 111477 2.4 10643.6 fa938b True 
sub-BH245/sub-BH245_ses-20211103_obj-9xn76d.n BH245_100sham          2021-11-04 28 408575 0.0 11098.3 3a3137 True 
sub-BH245/sub-BH245_ses-20211104_obj-aa165m.n BH245_100sham          2021-11-04 28 408575 0.0 11098.3 3a3137 True 
sub-BH245/sub-BH245_ses-20211103_obj-1epads6. BH245_50sham           2021-11-04 22 484122 0.0 10982.7 03525b True 
sub-BH245/sub-BH245_ses-20211104_obj-7960l3.n BH245_50sham           2021-11-04 22 484122 0.0 10982.7 03525b True 
sub-BH246/sub-BH246_ses-20211103_obj-4u4gpn.n BH246_100sham          2021-11-05 28 179261 0.4 11481.0 eddaee True 
sub-BH246/sub-BH246_ses-20211105_obj-118vu8x. BH246_100sham          2021-11-05 28 179261 0.4 11481.0 eddaee True 
sub-BH246/sub-BH246_ses-20211103_obj-3g55tj.n BH246_50sham           2021-11-05 16 208702 0.2 11437.1 8f2749 True 
sub-BH246/sub-BH246_ses-20211105_obj-1125ny5. BH246_50sham           2021-11-05 16 208702 0.2 11437.1 8f2749 True 
sub-BH247/sub-BH247_ses-20211103_obj-1cwhslw. BH247_100sham          2021-11-06 39 1050271 0.0 13725.1 7cb270 True 
sub-BH247/sub-BH247_ses-20211106_obj-oggyox.n BH247_100sham          2021-11-06 39 1050271 0.0 13725.1 7cb270 True 
sub-BH247/sub-BH247_ses-20211106_obj-pwk7u2.n BH247_50sham           2021-11-06 34 753570 0.0 11717.2 306079 True 
sub-BH247/sub-BH247_ses-20211103_obj-17c0hsb. BH247_50sham           2021-11-06 34 753570 0.0 11717.2 306079 True 
sub-BH248/sub-BH248_ses-20211103_obj-1koag1
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^#" paper/*.txt;
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1088-1741-2552-ac889f.txt",
 "offset": 25,
 "limit": 112
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > tstruct.py <<'EOF'
import remfile, h5py, requests, numpy as np, json, sys
V="0.220927.0404"
sv=json.load(open('survey.json'))
def load(path):
    a=[x for x in requests.get(f"https://api.dandiarchive.org/api/dandisets/000173/versions/{V}/assets/?page_size=200").json()['results'] if x['path']==path][0]
    meta=requests.get(f"https://api.dandiarchive.org/api/dandisets/000173/versions/{V}/assets/{a['asset_id']}/").json()
    s3=[u for u in meta['contentUrl'] if 's3' in u][0]
    f=h5py.File(remfile.File(s3),'r')
    st=f['units/spike_times'][:]; idx=f['units/spike_times_index'][:]
    return np.split(st,idx[:-1])
for path in sys.argv[1:]:
    units=load(path); allsp=np.sort(np.concatenate(units))
    T=allsp.max()
    print(path, len(units), T)
    # per 60 s window: fold at 5 s, 50 bins; modulation = max/mean
    W=60
    out=[]
    for t0 in np.arange(0,T,W):
        s=allsp[(allsp>=t0)&(allsp<t0+W)]
        if len(s)<50: out.append((t0,len(s)/W,np.nan,np.nan)); continue
        h,_=np.histogram((s-t0)%5.0,bins=50,range=(0,5))
        out.append((t0,len(s)/W,h.max()/h.mean(),np.argmax(h)*0.1))
    for o in out: print(f"{o[0]/60:6.0f} min rate {o[1]:7.1f} mod {o[2]:5.2f} phase {o[3]}")
EOF
python tstruct.py sub-BH243/sub-BH243_ses-20211103_obj-zp74wq.nwb 2>&1 | awk 'NR<3 || NR%1==0' | head -200
```

```
sub-BH243/sub-BH243_ses-20211103_obj-zp74wq.nwb 20 10644.91024384
     0 min rate    11.2 mod  5.06 phase 3.2
     1 min rate     9.7 mod  5.76 phase 3.0
     2 min rate    11.9 mod  5.17 phase 3.0
     3 min rate    10.1 mod  5.67 phase 3.2
     4 min rate    14.2 mod  4.29 phase 3.3000000000000003
     5 min rate    13.1 mod  4.47 phase 3.6
     6 min rate    10.0 mod  5.02 phase 3.0
     7 min rate    13.4 mod  3.68 phase 3.3000000000000003
     8 min rate     9.1 mod  8.20 phase 3.0
     9 min rate    10.2 mod  6.77 phase 3.0
    10 min rate    12.8 mod  6.26 phase 3.2
    11 min rate    11.1 mod  5.56 phase 3.2
    12 min rate     7.1 mod  7.03 phase 3.5
    13 min rate     9.9 mod  7.15 phase 3.2
    14 min rate    40.5 mod  1.87 phase 3.2
    15 min rate    29.1 mod  2.94 phase 3.0
    16 min rate    22.0 mod  3.33 phase 3.3000000000000003
    17 min rate    18.9 mod  3.84 phase 3.2
    18 min rate    18.8 mod  2.43 phase 3.0
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > tplot.py <<'EOF'
import remfile, h5py, requests, numpy as np, json, sys, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
V="0.220927.0404"
assets=requests.get(f"https://api.dandiarchive.org/api/dandisets/000173/versions/{V}/assets/?page_size=200").json()['results']
def load(path):
    a=[x for x in assets if x['path']==path][0]
    meta=requests.get(f"https://api.dandiarchive.org/api/dandisets/000173/versions/{V}/assets/{a['asset_id']}/").json()
    s3=[u for u in meta['contentUrl'] if 's3' in u][0]
    f=h5py.File(remfile.File(s3),'r')
    st=f['units/spike_times'][:]; idx=f['units/spike_times_index'][:]
    return np.split(st,idx[:-1]), f['identifier'][()].decode()
paths=sys.argv[2:]
fig,axs=plt.subplots(len(paths),1,figsize=(16,3*len(paths)))
for ax,path in zip(np.atleast_1d(axs),paths):
    units,ident=load(path); allsp=np.sort(np.concatenate(units)); T=allsp.max()
    W=30; t=np.arange(0,T,W); mods=[];ph=[]
    for t0 in t:
        s=allsp[(allsp>=t0)&(allsp<t0+W)]
        h,_=np.histogram((s)%5.0,bins=100,range=(0,5))
        mods.append(h.max()/max(h.mean(),1e-9)); ph.append(np.argmax(h)*0.05)
    r,_=np.histogram(allsp,bins=np.arange(0,T+10,10))
    ax.plot(np.arange(len(r))*10/60,r/10/len(units),lw=.5,label='rate/unit')
    ax2=ax.twinx(); ax2.plot(t/60,ph,'r.',ms=2); ax2.set_ylim(0,5)
    ax.set_title(f"{ident} {path}"); ax.set_xlim(0,T/60)
    ax.set_xticks(np.arange(0,T/60,5),minor=True); ax.grid(which='both',alpha=.3)
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=60)
EOF
python tplot.py p1.png sub-BH243/sub-BH243_ses-20211103_obj-zp74wq.nwb sub-BH243/sub-BH243_ses-20211103_obj-1okdjl.nwb sub-BH249/sub-BH249_ses-20211103_obj-1a3enbi.nwb sub-BH249/sub-BH249_ses-20211103_obj-101glrx.nwb sub-BH249/sub-BH249_ses-20211103_obj-b5y5m6.nwb
```

```
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > xmatch.py <<'EOF'
import remfile, h5py, requests, numpy as np, json, sys
from scipy.signal import fftconvolve
V="0.220927.0404"
assets=requests.get(f"https://api.dandiarchive.org/api/dandisets/000173/versions/{V}/assets/?page_size=200").json()['results']
def load(path):
    a=[x for x in assets if x['path']==path][0]
    meta=requests.get(f"https://api.dandiarchive.org/api/dandisets/000173/versions/{V}/assets/{a['asset_id']}/").json()
    s3=[u for u in meta['contentUrl'] if 's3' in u][0]
    f=h5py.File(remfile.File(s3),'r')
    st=f['units/spike_times'][:]; return np.sort(st)
A=load(sys.argv[1]); B=load(sys.argv[2])
# exact coincidences at zero lag and at lags found by 1 s xcorr
bw=1.0
ha,_=np.histogram(A,bins=np.arange(0,A.max()+bw,bw)); hb,_=np.histogram(B,bins=np.arange(0,B.max()+bw,bw))
ha=(ha-ha.mean())/ha.std(); hb=(hb-hb.mean())/hb.std()
xc=fftconvolve(ha,hb[::-1],mode='full'); lags=np.arange(-len(hb)+1,len(ha))
order=np.argsort(xc)[::-1][:5]
for o in order: print('lag',lags[o]*bw,'xc',xc[o]/min(len(ha),len(hb)))
def coinc(A,B,lag,tol=0.0005):
    Bs=B+lag; i=np.searchsorted(Bs,A); i=np.clip(i,1,len(Bs)-1)
    d=np.minimum(abs(Bs[i]-A),abs(Bs[i-1]-A)); return d<tol
for o in order[:2]:
    c=coinc(A,B,lags[o]*bw)
    # fraction per 5 min of A
    h1,_=np.histogram(A[c],bins=np.arange(0,A.max()+300,300)); h2,_=np.histogram(A,bins=np.arange(0,A.max()+300,300))
    print('lag',lags[o]*bw, 'coincident frac per 5min:', np.round(h1/np.maximum(h2,1),2))
c=coinc(A,B,0.0); h1,_=np.histogram(A[c],bins=np.arange(0,A.max()+300,300)); h2,_=np.histogram(A,bins=np.arange(0,A.max()+300,300))
print('lag 0 coincident frac per 5min:', np.round(h1/np.maximum(h2,1),2))
EOF
python xmatch.py sub-BH243/sub-BH243_ses-20211103_obj-zp74wq.nwb sub-BH243/sub-BH243_ses-20211103_obj-1okdjl.nwb; python xmatch.py sub-BH249/sub-BH249_ses-20211103_obj-1a3enbi.nwb sub-BH249/sub-BH249_ses-20211103_obj-b5y5m6.nwb
```

```
lag 1518.0 xc 0.27619768078133805
lag 1498.0 xc 0.2755907594731822
lag 1538.0 xc 0.27126533061249364
lag 1533.0 xc 0.27019229454945587
lag 1503.0 xc 0.2694311737064226
lag 1518.0 coincident frac per 5min: [0.   0.   0.   0.   0.   0.   0.   0.   0.01 0.   0.01 0.02 0.03 0.03
 0.03 0.02 0.02 0.03 0.04 0.02 0.03 0.03 0.03 0.03 0.02 0.   0.01 0.
 0.01 0.01 0.01 0.   0.   0.01 0.   0.01]
lag 1498.0 coincident frac per 5min: [0.   0.   0.   0.   0.   0.   0.   0.   0.01 0.   0.01 0.03 0.03 0.03
 0.04 0.02 0.02 0.03 0.04 0.02 0.02 0.03 0.02 0.03 0.02 0.01 0.   0.01
 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01]
lag 0 coincident frac per 5min: [0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.   0.01 0.   0.01 0.01 0.01 0.
 0.01 0.01 0.01 0.   0.   0.01 0.   0.01 0.01 0.01 0.01 0.03 0.04 0.02
 0.02 0.02 0.02 0.02 0.01 0.02 0.02 0.  ]
lag 1968.0 xc 0.5323997831381072
lag 1967.0 xc 0.09488686470139421
lag -1875.0 xc 0.05770332100157294
lag 4316.0 xc 0.05318653456229567
lag -2345.0 xc 0.052477364168707144
lag 1968.0 coincident frac per 5min: [0.   0.   0.   0.   0.   0.   0.02 0.04 0.03 0.04 0.03 0.05 0.05 0.06
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > xmatch2.py <<'EOF'
import numpy as np, sys
exec(open('xmatch.py').read().split('A=load')[0])
A=load(sys.argv[1]); B=load(sys.argv[2]); L=float(sys.argv[3])
for off in [0, 0.0003, 0.001, 0.003, 0.01, 0.05, 0.1, 0.5, 2.5]:
    Bs=B+L+off; i=np.clip(np.searchsorted(Bs,A),1,len(Bs)-1); d=np.minimum(abs(Bs[i]-A),abs(Bs[i-1]-A))
    print(off, round((d<0.0002).mean(),4), round((d<0.001).mean(),4))
# fine lag scan around L
best=[]
for l in np.arange(L-3,L+3,0.0005):
    Bs=B+l; i=np.clip(np.searchsorted(Bs,A[::5]),1,len(Bs)-1); d=np.minimum(abs(Bs[i]-A[::5]),abs(Bs[i-1]-A[::5])); best.append(((d<0.0002).mean(),l))
best.sort(reverse=True); print(best[:5])
EOF
python xmatch2.py sub-BH249/sub-BH249_ses-20211103_obj-1a3enbi.nwb sub-BH249/sub-BH249_ses-20211103_obj-b5y5m6.nwb 1968
```

```
0 0.0197 0.0851
0.0003 0.0215 0.0852
0.001 0.0217 0.0834
0.003 0.0215 0.0846
0.01 0.0216 0.0844
0.05 0.0213 0.0842
0.1 0.0209 0.0821
0.5 0.0154 0.0696
2.5 0.0158 0.0652
[(np.float64(0.3278475141758554), np.float64(1967.891500000589)), (np.float64(0.08208530947500711), np.float64(1967.891000000589)), (np.float64(0.07299630455273119), np.float64(1967.8905000005889)), (np.float64(0.071926569817023), np.float64(1967.8875000005883)), (np.float64(0.07139544278041263), np.float64(1967.8920000005892))]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; python - <<'EOF'
import numpy as np, json
sv=json.load(open('survey.json'))
import remfile,h5py,requests
V="0.220927.0404"
assets=requests.get(f"https://api.dandiarchive.org/api/dandisets/000173/versions/{V}/assets/?page_size=200").json()['results']
p=[a for a in assets if a['path']=='sub-BH249/sub-BH249_ses-20211103_obj-1a3enbi.nwb'][0]
meta=requests.get(f"https://api.dandiarchive.org/api/dandisets/000173/versions/{V}/assets/{p['asset_id']}/").json()
s3=[u for u in meta['contentUrl'] if 's3' in u][0]
f=h5py.File(remfile.File(s3),'r'); st=f['units/spike_times'][:200000]
for fs in [20000,24414.0625,25000,30000,32000]:
    x=st*fs; print(fs, np.mean(np.abs(x-np.round(x))<1e-3))
print(st[:10])
EOF
```

```
20000 0.001695
24414.0625 1.0
25000 0.00828
30000 0.001695
32000 0.002225
[ 8.49952768 14.93131264 14.9958656  15.24748288 26.51389952 26.51664384
 26.5846784  26.79558144 27.08619264 27.1552512 ]
Shell cwd was reset to
```

**Agent**

Spike times sit exactly on a 24414.0625 Hz sample grid (a TDT rate), so shared data show as exactly equal sample offsets. Mapping shared segments for every pair of an animal's files.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > shared.py <<'EOF'
import numpy as np, json, remfile, h5py, requests, itertools, collections, time
from scipy.signal import fftconvolve
V="0.220927.0404"; FS=24414.0625
assets=requests.get(f"https://api.dandiarchive.org/api/dandisets/000173/versions/{V}/assets/?page_size=200").json()['results']
sv={r['path']:r for r in json.load(open('survey.json'))}
# one path per distinct recording
uniq={}
for p,r in sorted(sv.items()):
    uniq.setdefault(r['sha'],p)
paths=sorted(uniq.values())
def load(path):
    a=[x for x in assets if x['path']==path][0]
    meta=requests.get(f"https://api.dandiarchive.org/api/dandisets/000173/versions/{V}/assets/{a['asset_id']}/").json()
    s3=[u for u in meta['contentUrl'] if 's3' in u][0]
    f=h5py.File(remfile.File(s3),'r')
    return np.unique(np.round(f['units/spike_times'][:]*FS).astype(np.int64))
def wmap(A,B,W=300,bw=0.01):
    nb=int(B.max()/FS/bw)+2; hb=np.bincount((B/FS/bw).astype(int),minlength=nb).astype(float)
    out=[]
    for t0 in np.arange(0,A.max()/FS,W):
        a=A[(A>=t0*FS)&(A<(t0+W)*FS)]
        if len(a)<100: out.append((t0,np.nan,0)); continue
        ha=np.bincount(((a/FS-t0)/bw).astype(int),minlength=int(W/bw)+1).astype(float)
        xc=fftconvolve(hb,ha[::-1],mode='valid' if len(hb)>=len(ha) else 'full')
        # lag k means B index k aligns with A start
        k=np.argmax(xc); best=(0,None)
        for dk in range(-2,3):
            base=int(((k+dk)*bw-t0)*FS)
            for d in range(-int(bw*FS)-2,int(bw*FS)+3,1):
                pass
            # exact: candidate integer lags from differences of a sample
            break
        # exact refinement: differences between a subset of a and B spikes near the coarse lag
        lag0=(k*bw-t0)*FS
        sub=a[::max(1,len(a)//300)]
        diffs=[]
        for s in sub:
            lo=np.searchsorted(B,s+lag0-2*bw*FS); hi=np.searchsorted(B,s+lag0+2*bw*FS)
            diffs.append(B[lo:hi]-s)
        diffs=np.concatenate(diffs) if diffs else np.array([0])
        lag=collections.Counter(diffs.tolist()).most_common(1)[0][0] if len(diffs) else 0
        frac=np.isin(a+lag,B).mean()
        out.append((t0,lag/FS,frac))
    return out
if __name__=='__main__':
    by=collections.defaultdict(list)
    for p in paths: by[p.split('/')[0]].append(p)
    res={}
    data={}
    for sub,ps in by.items():
        for p in ps: data[p]=load(p)
        for a,b in itertools.permutations(ps,2):
            m=wmap(data[a],data[b]); res[f"{a}|{b}"]=m
            fr=[x[2] for x in m]
            print(sv[a]['ident'],'->',sv[b]['ident'],' '.join(f"{x:.2f}" for x in fr), flush=True)
            print('   lags', ' '.join(f"{x[1]:.1f}" if x[2]>0.2 else '-' for x in m), flush=True)
        for p in ps: data.pop(p)
    json.dump(res,open('shared.json','w'))
EOF
time python shared.py 2>&1 | tee shared.txt | head -40
```

```
BH243_100sham -> BH243_50sham 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.03 0.08 0.04 0.07 0.07 0.07 0.08 0.09 0.09 0.06 0.07 0.09
   lags - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
BH243_50sham -> BH243_100sham 0.00 0.00 0.00 0.00 0.01 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.01 0.00 0.00 0.00 0.00 0.00 0.00 0.04 0.08 0.07 0.07 0.07 0.08 0.08 0.09 0.09 0.09 0.07 0.00 0.00 0.00 0.00 0.00 0.00
   lags - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
BH245_50sham -> BH245_100sham 0.01 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.01 0.01 0.14 0.26 0.24 0.26 0.29 0.31 0.29 0.31 0.27 0.30 0.28 0.27 0.27 0.26 0.27 0.25 0.27 0.28 0.00
   lags - - - - - - - - - - - - - - - - - - - 115.6 115.6 115.6 115.6 115.6 115.6 115.6 115.6 115.6 115.6 115.6 115.6 115.6 115.6 115.6 115.6 115.6 -
BH245_100sham -> BH245_50sham 0.00 0.00 0.00 0.00 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.00 0.01 0.01 0.00 0.00 0.01 0.25 0.24 0.25 0.27 0.28 0.30 0.29 0.28 0.28 0.28 0.28 0.18 0.27 0.26 0.24 0.25 0.27 0.01
   lags - - - - - - - - - - - - - - - - - - - -115.6 -115.6 -115.6 -115.6 -115.6 -115.6 -115.6 -115.6 -115.6 -115.6 -115.6 - -115.6 -115.6 -115.6 -115.6 -115.6 -
BH246_50sham -> BH246_100sham 0.01 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.01 0.00 0.01 0.31 0.33 0.34 0.32 0.33 0.31 0.31 0.29 0.26 0.33 0.33 0.31 0.31 0.28 0.27 0.28 0.28 0.29 0.22 0.28 0.02
   lags - - - - - - - - - - - - - - - - - - 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 43.9 -
BH246_100sham -> BH246_50sham 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.01 0.00 0.00 0.01 0.00 0.00 0.00 0.00 0.00 0.01 0.18 0.22 0.22 0.23 0.23 0.21 0.21 0.19 0.16 0.21 0.22 0.21 0.20 0.18 0.12 0.17 0.17 0.18 0.13 0.16 0.01
   lags - - - - - - - - - - - - - - - - - - - -43.9 -43.9 -43.9 -43.9 -43.9 -43.9 
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > blocks.py <<'EOF'
import numpy as np, json, collections
from shared import load, paths, sv, FS
sh=json.load(open('shared.json'))
def blocks(A, W=30.0, P=5.0, bw=0.01):
    t=A/FS; T=t.max(); rows=[]
    for t0 in np.arange(0,T,W):
        s=t[(t>=t0)&(t<t0+W)]
        h=np.bincount(((s%P)/bw).astype(int),minlength=int(P/bw))[:int(P/bw)].astype(float)
        hs=np.convolve(np.r_[h,h[:4]],np.ones(5)/5,'valid')[:len(h)]
        k=np.argmax(hs); z=(hs[k]-hs.mean())/(hs.std()+1e-9)
        rows.append((t0,k*bw,z,len(s)/W))
    return rows
out={}
for p in paths:
    A=load(p); rows=blocks(A)
    # shared region
    fr=[]
    for k,v in sh.items():
        a,b=k.split('|')
        if a==p: fr.append([x[2] for x in v])
    shared=np.max(np.array(fr),axis=0)>0.05 if fr else np.zeros(int(np.ceil(A.max()/FS/300)),bool)
    # segment into blocks of constant phase
    segs=[]; cur=None
    for t0,ph,z,r in rows:
        if z<4: continue
        if cur and (abs(((ph-cur['ph']+2.5)%5)-2.5)<=0.06) and t0-cur['end']<=90:
            cur['end']=t0+30; cur['n']+=1
        else:
            if cur: segs.append(cur)
            cur=dict(start=t0,end=t0+30,ph=ph,n=1)
    segs.append(cur)
    segs=[s for s in segs if s['n']>=3]
    shs=[i*5 for i,x in enumerate(shared) if x]
    out[p]=dict(segs=segs,shared=(min(shs),max(shs)+5) if shs else None, T=A.max()/FS)
    print(sv[p]['ident'].ljust(15), f"T={A.max()/FS/60:6.1f}", 'shared', out[p]['shared'], ' | '.join(f"{s['start']/60:.1f}-{s['end']/60:.1f}@{s['ph']:.2f}" for s in segs), flush=True)
json.dump(out,open('blocks.json','w'),indent=1)
EOF
time python blocks.py 2>&1 | tee blocks.txt
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/blocks.py", line 3, in <module>
    sh=json.load(open('shared.json'))
                 ~~~~^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'shared.json'

real	0m0.994s
user	0m1.359s
sys	0m0.098s
Shell cwd was reset to
```

**Agent**

The earlier run was cut short by `head`. Re-running the full mapping.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; time python shared.py > shared.txt 2>&1; tail -5 shared.txt; ls -la shared.json
```

```
real	5m56.969s
user	4m46.381s
sys	0m4.414s
   lags - - - - - - - - - - - - - - - - - - - -6.4 -6.4 -6.4 -6.4 - - - - - - - -6.4 - - -
BH301_100sham -> BH301_50sham 0.00 0.00 0.00 0.00 0.00 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.13 0.22 0.21 0.22 0.21 0.21 0.21 0.21 0.21 0.21 0.17 0.21 0.21 0.01 0.01
   lags - - - - - - - - - - - - - - - - - - - -43.5 -43.5 -43.5 -43.5 -43.5 -43.5 -43.5 -43.5 -43.5 - -43.5 -43.5 - -
BH301_50sham -> BH301_100sham 0.02 0.02 0.03 0.02 0.02 0.02 0.02 0.02 0.02 0.02 0.03 0.02 0.03 0.02 0.02 0.02 0.02 0.02 0.23 0.29 0.22 0.29 0.23 0.29 0.28 0.29 0.29 0.28 0.28 0.27 0.27 0.27
   lags - - - - - - - - - - - - - - - - - - 43.5 43.5 43.5 43.5 43.5 43.5 43.5 43.5 43.5 43.5 43.5 43.5 43.5 43.5
-rw-r--r-- 1 runner runner 106111 Dec 10 02:27 shared.json
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; date -u; time python blocks.py > blocks.txt 2>&1; cat blocks.txt
```

```
Thu Dec 10 02:27:30 UTC 2026

real	0m47.331s
user	0m5.910s
sys	0m0.343s
BH243_100sham   T= 177.4 shared (125, 180) 2.0-3.5@3.02 | 43.0-44.5@3.28 | 66.0-67.5@3.03 | 73.0-75.0@3.37 | 76.5-79.5@3.14 | 87.0-89.0@3.35 | 92.5-94.0@3.10 | 102.0-103.5@3.10 | 111.0-112.5@3.13 | 114.0-115.5@3.10 | 122.5-129.0@2.87 | 130.0-132.0@2.92 | 133.0-134.5@2.92 | 134.5-136.0@2.86 | 136.5-141.0@2.86 | 145.0-151.5@2.85 | 153.0-159.5@1.72 | 159.5-164.5@1.78 | 167.0-172.0@1.79 | 172.5-175.5@1.75
BH243_50sham    T= 177.4 shared (100, 150) 0.0-2.0@2.45 | 5.5-7.5@2.45 | 8.0-11.5@2.41 | 11.5-13.0@2.50 | 21.0-23.0@2.42 | 24.0-27.5@2.42 | 30.5-43.5@4.95 | 45.0-47.0@0.03 | 48.0-50.0@0.02 | 52.5-62.0@4.95 | 62.0-70.0@0.04 | 70.5-72.5@0.05 | 72.5-74.0@4.98 | 75.0-81.0@0.00 | 82.5-84.5@4.97 | 84.5-86.0@0.06 | 86.0-97.5@4.99 | 97.5-99.0@4.01 | 99.0-100.5@4.08 | 102.0-106.5@4.07 | 106.5-108.0@4.01 | 109.0-110.5@4.02 | 111.0-115.0@4.02 | 116.0-117.5@4.01 | 118.0-120.0@4.03 | 120.5-124.5@4.01 | 125.0-127.5@4.02 | 127.5-131.0@2.88 | 131.5-134.0@2.88 | 136.0-139.0@2.90 | 140.0-141.5@2.89 | 143.0-146.5@2.91 | 147.0-148.5@2.90 | 149.0-150.5@2.91 | 158.0-163.5@2.89 | 163.5-165.0@2.95 | 174.0-177.5@2.90
BH245_50sham    T= 183.0 shared (90, 180) 0.5-2.0@2.68 | 23.5-25.5@2.48 | 74.5-77.0@2.39 | 106.0-107.5@3.56 | 110.0-111.5@3.56 | 118.0-120.5@3.56 | 122.5-125.0@2.56 | 127.0-128.5@2.60 | 139.5-143.0@2.60 | 148.5-150.0@2.59 | 153.0-155.0@2.62 | 158.5-161.5@2.60 | 165.0-167.0@2.60 | 170.0-172.0@2.59
BH245_100sham   T= 185.0 shared (95, 180) 61.0-62.5@0.12 | 89.0-90.5@4.99 | 98.0-99.5@4.18 | 103.5-105.0@4.15 | 120.0-123.0@4.15 | 124.5-126.0@3.15 | 141.5-145.0@3.18 | 150.5-152.0@3.18 | 153.0-156.0@3.22 | 162.0-163.5@3.25 | 167.0-170.5@3.20 | 170.5-172.0@3.26 | 172.0-174.5@3.18 | 175.5-177.5@3.17 | 177.5-179.5@3.25
BH246_50sham    T= 190.6 shared (90, 190) 2.0-3.5@0.15 | 26.0-28.0@0.16 | 49.5-51.5@4.47 | 56.0-58.0@4.30 | 75.5-77.0@4.52 | 78.0-79.5@4.50 | 109.0-110.5@0.08 | 123.5-132.0@0.65 | 138.0-141.0@0.66 | 147.5
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > pscan.py <<'EOF'
import numpy as np, sys
from shared import load, paths, sv, FS
for p in [x for x in paths if any(k in sv[x]['ident'] for k in sys.argv[1:])]:
    t=load(p)/FS
    for (a,b) in [(300,1500),(2400,3600),(6000,7000)]:
        s=t[(t>a)&(t<b)]; best=[]
        for P in np.arange(4.90,5.10,0.0005):
            h=np.bincount(((s%P)/0.01).astype(int))[:int(P/0.01)].astype(float)
            best.append(((h.max()-h.mean())/h.std(),P))
        best.sort(reverse=True); print(sv[p]['ident'],a,b,[(round(z,1),round(P,4)) for z,P in best[:3]], len(s))
EOF
python pscan.py BH250 BH268 BH264 BH265
```

```
BH250_100sham 300 1500 [(np.float64(10.6), np.float64(5.0)), (np.float64(6.7), np.float64(5.0015)), (np.float64(6.6), np.float64(4.9205))] 20440
BH250_100sham 2400 3600 [(np.float64(17.1), np.float64(5.0)), (np.float64(5.1), np.float64(5.0795)), (np.float64(5.0), np.float64(5.0085))] 32737
BH250_100sham 6000 7000 [(np.float64(14.2), np.float64(5.0)), (np.float64(5.8), np.float64(5.0005)), (np.float64(5.7), np.float64(5.037))] 32511
BH250_125sham 300 1500 [(np.float64(15.5), np.float64(5.0)), (np.float64(5.8), np.float64(5.0005)), (np.float64(5.6), np.float64(5.0125))] 52224
BH250_125sham 2400 3600 [(np.float64(15.4), np.float64(5.0)), (np.float64(6.7), np.float64(4.9035)), (np.float64(6.3), np.float64(5.0255))] 25286
BH250_125sham 6000 7000 [(np.float64(11.2), np.float64(5.0)), (np.float64(5.1), np.float64(4.9055)), (np.float64(5.0), np.float64(5.0345))] 58391
BH250_50sham 300 1500 [(np.float64(10.8), np.float64(5.0)), (np.float64(5.3), np.float64(5.0115)), (np.float64(5.1), np.float64(5.011))] 22451
BH250_50sham 2400 3600 [(np.float64(16.5), np.float64(5.0)), (np.float64(5.5), np.float64(5.0105)), (np.float64(5.1), np.float64(4.9485))] 22786
BH250_50sham 6000 7000 [(np.float64(10.7), np.float64(5.0)), (np.float64(5.2), np.float64(5.023)), (np.float64(5.0), np.float64(4.914))] 24605
BH264_75sham 300 1500 [(np.float64(5.5), np.float64(5.0)), (np.float64(5.4), np.float64(5.0005)), (np.float64(5.3), np.float64(4.9815))] 41463
BH264_75sham 2400 3600 [(np.float64(6.0), np.float64(5.0875)), (np.float64(5.4), np.float64(5.066)), (np.float64(5.4), np.float64(4.904))] 60077
BH264_75sham 6000 7000 [(np.float64(5.5), np.float64(5.0515)), (np.float64(4.9), np.float64(4.9285)), (np.float64(4.9), np.float64(4.987))] 65093
BH264_125sham 300 1500 [(np.float64(13.1), np.float64(5.0)), (np.float64(5.6), np.float64(4.939)), (np.float64(5.3), np.float64(4.999))] 31066
BH264_125sham 2400 3600 [(np.float64(5.1), np.float64(4.9995)), (np.float64(5.0), np.float64(5.0)), (np.float64(4.9), n
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd  sed -n 1,200p tools/entry.py | grep -n "def \|python\|requirements" | head -40; cat entries/calvigioni-2023/requirements.in; ls entries/calvigioni-2023
```

```
Thu Dec 10 02:29:36 UTC 2026
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
10:`lock` compiles the entry's requirements.in (direct dependencies only) into
11:requirements.lock.txt with every version pinned.
19:- the lock file is present and newer requirements are not left unlocked;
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
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 175,420p tools/entry.py
```

```
def code_of(notebook_path: Path) -> str:
    nb = nbformat.read(notebook_path, as_version=4)
    return "\n".join(c.source for c in nb.cells if c.cell_type == "code")


# --- check --------------------------------------------------------------------

def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "_derivation_checks" -A45 tools/entry.py | sed -n 1,80p | grep -v "^--$" | head -90
```

```
249:        _derivation_checks(report, rel / name, code)
250-    for name in helpers:
251-        if (entry_dir / name).is_file():
252:            _derivation_checks(report, rel / name, (entry_dir / name).read_text())
253-
254-    # Claims and attempts that go with this entry.
255-    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
256-    for path in claims_paths():
257-        data = validate(report, path, "claims") or {}
258-        ids = {c["id"] for c in data.get("claims", [])}
259-        claims_by_target[claims_target(data)] = ids
260-        claims_checked[claims_target(data)] = max((str(c.get("date") or "") for c in data.get("checks") or []),
261-                                                  default="")
262-        kinds_by_target[claims_target(data)] = {
263-            c["id"]: c.get("data", "dataset") for c in data.get("claims", [])}
264-        labels_used[claims_target(data)] = any(
265-            c.get("data") == "with_labels" for c in data.get("claims", []))
266-        for c in data.get("claims", []):
267-            for other in c.get("depends_on", []):
268-                if other not in ids:
[... 59 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/ramachandran-2022/tfus.py",
 "content": "\"\"\"Loading and measures for Ramachandran, Niu, Yu & He (2022) on dandiset 000173.\n\nThe dandiset holds, per NWB file, only a units table of spike times. It has no stimulus\ntimes, no ultrasound times, no electrode positions and no condition labels other than the\nfile's identifier (\"BH249_100sham\"). This module recovers what the analysis needs from the\nspike times themselves, and says so at each step:\n\n- Copies. Each recording is deposited two or three times under different asset paths\n  (identical spike times). `distinct_recordings` keeps one asset per recording.\n- Session layout. Each file holds the file's own ultrasound session followed by the\n  animal's sham session, which is also held, sorted separately, in the animal's other\n  files (`shared_region`). Within a session the 30 min before and the 60 min after\n  ultrasound were recorded as separate blocks and joined, so the peripheral stimulus\n  train (one pulse every 5 s, Methods, Setup and Experimental Design) changes phase where\n  they join (`phase_change_points`). That join is taken as the end of ultrasound.\n- Stimulus times. The EMG artifact times the paper used (Methods, Setup and Experimental\n  Design: \"the artifact from the electrical stimulus onset was recorded and detected\") are\n  not in the dandiset. Within each block the stimulus is taken as strictly periodic, as the\n  paper reports (\"observed exactly 5 seconds apart\"), and its phase is set at the onset of\n  the population response (`stimulus_times`). This is an assumption; a shift of the\n  stimulus time by a few ms moves only a few ms of baseline-subtracted activity in or out\n  of the 0.5 s windows.\n\nParameters and where they come from:\n- 120 trials (10 min) before and after ultrasound: Methods, Electrophysiological\n  Preprocessing and Analysis, paragraph 1 (claims file header, Windows).\n- 0.5 s baseline before and 0.5 s response after each stimulus: same paragraph.\n- STTC with delta t = 50 ms on continuous spike trains: Methods, paragraph 2 (Cutts &\n  Eglen 2014, equation 1).\n- Analysis windows of 60 s for the phase track, the 10 min either side of a candidate join,\n  the 2 ms bins of the response onset and the 0.05 s phase step: standard choices of this\n  module for locating blocks, not from the paper; the notebook prints the located\n  boundaries and their distance from the nominal 30 min.\n\"\"\"\n\nfrom __future__ import annotations\n\nimport hashlib\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport remfile\nimport requests\nfrom scipy.signal import fftconvolve\n\nDANDISET = \"000173\"\nVERSION = \"0.220927.0404\"\nAPI = \"https://api.dandiarchive.org/api\"\nFS = 24414.0625          # the spike times are whole samples at this rate (checked in the notebook)\nPERIOD = 5.0             # peripheral stimulation every 5 s (Methods, Setup and Experimental Design)\nTRIALS = 120             # 120 trials = 10 min before and after ultrasound (Methods, paragraph 1)\nWIN = 0.5                # 0.5 s baseline and response windows (Methods, paragraph 1)\nDT_STTC = 0.05           # STTC delta t (Methods, paragraph 2)\n\n\n# --- the archive -----------------------------------------------------------------\n\ndef list_assets() -> list[dict]:\n    url = f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=400\"\n    out = []\n    while url:\n        page = requests.get(url, timeout=60).json()\n        out += page[\"results\"]\n        url = page.get(\"next\")\n    return out\n\n\ndef _s3_url(asset_id: str) -> str:\n    meta = requests.get(f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/{asset_id}/\", timeout=60).json()\n    return [u for u in meta[\"contentUrl\"] if \"s3\" in u][0]\n\n\ndef read_file(asset: dict) -> dict:\n    \"\"\"Stream one NWB file and return its identifier, start time, subject and spike times.\"\"\"\n    with h5py.File(remfile.File(_s3_url(asset[\"asset_id\"])), \"r\") as f:\n        st = f[\"units/spike_times\"][:]\n        idx = f[\"units/spike_times_index\"][:]\n        rec = dict(\n            path=asset[\"path\"], asset_id=asset[\"asset_id\"],\n            identifier=f[\"identifier\"][()].decode(),\n            start=f[\"session_start_time\"][()].decode(),\n            subject=f[\"general/subject/subject_id\"][()].decode(),\n            unit_columns=sorted(f[\"units\"].keys()),\n            groups={k: sorted(f[k].keys()) for k in (\"acquisition\", \"processing\", \"intervals\", \"stimulus/presentation\")\n                    if k in f},\n            has_electrodes=\"extracellular_ephys\" in f[\"general\"] and \"electrodes\" in f[\"general/extracellular_ephys\"],\n        )\n    rec[\"units\"] = [np.asarray(u) for u in np.split(st, idx[:-1])]\n    rec[\"digest\"] = hashlib.md5(st.tobytes()).hexdigest()\n    return rec\n\n\ndef read_all(assets: list[dict], workers: int = 8) -> list[dict]:\n    with ThreadPoolExecutor(workers) as ex:\n        return list(ex.map(read_file, assets))\n\n\ndef distinct_recordings(files: list[dict]) -> tuple[list[dict], dict]:\n    \"\"\"One file per distinct set of spike times (the first asset path in sorted order); and the copies of each.\"\"\"\n    copies: dict[str, list[str]] = {}\n    for f in sorted(files, key=lambda r: r[\"path\"]):\n        copies.setdefault(f[\"digest\"], []).append(f[\"path\"])\n    keep = {paths[0] for paths in copies.values()}\n    return [f for f in sorted(files, key=lambda r: r[\"path\"]) if f[\"path\"] in keep], copies\n\n\ndef condition_of(identifier: str) -> str:\n    \"\"\"'BH249_100sham' -> '100' (the SRF of the file's ultrasound session, in Hz).\"\"\"\n    return identifier.split(\"_\")[1].replace(\"sham\", \"\")\n\n\n# --- shared recordings between an animal's files -----------------------------------\n\ndef _samples(rec: dict) -> np.ndarray:\n    return np.unique(np.round(np.concatenate(rec[\"units\"]) * FS).astype(np.int64))\n\n\ndef shared_region(a: dict, b: dict, bw: float = 0.01, minute: float = 60.0) -> dict:\n    \"\"\"Find the offset at which file b holds the same spikes as file a, and where in a.\n\n    The population trains are cross-correlated in 10 ms bins; the best lag is refined to the\n    exact sample by counting spikes of a that fall on a spike of b. Returns the lag (s), the\n    fraction of a's spikes per minute that coincide exactly with b's at that lag, and the\n    same fraction at a lag 1 s away (chance).\n    \"\"\"\n    A, B = _samples(a), _samples(b)\n    ha = np.bincount((A / FS / bw).astype(int)).astype(float)\n    hb = np.bincount((B / FS / bw).astype(int)).astype(float)\n    xc = fftconvolve(hb, ha[::-1], mode=\"full\")\n    lag_bins = np.argmax(xc) - (len(ha) - 1)\n    sub = A[:: max(1, len(A) // 20000)]\n    best, best_n = 0, -1\n    for d in range(int((lag_bins - 1) * bw * FS), int((lag_bins + 1) * bw * FS) + 1):\n        n = np.count_nonzero(np.isin(sub + d, B))\n        if n > best_n:\n            best, best_n = d, n\n    hit = np.isin(A + best, B)\n    chance = np.isin(A + best + int(FS), B)\n    edges = np.arange(0, A.max() / FS + minute, minute)\n    tot = np.histogram(A / FS, edges)[0]\n    frac = np.histogram(A[hit] / FS, edges)[0] / np.maximum(tot, 1)\n    frac_chance = np.histogram(A[chance] / FS, edges)[0] / np.maximum(tot, 1)\n    return dict(lag=best / FS, edges=edges, frac=frac, chance=frac_chance, overall=hit.mean(),\n                overall_chance=chance.mean())\n\n\n# --- stimulus phase and session layout --------------------------------------------\n\ndef fold(t: np.ndarray, t0: float, t1: float, bw: float = 0.01, period: float = PERIOD) -> np.ndarray:\n    s = t[(t >= t0) & (t < t1)]\n    n = int(round(period / bw))\n    return np.bincount(((s % period) / bw).astype(int) % n, minlength=n).astype(float)\n\n\ndef phase_of(t: np.ndarray, t0: float, t1: float, bw: float = 0.01) -> tuple[float, float]:\n    \"\"\"Phase (s, modulo 5 s) of the peak of the folded population response, and its z-score.\"\"\"\n    h = fold(t, t0, t1, bw)\n    hs = np.convolve(np.r_[h[-2:], h, h[:2]], np.ones(5) / 5, \"valid\")\n    k = int(np.argmax(hs))\n    return k * bw, (hs[k] - hs.mean()) / (hs.std() + 1e-12)\n\n\ndef _circ(d: float) -> float:\n    return abs((d + PERIOD / 2) % PERIOD - PERIOD / 2)\n\n\ndef phase_change_points(t: np.ndarray, side: float = 600.0, step: float = 30.0, zmin: float = 4.0,\n                        jump: float = 0.05) -> list[dict]:\n    \"\"\"Times where the stimulus phase in the 10 min before differs from that in the 10 min after.\n\n    A candidate every 30 s; a join is a local maximum of the phase difference, above 0.05 s,\n    with the response locked on both sides (z of the folded response >= 4). Each is refined to\n    the 5 s cycle by the cycle at which responses at the new phase overtake those at the old\n    one (a cumulative sum).\n    \"\"\"\n    T = t.max()\n    cands = []\n    for c in np.arange(side, T - 60, step):\n        p0, z0 = phase_of(t, max(0, c - side), c)\n        p1, z1 = phase_of(t, c, min(T, c + side))\n        d = _circ(p1 - p0) if (z0 >= zmin and z1 >= zmin) else 0.0\n        cands.append((c, d, p0, p1, z0, z1))\n    out = []\n    i = 0\n    while i < len(cands):\n        if cands[i][1] > jump:\n            j = i\n            while j + 1 < len(cands) and cands[j + 1][1] > jump:\n                j += 1\n            k = max(range(i, j + 1), key=lambda m: cands[m][1])\n            c, d, p0, p1, z0, z1 = cands[k]\n            out.append(dict(t=_refine(t, c, p0, p1), phase_before=p0, phase_after=p1, z_before=z0, z_after=z1))\n            i = j + 1\n        else:\n            i += 1\n    return out\n\n\ndef _refine(t: np.ndarray, c: float, p0: float, p1: float, span: float = 300.0, w: float = 0.05) -> float:\n    \"\"\"The cycle where the stimulus train moves from phase p0 to p1, within +-5 min of c.\"\"\"\n    starts = np.arange(c - span, c + span, PERIOD)\n    starts = starts - (starts % PERIOD)\n    d = []\n    for s in starts:\n        n0 = np.count_nonzero((t >= s + p0 - w) & (t < s + p0 + w))\n        n1 = np.count_nonzero((t >= s + p1 - w) & (t < s + p1 + w))\n        d.append(n1 - n0)\n    cs = np.cumsum(np.asarray(d) - np.mean(d))\n    k = int(np.argmin(cs))\n    return float(starts[min(k + 1, len(starts) - 1)])\n\n\ndef stimulus_times(t: np.ndarray, t0: float, t1: float, bw: float = 0.002) -> tuple[np.ndarray, dict]:\n    \"\"\"Stimulus times in [t0, t1): strictly periodic (period fitted to 5 s +- 0.2 ms), phase at the\n    half-maximum rise of the folded population response, less 5 ms (an assumption, module docstring).\"\"\"\n    best = None\n    for P in np.arange(PERIOD - 0.0002, PERIOD + 0.00021, 0.00001):\n        h = fold(t - t0, 0, t1 - t0, 0.01, P)\n        z = (h.max() - h.mean()) / (h.std() + 1e-12)\n        if best is None or z > best[0]:\n            best = (z, P)\n    z, P = best\n    h = fold(t - t0, 0, t1 - t0, bw, P)\n    hs = np.convolve(np.r_[h[-2:], h, h[:2]], np.ones(5) / 5, \"valid\")\n    k = int(np.argmax(hs))\n    base = np.median(hs)\n    half = base + 0.5 * (hs[k] - base)\n    j = k\n    while j > k - int(0.1 / bw) and hs[j % len(hs)] > half:\n        j -= 1\n    onset = ((j + 1) * bw - 0.005) % P\n    first = t0 + onset\n    times = np.arange(first, t1, P)\n    return times, dict(period=P, z=z, onset=onset)\n\n\n# --- measures --------------------------------------------------------------------------\n\ndef elicited(unit: np.ndarray, stims: np.ndarray) -> float:\n    \"\"\"Average elicited spikes per trial: the PSTH divided by the number of trials, less its\n    baseline (the mean of the bins in the 0.5 s before), summed over the 0.5 s after. This equals\n    (spikes in the 0.5 s after - spikes in the 0.5 s before) / trials, whatever the bin width\n    (Methods, paragraph 1; claims file header, Elicited spikes).\"\"\"\n    if len(stims) == 0:\n        return np.nan\n    after = np.searchsorted(unit, stims + WIN) - np.searchsorted(unit, stims)\n    before = np.searchsorted(unit, stims) - np.searchsorted(unit, stims - WIN)\n    return float((after.sum() - before.sum()) / len(stims))\n\n\ndef psth(unit: np.ndarray, stims: np.ndarray, bw: float) -> np.ndarray:\n    \"\"\"Spikes per trial per bin from -0.5 s to +0.5 s around each stimulus.\"\"\"\n    edges = np.arange(-WIN, WIN + bw / 2, bw)\n    d = []\n    for s in stims:\n        lo, hi = np.searchsorted(unit, s - WIN), np.searchsorted(unit, s + WIN)\n        d.append(unit[lo:hi] - s)\n    d = np.concatenate(d) if d else np.array([])\n    return np.histogram(d, edges)[0] / max(len(stims), 1)\n\n\ndef _tiled(train: np.ndarray, t0: float, t1: float, dt: float) -> float:\n    \"\"\"Fraction of [t0, t1) within dt of a spike of the train.\"\"\"\n    if len(train) == 0:\n        return 0.0\n    lo = np.clip(train - dt, t0, t1)\n    hi = np.clip(train + dt, t0, t1)\n    # merge overlapping intervals (train sorted)\n    total, cur_lo, cur_hi = 0.0, lo[0], hi[0]\n    for a, b in zip(lo[1:], hi[1:]):\n        if a > cur_hi:\n            total += cur_hi - cur_lo\n            cur_lo, cur_hi = a, b\n        else:\n            cur_hi = max(cur_hi, b)\n    total += cur_hi - cur_lo\n    return total / (t1 - t0)\n\n\ndef _prop_near(a: np.ndarray, b: np.ndarray, dt: float) -> float:\n    \"\"\"Fraction of spikes of a within dt of a spike of b.\"\"\"\n    if len(a) == 0 or len(b) == 0:\n        return 0.0\n    i = np.clip(np.searchsorted(b, a), 1, len(b) - 1)\n    d = np.minimum(np.abs(b[i] - a), np.abs(b[i - 1] - a))\n    return float(np.mean(d <= dt))\n\n\ndef sttc_matrix(units: list[np.ndarray], t0: float, t1: float, dt: float = DT_STTC) -> np.ndarray:\n    \"\"\"STTC (Cutts & Eglen 2014, equation 1) of every pair of units on [t0, t1); NaN where a unit\n    has no spike in the window (the coefficient is undefined).\"\"\"\n    trains = [u[(u >= t0) & (u < t1)] for u in units]\n    T = [_tiled(x, t0, t1, dt) for x in trains]\n    n = len(units)\n    m = np.full((n, n), np.nan)\n    for i in range(n):\n        for j in range(i + 1, n):\n            a, b = trains[i], trains[j]\n            if len(a) == 0 or len(b) == 0:\n                continue\n            pa, pb = _prop_near(a, b, dt), _prop_near(b, a, dt)\n            ta, tb = T[i], T[j]\n            m[i, j] = m[j, i] = 0.5 * ((pa - tb) / (1 - pa * tb) + (pb - ta) / (1 - pb * ta))\n    return m\n"
}
```

```
File created successfully at: entries/ramachandran-2022/tfus.py (file state is current in your context — no need to Read it back)
```

**Agent**

Now the session layout function, then a test across all files.

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; cat >> tfus.py <<'EOF'


def shared_start(rec: dict, siblings: list[dict], thresh: float = 0.05, run: int = 10) -> tuple[float | None, list]:
    """Start (s) of the part of rec that another file of the same animal also holds: the first
    minute from which, for 10 minutes, more than 5% of rec's spikes fall exactly on a spike of a
    sibling (chance is near 1%). None when no sibling shares spikes."""
    starts, maps = [], []
    for sib in siblings:
        m = shared_region(rec, sib)
        maps.append((sib["identifier"], m))
        ok = m["frac"] > thresh
        for i in range(len(ok) - run + 1):
            if ok[i:i + run].mean() >= 0.8:
                starts.append(m["edges"][i])
                break
    return (min(starts) if starts else None), maps


def session_layout(rec: dict, sham_start: float | None, nominal: float = 1800.0, tol: float = 900.0) -> dict:
    """Ultrasound and sham sessions of one file and the end of ultrasound in each.

    The file's own (ultrasound) session runs from 0 to the start of the shared sham session.
    In each session the end of ultrasound is the phase join nearest to 30 min after the session's
    start (Methods: 30 min of stimulation, then ultrasound, then 60 min), within +-15 min; a
    session without such a join is left without one.
    """
    t = np.sort(np.concatenate(rec["units"]))
    T = float(t.max())
    cps = phase_change_points(t)
    sessions = {"us": (0.0, sham_start if sham_start is not None else T)}
    if sham_start is not None:
        sessions["sham"] = (sham_start, T)
    out = {"T": T, "change_points": cps, "sessions": {}}
    for name, (s0, s1) in sessions.items():
        near = [c for c in cps if abs(c["t"] - (s0 + nominal)) <= tol and s0 < c["t"] < s1]
        off = min(near, key=lambda c: abs(c["t"] - (s0 + nominal))) if near else None
        out["sessions"][name] = dict(start=s0, end=s1, offset=None if off is None else off["t"], join=off)
    return out


def session_trials(t: np.ndarray, s0: float, s1: float, offset: float, cps: list[dict]) -> dict:
    """Stimulus trains of the block before and the block after the end of ultrasound."""
    later = [c["t"] for c in cps if offset + 60 < c["t"] < s1]
    earlier = [c["t"] for c in cps if s0 < c["t"] < offset - 60]
    pre0 = max([s0] + earlier)
    post1 = min([s1] + later)
    pre, pre_info = stimulus_times(t, pre0, offset)
    post, post_info = stimulus_times(t, offset, post1)
    return dict(pre=pre, post=post, pre_info=pre_info, post_info=post_info, pre_block=(pre0, offset),
                post_block=(offset, post1))
EOF
cd $TMPDIR; . venv/bin/activate; cat > lay.py <<'EOF'
import sys, time, collections, pickle, numpy as np
sys.path.insert(0,'entries/ramachandran-2022')
import tfus
t0=time.time()
assets=tfus.list_assets(); files=tfus.read_all(assets)
recs,copies=tfus.distinct_recordings(files)
print(len(files),len(recs),time.time()-t0)
pickle.dump((files,recs,copies),open('recs.pkl','wb'))
by=collections.defaultdict(list)
for r in recs: by[r['subject']].append(r)
lay={}
for r in recs:
    sibs=[x for x in by[r['subject']] if x is not r]
    S,maps=tfus.shared_start(r,sibs)
    L=tfus.session_layout(r,S); lay[r['path']]=(S,L)
    us,sh=L['sessions']['us'],L['sessions'].get('sham')
    f=lambda v: '-' if v is None else f"{v/60:.1f}"
    print(r['identifier'].ljust(14), f"T {L['T']/60:.0f}", 'S',f(S), 'US off',f(us['offset']), 'sham off', f(sh['offset']) if sh else 'NA', 'cps',[round(c['t']/60,1) for c in L['change_points']], flush=True)
pickle.dump(lay,open('lay.pkl','wb'))
print(time.time()-t0)
EOF
time python lay.py
```

```
118 59 69.9169647693634
BH243_100sham  T 177 S 121.0 US off 31.8 sham off 153.0 cps [31.8, 33.0, 31.8, 122.7, 153.0, 176.1]
BH243_50sham   T 177 S 95.0 US off 23.0 sham off 123.8 cps [23.0, 97.3, 123.8]
BH245_50sham   T 183 S 90.0 US off 33.3 sham off 122.3 cps [26.1, 33.3, 33.3, 92.5, 122.3, 177.8]
BH245_100sham  T 185 S 92.0 US off 33.4 sham off 124.2 cps [7.8, 14.9, 24.8, 33.4, 34.4, 93.8, 124.2, 179.8, 179.8]
BH246_50sham   T 191 S 88.0 US off 30.0 sham off 113.9 cps [30.0, 74.9, 81.8, 113.9]
BH246_100sham  T 191 S 89.0 US off 30.5 sham off 113.9 cps [7.0, 15.9, 30.5, 84.9, 113.9]
BH247_50sham   T 195 S 99.0 US off - sham off - cps [100.5]
BH247_100sham  T 229 S 100.0 US off 30.5 sham off - cps [30.5, 102.0]
BH248_100sham  T 193 S 88.0 US off 34.2 sham off 115.5 cps [8.1, 34.2, 48.8, 63.0, 77.8, 87.8, 100.6, 115.5, 120.9, 121.1, 134.5, 192.9]
BH248_50sham   T 150 S 90.0 US off 31.3 sham off 123.1 cps [11.9, 12.7, 17.0, 31.3, 31.8, 39.3, 42.8, 46.2, 46.2, 65.2, 69.2, 73.5, 74.2, 77.3, 92.6, 102.8, 112.7, 123.1, 131.5, 143.2, 145.2]
BH249_125sham  T 182 S 89.0 US off 30.9 sham off 116.3 cps [30.9, 90.3, 116.3]
BH249_100sham  T 183 S 90.0 US off 26.1 sham off 119.5 cps [26.1, 87.1, 119.5]
BH249_50sham   T 150 S 57.0 US off 23.4 sham off 86.7 cps [23.4, 59.7, 86.7]
BH250_100sham  T 181 S 88.0 US off 25.4 sham off 120.6 cps [6.9, 13.2, 25.4, 87.7, 120.6]
BH250_125sham  T 184 S 91.0 US off 32.6 sham off 120.8 cps [32.6, 92.9, 93.4, 120.8]
BH250_50sham   T 142 S 89.0 US off 31.9 sham off 121.8 cps [31.9, 107.1, 121.8]
BH251_100sham  T 196 S 89.0 US off 22.2 sham off 116.8 cps [22.2, 89.6, 110.3, 116.8, 121.9, 134.2, 134.2, 142.4, 143.6, 149.2, 158.9, 165.8, 169.5, 171.8, 183.4]
BH251_50sham   T 167 S 90.0 US off 31.7 sham off 118.6 cps [31.7, 39.4, 50.0, 56.2, 93.2, 105.7, 117.7, 118.6, 122.8, 134.8, 143.3, 143.3, 143.3, 150.2, 150.2, 153.8, 163.4, 163.4]
BH252_100sham  T 158 S - US off 28.0 sham off NA cps [28.0, 90.5, 120.8]
[... 46 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/ramachandran-2022/tfus.py",
 "offset": 150,
 "limit": 90
}
```

```
150	def fold(t: np.ndarray, t0: float, t1: float, bw: float = 0.01, period: float = PERIOD) -> np.ndarray:
151	    s = t[(t >= t0) & (t < t1)]
152	    n = int(round(period / bw))
153	    return np.bincount(((s % period) / bw).astype(int) % n, minlength=n).astype(float)
154	
155	
156	def phase_of(t: np.ndarray, t0: float, t1: float, bw: float = 0.01) -> tuple[float, float]:
157	    """Phase (s, modulo 5 s) of the peak of the folded population response, and its z-score."""
158	    h = fold(t, t0, t1, bw)
159	    hs = np.convolve(np.r_[h[-2:], h, h[:2]], np.ones(5) / 5, "valid")
160	    k = int(np.argmax(hs))
161	    return k * bw, (hs[k] - hs.mean()) / (hs.std() + 1e-12)
162	
163	
164	def _circ(d: float) -> float:
165	    return abs((d + PERIOD / 2) % PERIOD - PERIOD / 2)
166	
167	
168	def phase_change_points(t: np.ndarray, side: float = 600.0, step: float = 30.0, zmin: float = 4.0,
169	                        jump: float = 0.05) -> list[dict]:
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; python3 - <<'EOF'
src=open('tfus.py').read()
start=src.index('def fold(t: np.ndarray')
end=src.index('def stimulus_times(')
new='''def fold(t: np.ndarray, t0: float, t1: float, bw: float = 0.01, period: float = PERIOD) -> np.ndarray:
    """Spikes of the sorted train t in [t0, t1) folded at the period, in bins of bw."""
    s = t[np.searchsorted(t, t0):np.searchsorted(t, t1)]
    n = int(round(period / bw))
    return np.bincount(((s % period) / bw).astype(int) % n, minlength=n).astype(float)


def _peak(h: np.ndarray, bw: float) -> tuple[float, float]:
    hs = np.convolve(np.r_[h[-2:], h, h[:2]], np.ones(5) / 5, "valid")
    k = int(np.argmax(hs))
    return k * bw, (hs[k] - hs.mean()) / (hs.std() + 1e-12)


def phase_of(t: np.ndarray, t0: float, t1: float, bw: float = 0.01) -> tuple[float, float]:
    """Phase (s, modulo 5 s) of the peak of the folded population response, and its z-score."""
    return _peak(fold(t, t0, t1, bw), bw)


def _circ(d: float) -> float:
    return abs((d + PERIOD / 2) % PERIOD - PERIOD / 2)


def cycle_matrix(t: np.ndarray, bw: float = 0.01) -> np.ndarray:
    """Spike counts per 5 s cycle (rows, cycle k covers [5k, 5k+5)) and 10 ms phase bin (columns)."""
    n = int(round(PERIOD / bw))
    k = (t // PERIOD).astype(int)
    b = ((t % PERIOD) / bw).astype(int) % n
    m = np.zeros((k.max() + 1, n))
    np.add.at(m, (k, b), 1)
    return m


def phase_change_points(t: np.ndarray, side: float = 600.0, step: float = 30.0, zmin: float = 4.0,
                        jump: float = 0.05, bw: float = 0.01) -> list[dict]:
    """Times where the stimulus phase in the 10 min before differs from that in the 10 min after.

    A candidate every 30 s. Consecutive candidates whose phase difference exceeds 0.05 s, with
    the response locked on both sides (z of the folded response >= 4), form a run; the phases
    are taken in the 10 min before the run's first candidate and after its last, and the join is
    the 5 s cycle in the run (+-10 min) at which responses at the new phase overtake those at
    the old one (minimum of a cumulative sum).
    """
    m = cycle_matrix(t, bw)
    cs = np.vstack([np.zeros(m.shape[1]), np.cumsum(m, axis=0)])
    nc = m.shape[0]
    w = int(side / PERIOD)

    def ph(k0, k1):
        k0, k1 = max(0, k0), min(nc, k1)
        return _peak(cs[k1] - cs[k0], bw)

    cands = []
    for c in np.arange(side, nc * PERIOD - 60, step):
        k = int(c / PERIOD)
        p0, z0 = ph(k - w, k)
        p1, z1 = ph(k, k + w)
        d = _circ(p1 - p0) if (z0 >= zmin and z1 >= zmin) else 0.0
        cands.append((k, d))
    out, i = [], 0
    while i < len(cands):
        if cands[i][1] > jump:
            j = i
            while j + 1 < len(cands) and cands[j + 1][1] > jump:
                j += 1
            ka, kb = cands[i][0], cands[j][0]
            p0, z0 = ph(ka - w, ka)
            p1, z1 = ph(kb, kb + w)
            lo, hi = max(0, ka - w), min(nc, kb + w)
            half = int(0.05 / bw)
            b0 = (np.arange(-half, half + 1) + int(round(p0 / bw))) % m.shape[1]
            b1 = (np.arange(-half, half + 1) + int(round(p1 / bw))) % m.shape[1]
            d = m[lo:hi][:, b1].sum(1) - m[lo:hi][:, b0].sum(1)
            cum = np.cumsum(d - d.mean())
            kk = lo + int(np.argmin(cum)) + 1
            if _circ(p1 - p0) > jump:
                out.append(dict(t=float(kk * PERIOD), phase_before=p0, phase_after=p1, z_before=z0, z_after=z1))
            i = j + 1
        else:
            i += 1
    return out


'''
open('tfus.py','w').write(src[:start]+new+src[end:])
EOF
grep -n "_refine" tfus.py
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > lay2.py <<'EOF'
import sys, time, collections, pickle, numpy as np
sys.path.insert(0,'entries/ramachandran-2022')
import tfus
t0=time.time()
files,recs,copies=pickle.load(open('recs.pkl','rb'))
by=collections.defaultdict(list)
for r in recs: by[r['subject']].append(r)
lay={}
for r in recs:
    sibs=[x for x in by[r['subject']] if x is not r]
    t1=time.time(); S,maps=tfus.shared_start(r,sibs); t2=time.time()
    L=tfus.session_layout(r,S); lay[r['path']]=(S,L); t3=time.time()
    us,sh=L['sessions']['us'],L['sessions'].get('sham')
    f=lambda v: '-' if v is None else f"{v/60:.1f}"
    print(r['identifier'].ljust(14), f"T {L['T']/60:.0f}", 'S',f(S), 'US off',f(us['offset']), 'sham off', f(sh['offset']) if sh else 'NA', 'cps',[round(c['t']/60,1) for c in L['change_points']], f"{t2-t1:.1f}s {t3-t2:.1f}s", flush=True)
pickle.dump(lay,open('lay.pkl','wb'))
print(time.time()-t0)
EOF
time python lay2.py
```

```
BH243_100sham  T 177 S 121.0 US off 33.3 sham off 152.8 cps [33.3, 33.3, 33.3, 122.6, 152.8, 172.9] 5.2s 0.0s
BH243_50sham   T 177 S 95.0 US off 30.4 sham off 127.5 cps [30.4, 97.3, 127.5] 5.6s 0.0s
BH245_50sham   T 183 S 90.0 US off 33.4 sham off 122.2 cps [26.5, 33.4, 33.4, 92.5, 122.2, 177.8] 20.6s 0.0s
BH245_100sham  T 185 S 92.0 US off 33.7 sham off 124.1 cps [7.8, 24.7, 24.8, 33.7, 34.4, 94.3, 124.1, 179.6, 179.6] 24.7s 0.0s
BH246_50sham   T 191 S 88.0 US off 29.8 sham off 123.5 cps [29.8, 74.9, 90.3, 123.5] 8.9s 0.0s
BH246_100sham  T 191 S 89.0 US off 30.4 sham off 124.1 cps [14.8, 15.9, 30.4, 91.2, 124.1] 10.5s 0.0s
BH247_50sham   T 195 S 99.0 US off - sham off - cps [100.8] 88.7s 0.1s
BH247_100sham  T 229 S 100.0 US off 30.6 sham off - cps [30.6, 102.0] 51.6s 0.1s
BH248_100sham  T 193 S 88.0 US off 34.2 sham off 120.9 cps [14.4, 34.2, 38.8, 58.6, 77.8, 90.5, 103.8, 106.8, 120.9, 120.9, 140.3, 192.9] 20.4s 0.0s
BH248_50sham   T 150 S 90.0 US off 31.3 sham off 123.1 cps [13.2, 12.7, 12.7, 31.3, 31.6, 36.0, 42.9, 42.8, 42.7, 65.2, 65.2, 74.2, 74.2, 87.8, 94.3, 106.0, 108.9, 123.1, 127.8, 144.3, 143.2] 21.3s 0.0s
BH249_125sham  T 182 S 89.0 US off 30.9 sham off 121.9 cps [30.9, 91.2, 121.9] 67.6s 0.0s
BH249_100sham  T 183 S 90.0 US off 31.3 sham off 123.2 cps [31.3, 92.4, 123.2] 55.2s 0.1s
BH249_50sham   T 150 S 57.0 US off 31.2 sham off 90.1 cps [31.2, 59.7, 90.1] 73.7s 0.0s
BH250_100sham  T 181 S 88.0 US off 30.5 sham off 120.8 cps [6.6, 19.6, 30.5, 87.7, 120.8] 32.6s 0.0s
BH250_125sham  T 184 S 91.0 US off 32.3 sham off 123.8 cps [32.3, 93.4, 93.4, 123.8] 22.8s 0.0s
BH250_50sham   T 142 S 89.0 US off 31.9 sham off 121.8 cps [31.9, 107.1, 121.8] 37.5s 0.0s
BH251_100sham  T 196 S 89.0 US off 30.3 sham off 121.9 cps [30.3, 91.8, 104.8, 104.8, 121.9, 133.9, 134.2, 142.4, 142.4, 149.2, 164.8, 165.8, 170.8, 171.8, 183.4] 14.1s 0.0s
BH251_50sham   T 167 S 90.0 US off 31.7 sham off 122.8 cps [31.7, 33.1, 48.8, 56.9, 92.5, 105.7, 105.7, 122.8, 122.8, 134.8, 135.2, 14
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -A1 "BH253\|BH270\|BH275\|BH272\|BH274" shared.txt | cut -c1-400
```

```
BH253_100sham -> BH253_10sham 0.01 0.01 0.01 0.01 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.05 0.10 0.07 0.10 0.07 0.09 0.10 0.01 0.06 0.08 0.04 0.07 0.06 0.07 0.08 0.08 0.07 0.11 0.14 0.10 0.08 0.01
   lags - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
BH253_10sham -> BH253_100sham 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.01 0.01 0.01 0.00 0.00 0.00 0.00 0.00 0.01 0.00 0.00 0.05 0.09 0.07 0.09 0.10 0.10 0.09 0.09 0.11 0.08 0.09 0.11 0.07 0.07 0.09 0.09 0.08 0.12 0.14 0.11 0.10 0.01
   lags - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
--
BH270_75sham -> BH270_125sham 0.02 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.02 0.01 0.02 0.07 0.14 0.12 0.15 0.13 0.13 0.13 0.15 0.15
   lags - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
BH270_125sham -> BH270_75sham 0.03 0.03 0.06 0.04 0.02 0.04 0.04 0.05 0.06 0.02 0.02 0.05 0.02 0.02 0.03 0.03 0.02 0.02 0.15 0.17 0.15 0.15 0.16 0.16 0.19 0.19 0.02 0.02 0.02 0.02 0.08
   lags - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
--
BH272_75sham -> BH272_125sham 0.04 0.03 0.03 0.09 0.05 0.08 0.09 0.17 0.10 0.12 0.14 0.00 0.17 0.14 0.15 0.07 0.12 0.00 0.20 0.18 0.17 0.19 0.19 0.19 0.20 0.17 0.16 0.19 0.19 0.20
   lags - - - - - - - - - - - - - - - - - - 828.6 - - - - - - - - - - -
BH272_125sham -> BH272_75sham 0.01 0.01 0.02 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.00 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.02 0.12 0.12 0.10 0.13 0.07 0.13 0.12 0.10 0.13 0.13 0.13 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.03
   lags - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
BH274_10sham -> BH274_75sham 0.02 0.01 0.02 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.00 0.00 0.01 0.00 0.00 0.13 0.17 0.16 0.18 0.18 0.19 0.18 0.15 0.15 0.18 0.18 0.15 0.14 0.21
   lags - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 539.8
BH274_
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd entries/ramachandran-2022; python3 - <<'EOF'
src=open('tfus.py').read()
# faster exact lag
a=src.index('    sub = A[:: max(1, len(A) // 20000)]')
b=src.index('    hit = np.isin(A + best, B)')
src=src[:a]+'''    lag0 = int(lag_bins * bw * FS)
    sub = A[:: max(1, len(A) // 3000)]
    lo = np.searchsorted(B, sub + lag0 - int(2 * bw * FS))
    hi = np.searchsorted(B, sub + lag0 + int(2 * bw * FS))
    diffs = np.concatenate([B[i:j] - s for s, i, j in zip(sub, lo, hi)] + [np.array([lag0])])
    vals, counts = np.unique(diffs, return_counts=True)
    best = int(vals[np.argmax(counts)])
'''+src[b:]
# remove shared_start, replace session_layout
a=src.index('def shared_start(')
b=src.index('def session_trials(')
src=src[:a]+'''def session_layout(rec: dict, nominal: float = 1800.0, post: float = 3600.0, tol: float = 900.0) -> dict:
    """Ultrasound and sham sessions of one file, and the end of ultrasound in each.

    The file's own (ultrasound) session starts at 0, and its end of ultrasound is the phase join
    nearest to 30 min (Methods: 30 min of stimulation, then ultrasound, then 60 min), within
    +-15 min. The sham session starts at the join nearest to 60 min after that (the end of the
    60 min block), within +-15 min, and its end of ultrasound is the join nearest to 30 min
    after its start. A session without such a join is left without one (None).
    """
    t = np.sort(np.concatenate(rec["units"]))
    T = float(t.max())
    cps = phase_change_points(t)

    def nearest(target, lo, hi):
        near = [c["t"] for c in cps if abs(c["t"] - target) <= tol and lo < c["t"] < hi]
        return min(near, key=lambda x: abs(x - target)) if near else None

    us_off = nearest(nominal, 0, T)
    sham_start = nearest(us_off + post, us_off + 60, T) if us_off is not None else None
    sham_off = nearest(sham_start + nominal, sham_start + 60, T) if sham_start is not None else None
    sessions = {"us": dict(start=0.0, end=sham_start if sham_start is not None else T, offset=us_off)}
    if sham_start is not None:
        sessions["sham"] = dict(start=sham_start, end=T, offset=sham_off)
    return {"T": T, "change_points": cps, "sessions": sessions}


'''+src[b:]
# vectorised tiling
a=src.index('def _tiled(')
b=src.index('def _prop_near(')
src=src[:a]+'''def _tiled(train: np.ndarray, t0: float, t1: float, dt: float) -> float:
    """Fraction of [t0, t1) within dt of a spike of the sorted train (all spikes inside the window)."""
    if len(train) == 0:
        return 0.0
    cover = np.minimum(np.diff(train), 2 * dt).sum() + 2 * dt
    cover -= max(0.0, t0 - (train[0] - dt)) + max(0.0, train[-1] + dt - t1)
    return cover / (t1 - t0)


'''+src[b:]
open('tfus.py','w').write(src)
EOF
grep -n "^def " tfus.py
```

```
Thu Dec 10 03:03:43 UTC 2026
59:def list_assets() -> list[dict]:
69:def _s3_url(asset_id: str) -> str:
74:def read_file(asset: dict) -> dict:
94:def read_all(assets: list[dict], workers: int = 8) -> list[dict]:
99:def distinct_recordings(files: list[dict]) -> tuple[list[dict], dict]:
108:def condition_of(identifier: str) -> str:
115:def _samples(rec: dict) -> np.ndarray:
119:def shared_region(a: dict, b: dict, bw: float = 0.01, minute: float = 60.0) -> dict:
151:def fold(t: np.ndarray, t0: float, t1: float, bw: float = 0.01, period: float = PERIOD) -> np.ndarray:
158:def _peak(h: np.ndarray, bw: float) -> tuple[float, float]:
164:def phase_of(t: np.ndarray, t0: float, t1: float, bw: float = 0.01) -> tuple[float, float]:
169:def _circ(d: float) -> float:
173:def cycle_matrix(t: np.ndarray, bw: float = 0.01) -> np.ndarray:
183:def phase_change_points(t: np.ndarray, side: float = 600.0, step: float = 30.0, zmin: float = 4.0,
233:def stimulus_times(t: np.ndarray, t0: float, t1: float, bw: float = 0.002) -> tuple[np.ndarray, dict]:
259:def elicited(unit: np.ndarray, stims: np.ndarray) -> float:
271:def psth(unit: np.ndarray, stims: np.ndarray, bw: float) -> np.ndarray:
282:def _tiled(train: np.ndarray, t0: float, t1: float, dt: float) -> float:
291:def _prop_near(a: np.ndarray, b: np.ndarray, dt: float) -> float:
[... 3 more lines not kept]
```

**Agent**

Time 03:04, about 3 h 15 min of analysis time left. Writing the per-session measures and group tests into the helper.

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; cat >> tfus.py <<'EOF'


# --- sessions ----------------------------------------------------------------------------

BIN5, BIN10 = 300.0, 600.0     # 5-min (Figure 3C, 4C-E legends) and 10-min (Methods, paragraph 2) time bins
PRE, POST = 1800.0, 3600.0      # 30 min before and 60 min after ultrasound (Methods, Setup and Experimental Design)


def _bins(offset: float, width: float, lo: float, hi: float) -> list[tuple[float, float]]:
    """Time bins of the given width: those of the 30 min before the end of ultrasound, then those
    of the 60 min after; a bin outside the session's block [lo, hi) is None."""
    edges = [(offset - PRE + k * width, offset - PRE + (k + 1) * width) for k in range(int(PRE / width))]
    edges += [(offset + k * width, offset + (k + 1) * width) for k in range(int(POST / width))]
    return [(a, b) if (a >= lo - 1e-6 and b <= hi + 1e-6) else None for a, b in edges]


def analyse_session(rec: dict, layout: dict, kind: str) -> dict | None:
    """Every per-unit and per-pair measure of one session (kind 'us' or 'sham') of one file.

    Returns None when the session's end of ultrasound was not found."""
    s = layout["sessions"].get(kind)
    if s is None or s["offset"] is None:
        return None
    units = rec["units"]
    t = np.sort(np.concatenate(units))
    tr = session_trials(t, s["start"], s["end"], s["offset"], layout["change_points"])
    off = s["offset"]
    pre_all, post_all = tr["pre"], tr["post"]
    before = pre_all[pre_all < off][-TRIALS:]
    after = post_all[post_all >= off][:TRIALS]
    out = dict(file=rec["path"], identifier=rec["identifier"], subject=rec["subject"], kind=kind,
               condition="sham" if kind == "sham" else condition_of(rec["identifier"]),
               start=s["start"], end=s["end"], offset=off, n_units=len(units),
               pre_block=tr["pre_block"], post_block=tr["post_block"],
               pre_info=tr["pre_info"], post_info=tr["post_info"],
               n_before=len(before), n_after=len(after))
    out["el_before"] = np.array([elicited(u, before) for u in units])
    out["el_after"] = np.array([elicited(u, after) for u in units])
    out["el_change"] = out["el_after"] - out["el_before"]
    # 5-min bins of elicited spikes over the session (Figure 3C)
    lo, hi = tr["pre_block"][0], tr["post_block"][1]
    b5 = _bins(off, BIN5, lo, hi)
    stims = np.concatenate([pre_all, post_all])
    el5 = np.full((len(units), len(b5)), np.nan)
    for k, b in enumerate(b5):
        if b is None:
            continue
        st = stims[(stims >= b[0]) & (stims < b[1])]
        if len(st) >= 30:
            el5[:, k] = [elicited(u, st) for u in units]
    out["el5"] = el5
    out["psth_before"] = {bw: np.array([psth(u, before, bw) for u in units]) for bw in (0.005, 0.01, 0.02)}
    # STTC before and after, and in 5- and 10-min bins
    out["sttc_before"] = sttc_matrix(units, off - BIN10, off)
    out["sttc_after"] = sttc_matrix(units, off, off + BIN10)
    for name, width in (("sttc5", BIN5), ("sttc10", BIN10)):
        bins = _bins(off, width, lo, hi)
        out[name] = [None if b is None else sttc_matrix(units, b[0], b[1]) for b in bins]
    return out


def pair_values(sess: dict) -> dict:
    """Upper-triangle pair values of a session: STTC before, after, change, and the binned series."""
    n = sess["n_units"]
    iu = np.triu_indices(n, 1)
    d = dict(i=iu[0], j=iu[1], before=sess["sttc_before"][iu], after=sess["sttc_after"][iu])
    d["change"] = d["after"] - d["before"]
    for name in ("sttc5", "sttc10"):
        d[name] = np.array([np.full(len(iu[0]), np.nan) if m is None else m[iu] for m in sess[name]]).T
    return d


def significant(sess: dict, reading: str, base: str) -> np.ndarray:
    """Sign (+1, -1, 0) of each pair's significant change: |change| > 0.1 and > the reading's SD
    (claims file header, Significant correlation change; S1 per pair, S2 session mean, S3 over pairs;
    base '10' or '5' for the baseline time bins over the 30 min before ultrasound)."""
    p = pair_values(sess)
    series = p["sttc10"] if base == "10" else p["sttc5"]
    nb = int(PRE / (BIN10 if base == "10" else BIN5))
    pre = series[:, :nb]
    if reading == "S1":
        sd = np.nanstd(pre, axis=1, ddof=1)
    elif reading == "S2":
        sd = np.full(len(p["change"]), np.nanstd(np.nanmean(pre, axis=0), ddof=1))
    else:
        sd = np.full(len(p["change"]), np.nanstd(p["before"], ddof=1))
    c = p["change"]
    ok = np.isfinite(c) & (np.abs(c) > 0.1) & (np.abs(c) > sd)
    return np.where(ok, np.sign(c), 0)


def group_tests(groups: dict, pairs: list[tuple[str, str]], family: int) -> tuple[float, list[dict]]:
    """Kruskal-Wallis across the groups, then a rank-sum test (the 'Wilcoxon' test of two
    independent samples) for each pair, Bonferroni-corrected by multiplying by `family`
    (Methods, Statistical Analysis)."""
    from scipy.stats import kruskal, mannwhitneyu
    vals = {k: np.asarray(v)[np.isfinite(v)] for k, v in groups.items()}
    kw = kruskal(*[v for v in vals.values() if len(v)]).pvalue
    rows = []
    for a, b in pairs:
        p = mannwhitneyu(vals[a], vals[b], alternative="two-sided").pvalue
        rows.append(dict(a=a, b=b, mean_a=vals[a].mean(), mean_b=vals[b].mean(), median_a=np.median(vals[a]),
                         median_b=np.median(vals[b]), n_a=len(vals[a]), n_b=len(vals[b]), p=p,
                         p_corr=min(1.0, p * family)))
    return kw, rows
EOF
cd $TMPDIR; . venv/bin/activate; cat > run1.py <<'EOF'
import sys, time, pickle, resource, numpy as np
sys.path.insert(0,'entries/ramachandran-2022')
import importlib, tfus
files,recs,copies=pickle.load(open('recs.pkl','rb'))
t0=time.time()
sub=[r for r in recs if r['subject'] in ('BH249','BH254')]
for r in sub:
    a=time.time(); L=tfus.session_layout(r); b=time.time()
    for kind in ('us','sham'):
        s=tfus.analyse_session(r,L,kind)
        if s is None: print(r['identifier'],kind,'none'); continue
        print(r['identifier'],kind,s['condition'],s['n_units'],round(s['offset']/60,1),s['n_before'],s['n_after'],round(s['pre_info']['z'],1),round(s['post_info']['z'],1),'el change mean',round(np.nanmean(s['el_change']),3),'sttc chg mean',round(np.nanmean(tfus.pair_values(s)['change']),4), {r_: int((tfus.significant(s,r_,'10')!=0).sum()) for r_ in ('S1','S2','S3')}, f"layout {b-a:.1f}s total {time.time()-a:.1f}s")
print(time.time()-t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
python run1.py
```

```
BH249_125sham us 125 25 30.9 120 120 20.5 21.4 el change mean 0.238 sttc chg mean 0.0082 {'S1': 118, 'S2': 124, 'S3': 26} layout 0.1s total 0.6s
BH249_125sham sham sham 25 121.9 120 120 20.9 20.7 el change mean 0.172 sttc chg mean -0.044 {'S1': 68, 'S2': 103, 'S3': 51} layout 0.1s total 1.2s
BH249_100sham us 100 37 31.3 120 120 20.5 21.4 el change mean 0.129 sttc chg mean 0.0129 {'S1': 170, 'S2': 196, 'S3': 8} layout 0.1s total 1.0s
BH249_100sham sham sham 37 123.2 120 120 21.3 20.9 el change mean 0.15 sttc chg mean -0.012 {'S1': 163, 'S2': 193, 'S3': 88} layout 0.1s total 1.9s
BH249_50sham us 50 31 31.2 120 120 21.2 21.3 el change mean 0.239 sttc chg mean -0.052 {'S1': 141, 'S2': 166, 'S3': 67} layout 0.0s total 0.5s
BH249_50sham sham none
BH254_10sham us 10 13 31.7 120 120 22.3 22.3 el change mean 0.006 sttc chg mean -0.007 {'S1': 16, 'S2': 17, 'S3': 8} layout 0.0s total 0.1s
BH254_10sham sham sham 13 122.5 120 120 22.2 22.1 el change mean 0.021 sttc chg mean -0.0166 {'S1': 14, 'S2': 14, 'S3': 0} layout 0.0s total 0.2s
BH254_100sham us 100 8 30.8 120 120 22.2 22.0 el change mean 0.08 sttc chg mean -0.0122 {'S1': 7, 'S2': 7, 'S3': 0} layout 0.0s total 0.1s
BH254_100sham sham sham 8 122.0 120 120 22.2 22.3 el change mean 0.031 sttc chg mean -0.019 {'S1': 1, 'S2': 1, 'S3': 0} layout 0.0s total 0.1s
3.8167128562927246 0.383592 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; python3 - <<'EOF'
src=open('tfus.py').read()
a=src.index('def session_layout(')
b=src.index('def session_trials(')
src=src[:a]+'''def shared_start(rec: dict, siblings: list[dict], run: int = 10) -> tuple[float | None, list]:
    """Start (s) of the part of rec that another file of the same animal also holds: the first
    minute from which the mean, over 10 minutes, of the fraction of rec's spikes that fall
    exactly on a sibling's spike exceeds 0.04 and three times its chance level (the same
    fraction at a lag 1 s away). None when no sibling shares spikes this way."""
    starts, maps = [], []
    for sib in siblings:
        m = shared_region(rec, sib)
        maps.append((sib["identifier"], m))
        f = np.convolve(m["frac"], np.ones(run) / run, "valid")
        c = np.convolve(m["chance"], np.ones(run) / run, "valid")
        ok = np.nonzero((f > 0.04) & (f > 3 * c))[0]
        if len(ok):
            starts.append(float(m["edges"][ok[0]]))
    return (min(starts) if starts else None), maps


def session_layout(rec: dict, shared: float | None = None, nominal: float = 1800.0, post: float = 3600.0,
                   tol: float = 900.0) -> dict:
    """Ultrasound and sham sessions of one file, and the end of ultrasound in each.

    The file's own (ultrasound) session starts at 0, and its end of ultrasound is the phase join
    nearest to 30 min (Methods: 30 min of stimulation, then ultrasound, then 60 min), within
    +-15 min. The sham session starts at the join nearest to the start of the part shared with
    the animal's other files (`shared_start`), or, without one, nearest to 60 min after the end
    of ultrasound (the end of the 60 min block); within +-15 min. Its end of ultrasound is the
    join nearest to 30 min after its start. A session without such a join is left without one.
    """
    t = np.sort(np.concatenate(rec["units"]))
    T = float(t.max())
    cps = phase_change_points(t)

    def nearest(target, lo, hi):
        near = [c["t"] for c in cps if abs(c["t"] - target) <= tol and lo < c["t"] < hi]
        return min(near, key=lambda x: abs(x - target)) if near else None

    us_off = nearest(nominal, 0, T)
    sham_start = None
    if us_off is not None:
        target = shared if shared is not None else us_off + post
        sham_start = nearest(target, us_off + 60, T)
    sham_off = nearest(sham_start + nominal, sham_start + 60, T) if sham_start is not None else None
    sessions = {"us": dict(start=0.0, end=sham_start if sham_start is not None else T, offset=us_off)}
    if sham_start is not None:
        sessions["sham"] = dict(start=sham_start, end=T, offset=sham_off)
    return {"T": T, "change_points": cps, "sessions": sessions, "shared_start": shared}


'''+src[b:]
open('tfus.py','w').write(src)
EOF
cd $TMPDIR; . venv/bin/activate; cat > lay3.py <<'EOF'
import sys, time, collections, pickle, numpy as np
sys.path.insert(0,'entries/ramachandran-2022')
import tfus
t0=time.time()
files,recs,copies=pickle.load(open('recs.pkl','rb'))
by=collections.defaultdict(list)
for r in recs: by[r['subject']].append(r)
lay={}
for r in recs:
    sibs=[x for x in by[r['subject']] if x is not r]
    S,maps=tfus.shared_start(r,sibs)
    L=tfus.session_layout(r,S); lay[r['path']]=L
    us,sh=L['sessions']['us'],L['sessions'].get('sham')
    f=lambda v: '-' if v is None else f"{v/60:.1f}"
    print(r['identifier'].ljust(14), f"T {L['T']/60:.0f}", 'S',f(S), 'US off',f(us['offset']), 'sham start', f(sh['start']) if sh else 'NA','sham off', f(sh['offset']) if sh else 'NA', [ (n, round(m['overall'],3), round(m['overall_chance'],3), round(m['lag'],2)) for n,m in maps], flush=True)
pickle.dump(lay,open('lay.pkl','wb'))
print(time.time()-t0)
EOF
python lay3.py
```

```
BH243_100sham  T 177 S 118.0 US off 33.3 sham start 122.6 sham off 152.8 [('BH243_50sham', np.float64(0.022), np.float64(0.0), -1518.85)]
BH243_50sham   T 177 S 93.0 US off 30.4 sham start 97.3 sham off 127.5 [('BH243_100sham', np.float64(0.023), np.float64(0.0), 1518.85)]
BH245_50sham   T 183 S 84.0 US off 33.4 sham start 92.5 sham off 122.2 [('BH245_100sham', np.float64(0.122), np.float64(0.002), 115.6)]
BH245_100sham  T 185 S 86.0 US off 33.7 sham start 94.3 sham off 124.1 [('BH245_50sham', np.float64(0.144), np.float64(0.002), -115.6)]
BH246_50sham   T 191 S 82.0 US off 29.8 sham start 74.9 sham off 90.3 [('BH246_100sham', np.float64(0.083), np.float64(0.001), 43.87)]
BH246_100sham  T 191 S 84.0 US off 30.4 sham start 91.2 sham off 124.1 [('BH246_50sham', np.float64(0.097), np.float64(0.001), -43.87)]
BH247_50sham   T 195 S 93.0 US off - sham start NA sham off NA [('BH247_100sham', np.float64(0.104), np.float64(0.004), 61.91)]
BH247_100sham  T 229 S 94.0 US off 30.6 sham start 102.0 sham off - [('BH247_50sham', np.float64(0.075), np.float64(0.002), -61.91)]
BH248_100sham  T 193 S 83.0 US off 34.2 sham start 77.8 sham off 106.8 [('BH248_50sham', np.float64(0.071), np.float64(0.002), 129.77)]
BH248_50sham   T 150 S 85.0 US off 31.3 sham start 87.8 sham off 123.1 [('BH248_100sham', np.float64(0.074), np.float64(0.002), -129.77)]
BH249_125sham  T 182 S 83.0 US off 30.9 sham start 91.2 sham off 121.9 [('BH249_100sham', np.float64(0.146), np.float64(0.002), 73.74), ('BH249_50sham', np.float64(0.139), np.float64(0.002), -1894.16)]
BH249_100sham  T 183 S 84.0 US off 31.3 sham start 92.4 sham off 123.2 [('BH249_125sham', np.float64(0.13), np.float64(0.002), -73.74), ('BH249_50sham', np.float64(0.137), np.float64(0.002), -1967.89)]
BH249_50sham   T 150 S 51.0 US off 31.2 sham start 59.7 sham off 90.1 [('BH249_125sham', np.float64(0.173), np.float64(0.002), 1894.16), ('BH249_100sham', np.float64(0.192), np.float64(0.002), 1967.89)]
BH250_100sham  T 181 S 83.0 US off 30.5 s
[... 47 more lines not kept]
```

**Agent**

Fixing the shared-start estimate (it was ~6 min early because of the 10-min smoothing), then computing all sessions.

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; python3 - <<'EOF'
src=open('tfus.py').read()
old='''        ok = np.nonzero((f > 0.04) & (f > 3 * c))[0]
        if len(ok):
            starts.append(float(m["edges"][ok[0]]))'''
new='''        ok = np.nonzero((f > 0.04) & (f > 3 * c))[0]
        if len(ok):
            first = [i for i in range(ok[0], ok[0] + run) if m["frac"][i] > 0.04 and m["frac"][i] > 3 * m["chance"][i]]
            starts.append(float(m["edges"][first[0]]))'''
assert old in src
src=src.replace(old,new)
src=src.replace('''    minute from which the mean, over 10 minutes, of the fraction of rec's spikes that fall
    exactly on a sibling's spike exceeds 0.04 and three times its chance level (the same
    fraction at a lag 1 s away). None when no sibling shares spikes this way."""''','''    minute, in the first 10-minute stretch where the mean fraction of rec's spikes that fall
    exactly on a sibling's spike exceeds 0.04 and three times its chance level (the same
    fraction at a lag 1 s away), whose own fraction does. None when no sibling shares spikes
    this way. The 0.04 and the 10 minutes are standard choices of this module."""''')
open('tfus.py','w').write(src)
EOF
cd $TMPDIR; . venv/bin/activate; python lay3.py | awk '{print $1,$5,$6,$7,$8,$9,$10,$11,$12,$13,$14}' | head -70
```

```
BH243_100sham 123.0 US off 33.3 sham start 122.6 sham off 152.8
BH243_50sham 97.0 US off 30.4 sham start 97.3 sham off 127.5
BH245_50sham 92.0 US off 33.4 sham start 92.5 sham off 122.2
BH245_100sham 94.0 US off 33.7 sham start 94.3 sham off 124.1
BH246_50sham 90.0 US off 29.8 sham start 90.3 sham off 123.5
BH246_100sham 91.0 US off 30.4 sham start 91.2 sham off 124.1
BH247_50sham 101.0 US off - sham start NA sham off NA
BH247_100sham 102.0 US off 30.6 sham start 102.0 sham off -
BH248_100sham 90.0 US off 34.2 sham start 90.5 sham off 120.9
BH248_50sham 92.0 US off 31.3 sham start 94.3 sham off 123.1
BH249_125sham 91.0 US off 30.9 sham start 91.2 sham off 121.9
BH249_100sham 92.0 US off 31.3 sham start 92.4 sham off 123.2
BH249_50sham 59.0 US off 31.2 sham start 59.7 sham off 90.1
BH250_100sham 90.0 US off 30.5 sham start 87.7 sham off 120.8
BH250_125sham 93.0 US off 32.3 sham start 93.4 sham off 123.8
BH250_50sham 91.0 US off 31.9 sham start NA sham off NA
BH251_100sham 91.0 US off 30.3 sham start 91.8 sham off 121.9
BH251_50sham 92.0 US off 31.7 sham start 92.5 sham off 122.8
BH252_100sham - US off 30.2 sham start 90.5 sham off 120.8
BH252_50sham 91.0 US off 30.2 sham start 90.6 sham off 121.0
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; sed -i 's/def session_layout(rec: dict, shared: float | None = None, nominal: float = 1800.0, post: float = 3600.0,\n                   tol: float = 900.0)/X/' tfus.py; python3 - <<'EOF'
src=open('tfus.py').read()
src=src.replace('''def session_layout(rec: dict, shared: float | None = None, nominal: float = 1800.0, post: float = 3600.0,
                   tol: float = 900.0) -> dict:''','''def session_layout(rec: dict, shared: float | None = None, nominal: float = 1800.0, post: float = 3600.0,
                   tol: float = 600.0) -> dict:''')
src=src.replace("nearest to 30 min (Methods: 30 min of stimulation, then ultrasound, then 60 min), within\n    +-15 min.","nearest to 30 min (Methods: 30 min of stimulation, then ultrasound, then 60 min), within\n    +-10 min (a standard choice of this module; the notebook prints every join found).")
src=src.replace("of ultrasound (the end of the 60 min block); within +-15 min.","of ultrasound (the end of the 60 min block); within +-10 min.")
open('tfus.py','w').write(src)
EOF
grep -n "tol" tfus.py | head; cd $TMPDIR; . venv/bin/activate; uv pip install -q nbconvert ipykernel nbformat 2>&1 | tail -1
```

```
338:                   tol: float = 600.0) -> dict:
353:        near = [c["t"] for c in cps if abs(c["t"] - target) <= tol and lo < c["t"] < hi]
Shell cwd was reset to
```

**Agent**

Now the notebook. I'm generating it from a builder script so cells can be edited and re-run quickly.

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/cells_a.py <<'PYEOF'
CELLS = []
def md(s): CELLS.append(("markdown", s.strip("\n"), []))
def code(s, tags=()): CELLS.append(("code", s.strip("\n"), list(tags)))

md(r'''
# Reproducing Ramachandran, Niu, Yu & He (2022) from dandiset 000173

**Paper.** S. Ramachandran, X. Niu, K. Yu, B. He, "Transcranial ultrasound neuromodulation induces neuronal correlation change in the rat somatosensory cortex", *Journal of Neural Engineering* 19 (2022), doi:10.1088/1741-2552/ac889f.

**Text read.** The claims file (`claims/ramachandran-2022.yaml`) was written from the author manuscript served by PubMed Central (PMC9514023): main text, Methods, figure legends; no supplement. The paper links no code.

**Dataset.** DANDI:000173, "Neural Spiking Data in Primary Somatosensory Cortex before and after Transcranial Focused Ultrasound Stimulation in Rats", pinned at version **0.220927.0404** (doi:10.48324/dandi.000173/0.220927.0404). The paper cites no version (its Data availability statement says only that the data will be made public). The archive has two published versions, 0.220820.1811 and 0.220927.0404; their asset lists have the same 118 paths and sizes (checked in the cell `version-compare` below), so the most recent published version is pinned, as docs/protocol.md asks when the paper cites none.

**What the files hold.** Each NWB file holds only a units table of spike times. There are no stimulus times, no ultrasound times, no electrode positions and no condition labels other than the file identifier (`BH249_100sham`). This notebook recovers the session layout and the stimulus times from the spikes (see the helper `tfus.py` and the sections below); every result rests on that recovery, which is stated as an assumption.

| claim | tested here | reason if blocked |
|---|---|---|
| fig3a-psth-shape | yes | |
| fig3b-ultrasound-increase-vs-sham | yes | |
| fig3b-sham-no-increase | yes | |
| fig3b-10hz-highest | yes | |
| fig3b-75hz-least | yes | |
| fig3b-control | no | no control sessions in the dataset (data_missing) |
| control-vs-sham-firing | no | no control sessions (data_missing) |
| fig3c-increase-duration | yes | |
| fig4a-correlation-vs-sham | yes | |
| fig4a-control-only-100hz | no | no control sessions (data_missing) |
| fig4a-100hz-highest | yes, without control | |
| fig4a-50hz-lowest | yes, without control | |
| fig4a-direction-by-srf | yes | |
| fig4b-significant-change-ratio | yes | |
| fig4-mixed-changes | yes, without control | |
| fig4ce-correlation-duration | yes | |
| fig4fh-few-neurons-drive-changes | yes | |
| correlation-75hz-least | yes | |
| large-correlation-change-with-firing-change | yes | |
| fig5-condition-levels-kept | no | no unit depth or electrode table (data_missing) |
| fig5b-100hz-l3-above-l5 | no | no unit depth (data_missing) |
| fig5c-50hz-no-layer-difference | no | no unit depth (data_missing) |
| fig5d-sham-l5-not-significant | no | no unit depth (data_missing) |

No analysis here draws random numbers, so no seed is used.
''')

code(r'''
import collections, time, resource
import numpy as np
import pandas as pd
import requests
import matplotlib.pyplot as plt
from scipy import stats
import tfus

pd.set_option("display.width", 200); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
T0 = time.time()
print("dandiset", tfus.DANDISET, "version", tfus.VERSION)
assets = tfus.list_assets()
files = tfus.read_all(assets)          # streams every NWB file (spike times only; about 240 MB in all)
recs, copies = tfus.distinct_recordings(files)
print(len(assets), "assets;", len(recs), "distinct recordings; read in", round(time.time() - T0), "s")
''')

code(r'''
# The two published versions list the same assets (paths and sizes).
def asset_table(v):
    url, rows = f"{tfus.API}/dandisets/{tfus.DANDISET}/versions/{v}/assets/?page_size=400", []
    while url:
        page = requests.get(url, timeout=60).json(); rows += [(a["path"], a["size"]) for a in page["results"]]; url = page.get("next")
    return sorted(rows)
versions = [v["version"] for v in requests.get(f"{tfus.API}/dandisets/{tfus.DANDISET}/versions/", timeout=60).json()["results"]]
print("versions on the archive:", versions)
a_old, a_new = asset_table("0.220820.1811"), asset_table(tfus.VERSION)
print("0.220820.1811:", len(a_old), "assets; 0.220927.0404:", len(a_new), "assets; identical paths and sizes:", a_old == a_new)
''', ["version-compare"])

md(r'''
## Data check

What every file holds, the counts by subject and condition, and the units of the spike times.
''')

code(r'''
f0 = files[0]
print("units table columns:", f0["unit_columns"], "| groups:", f0["groups"], "| electrodes table:", f0["has_electrodes"])
cols = collections.Counter(tuple(f["unit_columns"]) for f in files)
grp = collections.Counter(str(f["groups"]) for f in files)
print("units-table columns over all files:", dict(cols))
print("acquisition / processing / intervals / stimulus groups over all files:", dict(grp))
print("files with an electrodes table:", sum(f["has_electrodes"] for f in files))
rows = []
for r in recs:
    st = np.concatenate(r["units"])
    rows.append(dict(identifier=r["identifier"], subject=r["subject"], condition=tfus.condition_of(r["identifier"]),
                     units=len(r["units"]), spikes=len(st), t_min_s=round(st.min(), 2), t_max_min=round(st.max() / 60, 1),
                     copies=len(copies[r["digest"]])))
rec_df = pd.DataFrame(rows)
print(rec_df.to_string())
print("\nsubjects:", rec_df.subject.nunique(), "| distinct recordings by SRF label:", rec_df.condition.value_counts().to_dict())
print("units per recording: min", rec_df.units.min(), "median", rec_df.units.median(), "max", rec_df.units.max(), "| total", rec_df.units.sum())
grid = np.concatenate([np.concatenate(r["units"])[:5000] for r in recs])
print("spike times on the 24414.0625 Hz sample grid:", np.mean(np.abs(grid * tfus.FS - np.round(grid * tfus.FS)) < 1e-3),
      "| on a 30 kHz grid:", np.mean(np.abs(grid * 30000 - np.round(grid * 30000)) < 1e-3))
print("spike times sorted within every unit:", all(np.all(np.diff(u) >= 0) for r in recs for u in r["units"]))
''', ["sanity"])

md(r'''
### Findings about the files

Each problem below has a cell of its own that loads only what it needs.
''')

code(r'''
# Every recording is deposited two or three times under different asset paths, with identical spike times.
dup = {d: p for d, p in copies.items() if len(p) > 1}
print(len(assets), "assets hold", len(copies), "distinct sets of spike times;", len(dup), "of them are deposited more than once")
for d, p in sorted(dup.items(), key=lambda kv: kv[1][0])[:6]:
    ids = {f["identifier"] for f in files if f["digest"] == d}
    print(" ", ids, p)
print("  ... (all", len(dup), "listed in the sanity table, column copies)")
''', ["finding-duplicate-assets"])

code(r'''
# The files hold no stimulus times, no ultrasound times, no electrode table and no trial or epoch table.
for f in files[:1] + [f for f in files if f["identifier"].startswith("BH301")][:1]:
    print(f["path"], "| units columns:", f["unit_columns"], "| groups:", f["groups"], "| electrodes:", f["has_electrodes"])
print("files with any interval, stimulus, acquisition or processing data:",
      sum(any(v for v in f["groups"].values()) for f in files), "of", len(files))
''', ["finding-no-timing-or-depth"])

code(r'''
# The same sham recording is in every file of an animal, sorted separately: spikes fall on exactly the same
# samples at a fixed lag. Example, rat BH249 (three files, labelled 100sham, 125sham and 50sham).
bh = {r["identifier"]: r for r in recs if r["subject"] == "BH249"}
for other in ("BH249_125sham", "BH249_50sham"):
    m = tfus.shared_region(bh["BH249_100sham"], bh[other])
    fr = m["frac"]
    print(f"BH249_100sham vs {other}: lag {m['lag']:.4f} s; fraction of spikes on the same sample: "
          f"min 0-80 {fr[:80].mean():.3f}, min 95-175 {fr[95:175].mean():.3f}; chance (lag + 1 s) {m['chance'][95:175].mean():.3f}")
''', ["finding-sham-shared"])
PYEOF
echo ok
```

```
Thu Dec 10 03:06:43 UTC 2026
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/cells_b.py <<'PYEOF'
md(r'''
## Session layout and stimulus times

The paper's protocol (Methods, Setup and Experimental Design): stimulation every 5 s for 30 min, 5 min of ultrasound, then 60 min of stimulation; each rat had two ultrasound sessions and one sham session. The files show the following, computed below:

- Each file is its own ultrasound session followed by the animal's sham session; the sham part is shared, spike for spike, with the animal's other files (`shared_start`).
- In each session the 5 s stimulus train changes phase once about 30 min in, with no 5 min gap: the 30 min before and the 60 min after ultrasound were recorded as separate blocks and joined, and the ultrasound itself is not in the file. The join is taken as the end of ultrasound (`phase_change_points`, `session_layout`).
- Stimulus times are taken as strictly periodic within each block, phased on the onset of the population response (`stimulus_times`). The EMG artifact times the paper used are not in the dataset.

These are assumptions supported by the data, not documented by the dataset. Sessions where no join is found within 10 min of the expected time are left out and listed.
''')

code(r'''
by_subject = collections.defaultdict(list)
for r in recs:
    by_subject[r["subject"]].append(r)
layouts, lay_rows = {}, []
for r in recs:
    sibs = [x for x in by_subject[r["subject"]] if x is not r]
    S, maps = tfus.shared_start(r, sibs)
    L = tfus.session_layout(r, S)
    layouts[r["path"]] = L
    us, sh = L["sessions"]["us"], L["sessions"].get("sham", {})
    best = max(maps, key=lambda nm: nm[1]["overall"]) if maps else None
    m = lambda v: None if v is None else round(v / 60, 1)
    lay_rows.append(dict(identifier=r["identifier"], T_min=m(L["T"]), shared_from_min=m(S),
                         shared_frac=None if best is None else round(best[1]["overall"], 3),
                         chance=None if best is None else round(best[1]["overall_chance"], 4),
                         us_end_min=m(us["offset"]), sham_start_min=m(sh.get("start")), sham_us_end_min=m(sh.get("offset")),
                         joins_min=[m(c["t"]) for c in L["change_points"]]))
lay_df = pd.DataFrame(lay_rows)
print(lay_df.to_string())
print("\nultrasound sessions with an end of ultrasound found:", lay_df.us_end_min.notna().sum(), "of", len(lay_df))
print("end of ultrasound, minutes into the file: median", lay_df.us_end_min.median(), "range", lay_df.us_end_min.min(), "-", lay_df.us_end_min.max())
print("sham part (shared with another file) found in", lay_df.shared_from_min.notna().sum(), "files; sham start found in",
      lay_df.sham_start_min.notna().sum(), "; sham end of ultrasound found in", lay_df.sham_us_end_min.notna().sum())
print("sham start minus shared start (min): ", (lay_df.sham_start_min - lay_df.shared_from_min).dropna().describe().round(2).to_dict())
print("sham end of ultrasound minus sham start (min):", (lay_df.sham_us_end_min - lay_df.sham_start_min).dropna().describe().round(2).to_dict())
''')

md(r'''
### Clock check

The stimulus times are recovered from the spikes, so the check is that they mark a real, time-locked response, and that the join separates two stimulus trains: (1) the population response around the recovered stimulus times against the same window shifted by 2.5 s (half a period); (2) in the 10 min before the end of ultrasound, the response at the pre-join phase against that at the post-join phase, and the reverse after. The spikes are the only data stream, so there is no second clock to compare with.
''')

code(r'''
def phase_counts(t, t0, t1, phase, w=0.05):
    k0, k1 = int(t0 // 5), int(t1 // 5)
    c = 0
    for k in range(k0, k1):
        s = k * 5 + phase
        c += np.searchsorted(t, s + w) - np.searchsorted(t, s - w)
    return c / max(k1 - k0, 1)
chk = []
for r in recs:
    L = layouts[r["path"]]
    t = np.sort(np.concatenate(r["units"]))
    for kind, s in L["sessions"].items():
        if s["offset"] is None:
            continue
        tr = tfus.session_trials(t, s["start"], s["end"], s["offset"], L["change_points"])
        pre = tr["pre"][tr["pre"] < s["offset"]][-120:]
        resp = np.mean([np.searchsorted(t, x + 0.5) - np.searchsorted(t, x) for x in pre])
        shifted = np.mean([np.searchsorted(t, x + 3.0) - np.searchsorted(t, x + 2.5) for x in pre])
        j = [c for c in L["change_points"] if c["t"] == s["offset"]][0]
        off = s["offset"]
        chk.append(dict(identifier=r["identifier"], kind=kind, resp=resp, shifted=shifted,
                        pre_at_pre=phase_counts(t, off - 600, off, j["phase_before"]), pre_at_post=phase_counts(t, off - 600, off, j["phase_after"]),
                        post_at_pre=phase_counts(t, off, off + 600, j["phase_before"]), post_at_post=phase_counts(t, off, off + 600, j["phase_after"]),
                        period=tr["pre_info"]["period"]))
chk = pd.DataFrame(chk)
print("population spikes per trial, 0-0.5 s after the recovered stimulus vs 2.5-3.0 s after (median over sessions):",
      round(chk.resp.median(), 2), "vs", round(chk.shifted.median(), 2), "| sessions where the first is larger:", (chk.resp > chk.shifted).sum(), "of", len(chk))
print("before the join, spikes within 50 ms of the pre phase vs the post phase (median):", round(chk.pre_at_pre.median(), 2), "vs", round(chk.pre_at_post.median(), 2),
      "| larger at pre phase in", (chk.pre_at_pre > chk.pre_at_post).sum(), "of", len(chk))
print("after the join, at the post phase vs the pre phase (median):", round(chk.post_at_post.median(), 2), "vs", round(chk.post_at_pre.median(), 2),
      "| larger at post phase in", (chk.post_at_post > chk.post_at_pre).sum(), "of", len(chk))
print("fitted stimulus period (s): median", round(chk.period.median(), 6), "range", round(chk.period.min(), 6), "-", round(chk.period.max(), 6))
print(chk.round(3).to_string())
''')

md(r'''
### Per-session measures

For every session with an end of ultrasound: elicited spikes per unit in the 120 trials before and after (Methods, paragraph 1), elicited spikes in 5-min bins, the PSTH before, and the STTC of every pair in the 10 min before and after and in 5- and 10-min bins (Methods, paragraph 2).

The sham recording of each animal is in two or three files, sorted separately. The main analysis counts it once per animal, from the first of the animal's files (in path order) where its end of ultrasound is found; a variant pools every copy, which is what an analysis that takes each file as a session would do.
''')

code(r'''
t1 = time.time()
sessions = []
for r in recs:
    for kind in ("us", "sham"):
        s = tfus.analyse_session(r, layouts[r["path"]], kind)
        if s is not None:
            sessions.append(s)
for i, s in enumerate(sessions):
    s["sid"] = i
us_s = [s for s in sessions if s["kind"] == "us"]
sham_all = [s for s in sessions if s["kind"] == "sham"]
sham_main, seen = [], set()
for s in sorted(sham_all, key=lambda s: s["file"]):
    if s["subject"] not in seen:
        sham_main.append(s); seen.add(s["subject"])
print("computed in", round(time.time() - t1), "s; peak memory", round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2), "GB")
COND = ["10", "50", "75", "100", "125", "sham"]
SRF = ["10", "50", "75", "100", "125"]
def main_sessions(all_sham=False):
    return us_s + (sham_all if all_sham else sham_main)
cnt = pd.DataFrame([dict(condition=s["condition"], subject=s["subject"], units=s["n_units"], pairs=s["n_units"] * (s["n_units"] - 1) // 2,
                         n_before=s["n_before"], n_after=s["n_after"]) for s in main_sessions()])
print("sessions, rats, units and pairs per condition (main analysis):")
print(cnt.groupby("condition").agg(sessions=("units", "size"), rats=("subject", "nunique"), units=("units", "sum"), pairs=("pairs", "sum")).reindex(COND))
print("sham copies in all:", len(sham_all), "from", len({s['subject'] for s in sham_all}), "rats")
print("trials before / after: min", cnt.n_before.min(), cnt.n_after.min(), "max", cnt.n_before.max(), cnt.n_after.max())
print("paper: 15 sessions at 50 and at 100 Hz, 10 at 10, 75 and 125 Hz, 30 sham, 5 control")
excluded = [(r["identifier"], k) for r in recs for k in ("us", "sham")
            if not any(s["file"] == r["path"] and s["kind"] == k for s in sessions)]
print("left out (no end of ultrasound found):", excluded)
''')

code(r'''
# Per-unit and per-pair tables
urows, prows = [], []
for s in sessions:
    for u in range(s["n_units"]):
        urows.append(dict(sid=s["sid"], kind=s["kind"], condition=s["condition"], subject=s["subject"], unit=u,
                          before=s["el_before"][u], after=s["el_after"][u], change=s["el_change"][u],
                          pre_sd=np.nanstd(s["el5"][u, :6], ddof=1)))
    p = tfus.pair_values(s)
    sig = {f"{r}_{b}": tfus.significant(s, r, b) for r in ("S1", "S2", "S3") for b in ("10", "5")}
    for k in range(len(p["change"])):
        row = dict(sid=s["sid"], kind=s["kind"], condition=s["condition"], subject=s["subject"], i=p["i"][k], j=p["j"][k],
                   before=p["before"][k], after=p["after"][k], change=p["change"][k])
        row.update({key: v[k] for key, v in sig.items()})
        prows.append(row)
units_df, pairs_df = pd.DataFrame(urows), pd.DataFrame(prows)
main_ids = {s["sid"] for s in main_sessions()}
U = units_df[units_df.sid.isin(main_ids)]
P = pairs_df[pairs_df.sid.isin(main_ids)]
print("units:", len(U), "| units with no elicited value:", U.change.isna().sum())
print("pairs:", len(P), "| pairs with an undefined STTC (a unit silent in a window):", P.change.isna().sum())
print("elicited spikes before: range", round(U.before.min(), 3), "to", round(U.before.max(), 3), "| change: range", round(U.change.min(), 3), "to", round(U.change.max(), 3))
print("STTC before: range", round(P.before.min(), 3), "to", round(P.before.max(), 3), "| change: range", round(P.change.min(), 3), "to", round(P.change.max(), 3))
READINGS = [f"{r}_{b}" for r in ("S1", "S2", "S3") for b in ("10", "5")]
''')
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/cells_c.py <<'PYEOF'
md(r'''
## fig3a-psth-shape

> After peripheral electrical stimulation, S1HL neurons fire a burst, then fall quiet, then fire a second lower but longer wave of activity before returning to baseline.

Criterion: the PSTH of each unit over the before window of all sessions, averaged over units, baseline from the 0.5 s before; bins of 5, 10 and 20 ms. Operationalised here: the run of bins above baseline that holds the largest bin is the first peak; at least one bin at or below baseline follows it; the positive run after it with the largest sum is the second wave, and must have a lower peak and more bins than the first, and be followed by a bin at or below baseline within 0.5 s.
''')

code(r'''
def runs(pos):
    out, i = [], 0
    while i < len(pos):
        if pos[i]:
            j = i
            while j + 1 < len(pos) and pos[j + 1]:
                j += 1
            out.append((i, j)); i = j + 1
        else:
            i += 1
    return out
def shape(h, bw):
    n = int(round(0.5 / bw))
    x = h[n:] - h[:n].mean()
    rs = runs(x > 0)
    if not rs:
        return False, None
    k = int(np.argmax(x))
    A = [r for r in rs if r[0] <= k <= r[1]][0]
    later = [r for r in rs if r[0] > A[1] + 1 - 1 and r[0] > A[1]]
    if not later:
        return False, dict(first=A)
    B = max(later, key=lambda r: x[r[0]:r[1] + 1].sum())
    ok = (x[B[0]:B[1] + 1].max() < x[A[0]:A[1] + 1].max()) and (B[1] - B[0] > A[1] - A[0]) and (B[1] < len(x) - 1)
    return ok, dict(first=(A[0] * bw, (A[1] + 1) * bw), first_peak=x[A[0]:A[1] + 1].max(),
                    second=(B[0] * bw, (B[1] + 1) * bw), second_peak=x[B[0]:B[1] + 1].max())
for bw in (0.005, 0.01, 0.02):
    H = np.vstack([s["psth_before"][bw] for s in main_sessions()])
    avg = H.mean(0)
    ok, info = shape(avg, bw)
    per_unit = [shape(h, bw)[0] for h in H if h.sum() > 0]
    n = int(round(0.5 / bw)); x = avg[n:] - avg[:n].mean()
    print(f"bin {bw*1000:.0f} ms: average shape holds: {ok}; {info}")
    print("   baseline-subtracted average, spikes per trial per bin, 0-0.5 s:", np.round(x, 4).tolist()[:50])
    print(f"   units with the shape: {sum(per_unit)} of {len(per_unit)} ({np.mean(per_unit):.1%})")
by_cond = {}
for c in COND:
    H = np.vstack([s["psth_before"][0.01] for s in main_sessions() if s["condition"] == c])
    by_cond[c] = shape(H.mean(0), 0.01)[0]
print("10 ms bins, average per condition holds:", by_cond)
fig, ax = plt.subplots(1, 3, figsize=(13, 3))
for a, bw in zip(ax, (0.005, 0.01, 0.02)):
    H = np.vstack([s["psth_before"][bw] for s in main_sessions()]).mean(0)
    a.step(np.arange(-0.5, 0.5, bw), H, where="post"); a.axhline(H[:int(0.5 / bw)].mean(), color="k", lw=0.5); a.set_title(f"{bw*1000:.0f} ms bins"); a.set_xlabel("s from stimulus")
plt.show()
''', ["claim:fig3a-psth-shape"])

md(r'''
## Firing response change (Figure 3B)

Shared by the next claims: the change in elicited spikes per unit (after minus before, 120 trials each), pooled over sessions per condition; Kruskal-Wallis across the six groups the dataset holds (the paper's seven less control), then rank-sum tests with Bonferroni correction, B1 multiplying by 21 (all pairs of the paper's seven groups) and B2 by the number of tests the claim makes. The dataset has no unit-quality labels, so readings U1 and U2 are the same.
''')

code(r'''
def groups_of(df, col="change"):
    return {c: df.loc[df.condition == c, col].to_numpy(float) for c in COND}
def summary(g):
    return pd.DataFrame({c: dict(n=np.isfinite(v).sum(), mean=np.nanmean(v), median=np.nanmedian(v), sd=np.nanstd(v),
                                 frac_pos=np.mean(v[np.isfinite(v)] > 0)) for c, v in g.items()}).T
gF = groups_of(U)
print(summary(gF).round(4))
kwF = stats.kruskal(*[v[np.isfinite(v)] for v in gF.values()])
print("Kruskal-Wallis over six groups: H =", round(kwF.statistic, 2), "p =", f"{kwF.pvalue:.3g}")
U_all = units_df[units_df.sid.isin({s['sid'] for s in main_sessions(all_sham=True)})]
gF_all = groups_of(U_all)
print("variant, every sham copy pooled: sham n =", np.isfinite(gF_all['sham']).sum(), "mean", round(np.nanmean(gF_all['sham']), 4))
per_session = pd.DataFrame([dict(condition=s["condition"], subject=s["subject"], units=s["n_units"], mean_change=np.nanmean(s["el_change"])) for s in main_sessions()])
print("\nmean change per session, by condition (one value per session):")
print(per_session.groupby("condition").mean_change.describe().reindex(COND).round(4))
''', ["claim:fig3b-ultrasound-increase-vs-sham", "claim:fig3b-10hz-highest", "claim:fig3b-75hz-least"])

md(r'''
## fig3b-ultrasound-increase-vs-sham

> After ultrasound at every SRF the response to peripheral stimulation increases on average, and each SRF group differs significantly from sham.
''')

code(r'''
def test_rows(g, pairs, family):
    _, rows = tfus.group_tests(g, pairs, family)
    return pd.DataFrame(rows)
for label, g in (("main (sham once per rat)", gF), ("variant (every sham copy)", gF_all)):
    for fam_name, fam in (("B1 x21", 21), ("B2 x5", 5)):
        t = test_rows(g, [(c, "sham") for c in SRF], fam)
        t["holds"] = (t.mean_a > 0) & (t.mean_a > t.mean_b) & (t.p_corr < 0.05)
        print(label, fam_name, "| SRFs that hold:", int(t.holds.sum()), "of 5 | p < 1e-13:", (t.p < 1e-13).tolist())
        print(t[["a", "b", "n_a", "n_b", "mean_a", "mean_b", "p", "p_corr", "holds"]].to_string(index=False))
''', ["claim:fig3b-ultrasound-increase-vs-sham"])

md(r'''
## fig3b-sham-no-increase

> In sham sessions the response either does not change or decreases, the decreases coming from outlier neurons in several recordings while most neurons do not change.
''')

code(r'''
for label, df in (("main", U[U.condition == "sham"]), ("every sham copy", U_all[U_all.condition == "sham"])):
    v = df.change.to_numpy()
    q1, q3 = np.nanpercentile(v, [25, 75])
    rules = {"O1 (below 1st percentile)": np.nanpercentile(v, 1), "O2 (below Q1 - 1.5 IQR)": q1 - 1.5 * (q3 - q1)}
    print(f"{label}: sham units {len(v)}, mean {np.nanmean(v):.4f}, median {np.nanmedian(v):.4f}, fraction below 0 {np.mean(v < 0):.3f}, sessions {df.sid.nunique()}")
    for name, thr in rules.items():
        out = df[(df.change < thr) & (df.change < 0)]
        print(f"   {name}: threshold {thr:.4f}; {len(out)} outlier units with a decrease, from {out.sid.nunique()} sessions ({out.subject.nunique()} rats)")
    # F1 and F2 (readings of large-correlation-change-with-firing-change)
    f1 = (df.change.abs() > df.pre_sd)
    sm, ss = np.nanmean(v), np.nanstd(v)
    f2 = (df.change - sm).abs() > 3 * ss
    print(f"   fraction of sham units with a firing change under F1: {f1.mean():.3f}; under F2: {f2.mean():.3f}")
''', ["claim:fig3b-sham-no-increase"])

md(r'''
## fig3b-10hz-highest

> The 10 Hz condition gives the largest increase in response, significantly more than 125 Hz and 75 Hz.
''')

code(r'''
means = {c: np.nanmean(v) for c, v in gF.items()}
print("group means:", {k: round(v, 4) for k, v in means.items()}, "| highest:", max(means, key=means.get))
for fam_name, fam in (("B1 x21", 21), ("B2 x2", 2)):
    t = test_rows(gF, [("10", "125"), ("10", "75")], fam)
    print(fam_name); print(t[["a", "b", "mean_a", "mean_b", "p", "p_corr"]].to_string(index=False))
''', ["claim:fig3b-10hz-highest"])

md(r'''
## fig3b-75hz-least

> Among ultrasound conditions 75 Hz gives the least change in response, and it differs significantly only from sham and 10 Hz.
''')

code(r'''
srf_means = {c: means[c] for c in SRF}
print("SRF means:", {k: round(v, 4) for k, v in srf_means.items()}, "| lowest:", min(srf_means, key=srf_means.get))
for fam_name, fam in (("B1 x21", 21), ("B2 x5", 5)):
    t = test_rows(gF, [("75", c) for c in ("sham", "10", "50", "100", "125")], fam)
    t["significant"] = t.p_corr < 0.05
    print(fam_name); print(t[["a", "b", "mean_a", "mean_b", "p", "p_corr", "significant"]].to_string(index=False))
''', ["claim:fig3b-75hz-least"])

md(r'''
## fig3c-increase-duration

> The increase in response after ultrasound generally lasts 10 to 20 minutes, and occasionally for the rest of the session.

Per ultrasound session, the session mean over units of the elicited spikes in 5-min bins. E1: a bin is elevated when above the mean of the six pre-ultrasound bins plus their SD; E2: above their mean. Duration: from the end of ultrasound to the first post bin that is not elevated (a session elevated in every available post bin lasts to the end, counted at its last bin). Median over the sessions with an elevated first bin; expected 9 to 22 min.
''')

code(r'''
def durations(series_list, rule):
    rows = []
    for name, y in series_list:
        pre, post = y[:6], y[6:]
        post = post[np.isfinite(post)]
        if np.isfinite(pre).sum() < 3 or len(post) == 0:
            rows.append(dict(name=name, usable=False)); continue
        thr = np.nanmean(pre) + (np.nanstd(pre, ddof=1) if rule == "E1" else 0)
        up = post > thr
        if not up[0]:
            rows.append(dict(name=name, usable=True, first=False)); continue
        k = int(np.argmin(up)) if not up.all() else len(up)
        rows.append(dict(name=name, usable=True, first=True, duration=5 * k, to_end=bool(up.all()), bins=len(post)))
    return pd.DataFrame(rows)
series = [(f"{s['identifier']}", np.nanmean(s["el5"], axis=0)) for s in us_s]
for rule in ("E1", "E2"):
    d = durations(series, rule)
    f = d[d.get("first", False) == True]
    print(f"{rule}: sessions usable {int(d.usable.sum())} of {len(d)}; elevated first bin {len(f)}; "
          f"median duration {f.duration.median()} min; to the end {int(f.to_end.sum())}; "
          f"durations: {sorted(f.duration.tolist())}")
    print("   median over the sessions that end before the last bin:", f[~f.to_end].duration.median())
sham_series = [(s["identifier"], np.nanmean(s["el5"], axis=0)) for s in sham_main]
for rule in ("E1", "E2"):
    f = durations(sham_series, rule); f = f[f.get("first", False) == True]
    print(f"reference, sham sessions under {rule}: elevated first bin {len(f)} of {len(sham_series)}; median {f.duration.median()}; to the end {int(f.to_end.sum())}")
''', ["claim:fig3c-increase-duration"])
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/cells_d.py <<'PYEOF'
md(r'''
## Correlation change (Figure 4A)

The change in STTC (delta t 50 ms) of every pair of units of a session, 10 min after minus 10 min before the end of ultrasound, pooled over sessions per condition; group tests as for firing. Pairs with an undefined STTC (a unit with no spike in a window) are dropped.
''')

code(r'''
gC = groups_of(P)
print(summary(gC).round(4))
kwC = stats.kruskal(*[v[np.isfinite(v)] for v in gC.values()])
print("Kruskal-Wallis over six groups: H =", round(kwC.statistic, 2), "p =", f"{kwC.pvalue:.3g}")
P_all = pairs_df[pairs_df.sid.isin({s['sid'] for s in main_sessions(all_sham=True)})]
gC_all = groups_of(P_all)
print("variant, every sham copy: sham pairs", np.isfinite(gC_all['sham']).sum(), "mean", round(np.nanmean(gC_all['sham']), 4))
print("sham mean +- 3 SD (the dashed line of Figure 4A):", round(np.nanmean(gC['sham']) - 3 * np.nanstd(gC['sham']), 4), round(np.nanmean(gC['sham']) + 3 * np.nanstd(gC['sham']), 4))
ps = P.groupby(["condition", "sid"]).change.mean().reset_index()
print("\nmean pair change per session, by condition:")
print(ps.groupby("condition").change.describe().reindex(COND).round(4))
''', ["claim:fig4a-correlation-vs-sham", "claim:fig4a-direction-by-srf"])

md(r'''
## fig4a-correlation-vs-sham

> Every SRF except 10 Hz gives a significant average change in pairwise correlation compared with sham.
''')

code(r'''
for label, g in (("main", gC), ("every sham copy", gC_all)):
    for fam_name, fam in (("B1 x21", 21), ("B2 x5", 5)):
        t = test_rows(g, [(c, "sham") for c in SRF], fam)
        t["significant"] = t.p_corr < 0.05
        print(label, fam_name); print(t[["a", "b", "n_a", "n_b", "mean_a", "mean_b", "p", "p_corr", "significant"]].to_string(index=False))
''', ["claim:fig4a-correlation-vs-sham"])

md(r'''
## fig4a-100hz-highest

> The correlation change at 100 Hz is significantly higher than in every other condition.

The control group is not in the dataset, so five of the six comparisons can be made. B2 multiplies by 6, the comparisons the claim makes.
''')

code(r'''
for fam_name, fam in (("B1 x21", 21), ("B2 x6", 6)):
    t = test_rows(gC, [("100", c) for c in ("10", "50", "75", "125", "sham")], fam)
    t["higher_mean"] = t.mean_a > t.mean_b; t["higher_median"] = t.median_a > t.median_b; t["significant"] = t.p_corr < 0.05
    print(fam_name, "| (a) mean and significant:", int((t.higher_mean & t.significant).sum()), "of 5 | (b) median and significant:", int((t.higher_median & t.significant).sum()), "of 5")
    print(t[["a", "b", "mean_a", "mean_b", "median_a", "median_b", "p", "p_corr", "higher_mean", "higher_median", "significant"]].to_string(index=False))
''', ["claim:fig4a-100hz-highest"])

md(r'''
## fig4a-50hz-lowest

> The correlation change at 50 Hz is significantly lower than in every other condition except 10 Hz.

Control is not in the dataset: four of the five comparisons can be made (sham, 75, 100, 125). B2 multiplies by 6 (five comparisons and the one with 10 Hz).
''')

code(r'''
for fam_name, fam in (("B1 x21", 21), ("B2 x6", 6)):
    t = test_rows(gC, [("50", c) for c in ("sham", "75", "100", "125", "10")], fam)
    t["lower_and_significant"] = (t.mean_a < t.mean_b) & (t.p_corr < 0.05)
    print(fam_name, "| lower and significant against sham, 75, 100, 125:", int(t.lower_and_significant[:4].sum()), "of 4 | 10 Hz differs:", bool(t.p_corr.iloc[4] < 0.05))
    print(t[["a", "b", "mean_a", "mean_b", "p", "p_corr", "lower_and_significant"]].to_string(index=False))
''', ["claim:fig4a-50hz-lowest"])

md(r'''
## fig4a-direction-by-srf

> Correlation changes are generally positive at 75 Hz and above (75, 100 and 125 Hz) and generally negative at 50 Hz and below (50 and 10 Hz).
''')

code(r'''
want = {"10": -1, "50": -1, "75": 1, "100": 1, "125": 1}
sm = summary(gC)
ok = {c: bool(np.sign(sm.loc[c, "mean"]) == want[c]) for c in SRF}
print("sign of the mean as stated:", ok, "| holds in", sum(ok.values()), "of 5")
print(sm.loc[SRF, ["n", "mean", "median", "frac_pos"]].round(4))
print("per-session means with the stated sign:", {c: f"{(np.sign(ps[ps.condition == c].change) == want[c]).sum()} of {(ps.condition == c).sum()}" for c in SRF})
''', ["claim:fig4a-direction-by-srf"])

md(r'''
## fig4b-significant-change-ratio

> Among significant correlation changes, 125, 100 and 75 Hz show more positive than negative changes, and 50 and 10 Hz more negative than positive.

Readings S1 to S3, each with 10- and 5-min baseline bins; P1 pairs pooled over sessions, P2 mean over sessions of each session's fractions (sessions with no significant pair left out of P2).
''')

code(r'''
res = []
for rd in READINGS:
    for pool in ("P1", "P2"):
        row = dict(reading=rd, pooling=pool)
        for c in SRF:
            d = P[P.condition == c]
            if pool == "P1":
                pos, neg = (d[rd] > 0).sum(), (d[rd] < 0).sum()
                fpos = pos / (pos + neg) if pos + neg else np.nan
            else:
                g = d.groupby("sid")[rd].agg(lambda x: ((x > 0).sum(), (x < 0).sum()))
                fr = [p_ / (p_ + n_) for p_, n_ in g if p_ + n_ > 0]
                fpos = np.mean(fr) if fr else np.nan
            row[c] = round(fpos, 3)
        row["holds"] = sum((row[c] > 0.5) == (want[c] > 0) and row[c] != 0.5 for c in SRF)
        res.append(row)
res = pd.DataFrame(res)
print("fraction of significant changes that are positive, per SRF, and the number of SRFs with the stated majority:")
print(res.to_string(index=False))
print("significant pairs per SRF (P1 counts):", {rd: {c: int((P[P.condition == c][rd] != 0).sum()) for c in SRF} for rd in READINGS})
allp = {c: round(float(np.mean(P[P.condition == c].change.dropna() > 0)), 3) for c in SRF}
print("variant, all pairs without the threshold, fraction positive:", allp)
''', ["claim:fig4b-significant-change-ratio"])

md(r'''
## fig4-mixed-changes

> In most sessions of every condition there is a mix of positive and negative correlation changes.

Control is not in the dataset; six of the seven conditions are tested.
''')

code(r'''
out = []
for rd in ["all"] + READINGS:
    row = dict(reading=rd)
    for c in COND:
        d = P[P.condition == c]
        if rd == "all":
            g = d.dropna(subset=["change"]).groupby("sid").change.agg(lambda x: (x > 0).any() and (x < 0).any())
        else:
            g = d.groupby("sid")[rd].agg(lambda x: (x > 0).any() and (x < 0).any())
        row[c] = round(g.mean(), 3)
    row["conditions_over_half"] = sum(row[c] > 0.5 for c in COND)
    out.append(row)
print("fraction of sessions with at least one positive and one negative change:")
print(pd.DataFrame(out).to_string(index=False))
''', ["claim:fig4-mixed-changes"])
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/cells_e.py <<'PYEOF'
md(r'''
## fig4ce-correlation-duration

> Correlation changes last for the rest of the session in about half of the cases and for only 10 to 20 minutes in the others.

A case is a session's group of significantly increased, or of significantly decreased, pairs (readings S1 to S3 with 10- or 5-min baseline bins), followed by the group's mean STTC in 5-min bins (10-min bins as a variant). It has ended at the first post bin whose mean is (E1) back within the mean plus or minus SD of the pre-ultrasound bins of the same group, or (E2) back to or past their mean. Cases: (a) 50 Hz sessions, (b) all ultrasound sessions. Expected: fraction lasting to the last bin 0.45 to 0.55 (0.35 to 0.65 partial), median duration of the others 9 to 22 min.
''')

code(r'''
def case_series(s, rd, width):
    sig = tfus.significant(s, rd[:2], rd[3:])
    p = tfus.pair_values(s)
    ser = p["sttc5"] if width == 5 else p["sttc10"]
    out = []
    for sign in (1, -1):
        sel = sig == sign
        if sel.sum():
            out.append((sign, np.nanmean(ser[sel], axis=0)))
    return out
def case_duration(sign, y, width, rule):
    npre = int(30 / width)
    pre, post = y[:npre], y[npre:]
    post = post[np.isfinite(post)]
    if np.isfinite(pre).sum() < 2 or len(post) == 0:
        return None
    m, sd = np.nanmean(pre), np.nanstd(pre, ddof=1)
    ended = (np.abs(post - m) <= sd) if rule == "E1" else ((post <= m) if sign > 0 else (post >= m))
    if not ended.any():
        return dict(last=True, duration=width * len(post))
    return dict(last=False, duration=width * int(np.argmax(ended)))
rows = []
for rd in READINGS:
    for width in (5, 10):
        for rule in ("E1", "E2"):
            for case_set, ss in (("a 50 Hz", [s for s in us_s if s["condition"] == "50"]), ("b all ultrasound", us_s)):
                ds = [case_duration(sign, y, width, rule) for s in ss for sign, y in case_series(s, rd, width)]
                ds = [d for d in ds if d is not None]
                if not ds:
                    continue
                last = np.mean([d["last"] for d in ds])
                others = [d["duration"] for d in ds if not d["last"]]
                rows.append(dict(reading=rd, bins=width, rule=rule, cases=case_set, n=len(ds), frac_last=round(last, 3),
                                 median_others=np.median(others) if others else np.nan,
                                 full=bool(0.45 <= last <= 0.55 and others and 9 <= np.median(others) <= 22),
                                 partial=bool(0.35 <= last <= 0.65)))
dur = pd.DataFrame(rows)
print(dur.to_string(index=False))
print("readings meeting the full criterion:", int(dur.full.sum()), "of", len(dur), "| fraction within 0.35-0.65:", int(dur.partial.sum()))
print("main reading S1_10, 5-min bins, E1:"); print(dur[(dur.reading == "S1_10") & (dur.bins == 5) & (dur.rule == "E1")].to_string(index=False))
''', ["claim:fig4ce-correlation-duration"])

md(r'''
## fig4fh-few-neurons-drive-changes

> A few neurons account for most of the significant correlation changes; some neurons change their correlation strongly (STTC change above 0.1) with about 90% of the other neurons.

Hub: a unit whose absolute STTC change exceeds 0.1 with at least 81% of the session's other units (a pair with an undefined STTC counts as not exceeding).
''')

code(r'''
hub_rows = []
for s in us_s + sham_main:
    n = s["n_units"]
    if n < 3:
        continue
    ch = s["sttc_after"] - s["sttc_before"]
    big = np.nan_to_num(np.abs(ch), nan=0) > 0.1
    np.fill_diagonal(big, False)
    frac = big.sum(1) / (n - 1)
    hubs = np.nonzero(frac >= 0.81)[0]
    p = tfus.pair_values(s)
    row = dict(sid=s["sid"], identifier=s["identifier"], kind=s["kind"], condition=s["condition"], units=n, hubs=len(hubs),
               max_frac=round(frac.max(), 3))
    for rd in READINGS:
        sig = tfus.significant(s, rd[:2], rd[3:]) != 0
        with_hub = np.isin(p["i"], hubs) | np.isin(p["j"], hubs)
        row[rd] = round((sig & with_hub).sum() / sig.sum(), 3) if sig.sum() else np.nan
    hub_rows.append(row)
hub = pd.DataFrame(hub_rows)
print("sessions with a hub, per condition:", hub[hub.hubs > 0].groupby("condition").size().reindex(COND).fillna(0).astype(int).to_dict(),
      "of", hub.groupby("condition").size().reindex(COND).to_dict())
print("hubs' share of the units in sessions with a hub: median", round((hub[hub.hubs > 0].hubs / hub[hub.hubs > 0].units).median(), 3))
for rd in READINGS:
    ok = hub[(hub.hubs > 0) & (hub[rd] > 0.5) & (hub.kind == "us")]
    print(f"{rd}: sessions with a hub whose pairs are more than half of the significant pairs: 100 Hz {int((ok.condition == '100').sum())}, 50 Hz {int((ok.condition == '50').sum())}, all ultrasound {len(ok)}")
print(hub[hub.hubs > 0].to_string(index=False))
''', ["claim:fig4fh-few-neurons-drive-changes"])

md(r'''
## correlation-75hz-least

> The 75 Hz condition gives both the least average change in firing response and the least correlation change.
''')

code(r'''
firing_lowest = min(srf_means, key=srf_means.get)
corr_a = {c: abs(np.nanmean(gC[c])) for c in SRF}
corr_b = {c: np.nanmean(np.abs(gC[c])) for c in SRF}
print("firing: mean change per SRF", {k: round(v, 4) for k, v in srf_means.items()}, "| lowest:", firing_lowest)
print("(a) |mean pair change| per SRF", {k: round(v, 4) for k, v in corr_a.items()}, "| least:", min(corr_a, key=corr_a.get))
print("(b) mean |pair change| per SRF", {k: round(v, 4) for k, v in corr_b.items()}, "| least:", min(corr_b, key=corr_b.get))
''', ["claim:correlation-75hz-least"])

md(r'''
## large-correlation-change-with-firing-change

> Neurons with large correlation changes generally also had significant changes in firing response.

A neuron with a large correlation change is one in at least one significant pair (S1 to S3, 10- or 5-min bins). A significant firing change: F1, the absolute change exceeds the SD of the unit's elicited spikes over the six pre-ultrasound 5-min bins; F2, the change lies outside the sham group's mean plus or minus three SD. Ultrasound sessions only.
''')

code(r'''
sham_v = U[U.condition == "sham"].change
sh_m, sh_s = np.nanmean(sham_v), np.nanstd(sham_v)
Uu = U[U.kind == "us"].copy()
Uu["F1"] = Uu.change.abs() > Uu.pre_sd
Uu["F2"] = (Uu.change - sh_m).abs() > 3 * sh_s
rows = []
Pu = P[P.kind == "us"]
for rd in READINGS:
    sp = Pu[Pu[rd] != 0]
    inpair = set(zip(sp.sid, sp.i)) | set(zip(sp.sid, sp.j))
    mask = np.array([(a, b) in inpair for a, b in zip(Uu.sid, Uu.unit)])
    for F in ("F1", "F2"):
        a, b = Uu.loc[mask, F].mean(), Uu.loc[~mask, F].mean()
        rows.append(dict(reading=rd, firing=F, in_sig_pair=int(mask.sum()), others=int((~mask).sum()), frac_in_pair=round(a, 3),
                         frac_others=round(b, 3), holds=bool(a > 0.5 and a > b)))
lc = pd.DataFrame(rows)
print(lc.to_string(index=False))
print("readings that hold:", int(lc.holds.sum()), "of", len(lc))
''', ["claim:large-correlation-change-with-firing-change"])

md(r'''
## Claims not tested

- fig3b-control, control-vs-sham-firing, fig4a-control-only-100hz: no file or session is labelled as a control, and every file's identifier names an ultrasound SRF and sham (sanity table). The paper's five control sessions in three rats are not identifiable in the dataset.
- fig5-condition-levels-kept, fig5b-100hz-l3-above-l5, fig5c-50hz-no-layer-difference, fig5d-sham-l5-not-significant: the layer analysis needs each unit's depth along the probe. The files have no electrodes table and the units table has no column but the spike times (cell `finding-no-timing-or-depth`).
''')

code(r'''
print("total runtime", round((time.time() - T0) / 60, 1), "min; peak memory", round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2), "GB")
''')
PYEOF
cat > $TMPDIR/nb/build.py <<'PYEOF'
import nbformat, sys
exec(open('cells_a.py').read()); exec(open('cells_b.py').read()); exec(open('cells_c.py').read()); exec(open('cells_d.py').read()); exec(open('cells_e.py').read())
try: exec(open('cells_f.py').read())
except FileNotFoundError: pass
nb = nbformat.v4.new_notebook()
for kind, src, tags in CELLS:
    c = nbformat.v4.new_markdown_cell(src) if kind == "markdown" else nbformat.v4.new_code_cell(src)
    if tags: c.metadata["tags"] = tags
    nb.cells.append(c)
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbformat.write(nb, sys.argv[1])
PYEOF
cd $TMPDIR/nb && . ../venv/bin/activate && python build.py entries/ramachandran-2022/reproduce_ramachandran_2022.ipynb && cd entries/ramachandran-2022 && date -u && time jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --output-dir $TMPDIR/exec reproduce_ramachandran_2022.ipynb 2>&1 | tail -5
```

```
Thu Dec 10 03:08:55 UTC 2026
[32m   6608[39m     not_found = [38;5;28mlist[39m(ensure_index(key)[missing_mask.nonzero()[[32m0[39m]].unique())
[32m   6609[39m     [38;5;28;01mraise[39;00m [38;5;167;01mKeyError[39;00m([33mf[39m[33m"[39m[38;5;132;01m{[39;00mnot_found[38;5;132;01m}[39;00m[33m not in index[39m[33m"[39m)

[31mKeyError[39m: "None of [Index([-1, -1, -2, -1, -1, -1, -2, -2, -1, -2, -1, -2, -1, -1, -2, -2, -2, -1, -2, -2, -1, -2, -1], dtype='object')] are in the [columns]"


real	1m45.584s
user	0m47.223s
sys	0m1.604s
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; . $TMPDIR/venv/bin/activate; jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=3600 --output-dir $TMPDIR/exec reproduce_ramachandran_2022.ipynb 2>&1 | tail -1; python - <<'EOF'
import nbformat, os, re
nb=nbformat.read(os.environ['TMPDIR']+'/exec/reproduce_ramachandran_2022.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    for o in c.outputs:
        if o.output_type=='error': print('CELL',i,c.metadata.get('tags'),o.ename, o.evalue[:300]); print(re.sub(r'\x1b\[[0-9;]*m','','\n'.join(o.traceback[-3:]))[:1500])
EOF
```

```
[NbConvertApp] Writing 183341 bytes to /tmp/claude-1001/exec/reproduce_ramachandran_2022.ipynb
CELL 29 ['claim:fig3c-increase-duration'] KeyError "None of [Index([-1, -1, -2, -1, -1, -1, -2, -2, -1, -2, -1, -2, -1, -1, -2, -2, -2, -1, -2, -2, -1, -2, -1], dtype='object')] are in the [columns]"
File /tmp/claude-1001/venv/lib/python3.13/site-packages/pandas/core/indexes/base.py:6557, in Index._get_indexer_strict(self, key, axis_name)
   6554 else:
   6555     keyarr, indexer, new_indexer = self._reindex_non_unique(keyarr)  # type: ignore[arg-type]  # pyright: ignore[reportArgumentType]
-> 6557 self._raise_if_missing(keyarr, indexer, axis_name)
   6559 keyarr = self.take(indexer)
   6560 if lib.is_np_dtype(keyarr.dtype, "mM") or isinstance(
   6561     keyarr.dtype, DatetimeTZDtype
   6562 ):
   6563     # DTI/TDI.take can infer a freq in some cases when we dont want one

File /tmp/claude-1001/venv/lib/python3.13/site-packages/pandas/core/indexes/base.py:6606, in Index._raise_if_missing(self, key, indexer, axis_name)
   6604 if nmissing:
   6605     if nmissing == len(indexer):
-> 6606         raise KeyError(f"None of [{key}] are in the [{axis_name}]")
   6608     not_found = list(ensure_index(key)[missing_mask.nonzero()[0]].unique())
   6609     raise KeyError(f"{not_found} not in index")

KeyError: "None of [Index([-1, -1, -2, -1, -1, -1, -2, -2, -1, -2, -1, -2, -1, -1, -2, -2, -2, -1, -2, -2, -1, -2, -1], dtype='object')] are in the [columns]"
```

**Agent**

Only one error (object-dtype boolean). Fixing it and reading the outputs.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -i 's/f\[~f.to_end\].duration.median()/f[~f.to_end.astype(bool)].duration.median()/; s/int(f.to_end.sum())/int(f.to_end.astype(bool).sum())/g' cells_c.py; grep -n "to_end" cells_c.py | head; . ../venv/bin/activate; python - <<'EOF'
import nbformat, os, re
nb=nbformat.read(os.environ['TMPDIR']+'/exec/reproduce_ramachandran_2022.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    print('=== CELL',i,c.metadata.get('tags'))
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[:6000])
        elif o.output_type=='execute_result': print(o.data.get('text/plain','')[:3000])
EOF
```

```
<persisted-output>
Output too large (47.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8fa119ca-da1d-423f-9e42-357ced8be51f/tool-results/bg2mulymb.txt

Preview (first 2KB):
171:        rows.append(dict(name=name, usable=True, first=True, duration=5 * k, to_end=bool(up.all()), bins=len(post)))
178:          f"median duration {f.duration.median()} min; to the end {int(f.to_end.astype(bool).sum())}; "
180:    print("   median over the sessions that end before the last bin:", f[~f.to_end.astype(bool)].duration.median())
184:    print(f"reference, sham sessions under {rule}: elevated first bin {len(f)} of {len(sham_series)}; median {f.duration.median()}; to the end {int(f.to_end.astype(bool).sum())}")
=== CELL 1 None
dandiset 000173 version 0.220927.0404

118 assets; 59 distinct recordings; read in 48 s

=== CELL 2 ['version-compare']
versions on the archive: ['draft', '0.220820.1811', '0.220927.0404']

0.220820.1811: 118 assets; 0.220927.0404: 118 assets; identical paths and sizes: True

=== CELL 4 ['sanity']
units table columns: ['id', 'spike_times', 'spike_times_index'] | groups: {'acquisition': [], 'processing': [], 'intervals': [], 'stimulus/presentation': []} | electrodes table: False
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/=== CELL 8 /,/=== CELL 20 /p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8fa119ca-da1d-423f-9e42-357ced8be51f/tool-results/bg2mulymb.txt | grep -v "^ *[0-9]* *BH2[0-9]*_.*sham *\(us\|sham\) " | head -150
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following part requires approval: sed -n '/=== CELL 8 /,/=== CELL 20 /p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8fa119ca-da1d-423f-9e42-357ced8be51f/tool-results/bg2mulymb.txt
```

**Agent**

Reading that saved output with a shell command was denied (the file is outside the sandbox). I'll write the outputs to the scratch directory and read them there instead.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > show.py <<'EOF'
import nbformat, os, sys
nb=nbformat.read(os.environ['TMPDIR']+'/exec/reproduce_ramachandran_2022.ipynb',4)
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for i,c in enumerate(nb.cells):
    if c.cell_type!='code' or not (lo<=i<=hi): continue
    print('=== CELL',i,c.metadata.get('tags'))
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[:int(sys.argv[3]) if len(sys.argv)>3 else 8000])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue[:300])
EOF
python show.py 5 14 | grep -v "^ *[0-9]* *BH[0-9]*_[0-9]*sham *\(us\|sham\) " | cut -c1-260
```

```
=== CELL 6 ['finding-duplicate-assets']
118 assets hold 59 distinct sets of spike times; 58 of them are deposited more than once
  {'BH243_100sham'} ['sub-BH243/sub-BH243.nwb', 'sub-BH243/sub-BH243_ses-20211103_obj-1dppqzr.nwb', 'sub-BH243/sub-BH243_ses-20211103_obj-zp74wq.nwb']
  {'BH243_50sham'} ['sub-BH243/sub-BH243_ses-20211103_obj-1okdjl.nwb', 'sub-BH243/sub-BH243_ses-20211103_obj-hmtn3m.nwb']
  {'BH245_50sham'} ['sub-BH245/sub-BH245_ses-20211103_obj-1epads6.nwb', 'sub-BH245/sub-BH245_ses-20211104_obj-7960l3.nwb']
  {'BH245_100sham'} ['sub-BH245/sub-BH245_ses-20211103_obj-9xn76d.nwb', 'sub-BH245/sub-BH245_ses-20211104_obj-aa165m.nwb']
  {'BH246_50sham'} ['sub-BH246/sub-BH246_ses-20211103_obj-3g55tj.nwb', 'sub-BH246/sub-BH246_ses-20211105_obj-1125ny5.nwb']
  {'BH246_100sham'} ['sub-BH246/sub-BH246_ses-20211103_obj-4u4gpn.nwb', 'sub-BH246/sub-BH246_ses-20211105_obj-118vu8x.nwb']
  ... (all 58 listed in the sanity table, column copies)

=== CELL 7 ['finding-no-timing-or-depth']
sub-BH243/sub-BH243.nwb | units columns: ['id', 'spike_times', 'spike_times_index'] | groups: {'acquisition': [], 'processing': [], 'intervals': [], 'stimulus/presentation': []} | electrodes: False
sub-BH301/sub-BH301_ses-20211103_obj-1i3mh4n.nwb | units columns: ['id', 'spike_times', 'spike_times_index'] | groups: {'acquisition': [], 'processing': [], 'intervals': [], 'stimulus/presentation': []} | electrodes: False
files with any interval, stimulus, acquisition or processing data: 0 of 118

=== CELL 8 ['finding-sham-shared']
BH249_100sham vs BH249_125sham: lag -73.7362 s; fraction of spikes on the same sample: min 0-80 0.002, min 95-175 0.275; chance (lag + 1 s) 0.002

BH249_100sham vs BH249_50sham: lag -1967.8916 s; fraction of spikes on the same sample: min 0-80 0.001, min 95-175 0.290; chance (lag + 1 s) 0.002

[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; python show.py 15 60 3500 | cut -c1-250
```

```
=== CELL 15 None
units: 1478 | units with no elicited value: 0
pairs: 19632 | pairs with an undefined STTC (a unit silent in a window): 194
elicited spikes before: range -0.692 to 20.567 | change: range -5.014 to 6.765
STTC before: range -0.478 to 0.993 | change: range -0.909 to 0.833

/tmp/claude-1001/venv/lib/python3.13/site-packages/numpy/lib/_nanfunctions_impl.py:1998: RuntimeWarning: Degrees of freedom <= 0 for slice.
  var = nanvar(a, axis=axis, dtype=dtype, out=out, ddof=ddof,
entries/ramachandran-2022/tfus.py:461: RuntimeWarning: Mean of empty slice
  sd = np.full(len(p["change"]), np.nanstd(np.nanmean(pre, axis=0), ddof=1))

=== CELL 17 ['claim:fig3a-psth-shape']
bin 5 ms: average shape holds: False; {'first': (0, 99)}
   baseline-subtracted average, spikes per trial per bin, 0-0.5 s: [0.0065, 0.0883, 0.1101, 0.0218, 0.0075, 0.0055, 0.0045, 0.0039, 0.0042, 0.0033, 0.0031, 0.004, 0.0048, 0.0068, 0.0083, 0.0099, 0.0121, 0.012, 0.0119, 0.0114, 0.0104, 0.0098, 0.009, 0
   units with the shape: 630 of 1468 (42.9%)
bin 10 ms: average shape holds: False; {'first': (0, 49)}
   baseline-subtracted average, spikes per trial per bin, 0-0.5 s: [0.0948, 0.1319, 0.013, 0.0085, 0.0076, 0.0071, 0.0116, 0.0182, 0.024, 0.0233, 0.0202, 0.0184, 0.018, 0.0173, 0.0143, 0.0145, 0.0141, 0.0142, 0.015, 0.0141, 0.0147, 0.0153, 0.0144, 0.
   units with the shape: 559 of 1468 (38.1%)
bin 20 ms: average shape holds: False; {'first': (0, 24)}
   baseline-subtracted average, spikes per trial per bin, 0-0.5 s: [0.2267, 0.0215, 0.0147, 0.0298, 0.0473, 0.0386, 0.0353, 0.0287, 0.0283, 0.0291, 0.03, 0.0281, 0.0242, 0.0195, 0.0194, 0.0221, 0.0202, 0.0209, 0.0226, 0.0239, 0.0239, 0.0227, 0.0224, 
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/nb; python3 - <<'EOF'
s=open('cells_b.py').read()
old='''for i, s in enumerate(sessions):
    s["sid"] = i'''
new='''# A session is kept when it has the paper's 120 trials on both sides and 10 min of recording on both sides of the
# end of ultrasound (the STTC windows); the others are listed.
short = [(s["identifier"], s["kind"], s["n_before"], s["n_after"], round((s["offset"] - s["pre_block"][0]) / 60, 1),
          round((s["post_block"][1] - s["offset"]) / 60, 1)) for s in sessions
         if s["n_before"] < 120 or s["n_after"] < 120 or s["offset"] - s["pre_block"][0] < 600 or s["post_block"][1] - s["offset"] < 600]
print("sessions left out for fewer than 120 trials or 10 min on a side (identifier, kind, trials before, after, block minutes before, after):")
for row in short:
    print("  ", row)
sessions = [s for s in sessions if not (s["n_before"] < 120 or s["n_after"] < 120 or s["offset"] - s["pre_block"][0] < 600
                                        or s["post_block"][1] - s["offset"] < 600)]
for i, s in enumerate(sessions):
    s["sid"] = i'''
assert old in s; s=s.replace(old,new)
s=s.replace('print("trials before / after: min", cnt.n_before.min(), cnt.n_after.min(), "max", cnt.n_before.max(), cnt.n_after.max())\n','')
s=s.replace('''excluded = [(r["identifier"], k) for r in recs for k in ("us", "sham")
            if not any(s["file"] == r["path"] and s["kind"] == k for s in sessions)]
print("left out (no end of ultrasound found):", excluded)''','''excluded = [(r["identifier"], k) for r in recs for k in ("us", "sham")
            if not any(s["file"] == r["path"] and s["kind"] == k for s in sessions)]
print("all sessions left out (no end of ultrasound found, or short):", len(excluded), excluded)
print("ultrasound sessions kept by SRF:", collections.Counter(s["condition"] for s in us_s), "| of the files' labels:", collections.Counter(tfus.condition_of(r["identifier"]) for r in recs))''')
open('cells_b.py','w').write(s)
a=open('cells_a.py').read()
a=a.replace('''import collections, time, resource
import numpy as np''','''import collections, time, resource, warnings
import numpy as np''')
a=a.replace('''pd.set_option("display.width", 200)''','''warnings.filterwarnings("ignore", message="Mean of empty slice")
warnings.filterwarnings("ignore", message="Degrees of freedom <= 0")
pd.set_option("display.width", 200)''')
a+='''
code(r\'\'\'
# The asset paths carry a session date that is not the file's session_start_time: one of the two copies of every
# recording is filed under ses-20211103, whatever the rat.
mism = [(f["path"], f["start"][:10]) for f in files if "_ses-" in f["path"]
        and f["path"].split("_ses-")[1][:8] != f["start"][:10].replace("-", "")]
print(len(mism), "of", len(files), "assets have a path date that differs from session_start_time; first five:")
for p in mism[:5]:
    print("  ", p)
print("path dates of these:", collections.Counter(p.split("_ses-")[1][:8] for p, _ in mism).most_common(3))
\'\'\', ["finding-path-dates"])

code(r\'\'\'
# The dataset's condition counts differ from the paper's, and it holds no control session.
lab = collections.Counter(tfus.condition_of(r["identifier"]) for r in recs)
print("distinct recordings by the SRF in their identifier:", dict(lab), "| rats:", len({r["subject"] for r in recs}))
print("paper (Methods, Setup and Experimental Design): 15 at 50 Hz, 15 at 100 Hz, 10 at 10, 75 and 125 Hz; 30 sham; 5 control in three rats")
print("identifiers naming a control or baseline session:", [r["identifier"] for r in recs if "control" in r["identifier"].lower() or "base" in r["identifier"].lower()])
\'\'\', ["finding-condition-counts"])
'''
open('cells_a.py','w').write(a)
c=open('cells_c.py').read()
c=c.replace('''    f = d[d.get("first", False) == True]''','''    f = d[d["first"].fillna(False).astype(bool)] if "first" in d else d.iloc[:0]''')
c=c.replace('''    f = durations(sham_series, rule); f = f[f.get("first", False) == True]''','''    f = durations(sham_series, rule); f = f[f["first"].fillna(False).astype(bool)]''')
open('cells_c.py','w').write(c)
EOF
grep -n 'f\["first"\]\|d\["first"\]' cells_c.py
```

```
Thu Dec 10 03:13:22 UTC 2026
176:    f = d[d["first"].fillna(False).astype(bool)] if "first" in d else d.iloc[:0]
183:    f = durations(sham_series, rule); f = f[f["first"].fillna(False).astype(bool)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && . ../venv/bin/activate && python build.py entries/ramachandran-2022/reproduce_ramachandran_2022.ipynb && cd entries/ramachandran-2022 && jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=3600 --output-dir $TMPDIR/exec reproduce_ramachandran_2022.ipynb 2>&1 | tail -1; cd $TMPDIR; python show.py 9 60 4000 | grep -v "^ *[0-9]* *BH[0-9]*_[0-9]*sham " | grep -v "^ *S[123]_\(10\|5\) *\(5\|10\) *E[12] *a 50" | cut -c1-220
```

```
[NbConvertApp] Writing 182996 bytes to /tmp/claude-1001/exec/reproduce_ramachandran_2022.ipynb
=== CELL 9 ['finding-path-dates']
56 of 118 assets have a path date that differs from session_start_time; first five:
   ('sub-BH267/sub-BH267_ses-20211103_obj-d7sy44.nwb', '2021-11-19')
   ('sub-BH267/sub-BH267_ses-20211103_obj-4umqo9.nwb', '2021-11-19')
   ('sub-BH249/sub-BH249_ses-20211103_obj-1a3enbi.nwb', '2021-11-08')
   ('sub-BH249/sub-BH249_ses-20211103_obj-101glrx.nwb', '2021-11-08')
   ('sub-BH249/sub-BH249_ses-20211103_obj-b5y5m6.nwb', '2021-11-08')
path dates of these: [('20211103', 55), ('20211021', 1)]

=== CELL 10 ['finding-condition-counts']
distinct recordings by the SRF in their identifier: {'100': 16, '50': 13, '125': 10, '10': 10, '75': 10} | rats: 30
paper (Methods, Setup and Experimental Design): 15 at 50 Hz, 15 at 100 Hz, 10 at 10, 75 and 125 Hz; 30 sham; 5 control in three rats
identifiers naming a control or baseline session: []

=== CELL 12 None
       identifier  T_min  shared_from_min  shared_frac  chance  us_end_min  sham_start_min  sham_us_end_min                                                                                                                 
=== CELL 14 None
population spikes per trial, 0-0.5 s after the recovered stimulus vs 2.5-3.0 s after (median over sessions): 19.77 vs 2.98 | sessions where the first is larger: 97 of 99
before the join, spikes within 50 ms of the pre phase vs the post phase (median): 5.9 vs 0.84 | larger at pre phase in 96 of 99
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python3 - <<'EOF'
s=open('cells_b.py').read()
old_start=s.index('# A session is kept when it has')
old_end=s.index('print("computed in"')
new='''# A session is kept when it has the paper's 120 trials on both sides and 10 min of recording on both sides of the
# end of ultrasound (the STTC windows); the others are listed, and kept in the variant "all sessions".
def is_full(s):
    return not (s["n_before"] < 120 or s["n_after"] < 120 or s["offset"] - s["pre_block"][0] < 600 or s["post_block"][1] - s["offset"] < 600)
print("sessions left out for fewer than 120 trials or 10 min on a side (identifier, kind, trials before, after, block minutes before, after):")
for s in sessions:
    if not is_full(s):
        print("  ", (s["identifier"], s["kind"], s["n_before"], s["n_after"], round((s["offset"] - s["pre_block"][0]) / 60, 1),
                     round((s["post_block"][1] - s["offset"]) / 60, 1)))
sessions_all = sessions
for i, s in enumerate(sessions_all):
    s["sid"] = i; s["full"] = is_full(s)
sessions = [s for s in sessions_all if s["full"]]
def pick(sess):
    us = [s for s in sess if s["kind"] == "us"]
    sh_all = [s for s in sess if s["kind"] == "sham"]
    sh_main, seen = [], set()
    for s in sorted(sh_all, key=lambda s: s["file"]):
        if s["subject"] not in seen:
            sh_main.append(s); seen.add(s["subject"])
    return us, sh_main, sh_all
us_s, sham_main, sham_all = pick(sessions)
us_v, sham_main_v, _ = pick(sessions_all)
'''
s=s[:old_start]+new+s[old_end:]
# remove old us_s/sham lines
old='''us_s = [s for s in sessions if s["kind"] == "us"]
sham_all = [s for s in sessions if s["kind"] == "sham"]
sham_main, seen = [], set()
for s in sorted(sham_all, key=lambda s: s["file"]):
    if s["subject"] not in seen:
        sham_main.append(s); seen.add(s["subject"])
'''
assert old in s; s=s.replace(old,'')
s=s.replace('''for s in sessions:
    for u in range(s["n_units"]):''','''for s in sessions_all:
    for u in range(s["n_units"]):''')
s=s.replace('''main_ids = {s["sid"] for s in main_sessions()}''','''main_ids = {s["sid"] for s in main_sessions()}
var_ids = {s["sid"] for s in us_v + sham_main_v}
U_v, P_v = units_df[units_df.sid.isin(var_ids)], pairs_df[pairs_df.sid.isin(var_ids)]''')
s+='''
md(r\'\'\'
### Variant: all sessions with an end of ultrasound

The main analysis keeps sessions with the paper's 120 trials and 10 min of recording on each side. This variant keeps every session where the end of ultrasound was found (windows as long as the blocks allow). It is shown for the group claims, as the session selection is a choice of this attempt.
\'\'\')

code(r\'\'\'
def gtab(df, pairs, fam):
    _, rows = tfus.group_tests({c: df.loc[df.condition == c, "change"].to_numpy(float) for c in COND}, pairs, fam)
    t = pd.DataFrame(rows); return t[["a", "b", "n_a", "n_b", "mean_a", "mean_b", "p", "p_corr"]]
print("sessions per condition:", collections.Counter(s["condition"] for s in us_v + sham_main_v))
print("FIRING, all sessions; means:", U_v.groupby("condition").change.mean().reindex(COND).round(4).to_dict())
print(gtab(U_v, [(c, "sham") for c in SRF] + [("10", "125"), ("10", "75"), ("75", "10"), ("75", "50"), ("75", "100"), ("75", "125")], 21).to_string(index=False))
print("\\nCORRELATION, all sessions; means:", P_v.groupby("condition").change.mean().reindex(COND).round(4).to_dict())
print(gtab(P_v, [(c, "sham") for c in SRF] + [("100", c) for c in ("10", "50", "75", "125")] + [("50", c) for c in ("75", "125", "10")], 21).to_string(index=False))
\'\'\', ["variant-all-sessions"])
'''
open('cells_b.py','w').write(s)
EOF
grep -n "sessions = \[\]" cells_b.py; grep -n "s\[\"sid\"\] = i$" cells_b.py
```

```
Traceback (most recent call last):
  File "<stdin>", line 37, in <module>
AssertionError
93:sessions = []
110:    s["sid"] = i
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -n 88,140p cells_b.py
```

```
The sham recording of each animal is in two or three files, sorted separately. The main analysis counts it once per animal, from the first of the animal's files (in path order) where its end of ultrasound is found; a variant pools every copy, which is what an analysis that takes each file as a session would do.
''')

code(r'''
t1 = time.time()
sessions = []
for r in recs:
    for kind in ("us", "sham"):
        s = tfus.analyse_session(r, layouts[r["path"]], kind)
        if s is not None:
            sessions.append(s)
# A session is kept when it has the paper's 120 trials on both sides and 10 min of recording on both sides of the
# end of ultrasound (the STTC windows); the others are listed.
short = [(s["identifier"], s["kind"], s["n_before"], s["n_after"], round((s["offset"] - s["pre_block"][0]) / 60, 1),
          round((s["post_block"][1] - s["offset"]) / 60, 1)) for s in sessions
         if s["n_before"] < 120 or s["n_after"] < 120 or s["offset"] - s["pre_block"][0] < 600 or s["post_block"][1] - s["offset"] < 600]
print("sessions left out for fewer than 120 trials or 10 min on a side (identifier, kind, trials before, after, block minutes before, after):")
for row in short:
    print("  ", row)
sessions = [s for s in sessions if not (s["n_before"] < 120 or s["n_after"] < 120 or s["offset"] - s["pre_block"][0] < 600
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python3 - <<'EOF'
s=open('cells_b.py').read()
old_start=s.index('# A session is kept when it has')
old_end=s.index('print("computed in"')
new='''# A session is kept when it has the paper's 120 trials on both sides and 10 min of recording on both sides of the
# end of ultrasound (the STTC windows); the others are listed, and kept in the variant "all sessions".
def is_full(s):
    return not (s["n_before"] < 120 or s["n_after"] < 120 or s["offset"] - s["pre_block"][0] < 600 or s["post_block"][1] - s["offset"] < 600)
print("sessions left out for fewer than 120 trials or 10 min on a side (identifier, kind, trials before, after, block minutes before, after):")
for s in sessions:
    if not is_full(s):
        print("  ", (s["identifier"], s["kind"], s["n_before"], s["n_after"], round((s["offset"] - s["pre_block"][0]) / 60, 1),
                     round((s["post_block"][1] - s["offset"]) / 60, 1)))
sessions_all = sessions
for i, s in enumerate(sessions_all):
    s["sid"] = i; s["full"] = is_full(s)
sessions = [s for s in sessions_all if s["full"]]
def pick(sess):
    us = [s for s in sess if s["kind"] == "us"]
    sh_all = [s for s in sess if s["kind"] == "sham"]
    sh_main, seen = [], set()
    for s in sorted(sh_all, key=lambda s: s["file"]):
        if s["subject"] not in seen:
            sh_main.append(s); seen.add(s["subject"])
    return us, sh_main, sh_all
us_s, sham_main, sham_all = pick(sessions)
us_v, sham_main_v, _ = pick(sessions_all)
'''
s=s[:old_start]+new+s[old_end:]
s=s.replace('''for s in sessions:
    for u in range(s["n_units"]):''','''for s in sessions_all:
    for u in range(s["n_units"]):''')
s=s.replace('''main_ids = {s["sid"] for s in main_sessions()}''','''main_ids = {s["sid"] for s in main_sessions()}
var_ids = {s["sid"] for s in us_v + sham_main_v}
U_v, P_v = units_df[units_df.sid.isin(var_ids)], pairs_df[pairs_df.sid.isin(var_ids)]''')
s+='''
md(r\'\'\'
### Variant: all sessions with an end of ultrasound

The main analysis keeps sessions with the paper's 120 trials and 10 min of recording on each side. This variant keeps every session where the end of ultrasound was found (windows as long as the blocks allow). It is shown for the group claims, as the session selection is a choice of this attempt.
\'\'\')

code(r\'\'\'
def gtab(df, pairs, fam):
    _, rows = tfus.group_tests({c: df.loc[df.condition == c, "change"].to_numpy(float) for c in COND}, pairs, fam)
    t = pd.DataFrame(rows); return t[["a", "b", "n_a", "n_b", "mean_a", "mean_b", "p", "p_corr"]]
print("sessions per condition:", collections.Counter(s["condition"] for s in us_v + sham_main_v))
print("FIRING, all sessions; means:", U_v.groupby("condition").change.mean().reindex(COND).round(4).to_dict())
print(gtab(U_v, [(c, "sham") for c in SRF] + [("10", "125"), ("10", "75"), ("75", "10"), ("75", "50"), ("75", "100"), ("75", "125")], 21).to_string(index=False))
print("\\nCORRELATION, all sessions; means:", P_v.groupby("condition").change.mean().reindex(COND).round(4).to_dict())
print(gtab(P_v, [(c, "sham") for c in SRF] + [("100", c) for c in ("10", "50", "75", "125")] + [("50", c) for c in ("75", "125", "10")], 21).to_string(index=False))
\'\'\', ["variant-all-sessions"])
'''
open('cells_b.py','w').write(s)
EOF
. ../venv/bin/activate && python build.py entries/ramachandran-2022/reproduce_ramachandran_2022.ipynb && cd entries/ramachandran-2022 && jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=3600 --output-dir $TMPDIR/exec reproduce_ramachandran_2022.ipynb 2>&1 | tail -1; cd $TMPDIR; python show.py 16 22 4000 | grep -v "^ *[0-9]* *BH[0-9]*_[0-9]*sham " | cut -c1-200
```

```
[NbConvertApp] Writing 187634 bytes to /tmp/claude-1001/exec/reproduce_ramachandran_2022.ipynb
=== CELL 16 None
sessions left out for fewer than 120 trials or 10 min on a side (identifier, kind, trials before, after, block minutes before, after):
   ('BH245_50sham', 'us', 83, 120, 6.9, 59.1)
   ('BH245_100sham', 'us', 107, 120, 8.9, 60.7)
   ('BH248_100sham', 'us', 120, 55, 19.8, 4.6)
   ('BH248_50sham', 'us', 120, 56, 18.2, 4.7)
   ('BH248_50sham', 'sham', 120, 57, 14.2, 4.8)
   ('BH251_50sham', 'us', 120, 17, 31.7, 1.4)
   ('BH253_100sham', 'us', 120, 38, 30.5, 3.2)
   ('BH253_100sham', 'sham', 47, 111, 3.9, 9.2)
   ('BH253_10sham', 'us', 120, 111, 30.2, 9.2)
   ('BH253_10sham', 'sham', 120, 74, 31.8, 6.2)
   ('BH256_75sham', 'us', 120, 107, 14.7, 8.9)
   ('BH264_75sham', 'us', 112, 120, 9.3, 59.3)
   ('BH269_125sham', 'us', 79, 120, 6.6, 60.6)
   ('BH274_10sham', 'sham', 108, 84, 9.0, 7.0)
   ('BH275_75sham', 'sham', 120, 13, 34.8, 1.1)
   ('BH279_100sham', 'us', 120, 96, 28.8, 8.0)
   ('BH279_100sham', 'sham', 120, 108, 15.2, 9.0)
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/nb/results.py <<'PYEOF'
RESULTS = {
"fig3a-psth-shape": "**Result: not reproduced.** The average PSTH over 1,192 units shows a burst in the first 20 ms (0.15 spikes per trial in the 10-20 ms bin), a trough at 20-60 ms and a second, lower and longer wave peaking near 80-90 ms (0.024), but the trough stays above baseline (0.005 at its lowest with 10 ms bins, 0.002 with 5 ms bins), so the criterion's bins at or below baseline are not there with 5, 10 or 20 ms bins. The full shape holds for 44%, 40% and 32% of single units (5, 10 and 20 ms bins), and for the 10 Hz sessions' average.",
"fig3b-ultrasound-increase-vs-sham": "**Result: reproduced.** The mean change in elicited spikes is positive at every SRF (0.03 at 50 Hz to 0.30 at 10 Hz) and below zero in sham (-0.092), and every SRF differs from sham after correction under B1 (corrected p from 8.1e-14 at 100 Hz to 2.2e-3 at 50 Hz) and B2. Only 100 Hz has p below the paper's 1e-13 (uncorrected 3.8e-15). Pooling every sham copy, 50 Hz no longer differs under B1 (corrected p 0.10). With all sessions (variant) all five differ under B1.",
"fig3b-sham-no-increase": "**Result: reproduced.** The sham mean change is -0.092 (median -0.058, 433 units, 22 sessions). Outlier units with a decrease come from 3 sessions in 3 rats under O1 (5 units below -1.46) and from 4 sessions in 4 rats under O2 (8 units). The share of sham units with a firing change is 0.54 under F1 and 0.018 under F2, so whether most do not change depends on the reading; the claims file leaves that part unjudged.",
"fig3b-10hz-highest": "**Result: not reproduced.** 10 Hz has the highest mean change (0.30, against 0.14 to 0.20 at the other SRFs), but it is not significantly above 125 Hz (uncorrected p 0.025, corrected 0.52 under B1 and 0.049 under B2) and not above 75 Hz (p 0.47). The criterion needs both tests; the 75 Hz test fails under both families.",
"fig3b-75hz-least": "**Result: not reproduced.** 75 Hz is not the SRF with the least change: 50 Hz is lowest (0.03) and 75 Hz is third lowest of five (0.18). 75 Hz differs from sham (corrected p 4.4e-10) but not from 10 Hz (p 0.47), and it differs from 50 Hz (corrected p 0.016 under B1). In the all-sessions variant 125 Hz is lowest.",
"fig3c-increase-duration": "**Result: reproduced.** Of 37 usable ultrasound sessions, 22 have an elevated first post-ultrasound bin under E1; their median duration is 10 min and 10 stay elevated to the last bin. Under E2, 29 sessions, median 20 min, 15 to the last bin. Both medians fall in 9 to 22 min. For reference, 4 of 22 sham sessions have an elevated first bin under E1.",
"fig4a-correlation-vs-sham": "**Result: not reproduced.** 50, 100 and 125 Hz differ from sham after correction (corrected p 1.2e-11 to 1.2e-38 under B1), but 75 Hz does not (mean 0.0065 against 0.0004, p 0.55), and 10 Hz does (corrected p 0.043 under B1, 0.010 under B2). With all sessions (variant), 75 Hz differs (corrected p 1.9e-16) and 10 Hz does not under B1 (0.11), which matches the claim; the outcome rests on the session selection.",
"fig4a-100hz-highest": "**Result: partially reproduced.** 100 Hz has the highest mean (0.030) and median (0.020) pair change, and differs from 10 Hz, 50 Hz, 75 Hz and sham (corrected p 2.2e-13 or smaller under B1), but not from 125 Hz (uncorrected p 0.042, corrected 0.87 under B1 and 0.25 under B2). That is four of the five groups the dataset holds; control, the sixth, is not in the dataset. With all sessions (variant) 100 Hz differs from all five.",
"fig4a-50hz-lowest": "**Result: partially reproduced.** 50 Hz has a lower mean change (-0.016) than sham, 75, 100 and 125 Hz and differs from each (corrected p 4.6e-9 or smaller under B1), and does not differ from 10 Hz (p 0.55), as reading (a) has it. Four of the five comparisons the claim makes can be run; control is not in the dataset.",
"fig4a-direction-by-srf": "**Result: reproduced.** The mean pair change is negative at 10 Hz (-0.013) and 50 Hz (-0.016) and positive at 75 Hz (0.0065), 100 Hz (0.030) and 125 Hz (0.023); the fraction of positive pairs is 0.48, 0.44, 0.51, 0.60 and 0.57. The 75 Hz mean and median (0.0008) are close to 0, and the per-session means have the stated sign in 3 of 8, 3 of 8, 3 of 6, 9 of 12 and 5 of 7 sessions.",
"fig4b-significant-change-ratio": "**Result: reproduced.** With pairs pooled (P1), every reading S1 to S3 with 10- or 5-min baseline bins gives the stated majority at all five SRFs (for S1 with 10-min bins, fraction positive 0.49 at 10 Hz, 0.37 at 50 Hz, 0.70, 0.70 and 0.68 at 75, 100 and 125 Hz). With session means (P2) four or five SRFs hold; 10 Hz is the one that fails there.",
"fig4-mixed-changes": "**Result: partially reproduced.** Counting all pair changes (b), every session has both signs in more than half of the sessions of each of the six conditions the dataset holds (fractions 0.86 to 1.00); with significant changes (a), all six hold under S1 or S2 with 5-min baseline bins (0.63 to 0.88). The criterion asks for seven conditions; control is not in the dataset.",
"fig4ce-correlation-duration": "**Result: reproduced.** With the cases taken as all ultrasound sessions (b), 5-min bins and rule E1, the fraction of significant-pair groups lasting to the last bin is 0.508 (S1, 10-min baseline, 59 cases), 0.500 (S2) and 0.52 to 0.54 with 5-min baselines, with a median duration of the others of 10 min; 6 of 48 readings meet the full criterion. With the 50 Hz sessions only (a) the fraction is 0.67 to 0.87, outside even the partial band.",
"fig4fh-few-neurons-drive-changes": "**Result: reproduced.** Hub units (absolute STTC change above 0.1 with at least 81% of the other units) are found in 4 of 12 100 Hz and 3 of 8 50 Hz sessions, and in 3 of 22 sham sessions; hubs are a median 12% of the units of those sessions. Under reading S3, hub pairs are more than half of the significant pairs in 4 100 Hz sessions and 1 50 Hz session, as the criterion needs; under S1 and S2 no 50 Hz session qualifies.",
"correlation-75hz-least": "**Result: partially reproduced.** 75 Hz has the least correlation change of the five SRFs under both readings (|mean| 0.0065; mean |change| 0.048), but not the least firing change, which is at 50 Hz (0.03 against 0.18 at 75 Hz).",
"large-correlation-change-with-firing-change": "**Result: reproduced.** Under F1, 0.56 to 0.58 of the units in a significant pair have a firing change, against 0.36 to 0.45 of the other units of the same ultrasound sessions, for every reading S1 to S3. Under F2 only 2% to 3% do, so the outcome rests on F1, a reading the paper does not state.",
}
PYEOF
cat >> $TMPDIR/nb/build.py <<'PYEOF'
PYEOF
python3 - <<'EOF'
import os
p=os.environ['TMPDIR']+'/nb/build.py'
s=open(p).read()
s=s.replace('''nb = nbformat.v4.new_notebook()
for kind, src, tags in CELLS:''','''exec(open('results.py').read())
OUT = []
for kind, src, tags in CELLS:
    OUT.append((kind, src, tags))
    claim_tags = [t[6:] for t in tags if t.startswith("claim:")]
    if kind == "code" and len(claim_tags) == 1 and claim_tags[0] in RESULTS:
        OUT.append(("markdown", RESULTS[claim_tags[0]], []))
nb = nbformat.v4.new_notebook()
for kind, src, tags in OUT:''')
open(p,'w').write(s)
EOF
echo done
```

```
Thu Dec 10 03:17:57 UTC 2026
done
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python3 - <<'EOF'
s=open('results.py').read()
s=s.replace("four or five SRFs hold; 10 Hz is the one that fails there.","four or five SRFs hold; 10 Hz or 50 Hz is the one that fails there.")
s=s.replace("(0.63 to 0.88)","(0.62 to 0.88)")
s=s.replace("against 0.36 to 0.45 of the other units","against 0.36 to 0.46 of the other units")
open('results.py','w').write(s)
EOF
cat > cells_f.py <<'PYEOF'
md(r'''
## Summary

| claim | outcome | main numbers |
|---|---|---|
| fig3a-psth-shape | not reproduced | burst, trough and second wave present, but the trough stays above baseline (5, 10, 20 ms bins) |
| fig3b-ultrasound-increase-vs-sham | reproduced | all five SRFs above sham, corrected p up to 2.2e-3 |
| fig3b-sham-no-increase | reproduced | sham mean -0.092; outliers in 3 or 4 sessions |
| fig3b-10hz-highest | not reproduced | 10 Hz highest, not significantly above 125 or 75 Hz |
| fig3b-75hz-least | not reproduced | 50 Hz lowest; 75 Hz third lowest |
| fig3b-control | blocked (data_missing) | no control sessions |
| control-vs-sham-firing | blocked (data_missing) | no control sessions |
| fig3c-increase-duration | reproduced | median 10 min (E1) or 20 min (E2); 10 or 15 sessions to the end |
| fig4a-correlation-vs-sham | not reproduced | 75 Hz does not differ, 10 Hz does; reproduced in the all-sessions variant |
| fig4a-control-only-100hz | blocked (data_missing) | no control sessions |
| fig4a-100hz-highest | partially reproduced | above four of five groups; not significantly above 125 Hz; control missing |
| fig4a-50hz-lowest | partially reproduced | four of four testable comparisons hold; control missing |
| fig4a-direction-by-srf | reproduced | signs as stated at all five SRFs |
| fig4b-significant-change-ratio | reproduced | five of five SRFs with pooled pairs, every reading |
| fig4-mixed-changes | partially reproduced | six of six conditions; control missing |
| fig4ce-correlation-duration | reproduced | fraction lasting 0.50 to 0.54, others median 10 min (all ultrasound sessions, E1) |
| fig4fh-few-neurons-drive-changes | reproduced | hubs in 4 of 12 100 Hz and 3 of 8 50 Hz sessions; criterion met under S3 |
| correlation-75hz-least | partially reproduced | least correlation change at 75 Hz; least firing change at 50 Hz |
| large-correlation-change-with-firing-change | reproduced | under F1 only: 0.56 to 0.58 against 0.36 to 0.46 |
| fig5-condition-levels-kept | blocked (data_missing) | no unit depth |
| fig5b-100hz-l3-above-l5 | blocked (data_missing) | no unit depth |
| fig5c-50hz-no-layer-difference | blocked (data_missing) | no unit depth |
| fig5d-sham-l5-not-significant | blocked (data_missing) | no unit depth |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**How the analysis differs from the paper's.** The stimulus times are recovered from the spikes (strictly periodic trains phased on the population response), as the EMG artifact times are not in the dataset. The end of ultrasound is taken as the join of the 30 min and 60 min recording blocks, found from the change of stimulus phase, as the files hold no ultrasound times. Each rat's sham recording, deposited in two or three files with separate sortings, is counted once. Sessions without a join near 30 min, or with fewer than 120 trials or 10 min on either side, are left out (main analysis: 43 ultrasound sessions of 59 and 22 sham sessions of 30 rats); a variant keeps every session with a join. Control sessions and unit depths are not in the dataset, so seven claims are blocked and three are tested without the control group.

**What was found about the dataset.** The 118 assets are 59 recordings, each deposited two or three times under different paths. Each file holds an ultrasound session followed by the rat's sham session, and the sham session is in every file of the rat, sorted separately; nothing in the files says so. The files hold only spike times: no stimulus or ultrasound times, no electrode table or unit depth, no condition labels but the identifier. One copy of every recording is filed under the session date 2021-11-03 whatever the rat. The dataset holds 16 recordings at 100 Hz and 13 at 50 Hz where the paper reports 15 and 15, and no control sessions.
''')
PYEOF
. ../venv/bin/activate && python build.py entries/ramachandran-2022/reproduce_ramachandran_2022.ipynb && python - <<'EOF'
import nbformat
nb=nbformat.read('entries/ramachandran-2022/reproduce_ramachandran_2022.ipynb',4)
print(len(nb.cells), sum(1 for c in nb.cells if c.cell_type=='markdown' and c.source.startswith('**Result')))
EOF
```

```
75 16
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -i 's/(main analysis: 43 ultrasound sessions of 59 and 22 sham sessions of 30 rats)/(main analysis: 41 ultrasound sessions of 59 and the sham sessions of 22 of 30 rats)/' cells_f.py; grep -c "41 ultrasound" cells_f.py; . ../venv/bin/activate && python build.py entries/ramachandran-2022/reproduce_ramachandran_2022.ipynb; cd entries/ramachandran-2022; cat > requirements.in <<'EOF'
h5py
matplotlib
numpy
pandas
remfile
requests
scipy
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: ramachandran-2022
type: reproduction
title: Ultrasound neuromodulation and neuronal correlation in rat S1 (Ramachandran et al. 2022)
description: Tests the findings of Ramachandran, Niu, Yu and He (2022) on dandiset 000173, which holds
  spike times of S1HL units in 30 anaesthetised rats before and after transcranial focused ultrasound
  at five sonication repetition frequencies and sham. The files hold spike times only, so the
  session layout, the end of ultrasound and the peripheral stimulus times are recovered from the
  spikes. It compares the change in elicited spikes and in pairwise STTC across conditions. The
  control sessions and unit depths are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_ramachandran_2022.ipynb
  title: Reproducing Ramachandran et al. (2022) from dandiset 000173
  runtime_minutes: 3
helpers:
- tfus.py
related:
- id: dandi:000173/0.220927.0404
  relation: uses_data
- id: doi:10.1088/1741-2552/ac889f
  relation: reproduces
EOF
cd  date -u; python tools/entry.py lock entries/ramachandran-2022 2>&1 | tail -5
```

```
1
Thu Dec 10 03:18:34 UTC 2026
wrote ramachandran-2022/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent**

Locked. Now the attempt record; checking the schema's required fields first.

**Agent calls Bash**

```bash
cd  python3 -c "
import json; s=json.load(open('schemas/attempt.schema.json'))
print(s.get('required'))
print(list(s['properties'].keys()))
d=s.get('\$defs',s.get('definitions',{}))
for k in d: print(k, d[k].get('required'), list(d[k].get('properties',{}).keys())[:30])
" | head -40; ls questions | head -3; grep -n "questions" docs/protocol.md | head -3
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
README.md
adams-2017.yaml
allen-2026.yaml
186:### 6. Answer questions
197:`questions/<paper>.yaml`.
349:     do not change the claim. Add a question to `questions/<paper>.yaml`
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json; s=json.load(open('schemas/attempt.schema.json'))
o=s['properties']['outcomes']['items']; print(json.dumps(o)[:1800]); print()
f=s['properties']['findings']['items']; print(json.dumps(f)[:1800])
print(json.dumps(s['properties']['provenance'])[:1200])
"
```

```
{"type": "object", "additionalProperties": false, "required": ["claim", "outcome"], "properties": {"claim": {"description": "Claim id from the target's claims file.", "type": "string"}, "outcome": {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"], "description": "Describes the result, not the method: whether the effect the claim states was found. Differences in method from the paper go in `deviations`."}, "blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}, "notes": {"description": "What differs, or what was missing, stated factually.", "type": "string"}, "notebook": {"description": "Path of the notebook within the entry.", "type": "string"}, "output": {"description": "Which output shows the result, e.g. a cell tag.", "type": "string"}, "measured": {"description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.", "oneOf": [{"type": "number"}, {"type": "array", "minItems": 1, "items": {"type": "number"}}]}, "deviations": {"description": "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.", "type": "array", "items": {"type": "string", "minLength": 1}}, "assumed": {"description": "True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).", "type": "boolean"}, "seed_sensitive": {"type": "boolean", "description": "True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Aut

{"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient",
[... 1 more lines not kept]
```

**Agent**

Writing the attempt record (generated from Python so the YAML is valid).

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/rec; cat > $TMPDIR/rec/make.py <<'PYEOF'
import yaml
NB = "reproduce_ramachandran_2022.ipynb"
LAYOUT = ("The stimulus times, the end of ultrasound and the split of each file into its ultrasound and sham sessions "
          "are recovered from the spikes, as the dataset holds none of them (assumed; see the notebook's layout section "
          "and clock check). Stimuli are taken as strictly periodic within each recording block, phased at the "
          "half-maximum rise of the population response less 5 ms; the paper used EMG artifact times (Methods, Setup "
          "and Experimental Design).")
SHAM = ("Each rat's sham recording is in two or three files with separate sortings; it is counted once per rat, from "
        "the first file in path order (assumed; pooling every copy is shown as a variant).")
SEL = ("Sessions are kept when a join is found within 10 min of the expected time and both sides have the paper's 120 "
       "trials and 10 min of recording (41 ultrasound sessions of 59 and the sham sessions of 22 rats); the variant "
       "with every session that has a join is shown in cell variant-all-sessions.")
NOCTRL = "The control group is not in the dataset; the group tests run over the six groups it holds."
BONF = ("The Bonferroni family is not stated (Methods, Statistical Analysis); B1 (x21, all pairs of seven groups) and "
        "B2 (the tests the claim makes) are both run, as the claims file directs.")

def o(claim, outcome, notes, devs=(), assumed=True, **kw):
    d = dict(claim=claim, outcome=outcome)
    if outcome != "blocked":
        d.update(notebook=NB, output=f"claim:{claim}")
    d.update(kw)
    d["notes"] = notes
    if devs:
        d["deviations"] = list(devs)
    if assumed and outcome != "blocked":
        d["assumed"] = True
    return d

outcomes = [
 o("fig3a-psth-shape", "not_reproduced",
   "The average PSTH over 1,192 units in the 120 trials before ultrasound shows a burst at 0-20 ms (0.15 spikes per "
   "trial in the 10-20 ms bin), a trough at 20-60 ms and a lower, longer second wave peaking near 80-90 ms (0.024), "
   "but the trough stays above baseline (lowest 0.005 with 10 ms bins, 0.002 with 5 ms bins), so the criterion's "
   "bins at or below baseline are absent with 5, 10 and 20 ms bins. The full shape holds for 44%, 40% and 32% of "
   "single units and for the average of the 10 Hz sessions.",
   [LAYOUT, "The shape test is operationalised as stated in the notebook (first positive run holds the largest bin; "
    "the largest positive run after it is the second wave)."]),
 o("fig3b-ultrasound-increase-vs-sham", "reproduced",
   "Mean change in elicited spikes 0.30 (10 Hz), 0.03 (50 Hz), 0.18 (75 Hz), 0.20 (100 Hz), 0.14 (125 Hz) against "
   "-0.092 in sham; every SRF differs from sham under B1 (corrected p 8.1e-14 at 100 Hz to 2.2e-3 at 50 Hz) and B2. "
   "Kruskal-Wallis p = 3.0e-23. Only 100 Hz has p below the paper's 1e-13 (uncorrected 3.8e-15). Pooling every sham "
   "copy, 50 Hz misses under B1 (corrected p 0.10) and holds under B2. Per-session means are printed by condition. "
   "Units of 8, 8, 6, 12, 7 and 22 sessions (83 to 433 units per group).",
   [LAYOUT, SHAM, SEL, NOCTRL, BONF]),
 o("fig3b-sham-no-increase", "reproduced",
   "Sham mean change -0.092, median -0.058 (433 units, 22 sessions). Outlier units with a decrease come from 3 "
   "sessions in 3 rats under O1 (5 units below -1.46) and 4 sessions in 4 rats under O2 (8 units below -1.14). The "
   "fraction of sham units with a firing change is 0.54 under F1 and 0.018 under F2; the majority with no change is "
   "not judged, as the claims file says.",
   [LAYOUT, SHAM, SEL]),
 o("fig3b-10hz-highest", "not_reproduced",
   "10 Hz has the highest mean change (0.30; others 0.03 to 0.20), but it is not significantly above 125 Hz "
   "(uncorrected p 0.025; corrected 0.52 under B1, 0.049 under B2) and not above 75 Hz (p 0.47, corrected 1.0 and "
   "0.94). In the all-sessions variant both tests fail too (p 0.14 and 0.39).",
   [LAYOUT, SHAM, SEL, BONF]),
 o("fig3b-75hz-least", "not_reproduced",
   "50 Hz has the least change among SRFs (0.03); 75 Hz is third lowest (0.18; 125 Hz 0.14). 75 Hz differs from sham "
   "(corrected p 4.4e-10) but not from 10 Hz (p 0.47), and it differs from 50 Hz (corrected p 0.016 under B1, 0.004 "
   "under B2). In the all-sessions variant 125 Hz is lowest and 75 Hz differs from neither 10 nor 50 Hz.",
   [LAYOUT, SHAM, SEL, BONF]),
 o("fig3b-control", "blocked",
   "No file or session in the dataset is labelled as a control or baseline session; every identifier names an SRF and "
   "sham (cell finding-condition-counts). The five control sessions in three rats the paper reports cannot be "
   "identified.", blocked_by="data_missing"),
 o("control-vs-sham-firing", "blocked", "Needs the control sessions, which are not in the dataset (see fig3b-control).",
   blocked_by="data_missing"),
 o("fig3c-increase-duration", "reproduced",
   "Under E1, 22 of 37 usable ultrasound sessions have an elevated first post bin; median duration 10 min, 10 stay "
   "elevated to the last bin. Under E2, 29 sessions, median 20 min, 15 to the last bin. Both in 9 to 22 min. For "
   "reference 4 of 22 sham sessions have an elevated first bin under E1. Four ultrasound sessions lack enough "
   "pre-ultrasound bins.",
   [LAYOUT, SEL], measured=10.0),
 o("fig4a-correlation-vs-sham", "not_reproduced",
   "Pair STTC change against sham; 50, 100 and 125 Hz differ (corrected p 1.2e-11, 1.2e-38, 5.5e-15 under B1), 75 Hz "
   "does not (mean 0.0065 against 0.0004, p 0.55), and 10 Hz does (corrected p 0.043 under B1, 0.010 under B2), so "
   "neither the full nor the partial criterion holds. In the all-sessions variant 75 Hz differs (corrected p 1.9e-16) "
   "and 10 Hz does not under B1 (0.11), which would reproduce the claim; the outcome rests on the session selection. "
   "Pooling every sham copy, 10 Hz does not differ under B1 (0.13) and 75 Hz still does not (1.0).",
   [LAYOUT, SHAM, SEL, NOCTRL, BONF]),
 o("fig4a-control-only-100hz", "blocked", "Needs the control sessions, which are not in the dataset (see fig3b-control).",
   blocked_by="data_missing"),
 o("fig4a-100hz-highest", "partially_reproduced",
   "100 Hz has the highest mean (0.030) and median (0.020) pair change and differs from 10, 50, 75 Hz and sham "
   "(corrected p 2.2e-13 or smaller under B1) but not from 125 Hz (p 0.042; corrected 0.87 under B1, 0.25 under B2): "
   "four of the five groups in the dataset, under readings (a) and (b). Control, the sixth, is missing. In the "
   "all-sessions variant 100 Hz differs from all five (corrected p 3.4e-20 against 125 Hz).",
   [LAYOUT, SHAM, SEL, NOCTRL, BONF]),
 o("fig4a-50hz-lowest", "partially_reproduced",
   "50 Hz mean change -0.016, lower than sham, 75, 100 and 125 Hz and different from each (corrected p 4.6e-9 or "
   "smaller under B1), and not different from 10 Hz (p 0.55), as reading (a) has it. Four of the five comparisons the "
   "claim names can be run; the control comparison cannot, so the full criterion cannot be met.",
   [LAYOUT, SHAM, SEL, NOCTRL, BONF]),
 o("fig4a-direction-by-srf", "reproduced",
   "Mean pair change -0.013 (10 Hz), -0.016 (50 Hz), 0.0065 (75 Hz), 0.030 (100 Hz), 0.023 (125 Hz); fraction of "
   "positive pairs 0.48, 0.44, 0.51, 0.60, 0.57; medians -0.002, -0.009, 0.0008, 0.020, 0.016. The 75 Hz effect is "
   "close to 0, and the per-session means have the stated sign in 3 of 8, 3 of 8, 3 of 6, 9 of 12 and 5 of 7 "
   "sessions.",
   [LAYOUT, SEL]),
 o("fig4b-significant-change-ratio", "reproduced",
   "With pairs pooled (P1) every reading S1 to S3 with 10- or 5-min baseline bins gives the stated majority at all "
   "five SRFs (S1, 10-min: fraction positive 0.49, 0.37, 0.70, 0.70, 0.68 at 10, 50, 75, 100, 125 Hz). With session "
   "means (P2) four or five SRFs hold. Over all pairs without the threshold the fractions are 0.48, 0.44, 0.51, 0.60, "
   "0.57.",
   [LAYOUT, SEL, "The SD of the baseline correlation is not defined in the paper; readings S1 to S3 of the claims file "
    "are all run and all give the outcome with P1."]),
 o("fig4-mixed-changes", "partially_reproduced",
   "Counting all pair changes (b), the fraction of sessions with both signs is 1.00, 1.00, 1.00, 1.00, 0.86 and 0.95 "
   "(10, 50, 75, 100, 125 Hz, sham); with significant changes (a), all six conditions exceed half under S1 or S2 with "
   "5-min baselines (0.62 to 0.88). The criterion asks for seven conditions and control is not in the dataset.",
   [LAYOUT, SHAM, SEL, NOCTRL]),
 o("fig4ce-correlation-duration", "reproduced",
   "With the cases taken as all ultrasound sessions (b), 5-min bins and rule E1, the fraction of significant-pair "
   "groups lasting to the last bin is 0.508 (S1, 10-min baseline, 59 cases), 0.500 (S2, 10-min), 0.544 and 0.522 "
   "(S1, S2, 5-min), with a median duration of the others of 10 min; 6 of 48 readings meet the full criterion. With the "
   "50 Hz sessions only (a) the fraction is above 0.65 under every reading. Measured values are for the first "
   "matching reading the criterion lists, (b) S1 with 10-min baseline, 5-min bins, E1.",
   [LAYOUT, SEL], measured=[0.508, 10.0]),
 o("fig4fh-few-neurons-drive-changes", "reproduced",
   "Hub units are found in 1 of 8 10 Hz, 3 of 8 50 Hz, 1 of 6 75 Hz, 4 of 12 100 Hz, 4 of 7 125 Hz and 3 of 22 sham "
   "sessions, a median 12% of the units of those sessions. Under S3, hub pairs are more than half of the significant "
   "pairs in 4 100 Hz sessions and 1 50 Hz session (BH246_50sham, 0.80); under S1 and S2 in 2 100 Hz sessions and no "
   "50 Hz session, so the outcome rests on reading S3.",
   [LAYOUT, SEL]),
 o("correlation-75hz-least", "partially_reproduced",
   "75 Hz has the least correlation change among SRFs under both readings (|mean| 0.0065, (a); mean |change| 0.048, "
   "(b)), but not the least firing change, which is at 50 Hz (0.03 against 0.18 at 75 Hz), as in fig3b-75hz-least.",
   [LAYOUT, SHAM, SEL]),
 o("large-correlation-change-with-firing-change", "reproduced",
   "Under F1, 0.56 to 0.58 of the units in at least one significant pair have a firing change, against 0.36 to 0.46 "
   "of the other units of the same ultrasound sessions, under every reading S1 to S3. Under F2 only 0.02 to 0.03 do, "
   "so the outcome rests on F1.",
   [LAYOUT, SEL, "The paper defines no significant firing change for one neuron; F1 (the analogue of the correlation "
    "threshold) is the reading under which the claim holds, and is assumed, as the claims file's check notes."]),
 o("fig5-condition-levels-kept", "blocked",
   "The layer analysis needs each unit's depth along the probe. The files have no electrodes table and the units table "
   "has only spike times (cell finding-no-timing-or-depth).", blocked_by="data_missing"),
 o("fig5b-100hz-l3-above-l5", "blocked", "No unit depth in the dataset (see fig5-condition-levels-kept).",
   blocked_by="data_missing"),
 o("fig5c-50hz-no-layer-difference", "blocked", "No unit depth in the dataset (see fig5-condition-levels-kept).",
   blocked_by="data_missing"),
 o("fig5d-sham-l5-not-significant", "blocked", "No unit depth in the dataset (see fig5-condition-levels-kept).",
   blocked_by="data_missing"),
]

findings = [
 dict(kind="other", about="data", severity="critical",
      statement="Each rat's sham session is deposited in every file of that rat (two or three files), each copy sorted "
      "separately. Every file holds its own ultrasound session followed by the rat's sham session; in the shared part "
      "the same spikes fall on the same samples at a fixed lag (for BH249, 27 to 29% of spikes against 0.2% at chance). "
      "Nothing in the files or the identifiers (BH249_100sham, BH249_125sham, BH249_50sham) says that the sham part is "
      "the same recording, so an analysis that takes each file's sham part as a session counts most sham recordings two "
      "or three times.",
      notebook=NB, output="finding-sham-shared"),
 dict(kind="other", about="data", severity="major",
      statement="The 118 assets are 59 recordings: 57 are deposited twice and one (BH243_100sham) three times, under "
      "different asset paths, with identical spike times. Only BH274_75sham is deposited once.",
      notebook=NB, output="finding-duplicate-assets"),
 dict(kind="metadata_insufficient", severity="major",
      statement="The files hold only spike times. There are no peripheral stimulus times (the paper's EMG artifact "
      "times), no ultrasound times, no epochs or trials, and nothing that says each file holds two sessions or where "
      "they and the 30 min and 60 min blocks begin. The ultrasound period itself is not in the recording; the blocks "
      "are joined. This attempt recovered the layout and the stimulus times from the phase of the stimulus-locked "
      "response, which fails or is uncertain in 18 of 118 sessions.",
      notebook=NB, output="finding-no-timing-or-depth"),
 dict(kind="data_missing", severity="major",
      statement="There is no electrodes table and no unit depth or channel, so the paper's layer analysis (Figure 5) "
      "cannot be repeated.",
      notebook=NB, output="finding-no-timing-or-depth"),
 dict(kind="data_missing", severity="major",
      statement="No control (no-ultrasound baseline) session is in the dataset; the paper reports five in three rats. "
      "The counts also differ from the paper's, 16 recordings at 100 Hz and 13 at 50 Hz where the paper reports 15 and "
      "15 (10, 75 and 125 Hz match at 10).",
      notebook=NB, output="finding-condition-counts"),
 dict(kind="metadata_error", severity="minor",
      statement="56 of the 118 asset paths carry a session date (ses-20211103 in 55, ses-20211021 in one) that is not "
      "the file's session_start_time; one copy of almost every recording is filed under 2021-11-03 whatever the rat.",
      notebook=NB, output="finding-path-dates"),
 dict(kind="methods_unavailable",
      statement="Questions for the authors. (1) Which standard deviation is \"the standard deviation of the baseline "
      "correlation for the specific recording\" (per pair over baseline time bins, of the session mean over bins, or over "
      "pairs)? Readings give 1 to 5 qualifying 50 Hz hub sessions (fig4fh). (2) Which comparisons form the Bonferroni "
      "family? With 21 comparisons 10 Hz vs sham is not significant in some selections and is with 5. (3) When does a "
      "firing or correlation change count as ended (Figures 3C, 4C-E)? (4) What is a significant firing change for one "
      "neuron, and what is an outlier neuron (Results, Spiking Response)? (5) Were the stimulus times taken from the "
      "EMG only, and were sessions with blocks shorter than 120 trials kept?"),
 dict(kind="paper_inconsistency",
      statement="Statistical Analysis speaks of \"the thirty sessions analyzed\", while the Setup section reports 60 "
      "ultrasound sessions (15, 15, 10, 10, 10) and a sham session in each of 30 rats, plus five control sessions."),
]

rec = dict(
 schema_version=3, id="ramachandran-2022-02",
 datasets=[dict(archive="dandi", id="000173", version="0.220927.0404", doi="10.48324/dandi.000173/0.220927.0404",
                relation="primary")],
 paper="doi:10.1088/1741-2552/ac889f", date="2026-12-10", entry="ramachandran-2022",
 provenance=dict(kind="agent", accountable=dict(name="CatalystNeuro"),
                 agent=dict(harness="Claude Code", model="claude-opus-5-5", protocol="pilot-20"),
                 runner=dict(platform="GitHub Actions",
                             url="https://github.com/encorescience/encore-registry/actions/runs/48453599553")),
 outcomes=outcomes, findings=findings)
for item in outcomes:
    for k, v in item.items():
        for s in ([v] if isinstance(v, str) else (v if isinstance(v, list) else [])):
            if isinstance(s, str) and ": " in s: print("colon-space in", item["claim"], k)
open("attempts/ramachandran-2022-02.yaml", "w").write(
    yaml.safe_dump(rec, sort_keys=False, width=110, allow_unicode=True))
PYEOF
cd $TMPDIR/rec && . ../venv/bin/activate && pip list 2>/dev/null | grep -i yaml; python make.py && head -30 attempts/ramachandran-2022-02.yaml
```

```
PyYAML                    6.0.4
colon-space in fig4a-100hz-highest notes
colon-space in fig4b-significant-change-ratio notes
schema_version: 3
id: ramachandran-2022-02
datasets:
- archive: dandi
  id: '000173'
  version: 0.220927.0404
  doi: 10.48324/dandi.000173/0.220927.0404
  relation: primary
paper: doi:10.1088/1741-2552/ac889f
date: '2026-12-10'
entry: ramachandran-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/rec && python3 - <<'EOF'
s=open('make.py').read()
s=s.replace("corrected 0.87 under B1, 0.25 under B2): \"\n   \"four of","corrected 0.87 under B1, 0.25 under B2), \"\n   \"that is four of")
s=s.replace("(S1, 10-min: fraction positive","(S1 with 10-min bins, fraction positive")
s=s.replace("response, which fails or is uncertain in 18 of 118 sessions.","response; no end of ultrasound was found in 19 of the 118 sessions, and 17 more have blocks shorter than 10 min.")
s=s.replace('''for item in outcomes:
    for k, v in item.items():''','''for item in outcomes + findings:
    for k, v in item.items():''')
s=s.replace('print("colon-space in", item["claim"], k)','print("colon-space in", item.get("claim", item.get("kind")), k)')
open('make.py','w').write(s)
EOF
. ../venv/bin/activate; python make.py; cd  date -u; time python tools/entry.py all entries/ramachandran-2022 2>&1 | tail -15
```

```
colon-space in other statement
Thu Dec 10 03:19:54 UTC 2026
Installed kernelspec registry-ramachandran-2022 in executed/ramachandran-2022/.venv/share/jupyter/kernels/registry-ramachandran-2022
0 error(s)
pass  reproduce_ramachandran_2022.ipynb  (89 s)

real	1m36.543s
user	0m54.283s
sys	0m3.259s
```

**Agent**

Check passes (0 errors) and the notebook runs clean in 89 s. Fixing one colon in a finding, then verifying the executed copy's numbers against the conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR/rec && sed -i 's/statement="The 118 assets are 59 recordings: 57 are deposited/statement="The 118 assets are 59 recordings; 57 are deposited/' make.py && . ../venv/bin/activate && python make.py; cd  ls executed/ramachandran-2022/; python3 - <<'EOF'
import nbformat
nb=nbformat.read('executed/ramachandran-2022/reproduce_ramachandran_2022.ipynb',4)
for c in nb.cells:
    t=c.metadata.get('tags',[])
    if 'claim:fig4ce-correlation-duration' in t or 'claim:fig4fh-few-neurons-drive-changes' in t:
        for o in c.outputs:
            if o.output_type=='stream':
                for line in o.text.splitlines():
                    if ' a 50 Hz' in line or 'sessions with a hub' in line or 'readings meeting' in line: print(line[:150])
EOF
```

```
reproduce_ramachandran_2022.ipynb
result.json
  S1_10     5   E1          a 50 Hz 15      0.667           10.0 False    False
  S1_10     5   E2          a 50 Hz 15      0.733           17.5 False    False
  S1_10    10   E1          a 50 Hz 15      0.800           10.0 False    False
  S1_10    10   E2          a 50 Hz 15      0.800           10.0 False    False
   S1_5     5   E1          a 50 Hz 15      0.667           10.0 False    False
   S1_5     5   E2          a 50 Hz 15      0.733           17.5 False    False
   S1_5    10   E1          a 50 Hz 15      0.733           10.0 False    False
   S1_5    10   E2          a 50 Hz 15      0.867           15.0 False    False
  S2_10     5   E1          a 50 Hz 15      0.667           10.0 False    False
  S2_10     5   E2          a 50 Hz 15      0.733           17.5 False    False
  S2_10    10   E1          a 50 Hz 15      0.800           10.0 False    False
  S2_10    10   E2          a 50 Hz 15      0.800           10.0 False    False
   S2_5     5   E1          a 50 Hz 15      0.667           10.0 False    False
   S2_5     5   E2          a 50 Hz 15      0.733           17.5 False    False
   S2_5    10   E1          a 50 Hz 15      0.800           10.0 False    False
   S2_5    10   E2          a 50 Hz 15      0.800           10.0 False    False
  S3_10     5   E1          a 50 Hz 12      0.667            5.0 False    False
  S3_10     5   E2          a 50 Hz 12      0.667           17.5 False    False
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import nbformat
nb=nbformat.read('executed/ramachandran-2022/reproduce_ramachandran_2022.ipynb',4)
for c in nb.cells:
    if 'claim:fig4fh-few-neurons-drive-changes' in c.metadata.get('tags',[]):
        for o in c.outputs:
            if o.output_type=='stream': print(o.text[-2200:])
EOF
```

```
pairs are more than half of the significant pairs: 100 Hz 2, 50 Hz 0, all ultrasound 5
S2_10: sessions with a hub whose pairs are more than half of the significant pairs: 100 Hz 2, 50 Hz 0, all ultrasound 5
S2_5: sessions with a hub whose pairs are more than half of the significant pairs: 100 Hz 2, 50 Hz 0, all ultrasound 5
S3_10: sessions with a hub whose pairs are more than half of the significant pairs: 100 Hz 4, 50 Hz 1, all ultrasound 10
S3_5: sessions with a hub whose pairs are more than half of the significant pairs: 100 Hz 4, 50 Hz 1, all ultrasound 10
 sid    identifier kind condition  units  hubs  max_frac  S1_10  S1_5  S2_10  S2_5  S3_10  S3_5
   2  BH243_50sham   us        50     20     1     1.000  0.442 0.442  0.442 0.442  0.442 0.442
   8  BH246_50sham   us        50     16     2     0.867  0.472 0.472  0.472 0.472  0.800 0.800
  12 BH247_100sham   us       100     39     5     0.921  0.465 0.451  0.480 0.480  0.758 0.758
  17 BH249_125sham   us       125     25     3     0.875  0.483 0.487  0.476 0.476  0.692 0.692
  25 BH250_125sham   us       125     33     1     0.938  0.265 0.280  0.259 0.259  0.667 0.667
  27  BH250_50sham   us        50     25     1     0.833  0.345 0.357  0.345 0.345  0.364 0.364
  28 BH251_100sham   us       100     31     6     1.000  0.768 0.772  0.731 0.731  0.955 0.955
  46  BH255_10sham   us        10      7     1     0.833  0.625 0.571  0.625 0.625  0.714 0.714
  70 BH271_125sham   us       125      4     2     1.000  1.000 1.000  1.000 1.000  1.000 1.000
  80  BH275_75sham   us        75     10     2     1.000  0.615 0.600  0.615 0.615  0.583 0.583
  82 BH277_100sham   us       100     19     6     0.889  0.631 0.624  0.622 0.622  0.630 0.630
  91 BH297_125sham   us       125     10     1     0.889  0.400 0.400  0.400 0.400  0.400 0.400
  95 BH301_100sham   us       100     35     2     0.853  0.236 0.232  0.250 0.250  0.529 0.529
   9  BH246_50sham sham      sham     16     1     0.933  0.280 0.280  0.280 0.280  0.391
[... 2 more lines not kept]
```

**Agent**

Numbers match. Writing the entry README, then re-running checks and building the handover.

**Agent calls Write**

```json
{
 "file_path": "entries/ramachandran-2022/README.md",
 "content": "# Ramachandran et al. (2022) on dandiset 000173\n\nTests the findings of Ramachandran, Niu, Yu and He (2022), \"Transcranial ultrasound neuromodulation induces neuronal correlation change in the rat somatosensory cortex\" (doi:10.1088/1741-2552/ac889f), on DANDI:000173 at version 0.220927.0404, against the claims in `claims/ramachandran-2022.yaml`.\n\n- `reproduce_ramachandran_2022.ipynb` streams the 118 NWB files, finds the 59 distinct recordings, recovers each file's session layout and the stimulus times from the spikes, and tests each claim.\n- `tfus.py` holds the loading, the layout recovery, the elicited-spike measure, the STTC and the group tests, with the source of each parameter.\n\nThe files hold spike times only. Each holds an ultrasound session followed by the rat's sham session, which is also in the rat's other files. The 30 min before and the 60 min after ultrasound were recorded as separate blocks and joined, and the join is found from the change of phase of the 5 s stimulus train. Every tested outcome rests on that recovery.\n\nChecks made in the notebook: the two published versions list the same assets; spike times are whole samples at 24414.0625 Hz and sorted within each unit; the population response around the recovered stimulus times is far above that half a period later (median 19.8 against 3.0 spikes per trial); the join separates two stimulus trains (96 and 99 of 99 sessions); the fitted stimulus period is 5 s within 0.2 ms.\n\nOutcomes: 9 reproduced, 5 partially reproduced, 4 not reproduced, 7 blocked (no control sessions and no unit depth in the dataset). A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.\n"
}
```

```
File created successfully at: entries/ramachandran-2022/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python3 -c "
import yaml,collections; r=yaml.safe_load(open('attempts/ramachandran-2022-02.yaml')); print(collections.Counter(o['outcome'] for o in r['outcomes']), len(r['outcomes']))"; date -u; python tools/entry.py all entries/ramachandran-2022 2>&1 | tail -4 && python tools/entry.py handover entries/ramachandran-2022 2>&1 | tail -5; ls executed/ramachandran-2022/handover
```

```
Counter({'reproduced': 8, 'blocked': 7, 'not_reproduced': 4, 'partially_reproduced': 4}) 23
Thu Dec 10 03:21:53 UTC 2026
Installed kernelspec registry-ramachandran-2022 in executed/ramachandran-2022/.venv/share/jupyter/kernels/registry-ramachandran-2022
0 error(s)
pass  reproduce_ramachandran_2022.ipynb  (89 s)
wrote executed/ramachandran-2022/handover
ramachandran-2022.yaml
reproduce_ramachandran_2022.ipynb
tfus.py
```

**Agent**

README count is off by one (8 reproduced, 4 partial). Fixing and re-running so the executed copy matches the final entry.

**Agent calls Bash**

```bash
cd  sed -i 's/Outcomes: 9 reproduced, 5 partially reproduced, 4 not reproduced, 7 blocked/Outcomes: 8 reproduced, 4 partially reproduced, 4 not reproduced, 7 blocked/' entries/ramachandran-2022/README.md; grep -c "8 reproduced" entries/ramachandran-2022/README.md; grep -n "executed" .gitignore | head -3; python tools/entry.py all entries/ramachandran-2022 2>&1 | tail -2 && python tools/entry.py handover entries/ramachandran-2022 2>&1 | tail -1; ls entries/ramachandran-2022; date -u
```

```
1
6:executed/
0 error(s)
pass  reproduce_ramachandran_2022.ipynb  (89 s)
wrote executed/ramachandran-2022/handover
README.md
__pycache__
entry.yaml
reproduce_ramachandran_2022.ipynb
requirements.in
requirements.lock.txt
tfus.py
Thu Dec 10 03:25:38 UTC 2026
```

**Agent calls Bash**

```bash
cd  rm -rf entries/ramachandran-2022/__pycache__; ls entries/ramachandran-2022; python tools/entry.py check entries/ramachandran-2022 2>&1 | tail -1
```

```
README.md
entry.yaml
reproduce_ramachandran_2022.ipynb
requirements.in
requirements.lock.txt
tfus.py
0 error(s)
```

**Agent**

I've written the entry at `entries/ramachandran-2022/` and the record at `attempts/ramachandran-2022-02.yaml`, and built the handover. `entry.py check` reports 0 errors, and the notebook runs clean from a fresh environment in 89 s. Nothing is committed. I did not see any earlier attempt on this paper.

## 1. Outcomes

| claim | outcome |
|---|---|
| fig3a-psth-shape | not reproduced: burst, trough and second wave are there, but the trough never drops to baseline |
| fig3b-ultrasound-increase-vs-sham | reproduced |
| fig3b-sham-no-increase | reproduced |
| fig3b-10hz-highest | not reproduced: 10 Hz is highest but not significantly above 75 or 125 Hz |
| fig3b-75hz-least | not reproduced: 50 Hz has the least change |
| fig3b-control | blocked (data_missing) |
| control-vs-sham-firing | blocked (data_missing) |
| fig3c-increase-duration | reproduced (median 10 min) |
| fig4a-correlation-vs-sham | not reproduced: 75 Hz does not differ from sham and 10 Hz does; it reproduces when all sessions are kept |
| fig4a-control-only-100hz | blocked (data_missing) |
| fig4a-100hz-highest | partially reproduced: above 4 of 5 groups, not significantly above 125 Hz; no control |
| fig4a-50hz-lowest | partially reproduced: all 4 testable comparisons hold; no control |
| fig4a-direction-by-srf | reproduced |
| fig4b-significant-change-ratio | reproduced |
| fig4-mixed-changes | partially reproduced: holds in 6 of 6 conditions; no control |
| fig4ce-correlation-duration | reproduced (0.508 last to the end, others 10 min) |
| fig4fh-few-neurons-drive-changes | reproduced, only under reading S3 |
| correlation-75hz-least | partially reproduced: least correlation change, but not least firing change |
| large-correlation-change-with-firing-change | reproduced, only under reading F1 |
| fig5 layer claims (4) | blocked (data_missing) |

In total: 8 reproduced, 4 partially, 4 not reproduced, 7 blocked.

## 2. The dataset, assumptions and questions

I pinned version 0.220927.0404. The paper cites no version, and the two published versions list the same paths and sizes.

- **Duplicate files:** the 118 assets are 59 recordings. 57 are deposited twice and one three times, with identical spike times (major).
- **Shared sham recording:** each file holds its own ultrasound session followed by the rat's sham session. That sham recording is in every file of the rat, sorted separately; the same spikes sit on the same samples at a fixed lag (27 to 29% against 0.2% by chance). I rated this critical.
- **Spike times only:** the files have no stimulus times, no ultrasound times, no layout and no electrodes or unit depth (major).
- **Ultrasound period cut out:** the 30 min and 60 min blocks are joined, with the ultrasound period itself not in the recording.
- **Counts:** there are no control sessions, and the files hold 16 recordings at 100 Hz and 13 at 50 Hz where the paper reports 15 and 15 (major).
- **Path dates:** 56 asset paths carry the date 2021-11-03 whatever the rat's session date (minor).

**Assumptions** (`assumed: true` on every tested outcome):
- I recovered the session layout and stimulus times from the spikes. The end of ultrasound is the join where the 5 s stimulus phase changes. Stimuli are taken as strictly periodic, phased on the onset of the population response. The checks are strong: response 19.8 against 3.0 spikes per trial half a period later (97 of 99 sessions), and the join separates two stimulus trains in 96 and 99 of 99 sessions.
- Each rat's sham recording is counted once; pooling all copies is shown as a variant.
- Sessions need the paper's 120 trials and 10 min on each side; the all-sessions variant is shown.

**Questions for the paper's authors** (recorded as a `methods_unavailable` finding):
- Which standard deviation defines a significant correlation change?
- Which comparisons form the Bonferroni family?
- When does a change count as ended?
- What counts as a significant firing change or an outlier neuron?
- How were sessions with short blocks handled?

I also recorded a paper inconsistency: "thirty sessions analyzed" against the 60 ultrasound and 30 sham sessions the Methods describe. I asked a reader no questions.

## 3. Where the protocol was unclear

1. It has no rule for data whose experimental structure must be inferred from the recordings. I inferred it, stated it as an assumption, and set `assumed`, which the protocol defines for method choices only.
2. Several criteria need a condition the dataset lacks (control). I applied them literally, which gives partial at best, and said why in the notes.
3. The multiple-readings rule covers choices the paper leaves open, not my own data-handling choices such as session selection. I used the paper's 120-trial windows for the main analysis and showed the variant; one outcome depends on it.
4. "Count each recording once" does not say which of several separate sortings to use. I took the first file in path order and showed the pooled variant.
5. The clock check assumes several data streams; there is only spike data. I used a contrast between the recovered stimulus times and a half-period shift.
6. I compared the older version only by paths and sizes, so the findings carry no `versions` for it.
7. The seed rules did not apply: nothing in the analysis is random.

## 4. Runtime and failures

The notebook runs in 89 s with 0.7 GB peak memory. Analysis finished at 03:26 UTC, about 1 h 20 min into the run.

- An early layout pass took 16 min; I rewrote it and the full run now takes 89 s.
- One command to read a saved tool output outside the sandbox was denied (no approval possible); I re-printed the outputs into the scratch directory instead.
- Nothing failed in the final run.

## End of run

70 turns, 74 minutes, $7.54 at API prices, result: success.
