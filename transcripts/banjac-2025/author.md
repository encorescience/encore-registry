# banjac-2025 · author · run 52115771959

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper tools claims entries/fouke-2025 docs
```

```
<persisted-output>
Output too large (61.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/93aace01-43a3-4539-af9f-445023d872dc/tool-results/brv1ybmmd.txt

Preview (first 2KB):
Sun Dec 27 13:36:28 UTC 2026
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
cat README.md docs/design.md docs/archives/zenodo.md
```

```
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

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 478 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/banjac-2025.yaml; grep -rl banjac --include=* . 2>/dev/null | head -20
```

```
<persisted-output>
Output too large (57.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/93aace01-43a3-4539-af9f-445023d872dc/tool-results/bpcn6y027.txt

Preview (first 2KB):
# Claims for Banjac et al. (2025), Scientific Reports, "Differential effects of amphetamine on
# ultrasonic vocalizations and locomotor activity in a rat model of endogenous depression". Its
# data are in ZENODO:24302716 (doi:10.5281/zenodo.24302716).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the open access version of record in Europe PMC (PMC12686103, JATS flattened,
# paper/10.1038-s41598-025-27298-x.txt), with Methods, Results, Tables 1 and 2, Discussion and
# legends, and Supplementary file 1 (tables S1 to S4, two tables both numbered S5, legend of
# Fig. S1), extracted in the same text file. No PDF of the main text was supplied and Figures 1 to 6
# were not seen, so claims rest on the text, the tables and the legends. The image of Fig. S1, in the
# PDF of the supplement, was seen by the second reader.
#
# Code: the paper links none. Analyses were made in R 4.4.3. The OSF project it links (ekxm2) was
# listed by file type only on 2026-12-27: 13 xlsx files and no script. No data file was opened and
# no detail below comes from code.
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/93aace01-43a3-4539-af9f-445023d872dc/tool-results/brv1ybmmd.txt",
 "allow_large": true
}
```

```
1	Sun Dec 27 13:36:28 UTC 2026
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
[... 1571 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/banjac-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Banjac et al. (2025), Scientific Reports, "Differential effects of amphetamine on
2	# ultrasonic vocalizations and locomotor activity in a rat model of endogenous depression". Its
3	# data are in ZENODO:24302716 (doi:10.5281/zenodo.24302716).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
6	#
7	# Text read: the open access version of record in Europe PMC (PMC12686103, JATS flattened,
8	# paper/10.1038-s41598-025-27298-x.txt), with Methods, Results, Tables 1 and 2, Discussion and
9	# legends, and Supplementary file 1 (tables S1 to S4, two tables both numbered S5, legend of
10	# Fig. S1), extracted in the same text file. No PDF of the main text was supplied and Figures 1 to 6
11	# were not seen, so claims rest on the text, the tables and the legends. The image of Fig. S1, in the
12	# PDF of the supplement, was seen by the second reader.
13	#
14	# Code: the paper links none. Analyses were made in R 4.4.3. The OSF project it links (ekxm2) was
15	# listed by file type only on 2026-12-27: 13 xlsx files and no script. No data file was opened and
16	# no detail below comes from code.
17	#
18	# Data the paper used. Male Wistar (W, n = 36) and Wistar-Kyoto (WKY, n = 36) rats, 8 weeks old.
19	# Six groups of 12, by line and treatment: d-amphetamine (AMPH) 1 mg/kg, morphine (MORPH) 1 mg/kg,
20	# or saline (SAL), all subcutaneous.
[... 1014 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/banjac-2025.yaml papers/match/zenodo-24302716.yaml; ls papers papers/author-notes questions | head -60; cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
def f(o):
    if isinstance(o,dict):
        if str(o.get('id',''))=='24302716' or '24302716' in str(o.get('identifier','')): print(json.dumps(o,indent=1)[:9000]); return
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
curl -s https://zenodo.org/api/records/24302716 | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; head -60 omr.py; cat ../../attempts/fouke-2025-01.yaml; python3 -c "
import json
for c in json.load(open('reproduce_fouke_2025.ipynb'))['cells'][:12]: print('---',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2500])"; cat ../../docs/archives.md | head -120; ls ../../schemas
```

```
<persisted-output>
Output too large (60.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/93aace01-43a3-4539-af9f-445023d872dc/tool-results/b66nuf2ht.txt

Preview (first 2KB):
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
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc paper/*.txt; head -c 60000 paper/*.txt | fold -s -w 400 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat attempts/fouke-2025-01.yaml | head -c 9000; echo; echo =======; tail -c 7000 attempts/fouke-2025-01.yaml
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
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
for c in nb['cells'][:9]: print('---',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:3000])"; sed -n 1,400p docs/archives.md | head -c 9000; ls schemas; for r in README_USVs.txt README_BDNF_deltaFosB.txt; do echo "== $r"; curl -s https://zenodo.org/api/records/24302716/files/$r/content; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +30500 | grep -v '^$' | awk '!seen[$0]++' | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/osf.md; python3 - <<'E'
import json,urllib.request
def get(u): return json.load(urllib.request.urlopen(u))
def walk(u,p=''):
    while u:
        d=get(u)
        for x in d['data']:
            a=x['attributes']
            if a['kind']=='folder': walk(x['relationships']['files']['links']['related']['href'],p+a['name']+'/')
            else: print(p+a['name'],a['size'],x['id'],a.get('guid'),'v',a['current_version'],a['date_created'],a['date_modified'],a['extra']['hashes'].get('md5'),x['links']['download'])
        u=d['links'].get('next')
n=get('https://api.osf.io/v2/nodes/ekxm2/'); print(n['data']['attributes'])
print([ (r['id'],r['attributes']['date_registered']) for r in get('https://api.osf.io/v2/nodes/ekxm2/registrations/')['data']])
walk('https://api.osf.io/v2/nodes/ekxm2/files/osfstorage/')
E
grep -n -i 'ekxm2' targets/*.json | head
```

```
# OSF

- **Datasets.** A public project, component or registration on OSF
  (`osf.io`), the Open Science Framework of the Center for Open Science, named
  by its GUID: `https://osf.io/qpc2d/` is `OSF:qpc2d`, in folders `osf-qpc2d`.
  GUIDs are five characters and ignore case. A project's DOI, when its owners
  have had one minted, is `10.17605/OSF.IO/<GUID>`; a registration always has
  one. Most public OSF projects hold study materials, preregistrations or
  course pages rather than data, so the registry's list, `targets/osf.json`,
  is built from chosen GUIDs by `tools/build_osf_targets.py`, which reads each
  project's metadata, files and papers from OSF's public API v2. A project
  rarely names its paper in its metadata. The builder takes the papers from a
  registration's article DOI and from the preprints (PsyArXiv and the other
  OSF preprint servers) that name the project as their supplemental
  materials, with the journal article each preprint was published as;
  otherwise give the paper's DOI to the builder (`<GUID>=<paper DOI>`). A
  preprint's GUID may also be given: the builder takes the project it links.
- **Components.** A project can hold components, each a node with its own
  GUID, files, contributors and sometimes its own DOI, nested to any depth. A
  dataset is often spread across them (one component per experiment, or one
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/look.py <<'E'
import io,hashlib,fsspec,pandas as pd
pd.set_option("display.width",220,"display.max_columns",40,"display.max_rows",400)
md5={"USVs_FINAL.xlsx":"61b1dc596aeeb18070b3ba2bdbe5658d","USVs_2024_LOCOMOTION_FINAL_last10min.xlsx":"298c261eedeadf15fad41f1e4209d70b","SPT_rez_FINAL.xlsx":"d751a9022a1d1ab28ec59a1199be8635"}
for k,m in md5.items():
    b=fsspec.open(f"https://zenodo.org/api/records/24302716/files/{k}/content",block_size=2**20).open().read()
    assert hashlib.md5(b).hexdigest()==m
    for s,d in pd.read_excel(io.BytesIO(b),sheet_name=None).items():
        print("=====",k,s,d.shape); print(d.dtypes); print(d.head(8)); print(d.describe(include='all').T)
        print(d.isna().sum().to_dict())
        for c in d: 
            if d[c].nunique()<8: print(c,d[c].value_counts(dropna=False).to_dict())
E
which uv python3; uv run --no-project --with pandas,openpyxl,fsspec,aiohttp,requests python -I $TMPDIR/w/look.py
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
Downloading pandas (11.4MiB)
Downloading aiohttp (1.8MiB)
Downloading numpy (15.0MiB)
 Downloaded aiohttp
 Downloaded numpy
 Downloaded pandas
Installed 20 packages in 45ms
===== USVs_FINAL.xlsx Sheet1 (288, 9)
line             str
treatment        str
animal_ID      int64
Reward           str
USV          float64
trill        float64
flat         float64
FM           float64
other        float64
dtype: object
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/io_.py <<'E'
import io,hashlib,fsspec,pandas as pd
pd.set_option("display.width",220,"display.max_columns",40,"display.max_rows",400)
Z=["USVs_FINAL.xlsx","USVs_2024_LOCOMOTION_FINAL_last10min.xlsx","SPT_rez_FINAL.xlsx"]
O={"CPP30":("68aec2c897f12eeca1bcf5f4",24231),"CPP5":("68f79632f7117bba164970b0",18911),"CPP15":("68f7963437912d6269c406a7",18569),"CPP2":("68f7963228bfe935ddf97ea9",128718),"LOC":("68aec2e7b4f312bf93affc33",17022),"USV":("68aec2fcb1f58f0afdaffc79",11507),"SPT2":("68aec30cf128daf93ebcf653",12172),"SPT1":("68aec30d5424b6d7f3bcbe91",14153),"FM":("68f7952694f4f07fc219feac",16379)}
def z(k): return pd.read_excel(io.BytesIO(fsspec.open(f"https://zenodo.org/api/records/24302716/files/{k}/content",block_size=2**20).open().read()),sheet_name=None)
def o(k):
    b=fsspec.filesystem("http").open(f"https://osf.io/download/{O[k][0]}/?version=1",block_size=2**20,size=O[k][1]).read()
    print(k,hashlib.md5(b).hexdigest(),hashlib.sha256(b).hexdigest()); return pd.read_excel(io.BytesIO(b),sheet_name=None)
E
cat > $TMPDIR/w/a.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from io_ import *
for k in ("CPP30","CPP5","CPP15","CPP2","LOC","USV","SPT1","SPT2","FM"):
    for s,d in o(k).items():
        print("==",k,s,d.shape,d.isna().sum().to_dict()); print(d.head(4))
        for c in d:
            if d[c].nunique()<9: print("   ",c,d[c].value_counts(dropna=False).to_dict())
E
cat > $TMPDIR/w/b.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from io_ import *
import numpy as np
u=z(Z[0])['Sheet1']; l=z(Z[1])['Analysis']; s=z(Z[2])['Sheet1']
u['tr']=u.treatment.str[:3]; u['rw']=u.Reward.str[:5]
print(pd.crosstab([u.line,u.rw],u.tr)); print(pd.crosstab([l.line,l.reward],l.treatment))
print(u[u.USV.isna()]); 
k=['line','animal_ID']
print('dups',u.duplicated(k+['rw']).sum(),l.duplicated(k+['reward']).sum(),s.duplicated(k).sum())
t=u[u.rw!='basal'].groupby(k).tr.agg(lambda x:'/'.join(sorted(set(x))))
tl=l.groupby(k).treatment.agg(lambda x:'/'.join(sorted(set(v[:3] for v in x))))
ts=s.set_index(k).treatment.str[:3]
m=pd.DataFrame({'usv':t,'loc':tl,'spt':ts}); print(m[(m.usv!=m['loc'])|(m.usv!=m.spt)])
print("sum check: USV vs trill+flat+FM+other"); 
d=u.USV-(u.trill+u.flat+u.FM+u.other); d2=u.USV-(u.trill+u.flat+u.other); print(d.value_counts().head(8),d2.value_counts().head(8))
print(u[(d2!=0)|(u.FM>u.USV)])
q=['USV','trill','flat','FM','other']
print('non-int',(u[q]%1!=0).sum().to_dict()); 
nz=u[u.USV>20]; print('repeated rows',nz[nz.duplicated(q,keep=False)].sort_values(q))
print(l[l.duplicated('Distance_moved',keep=False)])
r=l.Distance_moved/l.Velocity; print(r.describe()); print(l[(r<590)|(r>610)].assign(r=r))
s['n1']=s.SUC_SPT1/s.weight1; s['n2']=s.SUC_SPT2/s.weight2; s['t1']=s.SUC_SPT1+s.H2O_SPT1; s['t2']=s.SUC_SPT2+s.H2O_SPT2
print(s.assign(d1=s.norm1-s.n1,d2=s.norm2-s.n2,dt1=s.TOTAL_SPT1-s.t1,dt2=s.TOTAL_SPT2-s.t2))
E
P="uv run --no-project --with pandas,openpyxl,fsspec,aiohttp,requests,scipy,statsmodels python -I"
$P $TMPDIR/w/a.py $TMPDIR/w > $TMPDIR/w/a.out 2>&1 & $P $TMPDIR/w/b.py $TMPDIR/w > $TMPDIR/w/b.out 2>&1 & wait; cat $TMPDIR/w/a.out $TMPDIR/w/b.out
```

```
<persisted-output>
Output too large (34.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/93aace01-43a3-4539-af9f-445023d872dc/tool-results/b45pnp7d3.txt

Preview (first 2KB):
Downloading scipy (33.7MiB)
Downloading statsmodels (11.5MiB)
 Downloaded statsmodels
 Downloaded scipy
Installed 29 packages in 72ms
CPP30 d636c803b370b3368f9601214cda854b 2bc81e9303bc44f2dd04bbebdd3867b0b4f2fcdaeb6979b454fc049fdc47ad49
== CPP30 Analysis (216, 11) {'line': 0, 'animal_ID': 0, 'treatment': 0, 'drug_paired_chamber': 0, 'drug_with': 0, 'zone': 0, 'drug_paired': 0, 'distance': 0, 'frequency': 0, 'cumulative_duration': 0, 'latency': 0}
  line  animal_ID treatment drug_paired_chamber drug_with       zone drug_paired  distance  frequency  cumulative_duration  latency
0    W          1      AMPH                   L   stripes  In MIDDLE           -   4516.14         25              869.056   0.0000
1    W          1      AMPH                   L   stripes       In L         YES   3393.02         14              589.762  27.5286
2    W          1      AMPH                   L   stripes       In R          NO   2476.56          9              338.037  60.1463
3    W          6      AMPH                   L   circles  In MIDDLE           -   4934.20         46              785.189   0.0000
    line {'W': 108, 'WKY': 108}
    treatment {'AMPH': 72, 'MORPH': 72, 'SAL': 72}
    drug_paired_chamber {'L': 150, 'R': 66}
    drug_with {'stripes': 126, 'circles': 90}
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +2300 $TMPDIR/w/a.out | cut -c1-260
```

```
ency to First s': 0}
  line  animal_ID treatment drug_paired_chamber drug_with  zone  distance  In zone L / Center-point Frequency  In zone L / Center-point Cumulative Duration s In zone L / Center-point Latency to First s  \
0    W          1      AMPH                   L   stripes  In L  1068.580                                   5                                         94.4068                                     27.5286   
1    W          1      AMPH                   L   stripes  In R   860.849                                   0                                          0.0000                                           -   
2    W          6      AMPH                   L   circles  In L  1131.800                                   9                                         67.4794                                      46.362   
3    W          6      AMPH                   L   circles  In R  1315.280                                   0                                          0.0000                                           -   

   In zone R / Center-point Frequency  In zone R / Center-point Cumulative Duration s In zone R / Center-point Latency to First s  
0                                   0                                          0.0000                                           -  
1                                   4                                         83.1469                                     60.1463  
2                                   0                                          0.0000                                           -  
3                                   8                                        103.6630                                     4.44787  
    line {'W': 72, 'WKY': 71}
    treatment {'MORPH': 48, 'SAL': 48, 'AMPH': 47}
    drug_paired_chamber {'L': 99, 'R': 44}
    drug_with {'stripes': 83, 'circles': 60}
    zone {'In L': 72, 'In R': 71}
CPP15 9d9e728eff8b7a24ab0c64c86adc5e7c 71bf0fc51ed4e866b530472d1380b49f5c57704e01f5f7ba65e
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/b.out
```

```
tr                  Amp  Mor  Sal
line         rw                  
Wistar       antic   12   12   12
             basal   12   12   12
             first   12   12   12
             fourt   12   12   12
Wistar Kyoto antic   12   12   12
             basal   12   12   12
             first   12   12   12
             fourt   12   12   12
treatment                  Amphetamine  Morphine  Saline
line         reward                                     
Wistar       anticipation           12        12      12
             first                  12        12      12
             fourth                 12        12      12
Wistar Kyoto anticipation           12        12      12
             first                  12        12      12
             fourth                 12        12      12
     line    treatment  animal_ID        Reward  USV  trill  flat  FM  other   tr     rw
8  Wistar  Amphetamine         33  anticipation  NaN    NaN   NaN NaN    NaN  Amp  antic
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/c.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from io_ import *
import numpy as np
u=z(Z[0])['Sheet1']; l=z(Z[1])['Analysis']; s=z(Z[2])['Sheet1']
u['tr']=u.treatment.str[:3]; u['rw']=u.Reward.str[:5]; u['L']=u.line.map({'Wistar':'W','Wistar Kyoto':'WKY'}); l['L']=l.line.map({'Wistar':'W','Wistar Kyoto':'WKY'}); s['L']=s.line.map({'Wistar':'W','Wistar Kyoto':'WKY'})
ou=o('USV')['Sheet1']; print(sorted(ou.animal_ID.unique())); ou['L']=ou.line.map({'Wistar':'W','Wistar Kyoto':'WKY'}); ou['rw']=ou.Reward.str[:5]
m=u.merge(ou,on=['L','animal_ID','rw'],suffixes=('','_o')); print(len(m)); 
for c in ['USV','trill','flat','other','treatment']:
    a=m[c] if c!='treatment' else m.tr; b=m[c+'_o'] if c!='treatment' else m.treatment_o.str[:3]
    print(c,(a!=b).sum()); 
    if (a!=b).any(): print(m.loc[a!=b,['L','animal_ID','rw','tr','USV','USV_o','trill','trill_o','flat','flat_o','other','other_o','FM']])
f=o('FM')['Sheet1']; f['rw']=f.reward.map({'BL':'basal','R1':'first','R4':'fourt'}); f['tr']=f.treatment.str[:1]
m=u.merge(f,left_on=['L','animal_ID','rw'],right_on=['line','animal_id','rw'],suffixes=('','_o')); print(len(m)); x=m[(m.FM!=m.count_other_long)]; print('FM differs',len(x)); print(x[['L','animal_ID','rw','tr','USV','FM','count_other_long','csv_file']].to_string())
import re
def p(r):
    g=re.search(r'(WKY|W)(\d+)-(\w+?)-(\w+)_ann',r.csv_file); return g.groups() if g else None
f['p']=f.apply(p,axis=1); print(f[f.p.isna()]); b=f[f.p.notna()]; bad=b[[ (a[0]!=l_ or int(a[1])!=i) for a,l_,i in zip(b.p,b.line,b.animal_id)]]; print(bad)
print(b.p.str[2].value_counts(), b.p.str[3].value_counts()); print(f[(f.animal_id.isin([34,35,8,32,23]))][['csv_file','line','animal_id','treatment','reward','count_other_long']])
ol=o('LOC')['Analysis']; ol.columns=['animal_ID','L','rw','tr','d','v']; ol['reward']=ol.rw.astype(str).map({'ANT':'anticipation','1':'first','4':'fourth'})
m=l.merge(ol,on=['L','animal_ID','reward']); x=m[(abs(m.Distance_moved-m.d)>1e-6)|(abs(m.Velocity-m.v)>1e-6)|(m.treatment.str[:3].str.upper()!=m.tr.str[:3].str.upper())]; print(len(m),'loc diff',x)
for k in('SPT1','SPT2'):
    d=list(o(k).values())[0]; m=s.merge(d,left_on=['L','animal_ID'],right_on=['line','animal_ID'],suffixes=('','_o'))
    print(k,len(m),{c:int(((m[c]-m[c+'_o']).abs()>1e-9).sum()+(m[c].isna()!=m[c+'_o'].isna()).sum()) for c in ['SUC_SPT1','H2O_SPT1','SUC_SPT2','H2O_SPT2','weight1','weight2','norm1','norm2']}, (m.treatment.str[:3].str.upper()!=m.treatment_o.str[:3].str.upper()).sum())
def ln0(v): return np.where(v>0,np.log(np.where(v>0,v,1)),0)
for c in ['USV','trill','FM','flat']:
    g=u.assign(a=np.log1p(u[c]),b=ln0(u[c])).groupby(['L','rw'])
    print(c); print(g[['a','b',c]].agg(['mean','std']).round(3))
d=u[u.rw.isin(['first','fourt'])]
print(d.assign(a=np.log1p(d.USV),b=ln0(d.USV)).groupby(['L','tr'])[['a','b']].agg(['mean','std']).round(2)); print(d.assign(a=np.log1p(d.USV),b=ln0(d.USV)).groupby(['L','tr','rw'])[['a','b']].agg(['mean','std']).round(2))
print(d.groupby(['L','tr'])[['trill','FM','flat']].agg(['mean','std']).round(2)); print(d.groupby(['L','tr','rw'])[['trill','FM','flat']].mean().round(2))
print(l.groupby(['L','treatment','reward']).Distance_moved.agg(['mean','std','count'])); print(l[l.reward!='anticipation'].groupby(['L','treatment']).Distance_moved.agg(['mean','std'])); print(l[l.reward!='anticipation'].groupby(['L']).Distance_moved.agg(['mean','std'])); print(l[l.reward=='anticipation'].groupby(['L']).Distance_moved.agg(['mean','std']))
print(s.groupby('L')[['norm1','norm2']].agg(['mean','std','count']))
from scipy import stats
A,B=s[s.L=='W'],s[s.L=='WKY']; r=stats.ttest_ind(A.norm1,B.norm1,equal_var=False); print(r,r.df)
for i in s.index:
    q=s.drop(i); r=stats.ttest_ind(q[q.L=='W'].norm1,q[q.L=='WKY'].norm1,equal_var=False)
    if abs(r.statistic-3.67)<.03 and abs(r.df-45.8)<.3: print(s.loc[i,['L','animal_ID','norm1']].tolist(),r.statistic,r.df,r.pvalue)
E
uv run --no-project --with pandas,openpyxl,fsspec,aiohttp,requests,scipy,statsmodels python -I $TMPDIR/w/c.py $TMPDIR/w 2>&1
```

```
USV 7896ec255b0d5352de81b85fcd3fb1b3 54eb5ba4622bb5c4f05cf5e7d91fad4bed771bcda08ad951f62fea91c9b1f607
[np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5), np.int64(6), np.int64(7), np.int64(8), np.int64(9), np.int64(10), np.int64(11), np.int64(12), np.int64(13), np.int64(14), np.int64(15), np.int64(16), np.int64(17), np.int64(18), np.int64(19), np.int64(20), np.int64(21), np.int64(22), np.int64(23), np.int64(24)]
192
USV 0
trill 0
flat 0
other 0
treatment 0
FM 00f5ccaf94f258ae95c43044248b437e ae23295955ea0eb0f4cd831b77e1206481d336a0bcbf95efe17a91dcc1fa4d85
216
FM differs 15
       L  animal_ID     rw   tr     USV     FM  count_other_long                                          csv_file
104    W         33  first  Amp   459.0    9.0               168    2024-11-20-W33-R1-AMPH_cropped_annotations.csv
105    W         34  first  Sal    12.0  615.0                 9             2024-11-19-W34-R1-SAL_annotations.csv
106    W         35  first  Amp   947.0  168.0               615    2024-11-19-W35-R1-AMPH_cropped_annotations.csv
140  WKY         33  first  Amp    75.0    4.0                34  2024-12-06-WKY33-R1-AMPH_cropped_annotations.csv
141  WKY         34  first  Sal    15.0    2.0                 4           2024-12-05-WKY34-R1-SAL_annotations.csv
142  WKY         35  first  Amp    12.0   34.0                 2  2024-12-05-WKY35-R1-AMPH_cropped_annotations.csv
168    W         25  fourt  Amp  1334.0    3.0               745            2024-11-24-W25-R4-AMPH_annotations.csv
175    W         32  fourt  Sal     8.0    2.0                 3             2024-11-26-W32-R4-SAL_annotations.csv
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/banjac-2025; cat > entries/banjac-2025/banjac.py <<'E'
"""Loading and tests for Banjac et al. (2025), Scientific Reports, doi:10.1038/s41598-025-27298-x.

Data: ZENODO:24302716 (calls, locomotion, sucrose). The place preference (CPP) tables, and the FM
counts with the name of each annotation file, are read from the OSF project the paper's Data
availability section links (osf.io/ekxm2). Files are streamed into memory and checked against the
hashes the archives publish.

Where the methods come from:
- the log transform of the counts, the ANOVAs, the Welch and paired t-tests and the logistic
  regressions: Methods, "Statistical analyses", as set out in claims/banjac-2025.yaml;
- the two readings of the log transform (LOGS) and of the Bonferroni family: header of the claims
  file, LOG and FAMILY;
- the interaction in the logistic models: Tables 1 and 2;
- time in a compartment is the cumulative duration of the centre point in the zone: the deposited
  EthoVision columns, the only measure of time they hold.
Nothing here draws random numbers.
"""
import hashlib
import io

import fsspec
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats

RECORD = "24302716"
ZENODO_MD5 = {
    "USVs_FINAL.xlsx": "61b1dc596aeeb18070b3ba2bdbe5658d",
    "USVs_2024_LOCOMOTION_FINAL_last10min.xlsx": "298c261eedeadf15fad41f1e4209d70b",
    "SPT_rez_FINAL.xlsx": "d751a9022a1d1ab28ec59a1199be8635",
}
# OSF file name: (file id, size in bytes, SHA-256), all at version 1
OSF_FILES = {
    "CPP_TEST_5min.xlsx": ("68f79632f7117bba164970b0", 18911,
                           "eb4f91746dfca1396eba7ac7c53b6081a1b734798e741dd28dbdbd3ea6d8c254"),
    "CPP_TEST_15min (1).xlsx": ("68f7963437912d6269c406a7", 18569,
                                "71bf0fc51ed4e866b530472d1380b49f5c57704e01f5f7ba65eea9a69abfd49a"),
    "CPP_TEST_30min.xlsx": ("68aec2c897f12eeca1bcf5f4", 24231,
                            "2bc81e9303bc44f2dd04bbebdd3867b0b4f2fcdaeb6979b454fc049fdc47ad49"),
    "USVs_FINAL.xlsx": ("68aec2fcb1f58f0afdaffc79", 11507,
                        "54eb5ba4622bb5c4f05cf5e7d91fad4bed771bcda08ad951f62fea91c9b1f607"),
    "USVs_FM_calls_FINAL.xlsx": ("68f7952694f4f07fc219feac", 16379,
                                 "ae23295955ea0eb0f4cd831b77e1206481d336a0bcbf95efe17a91dcc1fa4d85"),
}
LINES = ["W", "WKY"]
TREATMENTS = ["SAL", "MORPH", "AMPH"]
PAIRS = [("AMPH", "SAL"), ("MORPH", "SAL"), ("AMPH", "MORPH")]
TYPES = ["trill", "FM", "flat"]
COUNTS = ["USV", "trill", "FM", "flat", "other"]


def ln_plus_one(n):
    """LOG reading (a): ln(N + 1)."""
    return np.log1p(n)


def ln_zero_kept(n):
    """LOG reading (b): ln(N), with a zero count set to 0. The one the claims file adopts."""
    n = np.asarray(n, float)
    out = np.log(np.where(n > 0, n, 1.0))
    return np.where(np.isnan(n), np.nan, out)


LOGS = {"a": ln_plus_one, "b": ln_zero_kept}


# ---------------------------------------------------------------- loading

def read_zenodo(name):
    url = f"https://zenodo.org/api/records/{RECORD}/files/{name}/content"
    with fsspec.open(url, block_size=2**20) as f:
        raw = f.read()
    if hashlib.md5(raw).hexdigest() != ZENODO_MD5[name]:
        raise ValueError(f"MD5 of {name} differs from the record's")
    return pd.read_excel(io.BytesIO(raw))


def read_osf(name):
    file_id, size, sha256 = OSF_FILES[name]
    url = f"https://osf.io/download/{file_id}/?version=1"
    with fsspec.filesystem("http").open(url, block_size=2**20, size=size) as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != sha256:
        raise ValueError(f"SHA-256 of {name} differs from OSF's")
    return pd.read_excel(io.BytesIO(raw))


def _line(s):
    return s.map({"Wistar": "W", "Wistar Kyoto": "WKY", "W": "W", "WKY": "WKY"})


def _treatment(s):
    # "Amphetamineetamine" and "Morphineine" occur in the deposited table; the first letter decides
    return s.str[0].map({"A": "AMPH", "M": "MORPH", "S": "SAL"})


def _rat(line, animal):
    return line + animal.astype(int).astype(str)


def load_calls():
    """Call counts, one row per rat and occasion (basal, anticipation, first, fourth)."""
    d = read_zenodo("USVs_FINAL.xlsx")
    out = pd.DataFrame({"line": _line(d.line), "treatment": _treatment(d.treatment)})
    out["rat"] = _rat(out.line, d.animal_ID)
    out["occasion"] = d.Reward.replace({"anticipationicipation": "anticipation"})
    return pd.concat([out, d[COUNTS]], axis=1)


def load_locomotion():
    """Distance (cm) and velocity (cm/s), one row per rat and occasion."""
    d = read_zenodo("USVs_2024_LOCOMOTION_FINAL_last10min.xlsx")
    out = pd.DataFrame({"line": _line(d.line), "treatment": _treatment(d.treatment)})
    out["rat"] = _rat(out.line, d.animal_ID)
    out["occasion"] = d.reward
    out["distance"] = d.Distance_moved
    out["velocity"] = d.Velocity
    return out


def load_sucrose():
    """Sucrose preference tests, one row per rat; the deposited columns with tidy labels."""
    d = read_zenodo("SPT_rez_FINAL.xlsx")
    d["line"], d["treatment"] = _line(d.line), _treatment(d.treatment)
    d["rat"] = _rat(d.line, d.animal_ID)
    return d


def load_fm_by_file():
    """OSF: FM count of each session, with the name of the annotation file it came from."""
    d = read_osf("USVs_FM_calls_FINAL.xlsx")
    out = pd.DataFrame({"rat": _rat(d.line, d.animal_id), "csv_file": d.csv_file,
                        "FM_osf": d.count_other_long})
    out["occasion"] = d.reward.map({"BL": "basal", "R1": "first", "R4": "fourth"})
    return out


def load_cpp(minutes):
    """OSF: time (s) in the drug-paired and the SAL-paired side compartment, one row per rat."""
    name = {5: "CPP_TEST_5min.xlsx", 15: "CPP_TEST_15min (1).xlsx", 30: "CPP_TEST_30min.xlsx"}[minutes]
    d = read_osf(name)
    d = d[d.zone.isin(["In L", "In R"])].copy()
    side = d.zone.str[-1]
    if minutes == 30:
        d["seconds"] = d.cumulative_duration
    else:
        d["seconds"] = np.where(side == "L", d["In zone L / Center-point Cumulative Duration s"],
                                d["In zone R / Center-point Cumulative Duration s"])
    d["paired"] = np.where(side == d.drug_paired_chamber, "drug", "saline")
    d["rat"] = _rat(d.line, d.animal_ID)
    wide = d.pivot(index=["rat", "line", "treatment", "drug_paired_chamber", "drug_with"],
                   columns="paired", values="seconds").reset_index()
    wide.columns.name = None
    return wide


# ---------------------------------------------------------------- tests

def fmt_p(p):
    return f"{p:.2e}" if p < 0.001 else f"{p:.4f}"


def between_anova(d, y, factors=("line", "treatment"), typ=2, contrast="Sum"):
    """Two-way between-subjects ANOVA; rows are taken as independent observations.

    omega_sq is the partial omega squared, df1 (F - 1) / (df1 (F - 1) + N).
    """
    a, b = (f"C({f}, {contrast})" for f in factors)
    fit = smf.ols(f"y ~ {a} * {b}", d.assign(y=d[y])).fit()
    t = sm.stats.anova_lm(fit, typ=typ)
    rows = {}
    for name, key in ((factors[0], a), (factors[1], b), ("interaction", f"{a}:{b}")):
        f, df1 = t.loc[key, "F"], t.loc[key, "df"]
        rows[name] = dict(F=f, df1=int(df1), df2=int(fit.df_resid), p=t.loc[key, "PR(>F)"],
                          omega_sq=max(0, df1 * (f - 1) / (df1 * (f - 1) + len(d))))
    return pd.DataFrame(rows).T


def within_interaction(wide, group):
    """Interaction of a repeated factor (columns of `wide`) with a between factor (`group`).

    Orthonormal contrasts of the repeated factor; the uncorrected F is the usual split-plot F, and
    p_gg uses the Greenhouse-Geisser epsilon of the pooled covariance of the contrasts.
    """
    x, group = np.asarray(wide, float), np.asarray(group)
    k, n, levels = x.shape[1], len(x), np.unique(group)
    basis = np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, : k - 1]]))[0][:, 1:]
    z = x @ basis
    resid = z - np.stack([z[group == g].mean(0) for g in group])
    ss_err = (resid**2).sum()
    ss_int = ((z - z.mean(0)) ** 2).sum() - ss_err
    df1, df2 = (k - 1) * (len(levels) - 1), (k - 1) * (n - len(levels))
    f = (ss_int / df1) / (ss_err / df2)
    s = resid.T @ resid
    eps = np.trace(s) ** 2 / ((k - 1) * np.trace(s @ s))
    return dict(F=f, df1=df1, df2=df2, p=stats.f.sf(f, df1, df2), gg_epsilon=eps,
                p_gg=stats.f.sf(f, df1 * eps, df2 * eps))


def welch(x, y, m=1):
    """Welch's two-tailed t-test, x against y; p_bonf is corrected for m comparisons."""
    r = stats.ttest_ind(x, y, equal_var=False)
    return dict(n1=len(x), n2=len(y), mean1=np.mean(x), mean2=np.mean(y), t=r.statistic, df=r.df,
                p=r.pvalue, p_bonf=min(1, m * r.pvalue))


def paired(x, y, m=1):
    """Paired two-tailed t-test, x against y (same rats in the same order)."""
    r = stats.ttest_rel(x, y)
    return dict(n1=len(x), n2=len(y), mean1=np.mean(x), mean2=np.mean(y), t=r.statistic, df=r.df,
                p=r.pvalue, p_bonf=min(1, m * r.pvalue))


def first_fourth(d, y, line, treatment=None):
    """Wide table, rats by first and fourth administration, for one line."""
    s = d[(d.line == line) & d.occasion.isin(["first", "fourth"])]
    if treatment:
        s = s[s.treatment == treatment]
    return s.pivot(index=["rat", "treatment"], columns="occasion", values=y).reset_index("treatment")


def emission_model(d, call, terms="line * treatment"):
    """Logistic regression of emitting at least one call of a type (references W and SAL).

    Returns the coefficient table (odds ratio, Wald p) and the fit summary (AIC, McFadden R2 and
    likelihood-ratio tests). A group in which every rat or no rat calls gives a coefficient that
    runs off to infinity; its odds ratio is then only a large or small number.
    """
    d = d.assign(emitted=(d[call] > 0).astype(int))
    terms = terms.replace("line", "C(line, Treatment('W'))").replace(
        "treatment", "C(treatment, Treatment('SAL'))")

    def fit(rhs):
        return smf.glm(f"emitted ~ {rhs}", d, family=sm.families.Binomial()).fit()

    full, null = fit(terms), fit("1")
    names = [n.replace("C(line, Treatment('W'))[T.", "").replace(
        "C(treatment, Treatment('SAL'))[T.", "").replace("]", "") for n in full.params.index]
    table = pd.DataFrame({"odds_ratio": np.exp(full.params.values), "p": full.pvalues.values}, index=names)
    info = dict(n=len(d), AIC=full.aic, McFadden=1 - full.llf / null.llf)
    parts = [p.strip() for p in terms.split("*")] if "*" in terms else [p.strip() for p in terms.split("+")]
    if len(parts) == 2:
        additive = fit(" + ".join(parts))
        for label, other in (("line", parts[1]), ("treatment", parts[0])):
            reduced = fit(other)
            info[f"LR_p_{label}"] = stats.chi2.sf(2 * (additive.llf - reduced.llf),
                                                  additive.df_model - reduced.df_model)
        if "*" in terms:
            info["LR_p_interaction"] = stats.chi2.sf(2 * (full.llf - additive.llf),
                                                     full.df_model - additive.df_model)
    return table, info


def within(value, expected, tolerance):
    return abs(value - expected) <= tolerance


def compare(rows):
    """Table of measured against expected values: rows of (quantity, measured, expected, tolerance)."""
    t = pd.DataFrame(rows, columns=["quantity", "measured", "expected", "tolerance"])
    t["within"] = [within(m, e, tol) for m, e, tol in zip(t.measured, t.expected, t.tolerance)]
    return t
E
cat > $TMPDIR/w/d.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); 
import warnings; warnings.filterwarnings('ignore')
from banjac import *
pd.set_option("display.width",200,"display.max_columns",40,"display.max_rows",400)
c=load_calls(); l=load_locomotion(); s=load_sucrose()
for k,f in LOGS.items(): 
    for q in COUNTS: c[f'{q}_{k}']=f(c[q])
ev=c[c.occasion.isin(['first','fourth'])]; lo=l[l.occasion.isin(['first','fourth'])]
b=c[c.occasion=='basal']
for k in 'ab':
    print('#####',k); print(welch(b[b.line=='W'][f'USV_{k}'],b[b.line=='WKY'][f'USV_{k}']))
    print(within_interaction(b[[f'{t}_{k}' for t in TYPES]],b.line)); print(between_anova(ev,f'USV_{k}'))
    for L in LINES:
        for x,y in PAIRS: print(L,x,y,welch(ev[(ev.line==L)&(ev.treatment==x)][f'USV_{k}'],ev[(ev.line==L)&(ev.treatment==y)][f'USV_{k}'],3))
        for oc in('first','fourth'):
            e=ev[(ev.line==L)&(ev.occasion==oc)]
            print(L,oc,'AMPH-SAL',welch(e[e.treatment=='AMPH'][f'USV_{k}'],e[e.treatment=='SAL'][f'USV_{k}'],3))
        w=first_fourth(c,f'USV_{k}',L); print(L,'int',within_interaction(w[['first','fourth']],w.treatment), 'indep',between_anova(ev[ev.line==L],f'USV_{k}',('occasion','treatment')).loc['interaction'].to_dict())
        for t in TREATMENTS: q=w[w.treatment==t]; print(L,t,'4v1',paired(q.fourth,q['first'],3))
    for t in TREATMENTS: e=ev[ev.treatment==t]; print(t,'WKY-W',welch(e[e.line=='WKY'][f'USV_{k}'],e[e.line=='W'][f'USV_{k}'],3))
    for oc in('first','fourth'): e=ev[(ev.treatment=='AMPH')&(ev.occasion==oc)]; print(oc,'AMPH WKY-W',welch(e[e.line=='WKY'][f'USV_{k}'],e[e.line=='W'][f'USV_{k}'],2))
    a=c[(c.occasion=='anticipation')&c.USV.notna()]
    for ty in(2,3): print('antic',ty,between_anova(a,f'USV_{k}',typ=ty))
print('######## LOC'); lo=lo.assign(v600=lo.velocity*600); l['v600']=l.velocity*600
for y in('distance','v600'):
    print('==',y); print(between_anova(lo,y)); print(lo.groupby(['line','treatment'])[y].mean())
    for x,z_ in PAIRS: print(x,z_,welch(lo[lo.treatment==x][y],lo[lo.treatment==z_][y],3))
    for L in LINES:
        for x,z_ in PAIRS: print(L,x,z_,welch(lo[(lo.line==L)&(lo.treatment==x)][y],lo[(lo.line==L)&(lo.treatment==z_)][y],3))
        w=first_fourth(l,y,L); print(L,'int',within_interaction(w[['first','fourth']],w.treatment))
        for t in TREATMENTS: q=w[w.treatment==t]; print(L,t,'4v1',paired(q.fourth,q['first'],3))
        e=lo[(lo.line==L)&(lo.occasion=='first')]; print(L,'first AMPH-SAL',welch(e[e.treatment=='AMPH'][y],e[e.treatment=='SAL'][y],3))
    for t in TREATMENTS: e=lo[lo.treatment==t]; print(t,'WKY-W',welch(e[e.line=='WKY'][y],e[e.line=='W'][y],3))
    print('antic',between_anova(l[l.occasion=='anticipation'],y))
print('####### LOGIT')
sets={'all':ev,'first':ev[ev.occasion=='first'],'fourth':ev[ev.occasion=='fourth']}
for n,d in sets.items():
    for q in TYPES:
        for tm in('line * treatment','line + treatment'):
            t,i=emission_model(d,q,tm); print(n,q,tm,i); print(t)
    print(d.assign(**{q:d[q]>0 for q in TYPES}).groupby(['line','treatment'])[TYPES].sum())
for q in('trill','flat'):
    for L in LINES: t,i=emission_model(a[a.line==L],q,'treatment'); print('antic',q,L,i); print(t)
    t,i=emission_model(a,q); print('antic',q,i); print(t)
print(a.assign(trill=a.trill>0,flat=a.flat>0).groupby(['line','treatment'])[['trill','flat']].sum())
print('####### SPT')
for n,d in {'70':s[s.norm2.notna()],'-WKY22':s[s.norm2.notna()&(s.rat!='WKY22')],'-W8':s[s.norm2.notna()&(s.rat!='W8')]}.items():
    for con in('Sum','Treatment'): print(n,con); print(between_anova(d,'norm2',typ=3,contrast=con))
    print(d.groupby('line').norm2.mean())
print('####### CPP')
for m in(5,15,30):
    w=load_cpp(m); print(m,w.shape,w[w.isna().any(axis=1)], w[(w.drug<=0)|(w.saline<=0)])
    if m==5: print(pd.crosstab([w.line,w.treatment],[w.drug_paired_chamber,w.drug_with]))
    w=w.dropna(); w[['drug','saline']]=np.log(w[['drug','saline']]); print(w.groupby(['line','treatment'])[['drug','saline']].agg(['mean','std','count']).round(2))
    for L in LINES:
        q=w[w.line==L]; g=q.melt(id_vars=['rat','treatment'],value_vars=['drug','saline'],var_name='comp',value_name='ls')
        print(L,between_anova(g,'ls',('comp','treatment'))); print('rep',within_interaction(q[['drug','saline']],q.treatment))
        for t in TREATMENTS: r=q[q.treatment==t]; print(t,welch(r.drug,r.saline,3),'PAIRED',paired(r.drug,r.saline,3))
E
uv run --no-project --with pandas,openpyxl,fsspec,aiohttp,requests,scipy,statsmodels python -I $TMPDIR/w/d.py $PWD/entries/banjac-2025 2>&1 | sed 's/np.float64(\([^)]*\))/\1/g' > $TMPDIR/w/d.out; rm -rf entries/banjac-2025/__pycache__; wc $TMPDIR/w/d.out; sed -E 's/([0-9]\.[0-9]{4})[0-9]+/\1/g' $TMPDIR/w/d.out | head -c 28000
```

```
491  4209 43305 /tmp/claude-1001/w/d.out
##### a
{'n1': 36, 'n2': 36, 'mean1': 4.9309, 'mean2': 3.0473, 't': 7.9258, 'df': 69.0105, 'p': 2.7293e-11, 'p_bonf': 2.7293e-11}
{'F': 6.4070, 'df1': 2, 'df2': 140, 'p': 0.0021, 'gg_epsilon': 0.9640, 'p_gg': 0.0024}
                      F  df1    df2             p  omega_sq
line          68.7347  1.0  138.0  8.9626e-14  0.3199
treatment    134.7531  2.0  138.0  3.5676e-33  0.6500
interaction   11.2740  2.0  138.0  2.9168e-05  0.1248
W AMPH SAL {'n1': 24, 'n2': 24, 'mean1': 6.7079, 'mean2': 2.0455, 't': 17.8760, 'df': 35.9196, 'p': 1.8388e-19, 'p_bonf': 5.5164e-19}
W MORPH SAL {'n1': 24, 'n2': 24, 'mean1': 2.0580, 'mean2': 2.0455, 't': 0.0336, 'df': 43.3934, 'p': 0.9732, 'p_bonf': 1}
W AMPH MORPH {'n1': 24, 'n2': 24, 'mean1': 6.7079, 'mean2': 2.0580, 't': 14.5729, 'df': 31.2857, 'p': 1.7146e-15, 'p_bonf': 5.1439e-15}
W first AMPH-SAL {'n1': 12, 'n2': 12, 'mean1': 6.3900, 'mean2': 1.8632, 't': 14.6941, 'df': 21.2799, 'p': 1.2879e-12, 'p_bonf': 3.8637e-12}
W fourth AMPH-SAL {'n1': 12, 'n2': 12, 'mean1': 7.0257, 'mean2': 2.2277, 't': 11.8063, 'df': 12.3809, 'p': 4.2142e-08, 'p_bonf': 1.2642e-07}
W int {'F': 1.3378, 'df1': 2, 'df2': 33, 'p': 0.2762, 'gg_epsilon': 1.0, 'p_gg': 0.2762} indep {'F': 0.6202, 'df1': 2.0, 'df2': 66.0, 'p': 0.5409, 'omega_sq': 0.0}
W SAL 4v1 {'n1': 12, 'n2': 12, 'mean1': 2.2277, 'mean2': 1.8632, 't': 1.1596, 'df': np.int64(11), 'p': 0.2707, 'p_bonf': 0.8122}
W MORPH 4v1 {'n1': 12, 'n2': 12, 'mean1': 2.0214, 'mean2': 2.0945, 't': -0.1766, 'df': np.int64(11), 'p': 0.8629, 'p_bonf': 1}
W AMPH 4v1 {'n1': 12, 'n2': 12, 'mean1': 7.0257, 'mean2': 6.3900, 't': 4.8938, 'df': np.int64(11), 'p': 0.0004, 'p_bonf': 0.0014}
WKY AMPH SAL {'n1': 24, 'n2': 24, 'mean1': 3.6087, 'mean2': 1.2704, 't': 5.0650, 'df': 34.4837, 'p': 1.3666e-05, 'p_bonf': 4.0999e-05}
WKY MORPH SAL {'n1': 24, 'n2': 24, 'mean1': 0.7357, 'mean2': 1.2704, 't': -2.0086, 'df': 42.8855, 'p': 0.0508, 'p_bonf': 0.1526}
WKY AMPH MORPH {'n1': 24, 'n2': 24
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
sed -E 's/([0-9]\.[0-9]{4})[0-9]+/\1/g' $TMPDIR/w/d.out | grep -n '^15 ' ; sed -E 's/([0-9]\.[0-9]{4})[0-9]+/\1/g' $TMPDIR/w/d.out | sed -n '/^15 (/,$p'; date -u
cat > $TMPDIR/w/e.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); 
from banjac import *
c=load_calls(); s=load_sucrose()
d=s[s.norm2.notna()]
for con in('Sum','Treatment'):
    for ty in (1,2,3):
        for i in [None]+list(d.index):
            q=d if i is None else d.drop(i); r=between_anova(q,'norm2',typ=ty,contrast=con)
            if abs(r.F['line']-6.91)<.02 or i is None: print(con,ty,None if i is None else d.rat[i],r.F.round(3).tolist(),r.p.round(4).tolist())
# try to find F(2,60)=8.52: add a two-level factor (12 cells)
c['y']=ln_zero_kept(c.USV); w=c[(c.line=='WKY')&c.occasion.isin(['first','fourth'])].copy(); w['cohort']=w.rat.str[3:].astype(int)>24
f=smf.ols('y~C(occasion,Sum)*C(treatment,Sum)*C(cohort,Sum)',w).fit(); print(sm.stats.anova_lm(f,typ=3))
b=c[c.occasion=='basal']
lg=b.melt(id_vars=['rat','line'],value_vars=TYPES,var_name='type',value_name='n')
for n,g in (('raw',lambda x:x),('log1p',np.log1p),('log10',lambda x:np.log10(x+1)),('sqrt',np.sqrt)):
    v=g(b[TYPES].astype(float)); print(n,within_interaction(v,b.line))
print(b.assign(share=b.trill/b.USV)[['line','share']].groupby('line').mean())
fm=load_fm_by_file(); m=c.merge(fm,on=['rat','occasion']); print((m.FM_osf>m.other).sum(),(m.FM>m.other).sum(), m[m.FM_osf>m.other][['rat','occasion','USV','trill','flat','FM','FM_osf','other']])
print(m[m.FM>m.other][['rat','occasion','USV','trill','flat','FM','FM_osf','other']])
e=m[m.occasion!='basal']; print(e.groupby(['line','treatment'])[['FM','FM_osf']].mean().round(2)); print(e.groupby(['line','treatment','occasion'])[['FM','FM_osf']].mean().round(2)); print(e.assign(a=e.FM>0,b=e.FM_osf>0).groupby(['line','treatment','occasion'])[['a','b']].sum())
E
uv run --no-project --with pandas,openpyxl,fsspec,aiohttp,requests,scipy,statsmodels python -I $TMPDIR/w/e.py $PWD/entries/banjac-2025 2>&1; rm -rf entries/banjac-2025/__pycache__
```

```
433:15 (72, 7)       rat line treatment drug_paired_chamber drug_with     drug  saline
15 (72, 7)       rat line treatment drug_paired_chamber drug_with     drug  saline
53  WKY25  WKY      AMPH                   L   stripes  164.987     NaN Empty DataFrame
Columns: [rat, line, treatment, drug_paired_chamber, drug_with, drug, saline]
Index: []
                drug             saline            
                mean   std count   mean   std count
line treatment                                     
W    AMPH       5.51  0.26    12   5.39  0.31    12
     MORPH      5.17  0.40    12   5.45  0.37    12
     SAL        5.44  0.25    12   5.50  0.34    12
WKY  AMPH       5.32  0.50    11   5.28  0.27    11
     MORPH      5.62  0.40    12   5.16  0.35    12
     SAL        5.39  0.34    12   5.49  0.46    12
W                     F  df1   df2         p  omega_sq
comp         0.9175  1.0  66.0  0.3416  0.0000
treatment    1.7612  2.0  66.0  0.1798  0.0207
interaction  2.2681  2.0  66.0  0.1115  0.0340
rep {'F': 1.7122, 'df1': 2, 'df2': 33, 'p': 0.1960, 'gg_epsilon': 1.0, 'p_gg': 0.1960}
SAL {'n1': 12, 'n2': 12, 'mean1': 5.4434, 'mean2': 5.4991, 't': -0.4569, 'df': 20.3795, 'p': 0.6525, 'p_bonf': 1} PAIRED {'n1': 12, 'n2': 12, 'mean1': 5.4434, 'mean2': 5.4991, 't': -0.3986, 'df': np.int64(11), 'p': 0.6977, 'p_bonf': 1}
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def \|errors.append\|fail(\|problems.append\|raise SystemExit" tools/entry.py | cut -c1-230 | head -150; cat schemas/attempt.schema.json | python3 -c "
import json,sys; d=json.load(sys.stdin); print(json.dumps(d['properties'].get('findings'),indent=0)[:5000]); print(json.dumps(d['properties'].get('inputs'))); print(json.dumps(d['properties']['outcomes'])[:3500]); print(d['required'], d['properties']['schema_version'], json.dumps(d['properties']['provenance'])[:1800])"
```

```
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
84:        self.errors.append(f"{where}: {message}")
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
475:def _local_data(code: str, start: int) -> bool:
488:def _derivation_checks(report: Report, where, code: str) -> None:
507:def python_of(entry_dir: Path) -> str:
521:def set_python(entry_dir: Path, version: str) -> None:
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print([c['metadata'].get('tags') for c in nb['cells']])
print(''.join(nb['cells'][-1]['source']))"; tail -30 entries/fouke-2025/README.md; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/fouke-2025-01.yaml')); print(d.keys()); print(yaml.dump(d['findings'][:3]))
E
head -12 entries/fouke-2025/requirements.lock.txt; cat questions/README.md | head -30; sed -n 1,80p tools/entry.py
```

```
[None, None, None, ['sanity'], None, ['sanity'], None, ['sanity'], None, ['sanity'], None, ['sanity'], None, ['sanity'], None, None, None, None, None, ['claim:stimulus-code-link'], ['claim:stimulus-code-link'], ['claim:stimulus-code-link'], None, None, ['claim:fig1d-dc-faster-all-codes'], ['claim:fig1d-dc-faster-all-codes'], None, None, ['claim:fig1d-median-velocity'], ['claim:fig1d-median-velocity'], ['claim:fig1d-median-velocity'], None, None, ['claim:fig1d-zf-forward-faster-than-static'], None, None, ['claim:fig1d-dc-no-modulation'], ['claim:fig1d-dc-no-modulation'], None, None, ['claim:fig1d-dc-faster-oblique'], None, None, ['claim:fig1g-follow-direction'], ['claim:fig1g-follow-direction'], None, None, ['claim:fig1h-zf-higher-angular-acceleration'], ['claim:fig1h-zf-higher-angular-acceleration'], None, None, None, ['claim:figs1e-dc-respond-less-monocular'], ['claim:figs1e-dc-respond-less-monocular'], None, None, ['claim:fig1c-continuous-vs-bouts'], None, None]
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

| Claim | Data | Outcome |
|---|---|---|
| stimulus-code-link | with inputs | reproduced |
| fig1d-dc-faster-all-codes | dandiset | reproduced |
| fig1d-median-velocity | with inputs | reproduced |
| fig1d-zf-forward-faster-than-static | with inputs | reproduced |
| fig1d-dc-no-modulation | with inputs | not reproduced |
| fig1d-dc-faster-oblique | with inputs | reproduced |
| fig1g-follow-direction | with inputs | partially reproduced |
| fig1h-zf-higher-angular-acceleration | with inputs | not reproduced |
| figs1e-dc-respond-less-monocular | with inputs | reproduced |
| fig1c-continuous-vs-bouts | dandiset | reproduced |
| fig1cef-representative-values | dandiset | blocked: metadata insufficient |
| fig2d, fig2g, fig2h, fig2k, fig2l, fig3e, fig3cd, fig4f, fig4hi | dandiset | blocked: data missing |
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 182,475p tools/entry.py
```

```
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
    for name in sorted(set(listed) - set(present)):
        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
    helpers = entry.get("helpers", [])
    for name in helpers:
        if not (entry_dir / name).is_file():
            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")

[... 275 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/ca3783cd2e44eda1ad27c31ba298f761/dataviz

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
cd /tmp/claude-1001/bundled-skills/2.1.354/ca3783cd2e44eda1ad27c31ba298f761/dataviz; grep -n -i -m40 "categorical\|surface\|text-\|ink\|slot" references/palette.md | cut -c1-220; node scripts/validate_palette.js "#2a78d6,#1baf7a" --mode light; cd  date -u
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
47:## Categorical palette
50:dark surface, not a separate palette:
52:| Slot | Hue | Light | Dark |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
77:aqua, yellow, magenta) sit below 3:1 contrast on the light surface: the
79:steps sit in the dark band (OKLCH L ~ 0.48-0.70), clear 3:1 on the dark surface,
83:The slot **ordering** is the CVD-safety mechanism, not cosmetic - candidate
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 50,64p /tmp/claude-1001/bundled-skills/2.1.354/ca3783cd2e44eda1ad27c31ba298f761/dataviz/references/palette.md; python3 -c "import nbformat;print(nbformat.__version__)"
cat > $TMPDIR/w/build.py <<'PYEOF'
import nbformat, sys
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell
cells=[]
def md(s): cells.append(new_markdown_cell(s.strip()))
def code(s,*tags): cells.append(new_code_cell(s.strip(),metadata={"tags":list(tags)} if tags else {}))
def result(s): md("**Result: "+s.strip())

md("""
# Reproducing Banjac et al. (2025) from ZENODO:24302716

**Paper.** Banjac A, Elersič K, Živin M, Zorović M (2025). Differential effects of amphetamine on
ultrasonic vocalizations and locomotor activity in a rat model of endogenous depression.
*Scientific Reports*. [doi:10.1038/s41598-025-27298-x](https://doi.org/10.1038/s41598-025-27298-x).
The claims file was written from the open access version of record (Europe PMC, PMC12686103) and
Supplementary file 1. Figures 1 to 6 were not seen.

**Dataset.** [ZENODO:24302716](https://zenodo.org/records/24302716), doi:10.5281/zenodo.24302716,
published 2025-05-22. The paper cites no Zenodo version. This record is pinned because it is the only
version of the deposit (concept record 24302715). A published record's files cannot change. MD5 of
the files read:

| File | MD5 |
|---|---|
| USVs_FINAL.xlsx | 61b1dc596aeeb18070b3ba2bdbe5658d |
| USVs_2024_LOCOMOTION_FINAL_last10min.xlsx | 298c261eedeadf15fad41f1e4209d70b |
| SPT_rez_FINAL.xlsx | d751a9022a1d1ab28ec59a1199be8635 |

The record also holds tables of BDNF and ΔFosB measurements, which belong to the doctoral thesis and
not to this paper. They are not used.

**Second deposit.** The paper's Data availability section links the OSF project
[ekxm2](https://osf.io/ekxm2/), which holds the place preference (CPP) tables that Zenodo lacks. The two
CPP claims are tested on it. It also holds the FM counts with the name of each annotation file, used
here to check the FM column on Zenodo. All five files are at version 1. The project was last modified
2026-05-11, and the files read date from 2025-08-27 and 2025-10-21. SHA-256:

| File (OSF id) | SHA-256 |
|---|---|
| CPP_TEST_5min.xlsx (68f79632f7117bba164970b0) | eb4f91746dfca1396eba7ac7c53b6081a1b734798e741dd28dbdbd3ea6d8c254 |
| CPP_TEST_15min (1).xlsx (68f7963437912d6269c406a7) | 71bf0fc51ed4e866b530472d1380b49f5c57704e01f5f7ba65eea9a69abfd49a |
| CPP_TEST_30min.xlsx (68aec2c897f12eeca1bcf5f4) | 2bc81e9303bc44f2dd04bbebdd3867b0b4f2fcdaeb6979b454fc049fdc47ad49 |
| USVs_FINAL.xlsx (68aec2fcb1f58f0afdaffc79) | 54eb5ba4622bb5c4f05cf5e7d91fad4bed771bcda08ad951f62fea91c9b1f607 |
| USVs_FM_calls_FINAL.xlsx (68f7952694f4f07fc219feac) | ae23295955ea0eb0f4cd831b77e1206481d336a0bcbf95efe17a91dcc1fa4d85 |

No random numbers are drawn anywhere in this notebook.

**Readings.** The claims file leaves two choices open for the calls, and both are run throughout.
LOG (a) is ln(N + 1), and LOG (b) is ln(N) with a zero count set to 0, the one it prefers. For the
Bonferroni correction (FAMILY), the corrected and the uncorrected p are both printed
(`p_bonf` and `p`).

| Claims | Data | Status |
|---|---|---|
| Basal calls (3 claims) | Zenodo | tested |
| Drug-evoked calls (10 claims) | Zenodo | tested |
| Locomotion (6 claims) | Zenodo | tested |
| Call types and their probability (7 claims) | Zenodo | tested |
| Place preference (2 claims) | OSF ekxm2 | tested |
| Sucrose preference (3 claims) | Zenodo | tested |
| Anticipatory calls and locomotion (3 claims) | Zenodo | tested |

No claim is blocked.
""")
code("""
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.tools.sm_exceptions import PerfectSeparationWarning

import banjac as bj

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
pd.set_option("display.float_format", lambda v: f"{v:.4g}" if abs(v) < 1e4 else f"{v:.3e}")
# Expected in the logistic models: groups in which every rat, or none, emits a call type.
warnings.filterwarnings("ignore", category=PerfectSeparationWarning)

calls = bj.load_calls()
loco = bj.load_locomotion()
sucrose = bj.load_sucrose()
fm_osf = bj.load_fm_by_file()
cpp = {m: bj.load_cpp(m) for m in (5, 15, 30)}

for reading, log in bj.LOGS.items():
    for q in bj.COUNTS:
        calls[f"{q}_{reading}"] = log(calls[q])
basal = calls[calls.occasion == "basal"]
anticip = calls[calls.occasion == "anticipation"].dropna(subset=["USV"])
evoked = calls[calls.occasion.isin(["first", "fourth"])]
moved = loco[loco.occasion.isin(["first", "fourth"])]


def pick(d, column, **where):
    for k, v in where.items():
        d = d[d[k] == v]
    return d[column]


def tests(rows):
    # rows: {label: result of bj.welch or bj.paired}
    print(pd.DataFrame(rows).T.to_string())
""")
md("""
## Data check

Rats are named by line and number (W1, WKY1): the files number the rats of each line from 1 to 36, so
`animal_ID` alone does not identify a rat.
""")
code("""
print("Calls, rats per line, treatment group and occasion:")
print(calls.groupby(["line", "treatment", "occasion"]).rat.nunique().unstack().to_string())
print("\\nLocomotion, rats per line, treatment group and occasion:")
print(loco.groupby(["line", "treatment", "occasion"]).rat.nunique().unstack().to_string())
print("\\nSucrose, rows:", len(sucrose), "; values of norm1 (SPT1):", sucrose.norm1.notna().sum(),
      "; of norm2 (SPT2):", sucrose.norm2.notna().sum())
print("Repeated rat and occasion: calls", calls.duplicated(["rat", "occasion"]).sum(),
      ", locomotion", loco.duplicated(["rat", "occasion"]).sum(), ", sucrose", sucrose.duplicated("rat").sum())
print("Identical rows of counts with more than 20 calls:",
      calls[calls.USV > 20].duplicated(bj.COUNTS).sum(),
      "; identical distances:", loco.duplicated("distance").sum())
groups = [d.groupby("rat").treatment.agg(lambda t: "/".join(sorted(set(t)))) for d in (calls, loco, sucrose)]
print("Rats whose treatment group differs between or within the three files:",
      int(((groups[0] != groups[1]) | (groups[0] != groups[2])).sum()))
print("Rows without counts:", calls[calls.USV.isna()][["rat", "treatment", "occasion"]].values.tolist())
print("\\nRanges:")
print(calls[bj.COUNTS].describe().loc[["count", "min", "50%", "max"]].to_string())
print(loco[["distance", "velocity"]].describe().loc[["count", "min", "50%", "max"]].to_string())
print(sucrose[["SUC_SPT1", "H2O_SPT1", "SUC_SPT2", "H2O_SPT2", "weight1", "weight2", "norm1", "norm2"]]
      .describe().loc[["count", "min", "50%", "max"]].to_string())
print("\\nnorm1 and norm2 are sucrose (g) / weight (g), largest difference:",
      (sucrose.norm1 - sucrose.SUC_SPT1 / sucrose.weight1).abs().max(),
      (sucrose.norm2 - sucrose.SUC_SPT2 / sucrose.weight2).abs().max())
print("\\nCPP (OSF), rats and missing values per file:",
      {m: (len(d), int(d[["drug", "saline"]].isna().sum().sum())) for m, d in cpp.items()})
print("CPP, range of time in a side compartment (s):",
      {m: (round(d[["drug", "saline"]].min().min(), 1), round(d[["drug", "saline"]].max().max(), 1))
       for m, d in cpp.items()})
""","sanity")
md("""
All six groups of 12 rats are complete at every occasion, except that W33 has no anticipatory calls
(the paper reports one such rat). The treatment groups agree between the three files. Weights,
sucrose and water are in grams and the normalised intake follows from them.

### Checks that found a problem
""")
code("""
raw = bj.read_zenodo("USVs_FINAL.xlsx")
print(raw.treatment.value_counts().to_string())
print(raw.Reward.value_counts().to_string())
""","finding-labels")
code("""
fm = calls.merge(fm_osf, on=["rat", "occasion"])
wrong = fm[fm.FM != fm.FM_osf]
print("Sessions with an FM count in both deposits:", len(fm), "; that differ:", len(wrong))
print(wrong[["rat", "treatment", "occasion", "USV", "FM", "FM_osf", "csv_file"]].to_string(index=False))
over = calls[calls.FM > calls.USV]
print("\\nOn Zenodo alone, sessions with more FM calls than calls in total:")
print(over[["rat", "treatment", "occasion", "USV", "trill", "FM", "flat", "other"]].to_string(index=False))
print("Of these with the OSF counts:", int((fm.FM_osf > fm.USV).sum()))
print("\\nMean FM count per group, first and fourth administration together (table S3 prints 602.54, 12.17, "
      "5.58 for W and 78.04, 0.58, 1.58 for WKY, in the order AMPH, MORPH, SAL):")
print(fm[fm.occasion != "basal"].groupby(["line", "treatment"])[["FM", "FM_osf"]].mean().round(2).to_string())
""","finding-fm-misfiled")
md("""
In 15 of 216 sessions the FM count on Zenodo differs from the count OSF gives for the annotation file
of that rat and session. Most of the values are those of another rat of the same block (W33, W34
and W35 after the first administration are rotated, for example). The OSF counts give the means of the
paper's table S3 and the Zenodo counts do not, so the Zenodo column is the one in error. The claims are
tested on the Zenodo column, and every claim that uses FM counts after an administration is also run on
the OSF counts. The basal FM counts are the same in both.
""")
code("""
d = calls.dropna(subset=["USV"])
print("Sessions:", len(d))
print("USV = trill + flat + other:", int((d.USV == d.trill + d.flat + d.other).sum()))
print("USV = trill + flat + FM + other:", int((d.USV == d.trill + d.flat + d.FM + d.other).sum()))
print("\\nThe session that fits neither:")
print(d[(d.USV != d.trill + d.flat + d.other) & (d.USV != d.trill + d.flat + d.FM + d.other)]
      [["rat", "treatment", "occasion"] + bj.COUNTS].to_string(index=False))
still = fm[(fm.FM_osf > fm.other)]
print("\\nSessions whose FM count is above `other`, with the OSF counts:")
print(still[["rat", "occasion", "USV", "trill", "flat", "FM_osf", "other"]].to_string(index=False))
""","finding-other-includes-fm")
md("""
`other` holds every call that is neither trill nor flat, FM calls included. The paper defines "other" as
calls in none of the three types, and the README calls it a "specific subtype". No claim uses `other`.
""")
code("""
t = loco.assign(tracked_s=loco.distance / loco.velocity)
print("Distance / velocity, the time tracked (s), over 216 sessions:")
print(t.tracked_s.describe().round(1).to_string())
short = t[t.tracked_s < 590].sort_values("tracked_s")
print("\\nSessions with less than 590 s of 600:", len(short), "; by line and occasion:")
print(short.groupby(["line", "occasion"]).size().to_string())
print("\\nThe shortest:")
print(short.head(8)[["rat", "treatment", "occasion", "distance", "velocity", "tracked_s"]].round(1).to_string(index=False))
""","finding-tracking-time")
md("""
`Distance_moved` is described as the total over the 10 min. Divided by the mean velocity it gives the
time the animal was tracked, which is close to 600 s in most sessions and much less in some WKY
sessions, down to 6 s. In those the distance is too small. The locomotion claims are tested on the
distance, as the paper did, and repeated with velocity × 600 s, which corrects for the untracked time.
""")
code("""
s = sucrose
print("Largest water intakes in SPT1 (g):")
print(s.nlargest(3, "H2O_SPT1")[["rat", "treatment", "SUC_SPT1", "H2O_SPT1", "norm1", "norm2"]].to_string(index=False))
print("\\nSPT1, W against WKY; the paper prints t = 3.67, df = 45.80, p = 0.0006, one rat missing:")
print("  all", len(s), "rats:", {k: round(v, 5) for k, v in bj.welch(s[s.line == "W"].norm1, s[s.line == "WKY"].norm1).items()})
hits = []
for r in s.rat:
    q = s[s.rat != r]
    w = bj.welch(q[q.line == "W"].norm1, q[q.line == "WKY"].norm1)
    if round(w["t"], 2) == 3.67 and round(w["df"], 2) == 45.80:
        hits.append((r, round(w["t"], 4), round(w["df"], 3), round(w["p"], 5)))
print("  rats whose removal gives the printed t and df:", hits)
print("\\nSPT2, line effect; the paper prints F(1,63) = 6.91, p = 0.0107:")
v = s.dropna(subset=["norm2"])
for r in (None, "W8", "WKY22"):
    q = v[v.rat != r]
    for typ in (1, 2, 3):
        a = bj.between_anova(q, "norm2", typ=typ).loc["line"]
        print(f"  without {r}: type {typ}, F(1,{int(a.df2)}) = {a.F:.3f}, p = {a.p:.4f}")
""","finding-w8-water")
md("""
The paper reports one missing SPT1 value, but the file has all 72. W8 is recorded with 246 g of water
drunk from a 250 ml bottle, against 11 g or less in every other rat. Leaving W8 out is the only
single removal that gives the printed t and df of SPT1. It also gives the printed F and df of SPT2, with
Type I sums of squares. So W8 is very likely the rat the paper left out, and nothing in the file or the
README says so.
""")
code("""
s = sucrose
gap = s[s.TOTAL_SPT1.isna() | s.TOTAL_SPT2.isna() | s.norm2.isna()]
print(gap[["rat", "SUC_SPT1", "H2O_SPT1", "TOTAL_SPT1", "SUC_SPT2", "H2O_SPT2", "TOTAL_SPT2", "norm2"]].to_string(index=False))
""","finding-spt-totals")
code("""
import json
import fsspec
with fsspec.open(f"https://zenodo.org/api/records/{bj.RECORD}") as f:
    record = json.load(f)
print("Files of the Zenodo record:")
for f in record["files"]:
    print("  ", f["key"], f["size"])
print("Mentions of OSF or place preference in its description:",
      [w for w in ("osf", "preference", "CPP") if w.lower() in record["metadata"]["description"].lower()])
osf_calls = bj.read_osf("USVs_FINAL.xlsx")
print("\\nOSF call table: rats per line", osf_calls.groupby("line").animal_ID.nunique().to_dict(),
      ", columns", osf_calls.columns.tolist())
""","finding-no-cpp")
md("""
### Overview
""")
code("""
BLUE, ORANGE, INK, MUTED = "#257de0", "ORANGEHEX", "#191919", "#666666"
fig, axes = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
for ax, d, y, title in ((axes[0], evoked, "USV", "50-kHz calls + 1 (minutes 10 to 20, log scale)"),
                        (axes[1], moved, "distance", "Distance moved (cm, minutes 10 to 20)")):
    ticks, names = [], []
    for i, (treatment, occasion) in enumerate((t, o) for t in bj.TREATMENTS for o in ("first", "fourth")):
        for line, colour, shift in (("W", BLUE, -0.18), ("WKY", ORANGE, 0.18)):
            v = np.sort(pick(d, y, line=line, treatment=treatment, occasion=occasion).values.astype(float))
            v = v + 1 if y == "USV" else v
            x = i + shift + np.linspace(-0.1, 0.1, len(v))
            ax.scatter(x, v, s=26, color=colour, edgecolor="white", linewidth=0.8,
                       label=line if i == 0 else None, zorder=3)
            middle = np.exp(np.log(v).mean()) if y == "USV" else v.mean()
            ax.plot([i + shift - 0.15, i + shift + 0.15], [middle] * 2, color=INK, linewidth=2, zorder=4)
        ticks.append(i)
        names.append(f"{treatment}\\n{occasion}")
    ax.set_xticks(ticks, names)
    ax.set_title(title, fontsize=10, color=INK, loc="left")
    ax.tick_params(colors=MUTED)
    ax.grid(axis="y", color="#e6e6e6", linewidth=0.8)
    ax.spines[["top", "right"]].set_visible(False)
    print(f"{y}: plotted range {d[y].min():.4g} to {d[y].max():.4g}; no point is outside the axes")
axes[0].set_yscale("log")
axes[0].legend(frameon=False, title="Line")
plt.show()
""")
md("""
Each dot is a rat, and the black bar is the group mean (for the calls, the mean of ln(N + 1),
transformed back).

## Basal calls

### fig2a-basal-calls-fewer-in-wky

> WKY rats emit fewer basal 50-kHz calls than W rats.
""")
code("""
for r in "ab":
    w = bj.welch(pick(basal, f"USV_{r}", line="W"), pick(basal, f"USV_{r}", line="WKY"))
    print(f"LOG {r}: t = {w['t']:.3f}, df = {w['df']:.2f}, p = {bj.fmt_p(w['p'])}")
    print(bj.compare([("W mean", w["mean1"], 4.92, 0.492), ("WKY mean", w["mean2"], 2.96, 0.296)]).to_string(index=False))
print("Median raw count: W", pick(basal, "USV", line="W").median(), ", WKY", pick(basal, "USV", line="WKY").median())
""","claim:fig2a-basal-calls-fewer-in-wky")
result("""reproduced.** WKY rats call less (LOG b: means 4.92 and 2.96, t = 7.776, df = 69.94), which are
the paper's printed values. LOG (a) gives the same outcome.""")
md("""
### fig2b-basal-line-by-type-interaction

> The difference between the lines in basal calling depends on the call type (trill, FM, flat), with a
> significant interaction of line and call type.
""")
code("""
for r in "ab":
    i = bj.within_interaction(basal[[f"{t}_{r}" for t in bj.TYPES]], basal.line)
    print(f"LOG {r}: F({i['df1']},{i['df2']}) = {i['F']:.2f}, p = {bj.fmt_p(i['p'])}; Greenhouse-Geisser "
          f"epsilon {i['gg_epsilon']:.3f}, p = {bj.fmt_p(i['p_gg'])}")
print("The paper prints F(2,140) = 3.71, p = 0.0269.")
""","claim:fig2b-basal-line-by-type-interaction")
result("""reproduced.** The interaction is significant under both LOG readings (F(2,140) = 6.41 and
7.51). The F is about twice the printed 3.71 with the same df, and the difference is not explained.""")
md("""
### fig2b-basal-type-order

> In both lines FM calls are the most frequent basal call type, followed by flats, with trills the least
> frequent.
""")
code("""
expected = {("W", "trill"): (1.61, 0.161), ("W", "FM"): (4.18, 0.418), ("W", "flat"): (2.98, 0.298),
            ("WKY", "trill"): (0.18, 0.018), ("WKY", "FM"): (2.13, 0.213), ("WKY", "flat"): (0.62, 0.062)}
for r in "ab":
    print(f"LOG {r}")
    print(bj.compare([(f"{l} {t}", pick(basal, f"{t}_{r}", line=l).mean(), *e) for (l, t), e in expected.items()]).to_string(index=False))
print("\\nMean raw counts:")
print(basal.groupby("line")[["FM", "flat", "trill"]].mean().round(2).to_string())
""","claim:fig2b-basal-type-order")
result("""reproduced.** The order FM, flat, trill holds in both lines under both LOG readings and for the
raw means, and all six means are within tolerance under LOG (b). Under LOG (a) the WKY trill
and flat means are outside.""")

md("""
## Calls after the drugs

The first and fourth administrations are pooled as 144 independent observations, as the paper's error
df of 138 show.

### fig3a-calls-line-effect

> Across treatments and administrations, WKY rats emit fewer 50-kHz calls than W rats after injection.
""")
code("""
for r in "ab":
    a = bj.between_anova(evoked, f"USV_{r}")
    w = bj.welch(pick(evoked, f"USV_{r}", line="WKY"), pick(evoked, f"USV_{r}", line="W"))
    print(f"LOG {r}: line F(1,{int(a.df2['line'])}) = {a.F['line']:.2f}, p = {bj.fmt_p(a.p['line'])}, "
          f"partial omega squared {a.omega_sq['line']:.2f}; Welch p = {bj.fmt_p(w['p'])}")
    print(bj.compare([("W mean", w["mean2"], 3.49, 0.349), ("WKY mean", w["mean1"], 1.68, 0.168)]).to_string(index=False))
    m = smf.mixedlm(f"USV_{r} ~ C(line, Sum) * C(treatment, Sum) + C(occasion, Sum)", evoked, groups=evoked.rat).fit()
    k = "C(line, Sum)[S.W]"
    print(f"  variant, mixed model with rat as random factor: line z = {m.tvalues[k]:.2f}, p = {bj.fmt_p(m.pvalues[k])}")
""","claim:fig3a-calls-line-effect")
result("""reproduced.** F(1,138) = 65.19 under LOG (b), the printed value, with both means within
tolerance. The effect holds under LOG (a) and in the mixed model.""")
md("""
### fig3a-calls-line-by-treatment-interaction

> The effect of treatment on the number of 50-kHz calls differs between the lines, with a significant
> interaction of line and treatment group.
""")
code("""
for r in "ab":
    a = bj.between_anova(evoked, f"USV_{r}").loc["interaction"]
    print(f"LOG {r}: F(2,{int(a.df2)}) = {a.F:.2f}, p = {bj.fmt_p(a.p)}, partial omega squared {a.omega_sq:.2f}")
print("The paper prints F(2,138) = 10.70, omega squared 0.12.")
""","claim:fig3a-calls-line-by-treatment-interaction")
result("""reproduced.** F(2,138) = 10.70 under LOG (b), the printed value, and 11.27 under LOG (a).""")
md("""
### fig3a-amph-increases-calls-both-lines

> In both lines, AMPH-treated rats emit more 50-kHz calls than SAL-treated rats, over the first and
> fourth administrations together.
""")
code("""
expected = {("W", "AMPH"): (6.71, 0.671), ("W", "SAL"): (1.83, 0.183), ("WKY", "AMPH"): (3.48, 0.348), ("WKY", "SAL"): (1.03, 0.103)}
for r in "ab":
    print(f"LOG {r}")
    tests({l: bj.welch(pick(evoked, f"USV_{r}", line=l, treatment="AMPH"), pick(evoked, f"USV_{r}", line=l, treatment="SAL"), 3) for l in bj.LINES})
    print(bj.compare([(f"{l} {t}", pick(evoked, f"USV_{r}", line=l, treatment=t).mean(), *e) for (l, t), e in expected.items()]).to_string(index=False))
""","claim:fig3a-amph-increases-calls-both-lines")
result("""reproduced.** AMPH is higher in both lines (corrected p below 0.0001 under both LOG readings),
and the four means are within tolerance under LOG (b).""")
md("""
### fig3a-wky-fewer-calls-each-treatment

> WKY rats emit fewer 50-kHz calls than W rats in each treatment group (SAL, MORPH, AMPH).

The FAMILY readings give different outcomes here, so one is adopted as an assumption: the
printed p-values are uncorrected.
""")
code("""
for r in "ab":
    print(f"LOG {r}")
    tests({t: bj.welch(pick(evoked, f"USV_{r}", line="WKY", treatment=t), pick(evoked, f"USV_{r}", line="W", treatment=t), 3) for t in bj.TREATMENTS})
print("The paper prints p = 0.0249 (SAL), 0.00019 (MORPH) and < 0.0001 (AMPH).")
""","claim:fig3a-wky-fewer-calls-each-treatment")
result("""reproduced, on an assumption.** Uncorrected, WKY rats call less in all three groups, and the SAL
p under LOG (b) is the printed 0.0249, which is why the uncorrected reading is adopted. Corrected over
the three treatments, the SAL comparison under LOG (b) has p = 0.075 and only MORPH and AMPH
hold, which would be a partial reproduction. The MORPH p is not the printed one (0.00029 against 0.00019).""")
md("""
### fig3a-wky-fewer-calls-first-and-fourth-amph

> WKY rats emit fewer 50-kHz calls than W rats after both the first and the fourth AMPH administration.
""")
code("""
expected = {("W", "first"): (6.39, 0.639), ("WKY", "first"): (1.64, 0.164), ("W", "fourth"): (7.02, 0.702), ("WKY", "fourth"): (5.32, 0.532)}
for r in "ab":
    print(f"LOG {r}")
    tests({o: bj.welch(pick(evoked, f"USV_{r}", line="WKY", treatment="AMPH", occasion=o), pick(evoked, f"USV_{r}", line="W", treatment="AMPH", occasion=o), 2) for o in ("first", "fourth")})
    print(bj.compare([(f"{l} {o}", pick(evoked, f"USV_{r}", line=l, treatment="AMPH", occasion=o).mean(), *e) for (l, o), e in expected.items()]).to_string(index=False))
""","claim:fig3a-wky-fewer-calls-first-and-fourth-amph")
result("""reproduced.** WKY rats call less at both administrations (corrected p below 0.0001), and the four
means are within tolerance under LOG (b). Under LOG (a) the WKY mean after the first
administration is outside.""")
md("""
### calls-wky-first-to-fourth-amph

> In WKY rats the number of 50-kHz calls rises from the first to the fourth AMPH administration, with a
> significant interaction of treatment group and administration.
""")
code("""
for r in "ab":
    y = f"USV_{r}"
    w = bj.first_fourth(calls, y, "WKY")
    i = bj.within_interaction(w[["first", "fourth"]], w.treatment)
    j = bj.between_anova(evoked[evoked.line == "WKY"], y, ("occasion", "treatment")).loc["interaction"]
    print(f"LOG {r}: interaction, (a) repeated factor F({i['df1']},{i['df2']}) = {i['F']:.2f}, p = {bj.fmt_p(i['p'])}; "
          f"(b) independent F({int(j.df1)},{int(j.df2)}) = {j.F:.2f}, p = {bj.fmt_p(j.p)}")
    q = w[w.treatment == "AMPH"]
    tests({"AMPH, fourth - first": bj.paired(q.fourth, q["first"], 3)})
    print("  rats with more calls at the fourth:", int((q.fourth > q["first"]).sum()), "of", len(q))
    print(bj.compare([("first", q["first"].mean(), 1.64, 0.164), ("fourth", q.fourth.mean(), 5.32, 0.532)]).to_string(index=False))
print("The paper prints F(2,60) = 8.52, p = 0.00055.")
""","claim:calls-wky-first-to-fourth-amph")
result("""reproduced.** Calls rise from 1.64 to 5.32 (LOG b, corrected p below 0.0001, 12 of 12 rats), and
the interaction is significant under both readings of the design. Its F (31.28 and 24.89) is much larger
than the printed 8.52, whose 60 error df fit neither design.""")
md("""
### calls-w-no-change-first-to-fourth-amph

> In W rats the number of 50-kHz calls does not differ significantly between the first and the fourth
> AMPH administration.
""")
code("""
for r in "ab":
    y = f"USV_{r}"
    w = bj.first_fourth(calls, y, "W")
    q = w[w.treatment == "AMPH"]
    p = bj.paired(q.fourth, q["first"])
    v = bj.welch(q.fourth, q["first"])
    i = bj.within_interaction(w[["first", "fourth"]], w.treatment)
    print(f"LOG {r}: means {p['mean2']:.2f} (first), {p['mean1']:.2f} (fourth); paired t = {p['t']:.2f}, df = {p['df']}")
    print(f"  p uncorrected {p['p']:.5f}, corrected over 3 groups {3 * p['p']:.4f}, over 6 groups {6 * p['p']:.4f}")
    print(f"  variant, Welch test ignoring the pairing: p = {v['p']:.4f}, over 3 groups {3 * v['p']:.4f}, over 6 {min(1, 6 * v['p']):.4f}")
    print(f"  Administration x Treatment interaction in W: F({i['df1']},{i['df2']}) = {i['F']:.2f}, p = {i['p']:.3f}")
q = bj.first_fourth(calls, "USV", "W", "AMPH")
print("Raw counts per rat:")
print(q[["first", "fourth"]].T.to_string())
print("rats with more calls at the fourth:", int((q.fourth > q["first"]).sum()), "of", len(q),
      "; Wilcoxon p =", round(stats.wilcoxon(q.fourth, q["first"]).pvalue, 5))
""","claim:calls-w-no-change-first-to-fourth-amph")
result("""not reproduced.** The means are the printed ones (6.39 and 7.02), but the paired t-test the
Methods name finds the rise (t = 4.89, p = 0.0005 uncorrected, 0.0014 over three groups, 0.0029 over six).
W11PLACE The interaction in W rats is not significant (p = 0.28), as the paper says.""")
md("""
### calls-w-raised-by-first-amph

> In W rats the first AMPH administration already raises the number of 50-kHz calls.
""")
code("""
for r in "ab":
    print(f"LOG {r}")
    tests({"W first, AMPH - SAL": bj.welch(pick(evoked, f"USV_{r}", line="W", treatment="AMPH", occasion="first"), pick(evoked, f"USV_{r}", line="W", treatment="SAL", occasion="first"), 3)})
""","claim:calls-w-raised-by-first-amph")
result("""reproduced.** After the first administration AMPH rats call more than SAL rats (6.39 against 1.61
under LOG b, corrected p below 0.0001).""")
md("""
### calls-wky-not-raised-by-first-amph

> In WKY rats the first AMPH administration does not increase the number of 50-kHz calls; the increase
> appears only after the fourth.
""")
code("""
for r in "ab":
    print(f"LOG {r}")
    tests({f"WKY {o}, AMPH - SAL": bj.welch(pick(evoked, f"USV_{r}", line="WKY", treatment="AMPH", occasion=o), pick(evoked, f"USV_{r}", line="WKY", treatment="SAL", occasion=o), 3) for o in ("first", "fourth")})
""","claim:calls-wky-not-raised-by-first-amph")
result("""reproduced.** After the first administration AMPH and SAL do not differ (1.64 against 1.04 under
LOG b, uncorrected p = 0.30), and after the fourth AMPH is higher (5.32 against 1.03, corrected p below
0.0001).""")
md("""
### calls-morph-no-effect

> MORPH does not affect the number of 50-kHz calls in either line.
""")
code("""
def morph_tests(d_long, d_pooled, y):
    rows = {}
    for l in bj.LINES:
        rows[f"{l}, MORPH - SAL, pooled"] = bj.welch(pick(d_pooled, y, line=l, treatment="MORPH"), pick(d_pooled, y, line=l, treatment="SAL"), 3)
        q = bj.first_fourth(d_long, y, l, "MORPH")
        rows[f"{l}, MORPH fourth - first"] = bj.paired(q.fourth, q["first"], 3)
    tests(rows)


for r in "ab":
    print(f"LOG {r}")
    morph_tests(calls, evoked, f"USV_{r}")
""","claim:calls-morph-no-effect")
result("""reproduced.** None of the four tests is significant, corrected or not. The nearest is WKY, MORPH
below SAL, with uncorrected p = 0.051 (LOG a) and 0.076 (LOG b).""")

md("""
## Locomotion

Every test is run on the deposited distance, as in the paper, and on velocity × 600 s, which corrects
for time the animal was not tracked (see the data check).

### fig3b-locomotion-line-effect

> WKY rats travel a shorter distance than W rats, over all treatments.
""")
code("""
loco["v600"] = loco.velocity * 600
moved = loco[loco.occasion.isin(["first", "fourth"])]
for y in ("distance", "v600"):
    a = bj.between_anova(moved, y)
    print(f"{y}: line F(1,{int(a.df2['line'])}) = {a.F['line']:.2f}, p = {bj.fmt_p(a.p['line'])}, partial omega squared {a.omega_sq['line']:.2f}")
    tests({t: bj.welch(pick(moved, y, line="WKY", treatment=t), pick(moved, y, line="W", treatment=t), 3) for t in bj.TREATMENTS})
print(bj.compare([("W mean", pick(moved, "distance", line="W").mean(), 2776.21, 277.6),
                  ("WKY mean", pick(moved, "distance", line="WKY").mean(), 1583.13, 158.3)]).to_string(index=False))
""","claim:fig3b-locomotion-line-effect")
result("""reproduced.** F(1,138) = 95.95, the printed value, with both means as printed. WKY rats move less
within each treatment too (corrected p below 0.0001), and the corrected distance gives the same
outcome.""")
md("""
### fig3b-locomotion-treatment-effect

> Treatment affects the distance travelled; AMPH-treated rats travel further than SAL-treated and
> MORPH-treated rats.
""")
code("""
for y in ("distance", "v600"):
    a = bj.between_anova(moved, y).loc["treatment"]
    print(f"{y}: treatment F(2,{int(a.df2)}) = {a.F:.2f}, p = {bj.fmt_p(a.p)}, partial omega squared {a.omega_sq:.2f}")
    tests({f"{x} - {z}": bj.welch(pick(moved, y, treatment=x), pick(moved, y, treatment=z), 3) for x, z in bj.PAIRS})
""","claim:fig3b-locomotion-treatment-effect")
result("""reproduced.** F(2,138) = 184.65, the printed value, and AMPH rats travel further than SAL and MORPH
rats (corrected p below 0.0001 for both).""")
md("""
### fig3b-locomotion-interaction-trend

> Line and treatment group tend to interact in their effect on the distance travelled, which the paper
> calls a trend although the printed p is below 0.05.
""")
code("""
for y in ("distance", "v600"):
    a = bj.between_anova(moved, y).loc["interaction"]
    print(f"{y}: interaction F(2,{int(a.df2)}) = {a.F:.3f}, p = {a.p:.4f}, partial omega squared {a.omega_sq:.2f}")
print(bj.compare([("F, distance", bj.between_anova(moved, "distance").F["interaction"], 3.17, 0.317)]).to_string(index=False))
""","claim:fig3b-locomotion-interaction-trend")
result("""reproduced.** F(2,138) = 3.17 and p = 0.0451, the printed values. The p is below the paper's own
threshold of 0.05.""")
md("""
### fig3b-amph-increases-locomotion-both-lines

> In both lines, AMPH-treated rats travel further than SAL-treated rats, over the first and fourth
> administrations together.
""")
code("""
for y in ("distance", "v600"):
    print(y)
    tests({l: bj.welch(pick(moved, y, line=l, treatment="AMPH"), pick(moved, y, line=l, treatment="SAL"), 3) for l in bj.LINES})
expected = {("W", "AMPH"): (4638.15, 463.8), ("W", "SAL"): (1738.27, 173.8), ("WKY", "AMPH"): (3029.07, 302.9), ("WKY", "SAL"): (859.39, 85.9)}
print(bj.compare([(f"{l} {t}", pick(moved, "distance", line=l, treatment=t).mean(), *e) for (l, t), e in expected.items()]).to_string(index=False))
""","claim:fig3b-amph-increases-locomotion-both-lines")
result("""reproduced.** AMPH rats travel further in both lines (corrected p below 0.0001), and the four means
are the printed ones.""")
md("""
### locomotion-first-to-fourth-amph-both-lines

> In both lines the distance travelled rises from the first to the fourth AMPH administration, with a
> significant interaction of treatment group and administration.
""")
code("""
for y in ("distance", "v600"):
    for l in bj.LINES:
        w = bj.first_fourth(loco, y, l)
        i = bj.within_interaction(w[["first", "fourth"]], w.treatment)
        print(f"{y}, {l}: interaction F({i['df1']},{i['df2']}) = {i['F']:.2f}, p = {bj.fmt_p(i['p'])}")
        tests({f"{t}, fourth - first": bj.paired(w[w.treatment == t].fourth, w[w.treatment == t]["first"], 3) for t in bj.TREATMENTS})
expected = {("W", "first"): (4293.71, 429.4), ("W", "fourth"): (4982.59, 498.3), ("WKY", "first"): (2598.40, 259.8), ("WKY", "fourth"): (3459.75, 346.0)}
print(bj.compare([(f"{l} {o}", pick(moved, "distance", line=l, treatment="AMPH", occasion=o).mean(), *e) for (l, o), e in expected.items()]).to_string(index=False))
print("The paper prints F(2,33) = 12.94 (W) and 13.04 (WKY), and p = 0.006 (W) and 0.00081 (WKY).")
""","claim:locomotion-first-to-fourth-amph-both-lines")
result("""reproduced.** The interaction has the printed F in both lines (12.94 and 13.04). The rise under AMPH
is significant after correction (p = 0.019 in W and 0.0024 in WKY), and its uncorrected p-values are the
printed ones (0.0063 and 0.00081). The distance of SAL rats falls over the same time, which adds to the
interaction.""")
md("""
### locomotion-morph-no-effect

> MORPH does not affect locomotor activity in either line.
""")
code("""
for y in ("distance", "v600"):
    print(y)
    morph_tests(loco, moved, y)
""","claim:locomotion-morph-no-effect")
result("""reproduced.** None of the four tests is significant after the correction the criterion asks for. One
is without it: W rats travel less after the fourth MORPH administration than after the first (1749 against
2155 cm, p = 0.048 uncorrected, 0.14 corrected). SAL rats of the line show the same fall (previous
section).""")
md("""
### locomotion-wky-raised-by-first-amph

> In WKY rats the first AMPH administration already raises locomotor activity above the SAL treatment,
> unlike the 50-kHz calls.
""")
code("""
tests({y: bj.welch(pick(moved, y, line="WKY", treatment="AMPH", occasion="first"), pick(moved, y, line="WKY", treatment="SAL", occasion="first"), 3) for y in ("distance", "v600")})
""","claim:locomotion-wky-raised-by-first-amph")
result("""reproduced.** After the first administration WKY rats given AMPH travel further than those given SAL
(2598 against 1170 cm, corrected p = 0.0008). The calls of the same rats do not differ
(calls-wky-not-raised-by-first-amph).""")

md("""
## Call types

### tables3-call-types-under-amph

> Under AMPH, W rats emit more trills, FM calls and flats on average than WKY rats, over both
> administrations.
""")
code("""
amph = fm[(fm.occasion != "basal") & (fm.treatment == "AMPH")]
expected = {("W", "trill"): (38.33, 3.833), ("W", "FM"): (602.54, 60.25), ("W", "flat"): (262.25, 26.23),
            ("WKY", "trill"): (6.96, 0.696), ("WKY", "FM"): (78.04, 7.804), ("WKY", "flat"): (13.88, 1.388)}
print("Zenodo:")
print(bj.compare([(f"{l} {t}", pick(amph, t, line=l).mean(), *e) for (l, t), e in expected.items()]).to_string(index=False))
print("FM counts from OSF:")
print(bj.compare([(f"{l} FM", pick(amph, "FM_osf", line=l).mean(), *expected[(l, "FM")]) for l in bj.LINES]).to_string(index=False))
print("\\nBy administration (Zenodo, and FM from OSF):")
print(amph.groupby(["line", "occasion"])[["trill", "FM", "FM_osf", "flat"]].mean().round(2).to_string())
""","claim:tables3-call-types-under-amph")
result("""reproduced.** W rats emit more calls of all three types, and the six means are within tolerance. The
W mean of FM calls is 546.38 on Zenodo, near the edge of the tolerance, because of the misfiled FM
counts. The OSF counts give the printed 602.54.""")

code("""
def show_model(d, call, terms="line * treatment"):
    table, info = bj.emission_model(d, call, terms)
    print(f"--- {call}, {terms}: " + ", ".join(f"{k} = {v:.4g}" for k, v in info.items()))
    print(table.T.to_string())
    return table, info


def emitting(d, types=bj.TYPES):
    share = d.assign(**{t: (d[t] > 0).astype(int) for t in types})
    print("Rats or sessions emitting the type, of n:")
    print(share.groupby(["line", "treatment"])[list(types)].sum().assign(n=share.groupby(["line", "treatment"]).size()).to_string())


first, fourth = evoked[evoked.occasion == "first"], evoked[evoked.occasion == "fourth"]
binary = fm[fm.occasion != "basal"]
print("Sessions in which FM > 0 differs between Zenodo and OSF:",
      binary[(binary.FM > 0) != (binary.FM_osf > 0)][["rat", "treatment", "occasion", "FM", "FM_osf"]].values.tolist())
fm_from_osf = binary.assign(FM=binary.FM_osf)
""")
md("""
The two sessions that change are both of WKY SAL rats after the fourth administration, one in each
direction, so the number of rats emitting FM calls in each group, and every FM model below, is the same
with either deposit's counts.

### table1-trill-overall-treatment-only

> Over both administrations, only treatment predicts whether a rat emits trills; the odds are 529 times
> higher with AMPH than with SAL.
""")
code("""
emitting(evoked)
table, info = show_model(evoked, "trill")
print(bj.compare([("odds ratio AMPH", table.odds_ratio["AMPH"], 529, 52.9), ("McFadden R2", info["McFadden"], 0.63, 0.063),
                  ("AIC", info["AIC"], 75.0, 7.5)]).to_string(index=False))
print("Variant without the interaction:")
show_model(evoked, "trill", "line + treatment");
""","claim:table1-trill-overall-treatment-only")
result("""reproduced.** The odds ratio is 529, McFadden's R² 0.63 and the AIC 75.00, as printed, and only
the AMPH coefficient is significant. The line has no significant coefficient because no WKY rat trilled
after SAL or MORPH, a separation a Wald test cannot see. In the model without the interaction the line
is significant (p = 0.005, odds ratio 0.05): 14 of 24 WKY against 23 of 24 W sessions with AMPH had
trills.""")
md("""
### table1-fm-overall-line-only

> Over both administrations, line and not treatment predicts whether a rat emits FM calls; the odds are 72%
> lower in WKY than in W rats.
""")
code("""
table, info = show_model(evoked, "FM")
print(bj.compare([("odds ratio WKY", table.odds_ratio["WKY"], 0.28, 0.028), ("McFadden R2", info["McFadden"], 0.29, 0.029),
                  ("AIC", info["AIC"], 137.42, 13.74)]).to_string(index=False))
print("Same model on the OSF counts:")
show_model(fm_from_osf, "FM")
print("Variant without the interaction:")
show_model(evoked, "FM", "line + treatment");
""","claim:table1-fm-overall-line-only")
result("""reproduced.** The odds ratio of the line is 0.28 (p = 0.043), and R² and AIC are the printed ones.
No treatment coefficient is significant by its Wald test. All 24 W sessions with AMPH had FM calls, so
that test cannot find an effect. A likelihood-ratio test finds a strong treatment effect
(p = 6e-08), so "treatment was not a significant predictor" describes the test and not the calls.""")
md("""
### flat-overall-no-predictor

> Over both administrations, neither line nor treatment significantly predicts whether a rat emits flat
> calls.
""")
code("""
table, info = show_model(evoked, "flat")
print("Smallest Wald p, intercept aside:", round(table.p.drop("Intercept").min(), 4))
print("Variant without the interaction:")
show_model(evoked, "flat", "line + treatment");
""","claim:flat-overall-no-predictor")
result("""reproduced.** By the Wald tests of the paper's model no coefficient is significant (smallest
p = 0.225). As for the FM calls, this comes from complete separation: likelihood-ratio tests find
effects of treatment (p = 1e-11) and line (p = 3e-05), and in the model without the interaction both are
significant.""")
md("""
### table2-trill-fourth-treatment

> After the fourth administration the odds of emitting trills are 121 times higher with AMPH than with SAL.
""")
code("""
emitting(fourth)
table, info = show_model(fourth, "trill")
print(bj.compare([("odds ratio AMPH", table.odds_ratio["AMPH"], 121, 12.1), ("McFadden R2", info["McFadden"], 0.78, 0.078),
                  ("AIC", info["AIC"], 32.65, 3.265)]).to_string(index=False))
""","claim:table2-trill-fourth-treatment")
result("""reproduced.** The odds ratio is 121 (p = 0.0011), McFadden's R² 0.78 and the AIC 32.65, as
printed.""")
md("""
### trill-first-no-treatment-association

> After the first administration, treatment is not significantly associated with the probability of
> emitting trills.
""")
code("""
emitting(first)
show_model(first, "trill")
print("Variant without the interaction:")
show_model(first, "trill", "line + treatment");
""","claim:trill-first-no-treatment-association")
result("""reproduced.** Neither treatment coefficient is significant by the paper's Wald test (both
p = 0.999). The test could not have found an effect: all 12 W rats given AMPH trilled and no SAL rat
did. The likelihood-ratio test gives p = 2e-10 for treatment, so the counts show a strong association after
the first administration too, at least in W rats.""")
md("""
### fm-flat-no-predictor-by-administration

> Neither line nor treatment significantly predicts the emission of flat or FM calls when the first and the
> fourth administrations are analysed separately.
""")
code("""
smallest = {}
for name, d in (("first", first), ("fourth", fourth)):
    for call in ("FM", "flat"):
        print(f"\\n{name} administration")
        table, info = show_model(d, call)
        p = table.p.drop("Intercept")
        smallest[f"{call}, {name}"] = (p.idxmin(), round(p.min(), 4))
        show_model(d, call, "line + treatment")
print("\\nSmallest Wald p of each model with the interaction, intercept aside:", smallest)
""","claim:fm-flat-no-predictor-by-administration")
result("""reproduced.** No coefficient of the four models is significant by its Wald test (smallest p 0.096).
The models have the same separation as above. Without the interaction, the line is significant in all four
models, and likelihood-ratio tests find line and treatment effects in all four.""")

md("""
## Place preference (OSF ekxm2)

### cpp-morph-wky-15min

> In the first 15 min of the place preference test, WKY rats spend more time in the MORPH-paired than in the
> SAL-paired compartment.
""")
code("""
def cpp_tests(minutes, line):
    d = cpp[minutes]
    d = d[d.line == line].dropna(subset=["drug", "saline"]).copy()
    d[["drug", "saline"]] = np.log(d[["drug", "saline"]])
    long = d.melt(id_vars=["rat", "treatment"], value_vars=["drug", "saline"], var_name="compartment", value_name="ln_s")
    return d, bj.between_anova(long, "ln_s", ("compartment", "treatment")).loc["interaction"], bj.within_interaction(d[["drug", "saline"]], d.treatment)


print("15 min file, rat with a missing compartment:", cpp[15][cpp[15].saline.isna() | cpp[15].drug.isna()].values.tolist())
d, a, rep = cpp_tests(15, "WKY")
print(f"n = {len(d)} rats; interaction F(2,{int(a.df2)}) = {a.F:.2f}, p = {a.p:.4f} (paper: F(2,64) = 3.34, p = 0.0415)")
print(f"variant, compartment as a repeated factor: F({rep['df1']},{rep['df2']}) = {rep['F']:.2f}, p = {rep['p']:.4f}")
rows = {}
for t in bj.TREATMENTS:
    q = d[d.treatment == t]
    rows[f"{t}, Welch"], rows[f"{t}, paired"] = bj.welch(q.drug, q.saline, 3), bj.paired(q.drug, q.saline, 3)
tests(rows)
q = d[d.treatment == "MORPH"]
print("MORPH rats with more time in the drug-paired compartment:", int((q.drug > q.saline).sum()), "of", len(q))
print(bj.compare([("drug-paired", q.drug.mean(), 5.62, 0.562), ("SAL-paired", q.saline.mean(), 5.16, 0.516)]).to_string(index=False))
""","claim:cpp-morph-wky-15min")
result("""reproduced, on an assumption.** The interaction is F(2,64) = 3.34, p = 0.0415, as printed, and both
means are the printed ones. The post hoc test is significant as a Welch test (p = 0.0063, corrected 0.019)
and as an uncorrected paired test (0.023), but not as a corrected paired test (0.069). The Welch test is
adopted, as the Methods name it for the CPP. With compartment as a repeated factor the interaction is
not significant (p = 0.084).""")
md("""
### cpp-no-other-preference

> No other drug-dependent place preference is seen; the interaction is not significant in WKY rats at 5 or 30
> min, or in W rats at any of the three times.
""")
code("""
rows = {}
for line, minutes in (("W", 5), ("W", 15), ("W", 30), ("WKY", 5), ("WKY", 30)):
    d, a, rep = cpp_tests(minutes, line)
    q = d[d.treatment == "AMPH"]
    rows[f"{line}, {minutes} min"] = dict(rats=len(d), F=a.F, df2=a.df2, p=a.p, p_x3=min(1, 3 * a.p), F_repeated=rep["F"], p_repeated=rep["p"],
        AMPH_drug=q.drug.mean(), AMPH_saline=q.saline.mean(), AMPH_welch_p=bj.welch(q.drug, q.saline)["p"])
print(pd.DataFrame(rows).T.to_string())
d, _, _ = cpp_tests(5, "W")
print("\\nW rats, 5 min, ln(s), mean and SD:")
print(d.groupby("treatment")[["drug", "saline"]].agg(["mean", "std"]).round(2).to_string())
tests({t: bj.welch(d[d.treatment == t].drug, d[d.treatment == t].saline, 3) for t in bj.TREATMENTS})
print("\\nRats by side of the drug-paired compartment (Methods: counterbalanced across groups):")
print(pd.crosstab([cpp[30].line, cpp[30].treatment], cpp[30].drug_paired_chamber).to_string())
""","claim:cpp-no-other-preference")
result("""not reproduced.** In W rats the interaction at 5 min is significant by the test that gives the
paper's 15 min result (F(2,66) = 3.72, p = 0.029). The other four are not (p from 0.11 to 0.84). The W
result is weak: p = 0.088 corrected over the three times and 0.053 with compartment as a repeated
factor, and no treatment group alone prefers a compartment (smallest uncorrected p = 0.067, MORPH rats,
away from the drug side).""")

md("""
## Sucrose preference

### fig6-spt1-wky-less-sucrose

> Before drug treatment (SPT1), WKY rats drink less sucrose solution per body weight than W rats.
""")
code("""
for name, d in (("all 72 rats", sucrose), ("without W8", sucrose[sucrose.rat != "W8"])):
    w = bj.welch(pick(d, "norm1", line="W"), pick(d, "norm1", line="WKY"))
    print(f"{name}: t = {w['t']:.2f}, df = {w['df']:.2f}, p = {w['p']:.5f}")
    print(bj.compare([("W mean", w["mean1"], 0.29, 0.029), ("WKY mean", w["mean2"], 0.19, 0.019)]).to_string(index=False))
""","claim:fig6-spt1-wky-less-sucrose")
result("""reproduced.** WKY rats drink less (0.185 against 0.291 g/g). Without W8 the test gives the printed
t = 3.67, df = 45.80 and p = 0.0006, and with all 72 rats t = 3.81.""")
md("""
### fig6-spt2-wky-less-sucrose

> After drug treatment (SPT2), WKY rats still drink less sucrose solution per body weight than W rats.
""")
code("""
spt2 = sucrose.dropna(subset=["norm2"])
for name, d in (("every rat with a value", spt2), ("without W8", spt2[spt2.rat != "W8"])):
    for contrast in ("Sum", "Treatment"):
        a = bj.between_anova(d, "norm2", typ=3, contrast=contrast)
        print(f"{name}, Type III, {contrast} contrasts: line F(1,{int(a.df2['line'])}) = {a.F['line']:.2f}, p = {a.p['line']:.4f}")
print("Rats per group:", spt2.groupby(["line", "treatment"]).size().to_dict())
print(bj.compare([("W mean", pick(spt2, "norm2", line="W").mean(), 0.17, 0.017), ("WKY mean", pick(spt2, "norm2", line="WKY").mean(), 0.13, 0.013)]).to_string(index=False))
print("The paper prints F(1,63) = 6.91, p = 0.0107.")
""","claim:fig6-spt2-wky-less-sucrose")
result("""reproduced.** The line effect is significant under both contrast readings (F(1,64) = 7.09 and 6.31),
WKY rats drink less and both means are within tolerance. The printed F(1,63) = 6.91 comes from leaving
out W8 with Type I sums of squares (data check), where the Methods name Type III.""")
md("""
### spt2-no-drug-effect

> Drug treatment does not influence sucrose intake in the second sucrose preference test.
""")
code("""
for contrast in ("Sum", "Treatment"):
    a = bj.between_anova(spt2, "norm2", typ=3, contrast=contrast)
    print(f"Type III, {contrast} contrasts")
    print(a.loc[["treatment", "interaction"]].to_string())
print(spt2.groupby(["line", "treatment"]).norm2.agg(["mean", "std", "count"]).to_string())
""","claim:spt2-no-drug-effect")
result("""reproduced.** Treatment has no significant main effect (p = 0.92 and 0.47 under the two contrasts),
and the interaction is not significant either (p = 0.15).""")

md("""
## Before the fourth administration (Supplementary file 1)

### supp-anticipatory-calls-line-only

> In the 10 min before the fourth administration, WKY rats emit fewer anticipatory 50-kHz calls than W rats,
> and line is the only significant effect.
""")
code("""
for r in "ab":
    for typ in (3, 2):
        a = bj.between_anova(anticip, f"USV_{r}", typ=typ)
        print(f"LOG {r}, Type {typ}, n = {len(anticip)}: line F(1,{int(a.df2['line'])}) = {a.F['line']:.2f}, p = {bj.fmt_p(a.p['line'])}; "
              f"treatment p = {a.p['treatment']:.3f}; interaction p = {a.p['interaction']:.3f}")
    print(bj.compare([("W mean", pick(anticip, f"USV_{r}", line="W").mean(), 3.57, 0.357), ("WKY mean", pick(anticip, f"USV_{r}", line="WKY").mean(), 1.98, 0.198)]).to_string(index=False))
""","claim:supp-anticipatory-calls-line-only")
result("""reproduced.** Only the line effect is significant, and both means are within tolerance under both LOG
readings. The printed F(1,65) = 32.76 is that of LOG (b) with Type II sums of squares. The W mean is
3.48 where the paper prints 3.57.""")
md("""
### supp-anticipatory-locomotion-line-effect

> In the 10 min before the fourth administration, WKY rats travel a shorter distance than W rats.
""")
code("""
before = loco[loco.occasion == "anticipation"]
for y in ("distance", "v600"):
    a = bj.between_anova(before, y)
    print(f"{y}, n = {len(before)}: line F(1,{int(a.df2['line'])}) = {a.F['line']:.2f}, p = {bj.fmt_p(a.p['line'])}; "
          f"treatment p = {a.p['treatment']:.3f}; interaction p = {a.p['interaction']:.3f}")
print(bj.compare([("W mean", pick(before, "distance", line="W").mean(), 3374.54, 337.5), ("WKY mean", pick(before, "distance", line="WKY").mean(), 2013.82, 201.4)]).to_string(index=False))
""","claim:supp-anticipatory-locomotion-line-effect")
result("""reproduced.** F(1,66) = 111.50 and both means are the printed values. Treatment and the interaction
are not significant.""")
md("""
### supp-anticipatory-trill-flat-no-predictor

> Drug treatment does not predict whether rats of either line emit trill or flat calls in the 10 min before
> the fourth administration.
""")
code("""
emitting(anticip, ("trill", "flat"))
for call in ("trill", "flat"):
    for l in bj.LINES:
        print(f"\\nReading (a), {l} rats")
        show_model(anticip[anticip.line == l], call, "treatment")
    print("\\nReading (b), both lines")
    show_model(anticip, call)
""","claim:supp-anticipatory-trill-flat-no-predictor")
result("""reproduced.** No treatment or interaction coefficient is significant in any model (smallest
p = 0.21). One WKY rat of 36 emitted a trill, so the trill model of that line can show nothing.""")

md("""
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

| Claim | Data | Outcome |
|---|---|---|
SUMMARYROWS

**How the analysis differs from the paper's.** It was made in Python and not in R. The zero counts are kept
as 0 after the log transform (LOG b), and ln(N + 1) gives the same outcome for every claim whose
means are not compared. Two outcomes rest on an assumption: that the printed post hoc p-values of Figure 3a are
uncorrected, and that the post hoc test of the CPP is the Welch test. All rats with a value are used in the
sucrose tests, where the paper seems to have left out W8.

**What was found about the paper.**

- In W rats the calls do rise from the first to the fourth AMPH administration by the paired test
  the Methods name (p = 0.0005, 0.0014 corrected).
- The CPP interaction in W rats at 5 min is significant by the test the paper reports for WKY rats at
  15 min.
- The printed F values of the basal line by type interaction (3.71) and of the WKY call interaction (8.52, with
  60 error df) are not obtained. Those here are larger, so the conclusions hold.
- The statements that treatment does not predict FM or flat calls, or trills after the first administration,
  come from Wald tests in models with complete separation. Likelihood-ratio tests find the effects.
- Several printed post hoc p-values are the uncorrected ones, while the Methods state a Bonferroni correction.

**What was found about the dataset.**

- The FM counts on Zenodo are filed under the wrong rat or session in 15 of 216 sessions. The OSF file
  has the right ones.
- The place preference data are not in the Zenodo record, only on OSF.
- In some WKY sessions the animal was tracked for a small part of the 10 min (down to 6 s), so
  `Distance_moved` is too small.
- W8's faulty SPT1 reading (246 g of water) is in the file without a flag.
- `other` includes the FM calls, against the paper's definition, and one session's counts do not add up.
- Some treatment and occasion labels are garbled ("Amphetamineetamine"), and three rats' totals in the
  sucrose table are missing or 0 where they should not be.
""")
nb=new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
for i,c in enumerate(nb.cells): c["id"]=f"cell-{i:03d}"
import yaml
rows=[]
A={'calls-w-no-change-first-to-fourth-amph':'not reproduced','cpp-no-other-preference':'not reproduced','fig3a-wky-fewer-calls-each-treatment':'reproduced, on an assumption','cpp-morph-wky-15min':'reproduced, on an assumption'}
for c in yaml.safe_load(open('claims/banjac-2025.yaml'))['claims']: rows.append(f"| {c['id']} | {'OSF' if c.get('data')=='elsewhere' else 'Zenodo'} | {A.get(c['id'],'reproduced')} |")
nb.cells[-1].source=nb.cells[-1].source.replace('SUMMARYROWS','\n'.join(rows))
import re
for c in nb.cells: c.source=c.source.replace('ORANGEHEX',sys.argv[1]).replace('W11PLACE ',sys.argv[2])
nbformat.write(nb,'entries/banjac-2025/reproduce_banjac_2025.ipynb')
print(len(rows), [c['id'] for c in yaml.safe_load(open('claims/banjac-2025.yaml'))['claims']])
PYEOF
cat > entries/banjac-2025/requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
openpyxl
pandas
scipy
statsmodels
E
cat > entries/banjac-2025/entry.yaml <<'E'
schema_version: 1
name: banjac-2025
type: reproduction
title: Ultrasonic calls and locomotion of Wistar-Kyoto rats under amphetamine (Banjac et al. 2025)
description: Tests the findings of Banjac, Elersič, Živin and Zorović (2025) on ZENODO:24302716, which
  holds the 50-kHz call counts, locomotion and sucrose intake of 36 Wistar and 36 Wistar-Kyoto rats given
  amphetamine, morphine or saline. The place preference claims are tested on the tables in the OSF project
  the paper links, which the Zenodo record lacks.
license: Apache-2.0
notebooks:
- path: reproduce_banjac_2025.ipynb
  title: Reproducing Banjac et al. (2025) from ZENODO:24302716
  runtime_minutes: 1
helpers:
- banjac.py
related:
- id: zenodo:24302716/24302716
  relation: uses_data
- id: doi:10.1038/s41598-025-27298-x
  relation: reproduces
E
```

```
dark surface, not a separate palette:

| Slot | Hue | Light | Dark |
|------|-----|-------|------|
| 1 | blue | `#257de0` | `#338ced` |
| 2 | orange | `#f47230` | `#e76624` |
| 3 | aqua | `#00b894` | `#00a888` |
| 4 | yellow | `#f2a600` | `#d28e05` |
| 5 | magenta | `#ee7fac` | `#e24d8b` |
| 6 | green | `#008a17` | `#0aac23` |
| 7 | violet | `#6a4ce2` | `#9887ef` |
| 8 | red | `#ec4647` | `#eb6263` |

This order passes every hard gate in both modes on the default *adjacent*
pairlist (stacks, bars, lines): worst adjacent CVD Delta E 11.8 light / 10.1 dark
5.11.1
```

**Agent calls Bash**

```bash
date -u; python3 $TMPDIR/w/build.py "#f47230" "ELEVENLINE " && python tools/entry.py lock entries/banjac-2025 2>&1 | tail -3 && time python tools/entry.py run entries/banjac-2025 2>&1 | tail -15; ls executed/banjac-2025
cat > $TMPDIR/w/show.py <<'E'
import nbformat,sys,base64
nb=nbformat.read('executed/banjac-2025/reproduce_banjac_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code':
        print('\n#####',c.metadata.get('tags'))
        for o in c.outputs:
            if o.output_type=='stream': print(o.name[:3] if o.name!='stdout' else '',o.text)
            elif 'image/png' in o.get('data',{}): open(sys.argv[1]+'/fig.png','wb').write(base64.b64decode(o.data['image/png'])); print('[fig]')
            else: print(o)
E
python3 $TMPDIR/w/show.py $TMPDIR/w > $TMPDIR/w/out.txt; wc $TMPDIR/w/out.txt; head -c 27000 $TMPDIR/w/out.txt
```

```
Sun Dec 27 13:45:04 UTC 2026
35 ['fig2a-basal-calls-fewer-in-wky', 'fig2b-basal-line-by-type-interaction', 'fig2b-basal-type-order', 'fig3a-calls-line-effect', 'fig3a-calls-line-by-treatment-interaction', 'fig3a-amph-increases-calls-both-lines', 'fig3a-wky-fewer-calls-each-treatment', 'fig3a-wky-fewer-calls-first-and-fourth-amph', 'calls-wky-first-to-fourth-amph', 'calls-w-no-change-first-to-fourth-amph', 'calls-w-raised-by-first-amph', 'calls-wky-not-raised-by-first-amph', 'calls-morph-no-effect', 'fig3b-locomotion-line-effect', 'fig3b-locomotion-treatment-effect', 'fig3b-locomotion-interaction-trend', 'fig3b-amph-increases-locomotion-both-lines', 'locomotion-first-to-fourth-amph-both-lines', 'locomotion-morph-no-effect', 'locomotion-wky-raised-by-first-amph', 'tables3-call-types-under-amph', 'table1-trill-overall-treatment-only', 'table1-fm-overall-line-only', 'flat-overall-no-predictor', 'table2-trill-fourth-treatment', 'trill-first-no-treatment-association', 'fm-flat-no-predictor-by-administration', 'cpp-morph-wky-15min', 'cpp-no-other-preference', 'fig6-spt1-wky-less-sucrose', 'fig6-spt2-wky-less-sucrose', 'spt2-no-drug-effect', 'supp-anticipatory-calls-line-only', 'supp-anticipatory-locomotion-line-effect', 'supp-anticipatory-trill-flat-no-predictor']
wrote banjac-2025/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-banjac-2025 in executed/banjac-2025/.venv/share/jupyter/kernels/registry-banjac-2025
pass  reproduce_banjac_2025.ipynb  (25 s)

real	0m28.332s
user	0m14.840s
sys	0m4.377s
reproduce_banjac_2025.ipynb
result.json
  850  5104 39010 /tmp/claude-1001/w/out.txt

##### None

##### ['sanity']
 Calls, rats per line, treatment group and occasion:
occasion        anticipation  basal  first  fourth
line treatment                                    
W    AMPH                 12     12     12      12
[... 587 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +26900 $TMPDIR/w/out.txt
```

```
_ratio     0.5923   0.1596    23.71  1.139
p              0.1746 0.000198 9.08e-08 0.7989


##### ['claim:table2-trill-fourth-treatment']
 Rats or sessions emitting the type, of n:
                trill  FM  flat   n
line treatment                     
W    AMPH          11  12    12  12
     MORPH          1  10     4  12
     SAL            1  10     5  12
WKY  AMPH          12  12    11  12
     MORPH          0   3     1  12
     SAL            0   6     2  12
--- trill, line * treatment: n = 72, AIC = 32.65, McFadden = 0.7779, LR_p_line = 0.5517, LR_p_treatment = 1.451e-15, LR_p_interaction = 0.1398
            Intercept       WKY     AMPH  MORPH  WKY:AMPH  WKY:MORPH
odds_ratio    0.09091 6.409e-10      121      1 2.435e+18          1
p             0.02169    0.9993 0.001167      1     0.999          1
       quantity  measured  expected  tolerance  within
odds ratio AMPH       121       121       12.1    True
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR/w/fig.png; date -u
```

```
/tmp/claude-1001/w/fig.png
Sun Dec 27 13:45:40 UTC 2026
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("The W mean is\n3.48 where the paper prints 3.57.","The W mean is\n3.58, against 3.57 printed.")
r("| Locomotion (6 claims)","| Locomotion (7 claims)")
r("""{k: round(v, 5) for k, v in bj.welch(s[s.line == "W"].norm1, s[s.line == "WKY"].norm1).items()})""","""{k: round(float(v), 5) for k, v in bj.welch(s[s.line == "W"].norm1, s[s.line == "WKY"].norm1).items() if k != "p_bonf"})""")
r("""hits.append((r, round(w["t"], 4), round(w["df"], 3), round(w["p"], 5)))""","""hits.append(f"{r} (t = {w['t']:.3f}, df = {w['df']:.2f}, p = {w['p']:.5f})")""")
r("""{m: (round(d[["drug", "saline"]].min().min(), 1), round(d[["drug", "saline"]].max().max(), 1))""","""{m: (round(float(d[["drug", "saline"]].min().min()), 1), round(float(d[["drug", "saline"]].max().max()), 1))""")
r("(p.idxmin(), round(p.min(), 4))","(p.idxmin(), round(float(p.min()), 4))")
r("away from the drug side).","away from the drug side).\nThe drug side was the left compartment for 11 of 12 AMPH rats in each line, so in that group\nthe test cannot tell a drug preference from a side preference.")
r("- Several printed post hoc p-values are the uncorrected ones","- The paper says the pairing of drug and compartment was counterbalanced. In the OSF tables the drug side is the\n  left compartment for 11 of 12 AMPH rats in each line.\n- Several printed post hoc p-values (0.0249 for calls, 0.006 and 0.00081 for distance) are the uncorrected ones")
r("ln(N + 1) gives the same outcome for every claim whose\nmeans are not compared.","ln(N + 1) gives the same test results, while several of the\nprinted means are out of tolerance with it.")
r("has the right ones.","gives the means the paper prints.")
open(p,'w').write(s)
E
python3 $TMPDIR/w/fix.py $TMPDIR/w/build.py && python3 $TMPDIR/w/build.py "#f47230" "All 12 rats call more at the fourth. Only a Welch
test, which ignores the pairing, corrected over six groups is above 0.05 (p = 0.064). " | cut -c1-20
cat > $TMPDIR/w/rec.py <<'E'
import yaml
NB="reproduce_banjac_2025.ipynb"
LOG="The paper does not say how zero counts were logged. Both LOG readings of the claims file are run, ln(N + 1) and ln(N) with zeros kept as 0."
IND="First and fourth administrations are pooled as independent observations, as the printed error df show."
DIST="The deposited distance is too small in sessions where tracking was lost, so each test is repeated with velocity times 600 s."
WALD="The paper names no test for the printed p-values. Wald tests of single coefficients are used, as the claims file sets out, and likelihood-ratio tests are shown."
FMN="The FM column on Zenodo has 15 misfiled sessions. The number of rats with FM calls in each group is the same with the OSF counts."
O=[]
def o(claim,notes,measured=None,dev=(),outcome="reproduced",assumed=False):
    d=dict(claim=claim,outcome=outcome,notebook=NB,output="claim:"+claim)
    if measured is not None: d["measured"]=measured
    if assumed: d["assumed"]=True
    d["notes"]=notes
    if dev: d["deviations"]=list(dev)
    O.append(d)
o("fig2a-basal-calls-fewer-in-wky","With zeros kept as 0 the means are 4.92 (W) and 2.96 (WKY), t = 7.776, df = 69.94, p = 4.7e-11, the printed values. With ln(N + 1) the means are 4.93 and 3.05 and the outcome is the same.",[4.917,2.960],[LOG])
o("fig2b-basal-line-by-type-interaction","F(2,140) = 7.51, p = 0.0008 with zeros kept as 0, and 6.41, p = 0.0022 with ln(N + 1). Greenhouse-Geisser p 0.0010 and 0.0025. The paper prints F = 3.71, p = 0.0269 with the same df, and the difference is not explained, although the means of the call types are the printed ones.",None,[LOG])
o("fig2b-basal-type-order","The order FM, flat, trill holds in both lines on the log scale and for raw means (W 116.2, 49.3, 17.4; WKY 15.4, 2.3, 0.7). All six means are within tolerance with zeros kept as 0. With ln(N + 1) the WKY trill (0.33) and flat (0.87) means are outside.",[1.612,4.183,2.984,0.1795,2.126,0.6212],[LOG])
o("fig3a-calls-line-effect","F(1,138) = 65.19, p = 3.0e-13, partial omega squared 0.31, the printed values. With ln(N + 1) F = 68.73 and the WKY mean (1.87) is outside tolerance. A mixed model with rat as random factor gives z = 8.24, p = 1.7e-16.",[3.487,1.684],[LOG,IND])
o("fig3a-calls-line-by-treatment-interaction","F(2,138) = 10.70, p = 4.8e-05 with zeros kept as 0, the printed F, and 11.27 with ln(N + 1).",None,[LOG,IND])
o("fig3a-amph-increases-calls-both-lines","Corrected p 2.1e-17 (W) and 6.7e-05 (WKY). All four means are within tolerance with zeros kept as 0. With ln(N + 1) the two SAL means are outside.",[6.706,1.835,3.481,1.034],[LOG,IND])
o("fig3a-wky-fewer-calls-each-treatment","With zeros kept as 0, uncorrected p are 0.0249 (SAL, the printed value), 0.00028 (MORPH, printed 0.00019) and 1.7e-07 (AMPH). Corrected over the three treatments the SAL p is 0.075, which would make the claim partially reproduced. With ln(N + 1) all three hold corrected or not (SAL 0.0165 and 0.0496). Question for the authors, are the post hoc p-values of Figure 3a corrected, and over which comparisons. The Methods state a Bonferroni correction, and the printed SAL p equals the uncorrected one.",None,["Assumed that the printed post hoc p-values are uncorrected, and the claim is judged on uncorrected p. The Methods (Statistical analyses, paragraph 2) state a Bonferroni correction, but the printed p = 0.0249 is what the uncorrected Welch test gives. With the correction the SAL comparison is not significant when zeros are kept as 0.",LOG,IND],assumed=True)
o("fig3a-wky-fewer-calls-first-and-fourth-amph","Corrected p 8.9e-08 (first) and 1.4e-08 (fourth). With ln(N + 1) the WKY mean after the first administration is 1.89, outside tolerance.",[6.388,1.644,7.025,5.318],[LOG,"The paper prints no test for each administration. The post hoc test of the Methods is used, as the criterion says."])
o("calls-wky-first-to-fourth-amph","The rise is from 1.64 to 5.32 (paired t = 9.28, corrected p = 4.7e-06, 12 of 12 rats). The interaction is F(2,33) = 31.28 with administration as a repeated factor and F(2,66) = 24.89 with independent observations. The paper prints F(2,60) = 8.52, which neither design gives. With ln(N + 1) the first mean is 1.89, outside tolerance.",[1.644,5.318],[LOG,"The printed error df of 60 fit neither design. Both designs the claims file names are run and agree."])
o("calls-w-no-change-first-to-fourth-amph","The means are the printed ones, 6.39 and 7.02, but the paired t-test finds the rise (t = 4.89, df = 11, p = 0.00048 uncorrected, 0.0014 over three groups, 0.0029 over six), under both LOG readings. All 12 rats call more after the fourth administration (Wilcoxon p = 0.00049). A Welch test that ignores the pairing gives p = 0.011, 0.032 over three groups and 0.064 over six, so the statement would hold only with that test and the widest correction. The interaction in W rats is not significant (F(2,33) = 1.32, p = 0.28), as the paper says. Question for the authors, which test and correction stand behind the statement.",None,[LOG,"The set of comparisons corrected for is not stated. Three and six groups and the uncorrected p are shown and agree."],outcome="not_reproduced")
o("calls-w-raised-by-first-amph","Means 6.39 (AMPH) and 1.61 (SAL), corrected p = 1.2e-10. With ln(N + 1) p = 3.9e-12.",None,[LOG,"The paper prints no test for the first administration alone. The post hoc test of the Methods is used, as the criterion says."])
o("calls-wky-not-raised-by-first-amph","First administration, 1.64 (AMPH) against 1.04 (SAL), p = 0.30 uncorrected, 0.89 corrected. Fourth, 5.32 against 1.03, corrected p = 1.9e-09. Same outcome with ln(N + 1).",None,[LOG,"The paper prints no test for one administration alone. The post hoc test of the Methods is used, as the criterion says."])
o("calls-morph-no-effect","None of the four tests is significant with either LOG reading, corrected or not. MORPH against SAL has uncorrected p = 0.83 (W) and 0.076 (WKY, MORPH lower), 0.051 in WKY with ln(N + 1). First against fourth has p = 0.82 and 0.58.",None,[LOG])
o("fig3b-locomotion-line-effect","F(1,138) = 95.95, partial omega squared 0.40, the printed values. WKY rats move less within each treatment (corrected p 4.1e-05 SAL, 1.2e-08 MORPH, 2.1e-06 AMPH). With velocity times 600 s F = 80.38.",[2776.21,1583.13],[IND,DIST])
o("fig3b-locomotion-treatment-effect","F(2,138) = 184.65, partial omega squared 0.72, the printed values. AMPH against SAL corrected p = 9.4e-19, against MORPH 7.9e-18.",None,[IND,DIST])
o("fig3b-locomotion-interaction-trend","F(2,138) = 3.17, p = 0.0451, the printed values. The p is below the paper's own threshold. With velocity times 600 s F = 3.51, p = 0.032.",3.170,[IND,DIST])
o("fig3b-amph-increases-locomotion-both-lines","Corrected p 3.5e-14 (W) and 2.9e-11 (WKY), and the four means are the printed ones.",[4638.15,1738.27,3029.07,859.39],[IND,DIST])
o("locomotion-first-to-fourth-amph-both-lines","Interaction F(2,33) = 12.94 (W) and 13.04 (WKY), as printed. AMPH fourth against first p = 0.0063 (W) and 0.00081 (WKY) uncorrected, the printed values, and 0.019 and 0.0024 corrected. The distance of SAL rats falls from the first to the fourth administration (W 2084 to 1393 cm, WKY 1170 to 549 cm), which adds to the interaction.",[4293.71,4982.59,2598.39,3459.75],[DIST])
o("locomotion-morph-no-effect","None of the four tests is significant with the correction the criterion asks for. W rats move less after the fourth MORPH administration than after the first (1749 against 2155 cm, p = 0.048 uncorrected, 0.143 corrected). SAL rats of the line fall too. MORPH against SAL has p = 0.24 (W) and 0.99 (WKY).",None,[DIST])
o("locomotion-wky-raised-by-first-amph","2598 against 1170 cm, corrected p = 0.0009, and 0.0012 with velocity times 600 s. The calls of the same rats do not differ (calls-wky-not-raised-by-first-amph, reproduced), so the contrast holds.",None,[DIST,"The paper prints no test for the first administration alone. The post hoc test of the Methods is used, as the criterion says."])
o("tables3-call-types-under-amph","All six means are within tolerance and W is higher for each type. The W mean of FM calls is 546.38 on Zenodo because of the misfiled FM counts, and 602.54, the printed value, with the OSF counts. The WKY mean is 78.12 on Zenodo and 78.04 with OSF.",[38.33,546.38,262.25,6.958,78.12,13.88],["The FM column on Zenodo has 15 misfiled sessions. The claim is tested on it as deposited, and the OSF counts are shown beside it."])
o("table1-trill-overall-treatment-only","AMPH odds ratio 529 (p = 1.4e-05), McFadden R2 0.630, AIC 75.00, as printed. Line p = 0.999, MORPH 0.558, interactions 0.999 and 1.0. No WKY rat trilled after SAL or MORPH, so the Wald test of line cannot find an effect. In a model without the interaction the line has odds ratio 0.05, p = 0.005.",[529.0,0.6298,75.00],[WALD])
o("table1-fm-overall-line-only","WKY odds ratio 0.282 (p = 0.043), McFadden R2 0.292, AIC 137.42, as printed. AMPH p = 0.999 and MORPH p = 0.73 by Wald tests. All 24 W sessions with AMPH had FM calls (complete separation), and a likelihood-ratio test finds a treatment effect (p = 6.1e-08).",[0.2821,0.2925,137.42],[WALD,FMN])
o("flat-overall-no-predictor","Smallest Wald p of the model with the interaction 0.225. The AMPH coefficient has complete separation. Likelihood-ratio tests give p = 1.1e-11 for treatment and 3.5e-05 for line, and without the interaction line (p = 0.0002) and AMPH (9e-08) are significant.",None,[WALD])
o("table2-trill-fourth-treatment","AMPH odds ratio 121 (p = 0.0012), McFadden R2 0.778, AIC 32.65, as printed.",[121.0,0.7779,32.65],[WALD])
o("trill-first-no-treatment-association","Wald p = 0.999 for AMPH and MORPH. Trills were emitted by 12 of 12 W and 2 of 12 WKY rats after AMPH and by no SAL rat, so the Wald test cannot find an effect. The likelihood-ratio test of treatment gives p = 1.8e-10. The outcome is a property of the paper's test and not evidence that treatment has no association with trills after the first administration.",None,[WALD])
o("fm-flat-no-predictor-by-administration","Smallest Wald p of the four models with the interaction 0.0957 (flat, first, MORPH; FM, fourth, line). Without the interaction the line is significant in all four (p 0.0014 to 0.034), and likelihood-ratio tests find line and treatment effects in all four.",None,[WALD,FMN])
o("cpp-morph-wky-15min","Tested on the OSF tables. Interaction F(2,64) = 3.34, p = 0.0415, and both means are the printed ones. MORPH-paired against SAL-paired time by Welch test p = 0.0063 (0.019 corrected), by paired test 0.023 (0.069 corrected); 9 of 12 rats spent more time on the MORPH side. With compartment as a repeated factor the interaction has p = 0.084. Question for the authors, which post hoc test and correction were used.",[5.622,5.155],["Assumed that the post hoc test is the Welch test, which the Methods (Statistical analyses, paragraph 2) name for the CPP. The paired test corrected over three groups is not significant, which would make the claim partially reproduced.","The time in a compartment is the cumulative duration of the centre point in the zone, the only measure of time in the files."],assumed=True)
o("cpp-no-other-preference","Tested on the OSF tables. In W rats at 5 min the interaction is F(2,66) = 3.72, p = 0.029, by the test that gives the paper's 15 min result. The other four have p = 0.11 (W 15 min), 0.60 (W 30), 0.84 (WKY 5) and 0.19 (WKY 30). The W result has p = 0.088 corrected over the three times and 0.053 with compartment as a repeated factor, and no treatment group alone prefers a compartment (smallest uncorrected p 0.067, MORPH, away from the drug side). AMPH-paired against SAL-paired time has p of 0.13 or more in every case. The drug side was the left compartment for 11 of 12 AMPH rats in each line, so in that group a drug preference cannot be told from a side preference.",None,["The time in a compartment is the cumulative duration of the centre point in the zone, the only measure of time in the files."],outcome="not_reproduced")
o("fig6-spt1-wky-less-sucrose","All 72 rats give t = 3.81, df = 47.73, p = 0.0004. Without W8, whose water reading is 246 g, t = 3.67, df = 45.80, p = 0.0006, the printed values.",[0.2907,0.1851],["The paper reports one missing SPT1 value and the file has none. All 72 rats are used, and the test without W8 is shown."])
o("fig6-spt2-wky-less-sucrose","70 rats, Type III, F(1,64) = 7.09, p = 0.0098 with sum contrasts and 6.31, p = 0.0145 with treatment contrasts. The printed F(1,63) = 6.91, p = 0.0107 is obtained without W8 and with Type I sums of squares (6.912), where Type III gives 6.61.",[0.1689,0.1260],["Every rat with a value is used, as the criterion says, so the error df are 64 and not 63. Both contrast readings are run and agree."])
o("spt2-no-drug-effect","Treatment p = 0.92 with sum contrasts and 0.47 with treatment contrasts. The interaction has p = 0.15.",None,["Both contrast readings are run and agree. Every rat with a value is used."])
o("supp-anticipatory-calls-line-only","71 rats. With zeros kept as 0 and Type III, line F(1,65) = 32.97, p = 2.7e-07, treatment p = 0.65, interaction p = 0.65. Type II gives the printed F = 32.76. With ln(N + 1) the outcome is the same.",[3.579,1.980],[LOG,"The type of sums of squares is not given for this test. Type III is used and Type II shown."])
o("supp-anticipatory-locomotion-line-effect","72 rats, F(1,66) = 111.50, p = 8.1e-16, as printed. Treatment p = 0.40, interaction p = 0.78.",[3374.54,2013.82],[DIST])
o("supp-anticipatory-trill-flat-no-predictor","Models within each line, smallest treatment p 0.21 (flat, WKY, AMPH). The model with both lines gives the same outcome. One WKY rat of 36 emitted a trill, so that model can show nothing.",None,["The form of the model is open. Both readings of the claims file are run and agree."])
D=lambda kind,sev,out,st,**k: dict(kind=kind,**k,severity=sev,statement=st,notebook=NB,output=out)
P=lambda kind,st,**k: dict(kind=kind,**k,statement=st)
F=[
D("other","critical","finding-fm-misfiled","In USVs_FINAL.xlsx the FM count is filed under the wrong rat in 15 of the 216 basal, first and fourth sessions, all of rats 25 to 36. The OSF project of the paper (USVs_FM_calls_FINAL.xlsx) gives each FM count with the name of its annotation file, and most of the misfiled values are those of another rat of the same block. W34 (saline, first) has 615 FM calls and 12 calls in total, and W25 (AMPH, fourth) has 3 where the annotation file has 745. The OSF counts give the group means of the paper's table S3 and the Zenodo counts do not (W, AMPH 602.54 against 546.38). Only sessions whose FM count is above the total show the problem in the file itself.",about="data"),
D("metadata_error","major","finding-other-includes-fm","The column other in USVs_FINAL.xlsx holds every call that is neither trill nor flat, FM calls included. USV = trill + flat + other in 286 of 287 sessions. The paper defines other as calls in none of the three types, and the README calls it a specific subtype. Adding the four types counts FM calls twice. In WKY8 (saline, fourth) the counts do not add up (USV 4, other 27), and in W21 and W23 (AMPH, fourth) the FM count is above other in both deposits."),
D("metadata_insufficient","major","finding-tracking-time","Distance_moved is described as the total over 10 min, but divided by Velocity it covers less than 590 s in 30 of 216 sessions, 29 of them of WKY rats and 20 of these after the first administration. It covers 6 s for WKY7 and 58 s for WKY24 (both MORPH, first), so their distances of 23 and 90 cm are far too small. Neither the README nor the paper mentions lost tracking. Velocity times 600 s corrects for it and changes no outcome here."),
D("selection_undocumented","major","finding-w8-water","W8 has 246 g of water drunk in SPT1 from a bottle of 250 ml, against 11 g or less in every other rat. The paper reports one SPT1 value lost to an equipment malfunction, and the file has all 72. Only leaving out W8 gives the printed t = 3.67, df = 45.80. It also gives the printed F(1,63) = 6.91 for SPT2, with Type I sums of squares. The file and the README do not flag the value.",about="data"),
D("data_missing","major","finding-no-cpp","The record has no conditioned place preference data (Figure 5), and its description and README do not say that they are only in the OSF project osf.io/ekxm2."),
D("metadata_error","minor","finding-labels","Labels in USVs_FINAL.xlsx are garbled by a repeated find and replace. The treatment is Amphetamineetamine in 64 rows and Amphetamine in 32, Morphineine in 64 and Morphine in 32, and the occasion anticipationicipation in 48 and anticipation in 24."),
D("metadata_error","minor","finding-spt-totals","In SPT_rez_FINAL.xlsx TOTAL_SPT2 is 0 for W33 and WKY32, whose SPT2 values are missing, and both totals are empty for WKY22, whose sucrose and water values are present."),
P("methods_unavailable","Are the printed post hoc p-values Bonferroni-corrected, and over which comparisons. The Methods say so, but p = 0.0249 (calls, SAL, WKY against W), 0.006 and 0.00081 (distance, first against fourth AMPH) are the uncorrected p-values of these data. The outcome of fig3a-wky-fewer-calls-each-treatment depends on it, as the SAL comparison has p = 0.075 when corrected over three treatments."),
P("methods_unavailable","Which post hoc test and correction show that WKY rats prefer the MORPH-paired compartment at 15 min. A Welch test (p = 0.019 corrected) and a corrected paired test (0.069) disagree. The Methods name Welch tests for the CPP, which is assumed here."),
P("methods_unavailable","Which test stands behind the statement that calls in W rats do not differ between the first and the fourth AMPH administration. The paired t-test the Methods name gives p = 0.00048, and 0.0029 corrected over six groups, and all 12 rats rise."),
P("methods_unavailable","How two printed F values were computed. The basal line by call type interaction is printed as F(2,140) = 3.71 and is 7.51 here with the printed means. The treatment by administration interaction of WKY calls is printed as F(2,60) = 8.52 and is F(2,33) = 31.28 or F(2,66) = 24.89 here. Both conclusions hold."),
P("other","The paper finds a place preference interaction only in the first 15 min. The same ANOVA on its OSF tables also gives a significant interaction in W rats at 5 min (F(2,66) = 3.72, p = 0.029).",about="paper"),
P("other","The Methods say that the pairing of drug with compartment was counterbalanced across groups. In the OSF place preference tables the drug-paired compartment is the left one for 11 of 12 AMPH rats in each line, 8 of 12 SAL rats and 6 of 12 MORPH rats.",about="paper"),
P("other","The statements that treatment does not predict FM or flat calls, or trills after the first administration, rest on Wald tests in logistic models with complete separation, which cannot find an effect however large. Likelihood-ratio tests find treatment effects in all of these models (p from 7.7e-04 to 1.1e-11).",about="paper"),
P("paper_inconsistency","The Methods name Type III sums of squares for the second sucrose test. The printed F(1,63) = 6.91 is that of Type I without W8 (6.912), and Type III gives 6.61."),
P("other","The call table in the OSF project the paper links (USVs_FINAL.xlsx) holds rats 1 to 24 of each line only. The calls of rats 25 to 36 are in the Zenodo record, which the paper does not name.",about="paper"),
]
rec=dict(schema_version=3,id="banjac-2025-01",datasets=[dict(archive="zenodo",id="24302716",version="24302716",doi="10.5281/zenodo.24302716",relation="primary")],
 paper="doi:10.1038/s41598-025-27298-x",date="2026-12-27",entry="banjac-2025",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52115771959")),
 inputs=[dict(what="Place preference tables (CPP_TEST_5min.xlsx, CPP_TEST_15min (1).xlsx, CPP_TEST_30min.xlsx), the FM count of each annotation file (USVs_FM_calls_FINAL.xlsx) and the call table (USVs_FINAL.xlsx), all at version 1, from the OSF project the paper's Data availability section links. The paper's authors deposited it for this paper. SHA-256 of each file is in the notebook header.",source="https://osf.io/ekxm2/ (OSF:ekxm2, last modified 2026-05-11T07:47:16)")],
 outcomes=O,findings=F)
import datetime; rec["date"]=datetime.date(2026,12,27)
yaml.safe_dump(rec,open("attempts/banjac-2025-01.yaml","w"),sort_keys=False,allow_unicode=True,width=100)
from collections import Counter; print(Counter(x["outcome"] for x in O),len(O))
E
python3 $TMPDIR/w/rec.py
cat > entries/banjac-2025/README.md <<'E'
# Banjac et al. (2025) from ZENODO:24302716

Tests the findings of [Banjac et al. (2025)](https://doi.org/10.1038/s41598-025-27298-x) on
[ZENODO:24302716](https://zenodo.org/records/24302716), which holds the 50-kHz call counts, distance moved
and sucrose intake of 36 Wistar (W) and 36 Wistar-Kyoto (WKY) rats given amphetamine (AMPH), morphine
(MORPH) or saline (SAL). The two place preference claims are tested on the tables in the paper's OSF
project, [ekxm2](https://osf.io/ekxm2/), as Zenodo does not have them.

| Claims | Outcome |
|---|---|
| Basal calls (3) | Reproduced |
| Calls after the drugs (10) | 9 reproduced, one of them on an assumption; 1 not reproduced |
| Locomotion (7) | Reproduced |
| Call types and their probability (7) | Reproduced |
| Place preference (2) | 1 reproduced on an assumption, 1 not reproduced |
| Sucrose preference (3) | Reproduced |
| Anticipatory calls and locomotion (3) | Reproduced |

Not reproduced:

- "The number of 50-kHz calls in W rats did not differ significantly between the first and fourth AMPH
  administrations." The paired t-test the Methods name finds a rise (p = 0.0014 corrected).
- No other place preference. The interaction in W rats at 5 min has p = 0.029 by the paper's test.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The FM counts on Zenodo are filed under the wrong rat in 15 sessions. Use the counts in the OSF file
`USVs_FM_calls_FINAL.xlsx` for any analysis of FM calls per rat.

Checks made on the data: group sizes, one row per rat and occasion, treatment groups across the three files,
repeated rows, the sum of the call types, distance against velocity, normalised intake against its parts,
and FM counts against OSF.

- `reproduce_banjac_2025.ipynb`: the analysis. It takes under a minute.
- `banjac.py`: loading the files with tidy labels, and the paper's tests.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/banjac-2025-01.yaml`](../../attempts/banjac-2025-01.yaml).
E
python tools/entry.py all entries/banjac-2025 2>&1 | tail -15 && python tools/entry.py handover entries/banjac-2025; python3 $TMPDIR/w/show.py $TMPDIR/w > $TMPDIR/w/out2.txt; diff $TMPDIR/w/out.txt $TMPDIR/w/out2.txt; ls executed/banjac-2025/handover; grep -n "—\|rather" entries/banjac-2025/* attempts/banjac-2025-01.yaml; git status --short; date -u
```

```
35 ['fig2a-basal-cal
Counter({'reproduced': 33, 'not_reproduced': 2}) 35
Installed kernelspec registry-banjac-2025 in executed/banjac-2025/.venv/share/jupyter/kernels/registry-banjac-2025
0 error(s)
pass  reproduce_banjac_2025.ipynb  (39 s)
wrote executed/banjac-2025/handover
51c51
< CPP, range of time in a side compartment (s): {5: (np.float64(9.8), np.float64(141.5)), 15: (np.float64(93.4), np.float64(511.6)), 30: (np.float64(108.2), np.float64(1404.5))}
---
> CPP, range of time in a side compartment (s): {5: (9.8, 141.5), 15: (93.4, 511.6), 30: (108.2, 1404.5)}
160,161c160,162
<   all 72 rats: {'n1': 36, 'n2': 36, 'mean1': np.float64(0.29074), 'mean2': np.float64(0.18512), 't': np.float64(3.81116), 'df': np.float64(47.73323), 'p': np.float64(0.0004), 'p_bonf': np.float64(0.0004)}
<   rats whose removal gives the printed t and df: [('W8', np.float64(3.6733), np.float64(45.804), np.float64(0.00062))]
---
>   all 72 rats: {'n1': 36.0, 'n2': 36.0, 'mean1': 0.29074, 'mean2': 0.18512, 't': 3.81116, 'df': 47.73323, 'p': 0.0004}
> 
>    rats whose removal gives the printed t and df: ['W8 (t = 3.673, df = 45.80, p = 0.00062)']
163a165
>   without None: type 1, F(1,64) = 7.216, p = 0.0092
165,166c167
[... 107 more lines not kept]
```

**Agent**

The checks pass. Reading the text against the outputs once more, two p-values were rounded wrongly: 0.00086 was written as 0.0008, and 0.00117 as 0.0011. I'll fix both and do the final run.

**Agent calls Bash**

```bash
python3 - <<'E' "$TMPDIR/w/build.py"
import sys
p=sys.argv[1]; s=open(p).read()
for a,b in (("(2598 against 1170 cm, corrected p = 0.0008)","(2598 against 1170 cm, corrected p = 0.0009)"),("The odds ratio is 121 (p = 0.0011), McFadden's R² 0.78 and the AIC 32.65, as\nprinted.","The odds ratio is 121, McFadden's R² 0.78 and the AIC 32.65, as printed. The AMPH\ncoefficient has p = 0.0012 (printed 0.0011).")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
r=open('attempts/banjac-2025-01.yaml').read()
E
sed -i 's/AMPH odds ratio 121 (p = 0.0012), McFadden R2 0.778, AIC 32.65, as printed\./AMPH odds ratio 121, McFadden R2 0.778, AIC 32.65, as printed. The AMPH coefficient has p = 0.0012 (printed 0.0011)./' $TMPDIR/w/rec.py; python3 $TMPDIR/w/rec.py
python3 $TMPDIR/w/build.py "#f47230" "All 12 rats call more at the fourth. Only a Welch
test, which ignores the pairing, corrected over six groups is above 0.05 (p = 0.064). " >/dev/null
python tools/entry.py all entries/banjac-2025 2>&1 | tail -3 && python tools/entry.py handover entries/banjac-2025; rm -rf entries/banjac-2025/__pycache__; python tools/entry.py check entries/banjac-2025; ls -a entries/banjac-2025; grep -c "Result: \|## Summary" executed/banjac-2025/handover/reproduce_banjac_2025.ipynb; git status --short claims questions tools docs; date -u
```

```
Counter({'reproduced': 33, 'not_reproduced': 2}) 35
Installed kernelspec registry-banjac-2025 in executed/banjac-2025/.venv/share/jupyter/kernels/registry-banjac-2025
0 error(s)
pass  reproduce_banjac_2025.ipynb  (23 s)
wrote executed/banjac-2025/handover
0 error(s)
.
..
README.md
banjac.py
entry.yaml
reproduce_banjac_2025.ipynb
requirements.in
requirements.lock.txt
0
Sun Dec 27 13:50:29 UTC 2026
```

**Agent**

I tested all 35 claims: 33 are reproduced, two of them on an assumption, and 2 are not reproduced. None is blocked. The entry check gives 0 errors, the notebook runs from a clean environment, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `fig2a-basal-calls-fewer-in-wky` | reproduced |
| `fig2b-basal-line-by-type-interaction` | reproduced (F = 7.51, printed 3.71) |
| `fig2b-basal-type-order` | reproduced |
| `fig3a-calls-line-effect` | reproduced |
| `fig3a-calls-line-by-treatment-interaction` | reproduced |
| `fig3a-amph-increases-calls-both-lines` | reproduced |
| `fig3a-wky-fewer-calls-each-treatment` | reproduced, **assumed** |
| `fig3a-wky-fewer-calls-first-and-fourth-amph` | reproduced |
| `calls-wky-first-to-fourth-amph` | reproduced (interaction F = 31.28, printed 8.52) |
| `calls-w-no-change-first-to-fourth-amph` | **not reproduced** (paired p = 0.0005, 0.0014 corrected; 12 of 12 rats rise) |
| `calls-w-raised-by-first-amph` | reproduced |
| `calls-wky-not-raised-by-first-amph` | reproduced |
| `calls-morph-no-effect` | reproduced |
| `fig3b-locomotion-line-effect` | reproduced |
| `fig3b-locomotion-treatment-effect` | reproduced |
| `fig3b-locomotion-interaction-trend` | reproduced |
| `fig3b-amph-increases-locomotion-both-lines` | reproduced |
| `locomotion-first-to-fourth-amph-both-lines` | reproduced |
| `locomotion-morph-no-effect` | reproduced (W rats, first against fourth: p = 0.048 uncorrected, 0.14 corrected) |
| `locomotion-wky-raised-by-first-amph` | reproduced |
| `tables3-call-types-under-amph` | reproduced |
| `table1-trill-overall-treatment-only` | reproduced |
| `table1-fm-overall-line-only` | reproduced |
| `flat-overall-no-predictor` | reproduced |
| `table2-trill-fourth-treatment` | reproduced |
| `trill-first-no-treatment-association` | reproduced |
| `fm-flat-no-predictor-by-administration` | reproduced |
| `cpp-morph-wky-15min` (OSF data) | reproduced, **assumed** |
| `cpp-no-other-preference` (OSF data) | **not reproduced** (W rats, 5 min: F(2,66) = 3.72, p = 0.029) |
| `fig6-spt1-wky-less-sucrose` | reproduced |
| `fig6-spt2-wky-less-sucrose` | reproduced |
| `spt2-no-drug-effect` | reproduced |
| `supp-anticipatory-calls-line-only` | reproduced |
| `supp-anticipatory-locomotion-line-effect` | reproduced |
| `supp-anticipatory-trill-flat-no-predictor` | reproduced |

- **Place preference result:** the W result at 5 min is weak. It has p = 0.088 corrected over the three times, and 0.053 with compartment as a repeated factor.
- **"No predictor" claims:** the FM, flat and first-administration trill models pass because Wald tests cannot find an effect when every rat in a group calls. Likelihood-ratio tests find strong treatment effects in those models.

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Critical:** the `FM` column in `USVs_FINAL.xlsx` has the wrong count for the rat in 15 of 216 sessions. The OSF counts, listed with annotation filenames, give the paper's Table S3 means. No outcome changes.
- **Major:**
  - `other` includes FM calls, although the paper defines it as excluding them.
  - `Distance_moved` covers less than 590 s of the 600 s in 30 sessions, 29 of them WKY and one only 6 s long.
  - Rat W8's 246 g water reading is not flagged. Leaving W8 out gives the paper's printed SPT1 statistics.
  - The place preference data are missing from Zenodo.
- **Minor:** some labels are garbled (`Amphetamineetamine`), and three rats have wrong or empty totals in the sucrose table.

**The paper should also be listed on OSF:ekxm2.** The authors deposited data for this paper there, including the only place preference tables. In those tables the drug side is the left compartment for 11 of 12 AMPH rats in each line, although the Methods say it was counterbalanced.

**Assumptions**
- The printed Figure 3a post hoc p-values are uncorrected, because p = 0.0249 matches exactly. With the correction, the SAL comparison has p = 0.075 and the claim would be partially reproduced.
- The place preference post hoc test is the Welch test, which the Methods name. The corrected paired test gives p = 0.069.

**Questions for the paper's authors**
1. Are the printed post hoc p-values corrected, and over which comparisons?
2. Which post hoc test was used for place preference?
3. Which test supports "no change" in the calls of W rats?
4. How were F(2,140) = 3.71 and F(2,60) = 8.52 computed?

I asked no reader questions.

## 3. Protocol points

1. **A second deposit by the same authors:** the protocol says to list it under `inputs`, but findings can only be filed against listed datasets. I recorded problems on the OSF side as `about: paper`.
2. **OSF in `entry.yaml`:** the OSF page asks for an entry relation, while the protocol asks for `inputs`. I used `inputs` and put the file hashes in the notebook header.
3. **A faulty column in the pinned dataset:** the protocol does not say whether to test on it as deposited or corrected. I tested it as deposited and showed the corrected result beside it.
4. **Severity of a partly visible error:** the FM error shows in the file only where FM exceeds the total. I rated it critical.
5. **"No effect" claims that pass because the test cannot detect one:** the rule gives "reproduced". I followed it and said so in the notes.
6. **Assumptions when readings disagree:** the claims file prefers one reading but still lists both. I marked the outcome `assumed`.
7. **Breakdown by animal:** this does not apply when each rat is one data point. I plotted every rat.

## 4. Runtime and failures

The notebook takes 25 to 40 s, and the session about 20 minutes. No run failed and nothing was cut for time. I did not see main Figures 1 to 6, because only the text and the supplement were supplied.

## End of run

34 turns, 14 minutes, $4.28 at API prices, result: success.
