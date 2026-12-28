# miranda-2018 · author · run 48059860987

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper | head -50
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b449905-929b-4f00-964a-3f93be80557b/tool-results/b82yh317g.txt

Preview (first 2KB):
Tue Dec  8 12:31:37 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b449905-929b-4f00-964a-3f93be80557b/tool-results/b82yh317g.txt"
}
```

```
1	Tue Dec  8 12:31:37 UTC 2026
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
[... 880 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; cat claims/miranda-2018.yaml; cat papers/datasets/miranda-2018.yaml; ls targets | head; ls targets | grep -i culm
```

```
<persisted-output>
Output too large (42.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b449905-929b-4f00-964a-3f93be80557b/tool-results/b21rps3c7.txt

Preview (first 2KB):
10.1038-s41598-018-29470-y.pdf
10.1038-s41598-018-29470-y.supp-41598_2018_29470_MOESM1_ESM.pdf
10.1038-s41598-018-29470-y.txt
# Claims for Miranda, Daneault, Vergara-Diaz et al. (2018), Scientific Reports 8, 12918,
# doi:10.1038/s41598-018-29470-y, tested on PhysioNet culm (Complex Upper-Limb Movements).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as open access JATS from Europe PMC (PMC6110807), with
# its Results, figure legends, Methods and Table 1, and the Supplementary Information
# (41598_2018_29470_MOESM1_ESM.pdf from the publisher, Tables S1 to S5 and Figures S1 to S5).
# Equations 1 to 6 were read from the version of record PDF. Table 1 and Table S1 were read
# from the PDFs, as the flattened text loses their layout. No code is linked: "The code used
# in the study is available upon request to the corresponding author" (Data and code
# availability), so no repository was read and every method below is from the text.
#
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b449905-929b-4f00-964a-3f93be80557b/tool-results/b21rps3c7.txt"
}
```

```
1	10.1038-s41598-018-29470-y.pdf
2	10.1038-s41598-018-29470-y.supp-41598_2018_29470_MOESM1_ESM.pdf
3	10.1038-s41598-018-29470-y.txt
4	# Claims for Miranda, Daneault, Vergara-Diaz et al. (2018), Scientific Reports 8, 12918,
5	# doi:10.1038/s41598-018-29470-y, tested on PhysioNet culm (Complex Upper-Limb Movements).
6	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
7	# protocol pilot-20 (docs/protocol.md, Reader).
8	#
9	# Text read: the version of record as open access JATS from Europe PMC (PMC6110807), with
10	# its Results, figure legends, Methods and Table 1, and the Supplementary Information
11	# (41598_2018_29470_MOESM1_ESM.pdf from the publisher, Tables S1 to S5 and Figures S1 to S5).
12	# Equations 1 to 6 were read from the version of record PDF. Table 1 and Table S1 were read
13	# from the PDFs, as the flattened text loses their layout. No code is linked: "The code used
14	# in the study is available upon request to the corresponding author" (Data and code
15	# availability), so no repository was read and every method below is from the text.
16	#
17	# Data the paper used (Methods, Participants and Experimental Procedures). Ten healthy
18	# subjects (7 male, 26.4 +/- 4.52 years, 9 right-handed), seated so that the laboratory x, y
19	# and z axes are medio-lateral, antero-posterior and vertical. Reflective markers on the
20	# sternum and the back of the dominant hand, and on the pen tip for tasks with a pen, tracked
[... 780 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/physionet.json'));
import sys
items=d if isinstance(d,list) else d.get('targets',d)
print(type(d), list(d)[:5] if isinstance(d,dict) else '')
" ; grep -n '"culm"' -A3 targets/physionet.json | head; sed -n '/PhysioNet/,/^## /p' docs/archives.md | head -80
```

```
<class 'dict'> ['schema_version', 'archive', 'generated', 'source', 'note']
11486:   "id": "culm",
11487-   "name": "Complex Upper-Limb Movements",
11488-   "url": "https://physionet.org/content/culm/1.0.0/",
11489-   "doi": "10.13026/c24t0m",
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
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/physionet.json'))
for k,v in d.items():
  if isinstance(v,list):
    for t in v:
      if t.get('id')=='culm':
        files=t.pop('files',None); print(json.dumps(t,indent=1)[:4000]); print(len(files)); 
        import collections
        for f in files[:40]: print(f)
        print(sum(f.get('size',0) for f in files))
        exts=collections.Counter(f['path'].rsplit('.',1)[-1] for f in files); print(exts)
"
```

```
{
 "id": "culm",
 "name": "Complex Upper-Limb Movements",
 "url": "https://physionet.org/content/culm/1.0.0/",
 "doi": "10.13026/c24t0m",
 "published_version": "1.0.0",
 "core_doi": "",
 "versions": [
  "1.0.0"
 ],
 "version_dois": [
  "10.13026/c24t0m"
 ],
 "resource_type": "Database",
 "access_policy": "Open",
 "dua": null,
 "published": "2018-08-30",
 "license": "Open Data Commons Attribution License v1.0",
 "description": "The Complex Upper-Limb Movements database contains hand trajectory data collected from ten subjects as they performed various upper-limb motor tasks. The data was used in the above-referenced manuscript to identify the motor primitives contributing to the observed motor patterns.",
 "asset_count": 488,
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json,collections,re;d=json.load(open('targets/physionet.json'))
t=[t for v in d.values() if isinstance(v,list) for t in v if t.get('id')=='culm'][0]
bysub=collections.defaultdict(list)
for f in t['files']:
  p=f['path']
  if '/' in p: s,n=p.split('/',1); bysub[s].append(n.replace('.csv',''))
  else: print('TOP',f)
for s in sorted(bysub): print(s,len(bysub[s]),' '.join(sorted(bysub[s])))
"
```

```
TOP {'path': 'csvFiles.zip', 'size': 13042146, 'sha256': 'a4208a36a0546dc6056cdb16e6f4c1fbb389c57f9870ae111e5c84392dddd7fd'}
S010 47 Bostonca01 Bostonca02 Bostonca03 Bostoncu02 Bostoncu03 Bostoncu04 Can01 Can02 Can03 Circle01 Circle02 Circle03 Circle04 Circle05 Ellipse01 Ellipse02 Ellipse03 Ellipse04 Ellipse05 Flower01 Flower02 Flower03 Flower04 Harvardca01 Harvardca02 Harvardca03 Harvardcu01 Harvardcu02 Harvardcu03 Planned01 Planned02 Randomness01 Randomness02 Randomness03 Spiral02 Spiral03 Spiral04 SuperMegaCloud01 SuperMegaCloud02 SuperMegaCloud04 SuperMegaCloud05 Triangle01 Triangle02 Triangle03 Triangle04 Unplanned01 Unplanned02
S011 62 Bostonca01 Bostonca02 Bostonca03 Bostoncu01 Bostoncu02 Bostoncu03 Can01 Can02 Can03 Circle01 Circle02 Circle03 Circle04 Ellipse01 Ellipse02 Ellipse03 Ellipse04 Ellipse05 Ellipse25-01 Ellipse25-02 Ellipse25-03 Ellipse25-04 Ellipse25-05 Ellipse45-01 Ellipse45-02 Ellipse45-03 Ellipse45-04 Ellipse45-05 Ellipse90-01 Ellipse90-02 Ellipse90-03 Ellipse90-04 Ellipse90-05 Flower02 Flower03 Flower04 Flower05 Harvardca01 Harvardca02 Harvardca03 Harvardcu01 Harvardcu02 Harvardcu03 Planned01 Planned02 Randomness01 Randomness02 Randomness03 Spiral01 Spiral02 Spiral03 Spiral04 SuperMegaCloud01 SuperMegaCloud02 SuperMegaCloud03 SuperMegaCloud04 Triangle01 Triangle02 Triangle03 Triangle04 Unplanned01 Unplanned02
S02 48 BostonCA01 BostonCA02 BostonCA03 BostonCU04 BostonCU05 BostonCU06 Can02 Can03 Can04 Can05 Circle01 Circle02 Circle03 Circle04 Ellipse01 Ellipse02 Ellipse03 Ellipse04 Ellipse05 Flower02 Flower03 Flower04 Flower05 HarvardCA01 HarvardCA02 HarvardCA03 HarvardCU04 HarvardCU05 HarvardCU06 Planned01 Planned02 Randomness01 Randomness02 Randomness03 Spiral01 Spiral02 Spiral03 Spiral04 SuperMegaCloud01 SuperMegaCloud02 SuperMegaCloud03 SuperMegaCloud04 Triangle01 Triangle02 Triangle04 Triangle05 Unplanned01 Unplanned02
S03 47 BostonCA01 BostonCA02 BostonCA03 BostonCU04 BostonCU05 BostonCU06 Can01 Can02 Can03 Circle01 Circle02 Circle03 Circle
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*.txt; cat paper/10.1038-s41598-018-29470-y.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper && pdftotext -layout 10.1038-s41598-018-29470-y.supp-41598_2018_29470_MOESM1_ESM.pdf - | head -400
```

```
/bin/bash: line 1: pdftotext: command not found
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b449905-929b-4f00-964a-3f93be80557b/tool-results/bt31kzxxg.txt"
}
```

```
1	71787 paper/10.1038-s41598-018-29470-y.txt
2	DOI: 10.1038/s41598-018-29470-y
3	Version: as served by europe_pmc
4	Source: europe_pmc (PMC6110807, open access JATS)
5	Stored: 2026-12-02
6	Extracted: JATS XML flattened
7	------------------------------------------------------------------------
8	Complex Upper-Limb Movements Are Generated by Combining Motor Primitives that Scale with the Movement Size
9	
10	## Abstract
11	
12	The hand trajectory of motion during the performance of one-dimensional point-to-point movements has been shown to be marked by motor primitives with a bell-shaped velocity profile. Researchers have investigated if motor primitives with the same shape mark also complex upper-limb movements. They have done so by analyzing the magnitude of the hand trajectory velocity vector. This approach has failed to identify motor primitives with a bell-shaped velocity profile as the basic elements underlying the generation of complex upper-limb movements. In this study, we examined upper-limb movements by analyzing instead the movement components defined according to a Cartesian coordinate system with axes oriented in the medio-lateral, antero-posterior, and vertical directions. To our surprise, we found out that a broad set of complex upper-limb movements can be modeled as a combination of motor primitives with a bell-shaped velocity profile defined according to the axes of the above-defined coordinate system. Most notably, we discovered that these motor primitives scale with the size of movement according to a power law. These results provide a novel key to the interpretation of brain and muscle synergy studies suggesting that human subjects use a scale-invariant encoding of movement patterns when performing upper-limb movements.
13	
14	## Introduction
15	
16	For over a century, researchers have attempted to identify simple principles that account for the generation of upper-limb movements in human subjects 1 , 2 . Observations gathered during the performanc
[... 638 more lines not kept]
```

**Agent calls Bash**

```bash
cd  curl -sL https://physionet.org/content/culm/1.0.0/ | python -c "
import sys,re,html
t=sys.stdin.read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
i=t.find('Abstract'); print(t[i:i+6000])
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sL -o $TMPDIR/p.html -w '%{http_code} %{size_download}\n' https://physionet.org/content/culm/1.0.0/; python - <<'E'
import re,html,os
t=open(os.environ['TMPDIR']+'/p.html').read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
print(len(t)); i=t.find('Abstract'); print(t[i:i+7000])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python - <<'E'
import re,html,os
t=open(os.environ['TMPDIR']+'/p.html').read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
print(t[:9558])
E
```

```
Complex Upper-Limb Movements v1.0.0 Version: 1.0.0 --> Menu Share About FAQs Explore Data View datasets Software View software Challenges View challenges Tutorials View tutorials Cancel Search Search PhysioNet Log in Share About FAQs Data View datasets Software View software Challenges View challenges Tutorials View tutorials Database Open Access Dataset Index 0 Complex Upper-Limb Movements Paolo Bonato Published Aug. 30, 2018 · Version 1.0.0 New Database Added: CULM (Aug. 30, 2018, midnight) The Complex Upper-Limb Movements database contains hand trajectory data from ten subjects undergoing writing tasks, used to model motor primitives. When using this resource, please cite the original publication: Jose Garcia Vivas Miranda, Jean-François Daneault, Gloria Vergara-Diaz, Ângelo Frederico Souza de Oliveira e Torres, Ana Paula Quixadá, Marcus de Lemos Fonseca, João Paulo Bomfim Cruz Vieira, Vitor Sotero dos Santos, Thiago Cruz da Figueiredo, Elen Beatriz Pinto, Norberto Peña & Paolo Bonato (2018). Complex Upper-Limb Movements Are Generated by Combining Motor Primitives that Scale with the Movement Size. Scientific Reports. 8(1). DOI:10.1038/s41598-018-29470-y. https://www.nature.com/articles/s41598-018-29470-y Please include the standard citation for PhysioNet: Cite Copy BibTeX Pollard, T., Moody, B. E., Lehman, L., Gow, B., Fernandes, C., Xie, C., Johnson, A., Mark, R. G., & Heldt, T. (2026). PhysioNet as a global platform for biomedical research. Nature Health. https://doi.org/10.1038/s44360-026-00096-z . Available from: https://pmc.ncbi.nlm.nih.gov/articles/PMC13641116/ @article{pollard_physionet_2026, title = {{PhysioNet} as a global platform for biomedical research}, volume = {1}, issn = {3005-0693}, url = {https://doi.org/10.1038/s44360-026-00096-z}, doi = {10.1038/s44360-026-00096-z}, abstract = {Twenty-five years after its first public repository was established, the PhysioNet resource for biomedical and clinical data has enabled tens of thousands of research 
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 3000 entries/fouke-2025/README.md; ls entries/fouke-2025/*.py && head -60 entries/fouke-2025/*.py
```

```
Tue Dec  8 12:32:14 UTC 2026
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
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import pandas as pd, fsspec, io, hashlib, zipfile
u="https://physionet.org/files/culm/1.0.0/S02/Ellipse01.csv"
b=fsspec.open(u,block_size=2**20).open().read()
print(hashlib.sha256(b).hexdigest()); print(b[:400].decode())
df=pd.read_csv(io.BytesIO(b),header=None); print(df.shape); print(df.describe())
f=fsspec.open("https://physionet.org/files/culm/1.0.0/csvFiles.zip",block_size=2**20).open()
z=zipfile.ZipFile(f); n=z.namelist(); print(len(n)); print(n[:20])
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'pandas'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q -p 3.12 venv 2>&1 | tail -2; . venv/bin/activate && uv pip install -q pandas numpy scipy fsspec aiohttp requests matplotlib jupyter nbformat nbclient ipykernel scikit-posthocs 2>&1 | tail -2; python -V; grep -n "python" entries/fouke-2025/entry.yaml
```

```
Python 3.12.16
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'E'
import pandas as pd, fsspec, io, hashlib, zipfile
u="https://physionet.org/files/culm/1.0.0/S02/Ellipse01.csv"
b=fsspec.open(u,block_size=2**20).open().read()
print(hashlib.sha256(b).hexdigest()); print(b[:400].decode())
df=pd.read_csv(io.BytesIO(b),header=None); print(df.shape); print(df.describe())
f=fsspec.open("https://physionet.org/files/culm/1.0.0/csvFiles.zip",block_size=2**20).open()
z=zipfile.ZipFile(f); n=z.infolist(); print(len(n)); print([(i.filename,i.file_size) for i in n[:20]])
E
```

```
0a256581c07b79429ac289fa90cb3db82fbdeb7b033bbf8fc6ddf725cc28656e
t;X;Y;Z
0.0083333;-0.36369;0.37104;0.79047
0.016667;-0.36353;0.37049;0.78975
0.025;-0.36352;0.37019;0.78917
0.033333;-0.3634;0.36969;0.78833
0.041667;-0.36333;0.3695;0.78774
0.05;-0.36314;0.3692;0.78697
0.058333;-0.3633;0.36888;0.78636
0.066667;-0.36331;0.3687;0.78587
0.075;-0.36324;0.36844;0.78555
0.083333;-0.36312;0.3681;0.78542
0.091667;-0.36307;0.36819;0.78533
0.1;-0.36314;0.36818;0.78539
0.10
(1388, 1)
              0
count      1388
unique     1388
top     t;X;Y;Z
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/miranda-2018 && cat > entries/miranda-2018/culm.py <<'E'
"""Loading for the Complex Upper-Limb Movements database (PhysioNet culm, version 1.0.0).

Miranda, Daneault, Vergara-Diaz et al. (2018), Scientific Reports 8, 12918,
doi:10.1038/s41598-018-29470-y.

Each csv file holds one subject and one trial of one task: a header `t;X;Y;Z` and, separated by
semicolons, time in seconds and the x, y and z coordinates in metres of one reflective marker
"utilized in each experiment to represent the hand trajectory of movement" (project page,
Files). Files are read whole into memory from the pinned version and checked against the
SHA-256 sums of the version's SHA256SUMS.txt; nothing is written to disk.

The task names come from the project page (Files): Ellipse, Triangle (pure frequency nu = 3),
Flower (nu = 4/3), SuperMegaCloud (nu = 4/5), Spiral (nu = 0), BostonCU, BostonCA, HarvardCU,
HarvardCA, Can, Randomness, Planned (with targets) and Unplanned (without targets). Circle and
the rotated ellipses of S011 are not in the paper.
"""

from __future__ import annotations

import hashlib
import io
import re
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd

SLUG, VERSION = "culm", "1.0.0"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"

# Project page, Files: file name prefix -> task of the paper.
TASK_OF_PREFIX = {
    "ellipse": "ellipse",
    "triangle": "pf3",
    "flower": "pf4_3",
    "supermegacloud": "pf4_5",
    "spiral": "pf0",
    "bostoncu": "boston_cu",
    "bostonca": "boston_ca",
    "harvardcu": "harvard_cu",
    "harvardca": "harvard_ca",
    "can": "can",
    "randomness": "random",
    "planned": "oned_targets",
    "unplanned": "oned_no_targets",
    "circle": "circle",
}
# The 13 tasks of Table S1, in its order.
TASKS = ["ellipse", "pf3", "pf4_3", "pf4_5", "pf0", "boston_cu", "boston_ca", "harvard_cu",
         "harvard_ca", "can", "random", "oned_targets", "oned_no_targets"]
TASK_LABEL = {
    "ellipse": "Ellipse", "pf3": "Pure freq nu=3", "pf4_3": "Pure freq nu=4/3",
    "pf4_5": "Pure freq nu=4/5", "pf0": "Pure freq nu=0", "boston_cu": "Boston cursive",
    "boston_ca": "Boston capitals", "harvard_cu": "Harvard cursive",
    "harvard_ca": "Harvard capitals", "can": "3D can of soda", "random": "3D random",
    "oned_targets": "1D with targets", "oned_no_targets": "1D without targets",
}


def file_list(checksums: dict | None = None) -> pd.DataFrame:
    """The version's SHA256SUMS.txt as a table: path, sha256, subject, name, prefix, task, index."""
    with fsspec.open(BASE + "SHA256SUMS.txt", block_size=2**20) as f:
        text = f.read().decode()
    rows = []
    for line in text.splitlines():
        if not line.strip():
            continue
        sha, path = line.split(maxsplit=1)
        row = {"path": path, "sha256": sha}
        m = re.fullmatch(r"(S\d+)/(.+)\.csv", path)
        if m:
            subject, name = m.groups()
            mm = re.fullmatch(r"([A-Za-z]+?)(\d+)?-?(\d+)", name)
            prefix = mm.group(1).lower() + (mm.group(2) or "")
            row.update(subject=subject, name=name, prefix=prefix,
                       task=TASK_OF_PREFIX.get(prefix), index=int(mm.group(3)))
        rows.append(row)
    return pd.DataFrame(rows), hashlib.sha256(text.encode()).hexdigest()


def read_bytes(path: str) -> bytes:
    with fsspec.open(BASE + path, block_size=2**20) as f:
        return f.read()


def read_trial(path: str, sha256: str) -> pd.DataFrame:
    """One csv file, checked against its SHA-256: columns t (s), x, y, z (m)."""
    data = read_bytes(path)
    got = hashlib.sha256(data).hexdigest()
    if got != sha256:
        raise ValueError(f"{path}: SHA-256 {got} differs from SHA256SUMS.txt {sha256}")
    df = pd.read_csv(io.BytesIO(data), sep=";")
    df.columns = [c.strip().lower() for c in df.columns]
    return df


def read_all(files: pd.DataFrame, workers: int = 8) -> dict[str, pd.DataFrame]:
    """Every csv file in `files`, by path."""
    csv = files[files.path.str.endswith(".csv")]
    with ThreadPoolExecutor(workers) as ex:
        out = ex.map(read_trial, csv.path, csv.sha256)
        return dict(zip(csv.path, out))
E
cd $TMPDIR && . venv/bin/activate && cd entries/miranda-2018 && python - <<'E'
import time,sys; t0=time.time()
import culm, numpy as np, pandas as pd, pickle, os
files,h=culm.file_list(); print(h, len(files))
print(files.groupby('prefix').size())
data=culm.read_all(files); print(time.time()-t0)
pickle.dump((files,data),open(os.environ['TMPDIR']+'/cache.pkl','wb'))
E
```

```
61fa2cf0071496489d567112ef5e03199e3e315f93d6250e2700b8b3e86cec9c 488
prefix
bostonca0          33
bostoncu0          27
can0               32
circle0            41
ellipse0           50
ellipse25           5
ellipse45           5
ellipse90           5
flower0            40
harvardca0         30
harvardcu0         30
planned0           20
randomness0        30
spiral0            39
supermegacloud0    40
triangle0          40
unplanned0         20
dtype: int64
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/mm = re.fullmatch(r"(\[A-Za-z\]+?)(\\d+)?-?(\\d+)", name)/mm = re.fullmatch(r"([A-Za-z]+)(\\d+-)?(\\d+)", name)/; s/prefix = mm.group(1).lower() + (mm.group(2) or "")/prefix = mm.group(1).lower() + (mm.group(2) or "").rstrip("-")/' culm.py && grep -n "fullmatch\|prefix =" culm.py; . $TMPDIR/venv/bin/activate; python - <<'E'
import pickle,os,numpy as np,pandas as pd, culm
files,data=pickle.load(open(os.environ['TMPDIR']+'/cache.pkl','rb'))
f2,_=culm.file_list()
print(f2.groupby(['prefix']).size())
rows=[]
for p,d in data.items():
    t=d.t.values; dt=np.diff(t)
    rows.append(dict(path=p,n=len(d),t0=t[0],dur=t[-1]-t[0],dtmed=np.median(dt),dtmin=dt.min(),dtmax=dt.max(),nan=int(d[['x','y','z']].isna().sum().sum()),
      xr=np.ptp(d.x),yr=np.ptp(d.y),zr=np.ptp(d.z),cols=','.join(d.columns)))
s=pd.DataFrame(rows).merge(f2,on='path')
print(s.cols.value_counts()); print(s[['n','dur','dtmed','dtmin','dtmax','nan']].describe().T)
print(s[s.dtmax>0.0084][['path','dtmax','dtmin','nan']].head(30))
pd.set_option('display.width',250)
print(s.groupby('prefix')[['dur','xr','yr','zr']].median())
s.to_pickle(os.environ['TMPDIR']+'/survey.pkl')
E
```

```
71:        m = re.fullmatch(r"(S\d+)/(.+)\.csv", path)
74:            mm = re.fullmatch(r"([A-Za-z]+)(\d+-)?(\d+)", name)
75:            prefix = mm.group(1).lower() + (mm.group(2) or "").rstrip("-")
prefix
bostonca          33
bostoncu          27
can               32
circle            41
ellipse           50
ellipse25          5
ellipse45          5
ellipse90          5
flower            40
harvardca         30
harvardcu         30
planned           20
randomness        30
spiral            39
supermegacloud    40
triangle          40
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; python - <<'E'
import pickle,os,numpy as np,pandas as pd, culm, hashlib, collections, zipfile, fsspec
files,data=pickle.load(open(os.environ['TMPDIR']+'/cache.pkl','rb'))
s=pd.read_pickle(os.environ['TMPDIR']+'/survey.pkl')
# exact duplicate content
c=collections.Counter(files.sha256); print('dup sha', [k for k,v in c.items() if v>1])
# timestamps vs i/120
dev=[]
for p,d in data.items():
    t=d.t.values; i=np.arange(len(t)); dev.append((p,np.abs(t-(i+1)/120).max(), t[0]))
dev=pd.DataFrame(dev,columns=['p','maxdev','t0']); print(dev.maxdev.describe()); print(dev.sort_values('maxdev').tail(5)); print(dev.t0.value_counts().head())
# near duplicates: compare first 600 samples of velocity of same-length files across all files
keys=list(data); X={}
for p in keys:
    d=data[p][['x','y','z']].values
    X[p]=d
sig={p:np.round(X[p][:200].ravel(),4).tobytes() for p in keys}
cc=collections.Counter(sig.values()); print('dup first200', [[p for p in keys if sig[p]==k] for k,v in cc.items() if v>1])
# same position at several samples across files
lens=collections.defaultdict(list)
for p in keys: lens[len(X[p])].append(p)
for L,ps in lens.items():
    if len(ps)>1:
        for i in range(len(ps)):
            for j in range(i+1,len(ps)):
                a,b=X[ps[i]],X[ps[j]]
                da,db=np.diff(a,axis=0).ravel(),np.diff(b,axis=0).ravel()
                r=np.corrcoef(da,db)[0,1]
                if r>0.9: print('near dup',ps[i],ps[j],r)
print(s[s.subject=='S07'][s.prefix.str.startswith('boston')][['name','dur','xr','yr','zr']])
print(s[s.prefix.str.startswith('boston')].groupby(['prefix'])[['dur','xr','yr']].describe().T)
E
```

```
<stdin>:29: UserWarning: Boolean Series key will be reindexed to match DataFrame index.
dup sha []
count    487.000000
mean       0.000608
std        0.001286
min        0.000033
25%        0.000033
50%        0.000333
75%        0.000333
max        0.005000
Name: maxdev, dtype: float64
                       p  maxdev        t0
217    S04/Planned02.csv   0.005  0.008333
155    S07/Planned01.csv   0.005  0.008333
28     S05/Planned02.csv   0.005  0.008333
12     S05/Planned01.csv   0.005  0.008333
34   S05/Unplanned01.csv   0.005  0.008333
t0
0.008333    487
Name: count, dtype: int64
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> culm.py <<'E'


# ---------------------------------------------------------------------------------------------
# The element pipeline (Methods, Data Processing; claims file, opening comment).

FS = 120.0          # Hz, Supplementary Information page 2 ("120 Hz ... the sampling rate of the
                    # actual recordings"); the files' time column steps by 1/120 s.
CUTOFF_HZ = 10.0    # Methods, Data Processing: "low-pass filter with cut-off frequency equal to 10 Hz"

# Methods, Data Processing: minimum displacement (m) and duration (s) per task; minimum
# velocity 1 cm/s for all tasks.
MIN_VEL = 0.01
THRESHOLDS = {t: (0.005, 0.100) for t in ["ellipse", "pf3", "pf4_3", "pf4_5", "pf0", "boston_cu",
                                         "boston_ca", "harvard_cu", "harvard_ca", "circle"]}
THRESHOLDS.update({"can": (0.003, 0.100), "random": (0.003, 0.100),
                   "oned_targets": (0.02, 0.200), "oned_no_targets": (0.02, 0.200)})


def lowpass(pos: np.ndarray, order: int = 4) -> np.ndarray:
    """Zero-phase Butterworth low-pass at 10 Hz along axis 0. The design is open (claims O1):
    order 4 is the standard reading, order 2 the variant."""
    from scipy.signal import butter, filtfilt
    b, a = butter(order, CUTOFF_HZ / (FS / 2))
    return filtfilt(b, a, pos, axis=0)


def velocity(pos: np.ndarray, method: str = "central") -> np.ndarray:
    """Velocity (m/s) along axis 0. Central difference (MATLAB gradient) is the standard choice
    (claims O2); `forward` is the variant."""
    if method == "central":
        return np.gradient(pos, 1 / FS, axis=0)
    v = np.diff(pos, axis=0) * FS
    return np.vstack([v, v[-1:]])


def hoff_profile(n: int, D: float, tf: float) -> np.ndarray:
    """Equation 5 (Equation S1) sampled at n equally spaced times from 0 to tf."""
    t = np.linspace(0, tf, n)
    return D * (30 * t**4 / tf**5 - 60 * t**3 / tf**4 + 30 * t**2 / tf**3)


def elements(p: np.ndarray, v: np.ndarray) -> list[tuple[int, int]]:
    """Segments between consecutive zero crossings of one axis' velocity. The incomplete
    segments before the first and after the last crossing are dropped (claims O5, a standard
    choice). Each segment runs from the sample after a crossing to the sample of the next."""
    s = np.sign(v)
    cross = np.flatnonzero(s[:-1] * s[1:] <= 0) + 1   # first sample of each new sign run
    cross = cross[np.diff(np.r_[-2, cross]) > 1] if len(cross) else cross
    return [(a, b) for a, b in zip(cross[:-1], cross[1:])]


def element_table(df: pd.DataFrame, task: str, axes: tuple[str, ...], order: int = 4,
                  vel_method: str = "central") -> pd.DataFrame:
    """All elements of one trial on the given axes, before the thresholds: axis, start, n,
    D (m), tf (s), vmean (mean |v|, m/s), vpeak (m/s), r (Pearson r of |v| with Equation 5),
    K = tf^6 / (60 D)^2 (Equation 4 solved for K, D in m)."""
    pos = lowpass(df[list(axes)].to_numpy(float), order)
    vel = velocity(pos, vel_method)
    rows = []
    for k, ax in enumerate(axes):
        p, v = pos[:, k], vel[:, k]
        for a, b in elements(p, v):
            seg = np.abs(v[a:b + 1])
            n = len(seg)
            D = abs(p[b] - p[a])
            tf = (n - 1) / FS
            if n < 3 or D == 0:
                continue
            prof = hoff_profile(n, D, tf)
            r = np.corrcoef(seg, prof)[0, 1]
            rows.append((ax, a, n, D, tf, seg.mean(), seg.max(), r))
    out = pd.DataFrame(rows, columns=["axis", "start", "n", "D", "tf", "vmean", "vpeak", "r"])
    out["K"] = out.tf**6 / (60 * out.D) ** 2
    return out


def keep(el: pd.DataFrame, task: str, vel_rule: str = "mean") -> pd.Series:
    """Methods, Data Processing thresholds. The 1 cm/s minimum is applied to the mean absolute
    velocity (`mean`) or to the peak (`peak`); the paper does not say which (claims O4)."""
    dmin, tmin = THRESHOLDS[task]
    vel = el.vmean if vel_rule == "mean" else el.vpeak
    return (el.D >= dmin) & (el.tf >= tmin) & (vel >= MIN_VEL)


def scaling(el: pd.DataFrame) -> tuple[float, float, float]:
    """Slope and Pearson r of log10 mean |v| on log10 D over the elements, and the element count."""
    x, y = np.log10(el.D.to_numpy()), np.log10(el.vmean.to_numpy())
    if len(x) < 3:
        return np.nan, np.nan, len(x)
    slope = np.polyfit(x, y, 1)[0]
    return slope, np.corrcoef(x, y)[0, 1], len(x)
E
python -c "import ast;ast.parse(open('culm.py').read())"
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; python - <<'E'
import pickle,os,numpy as np,pandas as pd, culm, time
files,data=pickle.load(open(os.environ['TMPDIR']+'/cache.pkl','rb'))
f2,_=culm.file_list(); f2=f2.dropna(subset=['task'])
AX={'2d':('x','y'),'3d':('x','y','z'),'1d':('y',)}
def axes(task): return AX['3d'] if task in('can','random') else AX['1d'] if task.startswith('oned') else AX['2d']
t0=time.time(); res=[]
for _,r in f2.iterrows():
    if r.task=='circle' or r.prefix.startswith('ellipse') and r.prefix!='ellipse': continue
    el=culm.element_table(data[r.path],r.task,axes(r.task)); el['subject']=r.subject; el['task']=r.task; el['file']=r['name']
    el['keep']=culm.keep(el,r.task); res.append(el)
E=pd.concat(res); print(time.time()-t0, len(E))
E.to_pickle(os.environ['TMPDIR']+'/el.pkl')
k=E[E.keep]
g=k.groupby(['task','subject'])
per=pd.DataFrame({'r':g.r.mean(),'n':g.size(),'K':g.K.mean()})
sc=g.apply(lambda d: pd.Series(culm.scaling(d),index=['slope','rr','ne']))
per=per.join(sc)
pd.set_option('display.width',250)
print(per.groupby('task').agg(['mean','std']).round(3))
E
```

```
4.203939437866211 48573
                     r               n  ...              ne         
                  mean    std     mean  ...    std     mean      std
task                                    ...                         
boston_ca        0.795  0.036  158.400  ...  0.055  158.400   32.657
boston_cu        0.849  0.034  126.444  ...  0.053  126.444   10.537
can              0.754  0.062  148.900  ...  0.007  148.900   31.642
ellipse          0.805  0.051  112.500  ...  0.037  112.500   35.507
harvard_ca       0.732  0.081  194.500  ...  0.089  194.500   35.422
harvard_cu       0.821  0.048  144.800  ...  0.081  144.800   12.621
oned_no_targets  0.131  0.136   92.100  ...  0.195   92.100    4.701
oned_targets     0.832  0.027   93.500  ...  0.030   93.500    3.567
pf0              0.849  0.042  380.300  ...  0.044  380.300   35.665
pf3              0.824  0.029   84.700  ...  0.051   84.700    5.579
pf4_3            0.837  0.047  250.900  ...  0.017  250.900   13.739
pf4_5            0.871  0.048  413.100  ...  0.023  413.100   26.057
random           0.825  0.031  422.900  ...  0.020  422.900  142.460

[13 rows x 12 columns]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; python - <<'E'
import pickle,os,numpy as np,pandas as pd, culm
E=pd.read_pickle(os.environ['TMPDIR']+'/el.pkl')
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
for vr in ['mean','peak']:
  k=E[culm.keep(E,'ellipse',vr) if False else E.keep] if vr=='mean' else E[[culm.keep(d,t,'peak').all() if False else True for d,t in [(None,None)]]*0+[True]*len(E)]
E2=[]
for t,d in E.groupby('task'):
    d=d.copy(); d['keep_peak']=culm.keep(d,t,'peak'); E2.append(d)
E=pd.concat(E2)
for col in ['keep','keep_peak']:
    k=E[E[col]]; g=k.groupby(['task','subject'])
    per=pd.DataFrame({'r':g.r.mean(),'rmed':g.r.median(),'K':g.K.mean()}).join(g.apply(lambda d: pd.Series(culm.scaling(d),index=['slope','rr','ne'])))
    print(col); print(per.groupby('task').agg(['mean','std']).round(3).reindex(culm.TASKS))
E
```

```
keep
                     r          rmed             K         slope            rr              ne         
                  mean    std   mean    std   mean    std   mean    std   mean    std     mean      std
task                                                                                                   
ellipse          0.805  0.051  0.850  0.043  1.203  1.171  0.640  0.120  0.939  0.037  112.500   35.507
pf3              0.824  0.029  0.898  0.046  0.245  0.440  0.573  0.123  0.902  0.051   84.700    5.579
pf4_3            0.837  0.047  0.893  0.041  0.026  0.023  0.752  0.095  0.945  0.017  250.900   13.739
pf4_5            0.871  0.048  0.914  0.038  0.013  0.019  0.671  0.083  0.940  0.023  413.100   26.057
pf0              0.849  0.042  0.908  0.037  0.085  0.072  0.650  0.103  0.911  0.044  380.300   35.665
boston_cu        0.849  0.034  0.938  0.015  0.005  0.008  0.611  0.045  0.809  0.053  126.444   10.537
boston_ca        0.795  0.036  0.912  0.036  0.005  0.007  0.691  0.083  0.836  0.055  158.400   32.657
harvard_cu       0.821  0.048  0.924  0.032  0.024  0.061  0.587  0.102  0.755  0.081  144.800   12.621
harvard_ca       0.732  0.081  0.864  0.074  0.029  0.043  0.666  0.106  0.777  0.089  194.500   35.422
can              0.754  0.062  0.858  0.052  0.010  0.011  0.666  0.023  0.957  0.007  148.900   31.642
random           0.825  0.031  0.928  0.015  0.000  0.000  0.668  0.059  0.910  0.020  422.900  142.460
oned_targets     0.832  0.027  0.898  0.021  0.018  0.017  0.581  0.044  0.921  0.030   93.500    3.567
oned_no_targets  0.131  0.136  0.087  0.169  1.386  1.000  0.163  0.103  0.281  0.195   92.100    4.701
keep_peak
                     r          rmed             K         slope            rr              ne         
                  mean    std   mean    std   mean    std   mean    std   mean    std     mean      std
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 655,1174p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b449905-929b-4f00-964a-3f93be80557b/tool-results/bt31kzxxg.txt | tr '\n' ' ' | fold -w 250
```

```
0.40  1.8E-3  Pure Freq =3      2.4E-4  0.04  0.51  0.60  0.02  0.65  0.15  0.04  0.05  0.51  3.3E-3  Pure Freq =4/3        0.08  2.2E-3  1.4E-3  0.17  1.2E-3  0.02  0.09  0.07  2.1E-5  5E-10  Pure Freq , =4/5          0.17  0.14  0.70  0.12  0.56
  0.95  0.95  8.5E-3  1.8E-6  Pure Freq =0            0.90  0.08  0.84  0.43  0.15  0.19  0.19  3.9E-4  Boston Cursive Letters              0.06  0.95  0.36  0.12  0.15  0.24  6.1E-4  Boston Capital Letters                0.05  0.33  0.74  0.65  2.7
E-3  3.3E-7  Harvard Cursive Letters                  0.33  0.10  0.14  0.27  7.6E-4  Harvard Capital Letters                    0.51  0.60  0.04  2.1E-5  3D Can of Soda                      0.90  7.1E-3  1.4E-6  3D Random Movements                  
      0.01  2.4E-6  1D with Targets                          0.02  1D without Targets                              Table S1.  Results of Conover post-hoc tests comparing the correlation coefficients estimated for different tasks (Friedman chi-squared
=71.67, df=13,  p=3.95E-10). The correlation coefficients were computed to assess if the movement elements for each task obeyed Equation S1. The cells highlighted in  yellow are those for which the test identified a significant difference.         ==
= page 12 === 12      2    3    4      5      W and Z  Median value of  the difference  p-value  x-axis vs. y-axis  Ellipse  W=10, Z=-3.53   11 %  3.9 E-4 **  Pure Freq =3  W=44, Z= -2.26  NA  2.3 E-2  Pure Freq =4/3  W=4, Z= -3.75  4 %  1.6 E-4 **
  Pure Freq , =4/5  W=46, Z= -2.15  NA  3.0 E-2  Pure Freq =0  W=76, Z= -1.06  NA  0.28  Boston Cursive Letters  W=111, Z= 0.21  NA  6.7 E-2  Boston Capital Letters  W=56, Z= -1.81  NA  0.82  Harvard Cursive Letters  W=135, Z= 1.10  NA  0.60  Harva
rd Capital Letters  W=119, Z= 0.50  NA  0.26    Table S2.  Results of the Wilcoxon tests (W - sum of the signed ranks; Z - z-score for the test) for  dependent samples performed to compare the velocity profiles of the x- and y-axis movement el
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; python - <<'E'
import pickle,os,numpy as np,pandas as pd, culm
files,data=pickle.load(open(os.environ['TMPDIR']+'/cache.pkl','rb'))
f2,_=culm.file_list(); f2=f2[f2.prefix.isin(['bostonca','bostoncu','harvardca','harvardcu'])]
rows=[]
for _,r in f2.iterrows():
    z=culm.lowpass(data[r.path][['z']].to_numpy())[:,0]
    base=np.percentile(z,10); up=z>base+0.005
    lifts=np.sum(np.diff(up.astype(int))==1)
    rows.append((r.subject,r['name'],r.prefix,lifts,len(z)/120))
d=pd.DataFrame(rows,columns=['s','name','prefix','lifts','dur'])
print(d[d.s!='S07'].groupby('prefix').lifts.describe())
print(d[d.s=='S07'])
E
```

```
count       mean       std  min  25%   50%   75%   max
prefix                                                           
bostonca    27.0   8.000000  1.709701  5.0  7.0   8.0   9.5  11.0
bostoncu    27.0   2.407407  1.525659  0.0  1.5   2.0   3.0   6.0
harvardca   27.0  12.000000  3.833055  5.0  9.5  11.0  15.0  18.0
harvardcu   27.0   1.333333  0.620174  1.0  1.0   1.0   1.5   3.0
      s         name     prefix  lifts        dur
36  S07  Harvardca03  harvardca      5   8.566667
37  S07   Bostonca05   bostonca      1   4.741667
38  S07   Bostonca03   bostonca      6   6.550000
39  S07  Harvardcu02  harvardcu      1   6.400000
40  S07  Harvardcu03  harvardcu      1   5.391667
41  S07   Bostonca02   bostonca      6   7.333333
42  S07   Bostonca01   bostonca      8   7.166667
43  S07   Bostonca04   bostonca      2   6.866667
44  S07  Harvardca02  harvardca      7   8.250000
45  S07  Harvardcu01  harvardcu      1   6.308333
46  S07  Harvardca01  harvardca      8  11.191667
47  S07   Bostonca06   bostonca      2   6.116667
```

**Agent calls Bash**

```bash
cat >> culm.py <<'E'


# ---------------------------------------------------------------------------------------------
# Trials, axes and readings.

# The dataset's columns against the paper's axes. The paper's x is medio-lateral and y
# antero-posterior (Methods, Experimental Procedures). In the files the ruler movements, which
# the paper says are "in the x-direction" (Results, One-Dimensional Movements, paragraph 1),
# run along the column Y, and words are written along Y: the files' Y is the paper's x and the
# files' X the paper's y (shown in the notebook, finding `axes-swapped`).
PAPER_X, PAPER_Y, PAPER_Z = "y", "x", "z"


def task_axes(task: str) -> tuple[str, ...]:
    """Axes of the element pipeline: x and y for the two-dimensional tasks (Results, Drawing
    Ellipses, paragraph 3; Table S2), x, y and z for the three-dimensional tasks (Results,
    Three-Dimensional Movements; Table S3), x alone for the one-dimensional tasks (Results,
    One-Dimensional Movements, paragraph 1). Given as the files' columns."""
    if task in ("can", "random"):
        return (PAPER_X, PAPER_Y, PAPER_Z)
    if task.startswith("oned"):
        return (PAPER_X,)
    return (PAPER_X, PAPER_Y)


def trials(files: pd.DataFrame, s07_boston: str = "relabel") -> pd.DataFrame:
    """The trials of the 13 tasks. S07 has six files named Bostonca and none named Bostoncu;
    Bostonca04 to 06 have the pen lifts of cursive writing (finding `s07-boston-labels`).
    `relabel` (the assumption) takes them as Boston cursive, `drop` leaves S07 out of both
    Boston tasks."""
    t = files.dropna(subset=["task"])
    t = t[t.task.isin(TASKS)].copy()
    s07 = (t.subject == "S07") & (t.prefix == "bostonca")
    if s07_boston == "relabel":
        t.loc[s07 & (t["index"] >= 4), "task"] = "boston_cu"
    else:
        t = t[~(t.subject == "S07") | ~t.task.isin(["boston_ca", "boston_cu"])]
    return t.reset_index(drop=True)


def all_elements(data: dict, tr: pd.DataFrame, order: int = 4, vel_method: str = "central",
                 axes_of=task_axes) -> pd.DataFrame:
    """Element tables of every trial, with subject, task, file, and the two threshold rules."""
    out = []
    for r in tr.itertuples():
        el = element_table(data[r.path], r.task, axes_of(r.task), order, vel_method)
        el["subject"], el["task"], el["file"] = r.subject, r.task, r.name
        el["keep_mean"] = keep(el, r.task, "mean")
        el["keep_peak"] = keep(el, r.task, "peak")
        out.append(el)
    return pd.concat(out, ignore_index=True)


def per_subject(el: pd.DataFrame, vel_rule: str = "mean") -> pd.DataFrame:
    """Per subject and task: element count, mean and median shape r (claims O6 a and b), mean K
    (D in m), and the slope and r of the log-log regression over all the task's elements."""
    k = el[el[f"keep_{vel_rule}"]]
    rows = []
    for (task, subject), d in k.groupby(["task", "subject"]):
        slope, rr, n = scaling(d)
        rows.append(dict(task=task, subject=subject, n=n, r_mean=d.r.mean(), r_median=d.r.median(),
                         K=d.K.mean(), slope=slope, reg_r=rr))
    return pd.DataFrame(rows)


def group(per: pd.DataFrame, cols=("r_mean", "r_median", "slope", "reg_r", "K")) -> pd.DataFrame:
    """Mean and SD over subjects, by task, in Table S1 order."""
    g = per.groupby("task")[list(cols)].agg(["mean", "std"])
    g.insert(0, ("n_subjects", ""), per.groupby("task").size())
    return g.reindex([t for t in TASKS if t in g.index])


def profiles(el: pd.DataFrame, npts: int = 20) -> np.ndarray:
    """Not used for elements themselves: see `element_profiles`."""
    raise NotImplementedError


def element_profiles(data: dict, tr: pd.DataFrame, vel_rule: str = "mean", order: int = 4,
                     npts: int = 20) -> pd.DataFrame:
    """Amplitude-normalized |v| of every retained element (|v| / max |v|), sampled at `npts`
    points of normalized time, at the midpoints (i + 0.5) / npts (claims O9; the midpoints, a
    standard choice, avoid the zeros at the ends). One row per element: subject, task, axis,
    then the profile."""
    grid = (np.arange(npts) + 0.5) / npts
    rows = []
    for r in tr.itertuples():
        axes = task_axes(r.task)
        pos = lowpass(data[r.path][list(axes)].to_numpy(float), order)
        vel = velocity(pos)
        el = element_table(data[r.path], r.task, axes, order)
        el = el[keep(el, r.task, vel_rule)]
        for e in el.itertuples():
            k = axes.index(e.axis)
            seg = np.abs(vel[e.start:e.start + e.n, k])
            prof = np.interp(grid, np.linspace(0, 1, e.n), seg / seg.max())
            rows.append((r.subject, r.task, e.axis, *prof))
    return pd.DataFrame(rows, columns=["subject", "task", "axis", *range(npts)])
E
python -c "import ast;ast.parse(open('culm.py').read())"
```

```
(Bash completed with no output)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/miranda-2018/culm.py",
 "old_string": "def profiles(el: pd.DataFrame, npts: int = 20) -> np.ndarray:\n    \"\"\"Not used for elements themselves: see `element_profiles`.\"\"\"\n    raise NotImplementedError\n\n\n",
 "new_string": ""
}
```

```
The file entries/miranda-2018/culm.py has been updated successfully.
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; python - <<'E'
import pickle,os,numpy as np,pandas as pd, culm,time
from scipy import stats
files,data=pickle.load(open(os.environ['TMPDIR']+'/cache.pkl','rb'))
f2,_=culm.file_list(); tr=culm.trials(f2)
print(tr.groupby(['task','subject']).size().unstack())
t0=time.time(); E=culm.all_elements(data,tr); print(time.time()-t0)
per=culm.per_subject(E); pd.set_option('display.width',250); print(culm.group(per).round(3))
# friedman / conover
M=per.pivot(index='subject',columns='task',values='r_mean')[culm.TASKS]
print(stats.friedmanchisquare(*[M[c] for c in M]))
import scikit_posthocs as sp
P=sp.posthoc_conover_friedman(M.to_numpy(),p_adjust=None); P.index=P.columns=culm.TASKS
print(P['oned_no_targets'].round(5))
E
```

```
subject          S010  S011  S02  S03  S04  S05  S06  S07  S08  S09
task                                                               
boston_ca           3     3    3    3    3    3    3    3    3    3
boston_cu           3     3    3    3    3    3    3    3    3    3
can                 3     3    4    3    3    3    3    3    4    3
ellipse             5     5    5    5    5    5    5    5    5    5
harvard_ca          3     3    3    3    3    3    3    3    3    3
harvard_cu          3     3    3    3    3    3    3    3    3    3
oned_no_targets     2     2    2    2    2    2    2    2    2    2
oned_targets        2     2    2    2    2    2    2    2    2    2
pf0                 3     4    4    4    4    4    4    4    4    4
pf3                 4     4    4    4    4    4    4    4    4    4
pf4_3               4     4    4    4    4    4    4    4    4    4
pf4_5               4     4    4    4    4    4    4    4    4    4
random              3     3    3    3    3    3    3    3    3    3
2.812997579574585
                n_subjects r_mean         ...             K       
                             mean    std  ...    std   mean    std
task                                      ...                     
ellipse                 10  0.805  0.051  ...  0.037  1.203  1.171
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/venv/bin/activate; python - <<'E'
import pickle,os,numpy as np,pandas as pd, culm,time
from scipy import stats
files,data=pickle.load(open(os.environ['TMPDIR']+'/cache.pkl','rb'))
f2,_=culm.file_list(); tr=culm.trials(f2)
# fig1b
def pl_slope(df,axes):
    p=culm.lowpass(df[list(axes)].to_numpy(float)); v=np.gradient(p,1/120,axis=0); a=np.gradient(v,1/120,axis=0)
    sp=np.linalg.norm(v,axis=1)
    if len(axes)==2: cr=np.abs(v[:,0]*a[:,1]-v[:,1]*a[:,0])
    else: cr=np.linalg.norm(np.cross(v,a),axis=1)
    R=sp**3/cr; ok=(sp>0)&(cr>0)&np.isfinite(R)
    return np.polyfit(np.log10(R[ok]),np.log10(sp[ok]),1)[0]
rows=[]
for r in tr[tr.task=='ellipse'].itertuples():
    rows.append((r.subject,r.index,pl_slope(data[r.path],('y','x')),pl_slope(data[r.path],('y','x','z')), np.ptp(data[r.path].y)))
d=pd.DataFrame(rows,columns=['s','i','xy','xyz','yr']); print(d.pivot(index='s',columns='i',values='xy').round(3)); print(d[['xy','xyz']].median())
print(d.pivot(index='s',columns='i',values='yr').round(3))
E
```

```
Tue Dec  8 12:37:49 UTC 2026
i       1.0    2.0    3.0    4.0    5.0
s                                      
S010  0.372  0.408  0.411  0.355  0.247
S011  0.480  0.381  0.380  0.347  0.431
S02   0.307  0.309  0.291  0.275  0.239
S03   0.409  0.406  0.432  0.253  0.223
S04   0.261  0.331  0.251  0.341  0.283
S05   0.384  0.765  0.624  0.830  0.808
S06   0.318  0.285  0.435  0.534  0.392
S07   0.497  0.372  0.353  0.435  0.362
S08   0.410  0.294  0.201  0.255  0.208
S09   0.514  0.361  0.171  0.274  0.321
xy     0.357981
xyz    0.419942
dtype: float64
i       1.0    2.0    3.0    4.0    5.0
s                                      
S010  0.019  0.039  0.082  0.158  0.340
S011  0.018  0.038  0.076  0.162  0.336
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; python - <<'E'
import pickle,os,numpy as np,pandas as pd, culm,time
files,data=pickle.load(open(os.environ['TMPDIR']+'/cache.pkl','rb'))
f2,_=culm.file_list(); tr=culm.trials(f2)
E=culm.all_elements(data,tr)
per=culm.per_subject(E); pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
print(culm.group(per).round(3).to_string())
print(per[per.task=='ellipse'][['subject','K','n']])
# ruler mark spacing check: dwell positions in planned
for r in tr[tr.task=='oned_targets'].head(2).itertuples():
    p=culm.lowpass(data[r.path][['y']].to_numpy())[:,0]; v=np.gradient(p,1/120)
    still=np.abs(v)<0.01
    # segments of stillness
    idx=np.flatnonzero(np.diff(still.astype(int))!=0)
    pos=[]
    seg=np.split(np.arange(len(p)),idx+1)
    for s in seg:
        if still[s[0]] and len(s)>30: pos.append(p[s].mean())
    pos=np.array(pos); print(r.path,len(pos), np.round(np.sort(pos)*100,1))
    d=np.diff(np.sort(pos))*100; print(np.round(d,2))
E
```

```
n_subjects r_mean        r_median         slope         reg_r             K       
                             mean    std     mean    std   mean    std   mean    std   mean    std
task                                                                                              
ellipse                 10  0.805  0.051    0.850  0.043  0.640  0.120  0.939  0.037  1.203  1.171
pf3                     10  0.824  0.029    0.898  0.046  0.573  0.123  0.902  0.051  0.245  0.440
pf4_3                   10  0.837  0.047    0.893  0.041  0.752  0.095  0.945  0.017  0.026  0.023
pf4_5                   10  0.871  0.048    0.914  0.038  0.671  0.083  0.940  0.023  0.013  0.019
pf0                     10  0.849  0.042    0.908  0.037  0.650  0.103  0.911  0.044  0.085  0.072
boston_cu               10  0.845  0.034    0.938  0.014  0.610  0.042  0.812  0.051  0.004  0.008
boston_ca               10  0.796  0.037    0.912  0.036  0.685  0.088  0.834  0.054  0.005  0.007
harvard_cu              10  0.821  0.048    0.924  0.032  0.587  0.102  0.755  0.081  0.024  0.061
harvard_ca              10  0.732  0.081    0.864  0.074  0.666  0.106  0.777  0.089  0.029  0.043
can                     10  0.754  0.062    0.858  0.052  0.666  0.023  0.957  0.007  0.010  0.011
random                  10  0.825  0.031    0.928  0.015  0.668  0.059  0.910  0.020  0.000  0.000
oned_targets            10  0.832  0.027    0.898  0.021  0.581  0.044  0.921  0.030  0.018  0.017
oned_no_targets         10  0.131  0.136    0.087  0.169  0.163  0.103  0.281  0.195  1.386  1.000
   subject         K    n
30    S010  0.415677   96
31    S011  0.553169  102
32     S02  0.329443  213
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; python - <<'E'
import pickle,os,numpy as np,pandas as pd, culm,time
files,data=pickle.load(open(os.environ['TMPDIR']+'/cache.pkl','rb'))
f2,_=culm.file_list(); tr=culm.trials(f2)
E=culm.all_elements(data,tr); E.to_pickle(os.environ['TMPDIR']+'/E.pkl')
k=E[E.keep_mean]
pd.set_option('display.width',250)
print(k[k.task=='ellipse'].groupby('subject')[['D','tf','vmean','K']].median())
print(k.groupby(['subject','task']).K.mean().unstack().round(5).T)
# ellipse extents
for r in tr[tr.task=='ellipse'].itertuples():
    y=data[r.path].y.values; x=data[r.path].x.values
    if r.subject in('S05','S02','S09'): print(r.subject,r.index, np.round(np.percentile(y,98)-np.percentile(y,2),3), np.round(np.percentile(x,98)-np.percentile(x,2),3), len(y)/120)
E
```

```
D        tf     vmean         K
subject                                        
S010     0.038386  1.129167  0.042126  0.208118
S011     0.037979  1.087500  0.039578  0.318336
S02      0.038132  0.866667  0.056549  0.041519
S03      0.038298  1.308333  0.040618  0.562145
S04      0.059559  1.695833  0.037145  1.846179
S05      0.042491  0.258333  0.187682  0.000024
S06      0.042350  1.008333  0.052114  0.102380
S07      0.041378  1.416667  0.031237  0.646763
S08      0.075381  1.333333  0.042912  0.485786
S09      0.039835  1.416667  0.041210  0.446997
subject             S010     S011      S02  ...      S07      S08      S09
task                                        ...                           
boston_ca        0.00135  0.00010  0.01909  ...  0.00090  0.00031  0.00210
boston_cu        0.00022  0.00061  0.00161  ...  0.00061  0.00146  0.00956
can              0.03861  0.00972  0.00769  ...  0.00020  0.00308  0.00422
ellipse          0.41568  0.55317  0.32944  ...  2.85725  1.44776  1.35070
harvard_ca       0.00149  0.00082  0.03866  ...  0.00558  0.00356  0.00273
harvard_cu       0.00085  0.00009  0.00697  ...  0.00067  0.00048  0.01262
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; python - <<'E'
import pickle,os,numpy as np,pandas as pd, culm
s=pd.read_pickle(os.environ['TMPDIR']+'/survey.pkl')
f2,_=culm.file_list(); tr=culm.trials(f2)
s=s[['path','dur','dtmin','dtmax']].merge(tr[['path','subject','task']],on='path')
pd.set_option('display.width',250)
print(s.groupby(['task','subject']).dur.median().unstack().round(1).to_string())
print(s.groupby('subject')[['dtmin','dtmax']].agg(['min','max']))
E
```

```
subject           S010   S011    S02    S03    S04    S05    S06    S07    S08    S09
task                                                                                 
boston_ca          7.4    5.9   12.4   16.0   12.8    4.6   13.1    7.2    7.9   10.3
boston_cu          6.0    4.6    5.9    8.1   10.8    5.2    7.2    6.1    5.6    8.7
can               13.4   12.4   12.2   11.5    7.4   11.9   10.8    5.2    7.1    8.6
ellipse           13.3   12.8   21.7   16.1   20.1    3.0   10.9   16.6   17.4   16.7
harvard_ca         8.3    8.5   20.4   27.2   26.1    7.3   22.0    8.6   12.6   13.5
harvard_cu         6.3    5.7   10.0   11.4   14.1    5.6    7.7    6.3    6.5    9.3
oned_no_targets  103.5  102.4  114.1  104.3  102.9  101.8  102.9  103.0  103.1  102.6
oned_targets     123.7  122.4  110.2  113.3  105.0  112.3  113.8  128.6  113.4  116.0
pf0               35.7   24.7   39.2   42.1   34.1   14.7   42.4   33.3   38.2   47.3
pf3               11.6    7.9    9.9   19.1   13.3    4.0   12.2   17.1   14.5   11.2
pf4_3             17.1   16.4   20.6   27.1   20.1    9.3   25.1   14.3   20.3   21.0
pf4_5             24.1   17.7   29.1   39.6   27.0   13.0   30.6   28.7   31.6   27.2
random            17.1   16.1   16.1   17.3   17.0   17.2   17.4   16.7   16.7   16.4
        dtmin           dtmax      
          min     max     min   max
subject                            
S010      0.0  0.0083  0.0084  0.01
S011      0.0  0.0083  0.0084  0.01
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/py2nb.py <<'E'
"""Convert a `# %%` script to a notebook. `# %% md` starts a markdown cell; `# %% tags=a,b` a code cell with tags."""
import sys, nbformat, re
src = open(sys.argv[1]).read()
nb = nbformat.v4.new_notebook()
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
for block in re.split(r"^# %%", src, flags=re.M)[1:]:
    head, _, body = block.partition("\n")
    head = head.strip(); body = body.strip("\n")
    if head.startswith("md"):
        text = "\n".join(l[2:] if l.startswith("# ") else l.lstrip("#") for l in body.splitlines())
        nb.cells.append(nbformat.v4.new_markdown_cell(text))
    else:
        c = nbformat.v4.new_code_cell(body)
        m = re.search(r"tags=(\S+)", head)
        if m: c.metadata["tags"] = m.group(1).split(",")
        nb.cells.append(c)
nbformat.write(nb, sys.argv[2])
E
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
date -u; grep -n "seed\|zlib" -r entries/fouke-2025/reproduce_fouke_2025.ipynb | head -3; python -c "
import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(''.join(nb['cells'][0]['source'])[:3000])"
```

```
Exit code 1
Tue Dec  8 12:39:46 UTC 2026
grep: entries/fouke-2025/reproduce_fouke_2025.ipynb: No such file or directory
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(''.join(nb['cells'][0]['source'])[:3000])
                             ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'entries/fouke-2025/reproduce_fouke_2025.ipynb'
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:3]: print(c['cell_type'], c.get('metadata')); print(''.join(c['source'])[:2500]); print('----')
print([c.get('metadata',{}).get('tags') for c in nb['cells']])"
```

```
markdown {}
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

**Outside inputs.** The stimulus codes in the files have no names. The names come from the paper's
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "Result\|summary\|Summary" tools/entry.py | head -30
```

```
37:markdown cell that begins "**Result:" and everything from the "## Summary"
693:        if cell.cell_type == "markdown" and text.startswith("## Summary"):
695:        if cell.cell_type == "markdown" and text.startswith("**Result:"):
```

**Agent calls Write**

```json
{
 "file_path": "entries/miranda-2018/src.py",
 "content": "# %% md\n# # Reproducing Miranda et al. (2018) from PhysioNet culm\n#\n# **Paper.** Miranda JGV, Daneault J-F, Vergara-Diaz G, et al. (2018). Complex upper-limb movements\n# are generated by combining motor primitives that scale with the movement size. *Scientific\n# Reports* 8, 12918. [doi:10.1038/s41598-018-29470-y](https://doi.org/10.1038/s41598-018-29470-y).\n# The claims file (`claims/miranda-2018.yaml`) was written from the version of record (open access\n# JATS from Europe PMC, PMC6110807, with Equations 1 to 6, Table 1 and Table S1 read from the PDFs)\n# and the Supplementary Information (Tables S1 to S5, Figures S1 to S5). No code is public (\"available\n# upon request to the corresponding author\").\n#\n# **Dataset.** [PhysioNet culm](https://physionet.org/content/culm/1.0.0/), Complex Upper-Limb\n# Movements, version 1.0.0, [doi:10.13026/c24t0m](https://doi.org/10.13026/c24t0m). The paper cites\n# PhysioNet without a version; 1.0.0 is the only published version (and so the newest), published\n# 2018-08-30, the month the paper appeared. Files are read from\n# `https://physionet.org/files/culm/1.0.0/<path>` and each is checked against the version's\n# `SHA256SUMS.txt` (whose own SHA-256 is printed below and equals the target list's\n# 61fa2cf0071496489d567112ef5e03199e3e315f93d6250e2700b8b3e86cec9c). The SHA-256 of every file read\n# is printed in the first code cell's output. The archive `csvFiles.zip` is not read.\n#\n# **What the dataset holds.** Ten subject folders (S02 to S011; there is no S01), one csv file per\n# trial with time (s) and the x, y and z position (m) of one marker. The project page names the\n# tasks: Ellipse, Triangle (pure frequency nu = 3), Flower (nu = 4/3), SuperMegaCloud (nu = 4/5),\n# Spiral (nu = 0), BostonCU/CA and HarvardCU/CA (cursive, capitals), Can, Randomness, Planned (1D\n# with targets) and Unplanned (1D without targets). It also holds circles and, for S011, rotated\n# ellipses, which the paper does not report; they are not used.\n#\n# **Random numbers.** Only the noise simulation (figs1-noise-robustness) draws random numbers, from\n# the claim's seed `zlib.crc32(b\"miranda-2018/figs1-noise-robustness\")` and the four seeds 1000 to\n# 4000 above it.\n#\n# | Claim | Data | Status |\n# |---|---|---|\n# | fig1b-one-third-power-law | dataset | tested |\n# | fig1c-two-elements-per-repetition | dataset | tested |\n# | ellipse-group | dataset | tested |\n# | purefreq-shape | dataset | tested |\n# | purefreq-scaling | dataset | tested |\n# | handwriting-shape | dataset | tested |\n# | handwriting-scaling | dataset | tested |\n# | threed-shape | dataset | tested |\n# | threed-scaling | dataset | tested |\n# | oned-with-targets | dataset | tested |\n# | oned-without-targets | dataset | tested |\n# | fig6a-friedman | dataset | tested |\n# | fig6a-tables1-conover | dataset | tested |\n# | fig6bc-scaling-range | dataset | tested |\n# | tables4-exponent-ttests | dataset | tested |\n# | table1-k-varies-across-subjects | dataset | tested |\n# | tables2-x-y-profiles | dataset | tested |\n# | tables3-xyz-profiles | dataset | tested |\n# | figs1-noise-robustness | elsewhere (simulation) | tested |\n#\n# **Readings.** The claims file names the method details the paper leaves open (O1 to O11 in its\n# opening comment). Every reading named there is run. The main reading, used where the readings\n# disagree, is a zero-phase 4th-order Butterworth (O1), central-difference velocity (O2), the\n# 1 cm/s minimum applied to the element's mean absolute velocity (O4), the per-subject mean of the\n# element correlations (O6) and K with D in m (O7). Why each is preferred is said in the attempt\n# record and in `culm.py`.\n\n# %%\nimport time\nimport warnings\nimport zlib\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\nimport scikit_posthocs as sp\nfrom scipy import stats\n\nimport culm\n\npd.set_option(\"display.width\", 220)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 300)\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\n\nstarted = time.time()\nfiles, sums_sha = culm.file_list()\nprint(\"SHA-256 of SHA256SUMS.txt:\", sums_sha)\ntr = culm.trials(files)                      # S07 Bostonca04-06 taken as Boston cursive (finding below)\ndata = culm.read_all(files[files.path.isin(tr.path)], workers=16)\nprint(f\"read and checked {len(data)} csv files in {time.time() - started:.0f} s\")\nprint(files[files.path.isin(tr.path)][[\"path\", \"sha256\"]].to_string(index=False))\n\n# %% md\n# ## Data check\n#\n# Each check of the description against the values is stated under its output.\n\n# %% tags=sanity\nprint(\"files per subject and task (13 tasks of the paper; S07 Boston cursive relabelled, see below)\")\nprint(tr.groupby([\"task\", \"subject\"]).size().unstack().reindex(culm.TASKS).to_string())\nprint(\"\\npaper's design per subject: ellipse 5 sizes, each pure frequency figure 4 sizes, each word \"\n      \"and style 3, can 3, random 3, each 1D task 2\")\ncols = {p: d.columns.tolist() for p, d in data.items()}\nprint(\"\\ncolumns:\", pd.Series({p: \",\".join(c) for p, c in cols.items()}).value_counts().to_dict())\ndt = pd.Series({p: np.diff(d.t.to_numpy()) for p, d in data.items()})\nstep = np.concatenate(dt.to_list())\nprint(f\"time step: median {np.median(step):.5f} s, min {step.min():.4f}, max {step.max():.4f}; \"\n      f\"1/120 = {1/120:.5f}\")\ndev = max(np.abs(d.t.to_numpy() - (np.arange(len(d)) + 1) / 120).max() for d in data.values())\nprint(f\"largest deviation of t from (i + 1)/120 over all files: {dev*1000:.1f} ms\")\nnan = sum(int(d[[\"x\", \"y\", \"z\"]].isna().sum().sum()) for d in data.values())\nprint(\"missing position values:\", nan)\next = []\nfor r in tr.itertuples():\n    d = data[r.path]\n    ext.append(dict(task=r.task, subject=r.subject, dur=d.t.iloc[-1] - d.t.iloc[0],\n                    X=np.ptp(d.x), Y=np.ptp(d.y), Z=np.ptp(d.z), zmin=d.z.min(), zmax=d.z.max()))\next = pd.DataFrame(ext)\nprint(\"\\nper task, median over trials of duration (s) and extent (m) of each column, and z range (m)\")\nprint(ext.groupby(\"task\").agg(dur=(\"dur\", \"median\"), X=(\"X\", \"median\"), Y=(\"Y\", \"median\"),\n                              Z=(\"Z\", \"median\"), zmin=(\"zmin\", \"min\"), zmax=(\"zmax\", \"max\"))\n      .reindex(culm.TASKS).round(3).to_string())\n\n# %% md\n# The files hold one marker each with time, x, y and z, as the project page says; there are no\n# missing values. The time column steps by 1/120 s (120 Hz, Supplementary Information page 2),\n# written to five significant figures, so that it departs from (i + 1)/120 by at most a few\n# milliseconds. Each file is a single stream with its own time column, so there is no second clock\n# to align. Positions are in metres, as the project page says: extents run from centimetres for\n# handwriting to about 1.2 m along the ruler. Durations fit the protocol: the random movements last\n# about 15 s (17 s recorded), the 1D tasks about 100 to 130 s for 45 targets or cues. The counts of\n# trials match the paper's design except for three files listed below.\n\n# %% tags=sanity\nprint(\"ellipse trials: extent along Y (2nd to 98th percentile, m) by file index, and its ratio to the \"\n      \"stated major axis (1.5, 3, 6, 12, 24 cm)\")\nmajor = {1: 0.015, 2: 0.03, 3: 0.06, 4: 0.12, 5: 0.24}\nrows = []\nfor r in tr[tr.task == \"ellipse\"].itertuples():\n    y = data[r.path].y.to_numpy()\n    rows.append(dict(subject=r.subject, index=r.index, extent=np.percentile(y, 98) - np.percentile(y, 2)))\nell = pd.DataFrame(rows)\nell[\"ratio\"] = ell.extent / ell[\"index\"].map(major)\nprint(ell.pivot(index=\"subject\", columns=\"index\", values=\"extent\").round(3).to_string())\nprint(\"ratio to stated major axis, median over subjects:\",\n      ell.groupby(\"index\").ratio.median().round(2).to_dict())\nprint(\"subject durations of the ellipse trials (s):\")\nprint(ext[ext.task == \"ellipse\"].groupby(\"subject\").dur.agg([\"min\", \"max\"]).round(1).T.to_string())\n\n# %% md\n# The ellipse files are in order of size (01 the smallest, 05 the largest), which the file names do\n# not say. Their extents along Y are 1.3 to 1.4 times the major axes the Methods give, in every\n# subject and at every size (finding `ellipse-scale`); the data cannot tell whether the templates\n# were printed larger than stated or the positions are scaled. S05 drew all ellipses several times\n# faster than the others (2.6 to 5.3 s per trial); its other tasks have ordinary durations, so this\n# is read as the subject's speed, not a time base error.\n\n# %% tags=finding-axes-swapped\nprint(\"extent (m) of the files' X and Y columns, median over trials\")\nprint(ext[ext.task.isin([\"oned_targets\", \"oned_no_targets\", \"boston_cu\", \"harvard_ca\"])]\n      .groupby(\"task\")[[\"X\", \"Y\"]].median().round(3).to_string())\n\n# %% md\n# The paper's x axis is medio-lateral and its y axis antero-posterior (Methods, Experimental\n# Procedures), and the ruler movements are \"in the x-direction\" (Results, One-Dimensional\n# Movements). In the files the ruler movements run along Y (about 1.2 m) and barely along X\n# (about 3 cm), and the words are written along Y. The files' Y is the paper's x and the files' X is\n# the paper's y; the project page does not define the axes. The analysis uses the paper's axes\n# (`culm.PAPER_X = \"y\"`). This matters for the 1D tasks, which use x alone, and for\n# fig1c-two-elements-per-repetition, which counts x elements.\n\n# %% tags=finding-s07-boston-labels\ndef pen_lifts(d):\n    z = culm.lowpass(d[[\"z\"]].to_numpy())[:, 0]\n    up = z > np.percentile(z, 10) + 0.005\n    return int(np.sum(np.diff(up.astype(int)) == 1))\n\nhw = files.dropna(subset=[\"task\"])\nhw = hw[hw.prefix.isin([\"bostonca\", \"bostoncu\"])]\nlifts = pd.DataFrame([(r.subject, r.name, r.prefix, pen_lifts(culm.read_trial(r.path, r.sha256)))\n                      for r in hw.itertuples()], columns=[\"subject\", \"file\", \"prefix\", \"lifts\"])\nprint(\"pen lifts (z more than 5 mm above its 10th percentile) per Boston file\")\nprint(\"other subjects:\", lifts[lifts.subject != \"S07\"].groupby(\"prefix\").lifts.describe()[[\"min\", \"50%\", \"max\"]].to_dict(\"index\"))\nprint(lifts[lifts.subject == \"S07\"].sort_values(\"file\").to_string(index=False))\n\n# %% md\n# S07 has six files named Bostonca and none named Bostoncu. In the other nine subjects a capital\n# \"BOSTON\" takes 5 to 11 pen lifts and a cursive \"boston\" 0 to 6 (median 2). S07's Bostonca01 to\n# 03 have 6 to 8 lifts and Bostonca04 to 06 have 1 to 2: the last three are cursive, misnamed. The\n# analysis takes them as Boston cursive (an assumption resting on this cell); leaving S07 out of\n# both Boston tasks is shown as a variant.\n\n# %% tags=finding-missing-trials\ncnt = tr.groupby([\"task\", \"subject\"]).size().unstack()\ndesign = {\"ellipse\": 5, \"pf3\": 4, \"pf4_3\": 4, \"pf4_5\": 4, \"pf0\": 4, \"can\": 3, \"random\": 3,\n          \"boston_cu\": 3, \"boston_ca\": 3, \"harvard_cu\": 3, \"harvard_ca\": 3, \"oned_targets\": 2,\n          \"oned_no_targets\": 2}\nfor task, n in design.items():\n    for s, k in cnt.loc[task].items():\n        if k != n:\n            names = tr[(tr.task == task) & (tr.subject == s)].name.tolist()\n            print(f\"{s} {task}: {k} files, design {n}: {names}\")\n\n# %% md\n# S010 has three Spiral (nu = 0) files, numbered 02 to 04, against four sizes; which size is\n# missing is not said. S02 and S08 have four Can files against three repetitions. All files are\n# used as they are.\n\n# %% md\n# ## The element pipeline under every reading\n#\n# `culm.element_table` cuts each axis' velocity at its zero crossings, after a 10 Hz zero-phase\n# Butterworth low-pass (Methods, Data Processing), and gives per element D, t_f, the mean and peak\n# absolute velocity, the Pearson r of |v| with Equation 5, and K = t_f^6 / (60 D)^2 (Equation 4).\n# The thresholds are those of the Methods. Element tables are built for the filter orders 4 and 2\n# (O1) and, as a variant, forward-difference velocity (O2); per-subject values are then taken under\n# both rules for the 1 cm/s minimum (O4).\n\n# %%\nt0 = time.time()\nEL = {(o, v): culm.all_elements(data, tr, order=o, vel_method=v)\n      for o, v in [(4, \"central\"), (2, \"central\"), (4, \"forward\")]}\nP = {(o, v, rule): culm.per_subject(e, rule) for (o, v), e in EL.items() for rule in (\"mean\", \"peak\")}\nMAIN = (4, \"central\", \"mean\")\nREADINGS = [(o, \"central\", rule) for o in (4, 2) for rule in (\"mean\", \"peak\")]\nprint(f\"element tables in {time.time() - t0:.0f} s\")\ne = EL[(4, \"central\")]\nprint(\"elements before thresholds:\", len(e), \"| kept (mean rule):\", int(e.keep_mean.sum()),\n      \"| kept (peak rule):\", int(e.keep_peak.sum()))\ndropped = e.groupby(\"task\").apply(lambda d: pd.Series({\n    \"all\": len(d), \"kept\": d.keep_mean.sum(),\n    \"below_D\": (d.D < d.task.map(lambda t: culm.THRESHOLDS[t][0])).sum(),\n    \"below_tf\": (d.tf < d.task.map(lambda t: culm.THRESHOLDS[t][1])).sum(),\n    \"below_v\": (d.vmean < culm.MIN_VEL).sum()}), include_groups=False)\nprint(dropped.reindex(culm.TASKS).to_string())\nprint(\"\\nmain reading, mean (SD) over subjects\")\nG = culm.group(P[MAIN])\nprint(G.round(4).to_string())\nprint(\"\\nrange of per-subject values, main reading\")\nprint(P[MAIN].groupby(\"task\")[[\"n\", \"r_mean\", \"slope\", \"reg_r\", \"K\"]].agg([\"min\", \"max\"]).reindex(culm.TASKS).round(4).to_string())\n\n\ndef readings_table(tasks, cols, unit_k=False):\n    \"\"\"One row per reading (O1 filter order, O4 velocity rule) with the group mean and SD of each\n    column for each task; K also in cm and mm (O7) when asked.\"\"\"\n    rows = []\n    for key in READINGS + [(4, \"forward\", \"mean\")]:\n        g = culm.group(P[key])\n        row = {\"order\": key[0], \"velocity\": key[1], \"min_v_rule\": key[2]}\n        for t in tasks:\n            for c in cols:\n                row[(t, c)] = g.loc[t, (c, \"mean\")]\n                row[(t, c + \"_sd\")] = g.loc[t, (c, \"std\")]\n        rows.append(row)\n    return pd.DataFrame(rows)\n\n\ndef judge(measured, expected):\n    \"\"\"Each measured value against (value, tolerance); True where it is inside.\"\"\"\n    return [abs(m - v) <= tol for m, (v, tol) in zip(measured, expected)]\n\n\ndef outcome(flags):\n    return \"reproduced\" if all(flags) else (\"not_reproduced\" if not any(flags) else \"partially_reproduced\")\n\n\ndef check_readings(tasks, col, expected, scale=1.0):\n    \"\"\"Judge one column for the listed tasks under every reading; returns a table.\"\"\"\n    rows = []\n    for key in READINGS + [(4, \"forward\", \"mean\")]:\n        g = culm.group(P[key])\n        m = [g.loc[t, (col, \"mean\")] * scale for t in tasks]\n        f = judge(m, expected)\n        rows.append({\"order\": key[0], \"velocity\": key[1], \"min_v_rule\": key[2],\n                     **{culm.TASK_LABEL[t]: round(x, 5) for t, x in zip(tasks, m)},\n                     \"matches\": f\"{sum(f)}/{len(f)}\", \"outcome\": outcome(f),\n                     \"variant\": key[1] == \"forward\"})\n    return pd.DataFrame(rows)\n\n# %% md\n# ## fig1b-one-third-power-law\n#\n# > For a representative subject drawing ellipses of five sizes, the log-log plot of instantaneous\n# > speed against curvature follows the one-third power law (Equation 1) for each ellipse.\n#\n# Criterion: per subject and ellipse, the OLS slope of log speed on log radius of curvature over\n# all samples; speed over x and y or over x, y and z (O11); filter order 4 or 2 (O1). Reproduced\n# when the median slope over subjects and ellipses lies in 0.30 to 0.37 and at least one subject has\n# at least 4 of its 5 ellipses in that range.\n\n# %% tags=claim:fig1b-one-third-power-law\ndef power_law_slope(d, axes, order):\n    p = culm.lowpass(d[list(axes)].to_numpy(float), order)\n    v = np.gradient(p, 1 / culm.FS, axis=0)\n    a = np.gradient(v, 1 / culm.FS, axis=0)\n    speed = np.linalg.norm(v, axis=1)\n    cross = np.abs(v[:, 0] * a[:, 1] - v[:, 1] * a[:, 0]) if len(axes) == 2 else np.linalg.norm(np.cross(v, a), axis=1)\n    radius = speed**3 / cross\n    ok = (speed > 0) & (cross > 0) & np.isfinite(radius)\n    return np.polyfit(np.log10(radius[ok]), np.log10(speed[ok]), 1)[0], ok.mean()\n\nrows = []\nfor r in tr[tr.task == \"ellipse\"].itertuples():\n    for axes_name, axes in [(\"xy\", (\"x\", \"y\")), (\"xyz\", (\"x\", \"y\", \"z\"))]:\n        for order in (4, 2):\n            s, frac = power_law_slope(data[r.path], axes, order)\n            rows.append(dict(subject=r.subject, size=r.index, axes=axes_name, order=order, slope=s, used=frac))\nPL = pd.DataFrame(rows)\nprint(\"samples used (finite, nonzero curvature): min fraction\", PL.used.min().round(4))\nres = []\nfor (axes_name, order), d in PL.groupby([\"axes\", \"order\"]):\n    inr = d.slope.between(0.30, 0.37)\n    per_subj = d.assign(inr=inr).groupby(\"subject\").inr.sum()\n    med = d.slope.median()\n    res.append(dict(axes=axes_name, order=order, median=round(med, 4), min=round(d.slope.min(), 3),\n                    max=round(d.slope.max(), 3), best_subject_in_range=int(per_subj.max()),\n                    subjects_4of5=int((per_subj >= 4).sum()),\n                    outcome=\"reproduced\" if (0.30 <= med <= 0.37 and per_subj.max() >= 4) else \"not_reproduced\"))\nprint(pd.DataFrame(res).to_string(index=False))\nprint(\"\\nslopes, x and y, order 4 (rows subjects, columns ellipse 1 = 1.5 cm to 5 = 24 cm)\")\nprint(PL[(PL.axes == \"xy\") & (PL.order == 4)].pivot(index=\"subject\", columns=\"size\", values=\"slope\").round(3).to_string())\nprint(\"\\nslopes, x, y and z, order 4\")\nprint(PL[(PL.axes == \"xyz\") & (PL.order == 4)].pivot(index=\"subject\", columns=\"size\", values=\"slope\").round(3).to_string())\n\n# %% md\n# ## fig1c-two-elements-per-repetition\n#\n# > In ellipse drawing each repetition of the tracing movement has two x-axis movement elements, of\n# > the bell shape predicted by Equation 5.\n#\n# Criterion: retained x-axis elements of each ellipse trial divided by 5 repetitions; reproduced\n# when the median over subjects and sizes is within 2 +/- 0.2. The paper's x is the files' Y\n# (finding `axes-swapped`); the files' X is shown as a variant.\n\n# %% tags=claim:fig1c-two-elements-per-repetition\nrows = []\nfor (o, v), e in EL.items():\n    for rule in (\"mean\", \"peak\"):\n        k = e[(e.task == \"ellipse\") & e[f\"keep_{rule}\"]]\n        for axis, label in [(culm.PAPER_X, \"paper x (files' Y)\"), (culm.PAPER_Y, \"variant: files' X\")]:\n            per_trial = k[k.axis == axis].groupby([\"subject\", \"file\"]).size() / 5\n            per_trial = per_trial.reindex(pd.MultiIndex.from_frame(tr[tr.task == \"ellipse\"][[\"subject\", \"name\"]]), fill_value=0)\n            med = per_trial.median()\n            rows.append(dict(order=o, velocity=v, min_v_rule=rule, axis=label, median=med,\n                             min=per_trial.min(), max=per_trial.max(),\n                             outcome=\"reproduced\" if abs(med - 2) <= 0.2 else \"not_reproduced\"))\nprint(pd.DataFrame(rows).to_string(index=False))\nk = EL[(4, \"central\")]\nk = k[(k.task == \"ellipse\") & k.keep_mean & (k.axis == culm.PAPER_X)]\ntab = (k.groupby([\"subject\", \"file\"]).size() / 5).unstack()\nprint(\"\\nmain reading, elements per repetition (rows subjects, columns files)\")\nprint(tab.round(1).to_string())\nprint(\"element r with Equation 5, paper x axis, ellipses: median\", k.r.median().round(3),\n      \"IQR\", k.r.quantile([0.25, 0.75]).round(3).tolist())\n\n# %% md\n# ## ellipse-group\n#\n# > Over ten subjects drawing ellipses, the movement elements correlate with Equation 5 at 0.77 +/-\n# > 0.07, the scaling exponent is 0.56 +/- 0.12 with regression correlation 0.89 +/- 0.05, and K is\n# > 0.43 +/- 0.38.\n#\n# Criterion: x and y elements of all ellipse trials of a subject, the five sizes in one regression;\n# mean over subjects; the paper's SDs as tolerances; readings O1, O4, O6; K under each unit (O7).\n\n# %% tags=claim:ellipse-group\ndef group_claim(tasks, shape=None, slope=None, reg=None, K=None):\n    \"\"\"Print the readings for the claim's quantities and return the table of judgements.\"\"\"\n    out = []\n    for key in READINGS + [(4, \"forward\", \"mean\")]:\n        g = culm.group(P[key])\n        for agg in ([\"r_mean\", \"r_median\"] if shape else [None]):\n            for unit, f in ([(\"m\", 1), (\"cm\", 1e-4), (\"mm\", 1e-6)] if K else [(None, 1)]):\n                meas, exp, names = [], [], []\n                for t in tasks:\n                    if shape:\n                        meas.append(g.loc[t, (agg, \"mean\")]); exp.append(shape[t]); names.append(f\"r {culm.TASK_LABEL[t]}\")\n                    if slope:\n                        meas.append(g.loc[t, (\"slope\", \"mean\")]); exp.append(slope[t]); names.append(f\"alpha {culm.TASK_LABEL[t]}\")\n                    if reg:\n                        meas.append(g.loc[t, (\"reg_r\", \"mean\")]); exp.append(reg[t]); names.append(f\"reg r {culm.TASK_LABEL[t]}\")\n                    if K:\n                        meas.append(g.loc[t, (\"K\", \"mean\")] * f); exp.append(K[t]); names.append(f\"K {culm.TASK_LABEL[t]}\")\n                fl = judge(meas, exp)\n                out.append({\"order\": key[0], \"velocity\": key[1], \"min_v_rule\": key[2],\n                            \"per_subject_r\": agg, \"K_unit\": unit,\n                            **{n: float(f\"{m:.4g}\") for n, m in zip(names, meas)},\n                            \"matches\": f\"{sum(fl)}/{len(fl)}\", \"outcome\": outcome(fl),\n                            \"missed\": \", \".join(n for n, ok in zip(names, fl) if not ok)})\n    out = pd.DataFrame(out)\n    print(\"expected:\", {n: e for n, e in zip(names, exp)})\n    print(out.to_string(index=False))\n    return out\n\nT = group_claim([\"ellipse\"], shape={\"ellipse\": (0.77, 0.07)}, slope={\"ellipse\": (0.56, 0.12)},\n                reg={\"ellipse\": (0.89, 0.05)}, K={\"ellipse\": (0.43, 0.38)})\nprint(\"\\nper subject, main reading\")\nprint(P[MAIN][P[MAIN].task == \"ellipse\"].round(4).to_string(index=False))\n\n# %% md\n# ## purefreq-shape\n#\n# > The movement elements of all pure frequency figures obey Equation 5, with correlations 0.83 +/-\n# > 0.04, 0.86 +/- 0.04, 0.89 +/- 0.05 and 0.86 +/- 0.05 for nu = 3, 4/3, 4/5 and 0.\n\n# %% tags=claim:purefreq-shape\nPF = [\"pf3\", \"pf4_3\", \"pf4_5\", \"pf0\"]\nT = group_claim(PF, shape=dict(zip(PF, [(0.83, 0.04), (0.86, 0.04), (0.89, 0.05), (0.86, 0.05)])))\n\n# %% md\n# ## purefreq-scaling\n#\n# > For the pure frequency figures the scaling exponent is 0.54 +/- 0.12, 0.69 +/- 0.10, 0.63 +/-\n# > 0.09 and 0.60 +/- 0.11 (nu = 3, 4/3, 4/5, 0), with regression correlations 0.79, 0.91, 0.87 and\n# > 0.83, and K 0.17, 0.01, 0.01 and 0.04.\n\n# %% tags=claim:purefreq-scaling\nT = group_claim(PF, slope=dict(zip(PF, [(0.54, 0.12), (0.69, 0.10), (0.63, 0.09), (0.60, 0.11)])),\n                reg=dict(zip(PF, [(0.79, 0.08), (0.91, 0.02), (0.87, 0.06), (0.83, 0.08)])),\n                K=dict(zip(PF, [(0.17, 0.30), (0.01, 0.01), (0.01, 0.01), (0.04, 0.03)])))\n\n# %% md\n# ## handwriting-shape\n#\n# > In handwriting the movement elements match Equation 5, with correlations 0.88 +/- 0.04, 0.84 +/-\n# > 0.03, 0.86 +/- 0.04 and 0.81 +/- 0.06 for Boston cursive, Boston capitals, Harvard cursive and\n# > Harvard capitals.\n#\n# S07's Boston files are relabelled (finding `s07-boston-labels`); the variant without S07 in the\n# Boston tasks is printed after the readings.\n\n# %% tags=claim:handwriting-shape\nHW = [\"boston_cu\", \"boston_ca\", \"harvard_cu\", \"harvard_ca\"]\nT = group_claim(HW, shape=dict(zip(HW, [(0.88, 0.04), (0.84, 0.03), (0.86, 0.04), (0.81, 0.06)])))\ntr_drop = culm.trials(files, s07_boston=\"drop\")\nP_drop = culm.per_subject(culm.all_elements(data, tr_drop[tr_drop.task.isin(HW)]), \"mean\")\nprint(\"\\nvariant, S07 left out of both Boston tasks, main reading\")\nprint(culm.group(P_drop).round(4).to_string())\n\n# %% md\n# ## handwriting-scaling\n#\n# > In handwriting the scaling exponent is 0.60 +/- 0.04, 0.65 +/- 0.08, 0.58 +/- 0.09 and 0.62 +/-\n# > 0.12 (Boston cursive, Boston capitals, Harvard cursive, Harvard capitals), with regression\n# > correlations 0.76, 0.68, 0.69 and 0.64, and K of order 1E-3.\n\n# %% tags=claim:handwriting-scaling\nT = group_claim(HW, slope=dict(zip(HW, [(0.60, 0.04), (0.65, 0.08), (0.58, 0.09), (0.62, 0.12)])),\n                reg=dict(zip(HW, [(0.76, 0.08), (0.68, 0.11), (0.69, 0.11), (0.64, 0.16)])),\n                K=dict(zip(HW, [(0.00154, 0.00242), (0.00192, 0.00269), (0.00295, 0.00587), (0.00742, 0.01)])))\n\n# %% md\n# ## threed-shape\n#\n# > In the three-dimensional tasks the movement elements match Equation 5, with correlation 0.79 +/-\n# > 0.05 for reaching and transporting a can of soda and 0.84 +/- 0.03 for random movements.\n#\n# Reading O3 (pen tip or hand marker for the random movements) cannot be run: each file holds one\n# marker, and which one is not said.\n\n# %% tags=claim:threed-shape\nD3 = [\"can\", \"random\"]\nT = group_claim(D3, shape=dict(zip(D3, [(0.79, 0.05), (0.84, 0.03)])))\n\n# %% md\n# ## threed-scaling\n#\n# > In the three-dimensional tasks the scaling exponent is 0.64 +/- 0.03 (can of soda) and 0.64 +/-\n# > 0.05 (random movements), with regression correlations 0.94 and 0.72 and K 3.10E-3 and 6.45E-4.\n\n# %% tags=claim:threed-scaling\nT = group_claim(D3, slope=dict(zip(D3, [(0.64, 0.03), (0.64, 0.05)])),\n                reg=dict(zip(D3, [(0.94, 0.02), (0.72, 0.05)])),\n                K=dict(zip(D3, [(0.0031, 0.00232), (0.000645, 0.0011)])))\n\n# %% md\n# ## oned-with-targets\n#\n# > One-dimensional movements to targets along a ruler consist of elements matching Equation 5\n# > (correlation 0.89 +/- 0.03) that scale with displacement, with exponent 0.55 +/- 0.03,\n# > regression correlation 0.86 +/- 0.07 and K 7.03E-3 +/- 7.24E-3.\n#\n# The x axis of the paper is the files' Y (finding `axes-swapped`). The files' X is shown as a\n# variant.\n\n# %% tags=claim:oned-with-targets\nT = group_claim([\"oned_targets\"], shape={\"oned_targets\": (0.89, 0.03)}, slope={\"oned_targets\": (0.55, 0.03)},\n                reg={\"oned_targets\": (0.86, 0.07)}, K={\"oned_targets\": (0.00703, 0.00724)})\none = tr[tr.task.str.startswith(\"oned\")]\nE_x = culm.all_elements(data, one, axes_of=lambda t: (culm.PAPER_Y,))\nprint(\"\\nvariant, the files' X column, main reading\")\nprint(culm.group(culm.per_subject(E_x, \"mean\")).round(4).to_string())\nprint(\"\\nper subject, main reading\")\nprint(P[MAIN][P[MAIN].task == \"oned_targets\"].round(4).to_string(index=False))\n\n# %% md\n# ## oned-without-targets\n#\n# > One-dimensional movements without targets do not consist of elements matching Equation 5\n# > (correlation 0.13 +/- 0.13) and show no association between element mean velocity and\n# > displacement (correlation 0.08 +/- 0.08).\n#\n# The second value is the correlation of log mean velocity with log displacement; the correlation on\n# linear values is the second reading the criterion names.\n\n# %% tags=claim:oned-without-targets\nrows = []\nfor key in READINGS + [(4, \"forward\", \"mean\")]:\n    e = EL[key[:2]]\n    k = e[(e.task == \"oned_no_targets\") & e[f\"keep_{key[2]}\"]]\n    lin = k.groupby(\"subject\").apply(lambda d: np.corrcoef(d.D, d.vmean)[0, 1], include_groups=False)\n    g = culm.group(P[key]).loc[\"oned_no_targets\"]\n    for agg in (\"r_mean\", \"r_median\"):\n        for scale, corr in [(\"log\", g[(\"reg_r\", \"mean\")]), (\"linear\", lin.mean())]:\n            m = [g[(agg, \"mean\")], corr]\n            fl = judge(m, [(0.13, 0.13), (0.08, 0.08)])\n            rows.append(dict(order=key[0], velocity=key[1], min_v_rule=key[2], per_subject_r=agg,\n                             corr_scale=scale, shape_r=round(m[0], 4), shape_sd=round(g[(agg, \"std\")], 4),\n                             corr=round(m[1], 4), matches=f\"{sum(fl)}/2\", outcome=outcome(fl)))\nprint(pd.DataFrame(rows).to_string(index=False))\nprint(\"\\nper subject, main reading\")\nprint(P[MAIN][P[MAIN].task == \"oned_no_targets\"].round(4).to_string(index=False))\nprint(\"element counts per subject (min, max):\", P[MAIN][P[MAIN].task == \"oned_no_targets\"].n.agg([\"min\", \"max\"]).tolist())\n\n# %% md\n# ## fig6a-friedman\n#\n# > The shape correlations differ across tasks (Friedman test, chi-squared = 71.67, p of about\n# > 3.9E-10).\n#\n# Criterion: per-subject shape correlations of the 13 tasks of Table S1, subjects as blocks.\n# Reproduced when p < 0.05 and chi-squared is within 71.67 +/- 7.17 (64.50 to 78.84).\n\n# %% tags=claim:fig6a-friedman\nrows = []\nfor key in READINGS + [(4, \"forward\", \"mean\")]:\n    for agg in (\"r_mean\", \"r_median\"):\n        M = P[key].pivot(index=\"subject\", columns=\"task\", values=agg)[culm.TASKS]\n        st = stats.friedmanchisquare(*[M[c] for c in M])\n        ok = st.pvalue < 0.05 and abs(st.statistic - 71.67) <= 7.17\n        rows.append(dict(order=key[0], velocity=key[1], min_v_rule=key[2], per_subject_r=agg,\n                         chi2=round(st.statistic, 3), df=M.shape[1] - 1, p=st.pvalue,\n                         outcome=\"reproduced\" if ok else \"not_reproduced\"))\nprint(pd.DataFrame(rows).to_string(index=False))\nM = P[MAIN].pivot(index=\"subject\", columns=\"task\", values=\"r_mean\")[culm.TASKS]\nprint(\"\\nchi-squared of the main reading at 13 degrees of freedom would give p =\",\n      f\"{stats.chi2.sf(stats.friedmanchisquare(*[M[c] for c in M]).statistic, 13):.3g}\")\nprint(\"printed chi-squared 71.67: p at 12 df\", f\"{stats.chi2.sf(71.67, 12):.3g}\", \"at 13 df\", f\"{stats.chi2.sf(71.67, 13):.3g}\")\nM_drop = P_drop.pivot(index=\"subject\", columns=\"task\", values=\"r_mean\")\nM_alt = M.drop(columns=[\"boston_cu\", \"boston_ca\"]).join(M_drop[[\"boston_cu\", \"boston_ca\"]]).dropna()[culm.TASKS]\nst = stats.friedmanchisquare(*[M_alt[c] for c in M_alt])\nprint(f\"variant without S07 (9 subjects): chi2 = {st.statistic:.2f}, p = {st.pvalue:.3g}\")\n\n# %% md\n# ## fig6a-tables1-conover\n#\n# > In Conover post-hoc tests the shape correlations for one-dimensional movements without targets\n# > differ from those of every other task, while the few other differences among tasks are small.\n#\n# Criterion: Conover all-pairs test after the Friedman test, p < 0.05 unadjusted. Reproduced when 1D\n# without targets differs from all 12 other tasks, partially for 9 to 11; and every other task's\n# mean correlation lies in 0.69 to 0.98.\n\n# %% tags=claim:fig6a-tables1-conover\nrows = []\nfor key in READINGS + [(4, \"forward\", \"mean\")]:\n    for agg in (\"r_mean\", \"r_median\"):\n        M = P[key].pivot(index=\"subject\", columns=\"task\", values=agg)[culm.TASKS]\n        pc = sp.posthoc_conover_friedman(M.to_numpy(), p_adjust=None)\n        pc.index = pc.columns = culm.TASKS\n        n_sig = int((pc.loc[\"oned_no_targets\"].drop(\"oned_no_targets\") < 0.05).sum())\n        means = M.drop(columns=\"oned_no_targets\").mean()\n        small = bool(means.between(0.69, 0.98).all())\n        others = pc.drop(index=\"oned_no_targets\", columns=\"oned_no_targets\")\n        n_other = int((np.triu(others.to_numpy(), 1)[np.triu_indices(12, 1)] < 0.05).sum())\n        oc = (\"reproduced\" if n_sig == 12 else \"partially_reproduced\" if n_sig >= 9 else \"not_reproduced\") if small else \"not_reproduced\"\n        rows.append(dict(order=key[0], velocity=key[1], min_v_rule=key[2], per_subject_r=agg,\n                         sig_vs_no_targets=n_sig, other_pairs_sig=f\"{n_other}/66\",\n                         min_task_mean=round(means.min(), 3), max_task_mean=round(means.max(), 3),\n                         outcome=oc))\nprint(pd.DataFrame(rows).to_string(index=False))\nM = P[MAIN].pivot(index=\"subject\", columns=\"task\", values=\"r_mean\")[culm.TASKS]\npc = sp.posthoc_conover_friedman(M.to_numpy(), p_adjust=None)\npc.index = pc.columns = culm.TASKS\nprint(\"\\nmain reading, p of 1D without targets against each task\")\nprint(pc.loc[\"oned_no_targets\"].drop(\"oned_no_targets\").map(lambda x: f\"{x:.2g}\").to_string())\n\n# %% md\n# ## fig6bc-scaling-range\n#\n# > Across all tasks made of elements obeying Equation 5, the mean scaling exponent ranges from 0.54\n# > to 0.69, close to the predicted 2/3, and the mean regression correlation from 0.64 to 0.94.\n#\n# Criterion: every one of the 12 task means of the exponent in 0.486 to 0.759 and of the regression\n# correlation in 0.576 to 1.\n\n# %% tags=claim:fig6bc-scaling-range\nT12 = [t for t in culm.TASKS if t != \"oned_no_targets\"]\nrows = []\nfor key in READINGS + [(4, \"forward\", \"mean\")]:\n    g = culm.group(P[key]).loc[T12]\n    a, rr = g[(\"slope\", \"mean\")], g[(\"reg_r\", \"mean\")]\n    ok = a.between(0.486, 0.759).all() and rr.between(0.576, 1).all()\n    rows.append(dict(order=key[0], velocity=key[1], min_v_rule=key[2], alpha_min=round(a.min(), 3),\n                     alpha_min_task=a.idxmin(), alpha_max=round(a.max(), 3), alpha_max_task=a.idxmax(),\n                     reg_r_min=round(rr.min(), 3), reg_r_max=round(rr.max(), 3),\n                     n_alpha_in=int(a.between(0.486, 0.759).sum()), n_reg_in=int(rr.between(0.576, 1).sum()),\n                     outcome=\"reproduced\" if ok else \"not_reproduced\"))\nprint(pd.DataFrame(rows).to_string(index=False))\nprint(\"\\nmain reading, task means\")\nprint(culm.group(P[MAIN]).loc[T12, [(\"slope\", \"mean\"), (\"reg_r\", \"mean\")]].round(3).to_string())\n\n# %% md\n# ## tables4-exponent-ttests\n#\n# > One-sample t-tests of the scaling exponent against 2/3 give 95% confidence intervals that include\n# > 2/3 for most tasks; where they do not, the exponent is close to 2/3.\n#\n# Criterion: per task, a two-tailed one-sample t-test of the ten exponents against 2/3 and against\n# 0.66 (O8). Reproduced when the interval includes the reference for at least 6 of 12 tasks and,\n# where it does not, its nearer bound is within 0.15 of 2/3; partially for 4 or 5 tasks.\n\n# %% tags=claim:tables4-exponent-ttests\nrows, detail = [], []\nfor key in READINGS + [(4, \"forward\", \"mean\")]:\n    per = P[key]\n    for ref in (2 / 3, 0.66):\n        inc, far = 0, 0.0\n        for t in T12:\n            x = per[per.task == t].slope.dropna().to_numpy()\n            tt = stats.ttest_1samp(x, ref)\n            ci = tt.confidence_interval(0.95)\n            inside = ci.low <= ref <= ci.high\n            inc += inside\n            gap = 0 if inside else min(abs(ci.low - 2 / 3), abs(ci.high - 2 / 3))\n            far = max(far, gap)\n            if key == MAIN:\n                detail.append(dict(ref=round(ref, 4), task=culm.TASK_LABEL[t], n=len(x), mean=round(x.mean(), 3),\n                                   t=round(tt.statistic, 2), p=float(f\"{tt.pvalue:.2g}\"),\n                                   ci=f\"{ci.low:.3f} - {ci.high:.3f}\", includes=inside))\n        oc = (\"reproduced\" if inc >= 6 and far <= 0.15 else \"partially_reproduced\" if inc >= 4 and far <= 0.15\n              else \"not_reproduced\")\n        rows.append(dict(order=key[0], velocity=key[1], min_v_rule=key[2], ref=round(ref, 4),\n                         tasks_including=inc, largest_gap=round(far, 3), outcome=oc))\nprint(pd.DataFrame(rows).to_string(index=False))\nprint(\"\\nmain reading, per task\")\nprint(pd.DataFrame(detail).to_string(index=False))\n\n# %% md\n# ## table1-k-varies-across-subjects\n#\n# > The constant K ranges from 6.45E-4 to 0.43 across tasks and varies greatly across subjects,\n# > suggesting that subjects weigh the cost of time and smoothness differently.\n#\n# Criterion: the lowest task mean K (expected random movements, 6.45E-4 +/- 6.45E-5) and the highest\n# (expected ellipses, 0.43 +/- 0.043) under each unit of O7; and the coefficient of variation across\n# subjects of each task's K at least 0.68 for at least 10 of 12 tasks (partially for 6 to 9).\n\n# %% tags=claim:table1-k-varies-across-subjects\nrows = []\nfor key in READINGS + [(4, \"forward\", \"mean\")]:\n    g = culm.group(P[key]).loc[T12]\n    km, ks = g[(\"K\", \"mean\")], g[(\"K\", \"std\")]\n    cv = ks / km\n    n_cv = int((cv >= 0.68).sum())\n    for unit, f in [(\"m\", 1), (\"cm\", 1e-4), (\"mm\", 1e-6)]:\n        lo, hi = km.min() * f, km.max() * f\n        rng_ok = (abs(lo - 6.45e-4) <= 6.45e-5 and abs(hi - 0.43) <= 0.043\n                  and km.idxmin() == \"random\" and km.idxmax() == \"ellipse\")\n        cv_oc = \"reproduced\" if n_cv >= 10 else \"partially_reproduced\" if n_cv >= 6 else \"not_reproduced\"\n        rows.append(dict(order=key[0], velocity=key[1], min_v_rule=key[2], K_unit=unit,\n                         lowest=float(f\"{lo:.3g}\"), lowest_task=km.idxmin(), highest=float(f\"{hi:.3g}\"),\n                         highest_task=km.idxmax(), range_ok=rng_ok, tasks_cv_ge_068=n_cv, cv_part=cv_oc))\nprint(pd.DataFrame(rows).to_string(index=False))\ng = culm.group(P[MAIN]).loc[T12]\nprint(\"\\nmain reading: mean, SD and coefficient of variation of K (D in m) across subjects\")\nprint(pd.DataFrame({\"mean\": g[(\"K\", \"mean\")], \"sd\": g[(\"K\", \"std\")], \"cv\": g[(\"K\", \"std\")] / g[(\"K\", \"mean\")]})\n      .map(lambda x: f\"{x:.3g}\").to_string())\nprint(\"\\nper-subject K (D in m), main reading\")\nprint(P[MAIN].pivot(index=\"subject\", columns=\"task\", values=\"K\")[T12].map(lambda x: f\"{x:.2g}\").to_string())\n\n# %% md\n# ## tables2-x-y-profiles\n#\n# > For two-dimensional tasks the velocity profiles of x and y elements differ significantly only for\n# > ellipses (median difference 11%) and pure frequency nu = 4/3 (4%), by Wilcoxon tests with\n# > Bonferroni adjustment, and the differences are modest.\n#\n# Criterion: per two-dimensional task, the amplitude-normalized mean profile of x and of y elements\n# at 20 points of normalized time, (a) pooled over subjects, (b) averaged per subject first; Wilcoxon\n# signed-rank test over the 20 paired points, Bonferroni over 9 tests. Percentage differences:\n# median of (x - y) / y and of |x - y| / ((x + y) / 2), times 100. Reproduced when only ellipse and\n# nu = 4/3 are significant and the medians match 11 +/- 1.1 and 4 +/- 0.4; partially when the set of\n# significant tasks differs by one.\n\n# %% tags=claim:tables2-x-y-profiles\nT2 = [\"ellipse\", \"pf3\", \"pf4_3\", \"pf4_5\", \"pf0\", \"boston_cu\", \"boston_ca\", \"harvard_cu\", \"harvard_ca\"]\nPR = {rule: culm.element_profiles(data, tr[tr.task.isin(T2 + D3)], vel_rule=rule) for rule in (\"mean\", \"peak\")}\npts = list(range(20))\nrows = []\nfor rule, prof in PR.items():\n    for reading in (\"a\", \"b\"):\n        for t in T2:\n            d = prof[prof.task == t]\n            if reading == \"a\":\n                m = d.groupby(\"axis\")[pts].mean()\n            else:\n                m = d.groupby([\"subject\", \"axis\"])[pts].mean().groupby(\"axis\").mean()\n            x, y = m.loc[culm.PAPER_X].to_numpy(), m.loc[culm.PAPER_Y].to_numpy()\n            w = stats.wilcoxon(x, y)\n            rows.append(dict(min_v_rule=rule, reading=reading, task=t, n_x=int((d.axis == culm.PAPER_X).sum()),\n                             n_y=int((d.axis == culm.PAPER_Y).sum()), W=w.statistic, p=w.pvalue,\n                             p_bonf=min(1, w.pvalue * 9), sig=w.pvalue * 9 < 0.05,\n                             pct_rel=np.median((x - y) / y) * 100,\n                             pct_sym=np.median(np.abs(x - y) / ((x + y) / 2)) * 100))\nS2 = pd.DataFrame(rows)\nprint(S2.round(4).to_string(index=False))\nsumm = []\nfor (rule, reading), d in S2.groupby([\"min_v_rule\", \"reading\"]):\n    sig = set(d[d.sig].task)\n    diff = len(sig ^ {\"ellipse\", \"pf4_3\"})\n    pct = {}\n    for c in (\"pct_rel\", \"pct_sym\"):\n        e = d.set_index(\"task\")[c]\n        pct[c] = (abs(e[\"ellipse\"] - 11) <= 1.1) and (abs(e[\"pf4_3\"] - 4) <= 0.4)\n    oc = (\"reproduced\" if diff == 0 and (pct[\"pct_rel\"] or pct[\"pct_sym\"]) else\n          \"partially_reproduced\" if diff <= 1 else \"not_reproduced\")\n    summ.append(dict(min_v_rule=rule, reading=reading, significant=sorted(sig), sets_differ_by=diff,\n                     pct_rel_matches=pct[\"pct_rel\"], pct_sym_matches=pct[\"pct_sym\"], outcome=oc))\nprint(pd.DataFrame(summ).to_string(index=False))\n\n# %% md\n# ## tables3-xyz-profiles\n#\n# > For the three-dimensional tasks the velocity profiles of x, y and z elements do not differ\n# > (Friedman chi-squared 3.9, p = 0.14 for the can of soda; 2.8, p = 0.25 for random movements).\n#\n# Criterion (absence, the paper's test): a Friedman test of the x, y and z profiles with the 20 time\n# points as blocks, readings (a) and (b). Reproduced when p >= 0.05 for both tasks.\n\n# %% tags=claim:tables3-xyz-profiles\nrows = []\nfor rule, prof in PR.items():\n    for reading in (\"a\", \"b\"):\n        for t in D3:\n            d = prof[prof.task == t]\n            m = (d.groupby(\"axis\")[pts].mean() if reading == \"a\"\n                 else d.groupby([\"subject\", \"axis\"])[pts].mean().groupby(\"axis\").mean())\n            st = stats.friedmanchisquare(*[m.loc[a].to_numpy() for a in (\"x\", \"y\", \"z\")])\n            diffs = [np.abs(m.loc[a] - m.loc[b]).max() for a, b in [(\"x\", \"y\"), (\"x\", \"z\"), (\"y\", \"z\")]]\n            rows.append(dict(min_v_rule=rule, reading=reading, task=t,\n                             n_elements={a: int((d.axis == a).sum()) for a in (\"x\", \"y\", \"z\")},\n                             chi2=round(st.statistic, 3), p=float(f\"{st.pvalue:.3g}\"),\n                             largest_axis_difference=round(max(diffs), 3)))\nS3 = pd.DataFrame(rows)\nprint(S3.to_string(index=False))\nfor (rule, reading), d in S3.groupby([\"min_v_rule\", \"reading\"]):\n    print(rule, reading, \"->\", \"reproduced\" if (d.p >= 0.05).all() else \"not_reproduced\")\nprint(\"\\nmean profiles, reading (a), main rule (rows axes in the files' names; files' Y is the paper's x)\")\nfor t in D3:\n    d = PR[\"mean\"][PR[\"mean\"].task == t]\n    print(culm.TASK_LABEL[t]); print(d.groupby(\"axis\")[pts].mean().round(2).to_string())\n\n# %% md\n# ## figs1-noise-robustness\n#\n# > In simulations of movement elements built from Equation 5, additive noise up to 1 mm does not\n# > change the estimated scaling slope, the number of elements found or the peaks per element.\n#\n# The simulation follows the Supplementary Information, page 2: 100 series per set of 30\n# non-overlapping elements obeying Equation S1 at 120 Hz, D uniform between 5 mm and Dmax (2, 1 and\n# 0.2 m), a \"normalized\" scaling exponent of 1, and uniform noise. What the supplement leaves open\n# is taken as follows (assumptions, stated in the attempt record): an exponent of 1 means a mean\n# velocity proportional to D, so every element has the same duration, run at 0.5 s and 1 s; gaps of\n# rest between elements uniform between 0.1 and 1 s; element directions random; noise uniform in\n# [-A, A] on position; the element pipeline with the drawing thresholds (5 mm, 100 ms, 1 cm/s).\n# Reproduced when, for noise up to 1 mm, the mean slope stays within 10% of its noise-free value,\n# the number of elements within 10% of 30 and the mean peaks per element within 10% of 1.\n\n# %% tags=claim:figs1-noise-robustness\ndef simulate(rng, dmax, tf, noise, n_el=30):\n    pieces, pos = [], 0.0\n    for _ in range(n_el):\n        gap = np.full(int(rng.uniform(0.1, 1.0) * culm.FS), pos)\n        D = rng.uniform(0.005, dmax) * rng.choice([-1, 1])\n        n = int(round(tf * culm.FS)) + 1\n        t = np.linspace(0, tf, n)\n        x = pos + D * (6 * (t / tf) ** 5 - 15 * (t / tf) ** 4 + 10 * (t / tf) ** 3)   # integral of Eq. S1\n        pieces += [gap, x[1:]]\n        pos = x[-1]\n    pieces.append(np.full(int(0.5 * culm.FS), pos))\n    p = np.concatenate(pieces)\n    return p + rng.uniform(-noise, noise, len(p)) if noise else p\n\n\ndef analyse(p):\n    df = pd.DataFrame({\"t\": np.arange(len(p)) / culm.FS, \"x\": p})\n    el = culm.element_table(df, \"ellipse\", (\"x\",))\n    el = el[culm.keep(el, \"ellipse\", \"mean\")]\n    v = np.abs(culm.velocity(culm.lowpass(p[:, None]))[:, 0])\n    peaks = [int(np.sum((v[a + 1:a + n - 1] > v[a:a + n - 2]) & (v[a + 1:a + n - 1] >= v[a + 2:a + n])))\n             for a, n in zip(el.start, el.n)]\n    slope = np.polyfit(np.log10(el.D), np.log10(el.vmean), 1)[0] if len(el) > 2 else np.nan\n    return slope, len(el), np.mean(peaks) if peaks else np.nan\n\n\nNOISE = [0, 1e-4, 2e-4, 5e-4, 1e-3]\nbase_seed = zlib.crc32(b\"miranda-2018/figs1-noise-robustness\")\nt0 = time.time()\nsim = []\nfor extra in (0, 1000, 2000, 3000, 4000):\n    for tf in (0.5, 1.0):\n        rng = np.random.default_rng(base_seed + extra + (0 if tf == 0.5 else 1))\n        for dmax in (2.0, 1.0, 0.2):\n            for i in range(100):\n                for noise in NOISE:\n                    s, n, pk = analyse(simulate(rng, dmax, tf, noise))\n                    sim.append(dict(seed=base_seed + extra, tf=tf, dmax=dmax, series=i, noise=noise, slope=s, n=n, peaks=pk))\nsim = pd.DataFrame(sim)\nprint(f\"{len(sim)} simulated series in {time.time() - t0:.0f} s\")\nS = sim.groupby([\"seed\", \"tf\", \"dmax\", \"noise\"])[[\"slope\", \"n\", \"peaks\"]].mean().reset_index()\nprint(S[S.seed == base_seed].round(3).to_string(index=False))\nok = []\nfor (seed, tf, dmax), d in S.groupby([\"seed\", \"tf\", \"dmax\"]):\n    d = d.set_index(\"noise\")\n    s0 = d.loc[0, \"slope\"]\n    good = ((d.slope - s0).abs() <= 0.1 * abs(s0)).all() and ((d.n - 30).abs() <= 3).all() and ((d.peaks - 1).abs() <= 0.1).all()\n    ok.append(dict(seed=seed, tf=tf, dmax=dmax, all_within=bool(good),\n                   slope_range=f\"{d.slope.min():.3f}-{d.slope.max():.3f}\", n_range=f\"{d.n.min():.1f}-{d.n.max():.1f}\",\n                   peaks_max=round(d.peaks.max(), 3)))\nok = pd.DataFrame(ok)\nprint(ok.to_string(index=False))\n"
}
```

```
File created successfully at: entries/miranda-2018/src.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/miranda-2018 && . $TMPDIR/venv/bin/activate && time python - <<'E' 2>&1 | tail -150
import pickle,os,culm, matplotlib; matplotlib.use("Agg")
files0,data0=pickle.load(open(os.environ['TMPDIR']+'/cache.pkl','rb'))
culm.read_all=lambda f,workers=8: {p:data0[p] for p in f.path}
_rt=culm.read_trial
culm.read_trial=lambda p,s: data0[p]
src=open('src.py').read()
src=src.split('# %% md\n# ## figs1-noise-robustness')[0]
exec(compile(src,'src','exec'))
E
```

```
S011/Spiral04.csv e02640ceef4047a1956905ff4595676d1cb8ba6b70c400ffda100c37fd44c8f3
      S011/Bostoncu02.csv 019c75325228581e729cfa8c53aa454c12f79d3e8aa951bc7f2314be87372c0f
        S011/Flower05.csv 6631433359eafae7c55574a3b1991459e950f46240fa0cd8808aadb14b5ba762
     S011/Harvardca02.csv 676e86557590c94aacaaa824c8423f164483bbccaae4688093f13b81ec6d81bf
S011/SuperMegaCloud04.csv de19674484e449b30d10fd548e01a68faa5cc613666cc455dc2f7f28b12aa0af
        S011/Flower03.csv 87f48bcbad32041ba0879461d750e0f7449161f0131a76752621f5ff44be742e
           S011/Can01.csv 36fe0dc164599b0a73013eabf2508402854a8a3dd19a2b441f1aad81a5c086fc
        S011/Flower04.csv d9fd948f9852f8235e100dc458ef3cef457bb165f362b822d55fdd532652ae8c
     S011/Harvardcu01.csv ab4ab080f8eade83a968432f9afcdafac5f5f1e6391c1ac79dd21494cc6c8289
     S011/Harvardca01.csv d5b53899c3b11e7170383cff7750101882e346f6d8ce3ab167a8e4f816a45a44
       S011/Ellipse03.csv 124e81efa3ec1a59904a908e934312cda41206f292e2cc4b886e4bccde7952af
        S011/Spiral03.csv d7f64799395920a3f9d8a0f52605e2ae32dfb55f7f9141ca036b528bd1f11e98
           S010/Can02.csv 64b9edf8ba718f7d241f6e993095e114c02760da7ebd8f73505a52e114d299d3
    S010/Randomness03.csv c777c5df16c933c8c7ffcdf30c94b85bf584a1eca421c5d2e84561c4ccdfb161
       S010/Ellipse04.csv 7af6bb8d549aac13ef6aae49db21fe2b6ff4a3b09cb73abb2e010a4342bc5598
     S010/Harvardca03.csv 77699be0fbd34e8e7133f2b548b3aa5c3fe2ad537a9337d7bdf288c5af9d4608
        S010/Flower02.csv 1c7916b716a7ead161c66c522afbea3f8ec281c513b0f025d99ea804734e4127
      S010/Bostonca03.csv 5c5b7de4a8e07b1af6430dc678e494e9c025aea2a1196c1ca1169511ed43c9ca
S010/SuperMegaCloud02.csv 4e24021e23191223f89e7488b9ffdf51387ff3c419190c85e17bc4fad0592cb3
    S010/Randomness02.csv 06282bde010c4c7fc9d09ad46041a95356df0b9e165ccaea0b92821cc5ee9e7c
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - <<'E'
import pickle,os,numpy as np,pandas as pd
files0,data0=pickle.load(open(os.environ['TMPDIR']+'/cache.pkl','rb'))
for p,d in data0.items():
    z=(d[['x','y','z']]==0).all(axis=1); anyz=(d[['x','y','z']]==0).any(axis=1)
    if anyz.any(): print(p, int(z.sum()), int(anyz.sum()), len(d), np.flatnonzero(anyz.values)[:5], np.flatnonzero(anyz.values)[-3:])
E
```

```
S02/Triangle02.csv 1 1 778 [777] [777]
```

**Agent calls Bash**

```bash
python - <<'E'
s=open('culm.py').read()
s=s.replace('''    df = pd.read_csv(io.BytesIO(data), sep=";")
    df.columns = [c.strip().lower() for c in df.columns]
    return df''','''    df = pd.read_csv(io.BytesIO(data), sep=";")
    df.columns = [c.strip().lower() for c in df.columns]
    # A row whose three positions are all exactly 0 is a missing sample, not a position (one in
    # the dataset, the last row of S02/Triangle02.csv; finding `zero-row`). It is dropped.
    return df[~(df[["x", "y", "z"]] == 0).all(axis=1)].reset_index(drop=True)''')
s=s.replace('"""One csv file, checked against its SHA-256: columns t (s), x, y, z (m)."""','"""One csv file, checked against its SHA-256: columns t (s), x, y, z (m), without rows of zeros."""')
open('culm.py','w').write(s)
s=open('src.py').read()
old=s[s.index('dropped = e.groupby("task")'):s.index('print(dropped.reindex')]
new='''dmin = e.task.map(lambda t: culm.THRESHOLDS[t][0])
tmin = e.task.map(lambda t: culm.THRESHOLDS[t][1])
dropped = pd.DataFrame({"all": e.groupby("task").size(), "kept": e.groupby("task").keep_mean.sum(),
                        "below_D": (e.D < dmin).groupby(e.task).sum(),
                        "below_tf": (e.tf < tmin).groupby(e.task).sum(),
                        "below_v_mean": (e.vmean < culm.MIN_VEL).groupby(e.task).sum()})
'''
s=s.replace(old,new)
s=s.replace('print(files[files.path.isin(tr.path)][["path", "sha256"]].to_string(index=False))','print(files[files.path.isin(tr.path)][["path", "sha256"]].sort_values("path").to_string(index=False))')
# zero row finding cell after missing trials md
anchor='# %% md\n# S010 has three Spiral'
cell='''# %% tags=finding-zero-row
for r in files[files.path.isin(tr.path)].itertuples():
    raw = pd.read_csv(io.BytesIO(culm.read_bytes(r.path)), sep=";")
    zero = (raw[["X", "Y", "Z"]] == 0).all(axis=1)
    if zero.any():
        print(r.path, "rows", len(raw), "| rows with x = y = z = 0:", np.flatnonzero(zero).tolist())
        print(raw.tail(3).to_string())

# %% md
# One file, S02/Triangle02.csv, ends with a row whose three positions are 0, a missing sample
# written as a position at the origin. `culm.read_trial` drops such rows.

'''
s=s.replace(anchor,cell+anchor)
s=s.replace("import time\nimport warnings","import io\nimport time\nimport warnings")
open('src.py','w').write(s)
E
grep -n "finding-zero-row" src.py
```

```
199:# %% tags=finding-zero-row
```

**Agent calls Bash**

```bash
python - <<'E'
s=open('culm.py').read()
s=s.replace('''    # A row whose three positions are all exactly 0 is a missing sample, not a position (one in
    # the dataset, the last row of S02/Triangle02.csv; finding `zero-row`). It is dropped.
    return df[~(df[["x", "y", "z"]] == 0).all(axis=1)].reset_index(drop=True)''','''    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Drop rows whose three positions are all exactly 0: a missing sample, not a position (one
    in the dataset, the last row of S02/Triangle02.csv; finding `zero-row`)."""
    return df[~(df[["x", "y", "z"]] == 0).all(axis=1)].reset_index(drop=True)''')
s=s.replace('columns t (s), x, y, z (m), without rows of zeros."""','columns t (s), x, y, z (m)."""')
open('culm.py','w').write(s)
s=open('src.py').read()
a=s.index('# %% tags=finding-zero-row'); b=s.index('# %% md\n# S010 has three Spiral')
cell=s[a:b]; s=s[:a]+s[b:]
cell='''# %% tags=finding-zero-row
for p, d in raw.items():
    zero = (d[["x", "y", "z"]] == 0).all(axis=1)
    if zero.any():
        print(p, "rows", len(d), "| rows with x = y = z = 0:", np.flatnonzero(zero).tolist())
        print(d.tail(3).to_string())

# %% md
# One file, S02/Triangle02.csv, ends with a row whose three positions are 0, a missing sample
# written as a position at the origin. `culm.clean` drops such rows before the analysis.

'''
anchor='# %% md\n# ## The element pipeline under every reading'
s=s.replace(anchor,cell+anchor)
s=s.replace('data = culm.read_all(files[files.path.isin(tr.path)], workers=16)','raw = culm.read_all(files[files.path.isin(tr.path)], workers=16)\ndata = {p: culm.clean(d) for p, d in raw.items()}')
s=s.replace('nan = sum(int(d[["x", "y", "z"]].isna().sum().sum()) for d in data.values())\nprint("missing position values:", nan)',
 'nan = sum(int(d[["x", "y", "z"]].isna().sum().sum()) for d in raw.values())\nprint("missing position values:", nan, "| rows dropped as all-zero:", sum(len(raw[p]) - len(data[p]) for p in raw))')
s=s.replace("import io\nimport time","import time")
open('src.py','w').write(s)
E
grep -n "^# %%" src.py | sed -n 1,20p
```

```
1:# %% md
61:# %%
88:# %% md
93:# %% tags=sanity
119:# %% md
129:# %% tags=sanity
145:# %% md
153:# %% tags=finding-axes-swapped
158:# %% md
167:# %% tags=finding-s07-boston-labels
181:# %% md
188:# %% tags=finding-missing-trials
199:# %% md
204:# %% tags=finding-zero-row
211:# %% md
215:# %% md
225:# %%
287:# %% md
298:# %% tags=claim:fig1b-one-third-power-law
332:# %% md
```

**Agent calls Bash**

```bash
python - <<'E'
s=open('src.py').read()
s=s.replace('pen_lifts(culm.read_trial(r.path, r.sha256))','pen_lifts(data[r.path])')
open('src.py','w').write(s)
E
. $TMPDIR/venv/bin/activate && time python - <<'E' 2>&1 | grep -v "csv [0-9a-f]\{64\}" | tail -400
import pickle,os,culm, matplotlib; matplotlib.use("Agg")
files0,data0=pickle.load(open(os.environ['TMPDIR']+'/cache.pkl','rb'))
culm.read_all=lambda f,workers=8: {p:data0[p] for p in f.path}
src=open('src.py').read()
src=src.split('# %% md\n# ## figs1-noise-robustness')[0]
exec(compile(src,'src','exec'))
E
```

```
<persisted-output>
Output too large (53.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b449905-929b-4f00-964a-3f93be80557b/tool-results/bi697tdku.txt

Preview (first 2KB):
ellipse     S09 104  0.7205    0.8099 1.3507 0.4661 0.9105
expected: {'r Pure freq nu=3': (0.83, 0.04), 'r Pure freq nu=4/3': (0.86, 0.04), 'r Pure freq nu=4/5': (0.89, 0.05), 'r Pure freq nu=0': (0.86, 0.05)}
 order velocity min_v_rule per_subject_r K_unit  r Pure freq nu=3  r Pure freq nu=4/3  r Pure freq nu=4/5  r Pure freq nu=0 matches              outcome                             missed
     4  central       mean        r_mean   None            0.8253              0.8372              0.8707            0.8490     4/4           reproduced                                   
     4  central       mean      r_median   None            0.8983              0.8933              0.9142            0.9082     3/4 partially_reproduced                   r Pure freq nu=3
     4  central       peak        r_mean   None            0.8253              0.8364              0.8707            0.8482     4/4           reproduced                                   
     4  central       peak      r_median   None            0.8983              0.8932              0.9142            0.9077     3/4 partially_reproduced                   r Pure freq nu=3
     2  central       mean        r_mean   None            0.8266              0.8409              0.8748            0.8544     4/4           reproduced                                   
     2  central       mean      r_median   None            0.9010              0.8961              0.9182            0.9131     2/4 partially_reproduced r Pure freq nu=3, r Pure freq nu=0
     2  central       peak        r_mean   None            0.8266              0.8401              0.8748            0.8533     4/4           reproduced                                   
     2  central       peak      r_median   None     
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "^ *[0-9] *\(central\|forward\)" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b449905-929b-4f00-964a-3f93be80557b/tool-results/bi697tdku.txt | head -150; grep -n "Error\|Traceback" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b449905-929b-4f00-964a-3f93be80557b/tool-results/bi697tdku.txt
```

```
ellipse     S09 104  0.7205    0.8099 1.3507 0.4661 0.9105
expected: {'r Pure freq nu=3': (0.83, 0.04), 'r Pure freq nu=4/3': (0.86, 0.04), 'r Pure freq nu=4/5': (0.89, 0.05), 'r Pure freq nu=0': (0.86, 0.05)}
 order velocity min_v_rule per_subject_r K_unit  r Pure freq nu=3  r Pure freq nu=4/3  r Pure freq nu=4/5  r Pure freq nu=0 matches              outcome                             missed
expected: {'alpha Pure freq nu=3': (0.54, 0.12), 'reg r Pure freq nu=3': (0.79, 0.08), 'K Pure freq nu=3': (0.17, 0.3), 'alpha Pure freq nu=4/3': (0.69, 0.1), 'reg r Pure freq nu=4/3': (0.91, 0.02), 'K Pure freq nu=4/3': (0.01, 0.01), 'alpha Pure freq nu=4/5': (0.63, 0.09), 'reg r Pure freq nu=4/5': (0.87, 0.06), 'K Pure freq nu=4/5': (0.01, 0.01), 'alpha Pure freq nu=0': (0.6, 0.11), 'reg r Pure freq nu=0': (0.83, 0.08), 'K Pure freq nu=0': (0.04, 0.03)}
 order velocity min_v_rule per_subject_r K_unit  alpha Pure freq nu=3  reg r Pure freq nu=3  K Pure freq nu=3  alpha Pure freq nu=4/3  reg r Pure freq nu=4/3  K Pure freq nu=4/3  alpha Pure freq nu=4/5  reg r Pure freq nu=4/5  K Pure freq nu=4/5  alpha Pure freq nu=0  reg r Pure freq nu=0  K Pure freq nu=0 matches              outcome                                                                                                                           missed
expected: {'r Boston cursive': (0.88, 0.04), 'r Boston capitals': (0.84, 0.03), 'r Harvard cursive': (0.86, 0.04), 'r Harvard capitals': (0.81, 0.06)}
 order velocity min_v_rule per_subject_r K_unit  r Boston cursive  r Boston capitals  r Harvard cursive  r Harvard capitals matches              outcome                                                 missed

variant, S07 left out of both Boston tasks, main reading
           n_subjects  r_mean         r_median           slope           reg_r               K        
                         mean     std     mean     std    mean     std    mean     std    mean     std
task                                                 
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b449905-929b-4f00-964a-3f93be80557b/tool-results/bi697tdku.txt; grep -n "outcome\|expected\|samples used\|^ *axes\|^ *xy\|^ *xyz" $F | cut -c1-200 | head -40; wc -l $F
```

```
2:expected: {'r Pure freq nu=3': (0.83, 0.04), 'r Pure freq nu=4/3': (0.86, 0.04), 'r Pure freq nu=4/5': (0.89, 0.05), 'r Pure freq nu=0': (0.86, 0.05)}
3: order velocity min_v_rule per_subject_r K_unit  r Pure freq nu=3  r Pure freq nu=4/3  r Pure freq nu=4/5  r Pure freq nu=0 matches              outcome                             missed
14:expected: {'alpha Pure freq nu=3': (0.54, 0.12), 'reg r Pure freq nu=3': (0.79, 0.08), 'K Pure freq nu=3': (0.17, 0.3), 'alpha Pure freq nu=4/3': (0.69, 0.1), 'reg r Pure freq nu=4/3': (0.91, 0.02)
15: order velocity min_v_rule per_subject_r K_unit  alpha Pure freq nu=3  reg r Pure freq nu=3  K Pure freq nu=3  alpha Pure freq nu=4/3  reg r Pure freq nu=4/3  K Pure freq nu=4/3  alpha Pure freq nu
31:expected: {'r Boston cursive': (0.88, 0.04), 'r Boston capitals': (0.84, 0.03), 'r Harvard cursive': (0.86, 0.04), 'r Harvard capitals': (0.81, 0.06)}
32: order velocity min_v_rule per_subject_r K_unit  r Boston cursive  r Boston capitals  r Harvard cursive  r Harvard capitals matches              outcome                                             
52:expected: {'alpha Boston cursive': (0.6, 0.04), 'reg r Boston cursive': (0.76, 0.08), 'K Boston cursive': (0.00154, 0.00242), 'alpha Boston capitals': (0.65, 0.08), 'reg r Boston capitals': (0.68, 
53: order velocity min_v_rule per_subject_r K_unit  alpha Boston cursive  reg r Boston cursive  K Boston cursive  alpha Boston capitals  reg r Boston capitals  K Boston capitals  alpha Harvard cursive
69:expected: {'r 3D can of soda': (0.79, 0.05), 'r 3D random': (0.84, 0.03)}
70: order velocity min_v_rule per_subject_r K_unit  r 3D can of soda  r 3D random matches        outcome                        missed
81:expected: {'alpha 3D can of soda': (0.64, 0.03), 'reg r 3D can of soda': (0.94, 0.02), 'K 3D can of soda': (0.0031, 0.00232), 'alpha 3D random': (0.64, 0.05), 'reg r 3D random': (0.72, 0.05), 'K 3D
82: order velocity min_v_rule per_subject_r K_unit  alpha 3D can of soda  reg r 3D ca
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - > $TMPDIR/dev.txt 2>&1 <<'E'
import pickle,os,culm, matplotlib; matplotlib.use("Agg")
files0,data0=pickle.load(open(os.environ['TMPDIR']+'/cache.pkl','rb'))
culm.read_all=lambda f,workers=8: {p:data0[p] for p in f.path}
src=open('src.py').read()
src=src.split('# %% md\n# ## figs1-noise-robustness')[0]
exec(compile(src,'src','exec'))
E
grep -v "csv [0-9a-f]\{64\}" $TMPDIR/dev.txt > $TMPDIR/dev2.txt; wc -l $TMPDIR/dev2.txt; grep -n "element tables in" $TMPDIR/dev2.txt
```

```
626 /tmp/claude-1001/dev2.txt
86:element tables in 9 s
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev2.txt",
 "offset": 86,
 "limit": 200
}
```

```
86	element tables in 9 s
87	elements before thresholds: 48566 | kept (mean rule): 26103 | kept (peak rule): 26146
88	                   all  kept  below_D  below_tf  below_v_mean
89	task                                                         
90	ellipse           2193  1125     1051       771          1002
91	pf3               1330   846      483       335           451
92	pf4_3             2969  2509      458       328           424
93	pf4_5             4677  4131      546       381           486
94	pf0               6043  3803     2226      1295          1745
95	boston_cu         1802  1242      551       344           328
96	boston_ca         2289  1480      799       483           453
97	harvard_cu        2375  1448      923       635           644
98	harvard_ca        3882  1945     1926      1177          1327
99	can               2655  1489     1156       824           921
100	random            4746  4229      224       474           104
101	oned_targets     12307   935    11371      9942         10944
102	oned_no_targets   1298   921      377       325           344
103	
104	main reading, mean (SD) over subjects
105	                n_subjects  r_mean         r_median           slope           reg_r               K        
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev2.txt",
 "offset": 286,
 "limit": 340
}
```

```
286	     2  central       mean          None      m                0.6057                0.8157      4.511000e-03                 0.6854                 0.8321       4.955000e-03                 0.5924                 0.7573       2.341000e-02                  0.6697                  0.7763        3.181000e-02    7/12 partially_reproduced K Boston cursive, reg r Boston capitals, K Boston capitals, K Harvard cursive, K Harvard capitals
287	     2  central       mean          None     cm                0.6057                0.8157      4.511000e-07                 0.6854                 0.8321       4.955000e-07                 0.5924                 0.7573       2.341000e-06                  0.6697                  0.7763        3.181000e-06   11/12 partially_reproduced                                                                             reg r Boston capitals
288	     2  central       mean          None     mm                0.6057                0.8157      4.511000e-09                 0.6854                 0.8321       4.955000e-09                 0.5924                 0.7573       2.341000e-08                  0.6697                  0.7763        3.181000e-08   11/12 partially_reproduced                                                                             reg r Boston capitals
289	     2  central       peak          None      m                0.6110                0.8162      4.938000e-03                 0.6854                 0.8321       4.955000e-03                 0.5924                 0.7573       2.341000e-02                  0.6784                  0.7785        3.491000e-02    7/12 partially_reproduced K Boston cursive, reg r Boston capitals, K Boston capitals, K Harvard cursive, K Harvard capitals
290	     2  central       peak          None     cm                0.6110                0.8162      4.938000e-07                 0.6854                 0.8321       4.955000e-07                 0.5924                 0.7573       2.341000e-06 
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python - <<'E'
s=open('src.py').read()
s=s.replace('rows.append(dict(subject=r.subject, size=r.index, axes=axes_name, order=order, slope=s, used=frac))','rows.append(dict(subject=r.subject, ellipse=r.index, speed_axes=axes_name, order=order, slope=s, used=frac))')
s=s.replace('for (axes_name, order), d in PL.groupby(["axes", "order"]):','for (axes_name, order), d in PL.groupby(["speed_axes", "order"]):')
s=s.replace('res.append(dict(axes=axes_name,','res.append(dict(speed_axes=axes_name,')
s=s.replace('print(PL[(PL.axes == "xy") & (PL.order == 4)].pivot(index="subject", columns="size", values="slope")','print(PL[(PL.speed_axes == "xy") & (PL.order == 4)].pivot(index="subject", columns="ellipse", values="slope")')
s=s.replace('print(PL[(PL.axes == "xyz") & (PL.order == 4)].pivot(index="subject", columns="size", values="slope")','print(PL[(PL.speed_axes == "xyz") & (PL.order == 4)].pivot(index="subject", columns="ellipse", values="slope")')
s=s.replace('''            w = stats.wilcoxon(x, y)
''','''            w = stats.wilcoxon(x, y)
            d_xy = x - y
            ranks = stats.rankdata(np.abs(d_xy))
            w_plus = ranks[d_xy > 0].sum()             # R's V, the sum of positive ranks
''')
s=s.replace('n_y=int((d.axis == culm.PAPER_Y).sum()), W=w.statistic,','n_y=int((d.axis == culm.PAPER_Y).sum()), W_min=w.statistic, W_plus=w_plus,')
open('src.py','w').write(s)
E
grep -n "speed_axes\|W_plus" src.py | head
```

```
Tue Dec  8 12:44:20 UTC 2026
314:            rows.append(dict(subject=r.subject, ellipse=r.index, speed_axes=axes_name, order=order, slope=s, used=frac))
318:for (axes_name, order), d in PL.groupby(["speed_axes", "order"]):
322:    res.append(dict(speed_axes=axes_name, order=order, median=round(med, 4), min=round(d.slope.min(), 3),
328:print(PL[(PL.speed_axes == "xy") & (PL.order == 4)].pivot(index="subject", columns="ellipse", values="slope").round(3).to_string())
330:print(PL[(PL.speed_axes == "xyz") & (PL.order == 4)].pivot(index="subject", columns="ellipse", values="slope").round(3).to_string())
722:                             n_y=int((d.axis == culm.PAPER_Y).sum()), W_min=w.statistic, W_plus=w_plus, p=w.pvalue,
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - <<'E' 2>&1 | tail -30
import time, numpy as np, pandas as pd, zlib, culm, resource
src=open('src.py').read()
sim_src=src.split('# %% tags=claim:figs1-noise-robustness')[1]
defs=sim_src.split('NOISE = ')[0]
exec(defs)
rng=np.random.default_rng(1)
t0=time.time()
out=[]
for dmax in (2.0,1.0,0.2):
  for noise in [0,1e-4,5e-4,1e-3,5e-3]:
    for i in range(10):
      out.append((dmax,noise,*analyse(simulate(rng,dmax,0.5,noise))))
print((time.time()-t0)/len(out)*1000,'ms per series')
d=pd.DataFrame(out,columns=['dmax','noise','slope','n','peaks']); print(d.groupby(['dmax','noise']).mean())
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3,'MB')
E
```

```
18.666079839070637 ms per series
                slope     n     peaks
dmax noise                           
0.2  0.0000  0.999257  30.0  1.000000
     0.0001  1.013263  29.8  1.124483
     0.0005  0.981334  30.0  1.430000
     0.0010  0.947969  30.0  1.763333
     0.0050  0.707088  30.1  2.935740
1.0  0.0000  1.000069  30.0  1.000000
     0.0001  1.004735  30.0  1.020000
     0.0005  1.007801  30.0  1.136667
     0.0010  0.991921  30.0  1.206667
     0.0050  0.877109  30.7  1.688371
2.0  0.0000  1.000000  30.0  1.000000
     0.0001  0.999571  30.0  1.010000
     0.0005  1.007494  30.0  1.056667
     0.0010  1.014141  29.8  1.160230
     0.0050  0.856763  30.7  1.409704
150.596 MB
```

**Agent calls Bash**

```bash
cat > requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
pandas
requests
scikit-posthocs
scipy
E
cat > entry.yaml <<'E'
schema_version: 1
name: miranda-2018
type: reproduction
title: Movement elements that scale with movement size (Miranda et al. 2018)
description: Tests the findings of Miranda, Daneault, Vergara-Diaz et al. (2018) on PhysioNet culm
  1.0.0, the hand and pen trajectories of ten subjects drawing ellipses and pure frequency figures,
  writing, reaching for a can, moving at random and sliding a pen along a ruler. It cuts each axis'
  velocity into movement elements at its zero crossings and tests their fit to the minimum-jerk
  profile, their scaling with displacement, the constant K, and the statistics of the supplement.
license: Apache-2.0
notebooks:
- path: reproduce_miranda_2018.ipynb
  title: Reproducing Miranda et al. (2018) from PhysioNet culm
  runtime_minutes: 8
helpers:
- culm.py
related:
- id: physionet:culm/1.0.0
  relation: uses_data
- id: doi:10.1038/s41598-018-29470-y
  relation: reproduces
E
grep -n "def cmd_lock\|def lock\|python" ../../tools/entry.py | head -20
```

```
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
206:        if entry.get("python") and locked_for and locked_for.group(1) != str(entry["python"]):
208:                         f"says {entry['python']}; run `tools/entry.py lock`")
501:LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")
504:def python_of(entry_dir: Path) -> str:
505:    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
508:    if entry.get("python"):
509:        return str(entry["python"])
518:def set_python(entry_dir: Path, version: str) -> None:
519:    """Write `python: "<version>"` into entry.yaml, replacing the field or adding it after `license`."""
522:    line = f'python: "{version}"'
523:    if re.search(r"^python:.*$", text, re.M):
524:        text = re.sub(r"^python:.*$", line, text, count=1, flags=re.M)
532:def lock(entry_dir: Path, version: str | None = None) -> int:
534:    version = version or python_of(entry_dir)
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python $TMPDIR/py2nb.py src.py reproduce_miranda_2018.ipynb && cd ../.. && python tools/entry.py lock entries/miranda-2018 2>&1 | tail -5 && cat entries/miranda-2018/entry.yaml | grep python
```

```
wrote miranda-2018/requirements.lock.txt (Python 3.13, with hashes)
python: "3.13"
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py run entries/miranda-2018 2>&1 | tail -15
```

```
Tue Dec  8 12:44:42 UTC 2026
[32m     60[39m [38;5;28;01mexcept[39;00m [38;5;167;01mException[39;00m [38;5;28;01mas[39;00m ex:
[32m     61[39m     result[[32m0[39m] = ex

[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/miranda-2018/.venv/lib/python3.13/site-packages/fsspec/implementations/http.py:460[39m, in [36mHTTPFileSystem._info[39m[34m(self, url, **kwargs)[39m
[32m    457[39m     [38;5;28;01mexcept[39;00m [38;5;167;01mException[39;00m [38;5;28;01mas[39;00m exc:
[32m    458[39m         [38;5;28;01mif[39;00m policy == [33m"[39m[33mget[39m[33m"[39m:
[32m    459[39m             [38;5;66;03m# If get failed, then raise a FileNotFoundError[39;00m
[32m--> [39m[32m460[39m             [38;5;28;01mraise[39;00m [38;5;167;01mFileNotFoundError[39;00m(url) [38;5;28;01mfrom[39;00m[38;5;250m [39m[34;01mexc[39;00m
[32m    461[39m         logger.debug([33m"[39m[33m"[39m, exc_info=exc)
[32m    463[39m [38;5;28;01mreturn[39;00m {[33m"[39m[33mname[39m[33m"[39m: url, [33m"[39m[33msize[39m[33m"[39m: [38;5;28;01mNone[39;00m, **info, [33m"[39m[33mtype[39m[33m"[39m: [33m"[39m[33mfile[39m[33m"[39m}

[31mFileNotFoundError[39m: https://physionet.org/files/culm/1.0.0/S05/Spiral02.csv


FAIL  reproduce_miranda_2018.ipynb  (93 s)

real	1m41.605s
user	0m11.031s
sys	0m3.680s
```

**Agent calls Bash**

```bash
cd entries/miranda-2018 && python - <<'E'
s=open('culm.py').read()
s=s.replace('''def read_bytes(path: str) -> bytes:
    with fsspec.open(BASE + path, block_size=2**20) as f:
        return f.read()''','''def read_bytes(path: str, attempts: int = 4) -> bytes:
    """One file whole. PhysioNet sometimes fails a request under load; it is retried, and the
    last failure is raised."""
    for k in range(attempts):
        try:
            with fsspec.open(BASE + path, block_size=2**20) as f:
                return f.read()
        except (FileNotFoundError, OSError):
            if k == attempts - 1:
                raise
            time.sleep(2 * (k + 1))''')
s=s.replace("import re\n","import re\nimport time\n",1)
s=s.replace("def file_list(checksums: dict | None = None) -> pd.DataFrame:","def file_list() -> tuple[pd.DataFrame, str]:")
s=s.replace('''    with fsspec.open(BASE + "SHA256SUMS.txt", block_size=2**20) as f:
        text = f.read().decode()''','''    text = read_bytes("SHA256SUMS.txt").decode()''')
s=s.replace('"""The version\'s SHA256SUMS.txt as a table: path, sha256, subject, name, prefix, task, index."""','"""The version\'s SHA256SUMS.txt as a table (path, sha256, subject, name, prefix, task, index),\n    and the SHA-256 of SHA256SUMS.txt itself."""')
open('culm.py','w').write(s)
s=open('src.py').read()
s=s.replace("workers=16","workers=6")
open('src.py','w').write(s)
E
grep -n "def read_bytes" -A12 culm.py | head -3; . $TMPDIR/venv/bin/activate && python $TMPDIR/py2nb.py src.py reproduce_miranda_2018.ipynb && cd ../.. && time python tools/entry.py run entries/miranda-2018 2>&1 | tail -5
```

```
83:def read_bytes(path: str, attempts: int = 4) -> bytes:
84-    """One file whole. PhysioNet sometimes fails a request under load; it is retried, and the
85-    last failure is raised."""

[31mClientResponseError[39m: 502, message='Bad Gateway', url='https://physionet.org/files/culm/1.0.0/S03/BostonCA01.csv'


FAIL  reproduce_miranda_2018.ipynb  (97 s)

real	1m43.594s
user	0m10.934s
sys	0m3.538s
```

**Agent calls Bash**

```bash
cd entries/miranda-2018 && python - <<'E'
s=open('culm.py').read()
s=s.replace("        except (FileNotFoundError, OSError):","        except Exception:  # noqa: BLE001 (HTTP 502 comes as aiohttp.ClientResponseError)")
s=s.replace("def read_bytes(path: str, attempts: int = 4) -> bytes:","def read_bytes(path: str, attempts: int = 6) -> bytes:")
s=s.replace("            time.sleep(2 * (k + 1))","            time.sleep(3 * (k + 1))")
open('culm.py','w').write(s)
E
curl -sI https://physionet.org/files/culm/1.0.0/S03/BostonCA01.csv | head -5; cd ../.. && time python tools/entry.py run entries/miranda-2018 2>&1 | tail -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
ls executed/miranda-2018/; python3 - <<'E' > $TMPDIR/out.txt
import json
nb=json.load(open('executed/miranda-2018/reproduce_miranda_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    tags=c.get('metadata',{}).get('tags')
    print(f'===== cell {i} {tags}')
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        t=''.join(t) if isinstance(t,list) else t
        print('\n'.join(l for l in t.splitlines() if not l.strip().endswith('.csv') and len(l.split())!=2 or 'S' not in l[:6]))
E
grep -n "=====" $TMPDIR/out.txt
```

```
reproduce_miranda_2018.ipynb
result.json
1:===== cell 1 None
350:===== cell 3 ['sanity']
391:===== cell 5 ['sanity']
410:===== cell 7 ['finding-axes-swapped']
418:===== cell 9 ['finding-s07-boston-labels']
428:===== cell 11 ['finding-missing-trials']
432:===== cell 13 ['finding-zero-row']
438:===== cell 16 None
492:===== cell 18 ['claim:fig1b-one-third-power-law']
527:===== cell 20 ['claim:fig1c-two-elements-per-repetition']
556:===== cell 22 ['claim:ellipse-group']
602:===== cell 24 ['claim:purefreq-shape']
615:===== cell 26 ['claim:purefreq-scaling']
633:===== cell 28 ['claim:handwriting-shape']
655:===== cell 30 ['claim:handwriting-scaling']
673:===== cell 32 ['claim:threed-shape']
686:===== cell 34 ['claim:threed-scaling']
704:===== cell 36 ['claim:oned-with-targets']
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,6p $TMPDIR/out.txt; sed -n 340,560p $TMPDIR/out.txt
```

```
===== cell 1 None
SHA-256 of SHA256SUMS.txt: 61fa2cf0071496489d567112ef5e03199e3e315f93d6250e2700b8b3e86cec9c
read and checked 431 csv files in 146 s
                     path                                                           sha256
      S010/Bostonca01.csv bbcbcb4110741407307236b7249db0ba4cca36aa04816f4e8d59a17dfa35e216
      S010/Bostonca02.csv 2f9a6d7836368be62f9425208b6bc411e1c6f148fdd47af97561a339753fb57d
         S09/Spiral01.csv 6f4e137b43b53d16350c4d8a0b830f8dfe59801b571dcea4f43141c5e76ce447
         S09/Spiral02.csv 4f290d30edadbb7983ab63f676fa7a02b440f1582c2fd1d32cc57ac097d4614e
         S09/Spiral03.csv 7bac742f8a34118283bb313c03b3c5106cc281e49b6fe50a31ae819dbe1f629b
         S09/Spiral04.csv f242832d6e9cf88814ab8860a33b004cff6e0011ad38589d40a716e01911a3df
       S09/Triangle01.csv 60e29519346f7466781889351f3cd75a2df2892718ff9d5982df52d7e97542a9
       S09/Triangle02.csv 325847059bc400d4649a5a933f920ca4078759fc2653bc5506cd88955899bbc6
       S09/Triangle03.csv eaf136335fc9eda5be044623b5f1f859e9530d7e93da410632aef121894f970d
       S09/Triangle04.csv b9e9af79cd8cfa4114c05095749e6b486887bf7d645bd1e34261bf77fc134702
      S09/Unplanned01.csv d02c5b9949445ae6b243b8f839fccbead70a5e9e37deb8ef3245816a18e8fd0f
      S09/Unplanned02.csv 19c10076c292cecb3b9e0db0b6809ca91a31a5ef7be33ae9fedcae50ca6233da
===== cell 3 ['sanity']
files per subject and task (13 tasks of the paper; S07 Boston cursive relabelled, see below)
subject          S010  S011  S02  S03  S04  S05  S06  S07  S08  S09
task                                                               
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 946,1100p $TMPDIR/out.txt; date -u
```

```
===== cell 50 ['claim:tables2-x-y-profiles']
min_v_rule reading       task  n_x  n_y  W_min  W_plus      p  p_bonf   sig  pct_rel  pct_sym
      mean       a    ellipse  557  568    7.0   203.0 0.0000  0.0003  True   9.1194   9.9455
      mean       a        pf3  437  409   32.0   178.0 0.0049  0.0437  True  19.2959  17.5929
      mean       a      pf4_3 1241 1268    5.0   205.0 0.0000  0.0002  True   4.7396   4.6294
      mean       a      pf4_5 2054 2077   32.0   178.0 0.0049  0.0437  True   2.5371   2.5048
      mean       a        pf0 1895 1908   48.0   162.0 0.0328  0.2949 False   1.3835   3.2216
      mean       a  boston_cu  591  651  104.0   106.0 0.9854  1.0000 False  -0.3278   4.1687
      mean       a  boston_ca  770  710   25.0   185.0 0.0017  0.0152  True   6.5169   6.3108
      mean       a harvard_cu  656  792   75.0    75.0 0.2774  1.0000 False  -0.6757   4.4254
      mean       a harvard_ca  940 1005  102.0   108.0 0.9273  1.0000 False   1.8351   4.9569
      mean       b    ellipse  557  568    6.0   204.0 0.0000  0.0002  True  10.3343  10.8002
      mean       b        pf3  437  409   32.0   178.0 0.0049  0.0437  True  19.7069  17.9366
      mean       b      pf4_3 1241 1268    5.0   205.0 0.0000  0.0002  True   4.7343   4.6243
      mean       b      pf4_5 2054 2077   33.0   177.0 0.0056  0.0502 False   2.4888   2.4576
      mean       b        pf0 1895 1908   46.0   164.0 0.0266  0.2398 False   1.3821   2.9592
      mean       b  boston_cu  591  651  104.0   106.0 0.9854  1.0000 False  -0.6197   3.8731
      mean       b  boston_ca  770  710   27.0   183.0 0.0023  0.0209  True   6.5898   6.3778
      mean       b harvard_cu  656  792   72.0    72.0 0.2305  1.0000 False  -1.0320   4.5332
      mean       b harvard_ca  940 1005   96.0    96.0 0.7562  1.0000 False   1.4323   5.1913
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,200p attempts/fouke-2025-01.yaml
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 200,400p attempts/fouke-2025-01.yaml | grep -v "^    " | head -60; grep -n "findings:" -A40 attempts/fouke-2025-01.yaml | head -60; ls schemas; grep -n "assumed\|seed_sensitive\|kind\b" schemas/attempt*.json | head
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
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['outcomes']['items'],indent=0)[:4000]); print(list(s['properties'])); print(s.get('required'))
print(json.dumps(s['properties']['findings']['items'],indent=0)[:3000])
print(json.dumps(s['properties']['provenance'],indent=0)[:2500])
print(json.dumps(s['properties']['datasets'],indent=0)[:1500])
"
```

```
{
"type": "object",
"additionalProperties": false,
"required": [
"claim",
"outcome"
],
"properties": {
"claim": {
"description": "Claim id from the target's claims file.",
"type": "string"
},
"outcome": {
"enum": [
"reproduced",
"partially_reproduced",
"not_reproduced",
"blocked"
],
"description": "Describes the result, not the method: whether the effect the claim states was found. Differences in method from the paper go in `deviations`."
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/miranda-2018 && python3 - <<'E'
s=open('src.py').read()
s=s.replace("import matplotlib.pyplot as plt\n","")
s=s.replace('''print("\\nrange of per-subject values, main reading")''','''print("\\nper-subject mean shape r (main reading)")
print(P[MAIN].pivot(index="subject", columns="task", values="r_mean")[culm.TASKS].round(3).to_string())
print("\\nper-subject scaling exponent (main reading)")
print(P[MAIN].pivot(index="subject", columns="task", values="slope")[culm.TASKS].round(3).to_string())
print("\\nrange of per-subject values, main reading")''')
s=s.replace('''S = sim.groupby(["seed", "tf", "dmax", "noise"])[["slope", "n", "peaks"]].mean().reset_index()
print(S[S.seed == base_seed].round(3).to_string(index=False))''','''S = sim.groupby(["seed", "tf", "dmax", "noise"])[["slope", "n", "peaks"]].mean().reset_index()
print(S[S.seed == base_seed].assign(noise_mm=lambda d: d.noise * 1000).drop(columns="noise").round(3).to_string(index=False))''')
open('src.py','w').write(s)
E
grep -n "matplotlib" src.py culm.py requirements.in
```

```
requirements.in:3:matplotlib
```

**Agent calls Bash**

```bash
sed -i '/^matplotlib$/d' requirements.in && cat > $TMPDIR/results.py <<'E'
R = {
"fig1b-one-third-power-law": """**Result: not reproduced.** With speed over x and y the median slope over subjects and ellipses is 0.358 (filter order 4; 0.363 with order 2), inside 0.30 to 0.37, but no subject has 4 of its 5 ellipses in that range: the best has 2 or 3. With x, y and z the median is 0.420 (0.427), outside. Per-trial slopes range from 0.17 to 0.83, and S05, the fastest subject, has 0.62 to 0.83 on its four larger ellipses. All four readings give the same outcome.""",
"fig1c-two-elements-per-repetition": """**Result: reproduced.** The median number of retained x elements per repetition is 2.0 under every reading (1.6 to 4.4 over trials). S02 has 4.0 to 4.4 per repetition on every ellipse. With the files' X column in place of the paper's x the median is 2.2, outside 2 +/- 0.2.""",
"ellipse-group": """**Result: partially reproduced.** Under the main reading the shape correlation is 0.805 (0.77 +/- 0.07), the exponent 0.640 (0.56 +/- 0.12) and the regression correlation 0.939 (0.89 +/- 0.05), all inside; mean K is 1.20 with D in m against 0.43 +/- 0.38, and 1.2E-4 or 1.2E-6 with D in cm or mm, outside under every unit. Every reading matches 1 to 3 of the 4 values: with per-subject medians the shape correlation is 0.850, outside, and with the peak velocity rule the regression correlation is 0.941, just above 0.94. Per-subject K runs from 0.0002 (S05) to 3.47.""",
"purefreq-shape": """**Result: reproduced, resting on the per-subject mean (O6).** With per-subject means the four correlations are 0.825, 0.837, 0.871 and 0.849 (nu = 3, 4/3, 4/5, 0), all inside the paper's SDs, under both filter orders and both velocity rules. With per-subject medians they are 0.893 to 0.918, and nu = 3 (0.898 to 0.901) falls outside 0.83 +/- 0.04, so 2 or 3 of 4 match.""",
"purefreq-scaling": """**Result: partially reproduced.** The exponents 0.573, 0.752, 0.671 and 0.650 are all inside the paper's SDs. The regression correlations 0.903, 0.945, 0.940 and 0.911 are all higher than the paper's 0.79, 0.91, 0.87 and 0.83, and outside its SDs. Of the K values with D in m, 0.245 (nu = 3) and 0.0131 (nu = 4/5) match and 0.026 and 0.085 do not. 6 of 12 match with D in m and 7 of 12 with D in cm or mm, under every reading.""",
"handwriting-shape": """**Result: partially reproduced.** Boston cursive 0.845 and Harvard cursive 0.821 match; Boston capitals 0.796 (0.84 +/- 0.03) and Harvard capitals 0.732 (0.81 +/- 0.06) are below. With per-subject medians 1 of 4 matches. Leaving S07 out of the Boston tasks gives 0.849 and 0.792, the same pattern.""",
"handwriting-scaling": """**Result: partially reproduced.** The four exponents (0.610, 0.685, 0.587, 0.666) match. Of the regression correlations (0.812, 0.834, 0.755, 0.777) three match and Boston capitals (0.834 against 0.68 +/- 0.11) does not. K with D in m (4.5E-3, 5.0E-3, 2.4E-2, 2.9E-2) is above all four tolerances; with D in cm or mm every K matches. 7 of 12 values match with D in m and 11 of 12 with D in cm or mm, under every reading.""",
"threed-shape": """**Result: reproduced, resting on the per-subject mean (O6).** With per-subject means the correlation is 0.754 for the can (0.79 +/- 0.05) and 0.825 for random movements (0.84 +/- 0.03), under every filter order and velocity rule. With per-subject medians they are 0.858 and 0.928, both outside.""",
"threed-scaling": """**Result: partially reproduced.** The exponents 0.666 (can) and 0.668 (random) and the can regression correlation 0.957 match. The random-movement regression correlation is 0.910 against 0.72 +/- 0.05. The can K is 9.6E-3 with D in m, above 3.10E-3 +/- 2.32E-3 (and below it in cm or mm); the random K (3.3E-4) matches. 4 of 6 values match under the main reading, 3 or 4 under the others.""",
"oned-with-targets": """**Result: partially reproduced.** Under the main reading the shape correlation 0.832 (0.89 +/- 0.03) and the exponent 0.581 (0.55 +/- 0.03) are outside, the regression correlation 0.921 is inside, and K is 0.0178 with D in m, outside 7.03E-3 +/- 7.24E-3 (inside with D in cm or mm). With per-subject medians the shape correlation is 0.898, inside. The exponent is outside under every named reading (0.581 to 0.591); only the forward-difference variant of O2 brings it to 0.580, on the bound. With the files' X column only 5 subjects have elements at all.""",
"oned-without-targets": """**Result: partially reproduced.** The shape correlation is 0.131 +/- 0.136 (0.13 +/- 0.13), and 0.087 with per-subject medians, inside. The correlation of log mean velocity with log displacement is 0.281 (0.249 with filter order 2), and 0.203 on linear values, all outside 0.08 +/- 0.08. Per subject it runs from 0.081 to 0.653.""",
"fig6a-friedman": """**Result: not reproduced, resting on the main reading.** Chi-squared is 64.30 with 12 degrees of freedom (p = 3.7E-9), 0.20 below the lower bound of 64.50; p < 0.05 holds. Across the readings chi-squared runs from 58.9 to 64.6, and one of them (order 4, peak rule, per-subject means) gives 64.63, inside. The paper's p (3.95E-10) is the 13-degree tail of 71.67, where 13 tasks give 12 degrees.""",
"fig6a-tables1-conover": """**Result: reproduced, resting on the main reading.** 1D without targets differs from all 12 other tasks (p from 8.8E-14 to 0.040, the largest against Harvard capitals), and the other tasks' mean correlations lie in 0.732 to 0.871, inside 0.69 to 0.98. 31 of the 66 other pairs differ at p < 0.05. One named reading (order 2, peak rule, per-subject medians) gives 11 of 12, partially reproduced.""",
"fig6bc-scaling-range": """**Result: reproduced.** Under every reading the task mean exponents run from 0.573 (nu = 3) to 0.752 (nu = 4/3), inside 0.486 to 0.759, and the regression correlations from 0.755 to 0.957, inside 0.576 to 1. The lowest correlation, 0.755, is higher than the paper's 0.64 by more than 10%; the criterion judges the widened range, which holds.""",
"tables4-exponent-ttests": """**Result: reproduced.** Against 2/3 the 95% interval includes the value for 7 of 12 tasks (8 against 0.66), and where it does not the nearer bound is at most 0.054 from 2/3 (1D with targets, 0.550 to 0.613). Every reading gives 7 to 9 tasks. The tasks excluded against 2/3 are nu = 3, nu = 4/3, Boston cursive, Harvard cursive and 1D with targets; Table S4 also excludes nu = 3, Boston cursive, Harvard cursive and 1D with targets.""",
"table1-k-varies-across-subjects": """**Result: partially reproduced.** K varies greatly across subjects: its coefficient of variation is 0.85 to 2.56 under the main reading, at least 0.68 for all 12 tasks under every reading. The range does not match: with D in m the lowest task mean is 3.3E-4 (random, against 6.45E-4 +/- 6.45E-5) and the highest 1.20 (ellipse, against 0.43 +/- 0.043), and with D in cm or mm both are smaller still. The ordering, lowest for random movements and highest for ellipses, matches.""",
"tables2-x-y-profiles": """**Result: not reproduced.** Under every reading the adjusted test finds more tasks than the paper's two: ellipse, nu = 3, nu = 4/3 and Boston capitals, and nu = 4/5 when profiles are pooled (reading a). The median difference for ellipses is 9.1 to 10.8% as (x - y)/y and 9.9 to 11.4% as the symmetric difference, inside 11 +/- 1.1 under most readings; for nu = 4/3 it is 4.6 to 4.9%, outside 4 +/- 0.4. The sums of positive ranks are about 210 minus the paper's W for most tasks (ellipse 203 against 10, nu = 4/3 205 against 4), so the paper's differences have the opposite sign under the paper's axes as read here.""",
"tables3-xyz-profiles": """**Result: reproduced.** The Friedman p is 0.116 to 0.165 for the can and 0.861 to 0.951 for random movements, above 0.05 under every reading. The largest difference between axes in the mean normalized profile is 0.18 for the can, where z elements rise more slowly and peak later than x and y, and 0.07 for random movements.""",
"figs1-noise-robustness": """**Result: partially reproduced, resting on the simulation details assumed.** For noise up to 1 mm the number of elements found stays between 29.1 and 30.0 of 30 in every set, and the mean slope within 10% of its noise-free value 1.0 in 5 of 6 sets (0.883 to 1.000 for 1 s elements with Dmax = 0.2 m). The mean number of peaks per element rises above 1.1 at 1 mm in every set (1.13 to 5.03 over the five seeds), so that part does not hold with peaks counted as local maxima of the filtered speed. The five seeds give the same outcome.""",
}
import re,sys
s=open(sys.argv[1]).read()
for cid, text in R.items():
    tag=f"# %% tags=claim:{cid}\n"
    i=s.index(tag)
    j=s.find("\n# %%", i+len(tag))
    md="\n# %% md\n" + "\n".join("# "+l for l in text.splitlines()) + "\n"
    if j==-1: s=s.rstrip("\n")+"\n"+md
    else: s=s[:j]+"\n"+md+s[j:]
open(sys.argv[1],'w').write(s)
E
cp src.py $TMPDIR/src_backup.py; python3 $TMPDIR/results.py src.py; grep -c "Result:" src.py
```

```
19
```

**Agent calls Bash**

```bash
cat >> src.py <<'E'

# %% md
# ## Summary
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# | Claim | Outcome | Rests on an assumption |
# |---|---|---|
# | fig1b-one-third-power-law | not reproduced | no |
# | fig1c-two-elements-per-repetition | reproduced | no |
# | ellipse-group | partially reproduced (K too large) | no |
# | purefreq-shape | reproduced | per-subject mean (O6) |
# | purefreq-scaling | partially reproduced (regression r higher, two K) | no |
# | handwriting-shape | partially reproduced (capitals lower) | no |
# | handwriting-scaling | partially reproduced | no |
# | threed-shape | reproduced | per-subject mean (O6) |
# | threed-scaling | partially reproduced | no |
# | oned-with-targets | partially reproduced | no |
# | oned-without-targets | partially reproduced | no |
# | fig6a-friedman | not reproduced (64.30 against 64.50 to 78.84) | main reading |
# | fig6a-tables1-conover | reproduced | main reading |
# | fig6bc-scaling-range | reproduced | no |
# | tables4-exponent-ttests | reproduced | no |
# | table1-k-varies-across-subjects | partially reproduced (variability yes, range no) | no |
# | tables2-x-y-profiles | not reproduced | no |
# | tables3-xyz-profiles | reproduced | no |
# | figs1-noise-robustness (simulation, counted apart) | partially reproduced | simulation details |
#
# **How the analysis differs from the paper's.** The paper's code is not public. The filter design,
# the velocity estimate, the rule for the 1 cm/s minimum, how element correlations are summarized
# per subject, the units of K and the units paired in Table S2 are not given; every reading the
# claims file names is run, and outcomes that depend on the choice rest on the main reading (order
# 4 Butterworth, central differences, mean velocity rule, per-subject mean, D in m). The incomplete
# segments at the ends of each trial are dropped. Each file holds one marker, so the pen tip and
# hand readings for the random movements (O3) and positions relative to the sternum cannot be run.
# S07's last three Boston files are taken as cursive. The noise simulation fills in the element
# duration, the gaps and the peak count, which the supplement does not give.
#
# **What was found about the dataset.** The files' Y column is the paper's medio-lateral x and the
# files' X the antero-posterior y (`finding-axes-swapped`). S07's three Boston cursive trials are
# named Bostonca04 to 06 (`finding-s07-boston-labels`). S010 has three of the four Spiral sizes, and
# S02 and S08 have four Can trials (`finding-missing-trials`). S02/Triangle02.csv ends with a row of
# zeros (`finding-zero-row`). The ellipse extents are 1.3 to 1.4 times the stated sizes (second data
# check). The page does not say which marker each file holds, and the folders S02 to S011 cannot be
# matched to the paper's subjects 1 to 10 of Table S5.
E
. $TMPDIR/venv/bin/activate && python $TMPDIR/py2nb.py src.py reproduce_miranda_2018.ipynb && cd ../.. && date -u && python tools/entry.py check entries/miranda-2018 2>&1 | tail -20
```

```
Tue Dec  8 12:58:47 UTC 2026
0 error(s)
```

**Agent calls Bash**

```bash
mv entries/miranda-2018/src.py $TMPDIR/src.py && python tools/entry.py lock entries/miranda-2018 2>&1 | tail -2 && time python tools/entry.py all entries/miranda-2018 2>&1 | tail -5
```

```
wrote miranda-2018/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-miranda-2018 in executed/miranda-2018/.venv/share/jupyter/kernels/registry-miranda-2018
0 error(s)
pass  reproduce_miranda_2018.ipynb  (419 s)

real	7m10.336s
user	5m27.978s
sys	0m4.173s
```

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/out2.txt
import json
nb=json.load(open('executed/miranda-2018/reproduce_miranda_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print(f'===== cell {i} {c.get("metadata",{}).get("tags")}')
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(''.join(t) if isinstance(t,list) else t)
E
diff <(grep -v "s$\|in [0-9]* s" $TMPDIR/out.txt | sed 's/cell [0-9]*//') <(grep -v "s$\|in [0-9]* s" $TMPDIR/out2.txt | sed 's/cell [0-9]*//') | head -60; grep -n "simulated series in\|read and checked" $TMPDIR/out2.txt
```

```
2a3
> 
21a23,28
>      S010/Harvardca01.csv 25cd72219be176bbabbe5308105d624ec9fd1ac4313c7a2633841de6f486de59
>      S010/Harvardca02.csv d8c40b3af4986cd5bf5f01e1791c46c72d3bd395a69245fbd3cf5e20ef8e6dc2
>      S010/Harvardca03.csv 77699be0fbd34e8e7133f2b548b3aa5c3fe2ad537a9337d7bdf288c5af9d4608
>      S010/Harvardcu01.csv 349115cbc8101675a445a7d9ebe74db0a31dcf3c145456dedd53ad23b61111b8
>      S010/Harvardcu02.csv 8d57eab4fa3c601b4f78a3da6452b31b7c994a8a255cd7ea5ca5358f324bf7f0
>      S010/Harvardcu03.csv 77d408091d835dac352d9e8dad855a346f2234f65fe2697bbdacbbfc29be0ef2
23a31,33
>     S010/Randomness01.csv 6b8a6dd65343b8385e1925efc7fe5d23bf27652af58e094cdcd7d528a22f8c95
>     S010/Randomness02.csv 06282bde010c4c7fc9d09ad46041a95356df0b9e165ccaea0b92821cc5ee9e7c
>     S010/Randomness03.csv c777c5df16c933c8c7ffcdf30c94b85bf584a1eca421c5d2e84561c4ccdfb161
26a37,40
> S010/SuperMegaCloud01.csv 405e6fafd02672b9444eb7a212d1d299e442b2b8e5f08688f0f07cfb59e90c9e
> S010/SuperMegaCloud02.csv 4e24021e23191223f89e7488b9ffdf51387ff3c419190c85e17bc4fad0592cb3
> S010/SuperMegaCloud04.csv f2bb87a4a192c06d7fa4929072895ba1c3f99c49a8e1f53b0a1569454a100d95
> S010/SuperMegaCloud05.csv bf4d43daf7739ad57dc56446302aa3a433ad9ffca96e7f8de13f4b8e3d171939
30a45,46
>      S010/Unplanned01.csv fe82e432e936c889fd0c982d3d39b0051f5bd1a58e48dd2e5a1beb687539d7ae
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
diff <(sed -n '/cell 3 /,$p' $TMPDIR/out.txt | grep -v "simulated series\|element tables in" | sed 's/cell [0-9]*//') <(sed -n '/sanity/,$p' $TMPDIR/out2.txt | grep -v "simulated series\|element tables in" | sed 's/cell [0-9]*//' | grep -v "^$") | head -60
```

```
18d17
< 
20d18
< 
25d22
< 
106d102
< 
124c120,145
< 
---
> per-subject mean shape r (main reading)
> task     ellipse    pf3  pf4_3  pf4_5    pf0  boston_cu  boston_ca  harvard_cu  harvard_ca    can  random  oned_targets  oned_no_targets
> subject                                                                                                                                 
> S010       0.807  0.811  0.815  0.885  0.891      0.831      0.730       0.846       0.790  0.706   0.828         0.851            0.106
> S011       0.814  0.857  0.824  0.913  0.870      0.845      0.833       0.903       0.854  0.688   0.876         0.800            0.247
> S02        0.841  0.815  0.870  0.854  0.792      0.841      0.768       0.786       0.622  0.674   0.832         0.849            0.036
> S03        0.748  0.796  0.747  0.795  0.817      0.805      0.761       0.781       0.657  0.777   0.766         0.871            0.083
> S04        0.800  0.830  0.888  0.919  0.883      0.815      0.813       0.784       0.647  0.755   0.831         0.838            0.023
> S05        0.904  0.874  0.918  0.942  0.911      0.865      0.829       0.820       0.764  0.726   0.815         0.861            0.115
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/claim:figs1/,/seed  *tf  *dmax  *all/p' $TMPDIR/out2.txt | head -36; date -u
```

```
===== cell 72 ['claim:figs1-noise-robustness']
15000 simulated series in 292 s
      seed  tf  dmax  slope     n  peaks  noise_mm
2611477231 0.5   0.2  1.000 29.99  1.000       0.0
2611477231 0.5   0.2  1.015 29.95  1.096       0.1
2611477231 0.5   0.2  1.008 29.98  1.234       0.2
2611477231 0.5   0.2  0.978 29.98  1.465       0.5
2611477231 0.5   0.2  0.950 29.93  1.712       1.0
2611477231 0.5   1.0  1.000 30.00  1.001       0.0
2611477231 0.5   1.0  1.004 29.99  1.020       0.1
2611477231 0.5   1.0  1.009 29.99  1.048       0.2
2611477231 0.5   1.0  1.009 29.99  1.136       0.5
2611477231 0.5   1.0  0.999 30.00  1.250       1.0
2611477231 0.5   2.0  1.000 29.99  1.002       0.0
2611477231 0.5   2.0  1.002 30.00  1.011       0.1
2611477231 0.5   2.0  1.003 30.00  1.019       0.2
2611477231 0.5   2.0  1.009 29.99  1.067       0.5
2611477231 0.5   2.0  1.005 30.00  1.138       1.0
2611477231 1.0   0.2  1.000 29.19  1.000       0.0
2611477231 1.0   0.2  0.982 29.19  1.558       0.1
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep -i miranda; ls questions | head -3; grep -rn "physionet" attempts/*.yaml | grep "archive:" | head -3; grep -n "archive: physionet" -A5 attempts/*.yaml | head -10
```

```
README.md
allen-2026.yaml
amjad-2025.yaml
attempts/bhogal-2017-01.yaml:4:- archive: physionet
attempts/giancardo-2016-01.yaml:4:  - archive: physionet
attempts/moriguchi-2018-01.yaml:4:- archive: physionet
attempts/bhogal-2017-01.yaml:4:- archive: physionet
attempts/bhogal-2017-01.yaml-5-  id: osv
attempts/bhogal-2017-01.yaml-6-  version: 1.0.0
attempts/bhogal-2017-01.yaml-7-  doi: 10.13026/c2th47
attempts/bhogal-2017-01.yaml-8-  relation: primary
attempts/bhogal-2017-01.yaml-9-paper: doi:10.3389/fphys.2017.00555
--
attempts/giancardo-2016-01.yaml:4:  - archive: physionet
attempts/giancardo-2016-01.yaml-5-    id: nqmitcsxpd
attempts/giancardo-2016-01.yaml-6-    version: 1.0.0
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR && cat > $TMPDIR/rec.py <<'PYEOF'
import yaml
NB = "reproduce_miranda_2018.ipynb"
MAIN = ("Main reading (claims O1, O2, O4, O6, O7) is a zero-phase 4th-order Butterworth, central-difference "
        "velocity, the 1 cm/s minimum on the element's mean absolute velocity, the per-subject mean of element "
        "correlations and K with D in m.")
AX = ("The paper's x (medio-lateral) is the files' Y column and its y the files' X column (finding 1); the "
      "analysis uses the paper's axes.")
S07 = ("S07's files Bostonca04 to 06 are taken as Boston cursive, from their pen lifts (finding 2); leaving S07 "
       "out of both Boston tasks is shown as a variant.")
END = ("The incomplete segments before the first and after the last zero crossing of each trial are dropped "
       "(claims O5, a standard choice).")
def oc(claim, outcome, notes, deviations=None, measured=None, assumed=None, **kw):
    d = {"claim": claim, "outcome": outcome, "notebook": NB, "output": f"claim:{claim}"}
    if measured is not None: d["measured"] = measured
    if assumed: d["assumed"] = True
    d["notes"] = notes
    if deviations: d["deviations"] = deviations
    d.update(kw)
    return d

O6_ASSUMED = ("Assumed, per subject the mean of the element correlations (claims O6, reading a). The paper "
              "reports every group value as mean and SD and says descriptive statistics were means and standard "
              "deviations (Methods, Statistical Analyses), so the mean is the reading it best supports; the "
              "median reading is shown and gives a different outcome. Asked of the authors (finding 9).")

outcomes = [
 oc("fig1b-one-third-power-law", "not_reproduced",
    "Per subject and ellipse, the slope of log speed on log radius of curvature over all samples. With speed "
    "over x and y the median over the 50 trials is 0.358 (filter order 4) and 0.363 (order 2), inside 0.30 to "
    "0.37, but no subject has 4 of its 5 ellipses in that range (the best has 2 or 3). With x, y and z the "
    "median is 0.420 and 0.427, outside. Slopes run from 0.17 to 0.83; S05 has 0.62 to 0.83 on its four larger "
    "ellipses. All four readings give the same outcome, so the representative subject (O10) does not matter: "
    "none of the ten qualifies.",
    ["Radius of curvature from the first and second derivatives of the filtered positions (central "
     "differences), a standard formula; the paper gives none (as the criterion says).",
     "Every subject is run, as the representative subject is not named (claims O10)."],
    measured=0.358),
 oc("fig1c-two-elements-per-repetition", "reproduced",
    "Retained elements on the paper's x axis (files' Y) per ellipse trial, divided by 5. The median over "
    "subjects and sizes is 2.0 under every reading (1.6 to 4.4 over trials); S02 has 4.0 to 4.4 per "
    "repetition on every ellipse. With the files' X column the median is 2.2, outside 2 +/- 0.2. The median "
    "element correlation with Equation 5 on this axis is 0.869 (interquartile 0.783 to 0.929); the shape is "
    "judged in ellipse-group.",
    [AX, END], measured=2.0),
 oc("ellipse-group", "partially_reproduced",
    "Main reading, shape correlation 0.805 +/- 0.051, exponent 0.640 +/- 0.120, regression correlation "
    "0.939 +/- 0.037, all inside the paper's SDs; mean K 1.20 +/- 1.17 with D in m, outside 0.43 +/- 0.38 "
    "(1.2E-4 in cm and 1.2E-6 in mm, also outside). Every reading matches 1 to 3 of the 4 values; with "
    "per-subject medians the shape correlation is 0.850, and with the peak velocity rule the regression "
    "correlation is 0.941, just outside. Per-subject K runs from 0.0002 (S05) to 3.47 (S04). With the "
    "forward-difference variant of O2 the values are 0.803, 0.640, 0.939 and 1.20.",
    [MAIN + " The readings agree on the outcome.", AX, END,
     "K is computed per element as t_f^6 / (60 D)^2 (Equation 4) and averaged over the subject's elements "
     "(Introduction, paragraph 9), then over subjects."],
    measured=[0.8047, 0.6401, 0.9386, 1.203]),
 oc("purefreq-shape", "reproduced",
    "Per-subject means, 0.825 +/- 0.028, 0.837 +/- 0.047, 0.871 +/- 0.048 and 0.849 +/- 0.042 for nu = 3, "
    "4/3, 4/5 and 0, all inside, under both filter orders and both velocity rules. With per-subject medians "
    "they are 0.893 to 0.918 and nu = 3 (0.898 to 0.901) is outside 0.83 +/- 0.04, so 2 or 3 of 4 match "
    "(partially reproduced). S010 has three of the four nu = 0 sizes.",
    [O6_ASSUMED, AX, END, "File names map to figures as the project page gives them (Triangle nu = 3, Flower "
     "4/3, SuperMegaCloud 4/5, Spiral 0)."],
    measured=[0.8253, 0.8372, 0.8707, 0.849], assumed=True),
 oc("purefreq-scaling", "partially_reproduced",
    "Main reading, exponents 0.573, 0.752, 0.671 and 0.650 (nu = 3, 4/3, 4/5, 0), all inside. Regression "
    "correlations 0.903, 0.945, 0.940 and 0.911, each higher than the paper's 0.79, 0.91, 0.87 and 0.83 and "
    "outside its SDs. K with D in m 0.245, 0.026, 0.0131 and 0.085; the first and third match. 6 of 12 match "
    "with D in m and 7 of 12 with D in cm or mm, under every reading.",
    [MAIN, AX, END], measured=[0.5733, 0.7525, 0.6714, 0.6496, 0.9026, 0.9447, 0.9401, 0.9112, 0.2455,
                               0.02598, 0.0131, 0.08534]),
 oc("handwriting-shape", "partially_reproduced",
    "Per-subject means, Boston cursive 0.845, Boston capitals 0.796, Harvard cursive 0.821, Harvard capitals "
    "0.732; the two cursive values match and the two capitals values are below the paper's (0.84 +/- 0.03 "
    "and 0.81 +/- 0.06). With per-subject medians 1 of 4 matches. Without S07 in the Boston tasks the Boston "
    "values are 0.849 and 0.792, the same pattern. All readings give partially reproduced.",
    [MAIN, S07, END], measured=[0.8448, 0.7956, 0.821, 0.7316]),
 oc("handwriting-scaling", "partially_reproduced",
    "Main reading, exponents 0.610, 0.685, 0.587 and 0.666, all inside. Regression correlations 0.812, "
    "0.834, 0.755 and 0.777; Boston capitals is outside 0.68 +/- 0.11. K with D in m 4.5E-3, 5.0E-3, 2.4E-2 "
    "and 2.9E-2, each above its tolerance; with D in cm or mm every K matches. 7 of 12 match with D in m and "
    "11 of 12 with D in cm or mm, under every reading. The statement's K of order 1E-3 holds for the two "
    "Boston tasks in m and not for Harvard.",
    [MAIN, S07, END], measured=[0.6104, 0.685, 0.5866, 0.6659, 0.8124, 0.8341, 0.755, 0.7767, 0.004499,
                               0.004975, 0.02366, 0.02871]),
 oc("threed-shape", "reproduced",
    "Per-subject means, 0.754 +/- 0.062 for the can and 0.825 +/- 0.031 for random movements, inside under "
    "every filter order and velocity rule. With per-subject medians 0.858 and 0.928, both outside. Reading O3 "
    "(pen tip or hand marker for random movements) cannot be run, as each file holds one marker. S02 and S08 "
    "have four can trials, all used.",
    [O6_ASSUMED, END, "Each file holds one marker (project page, Files); which one is not said, so the marker "
     "reading of claims O3 and positions relative to the sternum cannot be run."],
    measured=[0.7538, 0.8247], assumed=True),
 oc("threed-scaling", "partially_reproduced",
    "Main reading, exponents 0.666 (can) and 0.668 (random) and can regression correlation 0.957 match. The "
    "random regression correlation is 0.910 against 0.72 +/- 0.05. The can K is 9.6E-3 with D in m, above "
    "3.10E-3 +/- 2.32E-3, and below it in cm or mm; the random K 3.3E-4 matches. 4 of 6 under the main "
    "reading, 3 or 4 under the others.",
    [MAIN, END], measured=[0.6658, 0.6676, 0.9572, 0.9104, 0.009623, 0.0003273]),
 oc("oned-with-targets", "partially_reproduced",
    "Main reading, shape correlation 0.832 +/- 0.027 (outside 0.89 +/- 0.03), exponent 0.581 +/- 0.044 "
    "(outside 0.55 +/- 0.03), regression correlation 0.921 (inside), K 0.0178 with D in m (outside "
    "7.03E-3 +/- 7.24E-3, inside in cm or mm). With per-subject medians the shape correlation is 0.898 "
    "(inside). The exponent is outside under every reading the claims file names (0.581 to 0.591); only "
    "the forward-difference variant of O2 gives 0.580, on the bound, and with medians and D in cm that "
    "variant matches all four. On the files' X column only 5 subjects have any elements.",
    [MAIN, AX, END, "The axis is the paper's x, the files' Y column, along which the ruler movements run "
     "(about 1.2 m against 3 cm on X)."],
    measured=[0.8317, 0.5814, 0.9209, 0.01783]),
 oc("oned-without-targets", "partially_reproduced",
    "Shape correlation 0.131 +/- 0.136 (0.087 with medians), inside 0.13 +/- 0.13. The correlation of log "
    "mean velocity with log displacement is 0.281 +/- 0.195 (0.249 with order 2) and on linear values 0.203, "
    "all outside 0.08 +/- 0.08; per subject it runs from 0.081 to 0.653. 88 to 101 elements per subject. "
    "All readings give partially reproduced.",
    [MAIN, AX, END], measured=[0.131, 0.2812]),
 oc("fig6a-friedman", "not_reproduced",
    "Main reading, chi-squared 64.30 with 12 degrees of freedom, p = 3.7E-9; p < 0.05 holds but chi-squared "
    "is 0.20 below the lower bound of 64.50. Over the ten readings chi-squared runs from 58.9 to 64.6, and one "
    "(order 4, peak rule, per-subject means) gives 64.63, inside. At 13 degrees of freedom the main value "
    "would give p = 8.8E-9; the paper's p is the 13-degree tail of 71.67, while Table S1 has 13 tasks (12 "
    "degrees). Without S07 in the Boston tasks (9 subjects) chi-squared is 63.36.",
    [MAIN + " The readings disagree on the outcome (one of ten is inside); the main reading is adopted, as "
     "for the shape claims (finding 9).", S07,
     "The test uses the 13 tasks of Table S1; the paper's test had a 14th group it does not name (claims "
     "header)."],
    measured=64.3, assumed=True),
 oc("fig6a-tables1-conover", "reproduced",
    "Main reading, 1D without targets differs from all 12 tasks at p < 0.05 (8.8E-14 to 0.040, the largest "
    "against Harvard capitals, as in Table S1 where it is 2.1E-5 to 0.02), and the other tasks' mean "
    "correlations are 0.732 to 0.871, inside 0.69 to 0.98. 31 of the 66 pairs among the other tasks differ. "
    "Nine of ten readings give 12 of 12; order 2 with the peak rule and per-subject medians, and the "
    "forward-difference variant with medians, give 11.",
    [MAIN + " The readings disagree (one named reading gives partially reproduced); the main reading is "
     "adopted (finding 9).",
     "Conover test as implemented by scikit-posthocs posthoc_conover_friedman with no adjustment, which "
     "follows the unadjusted t-distribution form of the R package PMCMR."],
    measured=12, assumed=True),
 oc("fig6bc-scaling-range", "reproduced",
    "Task mean exponents 0.573 (nu = 3) to 0.752 (nu = 4/3), inside 0.486 to 0.759; regression correlations "
    "0.755 (Harvard cursive) to 0.957 (can), inside 0.576 to 1; all 12 tasks inside under every reading. The "
    "lowest regression correlation, 0.755, is above the paper's lowest (0.64) by more than its 10% "
    "tolerance, and the highest exponent (0.752) is near the bound; the criterion judges the widened range, "
    "which holds.",
    [MAIN], measured=[0.5733, 0.7525, 0.755, 0.9572]),
 oc("tables4-exponent-ttests", "reproduced",
    "Main reading, against 2/3 the 95% interval includes the value for 7 of 12 tasks and against 0.66 for 8; "
    "the largest gap between 2/3 and an interval that misses it is 0.054 (1D with targets, 0.550 to 0.613), "
    "within 0.15. Every reading gives 7 to 9 tasks. Excluded against 2/3 are nu = 3, nu = 4/3, Boston "
    "cursive, Harvard cursive and 1D with targets; Table S4 also excludes nu = 3, Boston cursive, Harvard "
    "cursive and 1D with targets, and, unlike here, the ellipse and the can.",
    [MAIN], measured=7),
 oc("table1-k-varies-across-subjects", "partially_reproduced",
    "The coefficient of variation of K across subjects is 0.85 to 2.56 under the main reading and at least "
    "0.68 for all 12 tasks under every reading, so the variability part holds. The range does not; with D in "
    "m the lowest task mean is 3.3E-4 (random movements, against 6.45E-4 +/- 6.45E-5) and the highest 1.20 "
    "(ellipse, against 0.43 +/- 0.043), and with D in cm or mm both are 1E-4 or 1E-6 times smaller. The "
    "lowest is at random movements and the highest at ellipses, as in the paper. S05 has the smallest K in "
    "most tasks (1.7E-4 for ellipses), like the paper's subject 4 (1.46E-4).",
    [MAIN], measured=[0.000327, 1.203]),
 oc("tables2-x-y-profiles", "not_reproduced",
    "After Bonferroni over 9 tests the significant tasks are ellipse, nu = 3, nu = 4/3, nu = 4/5 and Boston "
    "capitals in reading (a) and ellipse, nu = 3, nu = 4/3 and Boston capitals in reading (b), against the "
    "paper's ellipse and nu = 4/3; the sets differ by 3 and 2. Median difference (x - y)/y for ellipses 9.1% "
    "(a) and 10.3% (b), for nu = 4/3 4.7%; the symmetric reading gives 9.9 to 11.4% and 4.6 to 4.8%. The "
    "ellipse value matches 11 +/- 1.1 under most readings and nu = 4/3 under none. Sums of positive ranks "
    "(R's V) are 203 for ellipses and 205 for nu = 4/3, against the paper's W of 10 and 4; for most tasks "
    "they are close to 210 minus the paper's W, so the paper's differences have the opposite sign to this "
    "attempt's x - y under the axes read from the data.",
    [MAIN + " Readings (a) and (b) of claims O9 and both velocity rules are run; all give not reproduced.",
     "Profiles are sampled at the 20 midpoints (i + 0.5)/20 of normalized time, a standard choice that "
     "avoids the zero speed at the ends; the paper does not say where the points lie."],
    measured=[9.119, 4.74]),
 oc("tables3-xyz-profiles", "reproduced",
    "Friedman tests over the 20 time points, x, y and z as groups. Can, chi-squared 4.3 (p = 0.116) in "
    "reading (a) and 3.6 (p = 0.165) in (b); random movements, 0.3 (p = 0.861) and 0.1 (p = 0.951). Both "
    "velocity rules give the same. The largest difference between two axes' mean normalized profiles is "
    "0.18 for the can (z elements rise more slowly and peak later) and 0.07 for random movements.",
    [MAIN, "Profiles at the 20 midpoints of normalized time, as for tables2-x-y-profiles."],
    measured=0.116),
 oc("figs1-noise-robustness", "partially_reproduced",
    "100 simulated series per set, element durations 0.5 s and 1 s, Dmax 2, 1 and 0.2 m, noise 0 to 1 mm, "
    "under the claim's seed and the seeds 1000 to 4000 above it. For noise up to 1 mm the number of elements "
    "found stays at 29.1 to 30.0 of 30 in all sets, and the mean slope within 10% of its noise-free value "
    "1.0 in 5 of 6 sets (0.883 at 1 mm for 1 s elements with Dmax 0.2 m). The mean peaks per element at 1 "
    "mm is 1.13 to 5.03 over sets and seeds, above 1.1 in every set. Every seed gives the same outcome.",
    ["Assumed, as the supplement does not give them, an element duration fixed for all elements (a "
     "normalized exponent of 1 means mean velocity proportional to D), run at 0.5 s and 1 s; rest gaps "
     "uniform between 0.1 and 1 s; random element directions; noise uniform in [-A, A] on position; the "
     "drawing thresholds of the element pipeline; and peaks counted as local maxima of the filtered speed "
     "within an element. Asked of the authors (finding 10).",
     "The noise levels run are 0, 0.1, 0.2, 0.5 and 1 mm, the range the claim is about; the supplement runs "
     "1E-4 to 0.5 m."],
    assumed=True, seed_sensitive=False),
]
for o in outcomes:
    if o["claim"] == "figs1-noise-robustness":
        o["seed_sensitive"] = False

findings = [
 {"kind": "metadata_error", "about": "data", "severity": "major",
  "statement": "The files' X and Y columns are not the paper's x and y. The paper defines x as medio-lateral "
   "and y as antero-posterior and says the ruler movements were in the x direction, but in the files the "
   "ruler movements run along Y (median extent 1.25 m, against 0.03 m along X) and words are written along "
   "Y. The project page does not define the axes. Analysing the 1D tasks on the X column, as the paper's "
   "description would suggest, leaves elements in only 5 of 10 subjects.",
  "notebook": NB, "output": "finding-axes-swapped"},
 {"kind": "metadata_error", "about": "data", "severity": "major",
  "statement": "S07 has six files named Bostonca (capitals) and no Bostoncu (cursive). Bostonca04 to 06 have "
   "1 or 2 pen lifts, like the cursive files of the other subjects (0 to 6, median 2), and Bostonca01 to 03 "
   "have 6 to 8, like their capitals (5 to 11); the last three are cursive trials filed under the capitals "
   "name. Read by name, S07 has no cursive Boston and six capitals trials.",
  "notebook": NB, "output": "finding-s07-boston-labels"},
 {"kind": "data_missing", "about": "data", "severity": "minor",
  "statement": "S010 has three Spiral (nu = 0) files, numbered 02 to 04, against four sizes in the paper's "
   "design; which size is missing is not said. S02 and S08 each have four Can files against three "
   "repetitions.",
  "notebook": NB, "output": "finding-missing-trials"},
 {"kind": "format_error", "about": "data", "severity": "minor",
  "statement": "S02/Triangle02.csv ends with a row whose x, y and z are all 0, a missing sample written as "
   "a position at the origin; it makes a jump of about 1 m in the last sample.",
  "notebook": NB, "output": "finding-zero-row"},
 {"kind": "other", "about": "data", "severity": "minor",
  "statement": "The ellipse trials span 1.27 to 1.41 times the major axes the paper gives (1.5 to 24 cm), "
   "in every subject and at every size (median extent along Y 1.9, 3.8, 7.9, 15.7 and 33.9 cm). Either the "
   "templates were larger than stated or the positions are scaled; the data cannot tell. The scaling "
   "exponents do not depend on it; K, proportional to D^-2, does.",
  "notebook": NB, "output": "sanity"},
 {"kind": "metadata_insufficient", "about": "data", "severity": "minor",
  "statement": "Each file holds one marker, described as representing the hand trajectory. The paper "
   "recorded markers on the sternum, the back of the hand and, in pen tasks, the pen tip; the page does "
   "not say which marker each file holds, and the others are not deposited."},
 {"kind": "identifier_missing", "about": "data", "severity": "minor",
  "statement": "The subject folders are S02 to S011 (there is no S01), and nothing maps them to the "
   "paper's subjects 1 to 10 of Table S5, so per-subject values cannot be compared. The ellipse files "
   "are numbered in order of size, which is not stated."},
 {"kind": "paper_inconsistency",
  "statement": "The Friedman test is reported with 13 degrees of freedom and p = 3.95E-10, which is the "
   "13-degree tail of 71.67 (12 degrees give 1.6E-10), while Table S1 compares 13 tasks, 12 degrees. The "
   "ellipse K is 0.43 in the Results and 4.43 in Table 1, and the Harvard capitals K is 7.42 in the Results "
   "and 7.42E-3 in Table 1 and Table S5. In Table S2 the p-values of the two Boston rows and of the two "
   "Harvard rows match each other's Z values. (The last three were noted in the claims file; the degrees of "
   "freedom are checked in the notebook.)"},
 {"kind": "methods_unavailable",
  "statement": "The code is available only on request, and the Methods leave open choices that change "
   "outcomes here. Questions for the authors. (1) Is a subject's shape correlation the mean or the median "
   "of its element correlations? With means purefreq-shape and threed-shape are reproduced; with medians "
   "they are not (0.90 against 0.83 for nu = 3; 0.86 and 0.93 for the 3D tasks). (2) Is the 1 cm/s minimum "
   "applied to the mean or the peak velocity of an element, and what filter (order, type) was used? These "
   "move the Friedman chi-squared from 58.9 to 64.6, across the lower tolerance bound of 64.5. (3) What "
   "units does K use, and is it the mean over elements? Means of per-element K with D in m give 1.20 for "
   "ellipses against 0.43. (4) Which marker was analysed in each task?"},
 {"kind": "methods_unavailable",
  "statement": "Questions for the authors on the supplement. (1) For Tables S2 and S3, what are the paired "
   "units of the Wilcoxon and Friedman tests (W and Z in Table S2 fit 20 pairs), and how is the percentage "
   "difference defined? Comparing mean profiles at 20 points finds five or four significant tasks, not "
   "two, and the paper's W values are close to 210 minus the sums of positive ranks found here. (2) For "
   "the noise simulation, what were the element durations, the gaps between elements, the thresholds and "
   "the peak detector? With durations of 0.5 and 1 s and local maxima of the filtered speed as peaks, "
   "1 mm of noise raises the peaks per element to 1.13 to 5.0."},
]

rec = {
 "schema_version": 3,
 "id": "miranda-2018-01",
 "datasets": [{"archive": "physionet", "id": "culm", "version": "1.0.0", "doi": "10.13026/c24t0m",
               "relation": "primary"}],
 "paper": "doi:10.1038/s41598-018-29470-y",
 "date": "2026-12-08",
 "entry": "miranda-2018",
 "provenance": {"kind": "agent", "accountable": {"name": "CatalystNeuro"},
                "agent": {"harness": "Claude Code", "model": "claude-opus-5-5", "protocol": "pilot-20"},
                "runner": {"platform": "GitHub Actions",
                           "url": "https://github.com/encorescience/encore-registry/actions/runs/48059860987"}},
 "outcomes": outcomes,
 "findings": findings,
}
class D(yaml.SafeDumper): pass
def str_rep(d, s):
    return d.represent_scalar("tag:yaml.org,2002:str", s)
D.add_representer(str, str_rep)
txt = yaml.dump(rec, Dumper=D, sort_keys=False, width=100, allow_unicode=True)
open("attempts/miranda-2018-01.yaml", "w").write(txt)
PYEOF
python3 $TMPDIR/rec.py && grep -n "'" attempts/miranda-2018-01.yaml | head; grep -c "" attempts/miranda-2018-01.yaml
```

```
10:date: '2026-12-08'
29:  notes: 'Per subject and ellipse, the slope of log speed on log radius of curvature over all samples.
34:    (O10) does not matter: none of the ten qualifies.'
44:  notes: Retained elements on the paper's x axis (files' Y) per ellipse trial, divided by 5. The median
46:    repetition on every ellipse. With the files' X column the median is 2.2, outside 2 +/- 0.2. The median
50:  - The paper's x (medio-lateral) is the files' Y column and its y the files' X column (finding 1); the
51:    analysis uses the paper's axes.
64:    0.939 +/- 0.037, all inside the paper's SDs; mean K 1.20 +/- 1.17 with D in m, outside 0.43 +/- 0.38
71:    velocity, the 1 cm/s minimum on the element's mean absolute velocity, the per-subject mean of element
73:  - The paper's x (medio-lateral) is the files' Y column and its y the files' X column (finding 1); the
490
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re,os
p=os.environ.get('TMPDIR','/tmp')+'/rec.py'
s=open(p).read()
for m in re.finditer(r'[^"\n]{0,40}: [^"\n]{0,20}', s):
    t=m.group(0)
    if '"' in t or t.strip().startswith(('{','#')) : pass
    print(repr(t))
E
```

```
': claim, '
': outcome, '
': NB, '
': f'
'    if measured is not None: d['
'    if assumed: d['
'    if deviations: d['
'esentative subject (O10) does not matter: '
': '
': '
': '
': '
': NB, '
': '
': '
': '
': '
': '
': NB, '
': '
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/so the representative subject (O10) does not matter: "/so the representative subject (O10) does not matter, as "/' $TMPDIR/rec.py && python3 $TMPDIR/rec.py && sed -i "s/^date: '2026-12-08'/date: 2026-12-08/" attempts/miranda-2018-01.yaml && python3 -c "
import yaml;d=yaml.safe_load(open('attempts/miranda-2018-01.yaml'))
def walk(x):
    if isinstance(x,dict): [walk(v) for v in x.values()]
    elif isinstance(x,list): [walk(v) for v in x]
    elif isinstance(x,str) and ': ' in x: print('COLON',x[:80])
walk(d); print(len(d['outcomes']))"; grep -n "'" attempts/miranda-2018-01.yaml | grep -v "[a-z]'[a-z ]" | head
```

```
19
150:  - S07's files Bostonca04 to 06 are taken as Boston cursive, from their pen lifts (finding 2); leaving
180:  - S07's files Bostonca04 to 06 are taken as Boston cursive, from their pen lifts (finding 2); leaving
286:  - S07's files Bostonca04 to 06 are taken as Boston cursive, from their pen lifts (finding 2); leaving
297:    largest against Harvard capitals, as in Table S1 where it is 2.1E-5 to 0.02), and the other tasks'
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/rec.py'
s=open(p).read()
s=s.replace('(8.8E-14 to 0.040, the largest "\n    "against Harvard capitals, as in Table S1 where it is 2.1E-5 to 0.02), and','(8.8E-14 to 0.040, the largest "\n    "against Harvard capitals; Table S1 gives 5E-10 to 0.02), and')
s=s.replace('in every subject and at every size (median extent along Y 1.9, 3.8, 7.9, 15.7 and 33.9 cm).','in every subject (median ratios by size 1.27, 1.27, 1.31, 1.31 and 1.41).')
open(p,'w').write(s)
E
grep -c "Table S1 gives 5E-10\|median ratios by size" $TMPDIR/rec.py; python3 $TMPDIR/rec.py && sed -i "s/^date: '2026-12-08'/date: 2026-12-08/" attempts/miranda-2018-01.yaml
```

```
2
```

**Agent**

Now the entry README.

**Agent calls Write**

```json
{
 "file_path": "entries/miranda-2018/README.md",
 "content": "# Miranda, Daneault, Vergara-Diaz et al. (2018) from PhysioNet culm\n\nTests the findings of [Miranda et al. (2018)](https://doi.org/10.1038/s41598-018-29470-y) on\n[PhysioNet culm 1.0.0](https://physionet.org/content/culm/1.0.0/), the marker trajectories of ten\nsubjects drawing ellipses and pure frequency figures, writing \"Boston\" and \"Harvard\", reaching for\na can, moving at random and sliding a pen along a ruler with and without targets. Each axis'\nvelocity is cut into movement elements at its zero crossings, and the elements are compared with\nthe minimum-jerk profile (Equation 5), their mean velocity with their displacement (Equation 6),\nand the constant K (Equation 4).\n\n| Claim | Outcome |\n|---|---|\n| One-third power law in ellipse drawing (Figure 1B) | Not reproduced |\n| Two x elements per ellipse repetition (Figure 1C) | Reproduced |\n| Ellipse group values | Partially reproduced (K too large) |\n| Pure frequency shape correlations | Reproduced (assumed per-subject mean) |\n| Pure frequency scaling | Partially reproduced |\n| Handwriting shape correlations | Partially reproduced |\n| Handwriting scaling | Partially reproduced |\n| 3D shape correlations | Reproduced (assumed per-subject mean) |\n| 3D scaling | Partially reproduced |\n| 1D movements with targets | Partially reproduced |\n| 1D movements without targets | Partially reproduced |\n| Friedman test across tasks (Figure 6A) | Not reproduced (assumed main reading) |\n| Conover post-hoc tests (Table S1) | Reproduced (assumed main reading) |\n| Range of exponents and correlations (Figure 6B, C) | Reproduced |\n| One-sample t-tests of the exponent (Table S4) | Reproduced |\n| K across tasks and subjects (Table 1, Table S5) | Partially reproduced |\n| x against y profiles (Table S2) | Not reproduced |\n| x, y and z profiles (Table S3) | Reproduced |\n| Noise simulation (Figures S1 to S3, simulated data, counted apart) | Partially reproduced (assumed details) |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe paper's code is not public. Where the paper leaves a method open (filter design, the rule for\nthe minimum velocity, how element correlations are summarized per subject, the units of K, the\npaired units of Table S2), every reading the claims file names is run, and outcomes that differ\nbetween readings rest on the main reading, marked as assumed in the record. The attempt record,\nwith the reasons and the differences from the paper's method, is\n[`attempts/miranda-2018-01.yaml`](../../attempts/miranda-2018-01.yaml).\n\nChecks made on the data: file counts per subject and task against the paper's design, the\ncolumns, the 120 Hz time step, units and extents of every task, the order of the ellipse sizes,\ntask durations, and the axes. Problems found: the files' X and Y are the paper's y and x; S07's\ncursive \"boston\" trials are named as capitals; S010 lacks one Spiral size; one file ends with a\nrow of zeros; the ellipses are 1.3 to 1.4 times the stated sizes; the marker in each file and\nthe subjects' identities against the paper's Table S5 are not documented.\n\n- `reproduce_miranda_2018.ipynb`: the analysis. It takes about seven minutes: two to read the 431\n  files, five for the noise simulation.\n- `culm.py`: loading with checksums, the task names, the paper's axes, and the movement element\n  pipeline with the Methods' thresholds. Other notebooks on this dataset can import it.\n"
}
```

```
File created successfully at: entries/miranda-2018/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/miranda-2018 2>&1 | tail; ls tools | grep -i "check\|valid" | head; date -u
```

```
error: attempts/miranda-2018-01.yaml: claim 'figs1-noise-robustness' was tested on data in another archive; list them under `inputs`
1 error(s)
claims_check.py
Tue Dec  8 13:08:15 UTC 2026
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['inputs'],indent=0)[:1500])"; grep -n "elsewhere" tools/entry.py | head
```

```
{
"description": "Everything the attempt used that is not in the dataset.",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"what",
"source"
],
"properties": {
"what": {
"type": "string",
"minLength": 1
},
"source": {
"description": "A DOI, or a repository URL with the commit read.",
"type": "string",
"minLength": 1
}
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/rec.py'
s=open(p).read()
s=s.replace(''' "outcomes": outcomes,''',''' "inputs": [{"what": "The design of the noise simulation (Equation S1, 100 series of 30 elements at 120 Hz, "
             "D uniform from 5 mm to 2, 1 or 0.2 m, uniform additive noise), from the Supplementary "
             "Information, page 2. The simulated series are generated in the notebook; no data are read.",
             "source": "10.1038/s41598-018-29470-y"}],
 "outcomes": outcomes,''')
open(p,'w').write(s)
E
python3 $TMPDIR/rec.py && sed -i "s/^date: '2026-12-08'/date: 2026-12-08/" attempts/miranda-2018-01.yaml && python tools/entry.py check entries/miranda-2018 2>&1 | tail -5
```

```
0 error(s)
```

**Agent calls Bash**

```bash
time python tools/entry.py all entries/miranda-2018 2>&1 | tail -4
```

```
Installed kernelspec registry-miranda-2018 in executed/miranda-2018/.venv/share/jupyter/kernels/registry-miranda-2018
0 error(s)
pass  reproduce_miranda_2018.ipynb  (431 s)

real	7m22.434s
user	5m27.639s
sys	0m4.299s
```

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/out3.txt
import json
nb=json.load(open('executed/miranda-2018/reproduce_miranda_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print(f'===== {c.get("metadata",{}).get("tags")}')
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(''.join(t) if isinstance(t,list) else t)
E
diff <(grep -v "in [0-9]* s$" $TMPDIR/out2.txt | sed 's/===== cell [0-9]* /===== /') <(grep -v "in [0-9]* s$" $TMPDIR/out3.txt) | head; python tools/entry.py handover entries/miranda-2018 2>&1 | tail -5; ls executed/miranda-2018/handover; git status --short | head -20
```

```
511d510
< 
762c761,762
< expected: {'r Boston cursive': (0.88, 0.04), 'r Boston capitals': (0.84, 0.03), 'r Harvard cursive': (0.86, 0.04), 'r Harvard capitals': (0.81, 0.06)}
---
> expected:
>  {'r Boston cursive': (0.88, 0.04), 'r Boston capitals': (0.84, 0.03), 'r Harvard cursive': (0.86, 0.04), 'r Harvard capitals': (0.81, 0.06)}
wrote executed/miranda-2018/handover
culm.py
miranda-2018.yaml
reproduce_miranda_2018.ipynb
 M tools/authors.py
 M tools/backfill_summaries.py
 M tools/build_reuse_targets.py
 M tools/build_site.py
 M tools/contributors.py
 M tools/conversion_issue.py
 M tools/institutions.py
 M tools/intake.py
 M tools/journals.py
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
git status --short | grep "^??"; ls -la .bash_profile .bashrc .gitconfig .mcp.json .profile .ripgreprc .idea 2>&1 | head -20
```

```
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
?? attempts/miranda-2018-01.yaml
?? entries/miranda-2018/
?? scripts
?? tools/bump_protocol.sh
?? tools/use_protocol.py
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 12:27 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 12:27 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 12:27 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 12:27 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 12:27 .mcp.json
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
ls -a entries/miranda-2018; rm -rf entries/miranda-2018/__pycache__; python3 -c "
import json;nb=json.load(open('entries/miranda-2018/reproduce_miranda_2018.ipynb'));print(sum(len(c.get('outputs',[])) for c in nb['cells'] if c['cell_type']=='code'))"; date -u
```

```
.
..
.claude
README.md
__pycache__
culm.py
entry.yaml
reproduce_miranda_2018.ipynb
requirements.in
requirements.lock.txt
0
Tue Dec  8 13:16:19 UTC 2026
```

**Agent calls Bash**

```bash
ls -la entries/miranda-2018/.claude; git check-ignore -v entries/miranda-2018/.claude || echo not-ignored
```

```
total 12
drwxr-xr-x 3 runner runner 4096 Dec  8 12:35 .
drwxr-xr-x 3 runner runner 4096 Dec  8 13:16 ..
drwx------ 2 runner runner 4096 Dec  8 12:35 .cc-writes
not-ignored
```

**Agent calls Bash**

```bash
ls -la entries/miranda-2018/.claude/.cc-writes | head
```

```
total 8
drwx------ 2 runner runner 4096 Dec  8 12:35 .
drwxr-xr-x 3 runner runner 4096 Dec  8 12:35 ..
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
p='entries/miranda-2018/reproduce_miranda_2018.ipynb'
nb=json.load(open(p))
n=0
for c in nb['cells']:
    if c['cell_type']=='code' and 'ellipse trials: extent along Y' in ''.join(c['source']):
        c['metadata']['tags']=['sanity','finding-ellipse-scale']; n+=1
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
print(n)
E
sed -i 's/"notebook": NB, "output": "sanity"}/"notebook": NB, "output": "finding-ellipse-scale"}/' $TMPDIR/rec.py && python3 $TMPDIR/rec.py && sed -i "s/^date: '2026-12-08'/date: 2026-12-08/" attempts/miranda-2018-01.yaml && grep -n "finding-ellipse-scale" attempts/miranda-2018-01.yaml && git diff --stat -- entries 2>/dev/null | tail -1; time python tools/entry.py all entries/miranda-2018 2>&1 | tail -3 && python tools/entry.py handover entries/miranda-2018 2>&1 | tail -1
```

```
1
459:  output: finding-ellipse-scale
Installed kernelspec registry-miranda-2018 in executed/miranda-2018/.venv/share/jupyter/kernels/registry-miranda-2018
0 error(s)
pass  reproduce_miranda_2018.ipynb  (408 s)

real	6m59.471s
user	5m21.922s
sys	0m4.284s
wrote executed/miranda-2018/handover
```

**Agent calls Bash**

```bash
grep -c "Result:" executed/miranda-2018/handover/reproduce_miranda_2018.ipynb executed/miranda-2018/reproduce_miranda_2018.ipynb; grep -c "## Summary" executed/miranda-2018/handover/reproduce_miranda_2018.ipynb; rm -rf entries/miranda-2018/__pycache__; date -u
```

```
executed/miranda-2018/handover/reproduce_miranda_2018.ipynb:0
executed/miranda-2018/reproduce_miranda_2018.ipynb:19
0
Tue Dec  8 13:23:55 UTC 2026
```

**Agent**

I've tested all 19 claims and built the handover package. Lock, check and run all pass ("0 error(s)", the notebook runs in about 7 minutes), and nothing is committed. I did not verify my own work.

## 1. Outcome per claim

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| fig1b-one-third-power-law | not reproduced | no |
| fig1c-two-elements-per-repetition | reproduced | no |
| ellipse-group | partially reproduced (K is 1.20 against 0.43 ± 0.38) | no |
| purefreq-shape | reproduced | yes, per-subject mean of element correlations |
| purefreq-scaling | partially reproduced | no |
| handwriting-shape | partially reproduced | no |
| handwriting-scaling | partially reproduced | no |
| threed-shape | reproduced | yes, per-subject mean |
| threed-scaling | partially reproduced | no |
| oned-with-targets | partially reproduced | no |
| oned-without-targets | partially reproduced | no |
| fig6a-friedman | not reproduced (χ² 64.30 against 64.50 to 78.84) | yes, main reading |
| fig6a-tables1-conover | reproduced | yes, main reading |
| fig6bc-scaling-range | reproduced | no |
| tables4-exponent-ttests | reproduced | no |
| table1-k-varies-across-subjects | partially reproduced (variability holds, range does not) | no |
| tables2-x-y-profiles | not reproduced | no |
| tables3-xyz-profiles | reproduced | no |
| figs1-noise-robustness (simulation, `elsewhere`, counted apart) | partially reproduced | yes, simulation details |

No claim is blocked. Every reading the claims file names (O1, O4, O6, O7, O9, O11, plus O2 as a variant) is run in the notebook.

## 2. Dataset, assumptions and questions

**Version.** I pinned culm 1.0.0, the only published version. All 431 files used are checked against SHA256SUMS.txt. PhysioNet serves these files itself (no S3 redirect) and returned occasional 502 errors, so the helper retries each read and raises the last error.

**Findings about the data:**
1. **Axes swapped (major).** The files' Y column is the paper's medio-lateral x, and X is the paper's y. The ruler movements run 1.25 m along Y and 3 cm along X. The analysis uses the paper's axes.
2. **S07 Boston files mislabelled (major).** S07 has six files named Bostonca and no Bostoncu. Pen lifts show that Bostonca04 to 06 are cursive. I took them as cursive (an assumption backed by that cell) and show a variant with S07 left out.
3. **Trial counts (minor).** S010 has only three of the four Spiral (nu = 0) sizes. S02 and S08 have four Can trials instead of three.
4. **Zero row (minor).** S02/Triangle02.csv ends with a row of x = y = z = 0. It is dropped before analysis.
5. **Ellipse size (minor).** Ellipse extents are 1.27 to 1.41 times the stated sizes, in every subject. The data cannot tell whether the templates or the positions are off.
6. **Undocumented details (minor).** The project page does not say which marker each file holds. Nothing maps the folders S02 to S011 to the paper's subjects 1 to 10.

**Assumptions.** Each choice below is stated in the record:
- Per-subject mean of element correlations (O6).
- Main reading for the Friedman and Conover tests: 4th-order filter, central differences, the 1 cm/s minimum applied to mean velocity, D in m.
- For the noise simulation: element duration, rest gaps, noise form and how peaks are counted.

**Questions for the paper's authors.** Recorded as two `methods_unavailable` findings:
- Is a subject's shape correlation the mean or the median of its element correlations?
- Is the 1 cm/s minimum applied to the mean or the peak velocity, and what filter was used?
- What units does K use, and is it averaged over elements?
- Which marker was analysed in each task?
- What are the paired units in Tables S2 and S3, and how is the percentage difference defined?
- What durations, gaps, thresholds and peak detector did the noise simulation use?

**Problems in the paper.** A `paper_inconsistency` finding covers the Friedman test's 13 degrees of freedom with 13 tasks, and the conflicting K values between the Results and Table 1. The sign of Table S2's W values is opposite to this attempt's under the axes read from the data; this is noted in that claim.

**Questions to a reader.** None.

## 3. Where the protocol was unclear or missing something
1. It gives no rule for claims with several expected values when only some match. I used all match = reproduced, some = partially reproduced, none = not reproduced.
2. For fig6bc the criterion (a widened range) is met while one expected value (lowest correlation 0.755 against 0.64 ± 0.064) is not. I followed the criterion and said so in the notes.
3. Where a tolerance is wider than the value, the K unit readings in cm and mm match trivially. It is unclear how unit readings combine with "the outcome all readings give". I report every unit.
4. It is not clear whether a variant the claims file names (O2, forward differences) can decide an outcome. I did not let it.
5. A simulation claim marked `elsewhere` has no data to fetch, but `entry.py check` requires `inputs`. I listed the paper's supplement as the input.
6. `measured` for claims with no expected values (Tables S3 and S4, Conover): I recorded the key statistic.
7. With single-stream CSV files the clock check has no second stream to compare against. I stated that.
8. There is no guidance for a finding that could be about the data or the paper (ellipse scale). I recorded it as `other`, about the data, minor.

## 4. Runtime and failures
About 55 minutes of work, from 12:28 to 13:24 UTC. The final notebook run took 408 s, of which about 100 s is reading the files and 292 s the simulation. The first two runs failed on PhysioNet HTTP errors (a not-found error under 16 parallel reads, then a 502); after adding retries and cutting to 6 parallel reads, every run passed.

Untracked device-node files appeared in the repository root (.bashrc, .gitconfig and others, created at 12:27 by the sandbox), plus an empty `.claude/` folder in the entry. They are not mine and I left them alone.

Files are in `entries/miranda-2018`:
- `reproduce_miranda_2018.ipynb`
- `culm.py`
- `README.md`
- `entry.yaml`
- `requirements.in`
- `requirements.lock.txt`

The record is `attempts/miranda-2018-01.yaml`; the handover is in `executed/miranda-2018/handover/`.

## End of run

85 turns, 53 minutes, $7.37 at API prices, result: success.
