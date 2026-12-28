# montero-crespo-2020 · author · run 52170162058

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims docs attempts tools docs/archives; wc docs/*.md README.md paper/* claims/montero-crespo-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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

**Agent calls Read**

```json
{
 "file_path": "claims/montero-crespo-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Montero-Crespo et al. (2020), "Three-dimensional synaptic organization of the human hippocampal CA1
2	# field", eLife, doi:10.7554/eLife.57013, tested on EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. The open access text as served by PubMed Central (PMC7375818, JATS flattened,
7	# paper/10.7554-elife.57013.txt), with main text, legends, Table 1, Methods and Appendix 1, and
8	# Supplementary file 1 (tables 1A to 1AE, 50 pages, text extracted from the PDF). The figures
9	# themselves were not opened.
10	#
11	# Code. The paper links no analysis code. It names software only (EspINA 2.4.1, GraphPad Prism 7.00,
12	# SPSS 24.0, R 3.5.1 with spatstat, EasyFit Professional 5.5, ImageJ 1.51, Stereo Investigator 8.0).
13	#
14	# Seen of the datasets. Titles and archive descriptions. The registry's listing that holds the
15	# descriptions (targets/ebrains.json) also printed some file names and sizes; no file was opened.
16	# 6HRE-F2Y is described as the superficial pyramidal layer and stratum radiatum of 3 cases (AB1, AB2,
17	# AB3), 18 stacks, with numbers of asymmetric and symmetric synapses, sizes and spatial distribution.
18	# NRFB-7N5 is described as the deep pyramidal layer, stratum oriens and stratum lacunosum-moleculare
19	# of 5 autopsies, 3 stacks per case and region, with numbers, densities, sizes, 3D positions and
20	# postsynaptic targets. The paper used 5 cases in every layer, so by these descriptions 12 of its 75
[... 1372 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; wc docs/archives.md docs/design.md docs/archives/ebrains.md README.md paper/*; ls -R entries/fouke-2025 papers | head -40; cat papers/datasets/montero-crespo-2020.yaml; ls questions entries | grep -i montero; ls papers/author-notes 2>/dev/null | head; cat docs/archives/ebrains.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md attempts/fouke-2025-01.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives.md | cut -c1-1500 | head -700
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2f7276f6-15ff-4ed9-839a-64e23712ee09/tool-results/b5ssg4ahs.txt

Preview (first 2KB):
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
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
for d in 4cbea39a-abf0-4838-920b-63bf217ace57 99faade4-eb61-4007-8ed1-14a5a9392463; do curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/$d?limit=1000" | head -c 9000; echo; echo ====; done
```

Result: the fetched text is not kept.

**Agent**

Now the docs truncated, and the compact file lists.

**Agent calls Bash**

```bash
sed -n 1,60p docs/archives/ebrains.md; cat docs/archives.md | cut -c1-600
```

```
# EBRAINS

- **Datasets.** A dataset version in the EBRAINS Knowledge Graph. The registry
  names it by its DOI's suffix: `10.25493/Q0FG-1X8` is `EBRAINS:Q0FG-1X8`, in
  folders `ebrains-q0fg-1x8` (EBRAINS DOIs ignore case). The version's
  Knowledge Graph id, a UUID, is `kg_id` in the registry's list,
  `targets/ebrains.json`; its record is at
  `https://search.kg.ebrains.eu/instances/<kg_id>`, and its public metadata,
  with no account, at
  `https://search.kg.ebrains.eu/api/groups/public/documents/<kg_id>`. Only
  datasets whose files the data proxy lists without an account can be read;
  most EBRAINS datasets need a login.
- **The target list.** `tools/build_ebrains_targets.py` builds
  `targets/ebrains.json`. The Knowledge Graph's search needs an account, but
  every EBRAINS DOI (prefix `10.25493`) is in DataCite, which is public. The
  builder reads them all and keeps the datasets that name a paper (a DOI
  outside `10.25493` that the DOI's record relates as `IsDocumentedBy`, or
  among the publications of the Knowledge Graph record), whose files the data
  proxy lists anonymously, one version per dataset (the newest it serves).
  Of these candidates, the registry chooses which become targets in
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; ls -la entries/fouke-2025; which python uv; python --version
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
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 26000 attempts/fouke-2025-01.yaml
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
[... 395 more lines not kept]
```

**Agent calls Bash**

```bash
for d in 4cbea39a-abf0-4838-920b-63bf217ace57 99faade4-eb61-4007-8ed1-14a5a9392463; do curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/$d?limit=1000" | python3 -c "
import json,sys
for o in json.load(sys.stdin)['objects']:
    if o['bytes'] and not o['name'].endswith('.seg'): print(o['bytes'],o['name'])
"; done; date -u
```

Result: the fetched text is not kept.

**Agent**

Now inspect data. Set up a scratch venv.

**Agent calls Bash**

```bash
cat .gitignore | head -30; mkdir -p $TMPDIR/w; cd $TMPDIR/w; uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python numpy pandas scipy matplotlib fsspec aiohttp requests openpyxl xlrd pypdf statsmodels nbformat && echo ok
cat > a.py <<'E'
import fsspec,io,sys,pypdf,pandas as pd,openpyxl
A='https://data-proxy.ebrains.eu/api/v1/public/datasets/4cbea39a-abf0-4838-920b-63bf217ace57/'
B='https://data-proxy.ebrains.eu/api/v1/public/datasets/99faade4-eb61-4007-8ed1-14a5a9392463/'
def rd(u):
    return fsspec.open(u.replace(' ','%20')).open().read()
for u in (A+'00_DataDescriptor_d000003_FIBSEM-HumanHippocampus.pdf',B+'DataDescriptor_FIBSEM-HumanHippocampus-Extension.pdf'):
    r=pypdf.PdfReader(io.BytesIO(rd(u)))
    print('#####',u); print('\n'.join(p.extract_text() for p in r.pages))
E
v/bin/python a.py > desc.txt; wc desc.txt; head -c 28000 desc.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b.py <<'E'
from a import *
E
sed -n 1,5p a.py > c.py; cat >> c.py <<'E'
for f in ['CA1_LM/AB1/AB1-mCA1-LacMol-S1/AB1-mCA1-LacMol-S1-Spatial.txt','CA1_LM/AB1/AB1-mCA1-LacMol-S1/AB1-mCA1-LacMol-S1.txt']:
    print(f); print(rd(B+f).decode('latin1'))
def show(u):
    print('=====',u)
    x=pd.read_excel(io.BytesIO(rd(u)),sheet_name=None,header=None)
    for k,d in x.items():
        print('--',k,d.shape); 
        for r in d.head(6).values.tolist(): print('  ',[c for c in r if c==c][:60])
show(B+'CA1_LM/AB1/AB1-mCA1-LacMol-S1/AB1-mCA1-LacMol-S1.xls')
show(B+'CA1_LM/AB1/AB1-mCA1-LacMol-S1/AB1-mCA1-LacMol-S1-Spatial.xls')
show(A+'AB1/PyrSup/AB1_PyrSup_Stack1/CA1mpyrsup_AB1_Stack1.xlsx')
show(A+'AB1/Rad/AB1_Rad_Stack1/AB1_Rad_S1_raw information.xls')
show(A+'00_metadata_d000003_FIBSEM-HumanHippocampus.xlsx')
E
v/bin/python c.py | cut -c1-1800
```

```
__pycache__/
*.pyc
.ipynb_checkpoints/
.venv/
.DS_Store
executed/
site/
paper/
targets/local.json

# The protocol, laid over the checkout from encore-protocol at the version protocol.lock names
# (tools/protocol.sh). A file the protocol adds needs a line here; CI checks that laying it leaves the checkout clean.
/.protocol/
/docs/agents/
/docs/archives.md
/docs/archives/
/docs/author-responses.md
/docs/design.md
/docs/encore.md
/docs/outside-runs.md
[... 232 more lines not kept]
```

```
/tmp/claude-1001/w/c.py:10: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  x=pd.read_excel(io.BytesIO(rd(u)),sheet_name=None,header=None)
/tmp/claude-1001/w/c.py:10: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  x=pd.read_excel(io.BytesIO(rd(u)),sheet_name=None,header=None)
/tmp/claude-1001/w/c.py:10: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  x=pd.read_excel(io.BytesIO(rd(u)),sheet_name=None,header=None)
/tmp/claude-1001/w/v/lib/python3.13/site-packages/openpyxl/worksheet/_reader.py:329: UserWarning: Data Validation extension is not supported and will be removed
  warn(msg)
CA1_LM/AB1/AB1-mCA1-LacMol-S1/AB1-mCA1-LacMol-S1-Spatial.txt
CF id : Global
Type: Orthogonal
Constraint: None (Global)
Stack: CA1mlacmol_AB1_Stack1_completa_alineada_GB2.tif
Volume information:
  Total Volume:
    1005953480 voxel
    502976740000.00 nmÂ³
  Inclusion Volume:
    514092852 voxel
    257046426000.00 nmÂ³
[... 134 more lines not kept]
```

**Agent**

Tags carry shape and target in dataset 2. Next I'll survey the columns and sheets of all 63 stacks in parallel, and look inside a `.seg` with range reads.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ld.py <<'E'
import warnings; warnings.filterwarnings('ignore')
import fsspec,io,re,pandas as pd,requests
from concurrent.futures import ThreadPoolExecutor
A='https://data-proxy.ebrains.eu/api/v1/public/datasets/4cbea39a-abf0-4838-920b-63bf217ace57'
B='https://data-proxy.ebrains.eu/api/v1/public/datasets/99faade4-eb61-4007-8ed1-14a5a9392463'
def ls(b): return [(o['name'],o['bytes']) for o in requests.get(b+'?limit=1000').json()['objects'] if o['bytes']]
def rd(b,n):
    for i in range(4):
        try:
            with fsspec.open(b+'/'+n.replace(' ','%20')) as f: return f.read()
        except Exception as e: err=e
    raise err
def books():
    L=[(b,n) for b in (A,B) for n,_ in ls(b) if n.endswith(('.xls','.xlsx')) and 'metadata' not in n]
    with ThreadPoolExecutor(12) as ex: raw=list(ex.map(lambda t: rd(*t),L))
    return {n:pd.read_excel(io.BytesIO(r),sheet_name=None,header=None) for (b,n),r in zip(L,raw)}
E
cat > s.py <<'E'
from ld import *
import time,collections; t=time.time()
X=books(); print(time.time()-t)
g=collections.defaultdict(list)
for n,b in X.items():
    for k,d in b.items():
        g[(k,tuple(str(c) for c in d.iloc[0].tolist()) if len(d) else ())].append((n.split('/')[-1],d.shape))
for (k,c),v in g.items(): print(k,'|',c,'|',len(v),v[:70] if len(v)<25 else v[:3])
T=collections.Counter()
for n,b in X.items():
    for k,d in b.items():
        if len(d) and 'Tags' in d.iloc[0].tolist():
            j=d.iloc[0].tolist().index('Tags')
            for x in d.iloc[1:,j]: T[(k,n.split('/')[0],x if x==x else None)]+=1
for k,v in T.most_common(): print(v,k)
E
v/bin/python s.py | cut -c1-2500 & 
cat > z.py <<'E'
from ld import *
import zipfile,time
for b,n in ((A,'AB1/PyrSup/AB1_PyrSup_Stack1/CA1mpyrsup_AB1_Stack1_completa_alineada_revisada_FINAL+CF.seg'),(A,'AB1/Rad/AB1_Rad_Stack1/CA1mrad_AB1_Stack1_completa_alineada.seg'),(B,'CA1_LM/AB1/AB1-mCA1-LacMol-S1/AB1-mCA1-LacMol-S1.seg')):
    t=time.time(); f=fsspec.open(b+'/'+n).open(); print(n,type(f),f.read(8))
    try:
        z=zipfile.ZipFile(f); L=z.infolist(); print(len(L),time.time()-t)
        import collections
        ext=collections.Counter(re.sub(r'\d+','#',i.filename) for i in L)
        for k,v in ext.most_common(45): print('  ',v,k)
        for i in L[:12]: print('   ',i.filename,i.file_size)
    except Exception as e: print('ERR',repr(e))
E
v/bin/python z.py > z.out 2>&1 & wait; cut -c1-300 z.out
```

**Agent calls Bash**

```bash
sed -n '/Materials and methods/,$p' paper/10.7554-elife.57013.txt | cut -c1-3000 | head -160
```

**Agent calls Bash**

```bash
cd paper; ls -la; $TMPDIR/w/v/bin/python - <<'E' > $TMPDIR/w/supp.txt
import pypdf
r=pypdf.PdfReader('10.7554-elife.57013.supp-elife-57013-supp1.pdf')
for i,p in enumerate(r.pages): print('### page',i+1); print(p.extract_text())
E
wc $TMPDIR/w/supp.txt; grep -n "Supplementary\|Table 1\|^### " $TMPDIR/w/supp.txt | cut -c1-160 | head -150
```

```
<persisted-output>
Output too large (43.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2f7276f6-15ff-4ed9-839a-64e23712ee09/tool-results/bm4752yrd.txt

Preview (first 2KB):
29.600841522216797
SAS | ('Name', 'Area', 'Perimeter', 'Area Ratio', 'Synapse', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Surface Area', 'Category', 'Touch Edge', 'Inc. Global CF') | 4 [('CA1mpyrsup_AB1_Stack1.xlsx', (371, 15)), ('CA1mpyrsup_AB1_Stack3.xlsx', (335, 15)), ('CA1mpyrsup_AB3_Stack2.xlsx', (459, 15)), ('CA1mpyrsup_AB3_Stack3.xlsx', (412, 15))]
Asym | ('Name', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Surface Area', 'Category', 'Touch Edge', 'Inc. Global CF') | 7 [('CA1mpyrsup_AB1_Stack1.xlsx', (356, 11)), ('CA1mpyrsup_AB1_Stack3.xlsx', (326, 11)), ('CA1mpyrsup_AB2_Stack1.xlsx', (387, 11)), ('CA1mpyrsup_AB2_Stack2.xlsx', (372, 11)), ('CA1mpyrsup_AB2_Stack3.xlsx', (516, 11)), ('CA1mpyrsup_AB3_Stack2.xlsx', (445, 11)), ('CA1mpyrsup_AB3_Stack3.xlsx', (405, 11))]
Sym | ('Name', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Surface Area', 'Category', 'Touch Edge', 'Inc. Global CF') | 7 [('CA1mpyrsup_AB1_Stack1.xlsx', (13, 11)), ('CA1mpyrsup_AB1_Stack3.xlsx', (11, 11)), ('CA1mpyrsup_AB2_Stack1.xlsx', (10, 11)), ('CA1mpyrsup_AB2_Stack2.xlsx', (13, 11)), ('CA1mpyrsup_AB2_Stack3.xlsx', (20, 11)), ('CA1mpyrsup_AB3_Stack2.xlsx', (13, 11)), ('CA1mpyrsup_AB3_Stack3.xlsx', (8, 11))]
SAS | ('Name', 'Area', 'Synapse', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Surface Area', 'Category', 'Touch Edge', 'Inc. Global (1) CF') | 2 [('CA1mpyrsup_AB1_Stack2.xlsx', (447, 13)), ('CA1mpyrsup_AB3_Stack1.xlsx', (376, 13))]
Asym | ('Name', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Surface Area', 'Category', 'Touch Edge', 'Inc. Global (1) CF') 
[... 3 more lines not kept]
```

Result: not kept, because it reads the paper's text.

```
total 816
drwxr-xr-x  2 runner runner   4096 Dec 27 21:14 .
drwxr-xr-x 20 runner runner   4096 Dec 27 21:16 ..
-rw-r--r--  1 runner runner 714695 Dec 27 21:14 10.7554-elife.57013.supp-elife-57013-supp1.pdf
-rw-r--r--  1 runner runner 106671 Dec 27 21:14 10.7554-elife.57013.txt
 2167  7107 55927 /tmp/claude-1001/w/supp.txt
1:### page 1
5:Supplementary file 1A. 
34:### page 2
38:Supplementary file 1B. 
40:synapses can be found in Supplementary file 1I. AS: asymmetric synapses; dSP: deep part of 
64:### page 3
76:Supplementary file 1C. 
83:are shown in Supplementary files 1D1G) were created in order to find the exact layers and 
91:### page 4
100:Supplementary file 1D. 
105:### page 5
115:Supplementary file 1E. 
120:### page 6
130:Supplementary file 1F. 
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2f7276f6-15ff-4ed9-839a-64e23712ee09/tool-results/bm4752yrd.txt; cut -c1-900 $F | grep -v "^[0-9]* ('" | head -90
```

```
29.600841522216797
SAS | ('Name', 'Area', 'Perimeter', 'Area Ratio', 'Synapse', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Surface Area', 'Category', 'Touch Edge', 'Inc. Global CF') | 4 [('CA1mpyrsup_AB1_Stack1.xlsx', (371, 15)), ('CA1mpyrsup_AB1_Stack3.xlsx', (335, 15)), ('CA1mpyrsup_AB3_Stack2.xlsx', (459, 15)), ('CA1mpyrsup_AB3_Stack3.xlsx', (412, 15))]
Asym | ('Name', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Surface Area', 'Category', 'Touch Edge', 'Inc. Global CF') | 7 [('CA1mpyrsup_AB1_Stack1.xlsx', (356, 11)), ('CA1mpyrsup_AB1_Stack3.xlsx', (326, 11)), ('CA1mpyrsup_AB2_Stack1.xlsx', (387, 11)), ('CA1mpyrsup_AB2_Stack2.xlsx', (372, 11)), ('CA1mpyrsup_AB2_Stack3.xlsx', (516, 11)), ('CA1mpyrsup_AB3_Stack2.xlsx', (445, 11)), ('CA1mpyrsup_AB3_Stack3.xlsx', (405, 11))]
Sym | ('Name', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Surface Area', 'Category', 'Touch Edge', 'Inc. Global CF') | 7 [('CA1mpyrsup_AB1_Stack1.xlsx', (13, 11)), ('CA1mpyrsup_AB1_Stack3.xlsx', (11, 11)), ('CA1mpyrsup_AB2_Stack1.xlsx', (10, 11)), ('CA1mpyrsup_AB2_Stack2.xlsx', (13, 11)), ('CA1mpyrsup_AB2_Stack3.xlsx', (20, 11)), ('CA1mpyrsup_AB3_Stack2.xlsx', (13, 11)), ('CA1mpyrsup_AB3_Stack3.xlsx', (8, 11))]
SAS | ('Name', 'Area', 'Synapse', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Surface Area', 'Category', 'Touch Edge', 'Inc. Global (1) CF') | 2 [('CA1mpyrsup_AB1_Stack2.xlsx', (447, 13)), ('CA1mpyrsup_AB3_Stack1.xlsx', (376, 13))]
Asym | ('Name', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Surface Area', 'Category', 'Touch Edge', 'Inc. Global (1) CF') | 2 [('CA1mpyrsup_AB1_Stack2.xlsx', (435, 11)), ('CA1mpyrsup_AB3_Stack1.xlsx', (368, 11))]
Sym | ('Name', 'Size', 'Physical Size', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Feret Diameter', 'Surface Area', 'Category', 'Touch Edge', '
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2f7276f6-15ff-4ed9-839a-64e23712ee09/tool-results/bm4752yrd.txt; grep "^[0-9]* ('" $F | cut -c1-170 | head -230; cut -c1-200 $TMPDIR/w/z.out
```

```
5498 ('SAS', 'CA1_dSP', None)
3832 ('SAS', 'CA1_LM', None)
3600 ('SAS', 'CA1_SO', None)
1644 ('Asym', 'CA1_dSP', 'macular;unknown')
1397 ('Asym', 'CA1_dSP', 'head;macular')
1220 ('Asym', 'CA1_LM', 'macular;unknown')
1096 ('Asym', 'CA1_SO', 'head;macular')
914 ('Asym', 'CA1_SO', 'macular;unknown')
633 ('Asym', 'CA1_dSP', 'macular')
555 ('Asym', 'CA1_dSP', None)
532 ('Asym', 'CA1_LM', 'head;macular')
528 ('Asym', 'CA1_LM', None)
368 ('SAS', 'AB2', None)
355 ('ASYM', 'AB2', None)
343 ('Asym', 'CA1_SO', 'macular')
326 ('Asym', 'CA1_SO', None)
199 ('Asym', 'CA1_dSP', 'head;perforada')
169 ('asym', 'CA1_LM', 'macular;unknown')
151 ('Asym', 'CA1_SO', 'head;perforada')
146 ('Asym', 'CA1_SO', 'macular;shaft espinoso')
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "Morphological and spatial\|Tissue shrinkage\|shrinkage\|^## \|counting frame\|artifact\|Statistical analysis" paper/10.7554-elife.57013.txt | cut -c1-140; sed -n '/^## .*FIB/,$p' paper/10.7554-elife.57013.txt | cut -c1-4500 | head -70; sed -n 720,1015p $TMPDIR/w/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '615,643p;697,706p;269,280p;287,296p;319,326p' paper/10.7554-elife.57013.txt; sed -n '85,268p' paper/10.7554-elife.57013.txt | grep -v '^$' | paste -sd'|' | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > z2.py <<'E'
from ld import *
import zipfile,time,sys,collections
b,n=(A if sys.argv[1]=='A' else B),sys.argv[2]
t=time.time(); f=fsspec.open(b+'/'+n,block_size=2**20).open(); z=zipfile.ZipFile(f); L=z.namelist()
print(n,len(L),round(time.time()-t,1))
for x in ('formatInfo.ini','classification.xml'): print(x,z.read(x).decode())
c=z.read('content.dot').decode(); print(c[:1500]); print('...'); print(c[-2500:]); r=z.read('relations.dot').decode(); print(r[:600])
E_=[x for x in L if x.startswith('Extensions/')]; print(collections.Counter(re.sub(r'\{.*?\}','{}',x) for x in E_).most_common(60))
o=[x for x in L if x.endswith('.xml') and x.startswith('Ext')]
for x in o[:6]: print(x,z.read(x).decode()[:700])
o=[x for x in L if not x.startswith(('Filters','Extensions'))]; print(o)
E
v/bin/python z2.py A "AB1/Rad/AB1_Rad_Stack1/CA1mrad_AB1_Stack1_completa_alineada.seg" >z2a & v/bin/python z2.py A "AB1/PyrSup/AB1_PyrSup_Stack1/CA1mpyrsup_AB1_Stack1_completa_alineada_revisada_FINAL+CF.seg" > z2b & v/bin/python z2.py B "CA1_LM/AB1/AB1-mCA1-LacMol-S1/AB1-mCA1-LacMol-S1.seg" > z2c & wait; head -c 9000 z2a; echo; echo =====; head -c 9000 z2b; echo; echo ====; head -c 8000 z2c
```

```
AB1/Rad/AB1_Rad_Stack1/CA1mrad_AB1_Stack1_completa_alineada.seg 6943 4.2
formatInfo.ini SegFile Version=6
ESPINA Version=2.1.12

classification.xml <?xml version="1.0" encoding="UTF-8"?>
<classification name="">
    <category name="Synapse" color="#ff0000">
        <category name="Asymmetric" color="#00ff00"/>
        <category name="Symmetric" color="#ff0000"/>
        <category name="Dudosas" color="#fff300"/>
    </category>
</classification>

v
{e27af871-9bef-4618-8afd-3c5e0b463e1d}
invtriangle
Unknown Sample
 
{7eada126-1c92-4f04-8948-8aaaead29a29}
box
[... 882 more lines not kept]
```

**Agent**

Now a survey of every `.seg`, looking for counting frames, tags, and SAS. I'll read them into memory with 4 workers.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > seg.py <<'E'
from ld import *
import zipfile,time,sys,collections,json
def survey(t):
    b,n,sz=t; t0=time.time()
    z=zipfile.ZipFile(io.BytesIO(rd(b,n))); L=z.namelist()
    c=z.read('content.dot').decode('utf8','replace')
    out={'n':n.split('/')[-1],'sz':sz,'dl':round(time.time()-t0,1)}
    out['ver']=z.read('formatInfo.ini').decode().split('=')[-1].strip()
    out['cat']=dict(collections.Counter(re.findall(r'Category=(.*?);',c)))
    ty=collections.Counter(); cf=[]; info=collections.Counter(); tags=collections.Counter()
    for x in L:
        if x.startswith('Extensions/{'):
            s=z.read(x).decode('utf8','replace')
            for e in re.findall(r'Extension Type="(.*?)"',s): ty[e]+=1
            if '<Channel' in s: cf+=re.findall(r'(Name=".*?")|CountingFrame".*?<State>(.*?)</State>',s,re.S)
            m=re.search(r'Tags".*?<State>(.*?)</State>',s,re.S)
            if m: tags[m.group(1)]+=1
    out['ty']=dict(ty); out['cf']=[c for a,c in cf if c]; out['ch']=[a for a,c in cf if a]; out['tags']=tags.most_common(6)
    out['filt']=dict(collections.Counter(re.findall(r'\nbox\n(.*?)\n',c)))
    return out
if __name__=='__main__':
    L=[(b,n,s) for b in (A,B) for n,s in ls(b) if n.endswith('.seg')]
    print(len(L),sum(s for *_,s in L)/1e6,'MB'); t=time.time()
    k=sys.argv[1]
    L=[l for l in L if (k=='A')==(l[0]==A)]
    with ThreadPoolExecutor(4) as ex:
        for o in ex.map(survey,L): print(json.dumps(o))
    print(time.time()-t)
E
v/bin/python seg.py A > sgA & v/bin/python seg.py B > sgB & wait; cut -c1-1500 sgA; echo; cut -c1-1100 sgB | sed -n '1,8p;$p'
```

```
63 2886.150107 MB
{"n": "CA1mpyrsup_AB1_Stack1_completa_alineada_revisada_FINAL+CF.seg", "sz": 67712693, "dl": 6.3, "ver": "2.2.1", "cat": {"Synapse/Asymmetric": 450, "Synapse/Symmetric": 13, "SAS": 913}, "ty": {"AdaptiveEdges": 2, "CountingFrame": 1, "EdgeDistance": 1376, "MorphologicalInformation": 1376, "StereologicalInclusion": 1376, "SegmentationTags": 903, "AppositionSurface": 913, "SegmentationIssues": 900}, "cf": ["Global,0,,627.5,242.5,350,132.5,157.5,30"], "ch": ["Name=\"CA1mpyrsup_AB1_Stack1_completa_alineada.tif\"", "Name=\"CA1mpyrsup_AB1_Stack1_completa_alineada_GB2.tif\""], "tags": [["duplicated;warning", 890], ["duplicated;warning;warning", 10], ["lidia", 2], ["lidia;revisar", 1]], "filt": {"ChannelReader::VolumetricStreamReader": 2, "SeedGrowSegmentation": 462, "SplitFilter": 1, "AppositionSurface::AppositionSurfaceFilter": 913}}
{"n": "CA1mpyrsup_AB1_Stack2_completa_alineada_FINAL+CF.seg", "sz": 71542166, "dl": 6.6, "ver": "2.2.1", "cat": {"Synapse/Asymmetric": 518, "Synapse/Symmetric": 12, "SAS": 530}, "ty": {"AdaptiveEdges": 2, "CountingFrame": 2, "EdgeDistance": 1060, "MorphologicalInformation": 1060, "StereologicalInclusion": 1060, "AppositionSurface": 530, "SegmentationIssues": 2, "SegmentationTags": 2}, "cf": ["Global,0,,137.5,657.5,550,217.5,192.5,30", "Global (1),0,,147.5,692.5,430,2.5,2.5,30\nGlobal (2),0,,147.5,692.5,430,2.5,2.5,30\nGlobal (3),0,,147.5,692.5,430,122.5,122.5,30"], "ch": ["Name=\"CA1mpyrsup_AB1_Stack2_completa_alineada.tif\"", "Name=\"CA1mpyrsup_AB1_Stack2_completa_alineada_GB2.tif\""], "tags": [["warning", 2]], "filt": {"ChannelReader::VolumetricStreamReader": 2, "SeedGrowSegmentation": 530, "AppositionSurface::AppositionSurfaceFilter": 530}}
{"n": "CA1mpyrsup_AB1_Stack3_completa_alineada_FINAL+CF.seg", "sz": 51727772, "dl": 5.7, "ver": "2.2.1", "cat": {"Synapse/Asymmetric": 412, "Synapse/Symmetric": 15, "SAS": 427}, "ty": {"AdaptiveEdges": 2, "CountingFrame": 1, "EdgeDistance": 427, "MorphologicalInformation": 854, "Stereo
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 607,640p supp.txt | paste -sd' '; sed -n 1015,1040p supp.txt| paste -sd' '; sed -n 1115,1172p supp.txt; sed -n 1172,1200p supp.txt| paste -sd' '; sed -n 640,719p supp.txt | paste -sd' '; sed -n 1040,1115p supp.txt | paste -sd' '; sed -n 1200,1330p supp.txt| paste -sd' '
```

```
### page 20 19    STRATUM ORIENS   AB1 AB2 AB3 AB4 M17  No. AS 399 961 446 346 496  No. SS 20 48 40 15 43  % AS 95.23% 95.24% 91.77% 95.84% 92.02%  % SS 4.77% 4.76% 8.23% 4.16% 7.98%  CF volume (µm3) 1,085 1,281 1,126 1,308 1,422  Density AS/µm3  (mean±SD) 0.37±0.04 0.75±0.16 0.40±0.11 0.27±0.06 0.35±0.05  Density SS/µm3  (mean±SD) 0.02±0.00 0.04±0.01 0.03±0.02 0.01±0.01 0.03±0.01  Density AS+SS/µm3  (mean±SD)  0.39±  0.04  0.78±  0.17  0.43±  0.10  0.28±  0.07  0.38±  0.04  SAS Area of AS   (nm2; mean±sem)  93,342.82±  3,268.05  73,718.73±  1,964.31  94,969.69±  3,940.23 
### page 26 25    STRATUM RADIATUM   AB1 AB2 AB3 AB4 M17  No. AS 647 897 1048 572 672  No. SS 25 24 39 42 42  % AS 96.28% 97.39% 96.41% 93.16% 94.12%  % SS 3.72% 2.61% 3.59% 6.84% 5.88%  CF volume (µm3) 1,310 1,075 1,176 1,085 1,362  Density of  AS/µm3  (mean±SD)  0.50±0.03 0.83±0.10 0.87±0.17 0.53±0.11 0.49±0.04  Density of SS/µm3  (mean±SD)  0.02±0.01 0.02±0.02 0.03±0.02 0.04±0.01 0.03±0.01  Density of AS+SS/µm3  (mean±SD)  0.52±  0.03  0.85±  0.09  0.91±  0.16  0.57±  0.12 
0.035± 
0.003 
Distance to nearest 
synapse (nm; mean±SD) 
694.96± 
15.37 
600.94± 
8.77 
587.65± 
46.61 
724.52± 
31.04 
701.98± 
43.51 
 
Supplementary file 1S. 
### page 27
26 
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 34,430p supp.txt | paste -sd' ' | fold -w 4000
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 430,565p supp.txt | paste -sd' '; echo; sed -n 1329,2110p supp.txt | grep -v '^ *$' | paste -sd' ' | fold -w 4000
```

```
### page 2 2      Supplementary file 1B.  Postsynaptic target information in all layers of CA1. More detailed information on axospinous  synapses can be found in Supplementary file 1I. AS: asymmetric synapses; dSP: deep part of  stratum pyramidale; SLM: stratum lacunosum-moleculare; SO: stratum oriens; SR: stratum  radiatum; SS: symmetric synapses; sSP: superficial part of stratum pyramidale.      SO dSP sSP SR SLM Totals  Axospinous AS 1,359 (76.48%) 1,788 (81.16%) 2,184 (87.61%) 1,278 (78.36%) 760 (56.80%) 7,369 (78.04%)  On the head 1,354 1,784 2,178 1,273 759 7,348  On the neck 5 4 6 5 1 21  Axospinous SS 9 (0.51%) 37 (1.68%) 17 (0.68%) 6 (0.37%) 31 (2.32%) 100 (1.06%)  On the head 7 30 11 5 29 82  On the neck 2 7 6 1 2 18  Axodendritic AS 259 (14.58%) 202 (9.17%) 131 (5.25%) 188 (11.53%) 300 (22.42%) 1,080 (11.44%)  On spiny shafts 165 107 82 95 81 530  On aspiny shafts 94 95 49 93 219 550  Axodendritic SS 150 (8.44%) 176 (7.99%) 161 (6.46%) 159 (9.75%) 247 (18.46%) 893 (9.46%)  On spiny shafts 98 144 121 114 104 581  On aspiny shafts 52 32 40 45 143 312  Axospinous AS+SS 1,368 (76.98%) 1,825 (82.84%) 2,201 (88.29%) 1,284 (78.72%) 791 (59.12%) 7,469 (79.10%)  On the head 1,361 (76.59%) 1,814 (82.34%) 2,189 (87.81%) 1,278 (78.36%) 788 (58.89%) 7,430 (78.69%)  On the neck 7  (0.39%) 11  (0.50%) 12  (0.48%) 6  (0.37%) 3  (0.22%) 39 (0.41%)  Axodendritic AS+SS 409 (23.02%) 378 (17.16%) 292 (11.71%) 347 (21.28%) 547 (40.88%) 1,973 (20.90%)  On spiny shafts 263 (14.80%) 251 (11.39%) 203  (8.14%) 209 (12.81%) 185 (13.83%) 1,111 (11.77%)  On aspiny shafts 146  (8.22%) 127  (5.76%) 89  (3.57%) 138  (8.46%) 362 (27.06%) 862 (9.13%)  Total AS+SS 1,777 (100%) 2,203 (100%) 2,493 (100%) 1,631 (100%) 1,338 (100%) 9,442 (100%)  ### page 3 3     Type of postsynaptic target    Axospinous AS Axodendritic AS Axodendritic SS Axospinous  SS Totals  SO 1,359 (1,386.86) 259 (203.26) 150 (168.06) 9 (18.82) 1,777  dSP 1,788 (1,719.33) 202 (251.98) 176 (208.35) 37 (23.33) 2,203  sSP 2,18
[... 4 more lines not kept]
```

```
Supplementary file 1M.  Morphological data based on synaptic apposition surface (SAS) regarding the postsynaptic targets in every layer of CA1. AS: asymmetric synapses;  dSP: deep part of stratum pyramidale; sem: standard error of the mean; SLM: stratum lacunosum-moleculare; SO: stratum oriens; SR: stratum  radiatum; SS: symmetric synapses; sSP: superficial part of stratum pyramidale.          ### page 16 16        Area of AS SAS  AS  (nm2; mean±sem)  Perimeter of  SAS   AS (nm;  mean±sem)  Curvature  of SAS  AS  (mean±sem)  Area of SAS  SS  (nm2; mean±sem)  Perimeter of  SAS   SS (nm;  mean±sem)  Curvature  of SAS   SS  (mean±sem)  SO  Macular 74,181.28±4,910.43 1,283.10±58.28 0.043±0.002 72,168.70±10,458.36 1,330.32±104.11 0.043±0.002  Horseshoe- shaped 171,171.18±8,988.19 2,787.25±140.87 0.065±0.006 101,225.81±10,559.25 2,078.29±213.47 0.041±0.004  Perforated 188,978.45±13,785.62 2,426.28±124.62 0.055±0.008 233,367.89±77,405.62 3,306.30±766.80 0.064±0.022  Fragmented 223,086.00±10,491.93 2,542.75±180.04 0.099±0.015 167,220.54±41,188.75 2,187.00±204.15 0.064±0.006  dSP  Macular 73,347.29±1,957.92 1,272.02±18.33 0.044±0.002 58,981.36±3,424.93 1,244.50±56.04 0.042±0.002  Horseshoe- shaped 185,893.89±12,000.00 3,046.28±122.58 0.086±0.008 114,528.91±12,807.42 2,300.59±160.87 0.044±0.005  Perforated 205,732.10±9,992.43 2,560.79±90.50 0.062±0.003 114,415.03±16,821.37 2,071.89±204.10 0.047±0.005  Fragmented 274,778.26±18,518.33 2,368.79±142.38 0.120±0.013 76,662.93±11,428.32 1,277.38±191.22 0.065±0.022  sSP  Macular 70,946.54±5,240.96 1,276.40±50.50 0.048±0.001 51,365.93±5,150.52 1,132.33±53.80 0.053±0.002  Horseshoe- shaped 213,184.36±24,896.05 3,229.59±262.31 0.092±0.008 99,774.37±13,522.27 2,135.95±172.18 0.046±0.011  Perforated 225,076.44±26,339.64 2,759.96±232.75 0.078±0.003 118,372.40±38,494.85 2,139.19±366.81 0.031±0.005  Fragmented 266,724.88±29,303.55 2,563.51±172.67 0.131±0.017 110,887.92±32,290.73 1,600.21±309.21 0.071±0.003  SR  Macular 65,852.36±3,067.58 1,2
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > tab.py <<'E'
from ld import *
import numpy as np
LAY={'CA1_SO':'SO','CA1_dSP':'dSP','CA1_LM':'SLM','PyrSup':'sSP','Rad':'SR'}
def key(n):
    p=n.split('/')
    if p[0].startswith('CA1'): return LAY[p[0]],p[1],p[2][-2:]
    return LAY[p[1]],p[0],'S'+re.search(r'Stack(\d)',p[2]).group(1)
def hdr(d):
    d=d.copy(); d.columns=[str(c) for c in d.iloc[0]]; d=d.iloc[1:].reset_index(drop=True)
    return d.rename(columns={c:'CF' for c in d.columns if c.startswith('Inc.')})
def load():
    X=books(); syn=[]; sas=[]; spa=[]
    for n,b in X.items():
        l,c,s=key(n)
        for k,d in b.items():
            if len(d)<1: continue
            d=hdr(d); d['layer'],d['case'],d['stack'],d['sheet'],d['file']=l,c,s,k,n
            if 'Spatial' in n: spa.append(d)
            elif k=='SAS': sas.append(d)
            elif k.lower().startswith(('asym','sym','synapse>')): syn.append(d)
            else: print('other sheet',n,k,d.shape)
    return pd.concat(syn,ignore_index=True),pd.concat(sas,ignore_index=True),pd.concat(spa,ignore_index=True)
E
cat > t1.py <<'E'
from tab import *
import pickle
syn,sas,spa=load()
syn=syn[syn.Name.notna()]; sas=sas[sas.Name.notna()]; spa=spa[spa.Name.notna()]
syn['type']=syn.Name.str.extract(r'^(Asym|Sym|[^ ]+)')[0]
print(syn.type.value_counts()); print(syn.CF.value_counts(dropna=False)); print(sas.CF.value_counts(dropna=False)); print(spa.CF.value_counts(dropna=False))
g=syn.groupby(['layer','case','stack','type']).agg(n=('Name','size'),dup=('Name',lambda x:x.duplicated().sum()),cf=('CF',lambda x:pd.to_numeric(x,errors='coerce').sum()),cfna=('CF',lambda x:x.isna().sum()),te=('Touch Edge',lambda x:pd.to_numeric(x,errors='coerce').sum()))
pd.set_option('display.width',200,'display.max_rows',500); print(g[g.index.get_level_values('type').isin(['Asym','Sym'])].unstack('type').to_string())
a=sas.groupby(['layer','case','stack']).agg(n=('Name','size'),dup=('Synapse',lambda x:x.duplicated().sum()),cf=('CF',lambda x:pd.to_numeric(x,errors='coerce').sum()),area=('Area',lambda x:pd.to_numeric(x,errors='coerce').notna().sum()),per=('Perimeter',lambda x:pd.to_numeric(x,errors='coerce').notna().sum()),ar=('Area Ratio',lambda x:pd.to_numeric(x,errors='coerce').notna().sum()),noSyn=('Synapse',lambda x:x.isna().sum()))
b=spa.groupby(['layer','case','stack']).agg(spn=('Name','size'),spcf=('CF',lambda x:pd.to_numeric(x,errors='coerce').sum()))
print(a.join(b,how='outer').to_string())
u=syn[syn.CF==1].groupby(['layer','case','type']).size().unstack(); print(u)
E
v/bin/python t1.py
```

```
type
Asym       19092
Sym         1145
Dudosas        4
dudosas        2
Name: count, dtype: int64
CF
1      13866
0       3249
NaN     3128
Name: count, dtype: int64
CF
1      13869
0       3212
NaN      368
Name: count, dtype: int64
CF
1    6720
0    6365
Name: count, dtype: int64
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > z3.py <<'E'
from ld import *
import zipfile,base64,struct
Lb=dict(ls(A)); 
def show(b,n,k=2):
    z=zipfile.ZipFile(io.BytesIO(rd(b,n))); print('=====',n)
    c={'SAS':0,'As':0}
    for x in z.namelist():
        if x.startswith('Extensions/{'):
            s=z.read(x).decode('utf8','replace')
            m=re.search(r'Segmentation Name="(SAS|As)',s)
            if m and c[m.group(1)]<1:
                c[m.group(1)]+=1; print(x,s[:6000])
n=[k for k in Lb if 'PyrSup_Stack2/' in k and 'AB1' in k and k.endswith('.seg')][0]; show(A,n)
n=[k for k in Lb if 'AB3_Rad_Stack4/' in k and k.endswith('.seg')][0]; show(A,n)
E
v/bin/python z3.py | cut -c1-260
cat > z4.py <<'E'
from ld import *
import hashlib
P='CA1_SO/AB2/AB2-mCA1-Or-S%d/AB2-mCA1-Or-S%d'
for s in (1,2):
    r=rd(B,(P+'-Spatial.xls')%(s,s)); print(s,hashlib.md5(r).hexdigest(),len(r)); print(rd(B,(P+'-Spatial.txt')%(s,s)).decode('latin1')); print(rd(B,(P+'.txt')%(s,s)).decode('latin1'))
import collections
h=collections.defaultdict(list)
for b in (A,B):
    for o in requests.get(b+'?limit=1000').json()['objects']:
        if o['bytes']: h[o['hash']].append(o['name'])
print([v for v in h.values() if len(v)>1])
E
v/bin/python z4.py
```

```
===== AB1/PyrSup/AB1_PyrSup_Stack2/CA1mpyrsup_AB1_Stack2_completa_alineada_FINAL+CF.seg
Extensions/{02d55a5d-0109-43bc-a8d6-3c11c4782fe8}.xml <?xml version="1.0" encoding="UTF-8"?>
<Segmentation Name="Asymmetric 1">
    <Extension Type="EdgeDistance" InvalidateOnChange="1">
        <Info Name="Back Distance">AAAABgBAt6wAAAAAAA==</Info>
        <Info Name="Bottom Distance">AAAABgBAtWXcTUXDWQ==</Info>
        <Info Name="Front Distance">AAAABgAAAAAAAAAAAA==</Info>
        <Info Name="Left Distance">AAAABgBAodV1wnoLzA==</Info>
        <Info Name="Right Distance">AAAABgBAvSQBtz/HJQ==</Info>
        <Info Name="Top Distance">AAAABgBAjln+WkZ2Xg==</Info>
    </Extension>
    <Extension Type="MorphologicalInformation" InvalidateOnChange="1">
        <Info Name="Binary Principal Axes (0 0)">AAAABgA/6SyuDtAVXQ==</Info>
        <Info Name="Binary Principal Axes (0 1)">AAAABgC/2sVwDCbIwQ==</Info>
        <Info Name="Binary Principal Axes (0 2)">AAAABgA/3Q5uQb+EgQ==</Info>
        <Info Name="Binary Principal Axes (1 0)">AAAABgA/viswbEaKng==</Info>
        <Info Name="Binary Principal Axes (1 1)">AAAABgC/49hBw7zP2g==</Info>
        <Info Name="Binary Principal Axes (1 2)">AAAABgC/6NGSEsrEDA==</Info>
        <Info Name="Binary Principal Axes (2 0)">AAAABgA/42QrK+Kbjg==</Info>
        <Info Name="Binary Principal Axes (2 1)">AAAABgA/5TytMiu5ew==</Info>
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > segt.py <<'E'
from tab import *
import zipfile,base64,struct
def q(s):
    r=base64.b64decode(s); t=struct.unpack('>I',r[:4])[0]
    return struct.unpack('>d',r[5:13])[0] if t==6 else struct.unpack('>i',r[5:9])[0] if t==2 else None
def segtab(b,n):
    z=zipfile.ZipFile(io.BytesIO(rd(b,n))); rows=[]; ch=[]
    for x in z.namelist():
        if not x.startswith('Extensions/{'): continue
        s=z.read(x).decode('utf8','replace')
        if '<Channel' in s: ch+=re.findall(r'CountingFrame".*?<State>(.*?)</State>',s,re.S); continue
        r={'Name':re.search(r'Segmentation Name="(.*?)"',s).group(1),'id':x[11:-4]}
        for k,v in re.findall(r'<Info Name="(.*?)">(.*?)</Info>',s): r[k]=q(v)
        m=re.search(r'SegmentationTags".*?<State>(.*?)</State>',s,re.S)
        r['tags']=m.group(1) if m else None
        rows.append(r)
    d=pd.DataFrame(rows); d['layer'],d['case'],d['stack']=key(n); return d,ch
def segs(L,w=4):
    with ThreadPoolExecutor(w) as ex: return dict(zip([n for _,n in L],ex.map(lambda t:segtab(*t),L)))
E
cat > t2.py <<'E'
from segt import *
L=[(A,n) for n,_ in ls(A) if n.endswith('.seg') and 'PyrSup' in n]
S=segs(L); syn,sas,spa=load()
for n,(d,ch) in S.items():
    k=key(n); f=sas[(sas.layer==k[0])&(sas.case==k[1])&(sas.stack==k[2])]
    s=d[d.Name.str.startswith('SAS')]; a=d[~d.Name.str.startswith('SAS')]
    inc=[c for c in d if c.startswith('Inc')]
    print(k,ch,'segSAS',len(s),'dup',s.Name.duplicated().sum(),'syn',len(a),'xls',len(f),{c:(int(s[c].sum()) if s[c].notna().any() else None,int(a[a.Name.str.startswith('Asym')][c].sum()),int(a[a.Name.str.startswith('Sym')][c].sum())) for c in inc},'TE',a['Touch Edge'].sum() if 'Touch Edge' in a else None)
    c='Perimeter' if 'Perimeter' in s else None
    m=f[['Name','Synapse','Area','Perimeter','Area Ratio']].merge(s.drop_duplicates('Name')[[x for x in ('Name','Area','Perimeter','Area Ratio','Surface Area') if x in s]],on='Name',suffixes=('','_g'),how='left')
    print('   cols',[x for x in s.columns if s[x].notna().any()][:14],'matched',m.iloc[:,-1].notna().sum(), 'maxd', {x:float((pd.to_numeric(m[x])-m[x+'_g']).abs().max()) for x in ('Area','Perimeter','Area Ratio') if x+'_g' in m})
E
v/bin/python t2.py
```

```
('sSP', 'AB1', 'S1') ['Global,0,,627.5,242.5,350,132.5,157.5,30'] segSAS 0 dup 0 syn 1376 xls 0 {'Inc. Global CF': (None, 360, 7)} TE 103
   cols [] matched 0 maxd {'Area': nan, 'Perimeter': nan, 'Area Ratio': nan}
('sSP', 'AB1', 'S2') ['Global,0,,137.5,657.5,550,217.5,192.5,30', 'Global (1),0,,147.5,692.5,430,2.5,2.5,30\nGlobal (2),0,,147.5,692.5,430,2.5,2.5,30\nGlobal (3),0,,147.5,692.5,430,122.5,122.5,30'] segSAS 0 dup 0 syn 1060 xls 0 {'Inc. Global (1) CF': (None, 434, 10), 'Inc. Global (2) CF': (None, 434, 10), 'Inc. Global (3) CF': (None, 418, 9), 'Inc. Global CF': (None, 191, 3)} TE 87
   cols [] matched 0 maxd {'Area': nan, 'Perimeter': nan, 'Area Ratio': nan}
('sSP', 'AB1', 'S3') ['Global,0,,412.5,552.5,550,152.5,152.5,30'] segSAS 0 dup 0 syn 854 xls 0 {'Inc. Global CF': (None, 327, 8)} TE 94
   cols [] matched 0 maxd {'Area': nan, 'Perimeter': nan, 'Area Ratio': nan}
('sSP', 'AB2', 'S1') ['Global,0,,302.5,562.5,530,117.5,142.5,30'] segSAS 0 dup 0 syn 1024 xls 0 {'Inc. Global CF': (None, 392, 2)} TE 102
   cols [] matched 0 maxd {'Area': nan, 'Perimeter': nan, 'Area Ratio': nan}
('sSP', 'AB2', 'S2') ['Global,0,,297.5,657.5,570,157.5,177.5,30'] segSAS 0 dup 0 syn 1033 xls 0 {'Inc. Global CF': (None, 372, 9)} TE 87
   cols [] matched 0 maxd {'Area': nan, 'Perimeter': nan, 'Area Ratio': nan}
('sSP', 'AB2', 'S3') ['Global,0,,427.5,707.5,510,147.5,157.5,30'] segSAS 0 dup 0 syn 1294 xls 0 {'Inc. Global CF': (None, 522, 12)} TE 83
   cols [] matched 0 maxd {'Area': nan, 'Perimeter': nan, 'Area Ratio': nan}
('sSP', 'AB3', 'S1') ['Global,0,,397.5,547.5,10,152.5,172.5,30', 'Global (1),0,,402.5,567.5,930,2.5,2.5,10'] segSAS 0 dup 0 syn 940 xls 0 {'Inc. Global (1) CF': (None, 367, 12), 'Inc. Global CF': (None, 141, 7)} TE 99
   cols [] matched 0 maxd {'Area': nan, 'Perimeter': nan, 'Area Ratio': nan}
('sSP', 'AB3', 'S2') ['Global,0,,447.5,462.5,570,112.5,117.5,30'] segSAS 0 dup 0 syn 1099 xls 0 {'Inc. Global CF': (None, 451, 5)} TE 109
   cols [] matched 0 maxd {'Area'
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i "s/d\['stack'\]/d['stk']/g; s/d\['layer'\],d\['case'\],d\['stack'\]/d['layer'],d['case'],d['stk']/" tab.py segt.py; grep -n "stk" tab.py segt.py | head
cat > t3.py <<'E'
from segt import *
import collections
L=[(A,n) for n,_ in ls(A) if n.endswith('.seg') and 'PyrSup' in n and ('AB1' in n)]
S=segs(L,3); syn,sas,spa=load()
for n,(d,ch) in S.items():
    print(key(n),collections.Counter(d.Name.str.replace(r'[\d]+','#',regex=True)).most_common(6), [c for c in d.columns])
    r=d[~d.Name.str.startswith(('As','Sy'))]; print(r.dropna(axis=1,how='all').head(3).T.to_string())
z=zipfile.ZipFile(io.BytesIO(rd(*L[1]))); c=z.read('content.dot').decode(); i=c.find('AppositionSurfaceFilter'); print(c[i-200:i+500])
print(sas[(sas.case=='AB1')&(sas.layer=='sSP')&(sas.stk=='S2')].head(3).dropna(axis=1).T)
E
v/bin/python t3.py
```

```
tab.py:17:            d=hdr(d); d['layer'],d['case'],d['stk'],d['sheet'],d['file']=l,c,s,k,n
segt.py:17:    d=pd.DataFrame(rows); d['layer'],d['case'],d['stk']=key(n); return d,ch
('sSP', 'AB1', 'S1') [('', 913), ('Asymmetric #', 456), ('Symmetric #', 7)] ['Name', 'id', 'Back Distance', 'Bottom Distance', 'Front Distance', 'Left Distance', 'Right Distance', 'Top Distance', 'Binary Principal Axes (0 0)', 'Binary Principal Axes (0 1)', 'Binary Principal Axes (0 2)', 'Binary Principal Axes (1 0)', 'Binary Principal Axes (1 1)', 'Binary Principal Axes (1 2)', 'Binary Principal Axes (2 0)', 'Binary Principal Axes (2 1)', 'Binary Principal Axes (2 2)', 'Binary Principal Moments X', 'Binary Principal Moments Y', 'Binary Principal Moments Z', 'Centroid X', 'Centroid Y', 'Centroid Z', 'Equivalent Ellipsoid Diameter X', 'Equivalent Ellipsoid Diameter Y', 'Equivalent Ellipsoid Diameter Z', 'Feret Diameter', 'Physical Size', 'Size', 'Surface Area', 'Inc. Global CF', 'Touch Edge', 'tags', 'Tags', 'Area', 'Area Ratio', 'Mean Gauss Curvature', 'Mean Max Curvature', 'Mean Mean Curvature', 'Mean Min Curvature', 'Perimeter', 'Std Deviation Gauss Curvature', 'Std Deviation Max Curvature', 'Std Deviation Mean Curvature', 'Std Deviation Min Curvature', 'Synapse', 'layer', 'case', 'stk']
                                                                    463                                     464                                     465
Name                                                                                                                                                   
id                               {26ef926e-bd66-4ae7-8a47-94a508d8c9e6}  {3db8aa9c-8144-4bec-bef4-0366dad45280}  {09841f1d-f94e-41d0-ad26-2699312d2c51}
Binary Principal Axes (0 0)                                   -0.323878                                0.853617                                 0.73726
Binary Principal Axes (0 1)                                   -0.555483                                0.
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p entries/montero-crespo-2020; cat > entries/montero-crespo-2020/ca1.py <<'E'
"""Load the synapses of EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5 (human hippocampal CA1, FIB/SEM) and
test them as Montero-Crespo et al. (2020) do.

Where the parameters come from. "Claims" is claims/montero-crespo-2020.yaml, whose header cites the paper.

- AREA, LINEAR, ZFAC: shrinkage factors 0.933, 0.966 and 0.901 (Methods, FIB/SEM technology; claims, C).
- P_SUBJECT 0.05, P_SYNAPSE 0.001: Methods, Statistical analysis (claims, U).
- PRINTED: rows of Supplementary files 1P to 1T, for comparison and for reading (b) of the volume.
- Shape and target names: the Spanish tags of the files, read as the paper's categories (Methods,
  Classification of synapses): macular, herradura (horseshoe-shaped), perforada (perforated), fragmentada
  (fragmented); head and neck (spine), "shaft espinoso" (spiny shaft), shaft (aspiny shaft). That a plain
  "shaft" is an aspiny one is checked against Supplementary file 1B in the notebook.
- The F, G and K functions: spatstat's defaults for three dimensions, reimplemented here (see `fgk`).
"""
import base64
import io
import re
import struct
import warnings
import zipfile
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
import requests
from scipy import stats
from scipy.spatial import cKDTree

warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)
warnings.filterwarnings("ignore", message=".*xlrd.*")

PROXY = "https://data-proxy.ebrains.eu/api/v1/public/datasets/"
D1 = PROXY + "4cbea39a-abf0-4838-920b-63bf217ace57"  # EBRAINS:6HRE-F2Y v1
D2 = PROXY + "99faade4-eb61-4007-8ed1-14a5a9392463"  # EBRAINS:NRFB-7N5 v1
AREA, LINEAR, ZFAC = 0.933, 0.966, 0.901
P_SUBJECT, P_SYNAPSE = 0.05, 0.001
LAYERS = ["SO", "dSP", "sSP", "SR", "SLM"]
FULL = ["SO", "dSP", "SLM"]  # the layers held for all five cases
CASES = ["AB1", "AB2", "AB3", "AB4", "M17"]
SHAPES = ["macular", "horseshoe", "perforated", "fragmented"]
FOLDER = {"CA1_SO": "SO", "CA1_dSP": "dSP", "CA1_LM": "SLM", "PyrSup": "sSP", "Rad": "SR"}
SHAPE_TAGS = {"macular": "macular", "herradura": "horseshoe", "perforada": "perforated",
              "fragmentada": "fragmented", "fargmentada": "fragmented"}
TARGET_TAGS = {"head": "head", "neck": "neck", "shaft espinoso": "spiny", "shaft": "aspiny"}

# Supplementary files 1P (SO), 1Q (dSP), 1R (sSP), 1S (SR), 1T (SLM): No. AS, No. SS, counting frame
# volume (cubic micrometres, corrected), density of AS+SS (mean, SD), distance to nearest synapse (nm).
_P = {
    "SO": [(399, 20, 1085, .39, .04, 798.45), (961, 48, 1281, .78, .17, 647.61), (446, 40, 1126, .43, .10, 732.96),
           (346, 15, 1308, .28, .07, 802.36), (496, 43, 1422, .38, .04, 732.66)],
    "dSP": [(528, 45, 1181, .48, .06, 722.14), (1168, 103, 1241, 1.05, .41, 586.62), (694, 39, 1061, .69, .01, 646.90),
            (708, 46, 1281, .58, .05, 704.29), (751, 48, 1239, .65, .26, 689.09)],
    "sSP": [(1063, 31, 1008, 1.09, .08, 589.48), (1242, 43, 1125, 1.14, .23, 571.68), (1180, 30, 1114, 1.09, .13, 579.05),
            (697, 49, 1054, .71, .10, 665.82), (1001, 43, 1100, .94, .08, 613.96)],
    "SR": [(647, 25, 1310, .52, .03, 694.96), (897, 24, 1075, .85, .09, 600.94), (1048, 39, 1176, .91, .16, 587.65),
           (572, 42, 1085, .57, .12, 724.52), (672, 42, 1362, .53, .05, 701.98)],
    "SLM": [(455, 43, 1141, .44, .05, 696.49), (533, 40, 1127, .51, .04, 715.96), (702, 70, 1278, .61, .15, 651.23),
            (429, 70, 1035, .45, .07, 695.65), (503, 93, 1109, .58, .04, 688.92)],
}
PRINTED = pd.DataFrame([(l, c, *r) for l, v in _P.items() for c, r in zip(CASES, v)],
                       columns=["layer", "case", "AS", "SS", "volume", "density", "density_sd", "distance"]
                       ).set_index(["layer", "case"])


# ---- reading -------------------------------------------------------------------------------------------
def listing(base):
    """Names of the non-empty files of a dataset version, from the data proxy."""
    objects = requests.get(base + "?limit=1000", timeout=120).json()["objects"]
    return [o["name"] for o in objects if o["bytes"]]


def read(base, name):
    """One file, streamed into memory (four tries)."""
    for attempt in range(4):
        try:
            with fsspec.open(base + "/" + name.replace(" ", "%20").replace("+", "%2B")) as f:
                return f.read()
        except Exception as error:  # noqa: BLE001 (network)
            last = error
    raise last


def key(name):
    """(layer, case, stack) from a file's path."""
    p = name.split("/")
    if p[0].startswith("CA1"):
        return FOLDER[p[0]], p[1], p[2][-2:]
    return FOLDER[p[1]], p[0], "S" + re.search(r"Stack(\d)", p[2]).group(1)


def _sheet(d):
    d = d.set_axis([str(c) for c in d.iloc[0]], axis=1).iloc[1:].reset_index(drop=True)
    d = d.rename(columns={c: "CF" for c in d.columns if c.startswith("Inc.")})
    return d[d["Name"].notna()]


def _numbers(d, names):
    return pd.DataFrame({n: pd.to_numeric(d[n], errors="coerce") if n in d else np.nan for n in names})


def _qvariant(s):
    """A value EspINA stores as a base64 Qt variant: type 6 is a double, type 2 an integer."""
    raw = base64.b64decode(s)
    kind = struct.unpack(">I", raw[:4])[0]
    return struct.unpack(">d", raw[5:13])[0] if kind == 6 else struct.unpack(">i", raw[5:9])[0] if kind == 2 else np.nan


def read_seg(base, name):
    """The measures EspINA keeps for every segmentation in a .seg file (a zip archive), and its counting frames.

    The name and category are the current ones, from content.dot, by the segmentation's identifier."""
    z = zipfile.ZipFile(io.BytesIO(read(base, name)))
    dot = z.read("content.dot").decode("utf8", "replace")
    alias = {i: (c, a) for i, c, a in re.findall(
        r"\{([0-9a-f-]{36})\}\nellipse\n[^\n]*\nNumber=\d+;Users=[^;]*;Category=([^;]*);Alias=([^;]*);", dot)}
    rows, frames = [], []
    for member in z.namelist():
        if not member.startswith("Extensions/{"):
            continue
        text = z.read(member).decode("utf8", "replace")
        if "<Channel" in text:
            frames += re.findall(r'CountingFrame".*?<State>(.*?)</State>', text, re.S)
            continue
        ident = member[len("Extensions/{"):-len("}.xml")]
        row = {k: _qvariant(v) for k, v in re.findall(r'<Info Name="(.*?)">(.*?)</Info>', text)}
        row["category"], row["Name"] = alias.get(ident, (None, None))
        rows.append(row)
    return pd.DataFrame(rows), frames


def read_segs(base, names, workers=4):
    """Several .seg files, at most `workers` (each under 90 MB) in memory at once."""
    with ThreadPoolExecutor(workers) as pool:
        return dict(zip(names, pool.map(lambda n: read_seg(base, n), names)))


def read_books(workers=12):
    """Every spreadsheet of the two datasets: {file name: {sheet: table}}."""
    names = [(b, n) for b in (D1, D2) for n in listing(b) if n.endswith((".xls", ".xlsx")) and "metadata" not in n]
    with ThreadPoolExecutor(workers) as pool:
        raw = list(pool.map(lambda t: read(*t), names))
    out = {}
    for (b, n), r in zip(names, raw):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            out[n] = pd.read_excel(io.BytesIO(r), sheet_name=None, header=None)
    return out


def frame_volumes(workers=12):
    """Volumes printed in the .txt files of NRFB-7N5, in cubic micrometres, for each stack and counting frame."""
    names = [n for n in listing(D2) if n.endswith(".txt")]
    with ThreadPoolExecutor(workers) as pool:
        texts = list(pool.map(lambda n: read(D2, n).decode("latin1"), names))
    rows = []
    for n, t in zip(names, texts):
        v = [float(x) * 1e-9 for x in re.findall(r"([\d.]+) nm\S*\s*$", t.split("Margins")[0], re.M)]
        m = re.findall(r"(Left|Top|Right|Bottom|Front|Back) ([\d.]+) nm", t)
        rows.append(dict(zip(["layer", "case", "stk"], key(n)), kind=re.search(r"Type: (\w+)", t).group(1),
                         named=re.search(r"Stack: (\S+)", t).group(1), spatial=n.endswith("-Spatial.txt"),
                         total=v[0], inside=v[1], **{k.lower(): float(x) for k, x in m}))
    return pd.DataFrame(rows)


# ---- one row per synapse -------------------------------------------------------------------------------
def parse_tags(tag):
    parts = [t.strip() for t in str(tag).split(";")] if isinstance(tag, str) else []
    shape = [SHAPE_TAGS[t] for t in parts if t in SHAPE_TAGS]
    target = [TARGET_TAGS[t] for t in parts if t in TARGET_TAGS]
    return shape[0] if len(shape) == 1 else None, target[0] if len(target) == 1 else None


def synapses(books, segs):
    """One row per synapse of the two datasets.

    AS or SS comes from the sheet and the synapse's name. `cf` is the file's own counting frame flag (missing
    for the stratum radiatum stacks without one). Areas are in square nm and perimeters in nm, corrected for
    shrinkage (the files hold uncorrected values, checked in the notebook). `x`, `y`, `z` are uncorrected nm.
    `segs` supplies what the spreadsheets of 6HRE-F2Y leave out: the perimeter and curvature of superficial
    pyramidal synapses, and the centroids of those outside the counting frame.
    """
    out = []
    for name, book in books.items():
        if "Spatial" in name:
            continue
        layer, case, stk = key(name)
        syn = pd.concat([_sheet(d) for k, d in book.items() if k != "SAS" and len(d) > 1], ignore_index=True)
        syn = syn[syn["Name"].str.match(r"(Asym|Sym)")].reset_index(drop=True)
        n = _numbers(syn, ["CF", "Touch Edge", "Physical Size", "Surface Area", "Centroid X", "Centroid Y", "Centroid Z"])
        n.columns = ["cf", "edge", "junction_volume", "junction_surface", "x", "y", "z"]
        t = pd.DataFrame({"name": syn["Name"], "type": np.where(syn["Name"].str.startswith("Asym"), "AS", "SS"),
                          "tags": syn["Tags"] if "Tags" in syn else None})
        t = pd.concat([t, n], axis=1)
        if "SAS" in book:
            s = _sheet(book["SAS"]).drop_duplicates("Synapse")
            m = _numbers(s, ["Area", "Perimeter", "Area Ratio"]).set_axis(["area_raw", "perimeter_raw", "curvature"], axis=1)
            m["name"], m["sas"] = s["Synapse"], s["Name"]
            t = t.merge(m, on="name", how="left")
            spatial = name.replace(".xls", "-Spatial.xls")
            if spatial in books:
                c = _sheet(books[spatial]["SAS"])
                c = pd.concat([c["Name"].rename("sas"), _numbers(c, ["Centroid X", "Centroid Y", "Centroid Z", "CF"])
                              .set_axis(["x", "y", "z", "cf_spatial"], axis=1)], axis=1)
                t = t.drop(columns=["x", "y", "z"]).merge(c, on="sas", how="left")
        t["layer"], t["case"], t["stk"], t["file"] = layer, case, stk, name
        out.append(t)
    t = pd.concat(out, ignore_index=True)
    # superficial pyramidal layer: perimeter and curvature from the .seg, matched by SAS name and area
    for name, (seg, _) in segs.items():
        layer, case, stk = key(name)
        here = (t["layer"] == layer) & (t["case"] == case) & (t["stk"] == stk)
        if layer == "sSP":
            s = seg[seg["category"] == "SAS"].drop_duplicates(["Name", "Area"]).drop_duplicates("Name").set_index("Name")
            got = s.reindex(t.loc[here, "sas"])
            same = np.isclose(got["Area"].to_numpy(float), t.loc[here, "area_raw"].to_numpy(float), rtol=1e-6)
            t.loc[here, "seg_match"] = same
            for a, b in (("perimeter_raw", "Perimeter"), ("curvature", "Area Ratio")):
                old = t.loc[here, a].to_numpy(float)
                t.loc[here, a] = np.where(np.isnan(old) & same, got[b].to_numpy(float), old)
        if (layer, case, stk) == ("SO", "AB2", "S2"):  # its -Spatial.xls is a copy of S1's
            s = seg[seg["category"] == "SAS"].drop_duplicates("Name").set_index("Name").reindex(t.loc[here, "sas"])
            for a in "xyz":
                t.loc[here, a] = s["Centroid " + a.upper()].to_numpy(float)
            t.loc[here, "cf_spatial"] = np.nan
    t["area"], t["perimeter"] = t["area_raw"] / AREA, t["perimeter_raw"] / LINEAR
    parsed = [parse_tags(x) for x in t["tags"]]
    t["shape"], t["target"] = [p[0] for p in parsed], [p[1] for p in parsed]
    t["spine"] = t["target"].map({"head": "spine", "neck": "spine", "spiny": "shaft", "aspiny": "shaft"})
    return t


# ---- tests ---------------------------------------------------------------------------------------------
def chi2(table, yates=False):
    """Chi-squared test of association; empty rows and columns are dropped."""
    a = np.asarray(table, float)
    a = a[a.sum(1) > 0][:, a.sum(0) > 0]
    if min(a.shape) < 2:
        return np.nan
    return stats.chi2_contingency(a, correction=yates)[1]


def mw(a, b):
    """Two-sided exact Mann-Whitney test between subject values."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[~np.isnan(a)], b[~np.isnan(b)]
    if min(len(a), len(b)) < 2:
        return np.nan
    return stats.mannwhitneyu(a, b, alternative="two-sided", method="exact").pvalue


def anova(groups):
    """One-way ANOVA and Tukey tests. `groups` is {name: values}. Returns p and {(a, b): (difference, p)}."""
    g = {k: np.asarray(v, float)[~np.isnan(np.asarray(v, float))] for k, v in groups.items()}
    g = {k: v for k, v in g.items() if len(v) > 1}
    if len(g) < 2:
        return np.nan, {}
    p, names = stats.f_oneway(*g.values()).pvalue, list(g)
    t = stats.tukey_hsd(*g.values())
    return p, {(a, b): (g[a].mean() - g[b].mean(), t.pvalue[i, j])
               for i, a in enumerate(names) for j, b in enumerate(names) if i < j}


def r2(a, b, log=False):
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = np.isfinite(a) & np.isfinite(b)
    if log:
        ok &= (a > 0) & (b > 0)
        a, b = np.log(np.where(ok, a, 1)), np.log(np.where(ok, b, 1))
    return stats.pearsonr(a[ok], b[ok])[0] ** 2


# ---- space ---------------------------------------------------------------------------------------------
def _border(p, lo, hi):
    return np.minimum(p - lo, hi - p).min(1)


def _translation_k(p, r, size):
    """K function in 3D with the translation correction (spatstat's K3est default)."""
    pairs = cKDTree(p).query_pairs(r[-1], output_type="ndarray")
    d = np.abs(p[pairs[:, 0]] - p[pairs[:, 1]])
    w = 1 / np.prod(size - d, axis=1)
    total = np.histogram(np.sqrt((d ** 2).sum(1)), bins=np.r_[0, r[1:]], weights=w)[0]
    n = len(p)
    return np.r_[0, np.cumsum(2 * total)] * size.prod() ** 2 / (n * (n - 1))


def _km(d, b, r):
    """Kaplan-Meier estimate of a distance distribution, distances `d` censored at the border distances `b`."""
    t = np.minimum(d, b)
    order = np.argsort(t)
    t, seen = t[order], (d <= b)[order]
    risk = len(t) - np.arange(len(t))
    s = np.cumsum(np.log1p(-np.where(seen & (risk > 1), 1 / risk, 0)))
    return 1 - np.exp(np.r_[0, s][np.searchsorted(t, r, side="right")])


def fgk(p, lo, hi, r, grid):
    """F, G and K functions of points `p` in the box lo to hi, at distances `r`.

    G and F use the Kaplan-Meier correction, K the translation correction: what spatstat plots first for
    G3est, F3est and K3est. `grid` holds the test locations of F."""
    tree = cKDTree(p)
    g = _km(tree.query(p, k=2)[0][:, 1], _border(p, lo, hi), r)
    f = _km(tree.query(grid)[0], _border(grid, lo, hi), r)
    return f, g, _translation_k(p, r, hi - lo)
E
cat > $TMPDIR/w/t4.py <<'E'
import sys,time; sys.path.insert(0,'entries/montero-crespo-2020')
from ca1 import *
t0=time.time(); B=read_books(); print('books',time.time()-t0)
n1=[n for n in listing(D1) if n.endswith('.seg') and '/PyrSup/' in n]; S=read_segs(D1,n1)
n2=[n for n in listing(D2) if n.endswith('.seg') and 'AB2-mCA1-Or-S2' in n]; S.update(read_segs(D2,n2)); print('segs',time.time()-t0)
T=synapses(B,S); V=frame_volumes(); T.to_pickle('T.pkl'); V.to_pickle('V.pkl'); pd.to_pickle({k:v for k,v in S.items()},'S.pkl')
import resource; print(time.time()-t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(T.groupby(['layer','case','stk'])[['name','area','perimeter','curvature','x','shape','target','seg_match','cf_spatial']].count().to_string())
E
cd $TMPDIR/w; v/bin/python t4.py
```

```
Sun Dec 27 21:22:48 UTC 2026
books 29.05850386619568
segs 59.10580110549927
77.64936852455139 0.670336
                name  area  perimeter  curvature    x  shape  target  seg_match  cf_spatial
layer case stk                                                                             
SLM   AB1  S1    221   221        221        221  221    190     121          0         221
           S2    187   186        186        186  186    157     121          0         186
           S3    212   212        212        212  212    183     112          0         212
      AB2  S1    311   310        310        310  310    296      71          0         310
           S2    256   256        256        256  256    251      42          0         256
           S3    217   217        217        217  217    216      49          0         217
      AB3  S1    261   260        260        260  260    222     116          0         260
           S2    365   365        365        365  365    323     150          0         365
           S3    330   330        329        330  330    275     120          0         330
      AB4  S1    272   267        266        267  267    189     102          0         267
           S2    188   188        188        188  188    132      63          0         188
           S3    242   242        242        242  242    173      92          0         242
      M17  S1    296   294        294        294  294    232      70          0         294
           S2    240   239        239        239  239    167      64          0         239
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > hl.py <<'E'
import sys; sys.path.insert(0,'entries/montero-crespo-2020')
from ca1 import *
from ca1 import _sheet
pd.set_option('display.width',220,'display.max_rows',500,'display.max_columns',40)
E
cat > t5.py <<'E'
from hl import *
B=read_books(); tot=0
for n,b in B.items():
    if 'Spatial' in n or 'SAS' not in b: continue
    syn=pd.concat([_sheet(d) for k,d in b.items() if k!='SAS' and len(d)>1])['Name']; s=_sheet(b['SAS'])
    num=lambda x: x.str.extract(r'(\d+)')[0].astype(int)
    a,bn=num(syn),num(s['Synapse']); 
    mis=s[~s['Synapse'].isin(set(syn))]
    if len(mis) or a.duplicated().any() or len(syn)!=len(s):
        o=syn[~syn.isin(set(s['Synapse']))]
        print(key(n),'syn',len(syn),'sas',len(s),'dupnum syn',a.duplicated().sum(),'dup SAS syn',s['Synapse'].duplicated().sum(),'| SAS w/o syn:',list(mis['Synapse'])[:9],'| syn w/o SAS:',list(o)[:16], 'unmatched by number',sorted(set(bn)-set(a))[:5],sorted(set(a)-set(bn))[:6])
E
v/bin/python t5.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t5.py", line 5, in <module>
    syn=pd.concat([_sheet(d) for k,d in b.items() if k!='SAS' and len(d)>1])['Name']; s=_sheet(b['SAS'])
                   ^^^^^^
NameError: name '_sheet' is not defined
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/^from hl import \*/from hl import *\nfrom ca1 import _sheet/' t5.py; v/bin/python t5.py
```

```
Exit code 1
('sSP', 'AB1', 'S1') syn 367 sas 370 dupnum syn 0 dup SAS syn 1 | SAS w/o syn: ['Asymmetric 200', 'Asymmetric 208', 'Asymmetric 238', 'Asymmetric 251', 'Asymmetric 257', 'Asymmetric 460', 'Asymmetric 466'] | syn w/o SAS: ['Symmetric 67', 'Symmetric 208', 'Symmetric 354', 'Symmetric 460', 'Symmetric 466'] unmatched by number [200, 238, 251, 257] [67, 354]
('sSP', 'AB1', 'S2') syn 445 sas 446 dupnum syn 0 dup SAS syn 0 | SAS w/o syn: ['Asymmetric 155', 'Asymmetric 228', 'Asymmetric 406', 'Asymmetric 446', 'Asymmetric 492', 'Asymmetric 495', 'Symmetric 531', 'Symmetric 532', 'Asymmetric 538'] | syn w/o SAS: ['Asymmetric 122', 'Asymmetric 332', 'Asymmetric 531', 'Asymmetric 532', 'Asymmetric 555', 'Asymmetric 556', 'Asymmetric 565', 'Symmetric 155', 'Symmetric 228', 'Symmetric 406', 'Symmetric 495', 'Symmetric 538'] unmatched by number [446, 492, 582] [122, 332]
('sSP', 'AB1', 'S3') syn 335 sas 334 dupnum syn 0 dup SAS syn 0 | SAS w/o syn: ['Asymmetric 33', 'Asymmetric 98', 'Asymmetric 259', 'Asymmetric 401', 'Symmetric 476'] | syn w/o SAS: ['Asymmetric 90', 'Asymmetric 313', 'Asymmetric 476', 'Symmetric 33', 'Symmetric 98', 'Symmetric 259'] unmatched by number [401] [90, 313]
('sSP', 'AB2', 'S1') syn 395 sas 395 dupnum syn 0 dup SAS syn 0 | SAS w/o syn: ['Asymmetric 39', 'Asymmetric 131', 'Asymmetric 346', 'Asymmetric 433', 'Asymmetric 458', 'Asymmetric 459', 'Asymmetric 500', 'Asymmetric 501', 'Asymmetric 527'] | syn w/o SAS: ['Asymmetric 414', 'Asymmetric 462', 'Asymmetric 571', 'Symmetric 39', 'Symmetric 433', 'Symmetric 458', 'Symmetric 459', 'Symmetric 500', 'Symmetric 501', 'Symmetric 527'] unmatched by number [131, 346] [414, 462]
('sSP', 'AB2', 'S2') syn 383 sas 381 dupnum syn 0 dup SAS syn 0 | SAS w/o syn: ['Asymmetric 193', 'Asymmetric 213', 'Asymmetric 277', 'Asymmetric 381', 'Asymmetric 484', 'Asymmetric 492', 'Dudosas 512', 'Symmetric 514', 'Symmetric 524'] | syn w/o SAS: ['Asymmetric 81', 'Asymmetric 238', 'Asymmetric 514', 'Asymmetric 524', '
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t6.py <<'E'
from hl import *
from ca1 import _sheet
S=pd.read_pickle('S.pkl'); B=read_books()
num=lambda x: x.astype(str).str.extract(r'(\d+)')[0].astype(float)
for n,b in B.items():
    if 'Spatial' in n or 'SAS' not in b: continue
    syn=pd.concat([_sheet(d) for k,d in b.items() if k!='SAS' and len(d)>1]); syn=syn[syn.Name.str.match('Asym|Sym')]; s=_sheet(b['SAS'])
    k=key(n); a=num(syn.Name); sn=num(s.Name); y=num(s.Synapse); r=dict(zip(y,s.Synapse)); 
    stale=[(r[i],x) for i,x in zip(a,syn.Name) if i in r and r[i]!=x]
    msg=(k,'dupnum',int(a.duplicated().sum()),int(y.duplicated().sum()),'SASname!=syn num',int((sn!=y).sum()),'stale',len(stale),'no sas',int((~a.isin(y)).sum()),'nan',int(y.isna().sum()))
    if any(msg[i] for i in (2,3,5,7,9,11)): print(*msg, stale[:3] if k[0]!='sSP' else '')
for n,(d,_) in S.items():
    k=key(n); xl=[b for m,b in B.items() if key(m)==k and 'Spatial' not in m][0]
    syn=pd.concat([_sheet(q) for kk,q in xl.items() if kk!='SAS' and len(q)>1]); 
    g=d[d.category.fillna('').str.startswith('Synapse')]; 
    gt=dict(zip(num(g.Name),g.category.str.split('/').str[1])); gn=dict(zip(num(g.Name),g.Name))
    x=num(syn.Name); print(k,'seg syn',len(g),'dup',num(g.Name).duplicated().sum(),g.category.value_counts().to_dict(),'xls',len(x),'in seg',int(x.isin(gt).sum()),'type agree',sum(gt.get(i,'?')[:3]==t[:3] for i,t in zip(x,syn.Name)), 'SAS',(d.category=='SAS').sum(),'dupSAS',d[d.category=='SAS'].Name.duplicated().sum(),'syn w/o SAS num',len(set(gt)-set(num(d[d.category=='SAS'].Name))), 'inc from seg', g[[c for c in g if c.startswith('Inc')]].sum().to_dict(), 'centroid nan',g['Centroid X'].isna().sum())
E
v/bin/python t6.py
```

```
('sSP', 'AB1', 'S1') dupnum 0 1 SASname!=syn num 0 stale 3 no sas 2 nan 0 
('sSP', 'AB1', 'S2') dupnum 0 0 SASname!=syn num 0 stale 10 no sas 2 nan 0 
('sSP', 'AB1', 'S3') dupnum 0 0 SASname!=syn num 0 stale 4 no sas 2 nan 0 
('sSP', 'AB2', 'S1') dupnum 0 0 SASname!=syn num 0 stale 8 no sas 2 nan 0 
('sSP', 'AB2', 'S2') dupnum 0 0 SASname!=syn num 0 stale 12 no sas 2 nan 0 
('sSP', 'AB2', 'S3') dupnum 0 0 SASname!=syn num 0 stale 9 no sas 3 nan 0 
('sSP', 'AB3', 'S1') dupnum 0 0 SASname!=syn num 0 stale 2 no sas 6 nan 0 
('sSP', 'AB3', 'S2') dupnum 0 0 SASname!=syn num 0 stale 0 no sas 1 nan 0 
('sSP', 'AB3', 'S3') dupnum 0 0 SASname!=syn num 0 stale 0 no sas 3 nan 0 
('SR', 'AB3', 'S4') dupnum 0 0 SASname!=syn num 1 stale 7 no sas 0 nan 1 [('Symmetric 66', 'Asymmetric 66'), ('Symmetric 72', 'Asymmetric 72'), ('Symmetric 350', 'Asymmetric 350')]
('SLM', 'AB1', 'S2') dupnum 0 0 SASname!=syn num 0 stale 0 no sas 1 nan 0 []
('SLM', 'AB2', 'S1') dupnum 0 0 SASname!=syn num 0 stale 0 no sas 1 nan 0 []
('SLM', 'AB3', 'S1') dupnum 0 0 SASname!=syn num 0 stale 0 no sas 1 nan 0 []
('SLM', 'AB4', 'S1') dupnum 0 0 SASname!=syn num 0 stale 0 no sas 5 nan 0 []
('SLM', 'M17', 'S1') dupnum 0 0 SASname!=syn num 0 stale 0 no sas 2 nan 0 []
('SLM', 'M17', 'S2') dupnum 0 0 SASname!=syn num 0 stale 0 no sas 1 nan 0 []
('SO', 'AB1', 'S1') dupnum 0 0 SASname!=syn num 0 stale 0 no sas 2 nan 0 []
('SO', 'AB1', 'S2') dupnum 0 0 SASname!=syn num 0 stale 0 no sas 1 nan 0 []
('SO', 'AB2', 'S3') dupnum 0 0 SASname!=syn num 0 stale 0 no sas 1 nan 0 []
('SO', 'AB3', 'S1') dupnum 0 0 SASname!=syn num 0 stale 0 no sas 1 nan 0 []
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ed.py <<'E'
p='entries/montero-crespo-2020/ca1.py'
s=open(p).read()
i=s.index("def synapses(books, segs):"); j=s.index("# ---- tests ---")
new='''def _number(names):
    return pd.to_numeric(names.astype(str).str.extract(r"(\\d+)")[0], errors="coerce")


def _from_books(book, spatial):
    """Synapses of one stack from its spreadsheet, and SAS centroids from its -Spatial one where there is one."""
    syn = pd.concat([_sheet(d) for k, d in book.items() if k != "SAS" and len(d) > 1], ignore_index=True)
    syn = syn[syn["Name"].str.match(r"(Asym|Sym)")].reset_index(drop=True)
    t = pd.DataFrame({"number": _number(syn["Name"]), "type": np.where(syn["Name"].str.startswith("Asym"), "AS", "SS"),
                      "tags": syn["Tags"] if "Tags" in syn else None})
    n = _numbers(syn, ["CF", "Touch Edge", "Physical Size", "Surface Area", "Centroid X", "Centroid Y", "Centroid Z"])
    t = pd.concat([t, n.set_axis(["cf", "edge", "junction_volume", "junction_surface", "x", "y", "z"], axis=1)], axis=1)
    if "SAS" in book:
        s = _sheet(book["SAS"])
        m = _numbers(s, ["Area", "Perimeter", "Area Ratio"]).set_axis(["area_raw", "perimeter_raw", "curvature"], axis=1)
        m["number"], m["sas_label"] = _number(s["Name"]), s["Synapse"].str[:4]
        t = t.merge(m.drop_duplicates("number"), on="number", how="left")
    if spatial is not None:
        c = _sheet(spatial["SAS"])
        c = _numbers(c, ["Centroid X", "Centroid Y", "Centroid Z", "CF"]).set_axis(["x", "y", "z", "cf_spatial"], axis=1
                                                                                  ).assign(number=_number(c["Name"]))
        t = t.drop(columns=["x", "y", "z"]).merge(c.drop_duplicates("number"), on="number", how="left")
    return t


def _from_seg(seg):
    """Synapses of one stack from its .seg file: all of them, inside and outside the counting frame."""
    syn = seg[seg["category"].isin(["Synapse/Asymmetric", "Synapse/Symmetric"])].reset_index(drop=True)
    # with two or three frames (AB1 S2, AB3 S1), the spreadsheet's flag is the frame called "Global (1)"
    flag = "Inc. Global (1) CF" if "Inc. Global (1) CF" in syn else "Inc. Global CF"
    t = pd.DataFrame({"number": _number(syn["Name"]), "tags": None,
                      "type": np.where(syn["category"].str.endswith("/Asymmetric"), "AS", "SS")})
    n = _numbers(syn, [flag, "Touch Edge", "Physical Size", "Surface Area", "Centroid X", "Centroid Y", "Centroid Z"])
    t = pd.concat([t, n.set_axis(["cf", "edge", "junction_volume", "junction_surface", "x", "y", "z"], axis=1)], axis=1)
    s = seg[seg["category"] == "SAS"]
    m = _numbers(s, ["Area", "Perimeter", "Area Ratio"]).set_axis(["area_raw", "perimeter_raw", "curvature"], axis=1)
    m["number"] = _number(s["Name"])
    return t.merge(m.drop_duplicates("number"), on="number", how="left")


def synapses(books, segs):
    """One row per synapse of the two datasets.

    `type` is the synapse's current class (its sheet, or its category in the .seg). A synapse and its SAS carry the
    same number within a stack; the `Synapse` column of the SAS sheets is not used to join them, as it keeps
    the old class of synapses that were reclassified. `cf` is the file's own counting frame flag (missing for the
    stratum radiatum stacks without one). Areas are in square nm and perimeters in nm, corrected for shrinkage
    (the files hold uncorrected values, checked in the notebook). `x`, `y`, `z` are uncorrected nm.

    The superficial pyramidal layer is read from the .seg files: its spreadsheets hold only the synapses inside
    the counting frame, five of the nine without perimeter and curvature. The centroids of SO AB2 S2 come from its
    .seg too, as its -Spatial.xls is a copy of S1's.
    """
    out, by_key = [], {key(n): s for n, (s, _) in segs.items()}
    for name, book in books.items():
        if "Spatial" in name:
            continue
        k = key(name)
        if k[0] == "sSP":
            t = _from_seg(by_key[k])
        else:
            t = _from_books(book, books.get(name.replace(".xls", "-Spatial.xls")))
            if k == ("SO", "AB2", "S2"):
                s = by_key[k]
                s = s[s["category"] == "SAS"]
                s = s.set_index(_number(s["Name"]))[["Centroid X", "Centroid Y", "Centroid Z"]].reindex(t["number"])
                t[["x", "y", "z"]], t["cf_spatial"] = s.to_numpy(float), np.nan
        t["layer"], t["case"], t["stk"], t["file"] = *k, name
        out.append(t)
    t = pd.concat(out, ignore_index=True)
    t["area"], t["perimeter"] = t["area_raw"] / AREA, t["perimeter_raw"] / LINEAR
    parsed = [parse_tags(x) for x in t["tags"]]
    t["shape"], t["target"] = [p[0] for p in parsed], [p[1] for p in parsed]
    t["spine"] = t["target"].map({"head": "spine", "neck": "spine", "spiny": "shaft", "aspiny": "shaft"})
    return t


'''
open(p,'w').write(s[:i]+new+s[j:])
E
v/bin/python ed.py; cat > t7.py <<'E'
from hl import *
B=read_books(); S=pd.read_pickle('S.pkl'); T=synapses(B,S); T.to_pickle('T.pkl'); V=pd.read_pickle('V.pkl')
I=T[T.cf==1]
pd.options.display.float_format='{:.4g}'.format
print('missing sas in CF', I[I.area.isna()].groupby(['layer','case','stk']).size().to_dict(), 'missing per',I[I.perimeter.isna()].groupby(['layer','case','stk']).size().to_dict())
g=I.groupby(['layer','case','type'])[['area','perimeter','curvature']].mean().unstack('type'); print(g.round(4).to_string())
n=I.groupby(['layer','case','type']).size().unstack(); c=n.join(PRINTED[['AS','SS']],rsuffix='_p'); print(c.to_string())
v=V[~V.spatial].groupby(['layer','case']).agg(inside=('inside','sum'),total=('total','sum')); v['corr']=v.inside/AREA/ZFAC; v['printed']=PRINTED.volume; v['f']=v.printed/v['corr']; print(v.to_string()); print(v.groupby('layer').sum())
x=I.groupby('type')[['tags']].agg(lambda s:s.isna().sum()); print(x)
E
v/bin/python t7.py
```

```
missing sas in CF {('SLM', 'AB4', 'S1'): 1, ('SLM', 'M17', 'S2'): 1, ('SO', 'AB1', 'S1'): 1} missing per {('SLM', 'AB4', 'S1'): 1, ('SLM', 'M17', 'S2'): 1, ('SO', 'AB1', 'S1'): 1}
                area           perimeter      curvature       
type              AS        SS        AS   SS        AS     SS
layer case                                                    
SLM   AB1   8.83e+04 4.702e+04      1450 1086    0.0467 0.0457
      AB2  9.869e+04 7.292e+04      1508 1589    0.0423 0.0445
      AB3  7.665e+04 6.193e+04      1375 1446    0.0466 0.0502
      AB4  1.123e+05 5.325e+04      1606 1192    0.0441  0.053
      M17  8.939e+04 5.985e+04      1503 1287    0.0396 0.0381
SO    AB1  9.334e+04 7.023e+04      1438 1341    0.0461 0.0479
      AB2  7.372e+04 6.141e+04      1267 1333     0.044 0.0454
      AB3  9.497e+04 1.395e+05      1513 2039    0.0459  0.047
      AB4  1.075e+05 8.816e+04      1620 1553    0.0509 0.0449
      M17  8.464e+04 6.893e+04      1461 1471      0.04 0.0367
SR    AB3  6.536e+04  4.91e+04      1220 1032    0.0481 0.0509
dSP   AB1  9.272e+04 6.764e+04      1453 1236    0.0447 0.0411
      AB2  8.106e+04 7.258e+04      1334 1433    0.0428  0.047
      AB3  9.708e+04 9.275e+04      1504 1897    0.0557 0.0448
      AB4  1.019e+05 6.923e+04      1605 1429    0.0574 0.0459
      M17  9.468e+04 7.757e+04      1520 1619    0.0438 0.0365
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t8.py <<'E'
from hl import *
pd.options.display.float_format='{:.4g}'.format
T=pd.read_pickle('T.pkl'); V=pd.read_pickle('V.pkl')
rows=[]
for k,d in T.groupby(['layer','case','stk']):
    d=d.dropna(subset=['x']); p=d[['x','y','z']].to_numpy(float); q=cKDTree(p).query(p,k=2)[0][:,1]
    r=dict(zip(['layer','case','stk'],k)); r['all']=q.mean(); 
    for nm in ('cf','cf_spatial'):
        i=(d[nm]==1).to_numpy()
        if i.sum()>5:
            r[nm+'_b']=q[i].mean(); r[nm+'_c']=cKDTree(p[i]).query(p[i],k=2)[0][:,1].mean()
    rows.append(r)
N=pd.DataFrame(rows).set_index(['layer','case','stk']); M=N.groupby(['layer','case']).mean(); SD=N.groupby(['layer','case']).std()
R=(M/LINEAR).join(PRINTED.distance); print(R.to_string())
for c in N: print(c, (R[c]/R.distance).describe()[['count','mean','std','min','max']].round(4).to_dict())
print((SD['all']/LINEAR).unstack().round(1))
# duplicated-spatial check for SO AB2: use S1 twice
a=N.loc[('SO','AB2')]; print(a); print({c:float((2*a.loc['S1',c]+a.loc['S3',c])/3/LINEAR) for c in a})
v=V[~V.spatial]; print(v[['left','top','right','bottom','front','back']].describe().to_string()); v=v.assign(sl=v.total/(10.24*7.68)/.02); print(v.sl.round(2).tolist()[:12])
fr=T[T.cf.notna()].groupby(['layer','type']).cf.mean().unstack(); print(fr)
E
v/bin/python t8.py
```

```
all  cf_b  cf_c  cf_spatial_b  cf_spatial_c  distance
layer case                                                        
SLM   AB1  708.9 672.8 704.5         667.3           721     696.5
      AB2  675.8   657 702.1         682.9         741.4       716
      AB3  666.7 641.2 663.4         634.3         674.2     651.2
      AB4  728.6 682.4 718.9         677.7         720.1     695.6
      M17  684.8 655.7   694         670.8         713.2     688.9
SO    AB1  815.6 771.1 809.8         771.4         826.5     798.5
      AB2  653.4   629 653.1           624         664.8     647.6
      AB3  741.7 720.1 757.2         715.6         761.2       733
      AB4  833.2 789.5 827.5         777.5         830.6     802.4
      M17  756.2 725.4 756.9         714.6         758.5     732.7
SR    AB1  735.3   NaN   NaN           NaN           NaN       695
      AB2  615.7   NaN   NaN           NaN           NaN     600.9
      AB3  616.2 597.4 625.1           NaN           NaN     587.6
dSP   AB1  744.1 706.9 750.4           699         747.6     722.1
      AB2  594.7 581.1 601.4         583.7         614.9     586.6
      AB3  670.6 647.4 675.6         638.6         669.7     646.9
      AB4  720.6 694.2 717.1         695.1         729.1     704.3
      M17    709 680.9 710.4         674.9         713.3     689.1
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t9.py <<'E'
from hl import *
def look(b,n):
    z=zipfile.ZipFile(io.BytesIO(read(b,n))); dot=z.read('content.dot').decode('utf8','replace'); out=[]
    for i in re.findall(r"\{([0-9a-f-]{36})\}\nbox\nChannelReader",dot):
        x='Filters/{%s}/outputs.xml'%i
        out.append(z.read(x).decode() if x in z.namelist() else None)
    A=[x for x in z.namelist() if 'AdaptiveEdges/' in x]
    return key(n),out,A[:3],(z.read([x for x in A if x.endswith('Edges.vtp')][0])[:900] if A else None)
L=[(D1,n) for n in listing(D1) if n.endswith('.seg') and '/Rad/' in n]+[(D2,n) for n in listing(D2) if n.endswith('AB1-mCA1-LacMol-S1.seg')]
with ThreadPoolExecutor(4) as ex: R=list(ex.map(lambda t:look(*t),L))
for r in R: print(r[0],[re.sub(r'\s+',' ',str(x)) for x in r[1]] if r is R[0] or r is R[-1] else [re.findall(r'[bB]ounds?="?(.*?)["/]',str(x)) or str(x)[:300] for x in r[1]],r[2][:1]); 
print(R[-1][3])
T=pd.read_pickle('T.pkl'); print(T[T.layer=='SR'].groupby(['case','stk'])[['x','y','z']].agg(['min','max']).round(0).to_string())
E
v/bin/python t9.py
```

```
('SR', 'AB1', 'S1') ['<?xml version="1.0" encoding="UTF-8"?> <Filter Type="ChannelReader::VolumetricStreamReader"> <Output id="0" bounds="{[-2.5,13012.5),[-2.5,11672.5),[-10,7430)}" spacing="{5,5,20}"> <Data type="VolumetricData" bounds="{[-2.5,13012.5),[-2.5,11672.5),[-10,7430)}" depends=""/> </Output> </Filter> ', '<?xml version="1.0" encoding="UTF-8"?> <Filter Type="ChannelReader::VolumetricStreamReader"> <Output id="0" bounds="{[-2.5,13012.5),[-2.5,11672.5),[-10,7430)}" spacing="{5,5,20}"> <Data type="VolumetricData" bounds="{[-2.5,13012.5),[-2.5,11672.5),[-10,7430)}" depends=""/> </Output> </Filter> '] []
('SR', 'AB1', 'S2') [['{[-2.5,11277.5),[-2.5,11222.5),[-10,6810)}', '{[-2.5,11277.5),[-2.5,11222.5),[-10,6810)}'], ['{[-2.5,11277.5),[-2.5,11222.5),[-10,6810)}', '{[-2.5,11277.5),[-2.5,11222.5),[-10,6810)}']] []
('SR', 'AB1', 'S3') [['{[-2.5,11292.5),[-2.5,10827.5),[-10,7030)}', '{[-2.5,11292.5),[-2.5,10827.5),[-10,7030)}'], ['{[-2.5,11292.5),[-2.5,10827.5),[-10,7030)}', '{[-2.5,11292.5),[-2.5,10827.5),[-10,7030)}']] []
('SR', 'AB2', 'S1') [['{[-2.5,11262.5),[-2.5,9897.5),[-10,6110)}', '{[-2.5,11262.5),[-2.5,9897.5),[-10,6110)}'], ['{[-2.5,11262.5),[-2.5,9897.5),[-10,6110)}', '{[-2.5,11262.5),[-2.5,9897.5),[-10,6110)}']] []
('SR', 'AB2', 'S3') [['{[-2.5,13162.5),[-2.5,11557.5),[-10,5890)}', '{[-2.5,13162.5),[-2.5,11557.5),[-10,5890)}'], ['{[-2.5,13162.5),[-2.5,11557.5),[-10,5890)}', '{[-2.5,13162.5),[-2.5,11557.5),[-10,5890)}']] []
('SR', 'AB2', 'S4') [['{[-2.5,12492.5),[-2.5,9032.5),[-10,5150)}', '{[-2.5,12492.5),[-2.5,9032.5),[-10,5150)}'], ['{[-2.5,12492.5),[-2.5,9032.5),[-10,5150)}', '{[-2.5,12492.5),[-2.5,9032.5),[-10,5150)}']] []
('SR', 'AB3', 'S1') [['{[-2.5,12832.5),[-2.5,10072.5),[-10,5650)}', '{[-2.5,12832.5),[-2.5,10072.5),[-10,5650)}'], ['{[-2.5,12832.5),[-2.5,10072.5),[-10,5650)}', '{[-2.5,12832.5),[-2.5,10072.5),[-10,5650)}']] []
('SR', 'AB3', 'S2') [['{[-2.5,14722.5),[-2.5,9452.5),[-10,6730)}', '{[-2.5,14722.5),[-2.5,9452.5),[-10,6730)}'], ['{[-
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat >> entries/montero-crespo-2020/ca1.py <<'E'


# ---- geometry of the stacks ----------------------------------------------------------------------------
IMAGE = np.array([2048 * 5.0, 1536 * 5.0])  # one section, nm (Methods: 2,048 x 1,536 pixels of 5 nm)


def geometry(base, name):
    """Size of the aligned volume and, where the .seg keeps them, the edges of the image in each section.

    Sections were shifted sideways by the alignment, so the tissue fills only part of the bounding box. `box` is the
    largest upright box inside the stack: the overlap of all sections. Read by byte ranges, not whole."""
    with fsspec.open(base + "/" + name.replace(" ", "%20").replace("+", "%2B"), block_size=2 ** 20) as f:
        z = zipfile.ZipFile(f)
        names = z.namelist()
        dot = z.read("content.dot").decode("utf8", "replace")
        first = re.search(r"\\{([0-9a-f-]{36})\\}\\nbox\\nChannelReader", dot).group(1)
        b = re.search(r'bounds="\\{\\[(.*?),(.*?)\\),\\[(.*?),(.*?)\\),\\[(.*?),(.*?)\\)\\}"',
                      z.read("Filters/{%s}/outputs.xml" % first).decode())
        bounds = np.array([float(x) for x in b.groups()]).reshape(3, 2)
        edges = [n for n in names if n.endswith("ChannelEdges.vtp")]
        box = None
        if edges:
            raw = z.read(edges[0])
            m = re.search(rb"POINTS (\\d+) float\\n", raw)
            p = np.frombuffer(raw[m.end():m.end() + 12 * int(m.group(1))], ">f4").reshape(-1, 4, 3)
            box = np.array([[p[..., 0].min(1).max(), p[..., 0].max(1).min()],
                            [p[..., 1].min(1).max(), p[..., 1].max(1).min()], bounds[2]])
    return bounds, box


def geometries(workers=8):
    names = [(b, n) for b in (D1, D2) for n in listing(b) if n.endswith(".seg")]
    with ThreadPoolExecutor(workers) as pool:
        return dict(zip([key(n) for _, n in names], pool.map(lambda t: geometry(*t), names)))


DISTANCES = ["Left Distance", "Right Distance", "Top Distance", "Bottom Distance", "Front Distance", "Back Distance"]


def edge_distances(table):
    """Distances of each synapse to the six faces of its stack, from a spreadsheet's sheets or a .seg table."""
    return _numbers(table, DISTANCES).set_axis(["left", "right", "top", "bottom", "front", "back"], axis=1)


def in_frame(d, depth, margins):
    """Unbiased counting frame applied to distances `d` (nm): True for synapses it keeps.

    A synapse is kept when its near corner on the left, top and front lies inside the frame. It then touches no
    exclusion face, and may cross the inclusion faces (right, bottom, back)."""
    size = {"left": IMAGE[0], "top": IMAGE[1], "front": depth}
    keep = np.ones(len(d), bool)
    for near, far in (("left", "right"), ("top", "bottom"), ("front", "back")):
        keep &= ((d[near] >= margins[near]) & (d[near] <= size[near] - margins[far])).to_numpy()
    return keep


def frame_volume(depth, margins):
    """Volume inside such a frame, in cubic micrometres."""
    return ((IMAGE[0] - margins["left"] - margins["right"]) * (IMAGE[1] - margins["top"] - margins["bottom"])
            * (depth - margins["front"] - margins["back"]) * 1e-9)
E
sed -i 's/\\\\/\\/g' entries/montero-crespo-2020/ca1.py; grep -n 'search(r' entries/montero-crespo-2020/ca1.py
cat > t10.py <<'E'
from hl import *
import time; t=time.time()
G=geometries(); pd.to_pickle(G,'G.pkl'); print('geom',time.time()-t)
V=pd.read_pickle('V.pkl'); S=pd.read_pickle('S.pkl')
v=V[~V.spatial].set_index(['layer','case','stk'])
e=[];w=[]
for k,(b,box) in G.items():
    D=b[2,1]-b[2,0]
    if k in v.index: 
        r=v.loc[k]; m=r[['left','right','top','bottom','front','back']]; e.append((IMAGE.prod()*D*1e-9/r.total, frame_volume(D,m)/r.inside))
    w.append((k,(b[:,1]-b[:,0]).round(),None if box is None else (box[:,1]-box[:,0]).round()))
print(pd.DataFrame(e).describe()); print(*w[:20],sep='\n')
E
v/bin/python t10.py
```

```
90:    return FOLDER[p[1]], p[0], "S" + re.search(r"Stack(\d)", p[2]).group(1)
161:        rows.append(dict(zip(["layer", "case", "stk"], key(n)), kind=re.search(r"Type: (\w+)", t).group(1),
162:                         named=re.search(r"Stack: (\S+)", t).group(1), spatial=n.endswith("-Spatial.txt"),
341:        first = re.search(r"\{([0-9a-f-]{36})\}\nbox\nChannelReader", dot).group(1)
342:        b = re.search(r'bounds="\{\[(.*?),(.*?)\),\[(.*?),(.*?)\),\[(.*?),(.*?)\)\}"',
349:            m = re.search(rb"POINTS (\d+) float\n", raw)
geom 42.08584642410278
               0          1
count  45.000000  45.000000
mean    0.993627   0.993040
std     0.000591   0.000758
min     0.991249   0.990281
25%     0.993564   0.992929
50%     0.993658   0.993116
75%     0.993794   0.993275
max     0.995023   0.995055
(('sSP', 'AB1', 'S1'), array([10865., 10845.,  5080.]), array([9640., 4535., 5080.]))
(('sSP', 'AB1', 'S2'), array([10750., 10320.,  6200.]), array([9720., 5025., 6200.]))
(('sSP', 'AB1', 'S3'), array([11170.,  9850.,  5880.]), array([9335., 5530., 5880.]))
(('SR', 'AB1', 'S1'), array([13015., 11675.,  7440.]), None)
[... 17 more lines not kept]
```

**Agent**

The frame-volume formula matches the files' own volumes to 0.7%. Next: check the inclusion rule against the files' flags, apply it to SR, and run the densities.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t11.py <<'E'
from hl import *
from ca1 import _sheet,_number
T=pd.read_pickle('T.pkl'); V=pd.read_pickle('V.pkl'); S=pd.read_pickle('S.pkl'); G=pd.read_pickle('G.pkl'); B=read_books()
n4=[n for n in listing(D1) if 'AB3_Rad_Stack4/' in n and n.endswith('.seg')][0]; S4=read_seg(D1,n4)
S[n4]=S4; pd.to_pickle(S,'S.pkl')
v=V[~V.spatial]; med=v[['left','right','top','bottom','front','back']].median(); print(med.to_dict())
C=["left","top","front","right","bottom","back"]
for n,(s,fr) in S.items():
    k=key(n); f=fr[-1].split('\n')[0].split(','); m=dict(zip(C,map(float,f[3:9])))
    g=s[s.category.isin(["Synapse/Asymmetric","Synapse/Symmetric"])]; fl=[c for c in g if c.startswith('Inc')]; fl='Inc. Global (1) CF' if 'Inc. Global (1) CF' in fl else 'Inc. Global CF'
    d=edge_distances(g); D=np.ptp(G[k][0][2]); 
    if d.left.isna().all(): print(k,'no dist'); continue
    q=in_frame(d,D,m); print(k,m,'flag',int(g[fl].sum()),'mine',q.sum(),'agree',round((q==(g[fl]==1)).mean(),3),'nan',int(d.isna().any(axis=1).sum()),'V',round(frame_volume(D,m),1))
rows=[]
for n,b in B.items():
    k=key(n)
    if k[0]!='SR' or 'Synapse>Asymmetric' not in b: continue
    D=np.ptp(G[k][0][2])
    r=[]
    for sh in ('Synapse>Asymmetric','Synapse>Symmetric'):
        d=edge_distances(_sheet(b[sh])); 
        ex=IMAGE[0]-d.left-d.right; r.append(int(in_frame(d,D,med).sum())); r.append(len(d))
    vv=frame_volume(D,med); rows.append((*k,*r,vv,(r[0]+r[2])/vv*AREA*ZFAC))
R=pd.DataFrame(rows,columns='layer case stk as asall ss ssall vol dens'.split()); print(R); print(R.groupby('case')[['as','asall','ss','ssall','vol','dens']].agg({'as':'sum','asall':'sum','ss':'sum','ssall':'sum','vol':'sum','dens':'mean'}).join(PRINTED.loc['SR']))
E
v/bin/python t11.py
```

```
{'left': 482.5, 'right': 57.5, 'top': 557.5, 'bottom': 67.5, 'front': 510.0, 'back': 30.0}
('sSP', 'AB1', 'S1') {'left': 627.5, 'top': 242.5, 'front': 350.0, 'right': 132.5, 'bottom': 157.5, 'back': 30.0} flag 367 mine 367 agree 0.819 nan 0 V 324.4
('sSP', 'AB1', 'S2') {'left': 147.5, 'top': 692.5, 'front': 430.0, 'right': 2.5, 'bottom': 2.5, 'back': 30.0} flag 445 mine 418 agree 0.825 nan 0 V 404.5
('sSP', 'AB1', 'S3') {'left': 412.5, 'top': 552.5, 'front': 550.0, 'right': 152.5, 'bottom': 152.5, 'back': 30.0} flag 335 mine 319 agree 0.785 nan 0 V 357.7
('sSP', 'AB2', 'S1') {'left': 302.5, 'top': 562.5, 'front': 530.0, 'right': 117.5, 'bottom': 142.5, 'back': 30.0} flag 395 mine 378 agree 0.807 nan 0 V 378.1
('sSP', 'AB2', 'S2') {'left': 297.5, 'top': 657.5, 'front': 570.0, 'right': 157.5, 'bottom': 177.5, 'back': 30.0} flag 383 mine 399 agree 0.822 nan 0 V 365.7
('sSP', 'AB2', 'S3') {'left': 427.5, 'top': 707.5, 'front': 510.0, 'right': 147.5, 'bottom': 157.5, 'back': 30.0} flag 534 mine 490 agree 0.824 nan 0 V 392.6
('sSP', 'AB3', 'S1') {'left': 402.5, 'top': 567.5, 'front': 930.0, 'right': 2.5, 'bottom': 2.5, 'back': 10.0} flag 380 mine 347 agree 0.823 nan 0 V 359.4
('sSP', 'AB3', 'S2') {'left': 447.5, 'top': 462.5, 'front': 570.0, 'right': 112.5, 'bottom': 117.5, 'back': 30.0} flag 456 mine 416 agree 0.804 nan 0 V 375.3
('sSP', 'AB3', 'S3') {'left': 772.5, 'top': 822.5, 'front': 630.0, 'right': 107.5, 'bottom': 127.5, 'back': 30.0} flag 411 mine 374 agree 0.75 nan 0 V 317.5
('SO', 'AB2', 'S2') {'left': 542.5, 'top': 372.5, 'front': 350.0, 'right': 52.5, 'bottom': 57.5, 'back': 30.0} flag 275 mine 244 agree 0.82 nan 18 V 355.2
('SR', 'AB3', 'S4') {'left': 262.5, 'top': 852.5, 'front': 430.0, 'right': 47.5, 'bottom': 2.5, 'back': 30.0} flag 278 mine 295 agree 0.876 nan 0 V 337.5
  layer case stk   as  asall  ss  ssall        vol      dens
0    SR  AB1  S1  200    277  10     13  472.19115  0.373859
1    SR  AB1  S2  181    258  12     17  429.76238  0.377516
2   
[... 10 more lines not kept]
```

**Agent**

My inclusion rule agrees with the flags for only about 82% of synapses, so EspINA's rule must differ. I'll search the possible orientations before relying on it.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t12.py <<'E'
from hl import *
import itertools
S=pd.read_pickle('S.pkl'); G=pd.read_pickle('G.pkl')
C=["left","top","front","right","bottom","back"]; tot={}
ax=(("left","right"),("top","bottom"),("front","back"))
allq={}
for n,(s,fr) in S.items():
    k=key(n); f=fr[-1].split('\n')[0].split(','); m=dict(zip(C,map(float,f[3:9])))
    g=s[s.category.isin(["Synapse/Asymmetric","Synapse/Symmetric"])]; fl='Inc. Global (1) CF' if 'Inc. Global (1) CF' in g else 'Inc. Global CF'
    d=edge_distances(g); D=np.ptp(G[k][0][2]); size=dict(left=IMAGE[0],top=IMAGE[1],front=D,right=IMAGE[0],bottom=IMAGE[1],back=D)
    y=(g[fl]==1).to_numpy(); r={}
    for o in itertools.product(('near','far','near*','far*'),repeat=3):
        q=np.ones(len(d),bool)
        for (a,b),w in zip(ax,o):
            if w=='near': q&=((d[a]>=m[a])&(d[a]<=size[a]-m[b])).to_numpy()
            if w=='far': q&=((d[b]>=m[b])&(d[b]<=size[a]-m[a])).to_numpy()
            if w=='near*': q&=((d[a]>m[a])).to_numpy()
            if w=='far*': q&=((d[b]>m[b])).to_numpy()
        r[o]=(q==y).mean()
    allq[k]=r
    if k[1:]==('AB1','S1') and k[0]=='sSP':
        z=pd.concat([d.reset_index(drop=True),pd.Series(y,name='y'),g[['Centroid X','Centroid Y','Centroid Z']].reset_index(drop=True)],axis=1); print(z.head(12).round(0)); print(d.describe().round(0).to_string()); print({c:(round(d[c][y].min()),round(d[c][~y].min())) for c in d})
R=pd.DataFrame(allq).mean(axis=1).sort_values(ascending=False); print(R.head(8))
E
v/bin/python t12.py
```

```
left   right     top  bottom  front    back      y  Centroid X  Centroid Y  Centroid Z
0   2110.0  7961.0   980.0  5353.0    0.0  4960.0  False      2352.0      4253.0        39.0
1   2375.0  7619.0  2037.0  4462.0    0.0  5000.0  False      2651.0      5263.0        19.0
2   3340.0  6371.0   923.0  5375.0    0.0  4840.0  False      3752.0      4204.0       103.0
3   2765.0  7162.0  2432.0  3934.0    0.0  4980.0  False      3094.0      5777.0        21.0
4   2024.0  7851.0  1722.0  4405.0    0.0  4740.0  False      2334.0      5098.0       156.0
5   1753.0  8200.0  1438.0  4860.0  240.0  4740.0  False      2019.0      4703.0       280.0
6   1434.0  8381.0  1038.0  5226.0  200.0  4680.0   True      1758.0      4276.0       297.0
7   6255.0  3688.0    52.0  6265.0  220.0  4520.0   True      6525.0      3063.0       356.0
8   8929.0   760.0  1018.0  5198.0  220.0  4440.0   True      9359.0      4226.0       436.0
9   4090.0  5740.0  3456.0  3066.0  240.0  4720.0   True      4448.0      6705.0       290.0
10  3650.0  6091.0  3192.0  3197.0  240.0  4620.0   True      4018.0      6492.0       343.0
11    76.0  9810.0  4069.0  2533.0  140.0  4722.0  False       383.0      7297.0       260.0
          left    right     top  bottom   front    back
count    463.0    463.0   463.0   463.0   463.0   463.0
mean    5134.0   4698.0  3241.0  3147.0  2336.0  2625.0
std     2977.0   2948.0  1876.0  1904.0  1486.0  1513.0
min        2.0      2.0     0.0     0.0     0.0     0.0
25%     2509.0   2022.0  1774.0  1574.0  1073.0  1340.0
50%     5440.0   4472.0  3312.0  3053.0  2217.0  2720.0
[... 13 more lines not kept]
```

**Agent**

The files' frame excludes on the right, bottom and back faces, the mirror of what I assumed. Corrected, it agrees for 95% of synapses. Updating the helper and redoing SR:

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ed2.py <<'E'
p='entries/montero-crespo-2020/ca1.py'
s=open(p).read(); i=s.index('    """Unbiased counting frame applied'); j=s.index('def frame_volume(')
s=s[:i]+'''    """Unbiased counting frame applied to distances `d` (nm): True for synapses it keeps.

    A synapse is kept when its far corner on the right, bottom and back lies inside the frame: it then touches none of
    those faces (exclusion), and may cross the left, top and front ones (inclusion). The orientation is the one that
    agrees best with the files' own flags, of the 64 tried (the notebook shows the agreement)."""
    size = {"left": IMAGE[0], "top": IMAGE[1], "front": depth}
    keep = np.ones(len(d), bool)
    for near, far in (("left", "right"), ("top", "bottom"), ("front", "back")):
        keep &= ((d[far] >= margins[far]) & (d[far] <= size[near] - margins[near])).to_numpy()
    return keep


'''+s[j:]
open(p,'w').write(s)
E
v/bin/python ed2.py; v/bin/python t11.py | cut -c1-200 | grep -v left
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python t11.py | sed -n '/flag/p' | sed 's/{.*}//'; date -u
```

```
layer case stk   as  asall  ss  ssall        vol      dens
0    SR  AB1  S1  227    277  11     13  472.19115  0.423707
1    SR  AB1  S2  217    258  15     17  429.76238  0.453802
2    SR  AB1  S3  225    268  16     17  444.81775  0.455451
3    SR  AB2  S1  295    351  21     25  381.85893  0.695650
4    SR  AB2  S3  408    504  20     23  366.80356  0.980882
5    SR  AB3  S1  322    379  16     20  350.37952  0.810932
6    SR  AB3  S2  525    577  21     25  424.28770  1.081779
       as  asall  ss  ssall         vol      dens    AS  SS  volume  density  density_sd  distance
case                                                                                              
AB1   669    803  42     47  1346.77128  0.444320   647  25    1310     0.52        0.03    694.96
AB2   703    855  41     48   748.66249  0.838266   897  24    1075     0.85        0.09    600.94
AB3   847    956  37     45   774.66722  0.946356  1048  39    1176     0.91        0.16    587.65
Shell cwd was reset to
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t11.py", line 3, in <module>
    T=pd.read_pickle('T.pkl'); V=pd.read_pickle('V.pkl'); S=pd.read_pickle('S.pkl'); G=pd.read_pickle('G.pkl'); B=read_books()
                                                                                                                  ~~~~~~~~~~^^
  File "entries/montero-crespo-2020/ca1.py", line 141, in read_books
    names = [(b, n) for b in (D1, D2) for n in listing(b) if n.endswith((".xls", ".xlsx")) and "metadata" not in n]
                                               ~~~~~~~^^^
  File "entries/montero-crespo-2020/ca1.py", line 70, in listing
    objects = requests.get(base + "?limit=1000", timeout=120).json()["objects"]
              ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^
KeyError: 'objects'
Sun Dec 27 21:31:48 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ed3.py <<'E'
p='entries/montero-crespo-2020/ca1.py'
s=open(p).read()
s=s.replace('''    objects = requests.get(base + "?limit=1000", timeout=120).json()["objects"]
    return [o["name"] for o in objects if o["bytes"]]
''','''    for attempt in range(6):
        answer = requests.get(base + "?limit=1000", timeout=120).json()
        if "objects" in answer:
            return [o["name"] for o in answer["objects"] if o["bytes"]]
        time.sleep(5 * (attempt + 1))
    raise OSError(f"no file list from {base}: {answer}")
''').replace("import struct\nimport warnings","import struct\nimport time\nimport warnings")
s=s.replace('''            last = error
    raise last''','''            last = error
            time.sleep(3 * (attempt + 1))
    raise last''')
a='''DISTANCES = ["Left'''; i=s.index(a); j=s.index("def in_frame(d")
blk=s[i:j]; s=s[:i]+s[j:]
s=s.replace("def _number(names):",blk+"def _number(names):",1)
s=s.replace('''    if "SAS" in book:
        s = _sheet(book["SAS"])
        m = _numbers''','''    if DISTANCES[0] in syn:
        t = t.join(edge_distances(syn))
    if "SAS" in book:
        s = _sheet(book["SAS"])
        m = _numbers''')
s=s.replace('''"x", "y", "z"], axis=1)], axis=1)
    s = seg[seg["category"] == "SAS"]''','''"x", "y", "z"], axis=1), edge_distances(syn)], axis=1)
    s = seg[seg["category"] == "SAS"]''')
open(p,'w').write(s)
E
v/bin/python ed3.py; cat > t13.py <<'E'
from hl import *
import collections
S=pd.read_pickle('S.pkl'); B=read_books(); T=synapses(B,S); T.to_pickle('T.pkl'); print(T.columns.tolist(), T[['left','back']].notna().groupby(T.layer).sum())
x=T[T.tags.notna()]; ex=collections.defaultdict(collections.Counter)
known=set(SHAPE_TAGS)|set(TARGET_TAGS)|{'unknown'}
for l,c,s,t,cf in zip(x.layer,x.case,x.stk,x.tags,x.cf):
    for p in str(t).split(';'):
        if p.strip() not in known: ex[(l,c,s)][re.sub(r'\d+','#',p.strip())+('' if cf==1 else ' (out)')]+=1
for k,v in ex.items(): print(k,dict(v))
I=T[T.cf==1]; print(I.groupby(['layer','type'])[['tags','shape','target']].count().join(I.groupby(['layer','type']).size().rename('n')))
print(I[I['shape'].isna()&I.layer.isin(FULL)].tags.value_counts(dropna=False).head(20))
print(I[I.layer.isin(FULL)].groupby(['layer','type'])['target'].value_counts().unstack()); print(I[I.layer.isin(FULL)].groupby(['layer','type'])['shape'].value_counts().unstack())
print(I[I.layer.isin(FULL)].groupby(['layer','case','type'])['spine'].value_counts().unstack([2,3]))
E
v/bin/python t13.py
```

```
['number', 'tags', 'type', 'cf', 'edge', 'junction_volume', 'junction_surface', 'x', 'y', 'z', 'left', 'right', 'top', 'bottom', 'front', 'back', 'area_raw', 'perimeter_raw', 'curvature', 'layer', 'case', 'stk', 'file', 'sas_label', 'cf_spatial', 'area', 'perimeter', 'shape', 'target', 'spine']        left  back
layer            
SLM       0     0
SO        0     0
SR     2754  2754
dSP       0     0
sSP    4688  4688
('SR', 'AB2', 'S4') {'warning (out)': 4}
('SLM', 'AB1', 'S1') {'comparte espina sym #': 1, 'espinula': 1, 'comparte asym #': 1}
('SLM', 'AB1', 'S2') {'comparte espina sym #': 2, 'comparte espina asym #': 6, 'espinula': 3, 'duplicated (out)': 1, 'warning (out)': 1, 'duplicated': 1, 'warning': 1, 'comparte espina asym fuera cf (out)': 1}
('SLM', 'AB1', 'S3') {'comparte espina sym #': 2, 'comparte espina asym #': 4}
('SLM', 'AB2', 'S1') {'warning (out)': 1}
('SLM', 'AB2', 'S2') {'warning (out)': 1}
('SLM', 'AB3', 'S1') {'comparte espina asym #': 13, 'warning (out)': 1, 'comparte espina sym #': 3, 'comparte espina con asym #': 1, 'comparte cabeza asym #': 1}
('SLM', 'AB3', 'S2') {'comparte cabeza sym #': 1, 'aparato espina?': 1, 'dos cabezas #': 2, 'comparte espina sym #': 2, 'comparte espina asym #': 2, 'comparte cabeza asym #': 1}
('SLM', 'AB3', 'S3') {'comparte espina sym #': 1, 'dos cabezas': 1, 'comparte espina asym #': 1}
('SLM', 'AB4', 'S1') {'comparte espina sym #': 5, 'duplicated (out)': 2, 'warning (out)': 7, 'comparte espina asym #': 5}
('SLM', 'AB4', 'S2') {'comparte espina sym #': 2, 'comparte espina asym #': 2}
('SLM', 'AB4', 'S3') {'comparte espina sym #': 1, 'comparte espina asym #': 1}
('SLM', 'M17', 'S1') {'warning (out)': 21}
[... 88 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/db71ad6690f5d97712e870506acd7537/dataviz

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
cd  python - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:9]: print('----',c['cell_type'],c.get('metadata'),c.get('id')); print(''.join(c['source'])[:1800])
print('=====');
for c in n['cells'][-2:]: print(''.join(c['source'])[:2500])
E
python tools/entry.py --help | head -30; sed -n 1,60p schemas/attempt*.json 2>/dev/null | head -5; ls schemas
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
---- markdown {} 55a2264c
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

[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
P=/tmp/claude-1001/bundled-skills/2.1.354/db71ad6690f5d97712e870506acd7537/dataviz/references/palette.md; grep -n -i "categorical\|slot\|surface\|ink\|grid" $P | head -50
cd  grep -n "def \|re.compile\|em dash\|rather" tools/entry.py | head -80; date -u
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
35:  --surface-1:      #191919;
47:## Categorical palette
50:dark surface, not a separate palette:
52:| Slot | Hue | Light | Dark |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
77:aqua, yellow, magenta) sit below 3:1 contrast on the light surface: the
79:steps sit in the dark band (OKLCH L ~ 0.48-0.70), clear 3:1 on the dark surface,
83:The slot **ordering** is the CVD-safety mechanism, not cosmetic - candidate
93:once, the second takes the next categorical slot's hue (orange), each as its own
105:to recede toward the surface. For an **ordinal** ramp (discrete ordered marks -
106:funnel stages, tiers - validated with `--ordinal`), the step nearest the surface
119:| role | hex | light-surface contrast | dark-surface contrast |
126:Dark: same four steps - all clear 3:1 on the dark surface (`#191919`), and good
127:is the same green as dark slot 6. On the light surface, warning and
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 47,64p /tmp/claude-1001/bundled-skills/2.1.354/db71ad6690f5d97712e870506acd7537/dataviz/references/palette.md
cat >> entries/montero-crespo-2020/ca1.py <<'E'


FRAME_ORDER = ["left", "top", "front", "right", "bottom", "back"]


def frame_margins(states):
    """Margins (nm) of the frame behind `cf`, from the frames a .seg lists ("Global (1)" where there are several)."""
    lines = [x for s in states for x in s.split("\n") if x.strip()]
    chosen = [x for x in lines if x.startswith("Global (1),")] or lines
    return dict(zip(FRAME_ORDER, map(float, chosen[0].split(",")[3:9])))


def box_from_distances(t, depth):
    """The upright box inside a stratum radiatum stack whose .seg keeps no edges.

    A synapse's width is the image's less its left and right distances, so the image's left edge in its
    section is about x - left - width / 2. The box is the overlap of these edges over the synapses."""
    out = []
    for c, near, far, size in (("x", "left", "right", IMAGE[0]), ("y", "top", "bottom", IMAGE[1])):
        edge = t[c] - t[near] - (size - t[near] - t[far]) / 2
        edge = edge[(t[near] > 0) & (t[far] > 0)]  # not cut by the edge
        out.append([edge.max(), edge.min() + size])
    return np.array(out + [[-10.0, depth - 10.0]])


# ---- complete spatial randomness -------------------------------------------------------------------------
def csr_test(job):
    """F, G and K of one stack against the envelope of 99 simulations of complete spatial randomness.

    spatstat's defaults: a Poisson number of points in the same box, the pointwise minimum and maximum, 128 distances
    from 0 to half the box's diagonal. `job` is (points, box, seed). Returns the share of distances at which each
    function leaves the envelope and the first and last such distance; and, as the null reference, how often a simulated
    pattern leaves the envelope of the other 98."""
    p, box, seed = job
    lo, hi = box[:, 0], box[:, 1]
    rng = np.random.default_rng(seed)
    r = np.linspace(0, np.sqrt(((hi - lo) ** 2).sum()) / 2, 128)
    axes = [lo[i] + (hi[i] - lo[i]) * (np.arange(16) + .5) / 16 for i in range(3)]
    grid = np.stack(np.meshgrid(*axes, indexing="ij"), -1).reshape(-1, 3)
    seen = np.array(fgk(p, lo, hi, r, grid))
    sims = np.array([fgk(lo + (hi - lo) * rng.random((max(rng.poisson(len(p)), 3), 3)), lo, hi, r, grid)
                     for _ in range(99)])
    low, high = sims.min(0) - 1e-9, sims.max(0) + 1e-9
    out = {"n": len(p)}
    for i, name in enumerate("FGK"):
        bad = (seen[i] < low[i]) | (seen[i] > high[i])
        out[name] = bad.mean()
        out[name + "_from"], out[name + "_to"] = (r[bad][0], r[bad][-1]) if bad.any() else (np.nan, np.nan)
        out[name + "_side"] = "" if not bad.any() else "above" if (seen[i] > high[i]).sum() >= (seen[i] < low[i]).sum() else "below"
    ordered = np.sort(sims, 0)
    leaves = ((sims < ordered[1] - 1e-9) & (sims == ordered[0])) | ((sims > ordered[-2] + 1e-9) & (sims == ordered[-1]))
    out["null"] = leaves.any(axis=(1, 2)).mean()
    return out


# ---- spines ----------------------------------------------------------------------------------------------
def spines(t):
    """Spines of one stack, from the notes in the tags of its synapses on spines.

    "comparte espina asym 157" (also "comparte cabeza", "comparte asym", "compate") says that a synapse shares its spine
    with another; "dos cabezas 45" and "tres cabezas 45, 46" that the spine has more heads, with synapses 45 and 46 on
    them; "fuera cf" that the partner is outside the counting frame. As in Supplementary file 1I, the heads of one
    spine count apart for the number of synapses and together for the number of heads."""
    on = t[t["spine"] == "spine"]
    kind, tags = dict(zip(on["number"], on["type"])), dict(zip(on["number"], on["tags"]))

    def groups(patterns):
        parent, flagged = {n: n for n in kind}, set()

        def root(n):
            while parent[n] != n:
                n = parent[n]
            return n
        for n, tag in tags.items():
            for part in str(tag).split(";"):
                if re.search(patterns, part):
                    flagged.add(n)
                    for other in map(float, re.findall(r"\d+", part)):
                        if other in parent:
                            parent[root(other)] = root(n)
        out = {}
        for n in kind:
            out.setdefault(root(n), []).append(n)
        return list(out.values()), flagged
    shared, flag_s = groups(r"compa")
    whole, _ = groups(r"compa|cabezas")
    _, flag_h = groups(r"cabezas")
    multi = [g for g in shared if len(g) > 1 or flag_s & set(g)]
    single = [g for g in shared if g not in multi]
    return {"spines": len(shared), "several synapses": len(multi), "single AS": sum(kind[g[0]] == "AS" for g in single),
            "single SS": sum(kind[g[0]] == "SS" for g in single), "spines (heads joined)": len(whole),
            "several heads": sum(bool(flag_h & set(g)) for g in whole)}
E
cp entries/montero-crespo-2020/ca1.py /dev/null; date -u
```

```
## Categorical palette

Both modes are selected. The dark column is the same eight hues stepped for the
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
Sun Dec 27 21:33:45 UTC 2026
```

**Agent**

Now the notebook's code cells, one section per testable claim. I'll run them against cached tables first and write the conclusions from the printed numbers.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > code.txt <<'E'
#%% code
import time
import zlib
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from scipy.spatial import cKDTree

import ca1
from ca1 import AREA, CASES, FULL, LAYERS, LINEAR, P_SUBJECT, P_SYNAPSE, PRINTED, SHAPES, ZFAC

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 300)
pd.set_option("display.float_format", "{:.5g}".format)
PAPER = "montero-crespo-2020"
started = time.time()
#%% code LOAD
books = ca1.read_books()
seg_names = [(ca1.D1, n) for n in ca1.listing(ca1.D1) if n.endswith(".seg") and ("/PyrSup/" in n or "AB3_Rad_Stack4/" in n)]
segs = ca1.read_segs(ca1.D1, [n for _, n in seg_names])
segs.update(ca1.read_segs(ca1.D2, [n for n in ca1.listing(ca1.D2) if n.endswith("AB2-mCA1-Or-S2.seg")]))
T = ca1.synapses(books, segs)
V = ca1.frame_volumes()
G = ca1.geometries()
print(f"63 stacks loaded in {time.time() - started:.0f} s; {len(T)} synapses")
#%% code sanity
STK = ["layer", "case", "stk"]
stacks = T.groupby(STK).agg(AS=("type", lambda x: (x == "AS").sum()), SS=("type", lambda x: (x == "SS").sum()),
                            flagged=("cf", lambda x: x.notna().all()), in_frame=("cf", lambda x: (x == 1).sum()),
                            with_SAS=("area", "count"), with_shape=("shape", "count"), with_target=("target", "count"))
print("Stacks per layer and case (the paper has 3 in each of 25):")
print(stacks.groupby(["layer", "case"]).size().unstack().reindex(index=LAYERS, columns=CASES).fillna(0).astype(int).to_string())
print("\nPer layer: stacks, synapses held, stacks with counting frame flags, synapses with SAS, shape and target:")
print(stacks.groupby("layer").agg(stacks=("AS", "size"), AS=("AS", "sum"), SS=("SS", "sum"), flagged_stacks=("flagged", "sum"),
      in_frame=("in_frame", "sum"), with_SAS=("with_SAS", "sum"), with_shape=("with_shape", "sum"), with_target=("with_target", "sum")).reindex(LAYERS).to_string())
print("\nRanges (uncorrected, nm, square nm, cubic nm):")
print(T[["area_raw", "perimeter_raw", "curvature", "junction_surface", "junction_volume", "x", "y", "z"]].astype(float).describe().loc[["count", "min", "50%", "max"]].to_string())
print("\nSynapses in the frame without a measured SAS, SO, dSP, sSP and SLM:", int(T[(T.cf == 1) & T.area.isna() & (T.layer != "SR")].shape[0]))
#%% code sanity
# Are the deposited values corrected for shrinkage? Per case, against the printed ones.
vol = V[~V.spatial].groupby(["layer", "case"]).inside.sum()
print("Counting frame volume summed over cases, um3, from the .txt files (Table 1 prints SO 5,878, dSP 5,486, SLM 5,295 without correction):")
print(vol.groupby("layer").sum().round(0).to_string())
share = (PRINTED.volume / (vol / (AREA * ZFAC))).dropna()
print("\nPrinted volume over the .txt volume corrected for shrinkage (what is left is the artifact factor; the paper gives 0.8 to 1):")
print(share.unstack().round(3).to_string())
means = T[(T.cf == 1) & (T.layer != "SR")].groupby(["layer", "case", "type"])[["area", "perimeter", "curvature"]].mean().unstack("type")
print("\nMean SAS measures per case after division by 0.933 and 0.966 (Supplementary files 1P to 1T, e.g. dSP AB1: AS 92,722.75, 1,453.48, 0.045; SS 67,643.28, 1,236.47, 0.041):")
print(means.to_string())
#%% code sanity
# The counting frame of stratum radiatum: rule checked against the files' flags, then applied.
SPACE = ["left", "right", "top", "bottom", "front", "back"]
margins = V[~V.spatial][SPACE].median()
frames = {ca1.key(n): ca1.frame_margins(f) for n, (_, f) in segs.items()}
def depth(k):
    return np.ptp(G[k][0][2])
agree = []
for k, m in frames.items():
    if k[0] == "SO":
        continue
    t = T[(T.layer == k[0]) & (T.case == k[1]) & (T.stk == k[2])]
    if t.left.isna().all():
        continue
    kept = ca1.in_frame(t, depth(k), m)
    agree.append((*k, int((t.cf == 1).sum()), int(kept.sum()), np.mean(kept == (t.cf == 1).to_numpy())))
agree = pd.DataFrame(agree, columns=[*STK, "flagged", "by the rule", "agreement"])
print("Inclusion rule against the files' flags, stacks with both:")
print(agree.to_string(index=False), "\nmean agreement", round(agree.agreement.mean(), 3))
known = V[~V.spatial].set_index(STK)
ratio = [ca1.frame_volume(depth(k), known.loc[k]) / known.loc[k].inside for k in known.index]
print(f"Frame volume by formula over the files' own, 45 stacks: {min(ratio):.3f} to {max(ratio):.3f}")
print("\nMargins used for the stratum radiatum stacks without a frame (medians of the 45):", margins.to_dict())
T["inside"], T["own_frame"] = T.cf == 1, False
volume = {k: known.loc[k].inside for k in known.index}
for k, m in frames.items():
    if k[0] in ("sSP", "SR"):
        volume[k] = ca1.frame_volume(depth(k), m)
for k, t in T[T.layer == "SR"].groupby(STK):
    if t.cf.isna().all() and t.left.notna().any():
        T.loc[t.index, "inside"] = ca1.in_frame(t, depth(k), margins)
        T.loc[t.index, "own_frame"] = True
        volume[k] = ca1.frame_volume(depth(k), margins)
sr = T[T.layer == "SR"].groupby(["case", "stk", "type"]).agg(held=("inside", "size"), inside=("inside", "sum")).unstack("type")
print("\nStratum radiatum, synapses held and inside the frame (AB3 S4 by its own flags; AB2 S4 has neither flags nor distances, so none):")
print(sr.to_string())
no_frame = ("SR", "AB2", "S4")
D = T[T.inside].copy()          # synapses in a counting frame
M = D[D.area.notna() & (D.layer != "SR")]   # with SAS; stratum radiatum has them in 2 of 9 stacks and is left out

def subject(table, column, by):
    """Mean over each subject's synapses, subjects as rows."""
    return table.groupby(["case", *by])[column].mean().unstack(by) if by else table.groupby("case")[column].mean()

def within(measured, expected, tolerance):
    return bool(abs(measured - expected) <= tolerance)

def compare(rows):
    """Print measured and expected values with their tolerance."""
    out = pd.DataFrame([(n, m, e, t, within(m, e, t)) for n, m, e, t in rows], columns=["quantity", "measured", "expected", "tolerance", "within"])
    print(out.to_string(index=False))

def pairs(layer_values):
    """One-way ANOVA across layers with Tukey tests; prints the pairs below 0.05."""
    p, t = ca1.anova(layer_values)
    low = {k: v for k, v in t.items() if v[1] < P_SUBJECT}
    print(f"  ANOVA p = {p:.4g}; Tukey pairs below 0.05:", {f"{a}-{b}": f"{d:.4g} (p = {q:.4g})" for (a, b), (d, q) in low.items()} or "none",
          "; smallest Tukey p", f"{min(q for _, q in t.values()):.4g}" if t else "")
    return p, t

def two_by_two(a, b, groups_a, groups_b=None):
    """Counts (in, out) for two groups; share in each, chi-squared p, and p with Yates' correction."""
    table = np.array([a, b])
    return table[0, 0] / table[0].sum(), table[1, 0] / table[1].sum(), ca1.chi2(table), ca1.chi2(table, True)
#%% code sanity finding-volume-missing
# What each dataset leaves out, counted from the tables.
held = T.groupby(["layer", "case"]).size()
print("Case and layer pairs of the paper in neither dataset:", [k for k in PRINTED.index if k not in held.index])
print("SR stacks with SAS measures:", [k for k, v in stacks.loc[["SR"]].with_SAS.items() if v], "of", len(stacks.loc["SR"]))
print("SR stacks with a counting frame:", [k for k, v in stacks.loc[["SR"]].flagged.items() if v])
print("Synapses with a target or shape tag in 6HRE-F2Y spreadsheets:", int(T[T.layer.isin(["sSP", "SR"])][["shape", "target"]].notna().sum().sum()))
#%% code finding-duplicate-spatial-file
# SO AB2 S2: its -Spatial files are those of S1.
import hashlib
P = "CA1_SO/AB2/AB2-mCA1-Or-S{0}/AB2-mCA1-Or-S{0}"
for ext in ("-Spatial.xls", "-Spatial.txt", ".xls"):
    print(ext, *[f"S{s}: {hashlib.md5(ca1.read(ca1.D2, P.format(s) + ext)).hexdigest()}" for s in (1, 2)])
for s in (1, 2):
    print(f"S{s}: rows in .xls", len(ca1._sheet(books[P.format(s) + ".xls"]["SAS"])), ", rows in -Spatial.xls", len(ca1._sheet(books[P.format(s) + "-Spatial.xls"]["SAS"])))
print("Stack named in S2's -Spatial.txt:", V[(V.layer == "SO") & (V.case == "AB2") & (V.stk == "S2") & V.spatial].named.item())
#%% code finding-stale-sas-type
# The Synapse column of the SAS sheets keeps the class a synapse had before it was reclassified.
stale = T[T.sas_label.notna() & (T.sas_label.str[0].str.upper() != T.type.str[0])]
print("From the spreadsheets read (SR AB3 S4):", stale.groupby(STK).size().to_dict())
count, total = {}, {}
for n, b in books.items():
    if "/PyrSup/" in n:
        now = pd.concat([ca1._sheet(d) for k, d in b.items() if k != "SAS" and len(d) > 1]).Name
        s = ca1._sheet(b["SAS"])
        now = dict(zip(ca1._number(now), now))
        old = [(x, now[i]) for i, x in zip(ca1._number(s.Synapse), s.Synapse) if i in now and now[i] != x]
        count[ca1.key(n)[1:]], total[ca1.key(n)[1:]] = len(old), sum(str(v).startswith("Sym") for v in now.values())
        if len(count) == 1:
            print("Examples, AB1 S1 (SAS sheet, current sheet):", old[:3])
print("sSP, stale labels per stack:", count, "\nsSP, symmetric synapses per stack:", total)
#%% code finding-ssp-columns
# Superficial pyramidal spreadsheets without perimeter and area ratio, and without the synapses outside the frame.
for n, b in books.items():
    if "/PyrSup/" in n:
        s = ca1._sheet(b["SAS"])
        k = ca1.key(n)
        print(k[1:], "perimeter column:", "Perimeter" in s, "; SAS rows", len(s), "; synapses in the .seg", int(stacks.loc[k][["AS", "SS"]].sum()))
#%% code claim:link-per-case-counts
rows = []
for (l, c), t in D.groupby(["layer", "case"]):
    a, s = (t.type == "AS").sum(), (t.type == "SS").sum()
    rows.append((l, c, a, PRINTED.AS[l, c], s, PRINTED.SS[l, c], bool(t.own_frame.any())))
link = pd.DataFrame(rows, columns=["layer", "case", "AS", "AS printed", "SS", "SS printed", "frame made here"])
link["AS off"], link["SS off"] = link.AS / link["AS printed"] - 1, link.SS / link["SS printed"] - 1
link["exact"] = (link.AS == link["AS printed"]) & (link.SS == link["SS printed"])
link["within 10%"] = (link["AS off"].abs() <= .1) & (link["SS off"].abs() <= .1)
print(link.to_string(index=False))
print("exact", link.exact.sum(), "; both counts within 10%", link["within 10%"].sum(), "; of", len(link), "held and 25 in the paper")
r = T[T.layer == "SR"].groupby(["case", "type"]).size().unstack()
print("SR, share of SS over every synapse held:", (r.SS / r.sum(axis=1)).round(4).to_dict(), "; printed", {c: round(PRINTED.SS["SR", c] / (PRINTED.AS["SR", c] + PRINTED.SS["SR", c]), 4) for c in r.index})
#%% code claim:density-overall
counts = D.groupby(STK).size()
a = pd.Series({k: counts[k] / (volume[k] / (AREA * ZFAC)) for k in counts.index}).rename_axis(STK)
raw = pd.Series({k: counts[k] / volume[k] for k in counts.index}).rename_axis(STK)
density_a = a.groupby(["layer", "case"]).mean()
density_raw = raw.groupby(["layer", "case"]).mean()
pooled = D[~D.own_frame & (D.layer != "SR")].groupby(["layer", "case"]).size()
density_b = pooled / PRINTED.volume.reindex(pooled.index)
table = pd.DataFrame({"(a) deposited volumes": density_a, "(b) printed volumes": density_b, "uncorrected": density_raw, "printed": PRINTED.density}).dropna(how="all")
print(table.loc[density_a.index].to_string())
layer = table.loc[density_a.index].groupby("layer").agg(["mean", "std"]).reindex(LAYERS)
print("\nLayer means and SD over subjects:\n", layer.to_string())
compare([("(a), five layers", density_a.groupby("layer").mean().mean(), .67, .067),
         ("(b), four layers (no SR)", density_b.groupby("layer").mean().mean(), .67, .067),
         ("(b), with SR from (a)", pd.concat([density_b.groupby("layer").mean(), density_a.groupby("layer").mean()[["SR"]]]).mean(), .67, .067),
         ("uncorrected, against 0.70", density_raw.groupby("layer").mean().mean(), .70, .07)])
print("Printed densities of the same cases and layers, mean of five layers:", round(PRINTED.density.reindex(density_a.index).groupby("layer").mean().mean(), 3))
#%% code claim:fig2a-density-by-layer
for name, d in (("(a) deposited volumes", density_a), ("(b) printed volumes, no SR", density_b), ("printed values, same cases and layers", PRINTED.density.reindex(density_a.index))):
    print(name, {l: round(d[l].mean(), 3) for l in LAYERS if l in d.index.get_level_values(0)})
    pairs({l: d[l].to_numpy() for l in LAYERS if l in d.index.get_level_values(0)})
m = density_b.groupby("layer").mean()
compare([("(b) sSP, 3 cases", m.sSP, .99, .099), ("(b) SO", m.SO, .45, .045), ("(b) SLM", m.SLM, .52, .052)])
m = density_a.groupby("layer").mean()
compare([("(a) sSP, 3 cases", m.sSP, .99, .099), ("(a) SO", m.SO, .45, .045), ("(a) SLM", m.SLM, .52, .052)])
print("Printed mean density of sSP in AB1, AB2 and AB3:", round(PRINTED.density["sSP"][["AB1", "AB2", "AB3"]].mean(), 3))
#%% code claim:fig2b-intersynaptic-distance
near = []
for k, t in T[T.x.notna()].groupby(STK):
    p = t[["x", "y", "z"]].to_numpy(float)
    d = cKDTree(p).query(p, k=2)[0][:, 1]
    row = dict(zip(STK, k)) | {"(a) all": d.mean()}
    for name, i in (("frame", t.inside.to_numpy(bool)), ("spatial frame", (t.cf_spatial == 1).to_numpy())):
        if i.sum() > 5:
            row[f"(b) {name}"] = d[i].mean()
            row[f"(c) {name}"] = cKDTree(p[i]).query(p[i], k=2)[0][:, 1].mean()
    near.append(row)
near = pd.DataFrame(near).set_index(STK) / LINEAR
distance = near.groupby(["layer", "case"]).mean()
print(distance.join(PRINTED.distance.rename("printed")).reindex(density_a.index).to_string())
for c in distance:
    v = {l: distance[c][l].dropna().to_numpy() for l in LAYERS if distance[c].reindex([l], level=0).notna().any()}
    print("\n" + c, {l: round(x.mean(), 1) for l, x in v.items()})
    pairs(v)
    if "sSP" in v:
        compare([("sSP", v["sSP"].mean(), 604, 60.4), ("SO", v["SO"].mean(), 742.81, 74.3)])
print("\nPrinted values, same cases and layers:")
pairs({l: PRINTED.distance.reindex(distance.index)[l].to_numpy() for l in LAYERS})
#%% code finding-distance-correction
# The printed distances against those of the deposited coordinates, in the frame of the -Spatial files.
k = distance["(c) spatial frame"].dropna().index.drop(("SO", "AB2"))
q = distance["(c) spatial frame"][k] * LINEAR / PRINTED.distance[k]
print(f"Uncorrected distance over the printed 'corrected' one, {len(q)} case and layer pairs: mean {q.mean():.4f}, {q.min():.4f} to {q.max():.4f}; corrected (divided by 0.966) over printed: mean {(q / LINEAR).mean():.4f}")
#%% code claim:density-distance-correlation
stack_density = pd.concat([a.rename("density"), near["(a) all"].rename("distance")], axis=1).dropna()
for name, dens in (("(a) deposited volumes", density_a), ("(b) printed volumes", density_b)):
    for c in ("(a) all", "(c) frame"):
        s = pd.concat([dens.rename("density"), distance[c].rename("distance")], axis=1).dropna()
        l = s.groupby("layer").mean()
        print(f"density {name}, distance {c}: subject and layer (n = {len(s)}) R2 = {ca1.r2(s.density, s.distance):.3f}, slope {np.polyfit(s.density, s.distance, 1)[0]:.0f}; layer (n = {len(l)}) R2 = {ca1.r2(l.density, l.distance):.3f}, slope {np.polyfit(l.density, l.distance, 1)[0]:.0f}")
print(f"stack (n = {len(stack_density)}): R2 = {ca1.r2(stack_density.density, stack_density.distance):.3f}, slope {np.polyfit(stack_density.density, stack_density.distance, 1)[0]:.0f}")
print("expected 0.90, tolerance 0.09")
#%% code
INK, SOFT, GRID = "#191919", "#666666", "#e7e7e7"
BLUE, ORANGE = "#257de0", "#f47230"
plt.rcParams.update({"axes.edgecolor": GRID, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "text.color": INK, "axes.spines.top": False, "axes.spines.right": False})
fig, axes = plt.subplots(1, 2, figsize=(9, 3.3), constrained_layout=True)
for ax, held_, printed, title in ((axes[0], density_a, PRINTED.density, "Synaptic density (per cubic micrometre)"), (axes[1], distance["(a) all"], PRINTED.distance, "Distance to nearest synapse (nm)")):
    for i, l in enumerate(LAYERS):
        ax.scatter(np.full(len(printed[l]), i + .14), printed[l], s=34, color=ORANGE, edgecolor="white", linewidth=1, label="printed, 5 cases" if i == 0 else None)
        ax.scatter(np.full(len(held_[l]), i - .14), held_[l], s=34, color=BLUE, edgecolor="white", linewidth=1, label="from the data, reading (a)" if i == 0 else None)
    ax.set_xticks(range(5), LAYERS)
    ax.set_title(title, fontsize=10, loc="left")
    ax.grid(axis="y", color=GRID, linewidth=.8)
    ax.set_axisbelow(True)
axes[1].legend(frameon=False, fontsize=8)
plt.show()
print("plotted range: density", round(min(density_a.min(), PRINTED.density.min()), 2), "to", round(max(density_a.max(), PRINTED.density.max()), 2), "; distance", round(distance["(a) all"].min()), "to", round(max(distance["(a) all"].max(), PRINTED.distance.max())))
#%% code claim:figs2-1-random-distribution
jobs, sub, labels, skipped = [], [], [], []
for k, t in T[T.x.notna()].groupby(STK):
    bounds, box = G[k]
    if box is None and t.left.notna().any():
        box = ca1.box_from_distances(t, depth(k))
    if box is None:
        skipped.append(k)
        continue
    p = t[["x", "y", "z"]].to_numpy(float)
    ok = ((p > box[:, 0]) & (p < box[:, 1])).all(1)
    jobs.append((p[ok], box))
    labels.append((*k, len(p), int(ok.sum())))
    i = (t.cf_spatial == 1).to_numpy()
    if i.sum() > 20:
        m = V[V.spatial].set_index(STK).loc[k]
        b = np.array([[bounds[0, 0] + m.left, bounds[0, 1] - m.right], [bounds[1, 0] + m.top, bounds[1, 1] - m.bottom], [bounds[2, 0] + m.front, bounds[2, 1] - m.back]])
        q = p[i]
        sub.append((*k, q[((q > b[:, 0]) & (q < b[:, 1])).all(1)], b))
seed = zlib.crc32(f"{PAPER}/figs2-1-random-distribution".encode())
with ProcessPoolExecutor(4) as pool:
    results = {s: list(pool.map(ca1.csr_test, [(p, b, seed + s + i) for i, (p, b) in enumerate(jobs)])) for s in (0, 1000, 2000, 3000, 4000)}
    framed = list(pool.map(ca1.csr_test, [(p, b, seed + 500 + i) for i, (*_, p, b) in enumerate(sub)]))
def verdict(res, keys):
    r = pd.DataFrame(res)
    r["inside"] = (r[list("FGK")] == 0).all(axis=1)
    r[STK] = [k[:3] for k in keys]
    return r
main = verdict(results[0], labels)
print("Stacks without a usable box:", skipped, "; synapses in the boxes:", sum(l[4] for l in labels), "of", sum(l[3] for l in labels))
def summary(r):
    return r.groupby("layer").agg(stacks=("inside", "size"), all_three_inside=("inside", "sum"), F=("F", lambda x: (x == 0).sum()), G=("G", lambda x: (x == 0).sum()), K=("K", lambda x: (x == 0).sum()), null_leaves=("null", "mean")).reindex(LAYERS)
print("\nStacks whose functions stay inside the envelope at all 128 distances, claim's seed:\n", summary(main).to_string())
print("\nShare of stacks inside per layer, five seeds:")
print(pd.DataFrame({s: verdict(r, labels).groupby("layer").inside.mean() for s, r in results.items()}).reindex(LAYERS).to_string())
print("\nCounting frame of the -Spatial files (SO, dSP, SLM):\n", summary(verdict(framed, sub)).dropna().to_string())
out = main[~main.inside]
print("\nExcursions: share of distances outside, their range in nm, and side")
print(out[STK + ["n"] + [c + s for c in "FGK" for s in ("", "_from", "_to", "_side")]].to_string(index=False))
#%% code claim:fig2c-as-ss-ratio claim:fig2c-ss-more-in-slm claim:fig2c-as-lower-in-dsp
N = D.groupby(["layer", "type"]).size().unstack().reindex(LAYERS)
percent = 100 * N.SS / N.sum(axis=1)
printed_all = PRINTED.groupby("layer")[["AS", "SS"]].sum()
same = PRINTED.reindex(D.groupby(["layer", "case"]).size().index).groupby("layer")[["AS", "SS"]].sum()
print(N.assign(percent_SS=percent, printed_all_cases=100 * printed_all.SS / printed_all.sum(axis=1), printed_same_cases=100 * same.SS / same.sum(axis=1)).to_string())
print("Per case, % SS:\n", D.groupby(["layer", "case", "type"]).size().unstack().pipe(lambda x: 100 * x.SS / x.sum(axis=1)).unstack().reindex(LAYERS).to_string())
compare([("all layers", 100 * N.SS.sum() / N.to_numpy().sum(), 5.87, .587), ("SO", percent.SO, 5.90, .59), ("dSP", percent.dSP, 6.80, .68), ("sSP (3 cases)", percent.sSP, 3.64, .364), ("SR (3 cases, frame made here)", percent.SR, 4.29, .429), ("SLM", percent.SLM, 10.76, 1.076)])
print("5 x 2 chi-squared p =", ca1.chi2(N), "; without SR p =", ca1.chi2(N.drop("SR")))
print("\nSLM against each layer, dSP against each layer (share of SS, p, Yates p):")
for x in ("SLM", "dSP"):
    for l in LAYERS:
        if l != x:
            print(" ", x, l, *["%.4g" % v for v in two_by_two(N.loc[x, ["SS", "AS"]], N.loc[l, ["SS", "AS"]], None)])
every = T[T.layer == "SR"].type.value_counts()
print("SR with every synapse held, no frame: % SS", 100 * every.SS / every.sum(), "; dSP against it p =", ca1.chi2([N.loc["dSP", ["SS", "AS"]], [every.SS, every.AS]]))
#%% code claim:synapse-counts-context
print("Synapses held:", len(T), "; in a counting frame:", len(D), D.type.value_counts().to_dict())
k = D.groupby(["layer", "case"]).size().index
print("Printed counts for the case and layer pairs held:", PRINTED.loc[k][["AS", "SS"]].sum().to_dict(), "; for all 25:", PRINTED[["AS", "SS"]].sum().to_dict())
#%% code finding-dsp-ss-targets
KIND = ["AS spine", "AS shaft", "SS shaft", "SS spine"]
Q = D[D.target.notna()].copy()
Q["kind"] = Q.type + " " + Q.spine
printed_b = pd.DataFrame({"SO": [1359, 259, 150, 9], "dSP": [1788, 202, 176, 37], "SLM": [760, 300, 247, 31]}, index=KIND).T
W = Q.groupby(["layer", "kind"]).size().unstack().reindex(index=FULL, columns=KIND)
print("Synapses by target, from the tags:\n", W.to_string(), "\nSupplementary file 1B:\n", printed_b.to_string())
x = Q[(Q.layer == "dSP") & (Q.kind == "SS shaft")]
print("dSP, SS on shafts by case (Supplementary file 1V: 27, 44, 32, 38, 35):", x.groupby("case").size().to_dict(), "; AB2 by stack:", x[x.case == "AB2"].groupby("stk").size().to_dict())
print("Target tags held in sSP and SR:", int(T[T.layer.isin(["sSP", "SR"])].target.notna().sum()))
#%% code claim:sup1b-most-synapses-on-spines claim:sup1b-spiny-over-aspiny-shafts claim:fig5-axospinous-as-most-abundant claim:sup1c-axodendritic-more-in-slm claim:sup1d-so-against-dsp
total = W.sum(axis=1)
shaft = 100 * W[["AS shaft", "SS shaft"]].sum(axis=1) / total
print("% of synapses on shafts:\n", shaft.to_string())
pooled3, print3 = W.sum(), printed_b.sum()
print(f"three layers pooled {100 * pooled3[['AS shaft', 'SS shaft']].sum() / pooled3.sum():.2f}; Supplementary file 1B for the same three layers {100 * print3[['AS shaft', 'SS shaft']].sum() / print3.sum():.2f}; for all five 20.90 (tolerance 2.09). SLM expected 40.88 (tolerance 4.088)")
print("\nPer case, % on shafts:\n", (100 * Q.assign(s=Q.spine == "shaft").groupby(["layer", "case"]).s.mean()).unstack().to_string())
S2 = Q[Q.spine == "shaft"].groupby(["layer", "target"]).size().unstack().reindex(FULL)
print("\nShaft type, AS and SS together:\n", S2.to_string())
print("(a) shaft type by layer p =", ca1.chi2(S2), "; (b) against equal numbers", {l: float("%.3g" % stats.chisquare(S2.loc[l]).pvalue) for l in FULL})
print("\n% by type and target, per layer and pooled over the three:\n", (100 * W.div(total, axis=0)).to_string())
compare([(k, 100 * pooled3[k] / pooled3.sum(), e, .1 * e) for k, e in zip(KIND, (78.04, 11.44, 9.46, 1.06))])
print("Supplementary file 1B, same three layers:", (100 * print3 / print3.sum()).round(2).to_dict())
print("\nLayer by target type p =", ca1.chi2(W))
for kind in KIND:
    for x, y in (("SLM", "SO"), ("SLM", "dSP"), ("SO", "dSP")):
        r = two_by_two([W.loc[x, kind], total[x] - W.loc[x, kind]], [W.loc[y, kind], total[y] - W.loc[y, kind]], None)
        print(f"  {kind}, {x} against {y}: {100 * r[0]:.2f}% and {100 * r[1]:.2f}%, p = {r[2]:.3g} (Yates {r[3]:.3g})")
#%% code claim:fig4l-as-prefer-spines claim:fig4m-ss-prefer-shafts claim:as-shaft-preference-by-layer claim:target-association claim:shaft-types-as-ss
H = Q.groupby(["layer", "type", "target"]).size().unstack().reindex(columns=["head", "neck", "spiny", "aspiny"]).fillna(0)
print(H.to_string())
AS, SS = H.xs("AS", level="type").reindex(FULL), H.xs("SS", level="type").reindex(FULL)
f = lambda x: 100 * x[["spiny", "aspiny"]].sum(axis=1) / x.sum(axis=1)
print("\n% of AS on shafts", f(AS).round(2).to_dict(), "pooled", round(f(AS.sum().to_frame().T).item(), 2), "; expected all layers 12.78, SLM 28.30 (2.83)")
print("  Supplementary file 1H, same three layers pooled:", round(100 * (259 + 202 + 300) / (1618 + 1990 + 1060), 2))
print("% of axospinous AS on the head", (100 * AS["head"] / (AS["head"] + AS["neck"])).round(3).to_dict())
print("% of SS on spines", (100 - f(SS)).round(2).to_dict(), "pooled", round(100 - f(SS.sum().to_frame().T).item(), 2), "; expected all layers 10.07 (1.007); Supplementary file 1H, same layers", round(100 * (9 + 37 + 31) / (159 + 213 + 278), 2))
print("% of axospinous SS on the head, pooled", round(100 * SS["head"].sum() / (SS["head"] + SS["neck"]).sum(), 2), "; expected 82 (8.2)")
print("\nTests per layer, SS and AS by target (share of SS on shafts, share of AS on shafts, p, Yates p):")
for l in FULL:
    s, a_ = SS.loc[l], AS.loc[l]
    sp = lambda x: x["head"] + x["neck"]
    for name, i, j in (("spine or shaft", lambda x: x.spiny + x.aspiny, sp), ("spine or spiny shaft", lambda x: x.spiny, sp), ("spine or aspiny shaft", lambda x: x.aspiny, sp),
                       ("spiny shaft or any other", lambda x: x.spiny, lambda x: x.sum() - x.spiny), ("aspiny shaft or any other", lambda x: x.aspiny, lambda x: x.sum() - x.aspiny)):
        r = two_by_two([i(s), j(s)], [i(a_), j(a_)], None)
        print(f"  {l:4s}{name:27s} {r[0]:.3f} {r[1]:.3f} p = {r[2]:.3g} (Yates {r[3]:.3g})")
print("\nFirst reading, % SS among the synapses on each shaft type:")
print(pd.DataFrame({"spiny": 100 * SS.spiny / (SS.spiny + AS.spiny), "aspiny": 100 * SS.aspiny / (SS.aspiny + AS.aspiny)}).to_string())
print("Second reading, % of each type's shaft synapses that are on spiny shafts:")
print(pd.DataFrame({"AS": 100 * AS.spiny / (AS.spiny + AS.aspiny), "SS": 100 * SS.spiny / (SS.spiny + SS.aspiny)}).to_string())
#%% code claim:figs5-1c-multisynaptic-spines
sp = pd.DataFrame([dict(zip(STK, k)) | ca1.spines(t) for k, t in D[D.layer.isin(FULL)].groupby(STK)])
tot = sp.groupby("layer").sum(numeric_only=True).reindex(FULL)
tot.loc["three layers"] = tot.sum()
tot["% several synapses"] = 100 * tot["several synapses"] / tot["spines"]
tot["% several heads"] = 100 * tot["several heads"] / tot["spines (heads joined)"]
tot["% single SS"] = 100 * tot["single SS"] / tot["spines"]
print(tot.to_string())
print("Supplementary file 1I: several synapses SO 15 of 1,353, dSP 42 of 1,782, SLM 37 of 754, three layers", round(100 * 94 / 3889, 2), "%; several heads SO 13 of 1,340, dSP 35 of 1,778, SLM 2 of 754,", round(100 * 50 / 3872, 2), "%")
print("Expected over five layers 2.11 (0.211) and 1.39 (0.139)")
print("Spines with several synapses or heads, per case:\n", sp.groupby(["layer", "case"])[["several synapses", "several heads"]].sum().unstack().to_string())
#%% code claim:fig2ef-macular-most claim:fig2e-complex-as-in-slm claim:figs2-2e-slm-complex-on-shafts claim:fig2f-ss-shapes-same-across-layers claim:horseshoe-more-in-ss
Z = D[D["shape"].notna() & D.layer.isin(FULL)]
print("Synapses in the frame without one shape tag (left out):", int((D.layer.isin(FULL) & D["shape"].isna()).sum()), "of", int(D.layer.isin(FULL).sum()))
C = Z.groupby(["type", "layer", "shape"]).size().unstack().reindex(columns=SHAPES).fillna(0)
C = C.reindex(pd.MultiIndex.from_product([["AS", "SS"], FULL]))
print(C.assign(**{f"% {s}": 100 * C[s] / C.sum(axis=1) for s in SHAPES}).to_string())
pa, ps = C.loc["AS"].sum(), C.loc["SS"].sum()
compare([("macular AS", 100 * pa.macular / pa.sum(), 85.95, 8.6), ("macular SS", 100 * ps.macular / ps.sum(), 80.55, 8.1), ("perforated AS", 100 * pa.perforated / pa.sum(), 8.13, .813), ("horseshoe SS", 100 * ps.horseshoe / ps.sum(), 11.94, 1.194)])
print("Supplementary file 1J, same three layers: macular AS", round(100 * (2280 + 3294 + 2160) / 9119, 2), "SS", round(100 * (133 + 215 + 258) / 763, 2), "; perforated AS", round(100 * (250 + 357 + 222) / 9119, 2), "; horseshoe SS", round(100 * (22 + 39 + 37) / 763, 2))
def pick(row, s):
    return [row[s], row.sum() - row[s]]
print("\nAS, SLM against the other layers (share in SLM, in the other, p, Yates p):")
for l in ("SO", "dSP"):
    x, y = C.loc["AS", "SLM"], C.loc["AS", l]
    print("  complex", l, *["%.4g" % v for v in two_by_two(pick(x, "macular")[::-1], pick(y, "macular")[::-1], None)], "; horseshoe", *["%.4g" % v for v in two_by_two(pick(x, "horseshoe"), pick(y, "horseshoe"), None)])
print("\nComplex shapes among AS on shafts and on spines (shares, p, Yates p):")
for l in FULL:
    q = Z[(Z.layer == l) & (Z.type == "AS") & Z.spine.notna()]
    n = q.assign(c=q["shape"] != "macular").groupby("spine").c.agg(["sum", "size"])
    print(" ", l, *["%.4g" % v for v in two_by_two(*[[n.loc[s, "sum"], n.loc[s, "size"] - n.loc[s, "sum"]] for s in ("shaft", "spine")], None)], "; n", n["size"].to_dict())
print("\nSS shapes, three layers by four shapes p =", ca1.chi2(C.loc["SS"]))
print("  pairwise smallest p:", min((ca1.chi2([pick(C.loc["SS", i], s), pick(C.loc["SS", j], s)]), i, j, s) for i, j in combinations(FULL, 2) for s in SHAPES))
print("\nShares of each shape in SS and in AS, per layer (p, Yates p):")
for l in FULL:
    print(" ", l, {s: [float("%.3g" % v) for v in two_by_two(pick(C.loc["SS", l], s), pick(C.loc["AS", l], s), None)] for s in SHAPES})
#%% code claim:ab4-perforated-as
cs = Z[Z.type == "AS"].groupby(["layer", "case", "shape"]).size().unstack().reindex(columns=SHAPES).fillna(0)
print((100 * cs.div(cs.sum(axis=1), axis=0)).to_string())
print("macular is the largest group in every case and layer, AS:", bool((cs.idxmax(axis=1) == "macular").all()), "; SS:", bool((Z[Z.type == "SS"].groupby(["layer", "case", "shape"]).size().unstack().fillna(0).idxmax(axis=1) == "macular").all()))
hits = {"(a)": 0, "(b)": 0}
for l in FULL:
    for c in CASES:
        if c != "AB4":
            x, y = cs.loc[l, "AB4"], cs.loc[l, c]
            ra, rb = two_by_two(pick(x, "perforated"), pick(y, "perforated"), None), two_by_two(pick(x, "macular")[::-1], pick(y, "macular")[::-1], None)
            hits["(a)"] += ra[2] < P_SYNAPSE and ra[0] > ra[1]
            hits["(b)"] += rb[2] < P_SYNAPSE and rb[0] > rb[1]
            print(f"  {l} AB4 against {c}: (a) perforated {100 * ra[0]:.1f}% and {100 * ra[1]:.1f}%, p = {ra[2]:.3g}; (b) non-macular {100 * rb[0]:.1f}% and {100 * rb[1]:.1f}%, p = {rb[2]:.3g}")
print("significant at 0.001 of 12:", hits)
#%% code claim:fig6a-as-larger-than-ss claim:fig6a-as-ss-area-by-layer claim:size-same-across-layers claim:perimeter-as-ss-no-difference
SIZE = ["SO", "dSP", "sSP", "SLM"]
whole = {c: subject(M, c, ["type"]) for c in ("area", "perimeter", "curvature")}
print("Subject means over all their synapses (AB4 and M17 have no sSP; no SR):\n", pd.concat(whole, axis=1).to_string())
compare([("SAS area AS", whole["area"].AS.mean(), 89727.65, 8973), ("SAS area SS", whole["area"].SS.mean(), 67236.17, 6724), ("perimeter AS", whole["perimeter"].AS.mean(), 1458.82, 145.9), ("perimeter SS", whole["perimeter"].SS.mean(), 1378.38, 137.8)])
print("over single synapses: area", M.groupby("type").area.mean().round(0).to_dict(), "perimeter", M.groupby("type").perimeter.mean().round(1).to_dict())
for c in ("area", "perimeter"):
    print(f"\n{c}, AS against SS, MW p: all layers {ca1.mw(whole[c].AS, whole[c].SS):.4g};", {l: float("%.4g" % ca1.mw(subject(M[(M.layer == l) & (M.type == 'AS')], c, []), subject(M[(M.layer == l) & (M.type == 'SS')], c, []))) for l in SIZE})
    print(M.groupby(["layer", "type"])[c].mean().unstack().reindex(SIZE).round(1).to_string())
    for ty in ("AS", "SS"):
        print(" across layers,", ty, {l: round(subject(M[(M.layer == l) & (M.type == ty)], c, []).mean(), 1) for l in SIZE})
        pairs({l: subject(M[(M.layer == l) & (M.type == ty)], c, []).to_numpy() for l in SIZE})
#%% code claim:area-perimeter-correlated claim:curvature-weakly-correlated claim:sas-area-tracks-junction-size
groups = {"all": M, "AS": M[M.type == "AS"], "SS": M[M.type == "SS"]}
print("curvature at or below 0 (left out of the logarithmic fit):", int((M.curvature <= 0).sum()), "of", len(M))
for x, y in (("area", "perimeter"), ("area", "curvature"), ("perimeter", "curvature"), ("area", "junction_surface"), ("area", "junction_volume")):
    print(f"{x} and {y}: (a) linear", {k: round(ca1.r2(g[x], g[y]), 3) for k, g in groups.items()}, " (b) logarithms", {k: round(ca1.r2(g[x], g[y], log=True), 3) for k, g in groups.items()})
print("per case, area and perimeter, linear:", {c: round(ca1.r2(g.area, g.perimeter), 3) for c, g in M.groupby("case")})
print("area and junction surface, per layer, linear:", {l: round(ca1.r2(g.area, g.junction_surface), 3) for l, g in M.groupby("layer")})
#%% code claim:size-distribution-skewed claim:fig6b-size-distributions-overlap claim:figs6-1cd-curvature-distribution
def skewed(c):
    r = [(ty, l, len(g), stats.skew(g), g.median() < g.mean()) for ty in ("AS", "SS") for l in [*SIZE, "all"] for g in [M[(M.type == ty) & ((M.layer == l) | (l == "all"))][c]]]
    r = pd.DataFrame(r, columns=["type", "layer", "n", "skewness", "median below mean"])
    print(f"{c}:\n", r.to_string(index=False), "\n  all positive:", bool((r.skewness > 0).all()), "; median below mean in all:", bool(r["median below mean"].all()))
def ks(c):
    r = [("AS and SS, " + l, *stats.ks_2samp(*[M[(M.type == ty) & ((M.layer == l) | (l == "all"))][c] for ty in ("AS", "SS")])[:2]) for l in ["all", *SIZE]]
    r += [(f"{ty}, {i} and {j}", *stats.ks_2samp(*[M[(M.type == ty) & (M.layer == l)][c] for l in (i, j)])[:2]) for ty in ("AS", "SS") for i, j in combinations(SIZE, 2)]
    r = pd.DataFrame(r, columns=["compared", "KS distance", "p"])
    r["p < 0.001"] = r.p < P_SYNAPSE
    print(f"{c}, KS tests over single synapses:\n", r.to_string(index=False), "\n  significant:", int(r["p < 0.001"].sum()), "of", len(r))
    edges = np.linspace(0, M[c].quantile(.995), 31)
    h = {(ty, l): np.histogram(M[(M.type == ty) & ((M.layer == l) | (l == "all"))][c], edges)[0] for ty in ("AS", "SS") for l in [*SIZE, "all"]}
    h = {k: v / v.sum() for k, v in h.items()}
    b = [stats.ks_2samp(h["AS", l], h["SS", l]).pvalue for l in [*SIZE, "all"]] + [stats.ks_2samp(h[ty, i], h[ty, j]).pvalue for ty in ("AS", "SS") for i, j in combinations(SIZE, 2)]
    print("  variant, KS on the relative frequencies of 30 bins: smallest p", round(min(b), 4))
for c in ("area", "curvature"):
    skewed(c)
    ks(c)
one = {l: subject(M[(M.layer == l)], "area", ["type"]) for l in SIZE}
print("per case, KS of AS and SS areas, all layers:", {c: tuple(float("%.3g" % v) for v in stats.ks_2samp(g[g.type == "AS"].area, g[g.type == "SS"].area)[:2]) for c, g in M.groupby("case")})
#%% code
fig, axes = plt.subplots(1, 2, figsize=(9, 3), constrained_layout=True)
for ax, c, top, title in ((axes[0], "area", 4e5, "SAS area (square nm)"), (axes[1], "curvature", .25, "SAS curvature")):
    for ty, color in (("AS", BLUE), ("SS", ORANGE)):
        v = M[M.type == ty][c]
        h, e = np.histogram(v, np.linspace(0, top, 41))
        ax.stairs(100 * h / len(v), e, color=color, linewidth=2, label=ty)
        print(f"{c}, {ty}: {v.min():.4g} to {v.max():.4g}; beyond the axis {int((v > top).sum())} of {len(v)}")
    ax.set_title(title, fontsize=10, loc="left")
    ax.set_ylabel("% of synapses")
    ax.grid(axis="y", color=GRID, linewidth=.8)
    ax.set_axisbelow(True)
axes[0].legend(frameon=False)
plt.show()
#%% code claim:figs6-2-lognormal-fit
from scipy.optimize import curve_fit
def lognormal(x, s, m):
    return stats.lognorm.pdf(x, s, scale=np.exp(m))
def loglogistic(x, al, be, ga):
    return stats.fisk.pdf(x, al, loc=ga, scale=be)
def fits(v, width=10000):
    v = np.asarray(v, float)
    s, m = np.log(v).std(), np.log(v).mean()
    al, ga, be = stats.fisk.fit(v, 2.3, loc=0, scale=np.median(v))
    h, e = np.histogram(v, np.arange(0, v.max() + width, width), density=True)
    x = (e[1:] + e[:-1]) / 2
    ls = curve_fit(lognormal, x, h, (s, m))[0]
    ll = curve_fit(loglogistic, x, h, (al, be, min(ga, 0)), maxfev=20000)[0]
    d = lambda cdf: stats.kstest(v, cdf).statistic
    return {"(a) ML": (s, m, al, be, ga, d(lambda q: stats.lognorm.cdf(q, s, scale=np.exp(m))), d(lambda q: stats.fisk.cdf(q, al, loc=ga, scale=be))),
            "(b) histogram": (*ls, *ll, d(lambda q: stats.lognorm.cdf(q, ls[0], scale=np.exp(ls[1]))), d(lambda q: stats.fisk.cdf(q, ll[0], loc=ll[2], scale=ll[1])))}
rows = [(ty, l, k, *v) for ty in ("AS", "SS") for l in ["all", *SIZE] for k, v in fits(M[(M.type == ty) & ((M.layer == l) | (l == "all"))].area).items()]
fit = pd.DataFrame(rows, columns=["type", "layer", "reading", "sigma", "mu", "alpha", "beta", "gamma", "KS log-normal", "KS log-logistic"])
print(fit.to_string(index=False))
expected = {"AS": (.72, 11.12, 2.35, 63425), "SS": (.74, 10.87, 2.48, 55292)}
tolerance = {"AS": (.072, .1, .235, 6343), "SS": (.074, .1, .248, 5529)}
for k in ("(a) ML", "(b) histogram"):
    print(k)
    r = fit[(fit.layer == "all") & (fit.reading == k)].set_index("type")
    compare([(f"{ty} {n}", r.loc[ty, n], expected[ty][i], tolerance[ty][i]) for ty in ("AS", "SS") for i, n in enumerate(["sigma", "mu", "alpha", "beta"])])
print("Supplementary file 1L, layers, log-normal (sigma, mu): AS SO 0.69 11.12, dSP 0.71 11.18, sSP 0.72 11.12, SLM 0.69 11.18; SS SO 0.71 11.10, dSP 0.68 11.00, sSP 0.85 10.67, SLM 0.61 10.80")
#%% code claim:fig6c-axodendritic-as-larger-only-slm claim:fig6d-axodendritic-ss-larger-only-slm claim:figs6-3cd-curvature-targets
K = M[M.spine.notna()]
for ty in ("AS", "SS"):
    print(f"\n{ty}, subject means, shaft and spine:")
    for c in ("area", "perimeter", "curvature"):
        w = subject(K[K.type == ty], c, ["spine"])
        res = {"all": float("%.4g" % ca1.mw(w.shaft, w.spine))}
        dirs = {"all": (round(w.shaft.mean(), 4), round(w.spine.mean(), 4))}
        for l in FULL:
            v = subject(K[(K.type == ty) & (K.layer == l)], c, ["spine"])
            res[l], dirs[l] = float("%.4g" % ca1.mw(v.shaft, v.spine)), (round(v.shaft.mean(), 4), round(v.spine.mean(), 4), int(v.spine.notna().sum()))
        print(f"  {c}: MW p {res}; means (shaft, spine, subjects with a spine value) {dirs}")
w = {ty: subject(K[K.type == ty], "area", ["spine"]) for ty in ("AS", "SS")}
print(pd.concat(w, axis=1).to_string())
compare([("AS on shafts", w["AS"].shaft.mean(), 117360.02, 11736), ("AS on spines", w["AS"].spine.mean(), 98200.61, 9820), ("SS on shafts", w["SS"].shaft.mean(), 71218.23, 7122), ("SS on spines", w["SS"].spine.mean(), 49044.59, 4904)])
#%% code claim:fig6e-macular-as-smaller claim:fig6f-macular-ss-not-significant claim:shape-size-same-across-layers
X = M[M["shape"].notna()]
def shapes(ty, c, l=None):
    q = X[(X.type == ty) & ((X.layer == l) if l else True)]
    s = subject(q, c, ["shape"]).reindex(columns=SHAPES)
    p, t = ca1.anova({k: s[k].to_numpy() for k in SHAPES})
    return s, p, {(a_, b_): v for (a_, b_), v in t.items()}
for ty in ("AS", "SS"):
    for c in ("area", "perimeter"):
        for l in [None, *FULL]:
            s, p, t = shapes(ty, c, l)
            print(f"{ty} {c} {l or 'three layers'}: means", s.mean().round(0).to_dict(), "subjects", s.notna().sum().tolist(), f"ANOVA p = {p:.3g}; macular against", {k[1]: float("%.3g" % v[1]) for k, v in t.items() if k[0] == "macular"})
for ty, em, tm, ec, tc in (("AS", 70322.92, 7032, 200539.32, 20054), ("SS", 56769.81, 5677, 115170.07, 11517)):
    s = shapes(ty, "area")[0]
    q = X[(X.type == ty) & (X["shape"] != "macular")]
    compare([(f"{ty} macular", s.macular.mean(), em, tm), (f"{ty} complex, mean of three shapes", s.drop(columns="macular").mean().mean(), ec, tc), (f"{ty} complex, subject means", subject(q, "area", []).mean(), ec, tc)])
print("\nEach shape across the three layers, ANOVA p on subject means:")
for ty in ("AS", "SS"):
    for c in ("area", "perimeter"):
        print(" ", ty, c, {k: float("%.4g" % ca1.anova({l: subject(X[(X.type == ty) & (X["shape"] == k) & (X.layer == l)], c, []).to_numpy() for l in FULL})[0]) for k in SHAPES})
print("  layer means of the smallest p, SS horseshoe area:", {l: round(subject(X[(X.type == "SS") & (X["shape"] == "horseshoe") & (X.layer == l)], "area", []).mean()) for l in FULL})
#%% code claim:figs6-3a-curvature-no-difference
w = whole["curvature"]
print("Per subject:\n", w.to_string())
compare([("curvature AS", w.AS.mean(), .050, .005), ("curvature SS", w.SS.mean(), .047, .0047)])
print("AS against SS, MW p: all layers", round(ca1.mw(w.AS, w.SS), 4), {l: round(ca1.mw(subject(M[(M.layer == l) & (M.type == "AS")], "curvature", []), subject(M[(M.layer == l) & (M.type == "SS")], "curvature", [])), 4) for l in SIZE})
for ty in ("AS", "SS"):
    v = {l: subject(M[(M.layer == l) & (M.type == ty)], "curvature", []) for l in SIZE}
    print(ty, "across layers", {l: round(x.mean(), 4) for l, x in v.items()})
    pairs({l: x.to_numpy() for l, x in v.items()})
#%% code claim:figs6-3e-fragmented-as-curved claim:figs6-3f-fragmented-ss-curved-slm
for ty, places in (("AS", [None, *FULL]), ("SS", ["SLM"])):
    for l in places:
        s, p, t = shapes(ty, "curvature", l)
        print(f"{ty} {l or 'three layers'}: means", s.mean().round(4).to_dict(), "subjects", s.notna().sum().tolist(), f"ANOVA p = {p:.4g}; against fragmented", {k[0]: (round(-v[0], 4), float("%.3g" % v[1])) for k, v in t.items() if k[1] == "fragmented"})
print("fragmented SS in SLM:", len(X[(X.type == "SS") & (X.layer == "SLM") & (X["shape"] == "fragmented")]))
v = {l: subject(X[(X.type == "AS") & (X["shape"] == "horseshoe") & (X.layer == l)], "curvature", []) for l in FULL}
print("Not judged (blocked claim): horseshoe-shaped AS across layers", {l: round(x.mean(), 4) for l, x in v.items()})
pairs({l: x.to_numpy() for l, x in v.items()})
#%% code claim:density-differences-between-cases
for name, dens in (("(a)", a), ("(b)", pd.Series({k: counts[k] / (PRINTED.volume[k[0], k[1]] / 3) for k in counts.index if k[0] == "SO"}).rename_axis(STK))):
    for l, focus in (("SO", ["AB2"]), ("SR", ["AB2", "AB3"])):
        if l not in dens.index.get_level_values(0):
            continue
        g = {c: x.to_numpy() for c, x in dens[l].groupby("case")}
        p, t = ca1.anova(g)
        print(name, l, {c: x.round(3).tolist() for c, x in g.items()}, f"ANOVA p = {p:.4g}", {f"{i}-{j}": (round(d, 3), float("%.3g" % q)) for (i, j), (d, q) in t.items() if (i in focus) != (j in focus)})
#%% code claim:sup1t-m17-more-ss-in-slm claim:sup1y-slm-targets-between-cases
n = D[D.layer == "SLM"].groupby(["case", "type"]).size().unstack()
print(n.assign(percent_SS=100 * n.SS / n.sum(axis=1)).to_string())
compare([("% SS, M17", 100 * n.SS.M17 / n.loc["M17"].sum(), 15.60, 1.56)])
for c in ("AB1", "AB2", "AB3", "AB4"):
    print("  M17 against", c, *["%.4g" % v for v in two_by_two(n.loc["M17", ["SS", "AS"]], n.loc[c, ["SS", "AS"]], None)])
y = Q[Q.layer == "SLM"].groupby(["case", "kind"]).size().unstack().reindex(columns=KIND).fillna(0)
print("\nTargets in SLM, %:\n", (100 * y.div(y.sum(axis=1), axis=0)).assign(n=y.sum(axis=1)).to_string())
print("case by target type p =", ca1.chi2(y))
for i, j in [("AB1", c) for c in CASES[1:]] + [("AB3", "AB2"), ("AB3", "M17")]:
    print(f"  {i} against {j}:", {k: float("%.3g" % two_by_two(pick(y.loc[i], k), pick(y.loc[j], k), None)[2]) for k in KIND})
#%% code
print(f"notebook ran in {(time.time() - started) / 60:.1f} min")
E
cat > dev.py <<'E'
import sys,os,time,io,contextlib
import matplotlib; matplotlib.use('Agg')
sys.path.insert(0,'entries/montero-crespo-2020')
import pandas as pd
def cells(p):
    out=[]
    for b in open(p).read().split('#%% ')[1:]:
        h,s=b.split('\n',1); out.append((h.split(),s))
    return out
if __name__=='__main__':
    ns={}; only=sys.argv[1:]
    for h,s in cells('code.txt'):
        if 'LOAD' in h:
            if not os.path.exists('L.pkl'):
                exec(s,ns); pd.to_pickle({k:ns[k] for k in ('books','segs','T','V','G')},'L.pkl')
            else: ns.update(pd.read_pickle('L.pkl'))
            continue
        nm=' '.join(h); print('\n########',nm); t=time.time()
        if 'random' in nm and 'skip' in only: continue
        exec(compile(s,nm,'exec'),ns); print('[%.1fs]'%(time.time()-t))
E
v/bin/python dev.py > dev.out 2>dev.err; tail -5 dev.err; wc dev.out; head -c 24000 dev.out
```

```
939  8153 66854 dev.out

######## code
[1.4s]
63 stacks loaded in 116 s; 21219 synapses

######## code sanity
Stacks per layer and case (the paper has 3 in each of 25):
case   AB1  AB2  AB3  AB4  M17
layer                         
SO       3    3    3    3    3
dSP      3    3    3    3    3
sSP      3    3    3    0    0
SR       3    3    3    0    0
SLM      3    3    3    3    3

Per layer: stacks, synapses held, stacks with counting frame flags, synapses with SAS, shape and target:
       stacks    AS   SS  flagged_stacks  in_frame  with_SAS  with_shape  with_target
layer                                                                                
SO         15  3431  194              15      2814      3618        3222         1776
[... 336 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user's task (one long message; essentials kept, with the binding rules verbatim or nearly so):

- I am the **author** of a reproduction attempt in the reproduction registry (repo checked out at ` branch `attempt/montero-crespo-2020`). "Follow docs/protocol.md exactly; it is the whole method." Use the newest entry (`entries/fouke-2025/`, `claims/fouke-2025.yaml`, `attempts/fouke-2025-01.yaml`) for file formats, "but do not read docs/pilot-notes.md or other attempts".
- Target: paper doi:10.7554/elife.57013 on EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5. "use every one of them that a claim needs, as each claim's `datasets` says". The claims file `claims/montero-crespo-2020.yaml` decides what is tested: "do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- "Read the files anonymously through the EBRAINS data proxy (https://data-proxy.ebrains.eu/api/v1/public/datasets/4cbea39a-abf0-4838-920b-63bf217ace57/<file>) [6HRE-F2Y] ... stream each file into memory with fsspec; do not download them to disk." Same for `.../99faade4-eb61-4007-8ed1-14a5a9392463/<file>` [NRFB-7N5]. "Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version stated in docs/protocol.md (**`pilot-20`**); runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52170162058". Date 2026-12-27.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper."
- Final message is a concise report: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked a reader, if any; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) the runtime and anything that failed.
- "Run every command in the foreground and wait for it to finish ... Before a command that may take long, time it on a subset and estimate the whole".
- Time: run started 20:58 UTC, stopped 01:58 UTC; "At 01:13 UTC stop analysing and finish" (record untested claims as blocked, `too_large` where computation stopped it, write the record, run the checks). Check `date -u` between steps. **Last clock reading: 21:33:45 UTC.**

System messages repeated during the run: commands were called slow; make slow commands finish sooner (split independent parts and run in parallel in one tool call, scripts about a minute unless reliability needs longer), still run every check, do not overload the machine, do not delete things I did not create without looking; keep the user updated when there is something to tell.

## 2. Key Technical Concepts / constraints

- Security/privacy constraints from the system: work inside the sandbox; do not use `dangerouslyDisableSandbox` unless a sandbox failure is evident; temp files only in `$TMPDIR` (=/tmp/claude-1001), never `/tmp` directly; never put user/project details in requests to outside services; do not commit placeholders; downloaded data is untrusted (scripts kept apart from data).
- Protocol points: seeds `zlib.crc32(b"montero-crespo-2020/<claim id>")`, plus +1, +2 for further generators in a claim, and +1000..+4000 for the seed-sensitivity check (range in notes, `seed_sensitive: true` if outcomes differ); notebook parts: header (paper, dataset versions and why, text read, claims table), `sanity`-tagged data check cell, one section per tested claim with cells tagged `claim:<id>` and a markdown ending "**Result: ...**", `finding-<short-name>` tagged cells for each data problem (needed for critical/major), summary table; per-animal breakdown; notebook under 60 min (aim under 10); no embedded large arrays, no local paths, no unseeded RNG; notebooks committed without outputs. Any not/partially reproduced outcome: README and notebook summary carry verbatim: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Attempt record `attempts/montero-crespo-2020-01.yaml` (schema_version 3): `id`, `datasets` list (archive `ebrains`, id `6hre-f2y` / `nrfb-7n5`, version `v1` (to confirm), doi `10.25493/6HRE-F2Y` / `10.25493/NRFB-7N5`, relation primary), `paper`, `date`, `entry`, `provenance`, `outcomes` (claim, outcome, blocked_by, notebook, output, measured, notes, deviations, assumed, seed_sensitive), `findings` (kind, about, statement, severity, datasets [`ebrains-6hre-f2y`, `ebrains-nrfb-7n5`], notebook, output). No `verifications` by me. entry.yaml `related`: `ebrains:6hre-f2y/v1` and `ebrains:nrfb-7n5/v1` with relation uses_data, and `doi:10.7554/elife.57013` reproduces (format as fouke-2025: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks [path, title, runtime_minutes], helpers, related).

## 3. Files and Code Sections

**Created by me in the repo (only this so far):** `entries/montero-crespo-2020/ca1.py` (helper module). Contents: constants `PROXY, D1, D2, AREA .933, LINEAR .966, ZFAC .901, P_SUBJECT .05, P_SYNAPSE .001, LAYERS, FULL=["SO","dSP","SLM"], CASES, SHAPES, SHAPE_TAGS, TARGET_TAGS, PRINTED` (rows of Supp. 1P to 1T: AS, SS, volume, density, density_sd, distance, indexed by layer, case); `listing` (with retries), `read`, `key(name)->(layer, case, "S#")`, `_sheet`, `_numbers`, `_qvariant`, `read_seg` (returns table, frame states), `read_segs`, `read_books`, `frame_volumes`, `parse_tags`, `DISTANCES`, `edge_distances`, `_number`, `_from_books`, `_from_seg`, `synapses(books, segs)` (one row per synapse: number, tags, type AS/SS, cf, edge, junction_volume, junction_surface, x,y,z, left..back distances, area_raw, perimeter_raw, curvature, sas_label, cf_spatial, layer, case, stk, file, area, perimeter, shape, target [head/neck/spiny/aspiny], spine [spine/shaft]); tests `chi2(table, yates)`, `mw` (exact), `anova(groups)->(p, {(a,b):(diff,p)})`, `r2(a,b,log)`; space: `_border, _translation_k, _km, fgk`; geometry: `IMAGE`, `geometry`, `geometries` (range reads of .seg), `in_frame(d, depth, margins)`, `frame_volume(depth, margins)`; just appended and NOT YET TESTED: `FRAME_ORDER, frame_margins(states)`, `box_from_distances(t, depth)`, `csr_test((points, box, seed))`, `spines(t)`. Module docstring should also be brought up to date (dataset names and versions must appear: checks require each notebook or helper to name the dataset id and version).

**Scratch (mine, not repo):** `$TMPDIR/w/` = `/tmp/claude-1001/w/`, venv `v/bin/python` (numpy pandas scipy matplotlib fsspec aiohttp requests openpyxl xlrd pypdf statsmodels nbformat), `hl.py` (imports ca1; `from hl import *` does not bring `_sheet`), `supp.txt` (supplement text), `desc.txt` (data descriptors), derived pickles `T.pkl` (synapses table), `V.pkl` (frame volumes from .txt), `S.pkl` (seg tables: {name:(table, frames)} for 9 sSP, SO AB2 S2, SR AB3 S4), `G.pkl` (geometries: {key:(bounds, box or None)}). Delete at the end.

I changed no file I did not create. `docs/`, claims, paper untouched.

requirements.in will need: aiohttp, fsspec, matplotlib, numpy, openpyxl, pandas, requests, scipy, xlrd (statsmodels not needed).

Chart palette (dataviz skill): blue #257de0, orange #f47230, aqua #00b894, yellow #f2a600, magenta #ee7fac; ink #191919, secondary #666666, grid #e7e7e7; white surface. First 3 slots pre-validated for scatter; five layers in a dot plot can be separated by axis position, no color. Look at the rendered figures.

fouke-2025 notebook format: nbformat 4.5, metadata kernelspec python3, cell ids, tags in metadata.

## 4. Errors and fixes

- `d.stack` clashed with the DataFrame method: column renamed `stk`.
- Joining SAS to synapse by name failed for reclassified synapses: join by number within stack.
- My first counting-frame orientation (exclude left/top/front) agreed with the files' flags for only ~82%; the search over 64 orientations found exclusion on right, bottom, back (small margins) and inclusion on left, top, front (large margins): 94.7% mean agreement on the stacks with distances; `in_frame` changed. (Per-stack re-print after the fix did not complete because of a transient listing failure; notebook must show it.)
- Data proxy listing once returned no `objects`: retries added.
- z.B. `from hl import *` underscore names: import `_sheet` explicitly.

## 5. Findings from the checks run so far

Dataset structure:
- NRFB-7N5: SO, dSP, SLM (folder CA1_LM) for all 5 cases, 3 stacks each (45), .xls (Area, Perimeter, Area Ratio, tags with shape and target in Spanish, counting frame flag), -Spatial.xls (SAS centroids with an Orthogonal counting frame), .txt volumes, .seg. 6HRE-F2Y: sSP (PyrSup) and SR (Rad) for AB1, AB2, AB3 only (18 stacks). So 63 of 75 stacks; sSP and SR of AB4 and M17 absent. No light microscopy data anywhere. No postsynaptic target tags in 6HRE-F2Y; no shape tags except one stack (SR AB3 S4, in its .seg only: macular 309, perforada 11, fragmentada 8, herradura 7).
- Both datasets: only files listed; files last modified 2025; version to confirm in `targets/ebrains.json` / KG (`v1` assumed; paper cites these two DOIs, which is why they are pinned). Newer versions still to be checked there.
- Link check: number of AS and SS in the counting frame equals the paper exactly for all 15 SO, dSP, SLM case-layers. sSP: AS 1114/1272/1215 against printed 1063/1242/1180; SS 33/40/32 against 31/43/30 (all within 10%). SR: only AB3 S4 has a counting frame flag (264 AS, 14 SS); 8 of 9 SR stacks have no flag or frame. So 18 of 21 held case-layers within 10%, 15 exact; expected outcome partially_reproduced.
- Own unbiased frame for SR (median margins of the 45 stacks: left 482.5, right 57.5, top 557.5, bottom 67.5, front 510, back 30; 7 stacks with distances; AB2 S4 has none): AS AB1 669, AB2 (S1, S3) 703, AB3 (S1, S2) 847 (+264 for S4 = 1111 against printed 1048); SS 42, 41, 37(+14 = 51) against printed 25, 24, 39. All SR synapses: AB1 803 AS/47 SS, AB2 1214/57, AB3 1288/59, so SS are more frequent in the files than in the paper. Shrinkage-corrected SR densities: AB1 0.444, AB2 0.838, AB3 0.946 (without S4) against 0.52, 0.85, 0.91.
- Areas (/0.933), perimeters (/0.966) and curvature per case match Supp. 1P to 1T for the 15 full case-layers (e.g. SLM AB1 88,303) and closely for sSP (AS 71,450/78,870/81,330 against 70,956/78,495/81,458), so files hold uncorrected values. Three in-frame synapses have no SAS (SLM AB4 S1, SLM M17 S2, SO AB1 S1).
- Deposited inclusion volumes sum to exactly Table 1's uncorrected 5,878 (SO), 5,486 (dSP), 5,295 (SLM). Shrinkage-corrected totals 6,993/6,526/6,299 against printed 6,221/6,004/5,690: difference is the artifact factor per stack, not in files or paper (per-case implied factor 0.77 to 1.00; SO AB1 0.768 and SLM M17 1.00 are the extremes).
- Frame volume formula from margins agrees with the .txt volumes to 0.7% (mean ratio 0.993, 45 stacks).
- Nearest-neighbour distances: paper's per-case "corrected" values equal the files' UNCORRECTED distances among synapses in the -Spatial (orthogonal) counting frame only (reading c with that frame): value/0.966 over printed = 1.0357 ± 0.0042 (1/0.966 = 1.0352). So the printed "corrected" distances look uncorrected, a paper finding (about: paper). Ratios to printed with /0.966: reading a (all) 1.022±0.024, b 0.980±0.021, c with ordinary frame 1.024±0.018, all within 10%.
- FINDING (data): `CA1_SO/AB2/AB2-mCA1-Or-S2/AB2-mCA1-Or-S2-Spatial.xls` and `.txt` are byte-identical copies of S1's (md5 d09a0863…, 390 rows against 338 synapses in S2's own file; txt names Stack1). True centroids are in S2's .seg (used instead). The only duplicate hashes in both datasets. Severity critical or major to decide (recording's positions deposited twice).
- FINDING: sSP SAS sheets keep stale type labels in the `Synapse` column (e.g. "Asymmetric 460" for current "Symmetric 460"): stale counts AB1 S1 3, S2 10, S3 4, AB2 S1 8, S2 12, S3 9, AB3 S1 2; SR AB3 S4 7; and the SAS sheet's in-frame set differs slightly from the synapse sheets'.
- sSP .xlsx hold only in-frame synapses; five of nine (AB1 S2, AB2 S1-S3, AB3 S1) lack Perimeter and Area Ratio, but the .seg files hold them for all synapses; seg types and flags agree with the spreadsheets for all sSP synapses. SAS missing for 7 of 9 SR stacks (only AB2 S4, AB3 S4 have SAS).
- sSP AB1 S1 .seg has 913 SAS (450 duplicate names).
- Target counts (in frame): match Supp. 1B nearly exactly: SO AS head 1353 neck 5 spiny 165 aspiny 94, SS 7/2/98/51; dSP AS 1777/4/107/95, SS 29/7/190/34; SLM AS 756/2/82/219, SS 29/2/101/142. Exception: dSP AB2 SS on shafts 92 in the files against 44 printed (dSP SS with target 260 against 213): finding (check per stack, probably S3).
- Shape counts match Supp. 1J: SO AS macular 2278, HS 85, perf 250, frag 32; SS 132/22/8/3; dSP AS 3283/140/358/57, SS 214/40/24/3; SLM AS 2148/189/224/51, SS 254/37/13/8 (a few untagged or double tagged, e.g. "herradura;macular", "head;shaft"; typo "fargmentada").
- Tags record shared spines ("comparte espina asym N", "comparte cabeza", "compate") and multi-headed ("dos cabezas N", "tres cabezas N, M", "fuera cf") in SO, dSP, SLM. Supp. 1I for comparison: SO single-synapse spines 1338, multiple 15, multi-headed 13; dSP 1740 (7 single SS), 42, 35; SLM 717 (4 single SS), 37, 2.
- Loading times: spreadsheets ~29 s, 10 segs ~30 s, volumes ~18 s, geometries (range reads of 63 segs) ~42 s; peak memory ~0.7 GB.

Planned rules (state in the notebook as choices): Claim blocked `data_missing` when its central comparison or more than half of its judged parts need missing data. Otherwise tested on held data: a pooled or across-layer single test with a missing layer or cases is a data deviation; per-layer or pairwise parts and layer-specific values for absent layers are unevaluated; if everything evaluable holds but some parts cannot be evaluated, `partially_reproduced`; `reproduced` when all criterion parts can be evaluated on held data and hold. Pooled "all layers" values that miss only because layers or cases are absent are treated as not evaluable, shown against the paper's own numbers for the same layers and cases.
- Size analyses exclude SR in main (SAS in one stack each of two subjects), with a variant including those stacks.
- Density readings: (a) deposited or .seg frame volumes corrected for shrinkage (no artifact factor), SR by own frame (assumption); (b) printed Supp. 1P to 1T volumes with file counts (SR cannot be done properly); uncorrected variant against 0.70.
- `inside` = cf==1, or own frame for SR S1 to S3 stacks.
- FGK: main all centroids in the largest upright box in the stack (edges from .seg; `box_from_distances` for SR S1 to S3; AB2 S4 not possible), variant cf_spatial points in the frame box; stack i uses seed+i, ProcessPoolExecutor(4), five seeds on main reading; show null leave rate (pointwise envelope is expected to be left often even under CSR).
- KS pairs etc. at p<0.001; log-normal/log-logistic fits (a) MLE (fisk 3-parameter with location), (b) least squares to histogram (bin width 10,000 nm², 20,000 as variant).

Planned blocked claims: fig1b-layer-thickness, figs1-2-neuropil-over-90, sup1a-neuropil-neurons-by-layer, sup1o-lm-differences-between-cases (no light microscopy; no archive named), sup1c-ssp-axospinous-as, sup1c-axospinous-ss-dsp-slm (only 2 of 6 comparisons), fig2e-perforated-so-dsp, figs6-3e-curvature-shape-by-layer (1 of 4), sup1r-ab4-larger-as-in-ssp, and probably synapse-counts (12 stacks missing; report held sums against printed sums). Others are to be tested: link-per-case-counts, density-overall, fig2a-density-by-layer, figs2-1-random-distribution, fig2b-intersynaptic-distance, density-distance-correlation, fig2c-as-ss-ratio, fig2c-ss-more-in-slm, fig2c-as-lower-in-dsp, sup1b-most-synapses-on-spines, sup1b-spiny-over-aspiny-shafts, fig5-axospinous-as-most-abundant, sup1c-axodendritic-more-in-slm, sup1d-so-against-dsp, fig4l-as-prefer-spines, fig4m-ss-prefer-shafts, as-shaft-preference-by-layer, target-association, shaft-types-as-ss, figs5-1c-multisynaptic-spines, fig2ef-macular-most, fig2e-complex-as-in-slm, figs2-2e-slm-complex-on-shafts, fig2f-ss-shapes-same-across-layers, horseshoe-more-in-ss, fig6a-as-larger-than-ss, fig6a-as-ss-area-by-layer, size-same-across-layers, perimeter-as-ss-no-difference, area-perimeter-correlated, size-distribution-skewed, fig6b-size-distributions-overlap, figs6-2-lognormal-fit, fig6c-axodendritic-as-larger-only-slm, fig6d-axodendritic-ss-larger-only-slm, fig6e-macular-as-smaller, fig6f-macular-ss-not-significant, shape-size-same-across-layers, curvature-weakly-correlated, figs6-3a-curvature-no-difference, figs6-1cd-curvature-distribution, figs6-3cd-curvature-targets, figs6-3e-fragmented-as-curved, figs6-3f-fragmented-ss-curved-slm, sas-area-tracks-junction-size, density-differences-between-cases, sup1t-m17-more-ss-in-slm, sup1y-slm-targets-between-cases, ab4-perforated-as.

Candidate questions for the paper's authors (`methods_unavailable` findings): artifact factors per stack; the density and distance corrections; the KS unit; edge correction and range of F, G, K; fitting method.

## 6. All user messages

- The single task message summarised in section 1 (constraints preserved there).
- (The dataviz skill text arrived as a user-role turn from the Skill tool, not a request.)
- The compaction request: text only, no tools, produce this summary, "record in the summary each check that was run and what it showed, pass or fail, and anything you changed that you did not create."

## 7. Pending Tasks

1. Test the newly appended helper functions (`frame_margins`, `box_from_distances`, `csr_test`, `spines`), including synthetic checks of `fgk`/`csr_test`, and time the CSR run.
2. Write and develop the notebook `entries/montero-crespo-2020/reproduce_montero_crespo_2020.ipynb` (builder script in `$TMPDIR/w`, dev run with cached T.pkl etc.), with header, sanity, finding cells, claim sections, two figures (density/distance dots; area histograms), summary.
3. Write `entry.yaml`, `requirements.in`, `README.md`; `python tools/entry.py lock entries/montero-crespo-2020`; then `all`; read executed copy and match the conclusions to the numbers.
4. Write `attempts/montero-crespo-2020-01.yaml`; `questions/montero-crespo-2020.yaml` only if the claims file misreads the paper (none so far). Run `check` again.
5. `python tools/entry.py handover entries/montero-crespo-2020`.
6. Clean scratch; final report. No commit or push.

## 8. Current Work

Just appended to `ca1.py` the functions `frame_margins`, `box_from_distances`, `csr_test`, `spines` (untested), and read the palette. No notebook cell has been written yet and no claim's outcome computed. Clock 21:33:45 UTC.

## 9. Optional Next Step

Test the new helper functions on `T.pkl`/`S.pkl`/`G.pkl`, then write the notebook builder with all claim sections and look at the outcomes. This follows my last stated plan ("I have what I need, so I'll write the analysis next") and the user's instruction: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2f7276f6-15ff-4ed9-839a-64e23712ee09.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

All sections run. Next: the rest of the output, plus the `-1.1e+31` area value that turned up in the ranges.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; tail -c +25500 dev.out | head -c 28000
```

```
Sun Dec 27 21:40:50 UTC 2026
938  235.78 1320.3  above
  dSP  AB2  S2 207         0     NaN    NaN                0     NaN    NaN          0.32812  200.88 3093.5  above
  dSP  AB2  S3 279 0.0078125  1148.9 1148.9  below 0.0078125  499.54 499.54  below   0.26562  449.59 6344.2  above
  dSP  AB3  S1 280         0     NaN    NaN         0.039062   245.9 442.62  below   0.03125   245.9 393.44  below
  dSP  AB3  S2 242   0.09375  891.41 1436.2  below  0.023438  297.14 396.18  below  0.070312  247.61 4803.7  below
  dSP  AB3  S3 275         0     NaN    NaN         0.023438   258.2 361.47  below  0.023438   258.2 361.47  below
  dSP  AB4  S1 254  0.054688  1020.6 1326.7  below  0.015625  459.25 510.28  below   0.57812  408.22   5511  below
  dSP  AB4  S2 227         0     NaN    NaN         0.015625  409.16 818.32  above   0.21875  306.87 2301.5  above
  dSP  AB4  S3 258   0.03125  1129.8 1277.2  below  0.039062  343.86 736.84  below   0.46094  294.73 5649.1  below
  dSP  M17  S1 183         0     NaN    NaN                0     NaN    NaN         0.015625   306.3  408.4  below
  dSP  M17  S2 252     0.875  827.52 6568.4  below  0.039062  310.32  517.2  below   0.27344  310.32 6568.4  above
  dSP  M17  S3 395         0     NaN    NaN         0.039062  205.18 410.36  below  0.046875  205.18 461.65  below
  sSP  AB1  S1 275 0.0078125  836.41 836.41  below  0.015625  185.87 1022.3  below   0.21094  185.87 4739.6  above
  sSP  AB1  S2 327   0.10938  742.71 1386.4  below  0.039062  247.57 445.62  below   0.20312  247.57   5199  above
  sSP  AB1  S3 285   0.88281  728.79 6170.4  below  0.054688  242.93 1068.9  below   0.35156  242.93 2526.5  above
  sSP  AB2  S1 318     0.125  680.86 1410.4  below         0     NaN    NaN          0.40625  243.17 6079.1  below
  sSP  AB2  S2 376   0.85938  894.05   6308  below  0.015625  248.35 298.02  below   0.28906  248.35 5910.7  above
  sSP  AB2  S3 447  0.015625  924.61 1021.9  below  0.039062  194.66 389.31  below   0.71875  194.66 4866
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +53500 dev.out; v/bin/python - <<'E'
import pandas as pd,sys
sys.path.insert(0,'entries/montero-crespo-2020')
T=pd.read_pickle('L.pkl')['T']
b=T[(T.area_raw<100)|(T.perimeter_raw>12000)|(T.curvature>.6)|(T.curvature<=0)]
print(b[['layer','case','stk','number','type','cf','area_raw','area','perimeter_raw','curvature','file']].to_string())
E
```

**Agent calls Bash**

```bash
cat claims/montero-crespo-2020.yaml | head -c 60000
```

**Agent calls Bash**

```bash
cat docs/protocol.md | head -c 45000; ls entries/fouke-2025 docs targets tools
```

```
ss-larger-only-slm claim:figs6-3cd-curvature-targets

AS, subject means, shaft and spine:
  area: MW p {'all': 0.007937, 'SO': 0.4206, 'dSP': 0.2222, 'SLM': 0.007937}; means (shaft, spine, subjects with a spine value) {'all': (np.float64(130289.8902), np.float64(96302.6716)), 'SO': (np.float64(108296.0162), np.float64(94925.3107), 5), 'dSP': (np.float64(112536.2339), np.float64(100095.717), 5), 'SLM': (np.float64(159586.4117), np.float64(98126.0731), 5)}
  perimeter: MW p {'all': 0.007937, 'SO': 0.5476, 'dSP': 0.6905, 'SLM': 0.007937}; means (shaft, spine, subjects with a spine value) {'all': (np.float64(1800.1297), np.float64(1523.9415)), 'SO': (np.float64(1602.8516), np.float64(1507.9231), 5), 'dSP': (np.float64(1666.8593), np.float64(1552.191), 5), 'SLM': (np.float64(2041.639), np.float64(1568.1153), 5)}
  curvature: MW p {'all': 0.3095, 'SO': 0.6905, 'dSP': 0.05556, 'SLM': 0.5476}; means (shaft, spine, subjects with a spine value) {'all': (np.float64(0.0432), np.float64(0.0468)), 'SO': (np.float64(0.0438), np.float64(0.0456), 5), 'dSP': (np.float64(0.0393), np.float64(0.0491), 5), 'SLM': (np.float64(0.0457), np.float64(0.0436), 5)}

SS, subject means, shaft and spine:
  area: MW p {'all': 0.03175, 'SO': 0.3929, 'dSP': 0.05556, 'SLM': 0.03175}; means (shaft, spine, subjects with a spine value) {'all': (np.float64(75167.404), np.float64(49143.6464)), 'SO': (np.float64(88731.0958), np.float64(76841.7801), 3), 'dSP': (np.float64(82319.2131), np.float64(53615.8303), 5), 'SLM': (np.float64(62600.4476), np.float64(41129.5735), 4)}
  perimeter: MW p {'all': 0.03175, 'SO': 0.3929, 'dSP': 0.05556, 'SLM': 0.1111}; means (shaft, spine, subjects with a spine value) {'all': (np.float64(1492.9501), np.float64(1128.0291)), 'SO': (np.float64(1586.3402), np.float64(1428.2369), 3), 'dSP': (np.float64(1629.2027), np.float64(1170.1295), 5), 'SLM': (np.float64(1373.3452), np.float64(1063.4309), 4)}
  curvature: MW p {'all': 1.0, 'SO': 0.5714, 'dSP': 0.3095, 'SLM': 0.4127}; means (sha
[... 185 more lines not kept]
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2f7276f6-15ff-4ed9-839a-64e23712ee09/tool-results/b4yawz1mh.txt

Preview (first 2KB):
# Claims for Montero-Crespo et al. (2020), "Three-dimensional synaptic organization of the human hippocampal CA1
# field", eLife, doi:10.7554/eLife.57013, tested on EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read. The open access text as served by PubMed Central (PMC7375818, JATS flattened,
# paper/10.7554-elife.57013.txt), with main text, legends, Table 1, Methods and Appendix 1, and
# Supplementary file 1 (tables 1A to 1AE, 50 pages, text extracted from the PDF). The figures
# themselves were not opened.
#
# Code. The paper links no analysis code. It names software only (EspINA 2.4.1, GraphPad Prism 7.00,
# SPSS 24.0, R 3.5.1 with spatstat, EasyFit Professional 5.5, ImageJ 1.51, Stereo Investigator 8.0).
#
# Seen of the datasets. Titles and archive descriptions. The registry's listing that holds the
# descriptions (targets/ebrains.json) also printed some file names and sizes; no file was opened.
# 6HRE-F2Y is described as the superficial pyramidal layer and stratum radiatum of 3 cases (AB1, AB2,
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (45.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2f7276f6-15ff-4ed9-839a-64e23712ee09/tool-results/bb9ojfc3h.txt

Preview (first 2KB):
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
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent**

The invalid areas (−1e30 and similar) are all outside the frame, so no result uses them. Before judging outcomes I need the exact criteria and the protocol's Author rules again.

**Agent calls Bash**

```bash
sed -n '28,420p' claims/montero-crespo-2020.yaml | cut -c1-2000 | head -c 29500
```

```
# dSP and sSP (deep and superficial stratum pyramidale), SR (stratum radiatum), SLM (stratum
# lacunosum-moleculare). 75 FIB/SEM stacks, 3 per case and layer, 5 nm pixels, 20 nm sections. Per
# synapse: type (AS asymmetric, SS symmetric), postsynaptic target (spine head or neck, spiny or aspiny
# shaft), shape (macular, horseshoe-shaped, perforated, fragmented), and area, perimeter and curvature
# of the synaptic apposition surface (SAS), and centroid. Light microscopy: layer thickness and volume
# fractions.
#
# SHARED METHODS, cited in the criteria by letter.
#
# (S) Synapses. Those kept by the unbiased counting frame, 19,269 of 24,752 (Results, Synaptic
#   density). Target analyses use the 9,442 with an identifiable target (Results, Postsynaptic targets).
#
# (C) Corrections (Methods, FIB/SEM technology). SAS area is divided by 0.933 and perimeter by 0.966;
#   the z factor is 0.901. Densities are also corrected for fixation artifacts, by a factor per stack
#   (0 to 20% of its volume) that the paper does not list. Supplementary files 1P to 1T give the counting
#   frame volume per case, and Table 1 gives values without the shrinkage correction in parentheses.
#   Intersynaptic distances in Table 1 are divided by 0.966 (by arithmetic, in all layers but SR).
#   Curvature is a ratio, and the paper gives no correction for it. Values already corrected in a
#   dataset are not corrected again.
#
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '28,2000p' claims/montero-crespo-2020.yaml | tail -c +29501 | head -c 29800
```

```
f2y, ebrains-nrfb-7n5]
  criterion: Counts of axodendritic AS on spiny and aspiny shafts, pooled over subjects (Supplementary file
    1B has 165 and 94 in SO, 82 and 49 in sSP, 81 and 219 in SLM). The paper reports no test. Reproduced
    when the larger count is on the stated shaft type in all three layers; partially reproduced in two.
- id: target-association
  statement: In every layer AS are associated with spines and SS with shafts, and the preference of SS for
    shafts holds for spiny and for aspiny shafts.
  source: Results, Postsynaptic preference of AS and SS, paragraph 2
  quote: In every layer, we found a consistent association for AS and dendritic spines, and for SS and
    dendritic shafts (χ 2 , p<0.0001). Moreover, the preference of inhibitory contacts for dendritic
    shafts was found for both spiny and aspiny dendritic shafts, regardless of the layer
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: AS and SS by spine and shaft, every layer
    test: chi-squared
    p: 0.0001
    p_relation: "<"
  - about: spiny and aspiny shafts taken apart, every layer
    test: chi-squared
    p: 0.0001
[... 537 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 docs/protocol.md | tail -c +1900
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

```
question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 14000; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; grep -n -i -A12 '6hre\|nrfb' targets/ebrains.json | head -80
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
[... 320 more lines not kept]
```

**Agent**

Both datasets have one published version, `v1`, which is also the latest. I still need the parts of the claims file that fell between those two excerpts, and its end.

**Agent calls Bash**

```bash
awk '/^- id: fig5-axospinous-as-most-abundant/{p=1} /^- id: target-association/{p=0} /^- id: figs6-1cd-curvature-distribution/{p=1} p' claims/montero-crespo-2020.yaml | head -c 29500
```

```
- id: fig5-axospinous-as-most-abundant
  statement: Axospinous AS are the most abundant type of synapse in all layers (78.04%), followed by
    axodendritic AS (11.44%), except in sSP where axodendritic SS come second (9.46% overall);
    axospinous SS are scarce (1.06%).
  source: Results, Total synaptic population, paragraph 2; Figure 5; Figure 5-figure supplement 1a;
    Supplementary file 1B
  quote: axospinous AS were clearly the most abundant type of synapses in all layers (n = 7,369; 78.04% ...
    followed by axodendritic AS, except for sSP (n = 1,080; 11.44% ... where axodendritic SS were the
    second most abundant type of synapses (n = 893; 9.46% ... Axospinous SS were remarkably scarce (n =
    100; 1.06%
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: Percentage of axospinous AS
    value: 78.04
    tolerance: 7.8
    unit: '%'
  - quantity: Percentage of axodendritic AS
    value: 11.44
    tolerance: 1.144
    unit: '%'
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/montero-crespo-2020.yaml; ls attempts | head; cat $TMPDIR/w/desc.txt | grep -n -i 'version\|shrink\|correct' | head; cat entries/montero-crespo-2020/ca1.py; grep -n -i 'envelope\|spatstat\|CSR' paper/10.7554-elife.57013.txt | cut -c1-900 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n -i 'herradura\|macular\|tag\|shaft\|counting frame\|raw' desc.txt | head -20
cat > patch.py <<'E'
p='entries/montero-crespo-2020/ca1.py'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('- The F, G and K functions: spatstat\'s defaults for three dimensions, reimplemented here (see `fgk`).\n',
'''- The F, G and K functions: spatstat's defaults for three dimensions, reimplemented here (see `fgk`). The paper
  names spatstat and gives no settings (Methods, Morphological and spatial measurements).
- The counting frame of the stratum radiatum stacks, which the files lack: an assumption, made in the notebook.
  The paper says only that an unbiased frame was used, with three exclusion and three inclusion planes.
''')
r('test them as Montero-Crespo et al. (2020) do.\n','test them as Montero-Crespo et al. (2020) do. Both datasets are read in version v1, the only published one.\n')
r('''function leaves the envelope and the first and last such distance; and, as the null reference, how often a simulated
    pattern leaves the envelope of the other 98."""''','''function leaves the envelope and the first and last such distance; `short`, whether all three stay inside up to a quarter
    of the box's shortest side (spatstat's default range in two dimensions); and, as the null reference, how often a
    simulated pattern leaves the envelope of the other 98."""''')
r('''    out = {"n": len(p)}
    for i, name''','''    near = r <= (hi - lo).min() / 4
    out = {"n": len(p), "short": not ((seen < low) | (seen > high))[:, near].any()}
    for i, name''')
open(p,'w').write(s)

s=open('code.txt').read()
r('pd.set_option("display.width"','np.set_printoptions(legacy="1.25")\npd.set_option("display.width"')
r('#%% code sanity finding-volume-missing','#%% code finding-missing-stacks')
r('#%% code claim:synapse-counts-context','#%% code context-synapse-counts')
r('print("SR stacks with SAS measures:"','print("SR stacks with SAS measures:"')
r('#%% code finding-ssp-columns','''#%% code finding-sr-symmetric-counts
# Share of symmetric synapses in stratum radiatum: the files, over every synapse held (no frame needed), against the paper.
r = T[T.layer == "SR"].groupby(["case", "type"]).size().unstack()
q = PRINTED.loc["SR"].loc[r.index]
print(pd.DataFrame({"AS held": r.AS, "SS held": r.SS, "% SS held": 100 * r.SS / r.sum(axis=1), "AS printed": q.AS, "SS printed": q.SS, "% SS printed": 100 * q.SS / (q.AS + q.SS)}).to_string())
print("pooled: held", round(100 * r.SS.sum() / r.to_numpy().sum(), 2), "%, printed", round(100 * q.SS.sum() / (q.AS + q.SS).sum(), 2), "%")
#%% code finding-invalid-sas-values
# SAS rows whose area is a large negative number, and SAS with a curvature of exactly 0.
bad = T[(T.area_raw < 0)]
print(bad[[*STK, "number", "type", "cf", "area_raw", "perimeter_raw", "curvature"]].to_string(index=False))
print("curvature 0 or below:", int((T.curvature <= 0).sum()), ", of them in the counting frame:", int(((T.curvature <= 0) & (T.cf == 1)).sum()))
#%% code finding-ssp-columns''')
r('print("Printed mean density of sSP in AB1','''four = density_a.drop("SR", level=0)
print("(a) without SR:")
pairs({l: four[l].to_numpy() for l in LAYERS if l != "SR"})
print("(a) with each of the 45 deposited frames' margins used for SR in turn:")
trial = []
for k, m in known.iterrows():
    d = {}
    for s, t in T[T.own_frame].groupby(STK):
        d[s] = ca1.in_frame(t, depth(s), m).sum() / (ca1.frame_volume(depth(s), m) / (AREA * ZFAC))
    d["SR", "AB3", "S4"] = a["SR", "AB3", "S4"]
    x = pd.Series(d).rename_axis(STK).groupby("case").mean()
    p, t = ca1.anova({l: (x if l == "SR" else density_a[l]).to_numpy() for l in LAYERS})
    trial.append((x.mean(), pd.concat([four.groupby("layer").mean(), pd.Series([x.mean()])]).mean(), sorted("-".join(k) for k, v in t.items() if v[1] < P_SUBJECT)))
print("  SR density", round(min(x[0] for x in trial), 3), "to", round(max(x[0] for x in trial), 3), "; mean of five layers", round(min(x[1] for x in trial), 3), "to", round(max(x[1] for x in trial), 3), "; pairs that differ:", pd.Series([", ".join(x[2]) for x in trial]).value_counts().to_dict())
print("Printed mean density of sSP in AB1''')
r('jobs, sub, labels, skipped = [], [], [], []','jobs, sub, inner, labels, skipped = [], [], [], [], []')
r('''    i = (t.cf_spatial == 1).to_numpy()
    if i.sum() > 20:''','''    m = known.loc[k] if k in known.index else margins
    b = np.array([[box[0, 0] + m.left, box[0, 1] - m.right], [box[1, 0] + m.top, box[1, 1] - m.bottom], [box[2, 0] + m.front, box[2, 1] - m.back]])
    inner.append((*k, p[((p > b[:, 0]) & (p < b[:, 1])).all(1)], b))
    i = (t.cf_spatial == 1).to_numpy()
    if i.sum() > 20:''')
r('''        b = np.array([[bounds[0, 0] + m.left, bounds[0, 1] - m.right], [bounds[1, 0] + m.top, bounds[1, 1] - m.bottom], [bounds[2, 0] + m.front, bounds[2, 1] - m.back]])
        q = p[i]''','''        b = np.array([[box[0, 0] + m.left, box[0, 1] - m.right], [box[1, 0] + m.top, box[1, 1] - m.bottom], [box[2, 0] + m.front, box[2, 1] - m.back]])
        q = p[i]''')
r('''enumerate(sub)]))
''','''enumerate(sub)]))
    inside_ = list(pool.map(ca1.csr_test, [(p, b, seed + 600 + i) for i, (*_, p, b) in enumerate(inner)]))
''')
r('K=("K", lambda x: (x == 0).sum()), null','K=("K", lambda x: (x == 0).sum()), all_three_short_range=("short", "sum"), null')
r('''out = main[~main.inside]''','''print("\\nAll centroids in the box less the frame's margins (no losses at the faces of the stack):\\n", summary(verdict(inside_, inner)).to_string())
print("\\nShare of stacks inside per case, claim's seed:", main.groupby("case").inside.mean().round(3).to_dict())
out = main[~main.inside]''')
r('print("\\nLayer by target type p ="','''part = Q[~((Q.layer == "dSP") & (Q.case == "AB2") & (Q.stk == "S3"))]
u = part.groupby(["layer", "kind"]).size().unstack().reindex(index=FULL, columns=KIND)
print("\\nVariant without dSP AB2 S3 (see finding-dsp-ss-targets): dSP", (100 * u.loc["dSP"] / u.loc["dSP"].sum()).round(2).to_dict(), "; SO against dSP p:", {k: float("%.3g" % two_by_two([u.loc["SO", k], u.loc["SO"].sum() - u.loc["SO", k]], [u.loc["dSP", k], u.loc["dSP"].sum() - u.loc["dSP", k]], None)[2]) for k in KIND})
print("Supplementary file 1D and 1E, SO against dSP: axospinous AS 76.48 and 81.16%, axodendritic AS 14.58 and 9.17%")
print("\\nLayer by target type p ="''')
r('for c in ("area", "perimeter"):\n    print(f"\\n{c}, AS against SS','''MS = pd.concat([M, T[(T.layer == "SR") & T.area.notna() & (T.inside | ((T.case == "AB2") & (T.stk == "S4")))]])
v = subject(MS, "area", ["type"])
print("variant with the two SR stacks that have SAS (AB2 S4 without a frame): area", v.mean().round(0).to_dict(), "MW p", round(ca1.mw(v.AS, v.SS), 4))
for c in ("area", "perimeter"):
    print(f"\\n{c}, AS against SS''')
r('for ty in ("AS", "SS") for l in [*SIZE, "all"] for g in [M[(M.type == ty) & ((M.layer == l) | (l == "all"))][c]]]','for ty in ("AS", "SS") for l in [*LAYERS, "all"] for g in [MS[(MS.type == ty) & ((MS.layer == l) | (l == "all"))][c]]]')
r('one = {l: subject(M[(M.layer == l)], "area", ["type"]) for l in SIZE}\n','')
open('code.txt','w').write(s)
E
v/bin/python patch.py && time v/bin/python dev.py > dev2.out 2>dev2.err; tail -5 dev2.err
diff <(sed 's/np.float64(\([^)]*\))/\1/g;s/np.int64(\([^)]*\))/\1/g' dev.out) dev2.out | grep '^>' | cut -c1-900 | grep -v '\[.*s\]$' | head -230; date -u
```

```
50:Raw data files can be opened with Excel or compatible software.  
94:… … … … … AB2_Rad_S4_raw information.xls 
164:Raw data files can be opened with Excel or compatible software. 
172:.seg file generated by Espina software, which contains raw information of synaptic junctions  

real	1m21.235s
user	4m3.322s
sys	0m0.504s
  return np.r_[0, np.cumsum(2 * total)] * size.prod() ** 2 / (n * (n - 1))
entries/montero-crespo-2020/ca1.py:323: RuntimeWarning: invalid value encountered in divide
  return np.r_[0, np.cumsum(2 * total)] * size.prod() ** 2 / (n * (n - 1))
entries/montero-crespo-2020/ca1.py:323: RuntimeWarning: invalid value encountered in divide
  return np.r_[0, np.cumsum(2 * total)] * size.prod() ** 2 / (n * (n - 1))
> ######## code finding-missing-stacks
> ######## code finding-sr-symmetric-counts
>       AS held  SS held  % SS held  AS printed  SS printed  % SS printed
> case                                                                   
> AB1       803       47     5.5294         647          25        3.7202
> AB2      1214       57     4.4847         897          24        2.6059
> AB3      1288       59     4.3801        1048          39        3.5879
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > p2.py <<'E'
s=open('code.txt').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('''        b = np.array([[box[0, 0] + m.left, box[0, 1] - m.right], [box[1, 0] + m.top, box[1, 1] - m.bottom], [box[2, 0] + m.front, box[2, 1] - m.back]])
        q = p[i]''','''        b = np.array([[bounds[0, 0] + m.left, bounds[0, 1] - m.right], [bounds[1, 0] + m.top, bounds[1, 1] - m.bottom], [bounds[2, 0] + m.front, bounds[2, 1] - m.back]])  # this frame is set from the bounding box
        q = p[i]''')
r('''print("\\nAll centroids in the box less''','''print("Synapses per stack in these boxes (smallest, median):", min(len(x[3]) for x in sub), np.median([len(x[3]) for x in sub]), "; flagged ones that fall outside their box:", sum(int((T[(T.layer == x[0]) & (T.case == x[1]) & (T.stk == x[2])].cf_spatial == 1).sum()) - len(x[3]) for x in sub))
print("Synapses per stack in the next boxes (smallest, median):", min(len(x[3]) for x in inner), np.median([len(x[3]) for x in inner]))
print("\\nAll centroids in the box less''')
open('code.txt','w').write(s)
E
v/bin/python p2.py
# synthetic checks of the space functions, in parallel with the rerun
cat > syn.py <<'E'
import sys; sys.path.insert(0,'entries/montero-crespo-2020')
import numpy as np, ca1
from concurrent.futures import ProcessPoolExecutor
box=np.array([[0,8000.],[0,6000.],[0,5000.]])
rng=np.random.default_rng(1)
def csr(n): return box[:,0]+(box[:,1]-box[:,0])*rng.random((n,3))
# estimators against theory
r=np.linspace(0,2000,60); g=np.stack(np.meshgrid(*[(np.arange(16)+.5)/16*b[1] for b in box],indexing='ij'),-1).reshape(-1,3)
o=np.mean([ca1.fgk(csr(250),box[:,0],box[:,1],r,g) for _ in range(60)],0)
lam=250/np.prod(box[:,1]); th=1-np.exp(-lam*4/3*np.pi*r**3); k=4/3*np.pi*r**3
print('max |F-th|',abs(o[0]-th).max(),'|G-th|',abs(o[1]-th).max(),'K ratio at 1000,2000',o[2][30]/k[30],o[2][-1]/k[-1])
def hard(n,d):
    p=[]
    while len(p)<n:
        q=csr(1)[0]
        if not p or min(np.linalg.norm(np.array(p)-q,axis=1))>d: p.append(q)
    return np.array(p)
def clus(n): 
    c=csr(n//5); p=(c[:,None]+rng.normal(0,300,(len(c),5,3))).reshape(-1,3); return p[((p>box[:,0])&(p<box[:,1])).all(1)]
for name,mk in (('CSR',lambda:csr(250)),('hard core 500',lambda:hard(250,500)),('clusters',lambda:clus(250))):
    with ProcessPoolExecutor(2) as ex: o=list(ex.map(ca1.csr_test,[(mk(),box,100+i) for i in range(20)]))
    print(name,'all inside',np.mean([all(x[c]==0 for c in 'FGK') for x in o]),'null leaves',np.mean([x['null'] for x in o]),{c:np.mean([x[c]>0 for x in o]) for c in 'FGK'})
E
(v/bin/python syn.py > syn.out 2>&1 &) ; v/bin/python dev.py > dev2.out 2>dev2.err; tail -3 dev2.err; sleep 2; cat syn.out
grep -n -A62 'claim:figs2-1' dev2.out | head -75 | cut -c1-200
```

```
max |F-th| 0.0028859538081500435 |G-th| 0.015531181668121063 K ratio at 1000,2000 1.0117140580526214 1.0041135156416696
CSR all inside 0.7 null leaves 0.5116161616161616 {'F': np.float64(0.05), 'G': np.float64(0.15), 'K': np.float64(0.25)}
hard core 500 all inside 0.0 null leaves 0.5116161616161616 {'F': np.float64(0.55), 'G': np.float64(1.0), 'K': np.float64(1.0)}
clusters all inside 0.0 null leaves 0.5181818181818182 {'F': np.float64(1.0), 'G': np.float64(1.0), 'K': np.float64(1.0)}
318:######## code claim:figs2-1-random-distribution
319-Stacks without a usable box: [('SR', 'AB2', 'S4')] ; synapses in the boxes: 13371 of 20818
320-
321-Stacks whose functions stay inside the envelope at all 128 distances, claim's seed:
322-        stacks  all_three_inside  F  G  K  all_three_short_range  null_leaves
323-layer                                                                       
324-SO         15                 0  7  4  0                      0       0.5064
325-dSP        15                 0  6  3  1                      0       0.5165
326-sSP         9                 0  0  1  0                      0      0.50954
327-SR          8                 0  3  2  0                      0      0.48864
328-SLM        15                 1  8  4  2                      1      0.51111
329-
330-Share of stacks inside per layer, five seeds:
331-          0        1000     2000     3000     4000
332-layer                                             
333-SO           0 0.066667        0        0 0.066667
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -c "import yaml" 2>&1; cat > p3.py <<'E'
s=open('code.txt').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('''    inside_ = list(pool''','''    draw = np.random.default_rng(seed + 1)
    size = np.array([8000.0, 6000.0, 5000.0])
    known_random = pd.DataFrame(pool.map(ca1.csr_test, [(size * draw.random((200, 3)), np.c_[np.zeros(3), size], seed + 700 + i) for i in range(40)]))
    inside_ = list(pool''')
r('''print("\\nShare of stacks inside per layer, five seeds:")''','''print("\\nReference, 40 patterns made at random (200 points in a box of 8 x 6 x 5 um): share with all three functions inside", (known_random[list("FGK")] == 0).all(axis=1).mean(), "; at short range", known_random.short.mean())
print("\\nShare of stacks inside per layer, five seeds:")''')
r('''#%% code finding-invalid-sas-values''','''#%% code finding-undocumented-tags
# The tags that carry shape and target in NRFB-7N5, most frequent parts. Neither data descriptor explains them.
print(T[T.layer.isin(FULL)].tags.dropna().astype(str).str.split(";").explode().str.strip().value_counts().head(14).to_string())
#%% code finding-invalid-sas-values''')
r('''print("SR stacks with a counting frame:"''','''print("File types: 6HRE-F2Y", pd.Series([n.rsplit(".", 1)[-1] for n in ca1.listing(ca1.D1)]).value_counts().to_dict(), "; NRFB-7N5", pd.Series([n.rsplit(".", 1)[-1] for n in ca1.listing(ca1.D2)]).value_counts().to_dict())
print("Files named after light microscopy, thickness, Nissl or volume fraction:", [n for d in (ca1.D1, ca1.D2) for n in ca1.listing(d) if any(w in n.lower() for w in ("light", "thick", "nissl", "fraction", "semithin", "toluidine"))])
print("SR stacks with a counting frame:"''')
r('''print("area and junction surface, per layer''','''print("per case, linear: area and curvature", {c: round(ca1.r2(g.area, g.curvature), 3) for c, g in M.groupby("case")}, "; area and junction surface", {c: round(ca1.r2(g.area, g.junction_surface), 3) for c, g in M.groupby("case")}, "; area and junction volume", {c: round(ca1.r2(g.area, g.junction_volume), 3) for c, g in M.groupby("case")})
print("area and junction surface, per layer''')
r('''print("Supplementary file 1L, layers, log-normal''','''print("per case, log-normal sigma and mu:", {ty: {c: (round(np.log(g.area).std(ddof=0), 3), round(np.log(g.area).mean(), 3)) for c, g in M[M.type == ty].groupby("case")} for ty in ("AS", "SS")})
print("Supplementary file 1L, layers, log-normal''')
r('''print("\\nFirst reading, % SS among''','''print("\\nPer case, % on shafts, AS and SS:\\n", (100 * Q.assign(s=Q.spine == "shaft").groupby(["layer", "type", "case"]).s.mean()).unstack().to_string())
print("\\nFirst reading, % SS among''')
r('''print("\\nShares of each shape in SS and in AS''','''print("\\nPer case, % horseshoe-shaped among SS and AS:\\n", (100 * Z.assign(h=Z["shape"] == "horseshoe").groupby(["layer", "type", "case"]).h.mean()).unstack().to_string())
print("\\nShares of each shape in SS and in AS''')
open('code.txt','w').write(s)
E
v/bin/python p3.py; v/bin/python dev.py > dev3.out 2>dev3.err; tail -4 dev3.err; grep -n -A4 'Reference, 40\|File types\|per case, l\|per case, log' dev3.out | cut -c1-600; grep -n -A17 'undocumented' dev3.out; ls $HOME/work/encore-registry/encore-registry/tools; sed -n 1,40p $HOME/work/encore-registry/encore-registry/entries/fouke-2025/entry.yaml >/dev/null; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n -i 'hippocampus-extension\|variables\|description' desc.txt | head; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'.replace('entries','entries')))
print(n['metadata'],n['nbformat_minor'],n['cells'][0].keys())
print(''.join(n['cells'][0]['source'])[:2500]); print(''.join(n['cells'][-1]['source'])[:2500])
E
grep -n "def \|em dash\|rather\|—" ~/work/encore-registry/encore-registry/tools/entry.py | head -60
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
107:File types: 6HRE-F2Y {'seg': 18, 'xlsx': 10, 'xls': 9, 'pdf': 2} ; NRFB-7N5 {'txt': 90, 'xls': 90, 'seg': 45, 'pdf': 2}
108-Files named after light microscopy, thickness, Nissl or volume fraction: []
109-SR stacks with a counting frame: [('SR', 'AB3', 'S4')]
110-Synapses with a target or shape tag in 6HRE-F2Y spreadsheets: 0
111-[25.6s]
--
350:Reference, 40 patterns made at random (200 points in a box of 8 x 6 x 5 um): share with all three functions inside 0.675 ; at short range 0.725
351-
352-Share of stacks inside per layer, five seeds:
353-          0        1000     2000     3000     4000
354-layer                                             
--
762:per case, linear: area and curvature {'AB1': 0.018, 'AB2': 0.018, 'AB3': 0.07, 'AB4': 0.061, 'M17': 0.06} ; area and junction surface {'AB1': 0.891, 'AB2': 0.967, 'AB3': 0.945, 'AB4': 0.951, 'M17': 0.962} ; area and junction volume {'AB1': 0.886, 'AB2': 0.912, 'AB3': 0.913, 'AB4': 0.883, 'M17': 0.916}
763-area and junction surface, per layer, linear: {'SLM': 0.964, 'SO': 0.966, 'dSP': 0.952, 'sSP': 0.911}
764-[0.0s]
765-
[... 81 more lines not kept]
```

```
115:##### https://data-proxy.ebrains.eu/api/v1/public/datasets/99faade4-eb61-4007-8ed1-14a5a9392463/DataDescriptor_FIBSEM-HumanHippocampus-Extension.pdf
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 5 dict_keys(['cell_type', 'id', 'metadata', 'source'])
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

[... 95 more lines not kept]
```

**Agent**

Before writing the record I'll read what `check` enforces and how `handover` strips conclusions. I'll also look at the synapses tagged `duplicated` and `warning`.

**Agent calls Bash**

```bash
sed -n 182,505p tools/entry.py; sed -n 688,731p tools/entry.py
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

[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import pandas as pd
T=pd.read_pickle('L.pkl')['T']
for w in ('duplicated','warning'):
    b=T[T.tags.astype(str).str.contains(w)]
    print(w,len(b),b.groupby(['layer','case','stk']).cf.agg(['size','sum']).to_string())
print(T[T.tags.astype(str).str.contains('duplicated')][['layer','case','stk','number','type','cf','tags']].to_string())
E
```

```
duplicated 13                 size  sum
layer case stk           
SLM   AB1  S2      2  1.0
      AB4  S1      2  0.0
SO    M17  S1      2  2.0
dSP   AB4  S1      2  0.0
           S2      2  2.0
           S3      1  0.0
      M17  S3      2  0.0
warning 212                 size  sum
layer case stk           
SLM   AB1  S2      2  1.0
      AB2  S1      1  0.0
           S2      1  0.0
      AB3  S1      1  0.0
      AB4  S1      7  0.0
      M17  S1     21  0.0
           S3      1  0.0
SO    AB2  S3      4  0.0
      AB3  S1      1  0.0
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
for f in glob.glob('**/*attempt*.json',recursive=True)[:3]:
    if 'schema' in f:
        d=json.load(open(f)); print(f); print(json.dumps(d['properties']['outcomes'])[:2600]); print(json.dumps(d['properties']['findings'])[:2600]); print(json.dumps(d['properties']['provenance'])[:1500])
E
grep -n -o -i '.\{260\}unbiased.\{300\}' paper/10.7554-elife.57013.txt | tail -4; grep -n -o -i '.\{200\}artifact.\{250\}' paper/10.7554-elife.57013.txt | tail -4; grep -n "LONG_LITERAL\|MAX_LITERAL" tools/entry.py | head -5; ls questions | head -3; grep -c '^- id' claims/montero-crespo-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "def schema" -A9 tools/entry.py; S=$(find . -name 'attempt*.json' -not -path './tools/api*' | head -3); echo $S; for f in $S; do python3 -c "
import json,sys
d=json.load(open('$f')); p=d.get('properties',d); print(json.dumps(p.get('outcomes'))[:3500]); print(json.dumps(p.get('findings'))[:2500])"; done
grep -n -o -i '.\{200\}\(counting frame\|CF)\|three-dimensional counting\|exclusion\).\{300\}' paper/10.7554-elife.57013.txt | cut -c1-600 | tail -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i 'counting frame\|exclusion' paper/10.7554-elife.57013.txt | cut -c1-900 | tail -5; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper only says "unbiased counting frame". My docstring credited it with the three-planes detail, so I'll fix that. Then I'll build the notebook, entry files and attempt record from one source.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > texts.py <<'E'
HELD="63 of the paper's 75 stacks are held. sSP and SR lack cases AB4 and M17, so these two layers have three subjects."
FRAME="Eight of nine SR stacks carry no counting frame. Assumed here, for seven of them, is a frame with the median margins of the 45 frames deposited for the other layers, applied with the inclusion rule that agrees with the files' own flags (94.9% of the sSP synapses compared). The paper says only that an unbiased counting frame was used (Results, Synaptic density, paragraph 1), so the lab's other frames are the best guide to its size. AB2 S4 has no edge distances and is left out."
ARTI="The factors for fixation artifacts, 0 to 20% of each stack's volume, are not in the paper or the files (Methods, FIB/SEM technology), so reading (a) has the shrinkage correction only."
TAGS="Targets are deposited for SO, dSP and SLM only, so the parts on sSP and SR are not evaluated, and pooled values cover three layers in place of five."
SHP="Shapes are deposited for SO, dSP and SLM (and one SR stack, not used), so the parts on sSP and SR are not evaluated, and pooled values cover three layers in place of five."
SIZE="SAS measures are deposited for SO, dSP and SLM (five cases), sSP (three cases) and two of nine SR stacks. SR is left out of the tests, and AB4 and M17 have no sSP."
UN="The outcome is partial because layers are missing from the datasets, not because a held layer disagrees."
LM="No light microscopy measurement is in either dataset (the files are FIB/SEM segmentations, spreadsheets and frame volumes), and the paper names no archive for them."
R={}
def c(id,outcome,notes,dev=(),measured=None,assumed=False,seed=False,by=None,cell=None):
    R[id]=dict(outcome=outcome,notes=notes,dev=list(dev),measured=measured,assumed=assumed,seed=seed,by=by,cell=cell or id)
RE,PA,NO,BL="reproduced","partially_reproduced","not_reproduced","blocked"
c("link-per-case-counts",PA,"The datasets hold 21 of the paper's 25 case and layer pairs. All 15 of SO, dSP and SLM match the printed AS and SS counts exactly. The three sSP pairs are within 7% (AS 1,114, 1,272 and 1,215 against 1,063, 1,242 and 1,180; SS 33, 40 and 32 against 31, 43 and 30). So 18 of 21 pairs are within 10% on both counts. The three SR pairs are not, with the frame assumed here: AS are 3 and 6% above the print in AB1 and AB3 and 22% below in AB2, where one stack has no usable frame, and SS are 31 to 71% above. Absent are sSP and SR of AB4 and M17.",[HELD,FRAME],assumed=True)
c("density-overall",RE,"Reading (a), deposited volumes corrected for shrinkage, gives 0.636 synapses per cubic micrometre over the five layers. Reading (b), the printed volumes, gives 0.698 over the four layers other than SR. Both are within 0.067 of 0.67. Without shrinkage correction the value is 0.756, within 0.07 of the 0.70 of Table 1. With each of the 45 deposited frames' margins used for SR in turn, (a) runs from 0.629 to 0.643. The printed densities of the cases held average 0.705, so the missing cases of sSP and SR raise the mean, and the missing artifact correction lowers (a).",[HELD,FRAME,ARTI,"Reading (b) cannot be done for SR, as the files give no counts in the paper's own frame there."],[.636],True)
c("fig2a-density-by-layer",RE,"Under reading (a) sSP is highest (0.952) and SO lowest (0.405), SLM is 0.469, and all three are within tolerance, SO and SLM by less than 0.001. The ANOVA gives p = 0.0035, and only sSP against SO (Tukey p = 0.0032) and sSP against SLM (p = 0.0091) differ. The same two pairs differ with each of the 45 deposited frames' margins used for SR, and with SR left out. Under reading (b), without SR, the order and both differences hold (p = 0.00015 and 0.00037), but dSP against sSP differs too (p = 0.0062) and sSP is 1.141, above tolerance; the printed values of the same cases and layers behave the same way (dSP against sSP p = 0.025, sSP 1.107). The values under (a) agree partly by chance, as the absent low-density cases of sSP raise its mean and the absent artifact correction lowers it.",[HELD,FRAME,ARTI,"The two readings of the criterion differ, reproduced under (a) and partially under (b). (a) is adopted because it is the one that covers all five layers."],[.952,.405,.469],True)
c("figs2-1-random-distribution",NO,"The three functions stay inside the envelope in 1 of 62 stacks, one in SLM and none in SO, dSP, sSP or SR. Of 40 patterns made at random and tested the same way 67.5% stay inside, so the strictness of a pointwise envelope does not explain it. Limiting the comparison to a quarter of the box's shortest side also leaves 1 of 62. Leaving out the faces of the stack leaves 4 of 62, and the synapses of the files' orthogonal frame 2 of 44. No layer reaches half its stacks in any version. K leaves in 59 of 62 stacks, F in 38 and G in 48. In sSP and dSP G is mostly below the envelope at a few hundred nm, as expected of objects that cannot overlap, and K is mostly above it at larger distances. Under the five seeds the share of stacks inside per layer is 0 to 12.5%.",["63 of 75 stacks are held, and SR AB2 S4 has no usable box, which leaves 62.","The functions are reimplemented from spatstat's defaults for three dimensions (Kaplan-Meier for F and G, translation correction for K, 128 distances up to half the diagonal of the box). The paper gives no settings (Methods, Morphological and spatial measurements).","The sections of a stack are shifted against each other, so each stack is tested in the largest upright box inside all its sections, which holds 13,371 of 20,818 synapses."])
c("fig2b-intersynaptic-distance",RE,"With all synapses, reading (a), the mean distance is smallest in sSP (590.8 nm) and largest in SO (760.0 nm), both within tolerance. The ANOVA gives p = 0.0082, and sSP against SO is the only pair that differs (Tukey p = 0.0041; the paper prints 0.0027). Readings (b) and (c) give the same single pair (p = 0.0031 and 0.0029) with both values within tolerance. In the frame of the -Spatial files, which sSP and SR lack, the layers do not differ (p = 0.11).",[HELD,"Whether synapses outside the frame count is not stated. All three readings of the criterion are shown and agree.",FRAME+" Reading (a), which decides the outcome, needs no frame."],[590.8,760.0])
c("density-distance-correlation",RE,"The correlation is negative under every reading. With one point per subject and layer, reading (b), R2 is 0.885 (21 points); with one per layer, reading (c), 0.906 (5 points). Both are within 0.09 of 0.90. With one per stack, reading (a), it is 0.802 (62 points), just below the tolerance. With the printed volumes, without SR, (b) is 0.842 and (c) 0.899.",[HELD,FRAME,ARTI,"The paper does not say what a point is. Two of the three readings of the criterion match."],[.885],True)
c("fig2c-as-ss-ratio",PA,"SS are 5.90% in SO, 6.80% in dSP and 10.76% in SLM, equal to the paper, and 6.18% over all layers, within tolerance. sSP (2.83%) and SR (5.12%) are outside. For sSP the printed counts of the three cases held give 2.90%, so the absent cases explain it. For SR they give 3.28%, so the files hold more SS there than the paper counts. The 5 by 2 test is significant (p = 4e-39), AS exceed 85% in every layer, and SLM has the highest share of SS.",[HELD,FRAME],[6.18,5.90,6.80,2.83,5.12,10.76],True)
c("fig2c-ss-more-in-slm",RE,"SS are 10.76% of the synapses in SLM, against 5.90% in SO (p = 3e-11), 6.80% in dSP (p = 4e-09), 2.83% in sSP (p = 1e-39) and 5.12% in SR (p = 2e-14). Yates' version gives the same decisions. By case the SLM share runs from 7.0 to 15.6%.",[HELD,FRAME],assumed=True)
c("fig2c-as-lower-in-dsp",PA,"AS are fewer in dSP than in sSP (SS 6.80 against 2.83%, p = 5e-16). Against SR the direction holds (5.12%) but not the threshold (p = 0.0050). With every SR synapse counted, in or out of a frame, SR has 4.70% SS and p = 0.0001. The result for SR therefore depends on the frame, which the files lack.",[HELD,FRAME],assumed=True)
c("sup1b-most-synapses-on-spines",PA,"Spines hold more than half of the synapses in SO, dSP and SLM. SLM has the highest share on shafts, 40.8%, within tolerance of 40.88. sSP, said to have the lowest, has no targets in the files. The pooled value, 25.75% on shafts, covers three layers; Supplementary file 1B gives 25.08% for the same three and 20.90% for all five. By case the share on shafts in SLM runs from 21 to 58%.",[TAGS])
c("sup1b-spiny-over-aspiny-shafts",PA,"Spiny shafts have more synapses than aspiny ones in SO (263 and 145) and dSP (297 and 129) and fewer in SLM (183 and 361), as stated. Both readings of the test are significant (by layer p = 2e-33; within layers p at most 5e-09). sSP and SR cannot be tested. "+UN,[TAGS,"The paper does not say what table was tested. Both readings of the criterion are shown and agree."])
c("fig5-axospinous-as-most-abundant",NO,"Axospinous AS are the most abundant type in the three layers held (76.5% in SO, 79.4% in dSP, 56.9% in SLM). Axodendritic AS come second in SO and SLM, but in dSP axodendritic SS do (224 against 202, 9.99 and 9.01%), where the paper has 176. So the stated ranks do not hold in every layer, and the criterion is met neither in full nor in part. The excess comes from case AB2, with 92 against 44 printed, 54 of them in stack S3. Pooled over three layers the shares are 72.8, 14.2, 11.5 and 1.42%; three of these miss tolerances set for five layers, and Supplementary file 1B gives 73.5, 14.3, 10.8 and 1.45% for the same three. The outcome turns on the tags of one case.",[TAGS],[72.83,14.24,11.51,1.42])
c("sup1c-axodendritic-more-in-slm",PA,"Target types differ between the three layers held (p = 1e-53). Axodendritic AS are 22.6% in SLM against 14.6% in SO and 9.0% in dSP, and axodendritic SS 18.2% against 8.4 and 10.0% (all four p below 1e-08). Both SLM values are within tolerance. The four comparisons with sSP and SR cannot be made. "+UN,[TAGS],[22.58,18.23])
c("sup1d-so-against-dsp",PA,"Axodendritic AS are more frequent in SO than in dSP (14.6 against 9.0%, p = 3e-08). Axospinous AS are fewer (76.5 against 79.4%), but at p = 0.028, short of the threshold; the paper has 76.48 against 81.16%. The files have 48 more SS on shafts in dSP than the paper, all in case AB2, which lowers the dSP share. Without stack AB2 S3, where most of them are, dSP has 85.0% axospinous AS and p = 4e-11.",["Tested on the deposited tags, which in dSP differ from the paper's counts (see the finding on dSP targets)."])
c("fig4l-as-prefer-spines",PA,"Most AS are on spines in the three layers held; shafts have 16.0% in SO, 10.2% in dSP and 28.4% in SLM, the last within tolerance of 28.30. The spine head has at least 99.6% of the axospinous AS in each. The pooled share on shafts, 16.4%, covers three layers; Supplementary file 1H gives 16.3% for the same three and 12.78% for all five. "+UN,[TAGS])
c("fig4m-ss-prefer-shafts",PA,"Most SS are on shafts in the three layers held; spines have 5.7% in SO, 13.9% in dSP and 11.3% in SLM. Spiny shafts have more SS than aspiny ones in SO (98 and 51) and dSP (190 and 34), and fewer in SLM (101 and 142). Over the three layers 10.98% of SS are on spines and 85.5% of those on the head, both within tolerance. sSP and SR cannot be tested. "+UN,[TAGS],[10.98,85.53])
c("as-shaft-preference-by-layer",PA,"Axodendritic AS are more often on spiny shafts in SO (165 and 94) and on aspiny shafts in SLM (82 and 219), as stated. sSP, the third layer, has no targets in the files. "+UN,[TAGS])
c("target-association",PA,"In SO, dSP and SLM SS are over-represented on shafts, on spiny and aspiny shafts alike, under both readings of the comparison. The largest p is 7e-08, for aspiny shafts against all other targets in dSP. SS on shafts are 94, 86 and 89% against 16, 10 and 28% of AS. sSP and SR cannot be tested. "+UN,[TAGS])
c("shaft-types-as-ss",PA,"Under the first reading all six directions that can be tested hold. SS are the majority on spiny shafts in dSP (64%) and SLM (55%) and not in SO (37%), and AS are the majority on aspiny shafts in all three, most of all in dSP (74%). The other four directions, on sSP and SR, cannot be tested, so the criterion's bar of eight of ten cannot be applied as written. Under the second reading SS fall on spiny shafts more than AS do in all three layers, SO included (66 against 64%). "+UN,[TAGS,"The criterion's count of directions is applied to the six the files can test."])
c("figs5-1c-multisynaptic-spines",PA,"Spines with several heads are 1.38% of the spines, within tolerance of 1.39. Spines with several synapses are 1.87%, just below the tolerance around 2.11, and below the 2.42% that Supplementary file 1I gives for the same three layers (8, 31 and 34 spines in SO, dSP and SLM against 15, 42 and 37). Both kinds occur in all three layers, and spines whose only synapse is symmetric are 0.54%.",[TAGS,"The files record shared spines and further heads as notes in the tags (such as \"comparte espina asym 157\" and \"dos cabezas 45\"). The rule that turns them into spines was made here, and spines are counted from synapses inside the counting frame."],[1.87,1.38])
c("fig2ef-macular-most",PA,"Macular synapses are 84.8% of AS and 79.2% of SS over the three layers held, and at least 76% in each. Perforated synapses come second among AS and horseshoe-shaped ones among SS (13.1%), in every layer. Three of the four values are within tolerance. Perforated AS, 9.15%, are above it; Supplementary file 1J gives 9.09% for the same three layers and 8.13% for all five.",[SHP],[84.76,79.16,9.15,13.06])
c("fig2e-complex-as-in-slm",PA,"Complex AS are 17.8% in SLM against 13.9% in SO (p = 0.00011) and 14.5% in dSP (p = 0.00036). Horseshoe-shaped AS are 7.24% against 3.21% (p = 5e-11) and 3.65% (p = 1e-10). All four comparisons that can be made hold at p < 0.001, and the four with sSP and SR cannot be made. "+UN,[SHP])
c("figs2-2e-slm-complex-on-shafts",PA,"In SLM 33.2% of axodendritic AS have a complex shape against 19.9% of axospinous ones (p = 4e-06). In SO and dSP complex shapes are less frequent on shafts (10.8 against 16.5%, and 12.4 against 17.5%). sSP and SR cannot be tested. "+UN,[SHP])
c("fig2f-ss-shapes-same-across-layers",PA,"The shapes of SS do not differ between SO, dSP and SLM (3 by 4 table, p = 0.23; the smallest pairwise p is 0.028). Three of the ten pairs of layers can be compared, so the absence of a difference is shown for part of the claim only. "+UN,[SHP])
c("horseshoe-more-in-ss",PA,"Horseshoe-shaped synapses are more frequent among SS in SO (13.3 against 3.2%, p = 4e-11) and dSP (14.2 against 3.6%, p = 5e-17). In SLM the direction holds (11.9 against 7.2%) but not the threshold (p = 0.0039). Macular synapses are more frequent among AS in dSP (85.5 against 76.2%, p = 2e-05), against the second half of the claim. The claims file notes that the paper's printed counts give the same two exceptions.",[SHP])
c("fig6a-as-larger-than-ss",NO,"AS measure 89,159 square nm and SS 67,507, both within tolerance, and AS are larger in four of five subjects. The MW test on subject means gives p = 0.056, above 0.05, where the paper has 0.032. The criterion needs the test for either grade. In AB3 the two are nearly equal (85,819 and 87,516). Adding the two SR stacks that have SAS leaves p at 0.056. With five subjects a side the exact test moves in steps, and 0.056 is the first above 0.05. The subject means lack SR in all cases and sSP in two, so this miss is weak evidence against the paper.",[SIZE],[89159,67507])
c("fig6a-as-ss-area-by-layer",PA,"AS are larger than SS in dSP (p = 0.032) and SLM (p = 0.0079), and not significantly in SO (p = 0.31). In sSP AS are larger (77,215 against 51,871 square nm) with p = 0.20, but three subjects a side cannot give an exact p below 0.1. SR cannot be tested.",[SIZE])
c("size-same-across-layers",RE,"None of the four ANOVAs across SO, dSP, sSP and SLM is significant, for AS area (p = 0.21), SS area (p = 0.095), AS perimeter (p = 0.38) and SS perimeter (p = 0.26). Layer means run from 77,215 to 93,480 square nm for AS and from 51,871 to 85,638 for SS, so the SS difference is large but not significant with these subject numbers.",[SIZE+" The ANOVAs therefore cover four of the five layers."])
c("perimeter-as-ss-no-difference",PA,"Mean perimeters are 1,458 nm for AS and 1,394 for SS, both within tolerance, and do not differ over all layers (MW p = 0.42) or within SO, dSP, sSP or SLM (p = 0.84, 1.0, 0.70 and 0.15). The test within SR cannot be made, and the one within sSP has three subjects a side, too few to reach p < 0.05. "+UN,[SIZE],[1458.5,1394.1])
c("area-perimeter-correlated",RE,"The linear R2 of area and perimeter is 0.799 for all synapses, 0.804 for AS and 0.803 for SS, all within tolerance. In logarithms it is 0.877, 0.880 and 0.885, also within. By case the linear value runs from 0.769 to 0.842.",[SIZE,"The form of the fit is not stated. Both readings of the criterion match."],[.799,.804,.803])
c("size-distribution-skewed",RE,"All twelve skewness values of the area are positive, from 1.34 to 3.54, and each median is below its mean.",[SIZE+" For this claim SR is taken from the two stacks that have SAS, 623 AS and 23 SS, one of them without a counting frame."])
c("fig6b-size-distributions-overlap",NO,"Of 17 KS tests on single synapses 10 are significant at p < 0.001. AS and SS differ over all layers (distance 0.11, p = 4e-09), in sSP (0.26) and in SLM (0.22). Of the pairs of layers, sSP differs from each other layer for AS (0.09 to 0.12), and four of six pairs differ for SS (0.17 to 0.36). The distances are small for AS, so the distributions do overlap, but the paper's test at the synapse as unit finds the differences. KS tests on histograms of 30 bins find almost none (smallest p = 0.0009), which may be how the paper reached its result. By case, AS and SS differ at p < 0.001 in AB1, AB4 and M17.",[SIZE])
c("figs6-2-lognormal-fit",RE,"By maximum likelihood, reading (a), all eight parameters are within tolerance. For AS sigma is 0.704, mu 11.12, alpha 2.39 and beta 63,199; for SS 0.707, 10.89, 2.50 and 54,610. The KS distance is 0.037 and 0.041 for the log-normal and 0.023 and 0.025 for the log-logistic. Layer fits are close to Supplementary file 1L (for SS in SLM 0.61 and 10.80 in both), apart from sSP, where two cases are missing. Least squares on the histogram, reading (b), puts six of eight within.",[SIZE,"The paper does not give EasyFit's method. Two readings of the criterion are shown and (a) matches."],[.704,11.118,.707,10.890,2.392,63199,2.498,54610])
c("fig6c-axodendritic-as-larger-only-slm",PA,"In SLM axodendritic AS are larger than axospinous AS in area (159,586 against 98,126 square nm) and perimeter, both p = 0.0079. In SO and dSP no test is significant (area p = 0.42 and 0.22). Over all layers held the difference is significant too (130,290 against 96,303, p = 0.0079, and the same for perimeter), where the paper has none, and the axodendritic mean is above tolerance. These totals hold no sSP or SR, so SLM weighs more in them than in the paper.",[TAGS],[130290,96303])
c("fig6d-axodendritic-ss-larger-only-slm",PA,"In SLM axodendritic SS are larger than axospinous SS (62,600 against 41,130 square nm, p = 0.032, as printed). In SO and dSP the difference is not significant (p = 0.39 and 0.056). Over all layers held it is (p = 0.032), against the claim. Both means are within tolerance.",[TAGS],[75167,49144])
c("fig6e-macular-as-smaller",PA,"Macular AS are smaller than each other shape in area and perimeter over the layers held (Tukey p at most 5e-08) and in area in SO, dSP and SLM (p at most 0.0003). Perimeter per layer gives the same. The macular mean is 71,307 square nm and the complex mean 206,528 (three shapes) or 199,720 (subject means), within tolerance. sSP and SR cannot be tested. "+UN,[SHP],[71307,206528])
c("fig6f-macular-ss-not-significant",NO,"Macular SS are the smallest (59,615 against a complex mean of 116,219 square nm, both within tolerance), but the ANOVA finds the difference. Macular differs from perforated (p = 0.0005) and fragmented SS (p = 0.0027), not from horseshoe-shaped ones (p = 0.099). Perforated and fragmented SS number 45 and 14 over the three layers, so their subject means rest on few synapses.",[SHP],[59615,116219])
c("shape-size-same-across-layers",NO,"Of 16 ANOVAs across SO, dSP and SLM three are significant at p < 0.05, the perimeter of horseshoe-shaped AS (p = 0.021), and the area of horseshoe-shaped (p = 0.030) and fragmented SS (p = 0.044). Horseshoe-shaped SS measure 101,226, 114,529 and 66,641 square nm in SO, dSP and SLM. None would survive a correction for 16 tests, which the paper does not mention, and the paper's ANOVAs had two more layers.",[SHP])
c("curvature-weakly-correlated",RE,"The linear R2 of curvature with area is 0.040 for all synapses, 0.042 for AS and 0.008 for SS, and with perimeter 0.075, 0.080 and 0.008. All six are within 0.03. In logarithms none exceeds 0.031. By case the value for area runs from 0.018 to 0.070.",[SIZE,"The form of the fit is not stated. The linear reading matches in full."],[.040,.042,.008,.075,.080,.008])
c("figs6-3a-curvature-no-difference",NO,"Mean curvature is 0.0481 for AS and 0.0459 for SS, within tolerance, and does not differ between them (MW p = 0.55). Between layers the ANOVA is just significant for SS (p = 0.048; dSP 0.043 against sSP 0.054, Tukey p = 0.040) and just not for AS (p = 0.051). sSP has the most curved synapses and only three subjects here, so the result could change with the two that are missing.",[SIZE],[.0481,.0459])
c("figs6-1cd-curvature-distribution",PA,"All twelve skewness values of the curvature are positive, and each median is below its mean. The overlap is not reproduced in full. Of 17 KS tests four are significant at p < 0.001, all between layers for AS, sSP against SO, dSP and SLM (distances 0.12, 0.09 and 0.14) and dSP against SLM (0.06). AS and SS do not differ over all layers (p = 0.29) or in any layer.",[SIZE+" For the skewness SR is taken from the two stacks that have SAS."])
c("figs6-3cd-curvature-targets",PA,"Curvature does not differ between axospinous and axodendritic synapses over the layers held (MW p = 0.31 for AS and 1.0 for SS), or in SO, dSP or SLM. The smallest p is 0.056, for AS in dSP (0.049 on spines and 0.039 on shafts). sSP and SR cannot be tested. "+UN,[TAGS])
c("figs6-3e-fragmented-as-curved",PA,"Fragmented AS are more curved than macular AS over the layers held (0.0985 against 0.0427, p = 2e-08) and in SO (p = 0.0004), dSP (p = 2e-05) and SLM (p = 0.0007). sSP and SR cannot be tested. "+UN,[SHP])
c("figs6-3f-fragmented-ss-curved-slm",PA,"In SLM fragmented SS (0.062) are more curved than horseshoe-shaped (0.041, p = 0.0052) and perforated SS (0.036, p = 0.0009). Against macular SS (0.047) p is 0.053, where the paper has 0.048. Eight fragmented SS in three subjects are behind this.")
c("sas-area-tracks-junction-size",RE,"The linear R2 of SAS area with junction surface is 0.944 for AS and 0.968 for SS, and with volume 0.899 and 0.902. All four are within tolerance. In logarithms the values are 0.973, 0.975, 0.928 and 0.928, also within. By case the value for surface runs from 0.891 to 0.967.",[SIZE],[.944,.968,.899,.902])
c("density-differences-between-cases",PA,"In SO AB2 has a higher density than each other case under both readings (Tukey p at most 0.0082 under (a) and 0.022 under (b)). In SR AB4 and M17 are not in the files. Of the two comparisons left, AB3 is above AB1 (p = 0.048) and AB2 is not significantly so (p = 0.085, from two stacks).",[HELD,FRAME,ARTI,"Under reading (b) each stack takes a third of its case's printed volume, as the criterion says."],assumed=True)
c("sup1t-m17-more-ss-in-slm",RE,"SS are 15.6% in M17, equal to the paper, against 8.6% in AB1 (p = 0.0005), 7.0% in AB2 (p = 3e-06) and 9.1% in AB3 (p = 0.0002). AB4, which the claim leaves out, has 14.0% (p = 0.47).",(),[15.60])
c("sup1y-slm-targets-between-cases",RE,"Targets differ between cases in SLM (p = 6e-21). AB1 has the highest share of axospinous AS (76.9%) and the lowest of axodendritic AS (12.0%) and SS (9.3%). Its share of axospinous AS is above each other case (p at most 6e-07), and AB3 (59.2%) is above AB2 (42.0%, p = 0.0002) and M17 (39.3%, p = 4e-06). As in the paper's table, AB1 and AB3 do not differ in axodendritic SS at p < 0.001 (p = 0.032).")
c("ab4-perforated-as",PA,"Macular synapses are the largest group in every case and layer held, for AS and SS. AB4 has the highest share of perforated AS in SO (23.1%), dSP (18.9%) and SLM (14.5%). Of its 12 comparisons with the other cases 10 are significant at p < 0.001 under each reading. The exceptions are AB1 and AB2 in SLM under (a), and AB1 in SO and SLM under (b), the pairs the claims file expected from the printed counts.",[SHP])
c("fig1b-layer-thickness",BL,LM,by="data_missing",cell=0)
c("figs1-2-neuropil-over-90",BL,LM,by="data_missing",cell=0)
c("sup1a-neuropil-neurons-by-layer",BL,LM,by="data_missing",cell=0)
c("sup1o-lm-differences-between-cases",BL,LM,by="data_missing",cell=0)
c("synapse-counts",BL,"Twelve of the 75 stacks are in neither dataset, sSP and SR of AB4 and M17, so the totals cannot be counted. The 63 stacks held have 21,219 synapses. In a counting frame, assumed for SR, are 15,203 AS and 1,002 SS; the printed counts of the same cases and layers sum to 15,196 and 955. The counts per case are tested under link-per-case-counts.",by="data_missing",cell="context-synapse-counts")
c("sup1c-ssp-axospinous-as",BL,"The claim is about the targets of sSP synapses, and 6HRE-F2Y holds no postsynaptic targets.",by="data_missing",cell="finding-missing-stacks")
c("sup1c-axospinous-ss-dsp-slm",BL,"Four of the six comparisons are with sSP and SR, for which no postsynaptic targets are deposited. Of the other two, SLM is above SO (2.33 against 0.51%, p = 9e-06), and dSP is above SO (1.60%) at p = 0.0010, just over the threshold.",by="data_missing",cell="sup1c-axodendritic-more-in-slm")
c("fig2e-perforated-so-dsp",BL,"All four comparisons need the shapes of sSP and SR synapses. 6HRE-F2Y holds them for one SR stack only.",by="data_missing",cell="finding-missing-stacks")
c("figs6-3e-curvature-shape-by-layer",BL,"Three of the four comparisons need the shapes of sSP and SR synapses, which are not deposited. The fourth holds. Horseshoe-shaped AS are flatter in SLM than in dSP (0.054 against 0.086, p = 0.0046 with three layers in the ANOVA).",by="data_missing",cell="figs6-3e-fragmented-as-curved")
c("sup1r-ab4-larger-as-in-ssp",BL,"The claim is about case AB4 in sSP, and 6HRE-F2Y holds AB1, AB2 and AB3 only.",by="data_missing",cell="finding-missing-stacks")
A,B="ebrains-6hre-f2y","ebrains-nrfb-7n5"
F=[
("critical","metadata_error",[B],"finding-duplicate-spatial-file","The SAS positions of stack SO AB2 S2 are those of stack S1. AB2-mCA1-Or-S2-Spatial.xls and AB2-mCA1-Or-S2-Spatial.txt are byte-identical to the files of S1, with 390 rows where S2's own spreadsheet has 338 SAS, and the text file names S1's image stack. Any spatial analysis of S2 from its spreadsheet would analyse S1 twice. The right positions are in S2's .seg file."),
("major","data_missing",[A],"finding-missing-stacks","6HRE-F2Y holds sSP and SR of three cases (AB1, AB2, AB3), as its description says. The paper used five, so 12 of its 75 stacks, sSP and SR of AB4 and M17, are in neither dataset."),
("major","data_missing",[A],"finding-missing-stacks","Eight of the nine SR stacks have no counting frame, neither flags nor margins, so the synapses the paper counted there cannot be selected. Only AB3 S4 has one. SAS area, perimeter and curvature are deposited for two of the nine SR stacks (AB2 S4 and AB3 S4)."),
("major","data_missing",[A],"finding-missing-stacks","6HRE-F2Y holds no postsynaptic targets, and no synaptic shapes apart from one SR stack (AB3 S4, in its .seg file only), so the paper's results on targets and shapes in sSP and SR cannot be tested."),
("major","data_missing",[A,B],"finding-missing-stacks","Neither dataset holds the paper's light microscopy (layer thickness and volume fractions), and the paper names no archive for it."),
("major","other",[A],"finding-sr-symmetric-counts","The SR files have a larger share of symmetric synapses than the paper for the same cases, 4.70% of all synapses held against 3.28% printed (AB1 5.5 against 3.7%, AB2 4.5 against 2.6%, AB3 4.4 against 3.6%). The files may hold an earlier or later classification than the paper used."),
("major","metadata_error",[A],"finding-stale-sas-type","The Synapse column of the SAS sheets keeps the class a synapse had before it was reclassified. In the sSP spreadsheets 48 SAS name an asymmetric or symmetric synapse that the sheets of the same file list as the other type, against 105 symmetric synapses in all, and 7 more in SR AB3 S4. Taking the type from this column misclassifies them. The synapse sheets and the .seg files agree with each other."),
("major","other",[B],"finding-dsp-ss-targets","In dSP of case AB2 the tags put 92 symmetric synapses on dendritic shafts, where Supplementary file 1V has 44. Stack S3 has 54 of the 92. The other four cases match exactly. It changes the order of the target types in dSP."),
("minor","metadata_insufficient",[B],"finding-undocumented-tags","Shape and target are in a Tags column that neither data descriptor explains. The values mix Spanish and English (herradura, perforada, fragmentada, \"shaft espinoso\" for a spiny shaft and plain \"shaft\" for an aspiny one), one is misspelt (fargmentada), and shared spines are free text. Tags \"warning\" (208) and \"duplicated\" (13, five of them on synapses in the counting frame, which the paper's counts include) have no explanation."),
("minor","data_missing",[A],"finding-ssp-columns","The sSP spreadsheets hold only synapses inside the counting frame, and five of the nine lack the Perimeter and Area Ratio columns. The .seg files hold both, for all synapses."),
("minor","format_error",[B],"finding-invalid-sas-values","Four SAS, all outside the counting frame, have areas of about -1e30 to -1e31 square nm. Twenty-one or more others have a curvature of exactly 0 or just below, 15 of them in the frame."),
("minor","other",[A],"claim:link-per-case-counts","The sSP files have 2 to 7% more or fewer synapses in the counting frame than the paper prints (AS 1,114, 1,272 and 1,215 against 1,063, 1,242 and 1,180), while the three layers of NRFB-7N5 match exactly."),
(None,"paper_inconsistency",None,"finding-distance-correction","The intersynaptic distances the paper prints as corrected for shrinkage equal the uncorrected distances of the deposited positions, in the frame of the -Spatial files (ratio 1.001 on average over 14 case and layer pairs, 1.036 after division by 0.966). Either the correction was not applied to Supplementary files 1P to 1T, or it was applied to other positions. Question for the authors: are the printed distances corrected?"),
(None,"methods_unavailable",None,None,"The factor for fixation artifacts of each stack (0 to 20% of its volume) is not given, so the printed densities cannot be recomputed from the files. The printed volumes imply 0.77 to 1.00 per case. Question for the authors: what are the factors?"),
(None,"methods_unavailable",None,None,"The counting frame used in SR is not described. Question for the authors: what were its margins in each SR stack? The densities, counts and AS to SS ratios of SR rest here on an assumed frame."),
(None,"methods_unavailable",None,None,"The F, G and K analysis is not specified (edge correction, range, kind of envelope, treatment of the shifted sections, which synapses, and whether each layer's plot is one stack). With spatstat's defaults 61 of 62 stacks leave the envelope. Question for the authors: which settings and stacks give the published plots?"),
(None,"methods_unavailable",None,None,"The input of the KS tests on size and curvature is not stated. The Methods give the number of synapses as sample size, and on single synapses 10 of 17 tests on area are significant. Question for the authors: were the tests run on single synapses or on binned frequencies?"),
]
FTITLE={"finding-missing-stacks":"What the datasets leave out","finding-duplicate-spatial-file":"One stack's positions deposited twice","finding-stale-sas-type":"Old class labels in the SAS sheets","finding-sr-symmetric-counts":"Symmetric synapses in stratum radiatum","finding-undocumented-tags":"Tags without a description","finding-invalid-sas-values":"SAS values that cannot be right","finding-ssp-columns":"Columns missing in the superficial pyramidal spreadsheets","finding-dsp-ss-targets":"Targets of symmetric synapses in dSP","finding-distance-correction":"Are the printed distances corrected?"}
E
cat > build.py <<'E'
import sys,re,yaml,nbformat,textwrap
from pathlib import Path
sys.path.insert(0,'.')
from texts import *; from dev import cells
root=Path(' E=root/'entries/montero-crespo-2020'; NB='reproduce_montero_crespo_2020.ipynb'
claims=yaml.safe_load(open(root/'claims/montero-crespo-2020.yaml'))['claims']; order=[c['id'] for c in claims]; byid={c['id']:c for c in claims}
assert set(order)==set(R),set(order)^set(R)
fill=lambda s:textwrap.fill(s,100,break_long_words=False,break_on_hyphens=False)
word=lambda o:o.replace('_',' ')
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning\nand the differences from the paper's method."
def reason(i):
    return 'blocked: data missing' if R[i]['outcome']==BL else 'tested'
hdr=f"""# Reproducing Montero-Crespo et al. (2020) from EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5

**Paper.** Montero-Crespo M, Dominguez-Alvaro M, Rondon-Carrillo P, Alonso-Nanclares L, DeFelipe J, Blazquez-Llorca L (2020).
Three-dimensional synaptic organization of the human hippocampal CA1 field. *eLife* 9:e57013.
[doi:10.7554/eLife.57013](https://doi.org/10.7554/eLife.57013). The claims file was written from the open access
text in PubMed Central (PMC7375818) with Supplementary file 1.

**Datasets.** [EBRAINS:6HRE-F2Y](https://doi.org/10.25493/6HRE-F2Y), version v1 (superficial pyramidal layer and stratum
radiatum), and [EBRAINS:NRFB-7N5](https://doi.org/10.25493/NRFB-7N5), version v1 (stratum oriens, deep pyramidal layer and
stratum lacunosum-moleculare). The paper cites these two DOIs. Version v1 is the only published version of each, and
so also the newest.

**Terms.** AS and SS are asymmetric and symmetric synapses, SAS the synaptic apposition surface. Layers are SO (stratum oriens),
dSP and sSP (deep and superficial stratum pyramidale), SR (stratum radiatum) and SLM (stratum lacunosum-moleculare).
Tests are chi-squared, Mann-Whitney (MW), Kolmogorov-Smirnov (KS), and one-way ANOVA with Tukey's tests.

**Rule for missing data, fixed before the outcomes were read.** The datasets hold 63 of the paper's 75 stacks, and targets and shapes for three of five layers. A
claim is blocked when the data for its central comparison, or for more than half of the parts its criterion judges, are missing. Otherwise it is
tested on what is held. A single test across layers that lacks a layer, or some cases of one, is a deviation. When
parts on single layers or pairs of layers cannot be evaluated and all others hold, the outcome is at most partially
reproduced. Pooled values are judged as the criterion says, and shown beside the paper's own numbers for the same layers.

**Random numbers.** Only the test of spatial randomness draws any. Its seeds come from the claim.

| Claim | Status |
|---|---|
"""+"\n".join(f"| {i} | {reason(i)} |" for i in order)
out=[]; n=[0]
def md(s): n[0]+=1; x=nbformat.v4.new_markdown_cell(s); x['id']=f'cell-{n[0]:03d}'; out.append(x)
def code(s,tags): n[0]+=1; x=nbformat.v4.new_code_cell(s.strip('\n')); x['id']=f'cell-{n[0]:03d}'; x.metadata={'tags':tags} if tags else {}; out.append(x)
md(hdr)
sanity=0; fsec=False
SAN=["## Data check\n\nCounts by layer, case and stack, and the range of every measure used. Each check of the files against the paper is stated by the cell that makes it.",
"The files' volumes and SAS measures are compared with the printed ones, to see which corrections they already carry.\nThe volumes sum to Table 1's uncorrected values, and the SAS means match the corrected ones only after division by 0.933 and 0.966. The files therefore hold uncorrected values.",
"Eight SR stacks have no counting frame. The inclusion rule is checked on sSP, where flags and edge distances both exist, and then applied to\nSR with the median margins of the frames deposited for the other layers. This frame is an assumption."]
for h,s in cells('code.txt'):
    tags=[t for t in h if t!='code' and t!='LOAD']
    if 'sanity' in tags: md(SAN[sanity]); sanity+=1
    f=[t for t in tags if t.startswith('finding-')]
    if f:
        if not fsec and f[0]!='finding-distance-correction': md("## Problems found in the data\n\nOne cell for each. Problems that a claim brings up are shown beside that claim."); fsec=True
        md("### "+FTITLE[f[0]])
    cl=[t[6:] for t in tags if t.startswith('claim:')]
    if cl: md("## "+", ".join(cl)+"\n\n"+"\n\n".join(f"> {byid[i]['statement'].strip()}\n>\n> *{byid[i]['source']}*" for i in cl))
    if 'context-synapse-counts' in tags: md("### Totals of the stacks held\n\nContext for the blocked claim `synapse-counts`.")
    code(s,tags)
    for i in cl: md(fill(f"**Result: {word(R[i]['outcome'])}** ({i}). "+R[i]['notes']))
diff=["12 of 75 stacks are absent, and targets and shapes are held for three of five layers.","The counting frame of SR is assumed, from the frames of the other layers. Outcomes that rest on it are marked in the attempt record.","Volumes are corrected for shrinkage but not for fixation artifacts, whose factors are not published.","The F, G and K functions are a reimplementation of spatstat's defaults, in the largest upright box inside each stack."]
sm="## Summary\n\n"+SENT+"\n\n| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| {i} | {word(R[i]['outcome'])}{': data missing' if R[i]['outcome']==BL else ''} |" for i in order)
sm+="\n\n**How the analysis differs from the paper's.**\n\n"+"\n".join(textwrap.fill("- "+d,100,subsequent_indent="  ") for d in diff)
sm+="\n\n**What was found about the datasets.**\n\n"+"\n".join(textwrap.fill("- "+f[4],100,subsequent_indent="  ") for f in F if f[0])
sm+="\n\n**Questions for the paper's authors.**\n\n"+"\n".join(textwrap.fill("- "+f[4],100,subsequent_indent="  ") for f in F if not f[0])
md(sm)
nb=nbformat.v4.new_notebook(cells=out,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}}); nb.nbformat_minor=5
nbformat.write(nb,E/NB)
(E/'requirements.in').write_text("aiohttp\nfsspec\nmatplotlib\nnumpy\nopenpyxl\npandas\nrequests\nscipy\nxlrd\n")
dump=lambda d:yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True)
old=yaml.safe_load(open(E/'entry.yaml')) if (E/'entry.yaml').exists() else {}
e=dict(schema_version=1,name='montero-crespo-2020',type='reproduction',title='Synapses of the human hippocampal CA1 field in 3D (Montero-Crespo et al. 2020)',
 description="Tests the findings of Montero-Crespo et al. (2020) on the two EBRAINS datasets of the paper, which hold the synapses segmented in 63 of its 75 FIB/SEM stacks of human CA1. It compares synaptic density, spacing, type, postsynaptic target, shape, size and curvature between layers and cases. Light microscopy is not deposited, and targets and shapes only for three of the five layers.",
 license='Apache-2.0',notebooks=[dict(path=NB,title='Reproducing Montero-Crespo et al. (2020) from EBRAINS 6HRE-F2Y and NRFB-7N5',runtime_minutes=4)],helpers=['ca1.py'],
 related=[dict(id='ebrains:6hre-f2y/v1',relation='uses_data'),dict(id='ebrains:nrfb-7n5/v1',relation='uses_data'),dict(id='doi:10.7554/elife.57013',relation='reproduces')])
if 'python' in old: e['python']=old['python']
(E/'entry.yaml').write_text(dump(e))
cnt={o:sum(r['outcome']==o for r in R.values()) for o in (RE,PA,NO,BL)}
rd=f"""# Montero-Crespo et al. (2020) from EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5

Tests the findings of [Montero-Crespo et al. (2020)](https://doi.org/10.7554/eLife.57013) on the paper's two
datasets, [6HRE-F2Y](https://doi.org/10.25493/6HRE-F2Y) (superficial pyramidal layer and stratum radiatum of three
cases) and [NRFB-7N5](https://doi.org/10.25493/NRFB-7N5) (stratum oriens, deep pyramidal layer and stratum
lacunosum-moleculare of five cases), both in version v1. They hold the synapses segmented in 63 of the paper's 75
FIB/SEM stacks. Targets and shapes are held for the three layers of NRFB-7N5 only, and light microscopy not at all.

Of {len(order)} claims {cnt[RE]} are reproduced, {cnt[PA]} partially reproduced, {cnt[NO]} not reproduced and {cnt[BL]} blocked. Many of the partial
outcomes are partial because layers are missing from the datasets, not because the layers held disagree.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {i} | {word(R[i]['outcome']).capitalize()}{': data missing' if R[i]['outcome']==BL else ''} |" for i in order)+f"""

{SENT}

Checks made, all shown in the notebook: the synapse counts of the 15 case and layer pairs of NRFB-7N5 equal the
paper's; its frame volumes sum to Table 1's uncorrected totals; SAS measures match the paper's per case after the
paper's shrinkage correction; the counting frame rule agrees with the files' own flags; and the test of spatial
randomness keeps about two thirds of random patterns inside its envelope.

The files of stratum radiatum have no counting frame, so one was assumed from the other layers. The reasons, the
assumptions and the problems found in the data are in
[`attempts/montero-crespo-2020-01.yaml`](../../attempts/montero-crespo-2020-01.yaml).

- `{NB}`: the analysis. It takes about four minutes, most of it streaming the files.
- `ca1.py`: reading the spreadsheets and .seg files, one table of synapses, the paper's tests, and the F, G and K
  functions. Other notebooks on these datasets can import it.
"""
(E/'README.md').write_text(rd)
oc=[]
for i in order:
    r=R[i]; o=dict(claim=i,outcome=r['outcome'])
    if r['by']: o['blocked_by']=r['by']
    if r['cell']: o['notebook']=NB; o['output']=r['cell'] if r['cell'].startswith(('finding-','context-')) else 'claim:'+r['cell']
    if r['measured']: o['measured']=r['measured'] if len(r['measured'])>1 else r['measured'][0]
    o['notes']=r['notes']
    if r['dev']: o['deviations']=r['dev']
    if r['assumed']: o['assumed']=True
    if r['seed']: o['seed_sensitive']=True
    oc.append(o)
fs=[]
for sev,kind,ds,cell,st in F:
    f=dict(kind=kind,about='data' if sev else 'paper',statement=st)
    if sev: f['severity']=sev; f['datasets']=ds
    if cell: f['notebook']=NB; f['output']=cell
    fs.append(f)
a=dict(schema_version=3,id='montero-crespo-2020-01',datasets=[dict(archive='ebrains',id=x,version='v1',doi='10.25493/'+x.upper(),relation='primary') for x in ('6hre-f2y','nrfb-7n5')],
 paper='doi:10.7554/elife.57013',date='@@',entry='montero-crespo-2020',provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52170162058')),outcomes=oc,findings=fs)
(root/'attempts/montero-crespo-2020-01.yaml').write_text(dump(a).replace("'@@'","2026-12-27"))
print(cnt)
for p in [E/NB,E/'README.md',E/'entry.yaml',E/'ca1.py',root/'attempts/montero-crespo-2020-01.yaml']:
    t=p.read_text(); print(p.name,'emdash',t.count('\u2014'),'rather',len(re.findall(r'\brather\b',t)))
E
sed -i 's/  The paper says only that an unbiased frame was used, with three exclusion and three inclusion planes./  The paper says only that an unbiased counting frame was used (Results, Synaptic density, paragraph 1)./' ~/work/encore-registry/encore-registry/entries/montero-crespo-2020/ca1.py
uv pip install -q --python v/bin/python pyyaml && v/bin/python build.py
grep -n "short\b.*\|^SO  \|^dSP\|^sSP\|^SR \|^SLM" dev3.out | sed -n 1,1p; awk '/all_three_short/{c++} c' dev3.out | head -45 | cut -c1-120
cd ~/work/encore-registry/encore-registry && time python tools/entry.py lock entries/montero-crespo-2020 2>&1 | tail -3; python tools/entry.py check entries/montero-crespo-2020 2>&1 | tail -20; git status --short; date -u
```

```
{'reproduced': 13, 'partially_reproduced': 29, 'not_reproduced': 7, 'blocked': 10}
reproduce_montero_crespo_2020.ipynb emdash 0 rather 0
README.md emdash 0 rather 0
entry.yaml emdash 0 rather 0
ca1.py emdash 0 rather 0
montero-crespo-2020-01.yaml emdash 0 rather 0
9:SO       3    3    3    3    3
        stacks  all_three_inside  F  G  K  all_three_short_range  null_leaves
layer                                                                       
SO         15                 0  7  4  0                      0       0.5064
dSP        15                 0  6  3  1                      0       0.5165
sSP         9                 0  0  1  0                      0      0.50954
SR          8                 0  3  2  0                      0      0.48864
SLM        15                 1  8  4  2                      1      0.51111

Reference, 40 patterns made at random (200 points in a box of 8 x 6 x 5 um): share with all three functions inside 0.675

Share of stacks inside per layer, five seeds:
          0        1000     2000     3000     4000
layer                                             
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > p4.py <<'E'
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:50]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('entries/montero-crespo-2020/ca1.py',[('Both datasets are read in version v1, the only published one.','Both datasets are read in version v1, the only published\none (ebrains:6hre-f2y/v1 and ebrains:nrfb-7n5/v1).')])
sub('texts.py',[('Twenty-one or more others have a curvature of exactly 0 or just below','Another 38 have a curvature of exactly 0 or just below'),
 ('cell=cell or id)','cell=id if cell is None else cell)'),
 ('Three of the ten pairs of layers can be compared, so','Three of the ten pairs of layers can be compared, so'),
 ])
s=open('texts.py').read()
s=s.replace('the absence of a difference is shown for part of the claim only. "+UN,[SHP])','the absence of a difference is shown for part of the claim only. "+UN,[SHP,"The criterion\'s main test, the table of layers by shapes, runs on three layers. The pairwise tests that follow it cover three of ten pairs."])')
open('texts.py','w').write(s)
sub('build.py',[('**Rule for missing data, fixed before the outcomes were read.** The datasets','**Rule for missing data.** Planned before any claim was tested, with two details added after the results were seen: the count of\ndirections in `shaft-types-as-ss` is applied to those that can be tested, and the skewness claims take SR from the two stacks that have SAS. The datasets')])
E
v/bin/python p4.py && v/bin/python build.py | head -1
cd ~/work/encore-registry/encore-registry; time python tools/entry.py all entries/montero-crespo-2020 > $TMPDIR/w/all.log 2>&1; tail -15 $TMPDIR/w/all.log; ls executed/montero-crespo-2020; date -u; git status --short; file scripts .idea | head
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep "^  dSP\|^  sSP" dev3.out | grep -E "S[1-4] +[0-9]+ .*(below|above)" | awk '{print}' | cut -c1-140 | head -26
```

```
{'reproduced': 13, 'partially_reproduced': 29, 'not_reproduced': 7, 'blocked': 10}

real	4m18.532s
user	5m1.840s
sys	0m5.139s
Installed kernelspec registry-montero-crespo-2020 in executed/montero-crespo-2020/.venv/share/jupyter/kernels/registry-montero-crespo-2020
0 error(s)
pass  reproduce_montero_crespo_2020.ipynb  (243 s)
reproduce_montero_crespo_2020.ipynb
result.json
Sun Dec 27 21:56:42 UTC 2026
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
[... 6 more lines not kept]
```

```
dSP  AB1  S1 221  0.078125  958.33 1412.3  below         0     NaN    NaN                0     NaN    NaN       
  dSP  AB1  S2 180   0.86719  833.73 6228.4  below 0.0078125   343.3  343.3  below      0.75   343.3 6228.4  above
  dSP  AB1  S3 179   0.85938   936.6 6608.2  below 0.0078125  1092.7 1092.7  above   0.10156  988.63   1613  above
  dSP  AB2  S1 237    0.0625  895.95   1226  below  0.015625  330.09 377.24  below  0.085938  235.78 1320.3  above
  dSP  AB2  S2 207         0     NaN    NaN                0     NaN    NaN          0.32812  200.88 3093.5  above
  dSP  AB2  S3 279 0.0078125  1148.9 1148.9  below 0.0078125  499.54 499.54  below   0.26562  449.59 6344.2  above
  dSP  AB3  S1 280         0     NaN    NaN         0.039062   245.9 442.62  below   0.03125   245.9 393.44  below
  dSP  AB3  S2 242   0.09375  891.41 1436.2  below  0.023438  297.14 396.18  below  0.070312  247.61 4803.7  below
  dSP  AB3  S3 275         0     NaN    NaN         0.023438   258.2 361.47  below  0.023438   258.2 361.47  below
  dSP  AB4  S1 254  0.054688  1020.6 1326.7  below  0.015625  459.25 510.28  below   0.57812  408.22   5511  below
  dSP  AB4  S2 227         0     NaN    NaN         0.015625  409.16 818.32  above   0.21875  306.87 2301.5  above
  dSP  AB4  S3 258   0.03125  1129.8 1277.2  below  0.039062  343.86 736.84  below   0.46094  294.73 5649.1  below
  dSP  M17  S1 183         0     NaN    NaN                0     NaN    NaN         0.015625   306.3  408.4  below
  dSP  M17  S2 252     0.875  827.52 6568.4  below  0.039062  310.32  517.2  below   0.27344  310.32 6568.4  above
  dSP  M17  S3 395         0     NaN    NaN         0.039062  205.18 410.36  below  0.046875  205.18 461.65  below
  sSP  AB1  S1 275 0.0078125  836.41 836.41  below  0.015625  185.87 1022.3  below   0.21094  185.87 4739.6  above
  sSP  AB1  S2 327   0.10938  742.71 1386.4  below  0.039062  247.57 445.62  below   0.20312  247.57   5199  above
  sSP  AB1  S3 285   0.88281  728.79 6170.4  be
[... 7 more lines not kept]
```

**Agent**

The full run passes: 0 errors, 243 s. Next I'll compare every number in my conclusions with the executed outputs automatically, and look at the figures and any warnings.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ver.py <<'E'
import json,re,base64
from texts import R,F
nb=json.load(open('executed/montero-crespo-2020/reproduce_montero_crespo_2020.ipynb'))
outs={};allt='';k=0
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=''
    for o in c['outputs']:
        t+=''.join(o.get('text',[])) if o['output_type']=='stream' and o.get('name')=='stdout' else ''
        if o.get('name')=='stderr': print('STDERR',c['metadata'].get('tags'),''.join(o['text'])[:400])
        if 'image/png' in o.get('data',{}): k+=1; open(f'fig{k}.png','wb').write(base64.b64decode(o['data']['image/png']))
    allt+=t
    for g in c['metadata'].get('tags',[]): outs[g]=outs.get(g,'')+t
open('exec.txt','w').write('\n'.join(f'######## {g}\n{t}' for g,t in outs.items()))
num=re.compile(r'(?<![\w.])-?\d[\d,]*\.?\d*(?:e-?\d+)?')
def nums(s): return [x for x in (float(t.replace(',','').rstrip('.')) for t in num.findall(s) if re.search(r'\d',t))]
claimtext={}
def ok(tok,pool):
    v=float(tok.replace(',','').rstrip('.'))
    if 'e' in tok: d=lambda x: float('%.0e'%x)==v
    else:
        p=len(tok.split('.')[1]) if '.' in tok.rstrip('.') else 0
        d=lambda x: abs(round(x,p)-v)<1e-9 or abs(round(100*x,p)-v)<1e-9 or abs(x-v)<=.5000001*10**-p
    return any(d(x) for x in pool)
for i,r in R.items():
    tag=r['cell'] and (r['cell'] if str(r['cell']).startswith(('find','cont')) else 'claim:'+r['cell'])
    pool=nums(outs.get(tag,'')) if tag else []
    miss=[t for t in num.findall(re.sub(r'\b(AB\d|S\d)\b','',r['notes'])) if not ok(t,pool)]
    print(i,miss) if miss else None
for n,f in enumerate(F,1):
    if f[3]:
        pool=nums(outs[f[3]]); miss=[t for t in num.findall(re.sub(r'\b(AB\d|S\d)\b','',f[4])) if not ok(t,pool)]
        print('finding',n,f[3],miss)
E
v/bin/python ver.py; diff <(grep -v '^\[.*s\]$\|####\|ran in\|loaded in' dev3.out | sort) <(grep -v '####\|ran in\|loaded in' exec.txt | sort) | head -20 | cut -c1-200
```

```
link-per-case-counts ['22']
density-overall ['0.629', '0.643']
figs2-1-random-distribution ['44.', '38']
fig2b-intersynaptic-distance ['0.0027']
fig2c-as-ss-ratio ['85']
fig5-axospinous-as-most-abundant ['224', '202,', '92', '44', '54']
sup1d-so-against-dsp ['48']
shaft-types-as-ss ['74']
fig6e-macular-as-smaller ['206,528', '199,720']
fig6f-macular-ss-not-significant ['116,219', '45', '14']
shape-size-same-across-layers ['16', '16']
figs6-3f-fragmented-ss-curved-slm ['0.048']
synapse-counts ['75', '63']
finding 1 finding-duplicate-spatial-file []
finding 2 finding-missing-stacks ['12', '75']
finding 3 finding-missing-stacks []
finding 4 finding-missing-stacks []
finding 5 finding-missing-stacks []
finding 6 finding-sr-symmetric-counts []
finding 7 finding-stale-sas-type ['48', '105']
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls fig*.png; diff <(grep -v '^\[.*s\]$\|####\|ran in\|loaded in\|^ *$' dev3.out | sort) <(grep -v '####\|ran in\|loaded in\|^ *$' exec.txt | sort -u) | grep '^[<>]' | cut -c1-160 | sort -u | head -12; grep -n 'loaded in\|ran in' exec.txt; v/bin/python -c "
import json
from pathlib import Path
p=Path('executed/montero-crespo-2020/result.json');print(p.read_text()[:600])"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig2.png"
}
```

```
fig1.png
fig2.png
<                         quantity   measured   expected  tolerance  within
<         compared  KS distance          p  p < 0.001
<         quantity  measured  expected  tolerance  within
<         stacks  all_three_inside  F  G  K  all_three_short_range  null_leaves
<     quantity  measured  expected  tolerance  within
<   all positive: True ; median below mean in all: True
<   variant, KS on the relative frequencies of 30 bins: smallest p 0.0009
<  case          AB1    AB2    AB3    AB4    M17
<  case     AB1    AB2    AB3    AB4    M17
<  kind   AS spine  AS shaft  SS shaft  SS spine
<  type layer     n  skewness  median below mean
< area, AS: 3551 to 7.616e+05; beyond the axis 64 of 12718
{
 "entry": "montero-crespo-2020",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_montero_crespo_2020.ipynb",
[... 7 more lines not kept]
```

Result: no output.

Result: no output.

**Agent**

The second figure's area labels collide, so I'll switch that axis to thousands. I'm applying this with the text corrections and printed sums, then doing the one real rerun these edits need.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > p5.py <<'E'
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:50]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('code.txt',[
 ('    ax.set_title(title, fontsize=10, loc="left")\n    ax.set_ylabel("% of synapses")','    ax.set_title(title, fontsize=10, loc="left")\n    if c == "area":\n        ax.xaxis.set_major_formatter(lambda x, _: f"{x / 1000:.0f}")\n    ax.set_ylabel("% of synapses")'),
 ('"SAS area (square nm)")','"SAS area (thousand square nm)")'),
 ('    print(out.to_string(index=False))\n\ndef pairs','    print(out.to_string(index=False, float_format="{:,.6g}".format))\n\ndef pairs'),
 ('"\\nsSP, symmetric synapses per stack:", total)','"\\nsSP, symmetric synapses per stack:", total, "\\nsums:", sum(count.values()), "and", sum(total.values()))'),
 ('print("\\nReference, 40 patterns','print("Stacks where a function leaves:", {c: int((main[c] > 0).sum()) for c in "FGK"}, "; side, dSP and sSP:", {(l, c): main[(main.layer == l) & (main[c] > 0)][c + "_side"].value_counts().to_dict() for l in ("dSP", "sSP") for c in "GK"})\nprint("\\nReference, 40 patterns'),
 ('int(((T.curvature <= 0) & (T.cf == 1)).sum()))','int(((T.curvature <= 0) & (T.cf == 1)).sum()), "; with a valid area:", int(((T.curvature <= 0) & (T.area_raw > 0)).sum()))'),
])
sub('texts.py',[('206,528 (three','206,531 (three'),('[71307,206528]','[71307,206531]'),
 ("as expected of objects that cannot overlap, and K is mostly above it at larger distances.","as expected of objects that cannot overlap. K leaves it on both sides, in sSP mostly above."),
 ("used for SR in turn, (a) runs","used for SR in turn (printed with the claim on layers), (a) runs"),
])
E
v/bin/python p5.py && v/bin/python build.py | head -1
cd ~/work/encore-registry/encore-registry; python tools/entry.py all entries/montero-crespo-2020 > $TMPDIR/w/all.log 2>&1; tail -2 $TMPDIR/w/all.log; cd $TMPDIR/w && v/bin/python ver.py; grep -n -A1 'Stacks where\|^sums\|with a valid area\|three shapes' exec.txt | cut -c1-420; date -u
```

```
{'reproduced': 13, 'partially_reproduced': 29, 'not_reproduced': 7, 'blocked': 10}
0 error(s)
pass  reproduce_montero_crespo_2020.ipynb  (241 s)
link-per-case-counts ['22']
density-overall ['0.629', '0.643']
figs2-1-random-distribution ['44.']
fig2b-intersynaptic-distance ['0.0027']
fig2c-as-ss-ratio ['85']
fig5-axospinous-as-most-abundant ['224', '202,', '92', '44', '54']
sup1d-so-against-dsp ['48']
shaft-types-as-ss ['74']
perimeter-as-ss-no-difference ['1,458']
fig6e-macular-as-smaller ['199,720']
fig6f-macular-ss-not-significant ['45', '14']
shape-size-same-across-layers ['16', '16']
figs6-3f-fragmented-ss-curved-slm ['0.048']
synapse-counts ['75', '63']
finding 1 finding-duplicate-spatial-file []
finding 2 finding-missing-stacks ['12', '75']
finding 3 finding-missing-stacks []
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > p6.py <<'E'
import re
s=open('texts.py').read(); assert s.count('199,720')==1; open('texts.py','w').write(s.replace('199,720','199,721'))
b=open('build.py').read()
for l in ('Paper.','Datasets.','Terms.','Rule for missing data.','Random numbers.'):
    assert b.count(f'**{l}**')==1; b=b.replace(f'**{l}**',l)
for l in ("How the analysis differs from the paper's.","What was found about the datasets.","Questions for the paper's authors."):
    assert b.count(f'**{l}**')==1; b=b.replace(f'**{l}**','### '+l.rstrip('.'))
open('build.py','w').write(b)
E
v/bin/python p6.py && v/bin/python build.py
cd ~/work/encore-registry/encore-registry; python tools/entry.py all entries/montero-crespo-2020 > $TMPDIR/w/all.log 2>&1; tail -2 $TMPDIR/w/all.log; python tools/entry.py handover entries/montero-crespo-2020; ls executed/montero-crespo-2020/handover
grep -c 'Result:' executed/montero-crespo-2020/handover/*.ipynb; git check-ignore executed; grep -n '\*\*' entries/montero-crespo-2020/README.md | head -3; (cd $TMPDIR/w && v/bin/python ver.py | grep -v '\[\]' | wc -l; v/bin/python - <<'E'
import json
n=json.load(open('entries/montero-crespo-2020/reproduce_montero_crespo_2020.ipynb'))
c=[''.join(x['source']) for x in n['cells'] if x['cell_type']=='markdown']
print(c[0][:3300]); print([x[:200] for x in c if '**' in x and not x.startswith('**Result:')])
E
)
sed -n 1,75p attempts/montero-crespo-2020-01.yaml; date -u
```

```
{'reproduced': 13, 'partially_reproduced': 29, 'not_reproduced': 7, 'blocked': 10}
reproduce_montero_crespo_2020.ipynb emdash 0 rather 0
README.md emdash 0 rather 0
entry.yaml emdash 0 rather 0
ca1.py emdash 0 rather 0
montero-crespo-2020-01.yaml emdash 0 rather 0
0 error(s)
pass  reproduce_montero_crespo_2020.ipynb  (244 s)
wrote executed/montero-crespo-2020/handover
ca1.py
montero-crespo-2020.yaml
reproduce_montero_crespo_2020.ipynb
0
executed
15
# Reproducing Montero-Crespo et al. (2020) from EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5

Paper. Montero-Crespo M, Dominguez-Alvaro M, Rondon-Carrillo P, Alonso-Nanclares L, DeFelipe J, Blazquez-Llorca L (2020).
Three-dimensional synaptic organization of the human hippocampal CA1 field. *eLife* 9:e57013.
[doi:10.7554/eLife.57013](https://doi.org/10.7554/eLife.57013). The claims file was written from the open access
[... 127 more lines not kept]
```

**Agent**

Final run, checks and handover are done. One last look at the corrected figure, then I'll remove my scratch folder.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
rm -rf "$TMPDIR/w"; ls entries/montero-crespo-2020; git status --short | grep -v '^?? \.' ; python tools/entry.py check entries/montero-crespo-2020 | tail -1; date -u
```

```
README.md
__pycache__
ca1.py
entry.yaml
reproduce_montero_crespo_2020.ipynb
requirements.in
requirements.lock.txt
?? attempts/montero-crespo-2020-01.yaml
?? entries/montero-crespo-2020/
?? scripts
0 error(s)
Sun Dec 27 22:06:58 UTC 2026
```

**Agent calls Bash**

```bash
rm -rf entries/montero-crespo-2020/__pycache__; ls -la entries/montero-crespo-2020 | tail -7; grep -c "because layers are missing from the datasets" attempts/montero-crespo-2020-01.yaml; grep -c 'assumed: true' attempts/montero-crespo-2020-01.yaml; grep -c '^- kind' attempts/montero-crespo-2020-01.yaml
```

```
drwxr-xr-x 645 runner runner  20480 Dec 27 21:22 ..
-rw-r--r--   1 runner runner   5009 Dec 27 22:01 README.md
-rw-r--r--   1 runner runner  25522 Dec 27 21:52 ca1.py
-rw-r--r--   1 runner runner    923 Dec 27 22:01 entry.yaml
-rw-r--r--   1 runner runner 127010 Dec 27 22:01 reproduce_montero_crespo_2020.ipynb
-rw-r--r--   1 runner runner     68 Dec 27 22:01 requirements.in
-rw-r--r--   1 runner runner 130643 Dec 27 21:51 requirements.lock.txt
9
8
17
```

**Agent**

The Montero-Crespo 2020 attempt is written, checked and handed over for verification. Of 59 claims, 13 are reproduced, 29 partially reproduced, 7 not reproduced and 10 blocked. The final run passed with 0 errors, and nothing is committed or pushed.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

## 1. Outcomes

| Outcome | Claims |
|---|---|
| Reproduced (13) | density-overall, fig2a-density-by-layer, fig2b-intersynaptic-distance, density-distance-correlation, fig2c-ss-more-in-slm, size-same-across-layers, area-perimeter-correlated, size-distribution-skewed, figs6-2-lognormal-fit, curvature-weakly-correlated, sas-area-tracks-junction-size, sup1t-m17-more-ss-in-slm, sup1y-slm-targets-between-cases |
| Partially reproduced, only because layers are missing (14) | sup1b-spiny-over-aspiny-shafts, sup1c-axodendritic-more-in-slm, fig4l-as-prefer-spines, fig4m-ss-prefer-shafts, as-shaft-preference-by-layer, target-association, shaft-types-as-ss, fig2e-complex-as-in-slm, figs2-2e-slm-complex-on-shafts, fig2f-ss-shapes-same-across-layers, perimeter-as-ss-no-difference, fig6e-macular-as-smaller, figs6-3cd-curvature-targets, figs6-3e-fragmented-as-curved |
| Partially reproduced, other or mixed reasons (15) | link-per-case-counts, fig2c-as-ss-ratio, fig2c-as-lower-in-dsp, sup1b-most-synapses-on-spines, sup1d-so-against-dsp, figs5-1c-multisynaptic-spines, fig2ef-macular-most, horseshoe-more-in-ss, fig6a-as-ss-area-by-layer, fig6c-axodendritic-as-larger-only-slm, fig6d-axodendritic-ss-larger-only-slm, figs6-1cd-curvature-distribution, figs6-3f-fragmented-ss-curved-slm, density-differences-between-cases, ab4-perforated-as |
| Blocked, `data_missing` (10) | fig1b-layer-thickness, figs1-2-neuropil-over-90, sup1a-neuropil-neurons-by-layer, sup1o-lm-differences-between-cases, synapse-counts, sup1c-ssp-axospinous-as, sup1c-axospinous-ss-dsp-slm, fig2e-perforated-so-dsp, figs6-3e-curvature-shape-by-layer, sup1r-ab4-larger-as-in-ssp |

The seven not reproduced:

| Claim | Why |
|---|---|
| figs2-1-random-distribution | 61 of 62 stacks leave the envelope of random patterns. About two thirds of truly random patterns stay inside it. |
| fig5-axospinous-as-most-abundant | In dSP, symmetric synapses on shafts outrank asymmetric ones. This turns on the tags of one case, AB2. |
| fig6a-as-larger-than-ss | Both means match, but p = 0.056 against the paper's 0.032. This is weak evidence, as layers are missing. |
| fig6b-size-distributions-overlap | 10 of 17 Kolmogorov-Smirnov (KS) tests on single synapses are significant. |
| fig6f-macular-ss-not-significant | Macular SS are significantly smaller than perforated and fragmented SS. |
| shape-size-same-across-layers | 3 of 16 ANOVAs are significant, with p from 0.02 to 0.04. |
| figs6-3a-curvature-no-difference | SS curvature differs between layers, but only just (p = 0.048). |

## 2. What was found

**The datasets**
- They hold 63 of the paper's 75 stacks. sSP and SR of AB4 and M17 are absent.
- Synapse counts match the paper exactly in all 15 case and layer pairs of NRFB-7N5.
- **Critical:** the position files of stack SO AB2 S2 are copies of S1's. I used the right positions from its `.seg` file.
- **Major, missing data:**
  - Eight of nine SR stacks have no counting frame, and seven have no size measures.
  - 6HRE-F2Y has no targets and almost no shapes.
  - There is no light microscopy in either dataset.
- **Major, disagreements:**
  - SR has more symmetric synapses than the paper (4.70 against 3.28%).
  - 55 synapses carry outdated type labels in the SAS sheets.
  - dSP AB2 has 92 symmetric synapses on shafts, where the paper prints 44.
- Four minor findings are in the record.

**Assumptions**
- For SR I assumed a counting frame with the median margins of the other layers' frames. The outcome of `fig2a-density-by-layer` was checked against all 45 deposited frames and holds.
- Eight outcomes are marked `assumed`.
- `fig2a-density-by-layer` is the most fragile of the reproduced claims. Two of its values are inside tolerance by less than 0.001, and it is only partial under the other reading of volume.

**Questions for the paper's authors**
1. What are the fixation artifact factors per stack?
2. What were the counting frame margins in SR?
3. Which settings and stacks gave the F, G and K plots?
4. Were the KS tests run on single synapses or on binned frequencies?
5. Are the printed "corrected" distances corrected? They equal the uncorrected distances in the files.

I asked no reader a question.

## 3. Where the protocol was unclear

1. It does not say how to judge a criterion that spans five layers when three are held. I wrote a rule in the notebook header: at most partial if some parts cannot be evaluated, blocked if most cannot. Two details of it were added after I saw results, and the header says so.
2. "Partially reproduced" does not separate missing data from disagreement. The notes say which applies.
3. Some criteria have no grade for a mixed result, such as matching values with a failed test. I applied them literally, which gave "not reproduced" for `fig5-axospinous-as-most-abundant` and `fig6a-as-larger-than-ss`.
4. When a criterion's own readings disagree, the Reader section says any match counts, while the Author section says to adopt one as an assumption. For `fig2a-density-by-layer` I did both.
5. `measured` accepts only numbers, so a value that cannot be evaluated has no place. I left the field out there and explained in the notes.
6. A pointwise envelope fails about a third of random patterns, so "every stack inside" is nearly unreachable. I followed the criterion and added that reference.
7. The severity table does not cover data the paper used but the dataset never promised. I rated the missing light microscopy major.

## 4. Runtime and failures

- The notebook runs in about 4 minutes, mostly streaming. I finished at 22:07 UTC, and no claim was blocked for time.
- One of my edits briefly made the spatial test look much better than it is, by shrinking a box until it was almost empty. I caught it from the warnings and reverted it before the final runs.
- The file listing failed once and now retries.
- `git status` also shows `scripts` and dotfiles such as `.bashrc` at the top of the repo. These are sandbox placeholders, not mine, and should not be committed.

The record is `attempts/montero-crespo-2020-01.yaml`, the entry is `entries/montero-crespo-2020/`, and the verifier's files are in `executed/montero-crespo-2020/handover/`.

## End of run

81 turns, 53 minutes, $9.43 at API prices, result: success.
