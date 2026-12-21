# moriguchi-2018 · author · run 46499065319

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (68.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/86d4adb6-63f4-4be4-9d36-ffacb08e34c2/tool-results/bdm3h86qo.txt

Preview (first 2KB):
Mon Nov 30 19:54:47 UTC 2026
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
cat README.md | head -150; echo ----; wc -l docs/design.md docs/archives.md; ls paper claims/moriguchi-2018.yaml entries/fouke-2025 attempts/fouke-2025-01.yaml; ls targets | head; cat papers/datasets/moriguchi-2018.yaml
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
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/moriguchi-2018.yaml; grep -n -A40 -i "physionet" docs/archives.md | head -120
```

```
<persisted-output>
Output too large (35.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/86d4adb6-63f4-4be4-9d36-ffacb08e34c2/tool-results/b5ujy3n1i.txt

Preview (first 2KB):
# Claims for Moriguchi, Hasegawa et al. (2018), "Modulation of plantar pressure and gastrocnemius
# activity during gait using electrical stimulation of the tibialis anterior in healthy adults",
# PLoS ONE, doi:10.1371/journal.pone.0195309, tested on PhysioNet plantar (version 1.0.0).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-30, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read. paper/10.1371-journal.pone.0195309.txt, the version of record as open access JATS
# from Europe PMC (PMC5944963), flattened. It holds the main text, the Methods, the legends of
# Figures 1 to 3, and Tables 1 to 3 (cells one per line). No PDF was supplied, so the bar heights
# of Figures 1 and 2 and the violin plots of Figure 3 were not seen; Figures 1 and 2 repeat the
# means given in the Results text. The supplement is present only as captions. S1 Table (DOCX,
# durations of HS-FF, FF, FF-TO and their sums before and after ES, mean (SD), median (IQR), CI)
# and S2 (XLSX, "The duration of each gait cycle") were not in the text read. The Figure 3 claims
# below therefore carry no expected values; their direction and significance are stated in the
# Results and Discussion.
#
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/10.1371-journal.pone.0195309.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/moriguchi-2018.yaml"
}
```

```
1	# Claims for Moriguchi, Hasegawa et al. (2018), "Modulation of plantar pressure and gastrocnemius
2	# activity during gait using electrical stimulation of the tibialis anterior in healthy adults",
3	# PLoS ONE, doi:10.1371/journal.pone.0195309, tested on PhysioNet plantar (version 1.0.0).
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
5	# 2026-11-30, protocol pilot-20 as stated in docs/protocol.md.
6	#
7	# Text read. paper/10.1371-journal.pone.0195309.txt, the version of record as open access JATS
8	# from Europe PMC (PMC5944963), flattened. It holds the main text, the Methods, the legends of
9	# Figures 1 to 3, and Tables 1 to 3 (cells one per line). No PDF was supplied, so the bar heights
10	# of Figures 1 and 2 and the violin plots of Figure 3 were not seen; Figures 1 and 2 repeat the
11	# means given in the Results text. The supplement is present only as captions. S1 Table (DOCX,
12	# durations of HS-FF, FF, FF-TO and their sums before and after ES, mean (SD), median (IQR), CI)
13	# and S2 (XLSX, "The duration of each gait cycle") were not in the text read. The Figure 3 claims
14	# below therefore carry no expected values; their direction and significance are stated in the
15	# Results and Discussion.
16	#
17	# Code. The paper links none. The analysis was run in R 3.2.5 (Methods, Statistical analysis);
18	# the Acknowledgments mention programming for EMG analysis but name no repository. No code was
19	# read.
20	#
[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/archives.md; python3 -c "
import json;d=json.load(open('targets/physionet.json'));
t=[x for x in (d if isinstance(d,list) else d.get('targets',d.get('datasets',[]))) if 'plantar' in json.dumps(x)[:300]];print(json.dumps(t,indent=1)[:6000])"
```

```
1:# Archives
16:## DANDI
33:## CRCNS
60:## EBRAINS
85:## Dryad
135:## Figshare
178:## OpenNeuro
254:## SPARC
320:## OSF
403:## Zenodo
444:## PhysioNet
511:## Local and remote (`encore check`)
520:## Adding an archive
[
 {
  "id": "plantar",
  "name": "Modulation of Plantar Pressure and Muscle During Gait",
  "url": "https://physionet.org/content/plantar/1.0.0/",
  "doi": "10.13026/c20q1q",
  "published_version": "1.0.0",
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 444,510p docs/archives.md; python3 -c "
import json;d=json.load(open('targets/physionet.json'));
t=[x for x in (d if isinstance(d,list) else d.get('targets',d.get('datasets',[]))) if x.get('id')=='plantar'][0]
import collections
for f in t['files']:
  if not f['path'].startswith('E_'): print(f)
c=collections.Counter(f['path'].split('_')[0]+'_'+f['path'].split('_')[1] for f in t['files'] if f['path'].count('_')>=2)
print(c)
print(sorted(set(f['path'].rsplit('_',1)[-1] for f in t['files'])))
"
```

```
## PhysioNet

- **Datasets.** A published project on PhysioNet (`physionet.org`), the MIT
  Laboratory for Computational Physiology's repository of physiological
  signals and clinical data, named by its slug:
  `https://physionet.org/content/sleep-accel/1.0.0/` is
  `PHYSIONET:sleep-accel`, in folders `physionet-sleep-accel`. Most of it is
  outside neuroscience: ECG, gait, sleep, respiration, wearables, and tables
  from clinical studies. PhysioNet also holds software, challenges and
  models, and many projects are a resource with no single paper, so the
  registry's list, `targets/physionet.json`, is built from chosen slugs by
  `tools/build_physionet_targets.py`, which reads each project's metadata
  from PhysioNet's API (`https://physionet.org/api/v1/project/published/`)
  and its files from the version's `SHA256SUMS.txt`. The API names no paper,
  and a project's page gives its papers only as prose, so give the paper's
  DOI to the builder (`<slug>=<paper DOI>`): the research paper that reports
  findings from the data, not PhysioNet's own citation (Goldberger et al.
  2000) and not only a data descriptor.
- **Open access only.** Every project has an access policy. Only `Open`
  projects are targets: anyone can read their files without an account. A
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://physionet.org/files/plantar/1.0.0; curl -sL $B/Summary-sheet.txt; echo ====; curl -sL $B/P_001_pre1.txt; echo ====; curl -sL $B/P_009_pre1.txt; echo ===; curl -sL $B/E_001_pre1.txt | head -40; curl -sL $B/E_001_pre1.txt | wc -l
```

```
DFROM: ankle dorsiflexion range of motion															
]																		
Subject ID	Gender	Age	Height (m)	Weight (kg)	Walking speed before ES (m/s)	Walking speed after ES (m/s)	Number of steps before ES	Number of steps afterES	Stride length before ES (m)	Stride length after ES (m)	Time of stance-phase before ES (s)	Time of stance-phase after ES (s)	Time of swing-phase before ES (s)	Time of swing-phase after ES (s)	DFROM with knee extension before ES(��)	DFROM with knee extension after ES(��)	DFROM with knee 90��flexion before ES(��)	DFROM with knee 90��flexion after ES(��)
No.001	mail	25	180.5	74.9	1.258530326	1.312604341	13.7720145	13.37195722	1.455509126	1.495667363	0.649553571	0.640714286	0.50452381	0.500833333	20	20.33333333	32.66666667	33.33333333
No.002	mail	29	180.5	63.3	1.842678837	1.817127121	13.43003836	13.38590838	1.489491045	1.494108538	0.592857143	0.600714286	0.494166667	0.500833333	23.66666667	23.33333333	33.66666667	32.66666667
No.003	mail	26	182	63.2	1.633780851	1.732306911	12.26314878	11.4192594	1.638306786	1.751427067	0.533571429	0.543333333	0.461	0.467	20	21.33333333	31.66666667	32
No.004	mail	20	176.7	67.5	1.393929504	1.406945782	13.23486134	13.27394672	1.511880371	1.506710884	0.610238095	0.595714286	0.477333333	0.479166667	16	15.66666667	27.66666667	26.66666667
No.005	mail	20	172.5	67.9	1.442446492	1.410484653	13.35586455	13.36034466	1.497803781	1.496967369	0.56202381	0.58	0.479166667	0.485	24.66666667	24.33333333	37.33333333	37.66666667
No.006	mail	27	179.5	73.7	1.497588236	1.358257284	12.23187017	13.47032033	1.641775705	1.484745686	0.624880952	0.613571429	0.473333333	0.480833333	25.33333333	25	42.33333333	42
No.007	mail	20	170.5	67	1.248752136	1.499597573	13.43292267	13.33691142	1.489104592	1.499597573	0.678571429	0.632857143	0.5145	0.5	NAN	NAN	NAN	NAN
No.008	mail	22	173.5	66.8	1.509930972	1.487089999	13.44076217	13.45014797	1.488051981	1.486972489	0.551428571	0.555	0.435833333	0.445	21.66666667	22	30.66666667	31.33333333
No.009	mail	26	17
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://physionet.org/files/plantar/1.0.0; curl -sL $B/Summary-sheet.txt | head -3 | cat -A | cut -c1-600; curl -sL https://physionet.org/content/plantar/1.0.0/ | python3 -c "
import sys,re,html;t=sys.stdin.read();t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S);t=re.sub(r'<[^>]+>','',t);t=html.unescape(t);t=re.sub(r'\n\s*\n+','\n',t);print(t[:8000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL https://physionet.org/content/plantar/1.0.0/ | python3 -c "
import sys,re,html;t=sys.stdin.read();t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S);t=re.sub(r'<[^>]+>','',t);t=html.unescape(t);t=re.sub(r'\n\s*\n+','\n',t);i=t.find('The muscle activities');print(t[i:i+6000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 3000 entries/fouke-2025/omr.py; cat attempts/fouke-2025-01.yaml | head -150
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
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,400p attempts/fouke-2025-01.yaml | grep -n -A12 "^findings\|^- claim: fig2\|blocked_by" | head -80; ls schemas; ls questions | head
```

```
51:  blocked_by: metadata_insufficient
52-  notes: The numbers come from single representative fish and trials. Fig1-S1.ipynb selects them
53-    by the index of a data folder and a trial number (for example DC folder 29, trial 79), and the
54-    dandiset gives no mapping from those folders to its subjects, nor the original file names.
55:- claim: fig2d-shared-architecture
56-  outcome: blocked
57:  blocked_by: data_missing
58-  notes: The two-photon imaging data are not in the dandiset, which holds only freely swimming
59-    tracking. The GitLab repository the paper names for "all behavioral and imaging data" holds
60-    notebooks only, and no other dandiset of this lab or paper was found on the archive.
61:- claim: fig2g-dsi-similar
62-  outcome: blocked
63:  blocked_by: data_missing
64-  notes: Imaging data not in the dandiset, nor found elsewhere (see fig2d-shared-architecture).
65:- claim: fig2h-fewer-motion-responsive
66-  outcome: blocked
67:  blocked_by: data_missing
68-  notes: Imaging data not in the dandiset, nor found elsewhere (see fig2d-shared-architecture).
69:- claim: fig2k-more-monocular
70-  outcome: blocked
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s,indent=0)[:9000])"
```

```
{
"$schema": "https://json-schema.org/draft/2020-12/schema",
"title": "One attempt at reproducing the claims of a target",
"description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
"type": "object",
"additionalProperties": false,
"required": [
"schema_version",
"id",
"datasets",
"paper",
"date",
"provenance",
"outcomes"
],
"properties": {
"schema_version": {
"const": 3
},
"id": {
[... 447 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['findings'],indent=0)[:5000]); print(json.dumps(s['properties'].get('inputs'),indent=0)[:1500])"
```

```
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
"format_error",
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/x && cd $TMPDIR/x && cat > explore.py <<'EOF'
import json,hashlib,io,collections, urllib.request
import numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
t=[x for x in json.load(open('targets/physionet.json')) if x.get('id')=='plantar'][0] if isinstance(json.load(open('targets/physionet.json')),list) else None
files=t['files']
B='https://physionet.org/files/plantar/1.0.0/'
def get(f):
    d=urllib.request.urlopen(B+f['path']).read()
    assert hashlib.sha256(d).hexdigest()==f['sha256'],f
    return f['path'],d
with ThreadPoolExecutor(8) as ex: data=dict(ex.map(get,files))
import pickle; pickle.dump(data,open('data.pkl','wb'))
print(len(data))
# dup hashes
h=collections.defaultdict(list)
for f in files: h[f['sha256']].append(f['path'])
print([v for v in h.values() if len(v)>1])
EOF
python3 explore.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/x/explore.py", line 2, in <module>
    import numpy as np, pandas as pd
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q ev && . ev/bin/activate && uv pip install -q numpy pandas scipy fsspec requests aiohttp matplotlib openpyxl 2>&1 | tail -2; python -c "import numpy,pandas,scipy;print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/moriguchi-2018 && cd $TMPDIR/x && cat > ex1.py <<'EOF'
import json,hashlib,io,collections, urllib.request,re
import numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
B='https://physionet.org/files/plantar/1.0.0/'
sums=urllib.request.urlopen(B+'SHA256SUMS.txt').read()
print(hashlib.sha256(sums).hexdigest())
lines=[l.split() for l in sums.decode().splitlines() if l.strip()]
files={p:h for h,p in lines}
print(len(files))
def get(p):
    d=urllib.request.urlopen(B+p).read()
    assert hashlib.sha256(d).hexdigest()==files[p],p
    return p,d
with ThreadPoolExecutor(8) as ex: data=dict(ex.map(get,[p for p in files if p.startswith('P_') or p.startswith('E_')]))
h=collections.defaultdict(list)
for p,x in files.items(): h[x].append(p)
print('dup hashes',[v for v in h.values() if len(v)>1])
def parseP(b):
    out=[];reg=None
    for line in b.decode('latin1').splitlines():
        c=line.rstrip('\r\n').split('\t')
        c=[x for x in c]
        if c[0] and not re.match(r'^-?[0-9.]',c[0]):
            if c[0]=='Start': continue
            reg=c[0].strip(); k=0; continue
        if c[0]=='' : continue
        v=[float(x) for x in c[:5]]
        out.append([reg,k]+v); k+=1
    return pd.DataFrame(out,columns=['region','k','start','end','dur','pp','pti'])
P={p:parseP(d) for p,d in data.items() if p.startswith('P_')}
print(P['P_001_pre1.txt'].region.unique())
# near duplicates: compare total-region tables
keys=sorted(P)
sig={p:tuple(P[p].round(3).drop(columns='k').itertuples(index=False)) for p in keys}
s2=collections.defaultdict(list)
for p in keys: s2[sig[p]].append(p)
print('dup content',[v for v in s2.values() if len(v)>1])
# partial overlap: same pp values sets
for i,a in enumerate(keys):
    for b in keys[i+1:]:
        A=set(map(tuple,P[a][['region','pp','pti']].values.tolist())); Bs=set(map(tuple,P[b][['region','pp','pti']].values.tolist()))
        ov=len(A&Bs)/min(len(A),len(Bs))
        if ov>0.3: print('overlap',a,b,round(ov,2))
# counts per file per region
cnt=pd.DataFrame({p:P[p].groupby('region').size() for p in keys}).T
print(cnt.describe())
print(cnt[cnt.nunique(axis=1)>1].head(30))
# E files
E={}
for p,d in data.items():
    if p.startswith('E_'):
        E[p]=pd.read_csv(io.BytesIO(d),sep='\t',encoding='latin1')
p0=sorted(E)[0];print(E[p0].columns.tolist(), {p:(len(e), e.iloc[:,0].iloc[-1], np.diff(e.iloc[:,0].values).min(), np.diff(e.iloc[:,0].values).max()) for p,e in list(E.items())[:5]})
for p in sorted(E):
    e=E[p]; print(p, len(e), e.columns.tolist()[1:], e.iloc[:,1:].abs().max().round(3).tolist(), e.iloc[:,1:].std().round(4).tolist())
# Edup check: correlation between files of same length
EOF
python ex1.py 2>&1 | tail -150
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/x/ex1.py", line 2, in <module>
    import numpy as np, pandas as pd
ModuleNotFoundError: No module named 'numpy'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/x && $TMPDIR/ev/bin/python ex1.py 2>&1 | tail -150
```

```
f2fe7cdcad0e1615fa32ce9d64673b4eaa27b574a14edbd23b02c1e17b5916b2
234
dup hashes [['P_007_post3.txt', 'P_009_pre3.txt'], ['P_007_post1.txt', 'P_009_pre1.txt'], ['P_007_post4.txt', 'P_009_pre4.txt']]
<StringArray>
['Rear foot', 'Mid foot', 'Fore foot', 'Total plantar surface']
Length: 4, dtype: str
dup content [['P_007_post1.txt', 'P_009_pre1.txt'], ['P_007_post3.txt', 'P_009_pre3.txt'], ['P_007_post4.txt', 'P_009_pre4.txt']]
overlap P_007_post1.txt P_009_pre1.txt 1.0
overlap P_007_post2.txt P_009_pre2.txt 0.75
overlap P_007_post3.txt P_009_pre3.txt 1.0
overlap P_007_post4.txt P_009_pre4.txt 1.0
overlap P_015_pre2.txt P_015_pre3.txt 0.77
overlap P_016_pre1.txt P_016_pre2.txt 0.77
overlap P_019_post1.txt P_019_pre1.txt 0.74
region  Fore  foot  ...  Total plantar surface
count          1.0  ...             154.000000
mean           6.0  ...               7.123377
std            NaN  ...               0.629638
min            6.0  ...               6.000000
25%            6.0  ...               7.000000
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/x && cat > ex2.py <<'EOF'
import hashlib,io,collections, urllib.request,re
import numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
exec(open('ex1.py').read().split("h=collections")[0])
def parseP(b):
    out=[];reg=None
    for line in b.decode('latin1').splitlines():
        c=line.rstrip('\r\n').split('\t')
        if c[0] and not re.match(r'^-?[0-9.]',c[0]):
            if c[0]=='Start': continue
            reg=' '.join(c[0].split()); k=0; continue
        if c[0]=='' : continue
        out.append([reg,k]+[float(x) for x in c[:5]]); k+=1
    return pd.DataFrame(out,columns=['region','k','start','end','dur','pp','pti'])
P={p:parseP(d) for p,d in data.items() if p.startswith('P_')}
for a,b in [('P_007_post2.txt','P_009_pre2.txt'),('P_015_pre2.txt','P_015_pre3.txt'),('P_016_pre1.txt','P_016_pre2.txt'),('P_019_post1.txt','P_019_pre1.txt')]:
    print(a);print(P[a][P[a].region=='Total plantar surface'].to_string());print(b);print(P[b][P[b].region=='Total plantar surface'].to_string())
def rms(x,w=50):
    c=np.convolve(x**2,np.ones(w)/w,mode='same');return np.sqrt(c)
for subj in ['001','005','014','020']:
  for cond in ['pre1','post2']:
    e=pd.read_csv(io.BytesIO(data[f'E_{subj}_{cond}.txt']),sep='\t',encoding='latin1').values
    p=P[f'P_{subj}_{cond}.txt']; tot=p[p.region=='Total plantar surface']
    t=e[:,0]; ta=rms(e[:,1]-e[:,1].mean()); gm=rms(e[:,2]-e[:,2].mean())
    res=[]
    for lag in np.arange(-6,6.01,0.02):
        st=np.zeros(len(t),bool)
        for s,en in tot[['start','end']].values:
            st|=(t>=s+lag)&(t<en+lag)
        if st.sum()<100 or (~st).sum()<100: continue
        res.append((lag,gm[st].mean()/gm.mean(),ta[st].mean()/ta.mean()))
    r=np.array(res); i=r[:,1].argmax(); j=np.argmin(np.abs(r[:,0]))
    # autocorr period
    g=gm-gm.mean(); ac=np.correlate(g[::10],g[::10],'full')[len(g[::10])-1:]; per=(np.argmax(ac[60:200])+60)/100
    print(subj,cond,'len',t[-1],'Pend',tot.end.max(),'lag0 gm ratio',r[j,1].round(2),'best lag',r[i,0].round(2),r[i,1].round(2),'EMG period',per,'P stride',np.diff(tot.start).mean().round(3))
EOF
$TMPDIR/ev/bin/python ex2.py
```

```
f2fe7cdcad0e1615fa32ce9d64673b4eaa27b574a14edbd23b02c1e17b5916b2
234
P_007_post2.txt
                   region  k  start   end   dur     pp    pti
21  Total plantar surface  0   0.00  0.62  0.62  322.8  56.83
22  Total plantar surface  1   1.12  1.74  0.62  322.8  53.36
23  Total plantar surface  2   2.24  2.86  0.62  336.7  52.13
24  Total plantar surface  3   3.32  3.94  0.62  326.8  52.32
25  Total plantar surface  4   4.46  5.08  0.62  328.8  52.53
26  Total plantar surface  5   5.56  6.20  0.64  271.3  50.10
27  Total plantar surface  6   6.70  7.34  0.64  299.1  52.93
P_009_pre2.txt
Empty DataFrame
Columns: [region, k, start, end, dur, pp, pti]
Index: []
P_015_pre2.txt
                   region  k  start   end   dur     pp    pti
24  Total plantar surface  0   0.04  0.74  0.70  318.9  43.98
25  Total plantar surface  1   1.24  1.90  0.66  305.6  40.06
26  Total plantar surface  2   2.40  3.04  0.64  312.3  38.58
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/x && cat > ex3.py <<'EOF'
exec(open('ex2.py').read().split("for a,b in")[0])
print(P['P_009_pre2.txt'].region.value_counts()); print(data['P_009_pre2.txt'][:400])
for a,b in [('P_007_post2.txt','P_009_pre2.txt'),('P_015_pre2.txt','P_015_pre3.txt'),('P_016_pre1.txt','P_016_pre2.txt'),('P_019_post1.txt','P_019_pre1.txt')]:
    for r in P[a].region.unique():
        A=P[a][P[a].region==r][['start','end','pp','pti']].values; Bv=P[b][P[b].region==r][['start','end','pp','pti']].values
        same = A.shape==Bv.shape and np.allclose(A,Bv)
        print(a,b,r,A.shape,Bv.shape,same)
# all pairs of files: count identical region tables
keys=sorted(P); regs=['Rear foot','Mid foot','Fore foot','Total plantar surface']
for i,a in enumerate(keys):
  for b in keys[i+1:]:
    s=[]
    for r in regs:
        A=P[a][P[a].region==r][['start','end','pp','pti']].values; Bv=P[b][P[b].region==r][['start','end','pp','pti']].values
        s.append(A.shape==Bv.shape and len(A)>0 and np.allclose(A,Bv))
    if any(s): print('IDENT',a,b,s)
EOF
$TMPDIR/ev/bin/python ex3.py 2>&1 | grep -v "^f2fe\|^234"
```

```
region
Rear foot                 7
Mid foot                  7
Fore foot                 7
Total plantar pressure    7
Name: count, dtype: int64
b'Rear foot\t\t\t\t\r\nStart\tEnd\tContact duration\tPeak pressure\tPressure time integral\r\n0\t0.36\t0.36\t322.8\t43.74\r\n1.12\t1.44\t0.32\t322.8\t37.21\r\n2.24\t2.54\t0.3\t336.7\t36.05\r\n3.32\t3.6\t0.28\t326.8\t33.32\r\n4.46\t4.74\t0.28\t328.8\t34.57\r\n5.56\t5.86\t0.3\t271.3\t31.6\r\n6.7\t7\t0.3\t299.1\t32.97\r\nMid foot\t\t\t\t\r\nStart\tEnd\tContact duration\tPeak pressure\tPressure time integral\r\n0.02\t0.32\t0.3\t85.2\t15.15\r\n1.2\t1.58\t0.38\t144.6\t24.26\r\n2.3\t'
P_007_post2.txt P_009_pre2.txt Rear foot (7, 4) (7, 4) True
P_007_post2.txt P_009_pre2.txt Mid foot (7, 4) (7, 4) True
P_007_post2.txt P_009_pre2.txt Fore foot (7, 4) (7, 4) True
P_007_post2.txt P_009_pre2.txt Total plantar surface (7, 4) (0, 4) False
P_015_pre2.txt P_015_pre3.txt Rear foot (8, 4) (8, 4) True
P_015_pre2.txt P_015_pre3.txt Mid foot (8, 4) (8, 4) True
P_015_pre2.txt P_015_pre3.txt Fore foot (8, 4) (7, 4) False
P_015_pre2.txt P_015_pre3.txt Total plantar surface (8, 4) (8, 4) True
P_016_pre1.txt P_016_pre2.txt Rear foot (8, 4) (8, 4) True
P_016_pre1.txt P_016_pre2.txt Mid foot (8, 4) (8, 4) True
P_016_pre1.txt P_016_pre2.txt Fore foot (7, 4) (7, 4) False
P_016_pre1.txt P_016_pre2.txt Total plantar surface (8, 4) (8, 4) True
P_019_post1.txt P_019_pre1.txt Rear foot (7, 4) (7, 4) True
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/x && cat > ex4.py <<'EOF'
exec(open('ex2.py').read().split("for a,b in")[0])
for a,b in [('P_015_pre2.txt','P_015_pre3.txt'),('P_016_pre1.txt','P_016_pre2.txt'),('P_019_post1.txt','P_019_pre1.txt'),('P_005_post2.txt','P_006_post2.txt')]:
    print(a, b)
    print(pd.concat([P[a][P[a].region=='Fore foot'].reset_index(drop=True),P[b][P[b].region=='Fore foot'].reset_index(drop=True)],axis=1).to_string())
a,b='P_007_post2.txt','P_009_pre2.txt'
print(P[b][P[b].region.str.startswith('Total')].to_string())
print(sorted(set(r for p in P.values() for r in p.region)))
EOF
$TMPDIR/ev/bin/python ex4.py 2>&1 | grep -v "^f2fe\|^234"
```

```
P_015_pre2.txt P_015_pre3.txt
      region  k  start   end   dur     pp    pti     region    k  start   end   dur     pp    pti
0  Fore foot  0   0.16  0.74  0.58  318.9  38.97  Fore foot  0.0   0.14  0.74  0.60  259.1  36.57
1  Fore foot  1   1.34  1.90  0.56  305.6  35.68  Fore foot  1.0   1.38  2.00  0.62  297.7  38.34
2  Fore foot  2   2.50  3.04  0.54  312.3  33.61  Fore foot  2.0   2.62  3.22  0.60  307.0  36.74
3  Fore foot  3   3.62  4.14  0.52  256.5  32.87  Fore foot  3.0   3.84  4.42  0.58  297.7  35.82
4  Fore foot  4   4.70  5.26  0.56  281.7  34.69  Fore foot  4.0   5.04  5.64  0.60  293.7  36.17
5  Fore foot  5   5.88  6.42  0.54  292.3  32.19  Fore foot  5.0   6.26  6.80  0.54  301.6  33.09
6  Fore foot  6   7.00  7.54  0.54  268.4  30.86  Fore foot  6.0   7.44  8.02  0.58  256.5  33.02
7  Fore foot  7   8.14  8.70  0.56  276.4  33.13        NaN  NaN    NaN   NaN   NaN    NaN    NaN
P_016_pre1.txt P_016_pre2.txt
      region  k  start   end   dur     pp    pti     region  k  start   end   dur     pp    pti
0  Fore foot  0   0.28  0.70  0.42  249.8  32.47  Fore foot  0   0.38  0.76  0.38  223.7  25.08
1  Fore foot  1   1.46  1.82  0.36  233.0  26.47  Fore foot  1   1.42  1.82  0.40  214.4  27.38
2  Fore foot  2   2.46  2.92  0.46  229.3  31.17  Fore foot  2   2.42  2.84  0.42  305.7  28.31
3  Fore foot  3   3.56  4.00  0.44  259.1  31.36  Fore foot  3   3.42  3.88  0.46  214.4  30.69
4  Fore foot  4   4.68  5.06  0.38  262.8  25.83  Fore foot  4   4.52  4.92  0.40  240.4  28.91
5  Fore foot  5   5.68  6.10  0.42  231.1  29.50  Fore foot  5   5.50  5.96  0.46  251.6  30.59
6  Fore foot  6   6.68  7.18  0.50  218.1  33.09  Fore foot  6   6.52  7.00  0.48  219.9  30.30
P_019_post1.txt P_019_pre1.txt
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/x && cat > ex5.py <<'EOF'
exec(open('ex2.py').read().split("for a,b in")[0])
def canon(r):
    r=r.lower().replace(' ','')
    return {'rearfoot':'rear','midfoot':'mid','forefoot':'fore'}.get(r,'total' if r.startswith('total') else r)
bad=[]
for p in sorted(P):
    d=P[p].copy(); d['r']=d.region.map(canon)
    tot=d[d.r=='total']
    for r in ['rear','mid','fore']:
        for _,c in d[d.r==r].iterrows():
            m=tot[(tot.start<=c.start+1e-9)&(tot.end>=c.end-1e-9)]
            if len(m)!=1: bad.append((p,r,c.k,c.start,c.end,'no enclosing total'))
            elif c.pp>m.pp.iloc[0]+1e-9: bad.append((p,r,c.k,'pp>total'))
    for _,t in tot.iterrows():
        inside=d[(d.r!='total')&(d.start>=t.start-1e-9)&(d.end<=t.end+1e-9)]
        if len(inside) and abs(inside.pp.max()-t.pp)>0.05: bad.append((p,'total',t.k,'total pp != max region',t.pp,inside.pp.max()))
        if len(inside) and (abs(inside.start.min()-t.start)>0.021 or abs(inside.end.max()-t.end)>0.021): bad.append((p,'total',t.k,'span',t.start,t.end,inside.start.min(),inside.end.max()))
import collections
c=collections.Counter((b[0],b[1]) for b in bad)
for k,v in sorted(c.items()): print(k,v)
EOF
$TMPDIR/ev/bin/python ex5.py 2>&1 | grep -v "^f2fe\|^234"
```

```
Mon Nov 30 19:59:52 UTC 2026
('P_001_post1.txt', 'rear') 1
('P_001_post1.txt', 'total') 1
('P_001_post2.txt', 'rear') 1
('P_001_post2.txt', 'total') 1
('P_001_pre1.txt', 'total') 4
('P_001_pre2.txt', 'rear') 1
('P_001_pre2.txt', 'total') 1
('P_002_pre1.txt', 'rear') 1
('P_002_pre1.txt', 'total') 2
('P_002_pre4.txt', 'rear') 1
('P_002_pre4.txt', 'total') 2
('P_003_post2.txt', 'total') 1
('P_003_pre2.txt', 'mid') 1
('P_003_pre2.txt', 'rear') 1
('P_003_pre2.txt', 'total') 1
('P_003_pre3.txt', 'rear') 1
('P_003_pre3.txt', 'total') 1
('P_003_pre4.txt', 'mid') 1
('P_004_pre1.txt', 'fore') 1
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/x && cat > ex6.py <<'EOF'
exec(open('ex5.py').read().split("bad=[]")[0])
rows=[]
for p in sorted(P):
    d=P[p].copy(); d['r']=d.region.map(canon); tot=d[d.r=='total']
    ok=0; fore_in=0
    for _,t in tot.iterrows():
        ov=d[(d.r!='total')&(d.start<t.end)&(d.end>t.start)]
        ok+= (np.abs(ov.pp-t.pp)<0.05).any()
        f=d[(d.r=='fore')&(d.start<t.end)&(d.end>t.start)]
        fore_in+= len(f)>0 and (f.end.max()<=t.end+0.021) and (f.start.min()>=t.start-0.021)
    nf=(d.r=='fore').sum()
    rows.append((p,len(tot),ok,fore_in,nf))
r=pd.DataFrame(rows,columns=['file','ntot','pp_match','fore_within','nfore'])
r['frac']=r.pp_match/r.ntot
print(r.sort_values('frac').head(25).to_string())
print((r.frac==1).sum(), len(r))
EOF
$TMPDIR/ev/bin/python ex6.py 2>&1 | grep -v "^f2fe\|^234"
```

```
file  ntot  pp_match  fore_within  nfore      frac
58   P_008_post3.txt     7         0            7      7  0.000000
41   P_006_post2.txt     7         0            7      7  0.000000
43   P_006_post4.txt     7         0            0      6  0.000000
42   P_006_post3.txt     7         0            6      6  0.000000
126   P_016_pre3.txt     7         0            4      7  0.000000
127   P_016_pre4.txt     7         0            3      7  0.000000
125   P_016_pre2.txt     8         0            4      7  0.000000
118   P_015_pre3.txt     8         0            1      7  0.000000
144  P_019_post1.txt     7         0            5      7  0.000000
148   P_019_pre1.txt     7         2            7      7  0.285714
4     P_001_pre1.txt     8         6            6      6  0.750000
138  P_018_post3.txt     8         6            6      6  0.750000
152  P_020_post1.txt     8         6            7      7  0.750000
17   P_003_post2.txt     6         5            6      6  0.833333
47    P_006_pre4.txt     7         6            6      6  0.857143
40   P_006_post1.txt     7         6            6      6  0.857143
143   P_018_pre4.txt     7         6            6      6  0.857143
141   P_018_pre2.txt     7         6            6      6  0.857143
140   P_018_pre1.txt     7         6            6      6  0.857143
[... 8 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/moriguchi-2018/plantar.py",
 "content": "\"\"\"Loading and measures for PhysioNet \"Modulation of Plantar Pressure and Muscle During Gait\".\n\nMoriguchi et al. (2018), PLoS ONE 13(5): e0195309, doi:10.1371/journal.pone.0195309. The data\nare PhysioNet project `plantar`, version 1.0.0 (doi:10.13026/c20q1q), the only published version.\nFiles are read from https://physionet.org/files/plantar/1.0.0/ into memory, and each is checked\nagainst the version's SHA256SUMS.txt; nothing is written to disk.\n\nThe project holds three kinds of files (project page, \"Files\"):\n\n- `P_<id>_<pre|post><n>.txt`: one 10 m walk. For each foot area (rear foot, midfoot, forefoot,\n  total plantar surface) one row per contact: Start, End, Contact duration (s), Peak pressure\n  (kPa) and Pressure time integral (kPa s). The areas and the PP and PTI were computed by the\n  authors, so the region boundaries (claims header, O3) and the PTI definition (O4) are the\n  authors' own and are taken as they are.\n- `E_<id>_<pre|post><n>.txt`: raw EMG of the right tibialis anterior and gastrocnemius medialis\n  at 1000 Hz for one walk. No heel strike or foot switch channel and no maximum isometric\n  contraction recordings are deposited.\n- `Summary-sheet.txt`: per subject, age, height, weight, the gait parameters of Table 2\n  (walking speed, number of steps, stride length, stance and swing time) before and after ES,\n  and the ankle dorsiflexion ROM of Table 1.\n\nWhere the parameters come from:\n\n- Gait events (Methods, Gait parameters): heel strike is the start of the rear foot contact,\n  foot-flat runs from the start of the forefoot contact to the end of the rear foot contact,\n  toe-off is the end of the forefoot contact. So HS-FF = fore start - rear start,\n  FF = rear end - fore start, FF-TO = fore end - rear end, rear contact = HS-FF + FF and\n  forefoot contact = FF + FF-TO. The P files' Start and End are defined in the same words on\n  the project page.\n- Which contacts (claims header, O2): `CYCLE_READINGS`. \"middle\" is the one contact at the\n  middle of the walk (index n // 2 of the total-surface contacts); \"complete\" is the mean over\n  all contacts except the first and the last of the walk, which are cut by the start of the\n  recording (many start at 0.00 s) or are the stopping step; \"all\" (a variant) uses every\n  contact as deposited. The paper says \"calculated per one gait cycle, and the average of four\n  trials\" (Methods, Plantar pressure measurement).\n- Contacts of the rear foot and forefoot are paired with a total-surface contact by time\n  overlap. A standard choice that cannot change a result, as contacts of one foot are about a\n  second apart.\n- Duplicated and inconsistent files (`file_problems`): a total-surface contact's peak pressure\n  must equal the peak pressure of one of the area contacts it overlaps, since the total surface\n  is the union of the areas. Files where fewer than half of the total-surface contacts pass are\n  flagged as inconsistent (a standard choice; the flagged files have 0 or 2 of 7 passing, every\n  other file 75 to 100%). Area tables that are identical between two files are flagged as\n  duplicated. The cleaned reading drops both.\n\"\"\"\n\nfrom __future__ import annotations\n\nimport hashlib\nimport io\nimport re\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport fsspec\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nSLUG = \"plantar\"\nVERSION = \"1.0.0\"\nDOI = \"10.13026/c20q1q\"\nBASE = f\"https://physionet.org/files/{SLUG}/{VERSION}/\"\nREGIONS = [\"rear\", \"mid\", \"fore\", \"total\"]\nCYCLE_READINGS = [\"middle\", \"complete\", \"all\"]\nPP_MATCH_MIN = 0.5  # fraction of total-surface contacts whose PP matches an area; see docstring\n\n\ndef read_bytes(path: str) -> bytes:\n    with fsspec.open(BASE + path, \"rb\", block_size=2**20) as f:\n        return f.read()\n\n\ndef checksums() -> tuple[str, dict[str, str]]:\n    \"\"\"The version's SHA256SUMS.txt: its own SHA-256 and {path: sha256}.\"\"\"\n    raw = read_bytes(\"SHA256SUMS.txt\")\n    sums = {}\n    for line in raw.decode().splitlines():\n        if line.strip():\n            digest, path = line.split(maxsplit=1)\n            sums[path.strip()] = digest\n    return hashlib.sha256(raw).hexdigest(), sums\n\n\ndef read_checked(paths, sums, workers=8) -> dict[str, bytes]:\n    \"\"\"Read files whole, checking each against SHA256SUMS.txt.\"\"\"\n    def one(p):\n        data = read_bytes(p)\n        if hashlib.sha256(data).hexdigest() != sums[p]:\n            raise ValueError(f\"SHA-256 mismatch for {p}\")\n        return p, data\n    with ThreadPoolExecutor(workers) as ex:\n        return dict(ex.map(one, paths))\n\n\ndef parse_name(path: str):\n    \"\"\"P_001_pre1.txt -> ('P', '001', 'pre', 1).\"\"\"\n    m = re.match(r\"^([PE])_(\\d{3})_(pre|post)(\\d)\\.txt$\", path)\n    return m.group(1), m.group(2), m.group(3), int(m.group(4))\n\n\ndef canon_region(label: str) -> str:\n    \"\"\"Area labels as deposited ('Fore  foot', 'Forefoot', 'Total plantar surafce', ...).\"\"\"\n    s = re.sub(r\"\\s+\", \"\", label).lower()\n    if s.startswith(\"total\"):\n        return \"total\"\n    return {\"rearfoot\": \"rear\", \"midfoot\": \"mid\", \"forefoot\": \"fore\"}[s]\n\n\ndef parse_pressure(data: bytes) -> pd.DataFrame:\n    \"\"\"One P file as rows (label, region, k, start, end, dur, pp, pti).\"\"\"\n    rows, label = [], None\n    for line in data.decode(\"latin1\").splitlines():\n        cells = line.rstrip(\"\\r\\n\").split(\"\\t\")\n        first = cells[0].strip()\n        if not first:\n            continue\n        if not re.match(r\"^-?[0-9.]\", first):\n            if first != \"Start\":\n                label, k = first, 0\n            continue\n        rows.append([label, canon_region(label), k] + [float(x) for x in cells[:5]])\n        k += 1\n    return pd.DataFrame(rows, columns=[\"label\", \"region\", \"k\", \"start\", \"end\", \"dur\", \"pp\", \"pti\"])\n\n\ndef parse_emg(data: bytes) -> pd.DataFrame:\n    return pd.read_csv(io.BytesIO(data), sep=\"\\t\", encoding=\"latin1\")\n\n\ndef parse_summary(data: bytes) -> pd.DataFrame:\n    \"\"\"Summary-sheet.txt; its header is the row that starts with 'Subject ID'.\"\"\"\n    lines = data.decode(\"latin1\").splitlines()\n    start = next(i for i, l in enumerate(lines) if l.startswith(\"Subject ID\"))\n    df = pd.read_csv(io.StringIO(\"\\n\".join(lines[start:])), sep=\"\\t\", na_values=[\"NAN\"])\n    df = df.dropna(axis=1, how=\"all\")\n    df[\"subject\"] = df[\"Subject ID\"].str.extract(r\"(\\d{3})\")[0]\n    return df\n\n\ndef pp_match_fraction(p: pd.DataFrame) -> float:\n    \"\"\"Fraction of total-surface contacts whose PP equals the PP of an overlapping area contact.\"\"\"\n    tot = p[p.region == \"total\"]\n    areas = p[p.region != \"total\"]\n    ok = 0\n    for _, t in tot.iterrows():\n        ov = areas[(areas.start < t.end) & (areas.end > t.start)]\n        ok += bool((np.abs(ov.pp - t.pp) < 0.05).any())\n    return ok / len(tot) if len(tot) else np.nan\n\n\ndef identical_tables(P: dict[str, pd.DataFrame]) -> pd.DataFrame:\n    \"\"\"Pairs of files with an identical table for some area (start, end, PP, PTI).\"\"\"\n    keys = sorted(P)\n    rows = []\n    for i, a in enumerate(keys):\n        for b in keys[i + 1:]:\n            same = []\n            for r in REGIONS:\n                A = P[a].loc[P[a].region == r, [\"start\", \"end\", \"pp\", \"pti\"]].values\n                B = P[b].loc[P[b].region == r, [\"start\", \"end\", \"pp\", \"pti\"]].values\n                same.append(len(A) > 0 and A.shape == B.shape and np.allclose(A, B))\n            if any(same):\n                rows.append([a, b] + same)\n    return pd.DataFrame(rows, columns=[\"file_a\", \"file_b\"] + REGIONS)\n\n\ndef file_problems(P: dict[str, pd.DataFrame]) -> tuple[pd.DataFrame, set]:\n    \"\"\"The per-file PP-match fraction, and the set of files the cleaned reading drops.\"\"\"\n    frac = pd.Series({k: pp_match_fraction(v) for k, v in P.items()}, name=\"pp_match\")\n    ident = identical_tables(P)\n    drop = set(frac[frac < PP_MATCH_MIN].index) | set(ident.file_a) | set(ident.file_b)\n    return frac.to_frame(), drop\n\n\ndef steps(p: pd.DataFrame) -> pd.DataFrame:\n    \"\"\"One row per total-surface contact, with each area's contact paired by overlap.\"\"\"\n    tot = p[p.region == \"total\"].sort_values(\"start\").reset_index(drop=True)\n    out = []\n    for i, t in tot.iterrows():\n        row = {\"k\": i, \"n\": len(tot), \"t_start\": t.start, \"t_end\": t.end,\n               \"total_pp\": t.pp, \"total_pti\": t.pti, \"total_dur\": t.dur}\n        for r in [\"rear\", \"mid\", \"fore\"]:\n            a = p[(p.region == r) & (p.start < t.end) & (p.end > t.start)]\n            if len(a) == 1:\n                a = a.iloc[0]\n                row.update({f\"{r}_pp\": a.pp, f\"{r}_pti\": a.pti, f\"{r}_start\": a.start,\n                            f\"{r}_end\": a.end, f\"{r}_dur\": a.dur})\n            else:\n                row.update({f\"{r}_{c}\": np.nan for c in [\"pp\", \"pti\", \"start\", \"end\", \"dur\"]})\n        out.append(row)\n    s = pd.DataFrame(out)\n    s[\"hs_ff\"] = s.fore_start - s.rear_start\n    s[\"ff\"] = s.rear_end - s.fore_start\n    s[\"ff_to\"] = s.fore_end - s.rear_end\n    s[\"rear_contact\"] = s.hs_ff + s.ff\n    s[\"fore_contact\"] = s.ff + s.ff_to\n    s[\"stance\"] = s.fore_end - s.rear_start\n    return s\n\n\ndef select_cycles(s: pd.DataFrame, reading: str) -> pd.DataFrame:\n    \"\"\"Contacts of one walk under a reading of O2 (see the module docstring).\"\"\"\n    if reading == \"middle\":\n        return s.iloc[[len(s) // 2]]\n    if reading == \"complete\":\n        return s.iloc[1:-1]\n    if reading == \"all\":\n        return s\n    raise ValueError(reading)\n\n\nDURATIONS = [\"hs_ff\", \"ff\", \"ff_to\", \"rear_contact\", \"fore_contact\"]\nMEASURES = [f\"{r}_{m}\" for r in REGIONS for m in [\"pp\", \"pti\"]] + DURATIONS\n\n\ndef trial_means(P: dict[str, pd.DataFrame], reading: str, drop=frozenset()) -> pd.DataFrame:\n    \"\"\"Per walk, the mean of each measure over the contacts a reading selects.\n\n    Durations are also given as a percentage of the stance time of the same contact\n    (claims header, O9), with the suffix `_pct`.\n    \"\"\"\n    rows = []\n    for path, p in sorted(P.items()):\n        if path in drop:\n            continue\n        _, subj, cond, trial = parse_name(path)\n        s = select_cycles(steps(p), reading).copy()\n        for d in DURATIONS:\n            s[d + \"_pct\"] = 100 * s[d] / s.stance\n        row = {\"file\": path, \"subject\": subj, \"cond\": cond, \"trial\": trial, \"n_contacts\": len(s)}\n        row.update(s[MEASURES + [d + \"_pct\" for d in DURATIONS]].mean().to_dict())\n        rows.append(row)\n    return pd.DataFrame(rows)\n\n\ndef subject_means(trials: pd.DataFrame) -> pd.DataFrame:\n    \"\"\"Average over the walks of each subject and condition, then pair pre with post.\"\"\"\n    cols = [c for c in trials.columns if c not in (\"file\", \"subject\", \"cond\", \"trial\")]\n    m = trials.groupby([\"subject\", \"cond\"])[cols].mean().unstack(\"cond\")\n    return m.dropna(how=\"any\", subset=[(c, k) for c in [\"total_pp\"] for k in [\"pre\", \"post\"]])\n\n\ndef paired(pre, post) -> dict:\n    \"\"\"Paired t-test and Wilcoxon signed-rank test, with Shapiro-Wilk on the differences\n    (claims header, O5).\"\"\"\n    pre, post = np.asarray(pre, float), np.asarray(post, float)\n    ok = ~(np.isnan(pre) | np.isnan(post))\n    pre, post = pre[ok], post[ok]\n    d = post - pre\n    return {\n        \"n\": int(ok.sum()),\n        \"pre_mean\": pre.mean(), \"pre_sd\": pre.std(ddof=1),\n        \"post_mean\": post.mean(), \"post_sd\": post.std(ddof=1),\n        \"pre_median\": np.median(pre), \"post_median\": np.median(post),\n        \"mean_diff\": d.mean(),\n        \"t_p\": stats.ttest_rel(post, pre).pvalue,\n        \"wilcoxon_p\": stats.wilcoxon(post, pre).pvalue if np.any(d != 0) else 1.0,\n        \"shapiro_p\": stats.shapiro(d).pvalue if len(d) >= 3 else np.nan,\n    }\n\n\ndef emg_envelope(x: np.ndarray, window: int = 50) -> np.ndarray:\n    \"\"\"RMS over a moving 50-sample (50 ms at 1000 Hz) window, after removing the mean\n    (Methods, Electromyography; filtering and step are a standard choice, claims header O6).\"\"\"\n    x = x - x.mean()\n    return np.sqrt(np.convolve(x**2, np.ones(window) / window, mode=\"same\"))\n\n\ndef stance_lag_scan(emg: pd.DataFrame, p: pd.DataFrame, lags=np.arange(-6, 6.001, 0.02)):\n    \"\"\"Mean GM and TA RMS inside the total-surface contacts of the P file, shifted by each lag,\n    relative to the walk's mean. A shared clock would put the GM maximum near lag 0.\"\"\"\n    t = emg.iloc[:, 0].to_numpy()\n    ta = emg_envelope(emg.iloc[:, 1].to_numpy())\n    gm = emg_envelope(emg.iloc[:, 2].to_numpy())\n    tot = p[p.region == \"total\"][[\"start\", \"end\"]].to_numpy()\n    rows = []\n    for lag in lags:\n        inside = np.zeros(len(t), bool)\n        for s, e in tot:\n            inside |= (t >= s + lag) & (t < e + lag)\n        if inside.sum() < 100 or (~inside).sum() < 100:\n            continue\n        rows.append((lag, gm[inside].mean() / gm.mean(), ta[inside].mean() / ta.mean()))\n    return pd.DataFrame(rows, columns=[\"lag\", \"gm_ratio\", \"ta_ratio\"])\n\n\ndef emg_period(emg: pd.DataFrame, lo=0.6, hi=2.0) -> float:\n    \"\"\"Stride period (s) of the GM envelope, from its autocorrelation, at 100 Hz.\"\"\"\n    g = emg_envelope(emg.iloc[:, 2].to_numpy())[::10]\n    g = g - g.mean()\n    ac = np.correlate(g, g, \"full\")[len(g) - 1:]\n    i0, i1 = int(lo * 100), int(hi * 100)\n    return (np.argmax(ac[i0:i1]) + i0) / 100\n"
}
```

```
File created successfully at: entries/moriguchi-2018/plantar.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/x && cat > t1.py <<'EOF'
import sys; sys.path.insert(0,'entries/moriguchi-2018')
import time; t0=time.time()
import plantar as pl, pandas as pd, numpy as np
h,sums=pl.checksums(); print(h)
raw=pl.read_checked([p for p in sums if p.startswith('P_') or p=='Summary-sheet.txt'],sums)
P={k:pl.parse_pressure(v) for k,v in raw.items() if k.startswith('P_')}
frac,drop=pl.file_problems(P); print(sorted(drop))
for name,dr in [('cleaned',drop),('deposited',set())]:
  for rd in ['middle','complete','all']:
    tm=pl.trial_means(P,rd,dr); sm=pl.subject_means(tm)
    out=[]
    for m in ['fore_pp','rear_pp','total_pp','mid_pp','fore_pti','rear_pti','total_pti','mid_pti','hs_ff','ff','ff_to','rear_contact','fore_contact','hs_ff_pct','ff_pct','fore_contact_pct','rear_contact_pct']:
        r=pl.paired(sm[(m,'pre')],sm[(m,'post')]); out.append((m,r['n'],round(r['pre_mean'],3),round(r['post_mean'],3),round(r['t_p'],4),round(r['wilcoxon_p'],4)))
    print(name,rd);print(pd.DataFrame(out).to_string())
S=pl.parse_summary(raw['Summary-sheet.txt']); print(S.columns.tolist()); print(S.describe().T.to_string())
print(time.time()-t0)
EOF
$TMPDIR/ev/bin/python t1.py
```

```
f2fe7cdcad0e1615fa32ce9d64673b4eaa27b574a14edbd23b02c1e17b5916b2
['P_005_post2.txt', 'P_006_post2.txt', 'P_006_post3.txt', 'P_006_post4.txt', 'P_007_post1.txt', 'P_007_post2.txt', 'P_007_post3.txt', 'P_007_post4.txt', 'P_008_post3.txt', 'P_009_pre1.txt', 'P_009_pre2.txt', 'P_009_pre3.txt', 'P_009_pre4.txt', 'P_015_pre2.txt', 'P_015_pre3.txt', 'P_016_pre1.txt', 'P_016_pre2.txt', 'P_016_pre3.txt', 'P_016_pre4.txt', 'P_019_post1.txt', 'P_019_pre1.txt']
cleaned middle
                   0   1        2        3       4       5
0            fore_pp  17  385.706  345.050  0.0032  0.0017
1            rear_pp  17  290.044  250.754  0.0080  0.0008
2           total_pp  17  406.292  352.494  0.0002  0.0000
3             mid_pp  15   86.751   86.536  0.9789  1.0000
4           fore_pti  17   32.695   30.871  0.0025  0.0011
5           rear_pti  17   29.356   26.599  0.0093  0.0026
6          total_pti  17   49.081   46.348  0.0188  0.0021
7            mid_pti  15   12.303   12.455  0.8700  1.0000
8              hs_ff  17    0.160    0.166  0.5449  0.2975
9                 ff  17    0.138    0.116  0.0023  0.0027
10             ff_to  17    0.284    0.292  0.2269  0.2761
11      rear_contact  17    0.298    0.282  0.0472  0.0494
12      fore_contact  17    0.422    0.408  0.1209  0.0468
13         hs_ff_pct  17   27.732   28.985  0.4361  0.2069
14            ff_pct  17   23.603   20.357  0.0042  0.0026
15  fore_contact_pct  17   72.268   71.015  0.4361  0.2069
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls tools; python3 tools/entry.py --help 2>&1 | head -20; grep -n "tag\|runtime_minutes\|python" tools/entry.py | head -60
```

```
Mon Nov 30 20:03:43 UTC 2026
__pycache__
agent_run.py
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
build_zenodo_targets.py
changed_entries.py
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 15,60p tools/entry.py; sed -n 220,330p tools/entry.py
```

```
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
- each notebook has a cell tagged `sanity` that prints what was loaded;
- no notebook or helper embeds a large literal array or an encoded image, or
  reads a figure from somewhere else.

`run` builds a fresh virtual environment from the lock file and executes each
notebook through a Jupyter kernel installed in that environment, in the entry
directory. The executed copies
go to --output-dir (default: executed/<name>/, which git ignores). A notebook
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.

[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/x && cat > t2.py <<'EOF'
import sys; sys.path.insert(0,'entries/moriguchi-2018')
import plantar as pl, pandas as pd, numpy as np
h,sums=pl.checksums()
raw=pl.read_checked(['Summary-sheet.txt'],sums)
S=pl.parse_summary(raw['Summary-sheet.txt'])
cols=S.columns
for i in range(5,19,2):
    a,b=cols[i],cols[i+1]; r=pl.paired(S[a],S[b]); print(a,'|',r['n'],round(r['pre_mean'],3),round(r['pre_sd'],3),round(r['post_mean'],3),round(r['post_sd'],3),'t',round(r['t_p'],3),'w',round(r['wilcoxon_p'],3),'sh',round(r['shapiro_p'],3))
print(S[['subject','Gender','Age']].T)
EOF
$TMPDIR/ev/bin/python t2.py
```

```
Walking speed before ES (m/s) | 20 1.419 0.166 1.422 0.176 t 0.908 w 0.927 sh 0.583
Number of steps before ES | 20 13.56 1.008 13.647 1.237 t 0.675 w 0.898 sh 0.097
Stride length before ES (m) | 20 1.486 0.109 1.477 0.13 t 0.673 w 0.956 sh 0.07
Time of stance-phase before ES (s) | 20 0.591 0.044 0.586 0.041 t 0.21 w 0.093 sh 0.188
Time of swing-phase before ES (s) | 20 0.477 0.02 0.482 0.022 t 0.07 w 0.089 sh 0.218
DFROM with knee extension before ES() | 17 21.802 4.565 21.865 4.478 t 0.606 w 0.824 sh 0.047
DFROM with knee 90flexion before ES() | 17 32.218 6.308 32.178 6.234 t 0.787 w 0.637 sh 0.033
           0     1     2     3     4   ...    15    16    17    18    19
subject   001   002   003   004   005  ...   016   017   018   019   020
Gender   mail  mail  mail  mail  mail  ...  mail  mail  mail  mail  mail
Age      25.0  29.0  26.0  20.0  20.0  ...  20.0  22.0  21.0  29.0  44.0

[3 rows x 20 columns]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u
```

```
Mon Nov 30 20:03:54 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/x/build_nb.py",
 "content": "import nbformat as nbf\n\ncells = []\n\n\ndef md(s):\n    cells.append(nbf.v4.new_markdown_cell(s.strip()))\n\n\ndef code(s, tags=()):\n    c = nbf.v4.new_code_cell(s.strip())\n    if tags:\n        c.metadata[\"tags\"] = list(tags)\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Reproducing Moriguchi et al. (2018) from PhysioNet `plantar` 1.0.0\n\nPaper: Moriguchi M, Maeshige N, Ueno M, Yoshikawa Y, Terashi H, et al. \"Modulation of plantar\npressure and gastrocnemius activity during gait using electrical stimulation of the tibialis\nanterior in healthy adults\", PLoS ONE 13(5): e0195309 (2018), doi:10.1371/journal.pone.0195309.\n\nDataset: PhysioNet project `plantar`, \"Modulation of Plantar Pressure and Muscle During Gait\",\nversion 1.0.0, doi:10.13026/c20q1q, read from https://physionet.org/files/plantar/1.0.0/. Version\n1.0.0 is pinned because it is the only published version (published 2018-07-17), and the claims\nfile names it; the paper cites no version. Every file read is checked against the version's\n`SHA256SUMS.txt`, whose own SHA-256 is checked against the registry's target list, and the\nSHA-256 of each file read is printed below.\n\nClaims: `claims/moriguchi-2018.yaml`, written from the version of record (Europe PMC, PMC5944963)\nwith Tables 1 to 3 and the figure legends; S1 Table and S2 were not read by the reader. The\nmethod details used here come from the claims file, the paper's Methods (cited where used) and\nthe project page's description of the files.\n\n| Claim | Tested here |\n|---|---|\n| fig1-pp-forefoot-decrease | tested |\n| fig1-pp-rearfoot-decrease | tested |\n| fig1-pp-total-decrease | tested |\n| fig2-pti-forefoot-decrease | tested |\n| fig2-pti-rearfoot-decrease | tested |\n| fig2-pti-total-decrease | tested |\n| fig12-midfoot-unchanged | tested |\n| table1-rom-unchanged | tested (Summary-sheet) |\n| table2-gait-parameters-unchanged | tested (Summary-sheet) |\n| fig3-hsff-up-ff-down | tested |\n| fig3-forefoot-contact-decrease | tested |\n| fig3-rearfoot-contact-decrease | tested |\n| muscle-activation-sequence | blocked, data missing (no heel strike signal for the EMG) |\n| table3-gm-onset-delayed | blocked, data missing |\n| table3-gm-peak-delayed | blocked, data missing |\n| table3-gm-unchanged | blocked, data missing (also no maximum contraction recordings) |\n| table3-ta-unchanged | blocked, data missing |\n\nNo analysis here uses random draws, so no seed is needed.\n\"\"\")\n\ncode(r\"\"\"\nimport time\nimport numpy as np\nimport pandas as pd\nimport plantar as pl\n\nt0 = time.time()\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\n\nTARGET_LIST_SUMS_SHA256 = \"f2fe7cdcad0e1615fa32ce9d64673b4eaa27b574a14edbd23b02c1e17b5916b2\"\nsums_sha, sums = pl.checksums()\nprint(\"SHA256SUMS.txt\", sums_sha, \"matches target list:\", sums_sha == TARGET_LIST_SUMS_SHA256)\nprint(len(sums), \"files listed\")\n\npaths = sorted(sums)\nraw = pl.read_checked(paths, sums)\nprint(len(raw), \"files read whole, each matching SHA256SUMS.txt\")\nfor p in paths:\n    print(f\"{sums[p]}  {p}\")\n\"\"\")\n\nmd(r\"\"\"\n## Data check\n\nThe project page says: P files hold, per foot area, Start, End, Contact duration, Peak pressure\nand Pressure time integral of each contact; E files hold the raw EMG of TA and GM for one 10 m\nwalk; the Summary sheet holds subject information and the gait parameters. Below, what was\nloaded: files per subject and condition, area labels, value ranges, the EMG sampling rate and\nunits, the Summary sheet's columns and counts, and a check that each E file and the P file of\nthe same name show the same stride period.\n\"\"\")\n\ncode(r\"\"\"\nP = {k: pl.parse_pressure(v) for k, v in raw.items() if k.startswith(\"P_\")}\nE = {k: pl.parse_emg(v) for k, v in raw.items() if k.startswith(\"E_\")}\nS = pl.parse_summary(raw[\"Summary-sheet.txt\"])\n\nnames = pd.DataFrame([pl.parse_name(k) for k in raw if k[:2] in (\"P_\", \"E_\")],\n                     columns=[\"kind\", \"subject\", \"cond\", \"trial\"])\nprint(\"Walks per kind and condition:\")\nprint(names.groupby([\"kind\", \"cond\"]).size().unstack())\nprint(\"Subjects with P files:\", names[names.kind == \"P\"].subject.nunique(),\n      \"| with E files:\", sorted(names[names.kind == \"E\"].subject.unique()))\n\nallp = pd.concat([v.assign(file=k) for k, v in P.items()])\nprint(\"\\nArea labels as deposited:\", allp.groupby(\"label\").file.nunique().to_dict())\nprint(\"Contacts per walk (total surface):\",\n      allp[allp.region == \"total\"].groupby(\"file\").size().describe()[[\"min\", \"50%\", \"max\"]].to_dict())\nprint(\"\\nRanges of the P columns (s, s, s, kPa, kPa s):\")\nprint(allp.groupby(\"region\")[[\"start\", \"end\", \"dur\", \"pp\", \"pti\"]].agg([\"min\", \"max\"]).round(2))\ndur_err = (allp.end - allp.start - allp.dur).abs().max()\nprint(\"max |End - Start - Contact duration| =\", round(dur_err, 4), \"s\")\nprint(\"Start and End on a 0.02 s grid (50 Hz):\",\n      bool(np.allclose(np.round(allp[[\"start\", \"end\"]].to_numpy() * 50), allp[[\"start\", \"end\"]].to_numpy() * 50)))\n\ndt = pd.Series({k: np.diff(v.iloc[:, 0].to_numpy()).mean() for k, v in E.items()})\nprint(\"\\nEMG columns:\", list(next(iter(E.values())).columns))\nprint(\"EMG sample interval (s): min\", dt.min().round(6), \"max\", dt.max().round(6))\nprint(\"EMG walk length (s):\", pd.Series({k: v.iloc[-1, 0] for k, v in E.items()}).agg([\"min\", \"max\"]).round(2).to_dict())\nprint(\"EMG value range (units not stated; read as mV):\",\n      round(min(v.iloc[:, 1:].min().min() for v in E.values()), 3),\n      round(max(v.iloc[:, 1:].max().max() for v in E.values()), 3))\n\nprint(\"\\nSummary sheet:\", S.shape[0], \"subjects\")\nprint(S.drop(columns=[\"Subject ID\"]).describe().T[[\"count\", \"mean\", \"std\", \"min\", \"max\"]].round(3))\nprint(\"Gender values:\", S.Gender.unique().tolist())\nprint(\"Age, height, weight from\", S.Age.notna().sum(), \"subjects: age\",\n      round(S.Age.mean(), 1), \"±\", round(S.Age.std(), 1), \"(paper 24.4 ± 5.7, 20 subjects)\")\n\nper = []\nfor k, e in sorted(E.items()):\n    p = P[k.replace(\"E_\", \"P_\")]\n    tot = p[p.region == \"total\"].sort_values(\"start\")\n    per.append((k, pl.emg_period(e), np.diff(tot.start).mean()))\nper = pd.DataFrame(per, columns=[\"file\", \"emg_period\", \"p_stride\"])\nper[\"diff\"] = per.emg_period - per.p_stride\nprint(\"\\nStride period from the GM envelope against the P file's mean stride (s), 72 walks:\")\nprint(per[\"diff\"].describe().round(3).to_dict())\nprint(\"Walks where they differ by more than 0.1 s:\", (per[\"diff\"].abs() > 0.1).sum())\nshuffled = per.p_stride.to_numpy()[np.r_[1:len(per), 0]]\nprint(\"Same check with P strides of the next walk in the list: median |diff| =\",\n      round(np.median(np.abs(per.emg_period - shuffled)), 3), \"against\",\n      round(np.median(np.abs(per[\"diff\"])), 3))\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\nThe stride periods agree walk by walk, so each E file is consistent with being the same walk as\nthe P file of the same name (a check that supports the pairing but cannot prove it). The P\nStart and End fall on the 50 Hz grid of the F-scan, and End minus Start equals the Contact\nduration. The P files hold one foot: successive contacts are a full stride apart (about 1.1 s).\nWhich foot is not stated; the EMG is from the right leg (Methods, Electromyography), and the\nanalysis takes the P files as the right foot (claims header O1, reading a; reading b, both feet\naveraged, cannot be run as the second foot is not deposited).\n\n## Problems found in the data\n\"\"\")\n\ncode(r\"\"\"\n# Subject 007's four post-ES walks and subject 009's four pre-ES walks are the same data.\nfor a, b in [(f\"P_007_post{i}.txt\", f\"P_009_pre{i}.txt\") for i in range(1, 5)]:\n    same = {r: np.allclose(P[a].loc[P[a].region == r, [\"start\", \"end\", \"pp\", \"pti\"]].to_numpy(),\n                           P[b].loc[P[b].region == r, [\"start\", \"end\", \"pp\", \"pti\"]].to_numpy())\n            for r in pl.REGIONS}\n    print(a, b, \"identical bytes:\", sums[a] == sums[b], \"| identical tables:\", same)\n\"\"\", tags=[\"finding-duplicate-subjects\"])\n\ncode(r\"\"\"\n# Other pairs of walks that share an area table exactly (start, end, PP and PTI of every contact).\nident = pl.identical_tables(P)\nprint(ident[~(ident.file_a.str.startswith(\"P_007\") & ident.file_b.str.startswith(\"P_009\"))].to_string(index=False))\n\"\"\", tags=[\"finding-duplicate-walks\"])\n\ncode(r\"\"\"\n# The total plantar surface is the union of the three areas, so each total contact's peak pressure\n# should be the peak of one of the area contacts it overlaps. Fraction of total contacts where it is:\nfrac, drop = pl.file_problems(P)\nprint(frac.pp_match.describe().round(3).to_dict())\nprint(frac[frac.pp_match < pl.PP_MATCH_MIN].round(2).to_string())\np = P[\"P_006_post3.txt\"]\nprint(\"\\nExample, P_006_post3.txt, first three contacts:\")\nprint(p[p.k < 3].sort_values([\"k\", \"region\"])[[\"region\", \"k\", \"start\", \"end\", \"pp\", \"pti\"]].to_string(index=False))\n\"\"\", tags=[\"finding-inconsistent-tables\"])\n\ncode(r\"\"\"\n# EMG: 9 of 20 subjects, two channels only (no heel-strike / foot-switch channel), and no\n# maximum isometric contraction recordings among the files.\nprint(\"Subjects with EMG:\", sorted({pl.parse_name(k)[1] for k in E}))\nprint(\"Subjects without:\", sorted({pl.parse_name(k)[1] for k in P} - {pl.parse_name(k)[1] for k in E}))\nprint(\"Columns of every E file:\", {tuple(v.columns) for v in E.values()})\nprint(\"Files that are not P_, E_ or the Summary sheet:\",\n      [k for k in sums if not k.startswith((\"P_\", \"E_\", \"Summary-sheet\"))])\n\"\"\", tags=[\"finding-emg-missing\"])\n\ncode(r\"\"\"\n# Do the EMG and P files share a clock? Mean GM RMS inside the P file's contacts (stance),\n# relative to the walk's mean, with the contacts shifted by a lag. On a shared clock the GM,\n# a stance-phase muscle, should be highest near lag 0.\nrows = []\nfor k, e in sorted(E.items()):\n    scan = pl.stance_lag_scan(e, P[k.replace(\"E_\", \"P_\")])\n    at0 = scan.iloc[(scan.lag.abs()).argmin()]\n    best = scan.iloc[scan.gm_ratio.argmax()]\n    rows.append((k, at0.gm_ratio, best.lag, best.gm_ratio))\nlag = pd.DataFrame(rows, columns=[\"file\", \"gm_ratio_lag0\", \"best_lag_s\", \"gm_ratio_best\"])\nprint(lag.describe().round(2).to_string())\nprint(\"Walks whose best lag is within 0.1 s of 0:\", (lag.best_lag_s.abs() <= 0.1).sum(), \"of\", len(lag))\nprint(lag.groupby(lag.file.str[2:5]).best_lag_s.agg([\"min\", \"max\"]).round(2).to_string())\n\"\"\", tags=[\"finding-emg-clock\"])\n\ncode(r\"\"\"\n# Samples at the channels' extreme values (amplifier saturation), per subject.\nsat = []\nfor k, e in sorted(E.items()):\n    for col in e.columns[1:]:\n        x = e[col].to_numpy()\n        sat.append((pl.parse_name(k)[1], col, np.mean(np.abs(x) >= 3.3)))\nsat = pd.DataFrame(sat, columns=[\"subject\", \"channel\", \"frac_at_or_above_3.3\"])\nprint(sat.groupby([\"subject\", \"channel\"])[\"frac_at_or_above_3.3\"].max().unstack().round(4))\n\"\"\", tags=[\"finding-emg-clipping\"])\n\ncode(r\"\"\"\n# Summary sheet: missing values, and spellings in the files.\nprint(S.set_index(\"subject\")[[\"Age\", \"Height (m)\", \"Weight (kg)\"] + [c for c in S.columns if \"DFROM\" in c]]\n      .isna().sum().to_string())\nprint(\"Subjects without ROM:\", S.loc[S[[c for c in S.columns if \"DFROM\" in c]].isna().any(axis=1), \"subject\"].tolist())\nprint(\"Subjects without age:\", S.loc[S.Age.isna(), \"subject\"].tolist())\nprint(\"Gender values:\", S.Gender.unique().tolist())\nprint(\"Area labels:\", sorted(allp.label.unique()))\nprint(\"EMG column names:\", list(next(iter(E.values())).columns))\n\"\"\", tags=[\"finding-labels\"])\n\nmd(r\"\"\"\nThe cleaned reading used for every pressure and duration claim counts each recording once: it\ndrops the walks listed below (the 007 and 009 copies, whose owner the data cannot tell; the\npairs with an identical area table; and the files whose total and area tables disagree). As\nsubject 016 then has no pre-ES walk and 007 and 009 each lose one condition, the cleaned\nreading has 17 subjects. The reading as deposited (all 160 walks, 20 subjects) is shown beside it\nfor every claim.\n\"\"\")\n\ncode(r\"\"\"\nprint(len(drop), \"walks dropped:\", sorted(drop))\nEXPECTED = {}\ntrials, subj = {}, {}\nfor clean in [\"cleaned\", \"deposited\"]:\n    for reading in pl.CYCLE_READINGS:\n        tm = pl.trial_means(P, reading, drop if clean == \"cleaned\" else set())\n        trials[clean, reading] = tm\n        subj[clean, reading] = pl.subject_means(tm)\nfor key, sm in subj.items():\n    print(key, \"subjects paired:\", len(sm), \"| walks per subject pre/post:\",\n          trials[key].groupby([\"subject\", \"cond\"]).size().unstack().agg([\"min\", \"max\"]).to_dict())\n\n\ndef table(measure, expected=None, readings=None):\n    rows = []\n    for (clean, reading), sm in subj.items():\n        if readings and reading not in readings:\n            continue\n        r = pl.paired(sm[(measure, \"pre\")], sm[(measure, \"post\")])\n        row = {\"data\": clean, \"cycles\": reading, \"n\": r[\"n\"],\n               \"pre\": f\"{r['pre_mean']:.2f} ± {r['pre_sd']:.2f}\", \"post\": f\"{r['post_mean']:.2f} ± {r['post_sd']:.2f}\",\n               \"diff\": round(r[\"mean_diff\"], 3), \"t_p\": r[\"t_p\"], \"wilcoxon_p\": r[\"wilcoxon_p\"],\n               \"shapiro_p\": r[\"shapiro_p\"]}\n        if expected:\n            row[\"pre_in_tol\"] = abs(r[\"pre_mean\"] - expected[0][0]) <= expected[0][1]\n            row[\"post_in_tol\"] = abs(r[\"post_mean\"] - expected[1][0]) <= expected[1][1]\n        rows.append(row)\n    out = pd.DataFrame(rows)\n    for c in [\"t_p\", \"wilcoxon_p\", \"shapiro_p\"]:\n        out[c] = out[c].map(lambda v: f\"{v:.2g}\")\n    return out\n\n\ndef per_subject(measure, clean=\"cleaned\", reading=\"complete\"):\n    sm = subj[clean, reading]\n    d = pd.DataFrame({\"pre\": sm[(measure, \"pre\")], \"post\": sm[(measure, \"post\")]})\n    d[\"post_minus_pre\"] = d.post - d.pre\n    print(f\"Per subject ({clean}, {reading}):\", (d.post_minus_pre < 0).sum(), \"of\", d.post_minus_pre.notna().sum(),\n          \"decrease; range of post - pre\", round(d.post_minus_pre.min(), 3), \"to\", round(d.post_minus_pre.max(), 3))\n    print(d.round(3).T.to_string())\n\"\"\")\n\nmd(r\"\"\"\n## fig1-pp-forefoot-decrease\n\n> Peak plantar pressure under the forefoot decreased after ES, from 357.5 ± 95.1 kPa to 336.9 ±\n> 93.9 kPa (P < 0.05).\n\nPer subject, the forefoot PP of each walk under the readings of O2 (one middle contact; all\ncontacts but the first and last; every contact as a variant), averaged over the walks\n(Methods, Plantar pressure measurement: \"Each data set was calculated per one gait cycle, and\nthe average of four trials was taken\"). The areas and PP are the authors' own (O3, O4). Paired\nt-test, with Wilcoxon and the Shapiro-Wilk test of the differences as variants (O5).\n\"\"\")\n\ncode(r\"\"\"\nprint(table(\"fore_pp\", [(357.5, 35.75), (336.9, 33.69)]).to_string(index=False))\nper_subject(\"fore_pp\")\n\"\"\", tags=[\"claim:fig1-pp-forefoot-decrease\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Under the cleaned data and both readings of O2 the forefoot PP is lower\nafter ES (paired t-test P = 0.0032 for the middle contact, 0.0009 for the complete contacts),\nand both means are within tolerance under the complete-contact reading (376.4 and 349.9 kPa);\nthe middle-contact reading also puts both within tolerance (385.7 and 345.1). As deposited the\nresult is the same (361.5 to 335.3 kPa, P = 0.0001).\n\"\"\")\n\nmd(r\"\"\"\n## fig1-pp-rearfoot-decrease\n\n> Peak plantar pressure under the rear foot decreased after ES, from 286.3 ± 97.2 kPa to 249.3 ±\n> 86.2 kPa (P < 0.05).\n\nAs for the forefoot.\n\"\"\")\n\ncode(r\"\"\"\nprint(table(\"rear_pp\", [(286.3, 28.63), (249.3, 24.93)]).to_string(index=False))\nper_subject(\"rear_pp\")\n\"\"\", tags=[\"claim:fig1-pp-rearfoot-decrease\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Rear foot PP falls after ES under every reading and both versions of\nthe data (t-test P from 0.0001 to 0.008), with both means within tolerance in every row.\n\"\"\")\n\nmd(r\"\"\"\n## fig1-pp-total-decrease\n\n> Peak plantar pressure over the total plantar surface decreased after ES, from 379.5 ± 99.6 kPa\n> to 349.5 ± 93.9 kPa (P < 0.05).\n\"\"\")\n\ncode(r\"\"\"\nprint(table(\"total_pp\", [(379.5, 37.95), (349.5, 34.95)]).to_string(index=False))\nper_subject(\"total_pp\")\n\"\"\", tags=[\"claim:fig1-pp-total-decrease\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Total-surface PP falls after ES in every row (t-test P at most 0.0003);\nunder the cleaned complete-contact reading the means are 397.2 and 363.4 kPa, both within\ntolerance.\n\"\"\")\n\nmd(r\"\"\"\n## fig2-pti-forefoot-decrease\n\n> The pressure time integral under the forefoot decreased after ES, from 31.7 ± 8.1 kPa·s to\n> 29.7 ± 8.1 kPa·s (P < 0.05).\n\"\"\")\n\ncode(r\"\"\"\nprint(table(\"fore_pti\", [(31.7, 3.17), (29.7, 2.97)]).to_string(index=False))\nper_subject(\"fore_pti\")\n\"\"\", tags=[\"claim:fig2-pti-forefoot-decrease\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Forefoot PTI falls after ES in every row (t-test P at most 0.021), with\nboth means within tolerance in every row (cleaned, complete contacts: 32.6 and 30.5 kPa·s).\n\"\"\")\n\nmd(r\"\"\"\n## fig2-pti-rearfoot-decrease\n\n> The pressure time integral under the rear foot decreased after ES, from 31.0 ± 4.2 kPa·s to\n> 28.3 ± 8.1 kPa·s (P < 0.05).\n\"\"\")\n\ncode(r\"\"\"\nprint(table(\"rear_pti\", [(31.0, 3.1), (28.3, 2.83)]).to_string(index=False))\nper_subject(\"rear_pti\")\n\"\"\", tags=[\"claim:fig2-pti-rearfoot-decrease\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Rear foot PTI falls after ES in every row (t-test P at most 0.0093),\nwith both means within tolerance in every row (cleaned, complete contacts: 30.0 and 27.6 kPa·s).\n\"\"\")\n\nmd(r\"\"\"\n## fig2-pti-total-decrease\n\n> The pressure time integral over the total plantar surface decreased after ES, from 48.4 ± 13.3\n> kPa·s to 46.6 ± 12.2 kPa·s (P < 0.05).\n\"\"\")\n\ncode(r\"\"\"\nprint(table(\"total_pti\", [(48.4, 4.84), (46.6, 4.66)]).to_string(index=False))\nper_subject(\"total_pti\")\n\"\"\", tags=[\"claim:fig2-pti-total-decrease\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Total-surface PTI falls after ES in every row (t-test P at most 0.019),\nwith both means within tolerance in every row (cleaned, complete contacts: 49.1 and 46.7 kPa·s).\n\"\"\")\n\nmd(r\"\"\"\n## fig12-midfoot-unchanged\n\n> PP and PTI under the midfoot did not change after ES (PP 76.4 ± 28.1 to 72.9 ± 25.3 kPa; PTI\n> 11.5 ± 4.2 to 11.3 ± 4.2 kPa·s).\n\nA claim of absence, on the paired t-test at P < 0.05. A walk's middle contact sometimes has no\nmidfoot contact; such walks give no midfoot value under that reading (counts below).\n\"\"\")\n\ncode(r\"\"\"\nprint(\"PP\"); print(table(\"mid_pp\", [(76.4, 7.64), (72.9, 7.29)]).to_string(index=False))\nprint(\"PTI\"); print(table(\"mid_pti\", [(11.5, 1.15), (11.3, 1.13)]).to_string(index=False))\nfor key, tm in trials.items():\n    print(key, \"walks without a midfoot value:\", int(tm.mid_pp.isna().sum()), \"of\", len(tm))\nper_subject(\"mid_pp\")\n\"\"\", tags=[\"claim:fig12-midfoot-unchanged\"])\n\nmd(r\"\"\"\n**Result: reproduced.** No row shows a midfoot change at P < 0.05 by the paired t-test (smallest\nP 0.060 for PP and 0.081 for PTI, both with every contact as deposited). Under the cleaned\ncomplete-contact reading PP goes from 77.5 to 73.2 kPa (P = 0.35) and PTI from 11.19 to 10.85\nkPa·s (P = 0.52), all four within tolerance.\n\"\"\")\n\nmd(r\"\"\"\n## table1-rom-unchanged\n\n> Ankle dorsiflexion range of motion did not change after ES, with the knee extended (21.8 ± 4.6\n> to 21.9 ± 4.5°, P = 0.49) or at 90° flexion (32.2 ± 6.3 to 32.2 ± 6.2°, P = 0.68).\n\nThe goniometer values are in the Summary sheet, for 17 of the 20 subjects.\n\"\"\")\n\ncode(r\"\"\"\nrom = [c for c in S.columns if \"DFROM\" in c]\nexp = {0: [(21.8, 2.18), (21.9, 2.19)], 2: [(32.2, 3.22), (32.2, 3.22)]}\nfor i in (0, 2):\n    r = pl.paired(S[rom[i]], S[rom[i + 1]])\n    (e0, t0_), (e1, t1_) = exp[i]\n    print(rom[i].split(\" before\")[0], \"| n\", r[\"n\"], f\"| pre {r['pre_mean']:.2f} ± {r['pre_sd']:.2f}\",\n          f\"post {r['post_mean']:.2f} ± {r['post_sd']:.2f} | t-test P {r['t_p']:.3f} Wilcoxon P {r['wilcoxon_p']:.3f}\",\n          f\"Shapiro P {r['shapiro_p']:.3f} | in tolerance {abs(r['pre_mean'] - e0) <= t0_} {abs(r['post_mean'] - e1) <= t1_}\")\nd = S[rom].copy(); d.index = S.subject\nprint((d[rom[1]] - d[rom[0]]).round(2).to_dict())\n\"\"\", tags=[\"claim:table1-rom-unchanged\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Neither range of motion differs (t-test P = 0.61 with the knee extended,\n0.79 at 90°); the means, 21.80 to 21.86° and 32.22 to 32.18°, are those of Table 1 to the\nprinted digit. The P-values are not the paper's (0.49 and 0.68), and the values exist for 17\nsubjects.\n\"\"\")\n\nmd(r\"\"\"\n## table2-gait-parameters-unchanged\n\n> Walking speed, number of steps, stride length, stance time and swing time did not change after\n> ES (Table 2).\n\nThe five parameters are in the Summary sheet per subject, before and after ES, so the readings of\nO10 are not needed: the values are the authors' own.\n\"\"\")\n\ncode(r\"\"\"\nexp2 = [(1.42, 0.142, 1.42, 0.142), (13.6, 1.36, 13.6, 1.36), (1.49, 0.149, 1.48, 0.148),\n        (0.59, 0.059, 0.59, 0.059), (0.47, 0.047, 0.48, 0.048)]\npaper_p = [0.91, 0.99, 0.67, 0.21, 0.07]\ngait = [c for c in S.columns if \"before ES\" in c and \"DFROM\" not in c]\nfor c, e, pp in zip(gait, exp2, paper_p):\n    after = S.columns[list(S.columns).index(c) + 1]\n    r = pl.paired(S[c], S[after])\n    print(f\"{c.replace(' before ES', ''):28s} n {r['n']} pre {r['pre_mean']:.3f} ± {r['pre_sd']:.3f}\",\n          f\"post {r['post_mean']:.3f} ± {r['post_sd']:.3f} | t P {r['t_p']:.3f} (paper {pp}) Wilcoxon P {r['wilcoxon_p']:.3f}\",\n          f\"| in tolerance {abs(r['pre_mean'] - e[0]) <= e[1]} {abs(r['post_mean'] - e[2]) <= e[3]}\")\n\"\"\", tags=[\"claim:table2-gait-parameters-unchanged\"])\n\nmd(r\"\"\"\n**Result: reproduced.** None of the five parameters differs at P < 0.05 (smallest P 0.070, swing\ntime), and all ten means are within tolerance. Four of the five P-values equal the paper's to\ntwo digits; the number of steps gives P = 0.675 where Table 2 prints 0.99.\n\"\"\")\n\nmd(r\"\"\"\n## fig3-hsff-up-ff-down\n\n> After ES the HS-FF duration increased and the FF duration decreased.\n\nFrom the Methods (Gait parameters): HS is the start of the rear foot contact, FF runs from the\nstart of the forefoot contact to the end of the rear foot contact, TO is the end of the forefoot\ncontact. Durations in seconds and as a percentage of the stance of the same contact (O9), per\nwalk under the readings of O2, averaged over the walks. Readings of the test: paired t-test and\nWilcoxon.\n\"\"\")\n\ncode(r\"\"\"\nfor m in [\"hs_ff\", \"ff\", \"hs_ff_pct\", \"ff_pct\"]:\n    print(m); print(table(m).to_string(index=False))\nper_subject(\"hs_ff\"); per_subject(\"ff\")\nfor key, tm in trials.items():\n    print(key, \"walks with no paired rear and forefoot contact:\", int(tm.hs_ff.isna().sum()))\n\"\"\", tags=[\"claim:fig3-hsff-up-ff-down\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Under the cleaned complete-contact reading HS-FF lengthens from 0.161\nto 0.176 s (t-test P = 0.0078) and FF shortens from 0.143 to 0.117 s (P = 0.0002), and both hold\nas a percentage of stance. Under the middle-contact reading FF shortens (P = 0.0023) but HS-FF\ndoes not change significantly (P = 0.54), so the claim holds under one reading of O2, as the\ncriterion asks, and in part under the other.\n\"\"\")\n\nmd(r\"\"\"\n## fig3-forefoot-contact-decrease\n\n> The forefoot contact duration (FF + FF-TO) decreased after ES.\n\"\"\")\n\ncode(r\"\"\"\nfor m in [\"fore_contact\", \"fore_contact_pct\"]:\n    print(m); print(table(m).to_string(index=False))\nper_subject(\"fore_contact\")\n\"\"\", tags=[\"claim:fig3-forefoot-contact-decrease\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Under the cleaned complete-contact reading the forefoot contact shortens\nfrom 0.423 to 0.400 s (t-test P = 0.0003). Under the middle-contact reading it shortens by the\nWilcoxon test (P = 0.047) but not by the t-test (P = 0.12).\n\"\"\")\n\nmd(r\"\"\"\n## fig3-rearfoot-contact-decrease\n\n> The contact duration under the rear foot (HS-FF + FF) decreased after ES, as under the\n> forefoot.\n\"\"\")\n\ncode(r\"\"\"\nfor m in [\"rear_contact\", \"rear_contact_pct\"]:\n    print(m); print(table(m).to_string(index=False))\nper_subject(\"rear_contact\")\n\"\"\", tags=[\"claim:fig3-rearfoot-contact-decrease\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Under the cleaned data the rear foot contact shortens under both readings\nof O2 (0.305 to 0.292 s, t-test P = 0.014, complete contacts; 0.298 to 0.282 s, P = 0.047, middle\ncontact). The result depends on the cleaning: as deposited it is not significant by the t-test\nunder any reading (P 0.15 to 0.44), and is by the Wilcoxon test only with every contact\n(P = 0.019).\n\"\"\")\n\nmd(r\"\"\"\n## EMG claims (blocked)\n\nmuscle-activation-sequence, table3-gm-onset-delayed, table3-gm-peak-delayed, table3-gm-unchanged\nand table3-ta-unchanged all measure EMG timing as a percentage of stance from heel strike, which\nthe paper takes from a heel load switch synchronised with the F-scan (Methods,\nElectromyography). No switch signal is deposited, and the EMG and pressure files do not share a\ntime zero (cell `finding-emg-clock`: the lag at which the GM envelope is highest inside the\npressure contacts varies from walk to walk and is rarely near 0). The %IEMG of Table 3 also needs\nthe maximum isometric contraction recordings, which are not deposited, and the EMG covers 9 of\nthe 20 subjects. Fitting the lag from the GM envelope itself would set the GM timing that the\nclaims test, so it is not done.\n\"\"\")\n\nmd(r\"\"\"\n## Summary\n\n| Claim | Outcome |\n|---|---|\n| fig1-pp-forefoot-decrease | reproduced |\n| fig1-pp-rearfoot-decrease | reproduced |\n| fig1-pp-total-decrease | reproduced |\n| fig2-pti-forefoot-decrease | reproduced |\n| fig2-pti-rearfoot-decrease | reproduced |\n| fig2-pti-total-decrease | reproduced |\n| fig12-midfoot-unchanged | reproduced |\n| table1-rom-unchanged | reproduced |\n| table2-gait-parameters-unchanged | reproduced |\n| fig3-hsff-up-ff-down | reproduced |\n| fig3-forefoot-contact-decrease | reproduced |\n| fig3-rearfoot-contact-decrease | reproduced |\n| muscle-activation-sequence | blocked, data missing |\n| table3-gm-onset-delayed | blocked, data missing |\n| table3-gm-peak-delayed | blocked, data missing |\n| table3-gm-unchanged | blocked, data missing |\n| table3-ta-unchanged | blocked, data missing |\n\nHow the analysis differs from the paper's. The P files hold the authors' per-contact PP, PTI and\ncontact times, so region boundaries and PTI are theirs; which contacts of a walk the paper used\nis not stated, and two readings are run. Only one foot is deposited, taken as the right. The main\nanalysis drops 21 walks that are duplicated or internally inconsistent (17 subjects); the data as\ndeposited (20 subjects) give the same outcomes, except that the rear foot contact decrease is not\nsignificant by the t-test as deposited. Table 1 and Table 2 are tested on the Summary sheet's\nper-subject values; Table 1 has 17 subjects there.\n\nWhat was found about the dataset. Subject 007's four post-ES walks are the same files as subject\n009's four pre-ES walks; three further pairs of walks share their rear foot, midfoot and total\ntables (one pair is a pre-ES and a post-ES walk of subject 019), and two subjects' walks share a\nforefoot table; in ten walks the total-surface peak pressures match no area's peak. The EMG is\ndeposited for 9 of 20 subjects, without the heel strike signal or the maximum contraction\nrecordings, and its time zero is not the pressure files' zero, so no EMG claim can be tested.\nSeveral EMG walks saturate near 3.34. The Summary sheet lacks age, height and weight for two\nsubjects and ROM for three, and labels the gender \"mail\".\n\"\"\")\n\nmd(f\"\"\"\nRuntime check.\n\"\"\")\ncode(r\"\"\"\nprint(f\"Notebook ran in {time.time() - t0:.0f} s\")\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, \"entries/moriguchi-2018/reproduce_moriguchi_2018.ipynb\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/x/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/x && python3 - <<'EOF'
s=open('build_nb.py').read()
s=s.replace('''md(f"""
Runtime check.
""")
code(r"""
print(f"Notebook ran in {time.time() - t0:.0f} s")
""")
''','')
s=s.replace('''md(r"""
## Summary
''','''code(r"""
print(f"Analysis ran in {time.time() - t0:.0f} s")
""")

md(r"""
## Summary
''')
open('build_nb.py','w').write(s)
EOF
$TMPDIR/ev/bin/pip list 2>/dev/null | grep -i nbformat || uv pip install -q --python $TMPDIR/ev/bin/python nbformat nbconvert ipykernel; $TMPDIR/ev/bin/python build_nb.py && cd entries/moriguchi-2018 && time $TMPDIR/ev/bin/jupyter nbconvert --to notebook --execute reproduce_moriguchi_2018.ipynb --output $TMPDIR/x/out.ipynb 2>&1 | tail -5
```

```
[32m-> [39m[32m1541[39m     a = [30;43mop[39;49m[30;43m([39;49m[30;43ma[39;49m[30;43m[[39;49m[30;43mslice1[39;49m[30;43m][39;49m[30;43m,[39;49m[30;43m [39;49m[30;43ma[39;49m[30;43m[[39;49m[30;43mslice2[39;49m[30;43m][39;49m[30;43m)[39;49m
[32m   1543[39m [38;5;28;01mreturn[39;00m a

[31mTypeError[39m: unsupported operand type(s) for -: 'str' and 'str'


real	0m27.925s
user	0m4.685s
sys	0m0.642s
```

**Agent calls Bash**

```bash
cd $TMPDIR/x && $TMPDIR/ev/bin/python -c "
import sys; sys.path.insert(0,'entries/moriguchi-2018')
import plantar as pl
h,s=pl.checksums(); raw=pl.read_checked([p for p in s if p.startswith('E_')],s)
for k,v in raw.items():
    e=pl.parse_emg(v)
    if any(e[c].dtype==object or str(e[c].dtype).startswith('str') for c in e.columns): print(k,e.dtypes.to_dict(), e[e.iloc[:,0].astype(str).str.contains('[^0-9.eE-]',regex=True)].head())
"
```

```
E_006_pre4.txt {'Time': <StringDtype(storage='python', na_value=nan)>, 'Tibialis antelior': dtype('float64'), 'Gastrocnemius medialis': dtype('float64')}      Time  Tibialis antelior  Gastrocnemius medialis
4397    ]             -0.291                   0.008
E_005_post1.txt {'Time': <StringDtype(storage='python', na_value=nan)>, 'Tibialis antelior': dtype('float64'), 'Gastrocnemius medialis': dtype('float64')}      Time  Tibialis antelior  Gastrocnemius medialis
5441    ]             -0.265                   0.002
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/moriguchi-2018 && python3 - <<'EOF'
p='plantar.py'; s=open(p).read()
s=s.replace('''def parse_emg(data: bytes) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(data), sep="\\t", encoding="latin1")''','''def parse_emg(data: bytes) -> pd.DataFrame:
    """One E file. A few Time cells hold "]" in place of a number; they are read as NaN (the
    samples are 1 ms apart, so the analysis uses the row index where it needs time)."""
    e = pd.read_csv(io.BytesIO(data), sep="\\t", encoding="latin1")
    e[e.columns[0]] = pd.to_numeric(e[e.columns[0]], errors="coerce")
    return e''')
s=s.replace('''    t = emg.iloc[:, 0].to_numpy()
    ta =''','''    t = np.arange(len(emg)) / 1000.0
    ta =''')
open(p,'w').write(s)
EOF
grep -n "def parse_emg" -A6 plantar.py; cd $TMPDIR/x && python3 - <<'EOF'
s=open('build_nb.py').read()
s=s.replace('''dt = pd.Series({k: np.diff(v.iloc[:, 0].to_numpy()).mean() for k, v in E.items()})''','''dt = pd.Series({k: np.nanmedian(np.diff(v.iloc[:, 0].to_numpy())) for k, v in E.items()})
t_end = pd.Series({k: (v.iloc[:, 0].iloc[-1] - v.iloc[:, 0].iloc[0]) / (len(v) - 1) for k, v in E.items()})
print("EMG time step from first and last sample: min", t_end.min().round(6), "max", t_end.max().round(6))''')
s=s.replace('''print("EMG column names:", list(next(iter(E.values())).columns))''','''print("EMG column names:", list(next(iter(E.values())).columns))
bad_time = {k: v.index[v.iloc[:, 0].isna()].tolist() for k, v in E.items() if v.iloc[:, 0].isna().any()}
print("E files with a non-numeric Time cell (row numbers):", bad_time)
for k, rows in bad_time.items():
    print(k, raw[k].decode("latin1").splitlines()[rows[0] + 1][:40].encode())''')
open('build_nb.py','w').write(s)
EOF
$TMPDIR/ev/bin/python build_nb.py && cd entries/moriguchi-2018 && time $TMPDIR/ev/bin/jupyter nbconvert --to notebook --execute reproduce_moriguchi_2018.ipynb --output $TMPDIR/x/out.ipynb 2>&1 | tail -5
```

```
126:def parse_emg(data: bytes) -> pd.DataFrame:
127-    """One E file. A few Time cells hold "]" in place of a number; they are read as NaN (the
128-    samples are 1 ms apart, so the analysis uses the row index where it needs time)."""
129-    e = pd.read_csv(io.BytesIO(data), sep="\t", encoding="latin1")
130-    e[e.columns[0]] = pd.to_numeric(e[e.columns[0]], errors="coerce")
131-    return e
132-
[NbConvertApp] Converting notebook reproduce_moriguchi_2018.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 101024 bytes to /tmp/claude-1001/x/out.ipynb

real	1m55.961s
user	1m34.883s
sys	0m0.606s
```

**Agent calls Bash**

```bash
cd $TMPDIR/x && $TMPDIR/ev/bin/python - <<'EOF'
import nbformat
nb=nbformat.read('out.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    if i==1: continue
    txt=''.join(o.get('text','') if o.output_type=='stream' else str(o.get('data',{}).get('text/plain','')) for o in c.outputs)
    print(f'--- cell {i} tags {c.metadata.get("tags")}'); print(txt[:6000])
EOF
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/86d4adb6-63f4-4be4-9d36-ffacb08e34c2/tool-results/b3bfosc1i.txt

Preview (first 2KB):
--- cell 3 tags ['sanity']
Walks per kind and condition:
cond  post  pre
kind           
E       36   36
P       80   80
Subjects with P files: 20 | with E files: ['001', '005', '006', '014', '015', '016', '017', '019', '020']

Area labels as deposited: {'Fore  foot': 1, 'Fore foot': 158, 'Forefoot': 1, 'Mid foot': 160, 'Rear foot': 160, 'Total plantar pressure': 2, 'Total plantar surafce': 4, 'Total plantar surface': 154}
Contacts per walk (total surface): {'min': 6.0, '50%': 7.0, 'max': 9.0}

Ranges of the P columns (s, s, s, kPa, kPa s):
       start          end          dur           pp            pti        
         min    max   min    max   min   max    min     max    min     max
region                                                                    
fore     0.0   9.04  0.18   9.66  0.02  0.66   27.7   829.1   2.10   54.37
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/86d4adb6-63f4-4be4-9d36-ffacb08e34c2/tool-results/b3bfosc1i.txt",
 "offset": 30
}
```

```
30	                                           count     mean    std      min      max
31	Age                                         18.0   24.444  5.772   20.000   44.000
32	Height (m)                                  18.0  174.639  5.257  165.700  184.000
33	Weight (kg)                                 18.0   66.139  4.481   55.100   74.900
34	Walking speed before ES (m/s)               20.0    1.419  0.166    1.077    1.843
35	Walking speed after ES (m/s)                20.0    1.422  0.176    1.090    1.817
36	Number of steps before ES                   20.0   13.560  1.008   11.509   15.824
37	Number of steps afterES                     20.0   13.647  1.237   11.419   16.999
38	Stride length before ES (m)                 20.0    1.486  0.109    1.267    1.738
39	Stride length after ES (m)                  20.0    1.477  0.130    1.177    1.751
40	Time of stance-phase before ES (s)          20.0    0.591  0.044    0.529    0.682
41	Time of stance-phase after ES (s)           20.0    0.586  0.041    0.516    0.674
42	Time of swing-phase before ES (s)           20.0    0.477  0.020    0.436    0.514
43	Time of swing-phase after ES (s)            20.0    0.482  0.022    0.444    0.525
44	DFROM with knee extension before ES()     17.0   21.802  4.565    8.000   27.667
45	DFROM with knee extension after ES()      17.0   21.865  4.478    8.000   27.000
46	DFROM with knee 90flexion before ES()   17.0   32.218  6.308   12.000   42.333
47	DFROM with knee 90flexion after ES()    17.0   32.178  6.234   12.333   42.000
48	Gender values: ['mail']
49	Age, height, weight from 18 subjects: age 24.4 ± 5.8 (paper 24.4 ± 5.7, 20 subjects)
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/x && $TMPDIR/ev/bin/python -c "
import sys; sys.path.insert(0,'entries/moriguchi-2018')
import plantar as pl, numpy as np
h,s=pl.checksums(); raw=pl.read_checked([p for p in s if p.startswith('E_')],s)
for k,v in sorted(raw.items()):
    e=pl.parse_emg(v); t=e.iloc[:,0].to_numpy(); d=np.diff(t)
    st=(t[-1]-t[0])/(len(t)-1)
    if abs(st-0.001)>1e-6 or np.nanmax(np.abs(d-0.001))>1e-6: 
        i=np.where(np.abs(d-0.001)>1e-6)[0]; print(k,len(t),t[0],t[-1],st,i[:10],d[i[:10]])
"
```

```
E_006_pre3.txt 10349 0.001 10.35 0.0010000966370313103 [ 148 8814 8815] [ 2.000e-03 -4.816e+00  4.818e+00]
E_015_post2.txt 17850 0.0 17.849 0.001 [6899 6903] [ 0.901 -0.899]
E_019_post2.txt 12300 0.0 13.199 0.001073176681030978 [ 9371 10106 10199 10976 11099 11875 11999] [ 0.901 -0.899  0.901 -0.899  0.901 -0.899  0.901]
E_019_pre1.txt 14850 0.0 14.849 0.001 [7128 7177] [ 0.901 -0.899]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/x && python3 - <<'EOF'
s=open('build_nb.py').read()
rep=[
('''        row = {"data": clean, "cycles": reading, "n": r["n"],
               "pre": f"{r['pre_mean']:.2f} ± {r['pre_sd']:.2f}", "post": f"{r['post_mean']:.2f} ± {r['post_sd']:.2f}",''',
'''        f = ".3f" if abs(r["pre_mean"]) < 1 else ".2f"
        row = {"data": clean, "cycles": reading, "n": r["n"],
               "pre": f"{r['pre_mean']:{f}} ± {r['pre_sd']:{f}}", "post": f"{r['post_mean']:{f}} ± {r['post_sd']:{f}}",'''),
('''for k, rows in bad_time.items():
    print(k, raw[k].decode("latin1").splitlines()[rows[0] + 1][:40].encode())''',
'''for k, rows in bad_time.items():
    print(k, raw[k].decode("latin1").splitlines()[rows[0] + 1][:40].encode())
for k, v in sorted(E.items()):
    t = v.iloc[:, 0].to_numpy()
    jumps = np.where(np.abs(np.diff(t) - 0.001) > 1e-6)[0]
    if len(jumps):
        print(k, "Time steps other than 1 ms after rows", jumps[:8].tolist(), "steps", np.round(np.diff(t)[jumps[:8]], 3).tolist())'''),
('''As deposited the
result is the same (361.5 to 335.3 kPa, P = 0.0001).''','''As deposited the
result is the same (361.5 to 335.3 kPa, P = 0.00006).'''),
('''(t-test P from 0.0001 to 0.008)''','''(t-test P from 0.0001 to 0.008)'''),
('''(smallest
P 0.060 for PP and 0.081 for PTI, both with every contact as deposited). Under the cleaned
complete-contact reading PP goes from 77.5 to 73.2 kPa (P = 0.35) and PTI from 11.19 to 10.85
kPa·s (P = 0.52), all four within tolerance.''','''(smallest
P 0.06 for PP and 0.08 for PTI, both with every contact of the cleaned data). Under the cleaned
complete-contact reading PP goes from 77.54 to 73.24 kPa (P = 0.35) and PTI from 11.19 to 10.85
kPa·s (P = 0.52), all four within tolerance; under the middle-contact reading the PP means (86.75
and 86.54 kPa) are outside it.'''),
('''and FF shortens from 0.143 to 0.117 s (P = 0.0002)''','''and FF shortens from 0.143 to 0.117 s (P = 0.00016)'''),
('''from 0.423 to 0.400 s (t-test P = 0.0003)''','''from 0.423 to 0.400 s (t-test P = 0.00025)'''),
]
for a,b in rep:
    assert a in s, a[:60]; s=s.replace(a,b)
open('build_nb.py','w').write(s)
EOF
grep -n "0.0001 to 0.008" build_nb.py
```

```
337:the data (t-test P from 0.0001 to 0.008), with both means within tolerance in every row.
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n 640,660p tools/entry.py; cat entries/fouke-2025/requirements.lock.txt | grep -i "^ipykernel\|^nbconvert\|^# \|--python" | head
```

```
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
                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
        if subprocess.run(cmd).returncode != 0:
            print(f"error: could not build the environment ({' '.join(cmd[:3])})", file=sys.stderr)
            return 1

    results, failed = [], False
    for notebook in entry["notebooks"]:
        name = notebook["path"]
        started = time.time()
        r = subprocess.run(
[... 3 more lines not kept]
```

**Agent**

Now the entry files.

**Agent calls Bash**

```bash
cd entries/moriguchi-2018 && cat > requirements.in <<'EOF'
aiohttp
fsspec
numpy
pandas
requests
scipy
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: moriguchi-2018
type: reproduction
title: Plantar pressure and gait after electrical stimulation of the tibialis anterior (Moriguchi et al. 2018)
description: Tests the findings of Moriguchi et al. (2018) on PhysioNet plantar 1.0.0, which holds
  per-contact plantar pressure tables for 20 healthy men walking 10 m four times before and four
  times after 30 minutes of electrical stimulation of the tibialis anterior, the EMG of 9 of them,
  and a summary sheet with the gait parameters and ankle range of motion. It tests the pressure,
  contact duration, range of motion and gait parameter claims; the EMG claims cannot be tested
  without the heel strike signal and the maximum contraction recordings.
license: Apache-2.0
notebooks:
- path: reproduce_moriguchi_2018.ipynb
  title: Reproducing Moriguchi et al. (2018) from PhysioNet plantar 1.0.0
  runtime_minutes: 3
helpers:
- plantar.py
related:
- id: physionet:plantar/1.0.0
  relation: uses_data
- id: doi:10.1371/journal.pone.0195309
  relation: reproduces
EOF
cd ../.. && $TMPDIR/ev/bin/python $TMPDIR/x/build_nb.py && python3 tools/entry.py lock entries/moriguchi-2018 2>&1 | tail -3; cat entries/moriguchi-2018/entry.yaml | tail -3
```

```
wrote moriguchi-2018/requirements.lock.txt (Python 3.13, with hashes)
  relation: uses_data
- id: doi:10.1371/journal.pone.0195309
  relation: reproduces
```

**Agent calls Bash**

```bash
ls attempts | grep -i moriguchi; ls questions | grep -i moriguchi; ls papers/author-notes 2>/dev/null | grep -i moriguchi; date -u
```

```
Mon Nov 30 20:09:45 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "attempts/moriguchi-2018-01.yaml",
 "content": "schema_version: 3\nid: moriguchi-2018-01\ndatasets:\n- archive: physionet\n  id: plantar\n  version: 1.0.0\n  doi: 10.13026/c20q1q\n  relation: primary\npaper: doi:10.1371/journal.pone.0195309\ndate: 2026-11-30\nentry: moriguchi-2018\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/46499065319\noutcomes:\n- claim: fig1-pp-forefoot-decrease\n  outcome: reproduced\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:fig1-pp-forefoot-decrease\n  measured:\n  - 385.71\n  - 345.05\n  notes: Cleaned data (17 subjects), one middle contact per walk (O2 reading a), 385.71 to 345.05\n    kPa, paired t-test P = 0.0032, both means within tolerance. With the contacts other than the\n    first and last (reading b), 376.43 to 349.93 kPa, P = 0.00093. As deposited (20 subjects)\n    361.49 to 335.34 kPa, P = 0.00006, with the complete contacts. Every row decreases with P below\n    0.005 by both tests and has both means within tolerance. 16 of 17 subjects decrease (cleaned,\n    complete contacts).\n  deviations:\n  - The P files hold the authors' own per-contact PP and PTI by area, so the region boundaries\n    (O3) and the PP and PTI definitions (O4) are the authors' and were not recomputed.\n  - The P files hold one foot, not named in the files or on the project page; it is taken as the\n    right, the side of the EMG (Methods, Electromyography). Reading O1 b (both feet) cannot be run.\n  - The main analysis drops 21 walks that are duplicated between files or whose total and area\n    tables disagree (findings 1 to 3), leaving 17 subjects with both conditions; the data as\n    deposited are shown beside it.\n- claim: fig1-pp-rearfoot-decrease\n  outcome: reproduced\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:fig1-pp-rearfoot-decrease\n  measured:\n  - 290.04\n  - 250.75\n  notes: Cleaned data, middle contact, 290.04 to 250.75 kPa, paired t-test P = 0.008; complete\n    contacts 292.83 to 255.47 kPa, P = 0.0036; as deposited 291.33 to 251.04 kPa, P = 0.00044.\n    Every row has both means within tolerance. 17 of 17 subjects decrease (cleaned, complete\n    contacts).\n  deviations:\n  - As for fig1-pp-forefoot-decrease (authors' areas and PP, one foot taken as the right, 21 walks\n    dropped in the main analysis).\n- claim: fig1-pp-total-decrease\n  outcome: reproduced\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:fig1-pp-total-decrease\n  measured:\n  - 406.29\n  - 352.49\n  notes: Cleaned data, middle contact, 406.29 to 352.49 kPa, paired t-test P = 0.00021; complete\n    contacts 397.22 to 363.44 kPa, P = 0.00028; as deposited 384.55 to 351.67 kPa, P = 0.000009.\n    Every row has both means within tolerance, and 17 of 17 subjects decrease.\n  deviations:\n  - As for fig1-pp-forefoot-decrease.\n- claim: fig2-pti-forefoot-decrease\n  outcome: reproduced\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:fig2-pti-forefoot-decrease\n  measured:\n  - 32.69\n  - 30.87\n  notes: Cleaned data, middle contact, 32.69 to 30.87 kPa·s, paired t-test P = 0.0025; complete\n    contacts 32.63 to 30.54, P = 0.000029; as deposited 32.61 to 29.74, P = 0.0024. Every row has\n    both means within tolerance; 16 of 17 subjects decrease.\n  deviations:\n  - As for fig1-pp-forefoot-decrease; PTI is the authors' own value per contact.\n- claim: fig2-pti-rearfoot-decrease\n  outcome: reproduced\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:fig2-pti-rearfoot-decrease\n  measured:\n  - 29.36\n  - 26.6\n  notes: Cleaned data, middle contact, 29.36 to 26.60 kPa·s, paired t-test P = 0.0093; complete\n    contacts 29.99 to 27.60, P = 0.000017; as deposited 30.69 to 27.81, P = 0.000073. Every row\n    has both means within tolerance; 14 of 17 subjects decrease.\n  deviations:\n  - As for fig2-pti-forefoot-decrease.\n- claim: fig2-pti-total-decrease\n  outcome: reproduced\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:fig2-pti-total-decrease\n  measured:\n  - 49.08\n  - 46.35\n  notes: Cleaned data, middle contact, 49.08 to 46.35 kPa·s, paired t-test P = 0.019; complete\n    contacts 49.10 to 46.68, P = 0.0029; as deposited 49.35 to 46.26, P = 0.0019. Every row has\n    both means within tolerance; 15 of 17 subjects decrease.\n  deviations:\n  - As for fig2-pti-forefoot-decrease.\n- claim: fig12-midfoot-unchanged\n  outcome: reproduced\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:fig12-midfoot-unchanged\n  measured:\n  - 86.75\n  - 86.54\n  - 12.3\n  - 12.46\n  notes: No reading finds a midfoot change by the paired t-test at P < 0.05. Middle contact\n    (cleaned) PP 86.75 to 86.54 kPa, P = 0.98, PTI 12.30 to 12.46 kPa·s, P = 0.87, with 15\n    subjects as some middle contacts have no midfoot contact; the PP means are outside tolerance\n    under this reading. Complete contacts (cleaned) PP 77.54 to 73.24 kPa, P = 0.35, PTI 11.19 to\n    10.85, P = 0.52, all four means within tolerance. The smallest P over all rows is 0.06 (PP)\n    and 0.08 (PTI), with every contact of the cleaned data.\n  deviations:\n  - As for fig1-pp-forefoot-decrease.\n- claim: table1-rom-unchanged\n  outcome: reproduced\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:table1-rom-unchanged\n  measured:\n  - 21.8\n  - 21.86\n  - 32.22\n  - 32.18\n  notes: The Summary sheet holds the goniometer values for 17 subjects (none for 007, 010 and\n    012). Knee extended 21.80 ± 4.56 to 21.86 ± 4.48 degrees, paired t-test P = 0.61; knee at 90\n    degrees 32.22 ± 6.31 to 32.18 ± 6.23, P = 0.79. The means and SDs equal Table 1 to the printed\n    digit; the P-values are not the paper's 0.49 and 0.68, nor are the Wilcoxon P-values (0.82\n    and 0.64).\n  deviations:\n  - Tested on the per-subject values of the Summary sheet, 17 subjects where the paper reports\n    20.\n- claim: table2-gait-parameters-unchanged\n  outcome: reproduced\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:table2-gait-parameters-unchanged\n  measured:\n  - 1.419\n  - 1.422\n  - 13.56\n  - 13.647\n  - 1.486\n  - 1.477\n  - 0.591\n  - 0.586\n  - 0.477\n  - 0.482\n  notes: From the Summary sheet, 20 subjects. Walking speed P = 0.908, number of steps P = 0.675,\n    stride length P = 0.673, stance time P = 0.210, swing time P = 0.070 (paired t-tests); all ten\n    means within tolerance. Four of the five P-values equal Table 2's; the number of steps gives\n    0.675 where Table 2 prints 0.99 (Wilcoxon 0.898).\n  deviations:\n  - The gait parameters are the authors' per-subject values in the Summary sheet, so the readings\n    of O10 are not needed.\n- claim: fig3-hsff-up-ff-down\n  outcome: reproduced\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:fig3-hsff-up-ff-down\n  notes: Cleaned data, complete contacts (O2 reading b) HS-FF 0.161 to 0.176 s, paired t-test\n    P = 0.0078 (Wilcoxon 0.0046), and FF 0.143 to 0.117 s, P = 0.00016; as a percentage of stance\n    27.8 to 30.6% (P = 0.0025) and 24.5 to 20.3% (P = 0.00023). With the middle contact (reading\n    a) FF shortens (P = 0.0023) and HS-FF does not change significantly (P = 0.54). As deposited,\n    complete contacts, HS-FF P = 0.029 and FF P = 0.00016. FF shortens in 17 of 17 subjects and\n    HS-FF lengthens in 14 of 17.\n  deviations:\n  - HS, FF and TO are taken from the Start and End of the rear foot and forefoot contacts in the\n    P files, as the Methods (Gait parameters) define them; rear foot and forefoot contacts are\n    paired by overlap with a total-surface contact.\n  - As for fig1-pp-forefoot-decrease (one foot, 21 walks dropped in the main analysis).\n- claim: fig3-forefoot-contact-decrease\n  outcome: reproduced\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:fig3-forefoot-contact-decrease\n  notes: Cleaned data, complete contacts, 0.423 to 0.400 s, paired t-test P = 0.00025; as a\n    percentage of stance 72.2 to 69.4% (P = 0.0025). Middle contact, P = 0.12 by t-test and 0.047\n    by Wilcoxon. As deposited, complete contacts, P = 0.0035. 16 of 17 subjects decrease.\n  deviations:\n  - As for fig3-hsff-up-ff-down.\n- claim: fig3-rearfoot-contact-decrease\n  outcome: reproduced\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:fig3-rearfoot-contact-decrease\n  notes: Cleaned data, middle contact, 0.298 to 0.282 s, paired t-test P = 0.047; complete\n    contacts 0.305 to 0.292 s, P = 0.014; 13 of 17 subjects decrease. The outcome depends on\n    dropping the duplicated and inconsistent walks. As deposited the decrease is not significant\n    under the criterion's readings (t-test P 0.44 middle, 0.21 complete; Wilcoxon 0.20 and 0.083),\n    which would make it partially reproduced; only every contact with the Wilcoxon test (P = 0.019)\n    reaches it. As a percentage of stance it is significant only with the complete or every\n    contact of the cleaned data (P = 0.046 and 0.012).\n  deviations:\n  - As for fig3-hsff-up-ff-down. The cleaned data decide this outcome; the data as deposited give\n    a decrease that is not significant under the criterion's readings.\n- claim: muscle-activation-sequence\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The claim times TA and GM activity against heel strike, which the paper takes from a\n    heel load switch synchronised with the F-scan (Methods, Electromyography). The E files hold\n    only the two EMG channels; no switch signal is deposited, and the EMG and pressure files do\n    not share a time zero (in none of 72 walks is the GM envelope highest inside the pressure\n    contacts within 0.1 s of zero lag; the best lag ranges from -6 to 6 s). Fitting the lag from\n    the GM envelope would set the timing the claim tests. EMG is deposited for 9 of 20 subjects.\n- claim: table3-gm-onset-delayed\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Onset is a percentage of stance from heel strike; the heel strike signal that aligns the\n    EMG with stance is not deposited (see muscle-activation-sequence). EMG for 9 of 20 subjects.\n- claim: table3-gm-peak-delayed\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As table3-gm-onset-delayed.\n- claim: table3-gm-unchanged\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Active and cessation time need the heel strike signal (see muscle-activation-sequence),\n    and %IEMG needs the maximum isometric contraction recordings (Methods, Electromyography), which\n    are not among the files.\n- claim: table3-ta-unchanged\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As table3-gm-unchanged, for TA.\nfindings:\n- kind: metadata_error\n  about: data\n  severity: critical\n  statement: Subject 007's four post-ES pressure walks and subject 009's four pre-ES pressure walks\n    are the same data. P_007_post1, post3 and post4 are byte-identical to P_009_pre1, pre3 and\n    pre4, and P_007_post2 holds the same tables as P_009_pre2 (only an area label differs).\n    Nothing in the files tells which subject they belong to, so one of the two subjects' walks is\n    under the wrong name and the other's are missing.\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: finding-duplicate-subjects\n- kind: metadata_error\n  about: data\n  severity: critical\n  statement: Further walks share whole tables. P_015_pre2 and P_015_pre3, P_016_pre1 and\n    P_016_pre2, and P_019_pre1 and P_019_post1 (a pre-ES and a post-ES walk) have identical rear\n    foot, midfoot and total-surface tables (every contact's times, PP and PTI) and differ only in\n    the forefoot; P_005_post2 and P_006_post2 (two subjects) have the same forefoot table.\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: finding-duplicate-walks\n- kind: other\n  about: data\n  severity: major\n  statement: In ten walks the total-surface table does not agree with the area tables of the same\n    file. The total plantar surface covers the three areas, and in the other walks 75 to 100% of\n    total contacts have the peak pressure of an overlapping area contact (90.9% on average over all\n    160); in P_006_post2, post3 and post4, P_008_post3, P_015_pre3, P_016_pre2, pre3 and pre4 and\n    P_019_post1 none do, and in P_019_pre1 2 of 7. The tables of these files seem to come from\n    different walks; which one is right could not be established.\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: finding-inconsistent-tables\n- kind: data_missing\n  about: data\n  severity: major\n  statement: EMG is deposited for 9 of the 20 subjects (001, 005, 006, 014, 015, 016, 017, 019,\n    020), as two channels with no heel strike (load switch) signal, and the maximum isometric\n    contraction recordings used to normalise %IEMG are not deposited. None of the EMG findings\n    of the paper (Table 3 and the activation sequence) can be computed.\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: finding-emg-missing\n- kind: metadata_insufficient\n  about: data\n  severity: major\n  statement: The EMG and pressure files of a walk do not share a time zero, and no offset is\n    given. Shifting the pressure contacts against the GM envelope, the shift at which GM is\n    highest inside the contacts is never within 0.1 s of zero in 72 walks and ranges from -6 to 6\n    s, while the stride periods of the two files agree within 0.07 s. The EMG cannot be placed in\n    the gait cycle from the files.\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: finding-emg-clock\n- kind: other\n  about: data\n  severity: minor\n  statement: Several EMG walks saturate near 3.34 (units not stated). In subjects 001, 006, 017\n    and 019 up to 0.35% of TA samples and 0.07% of GM samples are at or beyond 3.3.\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: finding-emg-clipping\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: Labels and small gaps. The Summary sheet has no age, height or weight for subjects 010\n    and 012 and no range of motion for 007, 010 and 012, so Table 1 can be computed for 17\n    subjects (whose means equal Table 1's) where the paper reports 20; gender is spelled \"mail\".\n    The area labels come in eight spellings (\"Fore  foot\", \"Forefoot\", \"Total plantar surafce\",\n    \"Total plantar pressure\" and others), the EMG column is \"Tibialis antelior\", and the project\n    page describes the GM column as \"the raw data of TA\". Two E files have \"]\" in place of a Time\n    value, and four have Time steps other than 1 ms (E_006_pre3, E_015_post2, E_019_post2,\n    E_019_pre1). The foot of the pressure files and the unit of the EMG are not stated.\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: finding-labels\n- kind: other\n  about: data\n  severity: minor\n  statement: The Summary sheet's per-subject values reproduce the means of Tables 1 and 2, and four\n    of the five Table 2 P-values, but not the P-value for the number of steps (0.675 by paired\n    t-test, 0.898 by Wilcoxon, where Table 2 prints 0.99) nor those of Table 1 (0.61 and 0.79 by\n    t-test where it prints 0.49 and 0.68).\n  notebook: reproduce_moriguchi_2018.ipynb\n  output: claim:table2-gait-parameters-unchanged\n- kind: methods_unavailable\n  statement: Question for the authors. The Methods say PP, PTI and the gait events were\n    \"calculated per one gait cycle, and the average of four trials was taken\", and each walk holds\n    6 to 9 contacts. Which contact or contacts of each walk were used, and from which foot? This\n    attempt ran one middle contact and all contacts but the first and last; the outcomes agree,\n    except that HS-FF lengthens significantly only with the second.\n"
}
```

```
File created successfully at: attempts/moriguchi-2018-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='attempts/moriguchi-2018-01.yaml'; s=open(p).read()
a='''The area labels come in eight spellings ("Fore  foot", "Forefoot", "Total plantar surafce",
    "Total plantar pressure" and others)'''
assert a in s
s=s.replace(a,'''The four areas carry eight different labels ("Fore  foot", "Forefoot", "Total plantar
    surafce", "Total plantar pressure" and others)''')
open(p,'w').write(s)
EOF
cat > entries/moriguchi-2018/README.md <<'EOF'
# Moriguchi et al. (2018) from PhysioNet plantar 1.0.0

Tests the findings of [Moriguchi et al. (2018)](https://doi.org/10.1371/journal.pone.0195309) on
[PhysioNet plantar 1.0.0](https://physionet.org/content/plantar/1.0.0/), which holds per-contact
plantar pressure tables (rear foot, midfoot, forefoot, total surface) for 20 healthy men who walked
10 m four times before and four times after electrical stimulation of the tibialis anterior, raw
EMG of the tibialis anterior and gastrocnemius medialis for 9 of them, and a summary sheet with the
gait parameters and ankle range of motion.

| Claim | Outcome |
|---|---|
| Peak pressure falls under the forefoot, rear foot and total surface (three claims) | Reproduced |
| Pressure time integral falls under the forefoot, rear foot and total surface (three claims) | Reproduced |
| Midfoot PP and PTI do not change | Reproduced |
| Ankle dorsiflexion range of motion does not change | Reproduced |
| Walking speed, steps, stride length, stance and swing time do not change | Reproduced |
| HS-FF lengthens and FF shortens | Reproduced |
| Forefoot contact duration falls | Reproduced |
| Rear foot contact duration falls | Reproduced (only with the duplicated walks removed) |
| EMG activation sequence and Table 3 (five claims) | Blocked: data missing |

The pressure files hold one foot and several contacts per walk; which contacts the paper used is
not stated, so the notebook runs one middle contact and all contacts but the first and last. The
EMG claims need the heel strike signal, which is not deposited, and the EMG and pressure files do
not share a time zero. The data have problems: subject 007's post-ES walks are the same files as
subject 009's pre-ES walks, three more pairs of walks share most of their tables, and in ten walks
the total-surface table disagrees with the area tables. The main analysis drops these 21 walks
(17 subjects remain) and shows the data as deposited beside it.

Checks made on the data: every file against SHA256SUMS.txt; the contact times on the 50 Hz grid
and End minus Start against the contact duration; the EMG sampling interval; the stride period of
each EMG walk against its pressure walk; the shared clock of EMG and pressure (it fails); the
Summary sheet's counts and ranges; and internal consistency and duplication of the pressure tables.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/moriguchi-2018-01.yaml`](../../attempts/moriguchi-2018-01.yaml).

- `reproduce_moriguchi_2018.ipynb`: the analysis, about two minutes, most of it reading the files.
- `plantar.py`: reading and checking the files, the gait events and the per-walk and per-subject
  measures. Other notebooks on this dataset can import it.
EOF
date -u; python3 tools/entry.py all entries/moriguchi-2018 2>&1 | tail -30
```

```
Mon Nov 30 20:11:20 UTC 2026
Installed kernelspec registry-moriguchi-2018 in executed/moriguchi-2018/.venv/share/jupyter/kernels/registry-moriguchi-2018
0 error(s)
pass  reproduce_moriguchi_2018.ipynb  (118 s)
```

**Agent calls Bash**

```bash
cd executed/moriguchi-2018 && ls; $TMPDIR/ev/bin/python - <<'EOF'
import nbformat
nb=nbformat.read('reproduce_moriguchi_2018.ipynb',4)
for i,c in enumerate(nb.cells):
    t=c.metadata.get("tags",[])
    if c.cell_type=='code' and any(x in str(t) for x in ['labels','hsff','forefoot-contact','rearfoot-contact']):
        txt=''.join(o.get('text','') for o in c.outputs if o.output_type=='stream')
        print('---',t); print(txt[:2500])
    if c.cell_type=='code' and any(o.output_type=='error' for o in c.outputs): print('ERROR in',i)
EOF
```

```
reproduce_moriguchi_2018.ipynb
result.json
--- ['finding-labels']
Age                                          2
Height (m)                                   2
Weight (kg)                                  2
DFROM with knee extension before ES()      3
DFROM with knee extension after ES()       3
DFROM with knee 90flexion before ES()    3
DFROM with knee 90flexion after ES()     3
Subjects without ROM: ['007', '010', '012']
Subjects without age: ['010', '012']
Gender values: ['mail']
Area labels: ['Fore  foot', 'Fore foot', 'Forefoot', 'Mid foot', 'Rear foot', 'Total plantar pressure', 'Total plantar surafce', 'Total plantar surface']
EMG column names: ['Time', 'Tibialis antelior', 'Gastrocnemius medialis']
E files with a non-numeric Time cell (row numbers): {'E_005_post1.txt': [5441], 'E_006_pre4.txt': [4397]}
E_005_post1.txt b']\t-0.265\t0.002'
E_006_pre4.txt b']\t-0.291\t0.008'
E_006_pre3.txt Time steps other than 1 ms after rows [148, 8814, 8815] steps [0.002, -4.816, 4.818]
E_015_post2.txt Time steps other than 1 ms after rows [6899, 6903] steps [0.901, -0.899]
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python3 tools/entry.py handover entries/moriguchi-2018 2>&1 | tail -5; python3 tools/entry.py check entries/moriguchi-2018 2>&1 | tail -3; git status --short; date -u
```

```
wrote executed/moriguchi-2018/handover
0 error(s)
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
?? attempts/moriguchi-2018-01.yaml
?? entries/moriguchi-2018/
?? scripts
Mon Nov 30 20:14:00 UTC 2026
```

**Agent**

I finished steps 1 to 5 of the Author section and ran the handover (step 6). Twelve claims were tested and all are reproduced; the five EMG claims are blocked because the data they need is not in the dataset. `python tools/entry.py all` reports 0 errors and the notebook passes in 118 s. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1-pp-forefoot-decrease | reproduced |
| fig1-pp-rearfoot-decrease | reproduced |
| fig1-pp-total-decrease | reproduced |
| fig2-pti-forefoot-decrease | reproduced |
| fig2-pti-rearfoot-decrease | reproduced |
| fig2-pti-total-decrease | reproduced |
| fig12-midfoot-unchanged | reproduced (under one middle step per walk the midfoot pressure means are outside tolerance) |
| table1-rom-unchanged | reproduced (17 subjects; means equal Table 1, P-values differ) |
| table2-gait-parameters-unchanged | reproduced (4 of 5 P-values equal the paper's) |
| fig3-hsff-up-ff-down | reproduced (both parts only with all steps but the first and last) |
| fig3-forefoot-contact-decrease | reproduced |
| fig3-rearfoot-contact-decrease | reproduced, but only after the duplicated walks are removed; as deposited it would be partially reproduced |
| muscle-activation-sequence, table3-gm-onset-delayed, table3-gm-peak-delayed, table3-gm-unchanged, table3-ta-unchanged | blocked, `data_missing` |

## 2. The dataset, assumptions and questions

What the files hold:
- **Pressure:** one file per walk with the authors' own per-step table for each foot area (start, end, duration, peak pressure, pressure time integral). The area boundaries and the PTI definition are therefore theirs (claims header O3 and O4).
- **Summary sheet:** the per-subject values behind Tables 1 and 2.
- **EMG:** raw signals only, for 9 of the 20 subjects.

Problems found, each with its own tagged notebook cell:
1. Critical: subject 007's four post-ES walks are the same data as subject 009's four pre-ES walks (three files are byte-identical).
2. Critical: three more pairs of walks share their rear foot, midfoot and total tables. One pair is a pre-ES and a post-ES walk of subject 019. Subjects 005 and 006 also share a forefoot table.
3. Major: in ten walks the total-surface table disagrees with the area tables of the same file.
4. Major: there is no heel strike signal for the EMG and no maximum contraction recordings, and only 9 subjects have EMG.
5. Major: the EMG and pressure files do not start at the same time. In none of 72 walks does the best alignment fall within 0.1 s of zero; it ranges from -6 to 6 s.
6. Minor: some EMG walks clip near 3.34. Some labels are misspelled, some Summary-sheet values are missing (age for 2 subjects, range of motion for 3), and a few EMG time values are broken.
7. Minor: Table 2 prints P = 0.99 for the number of steps, but the deposited values give 0.675. Table 1's P-values are not reproduced either.

**Cleaning choice:** the main analysis drops these 21 walks, which leaves 17 subjects, and shows the data as deposited beside it. It follows the protocol's "count each recording once". The only outcome that depends on it is the rear foot contact claim. I did not mark it `assumed`; a deviation states it.

**Other choices:**
- The pressure files hold one foot, which the files don't name. I took it as the right foot, the side of the EMG.
- Which steps of a walk the paper used is open (O2). I ran both readings the claims file lists, as it requires.

**Question for the paper's authors** (recorded as a `methods_unavailable` finding): which steps of each walk, and which foot, were used?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. The protocol has no rule for handling duplicated or self-inconsistent recordings when it isn't known which copy belongs where. I dropped every copy and showed the data as deposited beside it. I did not set `assumed`, because the cleaning is not a paper method; a deviation says it decides one outcome.
2. `assumed` is defined only for method choices left open by the paper, not for data-handling choices like the one above. I used deviations and notes instead.
3. The archive guide says to give the SHA-256 of each file read in the notebook header, but a markdown header can't hold computed values. They are printed by the first code cell instead.
4. The protocol requires showing that data streams share a clock, but doesn't say how to record a clock that fails when no claim can be tested. I recorded it as its own finding (`metadata_insufficient`, major).
5. Severity of the clock finding: "signals on different clocks" is listed as a critical example. Here the files never claim a shared clock, so I rated it major.
6. It is unclear whether `measured` should come from the first reading listed even when that reading's means fall outside tolerance (the midfoot claim). I followed the rule and recorded the middle-step values, and the notes say they are outside tolerance.

## 4. Runtime and failures

- **Runtime:** about 25 minutes of work. The notebook runs in about 2 minutes.
- **Failures:** the first notebook run failed because two EMG files have "]" in place of a time value. The helper now reads those cells as missing, and this is reported in the labels finding.
- **Untracked files:** the working tree has untracked files I did not create (`.bashrc`, `.idea`, `scripts` and others), so check what the workflow's commit picks up. My changes are `attempts/moriguchi-2018-01.yaml` and `entries/moriguchi-2018/`.

## End of run

46 turns, 20 minutes, $4.06 at API prices, result: success.
