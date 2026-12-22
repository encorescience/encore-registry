# giancardo-2016 · author · run 46484949149

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (68.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b95432fd-c6f5-4537-ac32-f5127c836f6e/tool-results/bqw432khz.txt

Preview (first 2KB):
Mon Nov 30 18:33:43 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b95432fd-c6f5-4537-ac32-f5127c836f6e/tool-results/bqw432khz.txt"
}
```

```
1	Mon Nov 30 18:33:43 UTC 2026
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
[... 1007 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; cat claims/giancardo-2016.yaml; ls entries/fouke-2025; cat papers/datasets/giancardo-2016.yaml; ls targets | head; grep -ril nqmitcsxpd targets | head
```

```
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b95432fd-c6f5-4537-ac32-f5127c836f6e/tool-results/bqwaa9xgh.txt

Preview (first 2KB):
10.1038-srep34468.txt
# Claims for Giancardo, Sanchez-Ferro, Arroyo-Gallego et al. (2016), Sci. Rep. 6, 34468, on
# PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD).
# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-11-30,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC5050498, open access JATS,
# flattened to paper/10.1038-srep34468.txt), with main text, Results, Discussion, Experimental
# Procedures, Methods, figure legends and Tables 1 to 4. The Supplementary Information
# (Figs S.1 to S.5, cited for the logistic regression models and the window-level ROC) is not in
# the text, which holds its title only, and no PDF was available. The results the supplement is
# cited for are stated, with their covariates, in the main text, so the claims are written from
# it; the details the supplement would hold (the fitted logistic models) are named as open. The
# display equations of the Methods (the window, the feature vector, the regression model) were
# lost in extraction; their symbols are missing from the sentences around them, and what the
# surrounding text fixes is used.
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b95432fd-c6f5-4537-ac32-f5127c836f6e/tool-results/bqwaa9xgh.txt"
}
```

```
1	10.1038-srep34468.txt
2	# Claims for Giancardo, Sanchez-Ferro, Arroyo-Gallego et al. (2016), Sci. Rep. 6, 34468, on
3	# PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD).
4	# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-11-30,
5	# protocol pilot-20 (docs/protocol.md, Reader).
6	#
7	# Text read: the version of record as served by Europe PMC (PMC5050498, open access JATS,
8	# flattened to paper/10.1038-srep34468.txt), with main text, Results, Discussion, Experimental
9	# Procedures, Methods, figure legends and Tables 1 to 4. The Supplementary Information
10	# (Figs S.1 to S.5, cited for the logistic regression models and the window-level ROC) is not in
11	# the text, which holds its title only, and no PDF was available. The results the supplement is
12	# cited for are stated, with their covariates, in the main text, so the claims are written from
13	# it; the details the supplement would hold (the fitted logistic models) are named as open. The
14	# display equations of the Methods (the window, the feature vector, the regression model) were
15	# lost in extraction; their symbols are missing from the sentences around them, and what the
16	# surrounding text fixes is used.
17	#
18	# Code: the paper links no analysis code. It names https://www.neuroqwerty.com for the Windows
19	# and Macintosh versions of the key-logging software only. The archive lists Python and
20	# notebook files among the dataset's contents; they were not read (readers do not open the
[... 655 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/physionet.json'))
items=d if isinstance(d,list) else d.get('targets',d)
import sys
for t in (items if isinstance(items,list) else items.values()):
    s=json.dumps(t)
    if 'nqmitcsxpd' in s: print(json.dumps(t,indent=1)[:6000])
"; grep -n -A40 '^## PhysioNet' docs/archives.md
```

```
{
 "id": "nqmitcsxpd",
 "name": "neuroQWERTY MIT-CSXPD Dataset",
 "url": "https://physionet.org/content/nqmitcsxpd/1.0.0/",
 "doi": "10.13026/c2859q",
 "published_version": "1.0.0",
 "core_doi": "10.13026/g0bd-1m78",
 "versions": [
  "1.0.0"
 ],
 "version_dois": [
  "10.13026/g0bd-1m78",
  "10.13026/c2859q"
 ],
 "resource_type": "Database",
 "access_policy": "Open",
 "dua": null,
 "published": "2016-12-20",
 "license": "Open Data Commons Attribution License v1.0",
 "description": "The neuroQWERTY MIT-CSXPD database contains keystroke logs collected from 85 subjects with and without parkinsons disease (PD). This dataset has been collected and analyzed in order to indicate that the routine interaction with computer keyboards can be used to detect motor signs in the early stages of PD.",
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 484,530p docs/archives.md; python3 -c "
import json;d=json.load(open('targets/physionet.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
    if t.get('id')=='nqmitcsxpd':
        for f in t['files']:
            if 'data_MIT' not in f['path']: print(f)
        print(len(t['files']))
"
```

```
that address redirects to the public bucket `physionet-open` on S3
  (`https://physionet-open.s3.amazonaws.com/<slug>/<version>/<path>`), and
  for the rest PhysioNet serves the file itself. Both answer range requests.
  Read tables whole (`pandas.read_csv(url)`), and open larger files with
  `fsspec.open(url, block_size=2**20)`, opening a zip in place with
  `zipfile`. Many projects are in WFDB format: a record is a header
  (`<name>.hea`), one or more signal files (`.dat`) and annotation files
  (`.atr`, `.qrs`, `.ecg` and others), and `RECORDS` lists the records. Read
  them with the `wfdb` package, always with the version in `pn_dir`:
  `wfdb.rdrecord("slp01a", pn_dir="slpdb/1.0.0")`,
  `wfdb.rdann("slp01a", "st", pn_dir="slpdb/1.0.0")`, and `sampfrom` and
  `sampto` for a part of a long record. Some signal files are EDF (`mne`,
  `pyedflib` on bytes read with `fsspec`). Do not download whole datasets to
  disk. The project's page describes the data (`description` in the target
  list is its abstract); a `README`, a data dictionary or a `legend` among
  the files often says more.
- **Checksums.** Each version publishes the SHA-256 of every file in
  `SHA256SUMS.txt` at the top of its files (one line a file:
  `<sha256> <path>`; the file does not list itself). The target list copies
  them, with each file's size, and records the SHA-256 of `SHA256SUMS.txt`
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*; cat paper/10.1038-srep34468.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b95432fd-c6f5-4537-ac32-f5127c836f6e/tool-results/b60up2kvs.txt",
 "offset": 14
}
```

```
14	Parkinson’s disease (PD) is the second most prevalent neurodegenerative disorder in the western world 1 . Subtle motor manifestation can precede the clinical diagnosis by several years and continue throughout the course of the disease, however they often go unnoticed particularly in the early stages 2 , 3 , 4 . After this point of diagnosis, patients typically follows a progressive course leading to severe disability and shortening life span 5 , 6 . A number of drugs are available for symptomatic relief, including levodopa, dopamine agonists and MAO-B inhibitors 7 . These types of treatments administered by a specialist significantly lowered the risk of hip fractures, admissions to skilled nursing facility and increased survival rates 8 .
15	
16	An accessible way to precisely quantify PD motor signs in the patient’s home has the potential to bring significant benefits to therapy management, better diagnosis and possibly earlier detection of the symptoms and enabling the development of new therapies 9 , 10 . The current standard to evaluate motor signs is the Unified Parkinson’s Disease Rating Scale part III (UPDRS-III) 11 , a compound clinical score that ascertain various motor aspects of the disease, such as rigidity, resting tremors, speech and facial expression among others. This scale requires trained medical personnel and attendance of the patient in the clinic, limiting the ease and frequency with which it can be administered. Longitudinal clinical studies measuring motor signs typically have a time resolution at least 3 months 12 . Outside the clinical study settings, patients report visits with their neurologist every 2 to 6 months 13 . Thus, the time frame over which a clinician can act on information is intrinsically many months, while many aspects of PD can fluctuate broadly in time, from hours to months, thus making higher frequency PD signs quantification tools an unmet medical need for PD management 14 .
17	
18	Digital technologies for objectively q
[... 476 more lines not kept]
```

**Agent**

Now the dataset's own files: loader, readme notebook, GT tables.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
import urllib.request, hashlib, json
base="https://physionet.org/files/nqmitcsxpd/1.0.0/"
exp={'MIT-CS1PD/GT_DataPD_MIT-CS1PD.csv':'835a1fd8ffc414786c04006ad0848cbfbe26e6e51d143c0f908c523c624bea9d','MIT-CS2PD/GT_DataPD_MIT-CS2PD.csv':'efc7a98fbb4b25ed04e27ab95536b2c8c8707b62d96a706ee1255b9c0b42b90f','nqDataLoader.py':'65ad5e68bd6c686ab632c22544519ff92b5094065f5204169445302cf7c66d3b','readme.ipynb':'15ae74cc1c5b3eb4251f5d36a4db59592d748c568ae947733fd292f310e7569e'}
for p,h in exp.items():
    b=urllib.request.urlopen(base+p).read()
    print(p, hashlib.sha256(b).hexdigest()==h)
    open(p.split('/')[-1],'wb').write(b)
EOF
cat GT_DataPD_MIT-CS1PD.csv; cat GT_DataPD_MIT-CS2PD.csv
```

```
MIT-CS1PD/GT_DataPD_MIT-CS1PD.csv True
MIT-CS2PD/GT_DataPD_MIT-CS2PD.csv True
nqDataLoader.py True
readme.ipynb True
pID,gt,updrs108,afTap,sTap,nqScore,typingSpeed,file_1,file_2
11,True,14.25,,162.25,0.117542767,189.37254902,1402930351.011_001_014.csv,1403706430.011_003_014.csv
60,False,2,,162.25,0.0703498557,60.5333333333,1402932300.060_001_014.csv,1403708258.060_003_014.csv
67,True,25.25,,133.75,0.2234105984,54.3333333333,1401117235.067_001_014.csv,1401978395.067_003_014.csv
68,False,6,,159,0.0749731789,71.8,1401114972.068_001_014.csv,1401980765.068_003_014.csv
70,True,26.25,,113.5,0.1757506173,39.6140350877,1404311419.070_001_014.csv,1404743687.070_003_014.csv
71,True,13.75,132.5,153,0.1333680999,106.274509804,1410446321.071_001_014.csv,1411655869.071_003_014.csv
72,True,17,,146.75,0.2124236988,79.1228070175,1403795516.072_001_014.csv,1404832986.072_003_014.csv
73,True,23.25,99.25,164.25,0.0803071673,115.541666667,1418748996.073_001_014.csv,1419870664.073_003_014.csv
74,True,11.25,,175.5,0.1075346858,186.078431373,1403792224.074_001_014.csv,1404747197.074_003_014.csv
75,True,12.75,79.25,158.75,0.1490557436,176.117647059,1407421738.075_001_014.csv,1409756763.075_003_014.csv
76,False,0,136.75,177,0.0863080144,249.725490196,1407423449.076_001_014.csv,1409754834.076_003_014.csv
77,False,2.25,,150,0.0345126708,79.7333333333,1403797570.077_001_014.csv,1404834530.077_003_014.csv
78,True,39.25,49.5,191.75,0.2734730058,85,1410450204.078_001_014.csv,1412088758.078_003_014.csv
79,False,1.25,148.75,173.75,0.0973576095,82.5263157895,1410451895.079_001_014.csv,1412090543.079_003_014.csv
80,True,39.5,92,125.5,0.1554155836,70.6666666667,1404819923.080_001_014.csv,1408630965.080_003_014.csv
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat nqDataLoader.py; python3 -c "
import json;nb=json.load(open('readme.ipynb'))
for c in nb['cells']:
    print('----',c['cell_type']); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: print('>>',''.join(t)[:1500])
"
```

```
# -*- coding: utf-8 -*-

# set modules  dir
import numpy as np
import sys, os, re, datetime


class NqDataLoader:
    FLT_NO_MOUSE = 1 << 0
    FLT_NO_LETTERS = 1 << 1
    FLT_NO_BACK = 1 << 2
    FLT_NO_SHORT_META = 1 << 3    # space, enter, arrows, etc.
    FLT_NO_LONG_META = 1 << 4 # shift, control, alt, ect.
    FLT_NO_PUNCT = 1 << 5
    
    def __init__(self):
        self.dataKeys = None
        self.dataHT = None
        self.dataTimeStart = None
        self.dataTimeEnd = None
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
import urllib.request, io, zipfile, hashlib
b=urllib.request.urlopen("https://physionet.org/files/nqmitcsxpd/1.0.0/neuroQWERTY.zip").read()
print(hashlib.sha256(b).hexdigest())
z=zipfile.ZipFile(io.BytesIO(b))
for i in z.infolist()[:20]: print(i.filename,i.file_size)
print(len(z.infolist()))
names=[i.filename for i in z.infolist()]
print([n for n in names if not n.endswith('.csv')])
EOF
curl -sL https://physionet.org/files/nqmitcsxpd/1.0.0/MIT-CS1PD/data_MIT-CS1PD/1402932300.060_001_014.csv | head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -250; cat entries/fouke-2025/README.md | head -60
```

```
Mon Nov 30 18:34:45 UTC 2026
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
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 250,400p attempts/fouke-2025-01.yaml; ls schemas tools; ls questions | head -3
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
[... 191 more lines not kept]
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
cd $TMPDIR && python3 - <<'EOF'
import urllib.request, io, zipfile, hashlib, collections, pandas as pd, numpy as np
sums=urllib.request.urlopen("https://physionet.org/files/nqmitcsxpd/1.0.0/SHA256SUMS.txt").read()
print(hashlib.sha256(sums).hexdigest())
S={l.split()[1]:l.split()[0] for l in sums.decode().splitlines() if l.strip()}
print(len(S))
b=open('z.zip','wb') if False else None
zb=urllib.request.urlopen("https://physionet.org/files/nqmitcsxpd/1.0.0/neuroQWERTY.zip").read()
z=zipfile.ZipFile(io.BytesIO(zb))
bad=0; keys=collections.Counter(); hashes=collections.defaultdict(list)
for n in z.namelist():
    if n.endswith('/'): continue
    d=z.read(n); h=hashlib.sha256(d).hexdigest()
    if S.get(n)!=h: bad+=1; print('mismatch',n)
    if n.endswith('.csv') and 'data_' in n:
        hashes[h].append(n)
        df=pd.read_csv(io.BytesIO(d),header=None)
        keys.update(df[0])
print('bad',bad, 'dups',[v for v in hashes.values() if len(v)>1])
print(sorted(keys.items(), key=lambda x:-x[1]))
print(set(S)-set(z.namelist()))
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'pandas'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q ev && uv pip install -q -p ev pandas numpy scipy scikit-learn statsmodels fsspec aiohttp requests matplotlib 2>&1 | tail -2; ev/bin/python -c "import sklearn;print(sklearn.__version__)"
```

```
1.9.1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && ev/bin/python - <<'EOF'
import urllib.request, io, zipfile, hashlib, collections, pandas as pd, numpy as np
sums=urllib.request.urlopen("https://physionet.org/files/nqmitcsxpd/1.0.0/SHA256SUMS.txt").read()
print(hashlib.sha256(sums).hexdigest())
S={l.split()[1]:l.split()[0] for l in sums.decode().splitlines() if l.strip()}
print(len(S))
zb=urllib.request.urlopen("https://physionet.org/files/nqmitcsxpd/1.0.0/neuroQWERTY.zip").read()
open('nq.zip','wb').write(zb)
z=zipfile.ZipFile(io.BytesIO(zb))
bad=0; keys=collections.Counter(); hashes=collections.defaultdict(list)
for n in z.namelist():
    if n.endswith('/'): continue
    d=z.read(n); h=hashlib.sha256(d).hexdigest()
    if S.get(n)!=h: bad+=1; print('mismatch',n)
    if n.endswith('.csv') and 'data_' in n:
        hashes[h].append(n)
        df=pd.read_csv(io.BytesIO(d),header=None)
        keys.update(df[0])
print('bad',bad, 'dups',[v for v in hashes.values() if len(v)>1])
print(sorted(keys.items(), key=lambda x:-x[1]))
print(set(S)-set(z.namelist()))
EOF
```

```
09e1b1b478113cec4b027dfd05694153b0a6bf4d5989b35524f8a8cec2135724
121
bad 0 dups []
[('space', 29366), ('e', 17067), ('a', 16063), ('o', 14128), ('n', 9173), ('r', 9015), ('l', 8778), ('s', 8748), ('i', 7011), ('d', 6288), ('u', 6240), ('t', 4795), ('BackSpace', 4064), ('c', 3859), ('p', 3553), ('b', 3157), ('m', 3093), ('Shift_L', 1526), ('g', 1498), ('y', 1488), ('q', 1460), ('v', 1392), ('Return', 1384), ('period', 1345), ('h', 998), ('comma', 994), ('[65105]', 923), ('Shift_R', 889), ('j', 853), ('mouse_left', 769), ('f', 595), ('ntilde', 479), ('z', 463), ('E', 400), ('Caps_Lock', 374), ('A', 374), ('Right', 313), ('exclamdown', 291), ('O', 258), ('colon', 253), ('S', 235), ('L', 201), ('Left', 189), ('R', 172), ('minus', 159), ('D', 145), ('N', 143), ('P', 139), ('T', 131), ('exclam', 129), ('I', 125), ('Up', 114), ('U', 108), ('C', 103), ('x', 101), ('acute', 99), ('Q', 98), ('Down', 87), ('P_Enter', 75), ('B', 73), ('question', 72), ('V', 70), ('w', 64), ('Num_Lock', 56), ('M', 53), ('1', 52), ('mouse_middle', 50), ('Delete', 48), ('[65027]', 47), ('Y', 47), ('k', 44), ('H', 41), ('Control_L', 38), ('J', 34), ('semicolon', 31), ('ccedilla', 30), ('masculine', 27), ('F', 27), ('parenright', 26), ('[65104]', 25), ('G', 22), ('Tab', 22), ('3', 22), ('P_Left', 17), ('less', 17), ('quotedbl', 17), ('apostrophe', 16), ('2', 16), ('P_Add', 13), ('plus', 12), ('P_Subtract', 12), ('Z', 11), ('9', 11), ('Alt_L', 9), (nan, 9), ('parenleft', 7), ('W', 6), ('underscore', 5), ('[269025200]', 5), ('[269025201]', 5), ('Escape', 4), ('Control_R', 4), ('4', 3), ('P_End', 2), ('P_Next', 2), ('P_Home', 2), ('End', 2), ('grave', 2), ('P_Page_Up', 2), ('P_Insert', 2), ('Menu', 2), ('P_Down', 1), ('Super_L', 1), ('mouse_right', 1), ('0', 1), ('6', 1), ('periodcentered', 1), ('Insert', 1)]
{'neuroQWERTY.zip'}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && ev/bin/python - <<'EOF'
import io, zipfile, pandas as pd, numpy as np
z=zipfile.ZipFile('nq.zip')
nn=[n for n in z.namelist() if n.endswith('.csv') and 'data_' in n]
for n in nn:
    raw=z.read(n).decode()
    df=pd.read_csv(io.BytesIO(z.read(n)),header=None,keep_default_na=False)
    if (df[0]=='').any() or df[0].isna().any(): print(n, [l for l in raw.splitlines() if l.startswith('""') or l.startswith(',')][:3])
    d=(df[2]-df[3]-df[1]).abs().max()
    if d>1e-3: print('HT mismatch',n,d)
    mono=(np.diff(df[3])<0).sum()
    neg=(df[1]<0).sum(); big=(df[1]>=5).sum()
    if mono or neg or big: print(n,'nonmono',mono,'neg',neg,'>=5',big, df[3].min())
print(len(nn))
EOF
```

```
MIT-CS1PD/data_MIT-CS1PD/1408378153.094_001_014.csv nonmono 15 neg 0 >=5 9 -1408378152.6352
MIT-CS1PD/data_MIT-CS1PD/1409238087.089_003_014.csv nonmono 50 neg 0 >=5 32 -1409238086.6092
MIT-CS1PD/data_MIT-CS1PD/1408976968.086_001_014.csv nonmono 4 neg 0 >=5 1 -1408976967.9123
MIT-CS1PD/data_MIT-CS1PD/1410448218.095_001_014.csv nonmono 29 neg 0 >=5 0 0.3723
MIT-CS1PD/data_MIT-CS1PD/1411657572.095_003_014.csv nonmono 52 neg 0 >=5 0 0.0653
MIT-CS1PD/data_MIT-CS1PD/1403706430.011_003_014.csv nonmono 75 neg 0 >=5 10 -1403706430.3957
MIT-CS1PD/data_MIT-CS1PD/1409235978.088_003_014.csv nonmono 79 neg 0 >=5 25 -1409235978.0835
MIT-CS1PD/data_MIT-CS1PD/1402932300.060_001_014.csv nonmono 16 neg 0 >=5 8 -1402932299.749
MIT-CS1PD/data_MIT-CS1PD/1408374282.089_001_014.csv nonmono 36 neg 0 >=5 26 -1408374281.7514
MIT-CS1PD/data_MIT-CS1PD/1404832986.072_003_014.csv nonmono 45 neg 0 >=5 5 -1404832986.0658
MIT-CS1PD/data_MIT-CS1PD/1404834530.077_003_014.csv nonmono 32 neg 0 >=5 1 7.8953
MIT-CS1PD/data_MIT-CS1PD/1419866851.098_003_014.csv nonmono 10 neg 0 >=5 0 0.4985
MIT-CS1PD/data_MIT-CS1PD/1412692310.094_003_014.csv nonmono 3 neg 0 >=5 1 -1412692310.0441
MIT-CS1PD/data_MIT-CS1PD/1404745424.081_003_014.csv nonmono 40 neg 0 >=5 7 -1404745423.9708
MIT-CS1PD/data_MIT-CS1PD/1404819923.080_001_014.csv nonmono 18 neg 0 >=5 1 -1404819922.8121
MIT-CS1PD/data_MIT-CS1PD/1418746466.099_001_014.csv nonmono 53 neg 0 >=5 0 6.5473
MIT-CS1PD/data_MIT-CS1PD/1418744709.098_001_014.csv nonmono 7 neg 0 >=5 0 0.8277
MIT-CS1PD/data_MIT-CS1PD/1410272175.092_001_014.csv nonmono 33 neg 0 >=5 2 -1410272175.4644
MIT-CS1PD/data_MIT-CS1PD/1407163319.084_001_014.csv nonmono 27 neg 0 >=5 1 -1407163318.6481
MIT-CS1PD/data_MIT-CS1PD/1407425493.082_003_014.csv nonmono 2 neg 0 >=5 0 4.1409
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && ev/bin/python - <<'EOF'
import io, zipfile, pandas as pd, numpy as np, collections
z=zipfile.ZipFile('nq.zip')
nn=[n for n in z.namelist() if n.endswith('.csv') and 'data_' in n]
tot=0;negp=0;longht=0;nonmono=0;kneg=collections.Counter();klong=collections.Counter()
for n in nn:
    df=pd.read_csv(io.BytesIO(z.read(n)),header=None,keep_default_na=False,names=['k','ht','rel','prs'])
    tot+=len(df)
    m=df.prs<=0; negp+=m.sum(); kneg.update(df.k[m])
    m2=(df.ht>=5)&~m; longht+=m2.sum(); klong.update(df.k[m2])
print(tot,negp,longht); print(kneg.most_common(15)); print(klong.most_common(15))
df=pd.read_csv(io.BytesIO(z.read('MIT-CS2PD/data_MIT-CS2PD/1451987802.1042_001_014.csv')),header=None,keep_default_na=False,names=['k','ht','rel','prs'])
i=np.where(np.diff(df.prs)<0)[0][:5]
for j in i: print(df.iloc[j-1:j+3].to_string())
EOF
```

```
177513 819 354
[('e', 114), ('s', 107), ('a', 79), ('c', 79), ('period', 70), ('q', 61), ('p', 38), ('l', 37), ('d', 30), ('r', 25), ('v', 25), ('t', 24), ('1', 21), ('h', 15), ('o', 13)]
[('colon', 75), ('o', 34), ('E', 33), ('l', 32), ('L', 21), ('A', 18), ('exclam', 18), ('period', 17), ('S', 15), ('mouse_left', 14), ('Q', 10), ('V', 8), ('D', 7), ('C', 6), ('P', 6)]
Empty DataFrame
Columns: [k, ht, rel, prs]
Index: []
          k            ht      rel           prs
48    space  6.380000e-02   9.9374  9.873600e+00
49  Shift_R  1.508000e-01  10.3262  1.017550e+01
50        e  1.451988e+09  10.3874 -1.451988e+09
51        n  1.232000e-01  10.6432  1.052000e+01
           k            ht      rel           prs
139    space  9.670000e-02  26.7596  2.666290e+01
140  Shift_R  2.515000e-01  27.4739  2.722240e+01
141        a  1.451988e+09  27.5140 -1.451988e+09
142        l  1.152000e-01  27.7589  2.764380e+01
           k      ht      rel      prs
286    space  0.0622  53.0740  53.0118
287        D  0.0709  53.3407  53.2698
288  Shift_R  0.1591  53.3545  53.1955
[... 7 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/giancardo-2016/nqwerty.py",
 "content": "\"\"\"Loading and nQi computation for PhysioNet nqmitcsxpd 1.0.0 (neuroQWERTY MIT-CSXPD).\n\nGiancardo et al. (2016), Sci. Rep. 6, 34468, doi:10.1038/srep34468.\n\nSources of each parameter:\n\n- Files are read from https://physionet.org/files/nqmitcsxpd/1.0.0/ and checked against the\n  version's SHA256SUMS.txt, whose own SHA-256 is the one in the registry's target list.\n- Keystroke CSV columns (key, hold time, release time, press time) and the cleaning in\n  `sanity_mask` follow nqDataLoader.py, the loader deposited with the dataset by the paper's\n  authors (`dataTimeStart = data['f3']`, `dataTimeEnd = data['f2']`, and `sanityCheck`: drop\n  press or release <= 0, hold time < 0 or >= 5 s, and presses earlier than a preceding press).\n  The paper does not describe cleaning; this is the authors' deposited code.\n- Kept keys: Methods, Signal Representation, \"We consider only the keys for which we expect a\n  short hold time, i.e. alphanumeric characters, symbols and space bar.\" The list of key names\n  counted as symbols (`SYMBOL_KEYS`) is our reading of that sentence for the key names in the\n  files (Spanish keyboard: ntilde, ccedilla and the dead accent keys are counted as characters).\n  The loader's own filter (drop mouse, Shift/Alt/Control and BackSpace) is `LOADER_FILTER`, a\n  variant.\n- Windows of 90 s, at least N_w/3 = 30 key presses, 7 features (outlier fraction beyond 1.5 IQR,\n  quartile skewness (q2 - q1)/(q3 - q1), 4 histogram bins from 0 to 0.5 s, v_de = d1 - p2\n  clipped at 0): Methods, Signal Representation, and the Fig. 1 legend; claims file header.\n  Windows start at the first kept press (claims file O6, a standard choice).\n- Readings of the open details O1 (v_de aggregate), O2 (histogram normalization), O3 (feature\n  scaling), O4 (target normalization), O5 (Early-PD sessions) and O6 (whether the 30-press\n  minimum counts kept keys or all keys) are the claims file's.\n- Ensemble: 200 linear epsilon-SVR models (LibSVM, through scikit-learn's SVR, which wraps\n  LibSVM) with C = 0.094 and epsilon = 0.052, each on a bootstrap sample of the training windows\n  of the size of the training set, median of the 200 outputs per window, mean over a subject's\n  windows: Methods, Ensemble regression; claims file header and O7.\n- Cross-validation by cohort (Fig. 4): Early-PD scored by models trained on De-novo and the\n  reverse.\n\"\"\"\n\nimport hashlib\nimport io\nimport zipfile\nimport zlib\n\nimport fsspec\nimport numpy as np\nimport pandas as pd\nfrom sklearn.svm import SVR\n\nBASE = \"https://physionet.org/files/nqmitcsxpd/1.0.0/\"\n# SHA-256 of SHA256SUMS.txt of version 1.0.0, from the registry's target list.\nSUMS_SHA256 = \"09e1b1b478113cec4b027dfd05694153b0a6bf4d5989b35524f8a8cec2135724\"\n\nCOHORTS = {\"early\": \"MIT-CS1PD\", \"denovo\": \"MIT-CS2PD\"}\n\nSYMBOL_KEYS = {\n    \"space\", \"ntilde\", \"ccedilla\", \"period\", \"comma\", \"colon\", \"semicolon\", \"minus\", \"plus\",\n    \"exclam\", \"exclamdown\", \"question\", \"questiondown\", \"parenleft\", \"parenright\", \"quotedbl\",\n    \"apostrophe\", \"less\", \"greater\", \"underscore\", \"grave\", \"masculine\", \"ordfeminine\",\n    \"periodcentered\", \"acute\", \"slash\", \"equal\", \"bracketleft\", \"bracketright\", \"backslash\",\n    \"[65105]\", \"[65104]\",\n}\n\nNW = 90.0  # window length, s (Methods)\nMIN_PRESSES = 30  # N_w / 3 (Methods)\nN_MODELS = 200  # Methods, Ensemble regression\nC_SVR = 0.094\nEPS_SVR = 0.052\n\n\ndef seed_for(paper, claim):\n    return zlib.crc32(f\"{paper}/{claim}\".encode())\n\n\ndef _read(path):\n    with fsspec.open(BASE + path, \"rb\", block_size=2**20) as f:\n        return f.read()\n\n\ndef checksums():\n    \"\"\"SHA256SUMS.txt of the version, checked against the target list, as {path: sha256}.\"\"\"\n    data = _read(\"SHA256SUMS.txt\")\n    assert hashlib.sha256(data).hexdigest() == SUMS_SHA256\n    out = {}\n    for line in data.decode().splitlines():\n        if line.strip():\n            sha, path = line.split(maxsplit=1)\n            out[path] = sha\n    return out\n\n\ndef read_checked(path, sums):\n    data = _read(path)\n    sha = hashlib.sha256(data).hexdigest()\n    assert sha == sums[path], path\n    return data\n\n\ndef load_subjects(sums):\n    \"\"\"Both ground-truth tables, one row per subject, with the cohort and its typing files.\"\"\"\n    frames = []\n    for cohort, folder in COHORTS.items():\n        path = f\"{folder}/GT_DataPD_{folder}.csv\"\n        df = pd.read_csv(io.BytesIO(read_checked(path, sums)))\n        df[\"cohort\"] = cohort\n        fcols = [c for c in df.columns if c.startswith(\"file_\")]\n        df[\"files\"] = [\n            [f\"{folder}/data_{folder}/{r[c]}\" for c in fcols if isinstance(r[c], str)]\n            for _, r in df.iterrows()\n        ]\n        frames.append(df.drop(columns=fcols))\n    out = pd.concat(frames, ignore_index=True)\n    out[\"pd\"] = out[\"gt\"].astype(bool)\n    return out\n\n\ndef load_typing(sums):\n    \"\"\"Every keystroke file, from neuroQWERTY.zip, each member checked against SHA256SUMS.txt.\n\n    Returns {path: DataFrame(key, ht, release, press)} with the raw rows.\n    \"\"\"\n    zdata = read_checked(\"neuroQWERTY.zip\", sums)\n    z = zipfile.ZipFile(io.BytesIO(zdata))\n    out = {}\n    for name in z.namelist():\n        if not (name.endswith(\".csv\") and \"/data_\" in name):\n            continue\n        raw = z.read(name)\n        assert hashlib.sha256(raw).hexdigest() == sums[name], name\n        out[name] = pd.read_csv(io.BytesIO(raw), header=None, keep_default_na=False,\n                                names=[\"key\", \"ht\", \"release\", \"press\"])\n    return out\n\n\ndef sanity_mask(df):\n    \"\"\"Rows kept by nqDataLoader.sanityCheck.\"\"\"\n    press = df[\"press\"].to_numpy()\n    bad = (press <= 0) | (df[\"release\"].to_numpy() <= 0)\n    bad |= (df[\"ht\"].to_numpy() < 0) | (df[\"ht\"].to_numpy() >= 5)\n    prev_max = np.maximum.accumulate(press)\n    nonmono = np.zeros(len(press), bool)\n    nonmono[1:] = press[1:] < prev_max[:-1]\n    return ~(bad | nonmono)\n\n\ndef is_kept_key(keys):\n    k = pd.Series(keys)\n    return ((k.str.len() == 1) | k.isin(SYMBOL_KEYS)).to_numpy()\n\n\ndef loader_filter_key(keys):\n    \"\"\"nqDataLoader.getDataFiltHelper: drop mouse, Shift/Alt/Control and BackSpace.\"\"\"\n    k = pd.Series(keys)\n    drop = k.str.match(r\"mouse.+\") | k.str.match(r\"(Shift.+)|(Alt.+)|(Control.+)\")\n    drop |= k == \"BackSpace\"\n    return (~drop).to_numpy()\n\n\ndef clean(df, key_filter=\"paper\"):\n    \"\"\"Apply the loader's sanity check, then the key filter. Returns (kept, all_clean).\"\"\"\n    allc = df[sanity_mask(df)].reset_index(drop=True)\n    keep = is_kept_key(allc[\"key\"]) if key_filter == \"paper\" else loader_filter_key(allc[\"key\"])\n    return allc[keep].reset_index(drop=True), allc\n\n\ndef window_features(kept, allc, vde=\"mean\", hist=\"all\", count=\"kept\"):\n    \"\"\"Features of every kept 90 s window of one typing test.\n\n    vde: O1 reading, 'mean', 'median' or 'std'. hist: O2 reading, 'all' (counts over all HTs in\n    the window), 'inrange' (over HTs within 0 to 0.5 s) or 'density' ('inrange' over the bin\n    width). count: O6 reading, 'kept' or 'all' keys for the 30-press minimum.\n    Returns (features array n x 7, window index array).\n    \"\"\"\n    press = kept[\"press\"].to_numpy()\n    rel = kept[\"release\"].to_numpy()\n    ht = kept[\"ht\"].to_numpy()\n    t0 = press[0]\n    win = np.floor((press - t0) / NW).astype(int)\n    if count == \"kept\":\n        counts = np.bincount(win)\n    else:\n        aw = np.floor((allc[\"press\"].to_numpy() - t0) / NW).astype(int)\n        aw = aw[aw >= 0]\n        counts = np.bincount(aw, minlength=win.max() + 1)\n    feats, idx = [], []\n    for w in np.unique(win):\n        if counts[w] < MIN_PRESSES:\n            continue\n        sel = win == w\n        h = ht[sel]\n        q1, q2, q3 = np.percentile(h, [25, 50, 75])\n        iqr = q3 - q1\n        outl = np.mean((h < q1 - 1.5 * iqr) | (h > q3 + 1.5 * iqr))\n        skew = (q2 - q1) / (q3 - q1) if q3 > q1 else 0.0\n        cnt, _ = np.histogram(h, bins=4, range=(0, 0.5))\n        if hist == \"all\":\n            hb = cnt / len(h)\n        else:\n            hb = cnt / max(cnt.sum(), 1)\n            if hist == \"density\":\n                hb = hb / 0.125\n        p, r = press[sel], rel[sel]\n        o = np.order = np.argsort(p, kind=\"stable\")\n        d = np.clip(r[o][:-1] - p[o][1:], 0, None)\n        v = {\"mean\": np.mean, \"median\": np.median, \"std\": np.std}[vde](d)\n        feats.append([outl, skew, *hb, v])\n        idx.append(w)\n    return np.array(feats, float).reshape(-1, 7), np.array(idx, int)\n\n\ndef ensemble_scores(Xtr, ytr, Xte, rng, scale=False, n_models=N_MODELS):\n    \"\"\"Median over n_models bagged linear epsilon-SVRs of the window scores of Xte.\"\"\"\n    if scale:\n        mu, sd = Xtr.mean(0), Xtr.std(0)\n        sd[sd == 0] = 1\n        Xtr, Xte = (Xtr - mu) / sd, (Xte - mu) / sd\n    n = len(Xtr)\n    W = np.empty((n_models, Xtr.shape[1]))\n    b = np.empty(n_models)\n    for m in range(n_models):\n        i = rng.integers(0, n, n)\n        f = SVR(kernel=\"linear\", C=C_SVR, epsilon=EPS_SVR).fit(Xtr[i], ytr[i])\n        W[m], b[m] = f.coef_[0], f.intercept_[0]\n    return np.median(Xte @ W.T + b, axis=1)\n\n\ndef target(updrs, how, train_updrs):\n    \"\"\"O4: 'max108', 'max132', 'minmax' or 'z' over the training subjects.\"\"\"\n    if how == \"max108\":\n        return updrs / 108.0\n    if how == \"max132\":\n        return updrs / 132.0\n    if how == \"minmax\":\n        lo, hi = train_updrs.min(), train_updrs.max()\n        return (updrs - lo) / (hi - lo)\n    if how == \"z\":\n        return (updrs - train_updrs.mean()) / train_updrs.std(ddof=0)\n    raise ValueError(how)\n\n\ndef roc_auc(pos, neg):\n    \"\"\"AUC as P(pos > neg) + 0.5 P(tie).\"\"\"\n    pos, neg = np.asarray(pos, float), np.asarray(neg, float)\n    d = pos[:, None] - neg[None, :]\n    return float(np.mean(d > 0) + 0.5 * np.mean(d == 0))\n\n\ndef _placements(pos, neg):\n    d = pos[:, None] - neg[None, :]\n    psi = (d > 0) + 0.5 * (d == 0)\n    return psi.mean(1), psi.mean(0)\n\n\ndef delong(pos_list, neg_list):\n    \"\"\"DeLong et al. (1988) AUCs and covariance for k correlated scores on the same subjects.\n\n    pos_list, neg_list: lists of arrays, one per score, same subjects in the same order.\n    Returns (aucs, covariance matrix).\n    \"\"\"\n    k = len(pos_list)\n    m, n = len(pos_list[0]), len(neg_list[0])\n    V10 = np.empty((k, m))\n    V01 = np.empty((k, n))\n    aucs = np.empty(k)\n    for j in range(k):\n        V10[j], V01[j] = _placements(np.asarray(pos_list[j], float), np.asarray(neg_list[j], float))\n        aucs[j] = V10[j].mean()\n    S = np.cov(V10) / m + np.cov(V01) / n\n    return aucs, np.atleast_2d(S)\n\n\ndef delong_ci(pos, neg, level=0.95):\n    from scipy.stats import norm\n    a, S = delong([pos], [neg])\n    se = np.sqrt(S[0, 0])\n    z = norm.ppf(0.5 + level / 2)\n    return a[0], max(0.0, a[0] - z * se), min(1.0, a[0] + z * se)\n\n\ndef delong_test(pos1, neg1, pos2, neg2):\n    \"\"\"Two-sided DeLong test of two correlated AUCs. Returns (auc1, auc2, z, p).\"\"\"\n    from scipy.stats import norm\n    a, S = delong([pos1, pos2], [neg1, neg2])\n    var = S[0, 0] + S[1, 1] - 2 * S[0, 1]\n    z = (a[0] - a[1]) / np.sqrt(var)\n    return a[0], a[1], float(z), float(2 * norm.sf(abs(z)))\n\n\ndef bootstrap_auc_ci(pos, neg, rng, n_boot=2000, level=0.95):\n    \"\"\"Stratified bootstrap percentile CI of the AUC.\"\"\"\n    pos, neg = np.asarray(pos, float), np.asarray(neg, float)\n    vals = np.empty(n_boot)\n    for i in range(n_boot):\n        vals[i] = roc_auc(pos[rng.integers(0, len(pos), len(pos))],\n                          neg[rng.integers(0, len(neg), len(neg))])\n    a = (1 - level) / 2\n    return float(np.quantile(vals, a)), float(np.quantile(vals, 1 - a))\n\n\ndef youden_cutoff(pos, neg, cost_fn=1.0, cost_fp=1.0, prevalence_weight=False):\n    \"\"\"Cut-off on a score (higher = PD) maximizing the generalized Youden index.\n\n    J = sensitivity + r * specificity - 1, with r = cost_fp / cost_fn (reading (a)), or that\n    ratio times the control-to-PD ratio of the sample (reading (b)). The cut-off is the midpoint\n    between adjacent sorted scores, a standard choice. Returns dict.\n    \"\"\"\n    pos, neg = np.asarray(pos, float), np.asarray(neg, float)\n    r = cost_fp / cost_fn\n    if prevalence_weight:\n        r *= len(neg) / len(pos)\n    s = np.unique(np.concatenate([pos, neg]))\n    cuts = np.concatenate([[s[0] - 1e-9], (s[:-1] + s[1:]) / 2, [s[-1] + 1e-9]])\n    best = None\n    for c in cuts:\n        tp, fn = int(np.sum(pos > c)), int(np.sum(pos <= c))\n        tn, fp = int(np.sum(neg <= c)), int(np.sum(neg > c))\n        sens, spec = tp / len(pos), tn / len(neg)\n        j = sens + r * spec - 1\n        if best is None or j > best[\"J\"] + 1e-12:\n            best = dict(cutoff=float(c), J=j, sens=sens, spec=spec,\n                        acc=(tp + tn) / (len(pos) + len(neg)), TP=tp, FN=fn, TN=tn, FP=fp)\n    return best\n"
}
```

```
File created successfully at: entries/giancardo-2016/nqwerty.py (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/giancardo-2016/nqwerty.py",
 "old_string": "        o = np.order = np.argsort(p, kind=\"stable\")",
 "new_string": "        o = np.argsort(p, kind=\"stable\")"
}
```

```
The file entries/giancardo-2016/nqwerty.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now a prototype run to time one reading combination and check typing speed against the deposited column.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > proto.py <<'EOF'
import sys, time, resource; sys.path.insert(0,'entries/giancardo-2016')
import numpy as np, pandas as pd, nqwerty as nq
t=time.time()
sums=nq.checksums(); subj=nq.load_subjects(sums); typ=nq.load_typing(sums)
print('load',time.time()-t)
print(subj.groupby(['cohort','pd']).size())
# typing speed check
rows=[]
for _,r in subj.iterrows():
    sa=[];sb=[];sr=[];dur=[]
    for f in r.files:
        df=typ[f]; kept,allc=nq.clean(df)
        d=(allc.press.max()-allc.press.min())/60
        sr.append(len(df)/((df.press[df.press>0].max()-df.press[df.press>0].min())/60))
        sa.append(len(allc)/d); sb.append(len(kept)/((kept.press.max()-kept.press.min())/60)); dur.append(d)
    rows.append(dict(pid=r.pID,dep=r.typingSpeed,raw=np.mean(sr),a=np.mean(sa),b=np.mean(sb),dur=np.mean(dur)))
ts=pd.DataFrame(rows); print(ts.head(10)); print((ts[['raw','a','b']].div(ts.dep,axis=0)).describe())
# features
t=time.time()
W={}
for f,df in typ.items():
    kept,allc=nq.clean(df); W[f]=nq.window_features(kept,allc)
print('feat',time.time()-t, sum(len(v[0]) for v in W.values()))
X={c:[] for c in nq.COHORTS}; 
for c in nq.COHORTS:
    s=subj[subj.cohort==c]
    X[c]=np.vstack([W[f][0] for _,r in s.iterrows() for f in r.files])
    y=np.concatenate([[r.updrs108/108]*len(W[f][0]) for _,r in s.iterrows() for f in r.files])
    X[c+'y']=y
rng=np.random.default_rng(1)
t=time.time()
sc=nq.ensemble_scores(X['denovo'],X['denovoy'],X['early'],rng)
print('ens',time.time()-t, len(X['denovo']))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
ev/bin/python proto.py
```

```
load 1.4590370655059814
cohort  pd   
denovo  False    30
        True     24
early   False    13
        True     18
dtype: int64
   pid         dep         raw           a           b        dur
0   11  189.372549  209.845542  202.881549  197.114490  12.073849
1   60   60.533333   62.097309   61.493638   60.712411  15.001880
2   67   54.333333   54.996720   54.996720   54.362853  14.991838
3   68   71.800000   73.392530   72.289597   72.022136  14.968299
4   70   39.614035   38.502181   38.238300   38.929199  15.159834
5   71  106.274510  112.704646  112.295114  106.819064  12.647025
6   72   79.122807   91.373390   88.111153   81.834414  13.488917
7   73  115.541667  119.534496  119.406548  115.591372  11.776486
8   74  186.078431  199.504039  194.391487  185.043551  12.541935
9   75  176.117647  194.294988  189.528703  183.918434  12.118490
             raw          a          b
count  85.000000  85.000000  85.000000
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > proto2.py <<'EOF'
import sys, time, itertools; sys.path.insert(0,'entries/giancardo-2016')
import numpy as np, pandas as pd, nqwerty as nq
from scipy.stats import mannwhitneyu
sums=nq.checksums(); subj=nq.load_subjects(sums); typ=nq.load_typing(sums)
C={f:nq.clean(df) for f,df in typ.items()}
seed=nq.seed_for('giancardo-2016','fig3-nqi-auc')
res=[]
t=time.time()
for vde,hist,count in itertools.product(['mean','median','std'],['all','inrange','density'],['kept','all']):
    W={f:nq.window_features(k,a,vde,hist,count) for f,(k,a) in C.items()}
    for scale,tg in itertools.product([False,True],['max108','max132','minmax','z']):
        sc={}
        for i,(te,tr) in enumerate([('early','denovo'),('denovo','early')]):
            str_=subj[subj.cohort==tr]; ste=subj[subj.cohort==te]
            Xtr=np.vstack([W[f][0] for _,r in str_.iterrows() for f in r.files])
            ytr=np.concatenate([nq.target(np.full(len(W[f][0]),r.updrs108),tg,str_.updrs108.values) for _,r in str_.iterrows() for f in r.files])
            Xte=np.vstack([W[f][0] for _,r in ste.iterrows() for f in r.files])
            s=nq.ensemble_scores(Xtr,ytr,Xte,np.random.default_rng(seed+i),scale)
            k=0
            for _,r in ste.iterrows():
                ss=[]
                for f in r.files:
                    n=len(W[f][0]); ss.append(s[k:k+n]); k+=n
                sc[r.pID]=(np.mean(np.concatenate(ss)), np.mean([x.mean() for x in ss]))
        for o5 in [0,1]:
            v=subj.pID.map(lambda p:sc[p][o5]).values
            pdm=subj.pd.values
            auc=nq.roc_auc(v[pdm],v[~pdm])
            e=(subj.cohort=='early').values
            ae=nq.roc_auc(v[pdm&e],v[~pdm&e]); ad=nq.roc_auc(v[pdm&~e],v[~pdm&~e])
            res.append(dict(vde=vde,hist=hist,count=count,scale=scale,tg=tg,o5=o5,auc=auc,ae=ae,ad=ad,mpd=v[pdm].mean(),mc=v[~pdm].mean(),p=mannwhitneyu(v[pdm],v[~pdm]).pvalue))
print(time.time()-t)
R=pd.DataFrame(res); R.to_csv('combos.csv')
pd.set_option('display.width',200); pd.set_option('display.max_rows',300)
print(R.describe())
print(R.sort_values('auc').tail(10))
print(R[(R.tg=='max108')].groupby(['vde','scale'])[['auc','ae','ad','mpd','mc']].mean())
EOF
ev/bin/python proto2.py
```

```
319.17749547958374
              o5         auc  ...          mc           p
count  288.00000  288.000000  ...  288.000000  288.000000
mean     0.50000    0.778314  ...   -0.041097    0.000026
std      0.50087    0.017486  ...    0.268948    0.000050
min      0.00000    0.734773  ...   -0.552589    0.000002
25%      0.00000    0.767996  ...   -0.052104    0.000004
50%      0.50000    0.783499  ...    0.073853    0.000007
75%      1.00000    0.791251  ...    0.104111    0.000021
max      1.00000    0.801772  ...    0.201621    0.000197

[8 rows x 7 columns]
        vde     hist count  scale  ...        ad       mpd        mc         p
176  median  density   all  False  ...  0.769444  0.122675  0.078935  0.000002
177  median  density   all  False  ...  0.769444  0.122669  0.078940  0.000002
272     std  density   all  False  ...  0.769444  0.122674  0.078883  0.000002
273     std  density   all  False  ...  0.769444  0.122670  0.078887  0.000002
179  median  density   all  False  ...  0.759722  0.103554  0.070416  0.000002
275     std  density   all  False  ...  0.758333  0.103529  0.070356  0.000002
83     mean  density   all  False  ...  0.759722  0.103547  0.070401  0.000002
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && ev/bin/python - <<'EOF'
import sys; sys.path.insert(0,'entries/giancardo-2016')
import numpy as np, pandas as pd, nqwerty as nq
from scipy.stats import mannwhitneyu
sums=nq.checksums(); s=nq.load_subjects(sums)
p=s.pd.values; e=(s.cohort=='early').values
v=s.nqScore.values
print('nq means',v[p].mean(),v[~p].mean(),v[p].std(ddof=1),v[~p].std(ddof=1),mannwhitneyu(v[p],v[~p]))
print('auc',nq.roc_auc(v[p],v[~p]),nq.roc_auc(v[p&e],v[~p&e]),nq.roc_auc(v[p&~e],v[~p&~e]))
for c in ['updrs108','afTap','sTap','typingSpeed']:
    x=s[c].values; ok=~np.isnan(x)
    print(c, x[p&ok].mean(), x[~p&ok].mean(), (p&ok).sum(), (~p&ok).sum(), 'early',x[p&e&ok].mean(),x[~p&e&ok].mean(),'dn',x[p&~e&ok].mean(),x[~p&~e&ok].mean())
print(nq.roc_auc(s.updrs108[p],s.updrs108[~p]), s.updrs108[p].min(), s.updrs108[~p].max())
print(s[e&s.afTap.isna()].groupby('pd').size())
for k in [(1,1,False),(2,1,False),(1,2,False),(1,1,True)]:
    print(k, nq.youden_cutoff(v[p],v[~p],k[0],k[1],k[2]))
EOF
```

```
Mon Nov 30 18:43:42 UTC 2026
nq means 0.13019918209761905 0.0596879485627907 0.08548971863560885 0.057200262935578575 MannwhitneyuResult(statistic=np.float64(1457.0), pvalue=np.float64(1.1434467651948742e-06))
auc 0.8067552602436323 0.9188034188034188 0.7694444444444445
updrs108 20.613095238095237 1.9244186046511629 42 43 early 22.319444444444443 2.3653846153846154 dn 19.333333333333332 1.7333333333333334
afTap 95.37162162162163 128.99358974358975 37 39 early 96.32692307692308 139.91666666666666 dn 94.85416666666667 125.71666666666667
sTap 162.88095238095238 170.84883720930233 42 43 early 159.41666666666666 163.69230769230768 dn 165.47916666666666 173.95
typingSpeed 97.90970860079048 112.34270083677676 42 43 early 98.85697011404999 116.97286809916923 dn 97.19926246584583 110.33629502307333
1.0 7.0 6.0
pd
False    4
True     5
dtype: int64
(1, 1, False) {'cutoff': 0.078381986, 'J': 0.5514950166112957, 'sens': 0.7142857142857143, 'spec': 0.8372093023255814, 'acc': 0.7764705882352941, 'TP': 30, 'FN': 12, 'TN': 36, 'FP': 7}
(2, 1, False) {'cutoff': 0.07516451305, 'J': 0.1334440753045405, 'sens': 0.7380952380952381, 'spec': 0.7906976744186046, 'acc': 0.7647058823529411, 'TP': 31, 'FN': 11, 'TN': 34, 'FP': 9}
(1, 2, False) {'cutoff': 0.10472923485, 'J': 1.4545957918050942, 'sens': 0.5476190476190477, 'spec': 0.9534883720930233, 'acc': 0.7529411764705882, 'TP': 23, 'FN': 19, 'TN': 41, 'FP': 2}
(1, 1, True) {'cutoff': 0.078381986, 'J': 0.5714285714285714, 'sens': 0.7142857142857143, 'spec': 0.8372093023255814, 'acc': 0.7764705882352941, 'TP': 30, 'FN': 12, 'TN': 36, 'FP': 7}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv pip install -q -p ev nbformat nbclient ipykernel joblib 2>&1|tail -1; sed -n 1,80p tools/entry.py | head -80; grep -n "def \|tag" tools/entry.py | head -80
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
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 179,470p tools/entry.py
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

[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/giancardo-2016/nqwerty.py <<'EOF'


# Readings of the claims file's open details, in the order the claims file lists them. The first
# combination of all of them is the one whose value is recorded when none or several match.
O1 = ["mean", "median", "std"]  # v_de aggregate
O2 = ["all", "inrange", "density"]  # histogram normalization
O3 = [False, True]  # standardize features with the training cohort's mean and SD
O4 = ["max108", "max132", "minmax", "z"]  # normalized UPDRS-III target
O5 = ["pooled", "sessions"]  # Early-PD subject nQi: pooled windows, or mean of session means
O6 = ["kept", "all"]  # the 30-press minimum counts kept keys, or all keys


def score_combo(subj, cleaned, vde, hist, count, scale, tg, seed, n_models=N_MODELS):
    """Window nQi of every subject under one combination of readings, by cohort cross-validation.

    The Early-PD windows are scored by models trained on the De-novo windows (generator seeded
    with `seed`) and the De-novo windows by models trained on the Early-PD windows (`seed` + 1).
    Each window's target is its subject's normalized UPDRS-III (updrs108). Returns a DataFrame
    with one row per kept window: pID, file, win, score.
    """
    W = {f: window_features(k, a, vde, hist, count) for f, (k, a) in cleaned.items()}
    out = []
    for i, (test, train) in enumerate((("early", "denovo"), ("denovo", "early"))):
        tr = subj[subj["cohort"] == train]
        te = subj[subj["cohort"] == test]
        Xtr = np.vstack([W[f][0] for fs in tr["files"] for f in fs])
        ytr = np.concatenate([
            target(np.full(len(W[f][0]), u), tg, tr["updrs108"].to_numpy())
            for u, fs in zip(tr["updrs108"], tr["files"]) for f in fs])
        Xte = np.vstack([W[f][0] for fs in te["files"] for f in fs])
        s = ensemble_scores(Xtr, ytr, Xte, np.random.default_rng(seed + i), scale, n_models)
        k = 0
        for pid, fs in zip(te["pID"], te["files"]):
            for f in fs:
                n = len(W[f][0])
                out.append(pd.DataFrame({"pID": pid, "file": f, "win": W[f][1], "score": s[k:k + n]}))
                k += n
    return pd.concat(out, ignore_index=True)


def subject_scores(windows, how):
    """O5: subject nQi as the mean over its pooled windows, or the mean of its session means."""
    if how == "pooled":
        return windows.groupby("pID")["score"].mean()
    return windows.groupby(["pID", "file"])["score"].mean().groupby("pID").mean()
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb && cat > $TMPDIR/nb/build.py <<'PYEOF'
import nbformat as nbf, sys
cells = []
def md(s, tags=None):
    c = nbf.v4.new_markdown_cell(s.strip()); 
    if tags: c.metadata["tags"] = tags
    cells.append(c)
def code(s, tags=None):
    c = nbf.v4.new_code_cell(s.strip())
    if tags: c.metadata["tags"] = tags
    cells.append(c)
exec(open(sys.argv[1]).read())
nb = nbf.v4.new_notebook(); nb.cells = cells
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, sys.argv[2])
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/cells.py <<'PYEOF'
md(r"""
# Giancardo et al. (2016) on PhysioNet nqmitcsxpd 1.0.0

HEADER_PLACEHOLDER
""")

code(r"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools, resource, time, zlib
import numpy as np
import pandas as pd
import statsmodels.api as sm
from joblib import Parallel, delayed
from scipy.stats import mannwhitneyu, spearmanr
import nqwerty as nq

PAPER = "giancardo-2016"
pd.set_option("display.width", 220)
pd.set_option("display.max_rows", 400)
pd.set_option("display.max_columns", 30)
T0 = time.time()

sums = nq.checksums()
subj = nq.load_subjects(sums)
typing = nq.load_typing(sums)
print("PhysioNet nqmitcsxpd, version 1.0.0 (DOI 10.13026/c2859q); SHA256SUMS.txt checked")
for p in ["MIT-CS1PD/GT_DataPD_MIT-CS1PD.csv", "MIT-CS2PD/GT_DataPD_MIT-CS2PD.csv", "neuroQWERTY.zip"]:
    print(sums[p], p)
print(f"{len(typing)} keystroke files read from neuroQWERTY.zip, each member's SHA-256 equal to the "
      "one SHA256SUMS.txt lists for the file at that path:")
for p in sorted(typing):
    print(sums[p], p)
""")

md(r"""
## Data check

What the files hold: two ground-truth tables, `MIT-CS1PD` (the paper's Early-PD dataset) and
`MIT-CS2PD` (De-novo), one row per subject with `gt` (True for PD), `updrs108` (UPDRS-III),
`afTap` and `sTap` (alternating and single finger tapping), `nqScore` (the paper's nQi) and
`typingSpeed`, and the subject's typing files (two for Early-PD, one for De-novo). Each typing file
has one row per key event with no header; the four columns are read as the deposited loader
`nqDataLoader.py` reads them: key name, hold time, release time and press time, in seconds from
the start of the test.
""")

code(r"""
print("columns of the ground-truth tables:", [c for c in subj.columns])
print(subj.groupby(["cohort", "pd"]).size().rename("subjects").to_string())
print("typing files per subject:", subj.groupby("cohort")["files"].apply(lambda s: s.map(len).value_counts().to_dict()).to_dict())

# file names: <unix time>.<pID>_<repetition>_<test>.csv
fn = pd.DataFrame([dict(pID=p, file=f, **dict(zip(["t", "pid_in_name", "rep", "test"],
                    f.rsplit("/", 1)[1][:-4].replace(".", "_", 1).split("_"))))
                   for p, fs in zip(subj["pID"], subj["files"]) for f in fs])
print("pID in file name equals the table's pID:", bool((fn["pid_in_name"].astype(int) == fn["pID"]).all()))
print("repetition codes:", fn["rep"].value_counts().to_dict(), " test codes:", fn["test"].value_counts().to_dict())
e = fn[fn["pID"].isin(subj.loc[subj["cohort"] == "early", "pID"])]
gap = e.assign(t=e["t"].astype(float)).groupby("pID")["t"].agg(lambda t: (t.max() - t.min()) / 86400)
print(f"Early-PD days between the two typing tests: {gap.min():.1f} to {gap.max():.1f} (Methods: 7 to 30 days); "
      f"{int((gap < 7).sum())} under 7, {int((gap > 30).sum())} over 30")
print("all files listed in the tables are in the zip:", all(f in typing for f in fn["file"]),
      "; files in the zip not in a table:", len(set(typing) - set(fn["file"])))

for c in ["updrs108", "afTap", "sTap", "nqScore", "typingSpeed"]:
    g = subj.groupby(["cohort", "pd"])[c]
    print(f"{c:12s} range {subj[c].min():8.3f} to {subj[c].max():8.3f}; missing by cohort/PD:",
          g.apply(lambda s: int(s.isna().sum())).to_dict())
print("Early-PD UPDRS-III values are multiples of 0.25 (averages of 2 raters x 2 visits):",
      bool(((subj.loc[subj.cohort == "early", "updrs108"] * 4) % 1 == 0).all()),
      "; De-novo values are integers:", bool((subj.loc[subj.cohort == "denovo", "updrs108"] % 1 == 0).all()))

rows = []
for f, df in typing.items():
    kept, allc = nq.clean(df)
    rows.append(dict(file=f, rows=len(df), max_abs_ht_minus_release_press=float(np.abs(df.release - df.press - df.ht).max()),
                     press_le_0=int((df.press <= 0).sum()), ht_ge_5=int(((df.ht >= 5) & (df.press > 0)).sum()),
                     after_sanity=len(allc), kept=len(kept),
                     ht_min=kept.ht.min(), ht_max=kept.ht.max(), ht_median=kept.ht.median(),
                     minutes=(allc.press.max() - allc.press.min()) / 60))
FS = pd.DataFrame(rows)
print(f"\nkeystroke rows {FS.rows.sum()}, kept by the loader's sanity check {FS.after_sanity.sum()} "
      f"({FS.after_sanity.sum()/FS.rows.sum():.1%}), kept keys (alphanumeric, symbols, space) {FS.kept.sum()}")
print(f"hold time column equals release minus press in every row (largest difference {FS.max_abs_ht_minus_release_press.max():.2e} s)")
print(f"kept hold times: {FS.ht_min.min():.4f} to {FS.ht_max.max():.3f} s, median of file medians {FS.ht_median.median():.3f} s")
print(f"test length (first to last press): {FS.minutes.min():.1f} to {FS.minutes.max():.1f} min")
import hashlib
h = pd.Series({f: hashlib.sha256(df.to_csv().encode()).hexdigest() for f, df in typing.items()})
ht_sig = pd.Series({f: tuple(np.round(nq.clean(df)[0].ht.to_numpy()[:200], 4)) for f, df in typing.items()})
print("distinct keystroke files:", h.nunique(), "of", len(h),
      "; distinct first-200 hold-time sequences:", ht_sig.nunique(), "of", len(ht_sig))
W0 = {f: nq.window_features(*nq.clean(df)) for f, df in typing.items()}
nw = pd.Series({f: len(v[0]) for f, v in W0.items()})
print(f"kept 90 s windows per test (O6 kept keys): {nw.min()} to {nw.max()}, total {nw.sum()} "
      f"(Early-PD {nw[[f for f in nw.index if 'CS1PD' in f]].sum()}, De-novo {nw[[f for f in nw.index if 'CS2PD' in f]].sum()})")
""", ["sanity"])

md(r"""
The typing speed column. The paper's Table 3 legend says typing speed "is computed from the
dataset as the average number of keys pressed in a minute". The claims file's two readings are
computed here and compared with the deposited `typingSpeed` (Early-PD averaged over the two tests).
""")

code(r"""
def typing_speed(df, reading):
    kept, allc = nq.clean(df)
    x = allc if reading == "a" else kept
    return len(x) / ((x.press.max() - x.press.min()) / 60)

for r in ["a", "b"]:
    subj[f"speed_{r}"] = [np.mean([typing_speed(typing[f], r) for f in fs]) for fs in subj["files"]]
    ratio = subj[f"speed_{r}"] / subj["typingSpeed"]
    print(f"reading ({r}) / deposited typingSpeed: median {ratio.median():.3f}, range {ratio.min():.3f} to {ratio.max():.3f}, "
          f"Spearman {spearmanr(subj[f'speed_{r}'], subj['typingSpeed'])[0]:.3f}")
""")

md(r"""
### Findings about the data
""")

code(r"""
# Rows whose press time is missing: the press column holds minus the file's start time, so the hold time is ~1.4e9 s.
miss = {f: df[df.press <= 0] for f, df in typing.items()}
n_files = sum(len(v) > 0 for v in miss.values())
n_rows = sum(len(v) for v in miss.values())
print(f"{n_rows} of {sum(len(d) for d in typing.values())} rows in {n_files} of {len(typing)} files have press time <= 0")
f = "MIT-CS2PD/data_MIT-CS2PD/1451987802.1042_001_014.csv"
print(typing[f].iloc[48:52].to_string())
""", ["finding-missing-press"])

code(r"""
# The ground-truth tables hold no sex, age, years of education or disease duration.
print("columns:", list(pd.read_csv(__import__("io").BytesIO(nq.read_checked("MIT-CS1PD/GT_DataPD_MIT-CS1PD.csv", sums))).columns))
print("columns:", list(pd.read_csv(__import__("io").BytesIO(nq.read_checked("MIT-CS2PD/GT_DataPD_MIT-CS2PD.csv", sums))).columns))
print("other files:", [p for p in sums if "/data_" not in p])
""", ["finding-no-demographics"])

code(r"""
# The keystroke files have no header; the order (key, hold time, release, press) is only in the loader's code.
raw = nq.read_checked("MIT-CS1PD/data_MIT-CS1PD/1402932300.060_001_014.csv", sums).decode().splitlines()
print("\n".join(raw[:3]))
df = typing["MIT-CS1PD/data_MIT-CS1PD/1402932300.060_001_014.csv"]
print("column 2 minus column 4 equals column 2's hold time:", bool(np.allclose(df.release - df.press, df.ht, atol=1e-3)))
print("nqDataLoader.py:", [l.strip() for l in nq.read_checked("nqDataLoader.py", sums).decode().splitlines() if "data['f" in l])
""", ["finding-undocumented-columns"])

md(r"""
## Scores deposited in the tables

The tapping scores and UPDRS-III are in the tables as one value per subject (Early-PD averaged
over visits, as the Methods say). The deposited `nqScore` is the paper's own nQi; the claims on
nQi are tested below on nQi recomputed from the keystrokes, and the deposited score is shown
beside each as a variant.
""")

code(r"""
pdm = subj["pd"].to_numpy()
early = (subj["cohort"] == "early").to_numpy()

def mw(x, y):
    return mannwhitneyu(x, y, alternative="two-sided").pvalue

def group_stats(col, sign=1):
    x = subj[col].to_numpy(float)
    ok = ~np.isnan(x)
    a, b = x[pdm & ok], x[~pdm & ok]
    auc = nq.roc_auc(sign * a, sign * b)
    return dict(n_pd=len(a), n_c=len(b), mean_pd=a.mean(), sd_pd=a.std(ddof=1), mean_c=b.mean(), sd_c=b.std(ddof=1),
                median_pd=np.median(a), median_c=np.median(b), mw_p=mw(a, b), auc=auc)

DEP = pd.DataFrame({c: group_stats(c, s) for c, s in [("updrs108", 1), ("afTap", -1), ("sTap", -1), ("nqScore", 1)]}).T
print(DEP.to_string(float_format=lambda v: f"{v:.4g}"))
""")
PYEOF
echo done
```

```
done
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/nb/cells.py <<'PYEOF'
md(r"""
### table1-updrs-means

> Mean UPDRS-III is 20.6 (SD 7.7) in PD and 1.9 (SD 1.8) in controls (Mann-Whitney p < 0.001), and it
> separates PD from controls perfectly.
""")

code(r"""
r = DEP.loc["updrs108"]
print(f"PD {r.mean_pd:.2f} (SD {r.sd_pd:.2f}, n {int(r.n_pd)}), expected 20.6 +/- 2.06; "
      f"controls {r.mean_c:.3f} (SD {r.sd_c:.2f}, n {int(r.n_c)}), expected 1.9 +/- 0.19")
print(f"Mann-Whitney p = {r.mw_p:.2e}; AUC = {r.auc:.4f}")
print(f"lowest PD {subj.loc[pdm, 'updrs108'].min()}, highest control {subj.loc[~pdm, 'updrs108'].max()}")
for c in ["early", "denovo"]:
    m = (subj.cohort == c).to_numpy()
    print(f"  {c}: PD {subj.loc[m & pdm, 'updrs108'].mean():.2f}, controls {subj.loc[m & ~pdm, 'updrs108'].mean():.2f}, "
          f"AUC {nq.roc_auc(subj.loc[m & pdm, 'updrs108'], subj.loc[m & ~pdm, 'updrs108']):.4f}")
ok = abs(r.mean_pd - 20.6) <= 2.06 and abs(r.mean_c - 1.9) <= 0.19 and r.mw_p < 0.001 and r.auc == 1
print("criterion met:", ok)
""", ["claim:table1-updrs-means"])

md("RESULT_table1-updrs-means")

md(r"""
### table1-aft-means

> Alternating finger tapping averages 95.37 (SD 22.01) presses in PD and 128.37 (SD 28.85) in
> controls, a difference significant by a two-sided Mann-Whitney U test (p < 0.001).
""")

code(r"""
r = DEP.loc["afTap"]
print(f"subjects with the test: {int(r.n_pd)} PD, {int(r.n_c)} controls (Early-PD without it: "
      f"{int((early & pdm & subj.afTap.isna()).sum())} PD, {int((early & ~pdm & subj.afTap.isna()).sum())} controls)")
print(f"PD {r.mean_pd:.2f} (SD {r.sd_pd:.2f}), expected 95.37 +/- 9.54; controls {r.mean_c:.2f} (SD {r.sd_c:.2f}), "
      f"expected 128.37 +/- 12.84; Mann-Whitney p = {r.mw_p:.2e}")
for c in ["early", "denovo"]:
    m = (subj.cohort == c).to_numpy()
    print(f"  {c}: PD {subj.loc[m & pdm, 'afTap'].mean():.2f}, controls {subj.loc[m & ~pdm, 'afTap'].mean():.2f}")
ok = abs(r.mean_pd - 95.37) <= 9.54 and abs(r.mean_c - 128.37) <= 12.84 and r.mw_p < 0.001
print("criterion met:", ok)
""", ["claim:table1-aft-means"])

md("RESULT_table1-aft-means")

md(r"""
### table1-skt-means

> Single key tapping averages 162.88 (SD 24.09) presses in PD and 170.85 (SD 16.45) in controls;
> the difference is not significant unadjusted (Mann-Whitney p = 0.08).
""")

code(r"""
r = DEP.loc["sTap"]
print(f"PD {r.mean_pd:.2f} (SD {r.sd_pd:.2f}, n {int(r.n_pd)}), expected 162.88 +/- 16.29; "
      f"controls {r.mean_c:.2f} (SD {r.sd_c:.2f}, n {int(r.n_c)}), expected 170.85 +/- 17.09")
print(f"Mann-Whitney p = {r.mw_p:.3f}; medians PD {r.median_pd:.2f}, controls {r.median_c:.2f}, "
      f"difference {r.median_pd - r.median_c:.2f}")
ok = abs(r.mean_pd - 162.88) <= 16.29 and abs(r.mean_c - 170.85) <= 17.09 and r.mw_p >= 0.05
print("criterion met:", ok)
""", ["claim:table1-skt-means"])

md("RESULT_table1-skt-means")

md(r"""
### fig3-skt-auc

> Single key tapping separates PD from controls with an AUC of 0.61 (95% CI 0.51 to 0.71); its
> adjusted p-value is printed as 0.35 in the Results and 0.035 in Table 1.

The adjusted p-value needs sex, age and years of education, which the dataset does not hold; a
logistic regression of group on single key tapping alone is shown as a variant. The CI is
computed by DeLong's method and by a stratified bootstrap (claims file O9), with this claim's seed.
""")

code(r"""
def auc_ci_all(pos, neg, claim):
    a, lo, hi = nq.delong_ci(pos, neg)
    bl, bh = nq.bootstrap_auc_ci(pos, neg, np.random.default_rng(nq.seed_for(PAPER, claim)))
    return a, (lo, hi), (bl, bh)

def logit_p(y, cols):
    X = sm.add_constant(np.column_stack(cols))
    fit = sm.Logit(y.astype(float), X).fit(disp=0)
    return fit.params[1], fit.pvalues[1]

x = subj["sTap"].to_numpy(float)
a, dl, bs = auc_ci_all(-x[pdm], -x[~pdm], "fig3-skt-auc")
print(f"AUC {a:.3f} (fewer presses = PD), expected 0.61 +/- 0.10; DeLong 95% CI {dl[0]:.3f} to {dl[1]:.3f}; "
      f"bootstrap {bs[0]:.3f} to {bs[1]:.3f} (paper 0.51 to 0.71)")
b, p = logit_p(pdm, [x])
print(f"variant, unadjusted logistic regression: coefficient {b:.4f}, Wald p = {p:.3f}")
b, p = logit_p(pdm, [x, subj.typingSpeed.to_numpy()])
print(f"variant, adjusted for typing speed only: coefficient {b:.4f}, Wald p = {p:.3f}")
print("criterion met:", abs(a - 0.61) <= 0.10)
""", ["claim:fig3-skt-auc"])

md("RESULT_fig3-skt-auc")

md(r"""
### fig3-aft-auc

> Alternating finger tapping separates PD from controls with an AUC of 0.75 (95% CI 0.64 to 0.83),
> and contributes significantly in a logistic regression adjusting for sex, age and years of
> education (p < 0.001).
""")

code(r"""
x = subj["afTap"].to_numpy(float)
ok = ~np.isnan(x)
a, dl, bs = auc_ci_all(-x[pdm & ok], -x[~pdm & ok], "fig3-aft-auc")
print(f"n = {(pdm & ok).sum()} PD, {(~pdm & ok).sum()} controls")
print(f"AUC {a:.3f} (fewer presses = PD), expected 0.75 +/- 0.095; DeLong 95% CI {dl[0]:.3f} to {dl[1]:.3f}; "
      f"bootstrap {bs[0]:.3f} to {bs[1]:.3f} (paper 0.64 to 0.83)")
b, p = logit_p(pdm[ok], [x[ok]])
print(f"variant, unadjusted logistic regression: coefficient {b:.4f}, Wald p = {p:.2e}")
b, p = logit_p(pdm[ok], [x[ok], subj.typingSpeed.to_numpy()[ok]])
print(f"variant, adjusted for typing speed only: coefficient {b:.4f}, Wald p = {p:.2e}")
print("AUC within tolerance:", abs(a - 0.75) <= 0.095, "; the adjusted p-value cannot be computed (no sex, age, education)")
""", ["claim:fig3-aft-auc"])

md("RESULT_fig3-aft-auc")

md(r"""
### fig3-aft-vs-skt-delong

> Alternating finger tapping has a higher AUC than single key tapping (DeLong's test, p = 0.008).

This claim depends on fig3-aft-auc; the test is run on the subjects with both tests.
""")

code(r"""
x1, x2 = subj["afTap"].to_numpy(float), subj["sTap"].to_numpy(float)
ok = ~np.isnan(x1)
a1, a2, z, p = nq.delong_test(-x1[pdm & ok], -x1[~pdm & ok], -x2[pdm & ok], -x2[~pdm & ok])
print(f"n = {(pdm & ok).sum()} PD, {(~pdm & ok).sum()} controls; AUC alternating {a1:.3f}, single {a2:.3f}, "
      f"z = {z:.2f}, two-sided DeLong p = {p:.4f} (paper 0.008)")
""", ["claim:fig3-aft-vs-skt-delong"])

md("RESULT_fig3-aft-vs-skt-delong")
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/nb/cells.py <<'PYEOF'
md(r"""
## nQi recomputed from the keystrokes

Every combination of the claims file's readings O1 (v_de as the mean, median or SD of the clipped
d1 - p2), O2 (histogram over all hold times of the window, over those within 0 to 0.5 s, or that
as a density), O3 (raw or standardized features), O4 (UPDRS-III divided by 108 or by 132,
min-max or z-scored over the training subjects), O6 (30-press minimum counted on kept keys or on
all keys) is trained and scored by cohort cross-validation (Fig. 4), and O5 (Early-PD subject nQi
over pooled windows or as the mean of session means) is applied to the scores: 288 combinations.
The bagging draws use the seed of fig3-nqi-auc (the first fold its seed, the second its seed + 1);
the scores are shared by every nQi claim. The four further seeds (+1000 to +4000) are run on every
combination. Timed on one combination while preparing: about 2 s for both folds, 0.2 GB.
""")

code(r"""
SEED = nq.seed_for(PAPER, "fig3-nqi-auc")
OFFSETS = [0, 1000, 2000, 3000, 4000]
cleaned = {f: nq.clean(df) for f, df in typing.items()}
train_combos = list(itertools.product(nq.O1, nq.O2, nq.O6, nq.O3, nq.O4))

def run_one(off, vde, hist, count, scale, tg):
    w = nq.score_combo(subj, cleaned, vde, hist, count, scale, tg, SEED + off)
    return (off, vde, hist, count, scale, tg), w

t = time.time()
out = Parallel(n_jobs=4)(delayed(run_one)(off, *c) for off in OFFSETS for c in train_combos)
WIN = dict(out)
print(f"{len(WIN)} cross-validated ensembles ({len(train_combos)} combinations x {len(OFFSETS)} seeds) in "
      f"{time.time() - t:.0f} s; peak memory of this process {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB")
""")

code(r"""
AFT = subj.set_index("pID")["afTap"]
SKT = subj.set_index("pID")["sTap"]
NQD = subj.set_index("pID")["nqScore"]
GT = subj.set_index("pID")["pd"]
COH = subj.set_index("pID")["cohort"]
COSTS = {"1/1": (1, 1), "2/1": (2, 1), "1/2": (1, 2)}

def metrics(v, w):
    v = v.reindex(GT.index)
    p, c = v[GT].to_numpy(), v[~GT].to_numpy()
    e = (COH == "early").to_numpy()
    g = GT.to_numpy()
    m = dict(mean_pd=p.mean(), mean_c=c.mean(), sd_pd=p.std(ddof=1), sd_c=c.std(ddof=1),
             median_pd=np.median(p), median_c=np.median(c), mw_p=mw(p, c), auc=nq.roc_auc(p, c),
             auc_early=nq.roc_auc(v.to_numpy()[g & e], v.to_numpy()[~g & e]),
             auc_denovo=nq.roc_auc(v.to_numpy()[g & ~e], v.to_numpy()[~g & ~e]),
             rho_deposited=spearmanr(v, NQD.reindex(v.index))[0])
    wl = GT.reindex(w["pID"]).to_numpy()
    m["auc_window"] = nq.roc_auc(w["score"].to_numpy()[wl], w["score"].to_numpy()[~wl])
    m["n_windows"] = len(w)
    for k, (cfn, cfp) in COSTS.items():
        for rd, prev in [("a", False), ("b", True)]:
            y = nq.youden_cutoff(p, c, cfn, cfp, prev)
            for q in ["cutoff", "sens", "spec", "acc", "TP", "FN", "TN", "FP"]:
                m[f"y{k}{rd}_{q}"] = y[q]
    ok = AFT.notna().reindex(v.index).to_numpy()
    _, _, m["z_vs_aft"], m["p_vs_aft"] = nq.delong_test(p[ok[g]], c[ok[~g]], -AFT[GT & AFT.notna()].to_numpy(),
                                                         -AFT[~GT & AFT.notna()].to_numpy())
    _, _, m["z_vs_skt"], m["p_vs_skt"] = nq.delong_test(p, c, -SKT[GT].to_numpy(), -SKT[~GT].to_numpy())
    return m

def table(off):
    rows = []
    for (vde, hist, scale, tg, o5, count) in itertools.product(nq.O1, nq.O2, nq.O3, nq.O4, nq.O5, nq.O6):
        w = WIN[(off, vde, hist, count, scale, tg)]
        rows.append(dict(O1=vde, O2=hist, O3="std" if scale else "raw", O4=tg, O5=o5, O6=count,
                         **metrics(nq.subject_scores(w, o5), w)))
    return pd.DataFrame(rows)

T = {off: table(off) for off in OFFSETS}
T0_ = T[0]
KEY = ["O1", "O2", "O3", "O4", "O5", "O6"]
print("seed", SEED, "- every combination, in the claims file's order of readings:")
print(T0_[KEY + ["mean_pd", "mean_c", "mw_p", "auc", "auc_early", "auc_denovo", "auc_window", "rho_deposited",
                 "p_vs_aft", "p_vs_skt"]].to_string(float_format=lambda v: f"{v:.3g}"))
""")

code(r"""
print("deposited nqScore (the paper's nQi), for reference:")
dm = metrics(NQD, pd.DataFrame({"pID": NQD.index, "score": NQD.to_numpy()}))
print({k: round(float(v), 4) for k, v in dm.items() if not k.startswith("y") and k not in ("auc_window", "n_windows")})
print("ranges over the 288 combinations (seed of fig3-nqi-auc):")
print(T0_[["mean_pd", "mean_c", "auc", "auc_early", "auc_denovo", "auc_window", "rho_deposited"]].agg(["min", "median", "max"]).to_string(float_format=lambda v: f"{v:.3f}"))
print("Spearman correlation with the deposited nqScore, by reading (median over the other readings):")
for k in KEY:
    print(" ", k, T0_.groupby(k)["rho_deposited"].median().round(3).to_dict())
""")
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/nb/cells.py <<'PYEOF'
code(r"""
def judge(cond, cols, rows=None):
    sel = {off: (T[off] if rows is None else T[off][rows(T[off])]) for off in OFFSETS}
    res = {off: sel[off].apply(cond, axis=1) for off in OFFSETS}
    t0, m0 = sel[0], res[0]
    first = t0[m0].iloc[0] if m0.any() else t0.iloc[0]
    print(f"{int(m0.sum())} of {len(t0)} combinations meet the criterion")
    print("first listed combination meeting it:" if m0.any() else "first listed combination (none meets it):",
          first[KEY].to_dict())
    print("  ", {c: round(float(first[c]), 4) for c in cols})
    print("combinations meeting it under each seed:", {SEED + off: int(res[off].sum()) for off in OFFSETS})
    return t0[m0], first
""")

md(r"""
### table1-nqi-means

> The mean nQi is 0.130 (SD 0.085) in PD and 0.060 (SD 0.057) in controls, a difference significant
> by a two-sided Mann-Whitney U test (p < 0.001).
""")

code(r"""
cols = ["mean_pd", "sd_pd", "mean_c", "sd_c", "mw_p"]
full, first = judge(lambda r: abs(r.mean_pd - 0.130) <= 0.013 and abs(r.mean_c - 0.060) <= 0.006 and r.mw_p < 0.001, cols)
print("\ntest alone (Mann-Whitney p < 0.001):")
test_only, _ = judge(lambda r: r.mw_p < 0.001, cols)
print("\nPD mean within tolerance:", int((abs(T0_.mean_pd - 0.130) <= 0.013).sum()),
      "; control mean within tolerance:", int((abs(T0_.mean_c - 0.060) <= 0.006).sum()), "of", len(T0_))
print("by target reading (O4), means over the other readings:")
print(T0_.groupby("O4")[["mean_pd", "mean_c", "mw_p"]].agg(["min", "max"]).to_string(float_format=lambda v: f"{v:.3g}"))
print(f"\nvariant, deposited nqScore: PD {dm['mean_pd']:.3f} (SD {dm['sd_pd']:.3f}), controls {dm['mean_c']:.3f} "
      f"(SD {dm['sd_c']:.3f}), Mann-Whitney p = {dm['mw_p']:.1e}")
""", ["claim:table1-nqi-means"])

md("RESULT_table1-nqi-means")

md(r"""
### fig3-nqi-auc

> nQi separates PD from controls on the combined dataset with an AUC of 0.81 (95% CI 0.72 to 0.88),
> the best of the three motor measures.
""")

code(r"""
full, first = judge(lambda r: abs(r.auc - 0.81) <= 0.08, ["auc"])
def ci_for(row, claim):
    w = WIN[(0, row.O1, row.O2, row.O6, row.O3 == "std", row.O4)]
    v = nq.subject_scores(w, row.O5).reindex(GT.index)
    return auc_ci_all(v[GT].to_numpy(), v[~GT].to_numpy(), claim)
a, dl, bs = ci_for(first, "fig3-nqi-auc")
print(f"CI of that combination: DeLong {dl[0]:.3f} to {dl[1]:.3f}; bootstrap {bs[0]:.3f} to {bs[1]:.3f} (paper 0.72 to 0.88)")
print(f"AUC over all combinations {T0_.auc.min():.3f} to {T0_.auc.max():.3f}; under the five seeds "
      f"{min(T[o].auc.min() for o in OFFSETS):.3f} to {max(T[o].auc.max() for o in OFFSETS):.3f}")
print(f"best of the three measures: nQi above single key tapping ({DEP.loc['sTap', 'auc']:.3f}) in "
      f"{int((T0_.auc > DEP.loc['sTap', 'auc']).sum())} and above alternating finger tapping ({DEP.loc['afTap', 'auc']:.3f}) "
      f"in {int((T0_.auc > DEP.loc['afTap', 'auc']).sum())} of {len(T0_)} combinations")
_, dl, bs = auc_ci_all(NQD[GT].to_numpy(), NQD[~GT].to_numpy(), "fig3-nqi-auc")
print(f"variant, deposited nqScore: AUC {dm['auc']:.3f}, DeLong {dl[0]:.3f} to {dl[1]:.3f}, bootstrap {bs[0]:.3f} to {bs[1]:.3f}")
""", ["claim:fig3-nqi-auc"])

md("RESULT_fig3-nqi-auc")

md(r"""
### table4-early-pd-auc

> Trained on the De-novo dataset and tested on the Early-PD dataset, nQi separates early PD from
> controls with an AUC of 0.92.
""")

code(r"""
full, first = judge(lambda r: r.auc_early >= 0.92 - 0.092, ["auc_early"])
print(f"AUC over all combinations {T0_.auc_early.min():.3f} to {T0_.auc_early.max():.3f}")
print("by reading, median AUC:")
for k in KEY:
    print(" ", k, T0_.groupby(k)["auc_early"].median().round(3).to_dict())
print(f"variant, deposited nqScore: {dm['auc_early']:.3f}")
""", ["claim:table4-early-pd-auc"])

md("RESULT_table4-early-pd-auc")

md(r"""
### table4-denovo-auc

> Trained on the Early-PD dataset and tested on the De-novo dataset, nQi separates de-novo PD from
> controls with an AUC of 0.77.
""")

code(r"""
full, first = judge(lambda r: abs(r.auc_denovo - 0.77) <= 0.077, ["auc_denovo"])
print(f"AUC over all combinations {T0_.auc_denovo.min():.3f} to {T0_.auc_denovo.max():.3f}")
print(f"variant, deposited nqScore: {dm['auc_denovo']:.3f}")
""", ["claim:table4-denovo-auc"])

md("RESULT_table4-denovo-auc")

md(r"""
### window-level-auc

> Taking each 90 s window independently, nQi separates PD from controls on the combined dataset
> with an AUC of 0.79 (95% CI 0.76 to 0.82).

O5 does not bear on window scores; the 144 combinations of O1 to O4 and O6 are judged.
""")

code(r"""
full, first = judge(lambda r: abs(r.auc_window - 0.79) <= 0.03, ["auc_window", "n_windows"], rows=lambda t: t.O5 == "pooled")
w = WIN[(0, first.O1, first.O2, first.O6, first.O3 == "std", first.O4)]
wl = GT.reindex(w.pID).to_numpy()
a, dl, bs = auc_ci_all(w.score.to_numpy()[wl], w.score.to_numpy()[~wl], "window-level-auc")
print(f"that combination: {wl.sum()} PD windows, {(~wl).sum()} control windows; DeLong {dl[0]:.3f} to {dl[1]:.3f}, "
      f"bootstrap {bs[0]:.3f} to {bs[1]:.3f} (paper 0.76 to 0.82); the windows of one subject are not independent")
tp = T0_[T0_.O5 == "pooled"]
print(f"window AUC over the combinations {tp.auc_window.min():.3f} to {tp.auc_window.max():.3f}")
""", ["claim:window-level-auc"])

md("RESULT_window-level-auc")
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/nb/cells.py <<'PYEOF'
md(r"""
### Table 2 cut-offs (table2-equal-cost-cutoff, table2-fn-cost-double-cutoff, table2-fp-cost-double-cutoff)

The cut-off maximizes the generalized Youden index J = sensitivity + r x specificity - 1 with r
the cost of a false positive over that of a false negative (reading a), or r times the sample's
control-to-PD ratio 43/42 (reading b). A score above the cut-off is called PD.
""")

TABLE2 = [("table2-equal-cost-cutoff", "1/1", (0.078, 0.71, 0.84, 0.78), (30, 12, 36, 7)),
          ("table2-fn-cost-double-cutoff", "2/1", (0.075, 0.74, 0.79, 0.76), (31, 11, 34, 9)),
          ("table2-fp-cost-double-cutoff", "1/2", (0.105, 0.55, 0.95, 0.75), (23, 19, 41, 2))]
for cid, k, exp, counts in TABLE2:
    md(f"#### {cid}\n\nCost FN/FP {k}: expected cut-off {exp[0]}, sensitivity {exp[1]}, specificity {exp[2]}, "
       f"accuracy {exp[3]} (TP, FN, TN, FP = {counts}); tolerance 10% of each.")
    code(f"""
k, exp = {k!r}, {exp!r}
def meets(r, rd):
    vals = [r[f"y{{k}}{{rd}}_{{q}}"] for q in ["cutoff", "sens", "spec", "acc"]]
    return all(abs(v - e) <= 0.1 * e for v, e in zip(vals, exp))
cols = [f"y{{k}}{{rd}}_{{q}}" for rd in "ab" for q in ["cutoff", "sens", "spec", "acc", "TP", "FN", "TN", "FP"]]
full, first = judge(lambda r: meets(r, "a") or meets(r, "b"), cols)
for rd in "ab":
    m = T0_.apply(lambda r: meets(r, rd), axis=1)
    print(f"reading ({{rd}}): {{int(m.sum())}} combinations; cut-off over all combinations "
          f"{{T0_[f'y{{k}}{{rd}}_cutoff'].min():.3f}} to {{T0_[f'y{{k}}{{rd}}_cutoff'].max():.3f}}")
r108 = T0_[(T0_.O4 == "max108")]
print("readings O4 = max108 only:", int(r108.apply(lambda r: meets(r, "a") or meets(r, "b"), axis=1).sum()), "of", len(r108))
print("sensitivity, specificity and accuracy alone within tolerance (any cut-off):",
      int(T0_.apply(lambda r: any(all(abs(r[f"y{{k}}{{rd}}_{{q}}"] - e) <= 0.1 * e for q, e in zip(["sens", "spec", "acc"], exp[1:])) for rd in "ab"), axis=1).sum()))
for rd, prev in [("a", False), ("b", True)]:
    y = nq.youden_cutoff(NQD[GT].to_numpy(), NQD[~GT].to_numpy(), *COSTS[k], prev)
    print(f"variant, deposited nqScore, reading ({{rd}}):", {{q: round(float(y[q]), 4) for q in ["cutoff", "sens", "spec", "acc", "TP", "FN", "TN", "FP"]}})
""", [f"claim:{cid}"])
    md(f"RESULT_{cid}")

md(r"""
### fig3-nqi-vs-skt-delong

> The nQi ROC curve has a higher AUC than that of single key tapping (DeLong's test, p < 0.001).
""")

code(r"""
full, first = judge(lambda r: r.p_vs_skt < 0.001 and r.z_vs_skt > 0, ["auc", "z_vs_skt", "p_vs_skt"])
print("\np < 0.05 with nQi higher (partial):")
part, _ = judge(lambda r: r.p_vs_skt < 0.05 and r.z_vs_skt > 0, ["auc", "z_vs_skt", "p_vs_skt"])
print(f"p over all combinations {T0_.p_vs_skt.min():.2e} to {T0_.p_vs_skt.max():.2e}")
print(f"variant, deposited nqScore: z = {dm['z_vs_skt']:.2f}, p = {dm['p_vs_skt']:.2e}")
""", ["claim:fig3-nqi-vs-skt-delong"])

md("RESULT_fig3-nqi-vs-skt-delong")

md(r"""
### fig3-nqi-vs-aft-delong

> The nQi ROC curve has a higher AUC than that of alternating finger tapping (DeLong's test for
> correlated ROC curves, p < 0.001).

Depends on fig3-aft-auc. Run on the 76 subjects with both scores.
""")

code(r"""
full, first = judge(lambda r: r.p_vs_aft < 0.001 and r.z_vs_aft > 0, ["auc", "z_vs_aft", "p_vs_aft"])
print("\np < 0.05 with nQi higher:")
part, _ = judge(lambda r: r.p_vs_aft < 0.05 and r.z_vs_aft > 0, ["auc", "z_vs_aft", "p_vs_aft"])
print(f"p over all combinations {T0_.p_vs_aft.min():.3f} to {T0_.p_vs_aft.max():.3f}; z {T0_.z_vs_aft.min():.2f} to {T0_.z_vs_aft.max():.2f}")
print(f"variant, deposited nqScore: z = {dm['z_vs_aft']:.2f}, p = {dm['p_vs_aft']:.3f}")
""", ["claim:fig3-nqi-vs-aft-delong"])

md("RESULT_fig3-nqi-vs-aft-delong")

md(r"""
## Typing tests

### typing-duration

> Subjects typed for an average of 14 minutes (SD 2.9).

Duration of a test is the time from its first to its last logged key press (rows kept by the
loader's sanity check).
""")

code(r"""
dur = FS.set_index("file")["minutes"]
per_test = dur.reindex([f for fs in subj.files for f in fs])
per_subject = pd.Series([dur[fs].mean() for fs in subj.files])
print(f"(a) per typing test: mean {per_test.mean():.2f} min (SD {per_test.std(ddof=1):.2f}, n {len(per_test)}); "
      f"(b) per subject: mean {per_subject.mean():.2f} min (SD {per_subject.std(ddof=1):.2f}, n {len(per_subject)}); expected 14 +/- 1.4")
raw_dur = pd.Series({f: (df.press[df.press > 0].max() - df.press[df.press > 0].min()) / 60 for f, df in typing.items()})
print(f"variant, all rows with a press time: per test mean {raw_dur.mean():.2f} min")
print("criterion met:", abs(per_test.mean() - 14) <= 1.4 or abs(per_subject.mean() - 14) <= 1.4)
""", ["claim:typing-duration"])

md("RESULT_typing-duration")

md(r"""
### Table 3 (table3-combined-matched, table3-denovo-matched, table3-early-pd-matched)

Sex, age, years of education and disease duration are not in the dataset (finding cell
above), so only the typing speed part of these claims can be computed. It is computed under the
claims file's readings (a) all key presses and (b) kept keys over the time from first to last
press, Early-PD averaged over the two tests, and the deposited `typingSpeed` is shown as a variant.
""")

T3 = [("table3-combined-matched", None, (97.91, 9.79), (112.3, 11.2)),
      ("table3-denovo-matched", "denovo", (97.2, 9.7), (110.3, 11.0)),
      ("table3-early-pd-matched", "early", (98.9, 9.9), (117.0, 11.7))]
for cid, coh, epd, ec in T3:
    code(f"""
coh, epd, ec = {coh!r}, {epd!r}, {ec!r}
m = np.ones(len(subj), bool) if coh is None else (subj.cohort == coh).to_numpy()
for col in ["speed_a", "speed_b", "typingSpeed"]:
    a, b = subj.loc[m & pdm, col], subj.loc[m & ~pdm, col]
    ok = abs(a.mean() - epd[0]) <= epd[1] and abs(b.mean() - ec[0]) <= ec[1]
    print(f"{{col:12s}} PD {{a.mean():7.2f}} (SD {{a.std(ddof=1):.1f}}, n {{len(a)}}), controls {{b.mean():7.2f}} (SD {{b.std(ddof=1):.1f}}, n {{len(b)}}); "
          f"expected {{epd[0]}} and {{ec[0]}}; within tolerance {{ok}}; Mann-Whitney p = {{mw(a, b):.2f}}")
print("sex, age, years of education, disease duration: not in the dataset")
""", [f"claim:{cid}"])
    md(f"RESULT_{cid}")

md(r"""
## Claims that need sex, age and years of education

fig2a-nqi-pd-vs-controls, fig2b-denovo-vs-controls, fig2b-early-pd-vs-controls and
table1-nqi-covariates-not-significant rest on logistic regressions with sex, age and years of
education as covariates, which the dataset does not hold. As a variant that is not the claims'
test, the regression of group on nQi and typing speed (the one covariate the dataset holds) is
run under the first listed combination of readings and on the deposited nqScore, with the medians.
""")

code(r"""
def nqi_of(row):
    w = WIN[(0, row.O1, row.O2, row.O6, row.O3 == "std", row.O4)]
    return nq.subject_scores(w, row.O5).reindex(subj.pID).to_numpy()
first_row = T0_.iloc[0]
for label, v in [("recomputed, first listed combination", nqi_of(first_row)), ("deposited nqScore", subj.nqScore.to_numpy())]:
    v = v / v.std()  # coefficients per SD of nQi
    print(label)
    for name, m in [("all PD vs all controls", np.ones(len(subj), bool)),
                    ("de-novo PD vs all controls", ~pdm | ~early), ("de-novo PD vs De-novo controls", ~early),
                    ("early PD vs all controls", ~pdm | early), ("early PD vs Early-PD controls", early)]:
        b, p = logit_p(pdm[m], [v[m], subj.typingSpeed.to_numpy()[m]])
        print(f"  {name:32s} n {m.sum():2d}: nQi coefficient {b:.2f} per SD, Wald p = {p:.2e}; "
              f"median PD {np.median(v[m & pdm]):.3f} vs controls {np.median(v[m & ~pdm]):.3f} (in SD units)")
med_ok = {k: int((T0_.median_pd > T0_.median_c).sum()) for k in ["all"]}
print("combinations with the PD median above the control median:", med_ok["all"], "of", len(T0_))
""", ["claim:fig2a-nqi-pd-vs-controls"])
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/nb/cells.py <<'PYEOF'
code(r"""
print(f"notebook run time {(time.time() - T0) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB")
""")

md(r"""
## Summary

SUMMARY_PLACEHOLDER
""")
PYEOF
cd $TMPDIR/nb && ../ev/bin/python build.py cells.py entries/giancardo-2016/reproduce_giancardo_2016.ipynb && cd entries/giancardo-2016 && date -u && time $TMPDIR/ev/bin/python -c "
import nbformat, nbclient
nb=nbformat.read('reproduce_giancardo_2016.ipynb',4)
c=nbclient.NotebookClient(nb,timeout=3600,kernel_name='python3',resources={'metadata':{'path':'.'}})
try:
    c.execute()
finally:
    nbformat.write(nb, '$TMPDIR/nb/executed.ipynb')
" 2>&1 | tail -20
```

```
Mon Nov 30 18:47:18 UTC 2026
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.

real	12m21.371s
user	47m34.891s
sys	0m7.223s
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && ../ev/bin/python -c "
import nbformat
nb=nbformat.read('executed.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    if i<3: continue
    print('=== cell',i,c.metadata.get('tags'))
    for o in c.outputs:
        t=o.get('text') or (o.get('data',{}).get('text/plain')) or ''.join(o.get('traceback',[]))[-3000:]
        print(t[:6000])
" > out.txt; wc -l out.txt; head -c 20000 out.txt
```

```
327 out.txt
=== cell 3 ['sanity']
columns of the ground-truth tables: ['pID', 'gt', 'updrs108', 'afTap', 'sTap', 'nqScore', 'typingSpeed', 'cohort', 'files', 'pd']
cohort  pd   
denovo  False    30
        True     24
early   False    13
        True     18
typing files per subject: {('denovo', 1): 54.0, ('denovo', 2): nan, ('early', 1): nan, ('early', 2): 31.0}
pID in file name equals the table's pID: True
repetition codes: {'001': 85, '003': 31}  test codes: {'014': 116}
Early-PD days between the two typing tests: 5.0 to 50.0 (Methods: 7 to 30 days); 3 under 7, 5 over 30
all files listed in the tables are in the zip: True ; files in the zip not in a table: 0
updrs108     range    0.000 to   39.500; missing by cohort/PD: {('denovo', False): 0, ('denovo', True): 0, ('early', False): 0, ('early', True): 0}
afTap        range   49.500 to  213.000; missing by cohort/PD: {('denovo', False): 0, ('denovo', True): 0, ('early', False): 4, ('early', True): 5}
sTap         range   98.000 to  213.000; missing by cohort/PD: {('denovo', False): 0, ('denovo', True): 0, ('early', False): 0, ('early', True): 0}
nqScore      range   -0.011 to    0.417; missing by cohort/PD: {('denovo', False): 0, ('denovo', True): 0, ('early', False): 0, ('early', True): 0}
typingSpeed  range   21.778 to  257.167; missing by cohort/PD: {('denovo', False): 0, ('denovo', True): 0, ('early', False): 0, ('early', True): 0}
Early-PD UPDRS-III values are multiples of 0.25 (averages of 2 raters x 2 visits): True ; De-novo values are integers: True

[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && sed -n '/claim:table2-fp-cost/,$p' out.txt | tail -60
```

```
{'auc': 0.7769, 'z_vs_skt': 2.1746, 'p_vs_skt': 0.0297}
combinations meeting it under each seed: {582520684: 252, 582521684: 252, 582522684: 255, 582523684: 255, 582524684: 258}
p over all combinations 8.88e-03 to 9.86e-02
variant, deposited nqScore: z = 2.75, p = 5.92e-03

=== cell 64 ['claim:fig3-nqi-vs-aft-delong']
0 of 288 combinations meet the criterion
first listed combination (none meets it): {'O1': 'mean', 'O2': 'all', 'O3': 'raw', 'O4': 'max108', 'O5': 'pooled', 'O6': 'kept'}
   {'auc': 0.7769, 'z_vs_aft': -0.9771, 'p_vs_aft': 0.3285}
combinations meeting it under each seed: {582520684: 0, 582521684: 0, 582522684: 0, 582523684: 0, 582524684: 0}

p < 0.05 with nQi higher:
0 of 288 combinations meet the criterion
first listed combination (none meets it): {'O1': 'mean', 'O2': 'all', 'O3': 'raw', 'O4': 'max108', 'O5': 'pooled', 'O6': 'kept'}
   {'auc': 0.7769, 'z_vs_aft': -0.9771, 'p_vs_aft': 0.3285}
combinations meeting it under each seed: {582520684: 0, 582521684: 0, 582522684: 0, 582523684: 0, 582524684: 0}
p over all combinations 0.176 to 0.472; z -1.35 to -0.72
variant, deposited nqScore: z = -0.66, p = 0.509

=== cell 67 ['claim:typing-duration']
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'EOF'
s=open('cells.py').read()
old='''    print("   ", {c: round(float(first[c]), 4) for c in cols})
    print("combinations meeting it under each seed:", {SEED + off: int(res[off].sum()) for off in OFFSETS})'''
new='''    print("   ", {c: float(f"{first[c]:.4g}") for c in cols})
    print("combinations meeting it under each seed:", {SEED + off: int(res[off].sum()) for off in OFFSETS})
    same = {off: sel[off][(sel[off][KEY] == first[KEY]).all(axis=1)].iloc[0] for off in OFFSETS}
    print("that combination under each seed:", {SEED + off: [float(f"{same[off][c]:.4g}") for c in cols] for off in OFFSETS})'''
assert old in s; s=s.replace(old,new)
# visit gap finding cell
old='''code(r"""
# Rows whose press time is missing'''
new='''code(r"""
# Early-PD: days between the two typing tests, from the Unix time in the file names (Methods: 7 to 30 days between visits).
g = gap.sort_values()
print(g[(g < 7) | (g > 30)].round(1).to_string())
print(f"{int(((g < 7) | (g > 30)).sum())} of {len(g)} Early-PD subjects outside 7 to 30 days")
""", ["finding-visit-interval"])

code(r"""
# Rows whose press time is missing'''
assert old in s; s=s.replace(old,new)
# AFT variant
old='''print("AUC within tolerance:", abs(a - 0.75) <= 0.095,'''
new='''xi = np.where(ok, x, np.nanmean(x))
print(f"variant, all 85 with the 9 missing set to the mean of the others: AUC {nq.roc_auc(-xi[pdm], -xi[~pdm]):.3f}")
for c in ["early", "denovo"]:
    m = (subj.cohort == c).to_numpy() & ok
    print(f"  {c}: AUC {nq.roc_auc(-x[m & pdm], -x[m & ~pdm]):.3f} ({(m & pdm).sum()} PD, {(m & ~pdm).sum()} controls)")
print("AUC within tolerance:", abs(a - 0.75) <= 0.095,'''
assert old in s; s=s.replace(old,new)
# loader-filter variant before table1-nqi-means
old='''md(r"""
### table1-nqi-means'''
new='''code(r"""
# Variant: the deposited loader's key filter (drops mouse, Shift/Alt/Control and BackSpace only) in place of the
# Methods' kept keys, under the first listed combination and the seed of fig3-nqi-auc.
cl_loader = {f: nq.clean(df, "loader") for f, df in typing.items()}
w = nq.score_combo(subj, cl_loader, "mean", "all", "kept", False, "max108", SEED)
mv = metrics(nq.subject_scores(w, "pooled"), w)
print("loader filter:", {k: float(f"{mv[k]:.4g}") for k in ["mean_pd", "mean_c", "mw_p", "auc", "auc_early", "auc_denovo", "auc_window", "rho_deposited", "n_windows"]})
r0 = T0_.iloc[0]
print("kept keys:    ", {k: float(f"{r0[k]:.4g}") for k in ["mean_pd", "mean_c", "mw_p", "auc", "auc_early", "auc_denovo", "auc_window", "rho_deposited", "n_windows"]})
""")

md(r"""
### table1-nqi-means'''
assert old in s; s=s.replace(old,new)
open('cells.py','w').write(s)
EOF
date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
AssertionError
Mon Nov 30 19:00:35 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && grep -n 'round(float(first' cells.py; grep -n 'combinations meeting it under each seed' cells.py
```

```
414:    print("  ", {c: round(float(first[c]), 4) for c in cols})
415:    print("combinations meeting it under each seed:", {SEED + off: int(res[off].sum()) for off in OFFSETS})
Shell cwd was reset to
```

**Agent**

Whitespace mismatch (two spaces); fixing the patch.

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'EOF'
s=open('cells.py').read()
old='''    print("  ", {c: round(float(first[c]), 4) for c in cols})
    print("combinations meeting it under each seed:", {SEED + off: int(res[off].sum()) for off in OFFSETS})'''
new='''    print("  ", {c: float(f"{first[c]:.4g}") for c in cols})
    print("combinations meeting it under each seed:", {SEED + off: int(res[off].sum()) for off in OFFSETS})
    same = {off: sel[off][(sel[off][KEY] == first[KEY]).all(axis=1)].iloc[0] for off in OFFSETS}
    print("that combination under each seed:", {SEED + off: [float(f"{same[off][c]:.4g}") for c in cols] for off in OFFSETS})'''
assert old in s; s=s.replace(old,new)
old='''code(r"""
# Rows whose press time is missing'''
new='''code(r"""
# Early-PD: days between the two typing tests, from the Unix time in the file names (Methods: 7 to 30 days between visits).
g = gap.sort_values()
print(g[(g < 7) | (g > 30)].round(1).to_string())
print(f"{int(((g < 7) | (g > 30)).sum())} of {len(g)} Early-PD subjects outside 7 to 30 days")
""", ["finding-visit-interval"])

code(r"""
# Rows whose press time is missing'''
assert old in s; s=s.replace(old,new)
old='''print("AUC within tolerance:", abs(a - 0.75) <= 0.095,'''
new='''xi = np.where(ok, x, np.nanmean(x))
print(f"variant, all 85 with the 9 missing set to the mean of the others: AUC {nq.roc_auc(-xi[pdm], -xi[~pdm]):.3f}")
for c in ["early", "denovo"]:
    m = (subj.cohort == c).to_numpy() & ok
    print(f"  {c}: AUC {nq.roc_auc(-x[m & pdm], -x[m & ~pdm]):.3f} ({(m & pdm).sum()} PD, {(m & ~pdm).sum()} controls)")
print("AUC within tolerance:", abs(a - 0.75) <= 0.095,'''
assert old in s; s=s.replace(old,new)
old='''md(r"""
### table1-nqi-means'''
new='''code(r"""
# Variant: the deposited loader's key filter (drops mouse, Shift/Alt/Control and BackSpace only) in place of the
# Methods' kept keys, under the first listed combination and the seed of fig3-nqi-auc.
cl_loader = {f: nq.clean(df, "loader") for f, df in typing.items()}
w = nq.score_combo(subj, cl_loader, "mean", "all", "kept", False, "max108", SEED)
mv = metrics(nq.subject_scores(w, "pooled"), w)
show = ["mean_pd", "mean_c", "mw_p", "auc", "auc_early", "auc_denovo", "auc_window", "rho_deposited", "n_windows"]
print("loader filter:", {k: float(f"{mv[k]:.4g}") for k in show})
print("kept keys:    ", {k: float(f"{T0_.iloc[0][k]:.4g}") for k in show})
""")

md(r"""
### table1-nqi-means'''
assert old in s; s=s.replace(old,new)
open('cells.py','w').write(s)
EOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && cat > results.py <<'PYEOF'
R = {}
R["table1-updrs-means"] = "**Result: reproduced.** Mean UPDRS-III is 20.61 in PD and 1.924 in controls, both within tolerance, Mann-Whitney p = 1.9e-15, and the lowest PD score (7.0) is above the highest control score (6.0), so the AUC is 1."
R["table1-aft-means"] = "**Result: reproduced.** On the 37 PD and 39 controls with the test, alternating finger tapping averages 95.37 in PD (as Table 1) and 128.99 in controls (Table 1: 128.37), both within tolerance, Mann-Whitney p = 6.2e-07. The control SD is 27.85 where Table 1 prints 28.85."
R["table1-skt-means"] = "**Result: reproduced.** Single key tapping averages 162.88 in PD and 170.85 in controls, as Table 1, and the Mann-Whitney test does not find the difference (p = 0.085; medians 163.38 and 172.50, a difference of -9.12)."
R["fig3-skt-auc"] = "**Result: reproduced.** The AUC of single key tapping is 0.609 (DeLong 95% CI 0.486 to 0.732, bootstrap 0.475 to 0.728), within 0.10 of 0.61. The adjusted p-value cannot be computed, as the dataset holds no sex, age or education; unadjusted, the logistic regression gives p = 0.083, nearer the Results' 0.35 than Table 1's 0.035, and with typing speed as the only covariate p = 0.136."
R["fig3-aft-auc"] = "**Result: blocked (data missing).** The AUC of alternating finger tapping on the 76 subjects with the test is 0.833 (DeLong 0.743 to 0.923), within the tolerance of 0.75 though at its upper end, but the claim's logistic regression adjusts for sex, age and years of education, which the dataset does not hold, so the criterion cannot be decided. Unadjusted, p = 2.9e-05."
R["fig3-aft-vs-skt-delong"] = "**Result: blocked, as it depends on fig3-aft-auc.** Run all the same on the 76 subjects with both tests, alternating finger tapping has the higher AUC (0.833 against 0.605), DeLong p = 0.0020, against the paper's 0.008."
R["table1-nqi-means"] = "**Result: partially reproduced.** In all 288 combinations of readings nQi is higher in PD and the Mann-Whitney test gives p < 0.001, but no combination puts both means in tolerance: the PD mean is within tolerance in 72 (all with the target divided by 108), the control mean in none. Under the first listed combination the means are 0.121 and 0.082 (paper 0.130 and 0.060). The deposited nqScore gives 0.130 and 0.060, as Table 1."
R["fig3-nqi-auc"] = "**Result: reproduced.** The AUC of recomputed nQi is 0.777 under the first listed combination (DeLong 0.678 to 0.875) and 0.735 to 0.802 over all 288 combinations, all within 0.08 of 0.81. The statement's \"best of the three measures\" holds against single key tapping (0.609) but not against alternating finger tapping, whose AUC on the subjects with the test is 0.833. The deposited nqScore gives 0.807."
R["table4-early-pd-auc"] = "**Result: reproduced.** Trained on De-novo, the Early-PD AUC is at least 0.828 in 198 of 288 combinations (0.756 to 0.915 over all); the first listed combination that meets it (target divided by 132) gives 0.838, and the first listed combination 0.816, below the tolerance. Standardized features give higher values (median 0.872 against 0.823 raw). The deposited nqScore gives 0.919."
R["table4-denovo-auc"] = "**Result: reproduced.** Trained on Early-PD, the De-novo AUC is 0.728 to 0.771 over all combinations, all within 0.077 of 0.77; 0.767 under the first listed combination. The deposited nqScore gives 0.769."
R["window-level-auc"] = "**Result: reproduced.** Over the 1083 windows, the window AUC is 0.783 under the first listed combination (DeLong 0.756 to 0.810), and within 0.03 of 0.79 in 132 of 144 combinations (0.743 to 0.795 over all)."
R["table2-equal-cost-cutoff"] = "**Result: reproduced.** All four values are within tolerance in 64 of 288 combinations; the first listed one that meets it (target divided by 132, O6 all keys) gives a cut-off of 0.0741 with sensitivity 0.738, specificity 0.791 and accuracy 0.765 (31, 11, 34, 9). The first listed combination does not meet it. The deposited nqScore gives Table 2's row exactly (0.078; 30, 12, 36, 7)."
R["table2-fn-cost-double-cutoff"] = "**Result: reproduced.** All four values are within tolerance in 29 of 288 combinations; the first listed one that meets it gives a cut-off of 0.0711 with sensitivity 0.810, specificity 0.721 and accuracy 0.765. The deposited nqScore gives Table 2's row exactly (0.075; 31, 11, 34, 9)."
R["table2-fp-cost-double-cutoff"] = "**Result: reproduced.** All four values are within tolerance in 48 of 288 combinations, the first listed combination among them: cut-off 0.1057, sensitivity 0.524, specificity 0.860, accuracy 0.694 (22, 20, 37, 6). The deposited nqScore gives Table 2's row exactly (0.105; 23, 19, 41, 2)."
R["fig3-nqi-vs-skt-delong"] = "**Result: partially reproduced.** nQi has the higher AUC in every combination, but DeLong's p is 0.0089 to 0.099, never below 0.001; it is below 0.05 in 252 of 288 combinations (0.030 under the first listed one). The deposited nqScore gives p = 0.0059."
R["fig3-nqi-vs-aft-delong"] = "**Result: blocked, as it depends on fig3-aft-auc.** Run all the same on the 76 subjects with both scores, nQi has the lower AUC in every combination (z -1.35 to -0.72, p 0.18 to 0.47), and so does the deposited nqScore (z = -0.66, p = 0.51): the data do not show nQi above alternating finger tapping."
R["typing-duration"] = "**Result: reproduced.** A typing test lasts on average 14.10 min (SD 2.91, 116 tests), 14.33 min per subject, as the paper's 14 (SD 2.9)."
for k in ["table3-combined-matched", "table3-denovo-matched", "table3-early-pd-matched"]:
    R[k] = "**Result: blocked (data missing).** The dataset holds no sex, age, years of education or disease duration. The typing speed part holds: under both readings and in the deposited column the group means are within tolerance and the Mann-Whitney tests find no difference (values above)."
PYEOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && cat >> results.py <<'PYEOF'
R["fig2a"] = "**Result: blocked (data missing)**, for fig2a-nqi-pd-vs-controls, fig2b-denovo-vs-controls, fig2b-early-pd-vs-controls and table1-nqi-covariates-not-significant. The claims' regressions need sex, age and years of education. In the variant with typing speed as the only covariate, nQi is significant in every comparison shown, for recomputed nQi (p = 3.6e-04 for all PD against all controls) and the deposited nqScore (p = 6.5e-04), and the PD median is above the control median in all 288 combinations; this is not the claims' test."

HEADER = r"""
Tests the claims of Giancardo, Sanchez-Ferro, Arroyo-Gallego et al. (2016), "Computer keyboard
interaction as an indicator of early Parkinson's disease", Sci. Rep. 6, 34468
(doi:10.1038/srep34468), as written in `claims/giancardo-2016.yaml`, on the neuroQWERTY MIT-CSXPD
dataset, PhysioNet `nqmitcsxpd`, version 1.0.0 (DOI 10.13026/c2859q).

Version. 1.0.0 is the only published version of the project, published on 2016-12-20; the paper
names no version. The SHA-256 of every file read is printed by the first code cell, checked against
the version's `SHA256SUMS.txt`. The keystroke files are read from `neuroQWERTY.zip`, whose members
have the SHA-256 that `SHA256SUMS.txt` lists for the files at the same paths.

Text. The claims file was written from the version of record as served by Europe PMC
(PMC5050498), without the Supplementary Information. Method details the claims file does not give
are taken from the paper's Methods and from `nqDataLoader.py`, the loader the authors deposited with
the dataset (cited in `nqwerty.py`). The paper links no analysis code.

| Claim | Tested | Outcome |
|---|---|---|
| fig2a-nqi-pd-vs-controls | blocked | data missing (sex, age, education) |
| table1-nqi-means | tested | partially reproduced |
| table1-nqi-covariates-not-significant | blocked | data missing |
| fig2b-denovo-vs-controls | blocked | data missing |
| fig2b-early-pd-vs-controls | blocked | data missing |
| fig3-nqi-auc | tested | reproduced |
| table4-early-pd-auc | tested | reproduced |
| table4-denovo-auc | tested | reproduced |
| window-level-auc | tested | reproduced |
| fig3-aft-auc | run, blocked | data missing (adjusted p) |
| fig3-skt-auc | tested | reproduced |
| fig3-nqi-vs-aft-delong | run, blocked | depends on fig3-aft-auc |
| fig3-nqi-vs-skt-delong | tested | partially reproduced |
| fig3-aft-vs-skt-delong | run, blocked | depends on fig3-aft-auc |
| table1-aft-means | tested | reproduced |
| table1-skt-means | tested | reproduced |
| table1-updrs-means | tested | reproduced |
| table2-equal-cost-cutoff | tested | reproduced |
| table2-fn-cost-double-cutoff | tested | reproduced |
| table2-fp-cost-double-cutoff | tested | reproduced |
| table3-combined-matched | typing speed only, blocked | data missing |
| table3-denovo-matched | typing speed only, blocked | data missing |
| table3-early-pd-matched | typing speed only, blocked | data missing |
| typing-duration | tested | reproduced |
"""

SUMMARY = r"""
| Claim | Outcome |
|---|---|
| fig2a-nqi-pd-vs-controls | blocked: data missing |
| table1-nqi-means | partially reproduced |
| table1-nqi-covariates-not-significant | blocked: data missing |
| fig2b-denovo-vs-controls | blocked: data missing |
| fig2b-early-pd-vs-controls | blocked: data missing |
| fig3-nqi-auc | reproduced |
| table4-early-pd-auc | reproduced |
| table4-denovo-auc | reproduced |
| window-level-auc | reproduced |
| fig3-aft-auc | blocked: data missing |
| fig3-skt-auc | reproduced |
| fig3-nqi-vs-aft-delong | blocked: data missing (depends on fig3-aft-auc) |
| fig3-nqi-vs-skt-delong | partially reproduced |
| fig3-aft-vs-skt-delong | blocked: data missing (depends on fig3-aft-auc) |
| table1-aft-means | reproduced |
| table1-skt-means | reproduced |
| table1-updrs-means | reproduced |
| table2-equal-cost-cutoff | reproduced |
| table2-fn-cost-double-cutoff | reproduced |
| table2-fp-cost-double-cutoff | reproduced |
| table3-combined-matched | blocked: data missing |
| table3-denovo-matched | blocked: data missing |
| table3-early-pd-matched | blocked: data missing |
| typing-duration | reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

How the analysis differs from the paper's. nQi is recomputed from the keystrokes under every
combination of the claims file's readings of the details the paper leaves open (288), with
scikit-learn's LibSVM epsilon-SVR. The recomputed nQi ranks subjects much as the deposited
nqScore does (Spearman 0.68 to 0.85) but is not the same score: its AUCs are near the paper's,
and its control mean is higher (0.067 to 0.082 where the paper and the deposited score give
0.060 with the target divided by 108 or 132). The deposited nqScore reproduces the paper's Table 1,
Table 2 and Table 4 values. Keystroke cleaning follows the deposited loader; the kept keys follow
the Methods. The adjusted logistic regressions are not run, as the dataset holds no sex, age or
education.

What was found about the dataset. The tables hold no sex, age, years of education or disease
duration, which the paper's Table 3 and its adjusted tests use. 819 keystroke rows in 78 of 116
files have no press time (the press column holds minus the file's start time). The keystroke
files have no header, and their column order is given only by the loader's code. In 8 of 31
Early-PD subjects the two typing tests are less than 7 or more than 30 days apart by the file
names' times, where the Methods give 7 to 30 days between visits. Checks that passed: subject and
group counts (31 and 54; 18/13 and 24/30), file names match the tables' subjects, every file is
distinct, hold time equals release minus press, the 9 Early-PD subjects without alternating finger
tapping (5 PD, 4 controls), UPDRS-III averaged over raters and visits in Early-PD, and the typing
speed column against the keystrokes (Spearman 0.996).
"""
PYEOF
python3 - <<'EOF'
import os
d=os.environ['TMPDIR']+'/nb/'
s=open(d+'cells.py').read()
exec(open(d+'results.py').read())
s=s.replace('HEADER_PLACEHOLDER', HEADER.strip()).replace('SUMMARY_PLACEHOLDER', SUMMARY.strip())
for k,v in R.items():
    if k=='fig2a': continue
    tok=f'md("RESULT_{k}")'
    if tok in s:
        s=s.replace(tok, 'md(%r)' % v)
    else:
        tok2=f'md(f"RESULT_{{cid}}")'
s=s.replace('md(f"RESULT_{cid}")','md(R[cid])')
s=s.replace('''""", ["claim:fig2a-nqi-pd-vs-controls"])''','''""", ["claim:fig2a-nqi-pd-vs-controls"])\nmd(R["fig2a"])''')
s='exec(open(__import__("os").environ["TMPDIR"]+"/nb/results.py").read())\n'+s
open(d+'cells_final.py','w').write(s)
import re; print(re.findall(r'RESULT_[\w-]+', s))
EOF
```

```
[]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && ../ev/bin/python build.py cells_final.py entries/giancardo-2016/reproduce_giancardo_2016.ipynb && cd  && python3 -c "
import nbformat;nb=nbformat.read('entries/giancardo-2016/reproduce_giancardo_2016.ipynb',4)
print(len(nb.cells)); print([c.metadata.get('tags') for c in nb.cells if c.metadata.get('tags')])
print([c.source[:60] for c in nb.cells if c.source.startswith('**Result')][:3])"
```

```
83
[['sanity'], ['finding-visit-interval'], ['finding-missing-press'], ['finding-no-demographics'], ['finding-undocumented-columns'], ['claim:table1-updrs-means'], ['claim:table1-aft-means'], ['claim:table1-skt-means'], ['claim:fig3-skt-auc'], ['claim:fig3-aft-auc'], ['claim:fig3-aft-vs-skt-delong'], ['claim:table1-nqi-means'], ['claim:fig3-nqi-auc'], ['claim:table4-early-pd-auc'], ['claim:table4-denovo-auc'], ['claim:window-level-auc'], ['claim:table2-equal-cost-cutoff'], ['claim:table2-fn-cost-double-cutoff'], ['claim:table2-fp-cost-double-cutoff'], ['claim:fig3-nqi-vs-skt-delong'], ['claim:fig3-nqi-vs-aft-delong'], ['claim:typing-duration'], ['claim:table3-combined-matched'], ['claim:table3-denovo-matched'], ['claim:table3-early-pd-matched'], ['claim:fig2a-nqi-pd-vs-controls']]
['**Result: reproduced.** Mean UPDRS-III is 20.61 in PD and 1.', '**Result: reproduced.** On the 37 PD and 39 controls with th', '**Result: reproduced.** Single key tapping averages 162.88 i']
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'EOF'
s=open('cells_final.py').read()
old='''g = gap.sort_values()'''
new='''t = {p: [float(f.rsplit("/", 1)[1].split(".")[0]) for f in fs] for p, fs, c in zip(subj.pID, subj.files, subj.cohort) if c == "early"}
g = pd.Series({p: (max(v) - min(v)) / 86400 for p, v in t.items()}, name="days").sort_values()'''
assert old in s; s=s.replace(old,new); open('cells_final.py','w').write(s)
EOF
../ev/bin/python build.py cells_final.py entries/giancardo-2016/reproduce_giancardo_2016.ipynb
cd entries/giancardo-2016
cat > requirements.in <<'EOF'
aiohttp
fsspec
joblib
numpy
pandas
requests
scikit-learn
scipy
statsmodels
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: giancardo-2016
type: reproduction
title: Keyboard hold times as an indicator of early Parkinson's disease (Giancardo et al. 2016)
description: Tests the findings of Giancardo, Sanchez-Ferro, Arroyo-Gallego et al. (2016) on the
  neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd 1.0.0), which holds the keystroke logs of 85
  subjects (42 with Parkinson's disease, 43 controls) in two cohorts, with UPDRS-III, finger tapping
  scores, typing speed and the paper's own nQi score per subject. It recomputes nQi from the hold
  times under every reading of the details the paper leaves open, and compares it and the tapping
  tests with the paper's group means, AUCs and cut-offs. The tests adjusted for sex, age and
  education cannot be run, as the dataset does not hold these.
license: Apache-2.0
notebooks:
- path: reproduce_giancardo_2016.ipynb
  title: Reproducing Giancardo et al. (2016) from PhysioNet nqmitcsxpd 1.0.0
  runtime_minutes: 13
helpers:
- nqwerty.py
related:
- id: physionet:nqmitcsxpd/1.0.0
  relation: uses_data
- id: doi:10.1038/srep34468
  relation: reproduces
EOF
cd ../.. && python3 tools/entry.py lock entries/giancardo-2016 2>&1 | tail -3 && python3 tools/entry.py check entries/giancardo-2016 2>&1 | tail -10; date -u
```

```
wrote giancardo-2016/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Mon Nov 30 19:01:59 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "entries/giancardo-2016/README.md",
 "content": "# Giancardo, Sanchez-Ferro, Arroyo-Gallego et al. (2016) from PhysioNet nqmitcsxpd\n\nTests the findings of [Giancardo et al. (2016)](https://doi.org/10.1038/srep34468) on the\n[neuroQWERTY MIT-CSXPD dataset](https://physionet.org/content/nqmitcsxpd/1.0.0/), version 1.0.0,\nwhich holds the keystroke logs of 85 subjects in the paper's two cohorts (Early-PD, 18 PD and 13\ncontrols, two typing tests each; De-novo, 24 PD and 30 controls, one test each), with each\nsubject's UPDRS-III, finger tapping scores, typing speed and the paper's own nQi score.\n\n| Claim | Outcome |\n|---|---|\n| Group differences and covariates in the adjusted logistic regressions (Fig. 2, Table 1 footnote; four claims) | Blocked: data missing |\n| Mean nQi 0.130 in PD and 0.060 in controls | Partially reproduced |\n| nQi AUC 0.81 on the combined dataset | Reproduced |\n| nQi AUC 0.92 on Early-PD and 0.77 on De-novo (cross-cohort training) | Reproduced |\n| Window-level nQi AUC 0.79 | Reproduced |\n| Alternating finger tapping AUC 0.75 with adjusted p < 0.001 | Blocked: data missing |\n| Single key tapping AUC 0.61 | Reproduced |\n| nQi AUC above alternating finger tapping (DeLong) | Blocked: depends on the claim above |\n| nQi AUC above single key tapping (DeLong p < 0.001) | Partially reproduced |\n| Alternating above single key tapping (DeLong) | Blocked: depends on the alternating tapping claim |\n| Table 1 means of finger tapping and UPDRS-III | Reproduced (three claims) |\n| Table 2 cut-offs under three cost assumptions | Reproduced (three claims) |\n| Table 3 matching of the groups (three claims) | Blocked: data missing |\n| Typing tests last 14 minutes on average | Reproduced |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nnQi is recomputed from the hold times under each of 288 combinations of the readings the claims\nfile lists for the details the paper leaves open (how v_de is summarized, how the histogram is\nnormalized, feature scaling, the target scale, how the two Early-PD tests are combined, and how\nthe 30-press minimum is counted), with five seeds each. The deposited nqScore, the paper's own\nscore, is shown beside each nQi claim; it reproduces the paper's Tables 1, 2 and 4. The dataset holds\nno sex, age, years of education or disease duration, so the tests adjusted for them cannot be run.\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/giancardo-2016-01.yaml`](../../attempts/giancardo-2016-01.yaml).\n\nChecks made on the data: subject and group counts, file names against the tables' subjects, that\nevery keystroke file is distinct, that hold time equals release minus press, the subjects without\nalternating finger tapping, UPDRS-III averaged over raters and visits, the typing speed column\nagainst the keystrokes, the test durations, and the days between the two Early-PD tests (8 of 31\nare outside the Methods' 7 to 30 days).\n\n- `reproduce_giancardo_2016.ipynb`: the analysis. It takes about 13 minutes on 4 CPUs, most of it\n  the 720 cross-validated ensembles.\n- `nqwerty.py`: reading the files at the pinned version with their checksums, the loader's\n  cleaning, the window features, the bagged SVR ensemble, and AUC, DeLong and Youden helpers.\n  Other notebooks on this dataset can import it.\n"
}
```

```
File created successfully at: entries/giancardo-2016/README.md (file state is current in your context — no need to Read it back)
```

**Agent**

Entry files written; now running the full clean check and run (about 13 minutes).

**Agent calls Bash**

```bash
date -u && python3 tools/entry.py all entries/giancardo-2016 2>&1 | tail -15; date -u
```

```
Mon Nov 30 19:02:15 UTC 2026
Installed kernelspec registry-giancardo-2016 in executed/giancardo-2016/.venv/share/jupyter/kernels/registry-giancardo-2016
0 error(s)
pass  reproduce_giancardo_2016.ipynb  (745 s)
Mon Nov 30 19:14:48 UTC 2026
```

**Agent calls Bash**

```bash
cd executed/giancardo-2016 && ls && python3 -c "
import nbformat
nb=nbformat.read('reproduce_giancardo_2016.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code' or i<4: continue
    tags=c.metadata.get('tags') or []
    if not any(t.startswith(('claim','finding')) for t in tags) and 'loader filter' not in c.source and 'run time' not in c.source and 'deposited nqScore (the paper' not in c.source: continue
    print('===',tags)
    for o in c.outputs:
        t=o.get('text') or o.get('data',{}).get('text/plain') or ''.join(o.get('traceback',[]))[-2000:]
        print(t[:2500])
" > $TMPDIR/final_out.txt; grep -n -i "error\|Traceback" $TMPDIR/final_out.txt | head; sed -n '/finding-visit/,/finding-missing/p;/loader filter/,+2p;/table4-early/,/table4-denovo/p;/fig3-nqi-vs-skt/,+8p;/run time/p' $TMPDIR/final_out.txt
```

```
reproduce_giancardo_2016.ipynb
result.json
=== ['finding-visit-interval']
81     5.0
70     5.0
97     7.0
82    30.0
83    30.1
80    44.1
94    49.9
93    50.0
8 of 31 Early-PD subjects outside 7 to 30 days

=== ['finding-missing-press']
loader filter: {'mean_pd': 0.1222, 'mean_c': 0.08242, 'mw_p': 1.177e-05, 'auc': 0.7763, 'auc_early': 0.8162, 'auc_denovo': 0.7653, 'auc_window': 0.7813, 'rho_deposited': 0.7614, 'n_windows': 1085.0}
kept keys:     {'mean_pd': 0.1213, 'mean_c': 0.08198, 'mw_p': 1.131e-05, 'auc': 0.7769, 'auc_early': 0.8162, 'auc_denovo': 0.7667, 'auc_window': 0.7832, 'rho_deposited': 0.7605, 'n_windows': 1083.0}

=== ['claim:table4-early-pd-auc']
198 of 288 combinations meet the criterion
first listed combination meeting it: {'O1': 'mean', 'O2': 'all', 'O3': 'raw', 'O4': 'max132', 'O5': 'pooled', 'O6': 'kept'}
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && grep -n "criterion\|AUC\|Mann\|that combination\|first listed\|p over\|PD mean\|variant\|mean " $TMPDIR/final_out.txt | grep -v "^.*by reading" | head -90
```

```
36:Mann-Whitney p = 1.90e-15; AUC = 1.0000
38:  early: PD 22.32, controls 2.37, AUC 1.0000
39:  denovo: PD 19.33, controls 1.73, AUC 1.0000
40:criterion met: True
44:PD 95.37 (SD 22.01), expected 95.37 +/- 9.54; controls 128.99 (SD 27.85), expected 128.37 +/- 12.84; Mann-Whitney p = 6.24e-07
47:criterion met: True
51:Mann-Whitney p = 0.085; medians PD 163.38, controls 172.50, difference -9.12
52:criterion met: True
55:AUC 0.609 (fewer presses = PD), expected 0.61 +/- 0.10; DeLong 95% CI 0.486 to 0.732; bootstrap 0.475 to 0.728 (paper 0.51 to 0.71)
56:variant, unadjusted logistic regression: coefficient -0.0194, Wald p = 0.083
57:variant, adjusted for typing speed only: coefficient -0.0171, Wald p = 0.136
58:criterion met: True
62:AUC 0.833 (fewer presses = PD), expected 0.75 +/- 0.095; DeLong 95% CI 0.743 to 0.923; bootstrap 0.734 to 0.915 (paper 0.64 to 0.83)
63:variant, unadjusted logistic regression: coefficient -0.0568, Wald p = 2.90e-05
64:variant, adjusted for typing speed only: coefficient -0.0648, Wald p = 7.73e-05
65:variant, all 85 with the 9 missing set to the mean of the others: AUC 0.811
66:  early: AUC 0.915 (13 PD, 9 controls)
67:  denovo: AUC 0.808 (24 PD, 30 controls)
68:AUC within tolerance: True ; the adjusted p-value cannot be computed (no sex, age, education)
71:n = 37 PD, 39 controls; AUC alternating 0.833, single 0.605, z = 3.09, two-sided DeLong p = 0.0020 (paper 0.008)
[... 70 more lines not kept]
```

**Agent**

Run passed (745 s, 0.36 GB). Now writing the attempt record.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/rec && cat > $TMPDIR/rec/make.py <<'PYEOF'
import yaml
NB = "reproduce_giancardo_2016.ipynb"
NQI_DEV = [
    "The nQi scores are computed once and shared by every nQi claim, with the generator of fig3-nqi-auc (seed crc32 of giancardo-2016/fig3-nqi-auc for the Early-PD fold, that plus 1 for the De-novo fold) and four further seeds; the claims do not each draw their own bags.",
    "The 200 linear epsilon-SVRs are fitted with scikit-learn's SVR, which wraps LibSVM, with C = 0.094 and epsilon = 0.052 as in the Methods (Ensemble regression); the LibSVM version the paper used is not given.",
    "Keystroke rows are cleaned as the loader deposited with the dataset does (nqDataLoader.py, sanityCheck: press or release <= 0, hold time < 0 or >= 5 s, and presses earlier than a preceding press are dropped); the paper does not describe cleaning. Kept keys follow the Methods (Signal Representation, \"alphanumeric characters, symbols and space bar\"), with ntilde, ccedilla and the dead accent keys counted as characters; the loader's own key filter changes the AUC from 0.777 to 0.776 under the first listed combination.",
    "Windows start at the first kept press and a last, shorter window is kept when it has 30 presses (a standard choice, claims file O6); the bootstrap sample has the size of the training set (O7).",
]
YOUDEN_DEV = ["The cut-off is placed midway between adjacent sorted scores, a standard choice that does not change the counts."]
COV_NOTE = "The dataset's two ground-truth tables hold pID, gt, updrs108, afTap, sTap, nqScore, typingSpeed and the file names; there is no sex, age, years of education or disease duration in them, in readme.ipynb or in any other file of version 1.0.0, and the paper gives these only as group summaries in Table 3. The supplement with the fitted models (Fig. S.3) is not in the text read."
out = []
def o(claim, outcome, **kw):
    d = {"claim": claim, "outcome": outcome}
    if outcome != "blocked" or kw.get("output"):
        d["notebook"] = NB
    d.update(kw)
    out.append(d)

o("fig2a-nqi-pd-vs-controls", "blocked", blocked_by="data_missing", output="claim:fig2a-nqi-pd-vs-controls",
  notes=COV_NOTE + " As a variant that is not the claim's test, a logistic regression of group on nQi and typing speed gives nQi p = 3.6e-04 under the first listed combination of readings and 6.5e-04 for the deposited nqScore, and the PD median nQi is above the control median in all 288 combinations.")
o("table1-nqi-means", "partially_reproduced", output="claim:table1-nqi-means", measured=[0.1213, 0.08198],
  notes="Over all 288 combinations of readings O1 to O6 the Mann-Whitney test gives p < 0.001 (1.1e-05 under the first listed combination) with PD higher, but no combination puts both means in tolerance. The PD mean is within 0.013 of 0.130 in 72 combinations, all with the target divided by 108 (0.121 to 0.125); the control mean is 0.076 to 0.082 with that target and 0.067 to 0.072 when divided by 132, never within 0.006 of 0.060; min-max and z-scored targets put both on other scales. Under the first listed combination PD 0.121 (SD 0.049) and controls 0.082 (SD 0.029); over the five seeds PD 0.1207 to 0.1214 and controls 0.0814 to 0.0820. The deposited nqScore gives PD 0.130 (SD 0.085) and controls 0.060 (SD 0.057), Mann-Whitney p = 1.1e-06, as Table 1, so the difference comes from the recomputation; the recomputed nQi has a Spearman correlation of 0.68 to 0.85 with the deposited one.",
  deviations=NQI_DEV)
o("table1-nqi-covariates-not-significant", "blocked", blocked_by="data_missing",
  notes=COV_NOTE + " The claim also depends on fig2a-nqi-pd-vs-controls, which is blocked for the same reason.")
o("fig2b-denovo-vs-controls", "blocked", blocked_by="data_missing", output="claim:fig2a-nqi-pd-vs-controls",
  notes=COV_NOTE + " Variant with typing speed as the only covariate (not the claim's test), first listed combination: de-novo PD against all 43 controls p = 3.0e-03, against the 30 De-novo controls p = 7.7e-03; deposited nqScore 1.6e-02 and 2.6e-02.")
o("fig2b-early-pd-vs-controls", "blocked", blocked_by="data_missing", output="claim:fig2a-nqi-pd-vs-controls",
  notes=COV_NOTE + " Variant with typing speed as the only covariate (not the claim's test), first listed combination: early PD against all 43 controls p = 1.7e-03, against the 13 Early-PD controls p = 1.6e-02; deposited nqScore 9.4e-04 and 2.0e-02.")
o("fig3-nqi-auc", "reproduced", output="claim:fig3-nqi-auc", measured=0.7769,
  notes="The AUC of recomputed subject nQi is within 0.08 of 0.81 in all 288 combinations (0.735 to 0.802; 0.733 to 0.803 over the five seeds). Under the first listed combination 0.777 (0.777 to 0.779 over the seeds), DeLong 95% CI 0.678 to 0.875, bootstrap 0.680 to 0.867 (paper 0.72 to 0.88). The statement's \"best of the three motor measures\" holds against single key tapping (0.609) but not against alternating finger tapping, whose AUC on the 76 subjects with the test is 0.833 (see fig3-aft-auc); the criterion does not test this part. The deposited nqScore gives 0.807 (DeLong 0.712 to 0.902).",
  deviations=NQI_DEV)
o("table4-early-pd-auc", "reproduced", output="claim:table4-early-pd-auc", measured=0.8376,
  notes="Trained on the De-novo windows, the Early-PD AUC is at least 0.828 in 198 of 288 combinations (193 to 204 over the five seeds) and ranges 0.756 to 0.915. The first listed combination that meets it (target divided by 132) gives 0.838 under all five seeds; the first listed combination overall (target divided by 108) gives 0.816, below the tolerance. Standardized features give a median of 0.872 and raw ones 0.823. The deposited nqScore gives 0.919.",
  deviations=NQI_DEV)
o("table4-denovo-auc", "reproduced", output="claim:table4-denovo-auc", measured=0.7667,
  notes="Trained on the Early-PD windows, the De-novo AUC is 0.728 to 0.771 over all 288 combinations, all within 0.077 of 0.77; 0.767 under the first listed combination (0.765 to 0.767 over the seeds). The deposited nqScore gives 0.769.",
  deviations=NQI_DEV)
o("window-level-auc", "reproduced", output="claim:window-level-auc", measured=0.7832,
  notes="Over the 1083 kept windows (570 PD, 513 control), the window AUC is within 0.03 of 0.79 in 132 of 144 combinations of O1 to O4 and O6 under every seed (0.743 to 0.795 over all). Under the first listed combination 0.783 (0.782 to 0.784 over the seeds), DeLong 95% CI 0.756 to 0.810, bootstrap the same (paper 0.76 to 0.82); these intervals treat windows of one subject as independent, as the paper's window-level CI appears to.",
  deviations=NQI_DEV)
o("fig3-aft-auc", "blocked", blocked_by="data_missing", output="claim:fig3-aft-auc",
  notes="The AUC part can be computed and is within tolerance; the logistic regression part cannot, as the dataset holds no sex, age or years of education, so the criterion cannot be decided. On the 37 PD and 39 controls with the test, the AUC is 0.833 (DeLong 0.743 to 0.923, bootstrap 0.734 to 0.915; paper 0.75, 0.64 to 0.83), within 0.095 of 0.75 at the upper end. Unadjusted, the logistic regression gives p = 2.9e-05, and with typing speed as covariate 7.7e-05. With the 9 missing subjects set to the mean of the others, as the paper's n of 42 and 43 might imply, the AUC is 0.811; it is 0.915 in Early-PD and 0.808 in De-novo. " + COV_NOTE)
o("fig3-skt-auc", "reproduced", output="claim:fig3-skt-auc", measured=0.609,
  notes="The AUC of single key tapping is 0.609 on all 85 subjects (DeLong 95% CI 0.486 to 0.732, bootstrap 0.475 to 0.728; paper 0.51 to 0.71). The adjusted p-value of the statement cannot be computed, as the dataset holds no sex, age or education. Unadjusted, the logistic regression gives Wald p = 0.083, and with typing speed as the only covariate 0.136; neither matches either printed value (0.35 in the Results, 0.035 in Table 1).",
  deviations=["The adjusted p-value is not computed (no covariates in the dataset); an unadjusted regression is shown in its place."])
o("fig3-nqi-vs-aft-delong", "blocked", blocked_by="data_missing", output="claim:fig3-nqi-vs-aft-delong",
  notes="Blocked because it depends on fig3-aft-auc, which is blocked for missing covariates (protocol, Author, step 1.5); the test itself needs only data the dataset holds and was run. On the 76 subjects with both scores, nQi has the lower AUC in every one of the 288 combinations (z -1.35 to -0.72, p 0.18 to 0.47; first listed combination nQi 0.777 against 0.833, p = 0.33, 0.33 to 0.34 over the seeds), and the deposited nqScore too (z = -0.66, p = 0.51). The data do not show nQi above alternating finger tapping.")
o("fig3-nqi-vs-skt-delong", "partially_reproduced", output="claim:fig3-nqi-vs-skt-delong", measured=0.02966,
  notes="nQi has the higher AUC than single key tapping in all 288 combinations, but DeLong's p is 0.0089 to 0.099, never below 0.001; it is below 0.05 in 252 of 288 (252 to 258 over the seeds). Under the first listed combination z = 2.18, p = 0.030 (0.027 to 0.030 over the seeds). The deposited nqScore gives p = 0.0059, also above 0.001.",
  deviations=NQI_DEV)
o("fig3-aft-vs-skt-delong", "blocked", blocked_by="data_missing", output="claim:fig3-aft-vs-skt-delong",
  notes="Blocked because it depends on fig3-aft-auc, which is blocked for missing covariates (protocol, Author, step 1.5). Run on the 37 PD and 39 controls with both tests, alternating finger tapping has the higher AUC (0.833 against 0.605), z = 3.09, two-sided DeLong p = 0.0020 (paper 0.008), which would meet the criterion.")
o("table1-aft-means", "reproduced", output="claim:table1-aft-means", measured=[95.37, 128.99],
  notes="On the 37 PD and 39 controls with the test (the 9 Early-PD subjects without it, 5 PD and 4 controls, as the Methods say, are left out), the means are 95.37 (SD 22.01) and 128.99 (SD 27.85), Mann-Whitney p = 6.2e-07. The PD values match Table 1 exactly; the control mean and SD differ from Table 1's 128.37 (28.85).")
o("table1-skt-means", "reproduced", output="claim:table1-skt-means", measured=[162.88, 170.85],
  notes="Means 162.88 (SD 24.09) in PD and 170.85 (SD 16.45) in controls, as Table 1. As a claim of absence, the two-sided Mann-Whitney test does not find the difference, p = 0.085 (paper 0.08); medians 163.38 and 172.50, a difference of -9.12 presses.")
o("table1-updrs-means", "reproduced", output="claim:table1-updrs-means", measured=[20.61, 1.924],
  notes="Mean UPDRS-III (updrs108) 20.61 (SD 7.67) in PD and 1.924 (SD 1.79) in controls, Mann-Whitney p = 1.9e-15. The lowest PD score is 7.0 and the highest control 6.0, so the AUC is 1, in each cohort too. The Early-PD values are multiples of 0.25, as averages over two raters and two visits would be.")
for cid, k, nmeet, first, firstvals, seeds, dep in [
    ("table2-equal-cost-cutoff", "1/1", 64, "target divided by 132, pooled sessions, 30-press minimum on all keys", [0.0741, 0.7381, 0.7907, 0.7647], "45 to 66", "0.078 with 30, 12, 36 and 7"),
    ("table2-fn-cost-double-cutoff", "2/1", 29, "target divided by 132, session means, 30-press minimum on all keys", [0.0711, 0.8095, 0.7209, 0.7647], "20 to 36", "0.075 with 31, 11, 34 and 9"),
    ("table2-fp-cost-double-cutoff", "1/2", 48, "the first listed combination", [0.1057, 0.5238, 0.8605, 0.6941], "42 to 55", "0.105 with 23, 19, 41 and 2")]:
    o(cid, "reproduced", output=f"claim:{cid}", measured=firstvals,
      notes=f"With costs FN/FP {k}, all four values are within 10% in {nmeet} of 288 combinations ({seeds} over the five seeds); readings (a) and (b) of the Youden weight give the same cut-offs here. The first listed combination meeting it ({first}) gives cut-off {firstvals[0]}, sensitivity {firstvals[1]}, specificity {firstvals[2]} and accuracy {firstvals[3]}. The cut-off depends on the target scale: over all combinations it ranges widely, and most combinations with the target divided by 108 do not meet it. The deposited nqScore gives Table 2's row exactly, cut-off {dep} TP, FN, TN and FP, under both readings.",
      deviations=NQI_DEV + YOUDEN_DEV)
T3 = {"table3-combined-matched": "PD 97.91 and controls 112.34 (p = 0.35) in the deposited typingSpeed, 98.65 and 113.72 (p = 0.28) under reading (b), 104.05 and 120.03 (p = 0.33) under reading (a)",
      "table3-denovo-matched": "PD 97.20 and controls 110.34 (p = 0.51) in the deposited typingSpeed, 97.92 and 110.91 (p = 0.48) under reading (b), 104.32 and 117.73 (p = 0.54) under reading (a)",
      "table3-early-pd-matched": "PD 98.86 and controls 116.97 (p = 0.48) in the deposited typingSpeed, 99.62 and 120.21 (p = 0.33) under reading (b), 103.69 and 125.32 (p = 0.44) under reading (a)"}
for cid, t in T3.items():
    o(cid, "blocked", blocked_by="data_missing", output=f"claim:{cid}",
      notes="Sex, age, years of education and disease duration are not in the dataset (see fig2a-nqi-pd-vs-controls). The typing speed part holds: " + t + "; every mean within tolerance and no Mann-Whitney test significant. The group counts match Table 3.")
o("typing-duration", "reproduced", output="claim:typing-duration", measured=14.1,
  notes="From first to last press, a typing test lasts 14.10 min on average (SD 2.91, 116 tests, 9.4 to 29.1 min); per subject, Early-PD tests averaged, 14.33 min (SD 3.13). Both readings are within 1.4 of 14.",
  deviations=["Duration is measured on the rows kept by the loader's sanity check; on all rows with a press time it is the same (14.10 min)."])

rec = {
  "schema_version": 3,
  "id": "giancardo-2016-01",
  "datasets": [{"archive": "physionet", "id": "nqmitcsxpd", "version": "1.0.0", "doi": "10.13026/c2859q", "relation": "primary"}],
  "paper": "doi:10.1038/srep34468",
  "date": "2026-11-30",
  "entry": "giancardo-2016",
  "provenance": {"kind": "agent", "accountable": {"name": "CatalystNeuro"},
                 "agent": {"harness": "Claude Code", "model": "claude-opus-5-5", "protocol": "pilot-20"},
                 "runner": {"platform": "GitHub Actions", "url": "https://github.com/encorescience/encore-registry/actions/runs/46484949149"}},
  "outcomes": out,
  "findings": [
    {"kind": "data_missing", "severity": "major", "notebook": NB, "output": "finding-no-demographics",
     "statement": "The dataset holds no sex, age, years of education or disease duration for its 85 subjects; the ground-truth tables have only pID, gt, updrs108, afTap, sTap, nqScore, typingSpeed and the file names. The paper's Table 3 and all its adjusted tests (Fig. 2, the p-values of Fig. 3 and Table 1) use these covariates, so seven of the paper's 24 claims cannot be tested and three more only in part."},
    {"kind": "format_error", "severity": "minor", "notebook": NB, "output": "finding-missing-press",
     "statement": "819 of 177513 keystroke rows, in 78 of 116 files, have no press time: the press column holds minus the file's start time (about -1.4e9) and the hold time column about 1.4e9 s. Most follow a Shift release. The deposited loader drops them (press <= 0, hold time >= 5 s), but nothing documents them."},
    {"kind": "metadata_insufficient", "severity": "minor", "notebook": NB, "output": "finding-undocumented-columns",
     "statement": "The keystroke CSV files have no header and their four columns are not described in readme.ipynb or on the project page. Only the loader's code (nqDataLoader.py, with the comment \"No CHANGED 2<->3\") shows that they are key, hold time, release time and press time, in that order; the release column comes before the press column."},
    {"kind": "other", "about": "data", "severity": "minor", "notebook": NB, "output": "finding-visit-interval",
     "statement": "By the Unix times in the file names, the two typing tests of 8 of the 31 Early-PD subjects are 5.0 to 50.0 days apart outside the Methods' 7 to 30 days between visits (3 under 7 days, 5 over 30). Either the file times are not the visit dates or the visits were spaced differently from the paper's description."},
    {"kind": "other", "about": "data", "severity": "minor", "notebook": NB, "output": "claim:fig3-aft-auc",
     "statement": "The deposited alternating finger tapping scores give a control mean of 128.99 (SD 27.85) where Table 1 prints 128.37 (28.85), and an AUC of 0.833 on the 76 subjects with the test where the paper reports 0.75 (0.811 with the 9 missing set to the mean). With these scores alternating finger tapping separates the groups better than the deposited nQi (0.807), the reverse of the paper's ranking."},
    {"kind": "methods_unavailable",
     "statement": "The nQi computation cannot be repeated exactly from the paper: its display equations are lost in the open text, the supplement was not available, and no code for the features or the ensemble is published (the dataset's loader reads the files only). Recomputed under 288 combinations of readings, nQi has a Spearman correlation of 0.68 to 0.85 with the deposited nqScore and a control mean of 0.067 to 0.082 against 0.060. Questions for the authors. How is v_de summarized over a window (mean, median or SD of the clipped d1 - p2)? Is the histogram normalized by all hold times of the window or by those within 0 to 0.5 s, and as a density? Are the features standardized before the SVR? What is the normalized UPDRS-III target (UPDRS-III divided by 108, or another scaling)? How are the two Early-PD sessions combined, and which keys and cleaning rules were used?"},
    {"kind": "paper_inconsistency",
     "statement": "The Figure 3 legend and Table 1 give 42 PD and 43 controls for every measure, but the Methods say 5 PD and 4 controls of the Early-PD dataset have no alternating finger tapping, so the alternating tapping AUC and its DeLong tests cannot rest on 85 subjects; the paper does not say how they were treated. The adjusted p-value of single key tapping is 0.35 in the Results and 0.035 in Table 1."},
  ],
}
class D(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False):
        return super().increase_indent(flow, False)
s = yaml.dump(rec, Dumper=D, sort_keys=False, allow_unicode=True, width=100)
open("attempts/giancardo-2016-01.yaml", "w").write(s)
PYEOF
python3 $TMPDIR/rec/make.py && python3 tools/entry.py check entries/giancardo-2016 2>&1 | tail -8; grep -n ": .*: " attempts/giancardo-2016-01.yaml | grep -v "^\S*\s*- \?[a-z_]*: ['\"]" | head
```

```
0 error(s)
385:    statement: '819 of 177513 keystroke rows, in 78 of 116 files, have no press time: the press column
417:    statement: 'The nQi computation cannot be repeated exactly from the paper: its display equations are
```

**Agent calls Bash**

```bash
grep -n "max108 only\|reading (a): \|alone within" $TMPDIR/final_out.txt
```

```
171:reading (a): 64 combinations; cut-off over all combinations -0.491 to 0.245
173:readings O4 = max108 only: 18 of 72
174:sensitivity, specificity and accuracy alone within tolerance (any cut-off): 85
175:variant, deposited nqScore, reading (a): {'cutoff': 0.0784, 'sens': 0.7143, 'spec': 0.8372, 'acc': 0.7765, 'TP': 30.0, 'FN': 12.0, 'TN': 36.0, 'FP': 7.0}
184:reading (a): 29 combinations; cut-off over all combinations -0.853 to 0.182
186:readings O4 = max108 only: 7 of 72
187:sensitivity, specificity and accuracy alone within tolerance (any cut-off): 29
188:variant, deposited nqScore, reading (a): {'cutoff': 0.0752, 'sens': 0.7381, 'spec': 0.7907, 'acc': 0.7647, 'TP': 31.0, 'FN': 11.0, 'TN': 34.0, 'FP': 9.0}
197:reading (a): 48 combinations; cut-off over all combinations -0.070 to 0.372
199:readings O4 = max108 only: 48 of 72
200:sensitivity, specificity and accuracy alone within tolerance (any cut-off): 66
201:variant, deposited nqScore, reading (a): {'cutoff': 0.1047, 'sens': 0.5476, 'spec': 0.9535, 'acc': 0.7529, 'TP': 23.0, 'FN': 19.0, 'TN': 41.0, 'FP': 2.0}
```

**Agent calls Bash**

```bash
cd $TMPDIR/rec && python3 - <<'EOF'
s=open('make.py').read()
rep=[
("so seven of the paper's 24 claims cannot be tested and three more only in part.", "so the seven claims that rest on them are blocked, and fig3-aft-auc is blocked for its adjusted p-value."),
(" Most follow a Shift release.", ""),
("are 5.0 to 50.0 days apart outside the Methods' 7 to 30 days between visits (3 under 7 days, 5 over 30).", "are outside the Methods' 7 to 30 days between visits: 3 are 5.0 to 7.0 days apart and 5 are 30.0 to 50.0 days apart."),
]
for a,b in rep:
    assert a in s, a; s=s.replace(a,b)
old='''for cid, k, nmeet, first, firstvals, seeds, dep in ['''
new='''for cid, k, nmeet, first, firstvals, seeds, dep, n108, rng in ['''
s=s.replace(old,new)
s=s.replace('''"45 to 66", "0.078 with 30, 12, 36 and 7"),''','''"45 to 66", "0.078 with 30, 12, 36 and 7", 18, "-0.491 to 0.245"),''')
s=s.replace('''"20 to 36", "0.075 with 31, 11, 34 and 9"),''','''"20 to 36", "0.075 with 31, 11, 34 and 9", 7, "-0.853 to 0.182"),''')
s=s.replace('''"42 to 55", "0.105 with 23, 19, 41 and 2")]:''','''"42 to 55", "0.105 with 23, 19, 41 and 2", 48, "-0.070 to 0.372")]:''')
old='''The cut-off depends on the target scale: over all combinations it ranges widely, and most combinations with the target divided by 108 do not meet it.'''
new='''The cut-off depends on the target scale ({rng} over all combinations); {n108} of the 72 combinations with the target divided by 108 meet it.'''
assert old in s; s=s.replace(old,new)
open('make.py','w').write(s)
EOF
cd  && python3 $TMPDIR/rec/make.py && python3 tools/entry.py check entries/giancardo-2016 2>&1 | tail -3; grep -n "fp-cost" -A3 attempts/giancardo-2016-01.yaml | head; date -u
```

```
0 error(s)
300:  - claim: table2-fp-cost-double-cutoff
301-    outcome: reproduced
302-    notebook: reproduce_giancardo_2016.ipynb
303:    output: claim:table2-fp-cost-double-cutoff
304-    measured:
305-      - 0.1057
306-      - 0.5238
Mon Nov 30 19:16:40 UTC 2026
```

**Agent calls Bash**

```bash
python3 tools/entry.py all entries/giancardo-2016 2>&1 | tail -4 && python3 tools/entry.py handover entries/giancardo-2016 2>&1 | tail -5; ls executed/giancardo-2016/handover; git status --short
```

```
0 error(s)
pass  reproduce_giancardo_2016.ipynb  (745 s, reused)
reused the executed copies of 2026-11-30 19:14 UTC: nothing the run reads has changed since (hash 2b0affba562c). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/giancardo-2016/handover
giancardo-2016.yaml
nqwerty.py
reproduce_giancardo_2016.ipynb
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
?? attempts/giancardo-2016-01.yaml
?? entries/giancardo-2016/
?? scripts
```

**Agent calls Bash**

```bash
grep -c '\*\*Result' executed/giancardo-2016/handover/reproduce_giancardo_2016.ipynb; grep -c "## Summary" executed/giancardo-2016/handover/reproduce_giancardo_2016.ipynb; ls -la .bashrc scripts | head -3; date -u
```

```
0
0
crw-rw-rw- 1 nobody nogroup 1, 3 Nov 30 18:29 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Nov 30 18:29 scripts
Mon Nov 30 19:17:05 UTC 2026
```

**Agent**

The notebook header table shows outcomes, which would leak conclusions into the verifier's round-1 handover. Reducing it to tested/blocked and re-running.

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'EOF'
import re
s=open('results.py').read()
a=s.index('| Claim | Tested | Outcome |'); b=s.index('"""',a)
rows=s[a:b].strip().splitlines()
new=['| Claim | Tested or blocked |','|---|---|']
for r in rows[2:]:
    c=[x.strip() for x in r.strip('|').split('|')]
    claim,t,o=c
    if t=='tested': v='tested'
    elif 'typing speed' in t: v='blocked: data missing (sex, age, education, disease duration); typing speed part run'
    elif 'depends' in o: v='blocked: depends on fig3-aft-auc; the test is run'
    elif t=='run, blocked': v='blocked: data missing (sex, age, education for the adjusted p); the AUC is run'
    else: v='blocked: data missing (sex, age, education)'
    new.append(f'| {claim} | {v} |')
s=s[:a]+'\n'.join(new)+'\n'+s[b:]
open('results.py','w').write(s)
print('\n'.join(new))
EOF
../ev/bin/python build.py cells_final.py entries/giancardo-2016/reproduce_giancardo_2016.ipynb && cd  && python3 tools/entry.py all entries/giancardo-2016 2>&1 | tail -3 && python3 tools/entry.py handover entries/giancardo-2016 2>&1 | tail -1; date -u
```

```
| Claim | Tested or blocked |
|---|---|
| fig2a-nqi-pd-vs-controls | blocked: data missing (sex, age, education) |
| table1-nqi-means | tested |
| table1-nqi-covariates-not-significant | blocked: data missing (sex, age, education) |
| fig2b-denovo-vs-controls | blocked: data missing (sex, age, education) |
| fig2b-early-pd-vs-controls | blocked: data missing (sex, age, education) |
| fig3-nqi-auc | tested |
| table4-early-pd-auc | tested |
| table4-denovo-auc | tested |
| window-level-auc | tested |
| fig3-aft-auc | blocked: data missing (sex, age, education for the adjusted p); the AUC is run |
| fig3-skt-auc | tested |
| fig3-nqi-vs-aft-delong | blocked: depends on fig3-aft-auc; the test is run |
| fig3-nqi-vs-skt-delong | tested |
| fig3-aft-vs-skt-delong | blocked: depends on fig3-aft-auc; the test is run |
| table1-aft-means | tested |
| table1-skt-means | tested |
| table1-updrs-means | tested |
| table2-equal-cost-cutoff | tested |
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import nbformat
nb=nbformat.read('executed/giancardo-2016/reproduce_giancardo_2016.ipynb',4)
for c in nb.cells:
    t=c.metadata.get('tags') or []
    if any(x in t for x in ['claim:table1-nqi-means','claim:fig3-nqi-auc','claim:table2-equal-cost-cutoff']):
        print(''.join(o.get('text','') for o in c.outputs)[:500])
"
```

```
0 of 288 combinations meet the criterion
first listed combination (none meets it): {'O1': 'mean', 'O2': 'all', 'O3': 'raw', 'O4': 'max108', 'O5': 'pooled', 'O6': 'kept'}
   {'mean_pd': 0.1213, 'sd_pd': 0.04871, 'mean_c': 0.08198, 'sd_c': 0.02911, 'mw_p': 1.131e-05}
combinations meeting it under each seed: {582520684: 0, 582521684: 0, 582522684: 0, 582523684: 0, 582524684: 0}
that combination under each seed: {582520684: [0.1213, 0.04871, 0.08198, 0.02911, 1.131e-05], 582521684: [0.1207, 0.0485, 
288 of 288 combinations meet the criterion
first listed combination meeting it: {'O1': 'mean', 'O2': 'all', 'O3': 'raw', 'O4': 'max108', 'O5': 'pooled', 'O6': 'kept'}
   {'auc': 0.7769}
combinations meeting it under each seed: {582520684: 288, 582521684: 288, 582522684: 288, 582523684: 288, 582524684: 288}
that combination under each seed: {582520684: [0.7769], 582521684: [0.7785], 582522684: [0.7769], 582523684: [0.778], 582524684: [0.7769]}
CI of that combination: DeLong 0.678 to 0.875; bootst
64 of 288 combinations meet the criterion
first listed combination meeting it: {'O1': 'mean', 'O2': 'all', 'O3': 'raw', 'O4': 'max132', 'O5': 'pooled', 'O6': 'all'}
   {'y1/1a_cutoff': 0.07407, 'y1/1a_sens': 0.7381, 'y1/1a_spec': 0.7907, 'y1/1a_acc': 0.7647, 'y1/1a_TP': 31.0, 'y1/1a_FN': 11.0, 'y1/1a_TN': 34.0, 'y1/1a_FP': 9.0, 'y1/1b_cutoff': 0.07407, 'y1/1b_sens': 0.7381, 'y1/1b_spec': 0.7907, 'y1/1b_acc': 0.7647, 'y1/1b_TP': 31.0, 'y1/1b_FN': 11.0, 'y1/1b_TN': 34.0, 'y1/1b_FP': 9.0}
combinati
```

**Agent**

Steps 1 to 5 of the Author section are done and the handover is built. `tools/entry.py all` passes with 0 errors, and the notebook runs from a clean environment in 747 s with a peak of 0.36 GB. I committed nothing.

The entry is in `entries/giancardo-2016/`, the record is `attempts/giancardo-2016-01.yaml`, and the verifier's package is in `executed/giancardo-2016/handover/`.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig2a-nqi-pd-vs-controls | blocked: data_missing |
| table1-nqi-means | partially_reproduced |
| table1-nqi-covariates-not-significant | blocked: data_missing |
| fig2b-denovo-vs-controls | blocked: data_missing |
| fig2b-early-pd-vs-controls | blocked: data_missing |
| fig3-nqi-auc | reproduced (0.777; 0.735 to 0.802 across all readings) |
| table4-early-pd-auc | reproduced (198 of 288 reading combinations) |
| table4-denovo-auc | reproduced |
| window-level-auc | reproduced (0.783) |
| fig3-aft-auc | blocked: data_missing (AUC 0.833 is within tolerance; the adjusted p cannot be computed) |
| fig3-skt-auc | reproduced (0.609) |
| fig3-nqi-vs-aft-delong | blocked: depends on fig3-aft-auc (when run, nQi is lower in every reading, p 0.18 to 0.47) |
| fig3-nqi-vs-skt-delong | partially_reproduced (p 0.009 to 0.099, never below 0.001) |
| fig3-aft-vs-skt-delong | blocked: depends on fig3-aft-auc (when run, p = 0.002) |
| table1-aft-means, table1-skt-means, table1-updrs-means | reproduced |
| table2 cut-offs (3 claims) | reproduced |
| table3 (3 claims) | blocked: data_missing (the typing speed part holds) |
| typing-duration | reproduced (14.10 min) |

No outcome is marked `assumed` and none is seed-sensitive.

**2. Dataset, assumptions and questions**
- **Version:** 1.0.0 is the only published version and the paper cites none, so I pinned it.
- **Missing covariates:** the two subject tables have no sex, age, years of education or disease duration (finding rated major). This blocks every adjusted test and Table 3.
- **Deposited scores:** the tables include the paper's own nQi (`nqScore`). It reproduces the paper's Tables 1, 2 and 4 exactly. I show it as a variant beside each nQi claim; the outcomes come from nQi recomputed from the keystrokes, because that is what the criteria specify.
- **Recomputed nQi:** across the 288 combinations of the claims file's readings O1 to O6, its Spearman correlation with `nqScore` is 0.68 to 0.85. The AUCs come close to the paper's, but the control mean is too high (0.067 to 0.082 against 0.060).
- **Smaller data findings (all minor):**
  - 819 keystroke rows in 78 files have no press time.
  - The keystroke files have no header; only the loader's code gives the column order.
  - For 8 of 31 Early-PD subjects, the file-name times put the two tests outside the Methods' 7 to 30 days.
  - The deposited alternating tapping scores give AUC 0.833 against the paper's 0.75, and control mean 128.99 against 128.37.
- **Questions for the paper's authors** (recorded as a `methods_unavailable` finding):
  - How is v_de summarised over a window?
  - How is the histogram normalised?
  - Are the features scaled before the SVR?
  - What is the normalised UPDRS-III target?
  - How are the two Early-PD sessions combined, and which keys and cleaning rules were used?
- **Paper inconsistencies** (one finding): the paper gives n = 42/43 for alternating tapping although 9 subjects lack the test, and prints single key tapping's adjusted p as 0.35 in the Results but 0.035 in Table 1.
- **Method details I took myself:** keystroke cleaning follows `nqDataLoader.py`, the loader deposited with the data, because the paper describes none; each is cited in the helper and listed as a deviation.
- **Questions to a reader:** none.

**3. Protocol points**
1. Step 1.5 says a claim depending on a blocked claim is blocked for the same reason. The two DeLong claims involving alternating tapping need only data the dataset has, but fig3-aft-auc is blocked for covariates they don't use. I blocked them anyway and put the computed results in the notes. As a result, the record does not show that the data reverse the paper's "nQi beats alternating tapping".
2. Some criteria pass if "any one combination" of readings matches. With 288 combinations this is a weak test. I followed the criteria and reported how many combinations match.
3. When a claim's criterion can be decided only in part (here the AUC can be checked but not the adjusted p), the protocol has no outcome for that. I blocked these claims and put the testable part in the notes.
4. The rule of one random generator per claim doesn't fit scores that several claims share. I computed nQi once with the seed of fig3-nqi-auc and recorded that as a deviation.
5. The protocol doesn't say whether outputs a dataset already contains (here `nqScore`) count as a reading. I treated them as a variant.
6. The protocol says the notebook header should list which claims are tested and which blocked, but a header that also shows outcomes would pass them to the round-1 verifier, because the handover tool removes only the "**Result" cells and the summary. I limited the header to tested or blocked.
7. The clock check between data streams and trial tables doesn't apply here, since each file holds a single stream. I checked that hold time equals release minus press and that the file-name times match the visit spacing.

**4. Runtime and failures**
The run took from 18:30 to about 19:31 UTC. Each full notebook run takes about 12.5 minutes (720 cross-validated ensembles on 4 CPUs). Nothing failed. My first header showed outcomes, so I rewrote it and re-ran the notebook; the outputs were identical.

## End of run

55 turns, 57 minutes, $5.26 at API prices, result: success.
