# liu-2024-object · author · run 50712922374

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (74.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cf21b884-deb1-4099-aa82-8f90771c48a0/tool-results/b331tk7g6.txt

Preview (first 2KB):
Mon Dec 21 02:27:57 UTC 2026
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
cat README.md | head -150; ls docs docs/archives; ls entries claims attempts paper questions papers papers/datasets | head -80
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
[... 240 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/liu-2024-object.yaml"
}
```

```
1	# Claims for Liu, Ayzenberg & Lourenco (2024), "Object geometry serves humans' intuitive physics
2	# of stability", Scientific Reports, doi:10.1038/s41598-024-51677-5, on OSF:q4yce.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
4	# protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC10799025, JATS
7	# flattened to text), main text and Methods, and the Supplementary Information
8	# (41598_2024_51677_MOESM1_ESM.docx, from the publisher's site), whose text is appended to the
9	# same .txt file. No PDF was supplied; figures were not seen, only their legends.
10	#
11	# Code: the paper links no code repository. Its only code is the "supplemental scripts" for the
12	# centroid and critical-angle calculations, and the stimuli and data, all on OSF:q4yce (Data
13	# availability; SI Table 1). That project is the dataset, so its files were not opened by the
14	# reader; its scripts may settle details named as open below, and the author should read them.
15	# The archive record gives the title of the paper and the description "Published paper" with a
16	# link to it, so the project is meant to hold all experiments of the paper.
17	#
18	# The data the paper used. A psychophysical task: a tilted 3D object (Blender renders) on the
19	# edge of a table; on each trial the participant judged whether it would fall to the green mat
20	# (response 1) or onto the red table (response 0); responses and RTs were recorded.
[... 1038 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/osf.md; ls paper; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls papers/datasets | grep -i liu; cat papers/datasets/liu-2024-object.yaml; ls targets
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
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json
d=json.load(open('targets/osf.json'))
items=d if isinstance(d,list) else d.get('targets',d.get('datasets',d))
for t in items:
    if 'q4yce' in json.dumps(t).lower():
        print(json.dumps(t,indent=1)[:20000])
"
```

```
{
 "id": "q4yce",
 "name": "Object geometry serves humans\u2019 intuitive physics of stability",
 "url": "https://osf.io/q4yce/",
 "doi": "10.17605/osf.io/q4yce",
 "api_type": "nodes",
 "kind": "project",
 "category": "project",
 "published_version": "2026-02-15T05:11:40.599639",
 "published": "2018-08-17",
 "withdrawn": false,
 "license": {
  "name": "CC-By Attribution 4.0 International",
  "url": "https://creativecommons.org/licenses/by/4.0/legalcode"
 },
 "contributors": [
  "Yaxin Liu",
  "Vladislav Ayzenberg",
  "Stella F. Lourenco"
 ],
[... 554 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json
d=json.load(open('targets/osf.json'))
items=d if isinstance(d,list) else d.get('targets',d.get('datasets',d))
for t in items:
    if t['id']=='q4yce':
        print(t.keys())
        for f in t['files']:
            if 'Stimuli/' in f['path'] and f['path'].endswith(('.jpg','.png')): continue
            print(f['path'],f['size'],f['version'],f['download'])
        import collections
        print(collections.Counter(f['path'].rsplit('/',1)[0] for f in t['files']))
        for k in t:
            if k not in ('files',): print(k, str(t[k])[:300])
"
```

```
dict_keys(['id', 'name', 'url', 'doi', 'api_type', 'kind', 'category', 'published_version', 'published', 'withdrawn', 'license', 'contributors', 'description', 'components', 'providers', 'asset_count', 'size_gb', 'data_standards', 'files', 'readme', 'code', 'species', 'approaches', 'keywords', 'papers', 'catalystneuro'])
Experiment 1A/Data/Exp1_adults.csv 5169 1 https://osf.io/download/nc6uk/
Experiment 1A/Data/Exp1_children.csv 4788 1 https://osf.io/download/5ugex/
Experiment 2/Data/Exp_2Conds_full.csv 13308 1 https://osf.io/download/yf9wj/
Experiment 1B/Data/Exp_rect_Adults.csv 4405 1 https://osf.io/download/7jgsy/
Experiment 1B/Data/Exp_rect_children.csv 3172 1 https://osf.io/download/7brs5/
Practice demo videos/practice1_demo.mp4 927359 1 https://osf.io/download/c6pf4/
Practice demo videos/practice2_demo.mp4 457277 1 https://osf.io/download/qhvmb/
Practice demo videos/practice4_demo.mp4 457629 1 https://osf.io/download/j2v8g/
Practice demo videos/practice3_demo.mp4 901415 1 https://osf.io/download/6y7hx/
Computational data/qp_thresholds.csv 4767 1 https://osf.io/download/c7qh6/
Computational data/pca90_geo_feature.csv 28080 1 https://osf.io/download/d4wqr/
Computational data/labels_adjusted.csv 5954 1 https://osf.io/download/b34gs/
Computational data/Computational_script.py 16860 1 https://osf.io/download/mqvbh/
Raw data/human_data_full.csv 1399782 1 https://osf.io/download/sc7mh/
Raw data/Individual plots.pdf 866737 1 https://osf.io/download/jsazq/
Analytical scripts/Analytical_script_Exp1.html 625014 1 https://osf.io/download/3w4mr/
Analytical scripts/Exp.2A.html 624139 1 https://osf.io/download/fyv8g/
Analytical scripts/Exp.2B.html 623878 1 https://osf.io/download/546jg/
Analytical scripts/commonality_analysis_OSF.html 1622140 1 https://osf.io/download/rn52e/
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*; ls -la paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-024-51677-5.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Now let me check the OSF API listing and read the non-image files into memory.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > osf.py <<'EOF'
import json, hashlib, fsspec, requests
T=[t for t in json.load(open('targets/osf.json')) if t['id']=='q4yce'][0] if isinstance(json.load(open('targets/osf.json')),list) else None
FILES={f['path']:f for f in T['files']}
def read(path):
    f=FILES[path]
    url=f['download']+f"?version={f['version']}"
    fs=fsspec.filesystem("http")
    with fs.open(url,block_size=2**20,size=f['size']) as h: b=h.read()
    assert hashlib.sha256(b).hexdigest()==f['sha256'], path
    return b
EOF
python -c "
import json;d=json.load(open('targets/osf.json'));print(type(d))"
python - <<'EOF'
import requests
r=requests.get('https://api.osf.io/v2/nodes/q4yce/wikis/').json(); print(r.get('data'), r.get('meta'))
r=requests.get('https://api.osf.io/v2/nodes/q4yce/').json(); print(r['data']['attributes']['date_modified'], r['data']['attributes']['description'])
r=requests.get('https://api.osf.io/v2/nodes/q4yce/children/').json(); print(len(r['data']))
EOF
```

```
Exit code 1
<class 'dict'>
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv venv -q .venv && uv pip install -q --python .venv/bin/python pandas numpy scipy statsmodels fsspec aiohttp requests pingouin scikit-learn openpyxl python-docx 2>&1 | tail -2; python3 -c "import json;d=json.load(open('targets/osf.json'));print(d.keys())"
```

```
dict_keys(['schema_version', 'archive', 'generated', 'source', 'note', 'counts', 'targets'])
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > osf.py <<'EOF'
import json, hashlib, fsspec
T=[t for t in json.load(open('targets/osf.json'))['targets'] if t['id']=='q4yce'][0]
FILES={f['path']:f for f in T['files']}
def read(path):
    f=FILES[path]
    url=f['download']+f"?version={f['version']}"
    fs=fsspec.filesystem("http")
    with fs.open(url,block_size=2**20,size=f['size']) as h: b=h.read()
    assert hashlib.sha256(b).hexdigest()==f['sha256'], path
    return b
EOF
.venv/bin/python - <<'EOF'
import requests
r=requests.get('https://api.osf.io/v2/nodes/q4yce/wikis/').json(); print('wiki',r.get('data'))
r=requests.get('https://api.osf.io/v2/nodes/q4yce/').json(); print(r['data']['attributes']['date_modified'], r['data']['attributes']['description'])
r=requests.get('https://api.osf.io/v2/nodes/q4yce/children/').json(); print('children',len(r['data']))
r=requests.get('https://api.osf.io/v2/nodes/q4yce/files/').json(); print([d['attributes']['name'] for d in r['data']])
EOF
```

```
wiki None
2026-02-15T05:11:40.599639 Published paper: https://www.nature.com/articles/s41598-024-51677-5
children 0
['osfstorage']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python - <<'EOF'
import requests
from osf import FILES
r=requests.get('https://api.osf.io/v2/nodes/q4yce/wikis/').json(); print('wiki',str(r)[:300])
def walk(url,out):
    while url:
        j=requests.get(url,params={'page[size]':100} if 'page' not in url else None).json()
        for d in j['data']:
            a=d['attributes']
            if a['kind']=='folder': walk(d['relationships']['files']['links']['related']['href'],out)
            else: out[a['materialized_path'].lstrip('/')]=(a['current_version'],a['size'],a['extra']['hashes']['sha256'])
        url=j['links'].get('next')
root=requests.get('https://api.osf.io/v2/nodes/q4yce/files/').json()['data'][0]
out={}; walk(root['relationships']['files']['links']['related']['href'],out)
print(len(out),len(FILES))
bad=[p for p in set(out)|set(FILES) if p not in out or p not in FILES or out[p][0]!=FILES[p]['version'] or out[p][2]!=FILES[p]['sha256']]
print('mismatch',bad)
EOF
```

```
wiki {'errors': [{'detail': 'The wiki for this node has been disabled.'}], 'meta': {'version': '2.0'}}
304 304
mismatch []
Shell cwd was reset to
```

**Agent**

Current listing matches the target list exactly (304 files). Now reading the data and scripts.

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python - <<'EOF'
from osf import read
for p in ['Analytical scripts/Analytical_script_Exp1.Rmd','Analytical scripts/Exp.2A.Rmd','Analytical scripts/Exp.2B.Rmd','Analytical scripts/Experiment 1B.Rmd','Computational data/Computational_script.py']:
    print('=====',p); print(read(p).decode('utf8','replace'))
EOF
```

````
===== Analytical scripts/Analytical_script_Exp1.Rmd
---
output:
  html_document: default
  word_document: default
---

```{r}
rm(list = ls())
```

---
title: "Experiment 1"
---

```{r setup, include=FALSE}
knitr::opts_chunk$set(echo = TRUE)
```

Note:
[... 888 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python - <<'EOF'
from osf import read
import pandas as pd, io
for p in ['Experiment 1A/Data/Exp1_adults.csv','Experiment 1A/Data/Exp1_children.csv','Experiment 1B/Data/Exp_rect_Adults.csv','Experiment 1B/Data/Exp_rect_children.csv','Experiment 2/Data/Exp_2Conds_full.csv','Computational data/qp_thresholds.csv','Computational data/pca90_geo_feature.csv','Computational data/labels_adjusted.csv','Raw data/human_data_full.csv']:
    df=pd.read_csv(io.BytesIO(read(p)))
    print('=====',p,df.shape); print(df.head(8).to_string()); print(df.dtypes.to_dict())
EOF
```

```
===== Experiment 1A/Data/Exp1_adults.csv (80, 8)
   Unnamed: 0  participant  participant_recode   type           a         b        pse        jnd
0           1            1                1001   four -132.589441  4.418103  30.010491   0.248662
1           2            1                1001    one   -6.203741  0.084161  73.712415  13.053634
2           3            1                1001  three   -6.736291  0.209465  32.159525   5.244852
3           4            1                1001    two   -6.432262  0.127899  50.291613   8.589666
4           5            2                1002   four   -4.231223  0.122032  34.673016   9.002645
5           6            2                1002    one   -5.984100  0.093211  64.199586  11.786310
6           7            2                1002  three   -2.226829  0.047470  46.910151  23.143254
7           8            2                1002    two   -2.896751  0.064286  45.060611  17.089539
{'Unnamed: 0': dtype('int64'), 'participant': dtype('int64'), 'participant_recode': dtype('int64'), 'type': <StringDtype(storage='python', na_value=nan)>, 'a': dtype('float64'), 'b': dtype('float64'), 'pse': dtype('float64'), 'jnd': dtype('float64')}
===== Experiment 1A/Data/Exp1_children.csv (76, 8)
   Unnamed: 0  participant  participant_recode   type           a         b        pse        jnd
0           1            8                   8   four  -11.426950  0.169169  67.547452   6.494162
1           2            8                   8    one   -6.910198  0.080936  85.378576  13.573845
2           3            8                   8  three -170.300698  2.279918  74.695977   0.481865
3           4            8                   8    two   -6.279013  0.094903  66.162202  11.576121
4           5            9                   9   four -177.227406  4.425116  40.050339   0.248267
5           6            9                   9    one   -4.435443  0.058437  75.900739  18.799810
6           7            9                   9  three -106.117754  2.358172  45.0
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > load.py <<'EOF'
from osf import read
import pandas as pd, io
P={'1a_ad':'Experiment 1A/Data/Exp1_adults.csv','1a_ch':'Experiment 1A/Data/Exp1_children.csv','1b_ad':'Experiment 1B/Data/Exp_rect_Adults.csv','1b_ch':'Experiment 1B/Data/Exp_rect_children.csv','e2':'Experiment 2/Data/Exp_2Conds_full.csv','qp':'Computational data/qp_thresholds.csv','pca':'Computational data/pca90_geo_feature.csv','lab':'Computational data/labels_adjusted.csv','raw':'Raw data/human_data_full.csv'}
D={k:pd.read_csv(io.BytesIO(read(v))) for k,v in P.items()}
EOF
.venv/bin/python - <<'EOF'
from load import D
import pandas as pd
pd.set_option('display.width',250)
print(D['qp'].to_string())
print(D['lab'].to_string())
EOF
```

```
Unnamed: 0    exp         type model_name       thre  prob    threinf    thresup
0            1  exp1a          0.5       Base  49.943604   0.5  49.943604  49.943604
1            2  exp1a          0.5   ResNet50  78.791870   0.5  78.791870  78.791870
2            3  exp1a          0.5   Centroid  64.572640   0.5  63.487861  65.803718
3            4  exp1a          0.5     Height  63.097850   0.5  58.949351  64.131910
4            5  exp1a          0.5  T/B ratio  54.999924   0.5  53.718681  56.245754
5            6  exp1a          1.0       Base  53.100315   0.5  50.445299  54.153835
6            7  exp1a          1.0   ResNet50  59.973958   0.5  59.973958  59.973958
7            8  exp1a          1.0   Centroid  55.986470   0.5  54.579115  57.666838
8            9  exp1a          1.0     Height  53.100315   0.5  50.445299  54.359954
9           10  exp1a          1.0  T/B ratio  54.558310   0.5  53.178717  56.042609
10          11  exp1a          1.5       Base  45.388793   0.5  43.879201  46.803645
11          12  exp1a          1.5   ResNet50  39.186802   0.5  39.186802  39.186802
12          13  exp1a          1.5   Centroid  43.936059   0.5  41.739256  44.591137
13          14  exp1a          1.5     Height  43.936059   0.5  41.739256  44.591137
14          15  exp1a          1.5  T/B ratio  46.887641   0.5  45.756122  49.854749
15          16  exp1a          2.0       Base  53.100315   0.5  50.445299  54.153835
16          17  exp1a          2.0   ResNet50  28.601592   0.5  27.584324  29.885850
17          18  exp1a          2.0   Centroid  33.068600   0.5  30.330107  34.464107
18          19  exp1a          2.0     Height  26.887206   0.5  25.935532  28.903747
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python - <<'EOF'
from load import D
import pandas as pd
pd.set_option('display.width',250)
r=D['raw']
print(r.columns.tolist())
for c in ['type','exp','age_group','mouse_exp.clicked_name','fall_judge','Critical_angle']:
    print(c, r[c].value_counts(dropna=False).to_dict())
print(r.groupby(['exp','age_group']).participant.nunique())
print(r.groupby(['exp','age_group','participant']).size().groupby(['exp','age_group']).describe())
print(r.groupby(['exp','type']).Critical_angle.unique())
print(r.groupby(['exp']).Angle.unique())
print(r['mouse_exp.time'].describe())
print(r.image.str.startswith('-').value_counts())
for k in ['1a_ad','1a_ch','1b_ad','1b_ch']:
    d=D[k]; print(k, d.participant.nunique(), d.type.value_counts().to_dict(), sorted(d.participant.unique())[:50])
e=D['e2']; print(e.groupby(['condition','age_group']).participant.nunique()); print(e.groupby(['condition','type']).size())
print(e.groupby(['condition','age_group']).participant.unique())
EOF
```

```
['Unnamed: 0', 'type', 'image', 'Angle', 'Critical_angle', 'mouse_exp.clicked_name', 'mouse_exp.time', 'age_group', 'participant', 'fall_judge', 'exp']
type {'two': 3198, 'six': 3198, '2': 2991, 'cyl': 2988, 'cone': 2988, '0.5': 2837, '1': 2832, '1.5': 1371}
exp {'exp2b': 6396, 'exp2a': 5976, 'exp1a': 5421, 'exp1b': 4610}
age_group {'children': 11287, 'adults': 11116}
mouse_exp.clicked_name {'green': 13021, 'red': 9382}
fall_judge {1: 13021, 0: 9382}
Critical_angle {54.82: 5976, 58.5: 3198, 50.0: 3198, 26.6: 1627, 45.0: 1492, 63.4: 1491, 38.55: 1371, 28.36: 1364, 75.26: 1346, 54.93: 1340}
exp    age_group
exp1a  adults       20
       children     19
exp1b  adults       20
       children     14
exp2a  adults       18
       children     20
exp2b  adults       18
       children     23
Name: participant, dtype: int64
                 count   mean        std    min    25%    50%    75%    max
exp   age_group                                                            
exp1a adults      20.0  139.0   0.000000  139.0  139.0  139.0  139.0  139.0
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python - <<'EOF'
from load import D
import pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_columns',40)
r=D['raw'].copy()
r['side']=r.image.str.startswith('-').map({True:'neg',False:'pos'})
for ex in ['exp1a','exp1b']:
    s=r[r.exp==ex]
    p=s.participant.iloc[0]; a=s.age_group.iloc[0]
    one=s[(s.participant==p)&(s.age_group==a)]
    print(ex,p,a); print(pd.crosstab([one.type,one.side],one.Angle))
    print(pd.crosstab(s.type,s.Angle))
# the child with 204 trials
c=r[(r.exp=='exp2a')&(r.age_group=='children')]
n=c.groupby('participant').size(); print(n[n!=156])
pid=n[n!=156].index[0]
one=c[c.participant==pid]; print(pd.crosstab([one.type,one.side],one.Angle))
print(one['Unnamed: 0'].diff().value_counts().head())
# duplicates?
print(one.duplicated(subset=['type','image','mouse_exp.time']).sum())
print(r['Unnamed: 0'].is_monotonic_increasing, r['Unnamed: 0'].min(), r['Unnamed: 0'].max(), len(r))
EOF
```

```
exp1a 1 adults
Angle      5    15   25   35   45   55   65   75   85   95   105
type side                                                       
0.5  neg     0    2    1    2    1    2    0    1    2    2    2
     pos     1    2    2    2    2    2    2    2    1    0    2
1    neg     2    1    1    2    2    1    2    1    2    2    0
     pos     2    2    2    0    1    1    2    2    2    1    2
1.5  neg     2    2    2    2    1    2    1    1    2    2    2
     pos     2    1    1    2    2    1    2    2    2    2    2
2    neg     2    2    2    1    2    1    1    1    2    2    1
     pos     2    2    1    2    2    2    2    2    2    0    1
Angle  5    15   25   35   45   55   65   75   85   95   105
type                                                        
0.5    124  117  121  132  116  126  114  127  125  118  126
1      121  122  113  124  130  120  116  117  124  125  128
1.5    129  127  126  119  123  121  123  120  131  124  128
2      134  126  122  126  119  118  116  122  130  129  122
exp1b 400 adults
Angle      15  20  25  30  35  40  45  50  55  60  65  70  75  80
type side                                                        
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python - <<'EOF'
from load import D
import pandas as pd, numpy as np, statsmodels.api as sm
r=D['raw']
typemap={'exp1a':{'0.5':'one','1':'two','1.5':'three','2':'four'},'exp1b':{'0.5':'one','1':'two','2':'three'}}
def fit(g):
    X=sm.add_constant(g.Angle.astype(float)); 
    try:
        m=sm.GLM(g.fall_judge,X,family=sm.families.Binomial()).fit()
        a,b=m.params; return pd.Series({'a':a,'b':b,'pse':-a/b})
    except Exception as e: return pd.Series({'a':np.nan,'b':np.nan,'pse':np.nan})
import warnings; warnings.filterwarnings('ignore')
for ex,ag,key in [('exp1a','adults','1a_ad'),('exp1a','children','1a_ch'),('exp1b','adults','1b_ad'),('exp1b','children','1b_ch')]:
    s=r[(r.exp==ex)&(r.age_group==ag)].copy(); s['obj']=s.type.map(typemap[ex])
    f=s.groupby(['participant','obj']).apply(fit).reset_index()
    d=D[key].rename(columns={'type':'obj'})
    m=f.merge(d,on=['participant','obj'],suffixes=('_raw','_dep'),how='outer',indicator=True)
    print(key, m._merge.value_counts().to_dict(), 'pse absdiff median',np.nanmedian(abs(m.pse_raw-m.pse_dep)), 'max', np.nanmax(abs(m.pse_raw-m.pse_dep)), 'corr',m[['pse_raw','pse_dep']].corr().iloc[0,1])
    print(m.loc[abs(m.pse_raw-m.pse_dep)>1,['participant','obj','pse_raw','pse_dep','b_raw','b_dep']].head(10))
e=D['e2']
for cond,ex in [('same-centroid','exp2a'),('differ-centroid','exp2b')]:
  for ag,ag2 in [('adults','Adults'),('children','children')]:
    s=r[(r.exp==ex)&(r.age_group==ag)].copy(); s['obj']=s.type
    f=s.groupby(['participant','obj']).apply(fit).reset_index()
    d=e[(e.condition==cond)&(e.age_group==ag2)].rename(columns={'type':'obj'})
    m=f.merge(d,on=['participant','obj'],suffixes=('_raw','_dep'),how='outer',indicator=True)
    print(ex,ag, m._merge.value_counts().to_dict(), 'median',np.nanmedian(abs(m.pse_raw-m.pse_dep)),'max',np.nanmax(abs(m.pse_raw-m.pse_dep)))
    print(m.loc[abs(m.pse_raw-m.pse_dep)>1,['participant','obj','pse_raw','pse_dep','b_raw','b_dep']].head(10))
EOF
```

```
1a_ad {'both': 80, 'left_only': 0, 'right_only': 0} pse absdiff median 5.126137736510827e-09 max 0.03383163016071933 corr 0.9999996580441889
Empty DataFrame
Columns: [participant, obj, pse_raw, pse_dep, b_raw, b_dep]
Index: []
1a_ch {'both': 76, 'left_only': 0, 'right_only': 0} pse absdiff median 2.5578810181059453e-09 max 0.030803114774862195 corr 0.9999999302139186
Empty DataFrame
Columns: [participant, obj, pse_raw, pse_dep, b_raw, b_dep]
Index: []
1b_ad {'both': 60, 'left_only': 0, 'right_only': 0} pse absdiff median 3.386901425983524e-09 max 0.0158740965626194 corr 0.9999999530974124
Empty DataFrame
Columns: [participant, obj, pse_raw, pse_dep, b_raw, b_dep]
Index: []
1b_ch {'both': 42, 'left_only': 0, 'right_only': 0} pse absdiff median 2.3787602998481816e-09 max 0.010326961602794782 corr 0.9999999950060013
Empty DataFrame
Columns: [participant, obj, pse_raw, pse_dep, b_raw, b_dep]
Index: []
exp2a adults {'both': 36, 'left_only': 0, 'right_only': 0} median 1.7642705074649712e-09 max 0.010817452537594363
Empty DataFrame
Columns: [participant, obj, pse_raw, pse_dep, b_raw, b_dep]
Index: []
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w && .venv/bin/python - <<'EOF'
from load import D
import pandas as pd, numpy as np
r=D['raw']
r['key']=r.exp+'_'+r.age_group+'_'+r.participant.astype(str)
# RT values shared across different participant keys
g=r.groupby('mouse_exp.time').key.nunique()
print('RT values shared by >1 participant:', (g>1).sum(), 'of', len(g))
sh=r[r['mouse_exp.time'].isin(g[g>1].index)]
print(sh.groupby('key').size().sort_values().tail(10))
# adults in 2a and 2b same ids: compare
a=r[(r.age_group=='adults')&(r.exp.isin(['exp2a','exp2b']))]
print(a.groupby(['participant']).exp.nunique().value_counts())
p=r[r.key=='exp2a_children_303']
print(p[['Unnamed: 0','type','image','fall_judge','mouse_exp.time']].iloc[[0,1,2,154,155,156,157,203]])
# split 303 into thirds of 68? check per-block reps
p=p.reset_index(drop=True); p['side']=p.image.str.startswith('-')
for lo,hi in [(0,156),(48,204),(0,48),(156,204)]:
    q=p.iloc[lo:hi]; print(lo,hi,q.groupby(['type','side','Angle']).size().value_counts().to_dict())
EOF
```

```
Mon Dec 21 02:31:32 UTC 2026
RT values shared by >1 participant: 31 of 22366
key
exp1a_adults_7     2
exp1a_adults_8     2
exp1a_adults_5     3
exp1a_adults_16    4
exp1a_adults_15    4
exp1a_adults_11    5
exp1a_adults_3     5
exp1a_adults_1     6
exp1a_adults_17    7
exp1a_adults_13    7
dtype: int64
exp
2    18
Name: count, dtype: int64
       Unnamed: 0  type    image  fall_judge  mouse_exp.time
12839       12840   cyl   55.jpg           0        5.421753
12840       12841   cyl   15.jpg           0        6.378325
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -150; python3 -c "
import nbformat;nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
for c in nb.cells[:6]: print(c.cell_type,c.metadata,c.source[:800]);print('---')
print([c.metadata.get('tags') for c in nb.cells])"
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
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas tools; tail -60 attempts/fouke-2025-01.yaml
```

```
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json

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
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s,indent=0)[:9000])"; python3 -c "
import json;s=json.load(open('schemas/entry.schema.json'));print(json.dumps(s)[:2500])"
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
[... 448 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
p=s['properties']
for k in ['inputs','findings']:
  print(k, json.dumps(p[k])[:3000])
print([k for k in p])"
```

```
inputs {"description": "Everything the attempt used that is not in the dataset.", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["what", "source"], "properties": {"what": {"type": "string", "minLength": 1}, "source": {"description": "A DOI, or a repository URL with the commit read.", "type": "string", "minLength": 1}}}}
findings {"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_undocumented` must say.", "enum": ["data", "paper"]}, "severity": {"description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong res
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python - <<'EOF'
from load import D
import numpy as np, time
from sklearn import svm
from sklearn.utils import resample
lab=D['lab'].set_index('image_id')
objs=sorted(set(i.rsplit('_',1)[0] for i in lab.index))
print(objs)
t=time.time()
for C in [0.1,1.0]:
  t=time.time()
  for j,o in enumerate(objs[:2]):
    tr=lab[~lab.index.str.startswith(o+'_')]; te=lab[lab.index.str.startswith(o+'_')]
    for i in range(50):
        s=resample(tr,replace=True,random_state=i)
        for ft in ['base_r','h_centroid','height','top_r']:
            m=svm.SVC(kernel='linear',C=C).fit(s[[ft,'angle']],s['fall'])
            m.predict(te[[ft,'angle']])
  print(C,'per fit ms',(time.time()-t)/(2*50*4)*1000)
pca=D['pca'].set_index('image_id')
t=time.time()
for i in range(50):
    tr=pca[~pca.index.str.startswith('exp1_one_')]
    s=resample(tr,replace=True,n_samples=int(len(tr)*1.5),random_state=i)
    m=svm.SVC(kernel='linear').fit(s.drop(columns='fall'),s['fall'])
print('resnet per fit ms',(time.time()-t)/50*1000)
EOF
curl -sI https://download.pytorch.org/models/resnet50-0676ba61.pth | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/liu-2024-object && python3 - <<'EOF'
import json
t=[t for t in json.load(open('targets/osf.json'))['targets'] if t['id']=='q4yce'][0]
keep=['Raw data/human_data_full.csv','Experiment 1A/Data/Exp1_adults.csv','Experiment 1A/Data/Exp1_children.csv','Experiment 1B/Data/Exp_rect_Adults.csv','Experiment 1B/Data/Exp_rect_children.csv','Experiment 2/Data/Exp_2Conds_full.csv','Computational data/qp_thresholds.csv','Computational data/labels_adjusted.csv','Computational data/pca90_geo_feature.csv']
for f in t['files']:
    if f['path'] in keep:
        print(f'    "{f["path"]}": ("{f["download"]}", {f["version"]}, {f["size"]}, "{f["sha256"]}"),')
EOF
```

```
"Experiment 1A/Data/Exp1_adults.csv": ("https://osf.io/download/nc6uk/", 1, 5169, "707b0ccdc56aa7097d3611a0ec3096ef963e3a3e4873e37e988792b6e138dc0e"),
    "Experiment 1A/Data/Exp1_children.csv": ("https://osf.io/download/5ugex/", 1, 4788, "afd594f4f280d8145149c469998d12a3412ff5d363e5519a9a3acb9c60041526"),
    "Experiment 2/Data/Exp_2Conds_full.csv": ("https://osf.io/download/yf9wj/", 1, 13308, "95dc2a7dad534715c1b5d0502a3d4081f219911e723b7b0fd136e309e2770880"),
    "Experiment 1B/Data/Exp_rect_Adults.csv": ("https://osf.io/download/7jgsy/", 1, 4405, "428134b6a61470790972d9f95085f75848eb9ad9228cf8924b6ba627a662b715"),
    "Experiment 1B/Data/Exp_rect_children.csv": ("https://osf.io/download/7brs5/", 1, 3172, "ae46dd849d28788ecd22599875cc837e9e0df36eec45be5bbbbc7f775bb8d061"),
    "Computational data/qp_thresholds.csv": ("https://osf.io/download/c7qh6/", 1, 4767, "ab743835fab3d394f2370960e9dd2f8edf6622410ca7ef80f4e4d184d65194bc"),
    "Computational data/pca90_geo_feature.csv": ("https://osf.io/download/d4wqr/", 1, 28080, "5f1abd8f31ebb9dc040e889c3619528a82e880026dc9f264a85dc00920fd24dc"),
    "Computational data/labels_adjusted.csv": ("https://osf.io/download/b34gs/", 1, 5954, "a8b0bfcc3eaaa49ad56ef56b75fff629e6a036f3087a8270935c1922eb7dd630"),
    "Raw data/human_data_full.csv": ("https://osf.io/download/sc7mh/", 1, 1399782, "b424a2fafb9396a92e9d47e89366ac45c4bc58c53e5a50663b50d2cd81d7e6b8"),
```

**Agent calls Write**

```json
{
 "file_path": "entries/liu-2024-object/stability.py",
 "content": "\"\"\"Loading and measures for Liu, Ayzenberg & Lourenco (2024), Sci Rep 14:1701, on OSF:q4yce.\n\nEvery file is streamed from OSF at the version pinned below and checked against its SHA-256;\nnothing is written to disk. Where a parameter comes from is said beside it:\n\n- \"claims\": the claim's criterion in claims/liu-2024-object.yaml (which cites the paper);\n- \"paper\": a passage of the paper, quoted or cited (protocol, author step 1.6);\n- \"code\": the paper's own scripts on OSF (Computational data/Computational_script.py, the .Rmd\n  files under Analytical scripts/);\n- \"assumption\": a choice the paper leaves open, said why;\n- \"standard\": a detail that cannot change a result.\n\"\"\"\nfrom __future__ import annotations\n\nimport hashlib\nimport io\nimport zlib\n\nimport fsspec\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nfrom scipy.special import expit\nfrom sklearn import svm\n\nPAPER_KEY = \"liu-2024-object\"\nOSF_GUID = \"q4yce\"\n# date_modified of the project when the registry's target list was built; OSF does not version a\n# project as a whole, so the files are pinned one by one below (docs/archives/osf.md).\nPUBLISHED_VERSION = \"2026-02-15T05:11:40.599639\"\n\n# path: (download address, version, size in bytes, sha256), from targets/osf.json.\nFILES = {\n    \"Raw data/human_data_full.csv\": (\"https://osf.io/download/sc7mh/\", 1, 1399782, \"b424a2fafb9396a92e9d47e89366ac45c4bc58c53e5a50663b50d2cd81d7e6b8\"),\n    \"Experiment 1A/Data/Exp1_adults.csv\": (\"https://osf.io/download/nc6uk/\", 1, 5169, \"707b0ccdc56aa7097d3611a0ec3096ef963e3a3e4873e37e988792b6e138dc0e\"),\n    \"Experiment 1A/Data/Exp1_children.csv\": (\"https://osf.io/download/5ugex/\", 1, 4788, \"afd594f4f280d8145149c469998d12a3412ff5d363e5519a9a3acb9c60041526\"),\n    \"Experiment 1B/Data/Exp_rect_Adults.csv\": (\"https://osf.io/download/7jgsy/\", 1, 4405, \"428134b6a61470790972d9f95085f75848eb9ad9228cf8924b6ba627a662b715\"),\n    \"Experiment 1B/Data/Exp_rect_children.csv\": (\"https://osf.io/download/7brs5/\", 1, 3172, \"ae46dd849d28788ecd22599875cc837e9e0df36eec45be5bbbbc7f775bb8d061\"),\n    \"Experiment 2/Data/Exp_2Conds_full.csv\": (\"https://osf.io/download/yf9wj/\", 1, 13308, \"95dc2a7dad534715c1b5d0502a3d4081f219911e723b7b0fd136e309e2770880\"),\n    \"Computational data/qp_thresholds.csv\": (\"https://osf.io/download/c7qh6/\", 1, 4767, \"ab743835fab3d394f2370960e9dd2f8edf6622410ca7ef80f4e4d184d65194bc\"),\n    \"Computational data/labels_adjusted.csv\": (\"https://osf.io/download/b34gs/\", 1, 5954, \"a8b0bfcc3eaaa49ad56ef56b75fff629e6a036f3087a8270935c1922eb7dd630\"),\n    \"Computational data/pca90_geo_feature.csv\": (\"https://osf.io/download/d4wqr/\", 1, 28080, \"5f1abd8f31ebb9dc040e889c3619528a82e880026dc9f264a85dc00920fd24dc\"),\n}\n\n# The eleven objects. code: the type code in human_data_full.csv; obj: the name in the per-experiment\n# PSE tables; label: the prefix of the image ids in labels_adjusted.csv and pca90_geo_feature.csv;\n# qp: the type in qp_thresholds.csv. The match is by critical angle (raw Critical_angle against the\n# labels file) and, for qp, by the aspect ratio h / (2 R) of the .Rmd scripts (Exp1A 0.5 to 2,\n# Exp1B 0.5 to 2) and by the \"more/less stable\" names of Exp.2B.Rmd.\nOBJECTS = pd.DataFrame([\n    (\"exp1a\", \"0.5\", \"one\", \"exp1_one\", \"0.5\"),\n    (\"exp1a\", \"1\", \"two\", \"exp1_two\", \"1.0\"),\n    (\"exp1a\", \"1.5\", \"three\", \"exp1_three\", \"1.5\"),\n    (\"exp1a\", \"2\", \"four\", \"exp1_four\", \"2.0\"),\n    (\"exp1b\", \"0.5\", \"one\", \"exp3_one\", \"0.5\"),\n    (\"exp1b\", \"1\", \"two\", \"exp3_two\", \"1.0\"),\n    (\"exp1b\", \"2\", \"three\", \"exp3_three\", \"2.0\"),\n    (\"exp2a\", \"cone\", \"cone\", \"exp2a_cone\", \"Cone\"),\n    (\"exp2a\", \"cyl\", \"cyl\", \"exp2a_cyl\", \"Cylinder\"),\n    (\"exp2b\", \"six\", \"six\", \"exp2b_six\", \"Less stable\"),\n    (\"exp2b\", \"two\", \"two\", \"exp2b_two\", \"More stable\"),\n], columns=[\"exp\", \"code\", \"obj\", \"label\", \"qp\"])\nEXPS = [\"exp1a\", \"exp1b\", \"exp2a\", \"exp2b\"]\nMODELS = [\"Base\", \"Centroid\", \"Height\", \"T/B ratio\", \"ResNet50\"]\n# Geometric feature of each model, as in Computational_script.py (feature_type and bars_label:\n# base_r, h_centroid, height, top_r).\nGEO_FEATURE = {\"Base\": \"base_r\", \"Centroid\": \"h_centroid\", \"Height\": \"height\", \"T/B ratio\": \"top_r\"}\n\n\ndef seed(claim_id: str, offset: int = 0) -> int:\n    \"\"\"The claim's seed, zlib.crc32(b\"<paper key>/<claim id>\") (protocol, author step 3).\"\"\"\n    return zlib.crc32(f\"{PAPER_KEY}/{claim_id}\".encode()) + offset\n\n\ndef read_bytes(path: str) -> bytes:\n    \"\"\"Stream one file at its pinned version and check its SHA-256.\"\"\"\n    url, version, size, sha = FILES[path]\n    fs = fsspec.filesystem(\"http\")\n    with fs.open(f\"{url}?version={version}\", block_size=2**20, size=size) as h:\n        data = h.read()\n    got = hashlib.sha256(data).hexdigest()\n    if got != sha:\n        raise ValueError(f\"{path}: sha256 {got} differs from the pinned {sha}\")\n    return data\n\n\ndef read_csv(path: str) -> pd.DataFrame:\n    return pd.read_csv(io.BytesIO(read_bytes(path)))\n\n\ndef load_trials() -> pd.DataFrame:\n    \"\"\"All human trials, with the object, side and age group named as elsewhere.\"\"\"\n    raw = read_csv(\"Raw data/human_data_full.csv\")\n    raw[\"type\"] = raw[\"type\"].astype(str)\n    obj = OBJECTS.set_index([\"exp\", \"code\"])\n    raw[\"obj\"] = [obj.loc[(e, c), \"obj\"] for e, c in zip(raw.exp, raw.type)]\n    raw[\"label\"] = [obj.loc[(e, c), \"label\"] for e, c in zip(raw.exp, raw.type)]\n    raw[\"side\"] = np.where(raw.image.str.startswith(\"-\"), \"left_or_neg\", \"right_or_pos\")\n    raw[\"rt\"] = raw[\"mouse_exp.time\"]\n    raw[\"age\"] = raw.age_group.str.lower()\n    raw[\"subject\"] = raw.exp + \"/\" + raw.age + \"/\" + raw.participant.astype(str)\n    return raw\n\n\ndef load_deposited_pse() -> pd.DataFrame:\n    \"\"\"The per-participant PSE tables of the four experiments, in one long table.\"\"\"\n    parts = []\n    for exp, age, path in [(\"exp1a\", \"adults\", \"Experiment 1A/Data/Exp1_adults.csv\"),\n                           (\"exp1a\", \"children\", \"Experiment 1A/Data/Exp1_children.csv\"),\n                           (\"exp1b\", \"adults\", \"Experiment 1B/Data/Exp_rect_Adults.csv\"),\n                           (\"exp1b\", \"children\", \"Experiment 1B/Data/Exp_rect_children.csv\")]:\n        d = read_csv(path)\n        d[\"exp\"], d[\"age\"] = exp, age\n        parts.append(d)\n    e2 = read_csv(\"Experiment 2/Data/Exp_2Conds_full.csv\")\n    e2[\"exp\"] = e2.condition.map({\"same-centroid\": \"exp2a\", \"differ-centroid\": \"exp2b\"})\n    e2[\"age\"] = e2.age_group.str.lower()\n    parts.append(e2)\n    out = pd.concat(parts, ignore_index=True).rename(columns={\"type\": \"obj\"})\n    return out[[\"exp\", \"age\", \"participant\", \"participant_recode\", \"obj\", \"a\", \"b\", \"pse\", \"jnd\"]]\n\n\ndef load_labels() -> pd.DataFrame:\n    lab = read_csv(\"Computational data/labels_adjusted.csv\")\n    lab[\"label\"] = lab.image_id.str.rsplit(\"_\", n=1).str[0]\n    return lab\n\n\ndef ground_truth(labels: pd.DataFrame) -> pd.DataFrame:\n    \"\"\"Ground-truth critical angle per object, the labels file's critical_angle (one value per\n    object), with the value recomputed from SI Table 1 as the .Rmd scripts do it:\n    atan(1 / h_centroid) with the larger radius 1 (code).\"\"\"\n    g = labels.groupby(\"label\").agg(critical_angle=(\"critical_angle\", \"first\"),\n                                    n_values=(\"critical_angle\", \"nunique\"),\n                                    h_centroid=(\"h_centroid\", \"first\"), height=(\"height\", \"first\"),\n                                    base_r=(\"base_r\", \"first\"), top_r=(\"top_r\", \"first\"))\n    g[\"ca_rmd\"] = np.degrees(np.arctan(1 / g.h_centroid))\n    return OBJECTS.merge(g.reset_index(), on=\"label\")\n\n\n# ---------------------------------------------------------------- psychometric fits\n\ndef fit_psychometric(x, k, n, link=\"logit\", iters=100):\n    \"\"\"Maximum-likelihood fit of P(green) = F(a + b x), one fit per row of k.\n\n    x: (K,) tilt angles; k: (B, K) \"green mat\" counts; n: (K,) or (B, K) trial counts.\n    F is the logistic (link \"logit\", as the deposited a, b and pse columns are; see the data check)\n    or the cumulative normal (link \"probit\", quickpsy's default cum_normal_fun, guess and lapse 0;\n    claims, opening comment). Fisher scoring with a capped number of steps; with complete\n    separation the slope grows without bound, but -a/b, the PSE at 0.5, settles on the boundary.\n    Returns a, b, pse arrays of length B.\n    \"\"\"\n    x = np.asarray(x, float)\n    k = np.atleast_2d(np.asarray(k, float))\n    n = np.broadcast_to(np.asarray(n, float), k.shape)\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        p0 = (k + 0.5) / (n + 1.0)\n    e0 = np.log(p0 / (1 - p0)) if link == \"logit\" else stats.norm.ppf(p0)\n    w = n\n    s0, s1, s2 = w.sum(1), (w * x).sum(1), (w * x * x).sum(1)\n    t0, t1 = (w * e0).sum(1), (w * x * e0).sum(1)\n    det = s0 * s2 - s1 ** 2\n    b = np.where(det > 0, (s0 * t1 - s1 * t0) / np.where(det > 0, det, 1), 0.0)\n    a = np.where(s0 > 0, (t0 - b * s1) / np.where(s0 > 0, s0, 1), 0.0)\n    y = np.where(n > 0, k / np.where(n > 0, n, 1), 0)\n    for _ in range(iters):\n        eta = np.clip(a[:, None] + b[:, None] * x, -35, 35)\n        if link == \"logit\":\n            mu = expit(eta)\n            dmu = mu * (1 - mu)\n        else:\n            mu = stats.norm.cdf(eta)\n            dmu = stats.norm.pdf(eta)\n        mu = np.clip(mu, 1e-12, 1 - 1e-12)\n        dmu = np.maximum(dmu, 1e-300)\n        wt = n * dmu ** 2 / (mu * (1 - mu))\n        z = eta + (y - mu) / dmu\n        s0, s1, s2 = wt.sum(1), (wt * x).sum(1), (wt * x * x).sum(1)\n        t0, t1 = (wt * z).sum(1), (wt * x * z).sum(1)\n        det = s0 * s2 - s1 ** 2\n        ok = det > 1e-200\n        nb = np.where(ok, (s0 * t1 - s1 * t0) / np.where(ok, det, 1), b)\n        na = np.where(ok, (t0 - nb * s1) / np.where(s0 > 0, s0, 1), a)\n        a, b = na, nb\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        pse = -a / b\n    return a, b, pse\n\n\ndef counts_table(trials: pd.DataFrame, by):\n    \"\"\"Green-mat counts and trial counts per group and tilt (sides pooled: the paper gathers\n    responses \"for each angle, object, and individual participant\", Analytical approach).\"\"\"\n    return trials.groupby(by + [\"Angle\"]).fall_judge.agg([\"sum\", \"count\"]).reset_index()\n\n\ndef human_pse(trials: pd.DataFrame, boot_seeds=(), n_boot=1000):\n    \"\"\"PSE per participant and object under the four PSE readings of the claims file:\n    logit or probit, the point estimate (pse_logit, pse_probit) or the mean of n_boot parametric\n    bootstrap PSEs (pse_logit_boot, pse_probit_boot; quickpsy's default bootstrap is parametric,\n    and the paper says 1000 resamples, Analytical approach paragraph 3). A bootstrap column is made\n    for every seed given, with the seed index as suffix (_s0, _s1, ...).\"\"\"\n    rows = []\n    for (exp, age, subj, obj), g in trials.groupby([\"exp\", \"age\", \"subject\", \"obj\"]):\n        c = g.groupby(\"Angle\").fall_judge.agg([\"sum\", \"count\"])\n        rows.append((exp, age, subj, obj, c.index.values.astype(float), c[\"sum\"].values, c[\"count\"].values))\n    out = pd.DataFrame([r[:4] for r in rows], columns=[\"exp\", \"age\", \"subject\", \"obj\"])\n    for link in [\"logit\", \"probit\"]:\n        res = [fit_psychometric(x, k[None], n, link) for *_, x, k, n in rows]\n        out[f\"pse_{link}\"] = [r[2][0] for r in res]\n        out[f\"slope_{link}\"] = [r[1][0] for r in res]\n        for si, s in enumerate(boot_seeds):\n            rng = np.random.default_rng(s)\n            vals = []\n            for (*_, x, k, n), r in zip(rows, res):\n                a, b = r[0][0], r[1][0]\n                p = expit(a + b * x) if link == \"logit\" else stats.norm.cdf(a + b * x)\n                kb = rng.binomial(n, p, size=(n_boot, len(x)))\n                vals.append(np.nanmean(fit_psychometric(x, kb, n, link)[2]))\n            out[f\"pse_{link}_boot_s{si}\"] = vals\n    return out\n\n\nPSE_READINGS = [\"pse_logit\", \"pse_probit\", \"pse_logit_boot_s0\", \"pse_probit_boot_s0\"]\n\n\n# ---------------------------------------------------------------- statistics\n\ndef mixed_anova_2x(df, dv, within=\"obj\", between=\"age\", subject=\"subject\"):\n    \"\"\"Mixed ANOVA with one within and one between factor, Greenhouse-Geisser corrected where the\n    within factor has more than two levels (pingouin), as the SI describes for Exp 1A\n    (\"an ANOVA (Greenhause-Geisser corrected) ... with object (within-subject) and age group\n    (between-subject)\"; Age group analyses).\"\"\"\n    import pingouin as pg\n    return pg.mixed_anova(data=df, dv=dv, within=within, between=between, subject=subject,\n                          correction=True, effsize=\"np2\")\n\n\ndef within_contrast(df, dv, a_level, b_level, group_col=\"age\", subject=\"subject\", obj=\"obj\"):\n    \"\"\"Object a minus object b within each group, on the pooled error of the mixed design:\n    the per-subject differences, their variance pooled over groups, df = N - groups (the paper's\n    t[36] in 2A, t[39] in 2B). Bonferroni for the number of groups (claims; 2B: \"Bonferroni\n    corrected\").\"\"\"\n    w = df.pivot_table(index=[group_col, subject], columns=obj, values=dv)\n    d = (w[a_level] - w[b_level]).rename(\"d\").reset_index()\n    groups = d.groupby(group_col).d\n    n_tot, n_g = len(d), groups.ngroups\n    ss = groups.apply(lambda s: ((s - s.mean()) ** 2).sum()).sum()\n    dfe = n_tot - n_g\n    s2 = ss / dfe\n    rows = []\n    for g, s in groups:\n        se = np.sqrt(s2 / len(s))\n        t = s.mean() / se\n        p = 2 * stats.t.sf(abs(t), dfe)\n        half = stats.t.ppf(0.975, dfe) * se\n        rows.append(dict(group=g, n=len(s), mean_diff=s.mean(), t=t, df=dfe, p=p,\n                         p_bonf=min(1.0, p * n_g), ci_low=s.mean() - half, ci_high=s.mean() + half,\n                         d=s.mean() / np.sqrt(s2)))\n    return pd.DataFrame(rows)\n\n\ndef between_contrast(df, dv, g1=\"children\", g0=\"adults\", group_col=\"age\", obj=\"obj\"):\n    \"\"\"g1 minus g0 at each object, a pooled-variance t-test (df = n1 + n0 - 2, the paper's t[37]\n    in 1A and t[39] in 2B).\"\"\"\n    rows = []\n    for o, s in df.groupby(obj):\n        x1, x0 = s.loc[s[group_col] == g1, dv], s.loc[s[group_col] == g0, dv]\n        t, p = stats.ttest_ind(x1, x0)\n        sp = np.sqrt(((len(x1) - 1) * x1.var() + (len(x0) - 1) * x0.var()) / (len(x1) + len(x0) - 2))\n        rows.append(dict(obj=o, n1=len(x1), n0=len(x0), diff=x1.mean() - x0.mean(), t=t,\n                         df=len(x1) + len(x0) - 2, p=p, d=(x1.mean() - x0.mean()) / sp))\n    out = pd.DataFrame(rows)\n    out[\"p_bonf\"] = np.minimum(1.0, out.p * len(out))\n    return out\n\n\ndef linear_trend(df, dv, order, scale=\"orthonormal\", model=\"ols\", subject=\"subject\", obj=\"obj\"):\n    \"\"\"Linear trend of dv over objects in the given order, as a regression (paper, Models'\n    estimates, Experiment 1: \"Trend analyses (with polynomial contrasts) were performed as\n    regressions\"). scale: \"orthonormal\" (R's contr.poly) or \"integer\" (1, 2, ...); model: \"ols\"\n    on all participant-object values, or \"rm\" with participant as a factor. Returns b, its p,\n    the partial eta squared SS_trend / (SS_trend + SS_error), and the error df.\"\"\"\n    import statsmodels.formula.api as smf\n    k = len(order)\n    if scale == \"orthonormal\":\n        c = np.arange(k) - (k - 1) / 2\n        c = c / np.sqrt((c ** 2).sum())\n    else:\n        c = np.arange(1, k + 1, dtype=float)\n    d = df[df[obj].isin(order)].copy()\n    d[\"lin\"] = d[obj].map(dict(zip(order, c)))\n    d[\"y\"] = d[dv]\n    f = \"y ~ lin\" if model == \"ols\" else f\"y ~ lin + C({subject})\"\n    m = smf.ols(f, data=d).fit()\n    ss_lin = m.params[\"lin\"] ** 2 / m.bse[\"lin\"] ** 2 * m.mse_resid  # t^2 * MSE = SS of the term\n    np2 = ss_lin / (ss_lin + m.ssr)\n    return dict(b=m.params[\"lin\"], p=m.pvalues[\"lin\"], t=m.tvalues[\"lin\"], np2=np2, df_resid=m.df_resid, n=len(d))\n\n\n# ---------------------------------------------------------------- models\n\ndef retrain_geometric(labels, n_resamples, seed_value, C=0.1):\n    \"\"\"Leave-one-object-out linear SVMs, one per geometric feature, each trained on one feature and\n    the tilt angle (Computational_script.py: X = subset[ft + ['angle']], resample(df_train,\n    replace=True), svm.SVC(kernel='linear', C=0.1) in its first loop, default C = 1 in its second),\n    n_resamples bootstrap resamples of the ten training objects. Returns one row per resample,\n    model, test image: the binary prediction.\"\"\"\n    rng = np.random.default_rng(seed_value)\n    lab = labels.reset_index(drop=True)\n    out = []\n    for obj in OBJECTS.label:\n        test = lab[lab.label == obj]\n        train = lab[lab.label != obj]\n        for i in range(n_resamples):\n            idx = rng.integers(0, len(train), len(train))\n            s = train.iloc[idx]\n            if s.fall.nunique() < 2:\n                continue\n            for model, ft in GEO_FEATURE.items():\n                m = svm.SVC(kernel=\"linear\", C=C).fit(s[[ft, \"angle\"]].values, s.fall.values)\n                out.append(pd.DataFrame({\"model\": model, \"resample\": i, \"label\": obj,\n                                         \"image_id\": test.image_id.values, \"angle\": test.angle.values,\n                                         \"pred\": m.predict(test[[ft, \"angle\"]].values)}))\n    return pd.concat(out, ignore_index=True)\n\n\ndef retrain_resnet(pca, labels, n_resamples, seed_value, with_fall_column=False):\n    \"\"\"Leave-one-object-out linear SVM on the 15 ResNet-50 principal components of\n    pca90_geo_feature.csv (Computational_script.py, last loop: resample(df_train, replace=True,\n    n_samples=int(len(df_train)*1.5)), svm.SVC(kernel='linear'), model_dt.fit(subset, y)).\n    The script fits on every column of its table; with_fall_column=True keeps the table's `fall`\n    column (the correct answer) among the features, as the script would if its table is this\n    file; False drops it.\"\"\"\n    rng = np.random.default_rng(seed_value)\n    d = pca.merge(labels[[\"image_id\", \"label\", \"angle\"]], on=\"image_id\")\n    feats = [c for c in pca.columns if c not in (\"image_id\", \"fall\")]\n    if with_fall_column:\n        feats = [\"fall\"] + feats\n    out = []\n    for obj in OBJECTS.label:\n        test = d[d.label == obj]\n        train = d[d.label != obj]\n        for i in range(n_resamples):\n            idx = rng.integers(0, len(train), int(len(train) * 1.5))\n            s = train.iloc[idx]\n            m = svm.SVC(kernel=\"linear\").fit(s[feats].values, s.fall.values)\n            out.append(pd.DataFrame({\"model\": \"ResNet50\", \"resample\": i, \"label\": obj,\n                                     \"image_id\": test.image_id.values, \"angle\": test.angle.values,\n                                     \"pred\": m.predict(test[feats].values)}))\n    return pd.concat(out, ignore_index=True)\n\n\ndef model_pse(preds, link=\"logit\"):\n    \"\"\"PSE per model and object from the predictions aggregated over resamples (\"The binary\n    predictions were then aggregated across all resampling data\", Testing SVM classification),\n    and one PSE per resample (readings of claims fig2-models-closer-and-above and\n    fig3c-*: the resample PSEs).\"\"\"\n    agg, per = [], []\n    for (model, obj), g in preds.groupby([\"model\", \"label\"]):\n        c = g.groupby(\"angle\").pred.agg([\"sum\", \"count\"])\n        x = c.index.values.astype(float)\n        agg.append(dict(model=model, label=obj, pse=fit_psychometric(x, c[\"sum\"].values[None], c[\"count\"].values, link)[2][0]))\n        w = g.pivot_table(index=\"resample\", columns=\"angle\", values=\"pred\")\n        p = fit_psychometric(w.columns.values.astype(float), w.values, 1.0, link)[2]\n        per.append(pd.DataFrame({\"model\": model, \"label\": obj, \"resample\": w.index.values, \"pse\": p}))\n    return pd.DataFrame(agg), pd.concat(per, ignore_index=True)\n\n\ndef model_proportions(preds):\n    \"\"\"Share of resamples predicting the green mat, per model and image (object and tilt).\"\"\"\n    return preds.groupby([\"model\", \"image_id\"]).pred.mean().unstack(\"model\")\n\n\n# ---------------------------------------------------------------- variance partitioning\n\ndef r2(y, X):\n    X = np.column_stack([np.ones(len(y))] + [np.asarray(c, float) for c in X])\n    beta, *_ = np.linalg.lstsq(X, y, rcond=None)\n    res = y - X @ beta\n    return 1 - (res @ res) / ((y - y.mean()) @ (y - y.mean()))\n\n\ndef vpa(y, preds: dict):\n    \"\"\"Variance partitioning (commonality analysis) for two or three predictors: the R2 of every\n    subset, and from them the unique part of each predictor (full R2 minus R2 without it), and the\n    shared parts.\"\"\"\n    names = list(preds)\n    from itertools import combinations\n    R = {(): 0.0}\n    for k in range(1, len(names) + 1):\n        for s in combinations(names, k):\n            R[s] = r2(y, [preds[n] for n in s])\n    full = R[tuple(names)]\n    unique = {n: full - R[tuple(m for m in names if m != n)] for n in names}\n    out = dict(full=full, unique=unique, R=R)\n    if len(names) == 2:\n        a, b = names\n        out[\"shared\"] = R[(a,)] + R[(b,)] - full\n        out[\"shared_all\"] = out[\"shared\"]\n    else:\n        a, b, c = names\n        ab = R[(a, b)]; ac = R[(a, c)]; bc = R[(b, c)]\n        # commonality coefficients for three predictors\n        out[\"shared_ab\"] = -R[(c,)] + ac + bc - full\n        out[\"shared_ac\"] = -R[(b,)] + ab + bc - full\n        out[\"shared_bc\"] = -R[(a,)] + ab + ac - full\n        out[\"shared_abc\"] = R[(a,)] + R[(b,)] + R[(c,)] - ab - ac - bc + full\n        out[\"shared\"] = full - sum(unique.values())\n        out[\"shared_all\"] = out[\"shared_abc\"]\n    return out\n"
}
```

```
File created successfully at: entries/liu-2024-object/stability.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && PYTHONPATH=entries/liu-2024-object .venv/bin/python - <<'EOF'
import time, numpy as np, pandas as pd
import stability as st
t=time.time()
tr=st.load_trials(); dep=st.load_deposited_pse(); lab=st.load_labels()
print('load',time.time()-t)
t=time.time()
p=st.human_pse(tr, boot_seeds=[st.seed('fig2-humans-underestimate')], n_boot=1000)
print('pse',time.time()-t, p.shape)
dep['subject']=dep.exp+'/'+dep.age+'/'+dep.participant.astype(str)
m=p.merge(dep,on=['subject','obj'])
print(len(m), np.abs(m.pse_logit-m.pse).max())
print(m[['pse_logit','pse_probit','pse_logit_boot_s0','pse_probit_boot_s0']].describe())
print((m.pse_logit_boot_s0-m.pse_logit).abs().describe())
print(st.ground_truth(lab))
p.to_pickle('pse.pkl')
EOF
```

```
/tmp/claude-1001/w/.venv/lib/python3.13/site-packages/pandas/core/nanops.py:1324: RuntimeWarning: invalid value encountered in subtract
  sqr = (avg - values) ** 2
/tmp/claude-1001/w/.venv/lib/python3.13/site-packages/numpy/_core/_methods.py:49: RuntimeWarning: invalid value encountered in reduce
  return umr_sum(a, axis, dtype, out, keepdims, initial, where)
/tmp/claude-1001/w/.venv/lib/python3.13/site-packages/pandas/core/nanops.py:1324: RuntimeWarning: invalid value encountered in subtract
  sqr = (avg - values) ** 2
load 10.941581010818481
pse 55.59154534339905 (416, 10)
416 318.58773211329583
        pse_logit  pse_probit  pse_logit_boot_s0  pse_probit_boot_s0
count  416.000000  416.000000       4.160000e+02          416.000000
mean    44.774770   44.680838               -inf                 NaN
std     24.776478   13.600020                NaN                 NaN
min   -288.440689   -8.314142               -inf                -inf
25%     35.257655   35.303373       3.678270e+01           34.969532
50%     45.000000   45.000000       4.548879e+01           44.808912
75%     52.500429   52.500000       5.250668e+01           52.496367
max    297.392847  106.888652       1.058147e+17                 inf
count    416.000000
mean            inf
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && PYTHONPATH=entries/liu-2024-object .venv/bin/python - <<'EOF' 2>&1 | grep -v Warn
import numpy as np, pandas as pd
import stability as st
p=pd.read_pickle('pse.pkl'); dep=st.load_deposited_pse(); tr=st.load_trials()
dep['subject']=dep.exp+'/'+dep.age+'/'+dep.participant.astype(str)
m=p.merge(dep,on=['subject','obj'])
bad=m[np.abs(m.pse_logit-m.pse)>0.1]
print(bad[['subject','obj','pse_logit','pse','pse_probit','slope_logit','b']])
for s,o in bad[['subject','obj']].values[:3]:
    g=tr[(tr.subject==s)&(tr.obj==o)].groupby('Angle').fall_judge.agg(['sum','count']); print(s,o,g.T)
print(m[(m.pse<0)|(m.pse>110)][['subject','obj','pse','b']])
EOF
```

```
subject    obj  ...   slope_logit         b
0         exp1a/adults/1   four  ...  3.694933e+01  4.418103
4        exp1a/adults/10   four  ...  8.335446e+12  4.389647
5        exp1a/adults/10    one  ...  4.018229e+00  2.366358
6        exp1a/adults/10  three  ...  7.479167e+00  2.383674
7        exp1a/adults/10    two  ...  1.000000e+01  2.351605
8        exp1a/adults/11   four  ... -3.096424e+12  4.267372
9        exp1a/adults/11    one  ...  1.509377e+00  2.384110
14       exp1a/adults/12  three  ...  3.492500e+00  2.356966
21       exp1a/adults/14    one  ...  3.984375e+00  2.342824
24       exp1a/adults/15   four  ...  1.025000e+01  2.350521
25       exp1a/adults/15    one  ...  4.501953e+00  2.340896
27       exp1a/adults/15    two  ...  3.817143e+01  4.454175
30       exp1a/adults/16  three  ...  3.853059e+00  2.380651
36       exp1a/adults/18   four  ...  3.465109e+01  4.508617
37       exp1a/adults/18    one  ...  4.130827e+01  4.485021
38       exp1a/adults/18  three  ...  1.132812e+01  2.367967
40       exp1a/adults/19   four  ...  3.202499e+01  4.460193
41       exp1a/adults/19    one  ...  4.305862e+01  4.458333
43       exp1a/adults/19    two  ...  3.802720e+01  4.466134
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && PYTHONPATH=entries/liu-2024-object .venv/bin/python - <<'EOF' 2>&1 | grep -v Warn
import numpy as np, pandas as pd
import stability as st
p=pd.read_pickle('pse.pkl'); dep=st.load_deposited_pse(); tr=st.load_trials()
dep['subject']=dep.exp+'/'+dep.age+'/'+dep.participant.astype(str)
m=p.merge(dep,on=['subject','obj'])
m['d']=(m.pse_logit-m.pse).abs()
print(m.d.describe()); print(m.sort_values('d').tail(8)[['subject','obj','pse_logit','pse','slope_logit','b','pse_probit']])
for s,o in m.sort_values('d').tail(3)[['subject','obj']].values:
    g=tr[(tr.subject==s)&(tr.obj==o)].groupby('Angle').fall_judge.agg(['sum','count']); print(s,o,g.T)
EOF
```

```
count    4.160000e+02
mean     2.143300e+00
std      2.139068e+01
min      0.000000e+00
25%      1.386034e-09
50%      3.068603e-09
75%      6.556438e-09
max      3.185877e+02
Name: d, dtype: float64
              subject    obj  ...         b  pse_probit
0      exp1a/adults/1   four  ...  4.418103   30.802457
152  exp1a/children/9   four  ...  4.425116  106.888652
56     exp1a/adults/4   four  ...  4.379790   31.286780
70     exp1a/adults/7  three  ...  4.397652   34.635664
60     exp1a/adults/5   four  ...  4.416770   34.999982
4     exp1a/adults/10   four  ...  4.389647   44.996957
8     exp1a/adults/11   four  ...  4.267372   20.758469
54     exp1a/adults/3  three  ...  4.327951   32.533467

[8 rows x 7 columns]
[... 10 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/liu-2024-object/stability.py",
 "old_string": "def fit_psychometric(x, k, n, link=\"logit\", iters=100):\n    \"\"\"Maximum-likelihood fit of P(green) = F(a + b x), one fit per row of k.\n\n    x: (K,) tilt angles; k: (B, K) \"green mat\" counts; n: (K,) or (B, K) trial counts.\n    F is the logistic (link \"logit\", as the deposited a, b and pse columns are; see the data check)\n    or the cumulative normal (link \"probit\", quickpsy's default cum_normal_fun, guess and lapse 0;\n    claims, opening comment). Fisher scoring with a capped number of steps; with complete\n    separation the slope grows without bound, but -a/b, the PSE at 0.5, settles on the boundary.\n    Returns a, b, pse arrays of length B.\n    \"\"\"\n    x = np.asarray(x, float)\n    k = np.atleast_2d(np.asarray(k, float))\n    n = np.broadcast_to(np.asarray(n, float), k.shape)\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        p0 = (k + 0.5) / (n + 1.0)\n    e0 = np.log(p0 / (1 - p0)) if link == \"logit\" else stats.norm.ppf(p0)\n    w = n\n    s0, s1, s2 = w.sum(1), (w * x).sum(1), (w * x * x).sum(1)\n    t0, t1 = (w * e0).sum(1), (w * x * e0).sum(1)\n    det = s0 * s2 - s1 ** 2\n    b = np.where(det > 0, (s0 * t1 - s1 * t0) / np.where(det > 0, det, 1), 0.0)\n    a = np.where(s0 > 0, (t0 - b * s1) / np.where(s0 > 0, s0, 1), 0.0)\n    y = np.where(n > 0, k / np.where(n > 0, n, 1), 0)\n    for _ in range(iters):\n        eta = np.clip(a[:, None] + b[:, None] * x, -35, 35)\n        if link == \"logit\":\n            mu = expit(eta)\n            dmu = mu * (1 - mu)\n        else:\n            mu = stats.norm.cdf(eta)\n            dmu = stats.norm.pdf(eta)\n        mu = np.clip(mu, 1e-12, 1 - 1e-12)\n        dmu = np.maximum(dmu, 1e-300)\n        wt = n * dmu ** 2 / (mu * (1 - mu))\n        z = eta + (y - mu) / dmu\n        s0, s1, s2 = wt.sum(1), (wt * x).sum(1), (wt * x * x).sum(1)\n        t0, t1 = (wt * z).sum(1), (wt * x * z).sum(1)\n        det = s0 * s2 - s1 ** 2\n        ok = det > 1e-200\n        nb = np.where(ok, (s0 * t1 - s1 * t0) / np.where(ok, det, 1), b)\n        na = np.where(ok, (t0 - nb * s1) / np.where(s0 > 0, s0, 1), a)\n        a, b = na, nb\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        pse = -a / b\n    return a, b, pse",
 "new_string": "def _link(link):\n    if link == \"logit\":\n        return (lambda m: np.log(m / (1 - m)), expit, lambda e: expit(e) * (1 - expit(e)))\n    return (stats.norm.ppf, stats.norm.cdf, stats.norm.pdf)\n\n\ndef fit_psychometric(x, k, n, link=\"logit\", maxit=25, epsilon=1e-8):\n    \"\"\"Maximum-likelihood fit of P(green) = F(a + b x), one fit per row of k, by R's glm.fit\n    algorithm (start from mu = (k + 0.5) / (n + 1), iteratively reweighted least squares, stop\n    when the relative change of deviance is below 1e-8 or after 25 iterations; R defaults).\n\n    x: (K,) tilt angles; k: (B, K) \"green mat\" counts; n: (K,) or (B, K) trial counts.\n    F is the logistic (link \"logit\"; the deposited a, b and pse columns are R glm logistic fits,\n    see the data check) or the cumulative normal (link \"probit\", the shape of quickpsy's default\n    cum_normal_fun, guess and lapse 0; claims, opening comment). Following glm.fit matters only\n    for separable responses (all \"table\" below some tilt, all \"green\" above it), where the slope\n    has no finite maximum and the PSE depends on where the iterations stop; R's stopping rule\n    reproduces the deposited PSEs. Returns a, b, pse arrays of length B.\n    \"\"\"\n    lf, inv, deriv = _link(link)\n    x = np.asarray(x, float)\n    k = np.atleast_2d(np.asarray(k, float))\n    n = np.broadcast_to(np.asarray(n, float), k.shape)\n    y = np.where(n > 0, k / np.where(n > 0, n, 1), 0.0)\n    eta = lf((n * y + 0.5) / (n + 1))\n    B = k.shape[0]\n    a = np.zeros(B)\n    b = np.zeros(B)\n    active = np.ones(B, bool)\n    dev_old = np.full(B, np.inf)\n\n    def deviance(mu):\n        with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n            t1 = np.where(y > 0, y * np.log(y / mu), 0.0)\n            t2 = np.where(y < 1, (1 - y) * np.log((1 - y) / (1 - mu)), 0.0)\n        return 2 * (n * (t1 + t2)).sum(1)\n\n    eps = np.finfo(float).eps\n    for _ in range(maxit):\n        mu = np.clip(inv(eta), eps, 1 - eps)\n        dmu = np.maximum(deriv(eta), eps)\n        wt = n * dmu ** 2 / (mu * (1 - mu))\n        z = eta + (y - mu) / dmu\n        s0, s1, s2 = wt.sum(1), (wt * x).sum(1), (wt * x * x).sum(1)\n        t0, t1 = (wt * z).sum(1), (wt * x * z).sum(1)\n        det = s0 * s2 - s1 ** 2\n        ok = active & (det > 0)\n        nb = np.where(ok, (s0 * t1 - s1 * t0) / np.where(ok, det, 1), b)\n        na = np.where(ok, (t0 - nb * s1) / np.where(s0 > 0, s0, 1), a)\n        a, b = na, nb\n        eta = np.where(ok[:, None], a[:, None] + b[:, None] * x, eta)\n        dev = deviance(np.clip(inv(eta), eps, 1 - eps))\n        conv = np.abs(dev - dev_old) / (np.abs(dev) + 0.1) < epsilon\n        dev_old = np.where(ok, dev, dev_old)\n        active = ok & ~conv\n        if not active.any():\n            break\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        pse = -a / b\n    return a, b, pse"
}
```

```
The file entries/liu-2024-object/stability.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/liu-2024-object/stability.py",
 "old_string": "                kb = rng.binomial(n, p, size=(n_boot, len(x)))\n                vals.append(np.nanmean(fit_psychometric(x, kb, n, link)[2]))\n            out[f\"pse_{link}_boot_s{si}\"] = vals\n    return out",
 "new_string": "                kb = rng.binomial(n, p, size=(n_boot, len(x)))\n                bp = fit_psychometric(x, kb, n, link)[2]\n                # A resample with every response the same has no PSE (b = 0); such a resample,\n                # and any PSE beyond the tested range widened by its own width on each side, is\n                # left out of the mean (assumption: quickpsy's unbounded fit would return an\n                # arbitrary value there, and one such value would dominate a mean of 1000).\n                lo, hi = x.min() - (x.max() - x.min()), x.max() + (x.max() - x.min())\n                keep = np.isfinite(bp) & (bp > lo) & (bp < hi)\n                vals.append(bp[keep].mean() if keep.any() else np.nan)\n                dropped.append(int((~keep).sum()))\n            out[f\"pse_{link}_boot_s{si}\"] = vals\n            out[f\"dropped_{link}_boot_s{si}\"] = dropped\n    return out"
}
```

```
The file entries/liu-2024-object/stability.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/liu-2024-object && sed -i 's/            rng = np.random.default_rng(s)\n            vals = \[\]/X/' stability.py && python3 - <<'EOF'
s=open('stability.py').read()
s=s.replace("            rng = np.random.default_rng(s)\n            vals = []\n","            rng = np.random.default_rng(s)\n            vals, dropped = [], []\n")
open('stability.py','w').write(s)
EOF
cd $TMPDIR/w && PYTHONPATH=entries/liu-2024-object .venv/bin/python - <<'EOF' 2>&1 | grep -v Warn
import numpy as np, pandas as pd, time
import stability as st
dep=st.load_deposited_pse(); tr=st.load_trials()
t=time.time()
p=st.human_pse(tr, boot_seeds=[st.seed('fig2-humans-underestimate')], n_boot=1000)
print('t',time.time()-t)
dep['subject']=dep.exp+'/'+dep.age+'/'+dep.participant.astype(str)
m=p.merge(dep,on=['subject','obj'])
m['d']=(m.pse_logit-m.pse).abs()
print(m.d.describe()); print(m.sort_values('d').tail(5)[['subject','obj','pse_logit','pse','slope_logit','b','pse_probit']])
print(p.filter(like='pse').describe()); print(p.filter(like='dropped').describe())
p.to_pickle('pse.pkl')
EOF
```

```
t 21.013662099838257
count    4.160000e+02
mean     1.802176e-07
std      8.392212e-07
min      0.000000e+00
25%      1.298987e-09
50%      2.817128e-09
75%      4.542088e-09
max      8.852654e-06
Name: d, dtype: float64
              subject  obj  pse_logit  ...  slope_logit         b  pse_probit
293  exp2a/adults/374  cyl  55.332579  ...     4.839269  4.839205   55.666634
200  exp1b/adults/414  two  45.230223  ...     4.771944  4.772034   45.482215
59     exp1a/adults/4  two  45.465142  ...     2.361886  2.361854   45.972130
25    exp1a/adults/15  one  74.530680  ...     2.340861  2.340896   74.022728
267  exp2a/adults/361  cyl  54.668245  ...     4.851285  4.851156   54.334424

[5 rows x 7 columns]
        pse_logit  pse_logit_boot_s0  pse_probit  pse_probit_boot_s0
count  416.000000         416.000000  416.000000          416.000000
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w && PYTHONPATH=entries/liu-2024-object .venv/bin/python - <<'EOF' 2>&1 | grep -v Warn
import numpy as np, pandas as pd
from scipy import stats
import stability as st
pd.set_option('display.width',250)
p=pd.read_pickle('pse.pkl'); lab=st.load_labels(); gt=st.ground_truth(lab)
p=p.merge(gt[['exp','obj','critical_angle']],on=['exp','obj'])
for r in st.PSE_READINGS:
    p['d']=p[r]-p.critical_angle
    print('==',r)
    for age in ['adults','children']:
        s=p[p.age==age]
        t=stats.ttest_1samp(s.d,0); 
        pm=s.groupby(['exp','subject']).d.mean(); t2=stats.ttest_1samp(pm,0)
        print(age,'a',round(s.d.mean(),2),len(s),t.statistic,t.pvalue,' b',round(pm.mean(),2),len(pm),t2.statistic,t2.pvalue)
    # accuracy abs
    p['ad']=p.d.abs()
    a=p[p.age=='adults'].ad; c=p[p.age=='children'].ad
    print('absdiff', a.mean(), c.mean(), stats.ttest_ind(a,c,equal_var=False))
    for e in st.EXPS:
        s=p[p.exp==e]; print(e, s[s.age=='adults'].ad.mean(), s[s.age=='children'].ad.mean())
    # trends
    for e,order in [('exp1a',['one','two','three','four']),('exp1b',['one','two','three'])]:
        for age in ['adults','children']:
            s=p[(p.exp==e)&(p.age==age)]
            for sc in ['orthonormal','integer']:
                for mo in ['ols','rm']:
                    res=st.linear_trend(s,r,order,sc,mo); print(e,age,sc,mo,{k:round(v,4) for k,v in res.items()})
EOF
```

```
Mon Dec 21 02:37:52 UTC 2026
== pse_logit
adults a -4.18 212 -9.2772751752355 2.132838420822695e-17  b -4.44 76 -8.840701904717864 2.9911996365794903e-13
children a -7.34 204 -7.564346732730039 1.3280612431969298e-12  b -8.2 76 -7.537943356313374 8.994320914210724e-11
absdiff 5.929267708628465 11.816814063157011 TtestResult(statistic=np.float64(-7.362279398739287), pvalue=np.float64(1.852349102516722e-12), df=np.float64(291.91882174272587))
exp1a 6.488198440880714 13.609679252609558
exp1b 5.314638831436761 10.361626016280976
exp2a 5.91346294959553 8.690688226784147
exp2b 5.727385635753686 12.901709215881239
exp1a adults orthonormal ols {'b': np.float64(-28.089), 'p': np.float64(0.0), 't': np.float64(-16.1623), 'np2': np.float64(0.7701), 'df_resid': np.float64(78.0), 'n': 80}
exp1a adults orthonormal rm {'b': np.float64(-28.089), 'p': np.float64(0.0), 't': np.float64(-16.8688), 'np2': np.float64(0.8283), 'df_resid': np.float64(59.0), 'n': 80}
exp1a adults integer ols {'b': np.float64(-12.5618), 'p': np.float64(0.0), 't': np.float64(-16.1623), 'np2': np.float64(0.7701), 'df_resid': np.float64(78.0), 'n': 80}
exp1a adults integer rm {'b': np.float64(-12.5618), 'p': np.float64(0.0), 't': np.float64(-16.8688), 'np2': np.float64(0.8283), 'df_resid': np.float64(59.0), 'n': 80}
exp1a children orthonormal ols {'b': np.float64(-15.3721), 'p': np.float64(0.0), 't': np.float64(-4.5055), 'np2': np.float64(0.2153), 'df_resid': np.float64(74.0), 'n': 76}
exp1a children orthonormal rm {'b': np.float64(-15.3721), 'p': np.float64(0.0), 't': np.float64(-7.8014), 'np2': np.float64(0.5208), 'df_resid': np.float64(56.0), 'n': 76}
exp1a children integer ols {'b': np.float64(-6.8746), 'p': np.float64(0.0), 't': np.float64(-4.5055), 'np2': np.float64(0.2153), 'df_resid': np.float64(74.0), 'n': 76}
exp1a children integer rm {'b': np.float64(-6.8746), 'p': np.float64(0.0), 't': np.float64(-7.8014), 'np2': np.float64(0.5208), 'df_resid': np.float64(56.0), 'n': 76}
exp1b adults orthonormal ols 
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && PYTHONPATH=entries/liu-2024-object timeout 1500 .venv/bin/python - <<'EOF' 2>&1 | grep -v Warn
import numpy as np, pandas as pd, time
import stability as st
from joblib import Parallel, delayed
pd.set_option('display.width',250)
lab=st.load_labels(); pca=st.read_csv('Computational data/pca90_geo_feature.csv'); qp=st.read_csv('Computational data/qp_thresholds.csv')
s=st.seed('fig2-models-closer-and-above')
t=time.time()
jobs=[delayed(st.retrain_geometric)(lab,1000,s,0.1),delayed(st.retrain_geometric)(lab,1000,s,1.0),delayed(st.retrain_resnet)(pca,lab,1000,s,False),delayed(st.retrain_resnet)(pca,lab,1000,s,True)]
res=Parallel(n_jobs=4)(jobs)
print('time',time.time()-t)
for nm,r in zip(['geoC0.1','geoC1','resnet','resnet_fall'],res):
    r.to_pickle(f'pred_{nm}.pkl')
    agg,per=st.model_pse(r)
    agg=agg.merge(st.OBJECTS[['label','exp','qp']],on='label')
    q=qp.rename(columns={'model_name':'model','type':'qp'}); q['qp']=q.qp.astype(str)
    m=agg.merge(q[['exp','qp','model','thre']],on=['exp','qp','model'])
    m['diff']=m.pse-m.thre
    print(nm); print(m.pivot_table(index=['exp','qp'],columns='model',values=['pse','thre']).round(2))
    print('mean abs diff by model',m.groupby('model')['diff'].apply(lambda x: x.abs().mean()).round(2).to_dict())
EOF
```

```
time 164.48684358596802
geoC0.1
                     pse                  ...                          
model               Base Centroid Height  ... Centroid Height T/B ratio
exp   qp                                  ...                          
exp1a 0.5          51.76    56.64  60.09  ...    64.57  63.10     55.00
      1.0          52.43    54.58  53.96  ...    55.99  53.10     54.56
      1.5          51.42    47.81  44.72  ...    43.94  43.94     46.89
      2.0          52.57    43.50  36.40  ...    33.07  26.89     50.95
exp1b 0.5          51.03    55.38  61.98  ...    59.72  65.61     51.52
      1.0          53.34    50.54  53.64  ...    49.79  53.94     54.20
      2.0          55.18    46.35  40.47  ...    25.96  28.94     54.46
exp2a Cone         51.76    53.72  49.51  ...    55.71  49.39     55.24
      Cylinder     52.54    53.57  59.50  ...    55.22  61.06     26.73
exp2b Less stable  53.41    53.42  53.78  ...    54.79  51.99     53.48
      More stable  51.50    54.59  52.01  ...    58.23  51.99     52.96

[11 rows x 8 columns]
mean abs diff by model {'Base': 1.87, 'Centroid': 5.25, 'Height': 3.01, 'T/B ratio': 3.31}
geoC1
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && PYTHONPATH=entries/liu-2024-object .venv/bin/python - <<'EOF' 2>&1 | grep -v Warn
import numpy as np, pandas as pd
from scipy import stats
import stability as st
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
p=pd.read_pickle('pse.pkl'); lab=st.load_labels(); gt=st.ground_truth(lab); tr=st.load_trials()
p=p.merge(gt[['exp','obj','critical_angle']],on=['exp','obj'])
for r in ['pse_logit','pse_logit_boot_s0']:
  print('=====',r)
  for e,oa,ob in [('exp2a','cone','cyl'),('exp2b','two','six')]:
    s=p[p.exp==e]
    print(st.mixed_anova_2x(s,r)[['Source','DF1','DF2','F','p-unc','np2']])
    print(st.within_contrast(s,r,oa,ob).round(3))
    print(st.between_contrast(s,r).round(3))
  for e in ['exp1a','exp1b']:
    s=p[p.exp==e]
    print(st.mixed_anova_2x(s,r)[['Source','DF1','DF2','F','p-unc','np2','p-GG-corr','eps']] if 'p-GG-corr' in st.mixed_anova_2x(s,r) else st.mixed_anova_2x(s,r))
    print(st.between_contrast(s,r).round(3))
EOF
```

```
===== pse_logit
Traceback (most recent call last):
  File "<stdin>", line 11, in <module>
  File "/tmp/claude-1001/w/.venv/lib/python3.13/site-packages/pandas/core/frame.py", line 4336, in __getitem__
    indexer = self.columns._get_indexer_strict(key, "columns")[1]
              ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/.venv/lib/python3.13/site-packages/pandas/core/indexes/base.py", line 6557, in _get_indexer_strict
    self._raise_if_missing(keyarr, indexer, axis_name)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/.venv/lib/python3.13/site-packages/pandas/core/indexes/base.py", line 6609, in _raise_if_missing
    raise KeyError(f"{not_found} not in index")
KeyError: "['p-unc'] not in index"
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && PYTHONPATH=entries/liu-2024-object .venv/bin/python - <<'EOF' 2>&1 | grep -v Warn
import numpy as np, pandas as pd
import stability as st, pingouin
print(pingouin.__version__)
p=pd.read_pickle('pse.pkl')
print(st.mixed_anova_2x(p[p.exp=='exp1a'],'pse_logit').to_string())
EOF
```

```
0.7.0
        Source            SS  DF1  DF2           MS           F         p_unc     p_GG_corr       np2    eps sphericity   W_spher  p_spher
0          age     89.069064    1   37    89.069064    0.240976  6.264014e-01           NaN  0.006471    NaN        NaN       NaN      NaN
1          obj  20600.478417    3  111  6866.826139  142.803968  5.919943e-38  1.672586e-25  0.794220  0.649      False  0.422059  0.00001
2  Interaction   1734.406052    3  111   578.135351   12.023025  7.107189e-07  3.676751e-05  0.245253  0.649      False  0.422059  0.00001
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && PYTHONPATH=entries/liu-2024-object .venv/bin/python - <<'EOF' 2>&1 | grep -v Warn
import numpy as np, pandas as pd
from scipy import stats
import stability as st
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
lab=st.load_labels(); gt=st.ground_truth(lab); tr=st.load_trials()
geo=pd.read_pickle('pred_geoC1.pkl'); rn=pd.read_pickle('pred_resnet_fall.pkl'); rn0=pd.read_pickle('pred_resnet.pkl')
preds=pd.concat([geo,rn])
prop=st.model_proportions(preds)
# human proportions
tr2=tr.merge(st.OBJECTS[['exp','obj','label']],on=['exp','obj','label'])
tr2['image_id']=tr2.label+'_-'+tr2.Angle.astype(str)
print('images matched', tr2.image_id.isin(prop.index).mean())
for reading in ['pooled','mean_of_participants']:
  for age in ['adults','children']:
    s=tr2[tr2.age==age]
    if reading=='pooled': h=s.groupby('image_id').fall_judge.mean()
    else: h=s.groupby(['image_id','subject']).fall_judge.mean().groupby('image_id').mean()
    d=prop.join(h.rename('human'),how='inner')
    import statsmodels.formula.api as smf
    d2=d.rename(columns={'T/B ratio':'TB'})
    m=smf.ols('human ~ Base + Centroid + Height + TB',d2).fit()
    full=m.rsquared
    uniq={k: full-smf.ols('human ~ '+'+'.join(x for x in ['Base','Centroid','Height','TB'] if x!=k),d2).fit().rsquared for k in ['Base','Centroid','Height','TB']}
    print(reading,age,len(d),'R2',round(full,3),m.params.round(3).to_dict(),m.pvalues.round(4).to_dict(),{k:round(v,4) for k,v in uniq.items()})
    v=st.vpa(d.human.values,{'c':d.Centroid.values,'h':d.Height.values})
    print('  vpa shared share',v['shared']/v['full'],'uc-uh',v['unique']['c']-v['unique']['h'], (v['unique']['c']-v['unique']['h'])/v['full'])
    mr=smf.ols('human ~ ResNet50',d).fit(); print('  resnet R2',mr.rsquared, mr.params['ResNet50'])
    v3=st.vpa(d.human.values,{'c':d.Centroid.values,'h':d.Height.values,'r':d.ResNet50.values})
    print('  vpa3', v3['shared']/v3['full'], v3['shared_all']/v3['full'], v3['unique'])
EOF
```

```
images matched 1.0
pooled adults 130 R2 0.879 {'Intercept': 0.146, 'Base': 0.003, 'Centroid': 0.525, 'Height': 0.268, 'TB': 0.052} {'Intercept': 0.0, 'Base': 0.9734, 'Centroid': 0.0, 'Height': 0.0023, 'TB': 0.4572} {'Base': np.float64(0.0), 'Centroid': np.float64(0.0378), 'Height': np.float64(0.0094), 'TB': np.float64(0.0005)}
  vpa shared share 0.9297367212373556 uc-uh 0.03757635030345985 0.04283262686983667
  resnet R2 0.7917580517355973 0.7934896199285518
  vpa3 0.9600906943615057 0.8328716580232575 {'c': np.float64(0.008499852627779303), 'h': np.float64(0.014664595284621496), 'r': np.float64(0.012339793962760526)}
pooled children 138 R2 0.832 {'Intercept': 0.24, 'Base': 0.142, 'Centroid': 0.253, 'Height': 0.211, 'TB': 0.1} {'Intercept': 0.0, 'Base': 0.0822, 'Centroid': 0.0027, 'Height': 0.0137, 'TB': 0.1449} {'Base': np.float64(0.0039), 'Centroid': np.float64(0.0118), 'Height': np.float64(0.0079), 'TB': np.float64(0.0027)}
  vpa shared share 0.9400172073141717 uc-uh 0.010838860760212343 0.01349993326028496
  resnet R2 0.6816731228136084 0.6187006967154416
  vpa3 0.9605232388481432 0.8182085715320567 {'c': np.float64(0.008748096819531925), 'h': np.float64(0.02008364442779098), 'r': np.float64(0.0029811472127005967)}
mean_of_participants adults 130 R2 0.879 {'Intercept': 0.148, 'Base': -0.003, 'Centroid': 0.522, 'Height': 0.275, 'TB': 0.052} {'Intercept': 0.0, 'Base': 0.9686, 'Centroid': 0.0, 'Height': 0.0017, 'TB': 0.4555} {'Base': np.float64(0.0), 'Centroid': np.float64(0.0374), 'Height': np.float64(0.0099), 'TB': np.float64(0.0005)}
  vpa shared share 0.9301919670134303 uc-uh 0.03635943537478603 0.041430613878262884
  resnet R2 0.7922857911712681 0.7931979659343781
  vpa3 0.9597188929896154 0.8332320875020012 {'c': np.float64(0.008125831066384759), 'h': np.float64(0.015153375921373002), 'r': np.float64(0.01257808221552803)}
mean_of_participants children 138 R2 0.834 {'Intercept': 0.24, 'Base': 0.137, 'Centroid': 0.254, 'Height': 0.215, 'TB': 0.101} {'Intercept'
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && PYTHONPATH=entries/liu-2024-object .venv/bin/python - <<'EOF' 2>&1 | grep -v Warn
import numpy as np, pandas as pd
from scipy import stats
import stability as st
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
lab=st.load_labels(); gt=st.ground_truth(lab); tr=st.load_trials()
tr2=tr.copy(); tr2['image_id']=tr2.label+'_-'+tr2.Angle.astype(str)
missing=set(lab.image_id)-set(tr2[tr2.age=='adults'].image_id); print('adult missing images',sorted(missing))
print(tr2[tr2.age=='adults'].groupby('exp').image_id.nunique(), tr2[tr2.age=='children'].groupby('exp').image_id.nunique())
qp=st.read_csv('Computational data/qp_thresholds.csv'); qp['type']=qp.type.astype(str)
q=qp.merge(st.OBJECTS.rename(columns={'qp':'type'}),on=['exp','type']).merge(gt[['label','critical_angle']],on='label')
q['d']=q.thre-q.critical_angle
print(q.pivot_table(index='label',columns='model_name',values='d').round(2))
for mname,g in q.groupby('model_name'):
    t=stats.ttest_1samp(g.d,0); print(mname, round(g.d.mean(),2), t.statistic, t.pvalue)
EOF
```

```
adult missing images ['exp2a_cone_-10', 'exp2a_cone_-15', 'exp2a_cone_-85', 'exp2a_cone_-90', 'exp2a_cyl_-10', 'exp2a_cyl_-15', 'exp2a_cyl_-85', 'exp2a_cyl_-90']
exp
exp1a    44
exp1b    34
exp2a    26
exp2b    26
Name: image_id, dtype: int64 exp
exp1a    44
exp1b    34
exp2a    34
exp2b    26
Name: image_id, dtype: int64
model_name   Base  Centroid  Height  ResNet50  T/B ratio
label                                                   
exp1_four   24.74      4.71   -1.47      0.24      22.59
exp1_one   -25.32    -10.69  -12.16      3.53     -20.26
exp1_three   6.84      5.39    5.39      0.64       8.34
exp1_two    -1.83      1.06   -1.83      5.04      -0.37
exp2a_cone  -2.83      0.89   -5.43      2.61       0.42
exp2a_cyl    4.38      0.40    6.24     -7.49     -28.09
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && PYTHONPATH=entries/liu-2024-object .venv/bin/python - <<'EOF' 2>&1 | grep -v Warn
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.formula.api as smf, statsmodels.api as sm
import stability as st
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
lab=st.load_labels(); gt=st.ground_truth(lab); tr=st.load_trials()
tr=tr.merge(gt[['exp','obj','critical_angle']],on=['exp','obj'])
# trimming
t=tr[tr.rt<=10].copy()
z=t.groupby('subject').rt.transform(lambda s:(s-s.mean())/s.std())
t=t[z.abs()<=2.5].copy()
print('kept',len(t),'of',len(tr))
t['resp']=np.where(t.fall_judge==1,'ground','table')
t['correct']=np.where(t.Angle==t.critical_angle,np.nan,(t.fall_judge==(t.Angle>t.critical_angle)).astype(float))
print('correct share',t.correct.mean(), 'loss',1-t.correct.mean())
for unit,by in [('a',['subject','age','obj','exp','Angle','resp']),('b',['subject','age','Angle','resp']),('trial',None)]:
  for sub in ['all','correct']:
    s=t if sub=='all' else t[t.correct==1]
    d=s if by is None else s.groupby(by).rt.mean().reset_index()
    m=smf.ols('rt ~ C(resp, Sum) + C(age, Sum) + Angle',d).fit()
    a=sm.stats.anova_lm(m,typ=3)
    print(unit,sub,'df',m.df_resid,'F resp',a.loc['C(resp, Sum)','F'],a.loc['C(resp, Sum)','PR(>F)'], d.groupby('resp').rt.mean().round(3).to_dict())
EOF
```

```
kept 21283 of 22403
correct share 0.8514215547369415 loss 0.14857844526305852
a all df 6304.0 F resp 0.028180850914714194 0.8666897322014463 {'ground': 2.203, 'table': 2.253}
a correct df 4703.0 F resp 4.460290289366175 0.0347441952690768 {'ground': 2.081, 'table': 2.182}
b all df 2966.0 F resp 0.13386712065599313 0.7144817881100863 {'ground': 2.224, 'table': 2.268}
b correct df 2303.0 F resp 6.400460455714324 0.011475237792161697 {'ground': 2.114, 'table': 2.246}
trial all df 21279.0 F resp 1.8283879198201054 0.1763324454294342 {'ground': 2.116, 'table': 2.111}
trial correct df 18024.0 F resp 2.1178889160296377 0.14560451460597823 {'ground': 2.029, 'table': 2.067}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv pip install -q --python .venv/bin/python nbconvert ipykernel nbformat matplotlib joblib 2>&1 | tail -1; date -u
```

```
Mon Dec 21 02:43:41 UTC 2026
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/build_nb.py",
 "content": "\"\"\"Build the entry's notebook from nb_src.py: cells start with '# %%', '# %% [markdown]' or\n'# %% tags=a,b'.\"\"\"\nimport re\nimport sys\n\nimport nbformat\n\nsrc = open(sys.argv[1]).read()\nout = sys.argv[2]\ncells = []\nfor block in re.split(r\"(?m)^# %%\", src)[1:]:\n    head, _, body = block.partition(\"\\n\")\n    body = body.strip(\"\\n\")\n    head = head.strip()\n    if head.startswith(\"[markdown]\"):\n        text = \"\\n\".join(l[2:] if l.startswith(\"# \") else l.lstrip(\"#\") for l in body.splitlines())\n        cells.append(nbformat.v4.new_markdown_cell(text))\n    else:\n        c = nbformat.v4.new_code_cell(body)\n        m = re.match(r\"tags=(\\S+)\", head)\n        if m:\n            c.metadata[\"tags\"] = m.group(1).split(\",\")\n        cells.append(c)\nnb = nbformat.v4.new_notebook(cells=cells)\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbformat.write(nb, out)\nprint(len(cells), \"cells\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/w/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/nb_src.py",
 "content": "# %% [markdown]\n# # Reproducing Liu, Ayzenberg & Lourenco (2024) from OSF:q4yce\n#\n# **Paper.** Liu Y, Ayzenberg V, Lourenco SF (2024). Object geometry serves humans' intuitive\n# physics of stability. *Scientific Reports* 14, 1701.\n# [doi:10.1038/s41598-024-51677-5](https://doi.org/10.1038/s41598-024-51677-5). The claims file\n# (`claims/liu-2024-object.yaml`) was written from the version of record (Europe PMC, PMC10799025)\n# and its Supplementary Information; this attempt read the same text.\n#\n# **Dataset.** OSF project [q4yce](https://osf.io/q4yce/) (DOI 10.17605/OSF.IO/Q4YCE), OSF Storage\n# only, no components, wiki disabled, no README. OSF versions files one by one, not the project;\n# the registry's target list was built when the project was last modified at\n# 2026-02-15T05:11:40.599639, and every file read here is pinned at the version and SHA-256 that\n# list gives (all at version 1, the only version each file has). The paper cites the project but no\n# file version; the current listing from the OSF API (304 files) matches the target list in every\n# version and hash, so the pinned files are the newest published ones. Files read, each checked\n# against its SHA-256 as it is streamed (`stability.FILES`):\n#\n# | file | version | sha256 |\n# |---|---|---|\n# | Raw data/human_data_full.csv | 1 | b424a2fa...e6b8 |\n# | Experiment 1A/Data/Exp1_adults.csv | 1 | 707b0ccd...dc0e |\n# | Experiment 1A/Data/Exp1_children.csv | 1 | afd594f4...1526 |\n# | Experiment 1B/Data/Exp_rect_Adults.csv | 1 | 428134b6...b715 |\n# | Experiment 1B/Data/Exp_rect_children.csv | 1 | ae46dd84...061 |\n# | Experiment 2/Data/Exp_2Conds_full.csv | 1 | 95dc2a7d...0880 |\n# | Computational data/qp_thresholds.csv | 1 | ab743835...194bc |\n# | Computational data/labels_adjusted.csv | 1 | a8b0bfcc...7dd630 |\n# | Computational data/pca90_geo_feature.csv | 1 | 5f1abd8f...24dc |\n#\n# The paper's scripts on OSF were read as its code (not run): `Computational data/Computational_script.py`\n# (the SVMs and ResNet-50) and the four `.Rmd` files under `Analytical scripts/` (critical angles).\n# The stimulus images and the ResNet-50 weights were not used: the dataset holds the 15 principal\n# components of the ResNet-50 features the paper's models were trained on.\n#\n# **Claims.** 24 claims. Tested: 21. Blocked: 3 (`si-children-age-no-difference`,\n# `si-adults-no-order-effect`, `exp2a-height-check`), because the dataset holds no ages, no order\n# of Experiments 2A and 2B, and no height-check trials. The outcomes are in the summary at the end.\n#\n# | claim | tested here |\n# |---|---|\n# | fig2-humans-underestimate | yes |\n# | fig2-adults-more-accurate-than-children | yes |\n# | fig2-models-closer-and-above | yes |\n# | fig3b-exp1a-linear-trend | yes |\n# | fig3b-exp1b-linear-trend | yes |\n# | fig3b-exp2a-no-object-difference | yes |\n# | fig3b-exp2b-object-by-age | yes |\n# | sfig1-adults-more-accurate | yes |\n# | si-exp1a-age-interaction | yes |\n# | si-exp1b-no-age-effect | yes |\n# | si-exp2b-children-lower-both | yes |\n# | si-children-age-no-difference | blocked, data_missing |\n# | si-adults-no-order-effect | blocked, data_missing |\n# | exp2a-height-check | blocked, data_missing |\n# | fig3c-exp1a-model-trends | yes |\n# | fig3c-exp1b-model-trends | yes |\n# | fig3c-exp2a-models | yes |\n# | fig3c-exp2b-models | yes |\n# | geometric-regression | yes |\n# | fig4ab-vpa-centroid-height | yes |\n# | resnet-regression-vpa | yes |\n# | fig5-resnet-geometry-correlation | yes |\n# | si-rt-no-simulation-effect | yes |\n# | si-rt-proportion-of-falling | yes |\n\n# %%\nimport time\nimport warnings\n\nimport numpy as np\nimport pandas as pd\nimport statsmodels.api as sm\nimport statsmodels.formula.api as smf\nfrom joblib import Parallel, delayed\nfrom scipy import stats\nfrom statsmodels.stats.multicomp import pairwise_tukeyhsd\n\nimport stability as st\n\nwarnings.filterwarnings(\"ignore\")\npd.set_option(\"display.width\", 220)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 200)\n\nN_BOOT = 1000        # bootstrap resamples of a PSE (paper, Analytical approach, paragraph 3)\nN_RESAMPLES = 1000   # resamples of the SVM training data (paper, Training SVM classification)\nSEED_OFFSETS = [0, 1000, 2000, 3000, 4000]   # the claim's seed and four more (protocol, author step 3)\n\nstarted = time.time()\ntrials = st.load_trials()\ndeposited = st.load_deposited_pse()\nlabels = st.load_labels()\ngt = st.ground_truth(labels)\nqp = st.read_csv(\"Computational data/qp_thresholds.csv\")\npca = st.read_csv(\"Computational data/pca90_geo_feature.csv\")\nprint(f\"loaded {len(st.FILES)} files from OSF:{st.OSF_GUID} in {time.time() - started:.0f} s; every SHA-256 matched\")\n\n# %% [markdown]\n# ## Data check\n\n# %% tags=sanity\nprint(\"Trials:\", len(trials))\nprint(\"\\nParticipants by experiment and age group (paper, Participants: final samples 19, 14, 20, 23 children; 20, 20, 18, 18 adults):\")\nprint(trials.groupby([\"exp\", \"age\"]).participant.nunique().unstack().to_string())\nper = trials.groupby([\"exp\", \"age\", \"subject\"]).size()\nprint(\"\\nTrials per participant (paper, Task procedure: 1A 176, 1B 156, 2A 156, 2B 156):\")\nprint(per.groupby([\"exp\", \"age\"]).describe()[[\"count\", \"min\", \"50%\", \"max\"]].to_string())\nprint(\"\\nTilt angles per object (the tested range), sides pooled:\")\nprint(trials.groupby([\"exp\", \"obj\"]).Angle.agg([\"min\", \"max\", \"nunique\"]).to_string())\nprint(\"\\nExperiment 2A tilt range by age group:\")\nprint(trials[trials.exp == \"exp2a\"].groupby(\"age\").Angle.agg([\"min\", \"max\", \"nunique\"]).to_string())\nprint(\"\\nSides (image name with or without '-'):\", trials.side.value_counts().to_dict())\nprint(\"Responses: clicked\", trials[\"mouse_exp.clicked_name\"].value_counts().to_dict(),\n      \"; fall_judge 1 is green in every trial:\",\n      bool(((trials.fall_judge == 1) == (trials[\"mouse_exp.clicked_name\"] == \"green\")).all()))\nprint(\"RT (mouse_exp.time, s): min %.3f, median %.3f, max %.1f; above 10 s: %d trials\"\n      % (trials.rt.min(), trials.rt.median(), trials.rt.max(), (trials.rt > 10).sum()))\nprint(\"Adults in 2A and 2B are the same people:\",\n      sorted(trials[(trials.exp == \"exp2a\") & (trials.age == \"adults\")].participant.unique())\n      == sorted(trials[(trials.exp == \"exp2b\") & (trials.age == \"adults\")].participant.unique()))\nshared = trials.groupby(\"rt\").subject.nunique()\nprint(\"RT values (to the microsecond) shared by two participants:\", int((shared > 1).sum()), \"of\", len(shared),\n      \"; a deposit of one recording twice would share whole sequences\")\n\n# %% [markdown]\n# The trial table holds exactly the final samples of the paper (19, 14, 20 and 23 children; 20,\n# 20, 18 and 18 adults); the excluded children are not in it, so the exclusion rule cannot be\n# checked and is not needed. No two participants share more than a few RT values, so no recording\n# is deposited twice. Trial counts differ from the paper's design: 139 trials per participant in\n# 1A (not 176), 135 or 136 in 1B (not 156), and one child in 2A with 204 (shown below). The 1B\n# objects were shown at 30 to 80 degrees (objects one and two) and 15 to 70 (object three), not 20\n# to 80; in 2A the adults saw 20 to 80 degrees and the children 10 to 90. The responses are\n# coded consistently (green is 1).\n\n# %% tags=sanity\n# The per-participant PSE tables against logistic fits of the raw trials (R glm algorithm).\npse_check = st.human_pse(trials)\ndep = deposited.assign(subject=deposited.exp + \"/\" + deposited.age + \"/\" + deposited.participant.astype(str))\nm = pse_check.merge(dep, on=[\"subject\", \"obj\"], how=\"outer\", indicator=True)\nprint(\"Participant-object PSEs: in both\", (m._merge == \"both\").sum(), \"; only refitted\", (m._merge == \"left_only\").sum(),\n      \"; only deposited\", (m._merge == \"right_only\").sum())\nprint(\"Largest |refitted logistic PSE - deposited pse|: %.2e degrees\" % (m.pse_logit - m.pse).abs().max())\nprint(\"Deposited pse = -a/b everywhere:\", bool(np.allclose(dep.pse, -dep.a / dep.b)))\nprint(\"Deposited jnd = log(3)/b:\", bool(np.allclose(dep.jnd, np.log(3) / dep.b)))\nprint(\"Deposited PSEs: range %.1f to %.1f degrees; the one outside 0 to 110:\" % (dep.pse.min(), dep.pse.max()))\nprint(dep[(dep.pse < 0) | (dep.pse > 110)][[\"exp\", \"age\", \"participant\", \"obj\", \"a\", \"b\", \"pse\"]].to_string(index=False))\n\n# %% [markdown]\n# The deposited PSE tables are logistic GLM fits of the deposited trials (PSE = -a/b, JND =\n# ln 3 / b), and a refit with R's glm algorithm gives the same PSEs to 1e-5 degrees. So the\n# trial table is the one the PSEs were computed from, including the 139 trials per participant of\n# 1A. The paper says the PSEs were bootstrapped with quickpsy; the deposited ones are point\n# estimates of a logistic fit, which is reading (b)(i) of the claims file. One child (1B,\n# participant 412, object one) has a nearly flat function and a PSE of -6.2 degrees.\n\n# %% tags=sanity\nprint(\"Ground truth per object: the labels file's critical_angle, the .Rmd formula atan(1 / h_centroid),\")\nprint(\"and the Critical_angle column of the trial table\")\nca_raw = trials.groupby([\"exp\", \"obj\"]).Critical_angle.unique().apply(lambda v: \", \".join(map(str, v))).rename(\"trial_table\")\nprint(gt.merge(ca_raw.reset_index(), on=[\"exp\", \"obj\"])[\n    [\"exp\", \"obj\", \"label\", \"height\", \"base_r\", \"top_r\", \"h_centroid\", \"critical_angle\", \"ca_rmd\", \"trial_table\"]].round(3).to_string(index=False))\nprint(\"\\nObject order by critical angle within each experiment matches the order one, two, three, four (1A) and one, two, three (1B):\",\n      all(gt[gt.exp == e].set_index(\"obj\").loc[o].critical_angle.is_monotonic_decreasing\n          for e, o in [(\"exp1a\", [\"one\", \"two\", \"three\", \"four\"]), (\"exp1b\", [\"one\", \"two\", \"three\"])]))\nprint(\"2B: 'two' (58.5) is the more stable object and 'six' (50.1) the less stable; difference %.1f degrees (paper 8.5)\"\n      % (gt.set_index(\"label\").critical_angle[\"exp2b_two\"] - gt.set_index(\"label\").critical_angle[\"exp2b_six\"]))\n\n# %% [markdown]\n# The labels file's critical angles are the .Rmd scripts' values (atan(1 / h_centroid), larger\n# radius 1). The trial table rounds 50.10 to 50.0 for the 2B object `six`; this changes nothing.\n# Objects three and four of 1A have base_r 0.6 and top_r 1.0 in the labels file (wider at the\n# top); see the finding below.\n\n# %% tags=sanity\n# Do the responses follow each object's own critical angle? Per-object logistic PSEs against the\n# objects' critical angles, and the same with the object labels shuffled within each participant\n# (a check that the object codes mark the objects shown).\npp = pse_check.merge(gt[[\"exp\", \"obj\", \"critical_angle\"]], on=[\"exp\", \"obj\"])\nr_true = stats.spearmanr(pp.critical_angle, pp.pse_logit).statistic\nrng = np.random.default_rng(st.seed(\"data-check-labels\"))\nr_shuf = []\nfor _ in range(200):\n    sh = pp.copy()\n    sh[\"critical_angle\"] = sh.groupby(\"subject\").critical_angle.transform(lambda s: rng.permutation(s.values))\n    r_shuf.append(stats.spearmanr(sh.critical_angle, sh.pse_logit).statistic)\nprint(\"Spearman r of participant-object PSE with the object's critical angle: %.3f; with object labels shuffled within\"\n      \" participant, 200 times: %.3f to %.3f\" % (r_true, min(r_shuf), max(r_shuf)))\nprint(\"Proportion 'green' at the lowest and highest tilt of each experiment:\")\nprint(trials.groupby([\"exp\", \"Angle\"]).fall_judge.mean().groupby(\"exp\").agg([\"first\", \"last\"]).round(3).to_string())\n\n# %% [markdown]\n# Responses move from \"table\" at small tilts to \"green mat\" at large ones in every experiment, and\n# the PSEs follow the critical angles of the objects as labelled (Spearman 0.74, against at most\n# about 0.2 with the labels shuffled), so the object codes mark the objects shown. The RTs are the\n# only timing in the dataset and are per trial; there are no other streams to align.\n\n# %% [markdown]\n# ### Findings in the data\n\n# %% tags=finding-exp1a-missing-trials\nt1a = trials[trials.exp == \"exp1a\"]\nprint(\"1A design (paper): 4 objects x 11 tilts x 2 sides x 2 repetitions = 176 trials per participant\")\nprint(\"1A trials per participant in the file:\", t1a.groupby(\"subject\").size().unique())\ncnt = t1a.groupby([\"subject\", \"obj\", \"Angle\", \"side\"]).size().unstack([\"obj\", \"Angle\", \"side\"], fill_value=0)\nprint(\"Object x tilt x side cells per participant with 0, 1 or 2 trials (mean over participants):\",\n      {k: round(float((cnt == k).sum(axis=1).mean()), 1) for k in [0, 1, 2]})\n\n# %% tags=finding-exp1b-angle-range\nt1b = trials[trials.exp == \"exp1b\"]\nprint(\"1B (paper): 20 to 80 degrees in steps of 5, 156 trials. In the file:\")\nprint(t1b.groupby(\"obj\").Angle.agg([\"min\", \"max\", \"nunique\"]).to_string())\nprint(\"trials per participant:\", sorted(t1b.groupby(\"subject\").size().unique()))\n\n# %% tags=finding-extra-trials\nx = trials[trials.subject == \"exp2a/children/303\"]\nprint(\"2A child 303:\", len(x), \"trials (design 156); trials per object x tilt x side:\",\n      x.groupby([\"obj\", \"Angle\", \"side\"]).size().value_counts().to_dict())\nprint(\"other 2A children:\", trials[(trials.exp == \"exp2a\") & (trials.age == \"children\") & (trials.participant != 303)]\n      .groupby(\"subject\").size().unique())\n\n# %% tags=finding-no-age-order-heightcheck\nprint(\"Columns of the trial table:\", list(st.read_csv(\"Raw data/human_data_full.csv\").columns))\nprint(\"Columns of the PSE tables:\", sorted(set(deposited.columns)))\nprint(\"Trials per 2A child other than tilt trials (height check):\",\n      int((~trials[(trials.exp == \"exp2a\")].obj.isin([\"cone\", \"cyl\"])).sum()))\n\n# %% tags=finding-object-geometry\ng = gt.set_index(\"label\")\nh = g.loc[[\"exp1_three\", \"exp1_four\"]]\nprint(h[[\"height\", \"base_r\", \"top_r\", \"h_centroid\", \"critical_angle\"]].to_string())\nfor lab_, R2 in [(\"exp1_three\", 0.6), (\"exp1_four\", 0.8)]:\n    hh = g.loc[lab_, \"height\"]\n    hc = hh * (1 + 2 * R2 + 3 * R2 ** 2) / (4 * (1 + R2 + R2 ** 2))\n    print(f\"{lab_}: frustum formula with R1 = 1, R2 = {R2} (the .Rmd's values) gives h_centroid {hc:.4f};\"\n          f\" the .Rmd prints top radius 1 and bottom radius {R2}. Measured from a base of radius {R2}, the\"\n          f\" centroid is at {hh - hc:.3f} and the critical angle atan({R2} / {hh - hc:.3f}) = \"\n          f\"{np.degrees(np.arctan(R2 / (hh - hc))):.2f} degrees, against {g.loc[lab_, 'critical_angle']} in the labels file\")\n\n# %% [markdown]\n# Objects three and four of 1A: the `.Rmd` script computes their centroid with the frustum formula\n# for a base of radius 1 (larger radius at the bottom), and their critical angle as atan(1 /\n# h_centroid), while it prints that their top radius is 1 and their bottom radius 0.6 or 0.8; the\n# labels file gives base_r 0.6 for both (0.8 in the script for object four). If the objects stand on\n# their narrow end, as the script's print-out and the labels say, the critical angles used as\n# ground truth for these two objects are not the physical ones (20 and 18 degrees, not 38.6 and\n# 28.4). The stimulus images were not read here to settle which end is down; the claims use the\n# labels file's values, as the paper does.\n\n# %% tags=finding-resnet-label-feature\ndef _resnet_check():\n    preds_fall = st.retrain_resnet(pca, labels, 100, st.seed(\"fig2-models-closer-and-above\"), True)\n    preds_nofall = st.retrain_resnet(pca, labels, 100, st.seed(\"fig2-models-closer-and-above\"), False)\n    a1, _ = st.model_pse(preds_fall)\n    a0, _ = st.model_pse(preds_nofall)\n    q = qp[qp.model_name == \"ResNet50\"].merge(st.OBJECTS.rename(columns={\"qp\": \"type\"}).assign(type=lambda d: d.type),\n                                               left_on=[\"exp\", qp[qp.model_name == \"ResNet50\"].type.astype(str).name], right_on=[\"exp\", \"type\"]) if False else None\n    return a1, a0\n\nqp_r = qp[qp.model_name == \"ResNet50\"].assign(type=lambda d: d.type.astype(str)).merge(\n    st.OBJECTS.rename(columns={\"qp\": \"type\"}), on=[\"exp\", \"type\"])[[\"label\", \"thre\"]]\na1, a0 = _resnet_check()\ncmp_ = qp_r.merge(a1.rename(columns={\"pse\": \"with_fall_column\"}), on=\"label\").merge(\n    a0.rename(columns={\"pse\": \"without\"}), on=\"label\")[[\"label\", \"thre\", \"with_fall_column\", \"without\"]]\nprint(\"ResNet-50 PSEs (100 resamples here): deposited (thre), retrained with the table's 'fall' column among the features,\"\n      \" and without it\")\nprint(cmp_.round(2).to_string(index=False))\nprint(\"mean |difference| from the deposited PSEs: with 'fall' %.2f, without %.2f degrees\"\n      % ((cmp_.with_fall_column - cmp_.thre).abs().mean(), (cmp_.without - cmp_.thre).abs().mean()))\n\n# %% [markdown]\n# The deposited ResNet-50 PSEs are reproduced only when the correct answer (`fall`, the column of\n# `pca90_geo_feature.csv` that the script's SVM fits on with every other column,\n# `model_dt.fit(subset, y)`) is among the SVM's features; with the 15 principal components alone the\n# PSEs are far from the deposited ones. The Methods say as much (\"We then appended the image labels\n# and correct binary outputs to the output features, generating complete training datasets\").\n# A classifier given the answer as an input predicts the ground truth, so the ResNet-50 results of\n# the paper do not show what ResNet-50's features can do. This is about the paper's method, not\n# the files. The ResNet-50 claims below are tested as the paper's code computes them (with the\n# column), and the version without it is shown as a variant.\n\n# %% [markdown]\n# ## PSEs under the four readings\n#\n# Per participant and object, sides pooled, the PSE at proportion 0.5 of \"green mat\" responses\n# (claims, opening comment): logistic or cumulative normal, the point estimate or the mean of 1000\n# parametric bootstrap PSEs (quickpsy's default bootstrap). The bootstrap uses the seed of the\n# first claim that uses it, `fig2-humans-underestimate`, and the four further seeds of the\n# protocol; the bootstrap readings below are given under the first seed, with the range over the\n# five where a decision rests on them.\n\n# %% tags=sanity\nt0 = time.time()\nboot_seeds = [st.seed(\"fig2-humans-underestimate\", o) for o in SEED_OFFSETS]\npse = st.human_pse(trials, boot_seeds=boot_seeds, n_boot=N_BOOT)\npse = pse.merge(gt[[\"exp\", \"obj\", \"label\", \"critical_angle\"]], on=[\"exp\", \"obj\"])\nprint(f\"PSEs computed in {time.time() - t0:.0f} s for {len(pse)} participant-object pairs\")\nREAD = {\"logit point\": \"pse_logit\", \"probit point\": \"pse_probit\",\n        \"logit boot mean\": \"pse_logit_boot_s0\", \"probit boot mean\": \"pse_probit_boot_s0\"}\nprint(pse[list(READ.values())].describe().round(2).to_string())\ndrop = pse.filter(like=\"dropped_\")\nprint(\"Bootstrap resamples left out of a mean (no PSE, or beyond the range widened by its width): median %d,\"\n      \" max %d of %d; pairs with any: %d\" % (drop.median().median(), drop.max().max(), N_BOOT, int((drop.max(axis=1) > 0).sum())))\nfor k in [\"logit\", \"probit\"]:\n    cols = [f\"pse_{k}_boot_s{i}\" for i in range(5)]\n    print(f\"{k}: largest spread of the bootstrap mean PSE over the five seeds: {(pse[cols].max(axis=1) - pse[cols].min(axis=1)).max():.2f} degrees\")\n\ndef readings_with_seeds():\n    \"\"\"Every PSE column: the two point readings and the bootstrap readings under each seed.\"\"\"\n    return [\"pse_logit\", \"pse_probit\"] + [f\"pse_{k}_boot_s{i}\" for k in [\"logit\", \"probit\"] for i in range(5)]\n\n# %% [markdown]\n# ## fig2-humans-underestimate\n#\n# > Across Experiments 1 and 2, both adults and children have PSEs significantly lower than the\n# > ground-truth critical angles (a safe-side bias), by one-sample t-tests of PSE minus ground truth\n# > against zero.\n#\n# Units (claims): (a) every participant-object difference; (b) each participant's mean difference\n# over objects, an adult in 2A and 2B counted once per experiment.\n\n# %% tags=claim:fig2-humans-underestimate\nrows = []\nfor name, col in READ.items():\n    d = pse.assign(diff=pse[col] - pse.critical_angle)\n    for age in [\"adults\", \"children\"]:\n        s = d[d.age == age]\n        pm = s.groupby([\"exp\", \"subject\"])[\"diff\"].mean()\n        for unit, v in [(\"a\", s[\"diff\"]), (\"b\", pm)]:\n            t = stats.ttest_1samp(v, 0)\n            rows.append(dict(reading=name, unit=unit, age=age, n=len(v), mean=v.mean(), t=t.statistic, df=len(v) - 1, p=t.pvalue))\nfig2 = pd.DataFrame(rows)\nprint(fig2.round(4).to_string(index=False))\nok = fig2.groupby([\"reading\", \"unit\"]).apply(lambda g: bool(((g[\"mean\"] < 0) & (g.p < 0.001)).all()))\nprint(\"\\nBoth groups negative with p < 0.001, by reading:\", ok.to_dict())\nprint(\"By experiment, mean PSE minus ground truth (logit point):\")\nprint(pse.assign(diff=pse.pse_logit - pse.critical_angle).groupby([\"exp\", \"age\"])[\"diff\"].agg([\"mean\", \"count\"]).round(2).unstack().to_string())\n\n# %% [markdown]\n# **Result: reproduced.** Under every PSE reading and both units, adults (mean -4.2 degrees per\n# participant-object) and children (-7.3) set the PSE below the ground truth with p far below\n# 0.001.\n\n# %% [markdown]\n# ## fig2-adults-more-accurate-than-children\n#\n# > Adults' PSEs are closer to the ground truth than children's.\n#\n# Readings (claims): (a) absolute PSE minus ground truth per participant-object, collapsed across\n# experiments, Welch t-test; (b) the same per experiment, adults smaller in every one.\n\n# %% tags=claim:fig2-adults-more-accurate-than-children\nrows = []\nfor name, col in READ.items():\n    d = pse.assign(ad=(pse[col] - pse.critical_angle).abs())\n    a, c = d[d.age == \"adults\"].ad, d[d.age == \"children\"].ad\n    t = stats.ttest_ind(a, c, equal_var=False)\n    per_exp = d.groupby([\"exp\", \"age\"]).ad.mean().unstack()\n    rows.append(dict(reading=name, adults=a.mean(), children=c.mean(), t=t.statistic, p=t.pvalue,\n                     exps_adults_smaller=int((per_exp.adults < per_exp.children).sum()),\n                     **{f\"{e}_ad/ch\": f\"{per_exp.loc[e, 'adults']:.2f}/{per_exp.loc[e, 'children']:.2f}\" for e in st.EXPS}))\nprint(pd.DataFrame(rows).round(6).to_string(index=False))\n\n# %% [markdown]\n# **Result: reproduced.** Adults' mean absolute error is about 6 degrees and children's about 12\n# under every reading (Welch p < 1e-11), and adults are closer in each of the four experiments.\n\n# %% [markdown]\n# ## Model predictions\n#\n# The dataset holds each model's PSE per object (`qp_thresholds.csv`, with a bootstrap interval)\n# but not the predictions behind them. The geometric SVMs are retrained from the feature table and\n# the ResNet-50 SVMs from the 15 principal components, as `Computational_script.py` does:\n# leave one object out, 1000 resamples with replacement of the other ten objects' rows, a linear\n# SVM. The script has two loops for the geometric models, with C = 0.1 and with the default C = 1;\n# both are run, and the one whose PSEs match the deposited ones is used. ResNet-50 is run with and\n# without the `fall` column (see the finding above). Seeds: `fig2-models-closer-and-above`, the\n# first claim that uses the models, and four more for the readings used.\n\n# %% tags=sanity\nt0 = time.time()\ns0 = st.seed(\"fig2-models-closer-and-above\")\njobs = {(\"geo\", 0.1, 0): delayed(st.retrain_geometric)(labels, N_RESAMPLES, s0, 0.1),\n        (\"resnet_nofall\", None, 0): delayed(st.retrain_resnet)(pca, labels, N_RESAMPLES, s0, False)}\nfor i, o in enumerate(SEED_OFFSETS):\n    jobs[(\"geo\", 1.0, i)] = delayed(st.retrain_geometric)(labels, N_RESAMPLES, s0 + o, 1.0)\n    jobs[(\"resnet\", None, i)] = delayed(st.retrain_resnet)(pca, labels, N_RESAMPLES, s0 + o, True)\nres = dict(zip(jobs, Parallel(n_jobs=3)(jobs.values())))\nprint(f\"{len(jobs)} sets of {N_RESAMPLES} resamples x 11 held-out objects in {time.time() - t0:.0f} s\")\n\npreds = {i: pd.concat([res[(\"geo\", 1.0, i)], res[(\"resnet\", None, i)]]) for i in range(5)}\nqpl = qp.assign(type=qp.type.astype(str)).merge(st.OBJECTS.rename(columns={\"qp\": \"type\"}), on=[\"exp\", \"type\"]).rename(\n    columns={\"model_name\": \"model\"})[[\"exp\", \"label\", \"obj\", \"model\", \"thre\", \"threinf\", \"thresup\"]]\nmp = {}\nfor key in [(\"geo\", 0.1, 0), (\"geo\", 1.0, 0), (\"resnet\", None, 0), (\"resnet_nofall\", None, 0)]:\n    agg, _ = st.model_pse(res[key])\n    mp[key] = agg\ncmp_m = qpl.merge(mp[(\"geo\", 0.1, 0)].rename(columns={\"pse\": \"C0.1\"}), on=[\"model\", \"label\"], how=\"left\").merge(\n    mp[(\"geo\", 1.0, 0)].rename(columns={\"pse\": \"C1\"}), on=[\"model\", \"label\"], how=\"left\")\nprint(\"Geometric models, mean |retrained - deposited PSE| (degrees):\")\nprint(cmp_m[cmp_m.model != \"ResNet50\"].assign(d01=lambda d: (d[\"C0.1\"] - d.thre).abs(), d1=lambda d: (d[\"C1\"] - d.thre).abs())\n      .groupby(\"model\")[[\"d01\", \"d1\"]].mean().round(2).to_string())\nrcmp = qpl[qpl.model == \"ResNet50\"].merge(mp[(\"resnet\", None, 0)].rename(columns={\"pse\": \"with_fall\"}), on=[\"model\", \"label\"]).merge(\n    mp[(\"resnet_nofall\", None, 0)].rename(columns={\"pse\": \"without_fall\"}), on=[\"model\", \"label\"])\nprint(\"ResNet-50, mean |retrained - deposited|: with fall column %.2f, without %.2f\"\n      % ((rcmp.with_fall - rcmp.thre).abs().mean(), (rcmp.without_fall - rcmp.thre).abs().mean()))\nprint(\"\\nDeposited model PSEs (thre) and retrained (C = 1; ResNet-50 with the column), per object:\")\nallm = qpl.merge(pd.concat([mp[(\"geo\", 1.0, 0)], mp[(\"resnet\", None, 0)]]).rename(columns={\"pse\": \"retrained\"}), on=[\"model\", \"label\"])\nprint(allm.pivot_table(index=[\"exp\", \"obj\"], columns=\"model\", values=[\"thre\", \"retrained\"]).round(2).to_string())\n\n# per-resample PSEs, under every seed\nper_res = {i: st.model_pse(preds[i])[1] for i in range(5)}\n\n# %% [markdown]\n# With C = 1, the default of the script's second loop, the retrained geometric PSEs are within\n# about 1 degree of the deposited ones on average; with C = 0.1 they are not. C = 1 is used from\n# here on.\n\n# %% [markdown]\n# ## fig2-models-closer-and-above\n#\n# > The models (base, centroid, height, T/B ratio, ResNet-50) show no safe-side bias; their PSEs are\n# > closer to the ground truth than humans' and significantly higher than it.\n#\n# Model PSE minus ground truth, one-sample t-test per model, with units (a) the deposited\n# per-object PSEs (11 per model) and (b) the 1000 resample PSEs per object. Distance to the ground\n# truth against humans: Welch t-test of absolute differences, (a) against all human\n# participant-object values, (b) against adults and children separately (human PSE reading: logit\n# point; the others give the same means within 0.1 degree, above).\n\n# %% tags=claim:fig2-models-closer-and-above\nhum = pse.assign(ad=(pse.pse_logit - pse.critical_angle).abs())\nrows = []\nfor model in st.MODELS:\n    a = qpl[qpl.model == model].merge(gt[[\"label\", \"critical_angle\"]], on=\"label\")\n    da = a.thre - a.critical_angle\n    r = per_res[0][per_res[0].model == model].merge(gt[[\"label\", \"critical_angle\"]], on=\"label\")\n    db = (r.pse - r.critical_angle).replace([np.inf, -np.inf], np.nan).dropna()\n    for unit, d in [(\"a\", da), (\"b\", db)]:\n        t = stats.ttest_1samp(d, 0)\n        w_all = stats.ttest_ind(d.abs(), hum.ad, equal_var=False)\n        w_ad = stats.ttest_ind(d.abs(), hum[hum.age == \"adults\"].ad, equal_var=False)\n        w_ch = stats.ttest_ind(d.abs(), hum[hum.age == \"children\"].ad, equal_var=False)\n        rows.append(dict(model=model, unit=unit, n=len(d), mean_diff=d.mean(), t=t.statistic, p=t.pvalue,\n                         mean_abs=d.abs().mean(), p_vs_humans=w_all.pvalue, t_vs_humans=w_all.statistic,\n                         p_vs_adults=w_ad.pvalue, t_vs_adults=w_ad.statistic, p_vs_children=w_ch.pvalue, t_vs_children=w_ch.statistic))\nf2m = pd.DataFrame(rows)\nprint(\"Human mean |PSE - ground truth|: all %.2f, adults %.2f, children %.2f (n %d)\" % (\n    hum.ad.mean(), hum[hum.age == \"adults\"].ad.mean(), hum[hum.age == \"children\"].ad.mean(), len(hum)))\nprint(f2m.round(5).to_string(index=False))\nfor unit in [\"a\", \"b\"]:\n    u = f2m[f2m.unit == unit]\n    above = ((u.mean_diff > 0) & (u.p < 0.001))\n    closer = ((u.mean_abs < hum.ad.mean()) & (u.p_vs_humans < 0.001))\n    print(f\"unit ({unit}): models above the ground truth with p < 0.001: {list(u.model[above])}; closer than humans with p < 0.001: {list(u.model[closer])}\")\nprint(\"\\nPer-object deposited PSE minus ground truth:\")\nprint(qpl.merge(gt[[\"label\", \"critical_angle\"]], on=\"label\").assign(d=lambda d: d.thre - d.critical_angle)\n      .pivot_table(index=\"label\", columns=\"model\", values=\"d\").round(2).to_string())\nrng_seed = []\nfor i in range(5):\n    r = per_res[i].merge(gt[[\"label\", \"critical_angle\"]], on=\"label\")\n    rng_seed.append((r.pse - r.critical_angle).replace([np.inf, -np.inf], np.nan).groupby(r.model).mean())\nprint(\"\\nUnit (b) mean difference per model under the five seeds:\")\nprint(pd.concat(rng_seed, axis=1).round(2).to_string())\n\n# %% [markdown]\n# **Result: not reproduced.** Unit (a): no model's PSEs are higher than the ground truth with\n# p < 0.001 (mean differences -0.04 to 2.1 degrees, p 0.31 to 0.99), and no model is closer than\n# humans with p < 0.001. Unit (b): see the printed rows; at most some models are above with\n# p < 0.001, and Height's mean difference is negative.\n\n# %% [markdown]\n# ## fig3b-exp1a-linear-trend and fig3b-exp1b-linear-trend\n#\n# > In Experiment 1A, PSEs decrease linearly across the four objects in the order of their critical\n# > angles, for adults (b = -31.40, partial eta squared 0.83) and children (b = -17.19, partial eta\n# > squared 0.22).\n#\n# > In Experiment 1B (hollow objects, same base and T/B ratio), PSEs also decrease linearly across\n# > the three objects, for adults (b = -31.01, partial eta squared 0.81) and children (b = -19.99,\n# > partial eta squared 0.29).\n#\n# The two object-order readings coincide: the dataset's order one, two, three (, four) is the order\n# from largest to smallest critical angle (data check). Contrast scale: orthonormal (R's\n# `contr.poly`) or integer steps; model: OLS or with participant as a factor.\n\n# %% tags=claim:fig3b-exp1a-linear-trend,claim:fig3b-exp1b-linear-trend\nORDERS = {\"exp1a\": [\"one\", \"two\", \"three\", \"four\"], \"exp1b\": [\"one\", \"two\", \"three\"]}\nEXPECT = {(\"exp1a\", \"adults\"): (-31.40, 3.14), (\"exp1a\", \"children\"): (-17.19, 1.72),\n          (\"exp1b\", \"adults\"): (-31.01, 3.10), (\"exp1b\", \"children\"): (-19.99, 2.00)}\nrows = []\nfor e, order in ORDERS.items():\n    for age in [\"adults\", \"children\"]:\n        s = pse[(pse.exp == e) & (pse.age == age)]\n        for name, col in READ.items():\n            for scale in [\"orthonormal\", \"integer\"]:\n                for model in [\"ols\", \"rm\"]:\n                    r = st.linear_trend(s, col, order, scale, model)\n                    v, tol = EXPECT[(e, age)]\n                    rows.append(dict(exp=e, age=age, reading=name, scale=scale, model=model, b=r[\"b\"], p=r[\"p\"],\n                                     np2=r[\"np2\"], df=r[\"df_resid\"], expected=v, within=abs(r[\"b\"] - v) <= tol))\ntrend = pd.DataFrame(rows)\nprint(trend.round(4).to_string(index=False))\nfor e in ORDERS:\n    w = trend[trend.exp == e].groupby([\"reading\", \"scale\", \"model\"]).within.all()\n    print(f\"{e}: combinations with both coefficients within tolerance: {list(w[w].index)}\")\n    print(f\"{e}: all trends negative with p < 0.001: {bool(((trend[trend.exp == e].b < 0) & (trend[trend.exp == e].p < 0.001)).all())}\")\nbase = trend[(trend.scale == \"orthonormal\") & (trend.model == \"ols\") & (trend.reading == \"logit point\")]\nprint(\"\\nPaper b / orthonormal b (logit point):\", dict(zip(base.exp + \" \" + base.age, (base.expected / base.b).round(4))))\nprint(\"sqrt(5)/2 = %.4f, sqrt(2) = %.4f\" % (np.sqrt(5) / 2, np.sqrt(2)))\nfor e in ORDERS:\n    for i in range(5):\n        pass\nseed_rows = []\nfor e, order in ORDERS.items():\n    for age in [\"adults\", \"children\"]:\n        s = pse[(pse.exp == e) & (pse.age == age)]\n        for k in [\"logit\", \"probit\"]:\n            bs = [st.linear_trend(s, f\"pse_{k}_boot_s{i}\", order, \"orthonormal\", \"ols\")[\"b\"] for i in range(5)]\n            seed_rows.append(dict(exp=e, age=age, reading=f\"{k} boot mean\", b_min=min(bs), b_max=max(bs)))\nprint(\"\\nOrthonormal OLS b of the bootstrap readings over the five seeds:\")\nprint(pd.DataFrame(seed_rows).round(2).to_string(index=False))\n\n# %% [markdown]\n# **Result: partially reproduced (both).** Every linear trend is negative with p < 0.001 in both age\n# groups and both experiments. The coefficients do not reach the paper's under any combination:\n# 1A adults -28.1 against -31.40 (tolerance 3.14) and children -15.4 against -17.19 (1.72) on the\n# orthonormal scale, just outside; 1B adults -22.0 against -31.01 and children -14.1 against\n# -19.99. The paper's coefficients are the orthonormal ones times 1.118 in 1A and 1.41 in 1B for\n# both age groups (sqrt(5)/2 and sqrt(2)), so the trends agree up to the scale of the contrast,\n# which the paper does not give. The partial eta squared matches the paper's for adults in 1A\n# with participant as a factor (0.83) and for children in 1A and both groups in 1B with OLS\n# (0.22, 0.81, 0.29).\n\n# %% [markdown]\n# ## fig3b-exp2a-no-object-difference\n#\n# > In Experiment 2A (same centroid, different height and T/B ratio), neither adults (mean\n# > difference -0.9 degrees) nor children (0.2 degrees) differ in PSE between the two objects, and a\n# > mixed ANOVA shows no main effect of object or age group and no interaction.\n#\n# Mixed ANOVA (object within, age group between), contrasts per age group on the pooled error,\n# Bonferroni for two (claims, an assumption taken from 2B). Difference cone minus cylinder.\n\n# %% tags=claim:fig3b-exp2a-no-object-difference\ns2a = pse[pse.exp == \"exp2a\"]\nallp = []\nfor col in readings_with_seeds():\n    a = st.mixed_anova_2x(s2a, col)\n    c = st.within_contrast(s2a, col, \"cone\", \"cyl\")\n    ps = list(a.p_unc) + list(c.p_bonf)\n    allp.append(dict(reading=col, **{f\"F_{r.Source}\": r.F for r in a.itertuples()}, **{f\"p_{r.Source}\": r.p_unc for r in a.itertuples()},\n                     **{f\"diff_{r.group}\": r.mean_diff for r in c.itertuples()}, **{f\"pbonf_{r.group}\": r.p_bonf for r in c.itertuples()},\n                     min_p=min(ps)))\nfor name, col in READ.items():\n    print(\"==\", name)\n    print(st.mixed_anova_2x(s2a, col)[[\"Source\", \"DF1\", \"DF2\", \"F\", \"p_unc\", \"np2\"]].round(4).to_string(index=False))\n    print(st.within_contrast(s2a, col, \"cone\", \"cyl\").round(4).to_string(index=False))\nt2a = pd.DataFrame(allp)\nprint(\"\\nEvery reading and seed:\")\nprint(t2a.round(4).to_string(index=False))\nprint(\"Smallest p over all parts and readings: %.4f\" % t2a.min_p.min())\n\n# %% [markdown]\n# **Result: reproduced.** Under every reading the object effect (F about 0.8, p about 0.37), the\n# age effect (F about 3, p about 0.09), the interaction and both corrected contrasts have p >= 0.05;\n# adults' cone minus cylinder difference is -0.9 degrees and children's 0.2, as in the paper.\n\n# %% [markdown]\n# ## fig3b-exp2b-object-by-age\n#\n# > In Experiment 2B (same height, different centroid), a mixed ANOVA shows main effects of object\n# > and age group and an object by age group interaction; adults' PSEs differ between the objects\n# > (mean difference 3.80 degrees), children's do not (-1.13 degrees).\n#\n# The difference is the more stable object (`two`, 58.5 degrees) minus the less stable (`six`,\n# 50.1).\n\n# %% tags=claim:fig3b-exp2b-object-by-age\ns2b = pse[pse.exp == \"exp2b\"]\nrows = []\nfor col in readings_with_seeds():\n    a = st.mixed_anova_2x(s2b, col).set_index(\"Source\")\n    c = st.within_contrast(s2b, col, \"two\", \"six\").set_index(\"group\")\n    ok = (a.loc[\"obj\", \"p_unc\"] < 0.05 and a.loc[\"age\", \"p_unc\"] < 0.001 and a.loc[\"Interaction\", \"p_unc\"] < 0.001\n          and c.loc[\"adults\", \"p_bonf\"] < 0.001 and c.loc[\"children\", \"p_bonf\"] >= 0.05\n          and abs(c.loc[\"adults\", \"mean_diff\"] - 3.80) <= 2.18 and abs(c.loc[\"children\", \"mean_diff\"] + 1.13) <= 1.93)\n    rows.append(dict(reading=col, F_obj=a.loc[\"obj\", \"F\"], p_obj=a.loc[\"obj\", \"p_unc\"], F_age=a.loc[\"age\", \"F\"], p_age=a.loc[\"age\", \"p_unc\"],\n                     F_int=a.loc[\"Interaction\", \"F\"], p_int=a.loc[\"Interaction\", \"p_unc\"], np2_int=a.loc[\"Interaction\", \"np2\"],\n                     d_adults=c.loc[\"adults\", \"mean_diff\"], t_adults=c.loc[\"adults\", \"t\"], pb_adults=c.loc[\"adults\", \"p_bonf\"],\n                     d_children=c.loc[\"children\", \"mean_diff\"], t_children=c.loc[\"children\", \"t\"], pb_children=c.loc[\"children\", \"p_bonf\"],\n                     all_parts=ok))\nt2b = pd.DataFrame(rows)\nprint(t2b.round(4).to_string(index=False))\nprint(\"\\nlogit point, contrasts with CIs:\")\nprint(st.within_contrast(s2b, \"pse_logit\", \"two\", \"six\").round(3).to_string(index=False))\n\n# %% [markdown]\n# **Result: reproduced.** Under the point readings the object effect (p about 0.03), the age effect\n# and the interaction (p < 0.001) are significant, adults' more-stable minus less-stable difference\n# is about 3.8 degrees (p corrected < 0.001) and children's about -1.1 (p corrected about 0.35),\n# both within tolerance; see the table for each reading and seed.\n\n# %% [markdown]\n# ## sfig1-adults-more-accurate\n#\n# > In every experiment adults are more accurate than children at judging the falling direction.\n#\n# Accuracy: the share of trials whose response matches the ground-truth side (green when the tilt\n# exceeds the critical angle), trials exactly at the critical angle left out (claims). Readings:\n# (a) one-way ANOVA of per-participant accuracy on age group (eta squared), (b) mixed ANOVA of\n# per-participant, per-object accuracy (partial eta squared of age group).\n\n# %% tags=claim:sfig1-adults-more-accurate\nacc_t = trials.merge(gt[[\"exp\", \"obj\", \"critical_angle\"]], on=[\"exp\", \"obj\"])\nprint(\"Trials exactly at the critical angle (left out):\", int((acc_t.Angle == acc_t.critical_angle).sum()))\nacc_t = acc_t[acc_t.Angle != acc_t.critical_angle]\nacc_t[\"correct\"] = (acc_t.fall_judge == (acc_t.Angle > acc_t.critical_angle)).astype(int)\nrows = []\nEXP_ETA = {\"exp1a\": 0.37, \"exp1b\": 0.45, \"exp2a\": 0.27, \"exp2b\": 0.54}\nfor e in st.EXPS:\n    s = acc_t[acc_t.exp == e]\n    pp_ = s.groupby([\"age\", \"subject\"]).correct.mean().reset_index()\n    a = smf.ols(\"correct ~ C(age)\", pp_).fit()\n    an = sm.stats.anova_lm(a, typ=2)\n    eta = an.loc[\"C(age)\", \"sum_sq\"] / an.sum_sq.sum()\n    po = s.groupby([\"age\", \"subject\", \"obj\"]).correct.mean().reset_index()\n    ma = st.mixed_anova_2x(po, \"correct\").set_index(\"Source\")\n    rows.append(dict(exp=e, adults=pp_[pp_.age == \"adults\"].correct.mean(), children=pp_[pp_.age == \"children\"].correct.mean(),\n                     F_a=an.loc[\"C(age)\", \"F\"], p_a=an.loc[\"C(age)\", \"PR(>F)\"], eta2_a=eta,\n                     F_b=ma.loc[\"age\", \"F\"], p_b=ma.loc[\"age\", \"p_unc\"], np2_b=ma.loc[\"age\", \"np2\"], expected=EXP_ETA[e]))\nacc = pd.DataFrame(rows)\nprint(acc.round(5).to_string(index=False))\nfor rd, pc in [(\"a\", \"p_a\"), (\"b\", \"p_b\")]:\n    print(f\"reading ({rd}): experiments with adults more accurate at p < 0.001: {int(((acc.adults > acc.children) & (acc[pc] < 0.001)).sum())} of 4\")\nprint(\"effect sizes within 10%: (a)\", list(acc.exp[(acc.eta2_a - acc.expected).abs() <= 0.1 * acc.expected]),\n      \"(b)\", list(acc.exp[(acc.np2_b - acc.expected).abs() <= 0.1 * acc.expected]))\n\n# %% [markdown]\n# **Result: see the conclusion in the summary**; the printed table gives, per experiment, the two\n# groups' accuracies, the tests and the effect sizes.\n\n# %% [markdown]\n# ## si-exp1a-age-interaction\n#\n# > In Experiment 1A the effect of object on PSE interacts with age group; children have lower PSEs\n# > than adults for the object with the lowest aspect ratio (by 11.99 degrees) and for no other\n# > object.\n#\n# Aspect ratio readings (claims): (a) height over base width, lowest for object `one` (h 1, base\n# diameter 2; the `.Rmd` calls it AS = 0.5); (b) base width over height, lowest for object `four`.\n\n# %% tags=claim:si-exp1a-age-interaction\ns1a = pse[pse.exp == \"exp1a\"]\nrows = []\nfor col in readings_with_seeds():\n    a = st.mixed_anova_2x(s1a, col).set_index(\"Source\")\n    b = st.between_contrast(s1a, col).set_index(\"obj\")\n    rows.append(dict(reading=col, F_obj=a.loc[\"obj\", \"F\"], p_obj_GG=a.loc[\"obj\", \"p_GG_corr\"], np2_obj=a.loc[\"obj\", \"np2\"],\n                     p_int_GG=a.loc[\"Interaction\", \"p_GG_corr\"], np2_int=a.loc[\"Interaction\", \"np2\"],\n                     **{f\"diff_{o}\": b.loc[o, \"diff\"] for o in ORDERS[\"exp1a\"]}, **{f\"p_{o}\": b.loc[o, \"p\"] for o in ORDERS[\"exp1a\"]},\n                     **{f\"pbonf_{o}\": b.loc[o, \"p_bonf\"] for o in ORDERS[\"exp1a\"]}))\nt1a_ = pd.DataFrame(rows)\nprint(t1a_.round(4).to_string(index=False))\nprint(\"\\nlogit point, per-object children minus adults:\")\nprint(st.between_contrast(s1a, \"pse_logit\").round(4).to_string(index=False))\nfor rd, o in [(\"a\", \"one\"), (\"b\", \"four\")]:\n    others = [x for x in ORDERS[\"exp1a\"] if x != o]\n    for test in [\"p\", \"pbonf\"]:\n        ok = ((t1a_.p_int_GG < 0.001) & (t1a_.p_obj_GG < 0.05) & ((t1a_[f\"diff_{o}\"] + 11.99).abs() <= 1.20)\n              & (t1a_[f\"{test}_{o}\"] < 0.05) & (t1a_[[f\"{test}_{x}\" for x in others]] >= 0.05).all(axis=1))\n        print(f\"aspect-ratio reading ({rd}, object {o}), {test}: criterion met under {list(t1a_.reading[ok])}\")\n\n# %% [markdown]\n# **Result: see the summary.** The printed rows give the interaction, and for each object the\n# children minus adults difference with its uncorrected and Bonferroni p.\n\n# %% [markdown]\n# ## si-exp1b-no-age-effect\n#\n# > In Experiment 1B there is a main effect of object on PSE but no effect of age group and no\n# > object by age group interaction.\n\n# %% tags=claim:si-exp1b-no-age-effect\ns1b = pse[pse.exp == \"exp1b\"]\nrows = []\nfor col in readings_with_seeds():\n    a = st.mixed_anova_2x(s1b, col).set_index(\"Source\")\n    rows.append(dict(reading=col, F_obj=a.loc[\"obj\", \"F\"], p_obj_GG=a.loc[\"obj\", \"p_GG_corr\"], np2_obj=a.loc[\"obj\", \"np2\"],\n                     F_age=a.loc[\"age\", \"F\"], p_age=a.loc[\"age\", \"p_unc\"], np2_age=a.loc[\"age\", \"np2\"],\n                     F_int=a.loc[\"Interaction\", \"F\"], p_int_GG=a.loc[\"Interaction\", \"p_GG_corr\"], np2_int=a.loc[\"Interaction\", \"np2\"],\n                     eps=a.loc[\"obj\", \"eps\"]))\nt1b_ = pd.DataFrame(rows)\nprint(t1b_.round(4).to_string(index=False))\nprint(\"criterion (object p < 0.001, age and interaction p >= 0.05) met under:\",\n      list(t1b_.reading[(t1b_.p_obj_GG < 0.001) & (t1b_.p_age >= 0.05) & (t1b_.p_int_GG >= 0.05)]))\nprint(\"age or interaction p < 0.05 under:\", list(t1b_.reading[(t1b_.p_age < 0.05) | (t1b_.p_int_GG < 0.05)]))\n\n# %% [markdown]\n# **Result: see the summary.**\n\n# %% [markdown]\n# ## si-exp2b-children-lower-both\n#\n# > In Experiment 2B children's PSEs are lower than adults' for both objects (by 4.79 and 9.72\n# > degrees).\n#\n# -9.72 is matched to the object on which adults' PSE is higher, -4.79 to the other (claims).\n\n# %% tags=claim:si-exp2b-children-lower-both\nrows = []\nfor col in readings_with_seeds():\n    b = st.between_contrast(s2b, col).set_index(\"obj\")\n    adult_means = s2b[s2b.age == \"adults\"].groupby(\"obj\")[col].mean()\n    hi = adult_means.idxmax()\n    lo = adult_means.idxmin()\n    rows.append(dict(reading=col, adult_higher=hi, diff_higher=b.loc[hi, \"diff\"], t_higher=b.loc[hi, \"t\"], pb_higher=b.loc[hi, \"p_bonf\"],\n                     diff_lower=b.loc[lo, \"diff\"], t_lower=b.loc[lo, \"t\"], pb_lower=b.loc[lo, \"p_bonf\"],\n                     met=(b.loc[hi, \"diff\"] < 0 and b.loc[lo, \"diff\"] < 0 and b.loc[hi, \"p_bonf\"] < 0.05 and b.loc[lo, \"p_bonf\"] < 0.05\n                          and abs(b.loc[hi, \"diff\"] + 9.72) <= 0.97 and abs(b.loc[lo, \"diff\"] + 4.79) <= 0.48)))\nt2bb = pd.DataFrame(rows)\nprint(t2bb.round(4).to_string(index=False))\n\n# %% [markdown]\n# **Result: see the summary.**\n\n# %% [markdown]\n# ## Blocked: si-children-age-no-difference, si-adults-no-order-effect, exp2a-height-check\n#\n# The trial table and the PSE tables hold no age for any child, no order of Experiments 2A and 2B\n# for the adults, and no height-check trials (finding cell `finding-no-age-order-heightcheck`).\n# The three claims are blocked as `data_missing`.\n\n# %% [markdown]\n# ## fig3c-exp1a-model-trends and fig3c-exp1b-model-trends\n#\n# > In Experiment 1A the PSEs of the centroid, height, T/B ratio and ResNet-50 models decrease across\n# > objects (b = -24.21, -25.31, -4.22, -38.33), like humans, and the base model's do not (b = 0.19,\n# > p = 0.092).\n#\n# > In Experiment 1B the centroid, height and ResNet-50 models' PSEs decrease across objects like\n# > humans (b = -23.86, -25.72, -12.42), while the base and T/B ratio models show the opposite trend\n# > (b = 2.97, 2.18).\n#\n# Observations (claims): (a) the 1000 resample PSEs per object (retrained), (b) PSEs of 1000\n# bootstrap resamples of the aggregated predictions. The coefficient of the deposited per-object\n# PSEs (one value per object, no p-value) is shown beside them.\n\n# %% tags=claim:fig3c-exp1a-model-trends,claim:fig3c-exp1b-model-trends\nEXP_M = {\"exp1a\": {\"Centroid\": -24.21, \"Height\": -25.31, \"T/B ratio\": -4.22, \"ResNet50\": -38.33, \"Base\": 0.19},\n         \"exp1b\": {\"Centroid\": -23.86, \"Height\": -25.72, \"ResNet50\": -12.42, \"Base\": 2.97, \"T/B ratio\": 2.18}}\nrng_b = np.random.default_rng(st.seed(\"fig3c-exp1a-model-trends\"))\nboot_pse = st.bootstrap_aggregated_pse(preds[0], N_BOOT, rng_b)\nrows = []\nfor e, order in ORDERS.items():\n    obj_lab = st.OBJECTS[st.OBJECTS.exp == e].set_index(\"label\").obj\n    for model, v in EXP_M[e].items():\n        dep_ = qpl[(qpl.exp == e) & (qpl.model == model)].assign(y=lambda d: d.thre, subject=\"x\")\n        b_dep = st.linear_trend(dep_, \"y\", order, \"orthonormal\", \"ols\")[\"b\"]\n        for unit, tab in [(\"a\", per_res[0]), (\"b\", boot_pse)]:\n            t = tab[(tab.model == model) & tab.label.isin(obj_lab.index)].assign(obj=lambda d: d.label.map(obj_lab), subject=\"x\")\n            t = t[np.isfinite(t.pse)]\n            for scale in [\"orthonormal\", \"integer\"]:\n                r = st.linear_trend(t, \"pse\", order, scale, \"ols\")\n                rows.append(dict(exp=e, model=model, unit=unit, scale=scale, b=r[\"b\"], p=r[\"p\"], n=r[\"n\"],\n                                 b_deposited=st.linear_trend(dep_, \"y\", order, scale, \"ols\")[\"b\"], expected=v,\n                                 within=abs(r[\"b\"] - v) <= abs(0.1 * v)))\nmt = pd.DataFrame(rows)\nprint(mt.round(4).to_string(index=False))\nfor e in ORDERS:\n    for unit in [\"a\", \"b\"]:\n        u = mt[(mt.exp == e) & (mt.unit == unit) & (mt.scale == \"orthonormal\")].set_index(\"model\")\n        sig_ok = all(((u.loc[m, \"b\"] < 0) == (EXP_M[e][m] < 0)) and u.loc[m, \"p\"] < 0.001 for m in EXP_M[e] if not (e == \"exp1a\" and m == \"Base\"))\n        base_ok = (u.loc[\"Base\", \"p\"] >= 0.05) if e == \"exp1a\" else True\n        coef_ok = all(u.loc[m, \"within\"] for m in EXP_M[e] if not (e == \"exp1a\" and m == \"Base\"))\n        print(f\"{e} unit ({unit}) orthonormal: signs and p match: {sig_ok and base_ok} (base p >= 0.05: {base_ok}); coefficients within tolerance: {coef_ok}\")\nseed_b = []\nfor i in range(5):\n    for e, order in ORDERS.items():\n        obj_lab = st.OBJECTS[st.OBJECTS.exp == e].set_index(\"label\").obj\n        for model in EXP_M[e]:\n            t = per_res[i][(per_res[i].model == model) & per_res[i].label.isin(obj_lab.index)].assign(obj=lambda d: d.label.map(obj_lab), subject=\"x\")\n            r = st.linear_trend(t[np.isfinite(t.pse)], \"pse\", order, \"orthonormal\", \"ols\")\n            seed_b.append(dict(seed=i, exp=e, model=model, b=r[\"b\"], p=r[\"p\"]))\nsb = pd.DataFrame(seed_b)\nprint(\"\\nUnit (a), orthonormal: b and p over the five seeds\")\nprint(sb.groupby([\"exp\", \"model\"]).agg(b_min=(\"b\", \"min\"), b_max=(\"b\", \"max\"), p_max=(\"p\", \"max\")).round(4).to_string())\n\n# %% [markdown]\n# **Result: see the summary.**\n\n# %% [markdown]\n# ## fig3c-exp2a-models and fig3c-exp2b-models\n#\n# > In Experiment 2A the centroid model does not distinguish the two objects (difference -0.15\n# > degrees), while the base (-8.20), height (-12.63), T/B ratio (25.85) and ResNet-50 (8.40) models\n# > give different PSEs to the two objects.\n#\n# > In Experiment 2B the centroid (3.84 degrees), T/B ratio (2.75) and ResNet-50 (8.8) models give\n# > the more stable object a larger PSE, while the base (-1.18) and height (-1.40) models show the\n# > opposite pattern.\n#\n# 2A: difference in both orders (cone minus cylinder, and the reverse). Significance: (a) t-test\n# over the 1000 resample PSEs per object, (b) 95% bootstrap interval of the difference of the\n# aggregated PSEs. 2B: more stable (`two`) minus less stable (`six`).\n\n# %% tags=claim:fig3c-exp2a-models,claim:fig3c-exp2b-models\nEXP_2A = {\"Centroid\": -0.15, \"Base\": -8.20, \"Height\": -12.63, \"T/B ratio\": 25.85, \"ResNet50\": 8.40}\nTOL_2A = {\"Centroid\": 1.0, \"Base\": 0.82, \"Height\": 1.26, \"T/B ratio\": 2.59, \"ResNet50\": 0.84}\nEXP_2B = {\"Centroid\": 3.84, \"T/B ratio\": 2.75, \"ResNet50\": 8.8, \"Base\": -1.18, \"Height\": -1.40}\nTOL_2B = {\"Centroid\": 0.38, \"T/B ratio\": 0.28, \"ResNet50\": 0.88, \"Base\": 0.12, \"Height\": 0.14}\nrows = []\nfor model in st.MODELS:\n    d = qpl[qpl.model == model].set_index(\"label\").thre\n    ra = per_res[0][per_res[0].model == model].pivot_table(index=\"resample\", columns=\"label\", values=\"pse\")\n    bb = boot_pse[boot_pse.model == model].pivot_table(index=\"resample\", columns=\"label\", values=\"pse\")\n    for e, a_, b_ in [(\"exp2a\", \"exp2a_cone\", \"exp2a_cyl\"), (\"exp2b\", \"exp2b_two\", \"exp2b_six\")]:\n        ta = stats.ttest_ind(ra[a_].replace([np.inf, -np.inf], np.nan).dropna(), ra[b_].replace([np.inf, -np.inf], np.nan).dropna())\n        diff_b = (bb[a_] - bb[b_]).replace([np.inf, -np.inf], np.nan).dropna()\n        lo, hi = np.percentile(diff_b, [2.5, 97.5])\n        agg0 = mp[(\"geo\", 1.0, 0)] if model != \"ResNet50\" else mp[(\"resnet\", None, 0)]\n        agg0 = agg0[agg0.model == model].set_index(\"label\").pse\n        rows.append(dict(exp=e, model=model, deposited_diff=d[a_] - d[b_], retrained_diff=agg0[a_] - agg0[b_],\n                         resample_mean_diff=ra[a_].mean() - ra[b_].mean(), p_t=ta.pvalue, ci_low=lo, ci_high=hi,\n                         ci_excludes_0=bool(lo > 0 or hi < 0)))\nm2 = pd.DataFrame(rows)\nprint(m2.round(4).to_string(index=False))\na2 = m2[m2.exp == \"exp2a\"].set_index(\"model\")\nfor sign in [1, -1]:\n    within = {m: abs(sign * a2.loc[m, \"deposited_diff\"] - EXP_2A[m]) <= TOL_2A[m] for m in st.MODELS}\n    print(f\"2A, order {'cone - cylinder' if sign == 1 else 'cylinder - cone'}: deposited differences within tolerance: {within}\")\nb2 = m2[m2.exp == \"exp2b\"].set_index(\"model\")\nprint(\"2B: signs match:\", {m: bool(np.sign(b2.loc[m, \"deposited_diff\"]) == np.sign(EXP_2B[m])) for m in st.MODELS},\n      \"; within tolerance:\", {m: bool(abs(b2.loc[m, \"deposited_diff\"] - EXP_2B[m]) <= TOL_2B[m]) for m in st.MODELS})\nprint(\"2B with the retrained aggregated PSEs: signs\", {m: bool(np.sign(b2.loc[m, \"retrained_diff\"]) == np.sign(EXP_2B[m])) for m in st.MODELS},\n      \"; within tolerance:\", {m: bool(abs(b2.loc[m, \"retrained_diff\"] - EXP_2B[m]) <= TOL_2B[m]) for m in st.MODELS})\nprint(\"\\nResNet-50 without the fall column (variant): 2A cone - cylinder %.2f, 2B two - six %.2f\" % (\n    mp[(\"resnet_nofall\", None, 0)].set_index(\"label\").pse[\"exp2a_cone\"] - mp[(\"resnet_nofall\", None, 0)].set_index(\"label\").pse[\"exp2a_cyl\"],\n    mp[(\"resnet_nofall\", None, 0)].set_index(\"label\").pse[\"exp2b_two\"] - mp[(\"resnet_nofall\", None, 0)].set_index(\"label\").pse[\"exp2b_six\"]))\n\n# %% [markdown]\n# **Result: see the summary.**\n\n# %% [markdown]\n# ## geometric-regression\n#\n# > Human proportions of falling responses are well fit by the four geometric models together\n# > (adults R2 = 0.88, children 0.83); the centroid explains the most unique variance, the centroid\n# > and height are significant predictors in both age groups and base and T/B ratio are not.\n#\n# One row per object and tilt (image), the human proportion of \"green mat\" responses against each\n# model's share of resamples predicting the green mat (retrained, C = 1, first seed). Readings:\n# human proportion (a) pooled over the age group's trials, (b) the mean of participants'\n# proportions; rows (a) all images, (b) per experiment. Unique variance: the drop in R2 when the\n# predictor is left out.\n\n# %% tags=claim:geometric-regression\nprop = st.model_proportions(preds[0]).rename(columns={\"T/B ratio\": \"TB\"})\ntr_img = trials.assign(image_id=trials.label + \"_-\" + trials.Angle.astype(str))\nprint(\"Images in the model table:\", len(prop), \"; human images matched:\", tr_img.image_id.isin(prop.index).mean())\n\ndef human_prop(age, how):\n    s = tr_img[tr_img.age == age]\n    if how == \"pooled\":\n        return s.groupby(\"image_id\").fall_judge.mean()\n    return s.groupby([\"image_id\", \"subject\"]).fall_judge.mean().groupby(\"image_id\").mean()\n\nGEO = [\"Base\", \"Centroid\", \"Height\", \"TB\"]\nrows = []\nfor how in [\"pooled\", \"participant mean\"]:\n    for age in [\"adults\", \"children\"]:\n        d = prop.join(human_prop(age, how).rename(\"human\"), how=\"inner\")\n        d[\"exp\"] = d.index.str.extract(r\"^(exp\\w+?)_\", expand=False).values\n        for rows_r, sub in [(\"all\", d)] + [(f\"exp {e}\", d[d.exp == e]) for e in sorted(d.exp.unique())]:\n            mm = smf.ols(\"human ~ \" + \" + \".join(GEO), sub).fit()\n            uniq = {g: mm.rsquared - smf.ols(\"human ~ \" + \" + \".join(x for x in GEO if x != g), sub).fit().rsquared for g in GEO}\n            rows.append(dict(human=how, age=age, rows=rows_r, n=len(sub), R2=mm.rsquared,\n                             **{f\"b_{g}\": mm.params[g] for g in GEO}, **{f\"p_{g}\": mm.pvalues[g] for g in GEO},\n                             **{f\"u_{g}\": uniq[g] for g in GEO}, largest_unique=max(uniq, key=uniq.get)))\ngreg = pd.DataFrame(rows)\nprint(greg.round(4).to_string(index=False))\nprint(\"\\nAdults have\", len(human_prop(\"adults\", \"pooled\")), \"images: they saw 2A at 20 to 80 degrees only (data check).\")\n\n# %% [markdown]\n# **Result: see the summary.**\n\n# %% [markdown]\n# ## fig4ab-vpa-centroid-height\n#\n# > Variance partitioning of centroid and height shows that their shared variance is most of the\n# > explained variance (adults 93.60%, children 94.37%), and the centroid's unique variance exceeds\n# > height's in adults (by 3.5%, p < 0.001) but not in children (1.0%, p = 0.159).\n#\n# Rows and human proportions as in geometric-regression, reading (a) of both (all images, pooled\n# proportions), with reading (b) of the human proportion shown. Permutation readings (claims):\n# (a) permute the human proportions across rows 1000 times; (b) swap the two predictors' values\n# within rows at random, 1000 times. The difference is given as a share of the total variance and of\n# the explained variance.\n\n# %% tags=claim:fig4ab-vpa-centroid-height\ndef vpa2(y, c, h):\n    v = st.vpa(y, {\"c\": c, \"h\": h})\n    return v[\"full\"], v[\"shared\"], v[\"unique\"][\"c\"], v[\"unique\"][\"h\"]\n\nrows = []\nfor how in [\"pooled\", \"participant mean\"]:\n    for age in [\"adults\", \"children\"]:\n        d = prop.join(human_prop(age, how).rename(\"human\"), how=\"inner\")\n        y, c, h = d.human.values, d.Centroid.values, d.Height.values\n        full, sh, uc, uh = vpa2(y, c, h)\n        diff = uc - uh\n        out = dict(human=how, age=age, n=len(d), R2=full, shared_share=100 * sh / full, uc=uc, uh=uh,\n                   diff_total=100 * diff, diff_explained=100 * diff / full)\n        for k, off in enumerate(SEED_OFFSETS):\n            rng = np.random.default_rng(st.seed(\"fig4ab-vpa-centroid-height\", off))\n            null_a, null_b = [], []\n            for _ in range(1000):\n                _, _, a1, a2 = vpa2(rng.permutation(y), c, h)\n                null_a.append(a1 - a2)\n                sw = rng.random(len(y)) < 0.5\n                _, _, b1, b2 = vpa2(y, np.where(sw, h, c), np.where(sw, c, h))\n                null_b.append(b1 - b2)\n            out[f\"p_a_s{k}\"] = (np.sum(np.abs(null_a) >= abs(diff)) + 1) / 1001\n            out[f\"p_b_s{k}\"] = (np.sum(np.abs(null_b) >= abs(diff)) + 1) / 1001\n        rows.append(out)\nvp = pd.DataFrame(rows)\nprint(vp.round(4).to_string(index=False))\n\n# %% [markdown]\n# **Result: see the summary.**\n\n# %% [markdown]\n# ## resnet-regression-vpa\n#\n# > ResNet-50 fits human responses relatively well (adults R2 = 0.80, b = 0.79; children R2 = 0.69,\n# > b = 0.60); in a variance partitioning with the centroid and height models the shared variance is\n# > most of the explained variance (83.13% and 83.21%), and the unique variances of centroid, height\n# > and ResNet-50 do not differ.\n#\n# ResNet-50 as the paper's code computes it (with the `fall` column); the variant without the\n# column is shown after. Shared variance read as (a) everything shared by two or more predictors,\n# (b) the part shared by all three. Pairwise differences of unique variances, permutation reading\n# (a) of fig4ab (human proportions permuted), 1000 times.\n\n# %% tags=claim:resnet-regression-vpa\nprop_nf = st.model_proportions(res[(\"resnet_nofall\", None, 0)])\nrows = []\nfor variant, P in [(\"with fall column\", prop), (\"without (variant)\", prop.drop(columns=\"ResNet50\").join(prop_nf))]:\n    for how in [\"pooled\", \"participant mean\"]:\n        for age in [\"adults\", \"children\"]:\n            d = P.join(human_prop(age, how).rename(\"human\"), how=\"inner\")\n            mm = smf.ols(\"human ~ ResNet50\", d).fit()\n            v = st.vpa(d.human.values, {\"c\": d.Centroid.values, \"h\": d.Height.values, \"r\": d.ResNet50.values})\n            obs = {pair: v[\"unique\"][pair[0]] - v[\"unique\"][pair[1]] for pair in [(\"c\", \"h\"), (\"c\", \"r\"), (\"h\", \"r\")]}\n            rng = np.random.default_rng(st.seed(\"resnet-regression-vpa\"))\n            null = {pair: [] for pair in obs}\n            for _ in range(1000):\n                vv = st.vpa(rng.permutation(d.human.values), {\"c\": d.Centroid.values, \"h\": d.Height.values, \"r\": d.ResNet50.values})\n                for pair in obs:\n                    null[pair].append(vv[\"unique\"][pair[0]] - vv[\"unique\"][pair[1]])\n            pvals = {f\"p_{a}{b}\": (np.sum(np.abs(null[(a, b)]) >= abs(obs[(a, b)])) + 1) / 1001 for a, b in obs}\n            rows.append(dict(variant=variant, human=how, age=age, R2=mm.rsquared, b=mm.params[\"ResNet50\"], p=mm.pvalues[\"ResNet50\"],\n                             shared_2plus=100 * v[\"shared\"] / v[\"full\"], shared_all3=100 * v[\"shared_all\"] / v[\"full\"],\n                             u_c=v[\"unique\"][\"c\"], u_h=v[\"unique\"][\"h\"], u_r=v[\"unique\"][\"r\"], **pvals))\nrv = pd.DataFrame(rows)\nprint(rv.round(4).to_string(index=False))\n\n# %% [markdown]\n# **Result: see the summary.**\n\n# %% [markdown]\n# ## fig5-resnet-geometry-correlation\n#\n# > The first 15 principal components of ResNet-50's features (90% of variance) are correlated with\n# > every geometric feature (weighted correlations different from zero), and most with the centroid;\n# > the model types differ (F(3, 3996) = 364.80).\n#\n# The dataset holds the 15 components (pca90_geo_feature.csv), not the 2048 features, so the\n# number of components needed for 90% of the variance cannot be computed here. Each component's\n# weight is its share of the 15 components' variance (reading (a); the raw explained-variance\n# ratios would differ only by a common factor, which the t-tests and the ANOVA do not see). Per\n# bootstrap resample of the 138 images (1000), the correlation of each component with each\n# geometric feature (labels file: base_r, h_centroid, height, top_r), weighted and summed over\n# the components; absolute (a) or signed (b) correlations.\n\n# %% tags=claim:fig5-resnet-geometry-correlation\npcs = pca.set_index(\"image_id\").drop(columns=\"fall\")\nprint(\"Components in the file:\", pcs.shape[1], \"; images:\", pcs.shape[0])\nvar = pcs.var().values\nw = var / var.sum()\nprint(\"Component variances, share of the 15:\", np.round(w, 3))\nfeat = labels.set_index(\"image_id\").loc[pcs.index, list(st.GEO_FEATURE.values())]\nZ = pcs.values\nrows = []\nfor k, off in enumerate(SEED_OFFSETS):\n    rng = np.random.default_rng(st.seed(\"fig5-resnet-geometry-correlation\", off))\n    vals = {(\"abs\", m): [] for m in st.GEO_FEATURE} | {(\"signed\", m): [] for m in st.GEO_FEATURE}\n    for _ in range(1000):\n        idx = rng.integers(0, len(Z), len(Z))\n        z = Z[idx]\n        for m, f in st.GEO_FEATURE.items():\n            x = feat[f].values[idx]\n            if x.std() == 0:\n                continue\n            r = np.array([np.corrcoef(z[:, j], x)[0, 1] for j in range(z.shape[1])])\n            vals[(\"abs\", m)].append(np.sum(w * np.abs(r)))\n            vals[(\"signed\", m)].append(np.sum(w * r))\n    for kind in [\"abs\", \"signed\"]:\n        dd = pd.DataFrame({m: pd.Series(vals[(kind, m)]) for m in st.GEO_FEATURE})\n        long = dd.melt(var_name=\"model\", value_name=\"r\").dropna()\n        an = sm.stats.anova_lm(smf.ols(\"r ~ C(model)\", long).fit(), typ=2)\n        F = an.loc[\"C(model)\", \"F\"]\n        np2 = an.loc[\"C(model)\", \"sum_sq\"] / (an.loc[\"C(model)\", \"sum_sq\"] + an.loc[\"Residual\", \"sum_sq\"])\n        tk = pairwise_tukeyhsd(long.r, long.model)\n        tkd = pd.DataFrame(tk.summary().data[1:], columns=tk.summary().data[0])\n        cen = tkd[(tkd.group1 == \"Centroid\") | (tkd.group2 == \"Centroid\")]\n        bonf = {o: min(1.0, 3 * stats.ttest_ind(dd[\"Centroid\"], dd[o]).pvalue) for o in [\"Base\", \"Height\", \"T/B ratio\"]}\n        rows.append(dict(seed=k, kind=kind, **{f\"mean_{m}\": dd[m].mean() for m in st.GEO_FEATURE},\n                         **{f\"p0_{m}\": stats.ttest_1samp(dd[m], 0).pvalue for m in st.GEO_FEATURE},\n                         F=F, df2=an.loc[\"Residual\", \"df\"], np2=np2, largest=dd.mean().idxmax(),\n                         tukey_centroid_max_p=cen[\"p-adj\"].astype(float).max(), bonf_centroid_max_p=max(bonf.values())))\nf5 = pd.DataFrame(rows)\nprint(f5.round(4).to_string(index=False))\n\n# %% [markdown]\n# **Result: see the summary.**\n\n# %% [markdown]\n# ## si-rt-no-simulation-effect\n#\n# > Reaction times do not differ between judging a fall to the ground and onto the table (2.24\n# > against 2.29 s), with tilt angle as covariate, contrary to a simulation account; on correct\n# > trials alone ground responses are faster (2.14 against 2.34 s).\n#\n# RTs above 10 s, then those beyond 2.5 SD of the participant's mean, are trimmed per participant\n# (SI). ANCOVA: response type and age group as factors, tilt angle as covariate (sum-to-zero\n# coding, type III). Units: (a) participant x object x tilt x response mean RTs, (b) participant x\n# tilt x response mean RTs; the single-trial model is shown for its df. All four experiments (the\n# dataset gives RTs for all). A correct trial matches the ground-truth side; trials at the critical\n# angle are not correct or incorrect and are left out of the correct-trial analyses.\n\n# %% tags=claim:si-rt-no-simulation-effect\nrt = trials.merge(gt[[\"exp\", \"obj\", \"critical_angle\"]], on=[\"exp\", \"obj\"])\nn0 = len(rt)\nrt = rt[rt.rt <= 10]\nn1 = len(rt)\nz = rt.groupby(\"subject\").rt.transform(lambda s: (s - s.mean()) / s.std())\nrt = rt[z.abs() <= 2.5].copy()\nprint(f\"Trials {n0}; above 10 s removed {n0 - n1}; beyond 2.5 SD removed {n1 - len(rt)}; kept {len(rt)}\")\nrt[\"resp\"] = np.where(rt.fall_judge == 1, \"ground\", \"table\")\nrt[\"correct\"] = np.where(rt.Angle == rt.critical_angle, np.nan, (rt.fall_judge == (rt.Angle > rt.critical_angle)).astype(float))\nprint(\"Correct-trial share (paper: 15% of trials lost): %.3f, lost %.3f\" % (rt.correct.mean(), 1 - rt.correct.mean()))\nUNITS = {\"a\": [\"subject\", \"age\", \"exp\", \"obj\", \"Angle\", \"resp\"], \"b\": [\"subject\", \"age\", \"Angle\", \"resp\"], \"trial\": None}\n\ndef ancova(d, factor):\n    m = smf.ols(f\"rt ~ C({factor}, Sum) + C(age, Sum) + Angle\", d).fit()\n    a = sm.stats.anova_lm(m, typ=3)\n    return a.loc[f\"C({factor}, Sum)\", \"F\"], a.loc[f\"C({factor}, Sum)\", \"PR(>F)\"], m.df_resid\n\nrows = []\nfor unit, by in UNITS.items():\n    for sub in [\"all\", \"correct\"]:\n        s = rt if sub == \"all\" else rt[rt.correct == 1]\n        d = s if by is None else s.groupby(by).rt.mean().reset_index()\n        F, p, dfr = ancova(d, \"resp\")\n        means = d.groupby(\"resp\").rt.mean()\n        rows.append(dict(unit=unit, trials=sub, df_resid=dfr, F=F, p=p, ground=means[\"ground\"], table=means[\"table\"]))\nrtt = pd.DataFrame(rows)\nprint(rtt.round(4).to_string(index=False))\nprint(\"paper: all trials F(1, 2677) = 1.47, p = .224, 2.24 against 2.29 s; correct F(1, 2071) = 15.19, p < .001, 2.14 against 2.34 s\")\n\n# %% [markdown]\n# **Result: see the summary.**\n\n# %% [markdown]\n# ## si-rt-proportion-of-falling\n#\n# > RTs do not differ between tilts with a low (below 50%) and a high (above 50%) proportion of\n# > falling responses, while on correct trials alone low-proportion RTs are longer (2.30 against\n# > 2.11 s); RT rises with the proportion of falling in the low range (b = .51) but not in the high\n# > range (b = -.12).\n#\n# Proportion of falling: share of \"green mat\" responses per object and tilt, (a) per participant or\n# (b) per age group; cells at exactly 50% left out. ANCOVA as above (unit (b) of the previous claim,\n# whose df come closest to the paper's, and unit (a)); mixed models RT ~ proportion + age group +\n# angle with a random intercept per participant, on the unit's mean RTs.\n\n# %% tags=claim:si-rt-proportion-of-falling\nrows = []\nfor prop_read in [\"participant\", \"age group\"]:\n    key = [\"subject\", \"exp\", \"obj\", \"Angle\"] if prop_read == \"participant\" else [\"age\", \"exp\", \"obj\", \"Angle\"]\n    pr = trials.groupby(key).fall_judge.mean().rename(\"pfall\").reset_index()\n    d0 = rt.merge(pr, on=key)\n    d0 = d0[d0.pfall != 0.5].copy()\n    d0[\"level\"] = np.where(d0.pfall < 0.5, \"low\", \"high\")\n    for unit, by in [(\"a\", [\"subject\", \"age\", \"exp\", \"obj\", \"Angle\", \"level\"]), (\"b\", [\"subject\", \"age\", \"Angle\", \"level\"])]:\n        for sub in [\"all\", \"correct\"]:\n            s = d0 if sub == \"all\" else d0[d0.correct == 1]\n            d = s.groupby(by).agg(rt=(\"rt\", \"mean\"), pfall=(\"pfall\", \"mean\")).reset_index()\n            F, p, dfr = ancova(d, \"level\")\n            means = d.groupby(\"level\").rt.mean()\n            row = dict(proportion=prop_read, unit=unit, trials=sub, df_resid=dfr, F=F, p=p, low=means[\"low\"], high=means[\"high\"])\n            if sub == \"all\":\n                for lvl in [\"low\", \"high\"]:\n                    dl = d[d.level == lvl]\n                    mm = smf.mixedlm(\"rt ~ pfall + C(age) + Angle\", dl, groups=dl[\"subject\"]).fit(reml=True)\n                    row[f\"b_{lvl}\"] = mm.params[\"pfall\"]\n                    row[f\"p_{lvl}\"] = mm.pvalues[\"pfall\"]\n            rows.append(row)\nrp = pd.DataFrame(rows)\nprint(rp.round(4).to_string(index=False))\nprint(\"paper: all F(1, 2237) = .27, p = .602; correct F(1, 2303) = 14.98, p < .001, low 2.30 against high 2.11 s;\"\n      \" low-range b = .51, p = .014; high-range b = -.12, p = .545\")\n\n# %% [markdown]\n# **Result: see the summary.**\n\n# %% [markdown]\n# ## Summary\n\n# %%\nprint(f\"notebook ran in {(time.time() - started) / 60:.1f} min\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/w/nb_src.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/liu-2024-object && python3 - <<'EOF'
s=open('stability.py').read()
add='''

def bootstrap_aggregated_pse(preds, n_boot, rng, link="logit"):
    """PSEs of bootstrap resamples of the aggregated predictions (claims fig3c-*, reading (b)):
    per model and object, n_boot draws with replacement of the training resamples, the share of
    green predictions per tilt over the drawn resamples, and its PSE."""
    out = []
    for (model, obj), g in preds.groupby(["model", "label"]):
        w = g.pivot_table(index="resample", columns="angle", values="pred")
        P = w.values
        idx = rng.integers(0, len(P), size=(n_boot, len(P)))
        k = P[idx].sum(axis=1)
        pse = fit_psychometric(w.columns.values.astype(float), k, float(len(P)), link)[2]
        out.append(pd.DataFrame({"model": model, "label": obj, "resample": np.arange(n_boot), "pse": pse}))
    return pd.concat(out, ignore_index=True)
'''
s=s.replace('\n\ndef model_proportions(preds):', add+'\n\ndef model_proportions(preds):')
open('stability.py','w').write(s)
EOF
cd $TMPDIR/w && python3 - <<'EOF'
s=open('nb_src.py').read()
old_start=s.index('def _resnet_check():')
old_end=s.index('qp_r = qp[')
new='''def _resnet_pse(with_fall):
    return st.model_pse(st.retrain_resnet(pca, labels, 100, st.seed("fig2-models-closer-and-above"), with_fall))[0]

'''
s=s[:old_start]+new+s[old_end:]
s=s.replace('a1, a0 = _resnet_check()','a1, a0 = _resnet_pse(True), _resnet_pse(False)')
open('nb_src.py','w').write(s)
EOF
grep -n "_resnet" $TMPDIR/w/nb_src.py
```

```
251:def _resnet_pse(with_fall):
252:    return st.model_pse(st.retrain_resnet(pca, labels, 100, st.seed("fig2-models-closer-and-above"), with_fall))[0]
256:a1, a0 = _resnet_pse(True), _resnet_pse(False)
378:        ("resnet_nofall", None, 0): delayed(st.retrain_resnet)(pca, labels, N_RESAMPLES, s0, False)}
381:    jobs[("resnet", None, i)] = delayed(st.retrain_resnet)(pca, labels, N_RESAMPLES, s0 + o, True)
Shell cwd was reset to
```

**Agent**

Now a fast dev run with reduced resample counts to debug the notebook.

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -e 's/^N_BOOT = 1000 /N_BOOT = 40 /' -e 's/^N_RESAMPLES = 1000 /N_RESAMPLES = 30 /' -e 's/for _ in range(1000):/for _ in range(50):/' nb_src.py > dev_src.py && grep -n "^N_" dev_src.py && .venv/bin/python build_nb.py dev_src.py dev.ipynb && cp entries/liu-2024-object/stability.py . && date -u && time .venv/bin/jupyter nbconvert --to notebook --execute dev.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=1800 2>&1 | tail -30
```

```
86:N_BOOT = 40        # bootstrap resamples of a PSE (paper, Analytical approach, paragraph 3)
87:N_RESAMPLES = 30   # resamples of the SVM training data (paper, Training SVM classification)
82 cells
Mon Dec 21 02:47:41 UTC 2026
for unit, by in UNITS.items():
    for sub in ["all", "correct"]:
        s = rt if sub == "all" else rt[rt.correct == 1]
        d = s if by is None else s.groupby(by).rt.mean().reset_index()
        F, p, dfr = ancova(d, "resp")
        means = d.groupby("resp").rt.mean()
        rows.append(dict(unit=unit, trials=sub, df_resid=dfr, F=F, p=p, ground=means["ground"], table=means["table"]))
rtt = pd.DataFrame(rows)
print(rtt.round(4).to_string(index=False))
print("paper: all trials F(1, 2677) = 1.47, p = .224, 2.24 against 2.29 s; correct F(1, 2071) = 15.19, p < .001, 2.14 against 2.34 s")
------------------

----- stdout -----
Trials 22403; above 10 s removed 391; beyond 2.5 SD removed 729; kept 21283
------------------

[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -i 's/(paper: 15% of trials lost)/(paper: 15 percent of trials lost)/' nb_src.py && sed -e 's/^N_BOOT = 1000 /N_BOOT = 40 /' -e 's/^N_RESAMPLES = 1000 /N_RESAMPLES = 30 /' -e 's/for _ in range(1000):/for _ in range(50):/' nb_src.py > dev_src.py && .venv/bin/python build_nb.py dev_src.py dev.ipynb && .venv/bin/jupyter nbconvert --to notebook --execute dev.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=1800 2>&1 | tail -20
```

```
82 cells
[NbConvertApp] Converting notebook dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 154345 bytes to dev_out.ipynb
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > dump.py <<'EOF'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
sel=sys.argv[2] if len(sys.argv)>2 else ''
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    if sel and not any(sel in t for t in tags): continue
    print(f'### cell {i} {tags}')
    for o in c.outputs:
        if 'text' in o: print(o['text'][:int(sys.argv[3]) if len(sys.argv)>3 else 6000])
        elif o.get('output_type')=='error': print('ERR',o['ename'],o['evalue'])
EOF
.venv/bin/python dump.py dev_out.ipynb sanity 4000; .venv/bin/python dump.py dev_out.ipynb finding 3000
```

```
### cell 3 ['sanity']
Trials: 22403

Participants by experiment and age group (paper, Participants: final samples 19, 14, 20, 23 children; 20, 20, 18, 18 adults):
age    adults  children
exp                    
exp1a      20        19
exp1b      20        14
exp2a      18        20
exp2b      18        23

Trials per participant (paper, Task procedure: 1A 176, 1B 156, 2A 156, 2B 156):
                count    min    50%    max
exp   age                                 
exp1a adults     20.0  139.0  139.0  139.0
      children   19.0  139.0  139.0  139.0
exp1b adults     20.0  136.0  136.0  136.0
      children   14.0  135.0  135.0  135.0
exp2a adults     18.0  156.0  156.0  156.0
      children   20.0  156.0  156.0  204.0
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python dump.py dev_out.ipynb claim 5000
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cf21b884-deb1-4099-aa82-8f90771c48a0/tool-results/bkpiky0t3.txt

Preview (first 2KB):
### cell 23 ['claim:fig2-humans-underestimate']
         reading unit      age   n    mean       t  df   p
     logit point    a   adults 212 -4.1799 -9.2773 211 0.0
     logit point    b   adults  76 -4.4404 -8.8407  75 0.0
     logit point    a children 204 -7.3437 -7.5643 203 0.0
     logit point    b children  76 -8.1964 -7.5379  75 0.0
    probit point    a   adults 212 -4.1838 -9.2044 211 0.0
    probit point    b   adults  76 -4.4352 -8.7406  75 0.0
    probit point    a children 204 -7.3278 -7.5028 203 0.0
    probit point    b children  76 -8.1793 -7.4918  75 0.0
 logit boot mean    a   adults 212 -4.2010 -9.3680 211 0.0
 logit boot mean    b   adults  76 -4.4448 -8.9176  75 0.0
 logit boot mean    a children 204 -7.4638 -7.9214 203 0.0
 logit boot mean    b children  76 -8.3098 -7.8043  75 0.0
probit boot mean    a   adults 212 -4.2208 -9.3789 211 0.0
probit boot mean    b   adults  76 -4.4649 -8.7793  75 0.0
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cf21b884-deb1-4099-aa82-8f90771c48a0/tool-results/bkpiky0t3.txt | cut -c1-250
```

```
<persisted-output>
Output too large (33.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cf21b884-deb1-4099-aa82-8f90771c48a0/tool-results/b05xluaki.txt

Preview (first 2KB):
     Base    a  11  2.019430e+00  0.43541 0.67251 1.128523e+01      0.43776      0.80699      0.10882      1.75611        0.86755       -0.17065
     Base    b 330  1.818280e+00  2.24398 0.02550 1.177131e+01      0.00001      4.54856      0.00000      9.67455        0.95856       -0.05200
 Centroid    a  11  6.037300e-01  0.42450 0.68019 3.382300e+00      0.00013     -5.20091      0.02666     -2.50436        0.00000       -7.03991
 Centroid    b 330  8.638900e-01  2.54477 0.01139 4.654150e+00      0.00000     -8.71236      0.00218     -3.08479        0.00000       -9.47068
   Height    a  11 -3.573000e-02 -0.01905 0.98518 4.946150e+00      0.00397     -3.46350      0.38498     -0.90073        0.00002       -5.44462
   Height    b 330  2.125700e-01  0.52676 0.59872 5.959360e+00      0.00000     -5.93663      0.94257      0.07208        0.00000       -7.72217
T/B ratio    a  11  5.141200e-01  0.10152 0.92114 1.253980e+01      0.26811      1.17028      0.06316      2.08366        0.82723        0.22348
T/B ratio    b 330  1.251716e+14  1.00000 0.31805 1.251716e+14      0.31805      1.00000      0.31805      1.00000        0.31805        1.00000
 ResNet50    a  11  2.109450e+00  1.06017 0.31400 4.099130e+00      0.01777     -2.76994      0.30117     -1.08543        0.00074       -4.28492
 ResNet50    b 330  6.243648e+14  2.48002 0.01364 6.243648e+14      0.01364      2.48002      0.01364      2.48002        0.01364        2.48002
unit (a): models above the ground truth with p < 0.001: []; closer than humans with p < 0.001: ['Centroid']
unit (b): models above the ground truth with p < 0.001: []; closer than humans with p < 0.001: ['Centroid', 'Height']

Per-object deposited PSE minus ground truth:
model        Base  Centroid  Height  ResNet5
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/liu-2024-object && python3 - <<'EOF'
s=open('stability.py').read()
s=s.replace('''def model_pse(preds, link="logit"):''','''def in_range(pse, x):
    """NaN for a PSE that is not finite or lies beyond the tested tilt range widened by its own
    width on each side: a resample whose predictions are all of one kind has no PSE (assumption,
    as for the human bootstrap in human_pse)."""
    x = np.asarray(x, float)
    lo, hi = x.min() - (x.max() - x.min()), x.max() + (x.max() - x.min())
    pse = np.asarray(pse, float)
    return np.where(np.isfinite(pse) & (pse > lo) & (pse < hi), pse, np.nan)


def model_pse(preds, link="logit"):''')
s=s.replace('''        p = fit_psychometric(w.columns.values.astype(float), w.values, 1.0, link)[2]
        per.append''','''        p = in_range(fit_psychometric(w.columns.values.astype(float), w.values, 1.0, link)[2], w.columns.values)
        per.append''')
s=s.replace('''        pse = fit_psychometric(w.columns.values.astype(float), k, float(len(P)), link)[2]
        out.append''','''        pse = in_range(fit_psychometric(w.columns.values.astype(float), k, float(len(P)), link)[2], w.columns.values)
        out.append''')
open('stability.py','w').write(s)
EOF
grep -n "in_range" stability.py; cd $TMPDIR/w && python3 - <<'EOF'
import re
s=open('nb_src.py').read()
s=s.replace('pd.set_option("display.max_rows", 200)','pd.set_option("display.max_rows", 200)\npd.set_option("display.float_format", lambda v: f"{v:.4g}")')
s=re.sub(r'\.round\([4-6]\)\.to_string', '.to_string', s)
s=s.replace('''print("mean |difference| from the deposited PSEs: with 'fall' %.2f, without %.2f degrees"
      % ((cmp_.with_fall_column - cmp_.thre).abs().mean(), (cmp_.without - cmp_.thre).abs().mean()))''','''print("median |difference| from the deposited PSEs: with 'fall' %.2f, without %.2f degrees"
      % ((cmp_.with_fall_column - cmp_.thre).abs().median(), (cmp_.without - cmp_.thre).abs().median()))''')
s=s.replace('''print("ResNet-50, mean |retrained - deposited|: with fall column %.2f, without %.2f"
      % ((rcmp.with_fall - rcmp.thre).abs().mean(), (rcmp.without_fall - rcmp.thre).abs().mean()))''','''print("ResNet-50, median |retrained - deposited|: with fall column %.2f, without %.2f"
      % ((rcmp.with_fall - rcmp.thre).abs().median(), (rcmp.without_fall - rcmp.thre).abs().median()))''')
open('nb_src.py','w').write(s)
EOF
grep -c "round(4)" $TMPDIR/w/nb_src.py
```

```
377:def in_range(pse, x):
398:        p = in_range(fit_psychometric(w.columns.values.astype(float), w.values, 1.0, link)[2], w.columns.values)
413:        pse = in_range(fit_psychometric(w.columns.values.astype(float), k, float(len(P)), link)[2], w.columns.values)
1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 tools/entry.py --help 2>&1 | head -30; grep -n "def cmd_run\|timeout\|nbconvert\|papermill" tools/entry.py | head -20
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
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/liu-2024-object && cat > requirements.in <<'EOF'
fsspec
aiohttp
joblib
numpy
pandas
pingouin
scikit-learn
scipy
statsmodels
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: liu-2024-object
type: reproduction
title: Object geometry and judgments of falling direction (Liu, Ayzenberg and Lourenco 2024)
description: Tests the findings of Liu, Ayzenberg and Lourenco (2024) on OSF project q4yce, which holds
  the trial-level responses and reaction times of the adults and children of Experiments 1A, 1B, 2A and
  2B, their fitted PSEs, the models' PSEs, the geometric feature table and the ResNet-50 principal
  components. It compares the human PSEs with the ground-truth critical angles and across objects
  and age groups, retrains the paper's SVM models, and repeats the regressions, variance
  partitioning and reaction-time analyses.
license: Apache-2.0
notebooks:
- path: reproduce_liu_2024.ipynb
  title: Reproducing Liu, Ayzenberg and Lourenco (2024) from OSF:q4yce
  runtime_minutes: 15
helpers:
- stability.py
related:
- id: osf:q4yce/2026-02-15T05:11:40.599639
  relation: uses_data
- id: doi:10.1038/s41598-024-51677-5
  relation: reproduces
EOF
cd $TMPDIR/w && .venv/bin/python build_nb.py nb_src.py entries/liu-2024-object/reproduce_liu_2024.ipynb && cd  && python3 tools/entry.py lock entries/liu-2024-object 2>&1 | tail -5 && python3 tools/entry.py check entries/liu-2024-object 2>&1 | tail -15
```

```
82 cells
wrote liu-2024-object/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
date -u; time python3 tools/entry.py run entries/liu-2024-object 2>&1 | tail -15; date -u
```

```
Mon Dec 21 02:50:58 UTC 2026
Installed kernelspec registry-liu-2024-object in executed/liu-2024-object/.venv/share/jupyter/kernels/registry-liu-2024-object
pass  reproduce_liu_2024.ipynb  (630 s)

real	10m34.951s
user	24m41.371s
sys	0m7.797s
Mon Dec 21 03:01:33 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && ls executed/liu-2024-object/; .venv/bin/python dump.py executed/liu-2024-object/reproduce_liu_2024.ipynb sanity 3000 | sed -n '/cell 9/,$p' | cut -c1-200
```

```
reproduce_liu_2024.ipynb
result.json
### cell 9 ['sanity']
Spearman r of participant-object PSE with the object's critical angle: 0.647; with object labels shuffled within participant, 200 times: -0.123 to 0.165
Proportion 'green' at the lowest and highest tilt of each experiment:
       first  last
exp               
exp1a  0.022  0.98
exp1b  0.162 0.952
exp2a      0     1
exp2b  0.049 0.976

### cell 21 ['sanity']
PSEs computed in 101 s for 416 participant-object pairs
       pse_logit  pse_probit  pse_logit_boot_s0  pse_probit_boot_s0
count        416         416                416                 416
mean        44.5        44.5              44.51                44.5
std        13.19       13.21              13.06               13.07
min        -6.15       -8.31               7.15                5.21
25%        35.25       35.38              35.28               35.17
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python dump.py executed/liu-2024-object/reproduce_liu_2024.ipynb "claim:fig2-" 6000 | cut -c1-260
```

```
### cell 23 ['claim:fig2-humans-underestimate']
         reading unit      age   n   mean      t  df         p
     logit point    a   adults 212  -4.18 -9.277 211 2.133e-17
     logit point    b   adults  76  -4.44 -8.841  75 2.991e-13
     logit point    a children 204 -7.344 -7.564 203 1.328e-12
     logit point    b children  76 -8.196 -7.538  75 8.994e-11
    probit point    a   adults 212 -4.184 -9.204 211 3.465e-17
    probit point    b   adults  76 -4.435 -8.741  75 4.638e-13
    probit point    a children 204 -7.328 -7.503 203 1.919e-12
    probit point    b children  76 -8.179 -7.492  75   1.1e-10
 logit boot mean    a   adults 212 -4.177 -9.304 211 1.786e-17
 logit boot mean    b   adults  76 -4.439 -8.825  75 3.198e-13
 logit boot mean    a children 204 -7.327 -7.823 203 2.769e-13
 logit boot mean    b children  76 -8.189 -7.696  75 4.505e-11
probit boot mean    a   adults 212  -4.19 -9.299 211 1.843e-17
probit boot mean    b   adults  76  -4.44 -8.747  75 4.504e-13
probit boot mean    a children 204 -7.326 -7.787 203 3.465e-13
probit boot mean    b children  76 -8.188 -7.673  75 4.983e-11

Both groups negative with p < 0.001, by reading: {('logit boot mean', 'a'): True, ('logit boot mean', 'b'): True, ('logit point', 'a'): True, ('logit point', 'b'): True, ('probit boot mean', 'a'): True, ('probit boot mean', 'b'): True, ('probit point', 'a'): T
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python dump.py executed/liu-2024-object/reproduce_liu_2024.ipynb "claim:fig3b-exp1a" 9000 | grep -v "integer" | cut -c1-200 | head -80
```

```
### cell 35 ['claim:fig3b-exp1a-linear-trend', 'claim:fig3b-exp1b-linear-trend']
  exp      age          reading       scale model      b         p    np2  df  expected  within
exp1a   adults      logit point orthonormal   ols -28.09 1.296e-26 0.7701  78     -31.4   False
exp1a   adults      logit point orthonormal    rm -28.09 3.036e-24 0.8283  59     -31.4   False
exp1a   adults     probit point orthonormal   ols -28.02 1.658e-26 0.7686  78     -31.4   False
exp1a   adults     probit point orthonormal    rm -28.02 2.446e-24 0.8295  59     -31.4   False
exp1a   adults  logit boot mean orthonormal   ols -28.18 3.706e-26 0.7638  78     -31.4   False
exp1a   adults  logit boot mean orthonormal    rm -28.18  5.35e-24 0.8249  59     -31.4   False
exp1a   adults probit boot mean orthonormal   ols -28.16 2.848e-26 0.7654  78     -31.4   False
exp1a   adults probit boot mean orthonormal    rm -28.16  2.75e-24 0.8288  59     -31.4   False
exp1a children      logit point orthonormal   ols -15.37 2.428e-05 0.2153  74    -17.19   False
exp1a children      logit point orthonormal    rm -15.37 1.642e-10 0.5208  56    -17.19   False
exp1a children     probit point orthonormal   ols -15.16 2.908e-05 0.2116  74    -17.19   False
exp1a children     probit point orthonormal    rm -15.16 2.673e-10 0.5125  56    -17.19   False
exp1a children  logit boot mean orthonormal   ols -15.51 2.308e-05 0.2163  74    -17.19    True
exp1a children  logit boot mean orthonormal    rm -15.51 1.222e-10 0.5258  56    -17.19    True
exp1a children probit boot mean orthonormal   ols -15.35 2.714e-05  0.213  74    -17.19   False
exp1a children probit boot mean orthonormal    rm -15.35 1.632e-10 0.5209  56    -17.19   False
exp1b   adults      logit point orthonormal   ols -21.98  1.49e-22 0.8096  58    -31.01   False
exp1b   adults      logit point orthonormal    rm -21.98 1.905e-19 0.8785  39    -31.01   False
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python dump.py executed/liu-2024-object/reproduce_liu_2024.ipynb "claim:fig3b-exp2" 9000 | cut -c1-330
```

```
### cell 38 ['claim:fig3b-exp2a-no-object-difference']
== logit point
     Source  DF1  DF2      F   p_unc      np2
        age    1   36  3.084 0.08759   0.0789
        obj    1   36 0.7802  0.3829  0.02121
Interaction    1   36  0.354  0.5556 0.009738
   group  n  mean_diff       t  df      p  p_bonf  ci_low  ci_high        d
  adults 18     -0.872   -1.04  36 0.3055  0.6109  -2.573   0.8292   -0.245
children 20    -0.1841 -0.2313  36 0.8184       1  -1.798     1.43 -0.05172
== probit point
     Source  DF1  DF2      F   p_unc      np2
        age    1   36  3.206 0.08179  0.08177
        obj    1   36 0.3344  0.5667 0.009203
Interaction    1   36 0.3283  0.5702 0.009037
   group  n  mean_diff        t  df      p  p_bonf  ci_low  ci_high         d
  adults 18    -0.6888  -0.8137  36 0.4212  0.8424  -2.406    1.028   -0.1918
children 20   -0.02021 -0.02517  36 0.9801       1  -1.649    1.608 -0.005627
== logit boot mean
     Source  DF1  DF2      F  p_unc     np2
        age    1   36  3.102 0.0867 0.07933
[... 50 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/liu-2024-object/stability.py",
 "old_string": "def within_contrast(",
 "new_string": "def within_main_type3(df, dv, within=\"obj\", between=\"age\", subject=\"subject\"):\n    \"\"\"The within-subject main effect of a mixed design with unweighted (type III) means: the\n    groups' mean profiles are averaged with equal weight, as R's afex and SPSS do by default. With\n    unequal group sizes this differs from the weighted test of mixed_anova_2x (pingouin); the\n    between effect and the interaction are the same under both. Uses orthonormal contrasts of the\n    within factor per subject, a regression of each on the sum-coded group, and the univariate F\n    from the intercepts; the Greenhouse-Geisser epsilon is computed from the pooled error matrix\n    of the contrasts. Returns F, df1, df2, p, eps, p_GG and the partial eta squared.\"\"\"\n    w = df.pivot_table(index=[between, subject], columns=within, values=dv)\n    k = w.shape[1]\n    # orthonormal contrasts (rows) orthogonal to the constant\n    q, _ = np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, : k - 1]]))\n    C = q[:, 1:k].T\n    Y = w.values @ C.T\n    groups = w.index.get_level_values(0)\n    levels = sorted(set(groups))\n    X = np.column_stack([np.ones(len(Y))] + [np.where(groups == g, 1.0, 0.0) - np.where(groups == levels[-1], 1.0, 0.0)\n                                            for g in levels[:-1]])\n    XtXi = np.linalg.inv(X.T @ X)\n    B = XtXi @ X.T @ Y\n    E = (Y - X @ B).T @ (Y - X @ B)\n    ss_h = (B[0] ** 2 / XtXi[0, 0]).sum()\n    ss_e = np.trace(E)\n    df1, df2 = k - 1, (k - 1) * (len(Y) - len(levels))\n    F = (ss_h / df1) / (ss_e / df2)\n    eps = 1.0 if k == 2 else np.trace(E) ** 2 / ((k - 1) * np.trace(E @ E))\n    return dict(F=F, df1=df1, df2=df2, p=stats.f.sf(F, df1, df2), eps=eps,\n                p_GG=stats.f.sf(F, df1 * eps, df2 * eps), np2=ss_h / (ss_h + ss_e))\n\n\ndef within_contrast("
}
```

```
The file entries/liu-2024-object/stability.py has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)
```

**Agent calls Bash**

```bash
cp entries/liu-2024-object/stability.py $TMPDIR/w/ && cd $TMPDIR/w && PYTHONPATH=. .venv/bin/python - <<'EOF' 2>&1 | grep -v Warn
import pandas as pd, stability as st
p=pd.read_pickle('pse.pkl')
for e in st.EXPS:
    s=p[p.exp==e]
    print(e, {k:round(v,4) for k,v in st.within_main_type3(s,'pse_logit').items()})
    print(st.mixed_anova_2x(s,'pse_logit')[['Source','F','p_unc','np2','eps']].to_string())
EOF
```

```
exp1a {'F': np.float64(140.5999), 'df1': 3, 'df2': 111, 'p': np.float64(0.0), 'eps': np.float64(0.649), 'p_GG': np.float64(0.0), 'np2': np.float64(0.7917)}
        Source           F         p_unc       np2    eps
0          age    0.240976  6.264014e-01  0.006471    NaN
1          obj  142.803968  5.919943e-38  0.794220  0.649
2  Interaction   12.023025  7.107189e-07  0.245253  0.649
exp1b {'F': np.float64(72.6796), 'df1': 2, 'df2': 64, 'p': np.float64(0.0), 'eps': np.float64(0.6512), 'p_GG': np.float64(0.0), 'np2': np.float64(0.6943)}
        Source          F         p_unc       np2       eps
0          age   0.166106  6.863100e-01  0.005164       NaN
1          obj  80.875740  3.030957e-18  0.716502  0.651177
2  Interaction   3.468710  3.713188e-02  0.097796  0.651177
exp2a {'F': np.float64(0.8343), 'df1': 1, 'df2': 36, 'p': np.float64(0.3671), 'eps': 1.0, 'p_GG': np.float64(0.3671), 'np2': np.float64(0.0226)}
        Source         F     p_unc       np2  eps
0          age  3.083610  0.087590  0.078898  NaN
1          obj  0.780195  0.382942  0.021212  1.0
2  Interaction  0.354027  0.555564  0.009738  1.0
exp2b {'F': np.float64(4.581), 'df1': 1, 'df2': 39, 'p': np.float64(0.0386), 'eps': 1.0, 'p_GG': np.float64(0.0386), 'np2': np.float64(0.1051)}
        Source          F     p_unc       np2  eps
0          age  17.153087  0.000179  0.305470  NaN
1          obj   2.790172  0.102852  0.066766  1.0
2  Interaction  15.647990  0.000313  0.286342  1.0
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python dump.py executed/liu-2024-object/reproduce_liu_2024.ipynb "claim:s" 9000 | cut -c1-300
```

```
### cell 44 ['claim:sfig1-adults-more-accurate']
Trials exactly at the critical angle (left out): 134
  exp  adults  children   F_a       p_a  eta2_a   F_b       p_b  np2_b  expected
exp1a  0.9158    0.8342 21.42 4.421e-05  0.3667 21.45 4.373e-05  0.367      0.37
exp1b  0.8917    0.7723  24.7 2.166e-05  0.4357 23.65 2.958e-05  0.425      0.45
exp2a  0.8967    0.8217 13.41 0.0007979  0.2714 13.41 0.0007979 0.2714      0.27
exp2b  0.8761    0.7447  36.9 4.076e-07  0.4862  36.9 4.076e-07 0.4862      0.54
reading (a): experiments with adults more accurate at p < 0.001: 4 of 4
reading (b): experiments with adults more accurate at p < 0.001: 4 of 4
effect sizes within 10%: (a) ['exp1a', 'exp1b', 'exp2a', 'exp2b'] (b) ['exp1a', 'exp1b', 'exp2a', 'exp2b']

### cell 47 ['claim:si-exp1a-age-interaction']
           reading  F_obj  p_obj_GG  np2_obj  p_int_GG  np2_int  diff_one  diff_two  diff_three  diff_four    p_one  p_two  p_three  p_four  pbonf_one  pbonf_two  pbonf_three  pbonf_four
         pse_logit  142.8 1.673e-25   0.7942 3.677e-05   0.2453    -11.99    -2.536       3.538      4.942 0.007199 0.4481   0.3409  0.1374     0.0288          1            1      0.5496
        pse_probit  139.2 2.307e-25     0.79 3.171e-05   0.2471    -11.96    -2.512       3.701      5.147 0.007749 0.4496   0.3162  0.1224      0.031          1            1      0.4897
 pse_logit_boot_s0  144.5 2.231e-25   0.7962 4.116e-05   0.2447    -12.12    -2.624       3.502       4.72 0.007349 0.4342   0.3483  0.1583     0.0294          1            1      0.6334
 pse_logit_boot_s1    146 1.238e-25   0.7978 3.241e-05   0.2488    -12.11    -2.681       3.612      4.798 0.007464 0.4248   0.3311  0.1506    0.02986          1            1      0.6023
 pse_logit_boot_s2  145.1 1.265e-25   0.7968   3.5e-05   0.2468    -12.16    -2.578       3.511      4.734 0.007171 0.4419   0.3474  0.1552    0.02868          1            1      0.6207
 pse_logit_boot_s3  145.4 2.073e-25   0.7972  3.92e-05    0.246    -12.1
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python dump.py executed/liu-2024-object/reproduce_liu_2024.ipynb "claim:fig3c" 12000 | grep -v " integer " | cut -c1-250
```

```
### cell 57 ['claim:fig3c-exp1a-model-trends', 'claim:fig3c-exp1b-model-trends']
  exp     model unit       scale       b          p    n  b_deposited  expected  within
exp1a  Centroid    a orthonormal  -23.42          0 4000       -23.83    -24.21    True
exp1a  Centroid    b orthonormal  -23.44          0 4000       -23.83    -24.21    True
exp1a    Height    a orthonormal  -23.59          0 4000       -26.34    -25.31    True
exp1a    Height    b orthonormal  -25.44          0 4000       -26.34    -25.31    True
exp1a T/B ratio    a orthonormal  -2.067  1.016e-48 4000       -4.432     -4.22   False
exp1a T/B ratio    b orthonormal  -2.587          0 4000       -4.432     -4.22   False
exp1a  ResNet50    a orthonormal  -38.65          0 3997       -38.32    -38.33    True
exp1a  ResNet50    b orthonormal  -38.45          0 4000       -38.32    -38.33    True
exp1a      Base    a orthonormal  -1.126  4.929e-21 4000       0.3932      0.19   False
exp1a      Base    b orthonormal  -1.948          0 4000       0.3932      0.19   False
exp1b  Centroid    a orthonormal  -21.82          0 2996       -23.87    -23.86    True
exp1b  Centroid    b orthonormal  -21.88          0 3000       -23.87    -23.86    True
exp1b    Height    a orthonormal  -23.89          0 3000       -25.93    -25.72    True
exp1b    Height    b orthonormal  -23.89          0 3000       -25.93    -25.72    True
exp1b  ResNet50    a orthonormal  -24.71          0 2683       -12.55    -12.42   False
exp1b  ResNet50    b orthonormal   -12.3          0 3000       -12.55    -12.42    True
exp1b      Base    a orthonormal   2.944  3.77e-182 3000         3.09      2.97    True
exp1b      Base    b orthonormal   3.006          0 3000         3.09      2.97    True
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && for t in "claim:geometric" "claim:fig4ab" "claim:resnet" "claim:fig5"; do .venv/bin/python dump.py executed/liu-2024-object/reproduce_liu_2024.ipynb "$t" 12000 | cut -c1-330; done
```

```
### cell 63 ['claim:geometric-regression']
Images in the model table: 138 ; human images matched: 1.0

           human      age      rows   n     R2    b_Base  b_Centroid  b_Height    b_TB   p_Base  p_Centroid  p_Height     p_TB    u_Base  u_Centroid  u_Height      u_TB largest_unique
          pooled   adults       all 130 0.8787   0.00276      0.5247    0.2677 0.05201   0.9734   6.166e-09  0.002304   0.4572  1.08e-06     0.03779  0.009393 0.0005395       Centroid
          pooled   adults  exp exp1  44 0.9077     0.395       0.523    0.3394  -0.388   0.4969     0.07744    0.1957   0.5292  0.001113    0.007785  0.004103 0.0009543       Centroid
          pooled   adults exp exp2a  26 0.9274  -0.06883      0.4387    0.3928  0.1847   0.9037     0.09836    0.2788   0.0335 5.189e-05     0.01035  0.004274    0.0179             TB
          pooled   adults exp exp2b  26 0.9621     1.336     -0.5593    -1.854   1.964  0.02077     0.03418 0.0005414  0.00122   0.01127    0.009252   0.02995   0.02516         Height
          pooled   adults  exp exp3  34 0.8837     1.732      0.7531   0.03815  -1.754  0.08952   0.0001127    0.8135  0.08507   0.01237     0.07981 0.0002272   0.01274       Centroid
          pooled children       all 138 0.8324    0.1424      0.2529    0.2112  0.1003  0.08215    0.002688   0.01371   0.1449  0.003867     0.01179  0.007865   0.00271       Centroid
          pooled children  exp exp1  44 0.9162    0.6035       0.443   0.06314 -0.3535   0.2011      0.0639    0.7627    0.477  0.003634    0.007813 0.0001985  0.001108       Centroid
          pooled children exp exp2a  34 0.8907   -0.5563      0.4381    0.7042  0.2883   0.3915      0.1394   0.08931 0.001958  0.002852    0.008707   0.01165   0.04369             TB
          pooled children exp exp2b  26  0.863     2.243     -0.1261    -2.032  0.5563 0.008903      0.7291  0.005817   0.4752   0.05423   0.0008038   0.06148  0.003449         Height
          pooled children  exp exp3  34 0.8498     1.673 
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w && python3 - <<'EOF'
s=open('nb_src.py').read()
def rep(a,b,count=1):
    global s
    assert s.count(a)==count, (a[:60], s.count(a))
    s=s.replace(a,b)
rep("(Spearman 0.74, against at most\n# about 0.2 with the labels shuffled)","(Spearman 0.65, against -0.12 to 0.17\n# with the labels shuffled)")
# 2A: add type III
rep('''    a = st.mixed_anova_2x(s2a, col)
    c = st.within_contrast(s2a, col, "cone", "cyl")
    ps = list(a.p_unc) + list(c.p_bonf)''','''    a = st.mixed_anova_2x(s2a, col)
    c = st.within_contrast(s2a, col, "cone", "cyl")
    t3 = st.within_main_type3(s2a, col)
    ps = list(a.p_unc) + list(c.p_bonf) + [t3["p"]]''')
rep('''                     **{f"diff_{r.group}": r.mean_diff for r in c.itertuples()}, **{f"pbonf_{r.group}": r.p_bonf for r in c.itertuples()},
                     min_p=min(ps)))''','''                     F_obj_typeIII=t3["F"], p_obj_typeIII=t3["p"],
                     **{f"diff_{r.group}": r.mean_diff for r in c.itertuples()}, **{f"pbonf_{r.group}": r.p_bonf for r in c.itertuples()},
                     min_p=min(ps)))''')
rep('''    print(st.mixed_anova_2x(s2a, col)[["Source", "DF1", "DF2", "F", "p_unc", "np2"]].to_string(index=False))
    print(st.within_contrast(s2a, col, "cone", "cyl").to_string(index=False))''','''    print(st.mixed_anova_2x(s2a, col)[["Source", "DF1", "DF2", "F", "p_unc", "np2"]].to_string(index=False))
    print("object, unweighted means (type III):", {k: round(float(v), 4) for k, v in st.within_main_type3(s2a, col).items()})
    print(st.within_contrast(s2a, col, "cone", "cyl").to_string(index=False))''')
# 2B
rep('''    a = st.mixed_anova_2x(s2b, col).set_index("Source")
    c = st.within_contrast(s2b, col, "two", "six").set_index("group")
    ok = (a.loc["obj", "p_unc"] < 0.05 and''','''    a = st.mixed_anova_2x(s2b, col).set_index("Source")
    c = st.within_contrast(s2b, col, "two", "six").set_index("group")
    t3 = st.within_main_type3(s2b, col)
    rest = (a.loc["age", "p_unc"] < 0.001 and a.loc["Interaction", "p_unc"] < 0.001
            and c.loc["adults", "p_bonf"] < 0.001 and c.loc["children", "p_bonf"] >= 0.05
            and abs(c.loc["adults", "mean_diff"] - 3.80) <= 2.18 and abs(c.loc["children", "mean_diff"] + 1.13) <= 1.93)
    ok_III = bool(t3["p"] < 0.05 and rest)
    ok = (a.loc["obj", "p_unc"] < 0.05 and''')
rep('''    rows.append(dict(reading=col, F_obj=a.loc["obj", "F"], p_obj=a.loc["obj", "p_unc"], F_age=a.loc["age", "F"], p_age=a.loc["age", "p_unc"],''','''    rows.append(dict(reading=col, F_obj=a.loc["obj", "F"], p_obj=a.loc["obj", "p_unc"], F_obj_III=t3["F"], p_obj_III=t3["p"], np2_obj_III=t3["np2"],
                     F_age=a.loc["age", "F"], p_age=a.loc["age", "p_unc"],''')
rep('''                     all_parts=ok))
t2b = pd.DataFrame(rows)''','''                     all_parts_weighted=ok, all_parts_typeIII=ok_III))
t2b = pd.DataFrame(rows)''')
# 1A, 1B type III object
rep('''    a = st.mixed_anova_2x(s1a, col).set_index("Source")
    b = st.between_contrast(s1a, col).set_index("obj")
    rows.append(dict(reading=col, F_obj=a.loc["obj", "F"],''','''    a = st.mixed_anova_2x(s1a, col).set_index("Source")
    b = st.between_contrast(s1a, col).set_index("obj")
    t3 = st.within_main_type3(s1a, col)
    rows.append(dict(reading=col, F_obj_III=t3["F"], p_obj_III_GG=t3["p_GG"], np2_obj_III=t3["np2"], F_obj=a.loc["obj", "F"],''')
rep('''    a = st.mixed_anova_2x(s1b, col).set_index("Source")
    rows.append(dict(reading=col, F_obj=a.loc["obj", "F"],''','''    a = st.mixed_anova_2x(s1b, col).set_index("Source")
    t3 = st.within_main_type3(s1b, col)
    rows.append(dict(reading=col, F_obj_III=t3["F"], p_obj_III_GG=t3["p_GG"], np2_obj_III=t3["np2"], F_obj=a.loc["obj", "F"],''')
# model 2A/2B seeds
rep('''print("\\nResNet-50 without the fall column (variant): 2A cone - cylinder''','''seed_d = []
for i in range(5):
    for model in st.MODELS:
        ra = per_res[i][per_res[i].model == model].pivot_table(index="resample", columns="label", values="pse")
        seed_d.append(dict(seed=i, model=model, d2a=ra["exp2a_cone"].mean() - ra["exp2a_cyl"].mean(), d2b=ra["exp2b_two"].mean() - ra["exp2b_six"].mean()))
print("\\nMean resample-PSE differences (2A cone - cylinder, 2B two - six) under the five seeds:")
print(pd.DataFrame(seed_d).pivot_table(index="model", columns="seed", values=["d2a", "d2b"]).round(2).to_string())
print("\\nResNet-50 without the fall column (variant): 2A cone - cylinder''')
open('nb_src.py','w').write(s)
EOF
```

```
Mon Dec 21 03:03:38 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'EOF'
s=open('nb_src.py').read()
def rep(a,b,count=1):
    global s
    assert s.count(a)==count, (a[:70], s.count(a))
    s=s.replace(a,b)
rep('''# **Result: not reproduced.** Unit (a): no model's PSEs are higher than the ground truth with
# p < 0.001 (mean differences -0.04 to 2.1 degrees, p 0.31 to 0.99), and no model is closer than
# humans with p < 0.001. Unit (b): see the printed rows; at most some models are above with
# p < 0.001, and Height's mean difference is negative.''','''# **Result: not reproduced.** With the deposited per-object PSEs (unit a) no model is above the
# ground truth with p < 0.001 (mean differences -0.04 to 2.1 degrees, p 0.31 to 0.99), and only the
# centroid model is closer to it than the humans' 8.8 degrees with p < 0.001. With the resample PSEs
# (unit b) base, centroid and ResNet-50 are above with p < 0.001 and height (-0.04 degrees, p = 0.59)
# and T/B ratio (p = 0.21) are not, and centroid, height and ResNet-50 are closer than the pooled
# humans with p < 0.001 while base and T/B ratio are farther (11.8 and 13.4 degrees). Both parts
# hold for two models (centroid, ResNet-50), fewer than the three the criterion's partial outcome
# needs. The same holds under the five seeds (height's mean difference -0.10 to 0.00).''')
rep('''# **Result: partially reproduced (both).** Every linear trend''','''# **Result: partially reproduced (fig3b-exp1a-linear-trend and fig3b-exp1b-linear-trend).** Every linear trend''')
rep('''# **Result: reproduced.** Under every reading the object effect (F about 0.8, p about 0.37), the
# age effect (F about 3, p about 0.09), the interaction and both corrected contrasts have p >= 0.05;
# adults' cone minus cylinder difference is -0.9 degrees and children's 0.2, as in the paper.''','''# **Result: reproduced.** Under every reading and seed the object effect (weighted F 0.26 to 0.85;
# with unweighted means F = 0.83, p = 0.367 under the logistic point reading, the paper's values),
# the age effect (F 3.08 to 3.27, p 0.079 to 0.088), the interaction (p 0.51 to 0.58) and both
# corrected contrasts (p 0.57 to 1) have p >= 0.05; the smallest p over all parts is 0.079. Adults'
# cone minus cylinder difference is -0.87 degrees (t(36) = -1.04, p corrected 0.611, the paper's
# values) and children's -0.18 (t = -0.23).''')
rep('''# **Result: reproduced.** Under the point readings the object effect (p about 0.03), the age effect
# and the interaction (p < 0.001) are significant, adults' more-stable minus less-stable difference
# is about 3.8 degrees (p corrected < 0.001) and children's about -1.1 (p corrected about 0.35),
# both within tolerance; see the table for each reading and seed.''','''# **Result: reproduced, resting on an assumption.** With unweighted means for the object effect
# (type III, as R's afex and SPSS compute it), the logistic point reading gives the paper's numbers:
# object F(1, 39) = 4.58, p = 0.039; age F = 17.15, p = 0.00018; interaction F = 15.65, p = 0.0003;
# adults' more-stable minus less-stable difference 3.80 degrees (t(39) = 4.07, p corrected 0.0004)
# and children's -1.13 (t = -1.37, p corrected 0.357), both within tolerance. The weighted object
# effect of pingouin has p 0.085 to 0.126 under every reading, so the object part holds only with
# unweighted means; every other part holds under every reading and seed (column all_parts_typeIII
# for the other readings).''')
texts=[
'''# **Result: reproduced.** Adults are more accurate than children in all four experiments with
# p < 0.001 under both readings (1A 0.916 against 0.834, 1B 0.892 against 0.772, 2A 0.897 against
# 0.822, 2B 0.876 against 0.745). The effect sizes are 0.367, 0.436, 0.271 and 0.486 under reading
# (a), against 0.37, 0.45, 0.27 and 0.54; all four are within 10%, the last at the edge.''',
'''# **Result: reproduced.** The object by age group interaction has partial eta squared 0.245 and
# Greenhouse-Geisser p = 3.7e-05 (the paper's .245, p < .001); the object effect with unweighted means
# is F = 140.60 (the paper's value). Children's PSE is lower than adults' for object `one`, the lowest
# height-to-width ratio (reading a), by 11.99 degrees (t(37) = -2.85, p = 0.0072, the paper's values),
# and for no other object (p 0.14 to 0.45 uncorrected); this holds under every PSE reading and seed
# and with or without the Bonferroni correction (p corrected 0.029 to 0.033). Under reading (b), object
# `four`, the criterion fails (+4.9 degrees, p = 0.14).''',
'''# **Result: reproduced.** Under every reading and seed the object effect is significant
# (Greenhouse-Geisser p < 1e-11; with unweighted means F = 72.68, partial eta squared 0.694, the
# paper's values under the logistic point reading), and neither the age effect (p 0.65 to 0.81) nor
# the interaction (p 0.059 to 0.144; 0.059 as in the paper under the logistic point reading) has
# p < 0.05.''',
'''# **Result: reproduced.** Under every reading and seed children's PSEs are lower than adults' for
# both objects: by 9.62 to 9.90 degrees for `two`, the object with the higher adult PSE (t(39) = -4.66,
# p corrected 7e-05 to 9e-05), and by 4.78 to 4.97 degrees for `six` (t = -2.93 to -3.04, p corrected
# 0.008 to 0.011). Both are within tolerance under every reading (logistic point -9.72 and -4.79, the
# paper's values). The paper's corrected p < .001 for t(39) = -2.99 is not what the t gives (0.0095
# here).''',
'''# **Result: fig3c-exp1a-model-trends not reproduced; fig3c-exp1b-model-trends partially
# reproduced.** In 1A the centroid, height, T/B ratio and ResNet-50 trends are negative with
# p < 0.001 under both units, and centroid (-23.4), height (-23.6 and -25.4) and ResNet-50 (-38.7,
# -38.5) are within tolerance, T/B ratio (-2.1, -2.6 against -4.22) is not. The base model's retrained
# PSEs also decrease (b = -1.1 and -1.9, p < 1e-9 under every seed), where the paper has b = 0.19,
# p = 0.092; so signs and significance do not all match, which the criterion's partial outcome needs.
# The deposited per-object PSEs give coefficients within tolerance for all four decreasing models
# (-23.8, -26.3, -4.43, -38.3) and +0.39 for base, but one value per object gives no p-value. In 1B
# all five signs match with p < 0.001 under both units; centroid, height and base are within
# tolerance, ResNet-50 only under unit (b) (-12.3) and T/B ratio under neither (2.68, 2.77 against
# 2.18 +- 0.22); the deposited per-object coefficients are all within tolerance.''',
'''# **Result: fig3c-exp2a-models partially reproduced; fig3c-exp2b-models partially reproduced.**
# The paper's differences are means of the resample PSEs (2A height -12.65 here against -12.63; 2B
# centroid 3.84 against 3.84). In 2A (cone minus cylinder) the centroid difference is 0.005 degrees
# (t-test p = 0.97, bootstrap interval -0.26 to 0.17), the smallest, and base (-7.89), height (-12.65)
# and T/B ratio (26.03) are within tolerance and significant under both tests, while ResNet-50 is
# significant but at 10.39 degrees against 8.40 +- 0.84. In 2B the signs of all five resample-mean
# differences match the paper's (centroid 3.84, T/B ratio 1.76, ResNet-50 10.00, base -2.03, height
# -1.95), and only the centroid's is within tolerance. With the deposited aggregated PSEs, height's 2B
# difference is 0 and T/B ratio's -0.52, against the paper's -1.40 and 2.75.''',
'''# **Result: reproduced.** Over all images, the four geometric models fit adults with R2 = 0.879 and
# children with 0.832 (the human proportion pooled; 0.879 and 0.834 as participant means). Centroid
# (b = 0.525, p = 6e-09; children 0.253, p = 0.0027) and height (0.268, p = 0.0023; 0.211, p = 0.014)
# are significant and within tolerance in both groups, base (p = 0.97, 0.08) and T/B ratio (p = 0.46,
# 0.14) are not significant, and the centroid has the largest unique variance in both (0.038 and
# 0.012). The regressions per experiment, the other row reading, do not show this pattern.''',
'''# **Result: reproduced, seed sensitive.** The shared variance is 92.97% of the explained variance in
# adults and 94.00% in children (93.60 and 94.37 in the paper), and the centroid's unique variance
# exceeds height's by 3.76% of the total variance in adults and 1.08% in children (3.5 and 1.0). By
# permuting the human proportions (reading a), the adults' difference has p = 0.001 and the children's
# p = 0.056 under the claim's seed, as the criterion needs; under the other four seeds the children's
# p is 0.055, 0.042, 0.060 and 0.040, so two of five seeds give p < 0.05. Swapping the predictors
# within rows (reading b) gives the adults p = 0.14 to 0.18, not significant.''',
'''# **Result: reproduced, with ResNet-50 as the paper's code computes it.** With the `fall` column
# among the SVM's features, ResNet-50's proportions fit adults with R2 = 0.792, b = 0.79, and children
# with R2 = 0.682, b = 0.62 (p < 1e-34), within tolerance; the part shared by all three predictors is
# 83.3% and 81.8% of the explained variance (reading b; 83.13 and 83.21 in the paper), and no pairwise
# difference of unique variances has p < 0.05 (smallest 0.149). Reading (a) of the shared part gives 96%,
# outside the tolerance. Without the `fall` column ResNet-50 fits adults and children with R2 = 0.22
# and 0.23, and the three-way shared part is 24% and 27%: the claim rests on the correct answer being
# among the model's inputs (finding above).''',
'''# **Result: reproduced.** The file holds 15 components (the 90% criterion itself could not be
# recomputed without the 2048 features). Under both readings and all five seeds every weighted
# coefficient differs from zero (largest p 5e-82), the centroid's is the largest (0.288 absolute, 0.241
# signed; height 0.186, T/B ratio 0.175, base 0.123), and it is higher than each other model's with
# Tukey and Bonferroni p < 1e-200. The model-type F is 2523 to 2798 (absolute) or 7989 to 8594
# (signed) with df (3, 3996), against the paper's 364.80, and the partial eta squared 0.65 to 0.68 or
# 0.86 to 0.87, against 0.83.''',
'''# **Result: partially reproduced.** Under unit (b), whose df (2966 and 2303) come closest to the
# paper's 2677 and 2071, RTs to ground and table responses do not differ over all trials (F = 0.13,
# p = 0.71; 2.22 against 2.27 s), and on correct trials ground responses are faster (2.11 against 2.25
# s) but with p = 0.011, not p < 0.001; all four means are within tolerance. Unit (a) gives p = 0.87 and
# p = 0.035. The correct-trial effect is weaker than the paper's.''',
'''# **Result: partially reproduced.** Over all trials low- and high-proportion RTs do not differ under
# any reading (p 0.18 to 0.96), and RT rises with the proportion of falling in the low range (b = 0.55
# to 1.25, p < 1e-4). The other two parts fail under every reading: on correct trials low-proportion
# RTs are not longer (2.10 to 2.19 against 2.10 to 2.15 s, p 0.47 to 0.86), and in the high range RT
# falls with the proportion (b = -0.50 to -1.39, p 0.001 to 5e-30), where the paper finds no effect
# (b = -.12, p = .545).''',
]
s=s.replace('''# **Result: see the conclusion in the summary**; the printed table gives, per experiment, the two
# groups' accuracies, the tests and the effect sizes.''','@@R@@')
s=s.replace('''# **Result: see the summary.** The printed rows give the interaction, and for each object the
# children minus adults difference with its uncorrected and Bonferroni p.''','@@R@@')
s=s.replace('# **Result: see the summary.**','@@R@@')
assert s.count('@@R@@')==len(texts), s.count('@@R@@')
for t in texts:
    s=s.replace('@@R@@',t,1)
open('nb_src.py','w').write(s)
EOF
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'EOF'
s=open('nb_src.py').read()
old='''# %% [markdown]
# ## Summary

# %%
print(f"notebook ran in {(time.time() - started) / 60:.1f} min")
'''
new='''# %% [markdown]
# ## Summary
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# | claim | outcome |
# |---|---|
# | fig2-humans-underestimate | reproduced |
# | fig2-adults-more-accurate-than-children | reproduced |
# | fig2-models-closer-and-above | not reproduced |
# | fig3b-exp1a-linear-trend | partially reproduced |
# | fig3b-exp1b-linear-trend | partially reproduced |
# | fig3b-exp2a-no-object-difference | reproduced |
# | fig3b-exp2b-object-by-age | reproduced (assumption: unweighted means for the object effect) |
# | sfig1-adults-more-accurate | reproduced |
# | si-exp1a-age-interaction | reproduced |
# | si-exp1b-no-age-effect | reproduced |
# | si-exp2b-children-lower-both | reproduced |
# | si-children-age-no-difference | blocked (data_missing: no ages) |
# | si-adults-no-order-effect | blocked (data_missing: no order of 2A and 2B) |
# | exp2a-height-check | blocked (data_missing: no height-check trials) |
# | fig3c-exp1a-model-trends | not reproduced |
# | fig3c-exp1b-model-trends | partially reproduced |
# | fig3c-exp2a-models | partially reproduced |
# | fig3c-exp2b-models | partially reproduced |
# | geometric-regression | reproduced |
# | fig4ab-vpa-centroid-height | reproduced (seed sensitive) |
# | resnet-regression-vpa | reproduced, only with the correct answer among ResNet-50's SVM features |
# | fig5-resnet-geometry-correlation | reproduced |
# | si-rt-no-simulation-effect | partially reproduced |
# | si-rt-proportion-of-falling | partially reproduced |
#
# **How the analysis differs from the paper's.** PSEs are logistic or cumulative-normal fits by
# maximum likelihood in Python, not quickpsy; the deposited PSE tables are logistic point estimates,
# and the logistic point reading reproduces the paper's ANOVAs and contrasts to the printed digit.
# The mixed ANOVAs' within-subject main effect is given with weighted (pingouin) and unweighted
# (type III) means; the paper's values are the unweighted ones. The models were retrained from the
# deposited features with the paper's script's settings (C = 1, the default of its second loop),
# not read from the paper's outputs, which the dataset does not hold beyond the per-object PSEs; the
# retrained PSEs are within about 1 degree of the deposited ones. The ResNet-50 features were not
# recomputed (no images or weights were used); the 15 deposited components were. The trend
# coefficients' contrast scale is not given in the paper; the human coefficients equal the
# orthonormal ones times sqrt(5)/2 (1A) and sqrt(2) (1B).
#
# **What was found about the dataset.** The trial table is the one the deposited PSEs were fitted
# from, and it holds exactly the paper's final samples. It differs from the paper's design: 139 of
# 176 trials per participant in 1A, 1B objects shown at 30 to 80 or 15 to 70 degrees (not 20 to 80),
# and one 2A child with 204 trials. It holds no ages, no order of 2A and 2B for the adults and no
# height-check trials, so three claims are blocked. The critical angles of 1A objects three and
# four, which stand on their narrow end according to the labels file and the .Rmd's print-out, are
# computed as if they stood on their wide end. About the paper's code: the ResNet-50 SVM was given
# the correct answer as a feature; the deposited ResNet-50 PSEs are reproduced only that way.

# %%
print(f"notebook ran in {(time.time() - started) / 60:.1f} min")
'''
assert s.count(old)==1
s=s.replace(old,new)
open('nb_src.py','w').write(s)
EOF
cp entries/liu-2024-object/stability.py $TMPDIR/w/ 2>/dev/null; cd $TMPDIR/w && sed -e 's/^N_BOOT = 1000 /N_BOOT = 40 /' -e 's/^N_RESAMPLES = 1000 /N_RESAMPLES = 30 /' -e 's/for _ in range(1000):/for _ in range(50):/' nb_src.py > dev_src.py && .venv/bin/python build_nb.py dev_src.py dev.ipynb && .venv/bin/jupyter nbconvert --to notebook --execute dev.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=1800 2>&1 | grep -i -A5 "error\|Traceback" | head -30; echo done
```

```
82 cells
done
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv pip install -q --python .venv/bin/python pillow && .venv/bin/python - <<'EOF'
import json,hashlib,fsspec,io
import numpy as np
from PIL import Image
T=[t for t in json.load(open('targets/osf.json'))['targets'] if t['id']=='q4yce'][0]
F={f['path']:f for f in T['files']}
print([p for p in F if 'Exp1A' in p and ('four_5' in p or 'four_-5' in p or 'three_5' in p)])
def img(p):
    f=F[p]; fs=fsspec.filesystem('http')
    with fs.open(f['download']+f"?version={f['version']}",block_size=2**20,size=f['size']) as h: b=h.read()
    assert hashlib.sha256(b).hexdigest()==f['sha256']
    return np.array(Image.open(io.BytesIO(b)).convert('RGB'))
a=img('Stimuli/Exp1A_Stimuli/four_5.jpg'); print(a.shape)
g=a.mean(axis=2)
# coarse ascii
H,W=g.shape; 
for y in range(0,H,H//40):
    print(''.join(' .:-=+*#%@'[min(9,int(v/25.6))] for v in g[y,::W//120]))
EOF
```

```
['Stimuli/Exp1A_Stimuli/four_-5.jpg', 'Stimuli/Exp1A_Stimuli/four_-55.jpg', 'Stimuli/Exp1A_Stimuli/four_5.jpg', 'Stimuli/Exp1A_Stimuli/four_55.jpg', 'Stimuli/Exp1A_Stimuli/three_5.jpg', 'Stimuli/Exp1A_Stimuli/three_55.jpg']
(1080, 1920, 3)
++*++*++++++=+++=+++++++=++++*+++*+++++*+++*+**********+********************+***+*+*+*+*=+++++++++=+++++++++++++++=++#++
*#++****+++++++++++=+++=+++=+++=+=++==++++*++**++************+******************++*+++*+=++==++==++=+=+==++=++++++*+++*+
+*+++++++=++*+===+===+===+===+=+===+=+++++++++++++++*+++*++++*+++++++*++*++++++++++++++++=+++=++=+++==++==++===**=+=*++*
+*=++*++++=+==++=+===+==++===+===+=+++==++=+=+=++++=+++++=++++++++++++=+=+++=+++=+++=+++=+++=+++==++=+=+===#+**+*=*+**+*
++++=+++*+*+*++++=+-=================================++++++++=+++=+===+===++======++===+===+====-===-===*+++*+*+*+*+**+*
+*++****++*+++*++++==*=---==-===-==============+=+#++=++==++==++=+++=+++===+====-===-===-===-===-===-====++++*+*+*++*#**
+*+=+**++**++*++=+===-++=====+=+=+=-=+===++*+===+##++=*++****+**+++*=++++++*++++=+====+=-===-===-==-==+=+*++**++*+++**+*
*++*+**++**+=*+++*====+=========+=-==+++=*++++=++**++=*+**++++++*++++*++=*++++===+==++=======+===+==+===++++*++*+++++*++
**+****++***+*+*++====+===+=++=+=++++=+==+++=====++++=**++**++++*++=++*+++*++++++=+===+=======+===*-==++++*=*+#+++*+#***
*=****+++*=+*+++++====*-====+=+==++++=+++++=++=========+*+*+*+*+*++****++=====++++++++*+++=++=+++=+=+=+=+++++***+*++**+*
++**+*****++++++*+++==+=======-=+==+*=+=*+++++-========++*++++++++=+**=+++==+++=++==++++++========+===+=+++++=*++***#*+#
++**+#*+**++++*+++++==*--=--==+==*+++*+++*+++*---=======++++++=+**+++*+==+++++===++=+++=+++=+====++++=+++++*++*+*+*+**+*
*+**++*+*++++++=+++===*=+===+=+=+=+++++++=+**+--==-===-+******+****+++++*+=+=+++========+=====-=-====+++++++++***+*+*++*
***+*+=**+*++++++++++=+===+==++=+=*+++*+++*+++---------********++++***+=***===+++**++*+++++==+=+=+*+++=++++*+=+**+++++++
*+==*++++*+++*+=*++=+=+=+++=+=+++++++=*+*+***+:---------+++++++++*
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python build_nb.py nb_src.py entries/liu-2024-object/reproduce_liu_2024.ipynb && cd  && date -u && python3 tools/entry.py run entries/liu-2024-object 2>&1 | tail -3; date -u
```

```
82 cells
Mon Dec 21 03:06:20 UTC 2026
Installed kernelspec registry-liu-2024-object in executed/liu-2024-object/.venv/share/jupyter/kernels/registry-liu-2024-object
pass  reproduce_liu_2024.ipynb  (652 s)
Mon Dec 21 03:17:18 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && N=executed/liu-2024-object/reproduce_liu_2024.ipynb; .venv/bin/python dump.py $N "claim:fig3b-exp2b" 6000 | cut -c1-260; .venv/bin/python dump.py $N "claim:fig3c-exp2a" 6000 | sed -n '/Mean resample/,$p'; .venv/bin/python dump.py $N "claim:fig3b-exp2a" 6000 | sed -n '/Every reading/,$p' | cut -c1-250; .venv/bin/python dump.py $N "claim:si-exp1" 6000 | cut -c1-120 | head -40
```

```
### cell 41 ['claim:fig3b-exp2b-object-by-age']
           reading  F_obj   p_obj  F_obj_III  p_obj_III  np2_obj_III  F_age     p_age  F_int     p_int  np2_int  d_adults  t_adults  pb_adults  d_children  t_children  pb_children  all_parts_weighted  all_parts_typeIII
         pse_logit   2.79  0.1029      4.581    0.03864       0.1051  17.15 0.0001789  15.65 0.0003125   0.2863     3.799      4.07  0.0004446      -1.131       -1.37       0.3571               False               True
        pse_probit  3.129 0.08474      4.967    0.03167        0.113  16.65 0.0002155  15.04 0.0003931   0.2784     3.812     4.077  0.0004348       -1.03      -1.245       0.4411               False               True
 pse_logit_boot_s0  2.445   0.126      4.113    0.04942       0.0954  17.27 0.0001717  15.24 0.0003641    0.281      3.81      3.96  0.0006166      -1.205      -1.416       0.3295               False               True
 pse_logit_boot_s1  2.682  0.1095      4.422    0.04198       0.1018   17.2 0.0001757  15.33 0.0003525   0.2822     3.834     4.018  0.0005197      -1.155      -1.368       0.3585               False               True
 pse_logit_boot_s2  2.579  0.1164        4.3    0.04475      0.09932   17.5 0.0001577  15.48 0.0003324   0.2842     3.801     4.011  0.0005295      -1.177      -1.405       0.3361               False               True
 pse_logit_boot_s3  2.535  0.1194      4.205    0.04707      0.09732  17.34 0.0001672  14.88 0.0004189   0.2761     3.776     3.944  0.0006478      -1.155      -1.363       0.3613               False               True
 pse_logit_boot_s4   2.54  0.1191      4.218    0.04675      0.09759  17.29 0.0001702  14.97 0.0004038   0.2774      3.78     3.954  0.0006281      -1.159       -1.37       0.3569               False               True
pse_probit_boot_s0   3.05 0.08861      4.787    0.03473       0.1093  16.74 0.0002081   13.9 0.0006125   0.2627     3.818     3.949  0.0006376     -0.9938      -1.162       0.5047               False 
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'EOF'
s=open('nb_src.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a))
    s=s.replace(a,b)
rep('''        seed_d.append(dict(seed=i, model=model, d2a=ra["exp2a_cone"].mean() - ra["exp2a_cyl"].mean(), d2b=ra["exp2b_two"].mean() - ra["exp2b_six"].mean()))''','''        seed_d.append(dict(seed=i, model=model, d2a=ra["exp2a_cone"].mean() - ra["exp2a_cyl"].mean(), d2b=ra["exp2b_two"].mean() - ra["exp2b_six"].mean(),
                           p2a=stats.ttest_ind(ra["exp2a_cone"].dropna(), ra["exp2a_cyl"].dropna()).pvalue))''')
rep('''print(pd.DataFrame(seed_d).pivot_table(index="model", columns="seed", values=["d2a", "d2b"]).round(2).to_string())''','''print(pd.DataFrame(seed_d).pivot_table(index="model", columns="seed", values=["d2a", "d2b"]).round(2).to_string())
print("t-test p of the 2A difference under the five seeds:")
print(pd.DataFrame(seed_d).pivot_table(index="model", columns="seed", values="p2a").to_string())''')
rep('''# significant but at 10.39 degrees against 8.40 +- 0.84. In 2B''','''# significant but at 10.39 degrees against 8.40 +- 0.84. Under the five seeds ResNet-50's 2A
# difference is 9.23 to 10.39 and the centroid's 0.00 to 0.19; under seed + 2000 ResNet-50's 9.23 is
# just within tolerance, so the outcome depends on the seed (see the t-test p per seed for whether
# the centroid difference stays non-significant there). In 2B''')
open('nb_src.py','w').write(s)
EOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python build_nb.py nb_src.py entries/liu-2024-object/reproduce_liu_2024.ipynb && cd  && python3 tools/entry.py run entries/liu-2024-object 2>&1 | tail -2; date -u; cd $TMPDIR/w && .venv/bin/python dump.py executed/liu-2024-object/reproduce_liu_2024.ipynb "claim:fig3c-exp2a" 6000 | sed -n '/t-test p/,$p'
```

```
82 cells
Installed kernelspec registry-liu-2024-object in executed/liu-2024-object/.venv/share/jupyter/kernels/registry-liu-2024-object
pass  reproduce_liu_2024.ipynb  (626 s)
Mon Dec 21 03:28:17 UTC 2026
t-test p of the 2A difference under the five seeds:
seed               0         1          2          3          4
model                                                          
Base      4.221e-304         0 5.629e-303 3.415e-310 4.537e-308
Centroid      0.9661     0.117     0.6999     0.6018     0.4225
Height             0         0          0          0          0
ResNet50   1.574e-41 5.504e-39  1.475e-36  3.376e-39  5.267e-40
T/B ratio          0         0          0          0          0

ResNet-50 without the fall column (variant): 2A cone - cylinder -318.90, 2B two - six 13.59
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/README.md | head -60; ls questions | head; ls questions | grep liu
```

```
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 26 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/liu-2024-object/README.md",
 "content": "# Liu, Ayzenberg & Lourenco (2024) from OSF:q4yce\n\nTests the findings of [Liu et al. (2024)](https://doi.org/10.1038/s41598-024-51677-5) on the OSF\nproject [q4yce](https://osf.io/q4yce/), which holds the trial-level responses and reaction times of\nthe adults and children of Experiments 1A, 1B, 2A and 2B, the PSEs fitted from them, the models' PSEs\nper object, the geometric feature table and the 15 principal components of the ResNet-50 features.\nEvery file is pinned at its OSF version and checked against its SHA-256.\n\n| Claim | Outcome |\n|---|---|\n| Adults and children set PSEs below the ground-truth critical angles | Reproduced |\n| Adults' PSEs are closer to the ground truth than children's | Reproduced |\n| The models' PSEs are above the ground truth and closer to it than humans' | Not reproduced |\n| Linear trends of PSE across objects in Experiments 1A and 1B (two claims) | Partially reproduced |\n| No object, age or interaction effect in Experiment 2A | Reproduced |\n| Object, age and interaction effects in Experiment 2B; adults distinguish the objects, children do not | Reproduced (assumption) |\n| Adults are more accurate than children in every experiment | Reproduced |\n| 1A interaction: children lower for the lowest aspect-ratio object only | Reproduced |\n| 1B: object effect, no age effect, no interaction | Reproduced |\n| 2B: children lower than adults for both objects | Reproduced |\n| Five- and six-year-olds do not differ; no order effect for adults; height check (three claims) | Blocked: data missing |\n| Models' PSE trends in Experiment 1A | Not reproduced |\n| Models' PSE trends in Experiment 1B | Partially reproduced |\n| Models' PSE differences in Experiments 2A and 2B (two claims) | Partially reproduced |\n| The geometric models together fit human responses; centroid and height are the significant predictors | Reproduced |\n| Variance partitioning of centroid and height | Reproduced (seed sensitive) |\n| ResNet-50 fits human responses and shares most of its variance with centroid and height | Reproduced, only with the correct answer among the SVM's features |\n| ResNet-50's components correlate most with the centroid | Reproduced |\n| Reaction times do not differ between ground and table responses | Partially reproduced |\n| Reaction times and the proportion of falling responses | Partially reproduced |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe deposited PSE tables are logistic fits of the deposited trials, and with them the paper's ANOVAs\nand contrasts come out to the printed digit. The models were retrained from the deposited features\nwith the settings of the paper's script; the deposited ResNet-50 PSEs are reproduced only when the\nSVM is given the correct answer as a feature, as the script and the Methods do. The attempt record,\nwith the reasons and the differences from the paper's method, is\n[`attempts/liu-2024-object-01.yaml`](../../attempts/liu-2024-object-01.yaml).\n\nChecks made on the data: the participant counts against the paper's final samples, trials per\nparticipant and the tilt ranges against the design, the response coding, the deposited PSEs against\nrefits of the trials, the ground-truth critical angles against the paper's scripts, that the object\ncodes mark the objects shown (PSEs against critical angles, with the labels shuffled as a control),\nand repeated recordings (shared reaction times).\n\n- `reproduce_liu_2024.ipynb`: the analysis. It takes about eleven minutes, most of it retraining\n  the models under five seeds.\n- `stability.py`: loading the files, psychometric fits (R's glm algorithm), the mixed-design tests,\n  the model retraining of the paper's script and variance partitioning. Other notebooks on this\n  dataset can import it.\n"
}
```

```
File created successfully at: entries/liu-2024-object/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
f=s['properties']['findings']['items']
print(list(f['properties'].keys())); print(json.dumps(f.get('allOf',f.get('required')))[:1500])"
```

```
['kind', 'statement', 'found', 'about', 'severity', 'datasets', 'versions', 'fixed_in', 'notebook', 'output']
["kind", "statement"]
```

**Agent calls Write**

```json
{
 "file_path": "attempts/liu-2024-object-01.yaml",
 "content": "schema_version: 3\nid: liu-2024-object-01\ndatasets:\n- archive: osf\n  id: q4yce\n  version: '2026-02-15T05:11:40.599639'\n  doi: 10.17605/OSF.IO/Q4YCE\n  relation: primary\npaper: doi:10.1038/s41598-024-51677-5\ndate: 2026-12-21\nentry: liu-2024-object\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50712922374\noutcomes:\n- claim: fig2-humans-underestimate\n  outcome: reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig2-humans-underestimate\n  notes: Under all four PSE readings and both units the mean PSE minus ground truth is negative with\n    p far below 0.001. Logistic point reading, unit (a), adults -4.18 degrees (t(211) = -9.28,\n    p = 2.1e-17) and children -7.34 (t(203) = -7.56, p = 1.3e-12); unit (b) -4.44 and -8.20 (p 3e-13\n    and 9e-11). The bias is negative in every experiment for both groups (adults -3.3 to -5.4,\n    children -4.8 to -12.6). The bootstrap readings are the same under all five seeds to within\n    0.03 degrees of the mean.\n- claim: fig2-adults-more-accurate-than-children\n  outcome: reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig2-adults-more-accurate-than-children\n  notes: Mean absolute PSE minus ground truth, adults 5.93 and children 11.82 degrees (logistic\n    point), Welch t = -7.36, p = 1.9e-12; 5.98 to 6.01 against 11.76 to 11.86 under the other\n    readings (p < 3e-12). Adults are closer in each experiment (1A 6.49 against 13.61, 1B 5.31\n    against 10.36, 2A 5.91 against 8.69, 2B 5.73 against 12.90). The test is not the paper's (the\n    SI gives none for this comparison), as the claims file says.\n- claim: fig2-models-closer-and-above\n  outcome: not_reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig2-models-closer-and-above\n  notes: With the deposited per-object model PSEs (11 per model) no model is above the ground\n    truth with p < 0.001 (mean differences -0.04 for height to 2.11 degrees for ResNet-50, p 0.31\n    to 0.99); per-object differences range from -28.1 to +28.4 degrees. Only the centroid model is\n    closer than the humans' 8.82 degrees with p < 0.001 (3.38, p = 0.00013). With the 1000 resample\n    PSEs per object (retrained) base (1.82, p = 5e-38), centroid (0.67, p = 3e-30) and ResNet-50\n    (0.68, p = 2e-17) are above with p < 0.001, height (-0.04, p = 0.59) and T/B ratio (0.20,\n    p = 0.21) are not; centroid, height and ResNet-50 are closer than the pooled humans (4.6, 6.0,\n    3.5 degrees, p < 1e-10), base and T/B ratio are farther (11.8 and 13.4). Both parts hold for two\n    models, fewer than the three of the partial outcome. Height's unit (b) mean difference is -0.10\n    to 0.00 under the five seeds, so the outcome is the same under each. ResNet-50 is as the paper's\n    code computes it, with the correct answer among the SVM's features (finding 6).\n  deviations:\n  - The resample PSEs come from retraining the SVMs from the deposited feature table and ResNet-50\n    components with the settings of Computational_script.py (leave one object out, 1000 resamples\n    with replacement, linear SVC with C = 1, the default of its second loop), not from the paper's\n    own resamples, which the dataset does not hold. The retrained aggregated PSEs are within 0.7 to\n    1.1 degrees of the deposited ones on average for the geometric models.\n  - A resample whose predictions are all of one kind has no PSE; such PSEs, and any beyond the tilt\n    range widened by its width, are left out (up to 489 of 11000 for ResNet-50).\n- claim: fig3b-exp1a-linear-trend\n  outcome: partially_reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig3b-exp1a-linear-trend\n  measured:\n  - -28.09\n  - -15.37\n  notes: Both trends are negative with p < 0.001 under every reading (adults b = -28.09, p = 1e-26;\n    children -15.37, p = 2.4e-05; orthonormal contrast, OLS, logistic point). No combination puts\n    both coefficients within tolerance; the closest, logistic bootstrap mean, gives -28.18\n    (tolerance -28.26 to -34.54) and -15.51 (within). The paper's coefficients are the orthonormal\n    ones times 1.1179 (adults) and 1.1183 (children), sqrt(5)/2 = 1.1180, so the data give the\n    paper's trends up to the scale of the contrast, which the paper does not state. Partial eta\n    squared 0.83 for adults with participant as a factor (paper 0.83) and 0.22 for children with OLS\n    (paper 0.22). The two object-order readings coincide.\n  deviations:\n  - The contrast scale is not given in the paper; both readings of the claims file were run and\n    neither matches. The paper's values correspond to a contrast scaled as (-0.6, -0.2, 0.2, 0.6),\n    which is not one of the named readings and is reported only as an observation.\n- claim: fig3b-exp1b-linear-trend\n  outcome: partially_reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig3b-exp1b-linear-trend\n  measured:\n  - -21.98\n  - -14.14\n  notes: Both trends are negative with p < 0.001 under every reading (adults b = -21.98, p = 1.5e-22;\n    children -14.14, p = 0.00025, orthonormal, OLS, logistic point; bootstrap readings -21.72 and\n    -16.38 at most). Neither is within tolerance of -31.01 and -19.99 under any combination. The\n    paper's coefficients are the orthonormal ones times 1.4107 and 1.4139 (sqrt(2) = 1.4142), the\n    same pattern as in 1A. Partial eta squared with OLS 0.81 and 0.29, the paper's values.\n  deviations:\n  - The contrast scale is not given in the paper; the paper's values correspond to (-0.5, 0, 0.5),\n    reported only as an observation.\n- claim: fig3b-exp2a-no-object-difference\n  outcome: reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig3b-exp2a-no-object-difference\n  notes: Under every PSE reading and seed the object effect (weighted F 0.26 to 0.85; unweighted\n    F(1, 36) = 0.83, p = 0.367 under the logistic point reading, the paper's values), the age effect\n    (F 3.08 to 3.27, p 0.079 to 0.088), the interaction (F 0.31 to 0.44, p 0.51 to 0.58) and both\n    Bonferroni contrasts (p 0.57 to 1) have p >= 0.05. Adults' cone minus cylinder difference -0.87\n    degrees, t(36) = -1.04, p corrected 0.611 (the paper's -0.9, -1.04, 0.611); children's -0.18,\n    t = -0.23. The children's sign is the same as the t's, as the claims file notes for the paper.\n  deviations:\n  - The correction of the 2A contrasts is taken as Bonferroni from the 2B passage, as the claims\n    file says; the corrected p reproduces the paper's 0.611.\n- claim: fig3b-exp2b-object-by-age\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig3b-exp2b-object-by-age\n  measured:\n  - 3.80\n  - -1.13\n  notes: With unweighted (type III) means for the object effect, the logistic point reading gives\n    object F(1, 39) = 4.58, p = 0.039, partial eta squared 0.105; age F = 17.15, p = 0.00018;\n    interaction F = 15.65, p = 0.0003; adults' more-stable minus less-stable difference 3.80\n    degrees, t(39) = 4.07, p corrected 0.00044, CI 1.91 to 5.69; children's -1.13, t = -1.37,\n    p corrected 0.357. All parts hold under every reading and seed with unweighted means (object p\n    0.032 to 0.049). With the weighted object test (pingouin) the object effect has p 0.085 to\n    0.126 under every reading, and only that part fails. The interaction's partial eta squared is\n    0.29, the main text's value (the SI's .039 is the object effect's p).\n  deviations:\n  - The paper does not say how the mixed ANOVA weighs unequal groups. Assumed unweighted means\n    (type III sums of squares, the default of R's afex and of SPSS) because they reproduce every\n    within-subject F the paper prints (1A 140.60, 1B 72.68, 2A 0.83, 2B 4.58); the weighted test is\n    shown and fails the object part.\n- claim: sfig1-adults-more-accurate\n  outcome: reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:sfig1-adults-more-accurate\n  measured:\n  - 0.367\n  - 0.436\n  - 0.271\n  - 0.486\n  notes: Accuracy (share of trials on the ground-truth side, 134 trials at the critical angle left\n    out) is higher for adults in all four experiments with p < 0.001 under both readings (1A 0.916\n    against 0.834, p = 4.4e-05; 1B 0.892 against 0.772, p = 2.2e-05; 2A 0.897 against 0.822,\n    p = 0.0008; 2B 0.876 against 0.745, p = 4.1e-07). Eta squared under reading (a) 0.367, 0.436,\n    0.271, 0.486, all within 10% of the legend's values (2B at the edge, 0.486 against 0.54).\n- claim: si-exp1a-age-interaction\n  outcome: reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:si-exp1a-age-interaction\n  measured: -11.99\n  notes: Interaction partial eta squared 0.245, Greenhouse-Geisser p = 3.7e-05 (the SI's .245);\n    object effect with unweighted means F = 140.60, partial eta squared 0.792 (the SI's values).\n    Children's PSE is lower for object one, the lowest height-to-width ratio (aspect-ratio reading\n    a), by 11.99 degrees, t(37) = -2.85, p = 0.0072, d = 0.91 (the SI's -11.99, -2.85, .007, .94),\n    and no other object differs (p 0.14 to 0.45). This holds under every PSE reading and seed (-11.96\n    to -12.17 degrees), uncorrected and Bonferroni (p corrected 0.029 to 0.033). Under reading (b),\n    object four, the difference is +4.9 degrees (p = 0.14) and the criterion fails; the criterion is\n    met under reading (a).\n- claim: si-exp1b-no-age-effect\n  outcome: reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:si-exp1b-no-age-effect\n  notes: Object effect Greenhouse-Geisser p < 1e-11 under every reading (unweighted F = 72.68,\n    partial eta squared 0.694 under the logistic point reading, the SI's values); age p 0.65 to 0.81\n    (0.686 and partial eta squared 0.005, the SI's values); interaction p 0.059 to 0.144 (0.059 and\n    0.098, the SI's values).\n- claim: si-exp2b-children-lower-both\n  outcome: reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:si-exp2b-children-lower-both\n  measured:\n  - -4.79\n  - -9.72\n  notes: Logistic point reading, children minus adults -9.72 degrees for object two, the one with\n    the higher adult PSE (t(39) = -4.66, p corrected 7.3e-05), and -4.79 for object six (t = -2.99,\n    p corrected 0.0095); -9.62 to -9.90 and -4.78 to -4.97 under every reading and seed, all within\n    tolerance. The SI's p corrected < .001 for t(39) = -2.99 is not what that t gives.\n- claim: si-children-age-no-difference\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The dataset gives no age for any child, in the trial table or the PSE tables, so 5- and\n    6-year-olds cannot be told apart (finding 4). Looked in every column of human_data_full.csv and\n    the four PSE tables; the project has no other data files, wiki or README.\n- claim: si-adults-no-order-effect\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The 18 adults of 2A and 2B are the same participant numbers in both, but no file records\n    which experiment each did first, or when (finding 4).\n- claim: exp2a-height-check\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The 2A trials are tilt trials of the cone and cylinder only; the height-check trials are\n    not in the dataset (finding 4).\n- claim: fig3c-exp1a-model-trends\n  outcome: not_reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig3c-exp1a-model-trends\n  measured:\n  - -23.42\n  - -23.59\n  - -2.07\n  - -38.65\n  - -1.13\n  notes: With the retrained resample PSEs (unit a, orthonormal) centroid -23.42, height -23.59, T/B\n    ratio -2.07 and ResNet-50 -38.65 decrease with p < 0.001, and all but T/B ratio are within\n    tolerance; unit (b) gives -23.44, -25.44, -2.59, -38.45. The base model's PSEs also decrease\n    (b = -1.13 and -1.95, p < 1e-20; -0.75 to -1.13 with p < 4e-10 under the five seeds), where the\n    paper has b = 0.19, p = 0.092; so the signs and significance do not all match, and the criterion\n    gives neither reproduced nor partial. The deposited per-object PSEs give coefficients of -23.83,\n    -26.34, -4.43, -38.32 (all within tolerance) and +0.39 for base, but one value per object\n    supports no test. The retrained base PSEs differ from the deposited ones by 1 to 3.6 degrees, so\n    the failure of the base part may come from the retraining.\n  deviations:\n  - Retrained models, as for fig2-models-closer-and-above.\n- claim: fig3c-exp1b-model-trends\n  outcome: partially_reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig3c-exp1b-model-trends\n  measured:\n  - -21.82\n  - -23.89\n  - -24.71\n  - 2.94\n  - 2.68\n  notes: All five signs match with p < 0.001 under both units (centroid -21.82, height -23.89,\n    ResNet-50 -24.71, base 2.94, T/B ratio 2.68 under unit a). Centroid, height and base are within\n    tolerance; ResNet-50 only under unit (b) (-12.30), T/B ratio under neither (2.68 and 2.77 against\n    2.18 +- 0.22). The deposited per-object PSEs give -23.87, -25.93, -12.55, 3.09 and 2.08, all\n    within tolerance.\n  deviations:\n  - Retrained models, as for fig2-models-closer-and-above.\n- claim: fig3c-exp2a-models\n  outcome: partially_reproduced\n  seed_sensitive: true\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig3c-exp2a-models\n  measured:\n  - 0.005\n  - -7.89\n  - -12.65\n  - 26.03\n  - 10.39\n  notes: Differences are means of the resample PSEs, cone minus cylinder, the computation the\n    paper's values follow (height -12.65 here against -12.63). Centroid 0.005 degrees (t-test\n    p = 0.97, bootstrap interval -0.26 to 0.17), the smallest; base -7.89, height -12.65 and T/B ratio\n    26.03 within tolerance and significant under both tests; ResNet-50 10.39 against 8.40 +- 0.84,\n    significant. Under the five seeds ResNet-50's difference is 10.39, 9.86, 9.23, 9.45 and 9.59 and\n    the centroid's p 0.12 to 0.97; under seed + 2000 every value is within tolerance and the claim\n    would be reproduced. With the deposited aggregated PSEs the differences are -7.21, 0.49, -11.67,\n    28.51 and 10.10.\n  deviations:\n  - Retrained models, as for fig2-models-closer-and-above.\n- claim: fig3c-exp2b-models\n  outcome: partially_reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig3c-exp2b-models\n  measured:\n  - 3.84\n  - 1.76\n  - 10.0\n  - -2.03\n  - -1.95\n  notes: Mean resample-PSE differences, more stable (two) minus less stable (six) - centroid 3.84,\n    T/B ratio 1.76, ResNet-50 10.00, base -2.03, height -1.95. All five signs match the paper's\n    under all five seeds; only the centroid is within tolerance (3.84 to 4.02 over the seeds). With\n    the deposited aggregated PSEs height's difference is 0 and T/B ratio's -0.52, so the signs do\n    not match there.\n  deviations:\n  - Retrained models, as for fig2-models-closer-and-above.\n- claim: geometric-regression\n  outcome: reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:geometric-regression\n  measured:\n  - 0.879\n  - 0.832\n  - 0.525\n  - 0.253\n  - 0.268\n  - 0.211\n  notes: All 138 images (130 for adults, who saw 2A at 20 to 80 degrees only), human proportion\n    pooled. R2 0.879 (adults) and 0.832 (children); centroid b = 0.525 (p = 6e-09) and 0.253\n    (p = 0.0027), height 0.268 (p = 0.0023) and 0.211 (p = 0.014), base p = 0.97 and 0.08, T/B ratio\n    p = 0.46 and 0.14; the centroid's unique variance is the largest in both (0.038 and 0.012). The\n    participant-mean reading gives the same to the second decimal. Per experiment (the other row\n    reading) the pattern does not hold.\n  deviations:\n  - Model proportions from the retrained geometric SVMs (first seed); the dataset holds no\n    per-image model outputs.\n- claim: fig4ab-vpa-centroid-height\n  outcome: reproduced\n  seed_sensitive: true\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig4ab-vpa-centroid-height\n  measured:\n  - 92.97\n  - 94.0\n  - 3.76\n  - 1.08\n  notes: Shared variance 92.97% and 94.00% of the explained variance; the centroid's unique\n    variance exceeds height's by 3.76% (adults) and 1.08% (children) of the total variance (4.28 and\n    1.35% of the explained). Permuting the human proportions (reading a), adults p = 0.001 and\n    children p = 0.056 under the claim's seed (paper 0.159); the children's p is 0.055, 0.042, 0.060\n    and 0.040 under the four other seeds, so the outcome holds under three of five. Swapping the\n    predictors within rows (reading b) gives the adults p = 0.14 to 0.18.\n  deviations:\n  - The permutation scheme is not described in the paper; reading (a) meets the criterion and (b)\n    does not, and the criterion allows either.\n- claim: resnet-regression-vpa\n  outcome: reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:resnet-regression-vpa\n  measured:\n  - 0.792\n  - 0.794\n  - 0.682\n  - 0.619\n  - 83.29\n  - 81.82\n  notes: ResNet-50 as the paper's code computes it, with the correct answer among the SVM's\n    features. R2 0.792 and b = 0.79 (adults), 0.682 and 0.62 (children), p < 1e-34; the part shared\n    by all three predictors is 83.3% and 81.8% of the explained variance (reading b; reading a, two\n    or more, gives 96%); no pairwise difference of unique variances has p < 0.05 (smallest 0.149).\n    Without the answer among the features ResNet-50 fits with R2 = 0.22 and 0.23 and shares 24% and\n    27%, so the claim rests on that column (finding 6).\n- claim: fig5-resnet-geometry-correlation\n  outcome: reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:fig5-resnet-geometry-correlation\n  measured: 15\n  notes: The deposited file holds 15 components. Under both readings and all five seeds every\n    weighted coefficient differs from zero (largest p 5e-82) and the centroid's is the largest\n    (absolute 0.288, signed 0.241; height 0.186, T/B ratio 0.175, base 0.123), higher than each\n    other's with Tukey and Bonferroni p < 1e-200. The model-type F is 2523 to 2798 (absolute) or 7989\n    to 8594 (signed) with df (3, 3996), against the paper's 364.80.\n  deviations:\n  - The ResNet-50 features were not recomputed; the components are the deposited ones, so that 15\n    components keep 90% of the variance is taken from the file, not checked.\n  - Component weights are their shares of the 15 components' variance; the explained-variance\n    ratios of the full PCA would differ by a common factor, which the tests do not see.\n- claim: si-rt-no-simulation-effect\n  outcome: partially_reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:si-rt-no-simulation-effect\n  measured:\n  - 2.224\n  - 2.268\n  - 2.114\n  - 2.246\n  notes: 1120 trials trimmed (391 over 10 s, 729 beyond 2.5 SD); 14.9% of the kept trials are\n    incorrect (paper 15%). Unit (b), residual df 2966 and 2303 (paper 2677 and 2071) - all trials\n    F = 0.13, p = 0.71, ground 2.22 against table 2.27 s; correct trials ground faster, 2.11 against\n    2.25 s, F = 6.40, p = 0.011. Unit (a) - p = 0.87 and p = 0.035. All four means are within\n    tolerance and the absence holds; the correct-trial effect has p = 0.011, not p < 0.001.\n  deviations:\n  - The order of the two trimming steps is not given; RTs over 10 s were removed first.\n- claim: si-rt-proportion-of-falling\n  outcome: partially_reproduced\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:si-rt-proportion-of-falling\n  measured:\n  - 0.712\n  - -0.527\n  - 2.172\n  - 2.145\n  notes: Over all trials low- and high-proportion RTs do not differ under any reading (p 0.18 to\n    0.96), and RT rises with the proportion in the low range (b = 0.55 to 1.25, p < 1e-4; 0.71 under\n    the participant proportion and unit b, given as measured). On correct trials low-proportion RTs\n    are not longer (2.17 against 2.15 s, p = 0.86; p 0.47 to 0.86 over readings), and in the high\n    range RT falls with the proportion (b = -0.50 to -1.39, p 0.001 to 5e-30), where the paper finds\n    b = -.12, p = .545. Two of the four parts hold.\ndeviations: []\nfindings:\n- kind: data_missing\n  about: data\n  severity: major\n  statement: Experiment 1A has 139 trials per participant in human_data_full.csv, where the paper's\n    design has 176 (4 objects, 11 tilts, 2 sides, 2 repetitions); every participant lacks about 37\n    trials spread over the object, tilt and side cells, with nothing to say why. The deposited 1A\n    PSE tables were fitted from the same 139 trials.\n  notebook: reproduce_liu_2024.ipynb\n  output: finding-exp1a-missing-trials\n- kind: other\n  about: data\n  severity: minor\n  statement: The Experiment 1B objects were shown at 30 to 80 degrees (objects one and two) and 15\n    to 70 degrees (object three), 135 or 136 trials per participant, where the paper says 20 to 80\n    degrees in steps of 5 and 156 trials. In 2A the adults saw 20 to 80 degrees and the children 10\n    to 90, which the paper leaves as varied ranges.\n  notebook: reproduce_liu_2024.ipynb\n  output: finding-exp1b-angle-range\n- kind: other\n  about: data\n  severity: minor\n  statement: One 2A child (participant 303) has 204 trials, three per object, tilt and side cell,\n    where every other 2A child has 156; nothing says whether this is a repeated session. The\n    deposited PSEs of this child include all 204.\n  notebook: reproduce_liu_2024.ipynb\n  output: finding-extra-trials\n- kind: data_missing\n  about: data\n  severity: major\n  statement: The dataset holds no ages of the children, no order in which the adults did\n    Experiments 2A and 2B, and no height-check trials, so the paper's age, order and height-check\n    analyses cannot be repeated.\n  notebook: reproduce_liu_2024.ipynb\n  output: finding-no-age-order-heightcheck\n- kind: other\n  about: data\n  severity: major\n  statement: The geometry of three objects disagrees between the files. For 1A objects three and\n    four, labels_adjusted.csv gives base_r 0.6 and top_r 1.0 (narrow end down) and the .Rmd prints a\n    bottom radius of 0.6 and 0.8, but their centroid heights and critical angles (38.55 and 28.36\n    degrees) are computed with the larger radius 1 at the base; standing on the narrow end they\n    would be about 19 and 20 degrees. Object four's smaller radius is 0.8 in the script and 0.6 in\n    the labels file, and the 2A cylinder has base_r 1.41 in the labels file while its critical angle\n    uses radius 1. The stimulus images were not measured, so which is right was not settled; the\n    ground truth of every claim comparing PSEs with critical angles rests on these values.\n  notebook: reproduce_liu_2024.ipynb\n  output: finding-object-geometry\n- kind: other\n  about: paper\n  statement: The ResNet-50 model was given the correct answer as an input. The SVM of\n    Computational_script.py fits on every column of its feature table, and the deposited table\n    (pca90_geo_feature.csv) holds the `fall` column, the correct binary outcome; the Methods say the\n    correct outputs were appended to the features. Retrained this way, the deposited ResNet-50 PSEs\n    are reproduced (median difference 0.63 degrees); retrained on the 15 components alone they are\n    not (median difference 25 degrees), and ResNet-50 then fits human responses with R2 0.22 against\n    0.79. The paper's ResNet-50 results therefore do not show what ResNet-50's features support.\n  notebook: reproduce_liu_2024.ipynb\n  output: finding-resnet-label-feature\n- kind: other\n  about: paper\n  statement: The paper says the PSEs were bootstrapped with quickpsy (1000 resamples, mean PSEs\n    output), but the deposited PSE tables are point estimates of a logistic GLM (PSE = -a/b, JND =\n    ln 3 / b, reproduced from the trials to 1e-5 degrees), and with them the paper's mixed ANOVAs\n    and contrasts are reproduced to the printed digit.\n  notebook: reproduce_liu_2024.ipynb\n  output: sanity\n- kind: methods_unavailable\n  statement: Question for the authors - how were the linear-trend coefficients of Experiments 1A and\n    1B scaled? The human coefficients equal those of an orthonormal polynomial contrast times\n    sqrt(5)/2 (1A) and sqrt(2) (1B) in both age groups, i.e. a contrast of (-0.6, -0.2, 0.2, 0.6)\n    and (-0.5, 0, 0.5), while the model coefficients of the same section match the orthonormal\n    contrast. The claims' coefficients were judged on the orthonormal and integer scales.\n- kind: methods_unavailable\n  statement: Question for the authors - did the mixed ANOVAs use unweighted (type III) means for the\n    within-subject effect? Unweighted means reproduce every within-subject F the paper prints, and\n    the 2B object effect is significant only with them (F = 4.58 against 2.79 weighted); the\n    attempt assumed them.\n- kind: methods_unavailable\n  statement: Question for the authors - how were the permutations of the variance partitioning\n    done, and on which rows and units were the RT ANCOVAs run? Permuting the human proportions\n    reproduces the centroid-height result (children p = 0.056 against the paper's 0.159); the\n    ANCOVA residual df (2677, 2071) match none of the units tried (2966 and 2303 at the closest).\n- kind: paper_inconsistency\n  statement: The SI reports p corrected < .001 for the 2B children-adults contrast with t(39) =\n    -2.99; that t gives a Bonferroni-corrected p of 0.0095, which the attempt also finds.\n  notebook: reproduce_liu_2024.ipynb\n  output: claim:si-exp2b-children-lower-both\n"
}
```

```
File created successfully at: attempts/liu-2024-object-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python dump.py executed/liu-2024-object/reproduce_liu_2024.ipynb "finding-resnet" 3000 | tail -3; cd  && python3 - <<'EOF'
import re
s=open('attempts/liu-2024-object-01.yaml').read()
s=s.replace('deviations: []\nfindings:','findings:')
open('attempts/liu-2024-object-01.yaml','w').write(s)
import yaml
d=yaml.safe_load(open('attempts/liu-2024-object-01.yaml'))
for i,l in enumerate(s.splitlines()):
    body=l.split(':',1)[1] if ':' in l else ''
    if ': ' in body.strip() and not body.strip().startswith(("'",'"')): print(i+1,l[:120])
print(len(d['outcomes']))
EOF
```

```
exp2b_two    57             57.49    59.95
median |difference| from the deposited PSEs: with 'fall' 0.64, without 20.02 degrees

24
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
s=open('attempts/liu-2024-object-01.yaml').read()
a='''    are reproduced (median difference 0.63 degrees); retrained on the 15 components alone they are
    not (median difference 25 degrees), and ResNet-50 then fits human responses with R2 0.22 against
    0.79.'''
b='''    are reproduced (median difference 0.64 degrees over 100 resamples, 0.63 over 1000); retrained
    on the 15 components alone they are not (20 and 25 degrees), and ResNet-50 then fits human
    responses with R2 0.22 against 0.79.'''
assert s.count(a)==1
s=s.replace(a,b)
open('attempts/liu-2024-object-01.yaml','w').write(s)
EOF
cd $TMPDIR/w && python3 - <<'EOF'
s=open('nb_src.py').read()
a='''# just within tolerance, so the outcome depends on the seed (see the t-test p per seed for whether
# the centroid difference stays non-significant there). In 2B'''
b='''# just within tolerance while the centroid's difference stays non-significant (p 0.12 to 0.97 over
# the seeds), so under that seed the criterion would be met: the outcome depends on the seed. In 2B'''
assert s.count(a)==1
s=s.replace(a,b)
open('nb_src.py','w').write(s)
EOF
.venv/bin/python build_nb.py nb_src.py entries/liu-2024-object/reproduce_liu_2024.ipynb && cd  && python3 tools/entry.py check entries/liu-2024-object 2>&1 | tail -15
```

```
82 cells
0 error(s)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'EOF'
s=open('nb_src.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a))
    s=s.replace(a,b)
rep('''checked and is not needed. No two participants share more than a few RT values, so no recording
# is deposited twice.''','''checked and is not needed. Only 31 of 22366 distinct RT values occur in more than one
# participant, so no recording is deposited twice.''')
rep("coefficient differs from zero (largest p 5e-82)","coefficient differs from zero (largest p 2e-82)")
rep('''# groups and both experiments. The coefficients do not reach the paper's under any combination:''','''# groups and both experiments. No combination puts both coefficients of an experiment within
# tolerance (the children's 1A logistic bootstrap value, -15.51, is the only one within):''')
open('nb_src.py','w').write(s)
EOF
.venv/bin/python build_nb.py nb_src.py entries/liu-2024-object/reproduce_liu_2024.ipynb && cd  && sed -i 's/weighted coefficient differs from zero (largest p 5e-82)/weighted coefficient differs from zero (largest p 2e-82)/' attempts/liu-2024-object-01.yaml && grep -n "2e-82" attempts/liu-2024-object-01.yaml && date -u && python3 tools/entry.py all entries/liu-2024-object 2>&1 | tail -3; date -u
```

```
82 cells
334:    weighted coefficient differs from zero (largest p 2e-82) and the centroid's is the largest
Mon Dec 21 03:30:46 UTC 2026
Installed kernelspec registry-liu-2024-object in executed/liu-2024-object/.venv/share/jupyter/kernels/registry-liu-2024-object
0 error(s)
pass  reproduce_liu_2024.ipynb  (657 s)
Mon Dec 21 03:41:58 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && .venv/bin/python dump.py executed/liu-2024-object/reproduce_liu_2024.ipynb "claim:fig4ab" 3000 | head -4 | cut -c1-200; cd  && python3 tools/entry.py handover entries/liu-2024-object 2>&1 | tail -5; ls executed/liu-2024-object/handover; git status --short | head -20
```

```
### cell 66 ['claim:fig4ab-vpa-centroid-height']
           human      age   n     R2  shared_share      uc      uh  diff_total  diff_explained   p_a_s0  p_b_s0   p_a_s1  p_b_s1   p_a_s2  p_b_s2   p_a_s3  p_b_s3   p_a_s4  p_b_s4
          pooled   adults 130 0.8773         92.97 0.04961 0.01203       3.758           4.283 0.000999  0.1429 0.001998  0.1648 0.000999  0.1788 0.000999  0.1618 0.000999  0.1558
          pooled children 138 0.8029            94  0.0295 0.01866       1.084            1.35  0.05594  0.6803  0.05495  0.7083  0.04196  0.7023  0.05994  0.7223  0.03996  0.7003
wrote executed/liu-2024-object/handover
liu-2024-object.yaml
reproduce_liu_2024.ipynb
stability.py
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
?? attempts/liu-2024-object-01.yaml
?? entries/liu-2024-object/
[... 1 more lines not kept]
```

**Agent**

I've finished steps 1 to 5 and the handover (step 6), at about 03:45 UTC. `entry.py all` passes with 0 errors, and the notebook ran in 657 s. Nothing is committed. I believe the claims file reads the paper correctly, so I asked a reader no questions.

## 1. Outcomes

| claim | outcome |
|---|---|
| fig2-humans-underestimate | reproduced |
| fig2-adults-more-accurate-than-children | reproduced |
| fig2-models-closer-and-above | not reproduced |
| fig3b-exp1a-linear-trend | partially reproduced |
| fig3b-exp1b-linear-trend | partially reproduced |
| fig3b-exp2a-no-object-difference | reproduced |
| fig3b-exp2b-object-by-age | reproduced, resting on an assumption |
| sfig1-adults-more-accurate | reproduced |
| si-exp1a-age-interaction | reproduced |
| si-exp1b-no-age-effect | reproduced |
| si-exp2b-children-lower-both | reproduced |
| si-children-age-no-difference | blocked (data_missing) |
| si-adults-no-order-effect | blocked (data_missing) |
| exp2a-height-check | blocked (data_missing) |
| fig3c-exp1a-model-trends | not reproduced |
| fig3c-exp1b-model-trends | partially reproduced |
| fig3c-exp2a-models | partially reproduced (seed sensitive) |
| fig3c-exp2b-models | partially reproduced |
| geometric-regression | reproduced |
| fig4ab-vpa-centroid-height | reproduced (seed sensitive) |
| resnet-regression-vpa | reproduced, but only with the correct answer among the model's inputs |
| fig5-resnet-geometry-correlation | reproduced |
| si-rt-no-simulation-effect | partially reproduced |
| si-rt-proportion-of-falling | partially reproduced |

## 2. The dataset, assumptions and questions

**Version.** OSF Storage holds 304 files, all at version 1, and the current API listing matches the target list exactly. The wiki is disabled, there is no README and there are no components.

**What it holds.** The project holds trial-level data for exactly the paper's final samples. The deposited PSE tables are logistic fits of those trials: my refits match them to 1e-5 degrees. With those PSEs, the paper's ANOVAs and t-tests come out to the printed digit.

**Problems in the data:**
- Experiment 1A has 139 of the design's 176 trials per participant (major).
- The 1B objects were shown at other tilt ranges than the paper states (minor).
- One 2A child has 204 trials instead of 156 (minor).
- There are no children's ages, no record of which of 2A and 2B each adult did first, and no height-check trials (major). This blocks three claims.
- The files disagree about which end of 1A objects three and four sits on the table, and about the cylinder's base radius (major). If the objects stand on their narrow end, their ground-truth critical angles would be about 19 and 20 degrees, not 38.6 and 28.4. I did not measure the images to settle it.

**Problem in the paper's code.** The ResNet-50 classifier was trained and tested with the correct answer (`fall`) as one of its features, which the Methods also describe. The deposited ResNet-50 PSEs are reproduced only that way. Without that column, ResNet-50 fits human responses with R² 0.22 instead of 0.79.

**Assumption.** For the 2B object effect I assumed unweighted (type III) means in the mixed ANOVA. They reproduce every within-subject F the paper prints; with weighted means the 2B object effect has p = 0.10 and that part of the claim fails.

**Questions for the paper's authors** (recorded as findings):
- How were the trend coefficients scaled? The paper's human values equal the orthonormal-contrast ones times √5/2 (1A) and √2 (1B).
- Were type III sums of squares used?
- What was the permutation scheme in the variance partitioning, and what unit do the RT ANCOVAs use?

**The paper's script.** The geometric models match the deposited PSEs only with C = 1, the default of the script's second loop; C = 0.1 does not match.

## 3. Where the protocol was unclear

1. **A step shared by many claims needs a seed, but the protocol gives seeds per claim.** The PSE bootstrap and the model retraining feed many claims. I seeded each from the first claim that uses it and ran all five seed offsets.
2. **There is no rule for a dataset that holds the authors' own fitted values.** The deposited PSE tables match one of the claims file's four PSE readings exactly. I ran all four readings from the raw trials and used the deposited tables as a check, not as a reading of their own.
3. **The outcome is unclear when the claim reproduces only by using the paper's flawed method.** I judged resnet-regression-vpa on the paper's code as written, showed the version without the answer column, and recorded the flaw as a finding about the paper.
4. **Some criteria have no "partial" rule for a middle case.** This came up in si-rt-proportion-of-falling and si-rt-no-simulation-effect. Where some parts held, I used partially_reproduced under the protocol's general definition. For fig3c-exp1a, where the criterion's partial clause explicitly fails, I used not_reproduced.
5. **A count from an outside computation cannot be checked here.** fig5's "15 components keep 90% of the variance" needs the ResNet-50 features and weights, which I did not use. I took the 15 from the deposited file and said so in a deviation.
6. **The severity rule is hard to apply to the object-geometry inconsistency.** It is an inconsistency between files that the data cannot settle. I rated it major, the cap the protocol sets for an unsettled problem.
7. **Mixed-ANOVA readings were not in the claims file.** It names no type of sums of squares. Weighted and unweighted means differ only for 2B, so that is the one outcome marked as an assumption.

## 4. Runtime and failures

- The notebook takes about 11 minutes, most of it retraining the models under five seeds.
- During development, a `%` in a format string broke one run, and I fixed it.
- Untracked dotfiles (`.bashrc`, `.profile`, `.idea`, `.vscode`, `scripts`, and others) appeared in the repository root. I did not create them and did not remove them; please check them before the workflow commits.

Files are in `entries/liu-2024-object`:
- `reproduce_liu_2024.ipynb`
- `stability.py`
- `README.md`

The attempt record is `attempts/liu-2024-object-01.yaml`.

## End of run

79 turns, 75 minutes, $8.75 at API prices, result: success.
