# gado-2025 · author · run 50726548752

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f96092f0-294b-4255-aefb-8b278695ea7a/tool-results/bf2wm56t1.txt

Preview (first 2KB):
Mon Dec 21 04:19:19 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f96092f0-294b-4255-aefb-8b278695ea7a/tool-results/bf2wm56t1.txt"
}
```

```
1	Mon Dec 21 04:19:19 UTC 2026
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
[... 830 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/gado-2025.yaml; ls paper; ls targets | head; ls targets/* | grep -i -E "gado|mc85y"; cat papers/datasets/gado-2025.yaml
```

```
<persisted-output>
Output too large (52.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f96092f0-294b-4255-aefb-8b278695ea7a/tool-results/bxrq6f63r.txt

Preview (first 2KB):
# Claims for Gado & Gamer (2025), "Studying the influence of single social interactions on
# approach and avoidance behavior: A multimodal investigation in immersive virtual reality",
# Behavior Research Methods, doi:10.3758/s13428-025-02627-0, tested on OSF:mc85y.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC12031922, open access JATS,
# flattened), main text with Methods, Results and figure legends, and the supplement
# (13428_2025_2627_MOESM1_ESM.pdf, Supplementary file 1, from the publisher's site; Supplementary
# Methods, Figures S1 to S11 legends, Tables S1 to S11; the text cites a Figure S12 for the
# test-phase physiology, printed as Figure S11). The supplement's tables are read from
# the extracted text, one cell per line. The supplement's physiology text cites its tables one
# number off (text "Table S10" for heart rate is printed as Table S9, and so on); the tables are
# identified here by their titles. Three partial eta squared values in that text differ from the
# tables (Experiment 2 heart rate phase .06 against .07, skin conductance phase .32 against .34,
# pupil phase .33 against .36); no claim rests on them.
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f96092f0-294b-4255-aefb-8b278695ea7a/tool-results/bxrq6f63r.txt"
}
```

```
1	# Claims for Gado & Gamer (2025), "Studying the influence of single social interactions on
2	# approach and avoidance behavior: A multimodal investigation in immersive virtual reality",
3	# Behavior Research Methods, doi:10.3758/s13428-025-02627-0, tested on OSF:mc85y.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
5	# protocol pilot-20 (docs/protocol.md, Reader).
6	#
7	# Text read: the version of record as served by Europe PMC (PMC12031922, open access JATS,
8	# flattened), main text with Methods, Results and figure legends, and the supplement
9	# (13428_2025_2627_MOESM1_ESM.pdf, Supplementary file 1, from the publisher's site; Supplementary
10	# Methods, Figures S1 to S11 legends, Tables S1 to S11; the text cites a Figure S12 for the
11	# test-phase physiology, printed as Figure S11). The supplement's tables are read from
12	# the extracted text, one cell per line. The supplement's physiology text cites its tables one
13	# number off (text "Table S10" for heart rate is printed as Table S9, and so on); the tables are
14	# identified here by their titles. Three partial eta squared values in that text differ from the
15	# tables (Experiment 2 heart rate phase .06 against .07, skin conductance phase .32 against .34,
16	# pupil phase .33 against .36); no claim rests on them.
17	#
18	# Code. The paper says the code for all analyses and plots is on OSF at osf.io/mc85y, but that
19	# project holds no code: only a demo video, aggregated data, the preprint and the supplement.
20	# The first author's public repository github.com/sabrinagado/virtualvisit (commit 67bbbad,
[... 941 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/osf.md; python3 -c "
import json;d=json.load(open('targets/osf.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else len(d))
"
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
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/osf.json'))
print({k:(v if not isinstance(v,(list,dict)) else type(v)) for k,v in d.items()})
ds=d['datasets'] if 'datasets' in d else None
for x in ds:
  if x.get('id')=='mc85y':
    files=x.pop('files',None)
    print(json.dumps(x,indent=1)[:4000])
    for f in files: print(f)
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 5, in <module>
    for x in ds:
             ^^
TypeError: 'NoneType' object is not iterable
{'schema_version': 1, 'archive': 'osf', 'generated': '2026-12-08T08:59:54+00:00', 'source': 'https://api.osf.io/v2, chosen by hand (tools/build_osf_targets.py)', 'note': 'OSF projects chosen by hand: Haley et al. 2018 from the Kavli NCE list, and projects that hold the data of a published paper whose PsyArXiv preprint links to them.', 'counts': <class 'dict'>, 'targets': <class 'list'>}
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/osf.json'))
for x in d['targets']:
  if x.get('id')=='mc85y':
    files=x.pop('files',None)
    print(json.dumps(x,indent=1)[:6000])
    for f in files: print(f)
"
```

```
{
 "id": "mc85y",
 "name": "Virtual Social Conditioning",
 "url": "https://osf.io/mc85y/",
 "doi": "10.17605/osf.io/mc85y",
 "api_type": "nodes",
 "kind": "project",
 "category": "project",
 "published_version": "2025-02-05T10:29:53.033055",
 "published": "2023-04-17",
 "withdrawn": false,
 "license": {
  "name": "CC-By Attribution 4.0 International",
  "url": "https://creativecommons.org/licenses/by/4.0/legalcode"
 },
 "contributors": [
  "Sabrina Gado",
  "Matthias Gamer"
 ],
 "description": "This immersive virtual reality study will investigate approach and avoidance behavior towards differently conditioned virtual humans on a behavioral level, as well as active exploration and autonomic responding",
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/fouke-2025/; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -250; ls entries/fouke-2025/*
```

```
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
  runtime_minutes: 6
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 250,400p attempts/fouke-2025-01.yaml; ls schemas; cat entries/fouke-2025/README.md | head -60
```

```
- kind: metadata_insufficient
  statement: The stimulus codes 0 to 20 have no names or description in the files or the
    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
    file of its stimulus software.
- kind: code_mismatch
  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
    while its conversion of the stimulus software's names gives the reverse (it carries a remap
    that swaps them). The data do not settle which is right; zebrafish barely turn to either, and
    Danionella turn more to the right for code 11, which fits the stimulus software's assignment
    only if the fish turn with lateral motion.
- kind: metadata_error
  statement: Subject ids 0 to 11 are each used for one zebrafish and one Danionella cerebrum, so
    subject_id does not identify an animal. The archive's summary counts 25 subjects and lists
    only Danio rerio; the files hold 37 fish of two species.
- kind: metadata_error
  statement: f0_vtheta is stated in radians/s but holds the heading change per frame in radians,
    and f0_vx and f0_vy are stated in pixels/s but are per frame. In most Danionella files the sum
    of f0_vtheta over a trial does not match the change of f0_theta (median ratios 0.09 to 0.89).
- kind: other
  about: data
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l README.md docs/design.md; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s,indent=0)[:9000])"
```

```
159 README.md
  286 docs/design.md
  445 total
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
[... 450 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));p=s['properties'];print(json.dumps({k:p[k] for k in ['findings','inputs'] if k in p},indent=0)[:5000])"; sed -n 1,80p README.md
```

```
{
"findings": {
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
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
import json, urllib.request
def get(u): return json.load(urllib.request.urlopen(u))
w=get('https://api.osf.io/v2/nodes/mc85y/wikis/'); print('wikis',len(w['data']))
for x in w['data']: print(x['attributes']['name'], x['links'].get('download'))
p=get('https://api.osf.io/v2/nodes/mc85y/files/')
for x in p['data']: print(x['attributes']['name'])
def walk(u,depth=0):
    while u:
        d=get(u)
        for x in d['data']:
            a=x['attributes']
            if a['kind']=='folder':
                walk(x['relationships']['files']['links']['related']['href'],depth+1)
            else:
                print(a['materialized_path'],a['size'],a.get('current_version'),(a['extra'].get('hashes') or {}).get('sha256'))
        u=d['links'].get('next')
for x in p['data']:
    if x['attributes']['name']=='osfstorage':
        walk(x['relationships']['files']['links']['related']['href'])
EOF
python3 -c "import fsspec,pandas,pymer4" ; which uv R Rscript
```

```
Exit code 1
wikis 0
osfstorage
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
KeyError: 'name'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fsspec,pandas,pymer4
ModuleNotFoundError: No module named 'fsspec'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && . v/bin/activate && uv pip install -q fsspec aiohttp requests pandas openpyxl numpy scipy statsmodels matplotlib && python -c "import fsspec; print('ok')"; git ls-remote https://github.com/sabrinagado/virtualvisit | head -3
```

```
ok
67bbbadec471bc975c8e86de1043ec0bf0e5ad01	HEAD
67bbbadec471bc975c8e86de1043ec0bf0e5ad01	refs/heads/main
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q --depth 1 https://github.com/sabrinagado/virtualvisit vv && cd vv && git log -1 --format=%H && find . -type f -not -path './.git/*' | xargs ls -la | awk '{print $5, $9}'
```

```
67bbbadec471bc975c8e86de1043ec0bf0e5ad01
2319 ./.gitignore
554656 ./Code/behavior.ipynb
496095 ./Code/gaze.ipynb
520899 ./Code/physio.ipynb
127322 ./Code/plot_behavior.py
39643 ./Code/plot_gaze.py
87860 ./Code/plot_physio.py
47956 ./Code/plot_ratings.py
14829 ./Code/plot_scores.py
13179 ./Code/poweranalysis.py
44179 ./Code/preproc_behavior.py
24255 ./Code/preproc_ecg.py
35424 ./Code/preproc_eda.py
20439 ./Code/preproc_gaze.py
5994 ./Code/preproc_ratings.py
11085 ./Code/preproc_scores.py
230042 ./Code/preprocessing.ipynb
477 ./Code/sample_desc.R
500763 ./Code/scores_ratings.ipynb
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cat > $TMPDIR/w/load.py <<'EOF'
import json, hashlib, io, fsspec, pandas as pd
T={f['path']:f for x in json.load(open('targets/osf.json'))['targets'] if x['id']=='mc85y' for f in x['files']}
def raw(path):
    f=T[path]; url=f['download']+f"?version={f['version']}"
    with fsspec.filesystem('http').open(url,block_size=2**20,size=f['size']) as fh: b=fh.read()
    assert hashlib.sha256(b).hexdigest()==f['sha256'], path
    return b
EOF
cd $TMPDIR/w && . ../v/bin/activate && python - <<'EOF'
from load import *
import time
for p in T:
    if p.startswith('Aggregated') and T[p]['size']<3e6:
        t=time.time(); b=raw(p)
        if p.endswith('xlsx'):
            x=pd.read_excel(io.BytesIO(b),sheet_name=None)
            for k,v in x.items(): print(p,k,v.shape); print(v.head(3).to_string())
        else:
            d=pd.read_csv(io.BytesIO(b)); print('\n##',p,d.shape, round(time.time()-t,1)); print(d.head(3).to_string()); print(list(d.columns))
EOF
```

```
Exit code 1
Aggregated Data/Data-Wave1/Conditions.xlsx Roles (4, 25)
  Character           0           1           2         3         4           5           6           7           8           9          10          11          12        13          14          15          16        17          18        19          20          21          22        23
0    Ettore    friendly    friendly    friendly  friendly  friendly    friendly  unfriendly  unfriendly  unfriendly  unfriendly  unfriendly  unfriendly     neutral   neutral     neutral     neutral     neutral   neutral     unknown   unknown     unknown     unknown     unknown   unknown
1   Emanuel  unfriendly  unfriendly     neutral   neutral   unknown     unknown    friendly    friendly     neutral     neutral     unknown     unknown    friendly  friendly  unfriendly  unfriendly     unknown   unknown    friendly  friendly  unfriendly  unfriendly     neutral   neutral
2     Oskar     neutral     unknown  unfriendly   unknown   neutral  unfriendly     neutral     unknown    friendly     unknown     neutral    friendly  unfriendly   unknown    friendly     unknown  unfriendly  friendly  unfriendly   neutral    friendly     neutral  unfriendly  friendly
Aggregated Data/Data-Wave1/Conditions.xlsx Rooms (17, 7)
   Unnamed: 0          0          1          2          3          4          5
0    friendly     Living     Living     Dining     Dining  Disappear  Disappear
1  unfriendly     Dining  Disappear     Living  Disappear     Living     Dining
2     neutral  Disappear     Dining  Disappear     Living     Dining     Living
Aggregated Data/Data-Wave1/Conditions.xlsx Rooms3 (4, 3)
         Role        0        1
0    friendly   Living   Dining
1  unfriendly   Dining   Living
2     neutral  Terrace  Terrace
Aggregated Data/Data-Wave1/Conditions.xlsx Conditions1 (36, 4)
   Unnamed: 0  Roles  Rooms  Zufallszahl
0           1      5      1     0.596806
1           2      2      3     0.838603
[... 40 more lines not kept]
```

**Agent**

Semicolon-separated files. Re-reading with sep=";" and caching the bytes in this exploratory session only (not on disk).

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && python - <<'EOF'
from load import *
for p in T:
    if p.startswith('Aggregated') and p.endswith('csv'):
        f=T[p]
        if f['size']<3e6:
            d=pd.read_csv(io.BytesIO(raw(p)),sep=';',decimal='.')
        else:
            url=f['download']+f"?version={f['version']}"
            with fsspec.filesystem('http').open(url,block_size=2**20,size=f['size']) as fh: d=pd.read_csv(fh,sep=';',nrows=5000)
        print('\n##',p,d.shape); print(list(d.columns)[:20], len(d.columns))
        print(d.head(3).iloc[:, :14].to_string())
        for c in d.columns[:12]:
            if d[c].dtype==object and d[c].nunique()<40: print(' ',c,sorted(d[c].dropna().unique().tolist())[:40])
EOF
```

```
## Aggregated Data/Data-Wave1/walking_distance.csv (96, 39)
['VP', 'phase', 'walking_distance', 'average_distance_to_start', 'maximum_distance_to_start', 'gender', 'age', 'motivation', 'tiredness', 'SSQ-pre', 'SSQ-pre-N', 'SSQ-pre-O', 'SSQ-pre-D', 'SSQ-post', 'SSQ-post-N', 'SSQ-post-O', 'SSQ-post-D', 'SSQ-diff', 'IPQ', 'IPQ-SP'] 39
   VP        phase  walking_distance  average_distance_to_start  maximum_distance_to_start  gender  age  motivation  tiredness  SSQ-pre  SSQ-pre-N  SSQ-pre-O  SSQ-pre-D  SSQ-post
0   2  Habituation         45.211480                   4.520926                   9.515639  female   23           4          2    11.22       9.54      15.16       0.00      18.7
1   2         Test         31.343594                   4.789983                   6.839378  female   23           4          2    11.22       9.54      15.16       0.00      18.7
2   4  Habituation         50.751463                   4.829279                   7.466045  female   25           3          2    18.70       9.54      22.74      13.92      37.4

## Aggregated Data/Data-Wave1/distance_vh.csv (5000, 40)
['VP', 'time', 'phase', 'event', 'Condition', 'distance', 'gender', 'age', 'motivation', 'tiredness', 'SSQ-pre', 'SSQ-pre-N', 'SSQ-pre-O', 'SSQ-pre-D', 'SSQ-post', 'SSQ-post-N', 'SSQ-post-O', 'SSQ-post-D', 'SSQ-diff', 'IPQ'] 40
   VP                    time        phase               event Condition  distance  gender  age  motivation  tiredness  SSQ-pre  SSQ-pre-N  SSQ-pre-O  SSQ-pre-D
0   2         0 days 00:00:00  Habituation  Habituation_Office  friendly  7.320354  female   23           4          2    11.22       9.54      15.16        0.0
1   2  0 days 00:00:00.200000  Habituation  Habituation_Office  friendly  7.320354  female   23           4          2    11.22       9.54      15.16        0.0
2   2  0 days 00:00:00.400000  Habituation  Habituation_Office  friendly  7.320354  female   23           4          2    11.22       9.54      15.16        0.0

## Aggregated Data/
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper && wc -c *.txt && grep -n -i -E "^#|Statistical analys|Participants|Physiolog|exclu" 10.3758-s13428-025-02627-0.txt | head -60
```

```
<persisted-output>
Output too large (42.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f96092f0-294b-4255-aefb-8b278695ea7a/tool-results/b4cbnf99f.txt

Preview (first 2KB):
112156 10.3758-s13428-025-02627-0.txt
9:## Abstract
11:When studying spontaneous or learned emotional responses to social stimuli, research has traditionally relied on simplified stimuli repeatedly presented on a computer screen in standardized laboratory environments. While these studies have provided important insights into social perception and cognition, their restricted ecological validity may impede the extrapolation of findings to everyday social contexts. Here, we developed a novel immersive virtual reality scenario that permits the examination of social approach and avoidance behavior under naturalistic circumstances while at the same time maintaining full experimental control. Using a combination of a social conditioning procedure with a social approach–avoidance test, we conducted two experiments (both with N = 48 female participants) to investigate how individuals differing in trait social anxiety adapt their behavior after a single encounter with an either friendly or unfriendly virtual agent. In addition to overt approach and avoidance behavior, we acquired subjective ratings, eye-tracking data, and autonomic responses. Overall, we observed significant effects of the social conditioning procedure on autonomic responses and participants’ exploration behavior. After initially increased attention, participants exhibited avoidance of social threats as indicated by a higher interpersonal distance and decreased visual attention towards the negatively conditioned virtual agent in the test phase. We found no association between hypervigilance and trait social anxiety but observed higher fear ratings and enhanced avoidance of social threats in participants with elevated anxiety levels. Altogether, this study demonstrates the potent
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^## \|^### " 10.3758-s13428-025-02627-0.txt
```

```
9:## Abstract
13:## Supplementary Information
19:## Introduction
35:## Methods
39:## Participants
51:## Apparatus
59:## Procedure
77:## Measures and data processing
81:## Questionnaires
85:## Ratings
91:## Behavior
97:## Eye tracking
101:## Physiology
111:## Statistical analyses
129:## Results
131:## Subjective ratings
139:## Acquisition phase
141:## Physiology
149:## Gaze
159:## Test phase
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 39,50p 10.3758-s13428-025-02627-0.txt; sed -n 85,128p 10.3758-s13428-025-02627-0.txt; sed -n 233,240p 10.3758-s13428-025-02627-0.txt
```

```
## Participants

Sample size planning was done prior to data collection. To achieve a complete between-subject randomization, assigning four distinct roles (friendly, unfriendly, neutral, and an unknown control condition) to four virtual agents, and allocating the rooms in the test phase (dining and living room), a minimum sample size of 4! × 2 = 48 was required. Several power analyses were performed for paired-samples t -tests (friendly vs. unfriendly condition) with a significance level of α = .05, using the descriptive statistics of a pilot study to explore the achievable statistical power for detecting meaningful effects in the interpersonal distance (one-sided t -test), the time spent in close proximity to the conditioned virtual agents, and the head fixations (both two-sided t -tests) with a sample size of 48. Based on these analyses, a sample size of 48 was considered adequate to detect the specified effects. Notably, this sample size is comparable to previous similar VR studies (Reichenberger et al., 2017 , N = 43, Reichenberger et al., 2020 , N = 53; Welsch et al., 2018 , N = 40, Welsch et al., 2020 , N = 76). For both experiments, participants were recruited until we had 48 valid data sets, accounting for potential exclusions due to recording issues, motion sickness, or impaired memory regarding the roles of the virtual agents (see below). The samples of both experiments were independent. Data were collected in July and August 2023 (Experiment 1), and from October 2023 until January 2024 (Experiment 2).

Participants were recruited primarily through the university’s participant management system, meeting specific inclusion criteria. Eligible participants were required to be female, be aged between 18 and 40 years, be proficient in both spoken and written German, and possess normal or corrected-to-normal vision using contact lenses or (small) glasses. The restriction on eyewear size was necessary, as the head-mounted display (HMD) used for presenting the vi
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && grep -n "^def \|Lmer\|SA_score\|anova(\|post_hoc\|vp_exclude\|exclude\|problematic" plot_ratings.py | head -80
```

```
23:def plot_rating_vr(df):
91:def plot_rating_rooms(df, wave):
213:                model = pymer4.models.Lmer(formula, data=df_crit)
215:                estimates, contrasts = model.post_hoc(marginal_vars="Phase", p_adjust="holm")
218:                model = pymer4.models.Lmer(formula, data=df_crit)
220:                estimates, contrasts = model.post_hoc(marginal_vars="Condition", grouping_vars="Phase", p_adjust="holm")
222:            anova = model.anova(force_orthogonal=True)
265:def plot_rating_agents(df):
329:        model = pymer4.models.Lmer(formula, data=df_crit)
331:        anova = model.anova(force_orthogonal=True)
335:        estimates, contrasts = model.post_hoc(marginal_vars="Condition", p_adjust="holm")
380:def corr_ratings(df):
404:def plot_rating_agents_scale(df, save_path, scale="SPAI"):
431:        # formula = (f"Value ~  {SA_score} + Condition + click_count "
432:        #            f"+ Condition:{SA_score} + Condition:click_count + click_count:{SA_score} + Condition:{SA_score}:click_count + (1 | VP)")
433:        model = pymer4.models.Lmer(formula, data=df_lmm)
435:        anova = model.anova(force_orthogonal=True)
438:        # estimates, contrasts = model.post_hoc(marginal_vars="Condition", p_adjust="holm")
545:def plot_rating_agents_sad_clicks(df, df_events, SA_score="SPAI"):
563:        df_crit = df_crit.sort_values(by=SA_score)
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && sed -n 404,440p plot_ratings.py; sed -n 650,700p plot_ratings.py; cat preproc_ratings.py | sed -n 1,200p | grep -n "previous\|Behavior\|10\|exclude\|problem"
```

```
def plot_rating_agents_scale(df, save_path, scale="SPAI"):
    # df = df_ratings
    wave = 1 if "Wave1" in save_path else 2

    figure_heigth = 5.25 if wave == 2 else 5
    legend = True if wave == 2 else False

    fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(16, figure_heigth))
    labels = ["Likeability", "Fear", "Anger", "Attractiveness", "Behavior"]
    conditions = ['Unknown', 'Neutral', 'Friendly', 'Unfriendly']
    colors = ['lightgrey', '#1F82C0', '#B1C800', '#E2001A']

    anovas = pd.DataFrame()

    for idx_label, label in enumerate(labels):
        # idx_label = 0
        # label = labels[idx_label]
        print(f"\n{label}")
        df_crit = df.loc[df["Criterion"] == label]
        df_crit = df_crit.sort_values(by=scale)
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && python3 - <<'EOF'
import json
for nb in ['scores_ratings.ipynb','gaze.ipynb','behavior.ipynb','physio.ipynb']:
    d=json.load(open(nb))
    print('=================',nb)
    for c in d['cells']:
        if c['cell_type']=='code':
            s=''.join(c['source'])
            print('---'); print(s[:1500])
EOF
```

```
================= scores_ratings.ipynb
---
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

pd.options.mode.chained_assignment = None
---
from Code import preproc_scores, preproc_ratings, plot_scores, plot_ratings
---
# ToDo: Adapt wave and problematic subject list
wave = 1
if wave == 1:
    problematic_subjects = [1, 3, 12, 19, 33, 45, 46]
elif wave == 2:
    problematic_subjects = [1, 2, 3, 4, 20, 29, 64]
---
dir_path = os.getcwd()
dir_path = os.path.abspath(os.path.join(dir_path, os.pardir))
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && grep -n "^def " plot_physio.py; sed -n "$(grep -n '^def check_physio' plot_physio.py | cut -d: -f1),+75p" plot_physio.py
```

```
26:def perform_lmm(df, dv, id, factors):
46:def perform_rmANCOVA(df, dv, id, factor_cat, factor_cont):
77:def Ftest_p(df, id, dv, factors, time, method="anova"):
88:def perform_t_test(df, dv, id, factor):
97:def ttest_p(df, id, dv, factor, time):
104:def calculate_cluster_length(x, p_value):
125:def null_distribution_cluster_length(df, dv, factors, test, time, id, nperm=1000, method=None):
163:def check_physio(filepath, physiology):
194:def plot_physio_acq(filepath, save_path, test="F", SA_score="SPAI", permutations=1000):
402:def plot_physio_test(filepath, save_path, SA_score="SPAI"):
557:def plot_physio_test_sad(filepath, SA_score="SPAI"):
645:def plot_physio_diff(filepath, save_path, SA_score="SPAI", visibility=False):
1141:def plot_physio_diff_sad(filepath, SA_score="SPAI"):
1243:def plot_physio_phase_sad(filepath, SA_score="SPAI"):
def check_physio(filepath, physiology):
    df = pd.read_csv(os.path.join(filepath, f'{physiology}.csv'), decimal='.', sep=';')

    if physiology == "pupil":
        df = df.loc[~(df["Phase"].str.contains("Interaction") | df["Phase"].str.contains("Clicked") | df["Phase"].str.contains("resting") | df["Phase"].str.contains("Visible") | df["Phase"].str.contains("Acquisition"))]
        df_grouped = df.groupby(["VP"]).mean(numeric_only=True).reset_index()
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && sed -n 1,162p plot_physio.py
```

```
# =============================================================================
# Physiology
# sensor: HMD & Unreal Engine (Log Writer), movisens
# study: Virtual Visit
# =============================================================================
import os
import numpy as np
import pandas as pd
import random
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy.stats import linregress, t, f, ttest_rel, percentileofscore, sem
from scipy import signal
import statsmodels.api as sm
from statsmodels.formula.api import ols
import rle
from collections import defaultdict
from rpy2.situation import (get_r_home)

os.environ["R_HOME"] = get_r_home()
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && sed -n 270,400p plot_physio.py
```

```
times = df_phase["time"].unique()
            mean = df_phase.groupby("time")[column_name].mean()
            sem = df_phase.groupby("time")[column_name].sem()

            # Plot line
            axes[physio_idx].plot(times, mean, '-', color=colors[idx_phase], label=titles[idx_phase])
            axes[physio_idx].fill_between(times, mean + sem, mean - sem, alpha=0.2, color=colors[idx_phase])

        if test == "t":
            null_distribution = null_distribution_cluster_length(df, column_name, id="VP", factors=["condition"], test="t", time="time", nperm=permutations)
            critical_lengths_null = null_distribution.quantile(.95, axis=0)
            t_tests = ttest_p(df, dv=column_name, id="VP", factor="condition", time="time")
            cluster_condition = calculate_cluster_length(t_tests["condition"], 0.05)

            cluster_condition["critical_length"] = critical_lengths_null["condition"]
            cluster_condition["p-val"] = cluster_condition.apply(lambda x: 1 - percentileofscore(null_distribution["condition"], x["length"]) / 100, axis=1)
            cluster_condition = cluster_condition.loc[cluster_condition["p-val"] < .05]
            cluster_condition["times_start"] = cluster_condition["start"] / sampling_rate
            cluster_condition["times_end"] = cluster_condition["end"] / sampling_rate
            cluster_condition["effect"] = "condition"
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && sed -n 230,270p plot_physio.py
```

```
# Get local minima and maxima
                    local_maxima = signal.argrelextrema(eda_signal, np.greater)[0]
                    peak_values = list(eda_signal[local_maxima])
                    peak_times = list(local_maxima)

                    local_minima = signal.argrelextrema(eda_signal, np.less)[0]
                    onset_values = list(eda_signal[local_minima])
                    onset_times = list(local_minima)

                    scr_onsets = []
                    scr_peaks = []
                    scr_amplitudes = []
                    scr_risetimes = []
                    amplitude_min = 0.02
                    for onset_idx, onset in enumerate(onset_times):
                        # onset_idx = 0
                        # onset = onset_times[onset_idx]
                        subsequent_peak_times = [peak_time for peak_time in peak_times if (onset - peak_time) < 0]
                        if len(subsequent_peak_times) > 0:
                            peak_idx = list(peak_times).index(min(subsequent_peak_times, key=lambda x: abs(x - onset)))
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && sed -n 645,760p plot_physio.py
```

```
def plot_physio_diff(filepath, save_path, SA_score="SPAI", visibility=False):
    physiologies = ["hr", "eda", "pupil", "hrv_hf", "hrv_rmssd"]
    ylabels = ["Heart Rate [BPM]", "Skin Conductance Level [µS]", "Pupil Diameter [mm]",
               "Heart Rate Variability\n(High Frequency)", "Heart Rate Variability (RMSSD)"]
    dvs = ["HR (Mean)", "SCL (Mean)", "Pupil Dilation (Mean)", "HRV (HF_nu)", "HRV (RMSSD)"]

    wave = 1 if "Wave1" in save_path else 2

    figure_heigth = 5.5 if wave == 2 else 5
    legend = True if wave == 2 else False

    fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(16, figure_heigth))
    for physio_idx, (physiology, ylabel, dv) in enumerate(zip(physiologies[0:3], ylabels[0:3], dvs[0:3])):  # , "hrv_hf", "hrv_rmssd"
        # physio_idx = 1
        # physiology, ylabel, dv = physiologies[physio_idx], ylabels[physio_idx], dvs[physio_idx]
        if "hrv" in physiology:
            df = pd.read_csv(os.path.join(filepath, f'hr.csv'), decimal='.', sep=';')
            problematic_subjects = check_physio(filepath, "hr")
            df = df.loc[~df["VP"].isin(problematic_subjects)]
        else:
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && sed -n 790,1000p plot_physio.py | grep -v "axes\[\|boxprops\|whisk\|capprops\|medianprops\|flierprops\|showfliers\|ax\.\|color="
```

```
anova = anova.drop(columns="index")
            anova1 = anova.copy()

            df_crit = df_subset.loc[df_subset["phase"].str.contains("Test")]
            df_crit = df_crit.loc[df_crit["Condition"].isin(conditions)]
            df_crit = df_crit.rename(columns={dv: physiology})
            df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()

            formula = f"{physiology} ~ Condition + {SA_score} + " \
                      f"Condition:{SA_score} + (1 | VP)"

            model = pymer4.models.Lmer(formula, data=df_crit)
            model.fit(factors={"Condition": ['friendly', 'unfriendly']}, summarize=False)
            anova = model.anova(force_orthogonal=True)
            anova['p_eta_2'] = anova.apply(lambda x: utils.partial_eta_squared(x['F-stat'], x['NumDF'], x['DenomDF']), axis=1)
            anova['p_eta_2_CI'] = anova.apply(lambda x: utils.partial_eta_squared_ci(x['F-stat'], x['NumDF'], x['DenomDF']), axis=1)

            print(f"ANOVA: Physio ({physiology}) Test (Condition and {SA_score})")
            print(f"Condition Main Effect, F({round(anova.loc['Condition', 'NumDF'].item(), 1)}, {round(anova.loc['Condition', 'DenomDF'].item(), 1)})={round(anova.loc['Condition', 'F-stat'].item(), 2)}, p={round(anova.loc['Condition', 'P-val'].item(), 3)}, p_eta_2={round(anova.loc['Condition', 'p_eta_2'].item(), 2)}")
            print(f"{SA_score} Main Effect, F({round(anova.loc[SA_score, 'NumDF'].item(), 1)}, {round(anova.loc[SA_score, 'DenomDF'].item(), 1)})={round(anova.loc[SA_score, 'F-stat'].item(), 2)}, p={round(anova.loc[SA_score, 'P-val'].item(), 3)}, p_eta_2={round(anova.loc[SA_score, 'p_eta_2'].item(), 2)}")
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && sed -n 1000,1140p plot_physio.py | grep -n "formula\|Lmer\|fit(\|post_hoc\|df_crit\|groupby\|SA_score\]"
```

```
52:                formula = f"{physiology} ~ phase + (1 | VP)"
54:                model = pymer4.models.Lmer(formula, data=df_cond)
55:                model.fit(factors={"phase": ['Habituation', 'Test']}, summarize=False)
57:                estimates, contrasts = model.post_hoc(marginal_vars="phase", p_adjust="holm")
68:            df_crit = df_subset.copy()
69:            df_crit = df_crit.loc[df_crit["Condition"].isin(conditions)]
70:            df_crit = df_crit.rename(columns={dv: physiology})
71:            df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
73:            formula = f"{physiology} ~ phase + Condition + {SA_score} + " \
77:            model = pymer4.models.Lmer(formula, data=df_crit)
78:            model.fit(factors={"phase": ["Habituation", "Test"], "Condition": ["friendly", "unfriendly"]}, summarize=False)
91:            estimates, contrasts = model.post_hoc(marginal_vars="Condition", grouping_vars="phase", p_adjust="holm")
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && grep -n "^def " plot_behavior.py plot_gaze.py; f=plot_gaze.py; s=$(grep -n '^def plot_gaze_phase' $f | cut -d: -f1); sed -n "${s},$((s+40))p" $f; grep -n "formula\|fit(factors\|df_crit\[SA\|df_crit = \|df_lmm" $f | sed -n 1,40p
```

```
plot_behavior.py:31:def plot_time_rooms(df, SA_score="SPAI"):
plot_behavior.py:189:def plot_time_rooms_agents_static(df, save_path, SA_score="SPAI"):
plot_behavior.py:305:def plot_time_rooms_agents_static_diff(df, save_path, SA_score="SPAI"):
plot_behavior.py:476:def plot_time_test_rooms_agents_static_sad(df, SA_score="SPAI"):
plot_behavior.py:535:def plot_time_rooms_agents_static_diff_sad(df, SA_score="SPAI"):
plot_behavior.py:605:def plot_time_rooms_agents_dynamic(df, save_path, SA_score="SPAI"):
plot_behavior.py:719:def plot_time_test_look_agents_dynamic(df, save_path, SA_score="SPAI", only_visible=True):
plot_behavior.py:835:def plot_time_test_rooms_agents_dynamic_sad(df, SA_score="SPAI"):
plot_behavior.py:893:def plot_time_test_look_agents_dynamic_sad(df, SA_score="SPAI"):
plot_behavior.py:955:def plot_diff_duration(df, wave, SA_score="SPAI"):
plot_behavior.py:1019:def plot_interpersonal_distance(df, save_path, wave, dist="min", phase="Test", SA_score="SPAI", only_visible=False):
plot_behavior.py:1169:def plot_interpersonal_distance_sad(df, wave, dist="avg", phase="Test", SA_score="SPAI", only_visible=False):
plot_behavior.py:1256:def plot_interpersonal_distance_diff(df, save_path, dist="avg", SA_score="SPAI"):
plot_behavior.py:1430:def plot_interpersonal_distance_diff_sad(df, dist="avg", SA_score="SPAI"):
plot_behavior.py:1511:def plot_diff_distance(df, wave, SA_score="SPAI"):
plot_behavior.py:1577:def plot_clicks(df, save_path, SA_score="SPAI"):
plot_behavior.py:1698:def plot_clicks_sad(df, SA_score="SPAI"):
plot_behavior.py:1772:def plot_movement_single_plots(df, wave, SA_score="SPAI"):
plot_behavior.py:1879:def plot_movement_sad(df, filepath, SA_score="SPAI", cutoff=None):
plot_behavior.py:1979:def update_animation(num, data_hab, data_test, data_friendly, data_unfriendly, ax1, ax2, vp, spai, scalarMap):
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && sed -n 350,380p plot_gaze.py
```

```
positions=[pos[idx_condition]],
                   widths=0.8 * boxWidth)

        ax.errorbar(x=pos[idx_condition], y=np.mean(df_cond.loc[:, dv].values), yerr=sem(df_cond.loc[:, dv].values),
                    elinewidth=2, ecolor="dimgrey", marker="s", ms=6, mfc="dimgrey", mew=0)

    max = df_grouped[dv].max()
    if only_head:
        df_crit = df_grouped.copy()
    else:
        df_crit = df.reset_index(drop=True)
    df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
    df_crit = df_crit.rename(columns={dv: "gaze"})

    if only_head:
        formula = f"gaze ~ Condition + {SA_score} +" \
                  f"Condition:{SA_score} + (1 | VP)"

        model = pymer4.models.Lmer(formula, data=df_crit)
        model.fit(factors={"Condition": ["friendly", "unfriendly"]}, summarize=False)
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && sed -n 1256,1300p plot_behavior.py; sed -n 1019,1060p plot_behavior.py; grep -n "formula\|fit(factors\|df_crit\[SA_score\] = " plot_behavior.py | sed -n 1,80p
```

```
def plot_interpersonal_distance_diff(df, save_path, dist="avg", SA_score="SPAI"):
    # df = df_distance
    if dist == "avg":
        df_subset = df.groupby(["VP", "phase", "Condition"]).mean(numeric_only=True).reset_index()
        title = "Average"
    elif dist == "min":
        df_subset = df.groupby(["VP", "phase", "Condition"]).min(numeric_only=True).reset_index()
        title = "Minimum"
    df_subset = df_subset.drop(columns=SA_score)
    df_subset = df_subset.merge(df[["VP", SA_score]].drop_duplicates(subset="VP"), on="VP")

    conditions = ["friendly", "unfriendly"]
    phases = ['Habituation', 'Test']
    titles = ["Position of\nFriendly Agent", "Position of\nUnfriendly Agent"]
    df_subset = df_subset.loc[df_subset["Condition"].isin(conditions)]

    fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(6, 5))
    boxWidth = 1 / (len(conditions) + 1)

    for idx_condition, condition in enumerate(conditions):
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && sed -n 305,335p plot_behavior.py; sed -n 395,412p plot_behavior.py; sed -n 605,630p plot_behavior.py; sed -n 665,680p plot_behavior.py; sed -n 719,745p plot_behavior.py; sed -n 780,795p plot_behavior.py; sed -n 1577,1600p plot_behavior.py; sed -n 1640,1656p plot_behavior.py
```

```
def plot_time_rooms_agents_static_diff(df, save_path, SA_score="SPAI"):
    # df = df_events
    df_subset = df.loc[df["event"].str.contains("Habituation") | df["event"].str.contains("Test")]
    df_subset.loc[df_subset['event'].str.contains("Test"), "phase"] = "Test"
    df_subset.loc[df_subset['event'].str.contains("Habituation"), "phase"] = "Habituation"
    df_subset = df_subset.dropna(subset="duration")
    df_subset = df_subset.groupby(["VP", "phase", "Condition"]).sum(numeric_only=True).reset_index()
    df_subset = df_subset.drop(columns=SA_score)
    df_subset = df_subset.merge(df[["VP", SA_score]].drop_duplicates(subset="VP"), on="VP")

    conditions = ["friendly", "unfriendly"]
    df_subset = df_subset.loc[df_subset["Condition"].isin(conditions)]
    phases = ['Habituation', 'Test']
    titles = ["Room with Friendly Agent", "Room with Unfriendly Agent"]

    fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(6, 5))
    boxWidth = 1 / (len(conditions) + 1)

    for idx_condition, condition in enumerate(conditions):
        # idx_condition = 0
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Mon Dec 21 04:22:39 UTC 2026
```

**Agent calls Bash**

```bash
mkdir -p entries/gado-2025 && python3 - <<'EOF'
import json
for x in json.load(open('targets/osf.json'))['targets']:
    if x['id']=='mc85y':
        for f in x['files']:
            if f['path'].startswith('Aggregated'):
                print(f"    {f['path'].split('/',1)[1]!r}: ({f['download'].rstrip('/').split('/')[-1]!r}, {f['version']}, {f['size']}, {f['sha256']!r}),")
EOF
```

```
'Data-Wave1/Conditions.xlsx': ('u2sba', 1, 19613, '57421026bc18d11b81a0e57b5edbb3a1e0c64922d14caa89b4449d3632a841d0'),
    'Data-Wave1/walking_distance.csv': ('twdg7', 1, 23228, '372eb948d1f6080fd17d86b6a9dec876f83441ded5afcbf88aa3402b3e6022f2'),
    'Data-Wave1/distance_vh.csv': ('qxc4r', 2, 43922801, 'b887889265f69e908a4ecf2e3db58f416d4f7a106920b073493a5653bf8eb78e'),
    'Data-Wave1/scores_summary.csv': ('np7mh', 2, 25687, '94402ac99f9588c68c363774d6359894ca61b2f82f2637e788cd5e7dc8b19bb7'),
    'Data-Wave1/eda.csv': ('mqn4h', 1, 251434, 'feb5eb2e333c813c2ccff7f7693687632f0be1feb960a822a8bcabc4aeff4a59'),
    'Data-Wave1/events.csv': ('76nrq', 3, 237859, 'c80e3e6f3916fb9d675b3b85588be76a92d2fba28a642bfb0a6a6a22c54f14cb'),
    'Data-Wave1/eda_interaction.csv': ('4hkzf', 1, 1427673, '8f9f6f2d0f3283a4ed28f08e734fdca6eb96d8e46dd6bbaa5e1b604f4424df83'),
    'Data-Wave1/hr.csv': ('hk8ug', 1, 235492, 'df3d3b8e24c311d7b979241c203f63304d95227d34fa8a6daa01c91944a8d7d2'),
    'Data-Wave1/gaze.csv': ('zvhrj', 3, 433807, 'd759cf6827134445f0775d017a7706b74fdb1f987980ff92c2c8a9f2398e1983'),
    'Data-Wave1/hr_interaction.csv': ('pt9zx', 1, 1877093, '4265ff893d89a9f04d261ef31ab1cfca00313a05a1c0b2451edc1f7b8aa99f40'),
    'Data-Wave1/movement.csv': ('65a58160c585fd0d069ce74e', 1, 24038916, '8734a76982fadc00c2f1a6295cd14a14ad462e9da0fe45c1443478d8b9d74cfb'),
    'Data-Wave1/pupil.csv': ('4mkuv', 3, 225184, '1da49d9b07c98627ce4fde990a588cd408b4a3036ca6157b5f7d97d2704537df'),
    'Data-Wave1/ratings.csv': ('gw3c6', 2, 289996, 'f1215396e37a3b38d3557a20db387465eb6d57a19f2a6515f075dae564bce1bd'),
    'Data-Wave1/pupil_interaction.csv': ('mnfjt', 2, 2859510, '33ccf4c101e5e74f532dd5f24ebc4359bb5a27003bfdfe59192ad811c9050d74'),
    'Data-Wave2/eda.csv': ('ykxdg', 1, 413013, '1073e124d05783e9db8c72629a73920c3f92af24ad6c880ccdc5c5629a520cd2'),
    'Data-Wave2/events.csv': ('6q2ka', 2, 464953, '32aae1c887d728c867c831a206b725c722db7117cde2daa4e085e2e0d7eee80b'),
    'Data-Wave2/Conditions.xlsx
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && python - <<'EOF'
import json, urllib.request
from load import T
def get(u): return json.load(urllib.request.urlopen(u))
p=get('https://api.osf.io/v2/nodes/mc85y/files/')
seen={}
def walk(u,prov):
    while u:
        d=get(u)
        for x in d['data']:
            a=x['attributes']
            if a['kind']=='folder': walk(x['relationships']['files']['links']['related']['href'],prov)
            else: seen[(prov,a['materialized_path'])]=(a['size'],a.get('current_version'),(a['extra'].get('hashes') or {}).get('sha256'))
        u=d['links'].get('next')
for x in p['data']:
    prov=x['attributes'].get('provider') or x['attributes'].get('name'); print(prov)
    walk(x['relationships']['files']['links']['related']['href'],prov)
ok=0
for (prov,mp),(s,v,h) in seen.items():
    path=(mp.lstrip('/') if prov=='osfstorage' else prov+mp)
    t=T.get(path)
    if not t: print('NEW',prov,mp); continue
    if prov=='osfstorage' and (t['version']!=v or t['sha256']!=h): print('DIFF',path,v,t['version'])
    else: ok+=1
print('match',ok,'of',len(seen),'target',len(T))
EOF
```

```
osfstorage
github
match 54 of 54 target 54
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "entries/gado-2025/vsc.py",
 "content": "\"\"\"Loading and statistics for Gado & Gamer (2025) on OSF:mc85y (\"Virtual Social Conditioning\").\n\nThe project's aggregated data are semicolon-separated tables, one folder per experiment\n(Data-Wave1 is Experiment 1, Data-Wave2 is Experiment 2). Each file is read from OSF Storage at the\nversion pinned below (the current version on 2026-12-21, as in targets/osf.json), streamed into\nmemory, and its SHA-256 is checked before use.\n\nStatistics. The paper fits linear mixed models in Pymer4 (lme4) with a random intercept per\nparticipant and reports type III F-tests with orthogonal polynomial contrasts and Satterthwaite\ndegrees of freedom (Methods, Statistical analyses, paragraph 1). R is not available in the\nentry's environment, so `lmm` implements that model here:\n- REML fit of y = X b + u_participant + e, parameterised as lme4 does (theta = sd_u / sigma, sigma).\n- Factors are coded with R's contr.poly (orthogonal polynomial contrasts, the paper's choice);\n  continuous covariates are z-scored over the rows entering the model, as the paper's code does\n  (plot_ratings.py, plot_gaze.py, plot_behavior.py, plot_physio.py: `(x - x.mean()) / x.std()`).\n- A term's F-test is the joint Wald test of its coefficients, which with these sum-to-zero codes\n  is lmerTest's type III test. Denominator df follow lmerTest's Satterthwaite method: the\n  covariance of (theta, sigma) is twice the inverse Hessian of the REML deviance, the gradient\n  of the contrast variance is taken numerically, and multi-df terms use lmerTest's\n  eigen-decomposition (contestMD).\n- Post-hoc contrasts (supplement) are Satterthwaite t-tests of differences of estimated marginal\n  means at the covariate mean (0 after z-scoring), Holm-adjusted within each family, as\n  pymer4's post_hoc(p_adjust=\"holm\") does through emmeans. emmeans may use Kenward-Roger df\n  where pbkrtest is installed; Satterthwaite is used here (a standard choice; it changes df only\n  slightly).\n\nCluster-based permutation tests (acquisition-phase physiology) follow the Methods (Statistical\nanalyses, paragraph 3) and plot_physio.py (calculate_cluster_length,\nnull_distribution_cluster_length): 10 Hz samples from 0 to 5 s after interaction onset\n(plot_physio_acq, `df[\"time\"] <= 5`), a test at every time point, clusters of consecutive\np < .05, cluster size as length in samples, the null distribution of the longest cluster per\neffect over 1000 permutations that shuffle condition within participant and SPAI across\nparticipants, a cluster significant when 1 - percentileofscore(null, length)/100 < .05.\nTwo per-time-point models (claims file, acq-hr-exp1):\n- reading (b), judged: the repeated-measures ANCOVA the Methods name. For participants with both\n  conditions it is computed in closed form (condition and condition x SPAI from the paired\n  differences regressed on SPAI, SPAI from the participant means regressed on SPAI, df n - 2),\n  which equals the random-intercept LMM F for complete pairs when the participant variance is not\n  at zero (`rm_ancova`). `lmm_timepoint` fits the LMM itself for the skin conductance variant\n  where some participants have one interaction.\n- reading (a), variant: the code's perform_rmANCOVA, statsmodels OLS of\n  `dv ~ C(condition) * SPAI + (1|VP)` with type II sums of squares, where patsy evaluates\n  `(1|VP)` as the bitwise OR of 1 and the participant number, a numeric regressor.\n\"\"\"\nimport hashlib\nimport io\n\nimport fsspec\nimport numpy as np\nimport pandas as pd\nfrom scipy import optimize, stats\n\nOSF = \"https://osf.io/download/{}/?version={}\"\n# path in \"Aggregated Data/\": (download id, version, size in bytes, sha256), from targets/osf.json\nFILES = {\n    'Data-Wave1/walking_distance.csv': ('twdg7', 1, 23228, '372eb948d1f6080fd17d86b6a9dec876f83441ded5afcbf88aa3402b3e6022f2'),\n    'Data-Wave1/distance_vh.csv': ('qxc4r', 2, 43922801, 'b887889265f69e908a4ecf2e3db58f416d4f7a106920b073493a5653bf8eb78e'),\n    'Data-Wave1/scores_summary.csv': ('np7mh', 2, 25687, '94402ac99f9588c68c363774d6359894ca61b2f82f2637e788cd5e7dc8b19bb7'),\n    'Data-Wave1/eda.csv': ('mqn4h', 1, 251434, 'feb5eb2e333c813c2ccff7f7693687632f0be1feb960a822a8bcabc4aeff4a59'),\n    'Data-Wave1/events.csv': ('76nrq', 3, 237859, 'c80e3e6f3916fb9d675b3b85588be76a92d2fba28a642bfb0a6a6a22c54f14cb'),\n    'Data-Wave1/eda_interaction.csv': ('4hkzf', 1, 1427673, '8f9f6f2d0f3283a4ed28f08e734fdca6eb96d8e46dd6bbaa5e1b604f4424df83'),\n    'Data-Wave1/hr.csv': ('hk8ug', 1, 235492, 'df3d3b8e24c311d7b979241c203f63304d95227d34fa8a6daa01c91944a8d7d2'),\n    'Data-Wave1/gaze.csv': ('zvhrj', 3, 433807, 'd759cf6827134445f0775d017a7706b74fdb1f987980ff92c2c8a9f2398e1983'),\n    'Data-Wave1/hr_interaction.csv': ('pt9zx', 1, 1877093, '4265ff893d89a9f04d261ef31ab1cfca00313a05a1c0b2451edc1f7b8aa99f40'),\n    'Data-Wave1/pupil.csv': ('4mkuv', 3, 225184, '1da49d9b07c98627ce4fde990a588cd408b4a3036ca6157b5f7d97d2704537df'),\n    'Data-Wave1/ratings.csv': ('gw3c6', 2, 289996, 'f1215396e37a3b38d3557a20db387465eb6d57a19f2a6515f075dae564bce1bd'),\n    'Data-Wave1/pupil_interaction.csv': ('mnfjt', 2, 2859510, '33ccf4c101e5e74f532dd5f24ebc4359bb5a27003bfdfe59192ad811c9050d74'),\n    'Data-Wave2/eda.csv': ('ykxdg', 1, 413013, '1073e124d05783e9db8c72629a73920c3f92af24ad6c880ccdc5c5629a520cd2'),\n    'Data-Wave2/events.csv': ('6q2ka', 2, 464953, '32aae1c887d728c867c831a206b725c722db7117cde2daa4e085e2e0d7eee80b'),\n    'Data-Wave2/gaze.csv': ('3xr4y', 3, 497143, '265dc9196ccfab63d551fc0343c70fbfe68ca8d1f96be2577351b6035b6055c3'),\n    'Data-Wave2/distance_vh.csv': ('m2aqv', 1, 24684799, 'bc11b0289be0b9248194bedd22058065ae567b1c2c598a8b68701e85b748fff8'),\n    'Data-Wave2/eda_interaction.csv': ('6rt8p', 1, 8108509, '27c76b49126b0723fd4843589dad816acb96cc0f81ad2abca900d5459352acf5'),\n    'Data-Wave2/hr.csv': ('anfqw', 1, 399537, '43f1b2b3acdffdd22382a17a367f8166272d9bbebd20594705496fcbbd5ccde0'),\n    'Data-Wave2/hr_interaction.csv': ('64h7x', 1, 5247493, '6f76db33898cc795d2411b0ea53f0b9f8d7941ae1b57ebb3e20f0eb78593d39f'),\n    'Data-Wave2/scores_summary.csv': ('aph8e', 2, 29399, '65ae411993285c3666aa9fa581b408223d8ee93aab888b4db393c119019feba6'),\n    'Data-Wave2/walking_distance.csv': ('ca4vz', 1, 26369, 'e34afda74cd1f98b638f1bf234d98a0a223cfc9ea730b3fd64a727303b855fef'),\n    'Data-Wave2/pupil.csv': ('x9q7s', 3, 407517, '7a28b96955db5a11de195c2e38d936e4bd9a8d61027e13004b0bb02c6860577c'),\n    'Data-Wave2/pupil_interaction.csv': ('uhcvk', 2, 7457851, '5071ab68533d47e4c01dbc838f7ff629f39c35dce7d5684201038b05fd5a90cd'),\n    'Data-Wave2/ratings.csv': ('mr768', 2, 335690, 'd104d36e8ec066e35b9a92a21abde160e9b52ed5b0f2d75699be66db6fd26e78'),\n}\n\n# The scale and identity columns kept from each file; the tables repeat every questionnaire score\n# on every row, and only SPAI (the paper's social anxiety measure) and age are used here.\nKEEP_SCORES = [\"SPAI\", \"age\", \"gender\"]\n\n\ndef read_bytes(path):\n    \"\"\"Read one file at its pinned version into memory and check its SHA-256.\"\"\"\n    fid, version, size, sha = FILES[path]\n    with fsspec.filesystem(\"http\").open(OSF.format(fid, version), block_size=2**20, size=size) as fh:\n        data = fh.read()\n    got = hashlib.sha256(data).hexdigest()\n    if got != sha:\n        raise ValueError(f\"{path}: sha256 {got} differs from the target list's {sha}\")\n    return data\n\n\ndef load(wave, name, usecols=None):\n    \"\"\"One table of one experiment (wave 1 or 2), e.g. load(1, \"ratings\").\"\"\"\n    data = read_bytes(f\"Data-Wave{wave}/{name}.csv\")\n    return pd.read_csv(io.BytesIO(data), sep=\";\", decimal=\".\", usecols=usecols, low_memory=False)\n\n\ndef zscore(x):\n    \"\"\"(x - mean) / sd with ddof 1, as pandas .std() in the paper's code.\"\"\"\n    x = np.asarray(x, float)\n    return (x - x.mean()) / x.std(ddof=1)\n\n\n# ---------------------------------------------------------------- linear mixed model ----------\n\ndef contr_poly(k):\n    \"\"\"R's contr.poly(k): orthonormal polynomial contrasts, columns linear, quadratic, ...\"\"\"\n    x = np.arange(1, k + 1, dtype=float)\n    X = np.vander(x - x.mean(), k, increasing=True)\n    Q, _ = np.linalg.qr(X)\n    Q = Q[:, 1:] * np.sign(Q[-1, 1:])  # R's sign convention: increasing contrasts end positive\n    return Q\n\n\ndef design(df, factors, covariates, terms):\n    \"\"\"Fixed-effects design matrix.\n\n    factors: {column: [levels in order]}, coded with contr.poly.\n    covariates: list of numeric columns, z-scored over the rows given.\n    terms: list of terms, each a tuple of column names (main effects and interactions).\n    Returns X and a dict {term name: column indices}.\n    \"\"\"\n    codes = {}\n    for f, levels in factors.items():\n        C = contr_poly(len(levels))\n        idx = df[f].map({lv: i for i, lv in enumerate(levels)})\n        if idx.isna().any():\n            raise ValueError(f\"{f} has values outside {levels}\")\n        codes[f] = C[idx.to_numpy(int)]\n    for c in covariates:\n        codes[c] = zscore(df[c].to_numpy(float))[:, None]\n    cols = [np.ones((len(df), 1))]\n    index = {}\n    start = 1\n    for term in terms:\n        block = np.ones((len(df), 1))\n        for name in term:\n            m = codes[name]\n            block = np.einsum(\"ni,nj->nij\", block, m).reshape(len(df), -1)\n        cols.append(block)\n        index[\":\".join(term)] = list(range(start, start + block.shape[1]))\n        start += block.shape[1]\n    return np.hstack(cols), index\n\n\nclass LMM:\n    \"\"\"Random-intercept LMM fitted by REML, with Satterthwaite tests (lmerTest's method).\"\"\"\n\n    def __init__(self, y, X, groups):\n        self.y = np.asarray(y, float)\n        self.X = np.asarray(X, float)\n        g = pd.factorize(np.asarray(groups))[0]\n        self.Z = np.zeros((len(g), g.max() + 1))\n        self.Z[np.arange(len(g)), g] = 1.0\n        self.ZZ = self.Z @ self.Z.T\n        self.n, self.p = self.X.shape\n        self._fit()\n\n    def _gls(self, theta):\n        H = np.eye(self.n) + theta**2 * self.ZZ\n        Hi = np.linalg.inv(H)\n        XtHiX = self.X.T @ Hi @ self.X\n        beta = np.linalg.solve(XtHiX, self.X.T @ Hi @ self.y)\n        r = self.y - self.X @ beta\n        return H, Hi, XtHiX, beta, r\n\n    def deviance(self, theta, sigma):\n        \"\"\"REML deviance (-2 log restricted likelihood) at (theta, sigma).\"\"\"\n        H, Hi, XtHiX, beta, r = self._gls(theta)\n        s2 = sigma**2\n        _, ldH = np.linalg.slogdet(H)\n        _, ldX = np.linalg.slogdet(XtHiX / s2)\n        return (self.n * np.log(s2) + ldH + ldX + (r @ Hi @ r) / s2\n                + (self.n - self.p) * np.log(2 * np.pi))\n\n    def _profile(self, theta):\n        H, Hi, XtHiX, beta, r = self._gls(theta)\n        s2 = (r @ Hi @ r) / (self.n - self.p)\n        return self.deviance(theta, np.sqrt(s2))\n\n    def _fit(self):\n        res = optimize.minimize_scalar(self._profile, bounds=(0.0, 20.0), method=\"bounded\",\n                                       options={\"xatol\": 1e-9})\n        theta = res.x\n        if self._profile(0.0) <= res.fun:\n            theta = 0.0\n        H, Hi, XtHiX, beta, r = self._gls(theta)\n        self.theta = theta\n        self.sigma = np.sqrt((r @ Hi @ r) / (self.n - self.p))\n        self.beta = beta\n        self.vcov = self.sigma**2 * np.linalg.inv(XtHiX)\n        # covariance of (theta, sigma): 2 * inverse Hessian of the REML deviance (lmerTest)\n        h = np.array([1e-4, 1e-4 * max(self.sigma, 1e-8)])\n        vp = np.array([theta, self.sigma])\n        Hs = np.zeros((2, 2))\n        f0 = self.deviance(*vp)\n        for i in range(2):\n            for j in range(2):\n                if i == j:\n                    e = np.zeros(2); e[i] = h[i]\n                    Hs[i, i] = (self.deviance(*(vp + e)) - 2 * f0 + self.deviance(*(vp - e))) / h[i]**2\n                else:\n                    ei = np.zeros(2); ei[i] = h[i]\n                    ej = np.zeros(2); ej[j] = h[j]\n                    Hs[i, j] = (self.deviance(*(vp + ei + ej)) - self.deviance(*(vp + ei - ej))\n                                - self.deviance(*(vp - ei + ej)) + self.deviance(*(vp - ei - ej))) / (4 * h[i] * h[j])\n        self.A = 2 * np.linalg.pinv(Hs)\n        self._h = h\n\n    def _vcov_at(self, theta, sigma):\n        H = np.eye(self.n) + theta**2 * self.ZZ\n        Hi = np.linalg.inv(H)\n        return sigma**2 * np.linalg.inv(self.X.T @ Hi @ self.X)\n\n    def _df(self, l):\n        \"\"\"Satterthwaite df of the contrast l'beta.\"\"\"\n        vp = np.array([self.theta, self.sigma])\n        g = np.zeros(2)\n        for i in range(2):\n            e = np.zeros(2); e[i] = self._h[i]\n            g[i] = (l @ self._vcov_at(*(vp + e)) @ l - l @ self._vcov_at(*(vp - e)) @ l) / (2 * self._h[i])\n        v = l @ self.vcov @ l\n        denom = g @ self.A @ g\n        return 2 * v**2 / denom if denom > 0 else np.inf\n\n    def ftest(self, L):\n        \"\"\"F-test of L beta = 0 (lmerTest contestMD). Returns F, numerator df, denominator df, p.\"\"\"\n        L = np.atleast_2d(np.asarray(L, float))\n        q = L.shape[0]\n        Lb = L @ self.beta\n        if q == 1:\n            l = L[0]\n            F = Lb[0]**2 / (l @ self.vcov @ l)\n            df = self._df(l)\n            return F, 1, df, stats.f.sf(F, 1, df)\n        VL = L @ self.vcov @ L.T\n        d, P = np.linalg.eigh(VL)\n        PL = P.T @ L\n        t2 = (P.T @ Lb)**2 / d\n        F = t2.sum() / q\n        nu = np.array([self._df(row) for row in PL])\n        E = np.sum(nu[nu > 2] / (nu[nu > 2] - 2))\n        df = 2 * E / (E - q) if E > q else np.nan\n        return F, q, df, stats.f.sf(F, q, df)\n\n    def ttest(self, l):\n        \"\"\"t-test of l'beta = 0: estimate, t, df, two-sided p.\"\"\"\n        l = np.asarray(l, float)\n        est = l @ self.beta\n        se = np.sqrt(l @ self.vcov @ l)\n        df = self._df(l)\n        t = est / se\n        return est, t, df, 2 * stats.t.sf(abs(t), df)\n\n\ndef lmm(df, dv, factors=None, covariates=(\"SPAI\",), terms=None, group=\"VP\"):\n    \"\"\"Fit dv ~ terms + (1 | group) and return (model, anova table, design index).\n\n    terms default to the full factorial of factors and covariates.\n    \"\"\"\n    import itertools\n    factors = dict(factors or {})\n    covariates = list(covariates)\n    names = list(factors) + covariates\n    if terms is None:\n        terms = [c for k in range(1, len(names) + 1) for c in itertools.combinations(names, k)]\n    df = df.dropna(subset=[dv]).reset_index(drop=True)\n    X, index = design(df, factors, covariates, terms)\n    model = LMM(df[dv].to_numpy(float), X, df[group].to_numpy())\n    rows = []\n    for name, cols in index.items():\n        L = np.zeros((len(cols), X.shape[1]))\n        for i, c in enumerate(cols):\n            L[i, c] = 1\n        F, q, ddf, p = model.ftest(L)\n        rows.append({\"term\": name, \"F\": F, \"NumDF\": q, \"DenDF\": ddf, \"p\": p})\n    table = pd.DataFrame(rows).set_index(\"term\")\n    model.data = df\n    model.index = index\n    model.factors = factors\n    model.covariates = covariates\n    model.terms = terms\n    return model, table, index\n\n\ndef emm_contrast(model, factor, a, b, at=None):\n    \"\"\"Satterthwaite t-test of the difference of estimated marginal means a - b of `factor`,\n    within the levels given in `at` ({other factor: level}), averaging over the remaining\n    factors, with covariates at 0 (their mean after z-scoring).\"\"\"\n    at = at or {}\n    cell = {}\n    for f, levels in model.factors.items():\n        C = contr_poly(len(levels))\n        if f == factor:\n            cell[f] = (C[levels.index(a)], C[levels.index(b)])\n        elif f in at:\n            v = C[levels.index(at[f])]\n            cell[f] = (v, v)\n        else:\n            v = C.mean(axis=0)\n            cell[f] = (v, v)\n    for c in model.covariates:\n        cell[c] = (np.zeros(1), np.zeros(1))\n    vecs = []\n    for side in (0, 1):\n        parts = [np.ones(1)]\n        for term in model.terms:\n            block = np.ones(1)\n            for name in term:\n                block = np.outer(block, cell[name][side]).ravel()\n            parts.append(block)\n        vecs.append(np.concatenate(parts))\n    return model.ttest(vecs[0] - vecs[1])\n\n\ndef holm(pvals):\n    p = np.asarray(pvals, float)\n    order = np.argsort(p)\n    m = len(p)\n    adj = np.empty(m)\n    running = 0\n    for rank, i in enumerate(order):\n        running = max(running, min(1, (m - rank) * p[i]))\n        adj[i] = running\n    return adj\n\n\n# ---------------------------------------------------------------- cluster permutation ---------\n\ndef clusters(p, alpha=0.05):\n    \"\"\"Runs of consecutive p < alpha: list of (start, end, length) in samples (end exclusive).\"\"\"\n    out = []\n    start = None\n    for i, sig in enumerate(np.asarray(p) < alpha):\n        if sig and start is None:\n            start = i\n        if not sig and start is not None:\n            out.append((start, i, i - start)); start = None\n    if start is not None:\n        out.append((start, len(p), len(p) - start))\n    return out\n\n\ndef rm_ancova(Yf, Yu, s):\n    \"\"\"Repeated-measures ANCOVA at every time point, participants with both conditions.\n\n    Yf, Yu: arrays (participants, time) for friendly and unfriendly; s: SPAI per participant\n    (z-scored inside). Returns p-values (3, time) for condition, SPAI, condition x SPAI, and the\n    F values. Condition and its interaction come from the paired difference regressed on SPAI\n    (intercept and slope), SPAI from the participant mean regressed on SPAI; df n - 2 each.\n    \"\"\"\n    s = zscore(s)\n    n = len(s)\n    Xd = np.column_stack([np.ones(n), s])\n    XtXi = np.linalg.inv(Xd.T @ Xd)\n    out_F = []\n    for y in (Yu - Yf, (Yu + Yf) / 2):\n        b = XtXi @ Xd.T @ y\n        r = y - Xd @ b\n        s2 = (r**2).sum(axis=0) / (n - 2)\n        se = np.sqrt(np.outer(np.diag(XtXi), s2))\n        out_F.append((b / se)**2)\n    F = np.vstack([out_F[0][0], out_F[1][1], out_F[0][1]])\n    return stats.f.sf(F, 1, n - 2), F\n\n\ndef code_ols_p(df, dv):\n    \"\"\"The code's perform_rmANCOVA at one time point (reading (a)): OLS with\n    C(condition) * SPAI + (VP | 1) as a numeric term, type II sums of squares.\"\"\"\n    import statsmodels.api as sm\n    from statsmodels.formula.api import ols\n    d = df.assign(vpor=df[\"VP\"].astype(int) | 1)\n    m = ols(f\"{dv} ~ C(condition) * SPAI + vpor\", data=d).fit()\n    a = sm.stats.anova_lm(m, typ=2)\n    return np.array([a.loc[\"C(condition)\", \"PR(>F)\"], a.loc[\"SPAI\", \"PR(>F)\"],\n                     a.loc[\"C(condition):SPAI\", \"PR(>F)\"]])\n"
}
```

```
File created successfully at: entries/gado-2025/vsc.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && cat > t1.py <<'EOF'
import sys, time; sys.path.insert(0,'entries/gado-2025')
import vsc, numpy as np, pandas as pd
for w in (1,2):
    r=vsc.load(w,'ratings')
    print(w, r.VP.nunique(), r.Phase.unique(), r.Criterion.unique(), r.Condition.unique())
    for crit in ["Likeability","Fear","Anger","Attractiveness","Behavior"]:
        d=r[(r.Criterion==crit)&r.Condition.isin(['friendly','unfriendly'])]
        t=time.time()
        m,tab,_=vsc.lmm(d,'Value',{'Condition':['friendly','unfriendly']})
        print(crit,len(d), round(time.time()-t,2)); print(tab.round(3).to_string())
        print(d.groupby('Condition').Value.mean().round(1).to_dict(), 'theta',round(m.theta,3))
EOF
python t1.py
```

```
1 48 <StringArray>
['Orientation', 'Habituation', 'Test']
Length: 3, dtype: str <StringArray>
['wellbeing', 'Likeability', 'Fear', 'Anger', 'Attractiveness', 'Behavior']
Length: 6, dtype: str <StringArray>
[nan, 'unfriendly', 'friendly', 'neutral', 'unknown']
Length: 5, dtype: str
Likeability 96 0.02
                      F  NumDF  DenDF      p
term                                        
Condition       209.536      1   46.0  0.000
SPAI              2.517      1   46.0  0.119
Condition:SPAI    0.567      1   46.0  0.455
{'friendly': 70.5, 'unfriendly': 18.1} theta 0.176
Fear 96 0.01
                     F  NumDF  DenDF      p
term                                       
Condition       48.039      1   46.0  0.000
SPAI             7.157      1   46.0  0.010
Condition:SPAI   2.759      1   46.0  0.103
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && cat > t2.py <<'EOF'
import sys, time; sys.path.insert(0,'entries/gado-2025')
import vsc, numpy as np, pandas as pd
for w in (1,2):
    g=vsc.load(w,'gaze')
    print(w, g.VP.nunique(), g.Phase.unique().tolist(), g.ROI.unique().tolist(), g.Condition.unique().tolist(), g.groupby('Phase').size().to_dict())
    for ph in ['Acquisition','Test']:
        d=g[(g.Phase==ph)&g.Condition.isin(['friendly','unfriendly'])]
        for dv in ['Gaze Proportion','Switches']:
            dd=d.rename(columns={dv:'y'})
            m,tab,_=vsc.lmm(dd,'y',{'Condition':['friendly','unfriendly'],'ROI':['head','body']})
            print(w,ph,dv,len(dd)); print(tab.round(3).to_string())
            print(dd.groupby(['Condition','ROI']).y.mean().round(3).to_dict())
EOF
python t2.py
```

```
1 48 ['Test', 'Acquisition', 'FriendlyInteraction', 'UnfriendlyInteraction', 'NeutralInteraction'] ['head', 'body'] ['unfriendly', 'unknown', 'friendly', 'neutral'] {'Acquisition': 384, 'FriendlyInteraction': 384, 'NeutralInteraction': 384, 'Test': 384, 'UnfriendlyInteraction': 384}
1 Acquisition Gaze Proportion 192
                          F  NumDF  DenDF      p
term                                            
Condition             9.017      1  184.0  0.003
ROI                 254.713      1  184.0  0.000
SPAI                  0.003      1  184.0  0.958
Condition:ROI         0.196      1  184.0  0.658
Condition:SPAI        0.020      1  184.0  0.888
ROI:SPAI              0.004      1  184.0  0.949
Condition:ROI:SPAI    1.787      1  184.0  0.183
{('friendly', 'body'): 0.068, ('friendly', 'head'): 0.21, ('unfriendly', 'body'): 0.092, ('unfriendly', 'head'): 0.242}
1 Acquisition Switches 192
                         F  NumDF  DenDF      p
term                                           
Condition           15.213      1  138.0  0.000
ROI                 19.961      1  138.0  0.000
SPAI                 3.781      1   46.0  0.058
Condition:ROI        0.322      1  138.0  0.571
Condition:SPAI       1.199      1  138.0  0.275
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && cat > t3.py <<'EOF'
import sys, time, resource; sys.path.insert(0,'entries/gado-2025')
import vsc, numpy as np, pandas as pd
F2={'Condition':['friendly','unfriendly']}
for w in (1,2):
    t=time.time()
    d=vsc.load(w,'distance_vh',usecols=['VP','time','phase','event','Condition','distance','SPAI'])
    print(w,'load',round(time.time()-t,1), d.shape, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'MB')
    print(d.phase.value_counts().to_dict()); print(d.event.value_counts().head(40).to_dict()); print(d.Condition.value_counts(dropna=False).to_dict(), d.VP.nunique())
    print(d.distance.describe().round(2).to_dict())
    if w==1:
        s=d[d.Condition.isin(['friendly','unfriendly'])].groupby(['VP','phase','Condition']).agg(distance=('distance','min'),SPAI=('SPAI','first')).reset_index()
        print(s.groupby(['phase','Condition']).distance.agg(['count','mean']).round(3))
        m,tab,_=vsc.lmm(s,'distance',{'phase':['Habituation','Test'],**F2}); print(tab.round(3))
    else:
        a=d[d.event.str.contains('Test')&d.event.str.contains('Vis')]
        a=a[~(a.event.str.contains('Friendly')&a.event.str.contains('Unfriendly'))]
        a=a[~(a.event.str.contains('Neutral')|a.event.str.contains('Unknown'))]
        for name,x in [('a',a),('vis',a[~a.event.str.contains('Actor')]),('b',d[d.phase.str.contains('Test')])]:
            s=x[x.Condition.isin(['friendly','unfriendly'])].groupby(['VP','Condition']).agg(distance=('distance','min'),SPAI=('SPAI','first')).reset_index()
            m,tab,_=vsc.lmm(s,'distance',F2); print(name,len(s), s.groupby('Condition').distance.mean().round(3).to_dict()); print(tab.round(3))
EOF
python t3.py
```

```
1 load 3.5 (173276, 7) 302 MB
{'Habituation': 86878, 'Test': 86398}
{'Test_Office': 34248, 'Habituation_Office': 33794, 'Test_FriendlyRoom': 27126, 'Habituation_FriendlyRoom': 27120, 'Habituation_UnfriendlyRoom': 25964, 'Test_UnfriendlyRoom': 21604, 'Test_FriendlyWasClicked': 1980, 'Test_UnfriendlyWasClicked': 1380, 'Test_UnknownWasClicked': 30, 'Test_NeutralWasClicked': 30}
{'friendly': 86638, 'unfriendly': 86638} 48
{'count': 173276.0, 'mean': 7.22, 'std': 3.67, 'min': 0.02, '25%': 4.05, '50%': 6.9, '75%': 10.38, 'max': 15.52}
                        count   mean
phase       Condition               
Habituation friendly       48  1.591
            unfriendly     48  1.602
Test        friendly       48  2.222
            unfriendly     48  2.746
                           F  NumDF  DenDF      p
term                                             
phase                 30.754      1  138.0  0.000
Condition              2.790      1  138.0  0.097
SPAI                   1.609      1   46.0  0.211
phase:Condition        2.578      1  138.0  0.111
phase:SPAI             0.073      1  138.0  0.787
Condition:SPAI         0.906      1  138.0  0.343
phase:Condition:SPAI   5.086      1  138.0  0.026
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && cat > t4.py <<'EOF'
import sys, time, resource; sys.path.insert(0,'entries/gado-2025')
import vsc, numpy as np, pandas as pd
F2={'Condition':['friendly','unfriendly']}
for w in (1,2):
    e=vsc.load(w,'events',usecols=['VP','timestamp','event','Condition','duration','SPAI'])
    print(w,e.shape,e.VP.nunique()); print(e.event.value_counts().to_dict())
    sp=e[['VP','SPAI']].drop_duplicates('VP')
    if w==1:
        x=e[~e.VP.isin([11,55,63])]
        s=x[x.event.str.contains('Habituation')|x.event.str.contains('Test')].copy()
        s['phase']=np.where(s.event.str.contains('Test'),'Test','Habituation')
        s=s.dropna(subset=['duration']).groupby(['VP','phase','Condition']).duration.sum().reset_index().merge(sp,on='VP')
        s=s[s.Condition.isin(['friendly','unfriendly'])]
        print(len(s), s.VP.nunique()); m,tab,_=vsc.lmm(s,'duration',{'phase':['Habituation','Test'],**F2}); print(tab.round(3))
        c=e[e.event.str.contains('Clicked')].groupby(['VP','Condition']).event.count().rename('click_count').reset_index()
        base=pd.concat([sp.assign(Condition='friendly'),sp.assign(Condition='unfriendly')])
        c=base.merge(c,on=['VP','Condition'],how='left').fillna({'click_count':0})
        print(c.groupby('Condition').click_count.agg(['mean','sum']))
        m,tab,_=vsc.lmm(c,'click_count',F2); print(tab.round(3))
    else:
        s=e[e.event.str.contains('Test')&e.event.str.contains('With')].dropna(subset=['duration']).groupby(['VP','Condition']).duration.sum().reset_index().merge(sp,on='VP')
        print(len(s), s.Condition.value_counts().to_dict()); m,tab,_=vsc.lmm(s[s.Condition.isin(['friendly','unfriendly'])],'duration',F2); print(tab.round(3))
        t=e[e.event.str.contains('Test')&e.event.str.contains('Vis')&~e.event.str.contains('Actor')]
        t=t[~(t.event.str.contains('Friendly')&t.event.str.contains('Unfriendly'))]
        t=t[~(t.event.str.contains('Neutral')|t.event.str.contains('Unknown'))]
        t=t.dropna(subset=['duration']).groupby(['VP','Condition']).duration.sum().reset_index().merge(sp,on='VP')
        print(len(t), t.groupby('Condition').duration.mean().round(2).to_dict()); m,tab,_=vsc.lmm(t,'duration',F2); print(tab.round(3))
EOF
python t4.py
```

```
1 (1030, 6) 48
{'Test_Office': 162, 'Test_LivingRoom': 125, 'Test_DiningRoom': 125, 'Habituation_Office': 116, 'Test_FriendlyWasClicked': 69, 'Habituation_LivingRoom': 50, 'Orientation': 48, 'Start_Acquisition': 48, 'FriendlyInteraction': 48, 'UnfriendlyInteraction': 48, 'NeutralInteraction': 48, 'resting state': 47, 'Habituation_DiningRoom': 47, 'Test_UnfriendlyWasClicked': 47, 'Test_UnknownWasClicked': 1, 'Test_NeutralWasClicked': 1}
171 45
                          F  NumDF  DenDF      p
term                                            
phase                 1.106      1  163.0  0.294
Condition             1.369      1  163.0  0.244
SPAI                  1.182      1  163.0  0.279
phase:Condition       0.713      1  163.0  0.400
phase:SPAI            0.004      1  163.0  0.952
Condition:SPAI        0.007      1  163.0  0.932
phase:Condition:SPAI  1.566      1  163.0  0.213
                mean   sum
Condition                 
friendly    1.437500  69.0
unfriendly  0.979167  47.0
                     F  NumDF  DenDF      p
term                                       
Condition       11.704      1   46.0  0.001
SPAI             0.174      1   46.0  0.679
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && cat > t5.py <<'EOF'
import sys, time, resource; sys.path.insert(0,'entries/gado-2025')
import vsc, numpy as np, pandas as pd
for w in (1,2):
    s=vsc.load(w,'scores_summary')
    print(w, s.shape, list(s.columns))
    print(s.exclude.value_counts().to_dict(), s.gender.value_counts().to_dict())
    k=s[~s.exclude]; print(len(k), k.age.mean().round(2), k.age.std().round(2), k.age.min(), k.age.max(), k.gender.value_counts().to_dict())
    print('IDs',sorted(s.ID)); print('excluded',sorted(s[s.exclude].ID))
    r=vsc.load(w,'ratings',usecols=['VP','SPAI','age']).drop_duplicates('VP')
    m=r.merge(k[['ID','SPAI','age']],left_on='VP',right_on='ID',how='outer',indicator=True)
    print(m._merge.value_counts().to_dict(), (m.SPAI_x-m.SPAI_y).abs().max())
EOF
python t5.py
```

```
1 (59, 52) ['ID', 'age', 'gender', 'handedness', 'motivation', 'tiredness', 'purpose', 'variables', 'SSQ-pre', 'SSQ-pre-N', 'SSQ-pre-O', 'SSQ-pre-D', 'SSQ-post', 'SSQ-post-N', 'SSQ-post-O', 'SSQ-post-D', 'SSQ-diff', 'SSQ-diff-N', 'SSQ-diff-O', 'SSQ-diff-D', 'IPQ', 'IPQ-SP', 'IPQ-ER', 'IPQ-INV', 'MPS-PP', 'MPS-SocP', 'MPS-SelfP', 'VAS_start_anxiety', 'VAS_start_nervous', 'VAS_start_distress', 'VAS_start_stress', 'VAS_end_anxiety', 'VAS_end_nervous', 'VAS_end_distress', 'VAS_end_stress', 'ASI3', 'ASI3-PC', 'ASI3-CC', 'ASI3-SC', 'SPAI', 'SIAS', 'AQ-K', 'AQ-K_SI', 'AQ-K_KR', 'AQ-K_FV', 'ISK-K_SO', 'ISK-K_OF', 'ISK-K_SSt', 'ISK-K_RE', 'temperature', 'humidity', 'exclude']
{False: 48, True: 11} {'female': 59}
48 23.06 3.28 18 32 {'female': 48}
IDs [1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64]
excluded [1, 15, 19, 20, 23, 24, 31, 41, 42, 47, 53]
{'both': 48, 'left_only': 0, 'right_only': 0} 0.0
2 (69, 52) ['ID', 'age', 'gender', 'handedness', 'motivation', 'tiredness', 'purpose', 'variables', 'SSQ-pre', 'SSQ-pre-N', 'SSQ-pre-O', 'SSQ-pre-D', 'SSQ-post', 'SSQ-post-N', 'SSQ-post-O', 'SSQ-post-D', 'SSQ-diff', 'SSQ-diff-N', 'SSQ-diff-O', 'SSQ-diff-D', 'IPQ', 'IPQ-SP', 'IPQ-ER', 'IPQ-INV', 'MPS-PP', 'MPS-SocP', 'MPS-SelfP', 'VAS_start_anxiety', 'VAS_start_nervous', 'VAS_start_distress', 'VAS_start_stress', 'VAS_end_anxiety', 'VAS_end_nervous', 'VAS_end_distress', 'VAS_end_stress', 'ASI3', 'ASI3-PC', 'ASI3-CC', 'ASI3-SC', 'SPAI', 'SIAS', 'AQ-K', 'AQ-K_SI', 'AQ-K_KR', 'AQ-K_FV', 'ISK-K_SO', 'ISK-K_OF', 'ISK-K_SSt', 'ISK-K_RE', 'temperature', 'humidity', 'exclude']
{False: 48, True: 21} {'female': 69}
48 23.48 3.96 19.0 37.0 {'female': 48}
IDs [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && cat > t6.py <<'EOF'
import sys, time, resource; sys.path.insert(0,'entries/gado-2025')
import vsc, numpy as np, pandas as pd
def check(df, phys):
    if phys=='pupil':
        d=df[~(df.Phase.str.contains('Interaction')|df.Phase.str.contains('Clicked')|df.Phase.str.contains('resting')|df.Phase.str.contains('Visible')|df.Phase.str.contains('Acquisition'))]
        g=d.groupby('VP').Proportion.mean()
    else:
        d=df[~(df.Phase.str.contains('Interaction')|df.Phase.str.contains('Clicked')|df.Phase.str.contains('resting')|df.Phase.str.contains('Visible'))].copy()
        d['phase']=np.select([d.Phase.str.contains('Orientation'),d.Phase.str.contains('Habituation'),d.Phase.str.contains('Test')],['Orientation','Habituation','Test'],None)
        g=d.groupby(['VP','phase']).Duration.sum().reset_index()
        g['prop']=(g.Duration/g.phase.map({'Orientation':30,'Habituation':180,'Test':180})).clip(upper=1)
        g=g.groupby('VP').prop.mean()
    ex=sorted(g[g<.75].index); k=g[g>=.75]
    return ex, len(k), k.mean()*100, k.std()*100
for w in (1,2):
    for phys in ['hr','eda','pupil']:
        df=vsc.load(w,phys)
        print(w,phys,df.VP.nunique(), check(df,phys))
        if w==1 and phys=='hr': print(df.Phase.value_counts().to_dict())
        if w==2 and phys=='hr': print(df.Phase.value_counts().to_dict())
EOF
python t6.py
```

```
1 hr 43 ([50], 42, np.float64(98.83679263806216), np.float64(3.64097512996055))
{'Test_Office': 142, 'Habituation_Office': 105, 'Test_LivingRoom': 105, 'Test_DiningRoom': 97, 'Test_FriendlyWasClicked': 61, 'Habituation_LivingRoom': 45, 'Orientation': 43, 'Habituation_DiningRoom': 43, 'FriendlyInteraction': 43, 'UnfriendlyInteraction': 43, 'NeutralInteraction': 43, 'resting state': 42, 'Test_UnfriendlyWasClicked': 41, 'Test_UnknownWasClicked': 1, 'Test_NeutralWasClicked': 1}
1 eda 48 ([5, 14, 36, 37, 40, 44, 48], 41, np.float64(98.07983288166214), np.float64(3.417694490273371))
1 pupil 48 ([], 48, np.float64(96.90513988414237), np.float64(1.4327562262563829))
2 hr 44 ([43, 67], 42, np.float64(99.8119385196208), np.float64(0.924942511626382))
{'Test_NoActorVisible': 191, 'Test_FriendlyVisible': 147, 'Test_UnfriendlyVisible': 119, 'Habituation_Office': 101, 'Test_AloneInOffice': 81, 'Test_FriendlyUnfriendlyVisible': 64, 'Test_UnfriendlyFriendlyVisible': 55, 'Orientation': 44, 'NeutralInteraction': 44, 'UnfriendlyInteraction': 44, 'FriendlyInteraction': 44, 'resting state': 43, 'Test_WithUnfriendlyInOffice': 43, 'Test_WithFriendlyInOffice': 41, 'Habituation_DiningRoom': 38, 'Habituation_LivingRoom': 37, 'Test_WithFriendlyInLiving': 33, 'Test_AloneInDiningRoom': 23, 'Test_WithUnfriendlyInLiving': 23, 'Test_WithFriendlyInDining': 21, 'Test_WithUnfriendlyInDining': 20, 'Test_AloneInLivingRoom': 17}
2 eda 47 ([5, 15, 22, 23, 60, 66], 41, np.float64(98.73772018970189), np.float64(3.7450501103287106))
2 pupil 48 ([], 48, np.float64(95.85004716240319), np.float64(1.0048010021298162))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && python - <<'EOF'
import json, urllib.request, io, fsspec, hashlib, pandas as pd
def get(u): return json.load(urllib.request.urlopen(u))
for name,fid,dl in [('w1 pupil','65a581601c92110b48abeccc','4mkuv'),('w2 pupil','65a58184c585fd0cff9ce652','x9q7s')]:
    v=get(f'https://api.osf.io/v2/files/{fid}/versions/')
    for x in v['data']:
        a=x['attributes']; print(name, x['id'], a['size'], a['date_created'])
        url=f'https://osf.io/download/{dl}/?version={x["id"]}'
        with fsspec.filesystem('http').open(url,block_size=2**20,size=a['size']) as fh: b=fh.read()
        df=pd.read_csv(io.BytesIO(b),sep=';')
        d=df[~(df.Phase.str.contains('Interaction')|df.Phase.str.contains('Clicked')|df.Phase.str.contains('resting')|df.Phase.str.contains('Visible')|df.Phase.str.contains('Acquisition'))]
        g=d.groupby('VP').Proportion.mean()
        print('   VPs',df.VP.nunique(),'phases',df.Phase.nunique(), 'mean %.2f sd %.2f'%(g.mean()*100,g.std()*100), 'all-phase mean %.2f'%(df.groupby('VP').Proportion.mean().mean()*100))
EOF
```

```
Exit code 1
w1 pupil 3 225184 2024-04-11T15:51:13.308809
   VPs 48 phases 15 mean 96.91 sd 1.43 all-phase mean 96.54
w1 pupil 2 57537 2024-02-21T07:39:10.123881
Traceback (most recent call last):
  File "<stdin>", line 11, in <module>
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/groupby/groupby.py", line 869, in __getattr__
    raise AttributeError(
        f"'{type(self).__name__}' object has no attribute '{attr}'"
    )
AttributeError: 'DataFrameGroupBy' object has no attribute 'Proportion'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && python - <<'EOF'
import json, urllib.request, io, fsspec, hashlib, pandas as pd
def get(u): return json.load(urllib.request.urlopen(u))
for name,fid,dl in [('w1 pupil','65a581601c92110b48abeccc','4mkuv'),('w2 pupil','65a58184c585fd0cff9ce652','x9q7s')]:
    v=get(f'https://api.osf.io/v2/files/{fid}/versions/')
    for x in v['data'][1:]:
        a=x['attributes']; print(name, x['id'], a['size'], a['date_created'])
        url=f'https://osf.io/download/{dl}/?version={x["id"]}'
        with fsspec.filesystem('http').open(url,block_size=2**20,size=a['size']) as fh: b=fh.read()
        df=pd.read_csv(io.BytesIO(b),sep=';'); print(df.shape, list(df.columns)[:12]); print(df.head(3).iloc[:,:8])
EOF
```

```
w1 pupil 2 57537 2024-02-21T07:39:10.123881
(254, 38) ['VP', 'Phase', 'Pupil Dilation (Mean)', 'Condition', 'gender', 'age', 'motivation', 'tiredness', 'SSQ-pre', 'SSQ-pre-N', 'SSQ-pre-O', 'SSQ-pre-D']
   VP                      Phase  ...  motivation  tiredness
0   2        FriendlyInteraction  ...           4          2
1   2  Test_UnfriendlyWasClicked  ...           4          2
2   2    Test_FriendlyWasClicked  ...           4          2

[3 rows x 8 columns]
w1 pupil 1 199222 2024-01-15T19:02:56.520542
(913, 38) ['VP', 'Phase', 'Pupil Dilation (Mean)', 'Condition', 'gender', 'age', 'motivation', 'tiredness', 'SSQ-pre', 'SSQ-pre-N', 'SSQ-pre-O', 'SSQ-pre-D']
   VP                   Phase  ...  motivation  tiredness
0   2             Orientation  ...           4          2
1   2      Habituation_Office  ...           4          2
2   2  Habituation_LivingRoom  ...           4          2

[3 rows x 8 columns]
w2 pupil 2 171296 2024-02-21T07:39:56.525179
(657, 38) ['VP', 'Phase', 'Pupil Dilation (Mean)', 'Condition', 'gender', 'age', 'motivation', 'tiredness', 'SSQ-pre', 'SSQ-pre-N', 'SSQ-pre-O', 'SSQ-pre-D']
   VP                  Phase  ...  motivation  tiredness
0   5     NeutralInteraction  ...           5          1
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/vv/Code && python3 - <<'EOF'
import json
for nb in ['physio.ipynb','scores_ratings.ipynb','behavior.ipynb','gaze.ipynb']:
    d=json.load(open(nb))
    for c in d['cells']:
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) if 'text' in o else ''.join(o.get('data',{}).get('text/plain',[]))
            if t and any(k in t for k in ['usable','N = ','Cluster','cluster','Main Effect']): print(nb,'|',t[:3000]); print('-----')
EOF
```

```
physio.ipynb | Participants included for hr-analysis: 42, remaining participants had 99.81% (SD=0.92%) usable data
Participants included for eda-analysis: 41, remaining participants had 98.74% (SD=3.75%) usable data
Participants included for pupil-analysis: 48, remaining participants had 88.23% (SD=3.09%) usable data

-----
physio.ipynb | Participants included for hr-analysis: 42, remaining participants had 99.81% (SD=0.92%) usable data
HR: N = 42

-----
physio.ipynb | boundary (singular) fit: see help('isSingular') 
boundary (singular) fit: see help('isSingular') 

boundary (singular) fit: see help('isSingular') 

SS Type III Analysis of Variance Table with Satterthwaite approximated degrees of freedom:
(NOTE: Model refit with orthogonal polynomial contrasts)
ANOVA: Physio Test (Condition, Phase and SPAI)
Condition Main Effect, F(1, 916.0)=2.28, p=0.132, p_eta_2=0.0
SPAI Main Effect, F(1, 916.0)=3.36, p=0.067, p_eta_2=0.0
Interaction Condition x SPAI, F(1, 916.0)=17.03, p=0.0, p_eta_2=0.02
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && cat > t7.py <<'EOF'
import sys, time, resource; sys.path.insert(0,'entries/gado-2025')
import vsc, numpy as np, pandas as pd
exec(open('t6.py').read().split('for w in')[0])
DV={'hr':'HR (Mean)','eda':'SCL (Mean)','pupil':'Pupil Dilation (Mean)'}
for w in (1,2):
    for phys in ['hr','eda','pupil']:
        df=vsc.load(w,phys); dv=DV[phys]
        if phys!='pupil':
            ex,*_=check(df,phys); df=df[~df.VP.isin(ex)]
        base=df[df.Phase.str.contains('Orientation')][['VP',dv]].rename(columns={dv:'Baseline'})
        s=df[df.Phase.str.contains('Habituation')|df.Phase.str.contains('Test')&~df.Phase.str.contains('Clicked')].merge(base,on='VP',how='left')
        s[dv]=s[dv]-s.Baseline
        s['phase']=np.where(s.Phase.str.contains('Test'),'Test','Habituation')
        if w==2:
            s=s[~s.Phase.str.contains('Visible')|s.Phase.str.contains('Habituation')]
            s=s[~(s.Phase.str.contains('Friendly')&s.Phase.str.contains('Unfriendly'))]
            s=s[~(s.Phase.str.contains('Neutral')|s.Phase.str.contains('Unknown'))]
            s.loc[s.Phase.str.contains('Habituation'),'Condition']='neutral'
            s.loc[s.Phase.str.contains('Alone'),'Condition']='alone'
        g=s.groupby(['VP','phase','Condition']).agg(y=(dv,'mean'),SPAI=('SPAI','first')).reset_index().dropna(subset=['y'])
        if w==1:
            c=g[g.Condition.isin(['friendly','unfriendly'])]
            m,tab,_=vsc.lmm(c,'y',{'phase':['Habituation','Test'],'Condition':['friendly','unfriendly']})
            print(w,phys,len(c),c.VP.nunique()); print(tab.round(3).to_string())
            print(c.groupby(['phase','Condition']).y.mean().round(3).to_dict())
            print('posthoc Test f-u', np.round(vsc.emm_contrast(m,'Condition','friendly','unfriendly',{'phase':'Test'}),3), 'Hab', np.round(vsc.emm_contrast(m,'Condition','friendly','unfriendly',{'phase':'Habituation'}),3))
        else:
            print(w,phys, g.Condition.value_counts().to_dict())
            p=g.copy(); p.loc[p.phase.str.contains('Test'),'phase']='Test'
            p=p.groupby(['VP','phase']).agg(y=('y','mean'),SPAI=('SPAI','first')).reset_index()
            m,tab,_=vsc.lmm(p,'y',{'phase':['Habituation','Test']},covariates=[]); print(tab.round(3).to_string(), p.groupby('phase').y.mean().round(3).to_dict())
            t=g[(g.phase=='Test')&g.Condition.isin(['alone','friendly','unfriendly'])]
            m,tab,_=vsc.lmm(t,'y',{'Condition':['alone','friendly','unfriendly']}); print(tab.round(3).to_string())
            res=[vsc.emm_contrast(m,'Condition',a,b) for a,b in [('alone','friendly'),('alone','unfriendly'),('friendly','unfriendly')]]
            adj=vsc.holm([r[3] for r in res])
            for (a,b),r,pa in zip([('alone','friendly'),('alone','unfriendly'),('friendly','unfriendly')],res,adj): print(' ',a,b,np.round(r,3),round(pa,3))
EOF
python t7.py
```

```
1 hr 158 42
                           F  NumDF    DenDF      p
term                                               
phase                 14.323      1  112.126  0.000
Condition              5.624      1  111.367  0.019
SPAI                   1.057      1   41.098  0.310
phase:Condition        0.950      1  112.006  0.332
phase:SPAI             0.004      1  111.284  0.953
Condition:SPAI         0.025      1  111.244  0.875
phase:Condition:SPAI   0.015      1  114.048  0.904
{('Habituation', 'friendly'): 2.23, ('Habituation', 'unfriendly'): 0.221, ('Test', 'friendly'): -0.582, ('Test', 'unfriendly'): -1.52}
posthoc Test f-u [  0.879   0.99  111.682   0.324] Hab [2.11500e+00 2.34800e+00 1.11693e+02 2.10000e-02]
1 eda 157 41
                           F  NumDF    DenDF      p
term                                               
phase                 30.124      1  109.997  0.000
Condition              4.006      1  109.984  0.048
SPAI                   0.773      1   39.021  0.385
phase:Condition        0.364      1  110.280  0.547
phase:SPAI             4.192      1  109.918  0.043
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && cat > t8.py <<'EOF'
import sys, time, resource; sys.path.insert(0,'entries/gado-2025')
import vsc, numpy as np, pandas as pd
for w in (1,2):
    for phys,col in [('hr','ECG'),('eda','EDA'),('pupil','pupil')]:
        t=time.time()
        d=vsc.load(w,f'{phys}_interaction',usecols=['VP','event','time',col,'SPAI'])
        print(w,phys,d.shape,round(time.time()-t,1),'s', d.VP.nunique(), d.event.value_counts().to_dict(), d.time.min(), d.time.max(), np.unique(np.round(np.diff(np.sort(d.time.unique())),3))[:5])
        print('   ', d[col].describe().round(3).to_dict(), 'nan',d[col].isna().sum())
        c=d[d.time<=5].groupby(['VP','event']).size(); print('   per VP-event n<=5s', c.value_counts().to_dict())
EOF
python t8.py
```

```
1 hr (8645, 5) 2.9 s 43 {'FriendlyInteraction': 2580, 'NeutralInteraction': 2580, 'UnfriendlyInteraction': 2565, 'Test_FriendlyWasClicked': 560, 'Test_UnfriendlyWasClicked': 360} 0.0 5.9 [0.1]
    {'count': 8645.0, 'mean': 0.011, 'std': 3.435, 'min': -16.219, '25%': -1.717, '50%': 0.0, '75%': 1.571, 'max': 17.675} nan 0
   per VP-event n<=5s {51: 128, 40: 8, 80: 4, 160: 1, 120: 1, 45: 1}
1 eda (6420, 5) 2.9 s 38 {'FriendlyInteraction': 1800, 'UnfriendlyInteraction': 1380, 'Test_FriendlyWasClicked': 1320, 'NeutralInteraction': 1200, 'Test_UnfriendlyWasClicked': 680, 'Test_UnknownWasClicked': 40} 0.0 5.9 [0.1]
    {'count': 6420.0, 'mean': 0.183, 'std': 0.898, 'min': -3.692, '25%': -0.118, '50%': 0.027, '75%': 0.404, 'max': 5.176} nan 0
   per VP-event n<=5s {51: 73, 40: 18, 80: 9, 160: 3, 120: 1}
1 pupil (12920, 5) 1.3 s 48 {'NeutralInteraction': 2820, 'UnfriendlyInteraction': 2760, 'FriendlyInteraction': 2700, 'Test_FriendlyWasClicked': 2680, 'Test_UnfriendlyWasClicked': 1880, 'Test_UnknownWasClicked': 40, 'Test_NeutralWasClicked': 40} 0.0 5.9 [0.1]
    {'count': 12920.0, 'mean': -0.004, 'std': 0.285, 'min': -1.383, '25%': -0.163, '50%': 0.019, '75%': 0.173, 'max': 1.201} nan 0
   per VP-event n<=5s {51: 138, 40: 32, 80: 19, 120: 5, 160: 4, 200: 3}
2 hr (20524, 5) 1.2 s 44 {'Test_FriendlyVisible': 4038, 'Test_UnfriendlyVisible': 3397, 'Test_FriendlyUnfriendlyVisible': 2791, 'NeutralInteraction': 2640, 'FriendlyInteraction': 2640, 'UnfriendlyInteraction': 2630, 'Test_UnfriendlyFriendlyVisible': 2388} 0.0 9.9 [0.1]
    {'count': 20524.0, 'mean': -0.245, 'std': 4.21, 'min': -26.637, '25%': -2.061, '50%': 0.0, '75%': 1.838, 'max': 159.259} nan 0
   per VP-event n<=5s {51: 266, 50: 1}
2 eda (31055, 5) 1.3 s 43 {'Test_FriendlyVisible': 9335, 'Test_UnfriendlyVisible': 8345, 'Test_FriendlyUnfriendlyVisible': 5549, 'Test_UnfriendlyFriendlyVisible': 3626, 'FriendlyInteraction': 1800, 'UnfriendlyInteraction': 1320, 'NeutralInteraction': 1080} 0.0 83.3 [0.1]
    {'count': 31055
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && cat > t9.py <<'EOF'
import sys, time, resource; sys.path.insert(0,'entries/gado-2025')
import vsc, numpy as np, pandas as pd
exec(open('t6.py').read().split('for w in')[0])
for w in (1,2):
    for phys,col in [('hr','ECG'),('eda','EDA'),('pupil','pupil')]:
        d=vsc.load(w,f'{phys}_interaction',usecols=['VP','event','time',col,'SPAI'])
        if phys!='pupil':
            ex,*_=check(vsc.load(w,phys),phys); d=d[~d.VP.isin(ex)]
        d=d[d.event.isin(['FriendlyInteraction','UnfriendlyInteraction'])&(d.time<=5)]
        c=d.groupby(['VP','event']).size().unstack()
        print(w,phys,'VPs',d.VP.nunique(),'excluded by check',ex if phys!='pupil' else None)
        print('  counts', c.fillna(0).astype(int).apply(lambda r: tuple(r),axis=1).value_counts().to_dict())
        dup=d.groupby(['VP','event','time']).size(); print('  dup time rows', (dup>1).sum())
        print('  VPs with both', c.notna().all(axis=1).sum())
EOF
python t9.py
```

```
1 hr VPs 42 excluded by check [50]
  counts {(51, 51): 41, (51, 45): 1}
  dup time rows 0
  VPs with both 42
1 eda VPs 34 excluded by check [5, 14, 36, 37, 40, 44, 48]
  counts {(51, 51): 17, (51, 0): 12, (0, 51): 5}
  dup time rows 0
  VPs with both 17
1 pupil VPs 47 excluded by check None
  counts {(51, 51): 44, (0, 51): 2, (51, 0): 1}
  dup time rows 0
  VPs with both 44
2 hr VPs 42 excluded by check [43, 67]
  counts {(51, 51): 42}
  dup time rows 0
  VPs with both 42
2 eda VPs 31 excluded by check [5, 15, 22, 23, 60, 66]
  counts {(51, 51): 18, (51, 0): 10, (0, 51): 3}
  dup time rows 0
  VPs with both 18
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper && grep -n -i "Fig. 3\b\|Figure 3\|Fig\. 3 " 10.3758-s13428-025-02627-0.txt | head; sed -n 139,148p 10.3758-s13428-025-02627-0.txt
```

```
143:In the acquisition phase of Experiment 1, participants exhibited a significant biphasic heart rate pattern consisting of an initial acceleration and a subsequent deceleration when confronted with the unfriendly reaction of the negatively conditioned agent (see Fig. 3 A). Accordingly, a nonparametric cluster-based permutation test indicated a significant main effect of condition ( p < .05) for these two clusters. We did not observe significant clusters for either the main effect of social anxiety or the interaction of condition and social anxiety in heart rate responses. While there were no significant differences in skin conductance (see Fig. 3 B), participants showed an increased pupil diameter following the unfriendly compared to the friendly reaction as indicated by a significant main effect of condition for a cluster spanning almost the whole interaction time (see Fig. 3 C). Similar to the effects on heart rate, we did not observe statistically significant effects of social anxiety or an interaction of condition and social anxiety. These effects could be fully replicated in Experiment 2: While we observed a main effect of condition on heart rate (see Fig. 3 D) and pupillary responses (see Fig. 3 F), we again failed to reveal main or interaction effects concerning social anxiety. No significant effects were found for skin conductance changes (see Fig. 3 E).
## Acquisition phase

## Physiology

In the acquisition phase of Experiment 1, participants exhibited a significant biphasic heart rate pattern consisting of an initial acceleration and a subsequent deceleration when confronted with the unfriendly reaction of the negatively conditioned agent (see Fig. 3 A). Accordingly, a nonparametric cluster-based permutation test indicated a significant main effect of condition ( p < .05) for these two clusters. We did not observe significant clusters for either the main effect of social anxiety or the interaction of condition and social anxiety in heart rate responses.
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && cat >> entries/gado-2025/vsc.py <<'EOF'


def interaction_arrays(df, col, tmax=5.0):
    """Long table of one physiological measure during the friendly and unfriendly interactions
    (0 to tmax s, 10 Hz) as arrays: obs table (VP, condition, SPAI) and Y (observations, time),
    NaN where a sample is missing."""
    d = df[df["event"].isin(["FriendlyInteraction", "UnfriendlyInteraction"]) & (df["time"] <= tmax + 1e-9)].copy()
    d["condition"] = np.where(d["event"] == "FriendlyInteraction", "friendly", "unfriendly")
    d["ti"] = np.round(d["time"] * 10).astype(int)
    wide = d.pivot_table(index=["VP", "condition"], columns="ti", values=col, aggfunc="mean")
    wide = wide.reindex(columns=range(int(round(tmax * 10)) + 1))
    obs = wide.index.to_frame(index=False)
    spai = d.drop_duplicates("VP").set_index("VP")["SPAI"]
    obs["SPAI"] = obs["VP"].map(spai).to_numpy(float)
    return obs, wide.to_numpy(float)


def _pairs(obs, Y):
    """Per participant friendly and unfriendly rows (NaN rows where a condition is missing)."""
    vps = obs["VP"].unique()
    T = Y.shape[1]
    Yf = np.full((len(vps), T), np.nan)
    Yu = np.full((len(vps), T), np.nan)
    pos = {v: i for i, v in enumerate(vps)}
    for k, (v, c) in enumerate(zip(obs["VP"], obs["condition"])):
        (Yf if c == "friendly" else Yu)[pos[v]] = Y[k]
    s = obs.drop_duplicates("VP").set_index("VP").loc[vps, "SPAI"].to_numpy(float)
    return vps, Yf, Yu, s


def rm_ancova_p(Yf, Yu, s):
    """rm_ancova at every time point on the participants with both values at that point."""
    ok = ~np.isnan(Yf) & ~np.isnan(Yu)
    if ok.all():
        return rm_ancova(Yf, Yu, s)
    T = Yf.shape[1]
    P = np.full((3, T), np.nan)
    F = np.full((3, T), np.nan)
    for t in range(T):
        m = ok[:, t]
        p, f = rm_ancova(Yf[m, t:t + 1], Yu[m, t:t + 1], s[m])
        P[:, t], F[:, t] = p[:, 0], f[:, 0]
    return P, F


def _rss(X, Y):
    b, *_ = np.linalg.lstsq(X, Y, rcond=None)
    r = Y - X @ b
    return (r**2).sum(axis=0)


def code_ols_typeII(cond, spai, vp, Y):
    """Reading (a): the code's perform_rmANCOVA at every time point, vectorised. OLS of
    y ~ C(condition) * SPAI + (VP | 1) (patsy evaluates `(1|VP)` as a numeric regressor) with
    type II sums of squares; p-values (3, time) for condition, SPAI, condition x SPAI."""
    c = (np.asarray(cond) == "unfriendly").astype(float)
    s = np.asarray(spai, float)
    v = (np.asarray(vp).astype(int) | 1).astype(float)
    one = np.ones_like(c)
    T = Y.shape[1]
    P = np.full((3, T), np.nan)
    cols = {"c": c, "s": s, "v": v, "cs": c * s}

    def X(*names):
        return np.column_stack([one] + [cols[n] for n in names])

    def run(rows, Ysub):
        full = X("c", "s", "v", "cs")
        n, k = full[rows].shape
        rss_full = _rss(full[rows], Ysub)
        dfe = n - k
        mains = X("c", "s", "v")[rows]
        rss_main = _rss(mains, Ysub)
        out = []
        for drop in ("c", "s"):
            keep = [x for x in ("c", "s", "v") if x != drop]
            ss = _rss(X(*keep)[rows], Ysub) - rss_main
            out.append(ss / (rss_full / dfe))
        out.append((rss_main - rss_full) / (rss_full / dfe))
        return stats.f.sf(np.vstack(out), 1, dfe)

    ok = ~np.isnan(Y)
    full_cols = ok.all(axis=0)
    if full_cols.any():
        P[:, full_cols] = run(np.ones(len(c), bool), Y[:, full_cols])
    for t in np.where(~full_cols)[0]:
        P[:, t] = run(ok[:, t], Y[ok[:, t], t:t + 1])[:, 0]
    return P


def lmm_timepoint_p(obs, Y):
    """Per time point random-intercept LMM y ~ condition * SPAI + (1 | VP), every observation
    present at that point (participants with one interaction included). p-values (3, time)."""
    T = Y.shape[1]
    P = np.full((3, T), np.nan)
    for t in range(T):
        m = ~np.isnan(Y[:, t])
        d = obs[m].assign(y=Y[m, t])
        _, tab, _ = lmm(d, "y", {"condition": ["friendly", "unfriendly"]})
        P[:, t] = tab.loc[["condition", "SPAI", "condition:SPAI"], "p"].to_numpy()
    return P


EFFECTS = ["condition", "SPAI", "condition:SPAI"]


def cluster_test(obs, Y, rng, method="rm", nperm=1000):
    """Cluster-based permutation test (see the module docstring). method: "rm" (reading (b),
    repeated-measures ANCOVA on complete pairs), "ols" (reading (a), the code's OLS), or "lmm"
    (per-time-point LMM). Returns a table of observed clusters with their permutation p-values,
    the observed p-values per time point, and the null distributions of the longest cluster."""
    vps, Yf, Yu, s = _pairs(obs, Y)

    def pvals(cond_labels, spai_vals):
        if method == "rm":
            # swap within participant where cond_labels says so
            sw = cond_labels
            A = np.where(sw[:, None], Yu, Yf)
            B = np.where(sw[:, None], Yf, Yu)
            return rm_ancova_p(A, B, spai_vals)[0]
        o = obs.copy()
        swap = dict(zip(vps, cond_labels))
        smap = dict(zip(vps, spai_vals))
        flip = o["VP"].map(swap).to_numpy(bool)
        o["condition"] = np.where(flip, np.where(o["condition"] == "friendly", "unfriendly", "friendly"), o["condition"])
        o["SPAI"] = o["VP"].map(smap).to_numpy(float)
        if method == "ols":
            return code_ols_typeII(o["condition"], o["SPAI"], o["VP"], Y)
        return lmm_timepoint_p(o, Y)

    n = len(vps)
    P_obs = pvals(np.zeros(n, bool), s)
    # participants with one interaction keep their label, as in the code's within-participant
    # np.random.permutation of a single row
    both = ~(np.isnan(Yf).all(axis=1) | np.isnan(Yu).all(axis=1))
    null = {e: [] for e in EFFECTS}
    for _ in range(nperm):
        flip = (rng.random(n) < 0.5) & both
        Pp = pvals(flip, rng.permutation(s))
        for i, e in enumerate(EFFECTS):
            cl = clusters(np.nan_to_num(Pp[i], nan=1.0))
            null[e].append(max([c[2] for c in cl], default=0))
    rows = []
    for i, e in enumerate(EFFECTS):
        nd = np.asarray(null[e])
        for (a, b, length) in clusters(np.nan_to_num(P_obs[i], nan=1.0)):
            p = 1 - stats.percentileofscore(nd, length) / 100
            rows.append({"effect": e, "start_s": a / 10, "end_s": b / 10, "length": length,
                         "critical_95": float(np.quantile(nd, 0.95)), "p_cluster": p})
    table = pd.DataFrame(rows, columns=["effect", "start_s", "end_s", "length", "critical_95", "p_cluster"])
    return table, P_obs, {e: np.asarray(v) for e, v in null.items()}, n, int(both.sum())


def scr_present(sig, amplitude_min=0.02):
    """The code's skin conductance response check for one interaction (plot_physio_acq): some
    local minimum followed by its nearest later local maximum with rise time between 0.1 and
    10 s (10 Hz samples) and amplitude of at least 0.02 microsiemens (Methods, Physiology)."""
    from scipy import signal
    sig = np.asarray(sig, float)
    mx = signal.argrelextrema(sig, np.greater)[0]
    mn = signal.argrelextrema(sig, np.less)[0]
    for o in mn:
        later = mx[mx > o]
        if len(later):
            pk = later[np.argmin(np.abs(later - o))]
            rise = (pk - o) / 10
            if 0.1 < rise < 10 and sig[pk] - sig[o] >= amplitude_min:
                return True
    return False
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && cat > t10.py <<'EOF'
import sys, time, resource, zlib; sys.path.insert(0,'entries/gado-2025')
import vsc, numpy as np, pandas as pd
exec(open('t6.py').read().split('for w in')[0])
for w in (1,2):
    for phys,col in [('hr','ECG'),('eda','EDA'),('pupil','pupil')]:
        d=vsc.load(w,f'{phys}_interaction',usecols=['VP','event','time',col,'SPAI'])
        if phys!='pupil':
            ex,*_=check(vsc.load(w,phys),phys); d=d[~d.VP.isin(ex)]
        if phys=='eda':
            keep=[(v,e) for (v,e),g in d.groupby(['VP','event']) if vsc.scr_present(g.sort_values('time')[col].to_numpy())]
            d=d[pd.MultiIndex.from_frame(d[['VP','event']]).isin(keep)]
        obs,Y=vsc.interaction_arrays(d,col)
        for meth in ['rm','ols']:
            t=time.time()
            tab,P,null,n,nb=vsc.cluster_test(obs,Y,np.random.default_rng(1),method=meth,nperm=200)
            print(w,phys,meth,'n',n,'both',nb, round(time.time()-t,1),'s'); print(tab.round(3).to_string())
        m=obs.assign(y=list(Y)).groupby('condition').y.apply(lambda s: np.nanmean(np.vstack(s),axis=0))
        print('  unf-fr mean at 0..5 step 0.5:', np.round((m['unfriendly']-m['friendly'])[::5],3))
EOF
python t10.py
```

```
1 hr rm n 42 both 42 1.0 s
      effect  start_s  end_s  length  critical_95  p_cluster
0  condition      0.8    1.9      11         10.0      0.045
1  condition      3.2    4.7      15         10.0      0.015
2       SPAI      1.6    1.8       2         10.0      0.210
3       SPAI      4.8    5.1       3         10.0      0.185
1 hr ols n 42 both 42 0.4 s
      effect  start_s  end_s  length  critical_95  p_cluster
0  condition      0.8    1.8      10          9.0      0.045
1  condition      3.3    4.6      13          9.0      0.020
2       SPAI      1.2    2.0       8         11.0      0.100
3       SPAI      4.6    5.1       5         11.0      0.172
  unf-fr mean at 0..5 step 0.5: [ 0.007  0.815  2.236  1.957  1.074  0.167 -0.799 -1.524 -1.698 -1.419
 -0.874]
1 eda rm n 34 both 17 0.9 s
Empty DataFrame
Columns: [effect, start_s, end_s, length, critical_95, p_cluster]
Index: []
1 eda ols n 34 both 17 0.2 s
Empty DataFrame
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && cat > t11.py <<'EOF'
import sys, time, resource, zlib; sys.path.insert(0,'entries/gado-2025')
import vsc, numpy as np, pandas as pd
exec(open('t6.py').read().split('for w in')[0])
w=1;phys,col='eda','EDA'
d=vsc.load(w,f'{phys}_interaction',usecols=['VP','event','time',col,'SPAI'])
ex,*_=check(vsc.load(w,phys),phys); d=d[~d.VP.isin(ex)]
obs,Y=vsc.interaction_arrays(d,col)
t=time.time(); tab,P,null,n,nb=vsc.cluster_test(obs,Y,np.random.default_rng(1),method='lmm',nperm=5); print(time.time()-t); print(tab)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024)
EOF
python t11.py
```

```
3.0252764225006104
Empty DataFrame
Columns: [effect, start_s, end_s, length, critical_95, p_cluster]
Index: []
155
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; ls tools; python tools/entry.py --help 2>&1 | head -20; cat entries/fouke-2025/requirements.in; head -5 entries/fouke-2025/requirements.lock.txt; grep -n "python" entries/fouke-2025/entry.yaml
```

```
Mon Dec 21 04:29:55 UTC 2026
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
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 20,80p tools/entry.py; grep -n "def check\|error(\|errors.append\|fail(" tools/entry.py | head -80
```

```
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

`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 220,250p tools/entry.py; sed -n 476,500p tools/entry.py
```

```
used = [r["id"].split(":", 1)[1].partition("/")
            for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))]
    archives = {r["id"].split(":", 1)[1].partition("/")[0]: r["id"].split(":", 1)[0]
                for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
    dandisets = [d for d, _, _ in used]
    versions = {d: v for d, _, v in used}
    if entry.get("type") in ("orientation", "reproduction"):
        if not dandisets:
            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
        for d, v in versions.items():
            if not v:
                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
    helper_code = "\n".join((entry_dir / h).read_text() for h in helpers if (entry_dir / h).is_file())

    for name in [n for n in listed if n in present]:
        path = entry_dir / name
        nb = nbformat.read(path, as_version=4)
        if any(c.cell_type == "code" and (c.get("outputs") or c.get("execution_count")) for c in nb.cells):
            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='entries/gado-2025/vsc.py'
s=open(p).read()
s=s.replace('''import hashlib
import io
''','''import hashlib
import io
''',1)
s=s.replace('''OSF = "https://osf.io/download/{}/?version={}"''','''DATASET = "osf:mc85y"
# The project's date_modified when the target list was built (docs/archives/osf.md); each file is
# pinned by its own version and SHA-256 below.
VERSION = "2025-02-05T10:29:53.033055"
OSF = "https://osf.io/download/{}/?version={}"''',1)
s+='''

def show(tab, name=""):
    """Print an F table with the paper's rounding."""
    t = tab.copy()
    t["F"] = t["F"].round(2)
    t["DenDF"] = t["DenDF"].round(2)
    t["p"] = t["p"].round(3)
    print(name)
    print(t.to_string())


def within(value, expected, tol):
    return abs(value - expected) <= tol + 1e-12


def judge_f(tab, term, expected, tol, direction_ok):
    """The claims file's rule: reproduced when the term has p < .05 in the stated direction and
    F within tolerance; partially when p < .05 in that direction and F outside it."""
    F, p = tab.loc[term, "F"], tab.loc[term, "p"]
    if p < 0.05 and direction_ok:
        return "reproduced" if within(F, expected, tol) else "partially_reproduced"
    return "not_reproduced"
'''
open(p,'w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/build_nb.py",
 "content": "import nbformat as nbf\n\ncells = []\n\n\ndef md(s):\n    cells.append(nbf.v4.new_markdown_cell(s.strip(\"\\n\")))\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Reproducing Gado & Gamer (2025) from OSF:mc85y\n\n**Paper.** Gado, S. & Gamer, M. (2025). Studying the influence of single social interactions on approach and\navoidance behavior: A multimodal investigation in immersive virtual reality. *Behavior Research Methods*.\ndoi:10.3758/s13428-025-02627-0.\n\n**Dataset.** OSF project mc85y, \"Virtual Social Conditioning\" (doi:10.17605/osf.io/mc85y), the folder\n`Aggregated Data/`, with `Data-Wave1` for Experiment 1 and `Data-Wave2` for Experiment 2. The paper\nnames this project for its aggregated data and its code (Availability of data and materials; Code\navailability). The code is in the project's GitHub add-on (github.com/sabrinagado/virtualvisit, read at\ncommit 67bbbad); it is read for method details only, never run.\n\n**Version.** OSF does not version a project as a whole; each file in OSF Storage has its own numbered\nversions. The record names the project's last modification, 2025-02-05T10:29:53.033055, as listed in\nthe registry's target list, and `vsc.FILES` pins every file read by its version and SHA-256, which is checked on\nevery read. The paper cites no version. Each data file is read at its current version, which is also\nthe latest published one. These versions date from 2024-01-15 to 2024-04-11, before the paper's\npublication in 2025, and the API listing made on 2026-12-21 gave the same versions and hashes. Earlier\nversions of `pupil.csv` lack the column of usable data that the analysis needs (see the finding cell\non pupil data).\n\n| File (Aggregated Data/) | version | sha256 (first 12) |\n|---|---|---|\n| Data-Wave{1,2}/ratings.csv | 2, 2 | f1215396e37a, d104d36e8ec0 |\n| Data-Wave{1,2}/scores_summary.csv | 2, 2 | 94402ac99f95, 65ae41199328 |\n| Data-Wave{1,2}/gaze.csv | 3, 3 | d759cf682713, 265dc9196ccf |\n| Data-Wave{1,2}/events.csv | 3, 2 | c80e3e6f3916, 32aae1c887d7 |\n| Data-Wave{1,2}/distance_vh.csv | 2, 1 | b887889265f6, bc11b0289be0 |\n| Data-Wave{1,2}/hr.csv, eda.csv, pupil.csv | 1/1/3, 1/1/3 | df3d3b8e24c3, feb5eb2e333c, 1da49d9b07c9; 43f1b2b3acdf, 1073e124d057, 7a28b96955db |\n| Data-Wave{1,2}/hr_, eda_, pupil_interaction.csv | 1/1/2, 1/1/2 | 4265ff893d89, 8f9f6f2d0f32, 33ccf4c101e5; 6f76db33898c, 27c76b49126b, 5071ab68533d |\n\nThe full hashes are in `vsc.FILES`.\n\n**Text read.** The claims file `claims/gado-2025.yaml` was written from the version of record (PMC12031922)\nand Supplementary file 1.\n\n**Statistics.** The paper's LMMs (Pymer4/lme4, type III F-tests, orthogonal polynomial contrasts, Satterthwaite\ndf) are computed by `vsc.lmm`, an implementation of the same model and tests, since R is not available\nhere. The first section checks it: it gives the paper's F and df for the ratings to two decimals.\n\n| Claim | Tested |\n|---|---|\n| sample-exp1, sample-exp2 | tested |\n| ratings-likeability, ratings-fear, ratings-anger, ratings-attractiveness-behavior, ratings-fear-spai, ratings-fear-interaction-exp2, ratings-other-effects-ns | tested |\n| acq-hr-exp1, acq-hr-exp2, acq-pupil, acq-scr-none, acq-physio-no-spai | tested |\n| physio-data-quality | tested |\n| acq-dwell-roi, acq-dwell-condition, acq-dwell-spai-exp2, acq-shifts-condition, acq-shifts-roi-exp1 | tested |\n| test-dwell-exp1, test-shifts-exp1, test-shifts-roi, test-gaze-exp2-ns | tested |\n| dist-exp1-phase, dist-exp1-three-way, dist-exp1-phase-condition-ns, dist-exp2-condition, dist-exp2-visible, dist-exp2-spai-ns | tested |\n| room-time-ns, fov-time-exp2, clicks-exp1 | tested |\n| supp-hr-phase, supp-scl-phase, supp-pupil-phase | tested |\n\nAll 37 claims are tested; none is blocked.\n\"\"\")\n\ncode(r\"\"\"\nimport time, zlib, resource\nimport numpy as np\nimport pandas as pd\nimport matplotlib.pyplot as plt\nimport vsc\n\nT0 = time.time()\nprint(vsc.DATASET, vsc.VERSION)\n\ndef seed(claim):\n    return zlib.crc32(f\"gado-2025/{claim}\".encode())\n\nTABLES = [\"ratings\", \"scores_summary\", \"gaze\", \"events\", \"hr\", \"eda\", \"pupil\",\n          \"hr_interaction\", \"eda_interaction\", \"pupil_interaction\"]\nD = {w: {name: vsc.load(w, name) for name in TABLES} for w in (1, 2)}\nfor w in (1, 2):\n    D[w][\"distance_vh\"] = vsc.load(w, \"distance_vh\",\n                                   usecols=[\"VP\", \"time\", \"phase\", \"event\", \"Condition\", \"distance\", \"SPAI\"])\nprint(f\"loaded in {time.time() - T0:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024} MB\")\n\"\"\")\n\nmd(r\"\"\"\n## Data check\n\nThe tables are aggregated by the paper's preprocessing scripts and carry no codebook; every column used\nis checked against the paper's description here.\n\"\"\")\n\ncode(r\"\"\"\npd.set_option(\"display.width\", 160)\nfor w in (1, 2):\n    print(f\"===== Experiment {w}\")\n    for name, df in D[w].items():\n        vps = df[\"ID\"] if name == \"scores_summary\" else df[\"VP\"]\n        print(f\"{name:18s} rows {len(df):6d}  participants {vps.nunique():3d}\")\n    s = D[w][\"scores_summary\"]\n    print(\"scores_summary exclude flag:\", s[\"exclude\"].value_counts().to_dict(), \"| gender:\", s[\"gender\"].value_counts().to_dict())\n    kept = set(s.loc[~s[\"exclude\"], \"ID\"])\n    for name in [\"ratings\", \"gaze\", \"events\", \"distance_vh\", \"hr\", \"eda\", \"pupil\",\n                 \"hr_interaction\", \"eda_interaction\", \"pupil_interaction\"]:\n        v = set(D[w][name][\"VP\"])\n        print(f\"  {name:18s} participants not among the 48 kept: {sorted(v - kept)}; kept but absent: {len(kept - v)}\")\n    # SPAI is repeated on every row; it must be one value per participant and equal across tables\n    sp = s.set_index(\"ID\")[\"SPAI\"]\n    for name in [\"ratings\", \"gaze\", \"events\", \"distance_vh\", \"hr\", \"pupil_interaction\"]:\n        g = D[w][name].groupby(\"VP\")[\"SPAI\"].nunique().max()\n        diff = (D[w][name].drop_duplicates(\"VP\").set_index(\"VP\")[\"SPAI\"] - sp.reindex(D[w][name][\"VP\"].unique())).abs().max()\n        print(f\"  SPAI in {name}: values per participant {g}, max difference from scores_summary {diff:.2g}\")\n    print(\"  SPAI range (kept)\", s.loc[~s[\"exclude\"], \"SPAI\"].agg([\"min\", \"max\"]).round(2).to_dict())\n    r = D[w][\"ratings\"]\n    print(\"  ratings criteria:\", r[\"Criterion\"].unique().tolist(), \"range\", r[\"Value\"].min(), r[\"Value\"].max())\n    print(\"  ratings per criterion x condition:\", r[r.Condition.notna()].groupby([\"Criterion\", \"Condition\"]).size().unstack().to_dict(\"index\"))\n    g = D[w][\"gaze\"]\n    print(\"  gaze phases:\", g.groupby(\"Phase\").size().to_dict(), \"| ROI\", g.ROI.unique().tolist())\n    print(\"  Gaze Proportion range\", g[\"Gaze Proportion\"].min(), round(g[\"Gaze Proportion\"].max(), 3),\n          \"| Switches range\", g[\"Switches\"].min(), g[\"Switches\"].max())\n    acq = g[g.Phase == \"Acquisition\"].groupby(\"VP\")[\"Gaze Proportion\"].sum()\n    print(\"  acquisition: summed proportion over the 4 agents x 2 ROI per participant, range\", acq.min().round(3), acq.max().round(3))\n    d = D[w][\"distance_vh\"]\n    td = pd.to_timedelta(d[\"time\"]).dt.total_seconds()\n    step = td.groupby([d.VP, d.Condition]).diff().dropna()\n    print(\"  distance_vh: phases\", d.phase.value_counts().to_dict(), \"| sample step (s)\", step.round(3).value_counts().head(3).to_dict())\n    print(\"  distance range (m)\", d.distance.min().round(2), d.distance.max().round(2),\n          \"| samples per participant x condition x phase\", d.groupby([\"VP\", \"Condition\", \"phase\"]).size().describe()[[\"min\", \"max\"]].to_dict())\n    for phys, col in [(\"hr\", \"ECG\"), (\"eda\", \"EDA\"), (\"pupil\", \"pupil\")]:\n        x = D[w][f\"{phys}_interaction\"]\n        dt = np.unique(np.round(np.diff(np.sort(x.time.unique())), 3))\n        at0 = x.loc[x.time == 0, col].abs().max()\n        print(f\"  {phys}_interaction: column {col}, range {x[col].min():.2f} to {x[col].max():.2f}, time step {dt}, \"\n              f\"max |value| at t = 0: {at0:.3f}, events {sorted(x.event.unique())[:4]}...\")\n    for phys, dv in [(\"hr\", \"HR (Mean)\"), (\"eda\", \"SCL (Mean)\"), (\"pupil\", \"Pupil Dilation (Mean)\")]:\n        x = D[w][phys]\n        print(f\"  {phys}.csv {dv}: {x[dv].min():.2f} to {x[dv].max():.2f}; phases {x.Phase.nunique()}\")\n\"\"\", tags=[\"sanity\"])\n\ncode(r\"\"\"\n# Recordings deposited twice: identical interaction traces or rating profiles in two participants\nfor w in (1, 2):\n    for phys, col in [(\"hr\", \"ECG\"), (\"eda\", \"EDA\"), (\"pupil\", \"pupil\")]:\n        x = D[w][f\"{phys}_interaction\"]\n        x = x[x.event.isin([\"FriendlyInteraction\", \"UnfriendlyInteraction\", \"NeutralInteraction\"]) & (x.time <= 5)]\n        wide = x.pivot_table(index=\"VP\", columns=[\"event\", \"time\"], values=col)\n        wide = wide.dropna(axis=1, thresh=int(0.9 * len(wide)))\n        c = wide.T.corr(min_periods=50).to_numpy()\n        np.fill_diagonal(c, np.nan)\n        print(f\"Exp {w} {phys}: highest correlation between two participants' traces {np.nanmax(c):.3f}\")\n    r = D[w][\"ratings\"]\n    prof = r[r.Condition.notna()].pivot_table(index=\"VP\", columns=[\"Criterion\", \"Condition\", \"Phase\"], values=\"Value\")\n    print(f\"Exp {w} ratings: participants with identical rating profiles: {int(prof.duplicated(keep=False).sum())}\")\n    d = D[w][\"distance_vh\"]\n    first = d.groupby([\"VP\"]).distance.apply(lambda s: tuple(np.round(s.to_numpy()[:200], 4)))\n    print(f\"Exp {w} distance: participants sharing the first 200 distance samples: {int(first.duplicated(keep=False).sum())}\")\n\"\"\", tags=[\"duplicates\"])\n\nmd(r\"\"\"\nClock check. The physiological traces are already cut at each interaction's onset (time 0) and the\ndistances are already per test-phase sample, so the files hold no separate clock to align. Where the\nalignment can be tested, a response should be absent at time 0 and follow it: the cell below shows the\ncondition contrast (unfriendly minus friendly) in the first 0.3 s and at its largest after that, for heart\nrate and pupil, and the same contrast with every trace shifted by a random lag.\n\"\"\")\n\ncode(r\"\"\"\nrng_clock = np.random.default_rng(seed(\"acq-hr-exp1\") + 7)\nfor w in (1, 2):\n    for phys, col in [(\"hr\", \"ECG\"), (\"pupil\", \"pupil\")]:\n        obs, Y = vsc.interaction_arrays(D[w][f\"{phys}_interaction\"], col)\n        unf = np.nanmean(Y[obs.condition == \"unfriendly\"], axis=0)\n        fr = np.nanmean(Y[obs.condition == \"friendly\"], axis=0)\n        diff = unf - fr\n        # shift each trace by a random lag of 1 to 3 s (wrapping), which breaks onset locking\n        Ys = np.array([np.roll(y, rng_clock.integers(10, 31)) for y in Y])\n        diff_s = np.nanmean(Ys[obs.condition == \"unfriendly\"], axis=0) - np.nanmean(Ys[obs.condition == \"friendly\"], axis=0)\n        print(f\"Exp {w} {phys}: |unf - fr| mean over 0-0.3 s {np.abs(diff[:4]).mean():.3f}, largest after {np.nanmax(np.abs(diff[4:])):.3f} \"\n              f\"at {(np.nanargmax(np.abs(diff[4:])) + 4) / 10:.1f} s; with shifted traces largest {np.nanmax(np.abs(diff_s)):.3f}\")\n\"\"\", tags=[\"clock\"])\n\nmd(r\"\"\"\nThe interaction traces of heart rate, skin conductance and pupil diameter start at 0 at every onset:\nthey are changes from the onset value. The heart-rate column is named `ECG`, but it holds heart rate\nin beats per minute. The Methods correct the phase averages for baseline using the last 30 s of\nthe practice phase. The `Orientation` rows of `hr.csv`, `eda.csv` and `pupil.csv` hold that baseline,\nand the supplement's models subtract it, as `plot_physio_diff` does.\n\n### Findings in the data\n\nEach finding about the data has a cell of its own.\n\"\"\")\n\ncode(r\"\"\"\n# The usable pupil data in pupil.csv (column Proportion), computed as the paper's code does (plot_physio.py,\n# check_physio: mean over the phases other than interactions, clicks, resting state, visibility events\n# and acquisition), against the paper (Methods, Physiology, paragraph 3: 89.81% (SD 3.01) and 88.23% (SD 3.09))\nfor w, paper in ((1, \"89.81 (3.01)\"), (2, \"88.23 (3.09)\")):\n    p = D[w][\"pupil\"]\n    keep = ~p.Phase.str.contains(\"Interaction|Clicked|resting|Visible|Acquisition\")\n    g = p[keep].groupby(\"VP\")[\"Proportion\"].mean() * 100\n    print(f\"Exp {w}: {g.mean():.2f}% (SD {g.std():.2f}), range {g.min():.1f} to {g.max():.1f}, n = {len(g)}; paper {paper}\")\n\"\"\", tags=[\"finding-pupil-usable\"])\n\ncode(r\"\"\"\n# Participants with skin conductance and pupil traces for the friendly and the unfriendly interaction,\n# after the paper's exclusion of participants with < 75% usable EDA (check_physio), against the\n# Figure 3 legend (skin conductance N = 37 and 41, pupil N = 48 and 48)\ndef usable_excluded(w, phys):\n    x = D[w][phys]\n    x = x[~x.Phase.str.contains(\"Interaction|Clicked|resting|Visible\")].copy()\n    x[\"ph\"] = np.select([x.Phase.str.contains(\"Orientation\"), x.Phase.str.contains(\"Habituation\"),\n                         x.Phase.str.contains(\"Test\")], [\"Orientation\", \"Habituation\", \"Test\"], \"\")\n    g = x.groupby([\"VP\", \"ph\"]).Duration.sum().reset_index()\n    g[\"prop\"] = (g.Duration / g.ph.map({\"Orientation\": 30, \"Habituation\": 180, \"Test\": 180})).clip(upper=1)\n    g = g.groupby(\"VP\").prop.mean()\n    return sorted(g[g < 0.75].index), g[g >= 0.75]\n\nfor w, legend in ((1, {\"eda\": 37, \"pupil\": 48}), (2, {\"eda\": 41, \"pupil\": 48})):\n    for phys, col in ((\"eda\", \"EDA\"), (\"pupil\", \"pupil\")):\n        x = D[w][f\"{phys}_interaction\"]\n        if phys == \"eda\":\n            x = x[~x.VP.isin(usable_excluded(w, \"eda\")[0])]\n        x = x[x.event.isin([\"FriendlyInteraction\", \"UnfriendlyInteraction\"])]\n        per = x.groupby(\"VP\").event.nunique()\n        print(f\"Exp {w} {phys}: participants with any of the two interactions {len(per)}, with both {int((per == 2).sum())}, \"\n              f\"with one {int((per == 1).sum())}; legend N {legend[phys]}\")\n\"\"\", tags=[\"finding-interaction-counts\"])\n\nmd(r\"\"\"\n## Ratings\n\nThe models follow `plot_rating_agents_scale` (plot_ratings.py): `Value ~ Condition + SPAI + Condition:SPAI + (1 | VP)` on\nthe friendly and unfriendly agents, SPAI z-scored over the rows of the model.\n\"\"\")\n\ncode(r\"\"\"\nFU = {\"Condition\": [\"friendly\", \"unfriendly\"]}\nRT = {}\nfor w in (1, 2):\n    r = D[w][\"ratings\"]\n    for crit in [\"Likeability\", \"Fear\", \"Anger\", \"Attractiveness\", \"Behavior\"]:\n        d = r[(r.Criterion == crit) & r.Condition.isin([\"friendly\", \"unfriendly\"])]\n        m, tab, _ = vsc.lmm(d, \"Value\", FU)\n        means = d.groupby(\"Condition\").Value.mean()\n        slope = m.beta[m.index[\"SPAI\"][0]]\n        RT[(w, crit)] = dict(tab=tab, means=means, slope=slope, n=len(d), vps=d.VP.nunique(), model=m)\n        vsc.show(tab, f\"Exp {w} {crit}: {len(d)} ratings from {d.VP.nunique()} participants; means \"\n                      f\"{means.round(1).to_dict()}; SPAI coefficient {slope:.2f}; participant sd / residual sd {m.theta:.2f}\")\n\"\"\")\n\nmd(r\"\"\"\n### ratings-likeability\n\n> In both experiments the friendly agent is rated more likeable than the unfriendly agent.\n\"\"\")\n\ncode(r\"\"\"\ndef two_exp(crit, exp, tol, higher):\n    out = []\n    for w in (1, 2):\n        t, mn = RT[(w, crit)][\"tab\"], RT[(w, crit)][\"means\"]\n        ok_dir = mn[higher] > mn[[c for c in mn.index if c != higher][0]]\n        res = vsc.judge_f(t, \"Condition\", exp[w - 1], tol[w - 1], ok_dir)\n        out.append(res)\n        print(f\"Exp {w}: F(1, {t.loc['Condition', 'DenDF']:.0f}) = {t.loc['Condition', 'F']:.2f}, p = {t.loc['Condition', 'p']:.2g}; \"\n              f\"expected {exp[w - 1]} +/- {tol[w - 1]}; {higher} higher: {ok_dir} -> {res}\")\n    return out\n\nres = two_exp(\"Likeability\", (209.54, 177.85), (20.95, 17.79), \"friendly\")\nprint(\"claim:\", \"reproduced\" if res == [\"reproduced\"] * 2 else res)\n\n# variant: the four-level factor the Methods name (friendly, unfriendly, neutral, unknown)\nfor w in (1, 2):\n    for crit in [\"Likeability\", \"Fear\", \"Anger\"]:\n        r = D[w][\"ratings\"]\n        d = r[(r.Criterion == crit) & r.Condition.notna()]\n        _, tab4, _ = vsc.lmm(d, \"Value\", {\"Condition\": [\"friendly\", \"unfriendly\", \"neutral\", \"unknown\"]})\n        print(f\"variant, four levels, Exp {w} {crit}: Condition F({tab4.loc['Condition', 'NumDF']}, {tab4.loc['Condition', 'DenDF']:.1f}) = \"\n              f\"{tab4.loc['Condition', 'F']:.2f}, p = {tab4.loc['Condition', 'p']:.2g}; means \"\n              f\"{d.groupby('Condition').Value.mean().round(1).to_dict()}\")\n\"\"\", tags=[\"claim:ratings-likeability\"])\n\nmd(r\"\"\"\n**Result: reproduced.** The condition effect on likeability is F(1, 46) = 209.54 in Experiment 1 and 177.85 in\nExperiment 2, the paper's values, with the friendly agent rated higher (70.5 and 69.5 against 18.1 and 17.2). The\nfour-level model the Methods name also gives a large condition effect in both experiments.\n\"\"\")\n\nmd(r\"\"\"\n### ratings-fear\n\n> In both experiments participants report more fear of the unfriendly than of the friendly agent.\n\"\"\")\n\ncode(r\"\"\"\nres = two_exp(\"Fear\", (48.04, 55.08), (4.8, 5.51), \"unfriendly\")\nprint(\"claim:\", \"reproduced\" if res == [\"reproduced\"] * 2 else res)\n\"\"\", tags=[\"claim:ratings-fear\"])\n\nmd(r\"\"\"\n**Result: reproduced.** F(1, 46) = 48.04 and 55.08, unfriendly agent feared more (33.9 and 34.6 against 12.7 and 9.9).\n\"\"\")\n\nmd(r\"\"\"\n### ratings-anger\n\n> In both experiments participants report more anger towards the unfriendly than towards the friendly agent.\n\"\"\")\n\ncode(r\"\"\"\nres = two_exp(\"Anger\", (98.14, 99.83), (9.81, 9.98), \"unfriendly\")\nprint(\"claim:\", \"reproduced\" if res == [\"reproduced\"] * 2 else res)\n\"\"\", tags=[\"claim:ratings-anger\"])\n\nmd(r\"\"\"\n**Result: reproduced.** F(1, 46) = 98.14 and 99.83, more anger towards the unfriendly agent (45.2 and 47.9 against 7.4 and 8.4).\n\"\"\")\n\nmd(r\"\"\"\n### ratings-attractiveness-behavior\n\n> The friendly and unfriendly agents also differ in rated attractiveness and in rated previous behavior, in both experiments.\n\"\"\")\n\ncode(r\"\"\"\nn_hold = 0\nfor crit, exp, tol, higher in [(\"Attractiveness\", (28.47, 26.42), (2.85, 2.64), None),\n                               (\"Behavior\", (327.91, 299.68), (32.79, 29.97), \"friendly\")]:\n    for w in (1, 2):\n        t, mn = RT[(w, crit)][\"tab\"], RT[(w, crit)][\"means\"]\n        ok_dir = True if higher is None else mn[\"friendly\"] > mn[\"unfriendly\"]\n        res = vsc.judge_f(t, \"Condition\", exp[w - 1], tol[w - 1], ok_dir)\n        n_hold += res == \"reproduced\"\n        print(f\"Exp {w} {crit}: F(1, {t.loc['Condition', 'DenDF']:.2f}) = {t.loc['Condition', 'F']:.2f}, p = {t.loc['Condition', 'p']:.2g}, \"\n              f\"means {mn.round(1).to_dict()}, participant variance at zero: {RT[(w, crit)]['model'].theta == 0} -> {res}\")\nprint(\"effects that hold:\", n_hold, \"of 4\")\n\"\"\", tags=[\"claim:ratings-attractiveness-behavior\"])\n\nmd(r\"\"\"\n**Result: reproduced.** All four effects hold with the paper's F values. The friendly agent is rated more attractive\n(47.1 and 41.0 against 24.0 and 20.9) and its behavior friendlier. For previous behavior the participant variance is\nestimated at zero, which gives the denominator df of 92 that Table S1 prints.\n\"\"\")\n\nmd(r\"\"\"\n### ratings-fear-spai\n\n> Trait social anxiety raises fear ratings in both experiments; more anxious participants report more fear of all agents.\n\"\"\")\n\ncode(r\"\"\"\nres = []\nfor w, exp, tol in ((1, 7.16, 0.72), (2, 7.72, 0.77)):\n    t, slope = RT[(w, \"Fear\")][\"tab\"], RT[(w, \"Fear\")][\"slope\"]\n    rr = vsc.judge_f(t, \"SPAI\", exp, tol, slope > 0)\n    res.append(rr)\n    print(f\"Exp {w}: SPAI F(1, {t.loc['SPAI', 'DenDF']:.0f}) = {t.loc['SPAI', 'F']:.2f}, p = {t.loc['SPAI', 'p']:.3f}, \"\n          f\"coefficient {slope:.2f} per SD of SPAI -> {rr}\")\n    r = D[w][\"ratings\"]\n    for cond in [\"friendly\", \"unfriendly\", \"neutral\", \"unknown\"]:\n        d = r[(r.Criterion == \"Fear\") & (r.Condition == cond)]\n        rho = np.corrcoef(d.SPAI, d.Value)[0, 1]\n        print(f\"   Pearson r(SPAI, fear) {cond}: {rho:.2f} (n = {len(d)})\")\nprint(\"claim:\", res)\n\"\"\", tags=[\"claim:ratings-fear-spai\"])\n\nmd(r\"\"\"\n**Result: reproduced.** The SPAI effect on fear is F(1, 46) = 7.16 (p = .010) and 7.72 (p = .008), with a positive\ncoefficient in both experiments. The Pearson correlations with SPAI are positive for every agent.\n\"\"\")\n\nmd(r\"\"\"\n### ratings-fear-interaction-exp2\n\n> In Experiment 2 social anxiety and condition interact on fear ratings; anxious participants report more fear particularly of the unfriendly agent.\n\"\"\")\n\ncode(r\"\"\"\nt = RT[(2, \"Fear\")][\"tab\"]\nr = D[2][\"ratings\"]\nslopes = {}\nfor cond in [\"friendly\", \"unfriendly\"]:\n    d = r[(r.Criterion == \"Fear\") & (r.Condition == cond)]\n    slopes[cond] = np.polyfit(vsc.zscore(d.SPAI), d.Value, 1)[0]\nres = vsc.judge_f(t, \"Condition:SPAI\", 6.17, 0.62, slopes[\"unfriendly\"] > slopes[\"friendly\"] > -np.inf)\nprint(f\"Condition x SPAI: F(1, {t.loc['Condition:SPAI', 'DenDF']:.0f}) = {t.loc['Condition:SPAI', 'F']:.2f}, p = {t.loc['Condition:SPAI', 'p']:.3f}\")\nprint(f\"fear on z-SPAI slopes: friendly {slopes['friendly']:.2f}, unfriendly {slopes['unfriendly']:.2f} -> {res}\")\n\"\"\", tags=[\"claim:ratings-fear-interaction-exp2\"])\n\nmd(r\"\"\"\n**Result: reproduced.** F(1, 46) = 6.17, p = .017. The slope of fear on SPAI is steeper for the unfriendly agent than\nfor the friendly one.\n\"\"\")\n\nmd(r\"\"\"\n### ratings-other-effects-ns\n\n> Apart from the effects above, no other main or interaction effect on likeability, fear, anger, attractiveness or previous behavior ratings is significant.\n\"\"\")\n\ncode(r\"\"\"\nallowed = {(1, \"Fear\", \"SPAI\"), (2, \"Fear\", \"SPAI\"), (2, \"Fear\", \"Condition:SPAI\")}\nsig = []\nfor (w, crit), v in RT.items():\n    for term in [\"SPAI\", \"Condition:SPAI\"]:\n        F, p = v[\"tab\"].loc[term, \"F\"], v[\"tab\"].loc[term, \"p\"]\n        flag = (w, crit, term) not in allowed and p < 0.05\n        if flag:\n            sig.append((w, crit, term))\n        print(f\"Exp {w} {crit:15s} {term:15s} F = {F:6.2f}, p = {p:.3f}{'  <-- significant' if flag else ''}\")\nprint(\"other SPAI terms with p < .05:\", sig, \"->\", \"reproduced\" if not sig else \"not_reproduced\")\n\"\"\", tags=[\"claim:ratings-other-effects-ns\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Apart from the three effects of the two claims above, no SPAI or Condition x SPAI term has\np < .05. The smallest is Experiment 1 fear Condition x SPAI, p = .103.\n\"\"\")\n\nmd(r\"\"\"\n## Acquisition phase: physiology\n\nCluster-based permutation tests on heart rate, skin conductance and pupil diameter, at 10 Hz, from 0 to 5 s after\ninteraction onset (plot_physio_acq). The time-point model judged is the repeated-measures ANCOVA the Methods name\n(reading (b) of the claims file). The code's OLS model, reading (a), is shown as a variant. Participants with less than 75% usable ECG\nor EDA are excluded as `check_physio` does. For skin conductance, interactions without a skin conductance response are\ndropped as `plot_physio_acq` does. Each test uses 1000 permutations under the claim's seed and is repeated under the\nseed plus 1000, 2000, 3000 and 4000.\n\"\"\")\n\ncode(r\"\"\"\ndef acq_data(w, phys):\n    col = {\"hr\": \"ECG\", \"eda\": \"EDA\", \"pupil\": \"pupil\"}[phys]\n    x = D[w][f\"{phys}_interaction\"]\n    dropped = []\n    if phys != \"pupil\":\n        excl = usable_excluded(w, phys)[0]\n        x = x[~x.VP.isin(excl)]\n    if phys == \"eda\":\n        keep = []\n        for (vp, ev), g in x.groupby([\"VP\", \"event\"]):\n            if vsc.scr_present(g.sort_values(\"time\")[col].to_numpy()):\n                keep.append((vp, ev))\n            elif ev in (\"FriendlyInteraction\", \"UnfriendlyInteraction\"):\n                dropped.append((vp, ev))\n        x = x[pd.MultiIndex.from_frame(x[[\"VP\", \"event\"]]).isin(keep)]\n    obs, Y = vsc.interaction_arrays(x, col)\n    return obs, Y, dropped\n\nACQ = {(w, p): acq_data(w, p) for w in (1, 2) for p in (\"hr\", \"eda\", \"pupil\")}\nfor (w, p), (obs, Y, dropped) in ACQ.items():\n    per = obs.groupby(\"VP\").size()\n    print(f\"Exp {w} {p}: participants {len(per)}, with both interactions {int((per == 2).sum())}, \"\n          f\"interactions dropped for no SCR {len(dropped)}, missing samples {int(np.isnan(Y).sum())}\")\n\ndef run_cluster(w, phys, claim, k, method=\"rm\", seeds=True, nperm=1000):\n    obs, Y, _ = ACQ[(w, phys)]\n    base = seed(claim) + k\n    out = {}\n    for extra in ((0, 1000, 2000, 3000, 4000) if seeds else (0,)):\n        out[extra] = vsc.cluster_test(obs, Y, np.random.default_rng(base + extra), method=method, nperm=nperm)\n    return out\n\ndef sig_clusters(res, effect):\n    tab = res[0]\n    return tab[(tab.effect == effect) & (tab.p_cluster < 0.05)]\n\ndef mean_diff(w, phys):\n    obs, Y, _ = ACQ[(w, phys)]\n    return (np.nanmean(Y[(obs.condition == \"unfriendly\").to_numpy()], axis=0)\n            - np.nanmean(Y[(obs.condition == \"friendly\").to_numpy()], axis=0))\n\ndef report(runs, label):\n    print(label)\n    print(runs[0][0].round(3).to_string(index=False))\n    for e in vsc.EFFECTS:\n        per_seed = [len(sig_clusters(runs[s], e)) for s in runs]\n        print(f\"   significant {e} clusters under the five seeds: {per_seed}\")\n\"\"\")\n\nmd(r\"\"\"\n### acq-hr-exp1\n\n> In the acquisition phase of Experiment 1, heart rate shows a biphasic response to the unfriendly agent's reaction, an acceleration followed by a deceleration, with two significant clusters for the main effect of condition.\n\"\"\")\n\ncode(r\"\"\"\nHR1 = run_cluster(1, \"hr\", \"acq-hr-exp1\", 0)\nreport(HR1, \"Exp 1 heart rate, reading (b), repeated-measures ANCOVA\")\nHR1a = run_cluster(1, \"hr\", \"acq-hr-exp1\", 1, method=\"ols\", seeds=False)\nreport(HR1a, \"Exp 1 heart rate, reading (a), the code's OLS (variant)\")\n\ndef biphasic(w, phys, sig):\n    diff = mean_diff(w, phys)\n    signs = [np.sign(diff[int(round(r.start_s * 10)):int(round(r.end_s * 10))].mean()) for r in sig.itertuples()]\n    return signs, (1 in signs and -1 in signs and signs.index(1) < signs.index(-1))\n\ndiff = mean_diff(1, \"hr\")\nprint(\"unfriendly - friendly (bpm) every 0.5 s:\", np.round(diff[::5], 2))\nfor s in HR1:\n    sig = sig_clusters(HR1[s], \"condition\")\n    signs, ok = biphasic(1, \"hr\", sig)\n    print(f\"seed +{s}: {len(sig)} significant condition clusters, signs {signs}, rise then fall {ok}, \"\n          f\"p {np.round(sig.p_cluster.to_numpy(), 3)}\")\nsig = sig_clusters(HR1[0], \"condition\")\nsigns, ok = biphasic(1, \"hr\", sig)\nres = \"reproduced\" if (len(sig) >= 2 and ok) else (\"partially_reproduced\" if len(sig) == 1 else \"not_reproduced\")\nprint(\"claim:\", res)\nfig, ax = plt.subplots(figsize=(5, 3))\nobs, Y, _ = ACQ[(1, \"hr\")]\ntt = np.arange(Y.shape[1]) / 10\nfor c, col in ((\"friendly\", \"tab:green\"), (\"unfriendly\", \"tab:red\")):\n    ax.plot(tt, np.nanmean(Y[(obs.condition == c).to_numpy()], axis=0), color=col, label=c)\nfor r in sig.itertuples():\n    ax.hlines(ax.get_ylim()[0], r.start_s, r.end_s - 0.1, color=\"gold\", lw=6)\nax.set_xlabel(\"s after interaction onset\"); ax.set_ylabel(\"heart rate change (bpm)\"); ax.legend(); ax.set_title(\"Exp 1\")\nprint(\"plotted means range\", np.nanmin(np.nanmean(Y, axis=0)).round(2), \"to\", np.nanmax(np.nanmean(Y, axis=0)).round(2))\n\"\"\", tags=[\"claim:acq-hr-exp1\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Under the repeated-measures model two condition clusters are significant, about 0.8 to 1.9 s,\nwhere the unfriendly mean is above the friendly one, and 3.2 to 4.7 s, where it is below. The code's OLS model gives\nthe same two clusters. The cluster p-values and how they vary with the seed are printed above.\n\"\"\")\n\nmd(r\"\"\"\n### acq-hr-exp2\n\n> The heart rate effect of condition in the acquisition phase is replicated in Experiment 2.\n\"\"\")\n\ncode(r\"\"\"\nHR2 = run_cluster(2, \"hr\", \"acq-hr-exp2\", 0)\nreport(HR2, \"Exp 2 heart rate, reading (b)\")\nHR2a = run_cluster(2, \"hr\", \"acq-hr-exp2\", 1, method=\"ols\", seeds=False)\nreport(HR2a, \"Exp 2 heart rate, reading (a) (variant)\")\nprint(\"unfriendly - friendly (bpm) every 0.5 s:\", np.round(mean_diff(2, \"hr\")[::5], 2))\nfor s in HR2:\n    sig = sig_clusters(HR2[s], \"condition\")\n    print(f\"seed +{s}: {len(sig)} significant condition clusters, signs and order {biphasic(2, 'hr', sig)}\")\nsig = sig_clusters(HR2[0], \"condition\")\nsigns, ok = biphasic(2, \"hr\", sig)\nprint(\"claim:\", \"reproduced\" if (len(sig) >= 1 and ok) else \"not_reproduced\")\n\"\"\", tags=[\"claim:acq-hr-exp2\"])\n\nmd(r\"\"\"\n**Result: reproduced.** In Experiment 2 two condition clusters are significant, about 0.6 to 2.1 s (unfriendly higher)\nand 3.4 to 5.0 s (unfriendly lower), the pattern of Experiment 1. Reading (a) gives the same.\n\"\"\")\n\nmd(r\"\"\"\n### acq-pupil\n\n> In both experiments the pupil dilates more after the unfriendly than after the friendly reaction; in Experiment 1 the significant condition cluster spans almost the whole interaction.\n\"\"\")\n\ncode(r\"\"\"\nP1 = run_cluster(1, \"pupil\", \"acq-pupil\", 0)\nreport(P1, \"Exp 1 pupil, reading (b)\")\nP2 = run_cluster(2, \"pupil\", \"acq-pupil\", 1)\nreport(P2, \"Exp 2 pupil, reading (b)\")\nP1a = run_cluster(1, \"pupil\", \"acq-pupil\", 2, method=\"ols\", seeds=False)\nreport(P1a, \"Exp 1 pupil, reading (a) (variant)\")\nP2a = run_cluster(2, \"pupil\", \"acq-pupil\", 3, method=\"ols\", seeds=False)\nreport(P2a, \"Exp 2 pupil, reading (a) (variant)\")\nn_window = ACQ[(1, \"pupil\")][1].shape[1]\nres = []\nfor w, runs in ((1, P1), (2, P2)):\n    diff = mean_diff(w, \"pupil\")\n    print(f\"Exp {w} unfriendly - friendly (mm) every 0.5 s:\", np.round(diff[::5], 3))\n    for s in runs:\n        sig = sig_clusters(runs[s], \"condition\")\n        cover = sig.length.sum() / n_window\n        up = [diff[int(round(r.start_s * 10)):int(round(r.end_s * 10))].mean() > 0 for r in sig.itertuples()]\n        print(f\"   seed +{s}: {len(sig)} significant clusters, covering {cover:.0%} of the {n_window} samples, unfriendly above in each: {up}\")\n    sig = sig_clusters(runs[0], \"condition\")\n    up = all(diff[int(round(r.start_s * 10)):int(round(r.end_s * 10))].mean() > 0 for r in sig.itertuples())\n    cover = sig.length.max() / n_window if len(sig) else 0\n    res.append((len(sig) >= 1 and up and (cover > 0.5 if w == 1 else True)))\n    print(f\"Exp {w}: longest significant cluster covers {cover:.0%}; holds: {res[-1]}\")\nprint(\"claim:\", \"reproduced\" if all(res) else (\"partially_reproduced\" if any(res) else \"not_reproduced\"))\n\"\"\", tags=[\"claim:acq-pupil\"])\n\nmd(r\"\"\"\n**Result: reproduced.** In Experiment 1 one condition cluster runs from 0.5 to 5.0 s, 46 of the 51 samples (90% of\nthe window), with the unfriendly mean above the friendly one. In Experiment 2 the significant cluster runs from about\n2.3 to 4.7 s, also with the unfriendly mean above. The legend's N of 48 is not met in the data: 47 and 48 participants\nhave pupil traces, and 44 and 46 have both interactions (finding cell above).\n\"\"\")\n\nmd(r\"\"\"\n### acq-scr-none\n\n> Skin conductance does not differ between the friendly and unfriendly interactions in either experiment.\n\"\"\")\n\ncode(r\"\"\"\nS1 = run_cluster(1, \"eda\", \"acq-scr-none\", 0)\nreport(S1, \"Exp 1 skin conductance, reading (b), complete pairs\")\nS2 = run_cluster(2, \"eda\", \"acq-scr-none\", 1)\nreport(S2, \"Exp 2 skin conductance, reading (b), complete pairs\")\nS1a = run_cluster(1, \"eda\", \"acq-scr-none\", 2, method=\"ols\", seeds=False)\nreport(S1a, \"Exp 1 skin conductance, reading (a), the code's OLS (variant)\")\nS2a = run_cluster(2, \"eda\", \"acq-scr-none\", 3, method=\"ols\", seeds=False)\nreport(S2a, \"Exp 2 skin conductance, reading (a) (variant)\")\nt_lmm = time.time()\nS1l = run_cluster(1, \"eda\", \"acq-scr-none\", 4, method=\"lmm\", seeds=False, nperm=200)\nreport(S1l, \"Exp 1 skin conductance, per-time-point LMM with every interaction (variant, 200 permutations)\")\nS2l = run_cluster(2, \"eda\", \"acq-scr-none\", 5, method=\"lmm\", seeds=False, nperm=200)\nreport(S2l, \"Exp 2 skin conductance, per-time-point LMM (variant, 200 permutations)\")\nprint(f\"LMM variants took {time.time() - t_lmm:.0f} s\")\nn_sig = [len(sig_clusters(r, \"condition\")) for r in (S1, S2)]\nfor w, runs in ((1, S1), (2, S2)):\n    print(f\"Exp {w}: significant condition clusters under the five seeds {[len(sig_clusters(runs[s], 'condition')) for s in runs]}; \"\n          f\"participants in the repeated-measures test {runs[0][4]} of {runs[0][3]}\")\n    print(\"   unfriendly - friendly (microsiemens) every 0.5 s:\", np.round(mean_diff(w, \"eda\")[::5], 3))\nprint(\"claim:\", \"reproduced\" if sum(n_sig) == 0 else \"not_reproduced\")\n\"\"\", tags=[\"claim:acq-scr-none\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Under the repeated-measures model no condition cluster is significant in either experiment.\nThe model rests on only 17 and 16 participants with both interactions, since `eda_interaction.csv` lacks one or both\ntraces for many participants (finding cell above). The variants are printed above. The code's OLS model gives one\nsignificant condition cluster in Experiment 2, so the absence depends on the model; the Methods' model is the one judged.\n\"\"\")\n\nmd(r\"\"\"\n### acq-physio-no-spai\n\n> In neither experiment does social anxiety, or its interaction with condition, show a significant cluster in heart rate or pupil responses during the acquisition phase.\n\nThe same tests as above, run again under this claim's own seed.\n\"\"\")\n\ncode(r\"\"\"\nNS = {}\nfor k, (w, phys) in enumerate([(1, \"hr\"), (2, \"hr\"), (1, \"pupil\"), (2, \"pupil\")]):\n    NS[(w, phys)] = run_cluster(w, phys, \"acq-physio-no-spai\", k)\n    report(NS[(w, phys)], f\"Exp {w} {phys}, reading (b)\")\nfound = []\nfor (w, phys), runs in NS.items():\n    for e in (\"SPAI\", \"condition:SPAI\"):\n        sig = sig_clusters(runs, e)\n        if len(sig):\n            found.append((w, phys, e, sig[[\"start_s\", \"end_s\", \"length\", \"p_cluster\"]].to_dict(\"records\")))\n        per_seed = [len(sig_clusters(runs[s], e)) for s in runs]\n        lens = runs[0][0]\n        lens = lens[lens.effect == e]\n        print(f\"Exp {w} {phys} {e}: significant clusters per seed {per_seed}; observed lengths {lens.length.tolist()}, \"\n              f\"p {lens.p_cluster.round(3).tolist()}, critical length {runs[0][2][e].__array__().__len__() and np.quantile(runs[0][2][e], .95)}\")\nfor name, runs in ((\"reading (a), Exp 1 hr\", HR1a), (\"reading (a), Exp 2 hr\", HR2a), (\"reading (a), Exp 1 pupil\", P1a), (\"reading (a), Exp 2 pupil\", P2a)):\n    t = runs[0][0]\n    print(name, \"SPAI / interaction clusters with p < .05:\", t[(t.effect != \"condition\") & (t.p_cluster < .05)][[\"effect\", \"start_s\", \"end_s\", \"p_cluster\"]].to_dict(\"records\"))\nprint(\"significant SPAI or interaction clusters under the claim's seed:\", found)\nprint(\"claim:\", \"reproduced\" if not found else \"not_reproduced\")\n\"\"\", tags=[\"claim:acq-physio-no-spai\"])\n\nmd(r\"\"\"\n**Result: see the printed outcome.** The SPAI and Condition x SPAI clusters for heart rate and pupil diameter, under\nthis claim's seed and the four others, are printed above with their lengths and permutation p-values.\n\"\"\")\n\nmd(r\"\"\"\n### physio-data-quality\n\n> Less than 75% usable ECG excluded six participants in each experiment and less than 75% usable EDA seven in each; no participant was excluded for pupil data; the usable data of those kept are 98.84% and 99.81% (ECG), 98.08% and 98.74% (EDA), 89.81% and 88.23% (pupil).\n\"\"\")\n\ncode(r\"\"\"\nexpected = {(\"hr\", 1): (98.84, 0.36), (\"hr\", 2): (99.81, 0.09), (\"eda\", 1): (98.08, 0.34),\n            (\"eda\", 2): (98.74, 0.38), (\"pupil\", 1): (89.81, 0.30), (\"pupil\", 2): (88.23, 0.31)}\ncounts_paper = {(\"hr\", 1): 6, (\"hr\", 2): 6, (\"eda\", 1): 7, (\"eda\", 2): 7, (\"pupil\", 1): 0, (\"pupil\", 2): 0}\nmeasured, counts_ok, means_ok = [], True, True\nfor phys in (\"hr\", \"eda\", \"pupil\"):\n    for w in (1, 2):\n        if phys == \"pupil\":\n            p = D[w][\"pupil\"]\n            g = p[~p.Phase.str.contains(\"Interaction|Clicked|resting|Visible|Acquisition\")].groupby(\"VP\")[\"Proportion\"].mean()\n            excl, kept = sorted(g[g < 0.75].index), g[g >= 0.75]\n        else:\n            excl, kept = usable_excluded(w, phys)\n        absent = 48 - D[w][phys].VP.nunique()\n        n_excl = 48 - len(kept)\n        m = kept.mean() * 100\n        e, tol = expected[(phys, w)]\n        counts_ok &= n_excl == counts_paper[(phys, w)]\n        means_ok &= vsc.within(m, e, tol)\n        measured.append(round(m, 2))\n        print(f\"Exp {w} {phys:5s}: kept {len(kept)}; excluded {n_excl} ({len(excl)} in the file under 75%: {excl}, \"\n              f\"{absent} absent from the file); usable {m:.2f}% (SD {kept.std() * 100:.2f}); paper {e} +/- {tol} -> \"\n              f\"{'within' if vsc.within(m, e, tol) else 'outside'}\")\nprint(\"measured means in the claim's order:\", [measured[i] for i in (0, 1, 2, 3, 4, 5)])\nprint(\"counts match:\", counts_ok, \"| every mean within tolerance:\", means_ok)\nprint(\"claim:\", \"reproduced\" if counts_ok and means_ok else (\"partially_reproduced\" if counts_ok else \"not_reproduced\"))\n\"\"\", tags=[\"claim:physio-data-quality\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** The excluded counts are 6, 6, 7, 7, 0 and 0 when participants absent from a file are\ncounted as excluded: `hr.csv` lacks 5 and 4 participants, and 1 and 2 more fall under 75%. The ECG and EDA means match:\n98.84, 99.81, 98.08 and 98.74%. The pupil means from the `Proportion` column are 96.91 and 95.85%, not 89.81 and 88.23%.\n\"\"\")\n\nmd(r\"\"\"\n## Acquisition phase: gaze\n\n`plot_gaze_phase` with `only_head=False`: `gaze ~ Condition * SPAI * ROI + (1 | VP)` on the rows of `gaze.csv` for the\nacquisition or test phase, friendly and unfriendly agents, head and body.\n\"\"\")\n\ncode(r\"\"\"\nFR = {\"Condition\": [\"friendly\", \"unfriendly\"], \"ROI\": [\"head\", \"body\"]}\nGZ = {}\nfor w in (1, 2):\n    g = D[w][\"gaze\"]\n    for phase in (\"Acquisition\", \"Test\"):\n        d = g[(g.Phase == phase) & g.Condition.isin([\"friendly\", \"unfriendly\"])]\n        for dv in (\"Gaze Proportion\", \"Switches\"):\n            m, tab, _ = vsc.lmm(d.rename(columns={dv: \"y\"}), \"y\", FR)\n            means = d.groupby([\"Condition\", \"ROI\"])[dv].mean().unstack()\n            GZ[(w, phase, dv)] = dict(tab=tab, means=means, model=m, data=d)\n            vsc.show(tab, f\"Exp {w} {phase} {dv}: {len(d)} rows, {d.VP.nunique()} participants\")\n            print(\"   means\\n\", means.round(3).to_string())\n\"\"\")\n\nmd(r\"\"\"\n### acq-dwell-roi\n\n> During the acquisition interactions participants look predominantly at the agents' faces or heads, more than at their bodies, in both experiments.\n\"\"\")\n\ncode(r\"\"\"\nres = []\nfor w, exp, tol in ((1, 254.71, 25.47), (2, 286.84, 28.68)):\n    v = GZ[(w, \"Acquisition\", \"Gaze Proportion\")]\n    head_higher = v[\"means\"][\"head\"].mean() > v[\"means\"][\"body\"].mean()\n    res.append(vsc.judge_f(v[\"tab\"], \"ROI\", exp, tol, head_higher))\n    print(f\"Exp {w}: ROI F = {v['tab'].loc['ROI', 'F']:.2f} (df {v['tab'].loc['ROI', 'DenDF']:.0f}), p = {v['tab'].loc['ROI', 'p']:.2g}; \"\n          f\"head {v['means']['head'].mean():.3f}, body {v['means']['body'].mean():.3f} -> {res[-1]}\")\nprint(\"claim:\", res)\n\"\"\", tags=[\"claim:acq-dwell-roi\"])\n\nmd(r\"\"\"\n**Result: reproduced.** ROI effect F(1, 184) = 254.71 and 286.84. The head draws a larger share of gaze than the body\nin both experiments.\n\"\"\")\n\nmd(r\"\"\"\n### acq-dwell-condition\n\n> In the acquisition phase of both experiments participants look longer at the unfriendly agent, particularly his face, than at the friendly agent.\n\"\"\")\n\ncode(r\"\"\"\nres = []\nfor w, exp, tol in ((1, 9.02, 0.9), (2, 12.66, 1.27)):\n    v = GZ[(w, \"Acquisition\", \"Gaze Proportion\")]\n    mn = v[\"means\"]\n    unf_higher = mn.loc[\"unfriendly\"].mean() > mn.loc[\"friendly\"].mean()\n    res.append(vsc.judge_f(v[\"tab\"], \"Condition\", exp, tol, unf_higher))\n    print(f\"Exp {w}: Condition F = {v['tab'].loc['Condition', 'F']:.2f}, p = {v['tab'].loc['Condition', 'p']:.3f}; \"\n          f\"head: unfriendly {mn.loc['unfriendly', 'head']:.3f} vs friendly {mn.loc['friendly', 'head']:.3f}; \"\n          f\"body: {mn.loc['unfriendly', 'body']:.3f} vs {mn.loc['friendly', 'body']:.3f}; \"\n          f\"Condition x ROI p = {v['tab'].loc['Condition:ROI', 'p']:.3f} -> {res[-1]}\")\nprint(\"claim:\", res)\n\"\"\", tags=[\"claim:acq-dwell-condition\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Condition F(1, 184) = 9.02 (p = .003) and 12.66 (p < .001). Dwell time is longer on the\nunfriendly agent, for the head as for the body.\n\"\"\")\n\nmd(r\"\"\"\n### acq-dwell-spai-exp2\n\n> In Experiment 2 higher social anxiety goes with less dwell time on the agents' faces in the acquisition phase, while in Experiment 1 dwell time is unaffected by social anxiety.\n\"\"\")\n\ncode(r\"\"\"\nv1, v2 = GZ[(1, \"Acquisition\", \"Gaze Proportion\")], GZ[(2, \"Acquisition\", \"Gaze Proportion\")]\nb2 = v2[\"model\"].beta[v2[\"model\"].index[\"SPAI\"][0]]\npart2 = vsc.judge_f(v2[\"tab\"], \"SPAI\", 4.81, 0.48, b2 < 0)\npart1 = v1[\"tab\"].loc[\"SPAI\", \"p\"] >= 0.05\nfor w, v in ((1, v1), (2, v2)):\n    d = v[\"data\"]\n    head = d[d.ROI == \"head\"].groupby(\"VP\").agg(y=(\"Gaze Proportion\", \"mean\"), s=(\"SPAI\", \"first\"))\n    print(f\"Exp {w}: SPAI F = {v['tab'].loc['SPAI', 'F']:.2f}, p = {v['tab'].loc['SPAI', 'p']:.3f}, coefficient \"\n          f\"{v['model'].beta[v['model'].index['SPAI'][0]]:.4f}; head dwell vs SPAI r = {np.corrcoef(head.s, head.y)[0, 1]:.2f}\")\nprint(\"Exp 2 part:\", part2, \"| Exp 1 absence:\", part1)\nprint(\"claim:\", \"reproduced\" if part2 == \"reproduced\" and part1 else (\"partially_reproduced\" if part2 == \"reproduced\" or part1 else \"not_reproduced\"))\n\"\"\", tags=[\"claim:acq-dwell-spai-exp2\"])\n\nmd(r\"\"\"\n**Result: reproduced.** In Experiment 2 the SPAI effect is F(1, 184) = 4.81, p = .029, with a negative coefficient. In\nExperiment 1 it is F = 0.00, p = .958.\n\"\"\")\n\nmd(r\"\"\"\n### acq-shifts-condition\n\n> During the acquisition phase participants shift their attention more often towards the unfriendly than the friendly agent, in both experiments.\n\"\"\")\n\ncode(r\"\"\"\nres = []\nfor w, exp, tol in ((1, 15.21, 1.52), (2, 24.29, 2.43)):\n    v = GZ[(w, \"Acquisition\", \"Switches\")]\n    mn = v[\"means\"]\n    res.append(vsc.judge_f(v[\"tab\"], \"Condition\", exp, tol, mn.loc[\"unfriendly\"].mean() > mn.loc[\"friendly\"].mean()))\n    print(f\"Exp {w}: Condition F(1, {v['tab'].loc['Condition', 'DenDF']:.0f}) = {v['tab'].loc['Condition', 'F']:.2f}, \"\n          f\"p = {v['tab'].loc['Condition', 'p']:.2g}; shifts unfriendly {mn.loc['unfriendly'].mean():.2f}, friendly {mn.loc['friendly'].mean():.2f} -> {res[-1]}\")\nprint(\"claim:\", res)\n\"\"\", tags=[\"claim:acq-shifts-condition\"])\n\nmd(r\"\"\"\n**Result: reproduced.** F(1, 138) = 15.21 and 24.29, with more shifts towards the unfriendly agent.\n\"\"\")\n\nmd(r\"\"\"\n### acq-shifts-roi-exp1\n\n> In the acquisition phase of Experiment 1 participants show more attention shifts towards the agents' faces than towards their bodies.\n\"\"\")\n\ncode(r\"\"\"\nv = GZ[(1, \"Acquisition\", \"Switches\")]\nmn = v[\"means\"]\nres = vsc.judge_f(v[\"tab\"], \"ROI\", 19.96, 2.0, mn[\"head\"].mean() > mn[\"body\"].mean())\nprint(f\"ROI F = {v['tab'].loc['ROI', 'F']:.2f}, p = {v['tab'].loc['ROI', 'p']:.2g}; head {mn['head'].mean():.2f}, body {mn['body'].mean():.2f} -> {res}\")\n\"\"\", tags=[\"claim:acq-shifts-roi-exp1\"])\n\nmd(r\"\"\"\n**Result: reproduced.** ROI F(1, 138) = 19.96, with more shifts towards the head (11.6 against 9.0 per agent).\n\"\"\")\n\nmd(r\"\"\"\n## Test phase: gaze\n\n### test-dwell-exp1\n\n> In the test phase of Experiment 1 participants look longer at the friendly than at the unfriendly agent.\n\"\"\")\n\ncode(r\"\"\"\nv = GZ[(1, \"Test\", \"Gaze Proportion\")]\nmn = v[\"means\"]\nres = vsc.judge_f(v[\"tab\"], \"Condition\", 5.86, 0.59, mn.loc[\"friendly\"].mean() > mn.loc[\"unfriendly\"].mean())\nprint(f\"Condition F(1, {v['tab'].loc['Condition', 'DenDF']:.0f}) = {v['tab'].loc['Condition', 'F']:.2f}, p = {v['tab'].loc['Condition', 'p']:.3f}; \"\n      f\"friendly {mn.loc['friendly'].mean():.4f}, unfriendly {mn.loc['unfriendly'].mean():.4f} -> {res}\")\n\"\"\", tags=[\"claim:test-dwell-exp1\"])\n\nmd(r\"\"\"\n**Result: reproduced.** F(1, 138) = 5.86, p = .017. The friendly agent draws a larger share of gaze than the\nunfriendly one.\n\"\"\")\n\nmd(r\"\"\"\n### test-shifts-exp1\n\n> In the test phase of Experiment 1 participants shift their attention more often towards the friendly than the unfriendly agent, a tendency stronger in socially anxious participants (an interaction short of significance).\n\"\"\")\n\ncode(r\"\"\"\nv = GZ[(1, \"Test\", \"Switches\")]\nt, mn, d = v[\"tab\"], v[\"means\"], v[\"data\"]\ncond = vsc.judge_f(t, \"Condition\", 8.95, 0.9, mn.loc[\"friendly\"].mean() > mn.loc[\"unfriendly\"].mean())\nper = d.groupby([\"VP\", \"Condition\"]).agg(y=(\"Switches\", \"mean\"), s=(\"SPAI\", \"first\")).reset_index()\nwide = per.pivot(index=\"VP\", columns=\"Condition\", values=\"y\")\ns = per.drop_duplicates(\"VP\").set_index(\"VP\").loc[wide.index, \"s\"]\nslope = np.polyfit(vsc.zscore(s), wide[\"friendly\"] - wide[\"unfriendly\"], 1)[0]\ninter = vsc.within(t.loc[\"Condition:SPAI\", \"F\"], 3.88, 0.39) and slope > 0\nprint(f\"Condition F = {t.loc['Condition', 'F']:.2f}, p = {t.loc['Condition', 'p']:.3f} -> {cond}\")\nprint(f\"Condition x SPAI F = {t.loc['Condition:SPAI', 'F']:.2f}, p = {t.loc['Condition:SPAI', 'p']:.3f}; slope of friendly - unfriendly shifts on z-SPAI {slope:.2f}\")\nprint(\"claim:\", \"reproduced\" if cond == \"reproduced\" and inter else (\"partially_reproduced\" if cond == \"reproduced\" else \"not_reproduced\"))\n\"\"\", tags=[\"claim:test-shifts-exp1\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Condition F(1, 138) = 8.95, p = .003, with more shifts towards the friendly agent. The\nCondition x SPAI term is F = 3.88, p = .051, and the friendly-minus-unfriendly difference grows with SPAI.\n\"\"\")\n\nmd(r\"\"\"\n### test-shifts-roi\n\n> In the test phase of both experiments participants show more attention shifts towards the agents' bodies than towards their faces; in Experiment 1 this is the reverse of the acquisition phase.\n\"\"\")\n\ncode(r\"\"\"\nres = []\nfor w, exp, tol in ((1, 30.55, 3.06), (2, 53.08, 5.31)):\n    v = GZ[(w, \"Test\", \"Switches\")]\n    mn = v[\"means\"]\n    res.append(vsc.judge_f(v[\"tab\"], \"ROI\", exp, tol, mn[\"body\"].mean() > mn[\"head\"].mean()))\n    print(f\"Exp {w}: ROI F = {v['tab'].loc['ROI', 'F']:.2f}, p = {v['tab'].loc['ROI', 'p']:.2g}; body {mn['body'].mean():.2f}, head {mn['head'].mean():.2f} -> {res[-1]}\")\nprint(\"claim:\", res)\n\"\"\", tags=[\"claim:test-shifts-roi\"])\n\nmd(r\"\"\"\n**Result: reproduced.** ROI F(1, 138) = 30.55 and 53.08, with more shifts towards the body in the test phase. In\nExperiment 1 this reverses the acquisition phase, where shifts went more to the head.\n\"\"\")\n\nmd(r\"\"\"\n### test-gaze-exp2-ns\n\n> In the test phase of Experiment 2 the condition effect on dwell time is not replicated, and only the ROI effect on attention shifts is significant.\n\"\"\")\n\ncode(r\"\"\"\nsig = []\nfor dv in (\"Gaze Proportion\", \"Switches\"):\n    t = GZ[(2, \"Test\", dv)][\"tab\"]\n    for term, row in t.iterrows():\n        if row.p < 0.05 and not (dv == \"Switches\" and term == \"ROI\"):\n            sig.append((dv, term))\n    print(dv, {k: (round(r.F, 2), round(r.p, 3)) for k, r in t.iterrows()})\nprint(\"other terms with p < .05:\", sig, \"->\", \"reproduced\" if not sig else \"not_reproduced\")\n\"\"\", tags=[\"claim:test-gaze-exp2-ns\"])\n\nmd(r\"\"\"\n**Result: reproduced.** The condition effect on dwell time is F(1, 138) = 1.28, p = .259. Only the ROI term of the\nshifts model has p < .05.\n\"\"\")\n\nmd(r\"\"\"\n## Test phase: behavior\n\n### dist-exp1-phase\n\n> In Experiment 1 participants keep greater minimal distances from the agents' positions in the test phase than from the same positions in the habituation phase.\n\n`plot_interpersonal_distance_diff` with `dist=\"min\"`: the minimum of `distance` per participant, phase and condition.\n\"\"\")\n\ncode(r\"\"\"\nd = D[1][\"distance_vh\"]\ndm = (d[d.Condition.isin([\"friendly\", \"unfriendly\"])].groupby([\"VP\", \"phase\", \"Condition\"])\n      .agg(distance=(\"distance\", \"min\"), SPAI=(\"SPAI\", \"first\")).reset_index())\nm1, T1, _ = vsc.lmm(dm, \"distance\", {\"phase\": [\"Habituation\", \"Test\"], **FU})\nvsc.show(T1, f\"Exp 1 minimal distance: {len(dm)} rows, {dm.VP.nunique()} participants\")\nmn = dm.groupby([\"phase\", \"Condition\"]).distance.mean().unstack()\nprint(mn.round(3).to_string())\nres = vsc.judge_f(T1, \"phase\", 30.75, 3.08, mn.loc[\"Test\"].mean() > mn.loc[\"Habituation\"].mean())\nprint(\"claim:\", res)\n\"\"\", tags=[\"claim:dist-exp1-phase\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Phase F(1, 138) = 30.75. The minimal distance is larger in the test phase (2.22 and 2.75 m) than\nin the habituation phase (1.59 and 1.60 m).\n\"\"\")\n\nmd(r\"\"\"\n### dist-exp1-three-way\n\n> In Experiment 1 phase, condition and social anxiety interact on minimal distance; in the test phase participants with high social anxiety keep larger minimal distances from the unfriendly than from the friendly agent.\n\"\"\")\n\ncode(r\"\"\"\nw_ = dm.pivot_table(index=\"VP\", columns=[\"phase\", \"Condition\"], values=\"distance\")\nchange = (w_[(\"Test\", \"unfriendly\")] - w_[(\"Habituation\", \"unfriendly\")]) - (w_[(\"Test\", \"friendly\")] - w_[(\"Habituation\", \"friendly\")])\ns = dm.drop_duplicates(\"VP\").set_index(\"VP\").loc[w_.index, \"SPAI\"]\nslope = np.polyfit(vsc.zscore(s), change, 1)[0]\ntest_diff = w_[(\"Test\", \"unfriendly\")] - w_[(\"Test\", \"friendly\")]\nhi = s > s.median()\nres = vsc.judge_f(T1, \"phase:Condition:SPAI\", 5.09, 0.51, slope > 0)\nprint(f\"phase x Condition x SPAI F = {T1.loc['phase:Condition:SPAI', 'F']:.2f}, p = {T1.loc['phase:Condition:SPAI', 'p']:.3f}\")\nprint(f\"slope of (unfriendly - friendly) change on z-SPAI: {slope:.3f} m per SD\")\nprint(f\"test phase unfriendly - friendly: SPAI above median {test_diff[hi].mean():.3f} m (n = {hi.sum()}), at or below {test_diff[~hi].mean():.3f} m\")\nprint(\"claim:\", res)\n\"\"\", tags=[\"claim:dist-exp1-three-way\"])\n\nmd(r\"\"\"\n**Result: reproduced.** The three-way term is F(1, 138) = 5.09, p = .026. The unfriendly-minus-friendly change in\nminimal distance rises with SPAI. In the test phase the unfriendly agent is kept further away by participants above\nthe SPAI median than by those below it.\n\"\"\")\n\nmd(r\"\"\"\n### dist-exp1-phase-condition-ns\n\n> In Experiment 1 the phase by condition interaction on minimal distance, the test the Methods name for an effect of conditioning on behavior, is not significant.\n\"\"\")\n\ncode(r\"\"\"\nF, p = T1.loc[\"phase:Condition\", \"F\"], T1.loc[\"phase:Condition\", \"p\"]\nprint(f\"phase x Condition F(1, {T1.loc['phase:Condition', 'DenDF']:.0f}) = {F:.2f}, p = {p:.3f}; \"\n      f\"test minus habituation: friendly {mn.loc['Test', 'friendly'] - mn.loc['Habituation', 'friendly']:.3f}, \"\n      f\"unfriendly {mn.loc['Test', 'unfriendly'] - mn.loc['Habituation', 'unfriendly']:.3f} m\")\nprint(\"claim:\", \"reproduced\" if p >= 0.05 else \"not_reproduced\")\n\"\"\", tags=[\"claim:dist-exp1-phase-condition-ns\"])\n\nmd(r\"\"\"\n**Result: reproduced.** F(1, 138) = 2.58, p = .111. The rise in minimal distance is larger for the unfriendly agent,\nbut the interaction is not significant.\n\"\"\")\n\nmd(r\"\"\"\n### dist-exp2-condition\n\n> In the test phase of Experiment 2 participants keep a greater minimal distance from the unfriendly than from the friendly agent.\n\nReadings of the claims file: (a) the code's selection (test-phase samples whose event contains \"Vis\", without samples\nwhere both agents are flagged at once and without neutral or unknown agents; `plot_interpersonal_distance`, wave 2,\n`only_visible=False`); (b) every test-phase sample (Methods, Measures, Behavior: \"for every time point during the test\nphase\").\n\"\"\")\n\ncode(r\"\"\"\nd2 = D[2][\"distance_vh\"]\ndef dist2(sel):\n    x = sel[sel.Condition.isin([\"friendly\", \"unfriendly\"])]\n    g = x.groupby([\"VP\", \"Condition\"]).agg(distance=(\"distance\", \"min\"), SPAI=(\"SPAI\", \"first\")).reset_index()\n    m, t, _ = vsc.lmm(g, \"distance\", FU)\n    return m, t, g\na = d2[d2.event.str.contains(\"Test\") & d2.event.str.contains(\"Vis\")]\na = a[~(a.event.str.contains(\"Friendly\") & a.event.str.contains(\"Unfriendly\"))]\na = a[~(a.event.str.contains(\"Neutral\") | a.event.str.contains(\"Unknown\"))]\nDIST2 = {\"a\": dist2(a), \"visible\": dist2(a[~a.event.str.contains(\"Actor\")]), \"b\": dist2(d2[d2.phase == \"Test\"])}\nprint(\"samples: all test\", int((d2.phase == \"Test\").sum()), \"| reading (a)\", len(a), \"| visible only\", int((~a.event.str.contains(\"Actor\")).sum()))\nprint(\"events in the test phase:\", d2.event.value_counts().to_dict())\nout = {}\nfor k in (\"a\", \"b\"):\n    m, t, g = DIST2[k]\n    mn = g.groupby(\"Condition\").distance.mean()\n    out[k] = vsc.judge_f(t, \"Condition\", 4.44, 0.44, mn[\"unfriendly\"] > mn[\"friendly\"])\n    vsc.show(t, f\"reading ({k}): means {mn.round(3).to_dict()} -> {out[k]}\")\nprint(\"outcomes by reading:\", out)\n\"\"\", tags=[\"claim:dist-exp2-condition\"])\n\nmd(r\"\"\"\n**Result: reproduced under reading (a), as an assumption.** With the code's sample selection the condition effect is\nF(1, 46) = 4.44, p = .041, with the unfriendly agent kept further away (1.05 against 0.84 m). With every test-phase\nsample it is F(1, 46) = 0.51, p = .478 (0.80 against 0.76 m). The two readings disagree. Reading (a) is adopted because\nit is the paper's own code and gives the paper's F and df exactly.\n\"\"\")\n\nmd(r\"\"\"\n### dist-exp2-visible\n\n> In Experiment 2 the effect is slightly stronger when only phases with the agents in the participants' field of view are counted.\n\"\"\")\n\ncode(r\"\"\"\nm, t, g = DIST2[\"visible\"]\nmn = g.groupby(\"Condition\").distance.mean()\nres = vsc.judge_f(t, \"Condition\", 5.66, 0.57, mn[\"unfriendly\"] > mn[\"friendly\"])\nvsc.show(t, f\"visible only: means {mn.round(3).to_dict()}\")\nprint(\"claim:\", res)\n\"\"\", tags=[\"claim:dist-exp2-visible\"])\n\nmd(r\"\"\"\n**Result: reproduced.** With only the samples where the agents are visible, F(1, 46) = 5.66, p = .022 (1.21 against\n0.88 m).\n\"\"\")\n\nmd(r\"\"\"\n### dist-exp2-spai-ns\n\n> In Experiment 2 participants with higher social anxiety seem to keep a smaller minimal distance from both agents, but the main effect of social anxiety is not significant, nor is the interaction of condition and social anxiety.\n\"\"\")\n\ncode(r\"\"\"\nsig = []\nfor k in (\"a\", \"visible\", \"b\"):\n    m, t, g = DIST2[k]\n    b = m.beta[m.index[\"SPAI\"][0]]\n    print(f\"model {k}: SPAI F = {t.loc['SPAI', 'F']:.2f}, p = {t.loc['SPAI', 'p']:.3f}, coefficient {b:.3f} m per SD; \"\n          f\"Condition x SPAI F = {t.loc['Condition:SPAI', 'F']:.2f}, p = {t.loc['Condition:SPAI', 'p']:.3f}\")\n    if k in (\"a\", \"visible\"):\n        sig += [x for x in (\"SPAI\", \"Condition:SPAI\") if t.loc[x, \"p\"] < 0.05]\nprint(\"claim:\", \"reproduced\" if not sig else \"not_reproduced\")\n\"\"\", tags=[\"claim:dist-exp2-spai-ns\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Neither term has p < .05 in either model. The SPAI effect is F = 2.42 (p = .127) in model (a)\nand 3.16 (p = .082) with visible samples only. Its coefficient is negative, so participants with higher SPAI keep a\nsmaller minimal distance.\n\"\"\")\n\nmd(r\"\"\"\n### room-time-ns\n\n> In neither experiment does the conditioning, or social anxiety, affect the time participants spend in the same room as each agent.\n\"\"\")\n\ncode(r\"\"\"\nsig = []\ne1 = D[1][\"events\"]\ne1 = e1[~e1.VP.isin([11, 55, 63])]\nsp1 = e1[[\"VP\", \"SPAI\"]].drop_duplicates(\"VP\")\nx = e1[e1.event.str.contains(\"Habituation\") | e1.event.str.contains(\"Test\")].copy()\nx[\"phase\"] = np.where(x.event.str.contains(\"Test\"), \"Test\", \"Habituation\")\nx = x.dropna(subset=[\"duration\"]).groupby([\"VP\", \"phase\", \"Condition\"]).duration.sum().reset_index().merge(sp1, on=\"VP\")\nx = x[x.Condition.isin([\"friendly\", \"unfriendly\"])]\n_, t, _ = vsc.lmm(x, \"duration\", {\"phase\": [\"Habituation\", \"Test\"], **FU})\nvsc.show(t, f\"Exp 1: {len(x)} rows, {x.VP.nunique()} participants (11, 55 and 63 excluded)\")\nprint(x.groupby([\"phase\", \"Condition\"]).duration.mean().round(1).to_dict())\nprint(\"rows per participant:\", x.groupby(\"VP\").size().value_counts().to_dict())\nsig += [(\"Exp 1\", k) for k in t.index if t.loc[k, \"p\"] < 0.05]\ne2 = D[2][\"events\"]\nsp2 = e2[[\"VP\", \"SPAI\"]].drop_duplicates(\"VP\")\ny = e2[e2.event.str.contains(\"Test\") & e2.event.str.contains(\"With\")].dropna(subset=[\"duration\"])\ny = y.groupby([\"VP\", \"Condition\"]).duration.sum().reset_index().merge(sp2, on=\"VP\")\ny = y[y.Condition.isin([\"friendly\", \"unfriendly\"])]\n_, t2, _ = vsc.lmm(y, \"duration\", FU)\nvsc.show(t2, f\"Exp 2: {len(y)} rows, {y.VP.nunique()} participants\")\nprint(y.groupby(\"Condition\").duration.mean().round(1).to_dict())\nsig += [(\"Exp 2\", k) for k in t2.index if t2.loc[k, \"p\"] < 0.05]\nprint(\"terms with p < .05:\", sig, \"->\", \"reproduced\" if not sig else \"not_reproduced\")\n\"\"\", tags=[\"claim:room-time-ns\"])\n\nmd(r\"\"\"\n**Result: reproduced.** No term has p < .05 in either experiment. In Experiment 1 the smallest is phase x Condition x SPAI,\np = .213. In Experiment 2 the condition effect is F(1, 90) = 0.04.\n\"\"\")\n\nmd(r\"\"\"\n### fov-time-exp2\n\n> In Experiment 2 the friendly agent tends to stay in the participants' field of view longer than the unfriendly agent, but the difference is not significant.\n\"\"\")\n\ncode(r\"\"\"\nz = e2[e2.event.str.contains(\"Test\") & e2.event.str.contains(\"Vis\") & ~e2.event.str.contains(\"Actor\")]\nz = z[~(z.event.str.contains(\"Friendly\") & z.event.str.contains(\"Unfriendly\"))]\nz = z[~(z.event.str.contains(\"Neutral\") | z.event.str.contains(\"Unknown\"))]\nz = z.dropna(subset=[\"duration\"]).groupby([\"VP\", \"Condition\"]).duration.sum().reset_index().merge(sp2, on=\"VP\")\n_, t, _ = vsc.lmm(z, \"duration\", FU)\nmn = z.groupby(\"Condition\").duration.mean()\nvsc.show(t, f\"time in view: {len(z)} rows; means {mn.round(2).to_dict()} s\")\nok = (t.loc[\"Condition\", \"p\"] >= 0.05 and vsc.within(t.loc[\"Condition\", \"F\"], 3.17, 0.32) and mn[\"friendly\"] > mn[\"unfriendly\"]\n      and t.loc[\"SPAI\", \"p\"] >= 0.05 and t.loc[\"Condition:SPAI\", \"p\"] >= 0.05)\nprint(\"claim:\", \"reproduced\" if ok else \"not_reproduced\")\n\"\"\", tags=[\"claim:fov-time-exp2\"])\n\nmd(r\"\"\"\n**Result: reproduced.** F(1, 91) = 3.17, p = .078. The friendly agent is in view longer (49.4 against 39.6 s), and\nneither SPAI term has p < .05.\n\"\"\")\n\nmd(r\"\"\"\n### clicks-exp1\n\n> In the test phase of Experiment 1 participants try to interact with the friendly agent more often than with the unfriendly agent, with no effect of social anxiety.\n\"\"\")\n\ncode(r\"\"\"\nc = D[1][\"events\"]\nc = c[c.event.str.contains(\"Clicked\")].groupby([\"VP\", \"Condition\"]).event.count().rename(\"click_count\").reset_index()\nsp = D[1][\"events\"][[\"VP\", \"SPAI\"]].drop_duplicates(\"VP\")\nbase = pd.concat([sp.assign(Condition=\"friendly\"), sp.assign(Condition=\"unfriendly\")])\nc = base.merge(c, on=[\"VP\", \"Condition\"], how=\"left\").fillna({\"click_count\": 0})\n_, t, _ = vsc.lmm(c, \"click_count\", FU)\nmn = c.groupby(\"Condition\").click_count.agg([\"mean\", \"sum\"])\nvsc.show(t, f\"clicks: {len(c)} rows\")\nprint(mn.to_string())\nres = vsc.judge_f(t, \"Condition\", 11.70, 1.17, mn.loc[\"friendly\", \"mean\"] > mn.loc[\"unfriendly\", \"mean\"])\nif t.loc[\"SPAI\", \"p\"] < 0.05 or t.loc[\"Condition:SPAI\", \"p\"] < 0.05:\n    res = \"not_reproduced\"\nprint(\"claim:\", res)\n\"\"\", tags=[\"claim:clicks-exp1\"])\n\nmd(r\"\"\"\n**Result: reproduced.** F(1, 46) = 11.70, p = .001. There are 69 clicks on the friendly agent against 47 on the\nunfriendly one, and the SPAI terms have p = .679 and .568.\n\"\"\")\n\nmd(r\"\"\"\n## Supplement: physiology by phase\n\n`plot_physio_diff`: phase means minus the practice baseline (`Orientation`), the exclusions of `check_physio` for\nECG and EDA, and in Experiment 2 the test-phase rows split into alone and with the friendly or unfriendly agent.\nPost-hoc contrasts are Holm-adjusted within each family, as `post_hoc(p_adjust=\"holm\")` does.\n\"\"\")\n\ncode(r\"\"\"\nDV = {\"hr\": \"HR (Mean)\", \"eda\": \"SCL (Mean)\", \"pupil\": \"Pupil Dilation (Mean)\"}\nSUP = {}\nfor w in (1, 2):\n    for phys in (\"hr\", \"eda\", \"pupil\"):\n        df, dv = D[w][phys], DV[phys]\n        if phys != \"pupil\":\n            df = df[~df.VP.isin(usable_excluded(w, phys)[0])]\n        base_ = df[df.Phase.str.contains(\"Orientation\")][[\"VP\", dv]].rename(columns={dv: \"Baseline\"})\n        s = df[df.Phase.str.contains(\"Habituation\") | df.Phase.str.contains(\"Test\") & ~df.Phase.str.contains(\"Clicked\")].merge(base_, on=\"VP\", how=\"left\")\n        s[dv] = s[dv] - s[\"Baseline\"]\n        s[\"phase\"] = np.where(s.Phase.str.contains(\"Test\"), \"Test\", \"Habituation\")\n        if w == 2:\n            s = s[~s.Phase.str.contains(\"Visible\") | s.Phase.str.contains(\"Habituation\")]\n            s = s[~(s.Phase.str.contains(\"Friendly\") & s.Phase.str.contains(\"Unfriendly\"))]\n            s = s[~(s.Phase.str.contains(\"Neutral\") | s.Phase.str.contains(\"Unknown\"))]\n            s.loc[s.Phase.str.contains(\"Habituation\"), \"Condition\"] = \"neutral\"\n            s.loc[s.Phase.str.contains(\"Alone\"), \"Condition\"] = \"alone\"\n        g = s.groupby([\"VP\", \"phase\", \"Condition\"]).agg(y=(dv, \"mean\"), SPAI=(\"SPAI\", \"first\")).reset_index().dropna(subset=[\"y\"])\n        if w == 1:\n            c1 = g[g.Condition.isin([\"friendly\", \"unfriendly\"])]\n            m, t, _ = vsc.lmm(c1, \"y\", {\"phase\": [\"Habituation\", \"Test\"], **FU})\n            post = {ph: vsc.emm_contrast(m, \"Condition\", \"friendly\", \"unfriendly\", {\"phase\": ph}) for ph in (\"Habituation\", \"Test\")}\n            SUP[(w, phys)] = dict(tab=t, post=post, means=c1.groupby([\"phase\", \"Condition\"]).y.mean().unstack(), n=c1.VP.nunique())\n            vsc.show(t, f\"Exp 1 {phys}: {len(c1)} rows, {c1.VP.nunique()} participants\")\n            print(\"   means\\n\", SUP[(w, phys)][\"means\"].round(3).to_string())\n            for ph, r in post.items():\n                print(f\"   friendly - unfriendly within {ph}: estimate {r[0]:.3f}, t({r[2]:.2f}) = {r[1]:.2f}, p = {r[3]:.3f}\")\n        else:\n            p_ = g.copy()\n            p_ = p_.groupby([\"VP\", \"phase\"]).agg(y=(\"y\", \"mean\"), SPAI=(\"SPAI\", \"first\")).reset_index()\n            mp, tp, _ = vsc.lmm(p_, \"y\", {\"phase\": [\"Habituation\", \"Test\"]}, covariates=[])\n            tt = g[(g.phase == \"Test\") & g.Condition.isin([\"alone\", \"friendly\", \"unfriendly\"])]\n            mc, tc, _ = vsc.lmm(tt, \"y\", {\"Condition\": [\"alone\", \"friendly\", \"unfriendly\"]})\n            pairs = [(\"alone\", \"friendly\"), (\"alone\", \"unfriendly\"), (\"friendly\", \"unfriendly\")]\n            raw = [vsc.emm_contrast(mc, \"Condition\", a_, b_) for a_, b_ in pairs]\n            adj = vsc.holm([r[3] for r in raw])\n            SUP[(w, phys)] = dict(tab_phase=tp, tab_test=tc, post={pr: (r, pa) for pr, r, pa in zip(pairs, raw, adj)},\n                                  means_phase=p_.groupby(\"phase\").y.mean(), means_test=tt.groupby(\"Condition\").y.mean())\n            vsc.show(tp, f\"Exp 2 {phys} phase model: {len(p_)} rows; means {p_.groupby('phase').y.mean().round(3).to_dict()}\")\n            vsc.show(tc, f\"Exp 2 {phys} test-phase model: {len(tt)} rows; means {tt.groupby('Condition').y.mean().round(3).to_dict()}\")\n            for pr, r, pa in zip(pairs, raw, adj):\n                print(f\"   {pr[0]} - {pr[1]}: t({r[2]:.2f}) = {r[1]:.2f}, p = {r[3]:.3f}, Holm p = {pa:.3f}\")\n\"\"\")\n\nmd(r\"\"\"\n### supp-hr-phase\n\n> In Experiment 1 heart rate is higher in the habituation than in the test phase, with no difference between conditions in the test phase; in Experiment 2 the phase effect is not significant.\n\"\"\")\n\ncode(r\"\"\"\nv1, v2 = SUP[(1, \"hr\")], SUP[(2, \"hr\")]\nmn = v1[\"means\"]\na_ = vsc.judge_f(v1[\"tab\"], \"phase\", 14.32, 1.43, mn.loc[\"Habituation\"].mean() > mn.loc[\"Test\"].mean())\nb_ = v1[\"post\"][\"Test\"][3] >= 0.05\nc_ = v2[\"tab_phase\"].loc[\"phase\", \"p\"] >= 0.05\nprint(f\"Exp 1 phase F(1, {v1['tab'].loc['phase', 'DenDF']:.2f}) = {v1['tab'].loc['phase', 'F']:.2f} -> {a_}\")\nprint(f\"Exp 1 test-phase friendly - unfriendly t({v1['post']['Test'][2]:.2f}) = {v1['post']['Test'][1]:.2f}, p = {v1['post']['Test'][3]:.3f} -> no difference: {b_}\")\nprint(f\"Exp 2 phase F(1, {v2['tab_phase'].loc['phase', 'DenDF']:.0f}) = {v2['tab_phase'].loc['phase', 'F']:.2f}, p = {v2['tab_phase'].loc['phase', 'p']:.3f} -> not significant: {c_}\")\nprint(f\"Exp 1 Condition main effect (not part of the criterion): F = {v1['tab'].loc['Condition', 'F']:.2f}, p = {v1['tab'].loc['Condition', 'p']:.3f}\")\nprint(\"claim:\", \"reproduced\" if a_ == \"reproduced\" and b_ and c_ else \"not_reproduced\")\n\"\"\", tags=[\"claim:supp-hr-phase\"])\n\nmd(r\"\"\"\n**Result: reproduced.** In Experiment 1 phase F(1, 112.13) = 14.32, with heart rate higher in habituation. The\ntest-phase contrast is t(111.68) = 0.99, p = .324. In Experiment 2 phase F(1, 41) = 3.32, p = .076. The Experiment 1\nmodel also has a condition main effect, p = .019, which the claim does not address.\n\"\"\")\n\nmd(r\"\"\"\n### supp-scl-phase\n\n> Skin conductance level is higher in the test than in the habituation phase in both experiments; in Experiment 1 phase interacts with social anxiety and the conditions do not differ within the test phase, and in Experiment 2 condition affects test-phase skin conductance only through a difference between the friendly agent's room and being alone.\n\"\"\")\n\ncode(r\"\"\"\nv1, v2 = SUP[(1, \"eda\")], SUP[(2, \"eda\")]\nmn = v1[\"means\"]\nc1 = vsc.judge_f(v1[\"tab\"], \"phase\", 30.12, 3.01, mn.loc[\"Test\"].mean() > mn.loc[\"Habituation\"].mean())\nc2 = vsc.judge_f(v1[\"tab\"], \"phase:SPAI\", 4.19, 0.42, True)\nc3 = v1[\"post\"][\"Test\"][3] >= 0.05\nc4 = vsc.judge_f(v2[\"tab_phase\"], \"phase\", 21.86, 2.19, v2[\"means_phase\"][\"Test\"] > v2[\"means_phase\"][\"Habituation\"])\nc5 = vsc.judge_f(v2[\"tab_test\"], \"Condition\", 3.49, 0.35, True)\npf_alone = v2[\"post\"][(\"alone\", \"friendly\")][1]\npf_unf = v2[\"post\"][(\"friendly\", \"unfriendly\")][1]\nc6 = pf_alone < 0.05 and pf_unf >= 0.05\nprint(f\"Exp 1 phase F = {v1['tab'].loc['phase', 'F']:.2f} -> {c1}; phase x SPAI F = {v1['tab'].loc['phase:SPAI', 'F']:.2f}, p = {v1['tab'].loc['phase:SPAI', 'p']:.3f} -> {c2}\")\nprint(f\"Exp 1 test-phase friendly - unfriendly t({v1['post']['Test'][2]:.2f}) = {v1['post']['Test'][1]:.2f}, p = {v1['post']['Test'][3]:.3f} -> {c3}\")\nprint(f\"Exp 2 phase F = {v2['tab_phase'].loc['phase', 'F']:.2f} -> {c4}; test-phase Condition F({v2['tab_test'].loc['Condition', 'NumDF']}, \"\n      f\"{v2['tab_test'].loc['Condition', 'DenDF']:.2f}) = {v2['tab_test'].loc['Condition', 'F']:.2f} -> {c5}\")\nprint(f\"Exp 2 Holm p: alone vs friendly {pf_alone:.3f}, friendly vs unfriendly {pf_unf:.3f}, alone vs unfriendly {v2['post'][('alone', 'unfriendly')][1]:.3f} -> {c6}\")\nprint(f\"Exp 1 Condition main effect (not part of the criterion): F = {v1['tab'].loc['Condition', 'F']:.2f}, p = {v1['tab'].loc['Condition', 'p']:.3f}\")\nfull = all(x == \"reproduced\" for x in (c1, c2, c4, c5)) and c3 and c6\nprint(\"claim:\", \"reproduced\" if full else (\"partially_reproduced\" if c1 == c4 == \"reproduced\" else \"not_reproduced\"))\n\"\"\", tags=[\"claim:supp-scl-phase\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Every part holds with the supplement's values. Phase F = 30.12 and 21.86, with skin conductance\nhigher in the test phase. Phase x SPAI is F = 4.19, p = .043. The Experiment 1 test-phase contrast has p = .326. In\nExperiment 2 the test-phase condition effect is F(2, 76.09) = 3.49, with Holm p = .034 for alone against friendly and\n.168 for friendly against unfriendly.\n\"\"\")\n\nmd(r\"\"\"\n### supp-pupil-phase\n\n> Pupils are wider in the test than in the habituation phase of Experiment 2; no other effect on average pupil diameter is significant.\n\"\"\")\n\ncode(r\"\"\"\nv1, v2 = SUP[(1, \"pupil\")], SUP[(2, \"pupil\")]\na_ = vsc.judge_f(v2[\"tab_phase\"], \"phase\", 25.89, 2.59, v2[\"means_phase\"][\"Test\"] > v2[\"means_phase\"][\"Habituation\"])\nothers = [(\"Exp 1\", k, round(v1[\"tab\"].loc[k, \"p\"], 3)) for k in v1[\"tab\"].index if v1[\"tab\"].loc[k, \"p\"] < 0.05]\nothers += [(\"Exp 2 test\", k, round(v2[\"tab_test\"].loc[k, \"p\"], 3)) for k in v2[\"tab_test\"].index if v2[\"tab_test\"].loc[k, \"p\"] < 0.05]\nprint(f\"Exp 2 phase F(1, {v2['tab_phase'].loc['phase', 'DenDF']:.0f}) = {v2['tab_phase'].loc['phase', 'F']:.2f}, means {v2['means_phase'].round(3).to_dict()} -> {a_}\")\nprint(\"smallest p among the other terms:\", min(v1[\"tab\"].p.min(), v2[\"tab_test\"].p.min()).round(3), \"| other terms with p < .05:\", others)\nprint(\"claim:\", \"reproduced\" if a_ == \"reproduced\" and not others else \"not_reproduced\")\n\"\"\", tags=[\"claim:supp-pupil-phase\"])\n\nmd(r\"\"\"\n**Result: reproduced.** In Experiment 2 phase F(1, 45) = 25.89, with wider pupils in the test phase. No other term of\nthe pupil models has p < .05; the smallest is the Experiment 1 phase term, p = .089.\n\"\"\")\n\ncode(r\"\"\"\nprint(f\"notebook ran in {time.time() - T0:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024} MB\")\n\"\"\")\n\nmd(r\"\"\"\n## Summary\n\nSUMMARY_PLACEHOLDER\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, \"entries/gado-2025/reproduce_gado_2025.ipynb\")\nprint(len(cells), \"cells\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/w/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'EOF'
p='build_nb.py'; s=open(p).read()
s=s.replace('critical length {runs[0][2][e].__array__().__len__() and np.quantile(runs[0][2][e], .95)}','critical length {np.quantile(runs[0][2][e], .95)}')
open(p,'w').write(s)
EOF
. ../v/bin/activate && uv pip install -q nbformat && python build_nb.py && python - <<'EOF'
import nbformat
nb=nbformat.read('entries/gado-2025/reproduce_gado_2025.ipynb',4)
open('/tmp/claude-1001/w/nb_script.py','w').write('\n\n'.join(c.source for c in nb.cells if c.cell_type=='code').replace('plt.subplots','plt.subplots'))
EOF
cd entries/gado-2025 && MPLBACKEND=Agg timeout 3000 python $TMPDIR/w/nb_script.py > $TMPDIR/w/out.txt 2>&1; echo exit $?; tail -5 $TMPDIR/w/out.txt
```

```
122 cells
exit 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/nb_script.py", line 5, in <module>
    import vsc
ModuleNotFoundError: No module named 'vsc'
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate && MPLBACKEND=Agg PYTHONPATH=. timeout 3000 python $TMPDIR/w/nb_script.py > $TMPDIR/w/out.txt 2>&1; echo exit $?; tail -5 $TMPDIR/w/out.txt
```

```
exit 1
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/lib/_index_tricks_impl.py", line 923, in fill_diagonal
    a.flat[:end:step] = val
    ~~~~~~^^^^^^^^^^^
ValueError: underlying array is read-only
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -i 's/c = wide.T.corr(min_periods=50).to_numpy()/c = wide.T.corr(min_periods=50).to_numpy().copy()/' build_nb.py && . ../v/bin/activate && python build_nb.py >/dev/null && python - <<'EOF'
import nbformat
nb=nbformat.read('entries/gado-2025/reproduce_gado_2025.ipynb',4)
open('/tmp/claude-1001/w/nb_script.py','w').write('\n\n'.join(c.source for c in nb.cells if c.cell_type=='code'))
EOF
cd entries/gado-2025 && MPLBACKEND=Agg PYTHONPATH=. timeout 3000 python $TMPDIR/w/nb_script.py > $TMPDIR/w/out.txt 2>&1; echo exit $?; tail -5 $TMPDIR/w/out.txt
```

```
exit 1
                 ~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/nb_script.py", line 252, in sig_clusters
    return tab[(tab.effect == effect) & (tab.p_cluster < 0.05)]
                ^^^^^^^^^^
AttributeError: 'tuple' object has no attribute 'effect'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'EOF'
p='build_nb.py'; s=open(p).read()
s=s.replace('''def sig_clusters(res, effect):
    tab = res[0]''','''def sig_clusters(res, effect):
    if isinstance(res, dict):  # the runs of run_cluster: take the claim's own seed
        res = res[0]
    tab = res[0]''')
open(p,'w').write(s)
EOF
. ../v/bin/activate && python build_nb.py >/dev/null && python - <<'EOF'
import nbformat
nb=nbformat.read('entries/gado-2025/reproduce_gado_2025.ipynb',4)
open('/tmp/claude-1001/w/nb_script.py','w').write('\n\n'.join(c.source for c in nb.cells if c.cell_type=='code'))
EOF
cd entries/gado-2025 && MPLBACKEND=Agg PYTHONPATH=. timeout 3000 python $TMPDIR/w/nb_script.py > $TMPDIR/w/out.txt 2>&1; echo exit $?; tail -5 $TMPDIR/w/out.txt
```

```
exit 0
claim: reproduced
Exp 2 phase F(1, 45) = 25.89, means {'Habituation': 0.059, 'Test': 0.209} -> reproduced
smallest p among the other terms: 0.089 | other terms with p < .05: []
claim: reproduced
notebook ran in 432 s; peak memory 401 MB
```

**Agent calls Bash**

```bash
date -u; sed -n 1,140p $TMPDIR/w/out.txt
```

```
Mon Dec 21 04:48:38 UTC 2026
/tmp/claude-1001/w/nb_script.py:75: RuntimeWarning: All-NaN slice encountered
  print(f"Exp {w} {phys}: highest correlation between two participants' traces {np.nanmax(c):.3f}")
osf:mc85y 2025-02-05T10:29:53.033055
loaded in 33 s; peak memory 401 MB
===== Experiment 1
ratings            rows   1392  participants  48
scores_summary     rows     59  participants  59
gaze               rows   1920  participants  48
events             rows   1030  participants  48
hr                 rows    855  participants  43
eda                rows    957  participants  48
pupil              rows    961  participants  48
hr_interaction     rows   8645  participants  43
eda_interaction    rows   6420  participants  38
pupil_interaction  rows  12920  participants  48
distance_vh        rows 173276  participants  48
scores_summary exclude flag: {False: 48, True: 11} | gender: {'female': 59}
  ratings            participants not among the 48 kept: []; kept but absent: 0
  gaze               participants not among the 48 kept: []; kept but absent: 0
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 230,420p $TMPDIR/w/out.txt
```

```
Exp 2 hr: participants 42, with both interactions 42, interactions dropped for no SCR 0, missing samples 0
Exp 2 eda: participants 31, with both interactions 16, interactions dropped for no SCR 2, missing samples 0
Exp 2 pupil: participants 48, with both interactions 46, interactions dropped for no SCR 0, missing samples 0
Exp 1 heart rate, reading (b), repeated-measures ANCOVA
   effect  start_s  end_s  length  critical_95  p_cluster
condition      0.8    1.9      11         10.0      0.038
condition      3.2    4.7      15         10.0      0.014
     SPAI      1.6    1.8       2         10.0      0.223
     SPAI      4.8    5.1       3         10.0      0.198
   significant condition clusters under the five seeds: [2, 1, 1, 2, 1]
   significant SPAI clusters under the five seeds: [0, 0, 0, 0, 0]
   significant condition:SPAI clusters under the five seeds: [0, 0, 0, 0, 0]
Exp 1 heart rate, reading (a), the code's OLS (variant)
   effect  start_s  end_s  length  critical_95  p_cluster
condition      0.8    1.8      10         10.0      0.045
condition      3.3    4.6      13         10.0      0.016
     SPAI      1.2    2.0       8         12.0      0.122
     SPAI      4.6    5.1       5         12.0      0.198
   significant condition clusters under the five seeds: [2]
   significant SPAI clusters under the five seeds: [0]
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 140,229p $TMPDIR/w/out.txt | grep -v "^ \|^term\|^Condition\|^SPAI" ; sed -n 420,700p $TMPDIR/w/out.txt
```

```
Exp 2 Likeability: 96 ratings from 48 participants; means {'friendly': 69.5, 'unfriendly': 17.2}; SPAI coefficient 3.65; participant sd / residual sd 0.40
Exp 2 Fear: 96 ratings from 48 participants; means {'friendly': 9.9, 'unfriendly': 34.6}; SPAI coefficient 6.36; participant sd / residual sd 0.66
Exp 2 Anger: 96 ratings from 48 participants; means {'friendly': 8.4, 'unfriendly': 47.9}; SPAI coefficient 1.33; participant sd / residual sd 0.55
Exp 2 Attractiveness: 96 ratings from 48 participants; means {'friendly': 41.0, 'unfriendly': 20.9}; SPAI coefficient -0.32; participant sd / residual sd 0.55
Exp 2 Behavior: 96 ratings from 48 participants; means {'friendly': 78.5, 'unfriendly': 9.8}; SPAI coefficient 3.08; participant sd / residual sd 0.00
Exp 1: F(1, 46) = 209.54, p = 9.6e-19; expected 209.54 +/- 20.95; friendly higher: True -> reproduced
Exp 2: F(1, 46) = 177.85, p = 2e-17; expected 177.85 +/- 17.79; friendly higher: True -> reproduced
claim: reproduced
variant, four levels, Exp 1 Likeability: Condition F(3, 184.0) = 62.42, p = 7e-28; means {'friendly': 70.5, 'neutral': 42.6, 'unfriendly': 18.1, 'unknown': 49.8}
variant, four levels, Exp 1 Fear: Condition F(3, 138.0) = 18.40, p = 4.2e-10; means {'friendly': 12.7, 'neutral': 20.3, 'unfriendly': 33.9, 'unknown': 16.8}
variant, four levels, Exp 1 Anger: Condition F(3, 138.0) = 48.18, p = 2.3e-21; means {'friendly': 7.4, 'neutral': 22.0, 'unfriendly': 45.2, 'unknown': 8.0}
variant, four levels, Exp 2 Likeability: Condition F(3, 138.0) = 63.98, p = 5.5e-26; means {'friendly': 69.5, 'neutral': 39.7, 'unfriendly': 17.2, 'unknown': 48.1}
variant, four levels, Exp 2 Fear: Condition F(3, 138.0) = 20.11, p = 7.2e-11; means {'friendly': 9.9, 'neutral': 19.7, 'unfriendly': 34.6, 'unknown': 18.8}
variant, four levels, Exp 2 Anger: Condition F(3, 138.0) = 48.17, p = 2.3e-21; means {'friendly': 8.4, 'neutral': 26.7, 'unfriendly': 47.9, 'unknown': 7.3}
Exp 1: F(1, 46) = 48.04, p = 1.2e-08; expected 48.04 +/- 4.8; unfrien
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'EOF'
p='build_nb.py'; s=open(p).read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b)
rep('''        wide = wide.dropna(axis=1, thresh=int(0.9 * len(wide)))
        c = wide.T.corr(min_periods=50).to_numpy().copy()''','''        c = wide.T.corr(min_periods=30).to_numpy().copy()''')
rep('''Clock check. The physiological traces are already cut at each interaction's onset (time 0) and the
distances are already per test-phase sample, so the files hold no separate clock to align. Where the
alignment can be tested, a response should be absent at time 0 and follow it: the cell below shows the
condition contrast (unfriendly minus friendly) in the first 0.3 s and at its largest after that, for heart
rate and pupil, and the same contrast with every trace shifted by a random lag.''','''Clock check. The physiological traces are already cut at each interaction's onset (time 0) and the
distances are already per test-phase sample, so the files hold no separate clock to align. Where the
alignment can be tested, a condition contrast should be absent at time 0 and appear after it. The cell below
gives the contrast (unfriendly minus friendly) in the first 0.3 s and at its largest after that, for heart
rate and pupil.''')
rep('''rng_clock = np.random.default_rng(seed("acq-hr-exp1") + 7)
''','')
rep('''        diff = unf - fr
        # shift each trace by a random lag of 1 to 3 s (wrapping), which breaks onset locking
        Ys = np.array([np.roll(y, rng_clock.integers(10, 31)) for y in Y])
        diff_s = np.nanmean(Ys[obs.condition == "unfriendly"], axis=0) - np.nanmean(Ys[obs.condition == "friendly"], axis=0)
        print(f"Exp {w} {phys}: |unf - fr| mean over 0-0.3 s {np.abs(diff[:4]).mean():.3f}, largest after {np.nanmax(np.abs(diff[4:])):.3f} "
              f"at {(np.nanargmax(np.abs(diff[4:])) + 4) / 10:.1f} s; with shifted traces largest {np.nanmax(np.abs(diff_s)):.3f}")''','''        diff = unf - fr
        print(f"Exp {w} {phys}: |unf - fr| mean over 0-0.3 s {np.abs(diff[:4]).mean():.3f}, largest after {np.nanmax(np.abs(diff[4:])):.3f} "
              f"at {(np.nanargmax(np.abs(diff[4:])) + 4) / 10:.1f} s")''')
rep('''The interaction traces of heart rate, skin conductance and pupil diameter start at 0 at every onset:''','''In both experiments the contrast is near zero over the first 0.3 s and largest 1 to 4 s after onset. This is
consistent with traces aligned to the interaction onsets, but it does not prove it.

The interaction traces of heart rate, skin conductance and pupil diameter start near 0 at every onset:''')
rep('''**Result: reproduced.** Under the repeated-measures model two condition clusters are significant, about 0.8 to 1.9 s,
where the unfriendly mean is above the friendly one, and 3.2 to 4.7 s, where it is below. The code's OLS model gives
the same two clusters. The cluster p-values and how they vary with the seed are printed above.''','''**Result: reproduced, sensitive to the seed.** Under the claim's seed and the repeated-measures model, two condition
clusters are significant. In the first, 0.8 to 1.9 s (p = .038), the unfriendly mean is above the friendly one. In the
second, 3.2 to 4.7 s (p = .014), it is below. The first cluster is 11 samples long, at the 95th percentile of the null
(10 samples). Under the seed plus 1000, 2000 and 4000 only the second cluster is significant, which would make the
claim partially reproduced. The code's OLS model gives the same two clusters (p = .045 and .016).''')
rep('''**Result: reproduced.** In Experiment 2 two condition clusters are significant, about 0.6 to 2.1 s (unfriendly higher)
and 3.4 to 5.0 s (unfriendly lower), the pattern of Experiment 1. Reading (a) gives the same.''','''**Result: reproduced.** In Experiment 2 two condition clusters are significant, 0.6 to 2.1 s (unfriendly higher, p = .017)
and 3.4 to 5.0 s (unfriendly lower, p = .014), the pattern of Experiment 1. All five seeds and reading (a) give the same.''')
rep('''the window), with the unfriendly mean above the friendly one. In Experiment 2 the significant cluster runs from about
2.3 to 4.7 s, also with the unfriendly mean above.''','''the window), with the unfriendly mean above the friendly one. In Experiment 2 the significant cluster runs from 2.3 to
4.8 s (p = .001), also with the unfriendly mean above. All five seeds and reading (a) agree.''')
rep('''**Result: reproduced.** Under the repeated-measures model no condition cluster is significant in either experiment.
The model rests on only 17 and 16 participants with both interactions, since `eda_interaction.csv` lacks one or both
traces for many participants (finding cell above). The variants are printed above. The code's OLS model gives one
significant condition cluster in Experiment 2, so the absence depends on the model; the Methods' model is the one judged.''','''**Result: reproduced.** Under the repeated-measures model no cluster is significant in either experiment, under any
of the five seeds. The test rests on only 17 and 16 participants with both interactions, because `eda_interaction.csv`
lacks one or both traces for many participants (finding cell above). In Experiment 2 the variants find a
non-significant condition cluster at 3.6 to 4.7 s: p = .069 with the code's OLS model and p = .10 with the LMM over every
interaction (200 permutations). The unfriendly mean there is lower than the friendly one.''')
rep('''**Result: see the printed outcome.** The SPAI and Condition x SPAI clusters for heart rate and pupil diameter, under
this claim's seed and the four others, are printed above with their lengths and permutation p-values.''','''**Result: reproduced.** No SPAI or Condition x SPAI cluster is significant for heart rate or pupil diameter, in either
experiment, under any of the five seeds or under reading (a). The closest are in Experiment 2 heart rate: a SPAI
cluster at 3.0 to 3.9 s (p = .078) and a Condition x SPAI cluster at 1.6 to 2.6 s (p = .064).''')
open(p,'w').write(s)
EOF
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'EOF'
p='build_nb.py'; s=open(p).read()
summary = r'''| Claim | Outcome |
|---|---|
| sample-exp1, sample-exp2 | reproduced |
| ratings-likeability, ratings-fear, ratings-anger, ratings-attractiveness-behavior | reproduced |
| ratings-fear-spai, ratings-fear-interaction-exp2, ratings-other-effects-ns | reproduced |
| acq-hr-exp1 | reproduced (seed-sensitive: 3 of 5 seeds give one cluster) |
| acq-hr-exp2, acq-pupil, acq-scr-none, acq-physio-no-spai | reproduced |
| physio-data-quality | partially reproduced (pupil usable data 96.91 and 95.85%, paper 89.81 and 88.23%) |
| acq-dwell-roi, acq-dwell-condition, acq-dwell-spai-exp2, acq-shifts-condition, acq-shifts-roi-exp1 | reproduced |
| test-dwell-exp1, test-shifts-exp1, test-shifts-roi, test-gaze-exp2-ns | reproduced |
| dist-exp1-phase, dist-exp1-three-way, dist-exp1-phase-condition-ns | reproduced |
| dist-exp2-condition | reproduced under the code's sample selection, an assumption; not with every test-phase sample |
| dist-exp2-visible, dist-exp2-spai-ns | reproduced |
| room-time-ns, fov-time-exp2, clicks-exp1 | reproduced |
| supp-hr-phase, supp-scl-phase, supp-pupil-phase | reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

**How the analysis differs from the paper's.** The LMMs are fitted by `vsc.lmm` because R and Pymer4 cannot run
here. It gives the paper's F values and Satterthwaite df to two decimals wherever the paper prints them, including the
df of 92 and 91 where the participant variance is at zero. The cluster tests judge the repeated-measures ANCOVA the
Methods name. The paper's code fits a different model (OLS with the participant number as a numeric regressor), which
is shown as a variant and gives the same outcomes. Post-hoc tests use Satterthwaite df and match the supplement's t
and df. The Experiment 2 minimal-distance analysis rests on the code's choice of samples, which the Methods do not
describe.

**What was found about the dataset.** The aggregated tables hold every variable the claims need, for the 48
participants of each experiment, and give the paper's numbers. Four problems were found:
- The `Proportion` column of `pupil.csv` gives 96.91 and 95.85% usable pupil data. The paper reports 89.81 and 88.23%,
  and the paper's code printed 88.23% for Experiment 2.
- `eda_interaction.csv` holds skin conductance traces for both interactions of only 17 and 18 participants (34 and 31
  with any). The Figure 3 legend gives N = 37 and 41.
- `pupil_interaction.csv` lacks one or both interactions for 4 participants in Experiment 1 and 2 in Experiment 2.
  The legend gives 48 each.
- The tables have no codebook. For example, the heart-rate column of `hr_interaction.csv` is named `ECG`, and
  participants excluded for physiology are partly missing from the files and partly present.
'''
s=s.replace('SUMMARY_PLACEHOLDER', summary)
open(p,'w').write(s)
EOF
cd $TMPDIR/w && . ../v/bin/activate && python build_nb.py
```

```
122 cells
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/gado-2025 && cat > requirements.in <<'EOF'
aiohttp
fsspec
matplotlib
numpy
pandas
requests
scipy
statsmodels
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: gado-2025
type: reproduction
title: Single social interactions and approach-avoidance in virtual reality (Gado & Gamer 2025)
description: Tests the findings of Gado and Gamer (2025) on the aggregated data of OSF project mc85y, which
  holds the ratings, gaze, interpersonal distance, room events and physiology of the 48 participants of
  each of two experiments. It refits the paper's linear mixed models, with Satterthwaite F-tests computed
  in Python, and repeats the cluster-based permutation tests on heart rate, skin conductance and pupil
  diameter in the acquisition phase.
license: Apache-2.0
notebooks:
- path: reproduce_gado_2025.ipynb
  title: Reproducing Gado & Gamer (2025) from OSF mc85y
  runtime_minutes: 8
helpers:
- vsc.py
related:
- id: osf:mc85y/2025-02-05T10:29:53.033055
  relation: uses_data
- id: doi:10.3758/s13428-025-02627-0
  relation: reproduces
EOF
cd ../.. && python tools/entry.py lock entries/gado-2025 2>&1 | tail -3 && python tools/entry.py check entries/gado-2025 2>&1 | tail -8
```

```
wrote gado-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py all entries/gado-2025 2>&1 | tail -15
```

```
Mon Dec 21 04:49:42 UTC 2026
Installed kernelspec registry-gado-2025 in executed/gado-2025/.venv/share/jupyter/kernels/registry-gado-2025
0 error(s)
pass  reproduce_gado_2025.ipynb  (448 s)

real	7m35.879s
user	7m4.958s
sys	0m2.257s
```

**Agent calls Bash**

```bash
ls executed/gado-2025/; python3 - <<'EOF'
import nbformat
nb=nbformat.read('executed/gado-2025/reproduce_gado_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    txt=''.join(o.get('text','') for o in c.outputs if o.get('output_type')=='stream')
    tags=c.metadata.get('tags',[])
    lines=[l for l in txt.splitlines() if 'claim:' in l or 'seed +' in l or 'highest corr' in l or 'clock' in l or '0-0.3' in l or 'ran in' in l]
    if lines: print(tags, *lines, sep='\n  ')
    errs=[o for o in c.outputs if o.get('output_type')=='error']
    if errs: print('ERROR', tags)
EOF
```

```
reproduce_gado_2025.ipynb
result.json
['duplicates']
  Exp 1 hr: highest correlation between two participants' traces 0.933
  Exp 1 eda: highest correlation between two participants' traces 0.984
  Exp 1 pupil: highest correlation between two participants' traces 0.928
  Exp 2 hr: highest correlation between two participants' traces 0.929
  Exp 2 eda: highest correlation between two participants' traces 0.990
  Exp 2 pupil: highest correlation between two participants' traces 0.934
['clock']
  Exp 1 hr: |unf - fr| mean over 0-0.3 s 0.094, largest after 2.199 at 1.1 s
  Exp 1 pupil: |unf - fr| mean over 0-0.3 s 0.028, largest after 0.456 at 3.5 s
  Exp 2 hr: |unf - fr| mean over 0-0.3 s 0.351, largest after 2.059 at 0.9 s
  Exp 2 pupil: |unf - fr| mean over 0-0.3 s 0.015, largest after 0.230 at 4.0 s
['claim:ratings-likeability']
  claim: reproduced
['claim:ratings-fear']
  claim: reproduced
['claim:ratings-anger']
  claim: reproduced
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'EOF'
p='build_nb.py'; s=open(p).read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b,1)
rep('''        np.fill_diagonal(c, np.nan)
        print(f"Exp {w} {phys}: highest correlation between two participants' traces {np.nanmax(c):.3f}")''','''        np.fill_diagonal(c, np.nan)
        i, j = np.unravel_index(np.nanargmax(c), c.shape)
        both_ = wide.iloc[[i, j]].dropna(axis=1)
        print(f"Exp {w} {phys}: highest correlation between two participants' traces {np.nanmax(c):.3f} "
              f"(participants {wide.index[i]} and {wide.index[j]}, {both_.shape[1]} shared samples, "
              f"largest absolute difference {np.abs(both_.iloc[0] - both_.iloc[1]).max():.3f})")''')
rep('''md(r"""
## Ratings
''','''md(r"""
## Samples

### sample-exp1

> Experiment 1 recruited 64 participants to obtain 48 valid data sets, all female, mean age 23.1 years (SD 3.3, range 18 to 32).

### sample-exp2

> Experiment 2 recruited 70 participants, excluded 22, and kept 48, all female, mean age 23.5 years (SD 4.0, range 19 to 37).

`scores_summary.csv` holds one row per participant with questionnaire scores and an `exclude` flag. The included
participants are those not flagged, as in the paper's code (scores_ratings.ipynb).
""")

code(r"""
SAMPLE = {}
for w, exp_n, exp_mean, exp_sd, exp_range, recruited in ((1, 48, 23.1, 3.3, (18, 32), 64), (2, 48, 23.5, 4.0, (19, 37), 70)):
    s = D[w]["scores_summary"]
    k = s[~s["exclude"]]
    mean, sd = k.age.mean(), k.age.std()
    ok = (len(k) == exp_n and round(mean, 1) == exp_mean and round(sd, 1) == exp_sd
          and (k.age.min(), k.age.max()) == exp_range and (k.gender == "female").all())
    SAMPLE[w] = [len(k), round(mean, 2), round(sd, 2)]
    print(f"Exp {w}: rows {len(s)} (recruited per paper {recruited}; ID range {s.ID.min()} to {s.ID.max()}, "
          f"absent IDs {sorted(set(range(1, recruited + 1)) - set(s.ID))}), excluded {int(s.exclude.sum())}, included {len(k)}; "
          f"age mean {mean:.2f}, SD {sd:.2f}, range {k.age.min():.0f} to {k.age.max():.0f}; female {int((k.gender == 'female').sum())}")
    print(f"   claim sample-exp{w}:", "reproduced" if ok else "not_reproduced", "| measured", SAMPLE[w])
""", tags=["claim:sample-exp1", "claim:sample-exp2"])

md(r"""
**Result: reproduced (both).** Experiment 1 includes 48 participants, all female, aged 23.06 years on average (SD 3.28,
18 to 32). Experiment 2 includes 48, aged 23.48 (SD 3.96, 19 to 37). The files hold 59 and 69 participants. The 5 and 1
participants missing from them fit the paper's exclusions for recording problems, and the files flag 11 and 21 more as
excluded, giving 64 - 16 and 70 - 22.
""")

md(r"""
## Ratings
''')
open(p,'w').write(s)
EOF
grep -n "def check\b\|tags" /dev/null; python3 -c "print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . ../v/bin/activate && python build_nb.py && python - <<'EOF'
import nbformat
nb=nbformat.read('entries/gado-2025/reproduce_gado_2025.ipynb',4)
cs=[c for c in nb.cells if c.cell_type=='code']
src=cs[0].source+'\n'+'\n'.join(c.source for c in cs if any(t in ('duplicates','claim:sample-exp1') for t in c.metadata.get('tags',[])))
open('/tmp/claude-1001/w/part.py','w').write(src)
EOF
cd entries/gado-2025 && MPLBACKEND=Agg PYTHONPATH=. python $TMPDIR/w/part.py 2>&1 | tail -20
```

```
125 cells
osf:mc85y 2025-02-05T10:29:53.033055
loaded in 35 s; peak memory 383 MB
Exp 1 hr: highest correlation between two participants' traces 0.933 (participants 52 and 57, 153 shared samples, largest absolute difference 4.608)
Exp 1 eda: highest correlation between two participants' traces 0.984 (participants 22 and 30, 51 shared samples, largest absolute difference 0.609)
Exp 1 pupil: highest correlation between two participants' traces 0.928 (participants 21 and 48, 153 shared samples, largest absolute difference 0.616)
Exp 1 ratings: participants with identical rating profiles: 0
Exp 1 distance: participants sharing the first 200 distance samples: 0
Exp 2 hr: highest correlation between two participants' traces 0.929 (participants 7 and 60, 153 shared samples, largest absolute difference 3.952)
Exp 2 eda: highest correlation between two participants' traces 0.990 (participants 14 and 69, 51 shared samples, largest absolute difference 0.869)
Exp 2 pupil: highest correlation between two participants' traces 0.934 (participants 12 and 17, 153 shared samples, largest absolute difference 0.373)
Exp 2 ratings: participants with identical rating profiles: 0
Exp 2 distance: participants sharing the first 200 distance samples: 0
Exp 1: rows 59 (recruited per paper 64; ID range 1 to 64, absent IDs [3, 12, 33, 45, 46]), excluded 11, included 48; age mean 23.06, SD 3.28, range 18 to 32; female 48
   claim sample-exp1: reproduced | measured [48, np.float64(23.06), np.float64(3.28)]
Exp 2: rows 69 (recruited per paper 70; ID range 1 to 70, absent IDs [20]), excluded 21, included 48; age mean 23.48, SD 3.96, range 19 to 37; female 48
   claim sample-exp2: reproduced | measured [48, np.float64(23.48), np.float64(3.96)]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'EOF'
p='build_nb.py'; s=open(p).read()
a='''""", tags=["duplicates"])
'''
assert a in s
s=s.replace(a,a+'''
md(r"""
No two participants have identical interaction traces, rating profiles or distance series. The most similar
traces differ by up to 0.6 to 4.6 units over their shared samples, so no recording was deposited twice.
""")
''',1)
open(p,'w').write(s)
EOF
. ../v/bin/activate && python build_nb.py
```

```
126 cells
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -i 's/traces differ by up to 0.6 to 4.6 units over their shared samples, so no recording was deposited twice./traces still differ by 0.37 to 4.6 (in the units of each measure) at their largest difference, so no recording was deposited twice./' build_nb.py && grep -c "0.37 to 4.6" build_nb.py && . ../v/bin/activate && python build_nb.py
```

```
1
126 cells
Shell cwd was reset to
```

**Agent**

Now the README and the attempt record.

**Agent calls Write**

```json
{
 "file_path": "entries/gado-2025/README.md",
 "content": "# Gado & Gamer (2025) from OSF mc85y\n\nTests the findings of [Gado & Gamer (2025)](https://doi.org/10.3758/s13428-025-02627-0) on the aggregated\ndata of [OSF mc85y](https://osf.io/mc85y/). The project holds the data of both experiments: the agent\nratings, gaze, interpersonal distances, room events and clicks, and the physiology of 48 participants per\nexperiment. It also holds the paper's code, in its GitHub add-on.\n\n| Claim | Outcome |\n|---|---|\n| Samples of both experiments (48 each, age) | Reproduced |\n| Ratings: likeability, fear, anger, attractiveness, previous behavior; SPAI effects on fear; no other effects | Reproduced (7 claims) |\n| Acquisition heart rate, biphasic, Experiment 1 | Reproduced, sensitive to the seed |\n| Acquisition heart rate Experiment 2, pupil, no skin conductance effect, no SPAI clusters | Reproduced (4 claims) |\n| Usable physiological data and exclusions | Partially reproduced |\n| Acquisition gaze: dwell time and shifts (5 claims) | Reproduced |\n| Test-phase gaze (4 claims) | Reproduced |\n| Minimal distance, Experiment 1 (3 claims) | Reproduced |\n| Minimal distance, Experiment 2, condition effect | Reproduced, resting on an assumption about which samples enter |\n| Minimal distance, Experiment 2, visible only and no SPAI effect | Reproduced (2 claims) |\n| Time in rooms, time in view, clicks | Reproduced (3 claims) |\n| Supplement: heart rate, skin conductance level and pupil by phase | Reproduced (3 claims) |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe paper's linear mixed models (Pymer4 and lme4, type III F-tests, Satterthwaite df) are computed in\nPython by `vsc.lmm`, since R is not in the entry's environment. It gives the paper's F values and df to two\ndecimals. The acquisition-phase cluster tests judge the repeated-measures ANCOVA the Methods name. The code's\nOLS model is shown as a variant.\n\nChecks of the data made in the notebook: participant counts per table and their match to the included\nsample; that SPAI is one value per participant and the same in every table; the ranges of ratings, gaze\nproportions, shifts, distances and physiological measures; the 5 Hz distance and 10 Hz interaction sampling; a\nsearch for recordings deposited twice; and the timing of the condition contrast after the interaction onsets.\nFindings: the pupil `Proportion` column does not give the paper's usable-data percentages, and the skin\nconductance and pupil interaction traces cover fewer participants than Figure 3 states. There is also no\ncodebook.\n\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/gado-2025-01.yaml`](../../attempts/gado-2025-01.yaml).\n\n- `reproduce_gado_2025.ipynb`: the analysis, about eight minutes, most of it the permutation tests.\n- `vsc.py`: loading the pinned files, the LMM with Satterthwaite tests, and the cluster permutation tests.\n"
}
```

```
File created successfully at: entries/gado-2025/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
ls questions | head -3; ls attempts | grep gado; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(list(s['properties']))"
```

```
README.md
adams-2017.yaml
aimon-2019.yaml
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
```

**Agent calls Write**

```json
{
 "file_path": "attempts/gado-2025-01.yaml",
 "content": "schema_version: 3\nid: gado-2025-01\ndatasets:\n- archive: osf\n  id: mc85y\n  version: \"2025-02-05T10:29:53.033055\"\n  doi: 10.17605/osf.io/mc85y\n  relation: primary\npaper: doi:10.3758/s13428-025-02627-0\ndate: 2026-12-21\nentry: gado-2025\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50726548752\ninputs:\n- what: Method details only, never run. The paper's analysis and preprocessing code (plot_ratings.py,\n    plot_gaze.py, plot_behavior.py, plot_physio.py and the notebooks that call them, with their printed\n    outputs), which the paper names through its OSF project, where it is linked as a GitHub add-on.\n  source: https://github.com/sabrinagado/virtualvisit at commit 67bbbadec471bc975c8e86de1043ec0bf0e5ad01\noutcomes:\n- claim: sample-exp1\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:sample-exp1\n  measured: [48, 23.06, 3.28]\n  notes: scores_summary.csv holds 59 participants of the 64 recruited (IDs 3, 12, 33, 45 and 46 are absent,\n    which fits the 5 excluded for recording problems) and flags 11 more as excluded, leaving 48, all female, aged\n    23.06 years (SD 3.28, range 18 to 32).\n- claim: sample-exp2\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:sample-exp2\n  measured: [48, 23.48, 3.96]\n  notes: scores_summary.csv holds 69 of the 70 recruited (ID 20 absent) and flags 21 as excluded, 22 in all,\n    leaving 48, all female, aged 23.48 years (SD 3.96, range 19 to 37).\n- claim: ratings-likeability\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:ratings-likeability\n  measured: [209.54, 177.85]\n  notes: Condition F(1, 46) = 209.54 and 177.85, p < 1e-16 in both, friendly rated higher (70.5 and 69.5\n    against 18.1 and 17.2). The four-level variant the Methods name gives F(3, 184.0) = 62.42 in Experiment 1\n    and F(3, 138.0) = 63.98 in Experiment 2.\n  deviations:\n  - The LMM is fitted by vsc.lmm, a Python implementation of lme4's REML fit and lmerTest's type III\n    Satterthwaite F-test, in place of Pymer4, which needs R. It returns the paper's F and df to two decimals for\n    every ratings model.\n- claim: ratings-fear\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:ratings-fear\n  measured: [48.04, 55.08]\n  notes: Condition F(1, 46) = 48.04 and 55.08, unfriendly agent feared more (33.9 and 34.6 against 12.7 and\n    9.9).\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: ratings-anger\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:ratings-anger\n  measured: [98.14, 99.83]\n  notes: Condition F(1, 46) = 98.14 and 99.83, more anger towards the unfriendly agent (45.2 and 47.9 against\n    7.4 and 8.4).\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: ratings-attractiveness-behavior\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:ratings-attractiveness-behavior\n  measured: [28.47, 327.91, 26.42, 299.68]\n  notes: All four condition effects have p < 1e-5. The friendly agent is rated more attractive (47.1 and 41.0\n    against 24.0 and 20.9) and its previous behavior friendlier (75.6 and 78.5 against 9.1 and 9.8). In the\n    previous-behavior models the participant variance is estimated at or near zero, which gives the denominator\n    df of 92 printed in Table S1.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: ratings-fear-spai\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:ratings-fear-spai\n  measured: [7.16, 7.72]\n  notes: SPAI F(1, 46) = 7.16 (p = .010) and 7.72 (p = .008), coefficients 6.63 and 6.36 rating points per SD\n    of SPAI. The Pearson correlations of fear with SPAI are positive for every agent; they are printed per\n    condition.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: ratings-fear-interaction-exp2\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:ratings-fear-interaction-exp2\n  measured: 6.17\n  notes: Condition x SPAI F(1, 46) = 6.17, p = .017. The slope of fear on z-scored SPAI is 10.57 for the\n    unfriendly agent and 2.22 for the friendly one.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: ratings-other-effects-ns\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:ratings-other-effects-ns\n  notes: None of the 17 other SPAI and Condition x SPAI terms has p < .05; the smallest is the Experiment 1 fear\n    interaction, F = 2.76, p = .103.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: acq-hr-exp1\n  outcome: reproduced\n  seed_sensitive: true\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:acq-hr-exp1\n  notes: Under the repeated-measures model (reading b) and the claim's seed, two condition clusters are\n    significant, 0.8 to 1.9 s (11 samples, p = .038, unfriendly above friendly) and 3.2 to 4.7 s (15 samples,\n    p = .014, unfriendly below), with the 95th percentile of the null at 10 samples. The number of significant\n    condition clusters under the claim's seed and the seed plus 1000, 2000, 3000 and 4000 is 2, 1, 1, 2 and 1.\n    Under three of the five seeds only the deceleration cluster is significant, which would make the claim\n    partially reproduced. The code's OLS model (reading a) gives clusters at 0.8 to 1.8 s (p = .045) and 3.3 to\n    4.6 s (p = .016). The unfriendly minus friendly heart rate peaks at 2.24 bpm near 1 s and falls to -1.70 bpm\n    near 4 s. 42 participants, one with the unfriendly trace ending at 4.4 s.\n  deviations:\n  - The per-time-point test is the repeated-measures ANCOVA the Methods name, computed in closed form on complete\n    pairs. The code's OLS with the participant number as a numeric regressor is shown as a variant.\n  - Permutations are drawn with the claim's seed; the paper's draws are unknown, and the first cluster sits at\n    the edge of significance.\n- claim: acq-hr-exp2\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:acq-hr-exp2\n  notes: Two condition clusters are significant, 0.6 to 2.1 s (p = .017, unfriendly higher) and 3.4 to 5.0 s\n    (p = .014, unfriendly lower), under all five seeds (2 clusters each) and under reading (a). 42 participants.\n  deviations:\n  - Repeated-measures ANCOVA per time point, as for acq-hr-exp1; the code's OLS shown as a variant.\n- claim: acq-pupil\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:acq-pupil\n  notes: Experiment 1, one condition cluster from 0.5 to 5.0 s, 46 of 51 samples (90% of the window, p < .001);\n    Experiment 2, one cluster from 2.3 to 4.8 s (p = .001); the unfriendly mean is above the friendly in both.\n    The same under all five seeds and under reading (a). The tests use 44 and 46 participants with both\n    interactions; the files hold pupil traces of 47 and 48 participants, where the legend says 48 and 48.\n  deviations:\n  - Repeated-measures ANCOVA per time point on complete pairs; the code's OLS shown as a variant.\n  - Participants with one interaction drop out of the repeated-measures test (3 in Experiment 1, 2 in\n    Experiment 2).\n- claim: acq-scr-none\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:acq-scr-none\n  notes: No significant cluster under the repeated-measures model in either experiment, under any of the five\n    seeds. Only 17 and 16 participants have both interactions after the exclusions and the code's skin\n    conductance response check, which dropped 0 and 2 interactions; eda_interaction.csv already lacks one or\n    both interactions for many participants. Variants. The code's OLS finds no cluster in Experiment 1 and a\n    condition cluster at 3.6 to 4.7 s in Experiment 2 with p = .069. The per-time-point LMM with every\n    interaction (34 and 31 participants, 200 permutations) finds a condition cluster at 3.7 to 4.6 s in\n    Experiment 2 with p = .10. In both the unfriendly mean is lower.\n  deviations:\n  - The repeated-measures test uses complete pairs only. The LMM variant with every interaction uses 200\n    permutations to keep the run under ten minutes. It is shown and decides nothing.\n- claim: acq-physio-no-spai\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:acq-physio-no-spai\n  notes: Under this claim's seed, re-running the four tests, no SPAI or Condition x SPAI cluster is\n    significant for heart rate or pupil in either experiment. The same holds under all five seeds and under\n    reading (a). The closest are in Experiment 2 heart rate, a SPAI cluster of 9 samples at 3.0 to 3.9 s\n    (p = .078) and a Condition x SPAI cluster of 10 samples at 1.6 to 2.6 s (p = .064).\n  deviations:\n  - Repeated-measures ANCOVA per time point; the code's OLS shown as a variant.\n- claim: physio-data-quality\n  outcome: partially_reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:physio-data-quality\n  measured: [98.84, 99.81, 98.08, 98.74, 96.91, 95.85]\n  notes: The excluded counts are 6, 6, 7, 7, 0 and 0 when participants absent from a file count as excluded.\n    hr.csv lacks 5 (Experiment 1) and 4 (Experiment 2) of the 48, and 1 and 2 more fall under 75%; eda.csv\n    lacks 0 and 1, and 7 and 6 fall under 75%. The ECG and EDA means match to two decimals, with SDs 3.64,\n    0.92, 3.42 and 3.75 as printed. The pupil Proportion column gives 96.91% (SD 1.43) and 95.85% (SD 1.00),\n    against 89.81% and 88.23%. The paper's code printed 88.23% (SD 3.09) for Experiment 2 with the same\n    computation (physio.ipynb output), so the deposited column differs from the one the paper used. Earlier\n    versions of pupil.csv have no Proportion column.\n  deviations:\n  - Participants absent from hr.csv or eda.csv are counted as excluded; the files do not say why they are\n    absent.\n- claim: acq-dwell-roi\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:acq-dwell-roi\n  measured: [254.71, 286.84]\n  notes: ROI F(1, 184) = 254.71 and 286.84; mean proportional dwell time per agent on the head 0.226 and 0.161,\n    on the body 0.080 and 0.054.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability). Dwell time is the Gaze Proportion\n    column of gaze.csv as deposited; the 50 Hz gaze samples are not in the dataset.\n- claim: acq-dwell-condition\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:acq-dwell-condition\n  measured: [9.02, 12.66]\n  notes: Condition F(1, 184) = 9.02 (p = .003) and 12.66 (p < .001). Head dwell time is 0.242 against 0.210\n    (Experiment 1) and 0.173 against 0.150 (Experiment 2) for the unfriendly against the friendly agent; Condition x\n    ROI p = .658 and .903.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: acq-dwell-spai-exp2\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:acq-dwell-spai-exp2\n  measured: 4.81\n  notes: Experiment 2 SPAI F(1, 184) = 4.81, p = .029, negative coefficient; head dwell time correlates with\n    SPAI at r = -0.31. Experiment 1 SPAI F = 0.00, p = .958 (r = 0.00 for the head).\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: acq-shifts-condition\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:acq-shifts-condition\n  measured: [15.21, 24.29]\n  notes: Condition F(1, 138) = 15.21 and 24.29; mean shifts per agent and ROI 11.42 against 9.12 and 18.39\n    against 14.27 for the unfriendly against the friendly agent.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4. Shifts are the Switches column of gaze.csv as deposited.\n- claim: acq-shifts-roi-exp1\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:acq-shifts-roi-exp1\n  measured: 19.96\n  notes: ROI F(1, 138) = 19.96, p < .001; 11.58 shifts towards the head against 8.96 towards the body.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: test-dwell-exp1\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:test-dwell-exp1\n  measured: 5.86\n  notes: Condition F(1, 138) = 5.86, p = .017; dwell proportion 0.0312 on the friendly against 0.0229 on the\n    unfriendly agent.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: test-shifts-exp1\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:test-shifts-exp1\n  measured: [8.95, 3.88]\n  notes: Condition F(1, 138) = 8.95, p = .003, more shifts towards the friendly agent; Condition x SPAI F = 3.88,\n    p = .051. The friendly minus unfriendly difference rises by 3.42 shifts per SD of SPAI.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: test-shifts-roi\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:test-shifts-roi\n  measured: [30.55, 53.08]\n  notes: ROI F(1, 138) = 30.55 and 53.08; body 28.86 against head 19.38 and body 40.21 against head 21.08.\n    In Experiment 1 the acquisition phase had more shifts towards the head (acq-shifts-roi-exp1).\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: test-gaze-exp2-ns\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:test-gaze-exp2-ns\n  notes: Dwell-time condition F(1, 138) = 1.28, p = .259; no term of the two models other than the ROI term of\n    the shifts model has p < .05 (smallest shifts Condition, p = .128).\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: dist-exp1-phase\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:dist-exp1-phase\n  measured: 30.75\n  notes: Phase F(1, 138) = 30.75, p < .001; minimal distance 1.59 and 1.60 m in habituation against 2.22 and\n    2.75 m in the test phase (friendly, unfriendly positions).\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability). Distances are the distance column of\n    distance_vh.csv as deposited.\n- claim: dist-exp1-three-way\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:dist-exp1-three-way\n  measured: 5.09\n  notes: Phase x Condition x SPAI F(1, 138) = 5.09, p = .026. The unfriendly minus friendly change in minimal\n    distance rises by 0.73 m per SD of SPAI. In the test phase the unfriendly agent is kept 0.72 m further away\n    than the friendly one by the 24 participants above the SPAI median, and 0.33 m by the others.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: dist-exp1-phase-condition-ns\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:dist-exp1-phase-condition-ns\n  notes: Phase x Condition F(1, 138) = 2.58, p = .111; the rise from habituation to test is 0.63 m for the\n    friendly and 1.15 m for the unfriendly agent's position.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: dist-exp2-condition\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:dist-exp2-condition\n  measured: 4.44\n  notes: Reading (a), the code's sample selection (72470 of 86400 test-phase samples), gives Condition F(1, 46)\n    = 4.44, p = .041, minimal distance 1.05 m from the unfriendly against 0.84 m from the friendly agent. Reading\n    (b), every test-phase sample, gives F(1, 92) = 0.51, p = .478 (0.80 against 0.76 m), not significant. The\n    readings disagree, and the outcome rests on reading (a). What is open is which samples enter. The Methods\n    (Measures, Behavior) say the distance is computed for every time point of the test phase. plot_interpersonal_distance\n    keeps only samples flagged with a visibility event and drops those where both agents are flagged at once.\n    Reading (b) has minimal distances that fall mostly in samples where both agents are visible. The\n    question is recorded for the paper's authors.\n  deviations:\n  - 'Assumption: the samples that enter are the code''s (reading a), because the paper links this code and it\n    gives the paper''s F, p and df exactly, while every test-phase sample gives F = 0.51. The Methods do not\n    describe the selection.'\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: dist-exp2-visible\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:dist-exp2-visible\n  measured: 5.66\n  notes: With the samples where an agent is flagged as visible (42308 samples), Condition F(1, 46) = 5.66,\n    p = .022; 1.21 m from the unfriendly against 0.88 m from the friendly agent.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4. Visibility is the dataset's event marking, as the criterion says.\n- claim: dist-exp2-spai-ns\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:dist-exp2-spai-ns\n  notes: Model (a) SPAI F = 2.42, p = .127, Condition x SPAI p = .813; visible-only model SPAI F = 3.16,\n    p = .082, Condition x SPAI p = .955. The SPAI coefficients are negative (-0.088 and -0.130 m per SD). With\n    every test-phase sample SPAI p = .648.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: room-time-ns\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:room-time-ns\n  notes: Experiment 1, 171 rows from 45 participants (7 participants lack a room-phase row), no term with\n    p < .05 (smallest phase x Condition x SPAI, p = .213). Experiment 2, 94 rows, no term with p < .05 (Condition\n    F(1, 90) = 0.04, p = .851).\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: fov-time-exp2\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:fov-time-exp2\n  measured: 3.17\n  notes: Condition F(1, 91) = 3.17, p = .078; the friendly agent is in view 49.4 s against 39.6 s for the\n    unfriendly agent; SPAI p = .568, Condition x SPAI p = .576.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: clicks-exp1\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:clicks-exp1\n  measured: 11.7\n  notes: Condition F(1, 46) = 11.70, p = .001; 69 clicks on the friendly against 47 on the unfriendly agent\n    (means 1.44 and 0.98 per participant); SPAI p = .679, Condition x SPAI p = .568.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\n- claim: supp-hr-phase\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:supp-hr-phase\n  measured: 14.32\n  notes: Experiment 1 phase F(1, 112.13) = 14.32, heart rate above baseline by 2.23 and 0.22 bpm in habituation\n    and -0.58 and -1.52 in the test phase; test-phase friendly minus unfriendly t(111.68) = 0.99, p = .324.\n    Experiment 2 phase F(1, 41) = 3.32, p = .076. The Experiment 1 model also has a condition main effect,\n    F = 5.62, p = .019, which the claim does not address.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4; post-hoc t-tests with Satterthwaite df, which match the\n    supplement's df.\n- claim: supp-scl-phase\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:supp-scl-phase\n  measured: [30.12, 4.19, 21.86, 3.49]\n  notes: Experiment 1 phase F(1, 110.00) = 30.12 (test higher), phase x SPAI F(1, 109.92) = 4.19, p = .043,\n    test-phase contrast t(110.09) = 0.99, p = .326. Experiment 2 phase F(1, 40) = 21.86 (test higher),\n    test-phase condition F(2, 76.09) = 3.49, p = .035, Holm-adjusted alone against friendly p = .034 and\n    friendly against unfriendly p = .168. The Experiment 1 model also has a condition main effect, p = .048.\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4; post-hoc t-tests with Satterthwaite df and Holm adjustment.\n- claim: supp-pupil-phase\n  outcome: reproduced\n  notebook: reproduce_gado_2025.ipynb\n  output: claim:supp-pupil-phase\n  measured: 25.89\n  notes: Experiment 2 phase F(1, 45) = 25.89, pupil 0.209 mm above baseline in the test phase against 0.059 in\n    habituation. No other term of the Experiment 1 model or the Experiment 2 test-phase model has p < .05\n    (smallest p = .089, Experiment 1 phase).\n  deviations:\n  - LMM fitted by vsc.lmm in place of Pymer4 (see ratings-likeability).\nfindings:\n- kind: other\n  about: data\n  severity: minor\n  statement: The Proportion column of pupil.csv, averaged as the paper's code does, gives 96.91% (SD 1.43) and\n    95.85% (SD 1.00) usable pupil data in Experiments 1 and 2. The paper reports 89.81% (SD 3.01) and 88.23%\n    (SD 3.09), and the paper's code printed 88.23% for Experiment 2. The pupil diameters themselves give the\n    supplement's statistics. Earlier versions of pupil.csv (1 and 2) have no Proportion column.\n  notebook: reproduce_gado_2025.ipynb\n  output: finding-pupil-usable\n- kind: data_missing\n  severity: major\n  statement: The acquisition-phase interaction traces cover fewer participants than Figure 3 states. After the\n    exclusion for less than 75% usable EDA, eda_interaction.csv has a friendly or unfriendly skin conductance\n    trace for 34 (Experiment 1) and 31 (Experiment 2) participants, and both for 17 and 18. The legend gives\n    N = 37 and 41. pupil_interaction.csv has traces for 47 and 48 participants and both interactions for 44\n    and 46, where the legend gives 48 and 48. The files do not say why traces are missing.\n  notebook: reproduce_gado_2025.ipynb\n  output: finding-interaction-counts\n- kind: metadata_insufficient\n  severity: minor\n  statement: The aggregated tables have no codebook. Column meanings must be inferred from the paper's code:\n    the heart-rate change during interactions is in a column named ECG, and Switches, Proportion and the event\n    names have no stated definition. Participants excluded for physiology are partly absent from hr.csv, eda.csv\n    and the interaction files and partly present, with no note of which.\n  notebook: reproduce_gado_2025.ipynb\n  output: sanity\n- kind: code_mismatch\n  statement: The Methods compute repeated-measures ANCOVAs at every time point of the acquisition-phase\n    physiology. The code (plot_physio.py, perform_rmANCOVA) fits ordinary least squares with the formula term\n    \"(1|VP)\", which patsy evaluates as the bitwise OR of 1 and the participant number, a numeric regressor, and\n    tests with type II sums of squares. It is not a repeated-measures model. Here both models give the same\n    outcomes.\n- kind: methods_unavailable\n  statement: Question for the authors on the Experiment 2 minimal distance (Results, Test phase, Behavior). The\n    Methods compute the distance for every time point of the test phase. plot_interpersonal_distance keeps only\n    samples with a visibility event and drops samples where both agents are visible at once. With that\n    selection the condition effect is F(1, 46) = 4.44, p = .041, as reported. With every test-phase sample it is\n    F(1, 92) = 0.51, p = .478. Which selection is intended, and why are samples with both agents visible left\n    out?\n"
}
```

```
File created successfully at: attempts/gado-2025-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import re
p='attempts/gado-2025-01.yaml'; s=open(p).read()
s=s.replace(" Reading (b) has minimal distances that fall mostly in samples where both agents are visible. The\n    question is recorded for the paper's authors."," The question is\n    recorded for the paper's authors.")
s=s.replace("171 rows from 45 participants (7 participants lack a room-phase row)","171 rows from 45 participants (7 participants lack one or two of their four rows)")
open(p,'w').write(s)
import yaml
d=yaml.safe_load(open(p))
def walk(x,path=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,path+'/'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,path+f'[{i}]')
    elif isinstance(x,str) and ': ' in x: print('COLON',path,x[:80])
walk(d)
print(len(d['outcomes']))
for l in open(p):
    if '—' in l or 'rather' in l or '**' in l: print('STYLE',l)
EOF
grep -n "—\|rather\|\*\*" entries/gado-2025/README.md | head
```

```
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 125, in safe_load
    return load(stream, SafeLoader)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 81, in load
    return loader.get_single_data()
           ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/constructor.py", line 49, in get_single_data
    node = self.get_single_node()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 36, in get_single_node
    document = self.compose_document()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 55, in compose_document
    node = self.compose_node(None, None)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 84, in compose_node
    node = self.compose_mapping_node(anchor)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 133, in compose_mapping_node
    item_value = self.compose_node(node, item_key)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 82, in compose_node
    node = self.compose_sequence_node(anchor)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 111, in compose_sequence_node
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 414,418p attempts/gado-2025-01.yaml
```

```
- kind: metadata_insufficient
  severity: minor
  statement: The aggregated tables have no codebook. Column meanings must be inferred from the paper's code:
    the heart-rate change during interactions is in a column named ECG, and Switches, Proportion and the event
    names have no stated definition. Participants excluded for physiology are partly absent from hr.csv, eda.csv
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='attempts/gado-2025-01.yaml'; s=open(p).read()
s=s.replace("Column meanings must be inferred from the paper's code:\n    the heart-rate","Column meanings must be inferred from the paper's code.\n    The heart-rate")
open(p,'w').write(s)
import yaml
d=yaml.safe_load(open(p))
def walk(x,path=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,path+'/'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,path+f'[{i}]')
    elif isinstance(x,str) and ': ' in x: print('COLON',path,x[:80])
walk(d)
print(len(d['outcomes']))
for l in open(p):
    if '—' in l or 'rather' in l or '**' in l: print('STYLE',l)
EOF
grep -n "—\|rather" entries/gado-2025/README.md entries/gado-2025/vsc.py $TMPDIR/w/build_nb.py | head
```

```
COLON /outcomes[27]/deviations[0] Assumption: the samples that enter are the code's (reading a), because the paper
36
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -i 's/All 37 claims are tested; none is blocked./All 36 claims are tested; none is blocked./' build_nb.py && . ../v/bin/activate && python build_nb.py && cd  && python tools/entry.py check entries/gado-2025 2>&1 | tail -8; date -u
```

```
126 cells
Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
Mon Dec 21 05:00:24 UTC 2026
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/gado-2025 2>&1 | tail -8
```

```
0 error(s)
```

**Agent calls Bash**

```bash
time python tools/entry.py all entries/gado-2025 2>&1 | tail -5
```

```
Installed kernelspec registry-gado-2025 in executed/gado-2025/.venv/share/jupyter/kernels/registry-gado-2025
0 error(s)
pass  reproduce_gado_2025.ipynb  (459 s)

real	7m47.045s
user	7m5.241s
sys	0m2.251s
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import nbformat
nb=nbformat.read('executed/gado-2025/reproduce_gado_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    txt=''.join(o.get('text','') for o in c.outputs if o.get('output_type')=='stream')
    if any(t in tags for t in ['claim:sample-exp1','claim:acq-scr-none','finding-interaction-counts','finding-pupil-usable']):
        print(tags); print(txt[:6000])
    if any(o.get('output_type')=='error' for o in c.outputs): print('ERROR',tags)
    if 'claim' in ' '.join(tags):
        for l in txt.splitlines():
            if l.strip().startswith('claim'): print(tags[0], l)
EOF
```

```
['finding-pupil-usable']
Exp 1: 96.91% (SD 1.43), range 88.1 to 98.4, n = 48; paper 89.81 (3.01)
Exp 2: 95.85% (SD 1.00), range 93.7 to 97.9, n = 48; paper 88.23 (3.09)

['finding-interaction-counts']
Exp 1 eda: participants with any of the two interactions 34, with both 17, with one 17; legend N 37
Exp 1 pupil: participants with any of the two interactions 47, with both 44, with one 3; legend N 48
Exp 2 eda: participants with any of the two interactions 31, with both 18, with one 13; legend N 41
Exp 2 pupil: participants with any of the two interactions 48, with both 46, with one 2; legend N 48

['claim:sample-exp1', 'claim:sample-exp2']
Exp 1: rows 59 (recruited per paper 64; ID range 1 to 64, absent IDs [3, 12, 33, 45, 46]), excluded 11, included 48; age mean 23.06, SD 3.28, range 18 to 32; female 48
   claim sample-exp1: reproduced | measured [48, np.float64(23.06), np.float64(3.28)]
Exp 2: rows 69 (recruited per paper 70; ID range 1 to 70, absent IDs [20]), excluded 21, included 48; age mean 23.48, SD 3.96, range 19 to 37; female 48
   claim sample-exp2: reproduced | measured [48, np.float64(23.48), np.float64(3.96)]

claim:sample-exp1    claim sample-exp1: reproduced | measured [48, np.float64(23.06), np.float64(3.28)]
claim:sample-exp1    claim sample-exp2: reproduced | measured [48, np.float64(23.48), np.float64(3.96)]
claim:ratings-likeability claim: reproduced
claim:ratings-fear claim: reproduced
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py handover entries/gado-2025 2>&1 | tail -5; ls executed/gado-2025/handover/; python tools/entry.py check entries/gado-2025 | tail -2; git status --short; date -u
```

```
wrote executed/gado-2025/handover
gado-2025.yaml
reproduce_gado_2025.ipynb
vsc.py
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
?? attempts/gado-2025-01.yaml
?? entries/gado-2025/
?? scripts
Mon Dec 21 05:08:54 UTC 2026
```

**Agent**

I've done steps 1 to 5 and run the handover. All 36 claims were tested and none is blocked: 35 reproduce and one partially reproduces. The entry check gives 0 errors and the notebook runs from a clean environment in 7.6 minutes. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| sample-exp1, sample-exp2 | reproduced |
| ratings-likeability, -fear, -anger, -attractiveness-behavior, -fear-spai, -fear-interaction-exp2, -other-effects-ns | reproduced |
| acq-hr-exp1 | reproduced, `seed_sensitive` (2, 1, 1, 2, 1 significant clusters under the five seeds) |
| acq-hr-exp2, acq-pupil, acq-scr-none, acq-physio-no-spai | reproduced |
| physio-data-quality | partially reproduced (pupil usable data 96.91 and 95.85%, paper 89.81 and 88.23%) |
| acq-dwell-roi, acq-dwell-condition, acq-dwell-spai-exp2, acq-shifts-condition, acq-shifts-roi-exp1 | reproduced |
| test-dwell-exp1, test-shifts-exp1, test-shifts-roi, test-gaze-exp2-ns | reproduced |
| dist-exp1-phase, dist-exp1-three-way, dist-exp1-phase-condition-ns | reproduced |
| dist-exp2-condition | reproduced, `assumed: true` |
| dist-exp2-visible, dist-exp2-spai-ns, room-time-ns, fov-time-exp2, clicks-exp1 | reproduced |
| supp-hr-phase, supp-scl-phase, supp-pupil-phase | reproduced |

**2. The dataset, assumptions and questions**
- **Pinning:** every file read is at its current version, as in the target list. The API listing gave the same versions and SHA-256 for all 54 files. The paper cites no version, and the data versions date from 2024, before publication.
- **Statistics:** R is not available, so the LMMs (REML fit, Satterthwaite type III tests) are reimplemented in Python in `vsc.py`. They give the paper's F values and df to two decimals, including the df of 91 and 92 where the participant variance is zero.
- **Findings about the data:**
  - Minor: `pupil.csv`'s `Proportion` column does not give the paper's usable-data percentages, though the paper's own printed code output gives 88.23%. Earlier versions of the file have no such column.
  - Major: `eda_interaction.csv` has both skin conductance traces for only 17 and 18 participants, against N = 37 and 41 in the Figure 3 legend. `pupil_interaction.csv` covers 47 and 48 participants, against 48 each.
  - Minor: there is no codebook; for example, the heart-rate column is named `ECG`.
- **Findings about the paper:**
  - Code mismatch: the code's per-time-point "rmANCOVA" is OLS with the participant number as a numeric regressor, not a repeated-measures model. The outcomes are the same here.
- **Assumption:** for dist-exp2-condition I used the code's sample selection, which gives F = 4.44 as reported. With every test-phase sample the effect is F = 0.51, p = .478. This is recorded as a question for the authors (`methods_unavailable`).
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. Counting participants missing from a file as excluded: I counted them (`hr.csv` lacks 5 and 4 participants), and recorded it as a deviation.
2. Several claims share one permutation test (acq-physio-no-spai uses the SPAI clusters of the heart-rate and pupil tests). I re-ran those tests under that claim's own seed.
3. Five seeds for slow variants: I ran five seeds for the judged tests only. The per-time-point LMM variant for skin conductance ran once, with 200 permutations, which I stated in the record.
4. The rule "the outcome is the one all readings give" against "reproduced under any reading": for dist-exp2-condition I followed author step 1.6 and adopted the best-supported reading as an assumption.
5. The protocol asks for a dataset version, but OSF projects have none. I recorded `published_version` and pinned each file by version and hash, as `docs/archives/osf.md` says.
6. The claims file says the OSF project holds no code, but its GitHub add-on links the code. This is not a misreading of the paper, so I did not ask a reader.

**4. Runtime and failures**
The session took about 55 minutes, and nothing failed in the final run. The notebook uses about 400 MB at peak.

`git status` shows untracked dotfiles and folders (such as `.bashrc` and `.idea`) that I did not create. I left them alone.

The new files are `entries/gado-2025/` (the notebook, `vsc.py`, `README.md` and `entry.yaml`) and `attempts/gado-2025-01.yaml`.

## End of run

86 turns, 50 minutes, $8.12 at API prices, result: success.
